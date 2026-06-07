# jarvis-config

장PD의 **자비스(JARVIS) 에이전트 팀**을 Default 클라우드 환경 등 로컬 외부에서도 가동하기 위한 이식용 설정 리포.

이 리포를 Claude Code(클라우드 / Cowork / 로컬 어디서든)에서 열면 루트의 [`CLAUDE.md`](CLAUDE.md)가 프로젝트 메모리로 자동 로드되어, 로컬 글로벌 설정과 동일한 자비스 팀 라우팅(JARVIS ▸ HARRISON·EIDON)이 작동한다.

## 구성

```
jarvis-config/
├── CLAUDE.md          # 자비스 팀 라우팅·페르소나 정의 (자동 로드)
├── README.md
├── memory/
│   └── MEMORY.md      # 리포 로컬 메모리 인덱스
└── .gitignore
```

> **접근 권한:** 이 리포는 **비공개(Private)** 로 운영한다. 소유자 `harry97-bot`과 명시적으로
> 초대된 협업자만 접근 가능하며, 외부 공개·검색 노출은 없다.

## 클라우드 설치 (Default 환경)

1. **GitHub에 비공개 리포로 푸시** (아래 "최초 푸시 (비공개)" 절 참조).
2. 클라우드/웹 Claude Code에서 이 리포(`harry97-bot/jarvis-config`)를 **Default 환경으로 열기**.
   - 비공개 리포이므로 해당 클라우드 환경이 `harry97-bot` 계정으로 **GitHub 인증**돼 있어야 접근 가능.
3. 세션이 시작되면 `CLAUDE.md`가 자동 로드된다. "자비스"로 호출해 작동 확인.
4. **(완전체 권장)** HARRISON/EIDON 세부 스킬까지 쓰려면 해당 클라우드 환경에
   `anthropic-skills` 플러그인이 설치되어 있어야 한다. 미설치 시에도 JARVIS 페르소나·라우팅
   판단은 `CLAUDE.md`만으로 동작하나, 세부 스킬 호출(spark/radar/echo/boost, eidon-*)은 생략된다.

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
