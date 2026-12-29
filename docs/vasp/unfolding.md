# Band Unfolding

**목표**: Supercell로 계산한 band를 primitive cell의 Brillouin zone에 다시 펼쳐(unfold), primitive cell의 band와 비교합니다.

**필요한 것**: VASP, VASPKIT. 자세한 설명은 [VASPKIT tutorial](https://vaspkit.com/tutorials.html)에 있습니다.

## 왜 unfolding이 필요할까

[2장](../week2/conventional.md)에서 conventional cell로 그린 band는 primitive cell의 band와 달라 보였습니다. 셀이 커지면 Brillouin zone이 작아지고, 바깥의 band가 안으로 접혀 들어오기 때문입니다(band folding).

결함, 불순물, 흡착 원자를 다루려면 supercell을 써야 하므로 band가 복잡하게 접힙니다. **Band unfolding**은 접힌 band를 primitive cell의 Brillouin zone으로 다시 펼쳐, 각 상태가 primitive cell의 band와 얼마나 닮았는지(spectral weight)를 함께 보여 줍니다.

## 1. 순서

Relaxation → SCF → band(NSCF)의 순서는 [보통 band 계산](band.md)과 같습니다. 다른 점은 band 계산의 KPOINTS를 VASPKIT이 만든다는 것입니다.

## 2. `KPATH.in`과 `TRANSMAT.in`

Band 계산 폴더에 두 파일을 준비합니다.

**`KPATH.in`**: **primitive cell** 기준의 k-path입니다. 형식은 band 계산의 line-mode KPOINTS와 같습니다. Primitive cell로 VASPKIT `303`을 실행해 얻은 `KPATH.in`을 쓰면 됩니다.

**`TRANSMAT.in`**: primitive cell에서 supercell을 만들 때 쓴 변환 행렬입니다.

```text
Read transformation matrix from the TRANSMAT.in file if it exists.
   P11  P12  P13
   P21  P22  P23
   P31  P32  P33
```

:::{warning}
VASPKIT과 VESTA는 행렬을 곱하는 방향이 반대입니다. VESTA의 변환 행렬을 그대로 옮기면 틀릴 수 있으니, 전치(transpose)가 필요한지 확인하세요.
:::

### 생각해 봅시다

1. 변환 행렬의 determinant는 무엇을 뜻할까요? 2×2×1 supercell이라면 얼마입니까?
2. Graphene의 √3×√3 supercell을 만드는 변환 행렬은 어떻게 될까요? determinant가 3이 되는지 확인해 보세요.

## 3. KPOINTS 만들기와 계산

VASPKIT `28` → `281`을 실행하면 `KPATH.in`과 `TRANSMAT.in`을 읽어 supercell용 KPOINTS를 만듭니다.

SCF의 `CHGCAR`를 가져오고 INCAR를 다음처럼 둡니다.

```text
ICHARG = 11
LWAVE  = .TRUE.      ! VASPKIT이 WAVECAR를 읽는다
LCHARG = .FALSE.
PREC   = Normal
ISMEAR = 0
SIGMA  = 0.05
```

## 4. 결과 정리와 그리기

계산이 끝나면 VASPKIT `282`를 실행합니다. Unfold된 band가 `EBS.dat`에 저장됩니다. 파일을 열어 보면 열이 세 개 있습니다.

| 열 | 내용 |
|---|---|
| 1 | k-path 위의 거리 |
| 2 | 에너지 (eV) |
| 3 | spectral weight (0~1) |

Weight가 클수록 점을 크게 그리면 됩니다. gnuplot에서는 점의 크기를 열로 정할 수 있습니다.

```text
plot "EBS.dat" using 1:2:($3*2) with points pt 7 ps variable notitle
```

High-symmetry point의 위치는 `KLABELS` 파일에 있습니다.

### 생각해 봅시다

1. 2열의 에너지는 Fermi level 기준일까요? `OUTCAR`의 `E-fermi`와 비교해 확인해 보세요.
2. 결함이 없는 supercell을 unfold하면 primitive cell의 band와 어떻게 비교되어야 할까요? 이것으로 계산이 맞는지 먼저 확인할 수 있습니다.
3. Weight가 작은 점은 어떤 상태일까요?
