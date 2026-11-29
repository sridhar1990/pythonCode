"""Generate a histogram chart and save it as a PNG image.

Usage:
    python histogram.py                       # random normal sample data
    python histogram.py --input data.csv      # one numeric value per line
    python histogram.py --bins 30 --output my_hist.png
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # headless backend: works without a display
import matplotlib.pyplot as plt
import numpy as np


def load_values(input_path: str | None, size: int, seed: int) -> np.ndarray:
    """Load numeric values from a file, or generate sample normal data."""
    if input_path:
        values = np.loadtxt(input_path, delimiter=",", ndmin=1)
        if values.ndim > 1:
            values = values[:, 0]  # use the first column
        return values
    rng = np.random.default_rng(seed)
    return rng.normal(loc=50, scale=10, size=size)


def plot_histogram(values: np.ndarray, bins: int, title: str, output: str) -> Path:
    """Plot a histogram with mean/median markers and save it to `output`."""
    mean, median, std = values.mean(), np.median(values), values.std()

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(values, bins=bins, color="steelblue", edgecolor="white", alpha=0.85)
    ax.axvline(mean, color="crimson", linestyle="--", linewidth=1.5, label=f"Mean = {mean:.2f}")
    ax.axvline(median, color="darkorange", linestyle=":", linewidth=1.5, label=f"Median = {median:.2f}")

    ax.set_title(title)
    ax.set_xlabel("Value")
    ax.set_ylabel("Frequency")
    ax.grid(axis="y", alpha=0.3)
    ax.legend(title=f"n = {values.size}, std = {std:.2f}")
    fig.tight_layout()

    out_path = Path(output)
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a histogram chart.")
    parser.add_argument("--input", help="CSV/text file with numeric values (first column used)")
    parser.add_argument("--bins", type=int, default=20, help="Number of bins (default: 20)")
    parser.add_argument("--size", type=int, default=1000, help="Sample size when generating data")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for sample data")
    parser.add_argument("--title", default="Histogram", help="Chart title")
    parser.add_argument("--output", default="histogram.png", help="Output image path")
    args = parser.parse_args()

    values = load_values(args.input, args.size, args.seed)
    out_path = plot_histogram(values, args.bins, args.title, args.output)
    print(f"Histogram saved to {out_path.resolve()}")


if __name__ == "__main__":
    main()
