# Figure: Gilchrist-Zakrajsek spread and excess bond premium with NBER recessions.
# Run standalone:  uv run --no-project --with matplotlib python <path>
import os
from pathlib import Path

os.environ.setdefault("SOURCE_DATE_EPOCH", "1735689600")
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from cm_common import FAINT, INK, MUTED, RUST, TEAL, fred, load_ebp

gz, ebp = load_ebp()
rec = fred("USREC")
ms = sorted(gz)
x = [m // 100 + (m % 100 - 0.5) / 12 for m in ms]
fig, ax = plt.subplots(figsize=(9, 3.9))
for m, xi in zip(ms, x, strict=False):
    if rec.get(m):
        ax.axvspan(xi - 1 / 24, xi + 1 / 24, color=FAINT, lw=0)
ax.plot(x, [gz[m] for m in ms], color=TEAL, lw=1.3, label="GZ spread")
ax.plot(x, [ebp[m] for m in ms], color=RUST, lw=1.1, label="Excess bond premium")
ax.axhline(0, color=MUTED, lw=0.6)
ax.set_xlabel("Year (shaded bands are NBER recessions)", color=INK)
ax.set_ylabel("Percentage points", color=INK)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
out = Path(__file__).with_suffix("")
fig.savefig(f"{out}.pdf", transparent=True)
fig.savefig(f"{out}.svg", transparent=True)
