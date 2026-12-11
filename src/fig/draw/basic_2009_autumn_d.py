import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=1)

out = Path(__file__).resolve().parents[1] / "basic" / "basic_2009_autumn_d.pdf"

x = np.linspace(0.0, 1.0, 200)
xx = np.linspace(-0.2, 1.25, 200)

fig, ax = plt.subplots(figsize=(3.0, 3.0), layout="constrained")
ax.fill_between(x, 0.0, x**2, alpha=0.3)
ax.plot(xx, xx**2, color="k")
ax.plot([1.0, 1.0], [0.0, 1.0], color="k", ls="--")
ax.axhline(0.0, color="k", lw=0.5)
ax.axvline(0.0, color="k", lw=0.5)
ax.text(1.05, 1.35, r"$y = x^2$", ha="left", va="center")
ax.text(1.03, 0.45, r"$x = 1$", ha="left", va="center")
ax.text(0.72, 0.18, r"$D$", ha="center", va="center")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
ax.set_xlim(-0.2, 1.5)
ax.set_ylim(-0.2, 1.6)
ax.set_aspect("equal", adjustable="datalim")
fig.savefig(out)
if len(sys.argv) > 1:  # optional PNG preview path
    fig.savefig(sys.argv[1], dpi=150)
