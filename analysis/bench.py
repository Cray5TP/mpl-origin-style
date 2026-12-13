"""Measures originstyle. Run: python analysis/bench.py  ->  analysis/results.json + assets/src/gen/*.png"""
import json
from collections import Counter
import pathlib
import platform
import statistics
import subprocess
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
GEN = ROOT / "assets" / "src" / "gen"
sys.path[:0] = [str(ROOT), str(ROOT / "examples")]
import originstyle  # noqa: E402
import bars, iv, tauc, uvvis, xrd  # noqa: E402,E401

FOUR = {"xrd": xrd, "uvvis": uvvis, "iv": iv, "tauc": tauc}
GEN.mkdir(parents=True, exist_ok=True)
res = {"matplotlib": matplotlib.__version__, "python": platform.python_version(), "os": platform.platform(),
       "date": time.strftime("%Y-%m-%d")}

# 1. rcParams set by use() = lines you would write by hand
with matplotlib.rc_context():
    matplotlib.rcParams.update(matplotlib.rcParamsDefault)
    before = dict(matplotlib.rcParams)
    originstyle.use()
    n_rc = sum(1 for k, v in matplotlib.rcParams.items() if str(before[k]) != str(v))
res["rcparams_changed"] = n_rc
res["lines_by_hand"] = n_rc
res["lines_with_originstyle"] = 2  # import + use()

# 2. before/after images + check() on both versions of the same 4 plots
def render(style):
    out = {}
    with matplotlib.rc_context():
        matplotlib.rcParams.update(matplotlib.rcParamsDefault)
        if style == "origin":
            originstyle.use()
        for name, mod in {**FOUR, "bars": bars}.items():
            fig = mod.make()
            if name in FOUR:
                issues = originstyle.check(fig, width=3.3, report=False)  # printed in a 3.3 in column
                out[name] = dict(Counter(i.kind for i in issues))
            if style == "origin" or name in FOUR:
                fig.savefig(GEN / f"{style}_{name}.png", dpi=200, bbox_inches="tight", pad_inches=0.05)
            plt.close(fig)
    return out
res["check_at_3p3in"] = {"default": render("default"), "origin": render("origin")}
res["flagged_figures_default"] = sum(bool(v) for v in res["check_at_3p3in"]["default"].values())
res["flagged_figures_origin"] = sum(bool(v) for v in res["check_at_3p3in"]["origin"].values())
res["default_min_font_pt_at_3p3in"] = round(10 * 3.3 / 6.4, 2)

# 3. check() on a deliberately bad figure
fig, ax = plt.subplots(figsize=(3.3, 2.6))
ax.imshow(np.random.default_rng(0).random((5, 5)), cmap="jet")
ax.plot([0, 4], [0, 4], lw=0.2)
ax.set_xlabel("Position"); ax.set_ylabel("Counts"); ax.tick_params(labelsize=5)
bad = originstyle.check(fig, report=False)
res["bad_figure"] = {"problems_planted": 4, "kinds_caught": sorted({i.kind for i in bad}), "issues_total": len(bad)}
res["bad_figure"]["by_kind"] = dict(Counter(i.kind for i in bad))
res["bad_figure"]["caught"] = len(res["bad_figure"]["kinds_caught"])
plt.close(fig)

# 4. import + apply time in fresh interpreters (matplotlib already imported, as in a real script)
code = ("import matplotlib.pyplot, time; t=time.perf_counter(); import originstyle; originstyle.use(); "
        "print((time.perf_counter()-t)*1000)")
ms = [float(subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True,
                           cwd=ROOT).stdout) for _ in range(15)]
res["import_apply_ms"] = {"median": round(statistics.median(ms), 1), "min": round(min(ms), 1), "max": round(max(ms), 1), "runs": len(ms), "all": ms}

(ROOT / "analysis" / "results.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
print(json.dumps(res, indent=2, ensure_ascii=False))
