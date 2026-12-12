"""3D の図の共通部品：同じ立体を複数の角度から描いて横に並べる。

枠・グリッド・目盛は消し、原点を通る矢印つきの軸だけを描く（2D の TikZ 図に合わせる）。
色は paperplot の gnuplot 配色（sty/examfig.sty の gp1, gp2, … と同じ順）。
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import paperplot

paperplot.use("gnuplot", n=4)
GP = paperplot.colors("gnuplot")
OUT = Path(__file__).resolve().parents[1] / "basic"


def axes3d(ax, lims, labels=("x", "y", "z"), aspect=None):
    """枠を消して、lims=((x0,x1),(y0,y1),(z0,z1)) の範囲に矢印つきの軸を描く。"""
    ax.set_axis_off()
    for k, (lo, hi) in enumerate(lims):
        p0, p1 = np.zeros(3), np.zeros(3)
        p0[k], p1[k] = lo, hi
        ax.quiver(*p0, *(p1 - p0), color="k", lw=0.5, arrow_length_ratio=0.06)
        ax.text(*(p1 + (p1 - p0) * 0.06), rf"${labels[k]}$", ha="center", va="center")
    ax.set_xlim(*lims[0])
    ax.set_ylim(*lims[1])
    ax.set_zlim(*lims[2])
    # aspect を省くと実寸の比。z が薄い立体は aspect で縦を伸ばす
    ax.set_box_aspect(aspect or [hi - lo for lo, hi in lims], zoom=0.9)


def views(draw, lims, angles, name, width=6.3, height=2.3, labels=("x", "y", "z"), aspect=None):
    """draw(ax) を angles=[(elev, azim), …] の各角度で描き、横に並べて name.pdf に保存する。"""
    fig = plt.figure(figsize=(width, height), layout="constrained")
    for k, (elev, azim) in enumerate(angles):
        ax = fig.add_subplot(1, len(angles), k + 1, projection="3d")
        draw(ax)
        axes3d(ax, lims, labels, aspect)
        ax.view_init(elev=elev, azim=azim)
    fig.savefig(OUT / f"{name}.pdf")
    return fig
