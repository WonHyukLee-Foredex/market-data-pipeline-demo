# Market Data Pipeline (Demo)

> **Purpose:** Share a privacy-safe, minimal ETL that mirrors real workflows (batch + streaming) for market and Web3 data.

## Features
- Ingest OHLCV from public endpoints (demo) and transform to parquet
- Example on-chain (ETH/Solana) fetcher interface (mocked)
- Data quality checks (row counts, nulls, monotonic time)
- Simple scheduler stubs (cron/Airflow-ready)
- Directory layout that mirrors production

## Repo Structure
```
market-data-pipeline-demo/
├─ README.md
├─ pyproject.toml
├─ src/
│  ├─ etl/
│  │  ├─ fetchers/
│  │  │  ├─ ohlcv_demo.py
│  │  │  └─ onchain_mock.py
│  │  ├─ transforms/
│  │  │  └─ candles.py
│  │  └─ loaders/
│  │     └─ parquet.py
│  └─ utils/
│     └─ io.py
├─ configs/
│  └─ settings.example.toml
├─ data/
│  └─ sample_ohlcv.csv
└─ tests/
   └─ test_transforms.py
```

## Quickstart
```bash
# 1) Create venv
python -m venv .venv && source .venv/bin/activate

# 2) Install
pip install -e .

# 3) Run demo fetch + transform + load
python -m src.etl.fetchers.ohlcv_demo --symbol BTCUSDT --limit 200
python -m src.etl.transforms.candles --input data/sample_ohlcv.csv --output data/sample_ohlcv.parquet
```

## Notes
- Replace `configs/settings.example.toml` → `configs/settings.toml` with your own keys (if any)
- All code uses **dummy/public** endpoints and **sample** data
- License: MIT

_Last updated: 2025-08-21_
