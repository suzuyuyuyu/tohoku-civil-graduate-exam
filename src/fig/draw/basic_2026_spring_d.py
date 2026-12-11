import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=2)

out = Path(__file__).resolve().parents[1] / "basic" / "basic_2026_spring_d.pdf"

# (u, v) = (r a, r (1 - a)) covers u + v <= 1; x = u^2, y = v^2, z = uv
r, a = np.meshgrid(np.linspace(0.0, 1.0, 40), np.linspace(0.0, 1.0, 40))
X, Y, Z = (r * a) ** 2, (r * (1 - a)) ** 2, r**2 * a * (1 - a)

s = np.linspace(0.0, 1.0, 200)
cx, cy, cz = s**2, (1 - s) ** 2, s * (1 - s)  # top edge over sqrt(x) + sqrt(y) = 1

fig = plt.figure(figsize=(3.2, 3.2), layout="constrained")
ax = fig.add_subplot(projection="3d")
ax.plot_surface(X, Y, Z, color="C0", alpha=0.45, linewidth=0)
# curved side wall over the base curve
S, W = np.meshgrid(s, np.linspace(0.0, 1.0, 2))
ax.plot_surface(S**2, (1 - S) ** 2, W * S * (1 - S), color="C1", alpha=0.35, linewidth=0)
ax.plot(cx, cy, 0 * s, color="k")
ax.plot(cx, cy, cz, color="k")
ax.plot([0, 1], [0, 0], [0, 0], color="k", lw=0.6)
ax.plot([0, 0], [0, 1], [0, 0], color="k", lw=0.6)
ax.text(0.85, 0.05, 0.0, r"$\sqrt{x}+\sqrt{y}=1$", fontsize=7, ha="left", va="top")
ax.text(0.25, 0.25, 0.26, r"$z=\sqrt{xy}$", fontsize=7, ha="center", va="bottom")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
ax.set_zlabel(r"$z$")
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_zlim(0, 0.3)
ax.set_box_aspect((1, 1, 0.8), zoom=0.85)
ax.view_init(elev=15, azim=-120)
fig.savefig(out)
if len(sys.argv) > 1:  # optional PNG preview path
    fig.savefig(sys.argv[1], dpi=150)
