# DFT+U: MnO의 band gap

**목표**: DFT+U로 U를 0, 2, 4 eV로 바꿔 가며 MnO의 DOS, band gap, magnetic moment가 어떻게 변하는지 확인합니다.

**준비물**: [앞 페이지](afm.md)에서 끝낸 `AFM` 폴더

## 왜 DFT+U가 필요한가

앞 페이지에서 AFM으로 계산한 MnO는 band gap이 있었습니다. 절연체라는 것은 맞았지만, gap은 실험값인 약 3.6~4.1 eV보다 훨씬 작습니다.

[7장](../week7/transition.md)에서 본 것과 같은 이유입니다. Mn의 3d 전자는 원자 가까이에 모여 있어 서로 강하게 밀어냅니다. 이미 전자가 있는 Mn에 전자를 하나 더 넣으려면 큰 energy가 필요한데, 이 때문에 전자가 원자 사이를 자유롭게 오가지 못합니다. 이렇게 전자 사이의 반발 때문에 절연체가 되는 물질을 **Mott insulator**라고 합니다. GGA는 이 반발을 제대로 기술하지 못합니다.

**DFT+U**는 이 문제를 간단하게 보완하는 방법입니다. 3d처럼 correlation이 강한 orbital에만 반발의 크기 $U$를 따로 더해 줍니다. DFT+DMFT보다 훨씬 가벼워서 널리 쓰입니다.

### U는 무엇을 하는가

VASP에서 자주 쓰는 방식에서는 energy에 다음 항을 더합니다. $n_i$는 d orbital $i$에 전자가 채워진 정도(0에서 1)이고, $U_{\mathrm{eff}} = U - J$입니다.

$$
E_{\mathrm{DFT}+U} = E_{\mathrm{DFT}} + \frac{U_{\mathrm{eff}}}{2} \sum_i n_i (1 - n_i)
$$

$n_i(1-n_i)$은 $n_i$가 0이나 1이면 0이고, 0.5일 때 가장 큽니다. 즉 **반쯤 채워진 상태에 벌점을 주어** 전자가 완전히 채워지거나 완전히 비도록 만듭니다. 그 결과 채워진 d 상태는 약 $U_{\mathrm{eff}}/2$만큼 내려가고, 빈 d 상태는 그만큼 올라갑니다.

그러면 U를 키울 때 MnO의 band gap은 어떻게 될까요? 계산하기 전에 예상을 적어 두세요.

## 1. 입력 파일

U마다 폴더를 만들고 `AFM`의 입력 파일을 복사합니다. U = 0은 앞에서 한 `AFM`의 결과를 씁니다.

```bash
for u in 2 4
do
  mkdir U$u
  cp AFM/POSCAR AFM/POTCAR AFM/KPOINTS AFM/INCAR AFM/vjob U$u/
done
```

각 폴더의 `INCAR`에 아래 태그를 더합니다. U = 4 eV의 예입니다. U = 2에서는 `LDAUU`의 첫 숫자만 `2.0`으로 바꿉니다.

```text
LDAU     = .TRUE.    # DFT+U 켜기
LDAUTYPE = 2         # U - J만 쓰는 방식
LDAUL    = 2 -1      # U를 넣을 orbital
LDAUU    = 4.0 0.0   # U (eV)
LDAUJ    = 0.0 0.0   # J (eV)
LMAXMIX  = 4         # d 전자가 있으면 4, f 전자가 있으면 6
```

| 태그 | 설명 |
|---|---|
| `LDAUTYPE` | `2`는 $U - J$ 하나만 쓰는 간단한 방식입니다. 여기서는 `LDAUJ`를 0으로 두므로 `LDAUU`가 곧 $U_{\mathrm{eff}}$입니다. |
| `LDAUL` | `1`은 p, `2`는 d, `3`은 f orbital입니다. `-1`은 U를 넣지 않는다는 뜻입니다. |
| `LMAXMIX` | `CHGCAR`에 d 전자의 정보까지 저장합니다. 이 `CHGCAR`로 band를 계산하거나 이어서 계산할 때 필요합니다. |

:::{important}
**적는 순서를 헷갈리지 마세요.** `MAGMOM`은 **원자마다** 적지만, `LDAUL`, `LDAUU`, `LDAUJ`는 **원소마다** 적습니다. `POSCAR`와 `POTCAR`의 원소 순서와 같아야 합니다.

- `MAGMOM = 5.0 -5.0 0.0 0.0` → Mn, Mn, O, O (4개)
- `LDAUU = 4.0 0.0` → Mn, O (2개)
:::

## 2. 계산하고 확인하기

계산이 끝나면 세 가지를 확인합니다.

```bash
grep "EDIFF is reached" U*/OUTCAR       # 수렴했는가
grep LDAUU U*/OUTCAR                    # U가 의도한 원소에 들어갔는가
grep -A 9 "magnetization (x)" U4/OUTCAR | tail -10    # 여전히 AFM인가
```

DFT+U에서는 답이 여러 개일 수 있어, 처음과 다른 상태로 수렴하기도 합니다. Mn 두 개의 moment가 크기는 같고 부호가 반대인지 U마다 확인하세요.

:::{warning}
**U가 다른 계산의 total energy를 서로 비교하면 안 됩니다.** Energy에 더한 항이 다르기 때문입니다. 5장의 `IVDW`와 같은 이유입니다. FM과 AFM의 energy를 비교하려면 둘 다 같은 U로 계산합니다.
:::

## 3. DOS와 band gap 비교하기

[6장](../week6/dos.md)의 방법으로 각 폴더의 전체 DOS를 그립니다.

```{figure} ../_static/mno_dos_u.png
:alt: MnO AFM의 전체 DOS. 위는 U가 0 eV, 아래는 U가 2 eV이다. U가 2 eV이면 Fermi level 위의 빈 상태가 더 높은 energy로 옮겨져 gap이 넓다.
:width: 85%

MnO(AFM)의 전체 DOS. 학생이 계산한 예시입니다. U를 넣으면 빈 3d 상태가 위로 올라가 gap이 넓어집니다.
```

:::{note}
U = 4 eV의 예시 그래프는 준비 중입니다.
:::

Band gap은 그래프에서 눈으로 읽기보다 숫자로 구합니다. 앞 페이지에서 보았듯이 MnO의 conduction band 바닥은 DOS가 아주 작아 놓치기 쉽기 때문입니다. 아래 명령은 Fermi level 바로 위에서 DOS가 0인 구간의 폭을 구합니다.

```bash
for d in AFM U2 U4
do
  echo -n "$d  "
  awk 'NR==6 {n=$3; ef=$4}
       NR>6 && NR<=6+n {
         if ($2+$3 < 0.001) { if (!z) {z=1; s=$1} }
         else if (z) { z=0
           if ($1 > ef) { if (s <= ef+0.1) gap=$1-s; exit } } }
       END { if (gap) print gap, "eV"; else print "no gap" }' $d/DOSCAR
done
```

결과를 표로 정리합니다. Moment는 `OUTCAR`의 원자별 값입니다.

| U (eV) | Band gap (eV) | Mn의 moment ($\mu_B$) |
|---:|---:|---:|
| 0 | | |
| 2 | | |
| 4 | | |
| 실험 | 약 3.6~4.1 | 약 4.6~4.8 |

U가 커지면 gap과 moment는 각각 어떻게 변합니까? 앞에서 적은 예상과 같습니까?

## 4. U는 어떻게 정할까?

표를 채우면 이런 생각이 들 수 있습니다. "Gap이 실험과 같아질 때까지 U를 키우면 되지 않을까?" 아래 질문에 먼저 답해 보세요.

### 생각해 봅시다

1. U를 계속 키워 gap을 실험값에 맞췄습니다. 이때 moment와 lattice constant도 실험과 맞을까요? 하나만 맞고 나머지는 틀렸다면 그 U는 옳은 값일까요?
2. 실험값을 모르는 새로운 물질이라면 U를 어떻게 정해야 할까요?
3. Gap을 실험에 맞춘 뒤 "DFT+U로 gap을 예측했다"고 말해도 될까요?

U를 정하는 방법은 크게 세 가지입니다.

- **문헌을 참고하기**: 같은 원소, 비슷한 물질에 쓴 값을 찾습니다. 가장 흔한 방법입니다.
- **계산으로 구하기**: Linear response나 constrained RPA 같은 방법으로 U를 직접 계산합니다.
- **실험과 비교하기**: 여러 U로 계산해 gap, moment, 구조 등 **여러 가지**를 함께 비교합니다.

:::{important}
**U는 결과를 실험에 맞추려고 마음대로 바꾸는 숫자가 아닙니다.**

- 왜 그 값을 골랐는지 설명할 수 있어야 하고, 논문이나 발표에 꼭 적습니다.
- U를 조금 바꿔도 결론이 그대로인지 확인합니다. U에 따라 결론이 달라진다면 그것도 함께 밝힙니다.
- 같은 원소라도 물질, `POTCAR`, 프로그램에 따라 알맞은 값이 다를 수 있습니다.
:::

DFT+U도 근사입니다. 전자 사이의 반발을 평균으로만 다루므로, 시간에 따라 전자가 오가는 효과까지 다루는 DFT+DMFT와는 다릅니다. MnO처럼 전자가 원자에 묶여 있는 절연체에는 잘 맞는 편이지만, Fe 같은 금속에서는 오히려 결과가 나빠질 수도 있습니다.

## 과제

1. 3번의 표를 채우고, U에 따른 band gap을 그래프로 그리세요. 실험값의 범위도 함께 표시하세요.
2. U = 0과 4 eV에서 Mn1의 3d PDOS를 [앞 페이지](afm.md)의 방법으로 그려 비교하세요. 채워진 상태와 빈 상태는 각각 어느 쪽으로 움직였습니까?
3. Valence band의 가장 높은 곳은 Mn의 3d와 O의 2p 중 무엇으로 되어 있습니까? U에 따라 달라집니까? (`DOSCAR`에서 O는 3번과 4번 원자이고, p orbital은 4번부터 9번까지의 열입니다.)
4. MnO에 쓴 U의 값을 논문 세 편에서 찾아 적고, 각각 어떻게 정했는지 비교하세요.
5. "생각해 봅시다"에 대한 답을 적으세요.

## 마치며

1장부터 여기까지 왔다면 이제 새로운 물질을 스스로 계산해 볼 수 있습니다. 튜토리얼에서 되풀이해 나온 세 가지를 기억하세요.

1. **셀을 먼저 생각합니다.** Band가 달라 보이는 것도, 자성 구조를 놓치는 것도 셀에서 시작합니다.
2. **수렴했다고 맞는 것은 아닙니다.** 구조, 자성, vdW, U 가운데 빠뜨린 것이 없는지 확인합니다.
3. **항상 비교합니다.** 실험, 다른 논문, 다른 설정의 계산과 비교하고, 다르다면 왜 다른지 설명해 봅니다.
