"""Plot a synthetic error map and the error distributions for all targets."""

import argparse
from pathlib import Path

import numpy as np
from matplotlib.figure import Figure
from matplotlib.ticker import PercentFormatter

from evaluate_demo import ROOT, errors, load_example, summary


INK = "#132E46"
SLATE = "#486079"
TEAL = "#007D78"
RUST = "#AE501F"


def error_map(fig, source, distances):
    # The slice is defined in source coordinates. Errors use all three axes.
    mid = np.median(source[:, 1])
    keep = source[:, 1] == mid
    x, _, z = source[keep].T
    ax = fig.add_axes([0.070, 0.186, 0.305, 0.552])
    ax.set_title(f"Prediction error at y = {mid:g}", loc="left", color=INK, weight="bold", pad=14)
    dots = ax.scatter(x, z, c=distances[keep], s=215, marker="s",
                      cmap="viridis", vmin=0, vmax=distances.max(), linewidths=0)
    ax.set(xlim=(-1.5, 25.5), ylim=(-1.5, 25.5), xlabel="Source x", ylabel="Source z")
    ax.set_xticks(np.arange(0, 25, 6))
    ax.set_yticks(np.arange(0, 25, 6))
    ax.set_aspect("equal")
    ax.set_facecolor("#F4F7FA")
    bar = fig.colorbar(dots, cax=fig.add_axes([0.394, 0.186, 0.012, 0.552]))
    bar.outline.set_visible(False)
    bar.ax.set_title("TRE", size=9, color=SLATE, pad=6)
    bar.ax.tick_params(length=0, labelsize=9, colors=SLATE)
    return ax


def distribution(fig, initial, final):
    ax = fig.add_axes([0.555, 0.310, 0.412, 0.428])
    ax.set_title(f"Error distribution across {len(initial)} targets",
                 loc="left", color=INK, weight="bold", pad=14)
    limit = np.ceil(5 * max(initial.max(), final.max())) / 5
    ax.set(xlim=(0, limit), ylim=(-0.018, 1.025), xlabel="Target registration error",
           ylabel="Fraction of targets at or below threshold")
    ax.set_xticks(np.linspace(0, limit, 7))
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
    ax.grid(axis="y", color="#D7E0E7", linewidth=0.8)
    ax.set_axisbelow(True)

    for col, label in [(0.555, "Positions"), (0.772, "Mean TRE"), (0.890, "P95 TRE")]:
        fig.text(col, 0.159, label, size=9, color=SLATE)
    for y, label, color, values in [(0.109, "Initial", RUST, initial),
                                     (0.059, "CF-CCR (precomputed)", TEAL, final)]:
        # Include the flat segments before the minimum and after the maximum.
        x = np.r_[0, np.sort(values), limit]
        cdf = np.r_[0, np.arange(1, len(values) + 1) / len(values), 1]
        ax.step(x, cdf, where="post", color=color, linewidth=2.2)
        mean, p95 = summary(values)
        for col, value in [(0.555, label), (0.772, f"{mean:.4f}"), (0.890, f"{p95:.4f}")]:
            fig.text(col, y, value, color=color, weight="bold", size=10)
    return ax


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "outputs" / "synthetic_evaluation.png")
    path = parser.parse_args().output
    if path.suffix.lower() != ".png":
        parser.error("--output must be a PNG file.")

    source, target, predicted = load_example()
    initial = errors(source, target)
    final = errors(predicted, target)
    fig = Figure(figsize=(11.4, 6.3), facecolor="white")
    fig.text(0.044, 0.905, "CF-CCR   /   Synthetic cube", size=20, weight="bold", color=INK)
    fig.text(0.044, 0.848, "Precomputed registration  ·  All distances and coordinates in synthetic units",
             size=11, color=SLATE)
    for ax in [error_map(fig, source, final), distribution(fig, initial, final)]:
        ax.spines[:].set_visible(False)
        ax.tick_params(colors=SLATE, length=0, pad=5, labelsize=9)
        ax.xaxis.label.set_color(SLATE)
        ax.yaxis.label.set_color(SLATE)

    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=180)
    print(f"Saved {path.name}")


if __name__ == "__main__":
    main()
