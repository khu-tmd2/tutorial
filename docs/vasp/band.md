# Band Structure와 Band Gap

**목표**: 어떤 물질이든 band structure를 계산하고, band gap을 숫자로 읽어 냅니다.

**먼저 볼 것**: [2장 conventional cell의 band](../week2/conventional.md)에서 Si로 한 번 해 본 순서를 일반적인 경우로 정리한 페이지입니다.

## 1. 순서

Band 계산은 **SCF → band(NSCF)** 두 단계입니다.

1. **SCF**: 촘촘한 k-mesh로 계산해 수렴한 `CHGCAR`를 얻습니다.
2. **Band**: 새 폴더에 SCF의 결과를 모두 복사하고, `KPOINTS`를 k-path로 바꿔 계산합니다. Charge density는 SCF의 것을 읽어서 바꾸지 않습니다.

```bash
mkdir band
cp INCAR POSCAR POTCAR CHGCAR vjob band/
cd band
```

## 2. KPOINTS: k-path

VASPKIT에서 `3`(K-Path for Band-Structure) → `303`을 고르면 `KPATH.in`이 생깁니다. 이것을 `KPOINTS`로 복사합니다.

```bash
cp KPATH.in KPOINTS
```

:::{warning}
`303`은 `PRIMCELL.vasp`도 함께 만듭니다. `KPATH.in`은 **`PRIMCELL.vasp`의 셀에 맞는 경로**입니다. 내 `POSCAR`가 primitive cell이 아니라면 경로의 이름이 실제와 다를 수 있습니다. [2장](../week2/primitive.md)에서 겪어 본 일입니다.
:::

## 3. INCAR

SCF의 `INCAR`에서 아래를 바꿉니다.

```text
ICHARG = 11          # CHGCAR를 읽고 바꾸지 않음
ISMEAR = 0           # Gaussian smearing
SIGMA  = 0.05
LORBIT = 11          # band마다 원자, orbital 비율을 남김 (fat band를 그릴 때)
```

| 태그 | 설명 |
|---|---|
| `ICHARG = 11` | Charge density를 고정한 채 k-path의 점에서만 band를 구합니다. SCF의 `CHGCAR`가 꼭 있어야 합니다. |
| `ISMEAR = 0` | k-path는 BZ를 고르게 채우지 않으므로 tetrahedron method(`-5`)를 쓸 수 없습니다. 쓰면 `The linear tetrahedron method can not be used with the KPOINTS file` 오류가 납니다. |
| `LMAXMIX` | DFT+U처럼 d나 f 전자를 다루는 계산이면 SCF와 band에 모두 `4`(d) 또는 `6`(f)을 넣습니다. 빠지면 U가 band에 제대로 반영되지 않습니다. |

Spin 계산(`ISPIN = 2`)이었다면 `ISPIN`과 `MAGMOM`도 SCF와 똑같이 둡니다.

## 4. BAND.dat와 그리기

계산이 끝나면 [Fermi energy를 SCF 값으로 고친 뒤](../week2/conventional.md) VASPKIT `21` → `211`로 `BAND.dat`와 `KLABELS`를 만듭니다. 그리는 방법은 [2장](../week2/conventional.md)과 같습니다.

## 5. Band gap 읽기

VASPKIT의 `91`(Semiconductor Kit) → `911`이 band gap을 알려 주지만, 그래프와 맞지 않는 경우가 있습니다. **숫자는 항상 직접 확인합니다.** 필요한 것은 두 가지입니다.

- 가장 높은 **채워진** band(VBM)와 가장 낮은 **빈** band(CBM)의 번호
- 각 band가 가장 높거나 낮아지는 k-point

### Band 번호 찾기

`OUTCAR`에는 k-point마다 band의 energy와 occupation이 적혀 있습니다.

```text
 k-point     1 :       0.5000    0.0000    0.0000
  band No.  band energies     occupation
      ...
     37       2.4646      1.00000
     38       2.4646      1.00000
     39       3.2002      0.00000
     40       3.2002      0.00000
```

Occupation이 채워진 마지막 band(위에서는 38)가 valence band의 꼭대기, 비어 있는 첫 band(39)가 conduction band의 바닥입니다.

### BAND.dat에서 찾기

`BAND.dat`는 band마다 `# Band-Index:` 줄로 나뉩니다. Spin 계산이면 열이 하나 더 있습니다.

```text
#K-Path(1/A)   Spin-Up(eV)   Spin-down(eV)
# NKPTS & NBANDS:  40  60
...
# Band-Index:   38
   1.55655     -0.454383     -0.454383
   ...
```

Band gap은 **38번 band의 가장 큰 값**과 **39번 band의 가장 작은 값**의 차이입니다. [5장](../week5/distance.md)에서 해 본 방법과 같습니다.

### 생각해 봅시다

1. VBM과 CBM이 다른 k-point에 있으면 어떤 gap입니까?
2. 위의 `OUTCAR`에서는 같은 energy의 band가 두 개씩 나옵니다. 어떤 경우에 이렇게 될까요? ([SOC](soc.md) 페이지를 보세요.)
3. 금속이면 occupation이 어떻게 보일까요?
