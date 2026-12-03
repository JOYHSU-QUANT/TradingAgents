# TradingAgents: simulated crypto trading and evaluation

This project uses LLM agents to trade live crypto markets with simulated money. It tests
whether the agents can forecast price moves and whether the rules they propose hold up in
backtests and controlled experiments. The `autoresearch` package runs the rule search, and
`discovery` tests that search against synthetic markets with known answers.

So far, the forecast evaluation has found no skill at distinguishing rises from falls.
The rule search also accepted pure noise under its original settings. The experiments below
show how those results were checked and what changed.

## How a trading decision works

Every four hours, the agents propose a target position using Hyperliquid perpetual futures
data. A risk check can reduce or reject the position before the execution layer places
simulated orders. The service saves the market context so the forecast can be evaluated later.

```mermaid
flowchart LR
  Market["Hyperliquid market data"] --> Agents["Agents propose a target position"]
  Agents --> Risk["Risk check"]
  Risk --> Orders["Simulated orders"]
  Agents --> Context["Saved market context"]
  Context --> Replay["Forecast evaluation"]
```

## What the experiments found

### Random search passed on pure noise

With up to 30 tries, random search found a passing rule in 60% to 78% of the 40 pure-noise
markets under the original threshold, depending on the validation window. Raising the threshold and extending the
validation window brought that count to 0 of 40. The higher threshold is now the default.

<img src="docs/figures/threshold-calibration.svg" alt="Share of 40 pure-noise markets where a 30-try random search got a rule accepted, lower is better. 400 validation bars: 78% with the original threshold, 20% with the raised one. 1,000 bars: 60% original, 5% with only the base raised, 0 of 40 with the raised threshold, which was adopted." width="760">

### Always betting on a rise could pass the benchmark

The synthetic worlds plant an effect on one side of the market. In the first version that left
the whole price series drifting that way, so a rule that always bets on a rise ("always long")
collected the effect without reading the planted rule at all.

<img src="docs/figures/shortcut-closed.svg" alt="Share of easy worlds where an always-long rule cleared the acceptance threshold: 7 of 10 in the first version of the worlds, 0 of 40 in the second." width="760">

The agent found it in a follow-up analysis of that run, by scoring the naive rule on the worlds
the model had just been run on. The fix I chose declares a counter-drift in each world's
configuration, and the always-long rule was measured again in the second version's calibration: 0 of 40 at both difficulty levels the next run uses.
A plain grid search recovers the planted rule in 30 of the 39 easy worlds where the planted rule
itself passes, so the task is solvable.

### A fixed forecast outscored the model

The scorecard asks the model for the probabilities of a rise, a fall, or no move,
then compares the forecast with later prices. It first graded forecasts against the
frequencies of those outcomes in the training period. The model passed that test, but
repeating its average forecast on every question scored higher. On questions where prices
moved, the model's score for distinguishing rises from falls was below zero.

<img src="docs/figures/replay-constant-control.svg" alt="Brier skill score against the training base rate over 27 probe questions: the model +0.065, which passed the criterion; a fixed answer equal to the model's average forecast +0.076; the model's skill at telling rises from falls −0.076." width="760">

The scorecard now uses the model's average forecast as the reference. A positive Brier
skill score means the model's forecasts have lower squared error than that fixed forecast.
The scorecard waits for at least five blocks of six questions across pooled runs before
giving a verdict.

### The model found 0 of 14 rules without data access

The model here is Claude Sonnet 5.5. It recovered 0 of the 14 planted rules that were
recoverable, and its proposals climbed the validation score even in pure-noise worlds. That
batch ran on the first version of the benchmark, so the next run repeats the condition on the
second.

The next question is whether letting the model query the training data before it proposes
changes either number. That run has up to three model conditions (no tools, query tools, a fixed
summary of the same data; the last runs only if its cost fits a cap) beside controls that use no
model. The primary criterion is an exact one-sided sign test of query tools against no tools,
and a table says what each outcome may and may not be read as. I fixed the rules, and they were
[committed on 2026-11-26](https://github.com/JOYHSU-QUANT/TradingAgents/commit/311d4a2f),
before the tool or summary condition had run anywhere, or any model on the second-version
worlds. Results will be added here when the run is done, whichever way they come out.

## How the evaluation works

`autoresearch` asks a model to propose trading rules in a restricted language, scores each
rule with a deterministic backtester, and logs every attempt. As more rules are tried, the
passing score rises to account for the extra chances of finding a good result by luck.

`discovery` tests that search loop on synthetic markets. It measures how often the search
recovers a planted rule and how often it accepts one in pure noise. Model proposals and
baseline rules are scored by the same backtester.

```mermaid
flowchart LR
  Known["discovery: markets with a known rule"] --> Search["Model and baseline searches"]
  Noise["discovery: pure-noise markets"] --> Search
  Search --> Backtest["autoresearch: score and log rules"]
  Backtest --> Results["Count recovered rules and false positives"]
```

- **Guarding against look-ahead.** A rule decides at the close of a price interval and trades
  at the next open. Its inputs are computed only from data closed by then. The research prompt
  contains no dates, so it never says which stretch of history is being fitted.
- **A locked final period.** No rule is scored on the last stretch of history unless it cleared
  the threshold, and then once per rule. The looks are counted.
- **A price on trying many rules.** The acceptance threshold is `base + k·ln(n)` over every
  distinct rule tried, calibrated on noise as shown above.
- **Controls beside every model condition.** Random and grid search, a model-free condition that
  picks by training score, the planted rule itself, and constant-answer baselines in the
  scorecard.
- **Decision rules written before the run**, with the commit date as the evidence.
- **Declining to answer.** The scorecard does not judge below its minimum sample, and the
  comparison across models reports each model's results without ranking them.
- **Pinned conditions.** A run directory is named by the world and a hash of its configuration.
  A model's answer is still one draw, and the documents say so.
- **Recorded cost.** Model calls and tokens per condition are written beside the result.

## What is here

The package documents linked below are written in Traditional Chinese. This page and its
figures are the English summary.

The full diagram shows how research, trading, and monitoring connect. The rule search can
export a signal to the perpetual futures engine. That integration is off by default.

```mermaid
flowchart LR
  subgraph markets["Markets"]
    HL["Hyperliquid<br/>live and history"]
    CH["On-chain prices<br/>Uniswap v3"]
  end
  subgraph research["Research"]
    AR["autoresearch<br/>rule search, log of every try"]
    DL["discovery<br/>synthetic benchmark"]
  end
  subgraph trading["Trading, simulated money"]
    PERP["hyperliquid_perp<br/>agents, risk check, orders"]
    UNI["uniswap_v3<br/>spot engine"]
    CARRY["carry<br/>coordinator"]
  end
  subgraph after["Afterwards"]
    REPLAY["replay<br/>scorecards"]
    DASH["dashboard<br/>status and alerts"]
  end
  HL --> PERP
  HL --> AR
  CH --> UNI
  AR -. "signal files, off by default" .-> PERP
  AR --> CARRY
  CARRY -- "JSON file" --> PERP
  CARRY -- "JSON file" --> UNI
  PERP --> REPLAY
  AR --> REPLAY
  PERP --> DASH
  UNI --> DASH
  CARRY --> DASH
  DL -. "tests the search loop, offline" .-> AR
```

| Package | What it does |
|---|---|
| [`discovery`](contrib/discovery/README.md) | The benchmark. It builds synthetic markets with a planted rule and asks whether the rule search finds it, and whether it invents one in markets that are pure noise. |
| [`replay`](contrib/replay/README.md) | The scorecard. It grades what the trader decided against later prices, and replays the stored market context to other models or prompt variants for paired comparison. |
| [`autoresearch`](contrib/autoresearch/README.md) | The rule search. A model proposes trading rules in a closed rule language, a deterministic backtester scores them, a log records every try, and the acceptance threshold rises with the number of rules tried. |
| [`hyperliquid_perp`](contrib/hyperliquid_perp/README.md) | The trader. It connects the agent graph to Hyperliquid perpetual futures. Every four hours the agents output a target position as JSON; a deterministic risk check can shrink or reject it, and an execution layer turns it into simulated orders. |
| [`uniswap_v3`](contrib/uniswap_v3/README.md), [`carry`](contrib/carry/README.md), [`dashboard`](contrib/dashboard/README.md) | A spot-market engine that runs the same strategy code in backtest and simulation, a coordinator for a hedged position across the two engines, and status pages with alerts. |

The engines never import the packages that feed them. They exchange JSON files, command-line
output and SQLite stores, and a test pins the package graph.

## Try it

After the install, nothing below needs an API key or a network connection.

```bash
pip install -e ".[dev]"

# The rule language the rule search is allowed to use
python -m contrib.autoresearch vocab

# The scorecard's tests (about 780, a little over a minute)
python -m pytest contrib/replay/tests -q

# The coordinator, the dashboard and the shared core (about 610 run and 15 skip, under half a minute)
python -m pytest contrib/carry contrib/dashboard contrib/core -q

# Redraw the figures on this page from the numbers in the package documents
python docs/figures/make_figures.py
```

Running the trader itself needs a model provider key and is described, in Chinese, in
[`contrib/hyperliquid_perp/docs/SETUP.md`](contrib/hyperliquid_perp/docs/SETUP.md).

## Engineering

- About 12,700 automated tests: 3,900 in the engine's suite and 8,800 across `contrib/`. Apart
  from a few opt-in modules that need a real node or a provider key, they run offline against
  fakes and recorded responses.
- Thirteen checks on every pull request, eleven of them required to merge: the test suite on
  Python 3.10 to 3.13, a run against the newest dependency versions, a clean-install smoke test,
  `ruff`, `mypy`, six of the seven package suites (the trader's own, 4,000 tests, runs at
  deploy), and a secret scan of every commit. Required jobs install from a committed constraints
  file.
- The trader runs as a service on a small cloud server. Every cycle stores the market context
  and format instructions the agents were given, which is what makes replaying them possible.
  Each fill, fee and funding payment is recorded exactly once, and a model answer that is
  invalid or below the confidence floor becomes "keep the current position".
- Nearly every change went through a pull request with a recorded review: about 270 merged pull
  requests and 175 issues. Titles are in English, bodies mostly in Traditional Chinese.
  [`CHANGELOG.md`](CHANGELOG.md) is in English and gives the numbers where a change measured
  something.

## How this was built

I built this with [Claude Code](https://claude.com/claude-code), and the way of working is part
of what the project is meant to show.

I decide what gets built, what counts as evidence and where each trade-off lands. The agent
writes the code and the tests. Rather than manually reviewing every diff, I rely on a structured
verification process that each change now goes through:

1. A pre-commit pass: a coverage audit against the diff, a code review, a simplification pass,
   lint, types and the full test suite.
2. A review loop on the pull request: independent reviewer agents with different briefs
   (correctness, silent failures, removed behaviour, points that need my decision), run in
   rounds until a round finds nothing important, then an exit check on the whole change. Five
   rounds is the cap, and a loop that reaches it is reported as not converged.
3. Anything that is a judgement call is put to me in one batch, and the answer is recorded.
4. Required CI, then a merge.

What I review is behaviour: what a change does, what was measured, and the decisions the loop
puts to me. When I overrule the agent it is usually there, on which way a behaviour should go,
not on how it is written.

Most of the flaws described on this page were surfaced by this process, not by me: by controls
scored beside the model, and by reviewer agents briefed to find what was wrong, not to agree.
Where the agent or a control found something, this page says so. Pull request bodies record what
the review rounds found.

The process is not a substitute for a person reading the code, and it does not guarantee that
the code is correct. It catches what its tests, controls and reviewers are able to see.

## Relationship to upstream

This repository forked Tauric Research's Python TradingAgents in June 2026 and last synced
in September 2026. The local additions under `contrib/` span about 120,000 lines of Python
and slightly more in tests. An AI coding agent wrote most of that code under the author's
direction.

- The multi-agent engine is [TradingAgents](https://github.com/TauricResearch/TradingAgents)
  (Xiao, Sun, Luo and Wang, [arXiv:2412.20138](https://arxiv.org/abs/2412.20138)), Apache-2.0.
  Its README as of the last sync, with the passages added here on data vendors, markets and
  configuration, is kept at [`docs/UPSTREAM_README.md`](docs/UPSTREAM_README.md).
- The `main` branch is upstream as of that sync (the merge of its `v0.4.2` branch, September
  2026). `develop` is this work, and the difference between the two is what was added.
- Inside `tradingagents/`, the data layer (`dataflows/`) grew from about 3,200 to about 24,300
  lines: vendor routing, failure handling, crypto data sources. The analysts gained crypto data
  tools, and the model clients and the graph a few changes each. The structure of the debate,
  from analysts through researchers, trader and risk review to the portfolio manager, is
  upstream's.
- Upstream has since been rewritten in TypeScript as a different product. This repository
  continues from the Python line on its own.

Nothing here is financial advice. The runs reported here use simulated money.

## Licence

[Apache-2.0](LICENSE), as upstream.
