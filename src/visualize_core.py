import os
from typing import Optional

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

sns.set(style="whitegrid")


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def is_numeric_series(s: pd.Series) -> bool:
    return pd.api.types.is_numeric_dtype(s.dropna())


def plot_categorical(series: pd.Series, column: str, out_path: str, top_n: Optional[int] = 20) -> None:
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
    # seaborn will warn if palette used without hue in future; using matplotlib bar if many items
    ax = sns.barplot(x=plot_data.values, y=plot_data.index, palette="viridis")
    ax.set_xlabel("Count")
    ax.set_ylabel(column)
    ax.set_title(f"Distribution of {column} (n={int(series.notna().sum())})")

    for i, v in enumerate(plot_data.values):
        ax.text(v + max(plot_data.values) * 0.01, i, str(int(v)), va='center')

    plt.tight_layout()
    plt.savefig(out_path, dpi=200)
    plt.close()


def plot_numeric(series: pd.Series, column: str, out_path: str, bins: int = 30) -> None:
    plt.figure(figsize=(8, 6))
    sns.histplot(series.dropna(), bins=bins, kde=False, color="#4C72B0")
    plt.xlabel(column)
    plt.ylabel("Count")
    plt.title(f"Histogram of {column} (n={int(series.notna().sum())})")
    plt.tight_layout()
    plt.savefig(out_path, dpi=200)
    plt.close()
