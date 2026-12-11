from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=2)
fig, ax = plt.subplots(figsize=(3.0, 3.0), layout="constrained")

a = np.linspace(-2, 2, 400)
ax.plot(a, np.exp(a) - np.pi * a / 2, color="C0", label=r"$I(a)=e^{a}-\frac{\pi}{2}a$")
ax.plot(a, -np.pi * a / 2, color="C1", ls="--", label=r"$-\frac{\pi}{2}a$")
am = np.log(np.pi / 2)
Im = np.pi / 2 * (1 - am)
ax.plot([am], [Im], "o", color="k", ms=3)
ax.vlines(am, 0, Im, color="k", lw=0.5, ls=":")
ax.annotate(r"$\left(\log\frac{\pi}{2},\,\frac{\pi}{2}\bigl(1-\log\frac{\pi}{2}\bigr)\right)$",
            (am, Im), xytext=(-0.6, -1.4), fontsize=7,
            arrowprops=dict(arrowstyle="-", lw=0.5))
ax.plot([0], [1], "o", color="k", ms=3)
ax.axhline(0, color="k", lw=0.6)
ax.axvline(0, color="k", lw=0.6)
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 4)
ax.set_xlabel(r"$a$")
ax.set_ylabel(r"$I$")
ax.legend(loc="upper center", fontsize=7)

out = Path(__file__).resolve().parents[1] / "basic" / "basic_2015_autumn_i.pdf"
fig.savefig(out)
if len(sys.argv) > 1:
    fig.savefig(sys.argv[1], dpi=150)
