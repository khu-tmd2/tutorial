# 도구 준비

**목표**: 튜토리얼에서 쓸 도구를 설치하고, gnuplot으로 간단한 그래프를 그려 봅니다.

**준비물**: [WSL](wsl.md)의 Ubuntu 터미널, [Linux 기초](linux.md)에서 배운 `vi` 사용법

| 도구 | 하는 일 | 쓰는 곳 |
|---|---|---|
| [VESTA](https://jp-minerals.org/vesta/en/) | 결정 구조를 만들고 봅니다. | Windows |
| [gnuplot](http://www.gnuplot.info/) | 그래프를 그립니다. | Ubuntu, 서버 |
| VASPKIT | VASP 결과를 정리합니다. | 서버 |

## 1. VESTA

1. [VESTA 다운로드 페이지](https://jp-minerals.org/vesta/en/download.html)를 엽니다.
2. **Latest stable versions** 아래의 Windows에서 `VESTA-win64.zip`을 받습니다. 페이지 위쪽의 **Latest development versions**는 개발 중인 버전이니 받지 마세요.
3. 받은 파일의 **압축을 풉니다**. 따로 설치하는 과정은 없습니다.
4. 압축을 푼 폴더에서 `VESTA.exe`를 실행합니다.

VESTA 창이 열리면 준비가 끝났습니다. 구조를 만드는 방법은 Week 1의 [입력 파일](../week1/inputs.md)에서 배웁니다.

:::{note}
압축을 풀지 않고 zip 파일 안에서 바로 실행하면 제대로 열리지 않을 수 있습니다.
:::

## 2. gnuplot 설치하기

Ubuntu에서 설치하고 버전을 확인합니다. 복사한 명령을 터미널에 붙여 넣을 때는 보통 마우스 오른쪽 버튼을 누릅니다.

```bash
sudo apt install gnuplot
gnuplot --version
```

`gnuplot 5.4 patchlevel 2`처럼 버전이 나오면 설치된 것입니다. 숫자는 달라도 됩니다.

## 3. gnuplot 기본 사용법

### 함수 그려 보기

```bash
gnuplot
```

`gnuplot>`이 나오면 gnuplot의 명령을 입력할 수 있습니다.

```text
plot sin(x)
```

그래프 창이 뜨면 성공입니다. 나갈 때는 `exit`를 입력합니다.

### 데이터 파일 그리기

계산 결과는 숫자가 열로 정리된 파일로 나옵니다. 연습 폴더를 만들고 `vi`로 연습용 파일을 만듭니다.

```bash
mkdir -p ~/practice/gnuplot
cd ~/practice/gnuplot
vi test.dat
```

`i`를 누르고 아래 내용을 입력한 뒤, `Esc`를 누르고 `:wq`로 저장합니다.

```text
# x  x^2  x^3
0  0  0
1  1  1
2  4  8
3  9  27
4  16  64
```

`#`으로 시작하는 줄은 gnuplot이 읽지 않습니다. 다시 `gnuplot`을 실행하고 입력합니다.

```text
plot "test.dat" using 1:2 with linespoints title "x^2"
```

- `using 1:2`: 첫째 열을 x축, 둘째 열을 y축으로 씁니다.
- `with linespoints`: 점과 선을 함께 그립니다. `with lines`는 선만, `with points`는 점만 그립니다.
- `title`: 범례에 쓸 이름입니다.

쉼표로 이으면 여러 개를 함께 그릴 수 있습니다.

```text
plot "test.dat" using 1:2 with linespoints title "x^2", "test.dat" using 1:3 with linespoints title "x^3"
```

### 그래프 꾸미기

설정은 `set`으로 바꾸고, `replot`으로 다시 그립니다.

```text
set xlabel "x"
set ylabel "y"
set xrange [0:4]
set yrange [0:70]
replot
```

자주 쓰는 표현은 줄여서 쓸 수 있습니다.

| 줄인 표현 | 원래 표현 | 뜻 |
|---|---|---|
| `u 1:2` | `using 1:2` | 쓸 열 |
| `w l`, `w p`, `w lp` | `with lines`, `with points`, `with linespoints` | 선, 점, 점과 선 |
| `lw 2` | `linewidth 2` | 선 굵기 |
| `lc rgb "blue"` | `linecolor rgb "blue"` | 선 색 |
| `t "이름"` | `title "이름"` | 범례에 쓸 이름 |

### 설정을 파일로 저장하기

명령을 파일에 모아 두면 언제든 같은 그래프를 다시 그릴 수 있습니다. 아래는 그래프를 `test.png`라는 그림 파일로 저장하는 예입니다. 먼저 `exit`로 gnuplot에서 나온 뒤 `vi test.gnuplot`으로 파일을 만들고 아래 내용을 저장합니다.

```text
set term png
set output "test.png"
set xlabel "x"
set ylabel "y"
plot "test.dat" u 1:2 w lp lw 2 lc rgb "blue" t "x^2"
```

이 파일을 실행하고, 지금 폴더를 탐색기로 엽니다.

```bash
gnuplot test.gnuplot
explorer.exe .
```

열린 탐색기에서 `test.png`를 확인하세요. `set term`과 `set output` 두 줄을 지우고 `gnuplot -persist test.gnuplot`으로 실행하면 파일 대신 창에 그립니다.

:::{tip}
그래프 창이 뜨지 않으면 PowerShell에서 `wsl --update`를 실행하고 Ubuntu를 다시 열어 보세요. 그래도 안 되면 위처럼 그림 파일로 저장해서 보면 됩니다.
:::

더 자세한 사용법은 [gnuplot 공식 문서](http://www.gnuplot.info/documentation.html)에 있습니다.

## 4. VASPKIT

VASPKIT은 VASP 결과에서 DOS나 band 데이터를 뽑아 주는 프로그램입니다. VASP 결과가 있는 서버에서 `vaspkit`을 입력해 실행합니다. 지금 설치할 것은 없고, 사용법은 Week 1의 [DOS 확인하기](../week1/dos.md)에서 배웁니다.

## 다음 단계

Week 1의 [입력 파일](../week1/inputs.md)에서 VESTA로 구조를 만듭니다.

## 과제

1. `test.dat`의 셋째 열(x³)을 빨간색 선으로 그리고 축 이름을 넣어 `cube.png`로 저장하세요.
