"""MnO AFM의 전체 DOS 그림. tut 9 학생 결과의 그래프에서 읽은 값(mno_afm_dos.csv: energy, up, dn)을 다시 그린다."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

here = Path(__file__).parent
e, up, dn = np.loadtxt(here / "mno_afm_dos.csv", delimiter=",", unpack=True)
fig, ax = plt.subplots(figsize=(6.4, 4), dpi=200)
ax.fill_between(e, 0, up, color="#f47230", alpha=0.25, lw=0)
ax.fill_between(e, 0, dn, color="#257de0", alpha=0.25, lw=0)
ax.plot(e, up, color="#f47230", lw=1.4, label="up")
ax.plot(e, dn, color="#257de0", lw=1.4, label="dn")
ax.axhline(0, color="#777777", lw=0.8)
ax.axvline(0, color="#333333", lw=1, ls="--")
ax.set(xlabel=r"$E - E_F$ (eV)", ylabel="DOS (states/eV)", xlim=(-6, 6), ylim=(-13, 13))
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(here.parent / "_static" / "mno_afm_dos.png")
