# Figure: US debt by borrower as a share of GDP, Financial Accounts data.
# Run standalone:  uv run --no-project --with matplotlib python <path>
import os
from pathlib import Path

os.environ.setdefault("SOURCE_DATE_EPOCH", "1735689600")
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from cm_common import GOLD, INK, RUST, TEAL, fred

gdp = fred("GDP")
# GFDEBTN includes intragovernmental holdings; FYGFDPUN does not.
series = [
    ("Federal debt held by the public", "FYGFDPUN", RUST),
    ("Nonfinancial corporate", "BCNSDODNS", TEAL),
    ("Household mortgages", "HHMSDODNS", GOLD),
    ("Consumer credit", "HCCSDODNS", INK),
]
fig, ax = plt.subplots(figsize=(9, 3.6))
for lab, s, c in series:
    d = fred(s)
    ms = [m for m in sorted(d) if m in gdp and m >= 195201]
    ax.plot(
        [m // 100 + (m % 100 - 0.5) / 12 for m in ms],
        [100 * d[m] / 1e3 / gdp[m] for m in ms],
        color=c,
        lw=1.5,
        label=lab,
    )
    m = ms[-1]
    print(lab, m, round(100 * d[m] / 1e3 / gdp[m], 1))
ax.set_xlabel("Year", color=INK)
ax.set_ylabel("Percent of GDP", color=INK)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="upper left", fontsize=9)
fig.tight_layout()
out = Path(__file__).with_suffix("")
fig.savefig(f"{out}.pdf", transparent=True)
fig.savefig(f"{out}.svg", transparent=True)
