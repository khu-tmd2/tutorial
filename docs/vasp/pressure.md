# 압력을 주고 Relaxation하기

**목표**: `PSTRESS`로 원하는 압력에서 구조를 relax하고, 그때의 enthalpy를 읽습니다.

**먼저 볼 것**: [4장 Structure relaxation](../week4/relaxation.md)

## 1. 태그

[Relaxation](../week4/relaxation.md)의 `INCAR`에 한 줄을 더합니다.

```text
ISIF    = 3          # 부피까지 바꿔야 압력에 맞출 수 있음
PSTRESS = 100        # 외부 압력 (kB)
```

:::{important}
**`PSTRESS`의 단위는 kB(kilobar)입니다. GPa가 아닙니다.** 1 GPa = 10 kB이므로 10 GPa를 주려면 `PSTRESS = 100`입니다.
:::

`PSTRESS`는 셀이 줄어들거나 늘어나야 효과가 있으므로 `ISIF = 3`과 함께 씁니다. 부피가 바뀌는 계산이므로 `ENCUT`도 넉넉히 잡습니다([4장](../week4/relaxation.md)).

## 2. 결과 읽기

`PSTRESS`를 주면 `OUTCAR`에 enthalpy가 함께 나옵니다.

```bash
grep "enthalpy is" OUTCAR | tail -1
```

Enthalpy는 $H = E + PV$입니다. 같은 압력에서 두 구조 중 **enthalpy가 낮은 쪽**이 안정합니다.

## 3. EOS와 무엇이 다를까

[3장](../week3/eos.md)에서는 부피를 바꿔 가며 계산한 뒤 fitting으로 압력과 enthalpy를 구했습니다. `PSTRESS`는 반대로 **압력을 정하고 구조를 찾습니다.**

| | EOS (3장) | `PSTRESS` |
|---|---|---|
| 정하는 것 | 부피 | 압력 |
| 한 번에 얻는 것 | 여러 부피의 energy → fitting | 그 압력에서의 구조와 enthalpy |
| 좋은 경우 | 넓은 압력 범위를 한꺼번에 볼 때 | 특정 압력에서의 구조가 궁금할 때 |

### 생각해 봅시다

1. 3장에서 구한 Si I의 EOS로 10 GPa에서의 부피를 읽어 보세요. 같은 Si I을 `PSTRESS = 100`으로 relax하면 부피가 비슷하게 나올까요?
2. `PSTRESS`를 주고 `ISIF = 2`로 계산하면 어떻게 될까요?
