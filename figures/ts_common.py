# Shared data, indicators and regressions for the worked examples in
# technical_sentiment.md (ts_*.py). Run this file directly to print every number
# the chapter quotes from them.
#
# Data, all public and downloaded (then cached in the system temp directory)
# rather than committed, and pinned to end in December 2025:
#   - the daily US market return and the 49 value-weighted industry portfolios
#     from the Kenneth French data library;
#   - the Cboe VIX, VIX3M and SKEW indexes from Cboe's public history files;
#   - the Cboe equity put/call volume ratio from Cboe's public archive file,
#     which stops on 4 October 2019;
#   - weekly trader positions in E-mini S&P 500 futures from the CFTC's Traders
#     in Financial Futures report.
#
# Run standalone:  uv run --no-project --with matplotlib python <path>

import io
import json
import tempfile
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

INK = "#10171B"
MUTED = "#58666E"
TEAL = "#0B6E75"
RUST = "#A8452B"
GREY = "#8A979D"
FAINT = "#DCE4E6"
GOLD = "#B07D1A"

_A = 252
END = 20251231
SEED = 20261227
_CACHE = Path(tempfile.gettempdir()) / "quant_research_sentiment"
_FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
_CBOE = "https://cdn.cboe.com/api/global/us_indices/daily_prices/{}_History.csv"
_PUT_CALL = "https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/equitypc.csv"
_COT = "https://publicreporting.cftc.gov/resource/gpe5-46if.json?"

_MIN_HISTORY = 3 * _A  # burn-in before an expanding percentile is used
_PAST = (5, 21, 63, 252)  # trailing-return windows in the price-path control

# Annual means of the Cboe equity put/call ratio. 2007-2018 come from the archive
# file; later years were averaged from Cboe's daily market statistics pages, which
# are not published as one file.
EQUITY_PC_LATER = {2019: 0.630, 2020: 0.542, 2021: 0.475, 2022: 0.687, 2023: 0.686, 2024: 0.619, 2025: 0.578}


# ---------------------------------------------------------------------------
# Data


def _fetch(url: str, name: str) -> bytes:
    _CACHE.mkdir(exist_ok=True)
    path = _CACHE / name
    if not path.exists():
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())
    return path.read_bytes()


def _french(name: str) -> tuple[np.ndarray, np.ndarray]:
    # The first table of a daily French file, in decimals, missing values as NaN.
    with zipfile.ZipFile(io.BytesIO(_fetch(_FRENCH + name, name))) as z:
        text = z.read(z.namelist()[0]).decode("latin-1")
    dates, rows = [], []
    for line in text.splitlines():
        cells = [c.strip() for c in line.split(",")]
        if not (cells[0].isdigit() and len(cells[0]) == 8):
            if rows:
                break
            continue
        if int(cells[0]) > END:
            break
        dates.append(int(cells[0]))
        rows.append([float(c) for c in cells[1:]])
    x = np.array(rows)
    x[x <= -99] = np.nan
    return np.array(dates), x / 100


def _load_market() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    dates, x = _french("F-F_Research_Data_Factors_daily_CSV.zip")
    return dates, x[:, 0] + x[:, -1], x[:, -1]


def _parse_day(s: str) -> int:
    m, d, y = (int(p) for p in s.split("/"))
    return y * 10000 + m * 100 + d


def _load_cboe(symbol: str) -> dict[int, float]:
    out = {}
    for line in _fetch(_CBOE.format(symbol), f"cboe_{symbol}.csv").decode().splitlines()[1:]:
        cells = line.split(",")
        if (day := _parse_day(cells[0])) <= END:
            out[day] = float(cells[-1])
    return out


def load_put_call() -> dict[int, float]:
    out = {}
    for line in _fetch(_PUT_CALL, "equitypc.csv").decode("latin-1").splitlines():
        cells = line.split(",")
        if cells[0].count("/") == 2 and cells[0][0].isdigit():
            out[_parse_day(cells[0])] = float(cells[2]) / float(cells[1])
    return out


def _load_positions() -> dict[int, tuple[float, float]]:
    # Net position over open interest, for leveraged funds and asset managers, keyed
    # by the Friday the report is published (positions are as of Tuesday).
    query = urllib.parse.urlencode({"cftc_contract_market_code": "13874A", "$limit": 5000})
    out = {}
    for r in json.loads(_fetch(_COT + query, "cot_es.json")):
        day = np.datetime64(r["report_date_as_yyyy_mm_dd"][:10]) + 3
        key = int(str(day).replace("-", ""))
        oi = float(r["open_interest_all"])
        lev = float(r["lev_money_positions_long"]) - float(r["lev_money_positions_short"])
        am = float(r["asset_mgr_positions_long"]) - float(r["asset_mgr_positions_short"])
        if key <= END:
            out[key] = (lev / oi, am / oi)
    return out


def _asof(dates: np.ndarray, series: dict[int, float], stale: int = 10) -> np.ndarray:
    # The last value on or before each date, blank once it is `stale` calendar days old.
    keys = np.array(sorted(series))
    vals = np.array([series[k] for k in keys])
    i = np.searchsorted(keys, dates, side="right") - 1
    out = np.where(i >= 0, vals[np.clip(i, 0, None)], np.nan)
    gap = _to_day(dates) - _to_day(keys[np.clip(i, 0, None)])
    out[(i < 0) | (gap.astype(int) > stale)] = np.nan
    return out


def _to_day(d: np.ndarray) -> np.ndarray:
    return np.array([f"{x // 10000:04d}-{x // 100 % 100:02d}-{x % 100:02d}" for x in d], dtype="datetime64[D]")


# ---------------------------------------------------------------------------
# Transforms


def rolling_mean(x: np.ndarray, n: int) -> np.ndarray:
    # Trailing mean over n rows, NaN unless all n are present.
    ok = np.isfinite(x)
    c = np.cumsum(np.concatenate([np.zeros((1, *x.shape[1:])), np.where(ok, x, 0.0)]), axis=0)
    k = np.cumsum(np.concatenate([np.zeros((1, *x.shape[1:])), ok]), axis=0)
    out = np.full(x.shape, np.nan)
    s, m = c[n:] - c[:-n], k[n:] - k[:-n]
    out[n - 1 :] = np.where(m == n, s / n, np.nan)
    return out


def _trailing_return(logr: np.ndarray, n: int) -> np.ndarray:
    return rolling_mean(logr, n) * n


def forward_return(logr: np.ndarray, h: int) -> np.ndarray:
    # Log return over rows t+1..t+h.
    out = np.full(len(logr), np.nan)
    c = np.concatenate([[0.0], np.cumsum(logr)])
    out[: len(logr) - h] = c[1 + h :] - c[1 : len(logr) - h + 1]
    return out


def _breadth(industries: np.ndarray, n: int = 200) -> np.ndarray:
    # Share of industries whose total-return index is above its n-day average.
    level = np.exp(np.nancumsum(np.log1p(industries), axis=0))
    level[~np.isfinite(industries)] = np.nan
    ma = rolling_mean(level, n)
    ok = np.isfinite(ma)
    return np.where(
        ok.sum(axis=1) >= 30, (np.where(ok, level > ma, False)).sum(axis=1) / np.maximum(ok.sum(axis=1), 1), np.nan
    )


def expanding_rank(x: np.ndarray, burn: int = _MIN_HISTORY) -> np.ndarray:
    # Percentile of x[t] within its own history up to and including t.
    import bisect

    out, seen = np.full(len(x), np.nan), []
    for t, v in enumerate(x):
        if not np.isfinite(v):
            continue
        bisect.insort(seen, v)
        if len(seen) >= burn:
            out[t] = (bisect.bisect_left(seen, v) + bisect.bisect_right(seen, v)) / 2 / len(seen)
    return out


# ---------------------------------------------------------------------------
# Regression


def ols(y: np.ndarray, x: np.ndarray, lags: int = 0) -> tuple[np.ndarray, np.ndarray, float, np.ndarray]:
    # Coefficients (intercept first), Newey-West t-statistics, R-squared, residuals.
    z = np.column_stack([np.ones(len(y)), x])
    inv = np.linalg.inv(z.T @ z)
    b = inv @ z.T @ y
    e = y - z @ b
    g = z * e[:, None]
    s = g.T @ g
    for k in range(1, lags + 1):
        c = g[k:].T @ g[:-k]
        s += (1 - k / (lags + 1)) * (c + c.T)
    v = inv @ s @ inv
    return b, b / np.sqrt(np.diag(v)), 1 - e.var() / y.var(), e


def _oos_r2(y: np.ndarray, x: np.ndarray, h: int, burn: int = 5 * _A) -> float:
    # Out-of-sample R-squared against the expanding mean; a forecast made at t uses
    # only outcomes that had been realised by t. Refitted every 21 rows.
    err, base = 0.0, 0.0
    for t in range(burn, len(y), 21):
        past = slice(0, t - h)
        z = np.column_stack([np.ones(t - h), x[past]])
        b = np.linalg.lstsq(z, y[past], rcond=None)[0]
        hi = min(t + 21, len(y))
        f = b[0] + x[t:hi] @ b[1:]
        err += ((y[t:hi] - f) ** 2).sum()
        base += ((y[t:hi] - y[past].mean()) ** 2).sum()
    return 1 - err / base


# ---------------------------------------------------------------------------
# The panel


def panel() -> dict[str, np.ndarray]:
    dates, mkt, rf = _load_market()
    logr = np.log1p(mkt)
    ind_dates, ind = _french("49_Industry_Portfolios_daily_CSV.zip")
    row = {d: i for i, d in enumerate(ind_dates)}
    ind = ind[[row[d] for d in dates]]
    pos = _load_positions()
    vix = _asof(dates, _load_cboe("VIX"))
    out = {
        "dates": dates,
        "logr": logr,
        "excess": logr - np.log1p(rf),
        "rv": np.sqrt(rolling_mean(logr**2, 21) * _A),
        "breadth": _breadth(ind),
        "adv10": rolling_mean((ind > 0).sum(axis=1) / np.maximum(np.isfinite(ind).sum(axis=1), 1), 10),
        "vix": np.log(vix),
        "term": np.log(vix / _asof(dates, _load_cboe("VIX3M"))),
        "skew": _asof(dates, _load_cboe("SKEW")),
        "pc": np.log(rolling_mean(_asof(dates, load_put_call(), 5), 10)),
        "lev": _asof(dates, {k: v[0] for k, v in pos.items()}),
        "am": _asof(dates, {k: v[1] for k, v in pos.items()}),
    }
    out["controls"] = np.column_stack([*(_trailing_return(logr, n) for n in _PAST), np.log(out["rv"])])
    return out


# Name, panel key, and the sign that makes a high value mean optimism.
INDICATORS = [
    ("Breadth: industries above 200-day average", "breadth", 1),
    ("Advancing industries, 10-day average", "adv10", 1),
    ("VIX (log)", "vix", -1),
    ("VIX / VIX3M (log)", "term", -1),
    ("Equity put/call, 10-day average (log)", "pc", -1),
    ("SKEW", "skew", -1),
    ("Leveraged-fund net position, S&P 500 futures", "lev", 1),
    ("Asset-manager net position, S&P 500 futures", "am", 1),
]


def _year(day: int) -> str:
    return f"{day // 10000}-{day // 100 % 100:02d}"


def _clusters(mask: np.ndarray, gap: int = 63) -> int:
    # Signals more than `gap` rows apart count as separate episodes.
    i = np.flatnonzero(mask)
    return 0 if len(i) == 0 else 1 + int((np.diff(i) > gap).sum())


def _report(start: int = 19900101) -> None:
    p = panel()
    d = p["dates"]
    print(f"{'indicator':46s} sample            n   R2 on price path (ret, +vol)")
    for name, key, sign in INDICATORS:
        x = sign * p[key]
        ok = np.isfinite(x) & np.isfinite(p["controls"]).all(axis=1) & (d >= start)
        r_ret = ols(x[ok], p["controls"][ok][:, :4])[2]
        r_all = ols(x[ok], p["controls"][ok])[2]
        ac = np.corrcoef(x[ok][:-21], x[ok][21:])[0, 1]
        print(
            f"{name:46s} {_year(d[ok][0])}..{_year(d[ok][-1])} {ok.sum():5d}  {r_ret:5.2f} {r_all:5.2f}   21d autocorr {ac:4.2f}"
        )

    for h in (21, 63):
        fwd = forward_return(p["excess"], h)
        print(f"\nForecast of the next {h}-day excess return; slope in % per 1 sd of optimism")
        print(f"{'indicator':46s} raw: slope  t   R2%  OOS%  | residual: slope  t   OOS%")
        for name, key, sign in INDICATORS:
            x = sign * p[key]
            ok = np.isfinite(x) & np.isfinite(p["controls"]).all(axis=1) & np.isfinite(fwd) & (d >= start)
            xs, y, c = x[ok], fwd[ok], p["controls"][ok]
            z = (xs - xs.mean()) / xs.std()
            b, t, r2, _ = ols(y, z[:, None], lags=int(1.5 * h))
            e = ols(xs, c)[3]
            e = e / e.std()
            be, te, _, _ = ols(y, e[:, None], lags=int(1.5 * h))
            print(
                f"{name:46s} {100 * b[1]:8.2f} {t[1]:5.2f} {100 * r2:5.1f} {100 * _oos_r2(y, z[:, None], h):6.1f}"
                f"  |      {100 * be[1]:8.2f} {te[1]:5.2f} {100 * _oos_r2(y, e[:, None], h):6.1f}"
            )

    fwd = forward_return(p["excess"], 21)
    print("\nNext 21-day excess return (%) by expanding percentile of optimism")
    print(f"{'indicator':46s}   fear<10%: mean hit days episodes |  middle | greed>90%: mean hit days episodes")
    for name, key, sign in INDICATORS:
        rank = expanding_rank(np.where(d >= start, sign * p[key], np.nan))
        ok = np.isfinite(rank) & np.isfinite(fwd)
        lo, hi, mid = ok & (rank < 0.1), ok & (rank > 0.9), ok & (rank >= 0.1) & (rank <= 0.9)
        cell = lambda m: (
            f"{100 * fwd[m].mean():6.2f} {(fwd[m] > 0).mean():4.0%} {m.sum():5d} {_clusters(m):3d}"
            if m.any()
            else "   -"
        )
        print(f"{name:46s}   {cell(lo)} | {100 * fwd[mid].mean():5.2f} | {cell(hi)}")


def _report_counts(start: int = 19900101) -> None:
    # Numbers the text quotes on drift, composites, episodes and base rates.
    p = panel()
    d, logr = p["dates"], p["logr"]
    inside = d >= start
    f21, f63 = forward_return(p["excess"], 21), forward_return(p["excess"], 63)
    m = inside & np.isfinite(f21)
    print(f"\nall days since 1990: next 21-day excess return {100 * f21[m].mean():.2f}% (sd {100 * f21[m].std():.1f})")

    skew = expanding_rank(np.where(inside, -p["skew"], np.nan))
    ok = np.isfinite(skew)
    print(f"SKEW: share of days in its highest expanding decile {(skew[ok] < 0.1).mean():.0%}")
    print(
        "SKEW annual means", {y: round(float(np.nanmean(p["skew"][d // 10000 == y])), 1) for y in range(1990, 2026, 5)}
    )

    both = inside & np.isfinite(p["skew"]) & np.isfinite(p["vix"])
    every = both & np.all([np.isfinite(p[key]) for _, key, _ in INDICATORS], axis=0)
    for name, m in (("since 1990", both), ("with all indicators available", every)):
        print(f"correlation of SKEW with the log VIX, {name}: {np.corrcoef(p['skew'][m], p['vix'][m])[0, 1]:.2f}")
    print(
        "asset managers' net position / open interest, annual means",
        {y: round(float(np.nanmean(p["am"][d // 10000 == y])), 2) for y in (2016, 2025)},
    )

    vix = np.exp(p["vix"])
    i = np.flatnonzero(inside & (vix >= 40))
    first = i[np.r_[True, np.diff(i) > 63]]
    print(f"VIX closes at 40 or more: {len(i)} days, {len(first)} episodes")
    for t in first:
        print(f"  {d[t]}  VIX {vix[t]:.1f}  21d {100 * f21[t]:6.1f}%  63d {100 * f63[t]:6.1f}%")
    for name, f in (("21d", f21), ("63d", f63)):
        x = 100 * f[first]
        print(
            f"  {name}: mean {x.mean():.1f}%, sd {x.std(ddof=1):.1f}, t {x.mean() / x.std(ddof=1) * len(x) ** 0.5:.1f}, up {int((x > 0).sum())}"
        )

    level = np.exp(np.cumsum(logr))
    parts = {
        "price / 125-day average": level / rolling_mean(level, 125),
        "breadth": p["breadth"],
        "advancers": p["adv10"],
        "VIX / 50-day average": -vix / rolling_mean(vix, 50),
        "VIX": -vix,
    }
    ranks = [expanding_rank(np.where(inside, x, np.nan)) for x in parts.values()]
    comp = np.mean(ranks, axis=0)
    ok = np.isfinite(comp) & np.isfinite(p["controls"]).all(axis=1)
    corr = np.corrcoef(np.column_stack(list(parts.values()))[ok].T)
    w = np.linalg.eigvalsh(corr)
    print(
        f"five-part composite: R2 on returns {ols(comp[ok], p['controls'][ok][:, :4])[2]:.2f}, with volatility {ols(comp[ok], p['controls'][ok])[2]:.2f}"
    )
    print(f"  first component {w[-1] / w.sum():.0%} of variance; effective number {w.sum() ** 2 / (w**2).sum():.1f}")

    for h in (21, 252):
        f = forward_return(logr, h)
        m = (d >= 19500101) & np.isfinite(f)
        print(f"market higher after {h} days, 1950-2025: {(f[m] > 0).mean():.1%}")
    dv = np.r_[np.nan, np.diff(p["vix"])]
    m = inside & np.isfinite(dv)
    print(f"correlation of daily log VIX change with the same day's return {np.corrcoef(dv[m], logr[m])[0, 1]:.2f}")


if __name__ == "__main__":
    _report()
    _report_counts()
