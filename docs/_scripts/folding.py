"""1차원 원자 사슬에서 셀을 두 배로 잡으면 band가 접히는 모습을 그린다.

위: 무한한 사슬과 unit cell (원자 1개, 2개). 아래: 각 셀의 band.
E(k) = -cos(ka)인 band 하나를 사용한 설명용 그림이다 (VASP 계산 결과가 아님).
실행: python docs/_scripts/folding.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

OUT = Path(__file__).resolve().parent.parent / "_static" / "band_folding.png"
BLUE, RED, GRAY = "#2471a3", "#c0392b", "#555555"


def energy(k):  # k의 단위는 pi/a
    return -np.cos(np.pi * k)


def chain(ax, n, title):
    """원자 n개를 unit cell로 잡은 1차원 사슬."""
    ax.scatter(range(6), [0] * 6, s=330, color="#f5b041", edgecolor="#7e5109", zorder=3)
    for x in (-1, 6):
        ax.text(x, 0, r"$\cdots$", fontsize=22, ha="center", va="center")
    left = 1.5
    ax.add_patch(Rectangle((left, -0.45), n, 0.9, fc="#d6eaf8", ec=BLUE, lw=2.2, zorder=1))
    ax.annotate("", xy=(left, 0.68), xytext=(left + n, 0.68),
                arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.6, shrinkA=0, shrinkB=0))
    ax.text(left + n / 2, 0.76, "a" if n == 1 else f"{n}a", fontsize=14, style="italic", ha="center", va="bottom")
    ax.set(xlim=(-1.5, 6.5), ylim=(-0.6, 1.25))
    ax.set_title(title, fontsize=13)
    ax.set_axis_off()


full, half = np.linspace(-1, 1, 401), np.linspace(-0.5, 0.5, 201)
outer = (full <= -0.5, full >= 0.5)
fig, ((c1, c2), (a, b)) = plt.subplots(2, 2, figsize=(10, 6.2), height_ratios=[1, 2.9])

chain(c1, 1, "Unit cell with 1 atom")
chain(c2, 2, "Unit cell with 2 atoms")

inner = np.abs(full) <= 0.5
a.plot(full[inner], energy(full[inner]), color=BLUE, lw=2.5)
for side in outer:
    a.plot(full[side], energy(full[side]), color=RED, lw=2.5)
a.set_title("1 band", fontsize=13)

b.plot(half, energy(half), color=BLUE, lw=2.5)
b.plot(half, energy(half + 1), color=RED, lw=2.5)
for side in outer:
    b.plot(full[side], energy(full[side]), color=RED, lw=1.4, ls="--", alpha=0.6)
for sign in (1, -1):  # BZ 경계(±0.5)를 기준으로 접는다: k -> 1 - k
    for k in (0.68, 0.8):
        b.annotate("", xy=(sign * (1 - k), energy(k)), xytext=(sign * k, energy(k)),
                   arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.6, mutation_scale=15, shrinkA=3, shrinkB=3))
b.set_title("2 bands (folded)", fontsize=13)

for ax, edge in ((a, 1), (b, 0.5)):
    ax.axvspan(-edge, edge, color="#f0f0f0", zorder=0)
    ax.set(xlim=(-1.1, 1.1), ylim=(-1.15, 1.15), yticks=[])
    ax.set_xticks([-1, -0.5, 0, 0.5, 1], [r"$-\pi/a$", r"$-\pi/2a$", r"$\Gamma$", r"$\pi/2a$", r"$\pi/a$"], fontsize=12)
    ax.set_xlabel("k", fontsize=12)
a.set_ylabel("Energy", fontsize=12)
fig.tight_layout()
fig.savefig(OUT, dpi=130, facecolor="white")
