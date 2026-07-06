---
name: nowca-voiceclone
description: 나우카 숏폼 내레이터 ElevenLabs 클론 보이스 ID 및 생성 컨텍스트.
metadata: 
  node_type: memory
  type: reference
  originSessionId: be6af3a3-c56d-4b80-809c-f0fb537c3169
---

나우카 숏폼 내레이터를 ElevenLabs Instant Voice Clone(IVC)으로 복제했다(2026-06-26, PULSE 작업).

- **★ 채택 나우카 클론 보이스 (HiFi):** `vyGqsHyAP3XZVZaKcO0K` (이름 `Nowca_Narrator_Clone_HiFi`) — 2026-06-26 재복제. 약 6.7분 클린·다양 프로소디 레퍼런스로 품질 확보.
  - 레퍼런스 구성: 그랜저 옵션추천 `그랜저-enhanced-v2.wav`에서 클린 240초 + 베뉴27년형 숏폼0001(81초, isolation) + 숏폼0003 수정본(46초, isolation) + 나우카숏폼0002_완료(40초, isolation).
  - 전부 `D:\1. 나우카` 내 영상. BGM 포함분은 ElevenLabs Audio Isolation으로 제거 후 합본.
- **(구) 첫 클론** `Zt9QNKOnMfw6o52fxIzt`(`Nowca_Narrator_Clone`) — 나우카숏폼0002 단일 40초 레퍼런스. 톤 부족으로 HiFi에 대체됨(슬롯은 A/B 비교 위해 잠정 유지).
- **확정 TTS 설정(애드오토와 동일 표준):** model `eleven_multilingual_v2`, stability 0.5 / similarity_boost 0.95 / use_speaker_boost true.
- **숫자/약어 한글 정규화 필수** (TTS 오독 방지): 6월26일→유월 이십육일, 26마력→이십육 마력, 30밀리→삼십 밀리미터, AI→에이아이, 3분기→삼 분기 등.
- **산출물:** `D:\1. 나우카\아반떼_풀체인지_나우카클론HiFi_내레이션.mp3` (64초, HiFi 보이스, ★채택) / `...아반떼_풀체인지_나우카클론_내레이션.mp3` (55.6초, 구 클론, A/B용).
- **계정:** Creator 플랜, 보이스 슬롯 30. 키는 [[pulse-apikey-strategy]] keyring 경유. 관련 [[pulse_agent]].
