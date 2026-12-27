"""MnO AFM의 U = 0, 2 eV 전체 DOS 비교. tut 9 학생 결과의 그래프에서 읽은 값을 다시 그린다."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

here = Path(__file__).parent
fig, axes = plt.subplots(2, 1, figsize=(6.4, 4.8), dpi=200, sharex=True)
for ax, name, label in zip(axes, ("mno_afm_dos.csv", "mno_afm_dos_u2.csv"), ("U = 0 eV", "U = 2 eV")):
    e, up, dn = np.loadtxt(here / name, delimiter=",", unpack=True)
    for y, c, lab in ((up, "#f47230", "up"), (dn, "#257de0", "dn")):
        ax.fill_between(e, 0, y, color=c, alpha=0.25, lw=0)
        ax.plot(e, y, color=c, lw=1.4, label=lab)
    ax.axhline(0, color="#777777", lw=0.8)
    ax.axvline(0, color="#333333", lw=1, ls="--")
    ax.text(0.02, 0.9, label, transform=ax.transAxes, fontsize=12, weight="bold")
    ax.set(ylabel="DOS (states/eV)", xlim=(-6, 6), ylim=(-13, 13))
    ax.spines[["top", "right"]].set_visible(False)
axes[0].legend(frameon=False, loc="upper right")
axes[1].set_xlabel(r"$E - E_F$ (eV)")
fig.tight_layout()
fig.savefig(here.parent / "_static" / "mno_dos_u.png")
