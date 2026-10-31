# Shared data and numbers for the worked examples in credit_markets.md (cm_*.py).
# Run this file directly to print every number the chapter quotes from it.
#
# Data, all public and downloaded (then cached in the system temp directory)
# rather than committed, and pinned to end in June 2026 so the printed tables
# are stable, though later revisions of the source files can move them slightly:
#   - from FRED: Moody's BAA and AAA yields, GS10, USREC, INDPRO, PAYEMS, UNRATE,
#     T10Y3M, the Senior Loan Officer series DRTSCILM, and the Financial Accounts
#     debt levels and holder series;
#   - the Gilchrist-Zakrajsek spread and excess bond premium from the Federal Reserve;
#   - the monthly US market factor from the Kenneth French data library.
#
# Run standalone:  uv run --no-project --with matplotlib python <path>

import io
import tempfile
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

END = 202606
CACHE = Path(tempfile.gettempdir()) / "quant_research_credit"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={}"
EBP = "https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv"
FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip"


def _fetch(url: str, name: str) -> bytes:
    CACHE.mkdir(exist_ok=True)
    path = CACHE / name
    if not path.exists():
        # FRED rejects browser user agents from scripts; the default one works.
        headers = {} if "fred" in url else {"User-Agent": "Mozilla/5.0"}
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120) as r:
            path.write_bytes(r.read())
    return path.read_bytes()


def fred(series: str) -> dict[int, float]:
    # yyyymm -> value of the last observation in that month.
    out: dict[int, float] = {}
    for line in _fetch(FRED.format(series), f"{series}.csv").decode().splitlines()[1:]:
        day, value = line.split(",")
        ym = int(day[:4] + day[5:7])
        if value not in ("", ".") and ym <= END:
            out[ym] = float(value)
    return out


def load_ebp() -> tuple[dict[int, float], dict[int, float]]:
    gz, ebp = {}, {}
    for line in _fetch(EBP, "ebp.csv").decode().splitlines()[1:]:
        cells = line.split(",")
        ym = int(cells[0][:4] + cells[0][5:7])
        if ym <= END:
            gz[ym], ebp[ym] = float(cells[1]), float(cells[2])
    return gz, ebp


def load_market() -> tuple[dict[int, float], dict[int, float]]:
    # Monthly excess market return and risk-free rate, decimals.
    raw = _fetch(FRENCH, "ff_monthly.zip")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        text = z.read(z.namelist()[0]).decode("latin-1")
    mkt, rf = {}, {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.split(",")]
        if len(cells) >= 5 and cells[0].isdigit() and len(cells[0]) == 6:
            ym = int(cells[0])
            if ym <= END:
                mkt[ym], rf[ym] = float(cells[1]) / 100, float(cells[4]) / 100
        elif mkt and cells[0] == "":
            break
    return mkt, rf


def add_months(ym: int, k: int) -> int:
    n = ym // 100 * 12 + ym % 100 - 1 + k
    return n // 12 * 100 + n % 12 + 1


def months(start: int, end: int) -> list[int]:
    out = [start]
    while out[-1] < end:
        out.append(add_months(out[-1], 1))
    return out


def baa_spread() -> dict[int, float]:
    baa, gs10 = fred("BAA"), fred("GS10")
    return {m: baa[m] - gs10[m] for m in baa if m in gs10}


def _baa_aaa() -> dict[int, float]:
    baa, aaa = fred("BAA"), fred("AAA")
    return {m: baa[m] - aaa[m] for m in baa if m in aaa}


def recession_peaks(start: int = 195301) -> list[int]:
    # The last expansion month before each recession (the NBER peak).
    rec = fred("USREC")
    ms = sorted(rec)
    return [ms[i - 1] for i in range(1, len(ms)) if rec[ms[i]] == 1 and rec[ms[i - 1]] == 0 and ms[i - 1] >= start]


def ols(y: np.ndarray, x: np.ndarray, lag: int) -> tuple[np.ndarray, np.ndarray, float]:
    # OLS with an intercept and Newey-West t-statistics with the given lag.
    X = np.column_stack([np.ones(len(y)), x])
    xtx = np.linalg.inv(X.T @ X)
    b = xtx @ X.T @ y
    e = y - X @ b
    u = X * e[:, None]
    S = u.T @ u
    for k in range(1, lag + 1):
        G = u[k:].T @ u[:-k]
        S = S + (1 - k / (lag + 1)) * (G + G.T)
    t = b / np.sqrt(np.diag(xtx @ S @ xtx))
    return b, t, 1 - e.var() / y.var()


def auc(score: np.ndarray, label: np.ndarray) -> float:
    pos, neg = score[label == 1], score[label == 0]
    return float(np.mean([(p > neg).mean() + 0.5 * (p == neg).mean() for p in pos]))


def _forward_change(series: dict[int, float], h: int) -> dict[int, float]:
    # Annualized forward log growth over h months, percent.
    return {
        m: 100 * (12 / h) * np.log(series[add_months(m, h)] / series[m]) for m in series if add_months(m, h) in series
    }


def _align(*ds: dict[int, float]) -> list[int]:
    keys = set(ds[0])
    for d in ds[1:]:
        keys &= set(d)
    return sorted(keys)


def _macro_regressions() -> None:
    gz, ebp = load_ebp()
    term = fred("T10Y3M")
    # Monthly T10Y3M starts in 1982; the regression sample is set by it.
    baa = baa_spread()
    ip, pay = fred("INDPRO"), fred("PAYEMS")
    for name, target in [("IP", ip), ("payrolls", pay)]:
        fwd = _forward_change(target, 12)
        ms = _align(fwd, gz, ebp, term, baa)
        y = np.array([fwd[m] for m in ms])
        print(f"\n{name} next-12m growth, {ms[0]}-{ms[-1]}, n={len(ms)}")
        specs = {
            "term": [term],
            "Baa-10y": [baa],
            "GZ": [gz],
            "EBP": [ebp],
            "term+EBP": [term, ebp],
            "term+GZ": [term, gz],
        }
        for label, regs in specs.items():
            x = np.column_stack([[r[m] for m in ms] for r in regs])
            x = (x - x.mean(0)) / x.std(0)
            b, t, r2 = ols(y, x, 18)
            coefs = " ".join(f"{bi:+.2f} (t={ti:+.1f})" for bi, ti in zip(b[1:], t[1:], strict=False))
            print(f"  {label:10s} per-1sd {coefs}  R2={r2:.3f}")
    rec = fred("USREC")
    ahead = {
        m: float(any(rec.get(add_months(m, k), 0) == 1 for k in range(1, 13))) for m in rec if add_months(m, 12) in rec
    }
    ms = [m for m in _align(ahead, gz, ebp, term, baa) if rec[m] == 0]
    lab = np.array([ahead[m] for m in ms])
    print(f"\nRecession starting or under way in next 12m, expansion months only, n={len(ms)}, pos={lab.mean():.3f}")
    for label, r, sign in [("term", term, -1), ("Baa-10y", baa, 1), ("GZ", gz, 1), ("EBP", ebp, 1)]:
        print(f"  AUC {label:8s} {auc(sign * np.array([r[m] for m in ms]), lab):.3f}")


def _sloos() -> None:
    s = fred("DRTSCILM")
    pay = fred("PAYEMS")
    fwd = _forward_change(pay, 12)
    ms = _align(s, fwd)
    y, x = np.array([fwd[m] for m in ms]), np.array([s[m] for m in ms])
    z = (x - x.mean()) / x.std()
    b, t, r2 = ols(y, z[:, None], 6)
    print(
        f"\nSLOOS C&I tightening {ms[0]}-{ms[-1]} n={len(ms)}, mean={x.mean():.1f} sd={x.std():.1f} max={x.max():.1f} last={s[max(s)]}"
    )
    print(f"  next-12m payroll growth per 1sd {b[1]:+.2f} (t={t[1]:+.1f}) R2={r2:.3f}")
    rec = fred("USREC")
    above = [m for m in s if s[m] >= 30]
    eps = [m for m in above if add_months(m, -3) not in above]
    print("  episodes first quarter >=30:", eps)
    print("  recession within 12 months of each:", [any(rec.get(add_months(m, k), 0) for k in range(13)) for m in eps])


def _event_study() -> None:
    gz, ebp = load_ebp()
    baa = baa_spread()
    mkt, rf = load_market()
    peaks = recession_peaks()
    print("\nNBER peaks since 1953:", peaks)
    for name, d, ps in [
        ("Baa-10y", baa, peaks),
        ("GZ", gz, [p for p in peaks if p >= 197401]),
        ("EBP", ebp, [p for p in peaks if p >= 197401]),
    ]:
        rows = []
        for k in (-24, -12, -6, 0, 6, 12, 24):
            vals = [d[add_months(p, k)] for p in ps if add_months(p, k) in d]
            rows.append(f"{k:+d}:{np.median(vals):.2f}")
        print(f"  {name} median around peak ({len(ps)} peaks) ", " ".join(rows))
    level = {}
    cur = 1.0
    for m in sorted(mkt):
        cur *= 1 + mkt[m] + rf[m]
        level[m] = cur
    print("  NBER peak | GZ -12m, at peak, max over [-6,+18] (month) | EBP at peak | equity peak, trough, drawdown")
    for p in [x for x in peaks if x >= 197311]:
        w = [m for m in months(add_months(p, -6), add_months(p, 18)) if m in gz]
        gzmax = max(w, key=lambda m: gz[m])
        w2 = [m for m in months(add_months(p, -12), add_months(p, 24)) if m in level]
        best = (0.0, w2[0], w2[0])
        for a in w2:
            for b in w2:
                if b > a and level[b] / level[a] - 1 < best[0]:
                    best = (level[b] / level[a] - 1, a, b)
        print(
            f"  {p} GZ {gz.get(add_months(p, -12), float('nan')):.2f} {gz[p]:.2f} max {gz[gzmax]:.2f} ({gzmax}) EBP {ebp[p]:+.2f} eq {best[1]} {best[2]} {best[0]:+.2f}"
        )
    # Widening alarms: GZ up at least 75 bp over 6 months, first month of each episode.
    rec = fred("USREC")
    ms = [m for m in sorted(gz) if add_months(m, -6) in gz]
    fired = [m for m in ms if gz[m] - gz[add_months(m, -6)] >= 0.75]
    eps = [m for m in fired if all(add_months(m, -k) not in fired for k in range(1, 13))]
    print(
        "  GZ +75bp in 6m episodes (first month, recession within 12m or already under way, next-12m total eq return, prior 6m eq return):"
    )
    for m in eps:
        r = any(rec.get(add_months(m, k), 0) for k in range(13))
        f = level.get(add_months(m, 12))
        print(
            f"   {m} rec={r} gz={gz[m]:.2f} next12={f / level[m] - 1 if f else float('nan'):+.2f} prior6={level[m] / level[add_months(m, -6)] - 1:+.2f}"
        )


def _equity_links() -> None:
    gz, ebp = load_ebp()
    baa = baa_spread()
    mkt, rf = load_market()
    ms = sorted(set(gz) & set(mkt))
    ms = [m for m in ms if add_months(m, -1) in gz]
    dgz = np.array([gz[m] - gz[add_months(m, -1)] for m in ms])
    r = np.array([mkt[m] for m in ms])
    print(f"\nEquity excess vs GZ change {ms[0]}-{ms[-1]} n={len(ms)}")
    print(f"  contemporaneous corr {np.corrcoef(dgz, r)[0, 1]:+.3f}")
    for k in (-3, -2, -1, 1, 2, 3):
        a, b = (dgz[-k:], r[:k]) if k < 0 else (dgz[:-k], r[k:])
        print(f"  corr(dGZ_t, r_t+{k}) {np.corrcoef(a, b)[0, 1]:+.3f}")
    b, t, r2 = ols(dgz, r[:, None], 3)
    print(f"  dGZ on r: beta {b[1]:.2f} pp per 100% (t={t[1]:.1f}) R2={r2:.3f}; by -10% month {b[1] * -0.10:+.2f} pp")
    down = r < np.quantile(r, 0.1)
    print(
        f"  worst decile eq months avg r={r[down].mean():+.3f} avg dGZ={dgz[down].mean():+.3f}; other avg dGZ={dgz[~down].mean():+.3f}"
    )
    # Predictive: forward excess equity return on spread levels.
    for h in (1, 12, 36):
        print(f"  forward {h}m annualized excess equity return regressions:")
        fwd = {}
        for m in mkt:
            ws = [add_months(m, i) for i in range(1, h + 1)]
            if all(w in mkt for w in ws):
                fwd[m] = sum(mkt[w] for w in ws) * 12 / h * 100
        for name, d in [("GZ", gz), ("EBP", ebp), ("Baa-10y", baa)]:
            ms2 = _align(fwd, d)
            y = np.array([fwd[m] for m in ms2])
            x = np.array([d[m] for m in ms2])
            z = (x - x.mean()) / x.std()
            bb, tt, rr = ols(y, z[:, None], max(h + h // 2, 1))
            print(f"    {name:8s} {ms2[0]}-{ms2[-1]} n={len(ms2)} per-1sd {bb[1]:+.2f} (t={tt[1]:+.1f}) R2={rr:.3f}")
    fwd = {
        m: sum(mkt[add_months(m, i)] for i in range(1, 13)) * 100
        for m in mkt
        if all(add_months(m, i) in mkt for i in range(1, 13))
    }
    ms2 = _align(fwd, gz)
    x = np.array([gz[m] for m in ms2])
    qs = np.quantile(x, [0.25, 0.5, 0.75])
    bins = np.digitize(x, qs)
    y = np.array([fwd[m] for m in ms2])
    # Next-month volatility of equity by GZ quartile.
    nxt = np.array([mkt.get(add_months(m, 1), np.nan) for m in ms2])
    print(f"  GZ quartile cutoffs {qs.round(2)}")
    for q in range(4):
        print(
            f"   Q{q + 1} n={np.sum(bins == q)} next-12m mean {y[bins == q].mean():+.1f}% sd(next month)*sqrt12 {np.nanstd(nxt[bins == q]) * 100 * 12**0.5:.1f}% worst-12m {y[bins == q].min():+.1f}%"
        )
    # Same with change in spread over prior 6 months.
    ms3 = [m for m in ms2 if add_months(m, -6) in gz]
    ch = np.array([gz[m] - gz[add_months(m, -6)] for m in ms3])
    y3 = np.array([fwd[m] for m in ms3])
    wide = np.array([gz[m] for m in ms3]) > qs[1]
    rising = ch > 0
    print("  GZ state next-12m excess equity (level vs median, 6m change):")
    for a, an in [(False, "low"), (True, "high")]:
        for c, cn in [(False, "falling"), (True, "rising")]:
            sel = (wide == a) & (rising == c)
            print(f"    {an}/{cn} share={sel.mean():.2f} mean {y3[sel].mean():+.1f}% worst {y3[sel].min():+.1f}%")


def stocks() -> None:
    # Levels, billions of USD, latest quarter on or before the pin.
    names = {
        "GFDEBTN": ("federal debt total (millions)", 1e3),
        "FYGFDPUN": ("federal debt held by public", 1),
        "FDHBFIN": ("federal debt held by foreign", 1),
        "FDHBFRBN": ("federal debt held by Fed", 1),
        "BCNSDODNS": ("nonfin corp debt securities and loans (millions)", 1e3),
        "NCBCMDPMVCE": ("nonfin corp debt pct market value equity", None),
        "HCCSDODNS": ("household consumer credit (millions)", 1e3),
        "HHMSDODNS": ("household mortgages (millions)", 1e3),
        "TCMDO": ("all sectors debt securities and loans (millions)", 1e3),
        "SLGSDODNS": ("state and local debt (millions)", 1e3),
        "GDP": ("GDP", 1),
        "TOTLL": ("bank loans and leases (weekly)", 1),
        "BUSLOANS": ("C&I loans", 1),
        "CORBLACBS": ("charge-off business loans", None),
        "DRBLACBS": ("delinquency business loans", None),
    }
    print("\nLevels (billions unless noted)")
    for s, (label, div) in names.items():
        d = fred(s)
        m = max(d)
        print(f"  {s:12s} {label:48s} {m} {d[m] / div if div else d[m]:,.2f}")
    corp, gdp = fred("BCNSDODNS"), fred("GDP")
    (fed,) = (fred("GFDEBTN"),)
    print("  corp/GDP and fed/GDP by decade:")
    for m in (198001, 199001, 200001, 200701, 201001, 202001, 202201, 202601):
        c = max(k for k in corp if k <= m)
        g = max(k for k in gdp if k <= m)
        f = max(k for k in fed if k <= m)
        print(f"   {m}: corp {corp[c] / 1e3 / gdp[g]:.2f} federal {fed[f] / 1e3 / gdp[g]:.2f}")


def _merton(v: float, f: float, sig: float, t: float, r: float) -> dict[str, float]:
    # Merton (1974): debt with face f at t, asset value v. Yield spread, default
    # probability under the risk-neutral measure, and equity delta to assets.
    from math import erf, exp, log, sqrt

    n = lambda x: 0.5 * (1 + erf(x / sqrt(2)))  # noqa: E731
    d1 = (log(v / f) + (r + sig**2 / 2) * t) / (sig * sqrt(t))
    d2 = d1 - sig * sqrt(t)
    equity = v * n(d1) - f * exp(-r * t) * n(d2)
    debt = v - equity
    y = -log(debt / f) / t
    return {"E": equity, "D": debt, "s": (y - r) * 1e4, "pd": n(-d2), "delta_e": n(d1), "lev": f * exp(-r * t) / v}


def _merton_examples() -> None:
    print("\nMerton: V=100, sigma=25%, T=5, r=4%")
    for f in (30, 50, 70, 90, 110):
        a = _merton(100, f, 0.25, 5, 0.04)
        # Spread and debt response to a 10% fall in equity, solved through asset value.
        lo, hi = 1.0, 100.0
        target = a["E"] * 0.9
        for _ in range(80):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if _merton(mid, f, 0.25, 5, 0.04)["E"] < target else (lo, mid)
        b = _merton(lo, f, 0.25, 5, 0.04)
        hedge = (b["D"] / a["D"] - 1) / -0.10
        print(
            f"  F={f} E={a['E']:.1f} D={a['D']:.1f} D/V={a['D']:.1f}% spread={a['s']:.0f}bp Qpd={a['pd'] * 100:.1f}% eq-10%: V={lo:.1f} spread={b['s']:.0f}bp dDebt={100 * (b['D'] / a['D'] - 1):+.2f}% hedge={hedge:.3f}"
        )
    print(
        "  vol sensitivity F=70: ", [(s, round(_merton(100, 70, s, 5, 0.04)["s"])) for s in (0.15, 0.2, 0.25, 0.3, 0.4)]
    )


def holders() -> None:
    names = {
        "life": "BOGZ1LM543063005Q",
        "P&C": "BOGZ1LM513063005Q",
        "mutual funds": "BOGZ1LM653063005Q",
        "foreign": "BOGZ1LM263063005Q",
        "ETF": "BOGZ1LM563063003Q",
        "banks": "BOGZ1LM763063005Q",
        "private pension": "BOGZ1LM573063005Q",
        "state/local pension": "BOGZ1LM223063045Q",
        "broker-dealers": "BOGZ1LM663063005Q",
        "households": "BOGZ1LM153063005Q",
    }
    print("\nHolders of corporate and foreign bonds, $bn:")
    for k, s in names.items():
        d = fred(s)
        print(f"  {k:20s} {max(d)} {d[max(d)] / 1e3:,.0f}   2007Q4 {d[max(m for m in d if m <= 200710)] / 1e3:,.0f}")


def _excess_return_examples() -> None:
    print("\nBreakeven spread widening: s (bp), D_s, loss (bp/yr) -> breakeven bp")
    for name, s, d, el in [
        ("IG", 90, 7.0, 10),
        ("BB", 180, 4.0, 30),
        ("HY index", 325, 3.2, 150),
        ("CCC", 900, 3.0, 650),
    ]:
        print(f"  {name:9s} s={s} D={d} EL={el} carry-net={s - el} breakeven={(s - el) / d:.0f}")
    print("Shock: spreads x2")
    for name, s, d in [("IG", 90, 7.0), ("HY index", 325, 3.2)]:
        print(f"  {name} widen {s}bp -> loss {s * d / 100:.1f}% ; years of carry {s * d / s:.1f}")


if __name__ == "__main__":
    b = baa_spread()
    a = _baa_aaa()
    gz, ebp = load_ebp()
    for name, d in [("Baa-10y", b), ("Baa-Aaa", a), ("GZ", gz), ("EBP", ebp)]:
        v = np.array([d[m] for m in sorted(d)])
        print(
            f"{name} {min(d)}-{max(d)} mean {v.mean():.2f} median {np.median(v):.2f} sd {v.std():.2f} min {v.min():.2f} max {v.max():.2f} last {d[max(d)]:.2f} pct-rank-last {(v < d[max(d)]).mean():.2f}"
        )
    # Persistence and top dates
    for name, d in [("GZ", gz), ("Baa-10y", b)]:
        top = sorted(d, key=lambda m: -d[m])[:5]
        print(f"  {name} highest months {[(m, round(d[m], 2)) for m in top]}")
    _macro_regressions()
    _sloos()
    _event_study()
    _equity_links()
    stocks()
    holders()
    _merton_examples()
    _excess_return_examples()
