# How much of each sentiment indicator the price path already explains: the
# R-squared of a regression of the indicator on trailing 5-, 21-, 63- and 252-day
# market returns, and the addition from the log of 21-day realised volatility.
#
# Run standalone:  uv run --no-project --with matplotlib python <path>

# ruff: noqa: E402
import os

os.environ.setdefault("SOURCE_DATE_EPOCH", "1735689600")

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "path"
matplotlib.rcParams["svg.hashsalt"] = "ts_price_share"
matplotlib.rcParams["font.family"] = ["Helvetica", "Arial", "DejaVu Sans"]

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from ts_common import FAINT, GOLD, GREY, INDICATORS, INK, MUTED, TEAL, ols, panel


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


_LABELS = {
    "breadth": "Breadth\n(industries above 200-day average)",
    "adv10": "Advancing industries\n(10-day average)",
    "vix": "VIX",
    "term": "VIX / VIX3M",
    "pc": "Equity put/call\n(10-day average)",
    "skew": "SKEW",
    "lev": "Leveraged funds,\nS&P 500 futures",
    "am": "Asset managers,\nS&P 500 futures",
}


def main() -> None:
    p = panel()
    rows = []
    for _, key, _ in INDICATORS:
        ok = np.isfinite(p[key]) & np.isfinite(p["controls"]).all(axis=1) & (p["dates"] >= 19900101)
        c = p["controls"][ok]
        rows.append((_LABELS[key], ols(p[key][ok], c[:, :4])[2], ols(p[key][ok], c)[2]))
    rows.sort(key=lambda r: r[2])
    y = np.arange(len(rows))
    fig, ax = plt.subplots(figsize=(8.4, 5.0))
    ret, both = np.array([r[1] for r in rows]), np.array([r[2] for r in rows])
    ax.barh(y, np.ones(len(rows)), color=FAINT, height=0.62, label="not explained")
    ax.barh(y, ret, color=TEAL, height=0.62, label="trailing returns")
    ax.barh(y, both - ret, left=ret, color=GOLD, height=0.62, label="added by realised volatility")
    for yi, b in zip(y, both, strict=True):
        ax.text(b + 0.012, yi, f"{b:.0%}", va="center", fontsize=9.5, color=INK)
    ax.set_yticks(y, [r[0] for r in rows], fontsize=9.2)
    ax.set_xlim(0, 1)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0%", "25%", "50%", "75%", "100%"])
    ax.set_xlabel("share of the indicator's daily variance", fontsize=9.5, color=MUTED)
    ax.legend(loc="lower center", bbox_to_anchor=(0.4, 1.0), ncol=3, frameon=False, fontsize=9.2)
    _bare(ax)
    _save(fig)


main()
