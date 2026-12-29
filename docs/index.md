# DFT 튜토리얼

VASP로 DFT 계산을 처음 시작하는 연구실 신입생을 위한 튜토리얼입니다. 한 주제씩 직접 계산하고 결과를 그려 보면서 진행합니다.

## 진행 방법

1. 순서대로 페이지를 읽고 계산을 그대로 따라 합니다.
2. 결과를 표와 그래프로 정리하고, 페이지에 있는 예시와 비교합니다.
3. 페이지 끝의 과제를 풀어 봅니다.

숫자가 예시와 소수점 끝까지 같을 필요는 없습니다. **경향이 같은지**, 다르다면 **왜 다른지**를 설명할 수 있으면 됩니다.

## DFT 튜토리얼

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

## VASP 튜토리얼

DFT 튜토리얼을 마친 뒤, 다른 물질과 다른 계산에 VASP를 쓸 때 찾아보는 페이지입니다. 계산 방법마다 필요한 태그와 순서, 자주 생기는 문제를 정리했습니다.

| 주제 | 내용 |
|---|---|
| [Band structure와 band gap](vasp/band.md) | k-path 만들기, `ICHARG = 11`, `OUTCAR`와 `BAND.dat`에서 gap 읽기 |
| [Spin-polarized 계산](vasp/spin.md) | `ISPIN`, `MAGMOM`으로 FM과 AFM 설정하기 |
| [DFT+U](vasp/dftu.md) | `LDAU` 태그, U의 값 정하기 |
| [Spin-orbit coupling](vasp/soc.md) | `LSORBIT`, `vasp_ncl`, SOC + U가 수렴하지 않을 때 |
| [압력을 주고 relaxation](vasp/pressure.md) | `PSTRESS`의 단위, enthalpy 읽기 |
| [Phonon (Phonopy)](vasp/phonon.md) | Supercell과 변위, `FORCE_SETS`, phonon band와 DOS |
| [Elastic constants](vasp/elastic.md) | VASPKIT의 energy-strain 방법, `ELASTIC_TENSOR` |
| [Ab initio MD](vasp/aimd.md) | `IBRION = 0`, Nosé-Hoover thermostat, 온도와 energy 확인 |
| [NEB](vasp/neb.md) | IS와 FS, image 만들기, CI-NEB, energy barrier |
| [Charge density와 ELF](vasp/charge.md) | `CHGCAR`, partial charge(`LPARD`), `ELFCAR`를 VESTA로 그리기 |
| [RWIGS와 pseudo atom](vasp/rwigs.md) | `RWIGS`와 `LORBIT`, 원자가 없는 곳의 전자 보기 |
| [COHP (LOBSTER)](vasp/cohp.md) | `lobsterin`, `COHPCAR.lobster`로 bonding과 antibonding 보기 |
| [Band unfolding](vasp/unfolding.md) | `KPATH.in`, `TRANSMAT.in`, `EBS.dat`로 supercell band 펼치기 |
| [Wannier90](vasp/wannier.md) | `LWANNIER90`, `wannier90.win` 고치기, Wannier band와 DFT band 비교 |
| [Transport](vasp/transport.md) | 촘촘한 k-mesh, VASPKIT `682`, Seebeck coefficient와 $\sigma/\tau$ |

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

```{toctree}
:hidden:
:caption: VASP Tutorial

Band Structure and Band Gap <vasp/band>
Spin-Polarized Calculation <vasp/spin>
DFT+U <vasp/dftu>
Spin-Orbit Coupling <vasp/soc>
Relaxation under Pressure <vasp/pressure>
Phonon <vasp/phonon>
Elastic Constants <vasp/elastic>
Ab Initio MD <vasp/aimd>
Nudged Elastic Band <vasp/neb>
Charge Density and ELF <vasp/charge>
RWIGS and Pseudo Atom <vasp/rwigs>
COHP (LOBSTER) <vasp/cohp>
Band Unfolding <vasp/unfolding>
Wannier90 <vasp/wannier>
Transport <vasp/transport>
```
