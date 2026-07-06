---
name: adauto-venue-voiceclone
description: "애드오토 '베뉴 롱폼' 내레이터 ElevenLabs 복제 보이스 ID 및 공백-채움 작업 컨텍스트."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 8760bd53-289d-4cc6-9a04-5e2405386bf5
---

애드오토 '베뉴 롱폼 음성' 내레이션의 끊김(중간 공백)을 메우기 위해, 원본 성우 목소리를 ElevenLabs Instant Voice Clone(IVC)으로 복제했다(2026-06-23, PULSE 작업).

- **채택 보이스 ID (HiFi):** `SFCuti3IeQLQZycJiBy0` (이름 `AdAuto_Venue_Narrator_HiFi`) — 원본 전체 6분 클린 레퍼런스로 재복제. 대표님이 A/B 비교 후 이 클론 + `eleven_multilingual_v2` 조합을 "원본과 가장 동일"로 선택(2026-06-23). v3는 음색 이탈로 반려.
- (구) 첫 클론 `QMeYoQDjUoRfqY7gPxpu`(2분34초 샘플) — 톤 부족으로 대체됨.
- **확정 TTS 설정:** model `eleven_multilingual_v2`, stability 0.5 / similarity_boost **0.95** / use_speaker_boost true. (한국어 모델: eleven_v3, multilingual_v2, flash_v2_5, turbo_v2_5.)
- **숫자/약어 표기 정규화 필수:** TTS 오독 방지 위해 가격·연식·인치·연비·퍼센트·영어약어를 전부 한글로 표기(예: 1,966만원→"천구백육십육만 원", SUV→"에스유브이", LED→"엘이디", 13.7km→"십삼 점 칠 킬로미터", 디지털 키 2 터치→"디지털 키 투 터치").
- **풀더빙 완성 산출물:** `C:\Users\user\Documents\카카오톡 받은 파일\애드오토_2027베뉴_롱폼_더빙완성.m4a` (9분26초). 7개 챕터 개별 생성→챕터 사이 1.2초 호흡 삽입→loudnorm -16 LUFS 조립. 대본 원본: `D:\2. 애드오토\베뉴27년형 롱폼\애드오토_2027베뉴_롱폼스크립트.txt` (나레이션만 추출, 영상지시·제작메모 제외).
- **계정:** Creator 플랜, IVC·PVC 모두 가용, 보이스 슬롯 30. 키는 [[pulse-apikey-strategy]] keyring 경유.

**작업 맥락:** 대표님 요청 — 원본 길이·자연 호흡은 보존하고, 흐름을 끊는 긴 중간 공백(예: 44.0~44.9초 약 0.85초)에 복제 음성으로 빠진 대사를 채워 넣는 방식. 단순 무음 절단(_seamless 버전)은 반려됨. 대본은 대표님이 공백별로 제공 예정. 44초 공백 1건 PoC 후 전체 적용 방침. 관련 [[forge_agent]] (검증 우선·미검증 완료보고 금지).
