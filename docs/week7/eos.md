# Fe의 EOS: 자성과 구조를 함께 비교하기

**목표**: Fe의 세 가지 구조(BCC, FCC, HCP)와 자성(NM, FM)에 따른 EOS를 구해, 압력이 없을 때 가장 안정한 상태를 찾습니다.

**준비물**: `volume.py`, `EOS3.py`([Week 3](../week3/eos.md)), relaxation용 `INCAR`([Week 4](../week4/eos.md)), BCC Fe의 NM과 FM 입력 파일([Week 6](../week6/spin.md))

Week 3에서는 구조만 바꿔 가며 비교했습니다. Fe에서는 **구조와 자성을 함께** 생각해야 합니다. 이번에 비교할 것은 네 가지입니다.

| 이름 | 구조 | 자성 | 폴더 |
|---|---|---|---|
| FM BCC | BCC | Ferromagnetic | `BCC_FM` |
| NM BCC | BCC | Nonmagnetic | `BCC_NM` |
| NM FCC | FCC | Nonmagnetic | `FCC_NM` |
| NM HCP | HCP | Nonmagnetic | `HCP_NM` |

```bash
mkdir BCC_FM BCC_NM FCC_NM HCP_NM
```

:::{note}
FCC와 HCP Fe도 자성을 가질 수 있고, 실제 자성은 단순한 FM보다 복잡합니다. 여기서는 비교를 간단히 하려고 NM만 계산합니다.
:::

## 1. 구조 준비하기

BCC는 Week 6에서 쓴 `POSCAR`(원자 2개, a = 2.87 Å)를 그대로 씁니다. FCC와 HCP는 아래와 같이 만듭니다. Materials Project의 [mp-13(BCC)](https://next-gen.materialsproject.org/materials/mp-13), [mp-150(FCC)](https://next-gen.materialsproject.org/materials/mp-150), [mp-136(HCP)](https://next-gen.materialsproject.org/materials/mp-136)과 비교해 보세요.

**FCC** (conventional cell, 원자 4개)

```text
Fe fcc
1.0
   3.4500000   0.0000000   0.0000000
   0.0000000   3.4500000   0.0000000
   0.0000000   0.0000000   3.4500000
Fe
4
Direct
   0.0000000000   0.0000000000   0.0000000000
   0.0000000000   0.5000000000   0.5000000000
   0.5000000000   0.0000000000   0.5000000000
   0.5000000000   0.5000000000   0.0000000000
```

**HCP** (원자 2개)

```text
Fe hcp
1.0
   2.4600000   0.0000000   0.0000000
  -1.2300000   2.1304225   0.0000000
   0.0000000   0.0000000   3.8900000
Fe
2
Direct
   0.3333333333   0.6666666667   0.2500000000
   0.6666666667   0.3333333333   0.7500000000
```

VESTA로 열어 세 구조를 살펴보세요. 원자 하나에 가장 가까운 이웃은 각각 몇 개입니까?

## 2. 계산 조건 맞추기

네 가지를 서로 비교하므로 `POTCAR`, `ENCUT`, `GGA`, `PREC`, `EDIFF`는 **모두 똑같이** 맞춥니다. K-point는 Week 3처럼 촘촘한 정도를 맞춥니다. 아래는 시작값이고, 수렴을 확인하고 씁니다.

| 구조 | `KPOINTS` | 부피 변화 (%) |
|---|---|---|
| FM BCC | `16 16 16` | `-18`부터 `6`까지 3 간격 |
| NM BCC | `16 16 16` | `-24`부터 `0`까지 3 간격 |
| NM FCC | `14 14 14` | `-12`부터 `12`까지 3 간격 |
| NM HCP | `18 18 12` | `-15`부터 `9`까지 3 간격 |

모두 9개씩입니다. 각 폴더에서 `volume.py`로 `POSCAR_vol_*`를 만듭니다. 부피의 범위가 서로 다른 것은 최소점의 위치가 다르기 때문입니다. 계산한 뒤 최소점이 범위의 가운데 근처에 없으면 범위를 옮깁니다.

`INCAR`는 Week 6의 것을 씁니다. `BCC_FM`에만 아래 두 줄이 있고, 나머지 셋에는 없습니다.

```text
ISPIN  = 2
MAGMOM = 2*3.0
```

## 3. 계산하기

### BCC와 FCC

[Week 3](../week3/eos.md)처럼 `vjob`에서 부피마다 SCF를 합니다. Moment도 읽어야 하므로 `OSZICAR`까지 따로 남깁니다. 아래는 `BCC_FM`의 예이고, 다른 폴더에서는 부피 목록을 바꿉니다. `mpiexec`가 있는 줄은 **자신의 `vjob`에 있던 것을 그대로** 쓰세요.

```bash
for i in -18.0 -15.0 -12.0 -9.0 -6.0 -3.0 0.0 3.0 6.0
do
  cp POSCAR_vol_$i POSCAR
  mpiexec -machinefile $TMPDIR/machines -n $NSLOTS vasp_std
  cp OUTCAR OUTCAR_$i
  cp OSZICAR OSZICAR_$i
done
```

### HCP

HCP는 부피가 같아도 c/a가 달라질 수 있습니다. [Week 4](../week4/eos.md)와 같이 부피마다 `ISIF = 4`로 relaxation을 한 뒤 SCF를 한 번 더 합니다. Relaxation에는 `ISMEAR = 1`, `SIGMA = 0.2`를 씁니다.

BCC와 FCC는 왜 relaxation을 하지 않아도 될까요? Week 4에서 배운 것을 떠올려 답해 보세요.

### 결과 모으기

각 폴더에서 Week 3의 3번처럼 `EV.dat`를 만들고 `EOS3.py`로 fitting합니다. `EOS.in`에 적는 **원자 수**는 BCC와 HCP가 2, FCC가 4입니다.

```bash
cp BCC_FM/EOS.dat EOS_BCC_FM.dat
cp BCC_NM/EOS.dat EOS_BCC_NM.dat
cp FCC_NM/EOS.dat EOS_FCC_NM.dat
cp HCP_NM/EOS.dat EOS_HCP_NM.dat
```

## 4. V-E curve: 어느 것이 가장 안정할까?

실제 Fe는 상온, 상압에서 BCC이고 ferromagnetic입니다. 계산도 그렇게 나오는지 두 번에 나눠 확인합니다.

### 먼저 NM끼리만 비교하기

```text
set xlabel "Volume (A^3/atom)"
set ylabel "Energy (eV/atom)"
plot "EOS_BCC_NM.dat" u 1:3 w l lw 2 t "NM BCC", \
     "EOS_FCC_NM.dat" u 1:3 w l lw 2 t "NM FCC", \
     "EOS_HCP_NM.dat" u 1:3 w l lw 2 t "NM HCP"
```

**다음으로 넘어가기 전에** 어느 구조가 가장 안정한지 적으세요. 실제 Fe와 같습니까? 다르다면 무엇이 잘못되었을까요?

### FM BCC 더하기

같은 그래프에 FM BCC를 더합니다.

```text
replot "EOS_BCC_FM.dat" u 1:3 w l lw 2 t "FM BCC"
```

:::{note}
예시 그래프는 준비 중입니다.
:::

Fitting 결과를 표로 정리합니다.

| | $V_0$ (Å³/atom) | $E_0$ (eV/atom) | $B$ (GPa) |
|---|---:|---:|---:|
| FM BCC | | | |
| NM BCC | | | |
| NM FCC | | | |
| NM HCP | | | |

:::{important}
**자성이 있는 물질은 구조만 비교하면 안 됩니다.** Fe를 NM으로만 계산하면 실제와 다른 구조가 가장 안정하다고 나옵니다. FM을 넣어야 실제처럼 BCC가 가장 안정해집니다.

자성 구조는 FM만 있는 것이 아닙니다. Week 8에서 배울 AFM처럼 여러 가지가 가능하고, 같은 결정 구조라도 **자성 구조에 따라 energy가 달라집니다.**
:::

### 생각해 봅시다

1. 같은 BCC인데 FM과 NM의 $V_0$는 어느 쪽이 더 큽니까? Up 전자와 dn 전자의 수가 달라지면 원자 사이의 결합은 어떻게 변할까요?
2. 압력을 주어 부피가 줄어들면 어느 구조가 안정해질까요? 그래프만 보고 예상해 보세요.

## 5. 누르면 자성은 어떻게 될까?

`BCC_FM` 폴더에서 부피마다 moment를 모읍니다. 원자가 2개이므로 2로 나눕니다.

```bash
for i in -18.0 -15.0 -12.0 -9.0 -6.0 -3.0 0.0 3.0 6.0
do
  v=$(grep "volume of cell" OUTCAR_$i | tail -1 | awk '{print $5/2}')
  m=$(tail -1 OSZICAR_$i | sed 's/.*mag= *//' | awk '{print $1/2}')
  echo "$v  $m"
done > mag.dat
```

```text
set xlabel "Volume (A^3/atom)"
set ylabel "Magnetic moment ({/Symbol m}_B/atom)"
plot "mag.dat" u 1:2 w lp lw 2 pt 7 notitle
```

부피가 줄어들면 moment는 어떻게 변합니까? 원자가 가까워지면 이웃한 원자의 d 상태가 더 많이 겹쳐 band의 폭이 넓어집니다. 그러면 Fermi level의 DOS는 커질까요, 작아질까요? [Week 6의 Stoner criterion](../week6/dos.md)과 연결해 설명해 보세요.

:::{warning}
`mag=`이 **갑자기 0 가까이로** 떨어진 부피가 있다면 그 점은 FM이 아니라 NM을 계산한 것입니다. FM의 fitting에 섞으면 안 됩니다. `MAGMOM`을 더 크게 주어 다시 계산해 보고, 그래도 0이면 fitting에서 뺍니다.
:::

## 다음 단계

[Transition pressure와 DFT의 한계](transition.md)에서는 FM BCC가 NM HCP로 바뀌는 압력을 구하고, 부피를 실험과 비교합니다. 네 개의 `EOS_*.dat`를 남겨 두세요.

## 과제

1. 네 가지 V-E curve를 한 그래프에 그리고 4번의 표를 채우세요.
2. NM끼리만 비교했을 때와 FM을 더했을 때, 가장 안정한 상태가 어떻게 달라졌는지 설명하세요.
3. FM BCC의 부피에 따른 moment를 그리고, 5번의 질문에 답하세요.
4. HCP의 c/a가 부피에 따라 어떻게 변하는지 그리세요. 같은 크기의 공을 가장 빽빽하게 쌓을 때의 값인 1.633과 비교하면 어떻습니까?
