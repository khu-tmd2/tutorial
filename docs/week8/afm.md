# AFM 계산: MnO

**목표**: MnO를 antiferromagnetic(AFM)으로 계산해, 전체 moment는 0이지만 Mn마다 moment가 있는 것을 확인합니다.

**준비물**: Mn과 O의 `POTCAR`, [6장](../week6/spin.md)의 spin-polarized 계산 방법

## AFM이란

[6장](../week6/spin.md)의 Fe는 모든 원자의 moment가 같은 방향인 ferromagnetic(FM)이었습니다. **Antiferromagnetic(AFM)** 물질에서는 원자마다 moment가 있지만 방향이 서로 반대입니다. 그래서 전체를 더하면 0이 됩니다.

MnO는 NaCl과 같은 구조이고, 약 118 K보다 낮은 온도에서 AFM입니다. Mn의 moment는 [111] 방향으로 한 층씩 번갈아 뒤집힙니다. FeO, CoO, NiO도 같은 방식입니다.

## 1. 셀을 먼저 생각하기

MnO의 primitive cell에는 Mn 1개와 O 1개가 있습니다. 이 셀로 AFM을 계산할 수 있을까요? 아래 그림을 보고 생각해 보세요.

```{figure} ../_static/fm_afm_cell.png
:alt: 위쪽 FM 사슬은 모든 화살표가 위를 향하고 unit cell에 원자가 1개 있다. 아래쪽 AFM 사슬은 화살표가 위아래로 번갈아 있고 unit cell에 원자가 2개 있다.
:width: 85%

원자의 종류와 간격이 같아도, moment의 방향까지 생각하면 AFM의 unit cell은 두 배로 커집니다.
```

VASP는 셀을 똑같이 반복합니다. Mn이 1개뿐이면 모든 Mn의 moment가 같은 방향이 되므로 FM만 만들 수 있습니다. AFM을 계산하려면 **up인 Mn과 dn인 Mn이 셀 안에 모두 있어야** 합니다. 그래서 Mn 2개와 O 2개가 있는 셀을 씁니다.

:::{important}
자성을 계산할 때는 **셀이 그 자성 구조를 담을 수 있는지** 먼저 확인하세요. 셀이 작으면 계산하지 못한 자성 구조가 있다는 것조차 알 수 없습니다.
:::

:::{important}
**Unit cell은 정해져 있는 것이 아니라, 필요에 따라 사람이 정하는 것입니다.** 같은 물질이라도 무엇을 보려는지에 따라 알맞은 셀이 다릅니다.
:::

## 2. 입력 파일

세 가지 자성을 비교합니다.

```bash
mkdir NM FM AFM
```

`POSCAR`, `POTCAR`, `KPOINTS`는 세 폴더에 **똑같이** 넣습니다. NM과 FM은 작은 셀로도 계산할 수 있지만, energy를 비교하기 쉽도록 모두 같은 셀을 씁니다.

### POSCAR

Lattice constant는 실험값(cubic으로 약 4.44 Å)을 썼습니다.

```text
MnO AFM cell
1.0
   4.4400000   2.2200000   2.2200000
   2.2200000   4.4400000   2.2200000
   2.2200000   2.2200000   4.4400000
Mn O
2 2
Direct
   0.0000000000   0.0000000000   0.0000000000
   0.5000000000   0.5000000000   0.5000000000
   0.2500000000   0.2500000000   0.2500000000
   0.7500000000   0.7500000000   0.7500000000
```

셀이 길쭉해 보이지만 원자의 배열은 NaCl 구조 그대로입니다. VESTA로 열어 Mn 주위에 O가 6개 있는지, Mn–O 거리가 모두 2.22 Å인지 확인하세요.

### KPOINTS

`8 8 8`로 시작하고, 수렴을 확인합니다.

```text
k-mesh
0
Gamma
8 8 8
0 0 0
```

### INCAR

6장의 `INCAR`를 그대로 씁니다. 다른 것은 `ISPIN`과 `MAGMOM`뿐입니다.

| 폴더 | `ISPIN` | `MAGMOM` |
|---|---|---|
| `NM` | `1` | 쓰지 않음 |
| `FM` | `2` | `5.0 5.0 0.0 0.0` |
| `AFM` | `2` | `5.0 -5.0 0.0 0.0` |

`MAGMOM`은 `POSCAR`의 원자 순서대로 적습니다. 차례대로 Mn, Mn, O, O입니다. **음수는 dn 방향**이라는 뜻입니다.

왜 `5.0`일까요? MnO에서 Mn은 전자 2개를 잃은 Mn²⁺이고, 3d 전자가 5개 남습니다. 다섯 개가 모두 같은 spin이면 moment는 5 $\mu_B$입니다. 예상되는 값에서 출발하는 것입니다.

## 3. Energy 비교하기

세 계산이 모두 수렴했는지 확인합니다.

```bash
grep "EDIFF is reached" */OUTCAR
```

그다음 세 폴더에서 마지막 total energy를 하나씩 찾습니다.

```bash
grep "free  energy   TOTEN" NM/OUTCAR | tail -1
grep "free  energy   TOTEN" FM/OUTCAR | tail -1
grep "free  energy   TOTEN" AFM/OUTCAR | tail -1
```

셀 안에 MnO가 2개 있으므로 2로 나눠 MnO 하나당 energy로 적습니다.

| | Energy (eV/MnO) | AFM과의 차이 (meV/MnO) |
|---|---:|---:|
| NM | | |
| FM | | |
| AFM | | 0 |

가장 안정한 것은 어느 것입니까? NM과의 차이와 FM과의 차이는 크기가 비슷합니까?

:::{note}
예시 결과는 준비 중입니다.
:::

## 4. Magnetic moment 확인하기

`AFM` 폴더에서 셀 전체의 moment를 봅니다.

```bash
tail -1 OSZICAR
```

`mag=`이 0에 아주 가까워야 합니다. 이 값만 보면 자성이 없는 것처럼 보입니다. 이번에는 원자별 moment를 봅니다.

```bash
grep -A 9 "magnetization (x)" OUTCAR | tail -10
```

Mn 두 개의 `tot`은 크기가 같고 부호가 반대여야 합니다. 실험에서 얻은 Mn의 moment는 약 4.6~4.8 $\mu_B$입니다.

:::{important}
**`mag= 0`이라고 해서 자성이 없는 것이 아닙니다.** NM과 AFM은 둘 다 전체 moment가 0입니다. 원자별 moment를 봐야 구분할 수 있습니다.

AFM으로 시작했는데 원자별 moment가 모두 0이거나 부호가 같아졌다면, 계산이 다른 자성 상태로 간 것입니다. 끝난 뒤에 꼭 확인하세요.
:::

## 5. 전체 DOS

[6장](../week6/dos.md)과 같은 방법으로 `AFM` 폴더의 up과 dn DOS를 그립니다.

```{figure} ../_static/mno_afm_dos.png
:alt: MnO AFM의 전체 DOS. 위쪽의 up과 아래쪽의 dn이 서로 대칭이고, 0에서 약 1.6 eV까지 DOS가 거의 0이다.
:width: 85%

MnO(AFM)의 전체 DOS. 학생이 계산한 예시입니다.
```

Fe의 FM과 달리 **up과 dn의 DOS가 똑같습니다.** 한쪽 Mn에서 up이 많은 만큼 다른 쪽 Mn에서 dn이 많기 때문입니다.

`NM`의 DOS도 그려서 Fermi level 근처를 비교하세요. NM은 금속이지만 AFM은 band gap이 있습니다. 실제 MnO는 절연체입니다.

:::{tip}
Band gap을 읽을 때는 세로축을 `set yrange [-0.5:0.5]`처럼 좁혀서 보세요. MnO의 conduction band 바닥은 DOS가 아주 작아, 보통 크기로 그리면 gap이 실제 계산값보다 넓어 보입니다.
:::

## 6. Mn1과 Mn2의 DOS 나눠 보기

전체 DOS로는 보이지 않던 차이를 원자별로 나눠 확인합니다. 이것을 **projected DOS(PDOS)** 라고 합니다. `LORBIT = 11`로 계산했으므로 `DOSCAR`에 원자별 DOS도 들어 있습니다. `AFM` 폴더에서 VASPKIT으로 뽑습니다.

1. `11`: Density-of-States
2. `112`: Projected Density-of-States of Selected One Atom
3. 원자 번호: `1` (`POSCAR`에서 첫 번째 원자, Mn1)

`ls`로 새로 생긴 파일을 확인합니다. Spin 계산이므로 up과 dn 파일이 따로 생깁니다. 다음 원자를 뽑으면 같은 이름으로 덮어쓸 수 있으니, 바로 `mv`로 이름을 바꿉니다.

```bash
mv (up 파일) Mn1_up.dat
mv (dn 파일) Mn1_dn.dat
```

VASPKIT을 다시 실행해 원자 번호 `2`(Mn2)로 같은 일을 하고, `Mn2_up.dat`, `Mn2_dn.dat`로 이름을 바꿉니다.

`head -3 Mn1_up.dat`로 열을 확인합니다. 첫째 열이 E - E_F이고, 그 뒤로 `s`, `py`, `pz`, `px`, `dxy`, `dyz`, `dz2`, `dxz`, `dx2`, `tot`가 차례로 나옵니다. 6번부터 10번 열이 다섯 개의 d orbital이므로, 이것을 더하면 3d DOS입니다.

```text
set xlabel "E - E_F (eV)"
set ylabel "Mn 3d DOS (states/eV)"
set xrange [-8:6]
set xzeroaxis lt 1 lc rgb "black"
d(x) = abs(x)    # dn 파일의 값이 음수로 적혀 있어도 그릴 수 있게
set multiplot layout 2,1
plot "Mn1_up.dat" u 1:($6+$7+$8+$9+$10) w l lw 2 lc rgb "red" t "Mn1 up", \
     "Mn1_dn.dat" u 1:(-d($6+$7+$8+$9+$10)) w l lw 2 lc rgb "blue" t "Mn1 dn"
plot "Mn2_up.dat" u 1:($6+$7+$8+$9+$10) w l lw 2 lc rgb "red" t "Mn2 up", \
     "Mn2_dn.dat" u 1:(-d($6+$7+$8+$9+$10)) w l lw 2 lc rgb "blue" t "Mn2 dn"
unset multiplot
```

dn 파일을 `head`로 열어 보세요. 값이 양수입니까, 음수입니까? `d(x)`는 어느 쪽이든 dn을 아래로 그리기 위한 것입니다.

Mn1의 up DOS는 Mn2의 어느 것과 같습니까? Fermi level 아래에는 Mn1의 up과 dn 중 어느 쪽이 채워져 있습니까?

:::{note}
예시 그래프는 준비 중입니다.
:::

### 생각해 봅시다

1. Mn1과 Mn2의 up DOS를 더하면 무엇이 됩니까? 5번에서 본 전체 DOS와 연결해 설명해 보세요.
2. 6장의 식으로 Mn1의 moment를 PDOS에서 구한다면, 무엇을 어디까지 더하면 될까요?
3. MnO는 118 K보다 높은 온도에서 AFM이 아닌데도 절연체입니다. 그런데 NM 계산은 금속이라고 합니다. NM 계산은 118 K보다 높은 온도의 MnO를 나타낸다고 할 수 있을까요? [6장의 NM과 PM](../week6/spin.md)을 떠올려 보세요.

## 다음 단계

실험에서 MnO의 band gap은 약 3.6~4.1 eV입니다. AFM으로 계산해 절연체라는 것은 맞았지만 gap은 훨씬 작습니다. [7장](../week7/transition.md)에서 본 DFT의 한계를 떠올리며, [DFT+U](dftu.md)로 이것을 보완합니다.

## 과제

1. 3번의 표를 채우고, 어느 자성이 가장 안정한지 적으세요.
2. AFM에서 전체 moment와 Mn별 moment를 적고, 실험값과 비교하세요.
3. NM과 AFM의 전체 DOS, 그리고 AFM의 Mn1과 Mn2의 PDOS를 그리세요.
4. "생각해 봅시다"에 대한 답을 적으세요.
5. 이 셀에서 만들 수 없는 AFM 배열도 있을까요? [001] 방향으로 한 층씩 뒤집히는 배열을 그려 보고, 어떤 셀이 필요한지 생각해 보세요.
