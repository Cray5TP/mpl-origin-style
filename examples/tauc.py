"""Tauc plot with a linear extrapolation to the band gap (synthetic data)."""
import matplotlib.pyplot as plt
import numpy as np

from _run import main


def make():
    rng = np.random.default_rng(4)
    e = np.linspace(2.6, 4.2, 200)
    eg = 3.35
    y = np.where(e > eg, 6.0 * (e - eg), 0.0) + 0.35 * np.exp(-(eg - e).clip(0) / 0.12)
    y = y + rng.normal(0, 0.03, e.size)
    m = (e > 3.6) & (e < 3.9)
    k, b = np.polyfit(e[m], y[m], 1)
    fig, ax = plt.subplots()
    ax.plot(e, y, color="k")
    xs = np.linspace(-b / k, 3.9, 20)
    ax.plot(xs, k * xs + b, color="#e41a1c", ls="--")
    ax.plot(-b / k, 0, "o", color="#e41a1c", ms=4)
    ax.annotate(f"$E_g$ = {-b / k:.2f} eV", (-b / k, 0), xytext=(-62, 34), textcoords="offset points",
                arrowprops={"arrowstyle": "->", "lw": 0.8})
    ax.set(xlabel="Photon energy (eV)", ylabel=r"$(\alpha h\nu)^2$ (10$^{10}$ eV$^2$ cm$^{-2}$)",
           xlim=(2.6, 4.2), ylim=(-0.05, None))
    return fig


if __name__ == "__main__":
    main("tauc", make)
