"""A vendor's API key stays out of the errors its requests raise (#449).

FRED and Alpha Vantage authenticate with a query parameter, and ``requests``
quotes the whole URL in the message of a transport failure and of the
``HTTPError`` ``raise_for_status()`` builds — so a failed request carried the
key into whatever recorded the exception: the router's WARNING with its
traceback, for one. #171 kept that text out of the sentinel the model reads and
left the log as it was; this is the other half.

Driven through the real request boundaries, against fakes shaped like the real
thing: the message is built from the prepared URL, as ``requests`` builds it.
"""

import ast
import json
import logging
import re
import traceback
from pathlib import Path

import pytest
import requests
from urllib3.exceptions import ProtocolError

import tradingagents.dataflows.alpha_vantage_common as av
from tradingagents.dataflows import failures, fred, interface
from tradingagents.dataflows.config import set_config
from tradingagents.dataflows.errors import NoMarketDataError
from tradingagents.dataflows.failures import (
    REDACTED,
    http_status,
    is_unreached,
    is_vendor_outage,
    keeping_secret_out,
    without_secret,
)

# A placeholder in a shape no secret scanner takes for a credential.
KEY = "test-key-test-key-test-key"


def _prepared(url, params):
    return requests.Request("GET", url, params=params).prepare()


def _unreachable(url, params=None, **kwargs):
    """``requests.get`` when nothing answers, in the shape the library's adapter
    gives it: the error's one argument is the error beneath it (urllib3's, here
    an ``OSError``), raised while handling that one, and what both say quotes
    the path and query."""
    prepared = _prepared(url, params)
    try:
        raise OSError(
            "HTTPSConnectionPool(host='vendor.example', port=443): Max retries exceeded "
            f"with url: {prepared.path_url} (Caused by NewConnectionError('refused'))"
        )
    except OSError as beneath:
        raise requests.ConnectionError(beneath, request=prepared) from beneath


def _answering(status, body="", reason="Refused"):
    """``requests.get`` answered with ``status``: a real ``Response``, so the
    ``HTTPError`` its own ``raise_for_status()`` builds is the library's wording."""

    def fake_get(url, params=None, **kwargs):
        prepared = _prepared(url, params)
        response = requests.Response()
        response.status_code = status
        response.reason = reason
        response.url = prepared.url
        response.request = prepared
        response._content = body.encode("utf-8")
        response.encoding = "utf-8"
        return response

    return fake_get


def _rendered(exc):
    """Everything a traceback prints for ``exc``, its chain included."""
    return "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))


def _leaving(raiser, *, as_class):
    """The error ``raiser`` raises inside the block, as it leaves: of ``as_class``,
    and with the key in nothing a traceback prints for it, its chain included."""
    with pytest.raises(requests.RequestException) as ctx, keeping_secret_out(KEY):
        raiser()
    left = ctx.value
    assert type(left) is as_class
    assert KEY not in _rendered(left)
    return left


def _raising(exc):
    def raiser():
        raise exc

    return raiser


# --- the shared helper ------------------------------------------------------


@pytest.mark.unit
class TestKeepingSecretOut:
    def test_a_transport_failure_leaves_as_itself_without_the_key(self):
        with pytest.raises(requests.ConnectionError) as raw:
            _unreachable("https://vendor.example/fred/series", {"api_key": KEY})
        original = raw.value
        assert KEY in str(original) and KEY in str(original.__cause__)  # the premise

        beneath = original.__cause__
        left = _leaving(_raising(original), as_class=requests.ConnectionError)
        # The same error, so its traceback is the one it was raised with.
        assert left is original
        said = (
            "HTTPSConnectionPool(host='vendor.example', port=443): Max retries exceeded "
            f"with url: /fred/series?api_key={REDACTED} (Caused by NewConnectionError('refused'))"
        )
        assert str(left) == said
        # It holds nothing that still has the URL ...
        assert left.request is None and left.response is None
        # ... and the error beneath it is still there, saying its part clean.
        assert left.__cause__ is beneath and str(beneath) == said
        assert is_unreached(left) is True

    def test_the_errors_beneath_stay_for_a_reader_that_judges_by_them(self):
        # ``contrib/uniswap_v3``'s ``_may_pass`` tells a failure that may pass
        # from a permanent one by class, down the chain: a broken transfer is
        # known by the urllib3 ProtocolError beneath requests' own error, whose
        # class says nothing. Dropping the chain would turn it permanent.
        beneath = ProtocolError(f"Connection broken reading /q?apikey={KEY}")
        broken = requests.exceptions.ChunkedEncodingError(beneath)
        broken.__cause__ = beneath
        left = _leaving(_raising(broken), as_class=requests.exceptions.ChunkedEncodingError)
        assert left.__cause__ is beneath
        assert str(beneath) == f"Connection broken reading /q?apikey={REDACTED}"

    def test_a_chain_that_cannot_be_cleaned_is_dropped(self):
        class _OwnWords(Exception):
            def __str__(self):
                return f"refused at ?k={KEY}"

        refused = requests.ConnectionError("refused")
        refused.__cause__ = refused.__context__ = _OwnWords()
        left = _leaving(_raising(refused), as_class=requests.ConnectionError)
        assert left.__cause__ is None and left.__context__ is None

    @pytest.mark.parametrize("status", [401, 403, 404, 429])
    def test_an_http_error_keeps_its_status_and_its_verdict(self, status):
        answer = _answering(status)("https://vendor.example/q", {"apikey": KEY})
        with pytest.raises(requests.HTTPError) as raw:
            answer.raise_for_status()
        assert KEY in str(raw.value)  # the library's wording, as the premise
        outage = is_vendor_outage(raw.value)

        left = _leaving(answer.raise_for_status, as_class=requests.HTTPError)
        assert REDACTED in str(left)
        assert http_status(left) == status
        assert is_vendor_outage(left) is outage
        assert is_unreached(left) is False
        # The status travels on a response that has no URL to quote.
        assert left.response.url is None and left.request is None

    def test_a_redirect_loop_still_reads_as_unreached(self):
        answer = _answering(302)("https://vendor.example/q", {"apikey": KEY})
        loop = requests.TooManyRedirects(
            f"Exceeded 30 redirects for url: {answer.url}", response=answer
        )
        assert is_unreached(_leaving(_raising(loop), as_class=requests.TooManyRedirects)) is True

    def test_requests_own_json_error_keeps_its_verdict(self):
        # A ValueError among requests' errors: an answer that did not decode,
        # never an unreached vendor.
        undecoded = requests.exceptions.JSONDecodeError(f"bad body for ?k={KEY}", "doc", 0)
        left = _leaving(_raising(undecoded), as_class=requests.exceptions.JSONDecodeError)
        assert is_unreached(left) is False and is_vendor_outage(left) is False

    def test_an_error_whose_words_are_not_its_args_leaves_as_the_base_class(self):
        # Changing ``args`` cannot change what such an error says, so it does
        # not leave at all: a plain RequestException says the same text, and
        # the original is suppressed as its context, where no traceback
        # prints it.
        class _OwnWords(requests.RequestException):
            def __init__(self, where):
                super().__init__("refused")
                self.where = where

            def __str__(self):
                return f"refused at {self.where}"

        refused = _OwnWords(f"?k={KEY}")
        refused.response = _answering(404)("https://vendor.example/q", {"k": KEY})
        left = _leaving(_raising(refused), as_class=requests.RequestException)
        assert str(left) == f"refused at ?k={REDACTED}"
        assert left.__cause__ is None and left.__suppress_context__
        # Its status goes with it, so it is still read as the vendor's answer.
        assert http_status(left) == 404 and is_unreached(left) is False

    def test_what_is_not_a_requests_error_passes_untouched(self):
        boom = RuntimeError(f"a bug that happens to mention {KEY}")
        with pytest.raises(RuntimeError) as ctx, keeping_secret_out(KEY):
            raise boom
        assert ctx.value is boom and KEY in str(boom)

    def test_the_key_is_replaced_in_every_spelling_requests_gives_it(self):
        secret = "a b+c/d="
        text = "raw a b+c/d= | quoted a%20b%2Bc%2Fd%3D | plus a+b%2Bc%2Fd%3D"
        assert without_secret(text, secret) == (
            f"raw {REDACTED} | quoted {REDACTED} | plus {REDACTED}"
        )

    def test_no_secret_leaves_the_text_alone(self):
        assert without_secret("nothing to hide", "") == "nothing to hide"


# --- FRED --------------------------------------------------------------------


def _ask_fred(monkeypatch, fake_get):
    monkeypatch.setattr(fred, "get_api_key", lambda: KEY)
    monkeypatch.setattr(fred.requests, "get", fake_get)
    return fred._request("series", {"series_id": "UNRATE"})


@pytest.mark.unit
@pytest.mark.parametrize(
    ("fake_get", "words"),
    [
        (_unreachable, "could not be reached: ConnectionError"),
        (_answering(403), "answered HTTP 403, refusing this client"),
        (_answering(429), "answered HTTP 429"),
        (_answering(404), "answered HTTP 404"),
    ],
    ids=["unreachable", "403", "429", "404"],
)
def test_a_failed_fred_request_logs_and_answers_without_the_key(
    monkeypatch, caplog, fake_get, words
):
    # Through the router, whose WARNING and traceback are where the key went.
    caplog.set_level(logging.DEBUG)
    monkeypatch.setattr(fred, "get_api_key", lambda: KEY)
    monkeypatch.setattr(fred.requests, "get", fake_get)
    set_config({"data_vendors": {"macro_data": "fred"}})
    out = interface.route_to_vendor("get_macro_indicators", "cpi", "2026-06-01", 365)
    # The sentinel the model reads is what it was (#171): the words, never the text.
    assert out == (
        f"DATA_UNAVAILABLE: optional macro_data could not be retrieved (fred: {words}). "
        "Proceed without it; do not fabricate values."
    )
    # The log, traceback included, names the request but not the key.
    assert KEY not in caplog.text
    assert f"api_key={REDACTED}" in caplog.text
    assert "series_id=CPIAUCSL" in caplog.text


@pytest.mark.unit
@pytest.mark.parametrize(
    ("body", "said"),
    [
        # FRED's own reasons do not echo the key, but a gateway's page can
        # quote the URL it refused, and the body text is the reason when it
        # is not FRED's JSON.
        (
            f"Bad request: /fred/series?api_key={KEY}",
            f"Bad request: /fred/series?api_key={REDACTED}",
        ),
        # The reason is whatever JSON value sits under ``error_message``; it
        # was always taken as text, and taking the API key out of it must not
        # ask it to be a str.
        (
            json.dumps({"error_message": {"code": 400, "text": "Bad Request"}}),
            "{'code': 400, 'text': 'Bad Request'}",
        ),
        (json.dumps({"error_message": 400}), "400"),
    ],
    ids=["a-page-quoting-the-url", "an-object", "a-number"],
)
def test_a_fred_400_gives_its_reason_as_text_without_the_key(monkeypatch, body, said):
    with pytest.raises(fred.FredRequestError) as ctx:
        _ask_fred(monkeypatch, _answering(400, body))
    assert str(ctx.value) == f"FRED request failed: {said}"


# --- Alpha Vantage, at its one request boundary ------------------------------


def _ask_alpha_vantage(monkeypatch, fake_get, key=KEY):
    monkeypatch.setattr(av, "get_api_key", lambda: key)
    monkeypatch.setattr(av.requests, "get", fake_get)
    return av._make_api_request("TIME_SERIES_DAILY", {"symbol": "IBM"})


@pytest.mark.unit
@pytest.mark.parametrize("fake_get", [_unreachable, _answering(403)], ids=["unreachable", "403"])
def test_a_failed_alpha_vantage_request_logs_without_the_key(monkeypatch, caplog, fake_get):
    # Through the router and the stock getter, whichever of them logs it or
    # lets it out: nothing printed or raised on the way carries the key.
    caplog.set_level(logging.DEBUG)
    monkeypatch.setattr(av, "get_api_key", lambda: KEY)
    monkeypatch.setattr(av.requests, "get", fake_get)
    set_config({"data_vendors": {"core_stock_apis": "alpha_vantage"}})
    try:
        said = str(interface.route_to_vendor("get_stock_data", "IBM", "2026-05-01", "2026-06-01"))
    except Exception as raised:  # noqa: BLE001 - whatever leaves is what is read
        said = _rendered(raised)
    assert KEY not in said
    assert KEY not in caplog.text
    assert f"apikey={REDACTED}" in caplog.text


@pytest.mark.unit
def test_an_unreachable_alpha_vantage_raises_without_the_key(monkeypatch):
    with pytest.raises(requests.ConnectionError) as ctx:
        _ask_alpha_vantage(monkeypatch, _unreachable)
    assert KEY not in _rendered(ctx.value)
    assert f"apikey={REDACTED}" in str(ctx.value)
    assert "symbol=IBM" in str(ctx.value)


@pytest.mark.unit
def test_an_alpha_vantage_4xx_raises_without_the_key_and_keeps_its_status(monkeypatch):
    with pytest.raises(requests.HTTPError) as ctx:
        _ask_alpha_vantage(monkeypatch, _answering(403))
    assert KEY not in _rendered(ctx.value)
    assert http_status(ctx.value) == 403


@pytest.mark.unit
@pytest.mark.parametrize(
    ("body", "raised"),
    [
        (
            {
                "Information": f"We have detected your API key as {KEY} and our standard "
                "API rate limit is 25 requests per day."
            },
            av.AlphaVantageDailyQuotaError,
        ),
        (
            {"Note": f"Our standard API call frequency is 5 calls per minute (key {KEY})."},
            av.AlphaVantageRateLimitError,
        ),
        (
            {"Information": f"This is a premium endpoint; your key {KEY} is not entitled."},
            av.AlphaVantageNotConfiguredError,
        ),
        (
            {"Information": f"the parameter apikey is invalid or missing: {KEY}"},
            av.AlphaVantageNotConfiguredError,
        ),
        ({"Error Message": f"Invalid API call for apikey={KEY}."}, NoMarketDataError),
    ],
    ids=["daily-quota", "rate-limit", "premium", "invalid-key", "error-message"],
)
def test_an_alpha_vantage_refusal_that_echoes_the_key_is_raised_without_it(
    monkeypatch, body, raised
):
    # These messages are typed, so they ride the sentinel the model reads as
    # vendor text (#171) — the one place a key in them would leave the machine.
    with pytest.raises(raised) as ctx:
        _ask_alpha_vantage(monkeypatch, _answering(200, json.dumps(body)))
    assert type(ctx.value) is raised
    said = f"{ctx.value} {getattr(ctx.value, 'detail', '')}"
    assert KEY not in said
    assert REDACTED in said


@pytest.mark.unit
@pytest.mark.parametrize(
    "body",
    [
        "timestamp,headline\n2026-01-02,Democrats demonstrate a demo\n",
        json.dumps({"feed": [{"title": "A demo of the demo account"}]}),
    ],
    ids=["csv", "json"],
)
def test_data_that_contains_the_key_as_a_word_is_served_as_it_came(monkeypatch, body):
    # Alpha Vantage's public key is the word "demo". Only what an error quotes
    # loses the key; a body served as data is not rewritten.
    assert _ask_alpha_vantage(monkeypatch, _answering(200, body), key="demo") == body


# --- the structure: every key-carrying boundary is declared ------------------

_DATAFLOWS = Path(failures.__file__).parent
_CREDENTIAL_ENV = re.compile(
    r"""os\.(?:getenv\(|environ\.get\(|environ\[)\s*["']"""
    r"""([A-Z0-9_]*(?:KEY|TOKEN|SECRET)[A-Z0-9_]*)["']"""
)
# How each module that reads a vendor credential sends it. "query": in the URL,
# which requests quotes in its errors, so every request and every status check
# sits in a ``with keeping_secret_out(...)`` block. "header": requests quotes
# no header, so there is nothing to keep out.
#
# What this lock sees, and so what it cannot promise: a credential read from
# the environment by a literal name, in a module under ``dataflows``; and a
# request spelled ``requests.<verb>(...)``. One handed in through config, or
# sent through a ``Session`` or an aliased import, passes unseen — the tests
# above, which drive each boundary and read what it raises, are the check.
_HOW_THE_CREDENTIAL_TRAVELS = {
    "alpha_vantage_common.py": "query",
    "fred.py": "query",
    "sosovalue_common.py": "header",
}


@pytest.mark.unit
def test_every_module_reading_a_vendor_credential_is_declared():
    reading = {
        path.relative_to(_DATAFLOWS).as_posix()
        for path in _DATAFLOWS.rglob("*.py")
        if _CREDENTIAL_ENV.search(path.read_text(encoding="utf-8"))
    }
    assert reading == set(_HOW_THE_CREDENTIAL_TRAVELS), (
        "a dataflows module reads a credential from the environment: declare in "
        "_HOW_THE_CREDENTIAL_TRAVELS whether it travels in the query or a header; "
        "or a declared module no longer reads one: remove it"
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    "module", sorted(m for m, how in _HOW_THE_CREDENTIAL_TRAVELS.items() if how == "query")
)
def test_a_query_credential_boundary_sends_and_checks_inside_the_block(module):
    tree = ast.parse((_DATAFLOWS / module).read_text(encoding="utf-8"))
    kept = {
        id(inner)
        for node in ast.walk(tree)
        if isinstance(node, ast.With)
        and any("keeping_secret_out(" in ast.unparse(item.context_expr) for item in node.items)
        for inner in ast.walk(node)
    }
    calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
    for what, found in (
        ("request", [c for c in calls if ast.unparse(c.func).startswith("requests.")]),
        ("status check", [c for c in calls if ast.unparse(c.func) == "raise_for_http_status"]),
    ):
        assert found, f"{module} no longer has a {what} of its own: update this lock"
        outside = [call.lineno for call in found if id(call) not in kept]
        assert not outside, f"{module}: a {what} outside keeping_secret_out at line(s) {outside}"
