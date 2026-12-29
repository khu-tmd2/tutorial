# Ab Initio Molecular Dynamics (AIMD)

**목표**: 정해진 온도에서 원자가 움직이는 모습을 VASP로 계산하고, 온도와 energy가 안정되었는지 확인합니다.

**참고**: [VASP MD tutorial](https://www.vasp.at/tutorials/latest/md/part1/)

## AIMD란

Relaxation은 energy가 가장 낮은 구조를 찾습니다. **AIMD**는 매 순간 DFT로 힘을 구하고, 그 힘으로 원자를 뉴턴 방정식에 따라 움직입니다. 그래서 온도가 있을 때의 원자 움직임, 녹는 과정, 이온의 확산 등을 볼 수 있습니다.

Step 하나마다 SCF를 하므로 계산이 매우 무겁습니다. 다른 계산보다 정확도 설정을 조금 낮춰 많은 step을 돌리는 것이 보통입니다.

## 1. 구조 준비

먼저 [relaxation](../week4/relaxation.md)으로 구조를 정합니다. 원자가 충분히 움직일 수 있도록, 셀은 보통 원자 수십 개 이상인 supercell을 씁니다.

## 2. INCAR

NVT ensemble(원자 수, 부피, 온도 고정)의 예입니다.

```text
IBRION = 0           # MD
NSW    = 5000        # MD step 수
POTIM  = 2.0         # step 하나의 시간 (fs)
ISIF   = 2           # 셀은 고정
ISYM   = 0           # 원자가 움직이면 대칭이 깨지므로 끔

MDALGO = 2           # Nosé-Hoover thermostat
SMASS  = 1.0         # thermostat의 세기 (Nosé mass)
TEBEG  = 1000        # 시작 온도 (K)
TEEND  = 1000        # 끝 온도 (K)

ISMEAR = 0
SIGMA  = 0.1
PREC   = Normal
EDIFF  = 1E-5
LREAL  = Auto        # 큰 셀에서 빠르게
ALGO   = Fast
NBLOCK = 1           # 몇 step마다 XDATCAR에 구조를 쓸지
LWAVE  = .FALSE.
LCHARG = .FALSE.
```

| 태그 | 설명 |
|---|---|
| `NSW`, `POTIM` | 전체 시간 = `POTIM` × `NSW`. 위의 예는 2 fs × 5000 = 10 ps입니다. |
| `POTIM` | 가벼운 원자(특히 H)가 있으면 0.5~1 fs로 줄입니다. 너무 크면 energy가 보존되지 않습니다. |
| `MDALGO` | 온도를 맞추는 방법(thermostat). `2`는 Nosé-Hoover로 `SMASS`와 함께 씁니다. |
| `TEBEG`, `TEEND` | 두 값이 같으면 일정한 온도, 다르면 온도를 서서히 바꿉니다. |
| `ISIF` | `2`는 셀 고정(NVT)입니다. 압력을 고정(NpT)하려면 다른 thermostat(`MDALGO = 3`, Langevin)과 `ISIF = 3`이 필요합니다. |

:::{warning}
`MDALGO`, `ISIF`, thermostat 태그의 조합은 정해져 있습니다. 다른 ensemble을 쓰려면 [VASP wiki의 MDALGO](https://www.vasp.at/wiki/index.php/MDALGO) 표를 먼저 확인하세요.
:::

## 3. 결과 확인

`OSZICAR`에는 step마다 한 줄씩 온도(`T=`)와 energy(`E=`)가 적힙니다.

```bash
grep "T=" OSZICAR | tail -3
```

```text
   1 T=  1000. E= -.12345E+03 F= ... E0= ... EK= ... SP= ... SK= ...
```

| 항목 | 뜻 |
|---|---|
| `T=` | 그 step의 온도 (K) |
| `E=` | 전체 energy (원자의 운동 energy + thermostat 포함). NVT에서는 거의 일정해야 합니다. |
| `F=` | 원자들의 potential energy |
| `EK=` | 원자의 운동 energy |

`vi`로 `md.dat`를 만들어 step, T, F를 적거나, `OSZICAR`를 직접 gnuplot에 넣어 시간에 따른 온도와 energy를 그립니다.

```text
plot "< grep 'T=' OSZICAR" u 1:3 w l t "T (K)"
```

구조는 `XDATCAR`에 `NBLOCK` step마다 쌓입니다. VESTA나 OVITO로 열면 원자의 움직임을 볼 수 있습니다.

:::{important}
**처음 일부는 버립니다.** 시작 직후에는 온도와 energy가 크게 출렁입니다. 그래프에서 값이 일정한 범위 안에서 오르내리기 시작한 뒤(평형)부터만 분석에 씁니다.
:::

### 생각해 봅시다

1. 온도 그래프가 `TEBEG` 근처에서 오르내리는데, 그 폭은 원자 수가 많아지면 커질까요, 작아질까요?
2. `POTIM`을 10 fs로 크게 하면 무슨 일이 생길까요?
