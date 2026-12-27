# SCF 계산과 결과 확인

**목표**: Si 계산을 처음으로 한 번 돌려 봅니다. 계산이 잘 끝났는지 확인하고 total energy를 읽습니다.

**준비물**: [입력 파일](inputs.md)의 7번에서 만든 Si 폴더(`POSCAR`, `POTCAR`, `KPOINTS`, `INCAR`, `vjob`)

## SCF 계산이란

전자가 느끼는 potential은 전자들의 분포(charge density)로 정해지고, 그 분포는 다시 potential로 정해집니다. 서로 물려 있어서 한 번에 풀 수 없으므로 다음과 같이 반복합니다.

1. Charge density를 짐작합니다. `ICHARG = 2`이면 원자들의 charge density를 더한 것에서 시작합니다.
2. 그 charge density로 potential을 만들고, Kohn-Sham 방정식을 풀어 새 charge density와 energy를 얻습니다.
3. Energy 변화가 `EDIFF`보다 작아질 때까지 2번을 반복합니다.

이것을 **self-consistent field(SCF)** 계산이라 하고, 반복 한 번을 **electronic step**이라고 합니다.

## 1. 계산 제출하기

Si 폴더에서 제출합니다.

```bash
ls                # 파일 5개가 모두 있는지 확인
qsub vjob         # 제출
qstat             # 상태 확인
```

`qstat`의 `state`에 나오는 글자의 뜻은 다음과 같습니다.

| state | 뜻 |
|---|---|
| `qw` | 차례를 기다리는 중 |
| `r` | 계산하는 중 |
| `Eqw` | 오류가 나서 시작하지 못함 |

목록에서 사라지면 계산이 끝난 것입니다. 잘못 제출했다면 `qdel` 뒤에 job 번호를 적어 취소합니다.

:::{note}
목록에서 사라졌다고 해서 계산이 **잘** 끝났다는 뜻은 아닙니다. 오류로 멈춰도 목록에서 사라집니다. 그래서 3번의 확인이 필요합니다.
:::

## 2. 출력 파일

계산이 끝나면 폴더에 여러 파일이 생깁니다. 지금은 `OSZICAR`와 `OUTCAR`만 보면 됩니다.

| 파일 | 담고 있는 것 |
|---|---|
| `OSZICAR` | Electronic step마다의 energy. 수렴 과정을 볼 때 씁니다. |
| `OUTCAR` | 계산의 자세한 기록. Total energy, Fermi energy, 계산 시간 등 |
| `CHGCAR` | 수렴한 charge density. Band 계산에 씁니다(Week 2). |
| `DOSCAR` | Density of states |
| `EIGENVAL` | 각 k-point에서 band의 energy |
| `IBZKPT` | 계산에 쓰인 k-point와 weight |

## 3. 계산이 잘 끝났는지 확인하기

### 수렴했는가

`OSZICAR`를 열면 step마다 energy(`E`)와 이전 step과의 차이(`dE`)가 나옵니다. 아래는 4 4 4 계산의 처음과 끝부분입니다.

```bash
cat OSZICAR
```

```text
       N       E                     dE             d eps       ncg     rms          rms(c)
DAV:   1     0.650610222298E+02    0.65061E+02   -0.11695E+04   480   0.105E+03
...
DAV:  10    -0.433679783191E+02   -0.21314E-03   -0.45054E-04   552   0.977E-02    0.454E-02
DAV:  11    -0.433679789916E+02   -0.67252E-06   -0.82175E-06   440   0.149E-02
   1 F= -.43367979E+02 E0= -.43367979E+02  d E =0.000000E+00
```

- `DAV` 옆의 숫자가 electronic step입니다. 이 계산은 11번 만에 끝났습니다.
- 마지막 `dE`의 크기(6.7×10⁻⁷ eV)가 `EDIFF`(10⁻⁵ eV)보다 작으므로 수렴했습니다.
- 마지막 줄의 `F`가 최종 total energy입니다. `-.43367979E+02`는 -43.367979라는 뜻입니다.

`OUTCAR`에서도 확인할 수 있습니다. 아래 명령에서 한 줄이 나오면 수렴한 것입니다.

```bash
grep "EDIFF is reached" OUTCAR
```

:::{warning}
Electronic step의 최대 횟수는 `NELM`으로 정하며, 적지 않으면 60입니다. 60번을 다 쓰고도 수렴하지 못하면 계산은 끝나지만 그 energy는 **쓸 수 없습니다**. 숫자가 나왔다고 바로 믿지 말고 수렴부터 확인하세요.
:::

### 끝까지 실행됐는가

정상으로 끝난 `OUTCAR`의 끝에는 계산 시간이 적혀 있습니다.

```bash
grep "Elapsed time" OUTCAR
```

아무것도 나오지 않으면 도중에 멈춘 것입니다. 폴더에 생긴 `Si.o`, `Si.e`로 시작하는 파일(job 이름 뒤에 job 번호가 붙음)에서 오류 메시지를 찾아보세요.

## 4. Total energy 읽기

```bash
grep TOTEN OUTCAR
```

Electronic step마다 한 줄씩 나옵니다. **맨 마지막 값**이 수렴한 total energy입니다. 마지막 줄만 보려면 다음과 같이 합니다.

```bash
grep TOTEN OUTCAR | tail -1
```

4 4 4 mesh에서는 약 **-43.36798 eV**입니다. `OSZICAR`의 `F`와 같은 값인지 확인해 보세요.

이 값은 셀 전체의 energy입니다. 크기가 다른 셀과 비교하려면 원자 수로 나눕니다.

$$
\frac{-43.36798\ \mathrm{eV}}{8\ \mathrm{atoms}} = -5.42100\ \mathrm{eV/atom}
$$

:::{important}
Total energy는 값 하나만으로는 의미가 거의 없습니다. 기준이 `POTCAR`에 따라 정해지기 때문입니다. 의미가 있는 것은 **같은 조건으로 계산한 energy의 차이**입니다. 비교할 계산끼리는 `POTCAR`, `ENCUT`, `GGA` 등을 똑같이 맞춥니다.
:::

## 5. Fermi energy 읽기

```bash
grep E-fermi OUTCAR
```

DOS나 band를 그릴 때 이 값을 energy의 0으로 잡는 경우가 많습니다. Week 1의 DOS와 Week 2의 band에서 사용합니다.

## 다음 단계

4 4 4 mesh에서 energy를 얻었지만, k-point가 충분한지는 아직 모릅니다. [K-point 수렴 테스트](kpoints.md)에서 확인합니다.

## 과제

1. Si 계산을 직접 돌리고 total energy를 eV/cell과 eV/atom으로 적으세요. 위의 값과 비교해 보세요.
2. `OSZICAR`에서 electronic step이 몇 번이었는지, 마지막 `dE`가 얼마인지 적으세요. `EDIFF`와 비교해 수렴했는지 판단하세요.
