"""2022秋 微分積分：円柱 x^2+y^2 <= 2x の内側で z = 0 と z = x^2+y^2 に挟まれた立体 D。"""

import sys

import numpy as np
from fig3d import GP, views

# 底面の円 (x-1)^2 + y^2 <= 1 を (1 + rho cos t, rho sin t) で覆う
t = np.linspace(0.0, 2 * np.pi, 121)
T, R = np.meshgrid(t, np.linspace(0.0, 1.0, 30))
X, Y = 1 + R * np.cos(T), R * np.sin(T)
cx, cy = 1 + np.cos(t), np.sin(t)  # 円柱の切り口
ztop = cx**2 + cy**2  # = 2x
Tw, W = np.meshgrid(t, np.linspace(0.0, 1.0, 2))


def draw(ax):
    ax.plot_surface(X, Y, X**2 + Y**2, color=GP[0], alpha=0.3, linewidth=0, shade=False)  # 上面 z = x^2+y^2
    ax.plot_surface(1 + np.cos(Tw), np.sin(Tw), W * 2 * (1 + np.cos(Tw)), color=GP[1], alpha=0.3, linewidth=0, shade=False)  # 側面 x^2+y^2 = 2x
    ax.plot_surface(X, Y, 0 * X, color=GP[2], alpha=0.3, linewidth=0, shade=False)  # 底面 z = 0
    ax.plot(cx, cy, 0 * t, color=GP[2], lw=0.9)  # 底面の縁
    ax.plot(cx, cy, ztop, color=GP[0], lw=0.9)  # 上面の縁


fig = views(draw, ((0, 2.6), (-1.5, 2.2), (0, 4.5)), [(20, -110), (20, 25), (60, -35)], "basic_2022_autumn_d", aspect=(1, 1.4, 1.1))
if len(sys.argv) > 1:
    fig.savefig(sys.argv[1], dpi=150)
