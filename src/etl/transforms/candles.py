import argparse
import pandas as pd
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", default="data/sample_ohlcv.csv")
    p.add_argument("--output", default="data/sample_ohlcv.parquet")
    args = p.parse_args()

    df = pd.read_csv(args.input, parse_dates=["timestamp"])
    df = df.sort_values("timestamp")
    # Basic checks
    assert df["timestamp"].is_monotonic_increasing
    df["return"] = df["close"].pct_change()
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(args.output, index=False)
    print(f"Wrote parquet to {args.output}")

if __name__ == "__main__":
    main()
