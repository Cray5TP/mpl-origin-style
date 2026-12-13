from collections import namedtuple

from matplotlib.text import Text

Issue = namedtuple("Issue", "kind where message")
RAINBOW = {"jet", "rainbow", "hsv", "gist_rainbow", "nipy_spectral", "gist_ncar"}


def _has_data(ax):
    return bool(ax.lines or ax.collections or ax.patches or ax.images)


def check(fig, width=None, min_font=7.0, min_lw=0.5, report=True):
    """Flag print problems. `width` = final printed width in inches (default: the figure width).

    Checks: font smaller than `min_font` pt at final size, axis label without units (no "(" or "["),
    rainbow colormaps, lines thinner than `min_lw` pt. Returns a list of Issue.
    """
    fig.canvas.draw()
    s = (width / fig.get_figwidth()) if width else 1.0
    out = []
    for t in fig.findobj(Text):
        if t.get_visible() and t.get_text().strip() and t.get_fontsize() * s < min_font:
            out.append(Issue("font", repr(t.get_text()[:20]), f"{t.get_fontsize() * s:.1f} pt < {min_font:g} pt"))
    figw = fig.get_figwidth()
    for ax in fig.axes:
        if not _has_data(ax) or ax.get_position().width * figw < 0.35 * figw:
            continue  # empty axes and small insets
        for name, axis in (("x", ax.xaxis), ("y", ax.yaxis)):
            ticks = axis.get_major_ticks()
            shown = bool(ticks) and (ticks[0].label1.get_visible() or ticks[0].label2.get_visible())
            lab = axis.get_label_text()
            if shown and not axis.have_units() and not any(c in lab for c in "(["):
                out.append(Issue("units", f"{name}-axis", f"label {lab!r} has no unit"))
        for ln in ax.get_lines():
            if ln.get_linestyle() != "None" and ln.get_linewidth() * s < min_lw:
                out.append(Issue("linewidth", ax.get_ylabel() or "axes", f"{ln.get_linewidth() * s:.2f} pt < {min_lw:g} pt"))
    for m in fig.findobj(lambda o: hasattr(o, "get_cmap") and hasattr(o, "get_array")):
        if m.get_array() is not None and m.get_cmap().name.removesuffix("_r") in RAINBOW:
            out.append(Issue("rainbow", "colormap", f"{m.get_cmap().name} is a rainbow map"))
    if report:
        print(f"originstyle.check: {len(out)} issue(s)" + "".join(f"\n  [{i.kind}] {i.where}: {i.message}" for i in out))
    return out
