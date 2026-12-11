from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=2)
fig, ax = plt.subplots(figsize=(3.0, 3.0), layout="constrained")

x = np.linspace(0, 2.3, 200)
xd = np.linspace(1, 2, 100)
ax.fill_between(xd, 0, xd**2, color="C0", alpha=0.25, lw=0)
ax.plot(x, x**2, color="C0")
ax.vlines([1, 2], 0, [1, 4], color="C1", ls="--")
ax.axhline(0, color="k", lw=0.6)
ax.axvline(0, color="k", lw=0.6)
ax.text(2.05, 4.4, r"$y=x^2$")
ax.text(1.4, 1.0, r"$D$", fontsize=11)
ax.set_xticks([0, 1, 2])
ax.set_yticks([0, 1, 4])
ax.set_xlim(-0.3, 2.6)
ax.set_ylim(-0.3, 5.0)
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")

out = Path(__file__).resolve().parents[1] / "basic" / "basic_2017_spring_d.pdf"
fig.savefig(out)
if len(sys.argv) > 1:
    fig.savefig(sys.argv[1], dpi=150)
