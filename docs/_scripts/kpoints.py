"""K-point 수렴 그림(PNG)을 만들고, 본문 표에 쓸 줄을 출력한다. 값: tut 1 (eV/cell)"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

k = [4, 5, 6, 7, 8, 9]
data = {
    "Si": (8, [-43.36797899, -43.38437609, -43.38746749, -43.38814588, -43.38828830, -43.38832268], "#257de0", "o"),
    "Cu": (4, [-14.82526893, -14.85970720, -14.83735625, -14.87297292, -14.85811710, -14.86448600], "#f47230", "s"),
}
fig, ax = plt.subplots(figsize=(6.4, 4), dpi=200)
ax.axhline(0, color="#b5b4ae", lw=1, zorder=1)
for name, (n, e, color, marker) in data.items():
    d = [(x - e[-1]) * 1000 / n for x in e]
    ax.plot(k, d, color=color, marker=marker, lw=2, ms=8, mec="white", mew=1.5, label=name, zorder=3)
    ax.annotate(name, (k[0], d[0]), xytext=(9, 3), textcoords="offset points", color="#333333", fontsize=11)
    if name == "Si":
        for i in range(6):
            print(f"| {k[i]} {k[i]} {k[i]} | {e[i]:.5f} | {'0 (기준)' if i == 5 else f'{d[i]:.3f}'} |")
ax.set(xlabel="k-point mesh (k × k × k)", ylabel="E − E(k = 9)  (meV/atom)", xticks=k)
ax.grid(axis="y", color="#e8e7e2", lw=0.8)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(Path(__file__).parent.parent / "_static" / "kpoints_convergence.png")
