"""Si diamond의 E-V 데이터와 Birch-Murnaghan fitting 그림을 만든다. 값: tut 3 (Å^3/cell, eV/cell, 원자 8개)"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

v = np.array([148.11, 151.33, 154.55, 157.77, 160.99, 164.21, 167.43, 170.65, 173.87]) / 8
e = np.array([-42.91822592, -43.10909531, -43.24773361, -43.33926325, -43.38832232,
              -43.39911151, -43.37532137, -43.32064473, -43.23809966]) / 8


def bm(vol, e0, b, bp, v0):
    x = (v0 / vol) ** (2 / 3)
    return e0 + 9 * v0 * b / 16 * ((x - 1) ** 3 * bp + (x - 1) ** 2 * (6 - 4 * x))


p, _ = curve_fit(bm, v, e, p0=(e.min(), 0.5, 4, v[e.argmin()]))
print("E0 %.5f eV/atom, B %.1f GPa, B' %.2f, V0 %.3f A^3/atom" % (p[0], p[1] * 160.2177, p[2], p[3]))
fig, ax = plt.subplots(figsize=(6.4, 4), dpi=200)
x = np.linspace(17.9, 22.3, 300)
ax.plot(x, bm(x, *p), color="#f47230", lw=2, label="Birch-Murnaghan fit", zorder=2)
ax.plot(v, e, "o", color="#257de0", ms=8, mec="white", mew=1.2, label="VASP", zorder=3)
ax.plot([p[3]] * 2, [-5.44, p[0]], color="#777777", lw=1, ls="--", zorder=1)
ax.annotate(r"$V_0$", (p[3], -5.437), xytext=(5, 0), textcoords="offset points", fontsize=12, color="#333333")
ax.set(xlabel=r"Volume ($\mathrm{\AA}^3$/atom)", ylabel="Energy (eV/atom)", xlim=(17.9, 22.3), ylim=(-5.44, -5.34))
ax.grid(axis="y", color="#e8e7e2", lw=0.8)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(Path(__file__).parent.parent / "_static" / "eos_si.png")
