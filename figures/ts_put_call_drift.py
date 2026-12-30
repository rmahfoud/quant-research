# The equity put/call ratio's level moves over years for reasons other than
# sentiment. Annual means against the 5th and 95th percentiles of the 10-day average
# in Cboe's archive file (November 2006 to October 2019).
#
# Run standalone:  uv run --no-project --with matplotlib python <path>

# ruff: noqa: E402
import os

os.environ.setdefault("SOURCE_DATE_EPOCH", "1735689600")

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "path"
matplotlib.rcParams["svg.hashsalt"] = "ts_put_call_drift"
matplotlib.rcParams["font.family"] = ["Helvetica", "Arial", "DejaVu Sans"]

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from ts_common import EQUITY_PC_LATER, FAINT, GREY, INK, MUTED, RUST, TEAL, load_put_call, rolling_mean


def _save(fig: plt.Figure) -> None:
    fig.tight_layout()
    out = Path(__file__).with_suffix("")
    for ext in ("pdf", "svg"):
        fig.savefig(f"{out}.{ext}", transparent=True, bbox_inches="tight")


def _bare(ax: plt.Axes) -> None:
    ax.tick_params(labelsize=8.8, colors=MUTED)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GREY)


def main() -> None:
    raw = load_put_call()
    days = sorted(raw)
    x = np.array([raw[k] for k in days])
    smooth = rolling_mean(x, 10)
    lo, hi = np.nanpercentile(smooth, [5, 95])
    yr = np.array(days) // 10000
    mean = {int(y): x[yr == y].mean() for y in range(2007, 2019)} | EQUITY_PC_LATER
    print(f"5th and 95th percentiles of the 10-day average: {lo:.3f} {hi:.3f}")
    print({y: round(float(m), 3) for y, m in mean.items()})

    fig, ax = plt.subplots(figsize=(8.4, 4.0))
    ax.axhspan(lo, hi, color=FAINT, alpha=0.7, lw=0)
    ys, ms = np.array(list(mean)), np.array(list(mean.values()))
    ax.plot(ys, ms, color=INK, lw=1.2, zorder=2)
    ax.scatter(ys, ms, s=38, zorder=3, color=[RUST if m < lo else TEAL for m in ms])
    ax.text(
        2007, hi + 0.008, "95th percentile, 2006\u20132019: \u201cextreme fear\u201d above", fontsize=9, color=MUTED
    )
    ax.text(
        2007, lo - 0.028, "5th percentile, 2006\u20132019: \u201cextreme greed\u201d below", fontsize=9, color=MUTED
    )
    for y in (2020, 2021):
        ax.annotate(
            f"{y}: {mean[y]:.3f}", (y, mean[y]), xytext=(-66, -4), textcoords="offset points", fontsize=9.2, color=RUST
        )
    ax.set_xticks(range(2007, 2026, 3))
    ax.set_ylim(0.43, 0.86)
    ax.set_ylabel("equity put/call volume ratio\n(annual mean)", fontsize=9.5, color=MUTED)
    _bare(ax)
    _save(fig)


main()
