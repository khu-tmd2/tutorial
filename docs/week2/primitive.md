# Primitive Cell과 Band Folding

**목표**: Si의 primitive cell(원자 2개)로 DOS와 band를 그리고, conventional cell의 band가 왜 달랐는지 이해합니다.

**준비물**: [Conventional cell의 band](conventional.md)를 그린 폴더와 결과

## 1. Primitive cell 만들기

앞에서 VASPKIT `303`을 실행했을 때 `KPATH.in`과 함께 `PRIMCELL.vasp`가 생겼습니다. VASPKIT이 찾은 primitive cell입니다. 새 폴더를 만들어 `POSCAR`로 복사합니다. Conventional cell의 `band` 폴더에서 실행하세요.

```bash
mkdir ../../Si_prim
cp PRIMCELL.vasp ../../Si_prim/POSCAR
cp ../POTCAR ../INCAR ../vjob ../../Si_prim/
cd ../../Si_prim
cat POSCAR
```

`INCAR`는 `band` 폴더의 것이 아니라 **SCF에서 쓴 것**을 복사합니다. `POSCAR`는 아래와 비슷합니다. Lattice vector의 순서나 원자의 좌표는 다르게 적혀 있을 수 있지만, 원자가 **2개**인지는 꼭 확인하세요.

```text
Si
1.0
  0.0000000000  2.7200000000  2.7200000000
  2.7200000000  0.0000000000  2.7200000000
  2.7200000000  2.7200000000  0.0000000000
Si
2
Direct
  0.0000000000  0.0000000000  0.0000000000
  0.2500000000  0.2500000000  0.2500000000
```

## 2. SCF 계산과 DOS

셀이 4배 작아졌으니 BZ는 4배 커졌습니다. 같은 정확도를 얻으려면 k-point도 전체로 4배, 방향마다 약 1.6배($4^{1/3}$) 필요합니다. Conventional cell에서 8 8 8을 썼다면 13 13 13 정도입니다.

```text
k-mesh
0
Gamma
13 13 13
0 0 0
```

계산이 끝나면 [수렴을 확인](../week1/scf.md)하고 total energy를 원자 수로 나눠 비교합니다.

| | 원자 수 | 원자당 energy |
|---|---:|---|
| Conventional cell | 8 | Total energy ÷ 8 |
| Primitive cell | 2 | Total energy ÷ 2 |

두 값은 거의 같아야 합니다. Week 1의 9 9 9 결과로는 -43.38832 ÷ 8 = -5.42354 eV/atom입니다.

[DOS](../week1/dos.md)도 원자당으로 바꿔 겹쳐 그려 봅니다. `Si`는 conventional cell의 SCF 폴더 이름으로 바꾸세요.

```text
set xlabel "E - E_F (eV)"
set ylabel "DOS (states/eV/atom)"
set xrange [-5:5]
plot "../Si/TDOS.dat" u 1:($2/8) w l lw 2 t "Conventional", \
     "TDOS.dat" u 1:($2/2) w l lw 2 t "Primitive"
```

원자 수로 나누기 전에는 conventional cell의 DOS가 4배 크지만, 나누면 모양이 거의 겹칩니다. 작은 차이는 k-mesh가 달라서 생깁니다. **같은 물질이므로 원자당 energy와 DOS는 셀과 상관없이 같습니다.**

## 3. Band 그리기

[앞 페이지](conventional.md)와 같은 방법으로 그립니다. 다른 점은 두 가지입니다.

- **`CHGCAR`**: 방금 계산한 primitive cell의 것을 씁니다. Conventional cell의 것은 셀이 달라 쓸 수 없습니다.
- **`NBANDS`**: 8이면 충분합니다. 채워진 band가 4개뿐이기 때문입니다.

`KPOINTS`에는 앞 페이지와 **똑같은 k-path**를 씁니다. gnuplot에서 점의 위치는 다음과 같이 바뀝니다. 자신의 `KLABELS`와 같은지 확인하세요.

```text
x1 = 1.155    # X
x2 = 1.732    # W
x3 = 2.549    # L
x4 = 3.549    # Gamma
x5 = 4.775    # K
```

다시 reference와 비교해 보세요. 이번에는 모양이 맞습니다.

:::{note}
예시 그래프는 준비 중입니다.
:::

## 4. 왜 달랐을까

### Band가 접혔다

원자가 일정한 간격 $a$로 끝없이 늘어선 1차원 사슬을 생각해 봅시다. Unit cell을 원자 1개(길이 $a$)로 잡을 수도 있고, 원자 2개(길이 $2a$)로 잡을 수도 있습니다. 어느 쪽이든 같은 사슬입니다.

```{figure} ../_static/band_folding.png
:alt: 위는 원자 1개와 2개를 unit cell로 잡은 1차원 사슬. 아래 왼쪽은 원자 1개일 때의 band 하나. 아래 오른쪽은 원자 2개일 때로, 절반이 된 BZ의 경계에서 바깥쪽 band가 안쪽으로 접혀 band가 두 개가 된다.
:width: 100%

1차원 사슬의 unit cell과 band(설명을 위한 그림). 회색은 BZ입니다. 셀을 두 배로 잡으면 BZ가 절반이 되고, 밖에 남은 빨간 점선이 BZ 경계에서 안쪽으로 접힙니다.
```

셀이 두 배가 되면 BZ는 절반이 됩니다. BZ 밖에 남은 band는 사라지지 않고, 종이를 접듯이 BZ 경계에서 안쪽으로 접혀 들어옵니다. 이것이 **band folding**입니다. 사슬은 그대로인데 band만 1개에서 2개로 늘어난 것처럼 보입니다.

Si의 conventional cell은 primitive cell의 4배입니다. 그래서 채워진 band가 4개에서 16개로 늘어납니다.

### 같은 좌표가 다른 점을 가리켰다

`KPOINTS`의 좌표는 **그 셀의** reciprocal lattice vector에 대한 비율입니다. 숫자가 같아도 셀이 다르면 실제 k는 다릅니다. 아래는 같은 좌표가 가리키는 실제 위치를 $2\pi/a$ 단위로 적은 것입니다.

| `KPOINTS`의 좌표 | Primitive cell에서 | Conventional cell에서 |
|---|---|---|
| 0, 0, 0 | (0, 0, 0) = Γ | (0, 0, 0) = Γ |
| 0.5, 0, 0.5 | (0, 1, 0) = X | (0.5, 0, 0.5) = conventional cell의 M |
| 0.5, 0.5, 0.5 | (0.5, 0.5, 0.5) = L | (0.5, 0.5, 0.5) = 같은 점 |

VASPKIT이 만든 `KPATH.in`은 `POSCAR`가 아니라 `PRIMCELL.vasp`에 맞는 경로입니다. 이것을 conventional cell에 그대로 썼으니, 그래프에 X라고 적었어도 실제로는 X가 아니었습니다.

:::{tip}
Γ–L 구간은 두 셀에서 **같은 길**입니다. 그래서 이 구간에서는 band folding만 볼 수 있습니다. 두 결과를 겹쳐 그리면 primitive cell의 band가 conventional cell의 band 안에 그대로 들어 있습니다.
:::

## 5. 정리

| | Conventional cell과 primitive cell에서 |
|---|---|
| 원자당 total energy | 같다 |
| 원자당 DOS | 같다 |
| Band의 수와 모양 | 다르다 |

:::{important}
Band를 그리기 전에 두 가지를 확인하세요.

1. **내 `POSCAR`가 primitive cell인가?** `PRIMCELL.vasp`와 원자 수를 비교하면 알 수 있습니다.
2. **k-path가 내 셀에 맞는 좌표인가?** VASPKIT의 `KPATH.in`은 `PRIMCELL.vasp`와 함께 씁니다.
:::

큰 셀을 꼭 써야 할 때도 있습니다. 불순물이나 결함이 있는 구조가 그렇습니다. 이때는 접힌 band를 다시 펴는 **band unfolding**이라는 방법을 씁니다.

## 과제

1. Primitive cell과 conventional cell의 원자당 total energy를 비교하세요. 차이는 몇 meV/atom입니까?
2. 두 셀의 DOS를 원자당으로 바꿔 한 그래프에 그리세요.
3. Primitive cell의 band를 그리고 reference와 비교하세요. Valence band의 가장 높은 곳과 conduction band의 가장 낮은 곳은 어디입니까? Direct gap입니까, indirect gap입니까?
4. 앞 페이지 과제 3에 적은 생각을 다시 읽고, 고칠 부분이 있으면 고쳐 쓰세요.
