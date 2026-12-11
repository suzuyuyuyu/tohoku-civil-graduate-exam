from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=1)
fig, ax = plt.subplots(figsize=(3.0, 2.2), layout="constrained")

x = np.linspace(-6, 6, 400)
ax.plot(x, 1 / (1 + np.exp(x)), color="C0")
ax.axhline(1, color="k", lw=0.5, ls="--")
ax.axhline(0, color="k", lw=0.5)
ax.axvline(0, color="k", lw=0.5)
ax.plot(0, 0.5, "o", color="k", ms=3)
ax.text(0.3, 0.55, r"$\left(0,\frac{1}{2}\right)$")
ax.text(1.5, 0.3, r"$y=\frac{1}{1+e^{t}}$")

ax.set_ylim(-0.1, 1.2)
ax.set_yticks([0, 0.5, 1])
ax.set_xlabel(r"$t$")
ax.set_ylabel(r"$y$")
fig.savefig(Path(__file__).resolve().parents[1] / "basic" / "basic_2014_autumn_y.pdf")
fig.savefig(Path.home() / "tmp" / "exam-E" / "basic_2014_autumn_y.png", dpi=150)
