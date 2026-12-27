"""Si의 conventional cell과 primitive cell의 Brillouin zone을 같은 크기 기준으로 그린다.

좌표의 단위는 2*pi/a (a: conventional cell의 lattice constant).
실행: python docs/_scripts/bz.py
"""
from itertools import combinations, permutations, product
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "_static" / "bz_si.png"

cube = [np.array(v) for v in product((-0.5, 0.5), repeat=3)]
fcc = [np.array(v) for v in {p for s, t in product((0.5, -0.5), (1, -1)) for p in permutations((0, s, t))}]


def edges(verts, length):
    return [(a, b) for a, b in combinations(verts, 2) if abs(np.linalg.norm(a - b) - length) < 1e-6]


def draw(ax, segs, **kw):
    for a, b in segs:
        ax.plot(*zip(a, b), **kw)


def points(ax, pts, path, color):
    draw(ax, [(np.array(pts[p]), np.array(pts[q])) for p, q in zip(path, path[1:])], color=color, lw=2.2)
    for name, p in pts.items():
        ax.scatter(*p, color=color, s=28, depthshade=False)
        ax.text(p[0] + 0.05, p[1] + 0.05, p[2] + 0.06, name, fontsize=14, color="black")


sc_pts = {"Γ": (0, 0, 0), "X": (0, 0.5, 0), "M": (0.5, 0.5, 0), "R": (0.5, 0.5, 0.5)}
fcc_pts = {"Γ": (0, 0, 0), "X": (0, 1, 0), "W": (0.5, 1, 0), "K": (0.75, 0.75, 0), "L": (0.5, 0.5, 0.5)}

fig = plt.figure(figsize=(10, 5))
for i, title in enumerate(("Conventional cell (8 atoms)", "Primitive cell (2 atoms)"), 1):
    ax = fig.add_subplot(1, 2, i, projection="3d", proj_type="ortho")
    if i == 1:
        draw(ax, edges(cube, 1), color="#555555", lw=1.2)
        points(ax, sc_pts, ["Γ", "X", "M", "Γ", "R"], "#c0392b")
    else:
        draw(ax, edges(fcc, 0.5 ** 0.5), color="#555555", lw=1.2)
        draw(ax, edges(cube, 1), color="#999999", lw=0.9, ls="--")
        points(ax, fcc_pts, ["Γ", "X", "W", "K", "Γ", "L"], "#2471a3")
    ax.set_title(title, fontsize=14)
    ax.set(xlim=(-0.85, 0.85), ylim=(-0.85, 0.85), zlim=(-0.85, 0.85))
    ax.set_box_aspect((1, 1, 1), zoom=1.0)
    ax.view_init(elev=18, azim=28)
    ax.set_axis_off()
fig.subplots_adjust(left=0, right=1, bottom=0, top=0.92, wspace=0)
fig.savefig(OUT, dpi=130, facecolor="white")
