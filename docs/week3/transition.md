# Si I, II, VII과 Transition Pressure

**목표**: Si의 세 가지 구조에 대해 EOS를 구하고, 압력을 높일 때 어느 구조가 안정해지는지 찾습니다.

**준비물**: [부피에 따른 energy와 EOS](eos.md)에서 구한 Si I의 결과, `volume.py`, `EOS3.py`

## 압력을 주면 구조가 바뀐다

우리가 아는 Si는 diamond 구조이지만, 세게 누르면 원자의 배열이 바뀝니다. 이것을 **phase transition**이라고 합니다. 이번에는 다음 세 구조를 비교합니다.

| 이름 | 구조 | Space group | 셀의 모양 |
|---|---|---|---|
| Si I | Diamond | Fd-3m | Cubic |
| Si II | β-Sn | I4₁/amd | Tetragonal |
| Si VII | HCP | P6₃/mmc | Hexagonal |

압력에 따른 Si의 구조는 [이 리뷰 논문](https://pubs.aip.org/aip/apr/article/3/4/040807/124058/Novel-silicon-phases-and-nanostructures-for-solar)의 그림 1에 정리되어 있습니다. 실험에서 Si I은 약 11~12 GPa에서 Si II로 바뀌고, Si VII은 42 GPa가 넘는 높은 압력에서 나타납니다.

:::{note}
Si II가 바로 Si VII로 바뀌는 것은 아닙니다. 실제로는 그 사이에 Si XI(*Imma*), Si V(simple hexagonal), Si VI(*Cmca*)을 차례로 거칩니다. 여기서는 enthalpy를 비교하는 방법을 익히기 위해 차이가 뚜렷한 세 구조를 골랐습니다. Si II와 아주 비슷한 Si V는 마지막 과제에서 다룹니다.
:::

## 1. 구조 준비하기

- **Si I**: 앞에서 쓴 것을 그대로 씁니다.
- **Si II**: Materials Project의 [mp-92](https://next-gen.materialsproject.org/materials/mp-92)에서 `POSCAR` 형식으로 받습니다.
- **Si VII**: HCP는 간단한 구조이므로 `POSCAR`를 직접 만듭니다.

```text
Si VII (hcp)
1.0
   2.7250000   0.0000000   0.0000000
  -1.3625000   2.3599192   0.0000000
   0.0000000   0.0000000   4.4500000
Si
2
Direct
   0.3333333333   0.6666666667   0.2500000000
   0.6666666667   0.3333333333   0.7500000000
```

$a$와 $c$는 시작하는 값입니다. 부피는 약 14.3 Å³/atom이고, $c/a$는 같은 크기의 공을 가장 빽빽하게 쌓을 때의 값인 1.633으로 두었습니다.

두 구조 모두 VESTA로 열어 구조를 살펴보고, space group이 위의 표와 같은지와 셀 안의 **원자 수**(`POSCAR` 7번 줄)를 확인합니다. 원자 수는 `EOS.in`에 적어야 합니다.

구조마다 폴더를 따로 만듭니다.

```bash
mkdir Si_I Si_II Si_VII
```

## 2. 계산 조건 맞추기

세 구조의 energy를 서로 비교하므로 `POTCAR`, `ENCUT`, `GGA`, `PREC`, `EDIFF`는 **모두 똑같이** 맞춥니다.

`KPOINTS`는 숫자를 똑같이 맞추면 안 됩니다. 셀의 크기가 다르기 때문입니다. 대신 **k-point의 촘촘한 정도**를 맞춥니다. 간단한 방법은 각 방향에서 `셀의 길이 × 나누는 수`를 비슷하게 하는 것입니다.

:::{tip}
Si I에서 5.44 Å를 9로 나눴다면 5.44 × 9 ≈ 49 Å입니다. Si VII은 $a$ = 2.725 Å이므로 49 ÷ 2.725 ≈ 18, $c$ = 4.45 Å이므로 49 ÷ 4.45 ≈ 11, 즉 `18 18 11`로 나눕니다.
:::

Si II와 Si VII은 **금속**이라 Si I보다 k-point가 더 많이 필요할 수 있습니다. 두 구조도 [수렴 테스트](../week1/kpoints.md)를 하고, 오차를 1 meV/atom보다 작게 맞춥니다. 구조 사이의 작은 energy 차이로 transition pressure가 정해지기 때문입니다.

## 3. 구조마다 EOS 구하기

각 폴더에서 [앞 페이지](eos.md)의 1번부터 4번까지를 그대로 합니다. 다른 점은 세 가지입니다.

- **부피의 범위**: 비교할 압력까지 들어가도록 넓힙니다. 아래 값으로 시작하고, 충분한지는 `EOS.dat`의 둘째 열(P)로 확인합니다.

  | 구조 | 필요한 압력 (GPa) | 부피 변화 (%) |
  |---|---|---|
  | Si I | 0~20 | 앞에서 한 것에 `-10`, `-12`, `-14`를 더함 |
  | Si II, Si VII | 0~50 | `-28`부터 `8`까지 4 간격 (10개) |

- **`EOS.in`의 원자 수**: 구조마다 다릅니다. 꼭 고치세요.
- **`EOS.in`의 부피 범위(4번 줄)**: 계산한 부피에 맞춰 넓힙니다.

끝나면 결과를 한곳에 모읍니다.

```bash
cp Si_I/EOS.dat EOS_I.dat
cp Si_II/EOS.dat EOS_II.dat
cp Si_VII/EOS.dat EOS_VII.dat
```

`EOS.dat`의 네 열은 차례대로 V(Å³/atom), P(GPa), E(eV/atom), H(eV/atom)입니다.

## 4. V-E curve

세 곡선을 한 그래프에 그립니다.

```text
set xlabel "Volume (A^3/atom)"
set ylabel "Energy (eV/atom)"
plot "EOS_I.dat"  u 1:3 w l lw 2 t "Si I", \
     "EOS_II.dat" u 1:3 w l lw 2 t "Si II", \
     "EOS_VII.dat" u 1:3 w l lw 2 t "Si VII"
```

:::{note}
예시 그래프는 준비 중입니다.
:::

그래프에서 다음을 찾아보세요.

- 가장 낮은 곡선은 어느 구조입니까? 그것이 압력이 없을 때 안정한 구조입니다.
- 세 구조의 $V_0$를 비교해 보세요. 원자가 더 빽빽하게 모인 구조는 어느 것입니까?

## 5. P-H curve와 transition pressure

압력이 있을 때는 energy 대신 **enthalpy**를 비교합니다. 온도가 0 K이면 같은 압력에서 enthalpy가 가장 낮은 구조가 안정합니다.

$$
H = E + PV
$$

두 구조의 enthalpy가 같아지는 압력이 **transition pressure** $P_t$입니다.

$$
H_{\mathrm{I}}(P_t) = H_{\mathrm{II}}(P_t)
$$

### 생각해 봅시다

1. Si II의 최소 energy는 Si I보다 높습니다. 그런데 왜 압력을 주면 Si II가 더 안정해질까요? $H = E + PV$에서 답을 찾아보세요.
2. Energy만 비교해서는 왜 안 될까요?

### Enthalpy 차이 그리기

`H`를 그대로 그리면 세 선이 거의 붙어 보여 만나는 곳을 읽기 어렵습니다. 그래서 Si II를 기준으로 한 **차이**를 그립니다. 파일마다 압력 값이 다르므로, 같은 압력에서의 `H`를 먼저 구해야 합니다. Si I은 20 GPa까지, Si VII은 50 GPa까지 비교합니다. 아래를 `hdiff.py`로 저장합니다.

```python
import numpy as np

REF = "II"                           # 기준 구조
PMAX = {"I": 20, "VII": 50}          # 비교할 구조와 최대 압력 (GPa)

def enthalpy(name, P):
    p, h = np.loadtxt(f"EOS_{name}.dat", usecols=(1, 3), unpack=True)
    order = np.argsort(p)            # 압력이 커지는 순서로 정렬
    p, h = p[order], h[order]
    if p[0] > P[0] or p[-1] < P[-1]:
        raise SystemExit(f"EOS_{name}.dat: 압력 범위가 부족합니다 ({p[0]:.1f} ~ {p[-1]:.1f} GPa)")
    return np.interp(P, p, h)        # 같은 압력에서의 H

for name, pmax in PMAX.items():
    P = np.linspace(0, pmax, 10 * pmax + 1)
    d = enthalpy(name, P) - enthalpy(REF, P)
    np.savetxt(f"Hdiff_{name}.dat", np.c_[P, d], fmt="%12.6f",
               header=f"P(GPa)  H_{name}-H_{REF} (eV/atom)")
    for i in np.where(d[:-1] * d[1:] < 0)[0]:
        print(f"Si {name} = Si {REF}: %.1f GPa" % (P[i] - d[i] * (P[i+1] - P[i]) / (d[i+1] - d[i])))
```

```bash
python3 hdiff.py
```

`Hdiff_I.dat`와 `Hdiff_VII.dat`를 gnuplot으로 그립니다.

```text
set xlabel "Pressure (GPa)"
set ylabel "H - H(Si II) (eV/atom)"
set xzeroaxis
plot "Hdiff_I.dat"   u 1:2 w l lw 2 t "Si I", \
     "Hdiff_VII.dat" u 1:2 w l lw 2 t "Si VII"
```

가로축(0)이 Si II입니다. **0보다 아래에 있는 구조가 Si II보다 안정**하고, 선이 0을 지나는 곳에서 두 구조의 enthalpy가 같습니다. `hdiff.py`가 출력한 값이 그래프와 맞는지 눈으로 확인하세요.

:::{note}
예시 그래프는 준비 중입니다.
:::

## 6. 실험과 비교하기

실험과는 **Si I → Si II**만 비교합니다. 실험에서는 약 11~12 GPa에서 바뀝니다. Si II와 Si VII의 선이 만나는 압력은 실제 transition pressure가 아닙니다. 그 전에 다른 구조들이 더 안정해지기 때문입니다.

계산한 값과 비교해 보세요. 차이가 난다면 다음을 생각해 봅니다.

- **셀의 모양을 고정했습니다.** Si II와 Si VII은 cubic이 아니라서, 누르면 부피뿐 아니라 c/a 비율도 변합니다. 이번에는 부피만 바꿨으므로 이 효과가 빠져 있습니다. [Week 4](../week4/eos.md)에서 셀 모양까지 relax해 다시 계산합니다.
- **Functional의 오차**: 구조 사이의 energy 차이는 functional에 따라 달라집니다.
- **온도**: 계산은 0 K이고, 실험은 보통 상온에서 합니다.

## 과제

1. 세 구조의 $V_0$, $E_0$, $B$를 표로 정리하세요.
2. V-E curve와 P-H curve를 그리고, I → II의 transition pressure를 구해 실험과 비교하세요.
3. 5번의 "생각해 봅시다"에 대한 답을 적으세요.
4. V-E curve에서 Si I과 Si II에 함께 접하는 직선(common tangent)을 그어 보세요. 직선의 기울기와 transition pressure는 어떤 관계가 있습니까? (1 eV/Å³ = 160.2 GPa)
5. **비슷한 두 구조 구분하기**: Si V(simple hexagonal, [mp-34](https://next-gen.materialsproject.org/materials/mp-34))도 같은 방법으로 0~20 GPa까지 계산해 `EOS_V.dat`를 만들고, `hdiff.py`의 `PMAX`에 `"V": 20`을 더해 실행하세요.
   - V-E curve에서 Si II와 Si V를 구분할 수 있습니까?
   - Enthalpy 차이 그래프에서 gnuplot의 `set yrange [-0.03:0.03]`으로 세로축을 좁혀 보세요. 무엇이 보입니까?
   - Si V의 energy가 1 meV/atom만 달라지면 두 선이 만나는 압력은 얼마나 변합니까? 그 압력을 믿으려면 무엇을 확인해야 할까요?
