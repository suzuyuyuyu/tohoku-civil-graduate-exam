"""2023春 微分積分：y >= 0 の半円柱 y^2 <= x - x^2 の内側で z = 0 と z = 2 sqrt(x) に挟まれた立体 D。"""

import sys

import numpy as np
from fig3d import GP, views

# 底面の半円 (x-1/2)^2 + y^2 <= 1/4, y >= 0 を (x, a sqrt(x - x^2)) で覆う
x = np.linspace(0.0, 1.0, 201)
yc = np.sqrt(x - x**2)
X, A = np.meshgrid(x, np.linspace(0.0, 1.0, 30))
Y = A * np.sqrt(X - X**2)
Xw, W = np.meshgrid(x, np.linspace(0.0, 1.0, 2))
surf = dict(alpha=0.3, linewidth=0, shade=False)


def draw(ax):
    ax.plot_surface(X, Y, 2 * np.sqrt(X), color=GP[0], **surf)  # 上面 z^2 = 4x
    ax.plot_surface(Xw, np.sqrt(Xw - Xw**2), W * 2 * np.sqrt(Xw), color=GP[1], **surf)  # 側面 y^2 = x - x^2
    ax.plot_surface(Xw, 0 * Xw, W * 2 * np.sqrt(Xw), color=GP[2], **surf)  # 側面 y = 0
    ax.plot_surface(X, Y, 0 * X, color=GP[3], **surf)  # 底面 z = 0
    ax.plot(x, yc, 2 * np.sqrt(x), color=GP[0], lw=0.9)  # 上面の縁
    ax.plot(x, 0 * x, 2 * np.sqrt(x), color=GP[0], lw=0.9)
    ax.plot(x, yc, 0 * x, color=GP[3], lw=0.9)  # 底面の縁
    ax.plot(x, 0 * x, 0 * x, color=GP[3], lw=0.9)
    ax.plot([1, 1], [0, 0], [0, 2], color=GP[1], lw=0.9)  # 側面どうしの境 x = 1


fig = views(draw, ((0, 1.3), (-0.3, 1.1), (0, 2.4)), [(20, -110), (20, 30), (55, -35)], "basic_2023_spring_d", aspect=(1, 1.05, 1.3))
if len(sys.argv) > 1:
    fig.savefig(sys.argv[1], dpi=150)
