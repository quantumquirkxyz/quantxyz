"""Generate deterministic figures for the multivariable-calculus note."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "figures"


def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    x = np.linspace(-2.0, 2.0, 180)
    y = np.linspace(-2.0, 2.0, 180)
    xx, yy = np.meshgrid(x, y)
    surface = xx**2 - yy**2
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    contours = ax.contour(xx, yy, surface, levels=15, cmap="coolwarm")
    ax.clabel(contours, inline=True, fontsize=7, fmt="%.1f")
    ax.scatter([0.0], [0.0], color="black", label="critical point")
    ax.set_title("Hessian saddle: curvature changes sign", loc="left", weight="bold")
    ax.set_xlabel("x coordinate")
    ax.set_ylabel("y coordinate")
    ax.set_aspect("equal")
    ax.grid(alpha=0.2)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUTPUT / "math-hessian-saddle.png", dpi=180, bbox_inches="tight")
    fig.savefig(OUTPUT / "math-hessian-saddle.svg", bbox_inches="tight")
    plt.close(fig)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
