"""Fe의 P-V 그림. DFT 곡선은 tut 8 학생 결과의 그래프에서 읽은 값(GPa, a.u.^3/atom), 실험 V0는 PRB 90, 155120의 Table I."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

AU3 = 0.148185                       # 1 a.u.^3 = 0.148185 A^3
curves = {
    "FM BCC (DFT)": ("#f47230", [0.43, 1.72, 3.12, 4.41, 5.70, 7.10, 8.49, 9.78, 10.54],
                     [76.85, 76.32, 75.73, 75.26, 74.79, 74.27, 73.77, 73.38, 73.07]),
    "NM HCP (DFT)": ("#257de0", [12.90, 15.70, 18.92, 22.15, 25.38, 28.60, 31.94, 34.73, 37.96, 41.18, 44.52, 47.96, 50.75, 54.09, 57.42],
                     [65.98, 65.45, 64.88, 64.33, 63.81, 63.29, 62.80, 62.38, 61.94, 61.49, 61.05, 60.61, 60.29, 59.88, 59.51]),
}
fig, ax = plt.subplots(figsize=(6.4, 4), dpi=200)
for name, (color, p, v) in curves.items():
    x = np.linspace(0 if p[0] < 1 else p[0], p[-1], 100)
    y = np.polyval(np.polyfit(p, v, 2), x) * AU3
    ax.plot(x, y, color=color, lw=2.2, label=name)
    print(name, "%.2f -> %.2f A^3/atom" % (y[0], y[-1]))
ax.plot(0, 78.9 * AU3, "s", color="#333333", ms=8, mec="white", mew=1, label=r"BCC, experiment ($V_0$)", clip_on=False, zorder=3)
ax.set(xlabel="Pressure (GPa)", ylabel=r"Volume ($\mathrm{\AA}^3$/atom)", xlim=(0, 60), ylim=(8.6, 12))
ax.grid(axis="y", color="#e8e7e2", lw=0.8)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(Path(__file__).parent.parent / "_static" / "fe_pv.png")
