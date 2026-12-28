# Crypto Cross-Exchange Fraud Detector

Heuristic analysis of cross-exchange cryptocurrency flows from transaction CSV data: build a directed wallet graph, flag suspicious patterns, validate risk-score data quality, and explore results in a Streamlit dashboard.

## Live demo

**[Open the Streamlit demo](https://crypto-cross-exchange-fraud-detector.onrender.com)** — upload `data/sample_data.csv` and click **Run Analysis**. Hosted on Render's free plan, so the first load can take 30–60 s after idle.

## Features

- **Graph construction** (`src/build_graph.py`) — directed wallet graph from `from_address` / `to_address` columns; smurfing detection (senders with many transactions); wash-trading velocity heuristic (frequent senders); basic risk-score validation
- **Risk-score validation** (`src/validate_scores.py`) — CLI data-quality checks on risk-score CSVs: score range 0–100, null wallet addresses, uniqueness
- **Streamlit dashboard** (`app/dashboard.py`) — upload a transaction CSV, build the graph, compute heuristic risk scores (0–100), view score distribution and graph statistics
- **Notebooks** (`notebooks/`) — exploratory walkthroughs of transaction traversal and graph construction
- **Tests** — pytest suite covering the graph and validation modules; runs in CI on every push

## Data

`data/sample_data.csv` and `data/sample_scores.csv` are small **synthetic fixtures** with dummy `0x…` addresses and illustrative exchange names. No live exchange APIs are called anywhere in this repo — the `exchange` column is a label only. Point the CLI/dashboard at your own CSV with the same columns to analyze real data.

## Project Structure

```
crypto-cross-exchange-fraud-detector/
├── README.md
├── LICENSE
├── NOTICE
├── .gitignore
├── requirements.txt
├── data/
│   ├── sample_data.csv          # synthetic transaction fixture
│   └── sample_scores.csv        # synthetic risk-score fixture
├── notebooks/
│   ├── walk_transactions.ipynb
│   └── build_graph.ipynb
├── src/
│   ├── build_graph.py           # graph + pattern detection
│   └── validate_scores.py       # risk-score data quality
├── app/
│   └── dashboard.py             # Streamlit dashboard
├── tests/
│   ├── test_build_graph.py
│   └── test_validate_scores.py
└── .github/workflows/ci.yml
```

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Build the graph from the sample fixture:

```bash
python -m src.build_graph --input data/sample_data.csv
```

Validate risk scores:

```bash
python -m src.validate_scores --scores data/sample_scores.csv
```

Run the dashboard:

```bash
streamlit run app/dashboard.py
```

Run the tests:

```bash
pytest -q
```

## Tech Stack

- **Python** 3.10+ (pandas, numpy, networkx, streamlit, plotly)
- **GitHub Actions** CI (lint, notebook JSON checks, pytest)
- **pytest** for tests

## License

Apache-2.0 — see [LICENSE](LICENSE). Copyright notice in [NOTICE](NOTICE).
