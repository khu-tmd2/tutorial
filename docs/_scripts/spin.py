"""NM과 FM에서 up/dn spin의 band가 채워지는 모습을 그린 개념도. 실제 계산 결과가 아니다."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

UP, DN = "#f47230", "#257de0"
e = np.linspace(-3.5, 3.5, 3000)
dos = lambda c: np.sqrt(np.clip(1 - ((e - c) / 2) ** 2, 0, None))   # 가운데가 c인 band
filled = lambda c, ef: np.trapezoid(np.where(e <= ef, dos(c), 0), e)
total = 2 * filled(0, 0.7)                                          # NM의 전자 수. FM에서도 같게 둔다

fig, axes = plt.subplots(1, 2, figsize=(7, 3.8), dpi=200, sharey=True)
for ax, name, split in zip(axes, ("Nonmagnetic (NM)", "Ferromagnetic (FM)"), (0, 0.75)):
    ef = brentq(lambda x: filled(-split, x) + filled(split, x) - total, -3, 3)
    for c, sign, color, lab in ((-split, -1, UP, "up"), (split, 1, DN, "dn")):
        g = dos(c)
        ax.fill_betweenx(e, 0, sign * g, where=e <= ef, color=color, alpha=0.45, lw=0)
        s = np.abs(e - c) <= 2.002                                  # band가 있는 곳만 선을 그린다
        ax.plot(sign * g[s], e[s], color=color, lw=2)
        ax.text(sign * 0.62, -3.35, lab, color=color, ha="center", fontsize=12, weight="bold")
    ax.axvline(0, color="#777777", lw=1)
    ax.axhline(ef, color="#333333", lw=1.2, ls="--")
    ax.text(1.42, ef + 0.1, r"$E_F$", ha="right", fontsize=12, color="#333333")
    ax.set(title=name, xlim=(-1.45, 1.45), ylim=(-3.6, 3.3), xticks=[], yticks=[], xlabel="DOS")
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Energy")
fig.tight_layout()
fig.savefig(Path(__file__).parent.parent / "_static" / "spin_nm_fm.png")
