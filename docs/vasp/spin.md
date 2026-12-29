# Spin-Polarized 계산 (FM, AFM)

**목표**: `ISPIN`과 `MAGMOM`으로 ferromagnetic(FM)과 antiferromagnetic(AFM) 계산을 설정하고, 결과의 moment를 확인합니다.

**먼저 볼 것**: [6장 NM과 FM](../week6/spin.md)(BCC Fe), [8장 AFM](../week8/afm.md)(MnO)

## 1. 태그

| 태그 | 설명 |
|---|---|
| `ISPIN` | `1`이면 up과 dn을 구분하지 않습니다(NM). `2`이면 따로 계산합니다. |
| `MAGMOM` | 계산을 **시작할 때** 원자마다 주는 moment($\mu_B$). `POSCAR`의 원자 순서대로 적습니다. 음수는 dn 방향입니다. |

`MAGMOM`에서 같은 값이 이어지면 `개수*값`으로 줄여 씁니다. `MAGMOM = 2*5 2*0`은 `5 5 0 0`과 같습니다.

:::{tip}
`MAGMOM`은 예상하는 moment보다 **조금 크게** 줍니다. 너무 작으면 moment가 0으로 수렴해 NM 결과가 나올 수 있습니다.
:::

## 2. FM 예시: BCC Fe (원자 2개)

```text
ISPIN  = 2
MAGMOM = 2*3.0       # Fe, Fe
```

## 3. AFM 예시: MnO (Mn 2개, O 2개)

AFM은 원자마다 방향이 다르므로 **한 원자씩** 적습니다.

```text
ISPIN  = 2
MAGMOM = 5.0 -5.0 0.0 0.0    # Mn(up), Mn(dn), O, O
```

같은 원소라도 방향이 다르면 셀 안에서 서로 다른 원자입니다. 그래서 AFM을 만들 수 있는 셀이 필요합니다. 셀을 고르는 방법은 [8장](../week8/afm.md)에 있습니다.

## 4. 결과 확인

| 무엇 | 어디서 |
|---|---|
| 셀 전체의 moment | `OSZICAR` 마지막 줄의 `mag=` |
| 원자별, orbital별 moment | `OUTCAR`의 `magnetization (x)` 표 |
| Spin별 DOS | VASPKIT `11` → `111` (up과 dn이 따로 나옴) |

```bash
tail -1 OSZICAR
less OUTCAR          # less 안에서 /magnetization 으로 찾기. 마지막 것이 최종 값입니다.
```

:::{important}
- 자성 계산은 수렴이 느리고 불안정할 수 있습니다. `EDIFF`를 작게(예: `1E-6` 이하) 잡고, `OSZICAR`에서 수렴했는지 꼭 확인합니다.
- NM, FM, AFM의 energy를 비교할 때는 `ENCUT`, k-mesh, `POTCAR`를 모두 같게 둡니다.
- FM으로 시작했는데 `mag=`이 0에 가깝다면, 그 조건에서는 NM이 된 것입니다. [7장](../week7/eos.md)에서 본 경우입니다.
:::

### 생각해 봅시다

1. AFM의 `mag=`은 얼마가 나와야 합니까? 원자별 moment는요?
2. `MAGMOM`을 모두 0으로 두고 `ISPIN = 2`로 계산하면 어떤 결과가 나올까요?
