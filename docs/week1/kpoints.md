# K-point 수렴 테스트

**목표**: Si의 total energy가 k-point 수에 따라 어떻게 변하는지 확인하고, 계산에 쓸 k-point mesh를 스스로 정합니다.

**준비물**: [입력 파일](inputs.md)에서 만든 Si conventional cell(원자 8개)의 `POSCAR`, `POTCAR`, `INCAR`와 `vjob`

## 왜 필요한가

결정의 total energy를 구하려면 Brillouin zone(BZ) 전체에서 적분해야 합니다. 실제 계산에서는 이 적분을 유한한 개수의 k-point에 대한 합으로 바꿉니다.

$$
\frac{1}{\Omega_{\mathrm{BZ}}} \int_{\mathrm{BZ}} f(\mathbf{k})\, d\mathbf{k}
\;\approx\; \sum_{i} w_i\, f(\mathbf{k}_i)
$$

여기서 $w_i$는 각 k-point의 weight입니다. k-point가 많을수록 적분은 정확해지지만 계산 시간도 늘어납니다. 그래서 **결과가 더 이상 의미 있게 변하지 않는 가장 작은 mesh**를 찾습니다. 이것이 수렴 테스트입니다.

## 1. 입력 파일

`INCAR`는 모든 계산에서 똑같이 씁니다. 바꾸는 것은 `KPOINTS`뿐입니다.

```text
SYSTEM = Si
GGA    = PE          # PBE functional
ISTART = 0           # 처음부터 계산
ICHARG = 2           # atomic charge density의 합에서 시작
ENCUT  = 500         # plane wave cut-off (eV)
PREC   = Accurate
EDIFF  = 1E-5        # electronic step 수렴 기준 (eV)
ISMEAR = -5          # tetrahedron method
LWAVE  = .FALSE.     # WAVECAR를 저장하지 않음
```

`KPOINTS`는 아래와 같습니다. 넷째 줄의 숫자를 4 4 4부터 9 9 9까지 바꿉니다.

```text
k-mesh
0
Gamma
4 4 4
0 0 0
```

:::{note}
`ISMEAR = -5`는 $\Gamma$-centered mesh와 함께 쓰는 것이 좋습니다. k-point가 너무 적으면 쓸 수 없습니다.
:::

## 2. 폴더를 만들고 계산하기

mesh마다 폴더를 따로 만듭니다. `POSCAR`, `POTCAR`, `INCAR`가 있는 폴더에서 실행합니다.

```bash
for k in 4 5 6 7 8 9; do
  mkdir -p k_$k
  cp POSCAR POTCAR INCAR k_$k/
  cat > k_$k/KPOINTS << EOF_K
k-mesh
0
Gamma
$k $k $k
0 0 0
EOF_K
done
```

각 폴더에 `vjob`을 복사하고 `qsub vjob`으로 제출합니다.

## 3. 계산이 잘 끝났는지 확인하기

에너지를 읽기 전에 electronic step이 수렴했는지부터 봅니다. `OSZICAR`를 열면 step마다 energy(`E`)와 이전 step과의 차이(`dE`)가 나옵니다. 아래는 4 4 4 계산의 처음과 끝부분입니다.

```text
       N       E                     dE             d eps       ncg     rms          rms(c)
DAV:   1     0.650610222298E+02    0.65061E+02   -0.11695E+04   480   0.105E+03
...
DAV:  10    -0.433679783191E+02   -0.21314E-03   -0.45054E-04   552   0.977E-02    0.454E-02
DAV:  11    -0.433679789916E+02   -0.67252E-06   -0.82175E-06   440   0.149E-02
   1 F= -.43367979E+02 E0= -.43367979E+02  d E =0.000000E+00
```

마지막 `dE`의 크기(6.7×10⁻⁷ eV)가 `EDIFF`(10⁻⁵ eV)보다 작으므로 수렴했습니다.

모든 폴더를 한 번에 확인하려면 다음과 같이 합니다. 폴더 6개가 모두 나와야 합니다.

```bash
grep -l "EDIFF is reached" k_*/OUTCAR
```

:::{important}
수렴에는 두 가지가 있습니다.

- **Electronic step의 수렴**: 한 계산 안에서 `dE`가 `EDIFF`보다 작아지는 것
- **K-point 수렴**: mesh를 늘려도 최종 total energy가 변하지 않는 것

앞의 수렴이 되었다고 해서 k-point가 충분하다는 뜻은 아닙니다.
:::

## 4. Total energy 모으기

`OUTCAR`의 마지막 `TOTEN` 값을 모아 `energy.dat`로 저장합니다.

```bash
for k in 4 5 6 7 8 9; do
  e=$(grep "free  energy   TOTEN" k_$k/OUTCAR | tail -1 | awk '{print $5}')
  echo "$k $e"
done > energy.dat

cat energy.dat
```

:::{tip}
`grep`에 넣는 글자는 띄어쓰기 수까지 같아야 합니다. `free`와 `energy` 사이는 두 칸, `energy`와 `TOTEN` 사이는 세 칸입니다.
:::

## 5. gnuplot으로 그리기

원자당 energy 차이를 meV 단위로 그립니다. 가장 촘촘한 9 9 9를 기준으로 잡습니다. `E9`에는 자신이 얻은 값을 넣으세요.

```text
E9 = -43.38832268    # 9 9 9의 total energy (eV)
N  = 8               # cell 안의 원자 수

set xlabel "k-point mesh (k x k x k)"
set ylabel "E - E(k=9) (meV/atom)"
set xtics 1
plot "energy.dat" using 1:(($2-E9)*1000/N) with linespoints pt 7 title "Si"
```

## 6. 결과 읽기

| Mesh | Total energy (eV/cell) | 9 9 9와의 차이 (meV/atom) |
|---|---:|---:|
| 4 4 4 | -43.36798 | 2.543 |
| 5 5 5 | -43.38438 | 0.493 |
| 6 6 6 | -43.38747 | 0.107 |
| 7 7 7 | -43.38815 | 0.022 |
| 8 8 8 | -43.38829 | 0.004 |
| 9 9 9 | -43.38832 | 0 (기준) |

- 4 4 4에서 5 5 5로 갈 때 가장 크게 변하고, 그 뒤로는 변화가 빠르게 줄어듭니다.
- 원자당 1 meV를 기준으로 하면 5 5 5부터, 0.1 meV를 기준으로 하면 7 7 7부터 만족합니다.

어떤 기준을 쓸지는 **무엇을 계산하느냐**에 달려 있습니다. 두 구조의 energy 차이가 수 meV/atom이라면, 수렴 오차는 그보다 훨씬 작아야 합니다.

:::{warning}
k-point를 늘렸을 때 energy가 낮아지는 것은 물질이 더 "안정해졌다"는 뜻이 아닙니다. 같은 물질을 더 정확하게 계산해서 값이 **수렴**한 것입니다. k-point를 늘린다고 energy가 항상 낮아지는 것도 아닙니다.
:::

### 금속은 더 까다롭다

같은 테스트를 Cu(원자 4개)로 하면 모습이 다릅니다.

```{figure} ../_static/kpoints_convergence.png
:alt: k-point mesh에 따른 Si와 Cu의 원자당 total energy 차이. Si는 5 5 5부터 0에 가깝고 Cu는 0 위아래로 오르내린다.
:width: 85%

K-point mesh에 따른 원자당 total energy. 각 물질의 9 9 9 값을 기준으로 한 차이입니다.
```

Si는 매끄럽게 수렴하지만 Cu는 값이 오르내립니다. 금속은 Fermi level을 지나는 band가 있어서, BZ 안에서 전자가 채워진 곳과 빈 곳의 경계(Fermi surface)를 정확히 나타내려면 k-point가 더 많이 필요합니다.

Cu는 8 8 8과 9 9 9의 차이도 1.6 meV/atom이라 아직 수렴했다고 보기 어렵습니다. 더 촘촘한 mesh까지 계산해 봐야 합니다.

## 과제

1. Si의 4 4 4부터 9 9 9까지 직접 계산해서 표와 그래프를 만드세요.
2. 1 meV/atom을 기준으로 할 때 어떤 mesh를 쓰겠습니까? 이유도 적으세요.
3. 각 `OUTCAR` 끝의 `Elapsed time`을 비교하세요. k-point가 늘어날 때 시간은 얼마나 늘어납니까?
4. Primitive cell(원자 2개)에서 같은 정확도를 얻으려면 k-point가 더 많이 필요할까요, 더 적게 필요할까요? BZ의 크기로 설명해 보세요.
