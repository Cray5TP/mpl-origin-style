"""Draws the four result figures from results.json with originstyle itself. Run: python analysis/figures.py"""
import json
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import originstyle  # noqa: E402

r = json.loads((ROOT / "analysis" / "results.json").read_text())
originstyle.use()
RED, BLUE = originstyle.CYCLE[1], originstyle.CYCLE[2]


def save(fig, name):
    fig.savefig(ROOT / "assets" / name, dpi=200)
    plt.close(fig)


names = ["xrd", "uvvis", "iv", "tauc"]
d = [sum(r["check_at_3p3in"]["default"][n].values()) for n in names]
fig, ax = plt.subplots()
x = np.arange(4)
ax.bar(x - 0.2, d, 0.4, color=RED, edgecolor="k", label="default matplotlib")
ax.bar(x + 0.2, [0] * 4, 0.4, color=BLUE, edgecolor="k", label="originstyle")
ax.set_xticks(x, names)
ax.tick_params(axis="x", which="minor", bottom=False, top=False)
ax.set(xlabel="Example plot", ylabel="check() issues (count)", ylim=(0, 26))
ax.legend(loc="upper right")
save(fig, "fig1-check-issues.png")

fig, ax = plt.subplots()
k = r["bad_figure"]["by_kind"]
ax.barh(list(k), list(k.values()), color=BLUE, edgecolor="k")
ax.tick_params(axis="y", which="minor", left=False, right=False)
ax.set(xlabel="Issues found (count)", ylabel="Problem type", xlim=(0, max(k.values()) * 1.15))
save(fig, "fig2-bad-figure.png")

fig, ax = plt.subplots()
ax.bar(["by hand", "originstyle"], [r["lines_by_hand"], r["lines_with_originstyle"]], color=[RED, BLUE], edgecolor="k", width=0.55)
for i, v in enumerate([r["lines_by_hand"], r["lines_with_originstyle"]]):
    ax.text(i, v + 0.8, str(v), ha="center")
ax.tick_params(axis="x", which="minor", bottom=False, top=False)
ax.set(xlabel="Method", ylabel="Lines of code (count)", ylim=(0, 40))
save(fig, "fig3-lines.png")

ms = r["import_apply_ms"]["all"]
fig, ax = plt.subplots()
ax.plot(range(1, len(ms) + 1), ms, "o", mfc="none", color="k")
ax.axhline(r["import_apply_ms"]["median"], color=RED, ls="--", label=f"median {r['import_apply_ms']['median']} ms")
ax.set(xlabel="Fresh interpreter run (no.)", ylabel="Import + use() (ms)", ylim=(0, max(ms) * 1.2))
ax.legend(loc="upper right")
save(fig, "fig4-time.png")
