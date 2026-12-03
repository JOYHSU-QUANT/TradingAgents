# TradingAgents: simulated crypto trading and evaluation

<img src="docs/figures/banner.jpg" alt="TradingAgents: LLM agents, simulated trading, evaluation, crypto fork. Research: synthetic markets test the strategy search. Paper trading: market data, agent reasoning, risk gate, simulated orders, then evaluation. The strategy search can send a signal to agent reasoning, off by default.">

This project uses LLM agents and live crypto data to trade with simulated money. It tests
whether models can forecast price moves and discover trading rules. So far, the forecast
evaluation has found no skill at distinguishing rises from falls, and the original rule
search accepted rules in pure noise.

## How a Hyperliquid trading decision works

```mermaid
flowchart LR
  Market["Hyperliquid market data"] --> Context["Market context"]
  Context --> Agents["Agents propose a target position"]
  Agents --> Risk["Risk check"]
  Risk --> Orders["Simulated orders"]
  Context --> Saved["Saved market context"]
  Saved --> Replay["Forecast evaluation"]
```

## What is here

The diagram shows how the packages exchange data. Rounded nodes are external market data.
Package links below open the Traditional Chinese documentation.

```mermaid
flowchart TB
  subgraph markets["External markets"]
    HL(["Hyperliquid market data"])
    CH(["Uniswap v3 on-chain prices"])
  end
  subgraph research["Research"]
    AR["autoresearch<br/>rule search, log of every try"]
    DL["discovery<br/>synthetic benchmark"]
  end
  subgraph trading["Simulated trading"]
    PERP["hyperliquid_perp<br/>agents, risk check, orders"]
    UNI["uniswap_v3<br/>spot engine"]
    CARRY["carry<br/>coordinator"]
  end
  subgraph after["Evaluation and monitoring"]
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

| Diagram group | Package docs |
|---|---|
| Research | [`autoresearch`](contrib/autoresearch/README.md), [`discovery`](contrib/discovery/README.md) |
| Simulated trading | [`hyperliquid_perp`](contrib/hyperliquid_perp/README.md), [`uniswap_v3`](contrib/uniswap_v3/README.md), [`carry`](contrib/carry/README.md) |
| Evaluation and monitoring | [`replay`](contrib/replay/README.md), [`dashboard`](contrib/dashboard/README.md) |

### Hyperliquid

The cloud service runs every four hours and records market context, fills, fees, and funding.
Invalid or low-confidence responses keep the current position.

### Uniswap v3

The spot engine runs the same strategy code in backtests and simulation. `carry` can
coordinate a hedged position across both engines.

## Applied AI

| Use | How it works |
|---|---|
| Trading decisions | Hyperliquid agents propose a structured target position for deterministic risk checks. Uniswap v3's `verdict` supplies a rating to a deterministic strategy, with a no-AI run for comparison. |
| Strategy research | `autoresearch` asks the model for rules in a restricted language. A deterministic backtester scores each attempt, and failures inform the next prompt. |
| Model evaluation | `replay` scores forecasts against the model's own average forecast and reuses saved prompts for paired model comparisons and prompt ablations. |
| Agent evaluation and tools | `discovery` measures rule recovery and false positives in synthetic markets. A Model Context Protocol (MCP) server exposes three training-data queries the model can call before proposing rules. |

## What the experiments found

| Check | Package | Result | What changed |
|---|---|---|---|
| Random search on pure noise | `discovery` | A rule passed in 60% to 78% of markets with up to 30 tries. | A higher threshold and longer validation window reduced this to 0 of 40. |
| Always betting on a rise | `discovery` | Passed in 7 of 10 easy synthetic markets. | Adding counter-drift brought it to 0 of 40 at each tested difficulty. Grid search still recovered the planted rule in 30 of 39 solvable easy markets. |
| Forecasts versus a fixed answer | `replay` | On 27 questions, the model scored +0.065 and its fixed average forecast scored +0.076 against historical frequencies. Its score for distinguishing rises from falls was -0.076. | The fixed average forecast is now the reference. The scorecard waits for five blocks of six questions before giving a verdict. |
| Rule discovery without data access | `discovery` | Claude Sonnet 5.5 recovered 0 of 14 recoverable rules on the first benchmark version. | The December 2026 run tests tool access on version two. Results are pending. |

<img src="docs/figures/threshold-calibration.svg" alt="Share of 40 pure-noise markets where a 30-try random search got a rule accepted, lower is better. 400 validation bars: 78% with the original threshold, 20% with the raised one. 1,000 bars: 60% original, 5% with only the base raised, 0 of 40 with the raised threshold, which was adopted." width="760">

<img src="docs/figures/shortcut-closed.svg" alt="Share of easy worlds where an always-long rule cleared the acceptance threshold: 7 of 10 in the first version of the worlds, 0 of 40 in the second." width="760">

<img src="docs/figures/replay-constant-control.svg" alt="Brier skill score against the training base rate over 27 probe questions: the model +0.065, which passed the criterion; a fixed answer equal to the model's average forecast +0.076; the model's skill at telling rises from falls −0.076." width="760">

The December run uses a one-sided sign test to compare MCP queries with no tools or
summary. A fixed-summary comparison runs if it fits the cost cap. The decision rules were
[committed before the run](https://github.com/JOYHSU-QUANT/TradingAgents/commit/311d4a2f).

## How the evaluation works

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

## Try it

After the install, nothing below needs an API key or a network connection.

```bash
pip install -e ".[dev]"

# List the allowed rule syntax
python -m contrib.autoresearch vocab

# Run the scorecard tests
python -m pytest contrib/replay/tests -q

# Test the coordinator, dashboard, and shared core
python -m pytest contrib/carry contrib/dashboard contrib/core -q

# Regenerate the figures
python docs/figures/make_figures.py
```

Running the trader itself needs a model provider key and is described, in Chinese, in
[`contrib/hyperliquid_perp/docs/SETUP.md`](contrib/hyperliquid_perp/docs/SETUP.md).

## Engineering and development

| Area | Practice |
|---|---|
| Testing | About 12,700 automated tests, mostly offline. PR checks cover Python 3.10 to 3.13, clean installs, lint, types, package suites, and secret scanning. |
| AI-assisted development | The author sets requirements and decides what counts as evidence. Claude Code writes code and tests. Changes go through pre-commit checks, independent reviewer agents, and required CI. Review rounds are capped at five. |
| Project history | PRs record review findings and decisions. The [changelog](CHANGELOG.md) records releases and measurements. |

These checks and agent reviews are not a substitute for a person reading the code,
and they do not guarantee that the code is correct.

## Relationship to upstream

The multi-agent engine comes from [Tauric Research's Python TradingAgents](https://github.com/TauricResearch/TradingAgents).
This fork adds the trading, research, and evaluation packages in `contrib/`. See the
[upstream README from the September 2026 sync](docs/UPSTREAM_README.md).

Nothing here is financial advice.

## Licence

[Apache-2.0](LICENSE), as upstream.
