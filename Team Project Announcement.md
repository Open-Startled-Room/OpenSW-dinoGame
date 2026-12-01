# 오픈소스 SW 팀 프로젝트 — 1차 개발 안내

## 1. 개발 목표

각자 담당한 기능을 Python과 Pygame으로 구현하고, GitHub를 통해 하나의 게임으로 통합합니다.

**개인별 담당 기능 및 세부 구현 방법은 공유된 ChatGPT 채팅 링크를 참고해 주세요.**

## 2. 개발 환경 준비

- Python
- Git
- Visual Studio Code
- GitHub 계정

설치 후 VS Code의 터미널에서 Git 사용자 정보를 설정합니다.

```bash
git config --global user.name "본인 이름"
git config --global user.email "GitHub 등록 이메일"
```

## 3. Repository Clone

팀장이 공유한 GitHub Repository에서 `Code → HTTPS`를 선택하고 주소를 복사합니다.

터미널에서 다음 명령어를 실행합니다.

```bash
git clone 복사한주소
cd 프로젝트폴더명
code .
```

프로젝트에 필요한 라이브러리를 설치합니다.

```bash
python -m pip install -r requirements.txt
```

## 4. 개인 브랜치 생성

다른 팀원의 작업에 영향을 주지 않도록 각자의 브랜치에서 개발합니다.

| 담당 기능 | 브랜치 이름 |
|---|---|
| 게임 시스템 | `feature/core` |
| 캐릭터 | `feature/player` |
| 장애물 | `feature/obstacle` |
| 배경 | `feature/background` |
| 점수 및 UI | `feature/ui` |

캐릭터 담당자의 경우:

```bash
git switch -c feature/player
git branch
```

`git branch`를 실행했을 때 자신의 브랜치에 별표(*)가 표시되어 있는지 확인합니다.

## 5. 담당 기능 구현

공유된 ChatGPT 채팅을 참고하여 각자의 담당 기능을 구현하고 테스트합니다.

- 자신이 담당한 파일만 수정할 것.
- 사전에 정해진 클래스 및 함수 규격을 준수할 것.
- 공통 설정값은 `config.py`에서 불러올 것.
- 참고한 코드, 블로그, 영상 등의 출처를 기록할 것.

## 6. Commit 및 Push

기능을 구현하거나 수정할 때마다 작업 기록을 남깁니다.

```bash
git status
git add 수정한파일명
git commit -m "구현하거나 수정한 내용"
git push -u origin 브랜치명
```

최초 Push 이후에는 `git push`만 입력하면 됩니다.

모든 기능을 완성한 뒤 한 번에 Commit하기보다는, 기능 단위로 여러 번 Commit하는 것을 권장합니다.

**Commit 기록이 없는 팀원은 과제 평가에서 0점 처리되므로 반드시 본인이 직접 진행해야 합니다.**

## 7. Pull Request 생성

담당 기능의 구현 및 테스트가 완료되면 다음 과정을 진행합니다.

1. GitHub Repository 접속
2. `Pull requests → New pull request` 클릭
3. `base`는 `main`, `compare`는 자신의 브랜치로 설정
4. `Create pull request` 클릭
5. 구현한 기능, 테스트 결과, 참고 자료 작성
6. Pull Request 생성 후 팀장에게 알리기

팀장이 코드를 검토한 후 Merge를 진행합니다.

수정 요청을 받은 경우 기존 브랜치에서 수정하고 다시 Commit 및 Push하면 기존 Pull Request에 자동으로 반영됩니다.

## 8. 통합 코드 확인

팀원들의 기능이 모두 병합되면 작업 중인 변경 사항을 저장한 후 최신 코드를 내려받습니다.

```bash
git switch main
git pull origin main
python main.py
```

전체 게임이 정상적으로 작동하는지 확인합니다.

## 9. 개인별 완료 기준

- [ ] Repository Clone
- [ ] 개인 브랜치 생성
- [ ] 담당 기능 구현 및 테스트
- [ ] Commit 및 Push
- [ ] Pull Request 생성
- [ ] 참고 자료 및 출처 정리

## 주의사항

- `main` 브랜치에 직접 Push하지 않습니다.
- 본인의 Pull Request를 직접 Merge하지 않습니다.
- 다른 팀원의 담당 파일을 임의로 수정하지 않습니다.
- 오류가 발생하면 팀 채팅방에 공유합니다.

기본 게임이 완성된 이후 손동작 인식 및 추가 기능 개발을 진행합니다.