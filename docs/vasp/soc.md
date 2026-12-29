# Spin-Orbit Coupling (SOC)

**목표**: SOC 계산을 설정하고, SOC와 DFT+U를 함께 쓸 때 수렴하지 않는 문제를 피합니다.

## 1. SOC란

전자의 spin과 궤도 운동은 서로 영향을 줍니다. 이것을 **spin-orbit coupling** (SOC)이라고 합니다. 원자가 무거울수록 커서, 5d나 6p 원소가 있는 물질에서는 band 모양이 크게 달라집니다.

- 겹쳐 있던 band가 갈라지거나(gap이 생김), band의 순서가 뒤바뀝니다(band inversion, 예: Bi₂Te₃).
- 구조나 자성 방향의 안정성이 달라지기도 합니다.

가벼운 원소(대략 3d, 4d까지)만 있는 물질에서는 효과가 작아 보통 넣지 않습니다.

## 2. 태그

```text
LSORBIT       = .TRUE.     # SOC 켜기
LNONCOLLINEAR = .TRUE.     # spin을 3차원 벡터로 다룸 (LSORBIT이 켜지면 자동으로 켜짐)
SAXIS         = 0 0 1      # moment 방향의 기준 축 (기본값)
MAGMOM        = 0 0 5  0 0 -5  0 0 0  0 0 0   # 원자마다 (x, y, z) 세 개씩
```

| 태그 | 설명 |
|---|---|
| `MAGMOM` | SOC 계산에서는 spin이 벡터이므로 **원자마다 숫자 3개**를 적습니다. 위는 MnO(Mn, Mn, O, O)에서 Mn의 moment를 z 방향으로 위, 아래로 준 예입니다. |
| `SAXIS` | `MAGMOM`의 x, y, z를 어느 축 기준으로 볼지 정합니다. 보통 `0 0 1` 그대로 둡니다. |

자성이 없는 물질에 SOC만 넣을 때도 `MAGMOM`을 모두 0으로 적어 줍니다. 원자가 4개이면 `MAGMOM = 12*0`처럼 원자 수의 세 배만큼 적습니다.

:::{important}
SOC 계산은 실행 파일이 다릅니다. `vjob`에서 `vasp_std` 대신 **`vasp_ncl`** 을 씁니다. `vasp_std`로 실행하면 오류가 납니다.
:::

SOC를 켜면 band의 수가 두 배가 되고 계산 시간도 크게 늘어납니다. 먼저 SOC 없이 계산해 구조와 k-mesh를 정한 뒤 SOC를 더합니다.

## 3. SOC + U가 수렴하지 않을 때

SOC와 DFT+U를 한꺼번에 켜면 수렴하지 않거나 아래 같은 오류가 나기 쉽습니다.

```text
Error EDDDAV: Call to ZHEGV failed.
```

**한 번에 하지 말고 단계를 나눕니다.**

1. **SOC만 켜고 SCF**: `ISMEAR = 0`(Gaussian), `SIGMA = 0.05~0.1`. `NBANDS`를 기본값보다 넉넉히 줍니다.
2. **U를 더해 이어서 SCF**: 1단계의 `WAVECAR`, `CHGCAR`를 복사해 와서 읽습니다.

   ```text
   ISTART  = 1          # WAVECAR 읽기
   ICHARG  = 1          # CHGCAR 읽고 계속 고치기
   LMAXMIX = 4
   LDAU    = .TRUE.
   ...
   ```

3. **DOS**: 2단계 결과에서 `ICHARG = 11`, 촘촘한 k-mesh, `ISMEAR = -5`로 계산합니다. **Band**는 k-path이므로 `ISMEAR = 0`을 씁니다([band 페이지](band.md)).

:::{warning}
2단계에서 `ICHARG = 11`을 쓰면 charge density가 고정되어 U가 charge density에 반영되지 않습니다. SCF를 이어 갈 때는 `ICHARG = 1`, 고정된 charge density로 band나 DOS만 구할 때는 `ICHARG = 11`입니다.
:::

`ISMEAR = -5`(tetrahedron)로 SCF나 relaxation을 하면 아래 경고가 나올 수 있습니다. 힘과 stress가 부정확해진다는 뜻이므로, 이때는 `ISMEAR = 0`이나 `1`을 씁니다.

```text
Tetrahedron method does not include variations of the Fermi
occupations, so forces and stress will be inaccurate.
```

### 생각해 봅시다

1. SOC 계산의 `OUTCAR`에서 band의 occupation은 최대 얼마입니까? `ISPIN = 1`일 때와 왜 다를까요?
2. Si와 Pb 중 SOC를 켰을 때 band가 더 많이 달라질 물질은 어느 것일까요?
