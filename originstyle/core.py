from pathlib import Path

import matplotlib as mpl
from matplotlib import style as _style

STYLE_PATH = Path(__file__).with_name("origin.mplstyle")
SINGLE, DOUBLE = 3.3, 6.9  # journal column widths in inches
CYCLE = mpl.rc_params_from_file(STYLE_PATH, use_default_template=False)["axes.prop_cycle"].by_key()["color"]

# Registers the name so plt.style.use("origin") works after `import originstyle`.
_style.library["origin"] = mpl.rc_params_from_file(STYLE_PATH, use_default_template=False)
if "origin" not in _style.available:
    _style.available.append("origin")


def figsize(column="single", aspect=0.79):
    """(width, height) in inches for 'single' (3.3 in) or 'double' (6.9 in) column."""
    w = {"single": SINGLE, "double": DOUBLE}[column]
    return (w, round(w * aspect, 2))


def use(column=None):
    """Apply the Origin-like style globally. column='single'|'double' also sets figure.figsize."""
    _style.use(STYLE_PATH)
    if column:
        mpl.rcParams["figure.figsize"] = figsize(column)
