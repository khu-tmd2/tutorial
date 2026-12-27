# DFT 튜토리얼

VASP로 DFT 계산을 처음 시작하는 연구실 신입생을 위한 튜토리얼입니다. 한 주제씩 직접 계산하고 결과를 그려 보면서 진행합니다.

## 진행 방법

1. 순서대로 페이지를 읽고 계산을 그대로 따라 합니다.
2. 결과를 표와 그래프로 정리하고, 페이지에 있는 예시와 비교합니다.
3. 페이지 끝의 과제를 풀어 봅니다.

숫자가 예시와 소수점 끝까지 같을 필요는 없습니다. **경향이 같은지**, 다르다면 **왜 다른지**를 설명할 수 있으면 됩니다.

## 순서

| 장 | 주제 | 배우는 것 |
|---|---|---|
| 시작하기 | 준비 | [DFT 한눈에 보기](start/dft.md), [WSL 설치](start/wsl.md), [Linux 기초](start/linux.md), [도구 준비](start/tools.md), job 제출 |
| 1 | VASP 기본 (Si) | [입력 파일](week1/inputs.md), [SCF 계산과 결과 확인](week1/scf.md), [DOS 확인하기](week1/dos.md), [k-point 수렴 테스트](week1/kpoints.md) |
| 2 | Si band structure | [Brillouin zone과 k-path](week2/bz.md), [conventional cell의 band](week2/conventional.md), [primitive cell과 band folding](week2/primitive.md) |
| 3 | 부피에 따른 energy | [EOS fitting](week3/eos.md), [Si I/II/VII의 transition pressure](week3/transition.md) |
| 4 | Structure relaxation | [Relaxation 하는 법](week4/relaxation.md), [셀 모양까지 relax한 EOS](week4/eos.md) |
| 5 | Structure relaxation 2 (MoS2) | [vdW correction과 relaxation](week5/vdw.md), [층간 거리에 따른 band](week5/distance.md) |
| 6 | Spin polarized 계산 (FM) | [NM과 FM의 energy와 magnetic moment](week6/spin.md), [spin별 DOS](week6/dos.md) |
| 7 | Fe EOS | [자성과 구조에 따른 EOS](week7/eos.md), [transition pressure와 DFT의 한계](week7/transition.md) |
| 8 | AFM과 DFT+U | [MnO의 AFM과 PDOS](week8/afm.md), [DFT+U와 band gap](week8/dftu.md) |

구조 만들기 연습은 정해진 순서 없이 중간중간 해 봅니다.

:::{note}
지금은 링크가 있는 페이지만 볼 수 있습니다. 나머지는 준비 중입니다.
:::

```{toctree}
:hidden:
:caption: Getting Started

DFT at a Glance <start/dft>
Installing WSL <start/wsl>
Linux Basics <start/linux>
Tools <start/tools>
```

```{toctree}
:hidden:
:caption: 1. VASP Basics

Input Files <week1/inputs>
SCF Calculation <week1/scf>
Density of States <week1/dos>
K-point Convergence Test <week1/kpoints>
```

```{toctree}
:hidden:
:caption: 2. Band Structure

Brillouin Zone <week2/bz>
Band of the Conventional Cell <week2/conventional>
Primitive Cell and Band Folding <week2/primitive>
```

```{toctree}
:hidden:
:caption: 3. Equation of State

Energy vs. Volume <week3/eos>
Transition Pressure <week3/transition>
```

```{toctree}
:hidden:
:caption: 4. Structure Relaxation

Structure Relaxation <week4/relaxation>
EOS with Relaxation <week4/eos>
```

```{toctree}
:hidden:
:caption: 5. MoS2

vdW Correction <week5/vdw>
Band vs. Layer Distance <week5/distance>
```

```{toctree}
:hidden:
:caption: 6. Spin-Polarized Calculation

Nonmagnetic vs. Ferromagnetic <week6/spin>
Spin-Resolved DOS <week6/dos>
```

```{toctree}
:hidden:
:caption: 7. Fe under Pressure

EOS of Fe <week7/eos>
Limits of DFT <week7/transition>
```

```{toctree}
:hidden:
:caption: 8. AFM and DFT+U

Antiferromagnetic MnO <week8/afm>
DFT+U <week8/dftu>
```
