"""I-V curve of a diode, forward and reverse (synthetic data)."""
import matplotlib.pyplot as plt
import numpy as np

from _run import main


def make():
    rng = np.random.default_rng(3)
    v = np.linspace(-1.0, 1.0, 81)
    i = 2e-6 * (np.exp(v / 0.12) - 1) * 1e3  # mA
    i = i + rng.normal(0, 0.02, v.size)
    fig, ax = plt.subplots()
    ax.plot(v, i, "o-", ms=3, mfc="none")
    ax.axhline(0, color="0.6", lw=0.6)
    ax.set(xlabel="Voltage (V)", ylabel="Current (mA)", xlim=(-1, 1))
    return fig


if __name__ == "__main__":
    main("iv", make)
