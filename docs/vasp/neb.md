# Nudged Elastic Band (NEB)

**목표**: 원자가 한 자리에서 다른 자리로 옮겨 갈 때 넘어야 하는 energy 장벽(energy barrier)을 NEB로 구합니다.

**필요한 것**: VTST가 함께 컴파일된 VASP, [VTST scripts](https://theory.cm.utexas.edu/vtsttools/)(`nebmake.pl`, `nebef.pl` 등)

## NEB란

산 너머 마을로 가는 가장 쉬운 길은, 산을 넘는 길 중 **가장 낮은 고개**를 지나는 길입니다. 원자가 처음 상태(initial state, IS)에서 나중 상태(final state, FS)로 갈 때도 같습니다. Energy가 가장 낮은 경로(minimum energy path, MEP) 위에서 가장 높은 점이 **transition state** (TS)이고, IS와 TS의 energy 차이가 **energy barrier**입니다.

NEB는 IS와 FS 사이에 중간 구조(**image**)를 여러 개 두고, 이웃한 image끼리 용수철로 이은 다음 전체를 relax합니다.

- 용수철 힘은 **경로를 따라서만** 작용해 image들을 고르게 벌려 놓습니다.
- 실제 힘은 **경로에 수직인 성분만** 써서 image를 MEP로 끌어당깁니다.

이렇게 두 힘을 방향별로 나누는 것이 "nudged"의 뜻입니다.

**Climbing image NEB** (CI-NEB)는 energy가 가장 높은 image 하나가 고개의 꼭대기(saddle point)로 올라가게 합니다. 그래서 TS를 더 정확하게 찾습니다. 보통 CI-NEB를 씁니다.

## 1. IS와 FS 준비

1. 원래 구조를 [relaxation](../week4/relaxation.md)합니다(`ISIF = 3`).
2. 그 셀로 IS와 FS를 만들고, 셀은 고정한 채 원자만 relax합니다(`ISIF = 2`).
3. IS와 FS를 각각 `NSW = 0`으로 SCF 해서 `OUTCAR`를 얻습니다.

:::{important}
IS, FS, NEB 계산은 모두 **같은 조건**(`ENCUT`, `KPOINTS`, `POTCAR`, `ISYM`)으로 해야 합니다. 대칭 때문에 원자가 제대로 움직이지 못할 수 있으므로 처음부터 `ISYM = 0`을 권합니다. 가능하면 같은 서버에서 모두 계산합니다.
:::

## 2. Image 만들기

```bash
./dist.pl IS/CONTCAR FS/CONTCAR           # 두 구조 사이의 거리 (Å)
./nebmake.pl IS/CONTCAR FS/CONTCAR 5      # 중간 image 5개
```

`nebmake.pl`은 같은 폴더에 `Vasp.pm`이 있어야 실행됩니다. `00`부터 `06`까지 폴더가 생기고, `00`에는 IS, `06`에는 FS, 그 사이에 image의 `POSCAR`가 들어갑니다. 원자 좌표를 IS와 FS 사이에서 고르게 나눈(linear interpolation) 구조입니다.

IS와 FS의 `OUTCAR`를 각각 `00`과 `06`에 복사합니다.

```bash
cp IS/OUTCAR 00/
cp FS/OUTCAR 06/
```

**Image의 수**는 너무 적으면 경로를 놓치고, 너무 많으면 계산이 그만큼 늘고 수렴도 어려워집니다. 처음에는 4~7개로 시작합니다.

## 3. INCAR

`00` 등 image 폴더가 있는 곳에 `INCAR`, `KPOINTS`, `POTCAR`, `vjob`을 두고 그 폴더에서 제출합니다.

```text
IMAGES = 5           # 중간 image 수 (nebmake.pl에 준 수와 같아야 함)
SPRING = -5          # 용수철 상수 (eV/Å²), 보통 그대로
ICHAIN = 0           # NEB (VTST)
LCLIMB = .TRUE.      # CI-NEB (VTST)

IBRION = 3           # VTST optimizer를 쓰기 위한 설정
POTIM  = 0
IOPT   = 3           # VTST optimizer (아래)
NSW    = 200
EDIFFG = -0.05       # 모든 image의 힘이 0.05 eV/Å 아래로
ISIF   = 2           # 셀 고정
ISYM   = 0
```

| 태그 | 설명 |
|---|---|
| `IMAGES` | 중간 image의 수. 계산에 쓰는 CPU 수는 이 수로 나누어떨어져야 합니다. |
| `ICHAIN`, `LCLIMB`, `IOPT` | VTST가 컴파일된 VASP에서만 쓸 수 있습니다. |
| `IOPT` | VTST의 optimizer. 처음에는 안정적인 `3`(Quick-Min)이나 `7`(FIRE)로 힘을 어느 정도 줄인 뒤, `1`(LBFGS)로 바꿔 마무리하면 효율적입니다. |
| `EDIFFG` | **음수**로 둡니다. 모든 image의 힘이 이 크기 아래가 되어야 수렴입니다. |

## 4. 결과 확인

```bash
./nebef.pl
```

Image마다 남은 힘, energy, 첫 image 기준의 energy가 나옵니다. **모든 image의 힘이 `EDIFFG`보다 작아야** 수렴한 것입니다. 수렴하지 않았다면 각 image 폴더의 `CONTCAR`를 `POSCAR`로 복사하고 다시 제출합니다.

매끄러운 energy 곡선은 `nebbarrier.pl`로 `neb.dat`를, `nebspline.pl`로 `spline.dat`를 만들어 그립니다. 이때 `00`과 마지막 폴더에는 `POSCAR`와 `OUTCAR`가, 나머지 폴더에는 `POSCAR`와 `CONTCAR`가 있어야 합니다.

### 생각해 봅시다

1. IS와 FS가 대칭으로 같은 구조라면, energy 곡선은 어떤 모양일까요? TS는 몇 번째 image에 있을까요?
2. Image를 짝수 개 두면 CI-NEB에서 어떤 점이 불리할까요?
3. Energy barrier가 0.1 eV 높아지면, 같은 온도에서 원자가 이 장벽을 넘는 빈도는 대략 몇 배 달라질까요? (Arrhenius 식 $\exp(-E_a/k_BT)$, 상온 $k_BT \approx 0.026$ eV)
