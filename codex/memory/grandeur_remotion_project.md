---
name: grandeur-remotion-project
description: "D:\\grandeur-remotion — 더 뉴 그랜저 옵션추천 유튜브 영상(Remotion). 유스로그 브랜드, 14씬."
metadata: 
  node_type: memory
  type: project
  originSessionId: f21ec4cd-d3fc-4d9d-8576-133056f94874
---

FORGE가 2026-07-06 구축. 유스로그 채널용 "더 뉴 그랜저 옵션 추천" 유튜브 영상을 **Remotion(React/TS 코드 기반 영상)** 으로 제작. 대표님 요청으로 스크립트 재구성(1%/99% 자가진단 + 함정 오픈루프 구조) 후 영상화.

**D:\grandeur-remotion** — Remotion v4, 16:9 1920×1080 30fps. 브랜드=**보라색**, 폰트=**Pretendard**(public/fonts, jsDelivr npm 경로 `pretendard@1.3.9`로 받음; gh 경로는 404). 컴포지션 id `GrandeurVideo`, 14개 씬(src/scenes.tsx): 콜드오픈(99%vs1%)·인트로·가격표·프리미엄함정·익스기본·1%자가진단·캘리기본·2열통풍·넣을것2개·뺄것3개·블랙잉크·유형별6·요약·CTA(카톡). 팩트(트림/가격/옵션/실구매가) 전량 보존.

이미지: **D:\편집자소통폴더\편집자소통폴더\제조사\현대자동차\더 뉴 그렌저\카탈로그v2**(58장, 폴더명 '그렌저' 오타 주의)에서 28장을 ASCII 이름으로 public/img에 복사(src/assets.ts 매핑). 스크립트에 맞춰 배치.

구조: src/index.ts→Root.tsx(Composition)→scenes.tsx(SCENES 배열 {comp,sec})→primitives.tsx(Stage/PhotoBg/FeatureImg/Reveal/Won/Bullet)·theme.ts·fonts.ts(delayRender로 Pretendard 로드)·assets.ts.

검증 완료: npm install(188pkg)·tsc 무오류·정지컷 6장 렌더 확인(콜드오픈/가격/자가진단/넣을것/유형별/CTA 모두 양호). 프리뷰 `npm run dev`(Remotion Studio), 렌더 `npm run render`.

**렌더 성공(2026-07-06):** out/grandeur.mp4 57.8MB, 5분52초(352s), 10560프레임. 프레임 추출 검증(ffmpeg Gyan: C:\Users\user\AppData\Local\Microsoft\WinGet\...\ffmpeg-8.1.1-full_build\bin) 폰트·이미지 정상. 무음 드래프트 대표님께 전달함.

⚠️ **폰트 함정(중요):** Remotion 다중탭 렌더에서 delayRender가 백그라운드 탭 타이머 throttle로 안 풀려 렌더 실패 반복. 정지컷(단일탭)은 통과하지만 전체 렌더는 실패. 해결=**폰트를 base64로 번들 인라인**(scripts/genfontcss.mjs → src/fonts.css.ts, 6MB) + **delayRender 없이** style만 주입(src/fonts.ts). 네트워크 fetch 0 → 절대 안 멈춤. staticFile 폰트 fetch 방식은 렌더에서 쓰지 말 것.

**★최종 방향(v4, 2026-07-06):** 대표님이 xAI 생성 영상을 **"너무 가식적(uncanny)"** 이라 반려 → **AI 영상 전면 폐기, 진짜 현대 카탈로그 사진만 사용.** 단 v1/v2의 슬라이드 실수는 반복 안 함 = **카탈로그 사진을 풀블리드 시네마틱(강한 켄번스+패럴럭스)+방송형 로어서드+레터박스+그레인**(cine.tsx PhotoCine). 시네마틱 자막 언어(v3)는 유지하되 배경만 영상→실사 사진. 교훈: **AI 생성 영상보다 진짜 제품 사진의 시네마틱 편집이 낫다.** (아래 v3 xAI 파이프라인은 폐기했지만 기술 참고용 보존)

**footage-first 재설계(2026-07-06, v3, 폐기):** v1/v2(그라디언트+카드)가 "AI 슬라이드"라 대표님이 반려. 근본 해결 = **실사 영상 기반**. 카탈로그 사진 12장을 **xAI Grok Imagine으로 6초 실사 클립화**(public/clips/c_*.mp4, hero·calliFront/Side/Rear/Interior·interiorWide·visionRoof·ventSeat·doorCurtain·ergoSeat·hud·grille). scenes.tsx 전면 재작성: FootageBg(풀블리드 영상)+LowerThird/StatRow(방송형 자막)+레터박스+필름그레인. 카드·칩·그라디언트 전부 제거. 15씬. cine.tsx 신설. 정지컷 검증 결과 "진짜 자동차 리뷰 영상" 룩 확인. xAI 키=D:\xai-api-key.txt(대표님 승인 배치 생성 ~$5). 상세 [[remotion-video-process]] §8-9. `human-edit` 스킬(2026-07-06 신설, FORGE·REEL 공용) 원칙 적용.

**미완:** 그랜저 내레이션 오디오(대표님 후첨부) → 받으면 씬별 sec 싱크 + `<Audio>` 추가 후 최종본 렌더. 현재 씬 길이 placeholder. 진행자명 '민욱', CTA=카톡. Remotion 파이프라인(로컬 ffmpeg 방식 [[kaitssue_video_pipeline]]와 다름). ※내레이션 싱크 완성형 절차는 같은 폴더 BtcLongform에서 이미 검증됨(narration.json→tts.mjs→durations.json) — [[remotion-video-process]] §10 그대로 적용.

**폴더 확장(2026-07-06):** D:\grandeur-remotion는 그랜저 전용이 아니라 **다중 컴포지션 재사용 템플릿**으로 성장. Root.tsx에 GrandeurVideo 외 **BtcChart·BtcLongform(코인, COINS 연동)** 추가. 전체 매뉴얼 D:\grandeur-remotion\REMOTION_WORKLOG.md, 스킬 `remotion-video` 신설. 소스+에셋 백업 zip = D:\backups\grandeur-remotion_backup_2026-07-06.zip(node_modules·out 제외 74MB).
