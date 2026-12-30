# A sentiment indicator on a market with no predictability. Daily returns are
# independent; the indicator is half trailing return and half noise. It sits at an
# extreme near about two thirds of the troughs hindsight picks out, and predicts nothing.
#
# Run standalone:  uv run --no-project --with matplotlib python <path>

# ruff: noqa: E402
import os

os.environ.setdefault("SOURCE_DATE_EPOCH", "1735689600")

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "path"
matplotlib.rcParams["svg.hashsalt"] = "ts_hindsight"
matplotlib.rcParams["font.family"] = ["Helvetica", "Arial", "DejaVu Sans"]

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from ts_common import FAINT, GREY, INK, MUTED, RUST, SEED, TEAL, forward_return, rolling_mean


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


_DAYS = 500_000
_WINDOW = 2_000
_SWING = 63  # a trough is the lowest close within this many days on either side
_MU, _SD = 0.0003, 0.01


def _simulate() -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(SEED)
    r = rng.normal(_MU, _SD, _DAYS)
    past = rolling_mean(r, 21) * 21
    past[:21] = 0.0
    past = (past - past.mean()) / past.std()
    noise = np.zeros(_DAYS)
    shock = rng.normal(0, 1, _DAYS)
    for t in range(1, _DAYS):
        noise[t] = 0.8 * noise[t - 1] + 0.6 * shock[t]
    return r, (past + noise) / np.sqrt(2)


def _troughs(level: np.ndarray) -> np.ndarray:
    wide = np.lib.stride_tricks.sliding_window_view(level, 2 * _SWING + 1)
    return np.flatnonzero(wide.argmin(axis=1) == _SWING) + _SWING


def main() -> None:
    r, s = _simulate()
    level = np.cumsum(r)
    cut = np.quantile(s, 0.1)
    low = s < cut
    tr = _troughs(level)
    near_low = np.array([low[max(t - 5, 0) : t + 6].any() for t in tr])
    near_trough = np.zeros(_DAYS, bool)
    for t in tr:
        near_trough[max(t - 5, 0) : t + 6] = True
    f = forward_return(r, 21)
    ok = np.isfinite(f)
    print(f"troughs {len(tr)}, one every {_DAYS / len(tr):.0f} days")
    print(
        f"R-squared of the indicator on the trailing 21-day return: {np.corrcoef(s[21:], (rolling_mean(r, 21) * 21)[21:])[0, 1] ** 2:.2f}"
    )
    print(f"P(extreme fear within 5 days | trough) = {near_low.mean():.0%}")
    print(f"P(trough within 5 days | extreme fear) = {near_trough[low].mean():.0%}; any day {near_trough.mean():.0%}")
    print(f"next 21-day return: after extreme fear {100 * f[ok & low].mean():.2f}%, all days {100 * f[ok].mean():.2f}%")

    a = 101_000
    w = slice(a, a + _WINDOW)
    fig, (top, bot) = plt.subplots(2, 1, figsize=(8.4, 5.2), sharex=True, height_ratios=[1.5, 1])
    x = np.arange(_WINDOW)
    top.plot(x, 100 * np.exp(level[w] - level[a]), color=INK, lw=1.0)
    t_in = tr[(tr >= a) & (tr < a + _WINDOW)]
    top.plot(
        t_in - a, 100 * np.exp(level[t_in] - level[a]), "v", color=RUST, ms=7, label="trough, identified in hindsight"
    )
    top.set_ylabel("simulated price", fontsize=9.5, color=MUTED)
    top.legend(frameon=False, fontsize=9.2, loc="upper right")
    bot.plot(x, s[w], color=GREY, lw=0.8)
    bot.fill_between(x, cut, s[w], where=s[w] < cut, color=TEAL, lw=0.6, label="extreme fear (lowest 10% of readings)")
    bot.axhline(cut, color=TEAL, lw=0.8, ls="--")
    for t in t_in - a:
        for ax in (top, bot):
            ax.axvline(t, color=FAINT, lw=1.0, zorder=0)
    bot.set_ylabel("sentiment (z-score)", fontsize=9.5, color=MUTED)
    bot.set_xlabel("trading day", fontsize=9.5, color=MUTED)
    bot.set_ylim(-4.6, 3.2)
    bot.legend(frameon=False, fontsize=9.2, loc="lower left")
    for ax in (top, bot):
        _bare(ax)
        ax.set_xlim(0, _WINDOW)
    _save(fig)


main()
