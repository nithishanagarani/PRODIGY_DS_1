import argparse
import os
import sys
from typing import Optional

import pandas as pd

from visualize_core import ensure_dir, is_numeric_series, plot_categorical, plot_numeric

def main():
    parser = argparse.ArgumentParser(description="Create distribution plot (bar/histogram) for a CSV column.")
    parser.add_argument("--csv", default="data/sample_dataset.csv", help="Path to CSV file")
    parser.add_argument("--column", required=True, help="Column name to visualize")
    parser.add_argument("--outdir", default="outputs", help="Output directory for plots")
    parser.add_argument("--top", type=int, default=20, help="For categorical: show top-N categories, group rest as Other")
    parser.add_argument("--bins", type=int, default=30, help="Number of bins for histogram (numeric)")
    args = parser.parse_args()

    if not os.path.exists(args.csv):
        print(f"ERROR: CSV file not found: {args.csv}")
        sys.exit(2)

    df = pd.read_csv(args.csv)
    if args.column not in df.columns:
        print(f"ERROR: Column '{args.column}' not found in CSV. Available columns: {list(df.columns)}")
        sys.exit(3)

    series = df[args.column]
    if series.dropna().shape[0] == 0:
        print(f"ERROR: Column '{args.column}' contains only missing values.")
        sys.exit(4)

    ensure_dir(args.outdir)
    safe_col = args.column.replace(" ", "_")
    out_path = os.path.join(args.outdir, f"{safe_col}_distribution.png")


    try:
        if is_numeric_series(series):
            plot_numeric(series, args.column, out_path, bins=args.bins)
        else:
            plot_categorical(series.astype(str), args.column, out_path, top_n=args.top)
    except Exception as e:
        print(f"ERROR: Failed to create plot: {e}")
        sys.exit(5)

    print(f"Plot saved to: {out_path}")


if __name__ == "__main__":
    main()
