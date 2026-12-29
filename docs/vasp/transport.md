# Transport (Boltzmann)

**목표**: VASPKIT으로 Seebeck coefficient, 전기 전도도 같은 transport 성질을 계산합니다.

**필요한 것**: VASP, VASPKIT

## 무엇을 계산할까

Band structure에서 전자의 속도(group velocity)를 구하고, Boltzmann transport equation을 풀어 transport 성질을 얻습니다. 여기서는 모든 전자가 같은 시간 $\tau$(relaxation time)마다 산란된다고 가정합니다(constant relaxation time approximation).

이 가정에서는:

- Seebeck coefficient $S$는 $\tau$와 **무관하게** 나옵니다.
- 전기 전도도는 $\sigma/\tau$ 꼴로만 나옵니다. $\tau$를 따로 알아야 $\sigma$를 얻습니다.

## 1. SCF

먼저 보통의 SCF를 계산합니다.

## 2. 촘촘한 k-mesh로 다시 계산

Group velocity를 정확히 구하려면 k-mesh가 SCF보다 훨씬 촘촘해야 합니다.

1. VASPKIT `68` → `681`로 KPOINTS를 만듭니다.
2. 그 KPOINTS로 다시 계산합니다. `ISMEAR = -5`(tetrahedron)는 오류가 날 수 있으므로 `ISMEAR = 0`을 씁니다.

### 생각해 봅시다

1. 왜 transport 계산은 SCF보다 촘촘한 k-mesh가 필요할까요?
2. k-mesh를 더 촘촘하게 해도 결과가 거의 변하지 않는지 어떻게 확인할 수 있을까요?

## 3. Transport 계산

같은 폴더에 `INPUT.in`을 만들고 VASPKIT `682`를 실행합니다.

```text
1           ! 1: constant relaxation time approximation
3D          ! 2D: slab, 3D: bulk
-2.0 2.0    ! chemical potential 범위 (eV, Fermi level 기준)
1000        ! chemical potential 구간 수
300.0       ! 온도 (K)
1.0         ! relaxation time (s). 모르면 1.0
0.0         ! scissor로 맞출 gap (eV). 0이면 보정하지 않음
1           ! group velocity를 구하는 방법 (finite difference)
```

대부분은 온도와 chemical potential 범위만 바꿔 씁니다. 계산이 끝나면 생긴 파일을 `ls`로 확인하고, chemical potential에 따른 Seebeck coefficient와 $\sigma/\tau$를 그려 봅니다.

### 생각해 봅시다

1. Relaxation time에 1.0을 넣으면, 결과의 전기 전도도는 무엇을 뜻하게 될까요?
2. Chemical potential을 바꾸는 것은 실제 실험에서 무엇에 해당할까요? (doping을 떠올려 보세요.)
3. DFT는 gap을 작게 계산하는 경향이 있습니다. 반도체의 Seebeck coefficient를 계산할 때 이것이 왜 문제가 되고, scissor 보정은 무엇을 해 줄까요?
