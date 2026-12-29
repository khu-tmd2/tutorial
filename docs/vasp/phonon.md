# Phonon (Phonopy)

**목표**: Phonopy와 VASP로 phonon band와 phonon DOS를 계산하고, 구조가 동역학적으로 안정한지 판단합니다.

**필요한 것**: VASP, [Phonopy](https://phonopy.github.io/phonopy/vasp.html), VASPKIT

## Phonon이란

원자들은 평형 위치 근처에서 진동합니다. 결정 전체가 함께 진동하는 방식(mode)을 **phonon**이라고 합니다. Phonopy는 원자를 조금씩 움직인 supercell에서 VASP로 힘을 구하고, 이 힘으로 진동수를 계산합니다(finite displacement method).

Phonon band에 **진동수가 음수(허수)인 mode**가 있으면, 그 방향으로 원자가 움직일 때 energy가 내려간다는 뜻입니다. 즉 지금 구조가 동역학적으로 불안정합니다.

## 1. Relaxation을 아주 엄격하게

힘이 남아 있는 구조에서 시작하면 가짜 음수 진동수가 나옵니다. [Relaxation](../week4/relaxation.md)을 평소보다 엄격하게 합니다.

```text
EDIFF  = 1E-8
EDIFFG = -0.001      # 남은 힘이 0.001 eV/Å 아래가 될 때까지
ISIF   = 3
```

`ISMEAR`는 물질에 맞게 고릅니다. 금속은 `1`(`SIGMA = 0.2`), 절연체는 `0`(`SIGMA = 0.05`)이 무난합니다.

끝나면 `CONTCAR`를 새 폴더의 `POSCAR`로 복사합니다.

## 2. Supercell 만들기

```bash
phonopy -d --dim="2 2 2"
```

| 생기는 파일 | 뜻 |
|---|---|
| `SPOSCAR` | 원자를 움직이지 않은 supercell |
| `POSCAR-001`, `POSCAR-002`, … | 원자 하나를 조금 움직인 supercell. 대칭이 낮을수록 개수가 많습니다. |
| `phonopy_disp.yaml` | 어떤 원자를 얼마나 움직였는지 |

Supercell이 클수록 정확하지만 계산이 무거워집니다. 보통 각 방향으로 10 Å 이상이 되도록 `--dim`을 정합니다.

## 3. 각 supercell의 힘 계산

`POSCAR-001`마다 폴더를 만들어 `POSCAR`로 복사하고 SCF를 합니다. 1장처럼 하나씩 만듭니다.

```bash
mkdir disp-001
cp POSCAR-001 disp-001/POSCAR
cp INCAR KPOINTS POTCAR vjob disp-001/
```

`INCAR`는 구조를 움직이지 않는 SCF입니다.

```text
IBRION  = -1         # 원자를 움직이지 않음
NSW     = 0
EDIFF   = 1E-8
PREC    = Accurate
ADDGRID = .TRUE.     # 힘을 더 정확하게
LWAVE   = .FALSE.
LCHARG  = .FALSE.
```

Supercell은 셀이 n배 커졌으므로 `KPOINTS`의 숫자는 n분의 1로 줄여도 됩니다. 2×2×2라면 `12 12 12` → `6 6 6`입니다.

:::{tip}
`POSCAR-` 파일이 아주 많으면, `SPOSCAR`로 먼저 SCF를 해서 `CHGCAR`, `WAVECAR`를 만든 뒤 각 폴더에 복사하고 `ISTART = 1`, `ICHARG = 1`로 시작하면 수렴이 빨라집니다.
:::

## 4. 힘 모으기

모든 계산이 끝나면 `vasprun.xml`에서 힘을 모아 `FORCE_SETS`를 만듭니다. 폴더가 3개라면 다음과 같습니다.

```bash
phonopy -f disp-001/vasprun.xml disp-002/vasprun.xml disp-003/vasprun.xml
```

## 5. Phonon DOS

`mesh.conf`를 만듭니다. Si의 예입니다.

```text
ATOM_NAME = Si
DIM = 2 2 2
MP = 20 20 20
```

```bash
phonopy -p mesh.conf
```

## 6. Phonon band

k-path는 VASPKIT `3` → `305`(K-Path for Phonopy)로 만든 `KPATH.phonopy`를 참고합니다. `band.conf`의 예입니다.

```text
ATOM_NAME = Si
DIM = 2 2 2
PRIMITIVE_AXES = AUTO
BAND = (KPATH.phonopy에 나온 경로)
BAND_POINTS = 51
```

```bash
phonopy -p band.conf
```

| 태그 | 설명 |
|---|---|
| `PRIMITIVE_AXES = AUTO` | 계산한 셀이 conventional cell이어도 primitive cell 기준으로 band를 그립니다. [2장의 band folding](../week2/primitive.md)을 떠올려 보세요. |
| `BAND_POINTS` | 두 점 사이에 몇 개의 점을 찍을지 |

### 생각해 봅시다

1. Γ 근처에서 진동수가 0으로 가는 branch는 몇 개입니까? 왜 그 개수일까요?
2. Relaxation을 덜 하고(`EDIFFG = -0.05`) 같은 계산을 하면 Γ 근처가 어떻게 달라질까요?
3. Si conventional cell(원자 8개)의 phonon branch는 모두 몇 개입니까? `PRIMITIVE_AXES = AUTO`를 쓰면 몇 개로 줄어듭니까?
