# COHP (LOBSTER)

**목표**: 두 원자 사이의 결합이 bonding인지 antibonding인지 에너지별로 봅니다.

**필요한 것**: VASP, [LOBSTER](http://www.cohp.de/). 자세한 내용은 LOBSTER User Guide를 참고합니다.

## COHP란

DOS는 어느 에너지에 상태가 얼마나 있는지 알려 줍니다. **COHP**(Crystal Orbital Hamilton Population)는 DOS를 두 원자 사이의 결합으로 나누어, 각 에너지의 상태가 그 결합을 강하게 하는지(bonding) 약하게 하는지(antibonding) 알려 줍니다.

보통 $-\text{COHP}$를 그립니다. 그러면 **양수가 bonding, 음수가 antibonding**입니다.

## 1. LOBSTER 준비

LOBSTER 홈페이지에서 프로그램을 받아 `~/bin`에 `lobster`라는 이름으로 두고 실행 권한을 줍니다.

```bash
chmod +x ~/bin/lobster
```

## 2. VASP 계산

1. 구조를 [relaxation](../week4/relaxation.md)합니다.
2. Relax된 구조로 SCF를 계산합니다. LOBSTER를 위해 다음을 꼭 넣습니다.

```text
ISYM   = 0           ! 대칭을 끈다
LWAVE  = .TRUE.      ! LOBSTER가 WAVECAR를 읽는다
NBANDS = (넉넉히)    ! 기본값보다 크게
NSW    = 0
```

`NBANDS`는 LOBSTER가 쓰는 basis function의 수보다 커야 합니다. 부족하면 LOBSTER가 실행 중에 알려 줍니다.

## 3. `lobsterin` 만들기

같은 폴더에 `lobsterin`을 만듭니다. [1장](../week1/inputs.md)의 Si에서 이웃한 두 원자 사이의 COHP를 보는 예입니다.

```text
COHPStartEnergy -15
COHPEndEnergy    5
includeOrbitals s p
cohpBetween atom 1 atom (이웃 원자 번호)
```

- `COHPStartEnergy`, `COHPEndEnergy`: COHP를 계산할 에너지 범위(eV, Fermi level 기준)
- `cohpBetween atom i atom j`: POSCAR에서 i번째와 j번째 원자 사이의 COHP. 여러 줄을 쓰면 여러 쌍을 계산합니다.

### 생각해 봅시다

1. 1번 원자와 가장 가까운 원자는 몇 번일까요? VESTA에서 원자를 클릭해 번호와 거리를 확인해 보세요.
2. 서로 멀리 떨어진 두 원자의 COHP는 어떻게 나올까요?

## 4. 실행과 그리기

```bash
~/bin/lobster
```

`COHPCAR.lobster`가 생깁니다. 파일을 열어 구조를 먼저 살펴봅니다.

- 맨 위 몇 줄은 header입니다. 계산한 원자 쌍의 목록이 여기에 있습니다.
- 그 아래가 data입니다. 첫 열은 에너지, 둘째 열은 모든 쌍의 평균 pCOHP, 셋째 열은 그 적분값이고, 그 뒤로 쌍마다 pCOHP와 적분값이 두 열씩 이어집니다.

Header가 몇 줄인지 직접 세어 보고, gnuplot에서 `every ::N`으로 그 줄들을 건너뜁니다.

```text
set xlabel "Energy (eV)"
set ylabel "-COHP"
set xzeroaxis
plot "COHPCAR.lobster" every ::N using 1:(-$2) with lines title "average"
```

### 생각해 봅시다

1. `using 1:(-$2)`에서 왜 마이너스를 붙였을까요?
2. Fermi level(에너지 0) 아래에 antibonding 상태가 많이 차 있으면, 그 결합에 대해 무엇을 말할 수 있을까요?
3. `ICOHPLIST.lobster`에는 적분한 COHP(ICOHP)가 있습니다. 결합의 세기를 비교할 때 이 값을 어떻게 쓸 수 있을까요?
