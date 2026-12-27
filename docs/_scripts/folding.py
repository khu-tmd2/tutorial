"""1차원 원자 사슬에서 셀을 두 배로 잡으면 band가 접히는 모습을 그린다.

E(k) = -cos(ka)인 band 하나를 사용한 설명용 그림이다 (VASP 계산 결과가 아님).
실행: python docs/_scripts/folding.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "_static" / "band_folding.png"
BLUE, RED = "#2471a3", "#c0392b"


def energy(k):  # k의 단위는 pi/a
    return -np.cos(np.pi * k)


full, half = np.linspace(-1, 1, 401), np.linspace(-0.5, 0.5, 201)
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.4), sharey=True)

inner = np.abs(full) <= 0.5
a.plot(full[inner], energy(full[inner]), color=BLUE, lw=2.5)
for side in (full <= -0.5, full >= 0.5):
    a.plot(full[side], energy(full[side]), color=RED, lw=2.5)
a.set_title("Small cell (length a): 1 band", fontsize=13)

b.plot(half, energy(half), color=BLUE, lw=2.5)
b.plot(half, energy(half + 1), color=RED, lw=2.5)
for side in (full <= -0.5, full >= 0.5):
    b.plot(full[side], energy(full[side]), color=RED, lw=1.2, ls="--", alpha=0.6)
for x, dx in ((0.85, -1), (-0.65, 1)):
    b.annotate("", xy=(x + dx, energy(x)), xytext=(x, energy(x)),
               arrowprops=dict(arrowstyle="->", color="#777777", lw=1.2, shrinkA=4, shrinkB=4))
b.set_title("Doubled cell (length 2a): 2 bands", fontsize=13)

for ax, edge in ((a, 1), (b, 0.5)):
    ax.axvspan(-edge, edge, color="#f0f0f0", zorder=0)
    ax.set(xlim=(-1.1, 1.1), ylim=(-1.15, 1.15), yticks=[])
    ax.set_xticks([-1, -0.5, 0, 0.5, 1], [r"$-\pi/a$", r"$-\pi/2a$", r"$\Gamma$", r"$\pi/2a$", r"$\pi/a$"], fontsize=12)
    ax.set_xlabel("k", fontsize=12)
a.set_ylabel("Energy", fontsize=12)
fig.tight_layout()
fig.savefig(OUT, dpi=130, facecolor="white")
