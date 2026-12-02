"""Vendor router must respect the configured chain and never silently hide a
broken primary.

Regressions for #988 (explicit single-vendor config still fell back to others),
#289 (fallback ran for unchosen vendors), and #989 (serious primary failures
were swallowed without a trace).
"""

import ast
import copy
import json
import logging
import types
import unittest
from unittest import mock

import pytest
import requests

import tradingagents.dataflows.alpha_vantage_news as avn
import tradingagents.dataflows.config as config_module
import tradingagents.default_config as default_config

# The hostile message shape the leaves' prose tests use: one definition, so the
# forgery the router's slots have to neutralise is the one the leaves do.
from tests.conftest import dataflows_module_trees, package_module_trees
from tests.test_yfinance_rate_limit import _FORGED_MESSAGE, _assert_one_capped_line
from tradingagents.dataflows import interface
from tradingagents.dataflows.config import set_config
from tradingagents.dataflows.errors import (
    UnsupportedIndicatorError,
    VendorLibraryError,
    VendorNotConfiguredError,
    VendorRateLimitError,
    VendorUnavailableError,
)
from tradingagents.dataflows.symbol_utils import NoMarketDataError
from tradingagents.dataflows.throttle import THROTTLE_LATCH_TTL_S, VENDOR_THROTTLE_LATCH
from tradingagents.dataflows.utils import MAX_UNTRUSTED_CHARS


def _reset_config():
    # Hard reset: set_config() merges, so empty DEFAULT dicts (e.g. tool_vendors)
    # don't clear keys leaked by other tests. Replace the global outright.
    config_module._config = copy.deepcopy(default_config.DEFAULT_CONFIG)


def _no_data(symbol, *a, **k):
    raise NoMarketDataError(symbol, symbol, "no rows")


def _returns(value):
    def impl(symbol, *a, **k):
        return value

    return impl


def _raises(exc):
    def impl(symbol, *a, **k):
        raise exc

    return impl


@pytest.mark.unit
class VendorRoutingTests(unittest.TestCase):
    def setUp(self):
        _reset_config()

    def tearDown(self):
        _reset_config()

    def _route(self, vendors_for_get_stock_data):
        return mock.patch.dict(
            interface.VENDOR_METHODS,
            {"get_stock_data": vendors_for_get_stock_data},
            clear=False,
        )

    def test_explicit_single_vendor_does_not_fall_back(self):
        # #988: with yfinance pinned, a healthy alpha_vantage must NOT be used.
        set_config({"data_vendors": {"core_stock_apis": "yfinance"}})
        av = mock.Mock(side_effect=_returns("AV_DATA"))
        with self._route({"yfinance": _no_data, "alpha_vantage": av}):
            result = interface.route_to_vendor("get_stock_data", "FAKE", "2026-01-01", "2026-01-10")
        self.assertIn("NO_DATA_AVAILABLE", result)
        av.assert_not_called()  # the unchosen vendor was never tried

    def test_explicit_multi_vendor_falls_back_within_chain(self):
        # Listing both vendors opts in to ordered fallback. An all-valid chain
        # must also stay noise-free: the unknown-name warning may not fire.
        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        with (
            self._route({"yfinance": _no_data, "alpha_vantage": _returns("AV_DATA")}),
            self.assertNoLogs("tradingagents.dataflows.interface", level="WARNING"),
        ):
            result = interface.route_to_vendor("get_stock_data", "AAPL", "2026-01-01", "2026-01-10")
        self.assertEqual(result, "AV_DATA")

    def test_primary_error_is_logged_not_masked(self):
        # #989: primary errors + fallback no-data -> NO_DATA, but the failure
        # must be visible in logs (broken primary not hidden).
        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        with (
            self._route({"yfinance": _raises(ValueError("boom")), "alpha_vantage": _no_data}),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING") as cm,
        ):
            result = interface.route_to_vendor("get_stock_data", "AAPL", "2026-01-01", "2026-01-10")
        self.assertIn("NO_DATA_AVAILABLE", result)
        joined = "\n".join(cm.output)
        self.assertIn("boom", joined)  # the real error surfaced in logs
        self.assertIn("yfinance", joined)

    def test_unknown_configured_vendor_raises(self):
        set_config({"data_vendors": {"core_stock_apis": "bogus_vendor"}})
        with self.assertRaises(ValueError) as ctx:
            interface.route_to_vendor("get_stock_data", "AAPL", "2026-01-01", "2026-01-10")
        self.assertIn("bogus_vendor", str(ctx.exception))

    def test_unknown_vendor_in_mixed_chain_warns_and_keeps_survivors(self):
        # A mis-typed name beside a valid one must not silently shrink the
        # chain: the all-unknown raise above cannot fire, so the dropped name
        # has to surface in the logs while the survivor serves the call.
        set_config({"data_vendors": {"core_stock_apis": "bogus_vendor,yfinance"}})
        with (
            self._route({"yfinance": _returns("YF_DATA"), "alpha_vantage": _no_data}),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING") as cm,
        ):
            result = interface.route_to_vendor("get_stock_data", "AAPL", "2026-01-01", "2026-01-10")
        self.assertEqual(result, "YF_DATA")
        self.assertIn("bogus_vendor", "\n".join(cm.output))

    def test_default_sentinel_uses_all_vendors(self):
        # No explicit choice ("default") keeps the resilient full-chain behavior.
        set_config({"data_vendors": {"core_stock_apis": "default"}})
        with self._route({"yfinance": _no_data, "alpha_vantage": _returns("AV_DATA")}):
            result = interface.route_to_vendor("get_stock_data", "AAPL", "2026-01-01", "2026-01-10")
        self.assertEqual(result, "AV_DATA")

    def _route_method(self, method, vendors):
        return mock.patch.dict(interface.VENDOR_METHODS, {method: vendors}, clear=False)

    def test_optional_category_degrades_instead_of_raising(self):
        # An optional enrichment vendor (FRED macro) that raises must NOT abort
        # the run — the router returns a sentinel so the analysis proceeds.
        set_config({"data_vendors": {"macro_data": "fred"}})
        with self._route_method(
            "get_macro_indicators", {"fred": _raises(ValueError("FRED 400: bad series"))}
        ):
            result = interface.route_to_vendor("get_macro_indicators", "cpi", "2026-01-01")
        self.assertIn("DATA_UNAVAILABLE", result)
        self.assertIn("macro_data", result)

    def test_a_news_vendor_outage_degrades_instead_of_aborting_the_cycle(self):
        # #393: a news vendor's outage must not abort the cycle. The router
        # ends the chain in the sentinel, naming the vendor and its words.
        set_config({"data_vendors": {"news_data": "yfinance"}})
        outage = VendorUnavailableError("*** YAHOO! FINANCE IS CURRENTLY DOWN! ***")
        with self._route_method("get_news", {"yfinance": _raises(outage)}):
            result = interface.route_to_vendor("get_news", "BTC-USD", "2026-10-26", "2026-11-02")
        self.assertTrue(result.startswith("DATA_UNAVAILABLE: optional news_data"))
        # The vendor leads the parenthesis; the words are sanitised (asterisks dropped).
        self.assertIn("(yfinance: YAHOO! FINANCE IS CURRENTLY DOWN!)", result)

    def test_news_can_be_switched_off_like_any_optional_category(self):
        # #393: ``"none"`` used to be refused for news (a core category could
        # not be disabled); it now takes the optional categories' disabled
        # lane, without a vendor call.
        set_config({"data_vendors": {"news_data": "none"}})
        with self._route_method("get_news", {"yfinance": _raises(AssertionError("called"))}):
            result = interface.route_to_vendor("get_news", "BTC-USD", "2026-10-26", "2026-11-02")
        self.assertTrue(result.startswith("DATA_UNAVAILABLE: optional news_data is disabled"))

    def test_alpha_vantage_indicator_rate_limit_reaches_the_fallback_vendor(self):
        # #60 end-to-end, through the REAL Alpha Vantage indicator getter: a 429
        # used to come back as an "Error retrieving ..." string, which the router
        # reads as a successful answer — the chain stopped at the exhausted
        # vendor and the agent got prose where indicator values belonged.
        import tradingagents.dataflows.alpha_vantage_indicator as avi
        from tradingagents.dataflows.alpha_vantage_common import AlphaVantageRateLimitError

        set_config({"data_vendors": {"technical_indicators": "alpha_vantage,yfinance"}})
        with (
            mock.patch.object(
                avi,
                "_make_api_request",
                side_effect=AlphaVantageRateLimitError("25 requests per day"),
            ),
            self._route_method(
                "get_indicators",
                {"alpha_vantage": avi.get_indicator, "yfinance": _returns("YF_INDICATORS")},
            ),
        ):
            result = interface.route_to_vendor("get_indicators", "AAPL", "rsi", "2026-06-01", 30)
        self.assertEqual(result, "YF_INDICATORS")

    def test_alpha_vantage_indicator_http_failure_reaches_the_fallback_vendor(self):
        # #87 end-to-end through the REAL getter and the REAL request boundary:
        # #72 classified only HTTP 429, so a 503 became "Error retrieving rsi
        # data: 503 Server Error" — which the router reads as a successful
        # answer, so the chain stopped at the vendor that had just gone down.
        import tradingagents.dataflows.alpha_vantage_indicator as avi

        set_config({"data_vendors": {"technical_indicators": "alpha_vantage,yfinance"}})
        patch_key, patch_get = self._av_answers(status_code=503)
        with (
            patch_key,
            patch_get,
            self._route_method(
                "get_indicators",
                {"alpha_vantage": avi.get_indicator, "yfinance": _returns("YF_INDICATORS")},
            ),
        ):
            result = interface.route_to_vendor("get_indicators", "AAPL", "rsi", "2026-06-01", 30)
        self.assertEqual(result, "YF_INDICATORS")

    def test_alpha_vantage_indicator_http_failure_alone_fails_loudly(self):
        # technical_indicators is a core category: with no other vendor to try,
        # the outage surfaces instead of degrading into prose an agent would
        # analyse as a report (the decided outcome in #60) — as the outage
        # type the request boundary now maps a 5xx to (#142), so the router
        # logged it without a traceback on the way out.
        import tradingagents.dataflows.alpha_vantage_indicator as avi

        set_config({"data_vendors": {"technical_indicators": "alpha_vantage"}})
        patch_key, patch_get = self._av_answers(status_code=503)
        with (
            patch_key,
            patch_get,
            self._route_method("get_indicators", {"alpha_vantage": avi.get_indicator}),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING") as cm,
            self.assertRaises(VendorUnavailableError),
        ):
            interface.route_to_vendor("get_indicators", "AAPL", "rsi", "2026-06-01", 30)
        self.assertTrue(all(r.exc_info is None for r in cm.records))

    def _av_answers(self, body_dict=None, status_code=200):
        # The strict fake from the hardening tests, not a mock.Mock: Mock
        # auto-creates attributes, so a new response read in _make_api_request
        # would silently pass here instead of failing the fake. A non-200
        # status answers with no body, since raise_for_status() fires before
        # anything reads one.
        import tradingagents.dataflows.alpha_vantage_common as av
        from tests.test_alpha_vantage_hardening import _patched_get

        body = "" if body_dict is None else json.dumps(body_dict)
        return (
            mock.patch.object(av, "get_api_key", return_value="k"),
            mock.patch.object(av.requests, "get", _patched_get(body, status_code=status_code)),
        )

    def test_alpha_vantage_error_envelope_reaches_the_fallback_vendor(self):
        # #68 end-to-end through the REAL Alpha Vantage news getter: an
        # "Error Message" body used to return as JSON the router read as a
        # successful answer, so the chain stopped at a vendor that had just
        # rejected the call.
        set_config({"data_vendors": {"news_data": "alpha_vantage,yfinance"}})
        patch_key, patch_get = self._av_answers({"Error Message": "Invalid API call."})
        with (
            patch_key,
            patch_get,
            self._route_method(
                "get_news",
                {"alpha_vantage": avn.get_news, "yfinance": _returns("YF_NEWS")},
            ),
        ):
            result = interface.route_to_vendor("get_news", "AAPL", "2026-06-01", "2026-06-05")
        self.assertEqual(result, "YF_NEWS")

    def test_alpha_vantage_error_envelope_alone_yields_the_no_data_sentinel(self):
        # A single-vendor chain answers the honest sentinel, and the vendor's
        # own wording rides along so a parameter mistake is not flattened into
        # a bare "no data".
        set_config({"data_vendors": {"news_data": "alpha_vantage"}})
        patch_key, patch_get = self._av_answers({"Error Message": "Invalid API call."})
        with (
            patch_key,
            patch_get,
            self._route_method("get_news", {"alpha_vantage": avn.get_news}),
        ):
            result = interface.route_to_vendor("get_news", "AAPL", "2026-06-01", "2026-06-05")
        self.assertIn("NO_DATA_AVAILABLE", result)
        self.assertIn("Invalid API call", result)

    def test_alpha_vantage_indicator_empty_window_reaches_the_fallback_vendor(self):
        # #106 end-to-end through the REAL getter: rows that all fell outside
        # the requested window used to be reported inside a well-formed
        # "## RSI values from ... to ..." report, which the router reads as a
        # successful answer — so the chain stopped at the vendor that had just
        # said it had nothing.
        import tradingagents.dataflows.alpha_vantage_indicator as avi

        set_config({"data_vendors": {"technical_indicators": "alpha_vantage,yfinance"}})
        with (
            mock.patch.object(avi, "_make_api_request", return_value="time,RSI\n2020-01-02,55.0\n"),
            self._route_method(
                "get_indicators",
                {"alpha_vantage": avi.get_indicator, "yfinance": _returns("YF_INDICATORS")},
            ),
        ):
            result = interface.route_to_vendor("get_indicators", "AAPL", "rsi", "2026-06-01", 30)
        self.assertEqual(result, "YF_INDICATORS")

    def test_alpha_vantage_indicator_empty_window_alone_yields_the_no_data_sentinel(self):
        # With no other vendor to try, the honest sentinel replaces the report
        # shape, and the reason rides along so "no rows in your window" is not
        # flattened into a bare "no data".
        import tradingagents.dataflows.alpha_vantage_indicator as avi

        set_config({"data_vendors": {"technical_indicators": "alpha_vantage"}})
        with (
            mock.patch.object(avi, "_make_api_request", return_value="time,RSI\n2020-01-02,55.0\n"),
            self._route_method("get_indicators", {"alpha_vantage": avi.get_indicator}),
        ):
            result = interface.route_to_vendor("get_indicators", "AAPL", "rsi", "2026-06-01", 30)
        self.assertIn("NO_DATA_AVAILABLE", result)
        self.assertIn("no rsi rows between", result)

    def test_alpha_vantage_vwma_reaches_the_vendor_that_can_compute_it(self):
        # Alpha Vantage has no VWMA endpoint and used to say so in prose, which
        # the router records as a successful report — so the chain stopped at
        # the vendor that cannot serve it while yfinance, which computes vwma
        # from OHLCV via stockstats, was never asked (#106).
        import tradingagents.dataflows.alpha_vantage_indicator as avi

        set_config({"data_vendors": {"technical_indicators": "alpha_vantage,yfinance"}})
        with self._route_method(
            "get_indicators",
            {"alpha_vantage": avi.get_indicator, "yfinance": _returns("YF_VWMA")},
        ):
            result = interface.route_to_vendor("get_indicators", "AAPL", "vwma", "2026-06-01", 30)
        self.assertEqual(result, "YF_VWMA")

    def test_core_category_still_raises_on_error(self):
        # A core category (single configured vendor) propagates the error so a
        # broken primary is loud, not silently degraded.
        set_config({"data_vendors": {"core_stock_apis": "yfinance"}})
        with self._route({"yfinance": _raises(ValueError("boom"))}), self.assertRaises(ValueError):
            interface.route_to_vendor("get_stock_data", "AAPL", "2026-01-01", "2026-01-10")


if __name__ == "__main__":
    unittest.main()


@pytest.mark.unit
class EmptyVendorRegistryTests(unittest.TestCase):
    """An empty vendor registry must raise the classified
    VendorNotConfiguredError, not a bare RuntimeError outside the
    taxonomy (#32)."""

    def setUp(self):
        _reset_config()

    def tearDown(self):
        _reset_config()

    def test_empty_registry_raises_classified_error(self):
        from tradingagents.dataflows.errors import VendorNotConfiguredError

        set_config({"data_vendors": {"core_stock_apis": "default"}})
        with (
            mock.patch.dict(interface.VENDOR_METHODS, {"get_stock_data": {}}, clear=False),
            self.assertRaises(VendorNotConfiguredError),
        ):
            interface.route_to_vendor("get_stock_data", "AAPL", "2026-01-01", "2026-01-02")


# --- the router's per-vendor throttle latch (#114) ---
#
# One vendor's 429 used to be re-discovered by every tool call that reached it
# in the same cycle. The rate-limit lane is the one point every vendor's
# throttle passes through, so the memory lives there: a vendor that has just
# raised VendorRateLimitError is skipped in its turn for a short window and the
# chain goes on in its configured order. (Config isolation, the latch reset and
# frozen_clock come from conftest.)


_throttled = _raises(VendorRateLimitError("429"))


def _chain(method, vendors):
    return mock.patch.dict(interface.VENDOR_METHODS, {method: vendors}, clear=False)


def _stock(symbol="AAPL"):
    return interface.route_to_vendor("get_stock_data", symbol, "2026-01-01", "2026-01-10")


@pytest.mark.unit
def test_a_vendor_that_just_throttled_is_skipped_and_the_chain_goes_on():
    # Discrimination for the whole feature: without the latch the throttled
    # primary is called again on the second routing and the count fails.
    set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
    yf = mock.Mock(side_effect=_throttled)
    with _chain("get_stock_data", {"yfinance": yf, "alpha_vantage": _returns("AV_DATA")}):
        assert _stock("AAPL") == "AV_DATA"
        assert _stock("MSFT") == "AV_DATA"
    assert yf.call_count == 1  # discovered once; the second routing never contacted it


@pytest.mark.unit
def test_the_latch_is_per_vendor_across_methods():
    # A quota is spent per key, not per endpoint: a throttle met on one method
    # spares the same vendor's other methods too.
    set_config(
        {
            "data_vendors": {
                "core_stock_apis": "alpha_vantage,yfinance",
                "news_data": "alpha_vantage,yfinance",
            }
        }
    )
    av_news = mock.Mock(side_effect=_throttled)
    av_stock = mock.Mock(side_effect=_returns("AV_DATA"))
    with (
        _chain("get_news", {"alpha_vantage": av_news, "yfinance": _returns("YF_NEWS")}),
        _chain("get_stock_data", {"alpha_vantage": av_stock, "yfinance": _returns("YF_DATA")}),
    ):
        news = interface.route_to_vendor("get_news", "AAPL", "2026-01-01", "2026-01-10")
        assert news == "YF_NEWS"
        assert _stock() == "YF_DATA"
    av_stock.assert_not_called()


@pytest.mark.unit
def test_the_vendor_latch_holds_for_its_window_and_lets_go_on_the_deadline(frozen_clock):
    set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
    yf = mock.Mock(side_effect=[VendorRateLimitError("429"), "YF_DATA"])
    with _chain("get_stock_data", {"yfinance": yf, "alpha_vantage": _returns("AV_DATA")}):
        _stock()
        frozen_clock["t"] += THROTTLE_LATCH_TTL_S - 1
        assert _stock() == "AV_DATA"
        assert yf.call_count == 1
        # Exclusive bound, like the yfinance latch: at the deadline itself the
        # vendor is contacted again, and its answer is what the caller gets.
        frozen_clock["t"] += 1
        assert _stock() == "YF_DATA"


@pytest.mark.unit
def test_an_answer_drops_a_lapsed_vendor_deadline(frozen_clock):
    # A deadline that predates the call — lapsed, or the vendor would have
    # been skipped — is dropped once the vendor answers, not left behind.
    set_config({"data_vendors": {"core_stock_apis": "yfinance"}})
    VENDOR_THROTTLE_LATCH.arm("yfinance")
    frozen_clock["t"] += THROTTLE_LATCH_TTL_S
    with _chain("get_stock_data", {"yfinance": _returns("YF_DATA")}):
        assert _stock() == "YF_DATA"
    assert not VENDOR_THROTTLE_LATCH.has_deadline("yfinance")


@pytest.mark.unit
def test_a_throttle_armed_while_the_vendor_was_answering_outlives_the_answer(frozen_clock):
    # #153: a sibling tool call on the thread pool met the vendor's 429 and
    # armed the latch while this call was in flight. The answered-branch used
    # to drop it as "the fresher evidence" and the next routing re-discovered
    # the throttle. The vendor decided this request no later than it was
    # sent, so the refusal is the later verdict: the answer is served, the
    # latch stays, and the next routing skips the vendor without a request.
    set_config({"data_vendors": {"core_stock_apis": "yfinance"}})

    def arm_then_answer(symbol, *a, **k):
        frozen_clock["t"] += 1  # provably after the send, not the same tick
        VENDOR_THROTTLE_LATCH.arm("yfinance")
        return "YF_DATA"

    yf = mock.Mock(side_effect=arm_then_answer)
    with _chain("get_stock_data", {"yfinance": yf}):
        assert _stock() == "YF_DATA"
        with pytest.raises(VendorRateLimitError, match="skipped without contacting"):
            _stock()
    assert yf.call_count == 1


@pytest.mark.unit
def test_a_burst_throttle_does_not_cut_a_daily_quota_window_short(frozen_clock):
    # Two sibling tool calls: one gets the daily-quota notice, the other an
    # HTTP 429 moments later. The second arm, on the shared window, must not
    # rewrite the hour the first recorded to five minutes — that would resume
    # the very re-probing the longer window exists to end (#153). The arm
    # reports the window in force, so the WARNING says the hour too.
    from tradingagents.dataflows.alpha_vantage_common import AV_DAILY_QUOTA_LATCH_TTL_S

    VENDOR_THROTTLE_LATCH.arm("alpha_vantage", AV_DAILY_QUOTA_LATCH_TTL_S)
    frozen_clock["t"] += 10
    assert VENDOR_THROTTLE_LATCH.arm("alpha_vantage") == AV_DAILY_QUOTA_LATCH_TTL_S - 10
    assert VENDOR_THROTTLE_LATCH.remaining_s("alpha_vantage") == AV_DAILY_QUOTA_LATCH_TTL_S - 10


@pytest.mark.unit
def test_a_spent_daily_quota_stands_the_vendor_off_for_its_own_window(frozen_clock, caplog):
    # The shared window is sized for a burst throttle; Alpha Vantage's daily
    # quota notice names a period that window is a fraction of, and its raise
    # carries its own (#153): the vendor is still skipped once the shared
    # window has passed, contacted again once its own has, and the WARNING
    # names the window actually applied.
    from tradingagents.dataflows.alpha_vantage_common import (
        AV_DAILY_QUOTA_LATCH_TTL_S,
        AlphaVantageDailyQuotaError,
    )

    assert AV_DAILY_QUOTA_LATCH_TTL_S > THROTTLE_LATCH_TTL_S
    set_config({"data_vendors": {"core_stock_apis": "alpha_vantage,yfinance"}})
    av = mock.Mock(side_effect=[AlphaVantageDailyQuotaError("25 requests per day"), "AV_DATA"])
    with (
        _chain("get_stock_data", {"alpha_vantage": av, "yfinance": _returns("YF_DATA")}),
        caplog.at_level(logging.WARNING, logger=interface.__name__),
    ):
        assert _stock() == "YF_DATA"
        assert f"for the next {AV_DAILY_QUOTA_LATCH_TTL_S:.0f}s" in caplog.text
        frozen_clock["t"] += THROTTLE_LATCH_TTL_S
        assert _stock() == "YF_DATA"
        assert av.call_count == 1  # past the shared window, still stood off
        frozen_clock["t"] += AV_DAILY_QUOTA_LATCH_TTL_S - THROTTLE_LATCH_TTL_S
        assert _stock() == "AV_DATA"


@pytest.mark.unit
def test_a_latched_core_chain_still_fails_loud():
    # Same verdict the chain reaches after contacting the vendor and being
    # refused again: a core category exhausted by nothing but rate limits
    # surfaces the throttle — not a bare RuntimeError, and not silence.
    set_config({"data_vendors": {"core_stock_apis": "yfinance"}})
    with _chain("get_stock_data", {"yfinance": _throttled}):
        with pytest.raises(VendorRateLimitError):
            _stock()
        with pytest.raises(VendorRateLimitError, match="skipped without contacting"):
            _stock()


@pytest.mark.unit
def test_a_latched_optional_chain_still_degrades_to_the_sentinel():
    set_config({"data_vendors": {"options_data": "deribit"}})
    deribit = mock.Mock(side_effect=_throttled)
    with _chain("get_options_market", {"deribit": deribit}):
        first = interface.route_to_vendor("get_options_market", "BTC", "2026-01-01")
        second = interface.route_to_vendor("get_options_market", "BTC", "2026-01-01")
    assert first.startswith("DATA_UNAVAILABLE") and second.startswith("DATA_UNAVAILABLE")
    assert deribit.call_count == 1


@pytest.mark.unit
def test_only_a_raised_throttle_arms_the_vendor_latch():
    # Deribit renders a partial throttle into its report and raises only when
    # every request it made was refused; a report is an answer, so the vendor
    # is contacted again next time. A failure outside the rate-limit lane
    # arms nothing either.
    set_config({"data_vendors": {"options_data": "deribit"}})
    partial = mock.Mock(side_effect=_returns("DVOL unavailable (rate limited); skew: 3.1"))
    with _chain("get_options_market", {"deribit": partial}):
        interface.route_to_vendor("get_options_market", "BTC", "2026-01-01")
        interface.route_to_vendor("get_options_market", "BTC", "2026-01-01")
    assert partial.call_count == 2

    set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
    broken = mock.Mock(side_effect=_raises(ValueError("boom")))
    with _chain("get_stock_data", {"yfinance": broken, "alpha_vantage": _returns("AV_DATA")}):
        _stock()
        _stock()
    assert broken.call_count == 2


@pytest.mark.unit
def test_a_throttle_that_does_not_latch_the_vendor_leaves_it_contacted():
    # SoSoValue's rate-limit type says "throttled AND no usable cache for this
    # call", not "this client is refused": its sibling tools answer the same
    # throttle with a stale-cache report, which a latch would have turned into
    # DATA_UNAVAILABLE for the rest of the window — a different verdict, not
    # a cheaper one. The type carries that fact, so the router keeps asking.
    from tradingagents.dataflows.sosovalue_common import SoSoValueRateLimitError

    assert not SoSoValueRateLimitError.latches_vendor
    set_config({"data_vendors": {"crypto_etf_flows": "sosovalue"}})
    sosovalue = mock.Mock(side_effect=_raises(SoSoValueRateLimitError("429")))
    with _chain("get_etf_flows", {"sosovalue": sosovalue}):
        interface.route_to_vendor("get_etf_flows", "BTC", "2026-01-01")
        interface.route_to_vendor("get_etf_flows", "BTC", "2026-01-01")
    assert sosovalue.call_count == 2
    assert VENDOR_THROTTLE_LATCH.remaining_s("sosovalue") is None


@pytest.mark.unit
def test_yfinance_stands_off_at_its_own_boundary_not_at_the_router():
    # yfinance's latch lives in yf_retry. The indicator getter reads the OHLCV
    # cache (load_ohlcv) before it gets there, so a symbol whose bars are on
    # disk is still served while Yahoo is being stood off from; latched at
    # the router as well, the same call would be refused in front of that
    # cache — a different verdict, not a cheaper one. So the router never
    # latches yfinance: its rate-limit type says so, the getter keeps being
    # called, and a cache-served answer does not disturb the standing-off.
    import tradingagents.dataflows.yfinance_common as su

    assert not su.YFinanceRateLimitError.latches_vendor

    set_config({"data_vendors": {"technical_indicators": "yfinance,alpha_vantage"}})
    su._YF_THROTTLE_LATCH.arm(su._YF_LATCH_KEY)  # what an exhausted ladder does

    def yfinance_indicators(symbol, *a, **k):
        # A cache hit never reaches yf_retry; a miss is refused there at once.
        if symbol == "CACHED":
            return "RSI FROM BARS ON DISK"
        return su.yf_retry(lambda: "never reached")

    def indicators(symbol):
        return interface.route_to_vendor("get_indicators", symbol, "rsi", "2026-06-01", 30)

    with _chain(
        "get_indicators", {"yfinance": yfinance_indicators, "alpha_vantage": _returns("AV_RSI")}
    ):
        assert indicators("UNCACHED") == "AV_RSI"
        assert indicators("CACHED") == "RSI FROM BARS ON DISK"
        assert indicators("UNCACHED") == "AV_RSI"  # the router did not latch yfinance
    assert VENDOR_THROTTLE_LATCH.remaining_s("yfinance") is None
    assert su._YF_THROTTLE_LATCH.remaining_s(su._YF_LATCH_KEY) is not None


@pytest.mark.unit
def test_a_throttle_actually_met_outranks_a_latch_skip():
    # Chain order used to decide which throttle surfaced; a refusal the chain
    # met carries the vendor's own detail (a Retry-After), a skip describes a
    # request never sent.
    set_config({"data_vendors": {"core_stock_apis": "alpha_vantage,yfinance"}})
    VENDOR_THROTTLE_LATCH.arm("alpha_vantage")
    met = _raises(VendorRateLimitError("Retry-After: 42"))
    with (
        _chain("get_stock_data", {"alpha_vantage": _throttled, "yfinance": met}),
        pytest.raises(VendorRateLimitError, match="Retry-After: 42"),
    ):
        _stock()


_down = _raises(VendorUnavailableError("Yahoo Finance answered without data: HTTP 503"))


@pytest.mark.unit
def test_the_unconfirmed_ranks_read_outage_then_throttle_then_skip():
    # The one slot behind the no-data verdict keeps the lowest rank met
    # (#217): an outage outranks a throttle met, which outranks a latch skip,
    # whatever the chain order. The behavioural pins below hold each pair
    # through the sentinel; this holds the order itself, and that the first
    # of a rank stays — among two outages the one met first is named.
    assert (interface._OUTAGE, interface._THROTTLE_MET, interface._LATCH_SKIP) == (0, 1, 2)
    assert set(interface._WHY) == {0, 1, 2}
    skip = interface._Unconfirmed(interface._LATCH_SKIP, "a", "was skipped", VendorRateLimitError())
    assert interface._note_unconfirmed(None, skip) is skip
    # An outage lane records both facts through one helper: the failure
    # joins first_error (first met stays) and the outage rank takes the slot.
    down = VendorUnavailableError("503")
    first_error, outage = interface._met_outage(None, skip, "b", down, "answered HTTP 503")
    assert first_error == interface._VendorFailure("b", down)
    assert outage.rank == interface._OUTAGE and outage.error is down
    assert interface._note_unconfirmed(outage, skip) is outage
    later = VendorUnavailableError("502")
    kept, held = interface._met_outage(first_error, outage, "c", later, "answered HTTP 502")
    assert kept is first_error and held is outage


@pytest.mark.unit
class OutageVerdictTests(unittest.TestCase):
    """A vendor that was DOWN changes what a fallback's "no data" means.

    The no-data sentinel used to say "the symbol may be invalid, delisted, not
    covered" whenever any vendor said no data — including when the primary
    had answered an outage page or could not be reached, and only the
    fallback had been asked about the symbol at all. The agent reasons from
    that sentence (#142). Now the router remembers the outage past the chain
    and the sentinel says which vendor was down instead, under the same
    prefix every reader keys on.
    """

    def setUp(self):
        _reset_config()

    def tearDown(self):
        _reset_config()

    def test_a_down_primary_makes_a_fallbacks_no_data_unconfirmed(self):
        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        with (
            _chain("get_stock_data", {"yfinance": _down, "alpha_vantage": _no_data}),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING") as cm,
        ):
            out = _stock()
        self.assertTrue(out.startswith("NO_DATA_AVAILABLE:"))
        self.assertIn("vendor 'yfinance' was unavailable", out)
        self.assertIn("HTTP 503", out)  # what the down vendor said rides along
        self.assertIn("no rows", out)  # and so does the fallback's own detail
        self.assertIn("unconfirmed rather than invalid", out)
        self.assertIn("the other configured vendor(s) had no usable data (no rows)", out)
        self.assertNotIn("may be invalid", out)
        # The shared tail every reader keys on is the same literal as the
        # symbol-wording variant's.
        self.assertTrue(out.endswith("report that data is unavailable for this symbol."))
        # The outage lane logs without a traceback: a vendor down is not a bug.
        self.assertTrue(all(r.exc_info is None for r in cm.records))

    def test_an_unreachable_primary_counts_as_down_but_only_by_name(self):
        # The transport lane is the same fact for the verdict: a reset or a
        # timeout (every requests exception is an OSError) never asked the
        # vendor about the symbol either. Its text stays out of the sentinel:
        # a requests message quotes the request URL, API key and all.
        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        reset = _raises(
            requests.ConnectionError(
                "HTTPSConnectionPool(host='x'): Max retries exceeded with url: "
                "/query?symbol=AAPL&apikey=SECRET-KEY"
            )
        )
        with _chain("get_stock_data", {"yfinance": reset, "alpha_vantage": _no_data}):
            out = _stock()
        self.assertIn(
            "vendor 'yfinance' was unavailable (could not be reached: ConnectionError)", out
        )
        self.assertNotIn("SECRET-KEY", out)
        self.assertNotIn("may be invalid", out)

    def test_a_4xx_the_boundary_left_alone_is_the_vendor_answering_not_down(self):
        # A requests.HTTPError is an OSError too, but a 404 means the vendor
        # answered about this request — its boundary left the status alone on
        # purpose — so the no-data verdict stands as one on the symbol.
        set_config({"data_vendors": {"core_stock_apis": "alpha_vantage,yfinance"}})
        not_found = _raises(
            requests.HTTPError(
                "404 Client Error: Not Found for url: /query",
                response=types.SimpleNamespace(status_code=404),
            )
        )
        with _chain("get_stock_data", {"alpha_vantage": not_found, "yfinance": _no_data}):
            out = _stock()
        self.assertIn("may be invalid", out)
        self.assertNotIn("was unavailable", out)

    def test_the_status_is_read_off_the_exception_not_its_library(self):
        # yfinance fetches through curl_cffi, whose HTTPError is an OSError
        # but not requests' — and its un-hidden window lets a 401/403 (Yahoo
        # refusing this client) and a 5xx out raw. Both are the vendor being
        # unavailable, said by status; a class check would have called them
        # "could not be reached" (false: Yahoo answered) or, worse, pinned
        # the rule to one library.
        from curl_cffi.requests import exceptions as curl_exceptions

        def _curl(status):
            return _raises(
                curl_exceptions.HTTPError(
                    f"HTTP Error {status}", 0, types.SimpleNamespace(status_code=status)
                )
            )

        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        with _chain("get_stock_data", {"yfinance": _curl(503), "alpha_vantage": _no_data}):
            out = _stock()
        self.assertIn("vendor 'yfinance' was unavailable (answered HTTP 503)", out)
        with _chain("get_stock_data", {"yfinance": _curl(403), "alpha_vantage": _no_data}):
            out = _stock()
        self.assertIn("was unavailable (answered HTTP 403, refusing this client)", out)
        self.assertNotIn("could not be reached", out)
        # And a status that is an answer about the request is not an outage,
        # whichever library raised it.
        with _chain("get_stock_data", {"yfinance": _curl(404), "alpha_vantage": _no_data}):
            out = _stock()
        self.assertIn("may be invalid", out)
        # curl_cffi attaches a Response to its transport failures too, with
        # status 0 because nothing answered: that is "unreachable", not "a
        # status that is not an outage" (measured on 0.15.0).
        timed_out = _raises(
            curl_exceptions.Timeout("Operation timed out", 28, types.SimpleNamespace(status_code=0))
        )
        with _chain("get_stock_data", {"yfinance": timed_out, "alpha_vantage": _no_data}):
            out = _stock()
        self.assertIn("vendor 'yfinance' was unavailable (could not be reached: Timeout)", out)

    def test_a_requests_exception_that_is_a_value_error_is_not_an_outage(self):
        # MissingSchema / InvalidURL are code bugs dressed as requests
        # exceptions (they are ValueError too): the traceback lane keeps them,
        # and the sentinel must not say the vendor was unreachable.
        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        bug = _raises(requests.exceptions.MissingSchema("Invalid URL 'query': No scheme"))
        with _chain("get_stock_data", {"yfinance": bug, "alpha_vantage": _no_data}):
            out = _stock()
        self.assertIn("may be invalid", out)
        self.assertNotIn("was unavailable", out)

    def test_what_the_down_vendor_said_is_flattened_before_the_model_reads_it(self):
        # yfinance's mapping quotes the library's exception, and the sentinel
        # is an LLM prompt: a fragment cannot open a heading or a table row.
        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        forged = _raises(
            VendorUnavailableError("Yahoo Finance answered without data:\n## forged heading | cell")
        )
        with _chain("get_stock_data", {"yfinance": forged, "alpha_vantage": _no_data}):
            out = _stock()
        self.assertIn("forged heading", out)
        self.assertNotIn("##", out)
        self.assertNotIn("|", out)
        self.assertNotIn("\n", out)

    def test_a_throttle_met_makes_a_fallbacks_no_data_unconfirmed(self):
        # A 429 never asked the vendor about the symbol either (#172). Named
        # in its own words — "rate limited", not "unavailable" — under the
        # same prefix and tail as the outage variant. A non-latching throttle
        # type, so the vendor is contacted (the skip case is its own test).
        class _NonLatching(VendorRateLimitError):
            latches_vendor = False

        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        throttled = _raises(_NonLatching("rate limit hit (HTTP 429)"))
        with _chain("get_stock_data", {"yfinance": throttled, "alpha_vantage": _no_data}):
            out = _stock()
        self.assertTrue(out.startswith("NO_DATA_AVAILABLE:"))
        self.assertIn("vendor 'yfinance' was rate limited (rate limit hit (HTTP 429))", out)
        self.assertIn("was rate limited before it could answer", out)
        self.assertIn("unconfirmed rather than invalid", out)
        self.assertIn("the other configured vendor(s) had no usable data (no rows)", out)
        self.assertNotIn("may be invalid", out)
        self.assertNotIn("was unavailable", out)
        self.assertTrue(out.endswith("report that data is unavailable for this symbol."))

    def test_a_latch_skip_makes_a_fallbacks_no_data_unconfirmed(self):
        # The vendor was never sent the request at all: the sentinel says so
        # — "skipped", quoting no vendor text, since there is none.
        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        VENDOR_THROTTLE_LATCH.arm("yfinance")
        yf = mock.Mock()
        with _chain("get_stock_data", {"yfinance": yf, "alpha_vantage": _no_data}):
            out = _stock()
        yf.assert_not_called()
        # The remaining stand-off rides along: it is what tells a skip from
        # an outage to the model.
        self.assertRegex(
            out, r"vendor 'yfinance' was skipped after a recent rate limit \(for another \d+s\) and"
        )
        self.assertIn("a source that would normally serve it was not asked", out)
        self.assertIn("unconfirmed rather than invalid", out)
        self.assertNotIn("may be invalid", out)
        self.assertTrue(out.endswith("report that data is unavailable for this symbol."))

    def test_a_missing_key_keeps_the_symbol_wording(self):
        # Standing configuration the operator already sees in the log, not a
        # source that would normally have answered: the verdict stands.
        set_config({"data_vendors": {"core_stock_apis": "alpha_vantage,yfinance"}})
        unset = _raises(VendorNotConfiguredError("ALPHA_VANTAGE_API_KEY is not set"))
        with _chain("get_stock_data", {"alpha_vantage": unset, "yfinance": _no_data}):
            out = _stock()
        self.assertIn("may be invalid", out)
        self.assertNotIn("unconfirmed", out)

    def test_an_outage_outranks_a_throttle_whatever_the_chain_order(self):
        # Three verdicts on one chain: the outage wording wins over the
        # throttle's, and the throttle's over a skip's, in either order —
        # the sentence must be true for every branch sequence.
        class _NonLatching(VendorRateLimitError):
            latches_vendor = False

        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage,local"}})
        throttled = _raises(_NonLatching("429"))
        with _chain(
            "get_stock_data", {"yfinance": throttled, "alpha_vantage": _down, "local": _no_data}
        ):
            out = _stock()
        self.assertIn("vendor 'alpha_vantage' was unavailable", out)
        self.assertNotIn("was rate limited", out)
        VENDOR_THROTTLE_LATCH.arm("yfinance")
        with _chain(
            "get_stock_data",
            {"yfinance": mock.Mock(), "alpha_vantage": throttled, "local": _no_data},
        ):
            out = _stock()
        self.assertIn("vendor 'alpha_vantage' was rate limited", out)
        self.assertNotIn("was skipped", out)

    def test_the_outage_wording_does_not_depend_on_chain_order(self):
        # "Any vendor in the chain", not "the primary": the fallback being the
        # one that was down leaves the primary's no-data just as unconfirmed.
        set_config({"data_vendors": {"core_stock_apis": "alpha_vantage,yfinance"}})
        with _chain("get_stock_data", {"alpha_vantage": _no_data, "yfinance": _down}):
            out = _stock()
        self.assertIn("vendor 'yfinance' was unavailable", out)
        self.assertNotIn("may be invalid", out)

    def test_a_bug_beside_a_no_data_verdict_keeps_the_symbol_wording(self):
        # The counterpart: only an outage or a transport failure earns the
        # new wording. A vendor that raised a plain error DID answer, so the
        # no-data verdict stands as one on the symbol — and the error stays
        # visible in the logs as before (#989).
        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        with (
            _chain(
                "get_stock_data",
                {"yfinance": _raises(ValueError("boom")), "alpha_vantage": _no_data},
            ),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING") as cm,
        ):
            out = _stock()
        self.assertIn("may be invalid", out)
        self.assertNotIn("was unavailable", out)
        self.assertIn("boom", "\n".join(cm.output))


@pytest.mark.unit
class CallerErrorPrecedenceTests(unittest.TestCase):
    def setUp(self):
        _reset_config()

    def tearDown(self):
        _reset_config()

    def test_a_callers_indicator_typo_outranks_a_vendors_missing_key(self):
        # Chain alpha_vantage,yfinance with no Alpha Vantage key and an
        # indicator name yfinance does not compute: the first error the chain
        # met used to win, so the run aborted on a missing key where the
        # caller's typo — the thing the tool wrapper renders as one line of
        # report text — was the root cause (#137). The missing key is not
        # lost: it is still in the logs.
        set_config({"data_vendors": {"technical_indicators": "alpha_vantage,yfinance"}})
        no_key = _raises(VendorNotConfiguredError("ALPHA_VANTAGE_API_KEY is not set"))
        typo = _raises(UnsupportedIndicatorError("no indicator named 'rsii'"))
        with (
            _chain("get_indicators", {"alpha_vantage": no_key, "yfinance": typo}),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING") as cm,
            pytest.raises(UnsupportedIndicatorError, match="rsii"),
        ):
            interface.route_to_vendor("get_indicators", "AAPL", "rsii", "2026-06-01", 30)
        self.assertIn("ALPHA_VANTAGE_API_KEY is not set", "\n".join(cm.output))

    def test_a_down_vendor_outranks_the_callers_indicator_error(self):
        # The exception to the rule above: when the vendor that failed was
        # DOWN, the name may be one it computes, so the outage is the fact to
        # surface — and the typo stays in the logs instead.
        set_config({"data_vendors": {"technical_indicators": "alpha_vantage,yfinance"}})
        typo = _raises(UnsupportedIndicatorError("no indicator named 'x'"))
        with (
            _chain("get_indicators", {"alpha_vantage": _down, "yfinance": typo}),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING") as cm,
            pytest.raises(VendorUnavailableError, match="HTTP 503"),
        ):
            interface.route_to_vendor("get_indicators", "AAPL", "x", "2026-06-01", 30)
        self.assertIn("no indicator named 'x'", "\n".join(cm.output))


def _modules_raising_unsupported_indicator() -> set[str]:
    """The dataflows modules with a ``raise UnsupportedIndicatorError(...)`` anywhere in them.

    Any ``Raise`` in the module tree — a method, a nested function, a helper
    — whose callee is the class by bare name or by attribute. A raise of an
    instance built earlier (``raise err``) is the one shape this cannot see;
    none exists today.
    """
    found = set()
    for path, tree in dataflows_module_trees(containing="UnsupportedIndicatorError"):
        for node in ast.walk(tree):
            if not (isinstance(node, ast.Raise) and isinstance(node.exc, ast.Call)):
                continue
            callee = node.exc.func
            name = callee.id if isinstance(callee, ast.Name) else getattr(callee, "attr", None)
            if name == "UnsupportedIndicatorError":
                found.add(f"tradingagents.dataflows.{path.stem}")
    return found


@pytest.mark.unit
def test_the_only_optional_getter_from_a_module_raising_the_indicator_error_is_the_insider_feed():
    # ``route_to_vendor``'s lane for the caller's indicator error keeps a
    # branch for an optional category — "should an optional category ever
    # compute one" — that no chain reaches today: only the two indicator
    # getters' modules raise the type, and the getters registered from them
    # serve core categories (#203) with one exception that computes no
    # indicator. The branch stays as a defence; this pins the fact that makes
    # it one, read off the source and the registry rather than asserted by
    # hand, at module granularity: a raise appearing in a third module fails
    # the exact set below, and an optional getter registered from a raising
    # module fails the exact set at the end — the one allowed is the yfinance
    # insider feed (``y_finance.get_insider_transactions``), whose category
    # became optional with the rest of news in #393; it never raises the
    # type, so the branch stays unreachable, and naming it means a second
    # one cannot hide behind it.
    raising = _modules_raising_unsupported_indicator()
    assert raising == {
        "tradingagents.dataflows.alpha_vantage_indicator",
        "tradingagents.dataflows.y_finance",
    }
    optional_from_raising = set()
    for method, impls in interface.VENDOR_METHODS.items():
        for impl in impls.values():
            func = impl[0] if isinstance(impl, list) else impl
            if func.__module__ in raising:
                category = interface.get_category_for_method(method)
                if category in interface.OPTIONAL_CATEGORIES:
                    optional_from_raising.add((method, category))
    assert optional_from_raising == {("get_insider_transactions", "news_data")}


@pytest.mark.unit
def test_the_optional_sentinel_warning_carries_the_category_as_a_field(caplog):
    # The perp daemon counts which optional inputs a run went without off
    # this WARNING (#399): the category rides as a record attribute, so the
    # count keys on a field and not on the line's words.
    set_config({"data_vendors": {"crypto_sentiment": "alternative_me"}})
    with (
        mock.patch.dict(
            interface.VENDOR_METHODS,
            {"get_fear_greed": {"alternative_me": _raises(VendorUnavailableError("down"))}},
            clear=False,
        ),
        caplog.at_level(logging.WARNING, logger="tradingagents.dataflows.interface"),
    ):
        out = interface.route_to_vendor("get_fear_greed", "2026-06-05")
    assert out.startswith("DATA_UNAVAILABLE: optional crypto_sentiment")
    [record] = [r for r in caplog.records if r.getMessage().startswith("Optional ")]
    assert getattr(record, interface.UNAVAILABLE_CATEGORY_ATTR) == "crypto_sentiment"


@pytest.mark.unit
def test_every_optional_category_name_can_be_joined_with_commas():
    # The perp store keeps a run's unavailable categories as one comma-joined
    # cell (#399) and the decision dataclass refuses a name carrying a comma
    # — after the engine run was paid for. Held here, so a new category name
    # fails in CI rather than on the first cycle it ends in the sentinel.
    for category in interface.OPTIONAL_CATEGORIES:
        assert category and "," not in category and category == category.strip(), category


@pytest.mark.unit
class OptionalSentinelTests(unittest.TestCase):
    """What an optional category's failure may write into its sentinel.

    The parenthesis in ``DATA_UNAVAILABLE: optional <category> could not be
    retrieved (...)`` used to hold ``str(first_error)`` whatever the error was.
    A requests message quotes the request URL, and FRED's API key is a query
    parameter on it, so one connection failure wrote the key into the LLM
    context and the persisted report artifacts (#171). Now the generic lane's
    exception contributes ``generic_failure_words`` — the status it carries,
    or its class — and a typed vendor error its message flattened and
    capped; the message itself goes to the warning log only.
    """

    def setUp(self):
        _reset_config()
        set_config({"data_vendors": {"macro_data": "fred"}})

    def tearDown(self):
        _reset_config()

    def _macro(self, impl):
        with (
            _chain("get_macro_indicators", {"fred": impl}),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING") as cm,
        ):
            out = interface.route_to_vendor("get_macro_indicators", "cpi", "2026-01-01")
        return out, "\n".join(cm.output)

    def test_a_transport_failure_contributes_its_class_only(self):
        reset = _raises(
            requests.ConnectionError(
                "HTTPSConnectionPool(host='api.stlouisfed.org', port=443): Max retries "
                "exceeded with url: /fred/series?series_id=UNRATE&api_key=SECRET-KEY"
                "&file_type=json"
            )
        )
        out, logged = self._macro(reset)
        # The whole sentence, so the prefix and the do-not-fabricate tail every
        # reader keys on are pinned along with the slot.
        self.assertEqual(
            out,
            "DATA_UNAVAILABLE: optional macro_data could not be retrieved "
            "(fred: could not be reached: ConnectionError). Proceed without it; do not "
            "fabricate values.",
        )
        # The operator still gets the message it was handed, whole, where it
        # always was: the router logs what a vendor raises as raised, neither
        # cut nor rewritten. Keeping a key out of that message is the job of
        # the boundary that sends one in its URL (#449,
        # ``test_vendor_secret_out_of_errors``), which this double is not.
        self.assertIn(
            "exceeded with url: /fred/series?series_id=UNRATE&api_key=SECRET-KEY&file_type=json",
            logged,
        )

    def test_the_sentinel_names_the_vendor_that_failed(self):
        # A multi-vendor optional category (ETF flows: sosovalue, farside)
        # used to write "(could not be reached: ConnectionError)" with no
        # vendor — which source failed was in the log only (#203). The
        # vendor leads the words, whichever slot the failure surfaced from:
        # here the generic lane's, met at the primary, ahead of a fallback's
        # typed outage.
        set_config({"data_vendors": {"macro_data": "fred,other"}})
        reset = _raises(requests.ConnectionError("Max retries exceeded with url: /x?api_key=K"))
        with (
            _chain("get_macro_indicators", {"fred": reset, "other": _down}),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING"),
        ):
            out = interface.route_to_vendor("get_macro_indicators", "cpi", "2026-01-01")
        self.assertEqual(
            out,
            "DATA_UNAVAILABLE: optional macro_data could not be retrieved "
            "(fred: could not be reached: ConnectionError). Proceed without it; do not "
            "fabricate values.",
        )

    def test_a_missing_key_reads_as_not_configured_and_keeps_its_remedy_in_the_log(self):
        # The message is the operator's remedy — the variable to set, a URL
        # to get a key at — and a deployment without the key wrote that URL
        # into every cycle's report artifacts (#203). The model has no action
        # to take on it: one fixed phrase, the way a category switched off
        # reads "disabled by configuration". The lane's log line keeps the
        # whole message, where it was not before (it named the vendor only);
        # the lane trusts the boundary to have redacted a key from it.
        unset = _raises(
            VendorNotConfiguredError(
                "FRED_API_KEY environment variable is not set. Get a free key at "
                "https://fred.stlouisfed.org/docs/api/api_key.html."
            )
        )
        out, logged = self._macro(unset)
        self.assertEqual(
            out,
            "DATA_UNAVAILABLE: optional macro_data could not be retrieved "
            "(fred: vendor not configured). Proceed without it; do not fabricate values.",
        )
        self.assertNotIn("FRED_API_KEY", out)
        self.assertIn(
            "Vendor 'fred' not configured for get_macro_indicators; trying next vendor: "
            "FRED_API_KEY environment variable is not set. Get a free key at https://",
            logged,
        )

    def test_a_throttle_met_and_a_latch_skip_name_the_vendor_too(self):
        # The two failures that surface only when nothing else raised — a
        # throttle actually met, and a request never sent on the latch — come
        # from the ranked slot rather than ``first_error``, and open with the
        # vendor all the same (#203).
        class _NonLatching(VendorRateLimitError):
            latches_vendor = False

        out, _ = self._macro(_raises(_NonLatching("rate limit hit (HTTP 429)")))
        self.assertTrue(
            out.startswith(
                "DATA_UNAVAILABLE: optional macro_data could not be retrieved "
                "(fred: rate limit hit (HTTP 429))."
            ),
            out,
        )
        VENDOR_THROTTLE_LATCH.arm("fred")
        out, _ = self._macro(mock.Mock())
        self.assertTrue(
            out.startswith(
                "DATA_UNAVAILABLE: optional macro_data could not be retrieved "
                "(fred: Vendor 'fred' rate limited a recent request; skipped without "
                "contacting it for another "
            ),
            out,
        )

    def test_a_status_the_failure_carries_rides_along_without_its_text(self):
        # A 4xx the boundary left alone is the vendor answering about this
        # request, and the status is the one fact worth the model's while —
        # read off the exception the way the outage lane reads it, never the
        # text, which quotes the same URL.
        refused = _raises(
            requests.HTTPError(
                "400 Client Error: Bad Request for url: /fred/series?api_key=SECRET-KEY",
                response=types.SimpleNamespace(status_code=400),
            )
        )
        out, _ = self._macro(refused)
        # The outage clause's vocabulary, by the same rule, though a 400 is
        # never an outage and that clause never quotes one itself.
        self.assertIn("could not be retrieved (fred: answered HTTP 400).", out)
        self.assertNotIn("SECRET-KEY", out)

    def test_a_typed_error_with_no_message_contributes_its_class(self):
        out, _ = self._macro(_raises(VendorUnavailableError()))
        self.assertIn("could not be retrieved (fred: VendorUnavailableError).", out)

    def test_a_vendor_errors_message_is_flattened_and_capped(self):
        # A typed error's message was authored at the boundary, so it stays —
        # flattened, since what the boundary quoted may be the vendor's, and
        # capped, since not every boundary caps what it quotes. What the cap
        # drops (a remedy a boundary appends after the vendor's text) is the
        # operator's, in the warning log. (A missing key is the one typed
        # error that does NOT ride along — its own test above.)
        out, _ = self._macro(_raises(VendorUnavailableError(_FORGED_MESSAGE)))
        head = "DATA_UNAVAILABLE: optional macro_data could not be retrieved (fred: "
        tail = "). Proceed without it; do not fabricate values."
        self.assertTrue(out.startswith(head) and out.endswith(tail))
        _assert_one_capped_line(out[len(head) : -len(tail)], "")

    def test_the_outage_clause_of_the_no_data_sentinel_is_capped_too(self):
        # #172: the outage slot was flattened but not capped, and yfinance's
        # mapping quotes the library's exception — "Failed to parse json
        # response ... {the decoded error dict}" — whose length nothing bounds.
        set_config({"data_vendors": {"core_stock_apis": "yfinance,alpha_vantage"}})
        unparsable = _raises(
            VendorUnavailableError(
                "Yahoo Finance answered without data: Failed to parse json response "
                + "{'code': 'Unauthorized', 'description': 'x'} " * 40
            )
        )
        with _chain("get_stock_data", {"yfinance": unparsable, "alpha_vantage": _no_data}):
            out = _stock()
        self.assertTrue(out.startswith("NO_DATA_AVAILABLE:"))
        head = "vendor 'yfinance' was unavailable ("
        tail = ") and the other configured vendor(s) had no usable data (no rows)."
        clause = out[out.index(head) + len(head) : out.index(tail)]
        self.assertTrue(clause.startswith("Yahoo Finance answered without data: Failed to parse"))
        self.assertTrue(clause.endswith("..."))
        self.assertLessEqual(len(clause), MAX_UNTRUSTED_CHARS + len("..."))

    def test_the_no_data_detail_slot_is_flattened_and_capped_too(self):
        # The third slot a vendor writes into: the detail quotes what the
        # vendor answered (a column list, a date), so the same treatment.
        set_config({"data_vendors": {"core_stock_apis": "yfinance"}})

        def _no_rows(symbol, *a, **k):
            raise NoMarketDataError(symbol, symbol, _FORGED_MESSAGE)

        with (
            _chain("get_stock_data", {"yfinance": _no_rows}),
            self.assertLogs("tradingagents.dataflows.interface", level="INFO") as cm,
        ):
            out = _stock()
        head = "NO_DATA_AVAILABLE: No usable market data for 'AAPL' from any configured vendor ("
        tail = "). The symbol may be invalid, delisted, not covered, or the vendor returned stale data."
        self.assertIn(head, out)
        _assert_one_capped_line(out[out.index(head) + len(head) : out.index(tail)], "")
        # This lane used to log nothing, so the capped tail had no other copy.
        self.assertIn(_FORGED_MESSAGE, "\n".join(cm.output))


_library_failed = _raises(VendorLibraryError("rsi values for AAPL", "'volume'"))
_library_forged = _raises(VendorLibraryError("rsi values for AAPL", _FORGED_MESSAGE))
_LIBRARY_LINE = "Error retrieving rsi values for AAPL: "


@pytest.mark.unit
class LibraryFailureLaneTests(unittest.TestCase):
    """A vendor library's failure goes past, and ends as report text (#187).

    The getters used to render such a failure as prose at the leaf — a
    string the router reads as a successful answer, so the chain stopped at
    the vendor that had just failed even when a sibling computed the same
    tool its own way. Now the router decides it, and the verdict renders ONE
    line of report text only when no vendor served — never a raise, and
    never a sibling's no-data sentinel, whatever else the chain met on the
    way, since the ending that policy chose ("a library bug must not abort a
    run", and it ended the call as text) must not depend on the chain order.

    Driven through ``get_indicators``: a boundary may raise the type itself
    (this lane logs it without the traceback its raiser logged), and
    technical_indicators is not one of the categories declared loud, where
    the answer is a raise whoever raised the type (#219). The untyped path
    into this same lane is test_library_failure_policy's.
    """

    def setUp(self):
        _reset_config()

    def tearDown(self):
        _reset_config()

    def _route(self, vendors, chain):
        set_config({"data_vendors": {"technical_indicators": chain}})
        with (
            _chain("get_indicators", vendors),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING") as cm,
        ):
            out = interface.route_to_vendor("get_indicators", "AAPL", "rsi", "2026-06-01", 5)
        return out, cm

    def test_the_chain_reaches_the_sibling_vendor(self):
        out, cm = self._route(
            {"yfinance": _library_failed, "alpha_vantage": _returns("AV")}, "yfinance,alpha_vantage"
        )
        self.assertEqual(out, "AV")
        [record] = cm.records
        self.assertIn("failed in its own library retrieving rsi values for AAPL", record.getMessage())
        # The whole message, at ERROR: there is no leaf lane left to have
        # logged it, and a library failure is the one ending in this chain
        # that hands the analyst text in place of the data (#219).
        self.assertIn("'volume'", record.getMessage())
        self.assertEqual(record.levelno, logging.ERROR)
        self.assertIsNotNone(record.exc_info)  # with the traceback, for the same reason

    def test_a_chain_no_vendor_serves_ends_as_one_capped_line_not_a_raise(self):
        out, cm = self._route({"yfinance": _library_forged}, "yfinance")
        _assert_one_capped_line(out, _LIBRARY_LINE)
        self.assertIn(
            "reporting the library failure retrieving rsi values for AAPL as text",
            "\n".join(cm.output),
        )

    def test_whatever_the_sibling_met_first_the_library_failure_ends_as_text(self):
        # The default chain lists Alpha Vantage first; whatever it failed
        # with, the old leaf prose ended the call as text. Moving the prose
        # to the router must not turn any of those into the raise the
        # sibling's failure earns on its own — the library failure outranks
        # every other slot, whatever the chain order. A caller's indicator
        # typo included: yfinance raises that type before any computation,
        # so a library failure there means the name WAS one it computes.
        siblings = {
            "missing key": _raises(VendorNotConfiguredError("no key")),
            "outage": _down,
            "caller's indicator error": _raises(UnsupportedIndicatorError("no vwma")),
            "throttle met": _throttled,
            "latch skip": _returns("never asked"),
        }
        for name, sibling in siblings.items():
            with self.subTest(sibling=name):
                VENDOR_THROTTLE_LATCH.reset()
                if name == "latch skip":
                    VENDOR_THROTTLE_LATCH.arm("alpha_vantage", None)
                out, cm = self._route(
                    {"alpha_vantage": sibling, "yfinance": _library_failed},
                    "alpha_vantage,yfinance",
                )
                self.assertTrue(out.startswith(_LIBRARY_LINE), (name, out))
                # The sibling's failure is not hidden behind the text.
                self.assertTrue(len(cm.records) >= 2, (name, cm.output))

    def test_a_siblings_no_data_verdict_does_not_outrank_it(self):
        # The vendor that failed DID have the symbol's data — its code failed
        # on it — so a sentinel saying the symbol "may be invalid" would be a
        # claim the source that served contradicts; and the old leaf prose
        # ended the call as text in this order too. The no-data verdict is
        # kept in the log, not hidden.
        for chain in ("yfinance,alpha_vantage", "alpha_vantage,yfinance"):
            with self.subTest(chain=chain):
                out, cm = self._route(
                    {"yfinance": _library_failed, "alpha_vantage": _no_data}, chain
                )
                self.assertTrue(out.startswith(_LIBRARY_LINE), out)
                self.assertNotIn("NO_DATA_AVAILABLE", out)
                self.assertIn("a vendor also reported no data", "\n".join(cm.output))

    def test_an_optional_categorys_no_data_verdict_still_outranks_it(self):
        # An optional category keeps its own endings: no-data first, then the
        # DATA_UNAVAILABLE sentinel — the library failure is in the log.
        set_config({"data_vendors": {"macro_data": "fred,sosovalue"}})
        failed = _raises(VendorLibraryError("macro series cpi", "'value'"))
        with (
            _chain("get_macro_indicators", {"fred": failed, "sosovalue": _no_data}),
            self.assertLogs("tradingagents.dataflows.interface", level="WARNING") as cm,
        ):
            out = interface.route_to_vendor("get_macro_indicators", "cpi", "2026-01-01")
        self.assertTrue(out.startswith("NO_DATA_AVAILABLE"), out)
        self.assertIn("errored earlier: macro series cpi: 'value'", "\n".join(cm.output))

    def test_an_optional_category_degrades_to_its_sentinel(self):
        set_config({"data_vendors": {"macro_data": "fred"}})
        failed = _raises(VendorLibraryError("macro series cpi", "'value'"))
        with _chain("get_macro_indicators", {"fred": failed}):
            out = interface.route_to_vendor("get_macro_indicators", "cpi", "2026-01-01")
        self.assertTrue(
            out.startswith(
                "DATA_UNAVAILABLE: optional macro_data could not be retrieved "
                "(fred: macro series cpi: 'value'). Proceed without it"
            ),
            out,
        )

    def test_the_optional_sentinel_keeps_the_subject_ahead_of_a_long_message(self):
        # Same rule as the report line: the cap falls on the library's
        # message alone, so a long pandas message cannot swallow the subject
        # the way a joint cap on "{what}: {detail}" would.
        set_config({"data_vendors": {"macro_data": "fred"}})
        failed = _raises(VendorLibraryError("macro series cpi", _FORGED_MESSAGE))
        with _chain("get_macro_indicators", {"fred": failed}):
            out = interface.route_to_vendor("get_macro_indicators", "cpi", "2026-01-01")
        head = "DATA_UNAVAILABLE: optional macro_data could not be retrieved (fred: macro series cpi: "
        tail = "). Proceed without it; do not fabricate values."
        self.assertTrue(out.startswith(head), out)
        self.assertTrue(out.endswith(tail), out)
        _assert_one_capped_line(out[len(head) : -len(tail)], "")

    def test_the_report_line_flattens_and_caps_the_subject_as_well_as_the_message(self):
        # The subject carries the caller's symbol — the model's own text — so
        # it is flattened and capped like the message, each on its own.
        err = VendorLibraryError("stock price data for AA\nPL | #x", _FORGED_MESSAGE)
        out = interface._library_failure_prose(err)
        _assert_one_capped_line(out, "Error retrieving stock price data for AA PL x: ")
        long_symbol = VendorLibraryError("stock price data for " + "S" * 500, "'volume'")
        out = interface._library_failure_prose(long_symbol)
        self.assertTrue(out.endswith("...: 'volume'"), out)
        self.assertLessEqual(len(out), len("Error retrieving ") + MAX_UNTRUSTED_CHARS + 3 + len(": 'volume'"))


@pytest.mark.unit
def test_every_registered_tool_declares_the_subject_its_library_failure_names():
    # Structural, the way the yfinance leaf coverage check is: a newly
    # registered tool cannot ship without a subject, so the naming is never
    # invented on the day some vendor's parser first trips (#219).
    # Hand-enumerating the tools is what shipped a leaf with no lane at all
    # and nothing to catch it (#86).
    assert set(interface._LIBRARY_SUBJECTS) == set(interface.VENDOR_METHODS)


# Each subject template rendered with the NAMES of the arguments its routed
# call passes, in the order the wrapper writes them. The table above pins that
# a row exists for every tool; this pins that the row reads the argument it
# claims — the property the templates state and the one a reordered wrapper,
# or a template with its placeholders swapped, would break silently: the
# naming falls back to the method name only when the format RAISES, and
# "2026-06-01 values for rsi" raises nothing.
_SUBJECT_WITH_ARGUMENT_NAMES = {
    "get_stock_data": "stock price data for symbol",
    "get_indicators": "ind values for symbol",
    "get_fundamentals": "fundamentals for ticker",
    "get_balance_sheet": "balance sheet for ticker",
    "get_cashflow": "cash flow for ticker",
    "get_income_statement": "income statement for ticker",
    "get_news": "news for ticker",
    "get_global_news": "global news",
    "get_insider_transactions": "insider transactions for ticker",
    "get_macro_indicators": "macro series indicator",
    "get_prediction_markets": "prediction markets for topic",
    "get_etf_flows": "ETF flows for asset",
    "get_fear_greed": "fear and greed index",
    "get_options_market": "options market for asset",
    "get_economic_calendar": "economic calendar",
    "get_btc_treasuries": "BTC treasuries for asset",
    "get_whale_positions": "whale positioning for asset",
    "get_futures_basis": "futures basis for asset",
    "get_futures_positioning": "futures positioning for asset",
}


def _routed_call_arguments():
    """The argument names each tool wrapper passes to ``route_to_vendor``, by method.

    Read from the source rather than by calling: the wrappers are langchain
    tools, and what matters here is the ORDER the arguments are written in,
    which is what the subject templates index into. The completeness check
    against ``VENDOR_METHODS`` is what catches a call shape this misses — a
    wrapper that reached the router through a module attribute, say.
    """
    calls: dict[str, list[str]] = {}
    for _, tree in package_module_trees("agents/utils", containing="route_to_vendor"):
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call) or not node.args:
                continue
            name = node.func.id if isinstance(node.func, ast.Name) else None
            method = node.args[0]
            if name != "route_to_vendor" or not isinstance(method, ast.Constant):
                continue
            assert method.value not in calls, f"{method.value} is routed from two call sites"
            calls[method.value] = [
                a.id if isinstance(a, ast.Name) else "<expression>" for a in node.args[1:]
            ]
    return calls


@pytest.mark.unit
def test_every_subject_template_reads_the_argument_it_claims():
    calls = _routed_call_arguments()
    assert set(_SUBJECT_WITH_ARGUMENT_NAMES) == set(interface.VENDOR_METHODS)
    assert set(calls) == set(interface.VENDOR_METHODS)
    for method, template in interface._LIBRARY_SUBJECTS.items():
        # ``_library_subject``'s own call, with the argument names standing in
        # for the values, so what is compared is the reading rather than the
        # row: an index past the call's arguments raises here instead of
        # costing a subject in production.
        assert template.format(*calls[method]) == _SUBJECT_WITH_ARGUMENT_NAMES[method], method


@pytest.mark.unit
def test_naming_a_library_failure_never_raises_over_the_failure_it_names():
    # The subject is built while a failure is being classified, so a call
    # shape its row did not expect must cost the NAME, not the verdict: a
    # TypeError from the naming would replace the vendor's failure with one
    # of the router's own. The registry check above is what keeps this
    # fallback out of the everyday path.
    with mock.patch.dict(interface._LIBRARY_SUBJECTS, {"get_fundamentals": lambda a, b, c: "x"}):
        set_config({"data_vendors": {"fundamental_data": "yfinance"}})
        with _chain("get_fundamentals", {"yfinance": _raises(KeyError("Close"))}):
            out = interface.route_to_vendor("get_fundamentals", "AAPL", "2026-06-01")
    assert out == "Error retrieving get_fundamentals: 'Close'"


@pytest.mark.unit
@pytest.mark.parametrize(
    "chain, named",
    [
        ("fred,sosovalue", "fred: vendor not configured"),
        ("sosovalue,fred", "sosovalue: ETF flows for BTC: 'rows'"),
    ],
)
def test_an_optional_chain_names_the_failure_it_met_first(chain, named):
    # A converted library failure is one of the vendors' own failures, so it
    # takes its place in the chain rather than jumping the queue: an
    # operator's missing key ahead of a scraper's bug is the standing
    # misconfiguration they have to fix either way, and it used to be hidden
    # behind the bug (#219). Both orders, so the rule is the chain's and not
    # the slot's.
    set_config({"data_vendors": {"crypto_etf_flows": chain}})
    vendors = {
        "fred": _raises(VendorNotConfiguredError("no key")),
        "sosovalue": _raises(KeyError("rows")),
    }
    with _chain("get_etf_flows", vendors):
        out = interface.route_to_vendor("get_etf_flows", "BTC", "2026-06-01", 30)
    assert out.startswith(
        f"DATA_UNAVAILABLE: optional crypto_etf_flows could not be retrieved ({named})"
    )


@pytest.mark.unit
@pytest.mark.parametrize("vendor", ["yfinance", "alpha_vantage"])
def test_both_fundamentals_vendors_end_a_library_bug_the_same_way(vendor):
    # #219's acceptance condition: one routed tool, the same bug on a frame
    # the vendor did serve, either vendor — one line of report text, naming
    # the same subject. It used to depend on which vendor ``data_vendors``
    # selected: only the yfinance side had ever carried a broad handler for
    # PR #218's lane to replace, so the Alpha Vantage side aborted the run
    # over the identical failure. The literal is written out rather than
    # compared across the two runs, so a change of wording is a change to
    # this line and not to a helper.
    set_config({"data_vendors": {"fundamental_data": vendor}})
    with _chain("get_fundamentals", {vendor: _raises(KeyError("Close"))}):
        out = interface.route_to_vendor("get_fundamentals", "AAPL", "2026-06-01")
    assert out == "Error retrieving fundamentals for AAPL: 'Close'"


# Categories whose vendor ships deliberately as ``none``, awaiting the dated
# server-side flip that turns them on - the pattern ``options_data``
# (2026-08-12) and the two SoSoValue categories (2026-09-02) each went through.
# A keyless vendor merged ON changes a running deployment's analyst input
# surface the moment the code lands, with no server-side action to attribute
# the change to; shipping off and flipping on a named date is that action.
#
# Declared rather than derived. "Exempt whatever is currently off" would make
# the lock below pass VACUOUSLY for a category someone switched off by
# accident, which is the accident it exists for.
SHIPPED_OFF_CATEGORIES = {"whale_positioning"}


def _shipped_off_categories():
    """Categories the shipped config disables, read the way the binder reads it.

    Through ``is_category_disabled``, not ``get_vendor(category)``: the gate the
    analysts actually consult takes BOTH axes, and a tool-level ``tool_vendors``
    entry of "none" disables a tool while the category-level lookup still names
    a vendor. ``tool_vendors`` ships with one entry (``get_global_news`` on
    Google News, #394) and no "none", so the two agree today - which is
    exactly when a narrower reading goes unnoticed.

    A category counts as off only when EVERY tool of it is: one tool disabled
    out of two is a shape nobody has declared, and the sibling test refuses it
    rather than letting it round down to either answer.
    """
    return {
        category
        for category, info in interface.TOOLS_CATEGORIES.items()
        if all(interface.is_category_disabled(category, m) for m in info["tools"])
    }


@pytest.mark.unit
def test_exactly_the_declared_categories_ship_off():
    """The shipped defaults match the declaration, in both directions.

    Self-expiring: a category switched off without being declared grows the set
    and fails, and a declared one whose dated cutover has since flipped it on
    shrinks the set and fails until the name is removed - so the exemption
    cannot outlive the reason for it.

    Over EVERY registered category rather than only the ones taking a date.
    Measured, the two sweeps cover the same twelve categories today - every
    category currently has at least one dated tool - so this is future-proofing
    against a category whose tools take no date, plus the tool-level axis
    ``_shipped_off_categories`` reads, not a gap being closed.
    """
    assert _shipped_off_categories() == SHIPPED_OFF_CATEGORIES


@pytest.mark.unit
def test_no_category_ships_half_disabled():
    """No category has some tools off and some on.

    That shape would make "is this category shipped off" unanswerable, and the
    declaration above would round it to whichever side the reading took.
    """
    for category, info in interface.TOOLS_CATEGORIES.items():
        disabled = {m for m in info["tools"] if interface.is_category_disabled(category, m)}
        assert disabled in (set(), set(info["tools"])), category


@pytest.mark.unit
def test_a_shipped_off_category_never_reaches_its_vendor():
    """Every declared category is inert, not merely configured off.

    The declaration's whole claim is that nothing of the vendor runs until the
    dated flip; a category that still reached its impl would change a running
    deployment's behaviour on merge, which is what shipping off exists to
    prevent.

    Asserting the sentinel is NOT enough, and an earlier version of this test
    did only that: these categories are optional, so the router converts any
    impl failure into the same ``DATA_UNAVAILABLE`` text - it passed with the
    vendor flipped on and the raiser demonstrably running. What discriminates
    is that the impl was never called.
    """
    for category in SHIPPED_OFF_CATEGORIES:
        for method in interface.TOOLS_CATEGORIES[category]["tools"]:
            calls = []
            impls = dict.fromkeys(
                interface.VENDOR_METHODS[method],
                # Bound as a default: a bare closure over the loop variable
                # would record into whichever list the LAST iteration made,
                # so a vendor that ran in an earlier one would go unnoticed.
                lambda *a, _calls=calls, **k: _calls.append(a),
            )
            with mock.patch.dict(interface.VENDOR_METHODS, {method: impls}):
                out = interface.route_to_vendor(method, "BTC", "2026-06-05")
            assert calls == [], f"{method} ran while {category} ships off"
            assert "DATA_UNAVAILABLE" in out


# Which request boundaries hand `raise_for_http_status` a 429 policy, and which
# deliberately do not. A boundary that passes none keeps the library's
# `HTTPError`, which its own lane then absorbs - correct for the modules below,
# and wrong for the ones that pass one, where it meant a routine throttle was
# filed as the module's own breakage (#278).
#
# Declared rather than inferred: "whatever does not pass one is exempt" would
# make the lock vacuous for the next boundary that simply forgot, which is the
# omission it exists to catch.
_NO_RATE_LIMIT_POLICY = {
    # Reads the whole 4xx range itself, ahead of this helper: at that boundary
    # a 4xx is the vendor answering whatever the body carries, and the key
    # verdict, the throttle and the error envelope are all read from it.
    "sosovalue_common.py": "handles 4xx before the helper is reached",
    # Checks 429 itself BEFORE reading the body, which this helper cannot do
    # for it: a throttle's body is not JSON, so the body read would return an
    # outage verdict for what is a throttle.
    "deribit.py": "orders its own 429 ahead of the body read",
    # No 429 policy at all, on purpose. Each absorbs a throttle in its own
    # retry or stale-cache lane, and a typed raise from the helper would walk
    # straight past that lane - the mirror of the bug the parameter prevents.
    "farside.py": "absorbs a throttle in its stale-cache lane",
    "fear_greed.py": "absorbs a throttle in its retry lane",
    "fred.py": "no throttle policy; the router's generic lane answers",
    "polymarket.py": "degrades to prose rather than raising",
}


_STATUS_HELPER = "raise_for_http_status"


def _status_boundary_calls():
    """Every ``raise_for_http_status`` call in the package, by module, with
    whether it was handed a ``rate_limit`` policy.

    Matches the direct name and attribute access (``utils.raise_for_http_status``).
    An ALIASED import would still be invisible, so the sibling test refuses one
    outright rather than letting the scan quietly under-report.
    """
    return {
        source.name: _policies_given(tree)
        for source, tree in dataflows_module_trees(containing=_STATUS_HELPER)
        if _policies_given(tree)
    }


def _policies_given(tree):
    """Whether each ``raise_for_http_status`` call in ``tree`` was given a policy.

    Split out so the matching itself is testable: the attribute form is a
    spelling no boundary uses today, so a scan that stopped reading it would
    pass every real file unchanged.
    """
    given = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        named = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
        if named == _STATUS_HELPER:
            given.add(any(kw.arg == "rate_limit" for kw in node.keywords))
    return given


@pytest.mark.unit
@pytest.mark.parametrize(
    "call,expected",
    [
        ("raise_for_http_status(r, 'V')", {False}),
        ("raise_for_http_status(r, 'V', rate_limit=p)", {True}),
        ("utils.raise_for_http_status(r, 'V')", {False}),
        ("utils.raise_for_http_status(r, 'V', rate_limit=p)", {True}),
        ("something_else(r, 'V')", set()),
    ],
    ids=["direct", "direct_policy", "attribute", "attribute_policy", "unrelated"],
)
def test_the_scan_reads_both_spellings_of_the_call(call, expected):
    # The attribute form appears in no boundary today, so nothing in the
    # package would notice the scan losing it.
    assert _policies_given(ast.parse(call)) == expected


@pytest.mark.unit
def test_no_boundary_aliases_the_status_helper():
    """The scan above reads calls by name, so an alias would hide one.

    Refused rather than solved: resolving aliases means following imports, and
    a lock that silently under-reports is worse than one that forbids the
    spelling it cannot read.
    """
    for source, tree in dataflows_module_trees(containing=_STATUS_HELPER):
        for node in ast.walk(tree):
            if not isinstance(node, ast.ImportFrom):
                continue
            for name in node.names:
                if name.name == _STATUS_HELPER:
                    assert name.asname is None, f"{source.name} aliases {_STATUS_HELPER}"


@pytest.mark.unit
def test_every_status_boundary_declares_its_429_policy():
    """A boundary either hands the helper a 429 policy or is declared exempt.

    The helper types only a 5xx and `is_unreached` excludes `HTTPError`, so a
    429 nobody claimed becomes the module's own structural error - an ERROR
    with a traceback blaming the parser, for a throttle no code change heals.
    Passing the policy to the helper rather than checking above the call is
    what makes the ORDER one place's business; this lock is what makes the
    decision NOT to pass one visible.
    """
    calls = _status_boundary_calls()
    assert calls, "no raise_for_http_status calls found - the AST scan is broken"
    for module, given in calls.items():
        if module in _NO_RATE_LIMIT_POLICY:
            assert given == {False}, f"{module} is declared exempt but passes rate_limit"
        else:
            assert given == {True}, f"{module} passes no rate_limit policy and is not declared"


@pytest.mark.unit
def test_the_exemptions_name_boundaries_that_exist():
    """A declared exemption that no longer calls the helper is stale."""
    assert set(_NO_RATE_LIMIT_POLICY) <= set(_status_boundary_calls())
