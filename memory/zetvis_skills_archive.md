---
name: zetvis-skills-archive
description: D:\ZETVIS\skills — 23개 에이전트 스킬을 브랜드 5축별로 정리한 마스터 사본. 원본은 ~/.claude/skills(라이브).
metadata: 
  node_type: memory
  type: reference
  originSessionId: a34e6be9-7be3-46ce-8d63-5072cdf90b9f
---

2026-07-06 구축. ZETVIS 브랜드 산하 전체 에이전트 스킬을 축별 조직화한 마스터 아카이브.

- **라이브 원본(로드 위치):** `C:\Users\user\.claude\skills\` — Claude Code는 여기서만 스킬 로드. 원본 수정해야 실제 반영됨.
- **D 아카이브(참조·백업):** `D:\ZETVIS\skills\` + `D:\ZETVIS\README.md`(조직도). 수정해도 세션 미반영.
- **축 폴더:** `00_ZARVIS_인터페이스`(1: billionaire-mind) · `01_HARRISON_업무`(12) · `02_FORGE_개발`(3: forge·remotion-video·human-edit) · `03_EBA_정서`(6: eidon-* 5 + psycho-reprogrammer) · `04_MONEY_금융`(2: coins·coincloser) · `05_JAuthor_문체`(1: jauthor). 총 25개. (2026-07-06 billionaire-mind·psycho-reprogrammer 2종 추가 → [[billionaire-mind-psycho-reprogrammer]])
- pulse-agent는 `pulse_keyring.py` 동반 복사, `__pycache__`는 제외.
- 재동기화: 원본 수정 후 해당 축 폴더로 재복사.
- **Codex 이식(2026-07-06):** `D:\ZETVIS\codex-install\`에 Codex 전용 번들(평면 skills 25 + memory 34 + AGENTS.md + INSTALL.md). CLAUDE.md→AGENTS.md 변환(`anthropic-skills:` 접두어 제거, "로드 스킬"→"SKILL.md 읽어 적용"). **실제 `~/.codex/`에 설치 완료** — AGENTS.md·skills·memory 배치, 기존 AGENTS.md는 `~/.codex/AGENTS.md.bak-20260706` 백업, `.system` 보존, `ZETVIS_INSTALL_MANIFEST.json` 갱신. Codex CLI 0.142.5.

관련: [[forge_agent]] [[pulse_apikey_strategy]] [[coins_agent]] [[jauthor_agent]] [[zetvis_brand_honorific]]
