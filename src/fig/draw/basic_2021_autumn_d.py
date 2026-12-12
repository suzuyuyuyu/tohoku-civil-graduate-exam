"""2021秋 微分積分：0 <= x <= z <= 1 - sqrt(x^2+y^2), y >= 0 の立体 D（円錐 z = 1 - r を平面 z = x で切った上側）。"""

import sys

import numpy as np
from fig3d import GP, views

# xy 上の影 x >= 0, y >= 0, x <= 1 - r を極座標 r = t / (1 + cos(phi)) で覆う
t, p = np.meshgrid(np.linspace(0.0, 1.0, 40), np.linspace(0.0, np.pi / 2, 40))
R = t / (1 + np.cos(p))
X, Y = R * np.cos(p), R * np.sin(p)
s, w = np.meshgrid(np.linspace(0.0, 1.0, 40), np.linspace(0.0, 1.0, 2))
s1 = np.linspace(0.0, 1.0, 200)

# 自己確認：上面・下面の点が D の閉包に入る
assert np.all(X <= 1 - R + 1e-12) and np.all(X >= 0) and np.all(Y >= 0)


def draw(ax):
    ax.plot_surface(X, Y, 1 - R, color=GP[0], alpha=0.3, linewidth=0, shade=False)  # 上面 z = 1 - r
    ax.plot_surface(X, Y, X, color=GP[1], alpha=0.3, linewidth=0, shade=False)  # 下面 z = x
    ax.plot_surface(s / 2, 0 * s, s / 2 + w * (1 - s), color=GP[2], alpha=0.3, linewidth=0, shade=False)  # y = 0
    ax.plot_surface(0 * s, s, w * (1 - s), color=GP[3], alpha=0.3, linewidth=0, shade=False)  # x = 0
    x = s1 / 2
    ax.plot(x, np.sqrt(1 - 2 * x), x, color=GP[1], lw=0.9)  # 円錐と z = x の交線
    ax.plot(0 * s1, s1, 1 - s1, color=GP[0], lw=0.9)  # 円錐と x = 0
    ax.plot(x, 0 * x, 1 - x, color=GP[0], lw=0.9)  # 円錐と y = 0
    ax.plot(x, 0 * x, x, color=GP[1], lw=0.9)  # z = x と y = 0


fig = views(draw, ((0, 0.9), (0, 1.25), (0, 1.25)), [(20, -135), (25, 40), (5, -20)], "basic_2021_autumn_d")
if len(sys.argv) > 1:
    fig.savefig(sys.argv[1], dpi=150)
