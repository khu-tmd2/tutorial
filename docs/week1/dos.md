# DOS 확인하기

**목표**: SCF 계산에서 나온 `DOSCAR`로 Si의 density of states(DOS)를 그리고 band gap을 확인합니다.

**준비물**: [SCF 계산](scf.md)이 끝난 Si 폴더, VASPKIT, gnuplot

## DOS란

DOS는 **각 energy에 전자가 들어갈 수 있는 상태가 얼마나 많은지**를 나타냅니다. DOS가 0인 구간에는 전자가 들어갈 자리가 없습니다. Fermi level 근처에 이런 구간이 있으면 반도체나 절연체이고, Fermi level에서 DOS가 0이 아니면 금속입니다.

VASP는 SCF 계산이 끝나면 DOS를 `DOSCAR`에 저장합니다. 그래서 계산을 새로 하지 않고 바로 그려 볼 수 있습니다.

## 1. DOSCAR 살펴보기

```bash
head -8 DOSCAR
```

아래는 4 4 4 계산의 6번 줄부터입니다.

```text
    12.55797580     -8.14647719 2000      5.78423280      1.00000000
    -8.146  0.0000E+00  0.0000E+00
    -8.136  0.0000E+00  0.0000E+00
```

- **6번 줄**: 차례대로 energy의 최댓값, 최솟값, energy 점의 수(`NEDOS`), **Fermi energy**입니다. 여기서 Fermi energy는 5.784 eV입니다.
- **7번 줄부터**: 차례대로 energy(eV), DOS, integrated DOS(그 energy까지 DOS를 더한 값)입니다.

## 2. VASPKIT으로 TDOS.dat 만들기

`DOSCAR`가 있는 폴더에서 VASPKIT을 실행합니다.

```bash
vaspkit
```

메뉴가 나오면 번호를 차례로 입력합니다.

1. `11`: Density-of-States
2. `111`: Total Density-of-States

그러면 `TDOS.dat`(total DOS)와 `ITDOS.dat`(integrated DOS)가 생깁니다. `TDOS.dat`의 첫째 열은 energy, 둘째 열은 DOS입니다.

:::{note}
`DOSCAR`의 energy는 -8.146 eV에서 시작하지만 `TDOS.dat`는 -13.930 eV에서 시작합니다. VASPKIT이 Fermi energy(5.784 eV)를 빼서 **Fermi level을 0으로** 맞췄기 때문입니다. 그릴 때 Fermi energy를 또 빼지 마세요.
:::

## 3. gnuplot으로 그리기

설정을 파일로 만들어 두면 같은 그래프를 언제든 다시 그릴 수 있습니다. 아래 내용을 `dos.gnuplot`으로 저장합니다.

```text
set xlabel "E - E_F (eV)"
set ylabel "DOS (states/eV)"
set xrange [-5:5]
set yrange [0:25]
plot 'TDOS.dat' u 1:2 w l lw 2 lc rgb 'blue' t 'Total DOS'
```

| 표현 | 뜻 |
|---|---|
| `u 1:2` | `using`. 첫째 열을 x축, 둘째 열을 y축으로 |
| `w l` | `with lines`. 선으로 그리기 |
| `lw 2` | `linewidth`. 선 굵기 |
| `lc rgb 'blue'` | `linecolor`. 선 색 |
| `t 'Total DOS'` | `title`. 범례에 쓸 이름 |

```bash
gnuplot -persist dos.gnuplot
```

`-persist`는 gnuplot이 끝난 뒤에도 그래프 창을 남겨 둡니다.

:::{tip}
서버에서 그래프 창이 뜨지 않으면 그림 파일로 저장해서 봅니다. `dos.gnuplot`의 맨 위에 두 줄을 넣고 다시 실행하면 `dos.png`가 생깁니다.

```text
set term png
set output "dos.png"
```
:::

## 4. 결과 읽기

- 0보다 아래쪽은 전자가 채워진 **valence band**, 위쪽은 비어 있는 **conduction band**입니다.
- 그 사이에 DOS가 0인 구간이 **band gap**입니다. 4 4 4 계산에서는 0 부근부터 약 0.6 eV까지입니다.

Si는 band gap이 있으므로 반도체입니다. 다만 실험에서 얻은 band gap은 약 1.1 eV로 더 큽니다. PBE 같은 functional은 **band gap을 실제보다 작게** 계산하는 경향이 있습니다. 계산을 잘못한 것이 아닙니다.

:::{important}
4 4 4는 DOS를 그리기에는 k-point가 적은 편입니다. K-point를 늘리면 곡선의 모양이 달라집니다. 여기서는 그리는 방법과 읽는 법을 익히고, 자세한 모양은 k-point를 늘린 뒤 다시 확인하세요.
:::

## 다음 단계

K-point가 얼마나 필요한지 [K-point 수렴 테스트](kpoints.md)에서 확인합니다.

## 과제

1. Si의 total DOS를 그리고 valence band, conduction band, band gap을 표시하세요.
2. DOS가 0인 구간의 폭을 읽어 band gap을 구하고, 실험값과 비교하세요.
