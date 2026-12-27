# 입력 파일

**목표**: VASP 계산에 필요한 파일을 이해하고 직접 만듭니다. 먼저 원소가 세 가지인 SrVO3로 만드는 법을 익히고, 마지막에 Week 1 계산에 쓸 Si 파일을 준비합니다.

| 파일 | 담고 있는 것 |
|---|---|
| `POSCAR` | 결정 구조: 셀의 모양과 크기, 원자 위치 |
| `POTCAR` | 각 원소의 pseudopotential |
| `KPOINTS` | Brillouin zone을 나누는 k-point mesh |
| `INCAR` | 계산 방법과 정확도 |
| `vjob` | 서버에 계산을 맡기는 job script |

앞의 네 파일은 VASP가 읽으므로 **이름이 정확히 같아야** 합니다. 한 계산에 쓰는 파일은 모두 한 폴더에 둡니다.

## 1. VESTA로 구조 만들기

구조를 만들려면 세 가지 정보가 필요합니다. 논문이나 [Materials Project](https://next-gen.materialsproject.org/) 같은 데이터베이스에서 찾습니다. SrVO3는 다음과 같습니다.

- **Space group**: Pm-3m (No. 221)
- **Lattice constant**: a = 3.8425 Å (cubic)
- **원자 위치**

| 원자 | Site | x | y | z |
|---|---|---:|---:|---:|
| Sr | 1a | 0 | 0 | 0 |
| V | 1b | 0.5 | 0.5 | 0.5 |
| O | 3c | 0.5 | 0 | 0.5 |

VESTA에서 다음 순서로 입력합니다.

1. **File → New Structure**를 엽니다.
2. **Unit cell** 탭에서 System은 Cubic, Space Group은 221번을 고르고 a에 3.8425를 넣습니다.
3. **Structure parameters** 탭에서 **New**를 누르고 원소와 좌표를 넣습니다. Sr, V, O를 하나씩 추가합니다.
4. **OK**를 누르고 구조를 확인합니다.
5. **File → Export Data**에서 파일 형식을 VASP로 골라 `SrVO3.vasp`로 저장합니다. 좌표 종류를 물으면 fractional coordinates를 고릅니다.

O는 한 자리만 넣었지만 셀 안에는 3개가 생깁니다. VESTA가 space group의 대칭으로 나머지 자리를 채워 주기 때문입니다.

저장한 파일을 계산할 폴더로 옮기고 이름을 `POSCAR`로 바꿉니다.

```bash
cp SrVO3.vasp POSCAR
```

## 2. POSCAR 읽기

```{code-block} text
:linenos:

SrVO3
1.0
  3.8425000000  0.0000000000  0.0000000000
  0.0000000000  3.8425000000  0.0000000000
  0.0000000000  0.0000000000  3.8425000000
Sr V O
1 1 3
Direct
  0.0000000000  0.0000000000  0.0000000000
  0.5000000000  0.5000000000  0.5000000000
  0.5000000000  0.0000000000  0.5000000000
  0.5000000000  0.5000000000  0.0000000000
  0.0000000000  0.5000000000  0.5000000000
```

| 줄 | 뜻 |
|---|---|
| 1 | 설명. 아무 글이나 써도 되지만 줄 자체를 지우면 안 됩니다. |
| 2 | Scaling factor. 아래 lattice vector 전체에 곱해집니다. |
| 3–5 | Lattice vector a, b, c (Å) |
| 6 | 원소 이름 |
| 7 | 각 원소의 원자 수. 6번 줄과 순서가 같습니다. |
| 8 | 좌표의 종류. `Direct`는 lattice vector를 기준으로 한 비율, `Cartesian`은 x, y, z 좌표입니다. |
| 9 이후 | 원자 위치. 6번 줄의 순서대로 Sr 1개, V 1개, O 3개입니다. |

:::{tip}
2번 줄의 숫자만 바꾸면 셀 모양을 그대로 둔 채 부피를 바꿀 수 있습니다. 길이에 곱해지는 값이므로 부피는 **세제곱**으로 변합니다. Week 3에서 사용합니다.
:::

:::{note}
7번 줄 다음에 `Selective dynamics`라는 줄을 넣고 각 좌표 뒤에 `T` 또는 `F`를 세 개씩 붙이면, structure relaxation에서 원자가 움직일 방향을 정할 수 있습니다. 예를 들어 `F F T`는 셋째 lattice vector 방향으로만 움직입니다. 지금은 필요 없습니다.
:::

## 3. POTCAR 만들기

`POTCAR`는 직접 쓰지 않습니다. VASP가 제공하는 원소별 `POTCAR`를 `cat`으로 이어 붙여 만듭니다. 이때 **순서는 `POSCAR` 6번 줄의 원소 순서와 같아야 합니다.**

```bash
PP=/path/to/PBE        # 연구실에서 안내받은 PBE POTCAR 폴더로 바꾸세요

cat $PP/Sr_sv/POTCAR $PP/V/POTCAR $PP/O/POTCAR > POTCAR
```

`cat`은 뒤에 적은 파일들을 차례대로 이어서 출력하고, `>`는 그 결과를 파일로 저장합니다.

같은 원소라도 `V`, `V_pv`, `V_sv`처럼 여러 폴더가 있을 수 있습니다. `_pv`와 `_sv`는 안쪽의 p, s 전자까지 valence로 다룬다는 뜻입니다. Total energy를 서로 비교할 계산에서는 **항상 같은 종류**를 써야 합니다.

만든 뒤에는 순서를 꼭 확인합니다.

```bash
sed -n '6p' POSCAR     # 원소 순서
grep TITEL POTCAR      # 원소마다 한 줄씩, 같은 순서로 나와야 함
```

:::{warning}
순서가 틀려도 VASP가 멈추지 않고 **엉뚱한 물질을 계산**할 수 있습니다. 예를 들어 Sr과 V의 순서가 바뀌면 Sr 자리에 V가 있는 물질을 계산하게 됩니다.
:::

:::{important}
`POTCAR`는 VASP 라이선스가 있는 사람만 쓸 수 있습니다. GitHub나 메신저 등에 올리지 마세요.
:::

## 4. KPOINTS

```{code-block} text
:linenos:

k-mesh
0
Gamma
4 4 4
0 0 0
```

| 줄 | 뜻 |
|---|---|
| 1 | 설명 |
| 2 | `0`이면 아래의 mesh로 k-point를 자동으로 만듭니다. |
| 3 | `Gamma`: $\Gamma$ point를 포함하는 mesh |
| 4 | 각 reciprocal lattice vector 방향을 나누는 수 |
| 5 | Mesh를 옮기는 양. 보통 `0 0 0` |

셀이 길수록 그 방향의 BZ는 짧아지므로 k-point가 적어도 됩니다. 예를 들어 c축이 긴 셀에는 `12 12 3` 같은 mesh를 씁니다. 몇으로 나눠야 충분한지는 [K-point 수렴 테스트](kpoints.md)에서 직접 확인합니다.

## 5. INCAR

처음에는 아래 태그만 알면 됩니다. `#` 뒤의 글은 VASP가 읽지 않습니다.

```text
SYSTEM = Si
GGA    = PE          # PBE functional
ISTART = 0           # 처음부터 계산
ICHARG = 2           # atomic charge density의 합에서 시작
ENCUT  = 500         # plane wave cut-off (eV)
PREC   = Accurate
EDIFF  = 1E-5        # electronic step 수렴 기준 (eV)
ISMEAR = -5          # tetrahedron method
NEDOS  = 2000        # DOS를 나타낼 energy 점의 수
LWAVE  = .FALSE.     # WAVECAR를 저장하지 않음
```

| 태그 | 설명 |
|---|---|
| `GGA` | Exchange-correlation functional. `PE`는 가장 널리 쓰는 PBE입니다. |
| `ISTART` | `0`은 처음부터, `1`은 `WAVECAR`를 읽어 이어서 계산합니다. |
| `ICHARG` | `2`는 원자의 charge density를 더해서 시작하고, `1`은 `CHGCAR`를 읽습니다. `11`은 읽은 charge density를 고정하며 band 계산에 씁니다(Week 2). |
| `ENCUT` | Plane wave의 최대 kinetic energy. 클수록 정확하지만 오래 걸립니다. |
| `EDIFF` | Electronic step 사이의 energy 변화가 이 값보다 작아지면 멈춥니다. |
| `ISMEAR` | 전자가 band를 채우는 방식을 다루는 방법. `-5`는 반도체와 절연체, 그리고 정확한 total energy나 DOS 계산에 씁니다. |
| `NEDOS` | DOS를 나타낼 energy 점의 수. 적지 않으면 301이라 곡선이 거칠게 보입니다. |
| `LWAVE` | `WAVECAR`는 용량이 크므로 필요할 때만 저장합니다. |

`ENCUT`는 생략할 수 있지만 **항상 직접 적으세요**. 생략하면 `POTCAR`에 따라 값이 달라져서 계산끼리 비교하기 어렵습니다. `POTCAR`에 있는 `ENMAX` 중 가장 큰 값보다 크게 정합니다.

```bash
grep ENMAX POTCAR
```

## 6. vjob

계산은 서버에 접속한 자리에서 바로 돌리지 않고, job script를 제출해 계산용 컴퓨터(node)에 맡깁니다. 아래는 Grid Engine(`qsub`)을 쓰는 서버의 예입니다. `mpi`와 `queue_name`은 서버마다 다르므로 **연구실에서 받은 `vjob`을 쓰세요**.

```bash
#!/bin/bash
#$ -N SrVO3            # job 이름: 알아보기 쉽게
#$ -pe mpi 20          # 사용할 core 수
#$ -q queue_name       # queue 이름
#$ -S /bin/bash
#$ -V
#$ -cwd                # 지금 폴더에서 실행

. ~/.bashrc
mpiexec -machinefile $TMPDIR/machines -n $NSLOTS vasp_std
```

`#$`로 시작하는 줄은 주석이 아니라 서버에 전하는 설정입니다. 보통은 **job 이름**과 **core 수**만 바꿉니다.

마지막 줄의 `vasp_std`는 일반 계산용 실행 파일입니다. Spin-orbit coupling(SOC)을 넣을 때는 `vasp_ncl`을 씁니다.

## 7. Week 1에 쓸 Si 파일 준비하기

이제 Si conventional cell(원자 8개)의 입력 파일을 만듭니다. 새 폴더에서 시작하세요.

- **구조**: space group Fd-3m (No. 227), a = 5.43 Å, Si는 (0, 0, 0). VESTA에서 이 좌표를 쓰려면 Setting 1을 고릅니다.
- **`POTCAR`**: 원소가 하나이므로 `cp $PP/Si/POTCAR .`로 복사하면 됩니다.
- **`KPOINTS`, `INCAR`**: 위의 4번과 5번을 그대로 씁니다.
- **`vjob`**: job 이름을 `Si`로 바꿉니다.

직접 만든 뒤 아래 `POSCAR`와 비교해 보세요. 원자의 순서는 달라도 됩니다.

```text
Si
1.0
  5.4300000000  0.0000000000  0.0000000000
  0.0000000000  5.4300000000  0.0000000000
  0.0000000000  0.0000000000  5.4300000000
Si
8
Direct
  0.0000000000  0.0000000000  0.0000000000
  0.0000000000  0.5000000000  0.5000000000
  0.5000000000  0.0000000000  0.5000000000
  0.5000000000  0.5000000000  0.0000000000
  0.2500000000  0.2500000000  0.2500000000
  0.2500000000  0.7500000000  0.7500000000
  0.7500000000  0.2500000000  0.7500000000
  0.7500000000  0.7500000000  0.2500000000
```

### 제출하기 전에 확인할 것

- [ ] `POSCAR`, `POTCAR`, `KPOINTS`, `INCAR`, `vjob`이 한 폴더에 있다.
- [ ] `POSCAR`와 `POTCAR`의 원소 순서가 같다.
- [ ] `POSCAR`의 원자 수가 맞다.
- [ ] `ENCUT`가 가장 큰 `ENMAX`보다 크다.

## 과제

1. SrVO3의 `POSCAR`에서 6번 줄을 `O V Sr`로 바꾸려면 어느 줄을 더 고쳐야 합니까? 그때 `POTCAR`를 만드는 `cat` 명령도 써 보세요.
2. Si `POSCAR`의 2번 줄을 `1.01`로 바꾸면 부피는 몇 % 늘어납니까?
3. Si와 SrVO3의 구조를 VESTA에서 열고 Si–Si, V–O 거리를 재 보세요.
