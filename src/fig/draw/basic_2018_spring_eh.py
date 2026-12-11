from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=2)
fig, ax = plt.subplots(figsize=(3.0, 3.0), layout="constrained")

th = np.linspace(0, 2 * np.pi, 300)
ax.fill(np.cos(th), 1 + np.sin(th), color="C0", alpha=0.2, lw=0)
th_h = np.linspace(-np.pi / 2, np.pi / 2, 150)
ax.fill(np.cos(th_h), 1 + np.sin(th_h), color="C1", alpha=0.35, lw=0)
ax.plot(np.cos(th), 1 + np.sin(th), color="C0")
ax.axhline(0, color="k", lw=0.6)
ax.axvline(0, color="k", lw=0.6)
ax.annotate(r"$E$", xy=(-0.5, 1.4), xytext=(-1.25, 2.15), fontsize=11,
            arrowprops=dict(arrowstyle="-", lw=0.6))
ax.text(0.4, 1.0, r"$H$", fontsize=11)
ax.text(0.3, 2.15, r"$x^2+(y-1)^2=1$")
ax.set_xticks([-1, 0, 1])
ax.set_yticks([0, 1, 2])
ax.plot([-1.4, 1.7], [-0.3, 2.45], alpha=0)  # pad data limits for labels
ax.set_aspect("equal", adjustable="datalim")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")

out = Path(__file__).resolve().parents[1] / "basic" / "basic_2018_spring_eh.pdf"
fig.savefig(out)
if len(sys.argv) > 1:
    fig.savefig(sys.argv[1], dpi=150)
