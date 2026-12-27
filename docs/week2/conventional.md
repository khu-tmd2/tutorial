# Conventional Cell의 Band

**목표**: Week 1에서 계산한 Si conventional cell(원자 8개)로 band structure를 그리고, reference와 비교합니다.

**준비물**: k-point가 충분히 수렴한 Si의 SCF 계산 폴더([K-point 수렴 테스트](../week1/kpoints.md)에서 고른 mesh), VASPKIT, gnuplot

Band 계산은 두 단계로 합니다.

1. **SCF 계산**: k-mesh로 charge density를 구합니다. Week 1에서 이미 했습니다.
2. **Band 계산**: 그 charge density를 고정하고, k-path 위에서 energy만 구합니다.

## 1. band 폴더 만들기

SCF 계산 폴더 안에 `band` 폴더를 만들고 필요한 파일을 복사합니다.

```bash
mkdir band
cp POSCAR POTCAR INCAR vjob CHGCAR band/
cd band
ls -lh
```

`CHGCAR`가 SCF에서 얻은 charge density입니다. `ls -lh`로 크기가 0이 아닌지 확인하세요.

## 2. KPOINTS: k-path 넣기

VASPKIT이 구조에 맞는 k-path를 만들어 줍니다.

```bash
vaspkit
```

1. `3`: K-Path for Band-Structure
2. `303`: Bulk Structure

`KPATH.in`이 생기면 `KPOINTS`로 복사합니다.

```bash
cp KPATH.in KPOINTS
```

경로는 reference에 맞춰 바꿀 수 있습니다. 이번에는 결과를 서로 비교하기 쉽도록 모두 아래 경로를 씁니다. `vi`로 `KPOINTS`를 열어 고치세요.

```text
Si band
20
Line-mode
Reciprocal
0.000 0.000 0.000  GAMMA
0.500 0.000 0.500  X

0.500 0.000 0.500  X
0.500 0.250 0.750  W

0.500 0.250 0.750  W
0.500 0.500 0.500  L

0.500 0.500 0.500  L
0.000 0.000 0.000  GAMMA

0.000 0.000 0.000  GAMMA
0.375 0.375 0.750  K
```

| 줄 | 뜻 |
|---|---|
| 2 | 두 점 사이를 나누는 k-point 수 |
| 3 | `Line-mode`: 두 점을 잇는 선 위에 k-point를 놓습니다. |
| 4 | `Reciprocal`: 좌표를 reciprocal lattice vector에 대한 비율로 적습니다. |
| 5 이후 | 두 줄이 한 구간의 시작과 끝입니다. 구간 사이는 한 줄 띄웁니다. |

## 3. INCAR 고치기

SCF에서 쓴 `INCAR`에서 아래 태그만 고치거나 추가합니다. 나머지는 그대로 둡니다.

```text
ICHARG = 11          # CHGCAR의 charge density를 고정
ISMEAR = 0           # Gaussian smearing
SIGMA  = 0.05        # smearing의 폭 (eV)
NBANDS = 32          # 계산할 band의 수
```

- **`ICHARG`**: `11`이면 `CHGCAR`를 읽고 계산이 끝날 때까지 바꾸지 않습니다.
- **`ISMEAR`**: SCF에서 쓴 `-5`(tetrahedron method)는 BZ를 고르게 나눈 mesh에서 쓰는 방법이라 k-path에는 쓸 수 없습니다.
- **`NBANDS`**: 적지 않으면 전자가 채워진 band보다 조금 많은 수만 계산합니다. 위쪽의 빈 band까지 보려면 늘려야 합니다. SCF에서 몇 개였는지는 `grep NBANDS ../OUTCAR`로 확인합니다.

:::{warning}
태그 앞에 `#`이 있으면 그 줄은 **적용되지 않습니다**. `INCAR`를 고친 뒤에는 앞에 `#`이 남아 있지 않은지 확인하세요.
:::

`qsub vjob`으로 제출하고, 끝나면 [SCF 때처럼](../week1/scf.md) 수렴을 확인합니다.

## 4. Fermi energy 고치기

SCF와 band 계산의 Fermi energy를 비교해 봅니다.

```bash
grep E-fermi ../OUTCAR     # SCF
grep E-fermi OUTCAR        # band
```

두 값이 다를 수 있습니다. Fermi energy는 BZ 전체를 봐야 정확한데, k-path는 BZ의 일부만 지나기 때문입니다. 그래서 **SCF에서 얻은 값을 씁니다**.

`vi`로 `band` 폴더의 `DOSCAR`를 열고, 6번 줄의 **네 번째 숫자**를 SCF의 Fermi energy로 바꿉니다.

```bash
sed -n '6p' DOSCAR         # 바꾼 값 확인
```

:::{tip}
그린 band 전체가 reference보다 위나 아래로 밀려 있으면 이 값을 고쳤는지 먼저 확인하세요.
:::

## 5. BAND.dat 만들기

`band` 폴더에서 다시 VASPKIT을 실행합니다.

1. `21`: Band-Structure
2. `211`: Band-Structure

| 파일 | 담고 있는 것 |
|---|---|
| `BAND.dat` | 첫째 열은 k-path를 따라간 거리, 둘째 열은 energy. Fermi level이 0입니다. |
| `KLABELS` | High-symmetry point의 이름과 가로축에서의 위치 |

## 6. gnuplot으로 그리기

아래 내용을 `band.gnuplot`으로 저장합니다. `x1`부터 `x5`까지는 자신의 `KLABELS`에 나온 값과 같은지 확인하고, 다르면 고치세요.

```text
x1 = 0.818    # X
x2 = 1.227    # W
x3 = 1.636    # L
x4 = 2.639    # Gamma
x5 = 3.701    # K

set ylabel "E - E_F (eV)"
set xrange [0:x5]
set yrange [-13:6]
set xtics ("{/Symbol G}" 0, "X" x1, "W" x2, "L" x3, "{/Symbol G}" x4, "K" x5)
set grid xtics lt 1 lc rgb "black"
set xzeroaxis
plot "BAND.dat" u 1:2 w l lw 2 lc rgb "blue" notitle
```

```bash
gnuplot -persist band.gnuplot
```

`set xtics`는 가로축에 점의 이름을 적고, `set grid xtics`는 그 자리에 세로선을 긋습니다.

## 7. Reference와 비교하기

Si의 band를 다룬 reference를 찾아 비교합니다. [VASP Wiki의 cd Si](https://www.vasp.at/wiki/index.php/Cd_Si) 페이지 아래쪽에 band가 있고, 논문이나 교과서에서 직접 찾아봐도 좋습니다. 여기서 cd는 cubic diamond의 줄임말로, 우리가 계산한 Si와 같은 구조입니다. Reference마다 경로의 순서와 energy의 기준이 다를 수 있으니 Γ–X, Γ–L처럼 **같은 구간끼리** 봅니다.

다음을 살펴보세요.

- 0보다 아래에 있는 band는 몇 개입니까? Reference에서는 몇 개입니까?
- Γ–X 구간의 모양이 같습니까?
- Valence band의 가장 높은 곳과 conduction band의 가장 낮은 곳은 어디입니까?

:::{important}
**같은 Si인데 band가 reference와 다르게 나올 것입니다.** 위의 순서를 제대로 따라 했다면 계산이 틀린 것이 아닙니다. [다음 페이지](primitive.md)로 가기 전에 왜 다른지 먼저 생각해 보세요. 힌트는 [Brillouin Zone과 k-path](bz.md)에 있습니다.
:::

:::{note}
예시 그래프는 준비 중입니다.
:::

## 과제

1. Si conventional cell의 band를 그리고, reference와 나란히 놓으세요.
2. 7번의 질문에 답하고, 다른 점을 두 가지 이상 적으세요.
3. 왜 다른지 자신의 생각을 두세 문장으로 적으세요. 틀려도 괜찮습니다.
