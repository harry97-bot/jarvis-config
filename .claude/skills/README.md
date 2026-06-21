# .claude/skills — 자비스 팀 스킬 (클라우드 baseline)

이 디렉터리의 스킬들은 클라우드(웹) Claude Code 세션에서 **자동 로드**된다.
플러그인 설치 없이, 매 세션 컨테이너가 리포를 클론할 때 함께 적재되어
HARRISON·EIDON 계열 세부 스킬 호출이 가능해진다.

## 구성 (11종)

### HARRISON 계열 (업무·실행)
- `harrison` — 본체, 단일 보고 창구
- `spark-agent` — SPARK (Creative)
- `radar-agent` — RADAR (Analytics)
- `echo-agent` — ECHO (Community)
- `boost-agent` — BOOST (Performance)
- `forge-agent` — FORGE (Engineering)

### EIDON 계열 (존재·정서·해석)
- `eidon-core` — 정체성·세계관·7대 윤리 (마스터)
- `eidon-architecture` — 5-Layer 인지 파이프라인
- `eidon-memory` — STM/MTM/LTM 3-Tier 메모리
- `eidon-ethics` — Ethics Spine / 신학적 중립성
- `eidon-agents` — 11개 도메인 에이전트 라우팅

## ⚠️ baseline 안내 (중요)

이 스킬 본문들은 `jarvis-config/CLAUDE.md §5`의 역할 정의를 토대로 작성한
**baseline(작동 골격)** 이다. 장PD님 로컬 `~/.claude`의 원본 스킬이
**원본(SoT)** 이며, 본 baseline은 그것의 정밀 문구를 아직 반영하지 못한
상태일 수 있다.

**동기화 원칙:** 로컬 원본 스킬을 확보·갱신하면, 각 `SKILL.md` 본문을
원본과 대조해 보강·일치시킨다. 특히 `eidon-ethics`의 안전/위기 프로토콜과
`eidon-agents`의 11개 도메인 명세는 원본을 우선한다.

## 참고

- 클라우드 환경은 휘발성 컨테이너이므로, 스킬은 반드시 이 리포에 커밋되어 있어야 매 세션 유지된다.
- 마켓플레이스 플러그인 방식이 아닌 **리포 직접 동봉(repo-level skills)** 방식이다.
