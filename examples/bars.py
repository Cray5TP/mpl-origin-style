"""Bar chart with error bars (synthetic data)."""
import matplotlib.pyplot as plt
import numpy as np

from _run import main


def make():
    rng = np.random.default_rng(5)
    groups = ["A", "B", "C", "D"]
    reps = rng.normal([12, 18, 25, 21], 1.5, size=(5, 4))
    fig, ax = plt.subplots()
    ax.bar(groups, reps.mean(0), yerr=reps.std(0, ddof=1), color="#1f3fff", edgecolor="k", width=0.6,
           error_kw={"elinewidth": 0.8})
    ax.set(xlabel="Sample", ylabel="Sheet resistance (Ω/sq)", ylim=(0, 32))
    ax.tick_params(axis="x", which="minor", bottom=False, top=False)
    return fig


if __name__ == "__main__":
    main("bars", make)
