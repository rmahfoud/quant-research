# Figure: median spreads around NBER business-cycle peaks, and equity-credit lead-lag.
# Run standalone:  uv run --no-project --with matplotlib python <path>
import os
from pathlib import Path

os.environ.setdefault("SOURCE_DATE_EPOCH", "1735689600")
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from cm_common import INK, MUTED, RUST, TEAL, add_months, baa_spread, load_ebp, load_market, recession_peaks

gz, ebp = load_ebp()
baa = baa_spread()
mkt, _ = load_market()
peaks = recession_peaks()
ks = list(range(-24, 25))
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.7))
for d, ps, c, lab in [
    (baa, peaks, MUTED, f"Baa-10y ({len(peaks)} peaks since 1953)"),
    (ebp, [p for p in peaks if p >= 197401], RUST, "EBP (6 peaks since 1980)"),
]:
    y = [np.median([d[add_months(p, k)] for p in ps if add_months(p, k) in d]) for k in ks]
    a.plot(ks, y, color=c, lw=1.5, label=lab)
a.axvline(0, color=INK, lw=0.7)
a.axhline(0, color=MUTED, lw=0.5)
a.set_xlabel("Months relative to NBER peak", color=INK)
a.set_ylabel("Median level, percentage points", color=INK)
a.legend(frameon=False, fontsize=8.5, loc="center left")
ms = [m for m in sorted(set(gz) & set(mkt)) if add_months(m, -1) in gz]
_dg = np.array([gz[m] - gz[add_months(m, -1)] for m in ms])
r = np.array([mkt[m] for m in ms])
lags = list(range(-6, 7))
cs = []
for k in lags:
    # k > 0: the equity return comes k months after the spread change.
    u, v = (_dg[:-k], r[k:]) if k > 0 else ((_dg[-k:], r[:k]) if k < 0 else (_dg, r))
    cs.append(np.corrcoef(u, v)[0, 1])
b.bar(lags, cs, color=TEAL)
b.axhline(0, color=MUTED, lw=0.6)
b.set_xlabel("Months the equity return follows the spread change", color=INK)
b.set_ylabel("Correlation with monthly GZ change", color=INK)
for x in (a, b):
    x.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = Path(__file__).with_suffix("")
fig.savefig(f"{out}.pdf", transparent=True)
fig.savefig(f"{out}.svg", transparent=True)
print([round(c, 3) for c in cs])
