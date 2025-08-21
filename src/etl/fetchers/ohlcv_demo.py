import argparse, csv, sys, time
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--symbol", default="BTCUSDT")
    p.add_argument("--limit", type=int, default=100)
    args = p.parse_args()

    out = Path("data") / "sample_ohlcv.csv"
    out.parent.mkdir(parents=True, exist_ok=True)

    # Demo: emit synthetic candles instead of hitting a real API
    writer = csv.writer(open(out, "w", newline=""))
    writer.writerow(["timestamp","open","high","low","close","volume"])
    base = 100.0
    for i in range(args.limit):
        ts = f"2025-01-01T00:{i:02d}:00Z"
        o = base + i
        h = o + 2
        l = o - 1
        c = o + 1
        v = 10 + i
        writer.writerow([ts,o,h,l,c,v])
    print(f"Wrote {args.limit} rows to {out}")

if __name__ == "__main__":
    main()
