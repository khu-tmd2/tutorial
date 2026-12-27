# Structure Relaxation

**목표**: 원자 위치와 셀 모양을 VASP가 스스로 찾게 하고, 결과가 믿을 만한지 확인합니다.

**준비물**: Week 1의 Si conventional cell 입력 파일, Week 3에서 쓴 Si II의 입력 파일

## Relaxation이란

지금까지는 우리가 정해 준 구조에서 전자만 계산했습니다. **Structure relaxation**은 원자와 셀을 조금씩 움직여 energy가 가장 낮은 구조를 찾는 계산입니다. VASP는 다음을 되풀이합니다.

1. 지금 구조에서 SCF 계산을 합니다. (**electronic step**)
2. 원자에 걸리는 힘(force)과 셀에 걸리는 stress를 구합니다.
3. 힘과 stress가 줄어드는 쪽으로 구조를 바꿉니다. (**ionic step**)
4. 힘이 기준보다 작아지면 멈춥니다.

## 1. INCAR

Week 1의 `INCAR`에 아래 태그를 더합니다. `EDIFF`는 이미 있으므로 값을 고칩니다.

```text
EDIFF  = 1E-6        # 힘을 정확히 구하기 위해 더 작게
IBRION = 2           # relaxation 방법 (conjugate gradient)
NSW    = 100         # ionic step의 최대 횟수
POTIM  = 0.5         # 한 번에 움직이는 정도
ISIF   = 2           # 무엇을 움직일지 (아래 표)
EDIFFG = -0.01       # 멈추는 기준 (eV/Å)
```

`EDIFFG`가 **음수**이면 모든 원자에 걸리는 힘이 그 크기보다 작아질 때 멈춥니다. 양수이면 energy의 변화를 기준으로 합니다.

`ISIF`는 무엇을 움직일지 정합니다. 자주 쓰는 것은 세 가지입니다.

| `ISIF` | 원자 위치 | 셀 모양 | 셀 부피 | 쓰는 곳 |
|---|:---:|:---:|:---:|---|
| `2` | O | X | X | 셀은 그대로 두고 원자만 움직일 때 |
| `3` | O | O | O | 압력이 0일 때의 구조를 찾을 때 |
| `4` | O | O | X | 부피를 고정하고 나머지를 찾을 때 (EOS) |

`ISMEAR`는 물질에 따라 고릅니다.

| 물질 | Relaxation | 마지막 SCF |
|---|---|---|
| 금속 (Si II, Si VII) | `ISMEAR = 1`, `SIGMA = 0.2` | `ISMEAR = -5` |
| 반도체, 절연체 (Si I) | `ISMEAR = -5` | `ISMEAR = -5` |
| 아직 모를 때 | `ISMEAR = 0`, `SIGMA = 0.05` | 금속인지 확인한 뒤 결정 |

금속에서는 `ISMEAR = -5`로 구한 힘과 stress가 정확하지 않으므로 relaxation에 쓰지 않습니다.

## 2. 연습 1: 옮긴 원자가 돌아올까?

Si I의 원자 하나를 일부러 옮겨 놓고 relaxation을 합니다. 새 폴더에 Week 1의 입력 파일을 복사한 뒤 `POSCAR`에서 **원자 하나의 x 좌표에만 0.02를 더합니다**. 예를 들면 다음과 같습니다.

```text
  0.2500000000  0.2500000000  0.2500000000     # 원래
  0.2700000000  0.2500000000  0.2500000000     # 고친 것
```

거리로는 0.02 × 5.44 ≈ 0.11 Å입니다. `ISIF = 2`로 계산을 제출합니다.

### 결과 확인하기

먼저 relaxation이 끝났는지 봅니다. 아래 문구가 나와야 합니다.

```bash
grep "reached required accuracy" OUTCAR
```

나오지 않았다면 `NSW`번을 다 쓰고 멈춘 것일 수 있습니다. `CONTCAR`를 `POSCAR`로 복사해 이어서 계산합니다.

Ionic step마다 energy가 어떻게 변했는지 봅니다. 한 줄이 ionic step 하나입니다.

```bash
grep F= OSZICAR
```

마지막 구조는 **`CONTCAR`**에 있습니다. 형식은 `POSCAR`와 같습니다.

```bash
diff POSCAR CONTCAR
```

원자에 걸리는 힘은 `OUTCAR`의 `TOTAL-FORCE`에 있습니다. 오른쪽 세 열이 x, y, z 방향의 힘(eV/Å)입니다. 처음과 마지막을 비교해 보세요.

```bash
grep -A 9 "TOTAL-FORCE" OUTCAR
```

### 생각해 봅시다

1. `CONTCAR`의 좌표가 처음의 0.25로 정확히 돌아왔습니까? 다르다면 다른 원자들의 좌표도 함께 보세요. 구조를 비교할 때 좌표를 봐야 할까요, 원자 사이의 거리를 봐야 할까요?
2. VESTA로 `CONTCAR`를 열어 Si–Si 거리를 재 보세요. 완전한 diamond 구조라면 $\sqrt{3}a/4$입니다.
3. 원자를 옮기지 **않은** `POSCAR`로 relaxation을 하면 몇 번 만에 끝날까요? 그 이유는 무엇입니까?

## 3. 연습 2: 셀 모양이 돌아올까?

이번에는 Si II의 셀을 일부러 틀리게 만듭니다. 부피는 그대로 두고 **c/a만 5% 크게** 합니다. c를 1.05배로 늘리고, a와 b는 $1/\sqrt{1.05}$ = 0.9759배로 줄이면 부피가 변하지 않습니다.

```bash
cp POSCAR POSCAR_orig
awk 'NR>=3 && NR<=5 {printf "%16.10f%16.10f%16.10f\n", $1*0.9759, $2*0.9759, $3*1.05; next} {print}' POSCAR_orig > POSCAR
```

:::{important}
이 명령은 c축이 z 방향이고 원자 좌표가 `Direct`일 때만 맞습니다. `POSCAR` 3~5번 줄이 `a 0 0`, `0 a 0`, `0 0 c`의 꼴인지 먼저 확인하세요. 다르면 Materials Project에서 conventional cell로 다시 받습니다.
:::

`INCAR`에서 `ISIF = 4`, `ISMEAR = 1`, `SIGMA = 0.2`로 바꾸고 계산합니다. 끝나면 셀의 길이를 비교합니다. 앞의 세 숫자가 a, b, c(Å)입니다.

```bash
grep -A 1 "length of vectors" OUTCAR | head -2     # 처음
grep -A 1 "length of vectors" OUTCAR | tail -1     # 마지막
```

`POSCAR_orig`의 c/a와 비교해 보세요. 얼마나 가까이 돌아왔습니까? 부피는 정말 그대로입니까?

```bash
grep "volume of cell" OUTCAR
```

## 4. 마지막에는 SCF를 한 번 더

Relaxation이 끝나면 `CONTCAR`로 SCF 계산을 새로 합니다. **Energy와 DOS는 이 계산의 값을 씁니다.**

```bash
mkdir scf
cp CONTCAR scf/POSCAR
cp INCAR KPOINTS POTCAR vjob scf/
```

`scf` 폴더의 `INCAR`에서는 `IBRION`, `NSW`, `POTIM`, `ISIF`, `EDIFFG` 줄을 지우고 `ISMEAR = -5`로 바꿉니다.

이렇게 하는 이유는 두 가지입니다.

- 셀이 변하는 동안 VASP는 **처음 셀에서 정한 plane wave**를 계속 씁니다. 셀이 많이 변했다면 마지막 셀에는 맞지 않습니다.
- Relaxation에 알맞은 `ISMEAR`와 정확한 energy에 알맞은 `ISMEAR`가 다릅니다.

:::{tip}
`ISIF = 3`처럼 부피까지 변하는 계산은 `ENCUT`가 작으면 부피가 틀리게 나옵니다. [ENCUT](../week1/kpoints.md)를 넉넉히 잡고, `CONTCAR`를 `POSCAR`로 복사해 한 번 더 relaxation을 했을 때 구조가 더 변하지 않는지 확인하세요.
:::

## 주의: relaxation은 대칭을 바꾸지 않는다

VASP는 처음 구조의 대칭을 지키면서 움직입니다. 그래서 힘이 대칭 때문에 0인 원자는 더 안정한 자리가 있어도 움직이지 않습니다. **"Relaxation이 끝났다"는 말이 "가장 안정한 구조를 찾았다"는 뜻은 아닙니다.** Si I을 아무리 relaxation해도 Si II가 되지 않는 것처럼, 처음에 준 구조에서 가까운 곳만 찾습니다.

## 다음 단계

[셀 모양까지 relax한 EOS](eos.md)에서 Week 3의 계산을 다시 하고 비교합니다.

## 과제

1. 연습 1에서 ionic step에 따른 energy를 그래프로 그리세요.
2. 연습 2의 처음과 마지막 c/a, energy를 표로 정리하세요. c/a가 5% 틀렸을 때 energy는 원자당 몇 meV 높았습니까?
3. 두 연습의 "생각해 봅시다"와 질문에 대한 답을 적으세요.
