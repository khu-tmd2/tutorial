# DFT 튜토리얼

연구실 신입생을 위한 DFT(VASP) 튜토리얼입니다.

**사이트: https://khu-tmd2.github.io/tutorial/**

아래는 이 사이트를 함께 고치는 사람을 위한 안내입니다.

## 꼭 지킬 것

이 저장소는 **누구나 볼 수 있습니다.** 한 번 올린 것은 지워도 기록에 남으므로, 아래는 절대 올리지 않습니다.

- `POTCAR` 파일이나 그 내용
- 서버 주소, 아이디, 비밀번호, 서버 안의 폴더 경로 (화면 캡처 속 글자도 확인)
- 발표하지 않은 연구 결과
- 논문이나 웹에서 가져온 그림

`main`에 푸시하면 **확인 단계 없이 1분쯤 뒤 사이트에 공개됩니다.**

## 고치는 순서

처음 한 번만 저장소를 받습니다. 푸시하려면 이 저장소에 초대된 GitHub 계정이 필요합니다.

```bash
git clone https://github.com/khu-tmd2/tutorial.git
cd tutorial
```

고칠 때마다 다음 순서로 합니다.

```bash
git pull                              # 1. 최신 내용 받기
# 2. 파일 고치기
git status                            # 3. 바뀐 파일 확인하기
git add docs/week3/eos.md             # 4. 고친 파일만 담기
git commit -m "Fix EOS.in example"    # 5. 무엇을 고쳤는지 적기
git push                              # 6. 올리기 (바로 공개됨)
```

- `git add .`은 쓰지 않습니다. 계산 파일이나 `POTCAR`가 함께 올라갈 수 있습니다.
- 같은 페이지를 두 사람이 동시에 고치지 않도록 미리 나눕니다.
- `git push`가 거절되면 다른 사람이 먼저 올린 것입니다. `git pull --no-rebase`로 받은 뒤 다시 푸시합니다. 충돌(conflict)이 났는데 잘 모르겠으면 멈추고 물어봅니다. `--force`는 쓰지 않습니다.

푸시한 뒤에는 [Actions](https://github.com/khu-tmd2/tutorial/actions)에서 초록색 체크가 떴는지, 사이트가 제대로 보이는지 확인합니다. 빨간색 X이면 배포되지 않은 것이고, 사이트는 이전 상태로 남아 있습니다.

## 파일이 있는 곳

| 위치 | 내용 |
|---|---|
| `docs/index.md` | 첫 화면과 왼쪽 메뉴 |
| `docs/start/` | 시작하기 |
| `docs/week1/` ~ `docs/week8/` | 1장 ~ 8장 |
| `docs/vasp/` | VASP 튜토리얼 (계산 방법별 정리) |
| `docs/files/` | 학생이 내려받는 스크립트 |
| `docs/_static/` | 그림 |
| `docs/_scripts/` | 그림을 그리는 Python 스크립트 |

새 페이지를 만들면 `docs/index.md`의 표와 `toctree` 두 곳에 추가해야 메뉴에 나옵니다.

## 글 쓰는 방식

- 본문은 한국어로, DFT 용어는 영어 그대로 씁니다. (예: band gap, total energy)
- 신입생이 처음 읽는다고 생각하고 쉽게 씁니다. 용어는 설명한 뒤에 씁니다.
- 답을 바로 주기보다 먼저 생각하게 합니다. (예: "생각해 봅시다")
- 확실하지 않은 내용은 쓰지 않습니다. 실험값과 다른 사람의 데이터에는 출처를 적습니다.

글은 [MyST Markdown](https://myst-parser.readthedocs.io/)으로 씁니다. 강조 상자는 이렇게 만듭니다.

```text
:::{important}
내용
:::
```

`important` 대신 `note`, `tip`, `warning`도 쓸 수 있습니다.

## 올리기 전에 미리 보기

글자 몇 개를 고칠 때는 건너뛰어도 되지만, 표, 수식, 링크, 메뉴를 고쳤다면 확인합니다. Python 3.12 이상이 필요합니다.

```bash
# 처음 한 번만
python3 -m venv ~/venvs/tutorial
~/venvs/tutorial/bin/pip install -r docs/requirements.txt

# 볼 때마다
~/venvs/tutorial/bin/sphinx-build -W -b html docs docs/_build/html
```

오류 없이 끝나면 `docs/_build/html/index.html`을 브라우저로 엽니다. `-W`는 경고도 오류로 처리하며, 사이트를 배포할 때도 똑같이 검사합니다.

Ubuntu 22.04의 기본 Python은 3.10이라 설치되지 않습니다. 이때는 conda로 3.12 환경을 만듭니다.

```bash
conda create -n tutorial python=3.12
conda activate tutorial
pip install -r docs/requirements.txt
sphinx-build -W -b html docs docs/_build/html
```

## 지금 필요한 것

- **2장부터 8장까지 직접 따라 해 보기**: 계산 순서를 VASP로 확인하지 않았습니다. 명령이나 설정이 틀린 곳을 찾아 고쳐 주세요.
- **예시 채우기**: 본문에 "준비 중"이라고 적힌 곳에 넣을 결과가 필요합니다. 아래 명령으로 찾을 수 있습니다.

```bash
grep -rn "준비 중" docs --include=*.md
```
