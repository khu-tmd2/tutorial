# 부피에 따른 Energy와 EOS

**목표**: Si의 부피를 조금씩 바꿔 가며 energy를 계산하고, equation of state(EOS)로 fitting해 equilibrium volume과 bulk modulus를 구합니다.

**준비물**: 1장의 Si conventional cell(원자 8개) 입력 파일과 수렴한 k-mesh, Python

## EOS란

물질을 누르거나 늘리면 energy가 올라갑니다. 부피 $V$에 따른 energy $E(V)$를 그리면 아래로 볼록한 곡선이 되고, 여기에서 세 가지를 알 수 있습니다.

| 이름 | 기호 | 뜻 |
|---|---|---|
| Equilibrium volume | $V_0$ | Energy가 가장 낮은 부피. 압력이 0일 때의 부피입니다. |
| Equilibrium energy | $E_0$ | 그때의 energy |
| Bulk modulus | $B$ | 누르기 어려운 정도. 클수록 단단하고, 곡선이 가파릅니다. |

계산은 몇 개의 부피에서만 하고, 그 사이는 식으로 잇습니다. 이 튜토리얼에서는 **Birch-Murnaghan EOS**를 씁니다.

$$
E(V) = E_0 + \frac{9 V_0 B}{16} \left\{ \left[ \left(\frac{V_0}{V}\right)^{2/3} - 1 \right]^3 B' + \left[ \left(\frac{V_0}{V}\right)^{2/3} - 1 \right]^2 \left[ 6 - 4 \left(\frac{V_0}{V}\right)^{2/3} \right] \right\}
$$

$B'$은 압력에 따라 $B$가 변하는 정도입니다. 압력은 곡선의 기울기에서 나옵니다.

$$
P = -\frac{dE}{dV}
$$

## 1. 부피가 다른 POSCAR 만들기

새 폴더에 `POSCAR`, `POTCAR`, `INCAR`, `KPOINTS`, `vjob`을 준비하고, 연구실에서 만든 스크립트 {download}`volume.py <../files/volume.py>`를 내려받아 넣습니다.

```bash
cp POSCAR POSCAR_orig      # 원래 구조를 따로 보관
python3 volume.py
```

물어보는 것에 차례로 답합니다.

1. 구조 파일의 이름: `POSCAR`
2. 부피를 몇 번 바꿀지: `9`
3. 얼마나 바꿀지(%): `-8`, `-6`, `-4`, `-2`, `0`, `2`, `4`, `6`, `8`을 하나씩

`POSCAR_vol_-8.0`부터 `POSCAR_vol_8.0`까지 9개가 생깁니다.

### 생각해 봅시다: volume.py는 무엇을 하고 있을까?

스크립트가 대신 해 주는 일을 모르면 결과가 틀려도 알 수 없습니다. 다음으로 넘어가기 전에 `volume.py`를 열어 읽어 보세요. **AI에게 묻기 전에 먼저 스스로 답을 적어 봅니다.**

1. `diff POSCAR_orig POSCAR_vol_-2.0`으로 두 파일을 비교해 보세요. 몇 번째 줄이 바뀌었습니까? 나머지는 왜 그대로일까요?
2. 부피를 2% 줄였는데 그 숫자는 2% 줄지 않았습니다. 코드의 어느 줄 때문입니까? 왜 그렇게 해야 할까요?
3. 원자의 좌표는 그대로인데 원자 사이의 거리는 변합니다. 왜 그럴까요?
4. 스크립트를 쓰지 않고 부피가 4% 큰 `POSCAR`를 직접 만들어, 스크립트의 결과와 비교해 보세요.

## 2. 한 번에 계산하기

`vjob`에서 VASP를 실행하는 줄을 아래처럼 바꾸면 9개를 차례로 계산합니다. `mpiexec`가 있는 줄은 **자신의 `vjob`에 있던 것을 그대로** 쓰세요.

```bash
for i in -8.0 -6.0 -4.0 -2.0 0.0 2.0 4.0 6.0 8.0
do
  cp POSCAR_vol_$i POSCAR
  mpiexec -machinefile $TMPDIR/machines -n $NSLOTS vasp_std
  cp OUTCAR OUTCAR_$i
done
```

VASP는 항상 `POSCAR`를 읽고 `OUTCAR`에 씁니다. 그래서 계산할 때마다 구조를 `POSCAR`로 복사하고, 결과는 다른 이름으로 남깁니다.

:::{important}
부피 말고는 **모든 조건이 같아야** 합니다. `ENCUT`, k-mesh, `POTCAR`를 중간에 바꾸면 energy를 비교할 수 없습니다.
:::

계산이 끝나면 9개가 모두 수렴했는지 확인합니다. 파일 9개가 모두 나와야 합니다.

```bash
grep -l "EDIFF is reached" OUTCAR_*
```

## 3. 부피와 energy 모으기

각 `OUTCAR_`에서 부피와 마지막 energy를 찾습니다. 먼저 -8%입니다.

```bash
grep "volume of cell" OUTCAR_-8.0 | tail -1
grep "free  energy   TOTEN" OUTCAR_-8.0 | tail -1
```

같은 명령을 나머지 8개 파일에서도 하나씩 실행하고, 나온 숫자를 적어 둡니다. 그다음 `vi EV.dat`로 파일을 만들어 한 줄에 부피와 energy를 하나씩, 부피가 작은 것부터 적습니다. 다 적었으면 `cat EV.dat`로 9줄이 모두 들어갔는지 확인합니다.

아래는 9 9 9 mesh로 계산한 예입니다.

| 부피 변화 (%) | 부피 (Å³/cell) | Energy (eV/cell) |
|---:|---:|---:|
| -8 | 148.11 | -42.91823 |
| -6 | 151.33 | -43.10910 |
| -4 | 154.55 | -43.24773 |
| -2 | 157.77 | -43.33926 |
| 0 | 160.99 | -43.38832 |
| 2 | 164.21 | -43.39911 |
| 4 | 167.43 | -43.37532 |
| 6 | 170.65 | -43.32064 |
| 8 | 173.87 | -43.23810 |

Energy가 가장 낮은 곳이 **양쪽 끝이 아니라 가운데 근처**에 있어야 합니다. 끝에 있으면 부피의 범위를 그쪽으로 더 넓혀 다시 계산합니다.

## 4. EOS fitting

{download}`EOS3.py <../files/EOS3.py>`를 같은 폴더에 내려받습니다. NumPy, SciPy, Matplotlib이 필요합니다. 내 컴퓨터의 Ubuntu에서 실행한다면 다음과 같이 설치합니다.

```bash
sudo apt install python3-numpy python3-scipy python3-matplotlib
```

처음 실행하면 `EOS.in`이 없다는 말과 함께 예시 파일을 만들어 줍니다.

```bash
python3 EOS3.py
```

`vi`로 `EOS.in`을 열어 자신의 계산에 맞게 고칩니다.

```text
Si diamond
8                : natoms
1                : etype 1: Anstrom w/ eV 2: Bohr radius w/ Ry
140.0 180.0 100  : vplt1, vplt2, nvplt
9                : nevpt
148.11  -42.91822592
151.33  -43.10909531
154.55  -43.24773361
157.77  -43.33926325
160.99  -43.38832232
164.21  -43.39911151
167.43  -43.37532137
170.65  -43.32064473
173.87  -43.23809966
```

| 줄 | 뜻 |
|---|---|
| 1 | 설명 |
| 2 | 셀 안의 원자 수. 부피와 energy를 이 수로 나눠 원자당 값으로 바꿉니다. |
| 3 | 단위. VASP는 `1`(Å³, eV)입니다. |
| 4 | 곡선을 그릴 부피의 처음과 끝(셀 기준), 그 사이를 나누는 점의 수 |
| 5 | 데이터의 수 |
| 6 이후 | `EV.dat`의 내용 |

다시 실행하면 결과가 나오고 그래프 창이 뜹니다.

```text
E0:    -5.42497
B:      0.55431
Bp:     4.27899
V0:    20.44505
```

`EOS.dat`에는 부피에 따른 압력(P), energy(E), enthalpy(H)가 저장됩니다. `B`는 eV/Å³ 단위이고, GPa로 바꾼 값은 `EOS.dat`의 위쪽에 있습니다.

### 생각해 봅시다: EOS3.py는 무엇을 하고 있을까?

1. Fitting으로 정하는 값은 몇 개입니까? 그러면 계산한 부피는 적어도 몇 개여야 합니까?
2. `second` 함수는 왜 먼저 2차식으로 fitting할까요?
3. 원자 수(`natoms`)를 `8` 대신 `1`로 적으면 네 값 중 무엇이 바뀌고 무엇이 그대로입니까? 먼저 예상한 뒤 실행해 보세요.

## 5. 결과 읽기

```{figure} ../_static/eos_si.png
:alt: Si의 원자당 부피에 따른 energy. 계산한 점 9개를 지나는 아래로 볼록한 곡선이고, 최저점의 부피가 V0이다.
:width: 85%

Si(diamond)의 부피에 따른 energy와 Birch-Murnaghan fitting
```

| | 계산 (PBE) | 실험 |
|---|---:|---:|
| $V_0$ (Å³/atom) | 20.45 | 약 20.0 |
| Lattice constant (Å) | 5.469 | 5.431 |
| $B$ (GPa) | 88.8 | 약 98 |

계산한 부피는 실험보다 약 2% 크고, bulk modulus는 더 작습니다. PBE는 원자 사이의 결합을 조금 약하게 계산하는 경향이 있어, 많은 물질에서 이런 차이가 나타납니다.

:::{important}
**Fitting 결과를 믿기 전에 그래프에서 세 가지를 확인하세요.** 스크립트는 데이터가 부족해도 숫자를 내놓습니다.

1. **최소점이 데이터 안에 있는가?** $V_0$의 양쪽에 계산한 점이 여러 개씩 있어야 합니다. 최소점이 범위 밖에 있으면 $V_0$는 계산한 것이 아니라 짐작한 값입니다.
2. **부피의 범위가 충분히 넓은가?** 너무 좁으면 곡선이 휘는 정도가 잘 드러나지 않아 $B$와 $B'$이 부정확해집니다. 높은 압력을 보려면 그만큼 작은 부피까지 계산해야 합니다. 위의 Si에서는 -8%가 약 11 GPa에 해당합니다.
3. **곡선이 모든 점을 매끄럽게 지나는가?** 한 점만 크게 벗어나 있으면 그 계산이 수렴하지 않았거나 값을 잘못 옮겼을 수 있습니다.
:::

## 다음 단계

[Si I, II, VII과 transition pressure](transition.md)에서 다른 구조의 EOS와 비교합니다.

## 과제

1. Si의 EOS 곡선을 그리고 $V_0$, $E_0$, $B$를 구해 실험값과 비교하세요. $V_0$에서 lattice constant도 계산해 보세요.
2. `volume.py`와 `EOS3.py`의 "생각해 봅시다"에 대한 답을 적으세요.
3. 9개 중 가운데 5개만 써서 다시 fitting해 보세요. $V_0$와 $B$ 중 어느 쪽이 더 많이 변합니까?
