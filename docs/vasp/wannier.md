# Wannier90

**목표**: VASP 결과로 Wannier function을 만들고, Wannier band가 DFT band와 같은지 확인합니다. 예제는 [1장](../week1/inputs.md)의 Si입니다.

**필요한 것**: VASP, [Wannier90](https://wannier.org/), VASPKIT

## Wannier function이란

DFT의 Bloch state는 결정 전체에 퍼져 있습니다. 이것을 적당히 섞으면 각 원자 근처에 모인 함수, 곧 **Wannier function**을 만들 수 있습니다. 몇 개의 orbital로 band를 정확히 다시 그릴 수 있어서, tight-binding 모델을 만들거나 Berry phase, transport 같은 계산의 출발점으로 씁니다.

:::{note}
VASP가 Wannier90과 함께 컴파일되어 있어야 합니다. `LWANNIER90`을 켰는데 `wannier90.*` 파일이 생기지 않으면, 쓰는 VASP가 Wannier90과 함께 컴파일되었는지 선배에게 확인하세요.
:::

## 1. DFT band 먼저 그리기

비교 기준이 되도록 [보통 방법](band.md)으로 Si의 band를 먼저 그립니다.

## 2. VASP 계산 (`LWANNIER90`)

Band 계산에 쓴 SCF 결과(`CHGCAR`)를 새 폴더로 가져와 다시 계산합니다. 이때:

- INCAR에 `LWANNIER90 = .TRUE.`를 넣습니다.
- KPOINTS에는 k-path가 아니라 **보통의 k-mesh**를 씁니다(예: 8×8×8).

계산이 끝나면 `wannier90.win`, `wannier90.amn`, `wannier90.mmn`, `wannier90.eig` 등이 생깁니다. `wannier90.win`이 Wannier90의 입력 파일입니다.

### 생각해 봅시다

1. Wannier90은 왜 k-path가 아니라 k-mesh 위의 wavefunction이 필요할까요?
2. Si 원자 하나의 valence orbital을 sp3로 본다면, 원자 2개인 primitive cell에서 Wannier function은 몇 개가 필요할까요? `wannier90.win`의 `num_wann`과 `projections`를 확인해 보세요.

## 3. `wannier90.win` 고치기

Band를 그리려면 `wannier90.win`에 세 가지를 넣어야 합니다.

1. `bands_plot = true`
2. `begin kpoint_path` ~ `end kpoint_path`: band를 그릴 k-path
3. `mp_grid`: VASP 계산에 쓴 k-mesh와 **같은** 값 (예: `mp_grid = 8 8 8`)

k-path는 VASPKIT `304`로 만든 `KPATH.wannier90`에서 필요한 부분을 복사해 붙이면 됩니다. 원하는 k-path가 따로 있다면 `begin kpoint_path` ~ `end kpoint_path` 사이만 고칩니다.

:::{warning}
`wannier90.win` 안에는 `begin kpoints` ~ `end kpoints` 부분도 있습니다. 이것은 VASP가 계산한 k-mesh 목록이므로, k-path를 바꾸더라도 지우거나 고치지 않습니다.
:::

## 4. Wannier90 실행

```bash
wannier90.x wannier90
```

뒤의 `wannier90`은 입력 파일 이름에서 `.win`을 뺀 것(prefix)입니다. 파일 이름이 `Si.win`이면 `wannier90.x Si`로 실행합니다.

계산이 끝나면 `wannier90_band.dat`와 `wannier90_band.labelinfo.dat`가 생깁니다.

### 자주 나는 오류

| 증상 | 확인할 것 |
|---|---|
| 입력 파일을 찾지 못한다 | 실행할 때 `.win`을 붙이지 않았는지 |
| kpoints가 없다는 오류 | `begin kpoints` ~ `end kpoints`를 지우지 않았는지 |
| `wannier90.chk`가 없다는 오류 | `restart = plot` 줄이 있다면 주석 처리 |
| `mp_grid` 관련 오류 | `mp_grid`를 넣었는지, VASP의 k-mesh와 같은지 |

## 5. 그리기

두 파일의 형식을 먼저 봅니다.

- `wannier90_band.dat`: 1열은 k-path 위의 거리, 2열은 에너지(eV)입니다. Band마다 빈 줄로 나뉩니다.
- `wannier90_band.labelinfo.dat`: high-symmetry point마다 한 줄이며, 1열은 이름, 3열은 k-path 위의 거리입니다.

[2장](../week2/conventional.md)에서 band를 그린 것처럼 gnuplot으로 그립니다. `labelinfo.dat`의 거리로 `set xtics`를 직접 적고, 에너지는 `OUTCAR`의 `E-fermi`를 빼서 Fermi level을 0으로 맞춥니다.

```text
fermi = (E-fermi 값)
plot "wannier90_band.dat" using 1:($2-fermi) with lines notitle
```

### 생각해 봅시다

1. Wannier band와 DFT band를 한 그림에 겹쳐 그려 보세요. 어느 에너지 범위에서 잘 맞고, 어디서 벗어납니까?
2. Si의 conduction band까지 맞추려면 무엇을 바꿔야 할까요? (`dis_win_max`, `dis_froz_max`를 찾아보세요.)
