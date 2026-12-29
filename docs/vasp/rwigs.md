# RWIGS와 Pseudo Atom

**목표**: PDOS를 원자별로 나눌 때 쓰는 구의 반지름(`RWIGS`)을 이해하고, 원자가 없는 곳의 전자를 보기 위해 pseudo atom을 넣는 방법을 배웁니다.

## 1. RWIGS란

PDOS는 전체 전자를 원자별, orbital별로 나눈 것입니다. 이때 VASP는 원자 핵을 중심으로 가상의 구를 그리고, 그 안의 전자를 그 원자의 것으로 셉니다. 이 구의 반지름이 **Wigner-Seitz radius**, `RWIGS`입니다(단위 Å).

`RWIGS`를 쓸지는 `LORBIT`에 따라 다릅니다.

| `LORBIT` | `RWIGS` |
|---|---|
| `0`, `1`, `2` | 필요하다. 원소마다 직접 적는다 |
| `10`, `11`, `12` | 무시한다. POTCAR의 PAW projector를 쓴다 |

이 튜토리얼에서 PDOS에 쓴 `LORBIT = 11`은 `RWIGS`를 무시합니다. 원소 종류가 Fe, O 두 개일 때 `RWIGS`를 직접 쓰려면 POSCAR의 원소 순서대로 값을 적습니다.

```text
LORBIT = 1
RWIGS  = (Fe의 반지름) (O의 반지름)
```

기본값은 POTCAR에 적혀 있습니다. `grep RWIGS POTCAR`로 찾아보세요.

### 생각해 봅시다

1. `RWIGS`를 크게 하면 이웃 원자의 구와 겹칠 수 있습니다. 그러면 원자별 PDOS를 모두 더한 값은 total DOS와 어떻게 달라질까요?
2. 반대로 작게 하면, 구 밖에 남는 전자는 어디에도 세지지 않습니다. 원자별 전자 수를 비교할 때 이것이 왜 문제일까요?

## 2. Pseudo atom

어떤 물질에서는 전자가 원자 핵에서 멀리, 원자 사이의 빈 공간에 모여 있습니다(예: electride의 interstitial 전자). 이런 전자는 어느 원자의 구에도 들어가지 않아서 PDOS에 나타나지 않습니다.

이때 전자가 모인 곳에 가짜 원자, 곧 **pseudo atom**을 넣어, 그 공간에도 구를 만들어 줍니다.

1. [Charge density 그림](charge.md)이나 ELF로 전자가 모인 위치를 찾습니다.
2. POSCAR에서 그 위치에 원자를 하나 추가합니다. 원소 이름은 `X`나 `E`처럼 아무것이나 써도 됩니다.
3. POTCAR에 그 자리에 해당하는 **전자가 없는 POTCAR**(empty sphere)를 추가합니다. 원소 순서는 POSCAR와 같아야 합니다.
4. 계산합니다. 넣은 pseudo atom의 PDOS가 그 공간의 전자를 나타냅니다.

:::{warning}
Pseudo atom의 POTCAR에 전자가 있으면 계의 전자 수가 바뀌어 다른 물질을 계산하게 됩니다. 계산 후 `OUTCAR`의 `NELECT`가 원래 계산과 같은지 꼭 확인하세요. 어떤 empty POTCAR를 쓸지는 선배에게 물어보세요.
:::

Pseudo atom의 구가 너무 작아 PDOS가 잘 보이지 않으면 `LORBIT = 1`과 `RWIGS`로 반지름을 넓혀 계산합니다.

### 생각해 봅시다

1. Pseudo atom을 넣기 전과 후의 total energy는 같아야 할까요?
2. Pseudo atom을 원자에 너무 가까이 두면 어떤 문제가 생길까요?
