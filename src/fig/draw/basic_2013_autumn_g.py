from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=3)
fig, ax = plt.subplots(figsize=(3.0, 3.0), layout="constrained")

# 主軸の単位ベクトルと中心 (0, -1)
e1 = np.array([2.0, 1.0]) / np.sqrt(5)
e2 = np.array([-1.0, 2.0]) / np.sqrt(5)
c = np.array([0.0, -1.0])

# Y'^2 - 9X'^2 = 1 : Y' = ±cosh s, X' = sinh s / 3
s = np.linspace(-1.9, 1.9, 400)
for sg in (1, -1):
    p = c[:, None] + np.outer(e1, np.sinh(s) / 3) + np.outer(e2, sg * np.cosh(s))
    ax.plot(p[0], p[1], color="C0")
# 漸近線 Y' = ±3X'
u = np.linspace(-1.2, 1.2, 2)
for sg in (1, -1):
    p = c[:, None] + np.outer(e1, u) + np.outer(e2, sg * 3 * u)
    ax.plot(p[0], p[1], color="C2", ls="--", lw=0.8)
# 主軸 X', Y'
L = 3.2
for e, lab in ((e1, r"$X'$"), (e2, r"$Y'$")):
    ax.annotate("", xy=c + L * e, xytext=c - L * e,
                arrowprops=dict(arrowstyle="->", color="C1", lw=0.8))
    ax.text(*(c + L * e + 0.25 * e), lab, color="C1", ha="center", va="center")
ax.plot(*c, "o", color="k", ms=3)
ax.text(c[0] + 0.15, c[1] - 0.3, r"$(0,-1)$")
ax.text(-2.9, -3.7, r"$Y'^2-9X'^2=1$")

ax.axhline(0, color="k", lw=0.5)
ax.axvline(0, color="k", lw=0.5)
ax.set_xlim(-3, 3)
ax.set_ylim(-4, 2.4)
ax.set_aspect("equal", adjustable="datalim")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
fig.savefig(Path(__file__).resolve().parents[1] / "basic" / "basic_2013_autumn_g.pdf")
fig.savefig(Path.home() / "tmp" / "exam-E" / "basic_2013_autumn_g.png", dpi=150)
