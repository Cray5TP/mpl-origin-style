from pathlib import Path

import numpy as np
from matplotlib.ticker import MaxNLocator


def _copy_lines(src, dst):
    for ln in src.get_lines():
        dst.plot(ln.get_xdata(), ln.get_ydata(), color=ln.get_color(), lw=ln.get_linewidth(),
                 ls=ln.get_linestyle(), marker=ln.get_marker(), ms=ln.get_markersize())


def stack(axes, hide_yticks=False):
    """Stack panels (top to bottom) with a shared x axis and no gap, like stacked XRD patterns."""
    axes = list(np.ravel(axes))
    for ax in axes[1:]:
        if not axes[0].get_shared_x_axes().joined(axes[0], ax):
            ax.sharex(axes[0])
    axes[0].figure.subplots_adjust(hspace=0)
    for ax in axes[:-1]:
        ax.tick_params(labelbottom=False)
    for ax in axes[1:]:
        ax.yaxis.set_major_locator(MaxNLocator(prune="upper"))  # keep tick labels off the seam
    if hide_yticks:
        for ax in axes:
            ax.tick_params(which="both", left=False, right=False, labelleft=False)
    return axes


def break_axis(ax, left, right, gap=0.03):
    """Split the x axis into two ranges `left` and `right`. Copies the line plots of `ax`.

    Returns (ax_left, ax_right). Bars, images and other artists are not copied.
    """
    fig, pos = ax.figure, ax.get_position()
    s1, s2 = left[1] - left[0], right[1] - right[0]
    w1 = pos.width * (1 - gap) * s1 / (s1 + s2)
    w2 = pos.width * (1 - gap) - w1
    ax.set_position([pos.x0, pos.y0, w1, pos.height])
    ax2 = fig.add_axes([pos.x0 + w1 + pos.width * gap, pos.y0, w2, pos.height])
    _copy_lines(ax, ax2)
    ax.set_xlim(left)
    ax2.set_xlim(right)
    ax2.set_ylim(ax.get_ylim())
    ax.spines["right"].set_visible(False)
    ax2.spines["left"].set_visible(False)
    ax.tick_params(which="both", right=False)
    ax2.tick_params(which="both", left=False, labelleft=False)
    dx, dy = 0.006, 0.03  # slash size in figure fraction
    for a, x in ((ax, 1), (ax2, 0)):
        k = dx / a.get_position().width
        a.plot([x - k, x + k], [-dy, dy], transform=a.transAxes, color="k", lw=0.8, clip_on=False)
        a.plot([x - k, x + k], [1 - dy, 1 + dy], transform=a.transAxes, color="k", lw=0.8, clip_on=False)
    return ax, ax2


def inset(ax, bounds, xlim=None, ylim=None, indicate=True):
    """Zoom inset. `bounds` is [x0, y0, w, h] in axes fractions. Copies the lines of `ax`."""
    axins = ax.inset_axes(bounds)
    _copy_lines(ax, axins)
    if xlim:
        axins.set_xlim(xlim)
    if ylim:
        axins.set_ylim(ylim)
    axins.tick_params(labelsize=7)
    if indicate and xlim and ylim:
        ax.indicate_inset_zoom(axins, edgecolor="0.4")
    return axins


def label_panels(axes, labels=None, fmt="({})"):
    """Bold (a) (b) ... above the top-left corner of each panel."""
    axes = list(np.ravel(axes))
    labels = labels or "abcdefghijklmnopqrstuvwxyz"[:len(axes)]
    for ax, lab in zip(axes, labels):
        ax.annotate(fmt.format(lab), (0, 1), xycoords="axes fraction", xytext=(0, 4), textcoords="offset points",
                    ha="left", va="bottom", fontsize=10, fontweight="bold", annotation_clip=False)


def double_y(ax, ylabel=None, colors=None):
    """Second y axis on the right. Use only when the two curves are clearly separated.

    colors=(left, right) tints labels and ticks so each curve is tied to its axis.
    """
    ax2 = ax.twinx()
    if ylabel:
        ax2.set_ylabel(ylabel)
    if colors:
        for a, side, c in ((ax, "left", colors[0]), (ax2, "right", colors[1])):
            a.yaxis.label.set_color(c)
            a.tick_params(axis="y", which="both", colors=c)
            a.spines[side].set_color(c)
    return ax2


def export(fig, name, formats=("png", "pdf", "svg", "tiff"), dpi=600):
    """Save `fig` as name.<fmt> for every format. Returns the list of written paths."""
    paths = []
    for fmt in formats:
        p = Path(f"{name}.{fmt}")
        p.parent.mkdir(parents=True, exist_ok=True)
        kw = {"pil_kwargs": {"compression": "tiff_lzw"}} if fmt in ("tif", "tiff") else {}
        fig.savefig(p, dpi=dpi, **kw)
        paths.append(p)
    return paths
