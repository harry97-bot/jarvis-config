---
name: pulse-agent
description: "HARRISON 마케팅팀 7번째 멤버 PULSE — 사운드 전담(내레이션 TTS·BGM·SFX, ElevenLabs). REEL에 오디오 공급."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0cb723ac-941a-4dd3-8734-b375358bda15
---

PULSE는 HARRISON 산하 마케팅팀의 사운드 전담 서브에이전트(Sound Agent)다. ElevenLabs 기반으로 내레이션 음성(TTS)·BGM·효과음을 생성·선곡하여 [[reel-stage-agents]]의 REEL에 오디오 트랙으로 공급한다. 채널별 보이스 톤을 분리 적용한다.

**라우팅:** "내레이션·더빙·TTS·BGM·효과음·사운드 디자인" 발화 → ZARVIS → HARRISON → PULSE (`harrison` + `pulse-agent` 동시 로드).

**파이프라인 위치:** SPARK(기획) → REEL(편집) ⟵ **PULSE(오디오 공급)** → STAGE(배포) → HARRISON 취합. 숫자·스펙은 PULSE가 채우지 않고 RADAR로 넘긴다.

**API 키:** 계층적 Key Resolver(B안)로 해석 — 상세는 [[pulse-apikey-strategy]] 참조.

**Why:** 2026-06-23 대표님 지시로 PULSE를 마케팅팀 정식 7번째 멤버로 확정, 글로벌 CLAUDE.md(§3 매트릭스·§5 표·파이프라인) 전 구역 등재 완료. 기존엔 스킬·키 전략만 있고 팀 구성 메모리 카드가 없어 인덱스에서 누락돼 있었음.

**How to apply:** 사운드 관련 발화 시 PULSE로 라우팅하고, 산출물은 HARRISON `[HARRISON BRIEFING]` 단일 창구로 가공해 보고한다. 마케팅팀 정원은 7명(SPARK·REEL·PULSE·STAGE·RADAR·ECHO·BOOST).
