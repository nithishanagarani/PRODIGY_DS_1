import argparse
import os
import sys
from typing import Optional

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

sns.set(style="whitegrid")


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def is_numeric_series(s: pd.Series) -> bool:
    return pd.api.types.is_numeric_dtype(s.dropna())


def plot_categorical(series: pd.Series, column: str, out_path: str, top_n: Optional[int] = 20):
    counts = series.value_counts(dropna=False)
    total_unique = counts.shape[0]
    if total_unique > top_n:
        top = counts.nlargest(top_n)
        other_count = counts.iloc[top_n:].sum()
        top = top.append(pd.Series({"Other": other_count}))
        plot_data = top
    else:
        plot_data = counts

    plt.figure(figsize=(10, 6))
    ax = sns.barplot(x=plot_data.values, y=plot_data.index, palette="viridis")
    ax.set_xlabel("Count")
    ax.set_ylabel(column)
    ax.set_title(f"Distribution of {column} (n={int(series.notna().sum())})")

    for i, v in enumerate(plot_data.values):
        ax.text(v + max(plot_data.values) * 0.01, i, str(int(v)), va='center')

    plt.tight_layout()
    plt.savefig(out_path, dpi=200)
    plt.close()


def plot_numeric(series: pd.Series, column: str, out_path: str, bins: int = 30):
    plt.figure(figsize=(8, 6))
    sns.histplot(series.dropna(), bins=bins, kde=False, color="#4C72B0")
    plt.xlabel(column)
    plt.ylabel("Count")
    plt.title(f"Histogram of {column} (n={int(series.notna().sum())})")
    plt.tight_layout()
    plt.savefig(out_path, dpi=200)
    plt.close()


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
