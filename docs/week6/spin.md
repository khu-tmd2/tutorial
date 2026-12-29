# Spin-polarized 계산: NM과 FM

**목표**: BCC Fe를 nonmagnetic(NM)과 ferromagnetic(FM)으로 계산해 energy를 비교하고, magnetic moment를 읽습니다.

**준비물**: Fe의 `POTCAR`, [1장](../week1/scf.md)의 SCF 계산 방법

## Spin을 구분해서 계산하기

전자에는 up과 dn 두 가지 spin이 있습니다. 지금까지는 어느 상태든 up과 dn 전자가 똑같이 채워져 있다고 보고 계산했습니다. 이것을 **nonmagnetic(NM)** 계산이라고 합니다. Up과 dn의 수가 같으므로 자성이 없습니다.

그런데 Fe처럼 자성이 있는 물질에서는 두 spin의 전자 수가 다릅니다. 이런 물질은 up과 dn을 따로 계산해야 하며, 이것을 **spin-polarized 계산**이라고 합니다.

```{figure} ../_static/spin_nm_fm.png
:alt: 왼쪽 NM에서는 up과 dn의 DOS가 좌우 대칭이고 같은 높이까지 채워져 있다. 오른쪽 FM에서는 up의 DOS가 아래로, dn의 DOS가 위로 옮겨져 up이 더 많이 채워져 있다.
:width: 85%

NM과 FM에서 전자가 채워진 모습(이해를 돕기 위한 그림). 색칠한 부분이 채워진 상태입니다. FM에서는 up의 energy가 낮아져 up 전자가 더 많습니다.
```

두 spin의 전자 수 차이가 **magnetic moment**입니다. 단위는 Bohr magneton($\mu_B$)입니다.

$$
m = (N_\uparrow - N_\downarrow)\ \mu_B
$$

자성 물질은 원자의 moment가 늘어선 방식에 따라 나눕니다.

- **Ferromagnetic(FM)**: 모든 원자의 moment가 같은 방향입니다. Fe가 그렇습니다.
- **Antiferromagnetic(AFM)**: 이웃한 원자의 moment가 서로 반대 방향이라 전체를 더하면 0입니다. [8장](../week8/afm.md)에서 다룹니다.

:::{important}
**Nonmagnetic(NM)과 paramagnetic(PM)은 다릅니다.** NM은 원자마다 moment가 아예 **없는** 상태입니다. 온도가 높아 자성을 잃은 Fe는 원자마다 moment가 남아 있고 방향만 제각각인 PM입니다. NM 계산은 자성이 얼마나 중요한지 알아보기 위한 비교 대상입니다.
:::

## 1. 입력 파일

폴더를 두 개 만듭니다.

```bash
mkdir NM FM
```

`POSCAR`, `POTCAR`, `KPOINTS`는 두 폴더에 **똑같이** 넣습니다. 구조가 같아야 energy의 차이가 자성 때문이라고 말할 수 있습니다.

### POSCAR

BCC Fe의 conventional cell입니다. 원자가 2개이고, lattice constant는 실험값인 약 2.87 Å를 씁니다.

```text
Fe bcc
1.0
   2.8700000   0.0000000   0.0000000
   0.0000000   2.8700000   0.0000000
   0.0000000   0.0000000   2.8700000
Fe
2
Direct
   0.0000000000   0.0000000000   0.0000000000
   0.5000000000   0.5000000000   0.5000000000
```

### KPOINTS

Fe는 금속이라 k-point가 많이 필요합니다. `16 16 16`으로 시작하고, [수렴 테스트](../week1/kpoints.md)로 충분한지 확인합니다. Energy뿐 아니라 **magnetic moment도 수렴하는지** 봐야 합니다.

```text
k-mesh
0
Gamma
16 16 16
0 0 0
```

### INCAR

두 폴더에 아래 내용을 넣습니다.

```text
SYSTEM = Fe
GGA    = PE
ISTART = 0
ICHARG = 2
ENCUT  = 500
PREC   = Accurate
EDIFF  = 1E-6
ISMEAR = -5
NEDOS  = 2000
LORBIT = 11          # 원자별, orbital별 값을 출력
LWAVE  = .FALSE.
```

`FM`의 `INCAR`에만 두 줄을 더합니다.

```text
ISPIN  = 2           # up과 dn을 따로 계산
MAGMOM = 2*3.0       # 원자마다 처음에 줄 moment (μB)
```

| 태그 | 설명 |
|---|---|
| `ISPIN` | `1`이면 NM, `2`이면 spin-polarized 계산입니다. 적지 않으면 `1`입니다. |
| `MAGMOM` | 계산을 **시작할 때** 원자에 주는 moment. `POSCAR`의 원자 순서대로 적습니다. `2*3.0`은 `3.0 3.0`과 같습니다. |

`MAGMOM`은 답이 아니라 출발점입니다. 최종 moment는 SCF를 하면서 정해집니다. 보통 예상하는 값보다 조금 크게 줍니다.

## 2. Energy 비교하기

두 계산을 제출하고, 끝나면 모두 수렴했는지 확인합니다.

```bash
grep "EDIFF is reached" */OUTCAR
```

두 폴더에서 마지막 total energy를 하나씩 찾아 아래 표에 적습니다.

```bash
grep "free  energy   TOTEN" NM/OUTCAR | tail -1
grep "free  energy   TOTEN" FM/OUTCAR | tail -1
```

| | Energy (eV/cell) | Energy (eV/atom) | NM과의 차이 (eV/atom) |
|---|---:|---:|---:|
| NM | | | 0 |
| FM | | | |

Energy가 더 낮은 쪽이 안정한 상태입니다. 어느 쪽입니까?

:::{note}
예시 결과는 준비 중입니다.
:::

## 3. Magnetic moment 읽기

### 셀 전체의 moment

`FM` 폴더에서 `OSZICAR`의 마지막 줄을 봅니다. 끝에 있는 `mag=`이 **셀 전체**의 moment입니다.

```bash
tail -1 OSZICAR
```

SCF를 하는 동안 moment가 어떻게 변했는지도 볼 수 있습니다. 마지막 몇 줄에서 값이 거의 변하지 않아야 합니다.

```bash
grep "number of electron" OUTCAR
```

셀에 Fe가 2개 있으므로 **2로 나눈 값**을 실험값인 약 2.2 $\mu_B$/atom과 비교합니다.

### 원자마다의 moment

`LORBIT = 11`을 넣었으므로 `OUTCAR`에 원자별 moment도 나옵니다. 맨 오른쪽 `tot`이 원자 하나의 moment이고, 그 앞은 s, p, d orbital별 값입니다.

```bash
grep -A 7 "magnetization (x)" OUTCAR | tail -8
```

어느 orbital의 moment가 가장 큽니까?

:::{note}
원자별 moment를 모두 더해도 `mag=`과 조금 다릅니다. 원자별 값은 원자 주위에 정해 둔 **공 안의 전자만** 세기 때문입니다. 공 밖의 전자는 빠지고, 공끼리 겹치면 두 번 세기도 합니다. 셀 전체의 moment는 `mag=`을 씁니다.
:::

## 4. 시작값이 중요하다

SCF 계산은 처음에 준 상태에서 출발해 가까운 답을 찾아갑니다. 자성 물질에서는 답이 여러 개일 수 있어 `MAGMOM`에 따라 다른 결과로 갈 수 있습니다.

`FM` 폴더를 복사해 `MAGMOM`만 바꿔 계산해 봅시다. **결과를 먼저 예상해 적은 뒤** 돌려 보세요.

| `MAGMOM` | 예상한 moment ($\mu_B$/cell) | 계산한 moment ($\mu_B$/cell) | Energy (eV/cell) |
|---|---|---|---|
| `2*0.0` | | | |
| `2*1.0` | | | |
| `2*3.0` | | | |
| `2*5.0` | | | |

### 생각해 봅시다

1. `2*0.0`의 energy는 앞에서 계산한 어느 것과 같습니까? `ISPIN = 2`인데 왜 그런 결과가 나왔을까요?
2. 나머지 셋의 결과는 서로 같습니까? 만약 다르다면 어느 것을 믿어야 할까요?
3. 자성이 있는지 모르는 물질을 계산한다면 `MAGMOM`을 어떻게 주겠습니까?

:::{important}
**`ISPIN = 2`를 넣었다고 자성이 저절로 나오는 것은 아닙니다.** 계산이 끝나면 `mag=`을 꼭 확인하세요. 답이 여러 개 나왔다면 energy가 가장 낮은 것이 가장 안정한 상태입니다.
:::

## 다음 단계

[Spin별 DOS](dos.md)에서는 up과 dn의 DOS를 따로 그려, FM에서 무엇이 달라지는지 봅니다. `FM`과 `NM` 폴더를 지우지 말고 남겨 두세요.

## 과제

1. 2번의 표를 채우고, NM과 FM 중 어느 쪽이 원자당 몇 eV 더 안정한지 적으세요.
2. Fe 원자 하나의 magnetic moment를 구해 실험값과 비교하세요. 어느 orbital이 가장 크게 기여합니까?
3. 4번의 표를 채우고, "생각해 봅시다"에 대한 답을 적으세요.
4. `8 8 8`, `12 12 12`, `16 16 16`, `20 20 20`에서 energy와 moment가 어떻게 변하는지 그래프로 그리세요. 어느 쪽이 더 빨리 수렴합니까?
