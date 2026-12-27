# Transition Pressure와 DFT의 한계

**목표**: Fe가 FM BCC에서 NM HCP로 바뀌는 압력을 구하고, 부피를 실험과 비교해 DFT가 무엇을 놓치는지 알아봅니다.

**준비물**: [앞 페이지](eos.md)의 `EOS_BCC_FM.dat`와 `EOS_HCP_NM.dat`, [3장](../week3/transition.md)의 `hdiff.py`

## 1. Transition pressure 구하기

Fe를 누르면 ferromagnetic BCC에서 HCP로 바뀌고, 자성도 함께 사라집니다. 3장과 같은 방법으로 두 상태의 enthalpy가 같아지는 압력을 찾습니다.

`hdiff.py`에서 비교할 이름과 압력만 바꿉니다. 출력 문장의 `Si`도 `Fe`로 고칩니다.

```python
REF = "BCC_FM"                       # 기준 구조
PMAX = {"HCP_NM": 20}                # 비교할 구조와 최대 압력 (GPa)
```

```bash
python3 hdiff.py
```

`Hdiff_HCP_NM.dat`를 그려서, 출력된 압력에서 선이 정말 0을 지나는지 확인합니다. 이때 자성이 있는 구조의 데이터에 NM으로 떨어진 점이 섞여 있지 않은지도 다시 봅니다.

실험에서는 약 **12~16 GPa**에서 바뀝니다. 계산한 값은 얼마입니까?

## 2. 압력에 따른 부피

압력이 커지면 부피가 어떻게 줄어드는지 그립니다. Transition pressure까지는 BCC, 그보다 높은 압력에서는 HCP를 봅니다.

```text
set xlabel "Pressure (GPa)"
set ylabel "Volume (A^3/atom)"
set xrange [0:60]
plot "EOS_BCC_FM.dat" u 2:($2<15 ? $1 : 1/0) w l lw 2 t "FM BCC", \
     "EOS_HCP_NM.dat" u 2:($2>10 ? $1 : 1/0) w l lw 2 t "NM HCP"
```

`15`와 `10`은 자신이 구한 transition pressure에 맞춰 고칩니다.

```{figure} ../_static/fe_pv.png
:alt: Fe의 압력에 따른 부피. FM BCC 곡선은 0에서 약 11 GPa까지, NM HCP 곡선은 약 13에서 57 GPa까지 그려져 있고, 그 사이에서 부피가 크게 줄어든다. 압력 0에서 실험 부피는 BCC 계산값보다 크다.
:width: 85%

Fe의 압력에 따른 부피. 선은 학생이 계산한 예시이고, 점은 실험에서 얻은 BCC의 $V_0$입니다.
```

### 실험과 겹쳐 보기

[Pourovskii 등의 논문](https://arxiv.org/abs/1312.3654)(Phys. Rev. B **90**, 155120)의 그림 1(b)에 실험 데이터가 있습니다. [WebPlotDigitizer](https://automeris.io/)를 쓰면 논문 그림의 점을 숫자로 읽을 수 있습니다. 읽은 값을 자신의 그래프에 겹쳐 그려 보세요.

:::{tip}
논문의 부피 단위는 a.u.³입니다. 1 a.u.³ = 0.14818 Å³을 곱해 맞춥니다. 다른 사람의 데이터를 쓸 때는 어느 논문에서 가져왔는지 반드시 적습니다.
:::

## 3. DFT의 부피가 실험보다 작다

아래는 같은 논문의 Table I에 있는 값을 Å³로 바꾼 것입니다. 자신이 구한 값도 함께 적어 보세요.

| | GGA | DFT+DMFT | 실험 | 내 계산 |
|---|---:|---:|---:|---|
| FM BCC의 $V_0$ (Å³/atom) | 11.34 | 11.62 | 11.69 | |
| HCP의 $V_0$ (Å³/atom) | 10.21 | 10.88 | 11.17 | |
| FM BCC의 $B$ (GPa) | 187 | 168 | 172 | |
| HCP의 $B$ (GPa) | 288 | 191 | 165 | |

GGA의 부피는 실험보다 작습니다. BCC는 약 3%, HCP는 약 9%나 작습니다. HCP의 bulk modulus는 70% 넘게 큽니다. 즉 GGA는 Fe를 실제보다 **작고 단단하게** 계산합니다.

### 왜 그럴까?

Fe의 3d 전자는 원자 가까이에 모여 있어 서로 강하게 밀어냅니다. 그래서 한 전자의 움직임이 다른 전자의 움직임에 크게 영향을 줍니다. 이것을 **electronic correlation**이라고 합니다. LDA나 GGA는 이 효과를 평균적으로만 다루기 때문에 **제대로 기술하지 못합니다.**

Correlation이 강하면 전자가 원자 사이를 자유롭게 오가기 어려워져 결합이 약해집니다. 결합이 약해지면 부피는 커지고 더 쉽게 눌립니다. GGA에는 이 효과가 부족해 결합이 너무 강하고, 부피가 작게 나옵니다.

**DFT+DMFT**(dynamical mean-field theory)는 3d 전자처럼 correlation이 강한 전자를 따로 떼어 더 정확하게 다루는 방법입니다. 위의 표에서 DFT+DMFT의 부피와 bulk modulus는 GGA보다 실험에 훨씬 가깝습니다. 특히 HCP에서 차이가 큽니다. 대신 계산이 훨씬 무겁고, 전자 사이의 반발을 나타내는 값(U, J)을 정해 주어야 합니다.

:::{important}
**DFT의 한계를 항상 주의하세요.** 계산이 잘 수렴했다는 것은 "정한 근사 안에서 답을 구했다"는 뜻이지, "실험과 맞는다"는 뜻이 아닙니다. ENCUT와 k-point를 아무리 늘려도 functional의 한계는 사라지지 않습니다.

d 전자나 f 전자가 있는 물질을 계산할 때는 correlation이 중요한지 먼저 생각하고, 결과를 꼭 실험이나 다른 계산과 비교하세요.
:::

:::{note}
어긋나는 방향은 물질마다 다릅니다. [3장의 Si](../week3/eos.md)에서는 PBE의 부피가 실험보다 **컸습니다**. "DFT는 부피를 항상 크게(또는 작게) 계산한다"고 외우지 말고, 그때그때 비교해서 확인합니다.
:::

### 생각해 봅시다

1. BCC와 HCP 중 어느 쪽에서 GGA의 오차가 더 큽니까? 두 구조의 오차가 다르면 transition pressure에는 어떤 영향이 있을까요?
2. GGA로 구한 transition pressure가 실험과 비슷하게 나왔다면, GGA가 Fe를 잘 기술한다고 말해도 될까요?
3. DFT의 부피가 작다고 해서 실험의 lattice constant를 넣고 계산하면 문제가 해결될까요?

## 다음 단계

[8장](../week8/afm.md)에서는 correlation이 더 강한 MnO를 다룹니다. DFT로는 band gap이 너무 작게 나오는 것을 확인하고, 간단히 보완하는 방법인 DFT+U를 배웁니다.

## 과제

1. FM BCC에서 NM HCP로 바뀌는 압력을 구해 실험과 비교하세요.
2. P-V curve를 그리고 실험 데이터를 겹쳐 그리세요. 20 GPa와 50 GPa에서 HCP의 부피는 실험보다 몇 % 작습니까?
3. 3번 표의 "내 계산"을 채우고, "생각해 봅시다"에 대한 답을 적으세요.
4. 앞 페이지에서 구한 HCP의 c/a를 같은 논문의 그림 1(c)와 비교하세요. GGA, DFT+DMFT, 실험은 각각 어떻게 다릅니까?
