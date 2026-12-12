"""2021春 微分積分：x, y, z >= 0, x^2+y^2+z^2 <= 1, x^2+y^2 <= x の立体 D（球面の下、円柱の内側）。"""

import sys

import numpy as np
from fig3d import GP, views

# 底面の半円板 (x - 1/2)^2 + y^2 <= 1/4, y >= 0 を極座標で覆う
t, p = np.meshgrid(np.linspace(0.0, 1.0, 30), np.linspace(0.0, np.pi, 60))
X, Y = 0.5 + 0.5 * t * np.cos(p), 0.5 * t * np.sin(p)
w = np.linspace(0.0, 1.0, 2)[:, None]
q = np.linspace(0.0, np.pi, 200)
cx, cy = 0.5 + 0.5 * np.cos(q), 0.5 * np.sin(q)  # 円柱 x^2 + y^2 = x の y >= 0 側
s = np.linspace(0.0, 1.0, 200)

# 自己確認：上面の点が D の閉包に入り、円柱上で球面の高さは sqrt(1 - x)
assert np.all(X**2 + Y**2 <= X + 1e-12) and np.all(Y >= 0)
assert np.allclose(np.sqrt(1 - cx**2 - cy**2), np.sqrt(1 - cx))


def draw(ax):
    ax.plot_surface(X, Y, np.sqrt(np.clip(1 - X**2 - Y**2, 0, None)), color=GP[0], alpha=0.3, linewidth=0, shade=False)  # 球面
    ax.plot_surface(cx + 0 * w, cy + 0 * w, w * np.sqrt(1 - cx), color=GP[1], alpha=0.3, linewidth=0, shade=False)  # 円柱面
    ax.plot_surface(s + 0 * w, 0 * s + 0 * w, w * np.sqrt(1 - s**2), color=GP[2], alpha=0.3, linewidth=0, shade=False)  # y = 0
    ax.plot(cx, cy, np.sqrt(1 - cx), color=GP[0], lw=0.9)  # 球面と円柱の交線
    ax.plot(s, 0 * s, np.sqrt(1 - s**2), color=GP[0], lw=0.9)  # 球面と y = 0
    ax.plot(cx, cy, 0 * q, color=GP[1], lw=0.9)  # 底面の半円


fig = views(draw, ((0, 1.25), (0, 1.0), (0, 1.25)), [(20, -110), (25, 40), (35, 100)], "basic_2021_spring_d")
if len(sys.argv) > 1:
    fig.savefig(sys.argv[1], dpi=150)
