# 셀 모양까지 Relax한 EOS

**목표**: 부피마다 셀 모양을 relax해 EOS를 다시 구하고, 3장의 결과와 얼마나 다른지, 왜 그런지 설명합니다.

**준비물**: [3장](../week3/transition.md)의 Si I, II, VII 결과(`EV.dat`, `POSCAR_vol_*`, `hdiff.py`)

3장에서는 셀을 모든 방향으로 똑같은 비율로 줄였습니다. 그러나 cubic이 아닌 물질은 방향마다 눌리는 정도가 다를 수 있습니다. 이번에는 부피만 정해 주고 나머지는 VASP가 찾게 합니다.

## 1. 계산하기 전에 예상하기

**계산을 돌리기 전에** 아래 표를 채우세요. 부피를 고정했을 때 대칭을 지키면서 바뀔 수 있는 것이 무엇인지 생각하면 됩니다. VESTA로 구조를 보면서 답해 보세요.

| 구조 | 셀의 모양 | 바뀔 수 있는 셀의 비율은? | 원자가 움직일 수 있는가? | Energy가 달라질까? |
|---|---|---|---|---|
| Si I | Cubic | | | |
| Si II | Tetragonal | | | |
| Si VII | Hexagonal | | | |

한 가지 더 생각해 봅시다. 같은 부피에서 relaxation을 하면 energy는 올라갈 수 있습니까?

## 2. 부피마다 relaxation하기

Si II와 Si VII을 계산합니다. 새 폴더에 3장의 `POSCAR_vol_*`, `KPOINTS`, `POTCAR`, `vjob`을 복사하고 `INCAR`를 두 개 준비합니다.

- **`INCAR_relax`**: [앞 페이지](relaxation.md)의 설정에서 `ISIF = 4`, `ISMEAR = 1`, `SIGMA = 0.2`
- **`INCAR_scf`**: 3장에서 쓴 `INCAR` 그대로

`vjob`에서 VASP를 실행하는 부분을 아래처럼 바꿉니다. 부피마다 relaxation을 하고, 이어서 SCF를 한 번 더 합니다. `mpiexec`가 있는 줄은 **자신의 `vjob`에 있던 것을 그대로** 쓰세요.

```bash
for i in -28.0 -24.0 -20.0 -16.0 -12.0 -8.0 -4.0 0.0 4.0 8.0
do
  cp POSCAR_vol_$i POSCAR
  cp INCAR_relax INCAR
  mpiexec -machinefile $TMPDIR/machines -n $NSLOTS vasp_std
  cp OUTCAR OUTCAR_relax_$i
  cp CONTCAR CONTCAR_$i

  cp CONTCAR_$i POSCAR
  cp INCAR_scf INCAR
  mpiexec -machinefile $TMPDIR/machines -n $NSLOTS vasp_std
  cp OUTCAR OUTCAR_$i
done
```

:::{important}
`ENCUT`, `KPOINTS`, `POTCAR`는 3장과 **똑같이** 둡니다. 다른 것이 섞이면 relaxation 때문에 달라진 것인지 알 수 없습니다.
:::

모든 부피에서 relaxation이 끝났는지 확인합니다. 파일 10개가 모두 나와야 합니다.

```bash
grep -l "reached required accuracy" OUTCAR_relax_*
```

Si I은 부피 하나(예: `-8.0`)만 해 보고 예상이 맞는지 확인합니다. `INCAR_relax`의 `ISMEAR`는 `-5`로 바꿉니다.

## 3. 무엇이 변했는지 보기

### c/a

부피마다 압력과 c/a를 모읍니다. 먼저 -28%입니다.

```bash
grep "external pressure" OUTCAR_-28.0 | tail -1
grep -A 1 "length of vectors" OUTCAR_-28.0 | tail -1
```

- 첫째 줄의 `external pressure =` 뒤 숫자가 압력입니다. 단위가 kB이므로 10으로 나눠 GPa로 바꿉니다.
- 둘째 줄에는 숫자가 6개 나옵니다. 앞의 세 개가 셀의 세 길이 a, b, c입니다(뒤의 세 개는 reciprocal lattice의 길이). 셋째 숫자를 첫째 숫자로 나누면 c/a입니다.

나머지 9개 파일에서도 하나씩 구한 뒤, `vi ca.dat`로 한 줄에 압력(GPa)과 c/a를 하나씩 적습니다. 다 적었으면 `cat ca.dat`로 10줄이 모두 들어갔는지 확인합니다.

```text
set xlabel "Pressure (GPa)"
set ylabel "c/a"
plot "ca.dat" u 1:2 w lp lw 2 pt 7 t "relaxed"
```

3장에서는 c/a가 모든 부피에서 같았습니다. Relaxation을 한 뒤에는 압력에 따라 어떻게 변합니까?

### Energy

3장의 [3번](../week3/eos.md)과 같은 방법으로 `EV.dat`를 만듭니다. 부피 목록만 위의 10개로 바꾸면 됩니다. 3장의 것은 `EV_fixed.dat`라는 이름으로 복사해 와서 나란히 비교합니다.

```bash
paste EV_fixed.dat EV.dat | awk -v n=4 '{printf "%10.3f %10.2f\n", $1/n, ($4-$2)/n*1000}'
```

`n`에는 **셀 안의 원자 수**를 넣습니다. 첫째 열은 부피(Å³/atom), 둘째 열은 relaxation으로 낮아진 energy(meV/atom)입니다.

:::{note}
예시 결과는 준비 중입니다.
:::

## 4. Transition pressure 다시 구하기

`EOS3.py`로 fitting해 새 `EOS_2.dat`와 `EOS_7.dat`를 만들고, 3장의 `EOS_1.dat`와 `hdiff.py`를 써서 다시 구합니다.

| | 3장 (부피만) | 4장 (relax) |
|---|---|---|
| Si II의 $V_0$ (Å³/atom) | | |
| Si VII의 $V_0$ (Å³/atom) | | |
| Si I과 Si II가 만나는 압력 (GPa) | | |
| Si II와 Si VII이 만나는 압력 (GPa) | | |

## 5. 차이가 작다면, 왜 그럴까?

많이 달라질 것으로 예상했는데 결과가 거의 같을 수도 있습니다. 계산이 틀린 것이 아니라 이유가 있습니다.

**대칭이 이미 구조를 정하고 있습니다.** Si I은 cubic이므로 부피가 정해지면 셀이 하나로 정해집니다. 원자의 자리도 대칭으로 고정되어 있어 relaxation이 할 일이 없습니다. Si II와 Si VII도 원자의 자리는 고정되어 있고, 바뀔 수 있는 것은 c/a 하나뿐입니다.

**최소점 근처에서는 energy가 천천히 변합니다.** c/a에 따른 energy는 아래로 볼록한 곡선입니다. 최소점에서 벗어난 정도를 $\delta$라 하면 energy는 $\delta^2$에 비례해 커집니다. 그래서 c/a가 조금 틀려도 energy는 거의 변하지 않습니다.

**Transition pressure가 얼마나 변하는지는 부피 차이에 달려 있습니다.** 한 구조의 energy가 $\delta E$만큼 달라지면 만나는 압력은 대략 다음만큼 움직입니다.

$$
\delta P_t \approx \frac{\delta E}{\Delta V}
$$

$\Delta V$는 같은 압력에서 두 구조의 부피 차이(원자당)입니다. Si I과 Si II는 $\Delta V$가 4~5 Å³로 크기 때문에, 1 meV가 달라져도 압력은 약 0.04 GPa만 변합니다. 두 구조의 부피가 비슷할수록 같은 1 meV에도 압력이 크게 움직입니다.

:::{important}
**"이번에 차이가 작았다"가 "relaxation은 안 해도 된다"는 뜻은 아닙니다.** 해 보기 전에는 차이가 작은지 알 수 없습니다. 원자가 움직일 수 있는 구조나 방향마다 결합의 세기가 크게 다른 구조에서는 결과가 많이 달라질 수 있습니다. [5장](../week5/vdw.md)에서는 층과 층이 약하게 붙어 있는 MoS2로 이것을 확인합니다.
:::

## 과제

1. 1번의 표에 적은 예상과 실제 결과를 비교하세요. 예상과 다른 것이 있다면 이유를 설명하세요.
2. 압력에 따른 c/a를 Si II와 Si VII에 대해 그리세요. 3장에서 정한 c/a와 가장 많이 다른 곳은 어디입니까?
3. 4번의 표를 채우고, 5번의 식으로 어림한 압력의 변화가 실제 변화와 비슷한지 확인하세요.
4. Si II에서 `ISIF = 4` 대신 `ISIF = 2`를 쓰면 결과가 어떻게 될까요? 먼저 답을 적고, 부피 하나로 확인해 보세요.
