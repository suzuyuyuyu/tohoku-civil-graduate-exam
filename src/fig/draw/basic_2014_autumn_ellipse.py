from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=2)
fig, ax = plt.subplots(figsize=(3.0, 3.0), layout="constrained")

n1 = np.array([3.0, -4.0]) / 5  # 短軸方向 (固有値 2)
n2 = np.array([4.0, 3.0]) / 5   # 長軸方向 (固有値 1)
a, b = 1.0, 1 / np.sqrt(2)
th = np.linspace(0, 2 * np.pi, 400)
p = np.outer(n2, a * np.cos(th)) + np.outer(n1, b * np.sin(th))
ax.plot(p[0], p[1], color="C0")
# 長軸・短軸
ax.plot(*np.c_[-a * n2, a * n2], color="C1", lw=0.8)
ax.plot(*np.c_[-b * n1, b * n1], color="C1", lw=0.8)
ax.text(*(a * n2 + [0.05, 0.08]), r"$2a=2$", ha="right", va="bottom", fontsize=8)
ax.text(*(b * n1 + [0.05, -0.05]), r"$2b=\sqrt{2}$", va="top", fontsize=8)
# 角度
r = 0.35
t = np.linspace(0, np.arctan2(3, 4), 50)
ax.plot(r * np.cos(t), r * np.sin(t), color="k", lw=0.6)
ax.text(0.4, 0.08, r"$\tan^{-1}\frac{3}{4}$", fontsize=8)
t = np.linspace(np.arctan2(-4, 3), 0, 50)
ax.plot(0.25 * np.cos(t), 0.25 * np.sin(t), color="k", lw=0.6)
ax.text(0.36, -0.2, r"$-\tan^{-1}\frac{4}{3}$", fontsize=8)

ax.axhline(0, color="k", lw=0.5)
ax.axvline(0, color="k", lw=0.5)
ax.set_xlim(-1.2, 1.2)
ax.set_ylim(-1.2, 1.2)
ax.set_aspect("equal", adjustable="datalim")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
fig.savefig(Path(__file__).resolve().parents[1] / "basic" / "basic_2014_autumn_ellipse.pdf")
fig.savefig(Path.home() / "tmp" / "exam-E" / "basic_2014_autumn_ellipse.png", dpi=150)
