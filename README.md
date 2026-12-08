# Crypto Cross-Exchange Fraud Detector

A unified fraud detection system for cross-exchange crypto flows across Bybit, Coinbase, Token Terminal, TRM Labs, and Wintermute. Features:

- **Cross-exchange flow ingestion** from Bybit, Coinbase, Token Terminal, TRM Labs, and Wintermute APIs
- **NetworkX graph** of linked accounts to detect smurfing, wash trading, and bridge-hop patterns
- **Risk scoring** (0-100) based on flow anomalies, transaction velocity, and wallet behavior
- **Streamlit dashboard** to visualize risk scores, flagged accounts, and flow patterns
- **Data validation** with null checks, score range 0-100, uniqueness constraints
- **CI/CD** with GitHub Actions for testing and Streamlit health checks

## Project Structure

```
crypto-cross-exchange-fraud-detector/
├── README.md
├── notebooks/
│   ├── walk_transactions.ipynb      # Ingest flow data from exchanges
│   └── build_graph.ipynb             # Build NetworkX graph of linked accounts
├── src/
│   ├── build_graph.py               # Build network graph from transaction data
│   └── validate_scores.py           # Data quality validation
├── app/
│   └── dashboard.py                 # Streamlit dashboard app
├── assets/
│   └── sample_data.csv             # Sample transaction data for testing
├── .github/workflows/
│   └── ci.yml                       # GitHub Actions CI pipeline
└── README.md
```

## Quick Start

```bash
cd crypto-cross-exchange-fraud-detector
pip install -r requirements.txt
python -m src.build_graph --input assets/sample_data.csv
streamlit run app/dashboard.py
```

## Tech Stack

- **Python** (pandas, numpy, networkx, streamlit, requests)
- **Graph algorithms** (NetworkX for linked account detection)
- **Streamlit** for interactive dashboard
- **GitHub Actions** for CI/CD
- **BigQuery** or **ClickHouse** for large-scale transaction data (future)

## Data Sources

- Public exchange APIs (Bybit, Coinbase, Token Terminal, TRM Labs, Wintermute)
- Public blockchain data (Etherscan, BscScan, Solana Explorer)
- Mock transaction datasets for development

## License

MIT