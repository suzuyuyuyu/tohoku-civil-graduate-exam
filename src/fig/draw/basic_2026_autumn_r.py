import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=2)

out = Path(__file__).resolve().parents[1] / "basic" / "basic_2026_autumn_r.pdf"

x = np.linspace(0.0, 1.0, 200)
xx = np.linspace(-0.1, 1.15, 200)

fig, ax = plt.subplots(figsize=(3.0, 3.0), layout="constrained")
ax.fill_between(x, x**3, x**2, alpha=0.3)
ax.plot(xx, xx**2, color="C0")
ax.plot(xx, xx**3, color="C1")
ax.axhline(0.0, color="k", lw=0.5)
ax.axvline(0.0, color="k", lw=0.5)
ax.plot([1.0], [1.0], "ko", ms=3)
ax.text(1.03, 0.95, r"$(1, 1)$", ha="left", va="top")
ax.text(1.17, 1.3, r"$y = x^2$", ha="left", va="center")
ax.text(1.08, 1.45, r"$y = x^3$", ha="right", va="center")
ax.text(0.68, 0.38, r"$R$", ha="center", va="center")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
ax.set_xlim(-0.1, 1.5)
ax.set_ylim(-0.1, 1.5)
ax.set_aspect("equal", adjustable="datalim")
fig.savefig(out)
if len(sys.argv) > 1:  # optional PNG preview path
    fig.savefig(sys.argv[1], dpi=150)
