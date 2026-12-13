"""Stacked XRD patterns (synthetic data)."""
import matplotlib.pyplot as plt
import numpy as np

from _run import main
import originstyle


def make():
    rng = np.random.default_rng(1)
    tt = np.linspace(20, 60, 800)
    peaks = [(28.4, 1.0), (33.1, 0.55), (47.4, 0.8), (56.2, 0.45)]
    w, h = plt.rcParams["figure.figsize"]
    fig, axes = plt.subplots(3, 1, figsize=(w, 1.4 * h), sharex=True)
    for i, (ax, w) in enumerate(zip(axes, (0.25, 0.4, 0.7))):
        y = sum(a * np.exp(-0.5 * ((tt - c) / w) ** 2) for c, a in peaks)
        ax.plot(tt, 100 * y + 4 + rng.normal(0, 1.2, tt.size), color=originstyle.CYCLE[i])
        ax.text(0.97, 0.8, ("As-deposited", "400 °C", "600 °C")[i], transform=ax.transAxes, ha="right")
    originstyle.stack(axes, hide_yticks=True)
    axes[-1].set_xlabel("2θ (deg.)")
    axes[1].set_ylabel("Intensity (a.u.)")
    return fig


if __name__ == "__main__":
    main("xrd", make)
