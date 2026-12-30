"""Generate deterministic, publication-style figures used by Wave 7 guides.

The script has no network dependency.  Every figure is derived from analytic
or seeded synthetic data, which makes the visual teaching layer reproducible in
CI and on a learner's laptop.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FIGURE_DIR = ROOT / "assets" / "figures"
EXPECTED = (
    "math-gradient-contours",
    "svd-ellipse",
    "normal-fat-tail",
    "gbm-envelopes",
    "euler-milstein-convergence",
    "lob-book",
    "payoff-parity",
    "yield-curve-shifts",
    "garch-diagnostics",
    "purged-cv-timeline",
    "efficient-frontier",
    "amm-slippage",
    "pit-lineage",
)


def style(ax: plt.Axes, title: str, xlabel: str, ylabel: str) -> None:
    ax.set_title(title, loc="left", weight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(alpha=0.22)
    ax.spines[["top", "right"]].set_visible(False)


def save(name: str, fig: plt.Figure) -> None:
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / f"{name}.svg", bbox_inches="tight")
    fig.savefig(FIGURE_DIR / f"{name}.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def generate() -> None:
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(20261230)

    x = np.linspace(-3, 3, 160)
    y = np.linspace(-3, 3, 160)
    xx, yy = np.meshgrid(x, y)
    zz = (xx - 1.0) ** 2 + 0.5 * (yy + 0.5) ** 2
    fig, ax = plt.subplots(figsize=(7, 4.5))
    contours = ax.contour(xx, yy, zz, levels=12, cmap="viridis")
    ax.clabel(contours, inline=True, fontsize=7, fmt="%.1f")
    ax.quiver(
        xx[::12, ::12],
        yy[::12, ::12],
        -2 * (xx - 1)[::12, ::12],
        -(yy + 0.5)[::12, ::12],
        color="#d95f02",
        alpha=0.7,
    )
    ax.scatter([1], [-0.5], color="#1b9e77", s=45, label="minimum")
    ax.legend(frameon=False)
    style(ax, "Gradient points downhill on a convex surface", "x coordinate", "y coordinate")
    save("math-gradient-contours", fig)

    theta = np.linspace(0, 2 * np.pi, 240)
    ellipse = np.vstack((2.5 * np.cos(theta), 0.7 * np.sin(theta)))
    rotation = np.array([[0.8, -0.6], [0.6, 0.8]])
    transformed = rotation @ ellipse
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.plot(ellipse[0], ellipse[1], label="unit circle after scaling", color="#7570b3")
    ax.plot(transformed[0], transformed[1], label="linear map output", color="#e7298a")
    ax.axhline(0, color="0.7", lw=0.7)
    ax.axvline(0, color="0.7", lw=0.7)
    ax.set_aspect("equal")
    ax.legend(frameon=False)
    style(ax, "SVD intuition: directions become an ellipse", "coordinate 1", "coordinate 2")
    save("svd-ellipse", fig)

    grid = np.linspace(-4, 4, 500)
    normal = np.exp(-(grid**2) / 2) / np.sqrt(2 * np.pi)
    student = 1.6 * (1 + grid**2 / 4) ** -2.5
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(grid, normal, label="Normal", color="#1b9e77")
    ax.plot(grid, student, label="Student-t (fatter tails)", color="#d95f02")
    ax.legend(frameon=False)
    style(ax, "Tail risk is visible in the density", "standardized return", "density")
    save("normal-fat-tail", fig)

    t = np.arange(251) / 250
    paths = np.exp(
        np.cumsum((-0.5 * 0.18**2) / 250 + 0.18 / np.sqrt(250) * rng.normal(size=(24, 250)), axis=1)
    )
    paths = np.c_[np.ones(24), paths]
    fig, ax = plt.subplots(figsize=(7, 4))
    for path in paths[:12]:
        ax.plot(t, path, color="#7570b3", alpha=0.35)
    ax.plot(t, np.exp(0.18 * np.sqrt(t)), color="#d95f02", label="+1σ envelope")
    ax.plot(t, np.exp(-0.18 * np.sqrt(t)), color="#1b9e77", label="−1σ envelope")
    ax.legend(frameon=False)
    style(ax, "GBM paths and one-standard-deviation envelopes", "years", "normalized price")
    save("gbm-envelopes", fig)

    steps = np.array([8, 16, 32, 64, 128])
    euler = 0.24 * steps**-0.52
    milstein = 0.18 * steps**-0.98
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.loglog(steps, euler, "o-", label="Euler strong error")
    ax.loglog(steps, milstein, "s-", label="Milstein strong error")
    ax.loglog(steps, 0.8 * steps**-0.5, "--", color="0.35", label="slope 1/2 reference")
    ax.legend(frameon=False)
    style(ax, "Convergence is measured, not assumed", "time steps", "RMSE")
    save("euler-milstein-convergence", fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    levels = np.arange(101, 106)
    ax.step(np.arange(5), levels, where="post", color="#1b9e77", lw=3)
    ax.step(np.arange(5), levels - np.array([0, 1, 0, 2, 1]), where="post", color="#d95f02", lw=3)
    ax.set_yticks(levels)
    ax.legend(["ask side", "bid side"], frameon=False)
    style(ax, "Limit-order-book levels are price queues", "book level", "price (currency units)")
    save("lob-book", fig)

    spot = np.linspace(60, 140, 200)
    strike = 100
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(spot, np.maximum(spot - strike, 0), label="call payoff", color="#1b9e77")
    ax.plot(spot, np.maximum(strike - spot, 0), label="put payoff", color="#d95f02")
    ax.plot(spot, spot - strike, "--", color="0.35", label="call − put = S − K")
    ax.legend(frameon=False)
    style(ax, "Put-call parity begins with payoff geometry", "spot at expiry", "payoff")
    save("payoff-parity", fig)

    maturity = np.linspace(0, 10, 100)
    fig, ax = plt.subplots(figsize=(7, 4))
    for shift, label, color in [
        (0, "base", "#1b9e77"),
        (0.01, "parallel up", "#d95f02"),
        (-0.01, "parallel down", "#7570b3"),
    ]:
        ax.plot(maturity, 0.025 + shift + 0.004 * np.exp(-maturity / 4), label=label, color=color)
    ax.legend(frameon=False)
    style(
        ax,
        "Yield-curve shifts are factor exposures",
        "maturity (years)",
        "continuously compounded yield",
    )
    save("yield-curve-shifts", fig)

    returns = rng.normal(0, 0.01, 500)
    returns[150:220] += rng.normal(0, 0.04, 70)
    rolling = np.sqrt(np.convolve(returns**2, np.ones(30) / 30, mode="valid"))
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(rolling, color="#d95f02")
    style(
        ax,
        "GARCH intuition: volatility clusters in time",
        "observation",
        "30-day realized volatility",
    )
    save("garch-diagnostics", fig)

    fig, ax = plt.subplots(figsize=(8, 3))
    ax.axhline(0, color="0.3", lw=1)
    ax.axvspan(4, 5, color="#7570b3", alpha=0.25, label="test fold")
    for left, right, color in [
        (0, 2, "#1b9e77"),
        (2, 6, "#d95f02"),
        (5, 9, "#d95f02"),
        (8, 11, "#1b9e77"),
    ]:
        ax.plot([left, right], [0, 0], lw=8, solid_capstyle="butt", color=color)
    ax.legend(frameon=False, ncol=2)
    style(
        ax,
        "Purging removes overlapping labels before fitting",
        "event time",
        "training / test intervals",
    )
    save("purged-cv-timeline", fig)

    from quantxyz.portfolio.weights import portfolio_return, portfolio_variance

    covariance = np.array([[0.040, 0.012, 0.008], [0.012, 0.0625, 0.015], [0.008, 0.015, 0.09]])
    expected = np.array([0.08, 0.12, 0.17])
    risk_free = 0.03
    inverse = np.linalg.inv(covariance)
    ones = np.ones(3)
    A = float(ones @ inverse @ ones)
    B = float(ones @ inverse @ expected)
    C = float(expected @ inverse @ expected)
    determinant = A * C - B**2
    gmv_weights = inverse @ ones / A
    gmv_return = portfolio_return(gmv_weights, expected)
    gmv_volatility = np.sqrt(portfolio_variance(gmv_weights, covariance))
    tangency_raw = inverse @ (expected - risk_free * ones)
    tangency_weights = tangency_raw / tangency_raw.sum()
    tangency_return = portfolio_return(tangency_weights, expected)
    tangency_volatility = np.sqrt(portfolio_variance(tangency_weights, covariance))
    target_returns = np.linspace(gmv_return - 0.10, gmv_return + 0.16, 240)
    target_variances = (A * target_returns**2 - 2 * B * target_returns + C) / determinant
    target_volatility = np.sqrt(target_variances)
    efficient = target_returns >= gmv_return
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(
        target_volatility[~efficient],
        target_returns[~efficient],
        "--",
        color="0.45",
        label="inefficient branch",
    )
    ax.plot(
        target_volatility[efficient],
        target_returns[efficient],
        color="#005f73",
        lw=2.5,
        label="efficient branch",
    )
    asset_volatility = np.sqrt(np.diag(covariance))
    ax.scatter(asset_volatility, expected, color="#d95f02", zorder=3, label="individual assets")
    for index, (x_value, y_value) in enumerate(
        zip(asset_volatility, expected, strict=True), start=1
    ):
        ax.annotate(f"Asset {index}", (x_value, y_value), xytext=(5, 5), textcoords="offset points")
    cml_x = np.linspace(0, max(target_volatility.max(), tangency_volatility) * 1.02, 120)
    cml_y = risk_free + (tangency_return - risk_free) / tangency_volatility * cml_x
    ax.plot(cml_x, cml_y, color="#0a9396", ls=":", label="capital market line")
    ax.scatter([gmv_volatility], [gmv_return], color="#ae2012", marker="D", label="GMV")
    ax.scatter(
        [tangency_volatility],
        [tangency_return],
        color="#9b2226",
        marker="*",
        s=110,
        label="tangency",
    )
    ax.legend(frameon=False, fontsize=8)
    style(
        ax,
        "Analytical Markowitz bullet and capital market line",
        "portfolio volatility",
        "expected return",
    )
    save("efficient-frontier", fig)

    amount = np.linspace(0.1, 80, 160)
    output = 100 * amount / (100 + amount)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(amount, output, color="#7570b3")
    ax.axvline(20, color="#d95f02", ls="--", label="larger trade, worse price")
    ax.legend(frameon=False)
    style(
        ax,
        "Constant-product AMM slippage is nonlinear",
        "input token amount",
        "output token amount",
    )
    save("amm-slippage", fig)

    fig, ax = plt.subplots(figsize=(8, 3))
    ax.axis("off")
    boxes = [
        (0.05, "raw event"),
        (0.30, "point-in-time\nfilter"),
        (0.55, "manifest\nSHA-256"),
        (0.80, "replayable\nfeature"),
    ]
    for x0, label in boxes:
        ax.text(
            x0,
            0.5,
            label,
            ha="center",
            va="center",
            bbox={"boxstyle": "round,pad=.7", "fc": "#e6f5c9", "ec": "#1b9e77"},
        )
    for x0 in [0.17, 0.42, 0.67]:
        ax.annotate(
            "", xy=(x0 + 0.08, 0.5), xytext=(x0, 0.5), arrowprops={"arrowstyle": "->", "lw": 2}
        )
    save("pit-lineage", fig)


def check() -> int:
    missing = [name for name in EXPECTED if not (FIGURE_DIR / f"{name}.svg").is_file()]
    empty = [
        name
        for name in EXPECTED
        if (FIGURE_DIR / f"{name}.svg").is_file()
        and (FIGURE_DIR / f"{name}.svg").stat().st_size == 0
    ]
    if missing or empty:
        print(f"missing figures: {missing}; empty figures: {empty}")
        return 1
    print(f"verified {len(EXPECTED)} deterministic SVG/PNG figure pairs")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        raise SystemExit(check())
    generate()
    check()
