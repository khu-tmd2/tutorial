"""FM과 AFM의 자성 배열과 unit cell을 1차원 사슬로 보인 개념도."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

UP, DN = "#f47230", "#257de0"
fig, axes = plt.subplots(2, 1, figsize=(7, 3), dpi=200)
for ax, name, sign, n in zip(axes, ("FM", "AFM"), ([1] * 6, [1, -1] * 3), (1, 2)):
    for i, s in enumerate(sign):
        c = UP if s > 0 else DN
        ax.annotate("", (i, 0.42 * s), xytext=(i, -0.42 * s), arrowprops=dict(arrowstyle="-|>", color=c, lw=2.2, mutation_scale=16))
        ax.plot(i, 0, "o", ms=13, color=c, mec="white", mew=1.2, zorder=3)
    ax.add_patch(Rectangle((-0.5, -0.62), n, 1.24, fill=False, ec="#333333", lw=1.5, ls="--"))
    ax.text(-0.75, 0, name, ha="right", va="center", fontsize=14, weight="bold")
    ax.text(5.75, 0, f"unit cell:\n{n} atom" + "s" * (n > 1), ha="left", va="center", fontsize=11, color="#333333")
    ax.set(xlim=(-1.6, 7.2), ylim=(-0.75, 0.75))
    ax.axis("off")
fig.tight_layout()
fig.savefig(Path(__file__).parent.parent / "_static" / "fm_afm_cell.png")
