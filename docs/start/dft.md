# DFT 한눈에 보기

**목표**: DFT로 무엇을 구하는지, 앞으로 자주 나올 말들이 어디에 쓰이는지 큰 그림을 잡습니다.

지금 다 이해하지 못해도 괜찮습니다. 가볍게 읽고 넘어간 뒤, 계산을 해 보면서 다시 돌아와 읽어 보세요.

## DFT로 무엇을 하나

DFT(density functional theory)는 **원자의 종류와 위치**를 넣으면 전자의 상태를 계산해 물질의 성질을 알려 주는 방법입니다. 실험값에 맞춘 식을 쓰지 않고 양자역학에서 출발하므로 first-principles(제일원리) 계산이라고 부릅니다.

| 구하는 것 | 알 수 있는 것 | 배우는 곳 |
|---|---|---|
| Total energy | 어떤 구조가 더 안정한가 | Week 1, 3 |
| DOS, band structure | 금속인가 반도체인가 | Week 1, 2 |
| 원자에 걸리는 힘과 압력 | 안정한 원자 위치와 셀 모양 | Week 4, 5 |
| Magnetic moment | 자성이 있는가 | Week 6–8 |

## 왜 전자의 밀도인가

서로 상호작용하는 물체가 3개 이상이면 그 움직임을 나타내는 식을 일반적으로 정확히 풀 수 없습니다. 이것을 **many-body 문제**라고 합니다. 물질 안에는 수많은 원자핵과 전자가 있으므로 바로 이 문제에 부딪힙니다.

먼저 문제를 조금 줄일 수 있습니다. 원자핵은 전자보다 훨씬 무거워서 아주 느리게 움직이므로, **원자핵은 고정되어 있다고 보고 전자만** 풉니다. 이것이 **Born-Oppenheimer approximation**입니다.

그래도 문제는 남습니다. 전자들이 서로 **Coulomb 상호작용**으로 연결되어 있어서, 전자 하나의 상태가 다른 모든 전자의 영향을 받습니다. 그래서 전자를 하나씩 떼어 풀 수 없고, 모든 전자를 한꺼번에 나타내는 wavefunction이 필요합니다. 이 wavefunction은 전자 $N$개의 위치, 곧 $3N$개의 변수를 가집니다. 예를 들어 Si의 conventional unit cell만 해도 원자가 8개 들어 있고, 원자마다 valence 전자가 4개씩 있어 전자는 모두 32개, 변수는 96개입니다. 이것을 그대로 푸는 것은 사실상 불가능합니다.

Hohenberg와 Kohn은 바닥상태의 energy가 **전자 밀도 $n(\mathbf{r})$** 만으로 정해진다는 것을 증명했습니다. 전자가 아무리 많아도 밀도의 변수는 위치 $x, y, z$ 세 개뿐이므로, 복잡한 wavefunction 대신 밀도를 다루면 문제가 훨씬 간단해집니다.

이렇게 energy를 밀도(density)의 범함수(functional)로 나타내는 이론이 **Density Functional Theory(DFT, 밀도범함수이론)** 입니다. 범함수는 숫자가 아니라 **함수를 넣으면 숫자가 나오는 것**을 말합니다. 여기서는 함수 $n(\mathbf{r})$을 넣으면 energy가 나옵니다.

## Kohn-Sham 방정식

실제 계산에서는 서로 밀어내는 전자들을, **같은 밀도를 가지면서 서로 독립적인 전자들**로 바꿔서 풉니다. 이것이 Kohn-Sham 방정식입니다.

$$
\left[ -\frac{\hbar^2}{2m}\nabla^2 + V_{\mathrm{ion}}(\mathbf{r}) + V_{\mathrm{H}}(\mathbf{r}) + V_{\mathrm{xc}}(\mathbf{r}) \right] \psi_i(\mathbf{r}) = \varepsilon_i\, \psi_i(\mathbf{r})
$$

| 항 | 뜻 |
|---|---|
| $-\frac{\hbar^2}{2m}\nabla^2$ | 전자의 kinetic energy |
| $V_{\mathrm{ion}}$ | 원자핵(과 안쪽 전자)이 끌어당기는 potential |
| $V_{\mathrm{H}}$ | 전자들의 밀도가 만드는 평균적인 반발(Hartree) |
| $V_{\mathrm{xc}}$ | 나머지 양자역학적 효과를 모두 모은 exchange-correlation |

밀도는 채워진 상태들을 더해서 얻습니다.

$$
n(\mathbf{r}) = \sum_{i}^{\mathrm{occ}} |\psi_i(\mathbf{r})|^2
$$

그런데 $V_{\mathrm{H}}$와 $V_{\mathrm{xc}}$를 알려면 밀도가 필요하고, 밀도를 구하려면 방정식을 먼저 풀어야 합니다. 그래서 밀도를 짐작해 풀고, 새로 얻은 밀도로 다시 푸는 일을 반복합니다. 이것이 Week 1에서 돌려 볼 [SCF 계산](../week1/scf.md)입니다.

## Exchange-correlation functional

$V_{\mathrm{xc}}$의 정확한 모양은 아무도 모르므로 근사를 씁니다. 이 근사를 functional이라고 부르며, **DFT 결과의 정확도는 주로 여기서 정해집니다**.

- **LDA**: 각 위치의 밀도만 봅니다.
- **GGA**: 밀도와 그 기울기를 함께 봅니다. 이 튜토리얼에서 쓰는 **PBE**가 여기에 속합니다.

PBE는 널리 쓰이지만 잘 맞지 않는 경우도 있습니다.

| 약한 부분 | 이 튜토리얼에서 |
|---|---|
| Band gap을 실제보다 작게 계산함 | Week 1의 [DOS](../week1/dos.md) |
| 층과 층 사이의 약한 vdW 힘을 잘 나타내지 못함 | Week 5의 vdW correction |
| 전자가 원자에 강하게 묶인 물질(예: MnO)에서 잘 맞지 않음 | Week 8의 DFT+U |

## 컴퓨터로 풀기 위한 약속

방정식을 컴퓨터로 풀려면 몇 가지를 더 정해야 합니다. 이것이 우리가 배우게 될 VASP [입력 파일](../week1/inputs.md)에 적는 내용입니다.

| 이름 | 하는 일 | 파일 |
|---|---|---|
| [Pseudopotential](https://en.wikipedia.org/wiki/Pseudopotential) | 결합에 거의 참여하지 않는 안쪽 전자를 간단하게 다룹니다. | `POTCAR` |
| Plane wave와 `ENCUT` | Wavefunction을 plane wave의 합으로 나타냅니다. `ENCUT`가 클수록 plane wave를 더 많이 씁니다. | `INCAR` |
| K-point | 결정은 같은 셀이 끝없이 반복됩니다. 이때 필요한 Brillouin zone의 적분을 몇 개의 점으로 대신합니다. | `KPOINTS` |

:::{note}
모든 전자를 그대로 다루는 **full potential** 방법으로 풀 수도 있습니다(예: WIEN2k). 하지만 안쪽 전자는 결합에 거의 참여하지 않으므로, 원자핵과 묶어서 간단하게 다루는 **pseudopotential** 방법도 있습니다. 계산할 전자가 줄어들어 훨씬 빠릅니다. VASP는 이렇게 안쪽 전자를 간단하게 다루는 쪽을 택하며, 그중 PAW(projector augmented wave)라는 방법을 씁니다.
:::

`ENCUT`와 k-point는 늘릴수록 정확해지지만 오래 걸립니다. 그래서 결과가 더 변하지 않는 값을 찾는 [수렴 테스트](../week1/kpoints.md)를 합니다.

:::{important}
오차에는 두 가지가 있습니다.

- **수렴 오차**: `ENCUT`나 k-point가 부족해서 생깁니다. 늘리면 줄어듭니다.
- **Functional의 오차**: PBE 같은 근사 때문에 생깁니다. `ENCUT`나 k-point를 늘려도 **줄어들지 않습니다**.

실험과 다른 결과가 나오면 먼저 수렴 오차인지 확인하고, 그다음 functional의 한계를 생각합니다.
:::

## 다음 단계

[WSL을 설치](wsl.md)하고 Linux 터미널을 준비합니다.

## 과제

1. DFT가 wavefunction 대신 전자의 밀도를 쓰면 무엇이 좋은지 한두 문장으로 설명해 보세요.
2. K-point를 충분히 늘렸는데도 Si의 band gap이 실험값보다 작게 나왔습니다. 수렴 오차와 functional의 오차 중 어느 쪽일까요?
