import json
import os
from io import StringIO

import pandas as pd
import requests

from .errors import (
    NoMarketDataError,
    VendorNotConfiguredError,
    VendorRateLimitError,
    WiringGapError,
)
from .failures import keeping_secret_out, without_secret
from .utils import _parse_day, normalize_iso_date, raise_for_http_status

API_BASE_URL = "https://www.alphavantage.co/query"

# Network timeout (seconds) so a stalled Alpha Vantage request can't hang the
# CLI/agents indefinitely (#990).
REQUEST_TIMEOUT = 30


class AlphaVantageNotConfiguredError(VendorNotConfiguredError):
    """Raised when Alpha Vantage is selected but no API key is configured.

    A VendorNotConfiguredError (and thus still a ValueError), so the routing
    layer's "vendor unavailable" handling and existing ValueError callers both
    keep working.
    """

    pass


def get_api_key() -> str:
    """Retrieve the API key for Alpha Vantage from environment variables."""
    api_key = os.getenv("ALPHA_VANTAGE_API_KEY")
    if not api_key:
        raise AlphaVantageNotConfiguredError(
            "ALPHA_VANTAGE_API_KEY environment variable is not set."
        )
    return api_key


def format_datetime_for_api(date_input) -> str:
    """A ``yyyy-mm-dd`` date as the ``YYYYMMDDT0000`` stamp the news endpoint takes.

    One parse rule, the same one every routed tool judges a date by
    (``utils.normalize_iso_date``). This used to also pass a ``YYYYMMDDTHHMM``
    string through, read ``"%Y-%m-%d %H:%M"`` and accept a ``datetime`` — three
    branches no caller could reach once the two news getters refused anything
    but a ``yyyy-mm-dd`` string up front (#120), yet which read as the module's
    date contract. Anything else raises a ``WiringGapError``: the refusal
    above is what makes this unreachable, so a value arriving here is our
    breakage, and the router's untyped lane would otherwise read it as Alpha
    Vantage's library failing and report it as text (#219).
    """
    day = normalize_iso_date(date_input)
    if day is None:
        raise WiringGapError(f"Unsupported date format: {date_input!r}")
    return day.replace("-", "") + "T0000"


class AlphaVantageRateLimitError(VendorRateLimitError):
    """Raised when the Alpha Vantage API rate limit is exceeded."""

    pass


# How long the router stands Alpha Vantage off once it reports the DAY's
# request quota spent (25 requests per day on the free tier). The shared
# window (``throttle.THROTTLE_LATCH_TTL_S``, five minutes) is sized for a
# burst throttle; against a spent daily quota it had the router re-probing
# every five minutes — a dozen refused requests and WARNING lines an hour,
# each re-arming the same latch. An hour is a judgement value in the same
# spirit as the shared one, not a model of the vendor's reset clock (never
# measured here): enough to end the re-probe noise, short enough that a
# quota which has reset is found within the hour (#153).
AV_DAILY_QUOTA_LATCH_TTL_S = 3600.0


class AlphaVantageDailyQuotaError(AlphaVantageRateLimitError):
    """Alpha Vantage reported the day's request quota spent, not a burst throttle.

    The same rate-limit lane to the router (skip to the next vendor, latch
    this one), with the longer window above: the notice names a period the
    shared window is a fraction of.
    """

    latch_ttl_s = AV_DAILY_QUOTA_LATCH_TTL_S


# Keys Alpha Vantage answers with when it is reporting a problem rather than
# serving data. A body made only of these is a failure envelope, not a payload.
# The single definition of that key list (#68). ``_make_api_request`` handles
# each key's raise-worthy case itself ("Error Message" always raises;
# Information/Note raise only when their text matches a rate-limit or API-key
# pattern); the fundamentals module imports the set to decide whether a body
# that still reached it — an unmatched Information/Note — carries anything
# worth a freshness disclosure.
_AV_ENVELOPE_KEYS = {"Error Message", "Information", "Note"}

# Where a freshness disclosure lives in an Alpha Vantage payload. This vendor
# answers in JSON (yfinance answers in CSV with "# " header lines), so the note
# is carried as a key rather than a prefixed line: the body stays parseable, and
# an underscore-prefixed name is not part of any Alpha Vantage schema this repo
# has seen. That last part is a convention, not a guarantee, so every path that
# serves a JSON body drops a same-named key instead of trusting it to be absent
# — including the paths that attach no disclosure of their own, where a
# vendor-written note would stand unopposed. That covers the getters which never
# annotate: the news feeds drop the key without ever writing one (#90). Written
# first so a disclosure is not buried under a long report list (#58). Shared
# here so every Alpha Vantage module handling this key goes through the same
# carrier (#69).
_FRESHNESS_NOTE_KEY = "_freshness_note"


def _carries_payload(parsed: dict) -> bool:
    """True when a parsed body carries something other than a failure envelope.

    ``_AV_ENVELOPE_KEYS`` is this module's single definition of the failure
    keys (#68); whether the request boundary would have raised on a body has no
    bearing on whether it contains data to disclose about. The freshness key is
    discounted alongside the envelope keys: a body of nothing but a notice plus
    a vendor-written ``_freshness_note`` is still a failure envelope, and
    counting that key as content would let a rate-limit notice be dressed in
    our own freshness disclosure.
    """
    return bool(parsed.keys() - _AV_ENVELOPE_KEYS - {_FRESHNESS_NOTE_KEY})


def _parsed_payload(result) -> dict | None:
    """The response body as a JSON object, or ``None`` when it is not one.

    One decoder for every annotation path: ``_make_api_request`` returns
    response *text*, and an Alpha Vantage endpoint does not always answer
    JSON — a rejection can arrive as prose instead.
    Whatever "decodable as a payload" means has to mean the same thing to every
    caller judging one, so it is decided here rather than restated in each.
    """
    if not isinstance(result, str):
        return None
    try:
        parsed = json.loads(result)
    except ValueError:
        return None  # not JSON (an error/plain-text body)
    return parsed if isinstance(parsed, dict) else None


def _served_body(result, parsed: dict | None) -> str:
    """The vendor body as served, minus any freshness key the vendor supplied.

    Used by the exits that hand a body over WITHOUT rebuilding it, because a
    vendor-written ``_freshness_note`` reaches the agent looking like a
    system-issued freshness statement — and on these paths there is no real note
    beside it to contradict it. (The statement path rebuilds its body and drops
    the key there instead.) Returns ``result`` untouched when there is nothing to
    strip, so the ordinary no-disclosure answer stays byte-identical to the
    vendor's own text; stripping necessarily re-serializes.
    """
    if parsed is None or _FRESHNESS_NOTE_KEY not in parsed:
        return result
    return json.dumps({k: v for k, v in parsed.items() if k != _FRESHNESS_NOTE_KEY}, indent=2)


def _newest_row_date(rows, field: str):
    """The newest date carried under ``field`` across dict rows, or ``None``.

    One "newest date among rows" reduction for every annotation path (the
    statement and insider notes both need it), so the family cannot grow a
    third parsing style that drifts from the others (#69). Non-dict rows and
    rows whose field is missing or falsy are skipped silently — the
    annotations this feeds degrade to silence rather than guess — but a
    truthy, unparseable date goes through ``utils._parse_day``, which logs it
    (once per such row): a vendor date-format drift leaves a trace instead of
    switching every disclosure off invisibly.
    """
    dates = [
        parsed
        for row in rows
        if isinstance(row, dict) and (parsed := _parse_day(row.get(field), field)) is not None
    ]
    return max(dates) if dates else None


def _with_freshness_note(payload: dict, note: str) -> str:
    """Render ``payload`` with its freshness note first, as JSON text.

    Any same-named key already in the vendor body is dropped rather than merged
    over: a plain ``{key: note, **payload}`` would let the body win, silently
    replacing our disclosure with text the vendor wrote — which the agent would
    then read as a system-issued freshness statement.
    """
    body = {k: v for k, v in payload.items() if k != _FRESHNESS_NOTE_KEY}
    return json.dumps({_FRESHNESS_NOTE_KEY: note, **body}, indent=2)


def _rate_limited(response) -> None:
    """This vendor's 429 policy, handed to the shared status helper.

    Passed there rather than checked above the call so the ORDER is the
    helper's: a 429 read after it would already have become an ``HTTPError``
    and missed the router's rate-limit lane (#72).

    ``Retry-After`` is quoted when the vendor sends one. The type takes the
    shared stand-off window either way: a 429 carries no notice text to tell a
    spent daily quota from a burst, and whether Alpha Vantage ever reports the
    quota that way is unmeasured (#153).
    """
    retry_after = response.headers.get("Retry-After")
    after = f" (Retry-After: {retry_after})" if retry_after else ""
    raise AlphaVantageRateLimitError(f"Alpha Vantage rate limit exceeded: HTTP 429{after}")


def _make_api_request(function_name: str, params: dict, subject: str | None = None) -> str:
    """Helper function to make API requests and handle responses.

    ``subject`` is what a rejection is attributed to (the caller knows which of
    its params is the instrument); unset, it falls back to the params'
    ``symbol``/``tickers`` and then to the function name — a last resort that
    reads oddly in the router's no-data sentinel, so callers whose requests
    carry neither key should name their subject.

    Returns:
        The response *text*, whatever shape it carries (CSV for the data
        endpoints, JSON text for the object-keyed ones) — never a parsed
        object. Every failure leaves by raising instead, so no caller has to
        tell a body apart from a verdict (#90).

    Raises:
        AlphaVantageRateLimitError: When API rate limit is exceeded — whether
            reported as an HTTP 429 or as a notice in an HTTP 200 body (#72).
            The daily-quota notice raises the ``AlphaVantageDailyQuotaError``
            subclass, which the router stands off for longer (#153)
        AlphaVantageNotConfiguredError: When the notice says the key is
            invalid or missing (#991), or that the endpoint is premium-only
            for this key — an entitlement the key lacks, not a throttle it
            will outlive (#114)
        VendorUnavailableError: When the answer is a 5xx — Alpha Vantage is
            down, which the router degrades from without a traceback (#142)
        NoMarketDataError: When the body is an ``Error Message`` rejection
            envelope — Alpha Vantage's "Invalid API call" answer for a symbol
            or parameter it cannot serve — or a JSON body that is not an
            object (no shape this vendor serves data in). Raised here, at the
            one boundary every Alpha Vantage request goes through, because
            such a body otherwise returns to callers looking like a
            successful answer and the router never gets to fall back (#68).
            The no-data type is the decided one: the router tries the next
            vendor, then answers with its no-data sentinel — and the vendor's
            wording rides along in ``detail``, so a parameter mistake stays
            visible there rather than flattened into a bare "no data".
    """
    # Create a copy of params to avoid modifying the original
    api_key = get_api_key()
    api_params = params.copy()
    api_params.update(
        {
            "function": function_name,
            "apikey": api_key,
            "source": "trading_agents",
        }
    )

    # Handle entitlement parameter if present in params or global variable
    current_entitlement = globals().get("_current_entitlement")
    entitlement = api_params.get("entitlement") or current_entitlement

    if entitlement:
        api_params["entitlement"] = entitlement
    elif "entitlement" in api_params:
        # Remove entitlement if it's None or empty
        api_params.pop("entitlement", None)

    # The key travels in the query, which requests quotes in every error it
    # raises about the request: the request and the status check below each
    # leave without it (#449).
    with keeping_secret_out(api_key):
        response = requests.get(API_BASE_URL, params=api_params, timeout=REQUEST_TIMEOUT)
    # Classify an HTTP 429 before raise_for_status() turns it into a bare
    # requests.HTTPError outside the taxonomy: the notice check below reads
    # only HTTP 200 bodies, so a status-code throttle would otherwise fall
    # into each caller's broad except and never reach the router's rate-limit
    # lane (#72). A 5xx is then an outage verdict (#142); every other 4xx keeps
    # its HTTPError behaviour. A 429 carries no notice text to tell a spent
    # daily quota from a burst, so it takes the shared window; whether Alpha
    # Vantage ever reports the quota that way is unmeasured (#153).
    with keeping_secret_out(api_key):
        raise_for_http_status(response, "Alpha Vantage", rate_limit=_rate_limited)

    response_text = response.text

    # Error responses are JSON; data responses are usually CSV (or data-keyed
    # JSON). A non-JSON body is normal data.
    try:
        response_json = json.loads(response_text)
    except json.JSONDecodeError:
        return response_text

    # What a rejection is attributed to; see the ``subject`` docstring note.
    rejected_subject = subject or params.get("symbol") or params.get("tickers") or function_name

    # A JSON body that is not an object is no shape Alpha Vantage serves data
    # in (data is CSV text or a keyed JSON object), and the classification
    # below reads keys — so classify it as no-data rather than serving 'null'
    # or '[]' to the agent as a report body. Raising (not returning) keeps the
    # pre-#68 outcome of the router trying the next vendor, minus the crash:
    # calling .get on a list/scalar used to AttributeError into the router's
    # broad handler (or the indicator caller's prose lane).
    if not isinstance(response_json, dict):
        raise NoMarketDataError(
            rejected_subject,
            detail=(
                f"Alpha Vantage answered the {function_name} request with a "
                f"non-object JSON body ({type(response_json).__name__}); "
                f"refusing to serve it as data"
            ),
        )

    # Alpha Vantage reports problems via "Information" / "Note". Classify so a
    # genuine rate limit and an invalid/missing key aren't conflated (#991):
    # rate-limit phrasing is checked first because those notices also mention
    # "API key" ("your API key ... 25 requests per day") and the premium plans
    # ("subscribe to any of the premium plans ... to remove all daily rate
    # limits"). The daily-quota notice is told apart first: it names a period
    # the router's shared stand-off window is a fraction of, so it carries a
    # longer one (#153) — and it also says "rate limit", so the order matters.
    # A premium-only endpoint is then its own verdict: the key lacks
    # an entitlement it will not gain by waiting, so it is not a throttle —
    # and the router now remembers a throttle vendor-wide for a while (#114),
    # which would have kept every free endpoint unasked for the window over
    # one premium refusal. A non-string notice (no such shape has been
    # observed) is unclassifiable and falls through.
    notice = response_json.get("Information") or response_json.get("Note")
    if isinstance(notice, str) and notice:
        low = notice.lower()
        # A notice names the key it was sent ("We have detected your API key
        # as ..."), and a typed message that quotes it is text the sentinel
        # shows the model (#171): classified as it came, quoted without the
        # key (#449). A body served as data is not touched.
        notice = without_secret(notice, api_key)
        if "requests per day" in low:
            raise AlphaVantageDailyQuotaError(
                f"Alpha Vantage daily request quota spent: {notice}"
            )
        if any(m in low for m in ("rate limit", "call frequency")):
            raise AlphaVantageRateLimitError(f"Alpha Vantage rate limit exceeded: {notice}")
        if "premium endpoint" in low:
            raise AlphaVantageNotConfiguredError(
                f"Alpha Vantage {function_name} is a premium endpoint for this key: {notice}"
            )
        if "premium" in low:
            # Any other premium-flavoured refusal (a parameter this key is not
            # entitled to; wording not seen yet): still an entitlement verdict,
            # and still a raise — the bare substring used to be the catch-all
            # that kept such a notice from returning to the caller as data.
            # Before the key check, since such a notice tends to name the key
            # too, and "invalid or missing" would send the operator to rotate
            # a key that is fine.
            raise AlphaVantageNotConfiguredError(
                f"Alpha Vantage refused the {function_name} request as premium-only: {notice}"
            )
        if "api key" in low or "apikey" in low:
            # Reuse the existing "not configured" error so a bad key surfaces as
            # a real, actionable failure rather than a mislabeled rate limit (#991).
            raise AlphaVantageNotConfiguredError(
                f"Alpha Vantage API key invalid or missing: {notice}"
            )

    # See the Raises: section for why an "Error Message" body raises the
    # no-data type. Checked after the notice classification so a body carrying
    # both keys keeps its more actionable rate-limit/bad-key verdict. Keyed on
    # presence, not truthiness: a rejection with blank wording is still a
    # rejection, not data.
    if "Error Message" in response_json:
        error_message = without_secret(
            str(response_json["Error Message"] or "(no reason given)"), api_key
        )
        raise NoMarketDataError(
            rejected_subject,
            detail=f"Alpha Vantage rejected the {function_name} request: {error_message}",
        )

    return response_text


def _filter_csv_by_date_range(csv_data: str, start_date: str, end_date: str, symbol: str) -> str:
    """
    Filter CSV data to include only rows within the specified date range.

    Args:
        csv_data: CSV string from Alpha Vantage API
        start_date: Start date in yyyy-mm-dd format
        end_date: End date in yyyy-mm-dd format
        symbol: Requested symbol; required so the classified error is always
            attributed to a real symbol (the router renders it to the agent)

    Returns:
        Filtered CSV string

    Raises:
        NoMarketDataError: When the date range or the CSV body cannot be
            parsed. This filter backs a core (non-optional) data path, so it
            must fail closed: the old fallback returned the UNFILTERED body,
            silently serving out-of-range/future rows to a backtest (#33).
    """
    if not csv_data or csv_data.strip() == "":
        return csv_data

    try:
        start_dt = pd.to_datetime(start_date)
        end_dt = pd.to_datetime(end_date)
        if pd.isna(start_dt) or pd.isna(end_dt):
            raise ValueError(f"unparseable date range {start_date}..{end_date}")
    except (TypeError, ValueError) as e:
        raise NoMarketDataError(
            symbol,
            detail=f"unusable date range for the CSV date filter: {e}",
        ) from e

    try:
        df = pd.read_csv(StringIO(csv_data))
        # The first column is the date column (timestamp) on the CSV shape
        # this filter's caller requests (TIME_SERIES_DAILY_ADJUSTED).
        date_col = df.columns[0]
        df[date_col] = pd.to_datetime(df[date_col])
    except Exception as e:
        raise NoMarketDataError(
            symbol,
            detail=f"unparseable CSV response; refusing to serve it unfiltered: {e}",
        ) from e

    filtered_df = df[(df[date_col] >= start_dt) & (df[date_col] <= end_dt)]
    return filtered_df.to_csv(index=False)
