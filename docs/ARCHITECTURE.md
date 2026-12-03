# Package data flow

This diagram traces market data, research outputs, simulated orders and monitoring across the packages in [TradingAgents](../README.md). See the package table there for setup and usage.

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
