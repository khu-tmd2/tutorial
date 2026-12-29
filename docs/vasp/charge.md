# Charge Density와 ELF

**목표**: 전자가 어디에 모여 있는지 그림으로 봅니다. 전체 charge density, 특정 band의 charge density(partial charge), ELF를 VESTA로 그립니다.

**필요한 것**: VASP, VASPKIT, VESTA

## 1. 전체 charge density

### SCF 계산

SCF를 계산할 때 `CHGCAR`가 저장되도록 합니다.

```text
LCHARG = .TRUE.
LWAVE  = .TRUE.
```

`LWAVE`는 뒤의 partial charge 계산에서 `WAVECAR`를 쓰기 때문에 켜 둡니다.

### VESTA로 그리기

VASPKIT `31` → `311`을 실행하면 `CHARGE.vasp`가 생깁니다. 이 파일을 VESTA로 엽니다.

1. **Objects → Properties → Isosurfaces**에서 isosurface level을 조정합니다. 처음에는 낮춰 보세요.
2. 마우스로 드래그해 원자를 모두 선택합니다.
3. **Utilities → 2D Data Display**를 엽니다.
4. **Slice → Calculate the best plane for the selected atoms → OK**를 누르면, 선택한 원자들을 지나는 면의 2D 그림이 나옵니다.
5. **File → Export Raster Image**로 저장합니다.

### 생각해 봅시다

1. Isosurface level을 높이면 그림은 어떻게 변합니까? level의 단위는 무엇일까요?
2. [1장](../week1/inputs.md)의 Si에서 Si–Si 결합 사이에 전자가 모여 있습니까? MnO 같은 ionic 결정과 비교하면 어떻게 다를까요?

## 2. 특정 band의 charge density (partial charge)

전체 charge density 대신, 원하는 band나 에너지 범위에 있는 전자만 볼 수 있습니다. 예를 들어 VBM과 CBM의 전자가 어디에 있는지 보면, 어떤 원자의 어떤 orbital이 gap을 만드는지 알 수 있습니다.

### 계산

1. SCF를 `LWAVE = .TRUE.`로 계산해 `WAVECAR`를 만듭니다.
2. 같은 폴더(또는 `WAVECAR`를 복사한 새 폴더)에서 INCAR에 아래 태그를 넣고 다시 계산합니다. `NBANDS`, k-mesh, 구조는 SCF와 똑같이 둡니다.

```text
ISTART = 1          ! WAVECAR 읽기
LPARD  = .TRUE.     ! partial charge 계산
LSEPB  = .TRUE.     ! band마다 파일을 따로 만들기
LSEPK  = .FALSE.    ! .TRUE.로 하면 k-point마다 따로 만든다
```

어떤 band를 그릴지는 두 방법 중 **하나**로 정합니다.

**에너지 범위로 고르기**

```text
EINT  = -0.5 0.5    ! 에너지 범위 (eV)
NBMOD = -3          ! EINT를 Fermi level 기준으로 읽는다
```

**band 번호로 고르기**

```text
IBAND = 37 38 39    ! 그릴 band 번호
```

특정 k-point만 쓰려면 `KPUSE = 1`처럼 k-point 번호를 적습니다.

3. 계산이 끝나면 `PARCHG`로 시작하는 파일이 생깁니다. `ls PARCHG*`로 이름을 확인하고, VESTA로 바로 엽니다.

### 여러 band 더하기

`LSEPB = .TRUE.`이면 band마다 파일이 따로 생깁니다. 37, 38, 39번 band를 더한 그림을 그리려면:

1. 그중 하나를 VESTA로 엽니다.
2. **Edit → Edit Data → Volumetric Data**에서 나머지 두 파일을 import합니다. 이때 **Add to current data**를 꼭 체크합니다.
3. 합쳐진 data를 저장합니다.

처음부터 합친 파일 하나만 필요하다면 `LSEPB = .FALSE.`로 계산해도 됩니다.

### 생각해 봅시다

1. VBM과 CBM의 band 번호는 어떻게 알 수 있을까요? ([Band structure](band.md) 페이지의 `BAND.dat`를 떠올려 보세요.)
2. `EINT`를 쓸 때 `NBMOD = -3` 대신 `-2`로 하면 무엇이 달라질까요? VASP wiki에서 찾아보세요.

## 3. Electron Localization Function (ELF)

ELF는 전자가 얼마나 한곳에 묶여 있는지를 0~1 사이 값으로 나타냅니다. 1에 가까우면 공유 결합이나 lone pair처럼 전자가 국소화된 곳이고, 0.5 근처는 자유 전자 기체와 비슷한 곳입니다.

SCF INCAR에 다음을 넣습니다.

```text
LELF = .TRUE.
```

계산이 끝나면 `ELFCAR`가 생깁니다. VESTA로 바로 열 수 있고, 그리는 방법은 1절과 같습니다.

### 생각해 봅시다

1. Charge density는 크지만 ELF는 작은 곳이 있을 수 있을까요?
2. Si와 금속(예: [6장](../week6/spin.md)의 Fe)의 ELF는 어떻게 다를까요?
