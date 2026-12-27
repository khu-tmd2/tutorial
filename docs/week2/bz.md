# Brillouin Zone과 k-path

**목표**: Brillouin zone(BZ)이 무엇인지 이해하고, band structure의 가로축에 나오는 Γ, X, L 같은 글자의 뜻을 익힙니다.

**준비물**: [Week 1](../week1/inputs.md)에서 쓴 Si

## 1. Band structure는 무엇을 그린 것인가

결정 안의 전자는 위치 대신 **k(wave vector)** 로 구분합니다. k마다 전자가 가질 수 있는 energy가 여러 개 있고, k를 조금씩 바꾸면 이 energy들이 이어져 선이 됩니다. 이 선을 **band**라고 합니다.

- **가로축**: k
- **세로축**: energy

그러면 k를 어디에서 어디까지 바꿔야 할까요? 그 범위가 Brillouin zone입니다.

## 2. Reciprocal lattice

k가 있는 공간을 reciprocal space라고 합니다. 셀의 lattice vector $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$에서 reciprocal lattice vector $\mathbf{b}_1, \mathbf{b}_2, \mathbf{b}_3$를 만듭니다.

$$
\mathbf{b}_1 = 2\pi\, \frac{\mathbf{a}_2 \times \mathbf{a}_3}{\mathbf{a}_1 \cdot (\mathbf{a}_2 \times \mathbf{a}_3)}
$$

$\mathbf{b}_2$와 $\mathbf{b}_3$도 순서를 바꿔 같은 방법으로 구합니다. 한 변이 $a$인 cubic cell이면 간단히 $b = 2\pi/a$입니다.

:::{important}
**셀이 커지면 reciprocal space에서는 작아집니다.** 길이가 $a$의 역수($1/a$)에 비례하기 때문입니다. 그래서 이름도 "역수의"라는 뜻인 reciprocal을 써서 **reciprocal space(역격자 공간)** 라고 합니다.

긴 방향의 k-point를 적게 써도 되는 이유도 이것입니다.
:::

## 3. Brillouin zone

k를 reciprocal lattice vector만큼 옮기면 같은 상태가 됩니다. 결정이 unit cell의 반복인 것처럼 reciprocal space도 같은 모양이 반복되므로, 모든 k를 볼 필요 없이 **반복되는 최소 단위**만 보면 됩니다. 그중 다른 격자점보다 원점(Γ)에 더 가까운 영역을 (first) [Brillouin zone](https://en.wikipedia.org/wiki/Brillouin_zone)이라고 합니다. 쉽게 말해 **역격자 공간의 unit cell**입니다.

아래는 Si의 두 가지 셀로 그린 BZ입니다. 두 그림의 크기 기준은 같습니다.

```{figure} ../_static/bz_si.png
:alt: 왼쪽은 conventional cell의 정육면체 BZ와 Γ, X, M, R. 오른쪽은 primitive cell의 깎인 팔면체 BZ와 Γ, X, W, K, L이고, 안에 왼쪽의 정육면체가 점선으로 들어 있다.
:width: 100%

Si의 conventional cell과 primitive cell의 BZ. 오른쪽의 점선은 왼쪽의 정육면체입니다.
```

같은 Si인데도 **어떤 셀을 쓰느냐에 따라 BZ가 달라집니다**.

| | Conventional cell | Primitive cell |
|---|---|---|
| 원자 수 | 8개 | 2개 |
| 셀의 부피 | $a^3$ | $a^3/4$ |
| BZ의 모양 | 정육면체 | 깎인 팔면체 |
| BZ의 부피 | $(2\pi/a)^3$ | $4\,(2\pi/a)^3$ |

셀이 4배 작아지면 BZ는 4배 커집니다. 이 차이가 이번 주의 핵심입니다.

:::{important}
**Band를 그리기 전에 어떤 셀을 쓰고 있는지 항상 먼저 생각하세요.**

자연은 unit cell을 신경 쓰지 않습니다. Unit cell은 사람이 결정을 다루기 쉽게 정한 것입니다. 어떤 셀로 나타내도 Si는 같은 Si이지만, band structure는 그 셀이 만드는 BZ 위에 그리므로 셀을 바꾸면 band의 모양도 달라집니다.

Band의 수도 달라집니다. Unit cell 안에 원자가 많을수록 전자가 많아지고, 그만큼 band도 많아집니다. Si에서 전자가 채워진 band는 primitive cell(원자 2개)이면 4개, conventional cell(원자 8개)이면 16개입니다.

그래서 내 band가 논문과 다르다고 해서 꼭 계산이 틀린 것은 아닙니다. 같은 물질을 다른 셀로 나타낸 것일 수 있습니다.
:::

## 4. High-symmetry point와 k-path

BZ 안의 모든 k를 그림 한 장에 그릴 수는 없습니다. 그래서 대칭이 높은 점들을 정해 그 사이를 잇는 선 위에서만 energy를 그립니다. 이 점을 **high-symmetry point**, 잇는 길을 **k-path**라고 합니다.

점의 좌표는 reciprocal lattice vector를 기준으로 한 비율로 적습니다.

| Conventional cell | 좌표 | Primitive cell | 좌표 |
|---|---|---|---|
| Γ | 0, 0, 0 | Γ | 0, 0, 0 |
| X | 0, 0.5, 0 | X | 0.5, 0, 0.5 |
| M | 0.5, 0.5, 0 | W | 0.5, 0.25, 0.75 |
| R | 0.5, 0.5, 0.5 | K | 0.375, 0.375, 0.75 |
| | | L | 0.5, 0.5, 0.5 |

Γ는 항상 BZ의 중심입니다. 나머지 글자는 BZ의 모양마다 따로 정해져 있습니다.

:::{warning}
**글자가 같아도 같은 점이 아닐 수 있습니다.** 위 그림에서 두 X를 비교해 보세요. Primitive cell의 X는 conventional cell의 X보다 Γ에서 두 배 멀리 있습니다. Band를 비교할 때는 글자뿐 아니라 **어떤 셀로 계산했는지**도 확인해야 합니다.
:::

## 5. K-mesh와 k-path의 차이

둘 다 `KPOINTS`에 적지만 쓰임이 다릅니다.

| | K-mesh | K-path |
|---|---|---|
| k-point의 위치 | BZ 전체에 고르게 | High-symmetry point를 잇는 선 위 |
| 쓰는 곳 | SCF, total energy, DOS | Band structure |
| 배운 곳 | [K-point 수렴 테스트](../week1/kpoints.md) | Week 2 |

K-path는 BZ의 일부만 지나므로 total energy나 charge density를 구하는 데는 쓸 수 없습니다. 그래서 band는 **먼저 k-mesh로 SCF 계산을 하고, 그 charge density를 고정한 채** k-path 위에서 다시 계산합니다.

## 6. SeeK-path로 k-path 찾기

[SeeK-path](https://www.materialscloud.org/work/tools/seekpath)는 구조 파일을 올리면 BZ와 추천 k-path를 보여 주는 웹사이트입니다.

1. **Choose File**에서 Si의 `POSCAR`를 고릅니다.
2. 파일 형식은 **VASP POSCAR**를 고릅니다.
3. **Calculate my structure**를 누릅니다.

BZ 그림, 추천 경로(Suggested path), high-symmetry point의 좌표가 나옵니다.

:::{warning}
SeeK-path는 넣은 구조에서 **primitive cell을 찾아** 그 셀을 기준으로 경로와 좌표를 알려 줍니다. Si의 conventional cell을 넣어도 primitive cell의 결과가 나옵니다. 이 좌표를 conventional cell의 계산에 그대로 쓰면 엉뚱한 k를 계산하게 됩니다.
:::

## 과제

1. a = 5.43 Å인 Si conventional cell의 reciprocal lattice vector 길이 $2\pi/a$를 Å⁻¹ 단위로 구하세요.
2. Si의 conventional cell을 각 방향으로 두 배 늘린 2×2×2 supercell을 만들면 BZ의 부피는 어떻게 됩니까?
3. SeeK-path에 Si의 `POSCAR`를 넣고 BZ의 모양이 위 그림의 어느 쪽과 같은지 확인하세요.
