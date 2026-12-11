from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=2)
fig, ax = plt.subplots(figsize=(3.0, 3.0), layout="constrained")

th = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(th), 2 * np.sin(th), color="C0")
xl = np.linspace(-0.4, 1.4, 2)
ax.plot(xl, 2 - 2 * xl, color="C1")
xs = np.linspace(0, 1, 200)
ax.fill_between(xs, 2 - 2 * xs, 2 * np.sqrt(1 - xs**2), color="C0", alpha=0.3, lw=0)

ax.text(0.55, 1.05, r"$D$")
ax.text(0.95, 1.6, r"$x^2+\frac{y^2}{4}=1$")
ax.text(1.05, -0.75, r"$2x+y=2$")
ax.plot([0, 1], [2, 0], "o", color="k", ms=3)
ax.text(0.08, 2.1, r"$(0,2)$")
ax.text(1.05, 0.1, r"$(1,0)$")

ax.axhline(0, color="k", lw=0.5)
ax.axvline(0, color="k", lw=0.5)
ax.set_aspect("equal", adjustable="datalim")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
fig.savefig(Path(__file__).resolve().parents[1] / "basic" / "basic_2014_spring_d.pdf")
fig.savefig(Path.home() / "tmp" / "exam-E" / "basic_2014_spring_d.png", dpi=150)
