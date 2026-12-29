# Elastic Constants

**목표**: VASPKIT으로 elastic constant를 계산하고, 결과가 결정의 대칭과 맞는지 확인합니다.

**필요한 것**: VASP, VASPKIT. 자세한 설명은 [VASPKIT tutorial](https://vaspkit.com/tutorials.html#determine-elastic-constants-based-on-energy-strain-method)에 있습니다.

## Elastic constant란

결정을 조금 변형(strain, $\epsilon$)하면 그에 비례하는 stress($\sigma$)가 생깁니다. 그 비례 상수가 elastic constant $C_{ij}$입니다.

$$
\sigma_i = \sum_{j=1}^{6} C_{ij}\, \epsilon_j
$$

여기서는 **energy-strain 방법**을 씁니다. 셀을 여러 방향으로 조금씩 변형해 energy를 계산하면, 변형이 작을 때 energy는 strain의 제곱에 비례합니다.

$$
\Delta E \approx \frac{V_0}{2} \sum_{i,j} C_{ij}\, \epsilon_i \epsilon_j
$$

이 곡선의 휜 정도에서 $C_{ij}$를 얻습니다. [3장 EOS](../week3/eos.md)에서 부피에 따른 energy의 휜 정도로 bulk modulus를 구한 것과 같은 생각입니다.

**대칭이 높을수록 독립적인 $C_{ij}$의 수가 적습니다.** Cubic은 3개($C_{11}, C_{12}, C_{44}$), hexagonal은 5개입니다.

## 1. Relaxation과 SCF

[Relaxation](../week4/relaxation.md)을 `ISIF = 3`으로 충분히 하고, 그 구조로 SCF를 합니다. 작은 energy 차이를 다루므로 `ENCUT`와 k-mesh를 넉넉히 잡습니다.

## 2. 변형한 구조 만들기

`VPKIT.in`을 만듭니다.

```text
1                    ! 1: 변형 구조 만들기, 2: 결과 정리
3D                   ! 2D 또는 3D
7                    ! 변형의 개수
-0.015 -0.010 -0.005 0.000 0.005 0.010 0.015   ! strain 범위
```

VASPKIT `2`(Mechanical Properties) → `201`을 실행하면 변형 방식마다 폴더가 생기고, 그 안에 strain마다 `POSCAR`가 만들어집니다.

## 3. 변형한 구조마다 계산

각 폴더에서 계산합니다. 셀 모양은 정해 준 그대로 두고 **원자 위치만** relax합니다.

```text
IBRION = 2
ISIF   = 2
NSW    = 100
EDIFFG = -0.001
```

## 4. 결과 정리

모든 계산이 끝나면 `VPKIT.in`의 첫 줄을 `2`로 바꾸고 VASPKIT `201`을 다시 실행합니다.

```text
2                    ! 1: 변형 구조 만들기, 2: 결과 정리
3D
7
-0.015 -0.010 -0.005 0.000 0.005 0.010 0.015
```

화면에 $C_{ij}$(GPa)와 bulk modulus, shear modulus 등이 나오고, $C_{ij}$ 행렬은 `ELASTIC_TENSOR`에 저장됩니다.

:::{important}
결과의 bulk modulus를 [3장 EOS](../week3/eos.md)에서 구한 값과 비교해 보세요. 두 방법은 독립적이므로, 값이 크게 다르면 어느 한쪽의 계산 조건을 의심해야 합니다.
:::

### 생각해 봅시다

1. Cubic 결정의 `ELASTIC_TENSOR`에서 0이 아닌 칸은 어디입니까? $C_{11}$과 $C_{22}$는 왜 같을까요?
2. Strain 범위를 ±0.05로 넓히면 결과가 더 정확해질까요?
3. 계산한 $C_{ij}$로 구조가 기계적으로 안정한지 어떻게 판단할 수 있을까요? (Born stability criteria를 찾아보세요.)
