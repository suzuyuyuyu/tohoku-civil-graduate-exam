"""2026春 微分積分：sqrt(x)+sqrt(y)<=1 の上で z = sqrt(xy) と z = 0 に挟まれた立体 D。"""

import sys

import numpy as np
from fig3d import GP, views

# (u, v) = (r a, r (1 - a)) で u + v <= 1 を覆う。x = u^2, y = v^2, z = uv
r, a = np.meshgrid(np.linspace(0.0, 1.0, 40), np.linspace(0.0, 1.0, 40))
X, Y, Z = (r * a) ** 2, (r * (1 - a)) ** 2, r**2 * a * (1 - a)
s = np.linspace(0.0, 1.0, 200)
S, W = np.meshgrid(s, np.linspace(0.0, 1.0, 2))


def draw(ax):
    ax.plot_surface(X, Y, Z, color=GP[0], alpha=0.35, linewidth=0, shade=False)  # 上面 z = sqrt(xy)
    ax.plot_surface(S**2, (1 - S) ** 2, W * S * (1 - S), color=GP[1], alpha=0.3, linewidth=0, shade=False)  # 側面
    ax.plot(s**2, (1 - s) ** 2, 0 * s, color=GP[1], lw=0.9)  # 底面の縁 sqrt(x)+sqrt(y)=1
    ax.plot(s**2, (1 - s) ** 2, s * (1 - s), color=GP[0], lw=0.9)  # 上面の縁


fig = views(draw, ((0, 1.15), (0, 1.15), (0, 0.4)), [(20, -120), (20, -30), (35, 40)], "basic_2026_spring_d", aspect=(1, 1, 0.6))
if len(sys.argv) > 1:
    fig.savefig(sys.argv[1], dpi=150)
