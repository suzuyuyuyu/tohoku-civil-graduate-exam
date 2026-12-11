from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=2)
fig, ax = plt.subplots(figsize=(3.0, 3.0), layout="constrained")

L = 5.0
# principal axes: X along (1,2)/sqrt5, Y along (-2,1)/sqrt5
e1 = np.array([1, 2]) / np.sqrt(5)
e2 = np.array([-2, 1]) / np.sqrt(5)


def to_xy(X, Y):
    return X * e1[0] + Y * e2[0], X * e1[1] + Y * e2[1]


s = np.linspace(-1.9, 1.9, 300)
for sgn in (1, -1):
    ax.plot(*to_xy(sgn * 2 * np.cosh(s), np.sqrt(6) * np.sinh(s)), color="C0")
r = np.array([-L * 1.2, L * 1.2])
for v, lab, pos in ((e1, r"$X$", 4.6), (e2, r"$Y$", 4.6)):
    ax.plot(r * v[0], r * v[1], color="k", lw=0.6, ls="--")
    ax.text(pos * v[0] + 0.15, pos * v[1], lab)
for m in (np.sqrt(6) / 2, -np.sqrt(6) / 2):  # asymptotes Y = +-sqrt(6)/2 X
    X = np.array([-L, L])
    ax.plot(*to_xy(X, m * X), color="C1", lw=0.8, ls=":")
ax.plot(*to_xy(np.array([2, -2]), np.zeros(2)), "o", color="C0", ms=3)
ax.text(1.0, 0.75, r"$\left(\frac{2}{\sqrt{5}},\frac{4}{\sqrt{5}}\right)$", fontsize=8)
ax.axhline(0, color="k", lw=0.6)
ax.axvline(0, color="k", lw=0.6)
ax.set_xlim(-L, L)
ax.set_ylim(-L, L)
ax.set_aspect("equal", adjustable="box")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")

out = Path(__file__).resolve().parents[1] / "basic" / "basic_2010_autumn_hyperbola.pdf"
fig.savefig(out)
if len(sys.argv) > 1:
    fig.savefig(sys.argv[1], dpi=150)
