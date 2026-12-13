import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pytest
from PIL import Image

import originstyle


@pytest.fixture(autouse=True)
def _isolated_rc():
    with mpl.rc_context():
        yield
    plt.close("all")


def test_use_sets_expected_rcparams():
    originstyle.use()
    rc = mpl.rcParams
    assert rc["xtick.direction"] == rc["ytick.direction"] == "in"
    assert rc["xtick.top"] and rc["ytick.right"]
    assert rc["xtick.minor.visible"] and rc["ytick.minor.visible"]
    assert not rc["axes.grid"] and not rc["legend.frameon"]
    assert rc["savefig.dpi"] == 600
    assert rc["font.sans-serif"][-1] == "DejaVu Sans"  # fallback
    assert rc["axes.prop_cycle"].by_key()["color"][:3] == ["#000000", "#e41a1c", "#1f3fff"]


def test_use_column_sets_figsize():
    originstyle.use("double")
    assert mpl.rcParams["figure.figsize"][0] == 6.9
    assert originstyle.figsize("single")[0] == 3.3


def test_registered_style_name():
    plt.style.use("origin")
    assert mpl.rcParams["xtick.direction"] == "in"


def test_check_clean_figure():
    originstyle.use()
    fig, ax = plt.subplots()
    ax.plot([0, 1], [0, 1])
    ax.set(xlabel="Time (s)", ylabel="Signal (V)")
    assert originstyle.check(fig, report=False) == []


def test_check_catches_four_problems():
    fig, ax = plt.subplots(figsize=(3.3, 2.6))
    ax.imshow(np.random.default_rng(0).random((5, 5)), cmap="jet")
    ax.plot([0, 4], [0, 4], lw=0.2)
    ax.set_xlabel("Position")
    ax.set_ylabel("Counts")
    ax.tick_params(labelsize=5)
    kinds = {i.kind for i in originstyle.check(fig, report=False)}
    assert kinds == {"font", "units", "rainbow", "linewidth"}


def test_check_scales_to_final_width():
    originstyle.use()
    fig, ax = plt.subplots(figsize=(6.9, 3))
    ax.plot([0, 1], [0, 1])
    ax.set(xlabel="x (a)", ylabel="y (b)")
    assert originstyle.check(fig, report=False) == []
    assert {i.kind for i in originstyle.check(fig, width=3.3, report=False)} == {"font"}


def test_export_writes_all_formats(tmp_path):
    fig, ax = plt.subplots(figsize=(1, 1))
    ax.plot([0, 1])
    paths = originstyle.export(fig, tmp_path / "sub" / "fig1", dpi=100)
    assert [p.suffix for p in paths] == [".png", ".pdf", ".svg", ".tiff"]
    assert all(p.stat().st_size > 0 for p in paths)
    assert Image.open(paths[-1]).size == (100, 100)


def test_stack_shares_x_without_gap():
    fig, axes = plt.subplots(3, 1)
    originstyle.stack(axes, hide_yticks=True)
    assert fig.subplotpars.hspace == 0
    assert axes[0].get_shared_x_axes().joined(axes[0], axes[2])
    assert not axes[0].xaxis.get_major_ticks()[0].label1.get_visible()


def test_break_axis_and_inset_and_labels_and_double_y():
    fig, ax = plt.subplots()
    ax.plot([0, 1, 9, 10], [0, 1, 2, 3])
    a, b = originstyle.break_axis(ax, (0, 2), (8, 10))
    assert a.get_xlim() == (0, 2) and b.get_xlim() == (8, 10) and list(b.lines[0].get_xdata()) == [0, 1, 9, 10]
    fig2, ax2 = plt.subplots(1, 2)
    ax2[0].plot([0, 1])
    axins = originstyle.inset(ax2[0], [0.5, 0.1, 0.4, 0.4], (0, 0.5), (0, 0.5))
    assert len(axins.lines) == 1
    originstyle.label_panels(ax2)
    assert [t.get_text() for t in ax2[1].texts] == ["(b)"]
    twin = originstyle.double_y(ax2[0], "second (u)", colors=("k", "r"))
    assert twin.get_ylabel() == "second (u)"
