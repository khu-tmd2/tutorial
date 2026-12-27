# WSL 설치하기

**목표**: Windows 컴퓨터에 Linux를 설치하고 터미널을 엽니다.

**준비물**: Windows 11 또는 Windows 10(버전 2004 이상) 컴퓨터, 관리자 권한

## WSL이란

VASP 계산은 Linux 서버에서 돌립니다. WSL(Windows Subsystem for Linux)은 **Windows 안에서 Linux를 쓰게 해 주는 기능**입니다. WSL에서 Linux 명령을 연습하고, 서버에 접속하고, 결과를 정리합니다.

## 1. 설치하기

1. 시작 메뉴에서 **PowerShell**을 찾아 마우스 오른쪽 버튼을 누르고 **관리자 권한으로 실행**을 고릅니다.
2. 아래 명령을 입력합니다.

   ```powershell
   wsl --install
   ```

3. 설치가 끝나면 컴퓨터를 다시 시작합니다.

따로 정하지 않으면 Linux의 한 종류인 **Ubuntu**가 설치됩니다.

## 2. 사용자 이름과 비밀번호 정하기

시작 메뉴에서 **Ubuntu**를 엽니다. 처음에는 준비하는 데 시간이 조금 걸리고, 그다음 사용자 이름과 비밀번호를 정하라고 나옵니다.

- **사용자 이름**: 영어 소문자로 짧게 정합니다. Windows 계정 이름과 달라도 됩니다.
- **비밀번호**: 입력해도 **화면에 아무것도 나타나지 않습니다.** 정상이니 끝까지 입력하고 Enter를 누르세요.

:::{note}
이 이름과 비밀번호는 내 컴퓨터의 Ubuntu에서만 씁니다. 연구실 서버의 계정과는 다릅니다.
:::

아래처럼 `$`로 끝나는 줄이 나오면 명령을 입력할 수 있습니다.

```text
username@computer:~$
```

## 3. 설치 확인하고 업데이트하기

PowerShell에서 확인합니다. `Ubuntu`가 보이고 `VERSION`이 `2`이면 됩니다.

```powershell
wsl -l -v
```

이제 **Ubuntu**에서 프로그램을 최신으로 업데이트합니다.

```bash
sudo apt update
sudo apt upgrade
```

`sudo`는 관리자 권한으로 실행한다는 뜻입니다. 비밀번호를 물으면 2번에서 정한 것을 입력하고, 계속할지 물으면 `y`를 누릅니다.

## 4. Windows 파일과 오가기

Ubuntu와 Windows는 폴더가 따로 있지만 서로 볼 수 있습니다.

| 하고 싶은 것 | 방법 |
|---|---|
| Ubuntu에서 Windows의 C 드라이브 보기 | `cd /mnt/c` |
| Ubuntu에서 Windows의 내 폴더 보기 | `cd /mnt/c/Users/Windows계정이름` |
| 지금 있는 Ubuntu 폴더를 탐색기로 열기 | `explorer.exe .` |

마지막 명령은 끝의 점(`.`)까지 입력해야 합니다. 점은 "지금 폴더"라는 뜻입니다.

## 설치가 안 될 때

- **설명만 길게 나오고 설치되지 않음**: WSL이 이미 있는 경우입니다. `wsl --install -d Ubuntu`로 Ubuntu를 설치합니다.
- **가상화(virtualization)를 켜라는 오류가 나옴**: 컴퓨터의 BIOS 설정에서 켜야 합니다. 방법이 컴퓨터마다 다르니 선배에게 도움을 청하세요.

자세한 내용은 [Microsoft의 WSL 설치 안내](https://learn.microsoft.com/windows/wsl/install)에 있습니다.

## 다음 단계

Ubuntu 터미널이 열리면 [Linux 기초](linux.md)로 넘어갑니다.
