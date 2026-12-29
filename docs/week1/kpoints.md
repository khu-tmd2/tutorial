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
NEDOS  = 2000        # DOS를 나타낼 energy 점의 수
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

mesh마다 폴더를 따로 만듭니다. `POSCAR`, `POTCAR`, `INCAR`, `vjob`이 있는 폴더에서 시작합니다. 먼저 4 4 4입니다.

```bash
mkdir k_4
cp POSCAR POTCAR INCAR vjob k_4/
cd k_4
vi KPOINTS
```

`vi`로 위의 `KPOINTS` 내용을 입력하고 저장합니다. 그다음 제출하고 원래 폴더로 돌아옵니다.

```bash
qsub vjob
cd ..
```

같은 순서를 `k_5`부터 `k_9`까지 하나씩 반복합니다. `KPOINTS`의 넷째 줄만 `5 5 5`, `6 6 6`, …으로 바꾸면 됩니다.

:::{tip}
제출하기 전에 `cat KPOINTS`로 숫자를 제대로 바꿨는지 확인하세요. 폴더 이름과 mesh가 다르면 결과 표가 엉뚱해집니다.
:::

## 3. 계산이 잘 끝났는지 확인하기

에너지를 읽기 전에 electronic step이 수렴했는지부터 봅니다. `OSZICAR`를 읽는 법은 [SCF 계산과 결과 확인](scf.md)에 있습니다.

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

각 폴더의 `OUTCAR`에서 마지막 `TOTEN` 값을 찾습니다. 먼저 4 4 4입니다.

```bash
grep "free  energy   TOTEN" k_4/OUTCAR | tail -1
```

같은 명령을 `k_5`부터 `k_9`까지 하나씩 실행하고, 나온 숫자를 적어 둡니다. 그다음 `vi energy.dat`로 파일을 만들어 한 줄에 mesh 숫자와 energy를 하나씩 적습니다.

```text
4 -43.36798...
5 -43.38438...
...
9 -43.38832...
```

`...`은 줄인 것입니다. 실제 파일에는 자신이 얻은 값을 소수점 아래까지 그대로 적습니다. 다 적었으면 `cat energy.dat`로 6줄이 모두 들어갔는지 확인합니다.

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

## 7. ENCUT는 어떻게 정하나

원칙적으로는 `ENCUT`도 k-point와 같은 방법으로 수렴 테스트를 해야 합니다. `KPOINTS`는 그대로 두고 `INCAR`의 `ENCUT`만 바꿔 가며 total energy를 비교하면 됩니다.

다만 `ENCUT`는 기준으로 삼을 값이 `POTCAR`에 있습니다. 원소마다 적힌 `ENMAX` 중 **가장 큰 값**을 넘으면 결과가 거의 변하지 않습니다.

```bash
grep ENMAX POTCAR
```

- **항상 직접 지정하세요.** 서로 다른 계산을 비교할 때는 `ENCUT`가 같아야 합니다. 적지 않으면 `POTCAR`에 따라 값이 달라집니다.
- **Structure relaxation에서는 더 크게 잡습니다.** 뒤에서 다루겠지만, relaxation은 energy보다 더 민감한 힘을 다루므로 `ENMAX`의 1.2~1.3배 정도까지도 사용합니다.

## 과제

1. Si의 4 4 4부터 9 9 9까지 직접 계산해서 표와 그래프를 만드세요.
2. 1 meV/atom을 기준으로 할 때 어떤 mesh를 쓰겠습니까? 이유도 적으세요.
3. 각 `OUTCAR` 끝의 `Elapsed time`을 비교하세요. k-point가 늘어날 때 시간은 얼마나 늘어납니까?
4. Primitive cell(원자 2개)에서 같은 정확도를 얻으려면 k-point가 더 많이 필요할까요, 더 적게 필요할까요? BZ의 크기로 설명해 보세요.
