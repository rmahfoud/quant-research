# Forward returns after sentiment extremes. Left: next 21-day excess return after
# extreme fear, neutral readings and extreme greed, by indicator, 1990-2025. Right:
# extreme fear in industry breadth in four separate periods, averaged over every
# signal day and over the first day of each episode only.
#
# Run standalone:  uv run --no-project --with matplotlib python <path>

# ruff: noqa: E402
import os

os.environ.setdefault("SOURCE_DATE_EPOCH", "1735689600")

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "path"
matplotlib.rcParams["svg.hashsalt"] = "ts_extremes"
matplotlib.rcParams["font.family"] = ["Helvetica", "Arial", "DejaVu Sans"]

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from ts_common import (
    END,
    GREY,
    INK,
    MUTED,
    RUST,
    TEAL,
    expanding_rank,
    forward_return,
    ols,
    panel,
)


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


_GAP = 63  # signals further apart than this are separate episodes
_ERAS = [(19280101, 19451231), (19460101, 19891231), (19900101, 20071231), (20080101, END)]
_ROWS = [
    ("breadth", "Breadth", 1),
    ("adv10", "Advancers", 1),
    ("vix", "VIX", -1),
    ("term", "VIX/VIX3M", -1),
    ("pc", "Put/call", -1),
]


def _first_days(mask: np.ndarray) -> np.ndarray:
    i = np.flatnonzero(mask)
    return i[np.r_[True, np.diff(i) > _GAP]]


def _extremes(x: np.ndarray, f: np.ndarray, inside: np.ndarray) -> dict[str, float]:
    rank = expanding_rank(np.where(inside, x, np.nan))
    ok = np.isfinite(rank) & np.isfinite(f)
    lo, hi = ok & (rank < 0.1), ok & (rank > 0.9)
    mid = ok & ~lo & ~hi
    first = f[_first_days(lo)]
    t = ols(f[ok], np.column_stack([lo[ok], hi[ok]]).astype(float), lags=42)[1]
    return {
        "fear": f[lo].mean(),
        "mid": f[mid].mean(),
        "greed": f[hi].mean(),
        "first": first.mean(),
        "episodes": len(first),
        "days": int(lo.sum()),
        "sd_fear": f[lo].std(),
        "sd_mid": f[mid].std(),
        "sd_greed": f[hi].std(),
        "t_fear": t[1],
        "t_greed": t[2],
        "t_first": first.mean() / first.std(ddof=1) * len(first) ** 0.5,
    }


def _show(label: str, e: dict[str, float]) -> None:
    print(
        f"{label:22s} fear {100 * e['fear']:5.2f} (sd {100 * e['sd_fear']:4.1f}, t vs neutral {e['t_fear']:5.2f}, {e['days']} days)"
        f"  first days {100 * e['first']:5.2f} (n {e['episodes']}, t {e['t_first']:4.1f})"
        f"  neutral {100 * e['mid']:5.2f} (sd {100 * e['sd_mid']:4.1f})"
        f"  greed {100 * e['greed']:5.2f} (sd {100 * e['sd_greed']:4.1f}, t {e['t_greed']:5.2f})"
    )


def main() -> None:
    p = panel()
    d, f = p["dates"], forward_return(p["excess"], 21)
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.5), width_ratios=[1.25, 1])
    for i, (key, label, sign) in enumerate(_ROWS):
        e = _extremes(sign * p[key], f, d >= 19900101)
        _show(label, e)
        a.plot([100 * e["mid"], 100 * e["fear"]], [-i, -i], color=TEAL, lw=1.2, alpha=0.5, zorder=1)
        a.plot(100 * e["fear"], -i, "o", color=TEAL, ms=9, label="extreme fear" if i == 0 else None)
        a.plot(100 * e["mid"], -i, "|", color=INK, ms=16, mew=2, label="neutral" if i == 0 else None)
        a.plot(100 * e["greed"], -i, "D", color=RUST, ms=7, label="extreme greed" if i == 0 else None)
    a.axvline(0, color=GREY, lw=0.8)
    a.set_yticks([-i for i in range(len(_ROWS))], [r[1] for r in _ROWS], fontsize=9.5)
    a.set_ylim(-len(_ROWS) + 0.4, 0.6)
    a.set_xlabel("next 21-day excess return (%)", fontsize=9.5, color=MUTED)
    a.set_title("By indicator, 1990\u20132025", fontsize=10, color=INK, pad=28)
    a.legend(
        frameon=False,
        fontsize=8.8,
        loc="lower center",
        bbox_to_anchor=(0.5, 0.99),
        ncol=3,
        handletextpad=0.3,
        columnspacing=1.0,
    )

    for i, (lo, hi) in enumerate(_ERAS):
        e = _extremes(p["breadth"], f, (d >= lo) & (d <= hi))
        _show(f"breadth {lo // 10000}-{hi // 10000}", e)
        b.bar(i - 0.2, 100 * e["fear"], 0.38, color=TEAL, label="all signal days" if i == 0 else None)
        b.bar(i + 0.2, 100 * e["first"], 0.38, color=GREY, label="first day of each episode" if i == 0 else None)
    b.axhline(0, color=INK, lw=0.8)
    b.set_xticks(range(4), [f"{lo // 10000}\u2013\n{hi // 10000}" for lo, hi in _ERAS])
    b.set_ylabel("next 21-day excess return (%)", fontsize=9.5, color=MUTED)
    b.set_title("Extreme fear in breadth, by period", fontsize=10, color=INK, pad=28)
    b.legend(
        frameon=False,
        fontsize=8.8,
        loc="lower center",
        bbox_to_anchor=(0.5, 0.99),
        ncol=2,
        handletextpad=0.4,
        columnspacing=1.0,
    )
    for ax in (a, b):
        _bare(ax)
    _save(fig)


main()
