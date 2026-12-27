# Spin별 DOS

**목표**: FM Fe의 up과 dn DOS를 따로 그려 NM과 비교하고, DOS에서 magnetic moment가 나오는 것을 확인합니다.

**준비물**: [앞 페이지](spin.md)에서 끝낸 `NM`과 `FM` 폴더, VASPKIT, gnuplot

새로 돌릴 계산은 없습니다. 앞에서 얻은 `DOSCAR`를 씁니다. DOS를 그리는 기본 방법은 [Week 1](../week1/dos.md)에 있습니다.

## 1. 계산하기 전에 예상하기

[앞 페이지의 그림](spin.md)을 다시 보고, 그래프를 그리기 **전에** 답을 적어 두세요.

1. NM에서 up과 dn의 DOS를 따로 그리면 어떤 모양일까요?
2. FM에서는 up과 dn 중 어느 쪽의 DOS가 더 낮은 energy에 있을까요?
3. FM Fe는 금속일까요? DOS의 어디를 보면 알 수 있을까요?

## 2. DOSCAR 살펴보기

두 폴더의 `DOSCAR`를 비교합니다.

```bash
head -8 NM/DOSCAR
head -8 FM/DOSCAR
```

7번 줄부터 열의 수가 다릅니다.

| 열 | NM (`ISPIN = 1`) | FM (`ISPIN = 2`) |
|---:|---|---|
| 1 | Energy | Energy |
| 2 | DOS | **Up** DOS |
| 3 | Integrated DOS | **Dn** DOS |
| 4 | | Up integrated DOS |
| 5 | | Dn integrated DOS |

6번 줄은 Week 1과 같습니다. 네 번째 숫자가 Fermi energy입니다.

:::{important}
NM의 DOS는 up과 dn을 **합한** 값입니다. FM의 up이나 dn 하나와 비교하려면 2로 나눠야 합니다.
:::

## 3. 그리기

`NM`과 `FM` 폴더에서 각각 VASPKIT의 `11` → `111`로 `TDOS.dat`를 만듭니다. FM의 `TDOS.dat`는 첫째 열이 energy, 둘째와 셋째 열이 up과 dn의 DOS입니다. 첫 줄의 열 이름을 확인하세요.

```bash
head -3 FM/TDOS.dat
```

Up은 위로, dn은 아래로 뒤집어 그리면 둘을 비교하기 쉽습니다. 아래 내용을 두 폴더의 바깥에 `spin_dos.gnuplot`으로 저장합니다.

```text
set xlabel "E - E_F (eV)"
set ylabel "DOS (states/eV)"
set xrange [-6:4]
set xzeroaxis lt 1 lc rgb "black"
set arrow from 0, graph 0 to 0, graph 1 nohead dt 2 lc rgb "gray"

plot "FM/TDOS.dat" u 1:(abs($2))    w l lw 2 lc rgb "red"  t "FM up", \
     ""            u 1:(-abs($3))   w l lw 2 lc rgb "blue" t "FM dn", \
     "NM/TDOS.dat" u 1:($2/2)       w l lw 1 lc rgb "gray" t "NM (half)", \
     ""            u 1:(-$2/2)      w l lw 1 lc rgb "gray" notitle
```

```bash
gnuplot -persist spin_dos.gnuplot
```

`-abs($3)`은 셋째 열의 부호와 상관없이 dn을 항상 아래로 그립니다. VASPKIT이 dn을 이미 음수로 저장했을 수도 있기 때문입니다. 0에 있는 세로선이 Fermi level입니다.

:::{note}
예시 그래프는 준비 중입니다.
:::

그래프에서 다음을 찾아보세요.

- Up과 dn의 모양이 비슷합니까? 하나를 옆으로 밀면 다른 하나와 겹칩니까?
- Fermi level보다 아래에 있는 넓이는 up과 dn 중 어느 쪽이 큽니까?
- Fermi level에서 up과 dn의 DOS는 각각 0입니까?

## 4. DOS에서 magnetic moment 구하기

DOS를 Fermi level까지 더하면 채워진 전자의 수가 됩니다. 그러면 up과 dn의 차이가 magnetic moment입니다.

$$
m = \int_{-\infty}^{E_F} \left[ D_\uparrow(E) - D_\downarrow(E) \right] dE = N_\uparrow - N_\downarrow
$$

더하는 일은 VASP가 이미 해 두었습니다. `DOSCAR`의 4열과 5열이 integrated DOS이므로 Fermi energy에서의 값을 읽으면 됩니다. `FM` 폴더에서 실행합니다.

```bash
awk 'NR==6 {ef=$4; n=$3}
     NR>6 && NR<=6+n && $1<=ef {up=$4; dn=$5}
     END {printf "up %.3f  dn %.3f  sum %.3f  diff %.3f\n", up, dn, up+dn, up-dn}' DOSCAR
```

두 가지를 확인하세요.

```bash
grep NELECT OUTCAR      # sum과 비교: 셀 안의 전체 전자 수
tail -1 OSZICAR         # diff와 비교: mag=
```

Energy 점의 간격 때문에 조금 다를 수 있습니다. 많이 다르다면 다른 계산의 `DOSCAR`를 읽고 있지 않은지 확인하세요.

## 5. 왜 FM이 더 안정할까?

먼저 3번에서 그린 그래프를 보며 스스로 생각해 본 뒤 읽으세요.

**NM에서는 Fermi level에 d 전자의 상태가 많이 모여 있습니다.** NM의 DOS를 보면 Fermi level에서의 값이 큽니다.

이때 dn 전자 몇 개를 up으로 옮긴다고 해 봅시다. 두 가지 일이 생깁니다.

- **손해**: Pauli 원리 때문에 옮긴 전자는 비어 있는 더 높은 상태로 올라가야 합니다. 하지만 Fermi level에 상태가 많으면 조금만 올라가도 자리가 있어 손해가 작습니다.
- **이득**: Spin이 같은 전자끼리는 서로 피하므로 Coulomb 반발이 줄어듭니다. 이것이 **exchange** energy의 이득입니다.

이득이 손해보다 크면 전자가 한쪽 spin으로 몰리고, 자성이 저절로 생깁니다. 이 조건을 **Stoner criterion**이라고 합니다. $N(E_F)$는 NM에서 spin 하나의 Fermi level DOS(원자당), $I$는 물질마다 정해지는 exchange의 세기입니다.

$$
I \, N(E_F) > 1
$$

Fe는 이 조건을 만족합니다. 전자가 옮겨 간 뒤에는 up의 DOS는 아래로, dn의 DOS는 위로 이동합니다. 이 간격을 **exchange splitting**이라고 합니다.

### 생각해 봅시다

1. NM과 FM의 Fermi level에서 DOS의 합(up + dn)을 비교해 보세요. FM이 되면서 커졌습니까, 작아졌습니까?
2. Cu의 d band는 모두 채워져 있어 Fermi level의 DOS가 작습니다. Cu를 `ISPIN = 2`로 계산하면 어떤 결과가 나올까요?

## 다음 단계

[Week 7](../week7/eos.md)에서는 Fe의 부피를 바꿔 가며 NM과 FM, 그리고 BCC, FCC, HCP를 비교합니다.

## 과제

1. NM과 FM의 DOS를 한 그래프에 그리고, 1번에 적은 예상과 비교하세요.
2. 4번의 방법으로 moment를 구해 `mag=`과 비교하세요.
3. Up과 dn의 DOS에서 모양이 같은 봉우리를 하나 골라 두 위치의 차이를 읽으세요. 이것이 exchange splitting입니다. 몇 eV입니까?
4. VASPKIT의 `11` 메뉴에서 원소별 projected DOS를 뽑아 s, p, d를 나눠 그려 보세요. Moment는 주로 어느 orbital에서 나옵니까? 앞 페이지의 원자별 moment와 맞는지 확인하세요.
