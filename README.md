## Market Alert - Corporate Bond Monitoring

Market Alert is a modular Python system for monitoring corporate bonds via a broker API, analyzing opportunities, and sending notifications. It is designed to support future AI agents as pluggable components.

### Features

- **Broker adapter**: Unified interface to one or more broker APIs.
- **Market data collector**: Periodic collection of bond quotes, trades, and reference data.
- **Storage layer**: Abstraction for persisting raw and processed data.
- **Bond analyzer**: Core analytics and risk metrics for individual bonds or portfolios.
- **Opportunity detector**: Rules- or ML-based strategy engine for trade opportunities and alerts (see [Opportunity detector rules](#opportunity-detector-rules)).
- **Notification service**: Delivery of alerts via email, messaging apps, or webhooks.
- **Scheduler/runner**: Orchestrates periodic jobs and multi-step workflows.

### Project Structure

```text
market_alert/
  __init__.py
  config.py
  broker/
    __init__.py
    base.py
    demo_broker.py
  data/
    __init__.py
    collector.py
    models.py
  storage/
    __init__.py
    base.py
    memory_store.py
  analysis/
    __init__.py
    bond_analyzer.py
    opportunity_detector.py
  notifications/
    __init__.py
    base.py
    email_notifier.py
  scheduling/
    __init__.py
    runner.py
main.py
```

### Getting Started

1. **Install dependencies**:

```bash
pip install -e .
```

2. **Run the demo runner**:

```bash
python -m market_alert.main
```

This will use the in-memory storage and demo broker to simulate bond monitoring and print notifications to the console.

### Running with Docker

Build the image:

```bash
docker build -t bond-radar .
```

Run the container (credentials are passed via environment; do not bake them into the image):

```bash
docker run --env-file .env bond-radar
```

Use `--mode=scan` (default) or `--mode=trade` to control agent behavior:

```bash
docker run --env-file .env bond-radar --mode=scan
```

### Opportunity detector rules

The `OpportunityDetector` in `analysis/opportunity_detector.py` scores each bond snapshot and flags it as an opportunity when **score ≥ 60**. Points are assigned as follows:

| Criterion        | Condition              | Points | Reason             |
|------------------|------------------------|--------|--------------------|
| **High yield**   | TIR > 10%              | +40    | `high_yield`       |
| **Good yield**   | TIR > 8%               | +20    | `good_yield`       |
| **Deep discount**| Parity < 80%           | +30    | `deep_discount`    |
| **Discount**     | Parity < 90%           | +15    | `discount`         |
| **Tight spread** | Spread < 1%             | +20    | `tight_spread`     |
| **Acceptable spread** | Spread < 2%     | +10    | `acceptable_spread`|
| **Liquidity**    | Bid size > 5,000       | +10    | `good_liquidity`   |

Conditions are cumulative (e.g. TIR > 10% adds both 40 and 20 points). A bond is considered an opportunity when the total score is at least 60.

### Extensibility and AI Agents

- Implement new brokers by subclassing `BrokerAdapter` in `broker/base.py`.
- Add new storage backends by implementing `StorageBackend` in `storage/base.py`.
- Extend analytics and opportunity detection in the `analysis` package.
- Plug in AI agents by:
  - Creating strategy classes that implement the `OpportunityDetector` protocol.
  - Or wrapping external AI services behind dedicated adapter classes.

All core services are wired together via factory functions and clearly defined interfaces to make future extensions straightforward.

