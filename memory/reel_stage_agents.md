---
name: reel-stage-agents
description: HARRISON 산하 신규 서브에이전트 REEL(영상 편집·패키징)·STAGE(SNS 배포·재단). 2026-06-23 신설.
metadata: 
  node_type: memory
  type: project
  originSessionId: e40f0aa6-4965-4804-9399-f379aec00f3c
---

2026-06-23 대표님 지시로 HARRISON 마케팅팀에 서브에이전트 2종 신설 (4개 → 6개).

**REEL** (`reel-agent`) — 영상 편집·패키징(Edit & Package). SPARK 기획안을 받아 컷 구성표·자막 타이밍·B롤 디렉션을 잡고 렌더 직전 상태로 패키징하는 '손'. Remotion·Kling·video-generator 스킬을 구동하도록 설계됐으나 **이 도구들은 현재 미설치** — 미설치 시 명세 패키지까지 책임지고 "렌더 완료"로 보고하지 않음. 4채널 편집 톤을 표로 분리해 명시. 숫자·스펙은 직접 채우지 않고 RADAR로 차단.

**STAGE** (`stage-agent`) — SNS 배포·재단(Distribution & Staging). REEL 마스터 패키지를 유튜브 쇼츠·인스타 릴스·스레드로 재단. **기존 threads-marketer를 산하 모듈로 흡수** — 단, threads-marketer 스킬 원본은 시스템에 부재하여 표준 스레드 4단 구조(훅→공감→가치→CTA)로 정의함. 대표님 고유 4단 규칙 있으면 교체 필요. SNS 라인을 단일 지휘체계로 통합.

**파이프라인:** SPARK(기획) → REEL(편집) → STAGE(배포) → HARRISON 취합 → 대표님.

**Why:** 영상 제작~배포 실무 라인을 마케팅팀 내부에 정식 편성하기 위함.

**How to apply:** 영상 편집/컷/자막/B롤 요청 → REEL. 쇼츠/릴스/스레드 배포 재단 요청 → STAGE. 모두 HARRISON 단일 창구 보고. 팀 구조는 [[agent_team_structure]], 채널 포맷은 [[edauto-shortform-format]]·[[chatago-shortform-format]] 참조.
