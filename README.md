# Learning Base

부서 구성원과 개발 지식과 실무 경험을 나누기 위한 한국어 HTML 강의 자료입니다.

저장소를 내려받으면 별도 빌드나 패키지 설치 없이 브라우저에서 강의를 볼 수 있습니다.
화면에 필요한 파일은 모두 저장소에 있어 오프라인에서도 열립니다. 외부 참고 링크를 열 때는 인터넷 연결이 필요합니다.

## 강의 목록

GitHub Pages는 `main` 브랜치의 저장소 루트를 배포합니다. 변경 사항을 병합하면 보통 몇 분 뒤에 [강의 목록](https://kadragon.github.io/learning-base/)에 반영됩니다.

| 폴더 | 강의명 | 대상 | 소요 시간 | 분량 | 자료 |
|---|---|---|---|---|---|
| `git-basics` | Git, 가지를 만들고 합치는 일 | SVN을 쓰다가 VS Code에서 Git을 시작하는 개발자 | 강의·시연 약 90분 + 실습·질문 20~30분(최대 120분) | 43장 | [슬라이드](https://kadragon.github.io/learning-base/presentations/git-basics/) |
| `vue-basics` | Vue, 생태계부터 프레임워크까지 | 다른 기술 환경에서 일하다가 `uniweb`을 인수하는 개발자 | 180분(5분 휴식 2회 포함) | 67장 | [슬라이드](https://kadragon.github.io/learning-base/presentations/vue-basics/) |
| `llm-wrks-basics` | AI에게 일을 맡기는 법 (LLM · 웍스AI) | 웍스AI를 사용하는 행정 직원 | 120분(단축 과정 90분) | 46장 | [슬라이드](https://kadragon.github.io/learning-base/presentations/llm-wrks-basics/) |
| `genai-lecture` | 생성형 AI 특강 | 교직원 워크숍 참가자 | — | 52장 | [슬라이드](https://kadragon.github.io/learning-base/presentations/genai-lecture/) · [실습 자료](https://kadragon.github.io/learning-base/presentations/genai-lecture/practice.html) |
| `communication` | 커뮤니케이션 스킬 | 대학·공공기관 직원 | — | 12강 + 번외편 | [차시 목록](https://kadragon.github.io/learning-base/presentations/communication/) |

교수자를 위한 ChatGPT와 Claude 사용 안내는 [KNUE AI Newsletter](https://kadragon.github.io/knue-ai-newsletter/)에서 볼 수 있습니다.

### 주요 강의 내용

- **`git-basics`** — 저장소를 복제하는 `clone`부터 풀 리퀘스트 병합까지 한 가지 사례로 따라갑니다.
  나무에 빗대어 커밋과 브랜치를 이해하고 Git의 네 가지 저장 영역을 살펴봅니다.
  VS Code에서 변경 사항을 스테이징하고 커밋한 뒤 브랜치를 만들고, Merge Editor로 충돌을 해결하고 병합 후 브랜치를 정리합니다.
  *커밋은 내 컴퓨터에 작업을 기록하고, 푸시는 그 기록을 팀과 공유합니다.*
- **`vue-basics`** — 구성원 검색 앱을 조금씩 완성하면서 Vue 자체와 주변 도구의 역할을 구분합니다.
  Node.js, pnpm, TypeScript부터 익힌 뒤 단일 파일 컴포넌트(SFC), 반응성, 라우터, axios를 활용한 컴포저블, Pinia를 다룹니다.
  마지막으로 예제 파일이 각각 `uniweb`의 `src/main/` 아래 어디에 해당하는지 짚어 봅니다.
  *Vue의 핵심은 작습니다. 처음에 낯설게 느껴지는 건 함께 쓰는 도구가 많기 때문입니다.*
- **`llm-wrks-basics`** — 총 5부로 구성했습니다. LLM이 다음 토큰을 예측하는 방식과 문맥, 샘플링, 문맥 길이 제한을
  배울 때마다 실무에서 무엇을 조심해야 하는지 함께 살펴봅니다. 이어서 웍스AI 화면과 부가 도구를 익히고 나만의 에이전트를 구상합니다.
  *AI는 그럴듯한 문장을 예측합니다. 결과물에 대한 책임은 제출하는 사람에게 있습니다.*

강의 계획서는 각각 `docs/git-lecture-plan.md`, `docs/vue-lecture-plan.md`, `docs/llm-wrks-lecture-plan.md`에 있습니다.
각 강의의 설명을 뒷받침하는 근거와 참고 자료는 `presentations/<slug>/sources.md`에 정리했습니다.

## 발표 방법

다음 단축키는 `git-basics`, `vue-basics`, `llm-wrks-basics`에서 사용할 수 있습니다.

| 키 | 동작 |
|---|---|
| `→` | 다음 단계나 슬라이드로 이동 |
| `←` | 이전 단계나 슬라이드로 이동 |
| `↓` / `PageDown` / `Space` | 긴 슬라이드를 아래로 스크롤하고 끝에 도달하면 다음으로 이동 |
| `↑` / `PageUp` | 긴 슬라이드를 위로 스크롤하고 맨 위에 도달하면 이전으로 이동 |
| `Home` / `End` | 첫 슬라이드 / 마지막 슬라이드로 이동 |
| `F` | 전체 화면 켜기·끄기 |
| `?` | 단축키 안내 표시(`git-basics`, `vue-basics`) |
| `N` | 발표자 노트 표시·숨기기(`llm-wrks-basics`) |

버튼에 초점이 있으면 `Space`로 버튼을 누릅니다. 특정 슬라이드부터 시작하려면 주소 끝에 `#<번호>`를 붙입니다.
예를 들어 [웍스AI 강의 7번 슬라이드](https://kadragon.github.io/learning-base/presentations/llm-wrks-basics/#7)는 `#7`로 열 수 있습니다.

`llm-wrks-basics`는 운영체제의 동작 줄이기 설정을 따릅니다. Windows에서 “Animation effects”를 끄면 애니메이션의 마지막 화면만 보입니다.
애니메이션을 보려면 Settings → Accessibility → Visual effects에서 이 옵션을 켜세요.

`genai-lecture`는 Reveal.js를 사용합니다. 실습 자료는 강의 목록의 별도 링크로 열 수 있습니다.
`communication`은 차시마다 HTML 파일이 따로 있습니다. 목록에서 차시를 선택한 뒤 좌우 방향키나 Day 링크로 이동합니다. 번외편은 스크롤하며 읽습니다.

## 로컬에서 미리 보기

Python 3와 최신 브라우저가 필요합니다. 저장소 루트에서 다음 명령을 실행합니다.

```bash
python3 -m http.server 8000
```

`http://localhost:8000/presentations/<slug>/`에서 `<slug>`를 강의 목록의 폴더 이름으로 바꿔 접속합니다.
생성형 AI 특강을 가져온 시점의 커밋과 함께 제공하는 라이브러리 버전은 [특강 출처 문서](https://github.com/kadragon/learning-base/blob/main/presentations/genai-lecture/sources.md)에서 확인할 수 있습니다.

## 저장소 구조

```text
assets/fonts/        # 여러 강의가 함께 쓰는 웹 폰트와 라이선스
presentations/<slug>/
  index.html         # 강의 시작 페이지
  sources.md         # 설명의 근거, 출처, 추가 읽을거리(필수)
  assets/            # 강의별 스타일, 스크립트, 이미지
  fixtures/          # 슬라이드에서 인용하는 원본 파일(선택)
docs/                # 설계, 작성 규칙, 작업 절차, 강의 계획서
tools/               # 검증 스크립트와 종합 점검 도구
```

## 기여 방법

1. 강의를 수정하기 전에 `docs/workflows.md`와 `docs/conventions.md`를 읽습니다.
2. 강의 실행에 필요한 파일은 모두 저장소에 둡니다. 외부에서 스크립트, 스타일시트, 폰트, 이미지를 불러오면 검증에 실패합니다.
3. Bash, Git, Python 3, ripgrep(`rg`)을 준비합니다. 풀 리퀘스트를 열기 전에 저장소 루트에서 다음 명령을 실행하고 모두 종료 코드 0으로 끝나는지 확인합니다.

   ```bash
   bash tools/validate-presentations.sh
   bash tools/validate-harness.sh
   bash tools/sweep.sh
   ```

브라우저에서 확인할 항목과 문제 해결 방법은 `docs/runbook.md`에 있습니다.
