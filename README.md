# jarvis-config

장PD의 **자비스(JARVIS) 에이전트 팀**을 Default 클라우드 환경 등 로컬 외부에서도 가동하기 위한 이식용 설정 리포.

이 리포를 Claude Code(클라우드 / Cowork / 로컬 어디서든)에서 열면 루트의 [`CLAUDE.md`](CLAUDE.md)가 프로젝트 메모리로 자동 로드되어, 로컬 글로벌 설정과 동일한 자비스 팀 라우팅(JARVIS ▸ HARRISON·EIDON)이 작동한다.

## 구성

```
jarvis-config/
├── CLAUDE.md              # 자비스 팀 라우팅·페르소나 정의 (자동 로드)
├── README.md
├── .claude/
│   └── skills/            # HARRISON·EIDON 계열 스킬 (매 세션 자동 로드)
│       ├── harrison/SKILL.md
│       ├── spark-agent/ · radar-agent/ · echo-agent/ · boost-agent/
│       ├── eidon-core/SKILL.md
│       └── eidon-architecture/ · eidon-memory/ · eidon-ethics/ · eidon-agents/
├── memory/
│   └── MEMORY.md          # 리포 로컬 메모리 인덱스
├── codex/
│   └── skills/swag/       # SWAG 풀스택 개발·보안·자동화 에이전트
└── .gitignore
```

> **접근 권한:** 이 리포는 **비공개(Private)** 로 운영한다. 소유자 `harry97-bot`과 명시적으로
> 초대된 협업자만 접근 가능하며, 외부 공개·검색 노출은 없다.

## 클라우드 설치 (Default 환경)

1. **GitHub에 비공개 리포로 푸시** (아래 "최초 푸시 (비공개)" 절 참조).
2. 클라우드/웹 Claude Code에서 이 리포(`harry97-bot/jarvis-config`)를 **Default 환경으로 열기**.
   - 비공개 리포이므로 해당 클라우드 환경이 `harry97-bot` 계정으로 **GitHub 인증**돼 있어야 접근 가능.
3. 세션이 시작되면 `CLAUDE.md`가 자동 로드된다. "자비스"로 호출해 작동 확인.
4. **HARRISON/EIDON 세부 스킬**(spark/radar/echo/boost, eidon-*)은 이 리포의
   [`.claude/skills/`](.claude/skills/)에 **직접 동봉**되어 있어, 별도 플러그인 설치 없이
   **매 세션 자동 로드**된다. (휘발성 클라우드 컨테이너에서도 리포만 클론되면 그대로 적재됨.)
   - 미설치 환경 대비: 스킬이 없더라도 JARVIS 페르소나·라우팅 판단은 `CLAUDE.md`만으로 동작한다.

### SWAG 에이전트 (Codex)

`codex/skills/swag/`에는 HARRISON 산하 풀스택 개발·보안·자동화 실행 에이전트인
**SWAG (Software Wealth Architecture Genius)**의 Codex 스킬 원본이 보관된다. 제품 설계부터
프론트엔드·백엔드·데이터·인프라 구현, 검증, Git 전달과 승인 범위의 보안·Chrome 자동화를 담당한다.
Codex 환경에서는 이 폴더를 `~/.codex/skills/swag/`로 복원해 사용한다.

### 스킬 설치 방식 (왜 플러그인이 아니라 리포 동봉인가)

클라우드 환경은 **세션마다 컨테이너가 새로 생성**되므로, 로컬처럼 `/plugin install`을
한 번 해두는 방식은 유지되지 않는다. 따라서 본 리포는 스킬 본문을 `.claude/skills/<name>/SKILL.md`로
**리포에 커밋해 두는 repo-level skills 방식**을 채택한다 — 클론되는 순간 자동 로드되어 영구 가동된다.

> **마켓플레이스 플러그인 방식을 쓸 경우(참고):** `anthropic-skills`가 별도 GitHub 마켓플레이스
> 리포로 존재한다면, `.claude/settings.json`에 `extraKnownMarketplaces`와 `enabledPlugins`를
> 선언해 자동 설치할 수도 있다. 다만 현재 원본 스킬은 로컬 `~/.claude`에만 있고 마켓플레이스가
> 없으므로, 본 리포는 **동봉 방식**을 표준으로 한다.

> ⚠️ **baseline 안내:** 현재 `.claude/skills/`의 본문은 `CLAUDE.md §5` 정의에서 도출한
> **작동 골격(baseline)** 이다. 원본(SoT)은 장PD 로컬 `~/.claude`의 스킬이며, 원본 확보 시
> 각 `SKILL.md`를 대조·보강한다. 특히 `eidon-ethics`(위기 프로토콜)·`eidon-agents`(11개 도메인 명세)는
> 원본을 우선한다. 자세한 사항은 [`.claude/skills/README.md`](.claude/skills/README.md) 참조.

## 최초 푸시 (비공개)

원격(`origin`)과 브랜치(`main`)는 이미 설정되어 있다. GitHub 인증 후 비공개 리포만 만들면 된다.

```powershell
# 1) GitHub 인증 (브라우저로 harry97-bot 로그인)
gh auth login

# 2) 비공개 리포 생성 + 푸시
gh repo create harry97-bot/jarvis-config --private
git push -u origin main
```

토큰(PAT) 방식 인증을 선호하면:

```powershell
$env:GH_TOKEN = "<personal-access-token>"   # repo 권한 포함
gh repo create harry97-bot/jarvis-config --private
git push -u origin main
```

이미 GitHub 웹에서 빈 리포를 **Private** 로 만들었다면 `gh repo create` 단계는 건너뛰고 `git push -u origin main`만 실행한다.

## 동기화 원칙

로컬 글로벌 설정(`~/.claude/CLAUDE.md`)이 자비스 팀의 **원본(SoT)** 이다.
원본을 수정하면 이 리포의 `CLAUDE.md`도 함께 갱신해 두 곳을 일치시킨다.
(차이: 이 이식본은 헤더 안내문과 §9 메모리 경로만 클라우드용으로 조정됨.)
