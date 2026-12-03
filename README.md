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

| Check | Result | What changed |
|---|---|---|
| Random search on pure noise | A rule passed in 60% to 78% of markets with up to 30 tries. | A higher threshold and longer validation window reduced this to 0 of 40. |
| Always betting on a rise | Passed in 7 of 10 easy synthetic markets. | Adding counter-drift brought it to 0 of 40 at each tested difficulty. Grid search still recovered the planted rule in 30 of 39 solvable easy markets. |
| Forecasts versus a fixed answer | On 27 questions, the model scored +0.065 and its fixed average forecast scored +0.076 against historical frequencies. Its score for distinguishing rises from falls was -0.076. | The fixed average forecast is now the reference. The scorecard waits for five blocks of six questions before giving a verdict. |
| Rule discovery without data access | Claude Sonnet 5.5 recovered 0 of 14 recoverable rules on the first benchmark version. | The December 2026 run compares query tools with no tools on version two. Results are pending. |

The December run uses a one-sided sign test and includes a fixed-summary condition if it
fits the cost cap. The decision rules were
[committed before the run](https://github.com/JOYHSU-QUANT/TradingAgents/commit/311d4a2f).

<details>
<summary>View the calibration and forecast charts</summary>

<img src="docs/figures/threshold-calibration.svg" alt="Share of 40 pure-noise markets where a 30-try random search got a rule accepted, lower is better. 400 validation bars: 78% with the original threshold, 20% with the raised one. 1,000 bars: 60% original, 5% with only the base raised, 0 of 40 with the raised threshold, which was adopted." width="760">

<img src="docs/figures/shortcut-closed.svg" alt="Share of easy worlds where an always-long rule cleared the acceptance threshold: 7 of 10 in the first version of the worlds, 0 of 40 in the second." width="760">

<img src="docs/figures/replay-constant-control.svg" alt="Brier skill score against the training base rate over 27 probe questions: the model +0.065, which passed the criterion; a fixed answer equal to the model's average forecast +0.076; the model's skill at telling rises from falls −0.076." width="760">

</details>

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

| Evaluation safeguard | How it works |
|---|---|
| Look-ahead | Rules use closed intervals and trade at the next open. Research prompts omit dates. |
| Final test period | A rule that clears validation can be scored on the locked period once. |
| Repeated attempts | The acceptance threshold rises as `base + k*ln(n)` over distinct rules tried. |
| Controls | Compare against random search, grid search, training-score selection, planted rules, and fixed forecasts. |
| Run records | Save the configuration hash, model calls, and token counts. Compare models without ranking them. |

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

## Engineering and development

| Area | Practice |
|---|---|
| Testing | About 12,700 automated tests, mostly offline. PR checks cover Python 3.10 to 3.13, clean installs, lint, types, package suites, and secret scanning. |
| Deployment | A cloud service records market context, fills, fees, and funding. Invalid or low-confidence model responses keep the current position. |
| AI-assisted development | The author sets requirements and decides what counts as evidence. Claude Code writes code and tests. Changes go through pre-commit checks, independent reviewer agents, and required CI. Review rounds are capped at five. |
| Project history | PRs record review findings and decisions. The [changelog](CHANGELOG.md) records releases and measurements. |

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
