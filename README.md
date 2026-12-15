<p align="center"><img src="assets/hero.png" alt="Origin-style plots in one line. 33 rcParams applied by one call, measured." width="100%"></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-191919?style=flat-square" alt="MIT"></a>
  <img src="https://img.shields.io/badge/python-3.9%2B-338ced?style=flat-square" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/tests-9_passing-00a888?style=flat-square" alt="9 tests passing">
  <img src="https://img.shields.io/badge/matplotlib-3.5%2B-e76624?style=flat-square" alt="matplotlib 3.5+">
</p>

<h1 align="center">📈 33 matplotlib settings in 1 line:<br>journal-style, Origin-like plots.</h1>

<h3 align="center">`import originstyle; originstyle.use()` gives boxed axes, inward ticks, Arial and print-ready sizes, and `check()` flags what a journal would reject.<br>Measured on 4 synthetic example plots with matplotlib 3.11.2.</h3>

<br>

<table align="center"><tr>
<td align="center" width="33%"><h2>⌨️ 33 → 2</h2><b>lines of setup code</b><br><sub>33 rcParams differ from the defaults; you write <code>import</code> + <code>use()</code></sub></td>
<td align="center" width="33%"><h2>🔍 4 / 4</h2><b>planted problems caught by <code>check()</code></b><br><sub>tiny font, no unit, rainbow map, thin line (18 hits)</sub></td>
<td align="center" width="33%"><h2>⏱️ 6.2 ms</h2><b>median import + apply</b><br><sub>15 fresh interpreters, range 4.7–13.9 ms</sub></td>
</tr></table>

<p align="center"><a href="#-install">🚀 Install</a> · <a href="#-results">📊 Results</a> · <a href="#%EF%B8%8F-how-it-works">⚙️ How it works</a> · <a href="README.ko.md">🇰🇷 한국어</a></p>

<p align="center"><img src="assets/gallery.gif" alt="Example gallery: stacked XRD, UV-Vis, I-V, Tauc plot, bar chart with error bars" width="88%"></p>

## Before → After

<p align="center"><img src="assets/before-after.png" alt="Before and after" width="100%"></p>

The same four synthetic plots, default matplotlib on the left and after `originstyle.use()` on the right, both at 3.3 in column width. Regenerate with `python analysis/bench.py && python analysis/before_after.py`.

## 🤔 Why

Default matplotlib figures look like web plots. Journals want boxed axes, inward ticks, small sans-serif text that is still readable at 3.3 in, and 600 dpi files. Doing that by hand means copying a block of `rcParams` into every project. `originstyle` is that block, plus the few things Origin users miss (stacked panels, broken axes, `(a)` labels) and a check for the mistakes that get figures sent back.

| Call | What it does |
|---|---|
| `originstyle.use(column="single")` | applies the style; `"single"` = 3.3 in, `"double"` = 6.9 in. `plt.style.use("origin")` works after the import |
| `stack(axes)` | stacked XRD-like panels, shared x, no gap |
| `break_axis(ax, (0, 3), (7, 10))` | broken x axis with slashes (copies line plots) |
| `inset(ax, [0.5, 0.5, 0.4, 0.4], xlim, ylim)` | zoom inset with indicator |
| `label_panels(axes)` | bold **(a)** **(b)** above each panel |
| `double_y(ax, "Temperature (K)", colors=...)` | second y axis, see [Limits](#%EF%B8%8F-limits) |
| `export(fig, "fig1")` | writes png, pdf, svg and tiff at 600 dpi |
| `check(fig, width=3.3)` | flags font < 7 pt at final size, labels without units, rainbow colormaps, lines < 0.5 pt |

## 🚀 Install

<p align="center"><img src="assets/terminal.gif" alt="pip install, use(), running an example and the tests, with real output" width="88%"></p>

```sh
pip install git+https://github.com/Cray5TP/mpl-origin-style
```

```python
import matplotlib.pyplot as plt
import originstyle

originstyle.use("single")
fig, ax = plt.subplots()
ax.plot([0, 1, 2], [0, 1, 4])
ax.set(xlabel="Time (s)", ylabel="Signal (V)")
originstyle.check(fig)            # prints problems, returns a list
originstyle.export(fig, "fig1")   # fig1.png / .pdf / .svg / .tiff
```

Runnable examples with synthetic data are in [examples/](examples/): `xrd.py`, `uvvis.py`, `iv.py`, `tauc.py`, `bars.py`.

## 📊 Results

Measured on one Windows 11 PC, Python 3.12.8, matplotlib 3.11.2, 2026-12-13. Command: `python analysis/bench.py` (numbers in [analysis/results.json](analysis/results.json)), figures by `python analysis/figures.py`.

- **33 rcParams** differ from matplotlib's defaults after `use()`. By hand that is 33 lines; with the package it is 2.
- **4 of 4** problems on a deliberately bad figure were caught (font 5 pt, label without unit, `jet` colormap, 0.2 pt line), 18 hits in total.
- **Default matplotlib, shrunk to a 3.3 in column:** all 4 example plots are flagged (73 issues, almost all 5.2 pt text). The same plots with `originstyle` get 0.
- **6.2 ms** median to import the package and apply the style (matplotlib already imported).

<table><tr>
<td width="50%"><img src="assets/fig1-check-issues.png" alt="Fig. 1 check issues"><br><sub><b>Fig. 1</b> <code>check(width=3.3)</code> issues per plot: 16–20 for default matplotlib, 0 for originstyle.</sub></td>
<td width="50%"><img src="assets/fig2-bad-figure.png" alt="Fig. 2 bad figure"><br><sub><b>Fig. 2</b> The bad figure: all 4 problem types found (14 font, 2 unit, 1 line, 1 colormap).</sub></td>
</tr><tr>
<td><img src="assets/fig3-lines.png" alt="Fig. 3 lines of code"><br><sub><b>Fig. 3</b> Setup lines: 33 by hand, 2 with originstyle.</sub></td>
<td><img src="assets/fig4-time.png" alt="Fig. 4 import time"><br><sub><b>Fig. 4</b> Import + <code>use()</code> in 15 fresh interpreters, median 6.2 ms.</sub></td>
</tr></table>

These figures were drawn with `originstyle` itself. All data in the examples is synthetic.

## ⚙️ How it works

- **One style file.** [originstyle/origin.mplstyle](originstyle/origin.mplstyle) is a normal matplotlib style sheet. `use()` loads it; importing the package also registers the name `origin`, and `plt.style.use("originstyle.origin")` works without importing.
- **Fonts.** Arial, then Helvetica, Liberation Sans, DejaVu Sans. PDF/PS embed TrueType (editable text), SVG keeps text as text.
- **Colours.** Black, red, blue, green, magenta, navy, olive, orange, teal, brown, in that order (`originstyle.CYCLE`).
- **`check()`** draws the figure and walks its artists. Sizes are scaled by `width / figure width`, so a 6.9 in figure printed at 3.3 in is judged at 3.3 in. Defaults: min font 7 pt, min line 0.5 pt. Axis labels count as having a unit if they contain `(` or `[`.

## ⚠️ Limits

- **Dual y axes mislead.** Two scales on one plot let you make any two curves look correlated. `double_y` only tints the axes; use it when the curves are clearly separated, and prefer two panels.
- This is a look-alike, not a copy of Origin. Colours, tick lengths and spacing are my approximation.
- `break_axis` and `inset` copy line plots only (no bars or images), and `break_axis` splits the x axis only.
- `check()` is heuristic: it skips small insets and categorical axes for the unit test, treats `turbo` as acceptable, and cannot know your journal's rules. Check the author guidelines.
- Arial is not bundled. Without it (Linux) you get Liberation Sans or DejaVu Sans, which are slightly wider.
- Tested on one machine (Windows, matplotlib 3.11.2); the package declares matplotlib >= 3.5 but older versions were not run.

## ⭐ If this helped

Star the repo and tell me which journal style you want next.

## 📄 License

MIT
