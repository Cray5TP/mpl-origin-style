"""UV-Vis transmittance spectra (synthetic data)."""
import matplotlib.pyplot as plt
import numpy as np

from _run import main


def make():
    rng = np.random.default_rng(2)
    wl = np.linspace(300, 900, 400)
    fig, ax = plt.subplots()
    for edge, lab in ((340, "S1"), (370, "S2"), (400, "S3")):
        t = 88 / (1 + np.exp(-(wl - edge) / 9)) + 3 * np.sin(wl / 40) / (1 + np.exp(-(wl - edge - 60) / 20))
        ax.plot(wl, t + rng.normal(0, 0.15, wl.size), label=lab)
    ax.set(xlabel="Wavelength (nm)", ylabel="Transmittance (%)", xlim=(300, 900), ylim=(0, 100))
    ax.legend(loc="lower right")
    return fig


if __name__ == "__main__":
    main("uvvis", make)
