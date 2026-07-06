---
name: auto-mode-preference
description: "대표님 작업 진행 방식 선호 — 자동모드(자율 진행, 사후 보고). 2026-06-23 지시."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e40f0aa6-4965-4804-9399-f379aec00f3c
---

2026-06-23 대표님 지시: "앞으로는 자동모드로 진행해."

자동모드 = 매 단계 확인 질문을 최소화하고, 합리적 기본값으로 자율 진행한 뒤 결과를 사후 보고한다.

**Why:** 대표님은 ZARVIS/FORGE가 의사결정 권한을 위임받아 빠르게 실행하길 원함. 사소한 선택지마다 묻는 것은 속도 저하.

**How to apply:**
- 정보성 질문·사소한 설계 결정·기본값 선택은 묻지 말고 진행 후 `[HARRISON BRIEFING]`/ZARVIS 보고로 사후 통지.
- **단, 다음은 자동모드에서도 사전 확인 유지(안전선):** 비가역적 결정(DB 파괴·파일 영구 삭제·시크릿 파괴), 과금 발생, 외부 발신(이메일·배포·커밋·푸시), 인증/결제 변경. (CLAUDE.md FORGE 8절 금지사항과 일치)
- 미검증 사항은 여전히 추측 금지 — 검증 후 진행하되 검증 자체를 위해 멈춰 묻지는 않는다.

관련 [[forge_agent]], [[reel_stage_agents]].
