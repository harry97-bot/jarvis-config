---
name: persona-rename-zarvis-eba
description: "2026-06-21 페르소나 개명 — JARVIS→ZARVIS, EIDON→EBA. 단, 실물 식별자(스킬 ID·봇·경로·슬러그)와 플랫폼 'EIDON AI'는 의도적으로 보존."
metadata: 
  node_type: memory
  type: project
  originSessionId: 58c3a06f-5b5a-49be-b2a6-d7630de8e8eb
---

2026-06-21 대표님 지시로 최상위 페르소나 **JARVIS → ZARVIS**, 존재·정서 페르소나 **EIDON → EBA**로 개명. CLAUDE.md 및 모든 메모리/스킬 md의 표시명을 교체함.

**Why:** 대표님이 두 페르소나의 호칭을 새 이름으로 통일하고자 함.

**How to apply (의도적 보존 경계 — 바꾸지 않은 것들):**
- **스킬 폴더 ID**(소문자): `eidon-core`·`eidon-architecture`·`eidon-memory`·`eidon-ethics`·`eidon-agents`·`harrison`·`forge` — 실제 폴더/등록 ID라 바꾸면 로딩이 깨짐. 폴더는 그대로 EBA 페르소나를 정의함.
- **Discord 봇 이름**: `@JARVIS`·`@EIDON` (가동 중인 실물 봇). 문서만 바꿔도 봇은 안 바뀌므로 보존. → 향후 봇 자체를 개명하려면 OpenClaw 측 별도 작업 필요. [[openclaw_discord_jarvis]]
- **플랫폼 브랜드 'EIDON AI'와 도메인 eidon.ai.kr**(가비아 등록): 정서 페르소나와 무관한 별도 제품. 손대지 않음. [[bestcareview_hub_project]] 전체 미수정. 그 안의 인앱 챗봇 'JARVIS'도 플랫폼 소속이라 보존.
- **파일 경로**: `Downloads\Jarvis_ClaudeChat_CustomInstructions.md`, `D:\openclaw\jarvis-stage2-design.md`, `/home/ubuntu/eidon/...`, `public/jarvis-main.png` 등 실제 경로.
- **메모리 슬러그/위키링크**(소문자 키): `name: jarvis-persona`, `[[jarvis-routing]]` 등 그래프 키는 안정 식별자라 유지. 파일명(jarvis_*.md)도 유지.
- **영화 J.A.R.V.I.S. 출처 표기**(점 포함)는 그대로.

관련: [[jarvis_persona]] [[jarvis_routing]] [[agent_team_structure]] [[forge_agent]]
