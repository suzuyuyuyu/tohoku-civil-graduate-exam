from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=4)
fig, ax = plt.subplots(figsize=(3.0, 3.0), layout="constrained")

# D: x <= y <= 2x, 1 <= xy <= 4
xd = np.linspace(1 / np.sqrt(2), 2, 400)
lo = np.maximum(xd, 1 / xd)
hi = np.minimum(2 * xd, 4 / xd)
ax.fill_between(xd, lo, hi, color="C0", alpha=0.25, lw=0)

x = np.linspace(0.01, 3.2, 400)
ax.plot(x, x, color="C0", label=r"$y=x$")
ax.plot(x, 2 * x, color="C1", label=r"$y=2x$")
ax.plot(x, 1 / x, color="C2", label=r"$xy=1$")
ax.plot(x, 4 / x, color="C3", label=r"$xy=4$")
ax.axhline(0, color="k", lw=0.6)
ax.axvline(0, color="k", lw=0.6)
ax.text(1.25, 1.75, r"$D$", fontsize=11)
ax.set_xlim(-0.2, 3.2)
ax.set_ylim(-0.2, 3.2)
ax.set_aspect("equal", adjustable="datalim")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
ax.legend(loc="upper right", fontsize=7)

out = Path(__file__).resolve().parents[1] / "basic" / "basic_2017_autumn_d.pdf"
fig.savefig(out)
if len(sys.argv) > 1:
    fig.savefig(sys.argv[1], dpi=150)
