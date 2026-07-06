---
name: remotion-video
description: >
  FORGE의 Remotion(React/TypeScript 코드 기반) 유튜브 영상 제작 스킬. 스크립트 → 씬 스캐폴드 → 실사/카탈로그
  사진 시네마틱 편집 → Pretendard 인라인 폰트 → ElevenLabs TTS 내레이션 싱크 → remotion render로 mp4를
  뽑는 완성형 파이프라인. 나우카/유스로그(자동차)·카잇슈/COINS(코인 차트) 등 다채널 코드 영상에 재사용.
  템플릿 = D:\grandeur-remotion (컴포지션 GrandeurVideo/BtcChart/BtcLongform). 영상 제작·렌더·내레이션
  싱크·Remotion 요청 시 로드. human-edit 스킬과 함께 사용한다.
metadata:
  type: skill
  axis: FORGE
  version: 1.0.0
---

# Remotion 코드 기반 영상 제작 (FORGE)

React/TypeScript로 유튜브 영상을 코드로 렌더한다. 정지 슬라이드가 아니라 **시네마틱 편집 + 내레이션 싱크**가 목표.
이 스킬은 절차·규칙만 담는다. 실코드 템플릿은 **`D:\grandeur-remotion`**(REMOTION_WORKLOG.md 동봉) — 항상 이걸 복제해 시작.

## 언제 이 스킬을 쓰나
- 나우카/유스로그/에드오토/차타고가자/오토트리 자동차 영상, 카잇슈/COINS 코인 차트 영상 등 **코드 기반 영상 제작·렌더**.
- 스크립트를 받아 영상화, 기존 영상에 **내레이션 싱크**, 폰트/렌더 이슈 디버깅.
- ffmpeg 로컬 켄번스 파이프라인([[kaitssue_video_pipeline]])과 **다르다** — 이건 Remotion(React).

## 규격 기본값
16:9 · 1920×1080 · 30fps · Pretendard(보라 브랜드 `theme.ts`). `human-edit` 스킬 병행 필수.

## 표준 절차
1. **스크립트 재구성(SPARK):** 평면 → 리텐션 구조(오픈루프·자가진단·함정 회수). **팩트(가격/옵션/스펙)는 한 자도 변경 금지.** 씬 단위로 쪼개고 화면/자막 큐 부여.
2. **스캐폴드:** `D:\grandeur-remotion` 복제. `src/Root.tsx`에 `<Composition>` 추가 → 전용 `*.tsx`에 씬 작성 → `scenes.tsx`의 `SCENES` 배열 `{comp, sec, name}`로 이어붙임(`Root.tsx`가 `dur=sec*fps`로 Sequence 생성).
3. **이미지:** 카탈로그(한글 경로)에서 필요한 것만 **PowerShell/Node로 ASCII 이름 복사** → `public/img`, `assets.ts` 매핑. (한글 경로 빌드/staticFile 이슈 회피)
4. **비주얼 = footage/photo-first:** 카드·칩·그라디언트·큰 텍스트 = "AI 슬라이드 룩" 금지. 실사/카탈로그 사진을 **풀블리드 시네마틱(강한 켄번스+패럴럭스) + 방송형 로어서드 + 레터박스 + 필름그레인**(`cine.tsx` PhotoCine/LowerThird/StatRow/Letterbox). 데이터는 카드 대신 어두운 좌측 스크림 + 에디토리얼 리스트.
5. **폰트:** `fonts.css.ts`(base64 인라인) 재사용. 새로 받을 땐 jsDelivr **npm 경로**(`pretendard@1.3.9`; gh 경로는 404) → `scripts/genfontcss.mjs`로 woff2→인라인. `fonts.ts`는 **delayRender 없이 style만** 주입.
6. **내레이션(선택, 완성형 레퍼런스 = BtcLongform):** `src/narration.json`(섹션별 text) 작성 → `scripts/tts.mjs` 실행(ElevenLabs `eleven_multilingual_v2`, `previous_text`/`next_text`로 문맥 전달, stability 0.5 / similarity 0.85) → `public/audio/*.mp3` + ffprobe 실측 `durations.json` → 씬 `sec`를 실측 길이로 싱크 + `<Audio src={staticFile(...)}/>` 삽입.
7. **검증(필수 순서):** `npm install` → `npx tsc --noEmit`(무오류) → `npx remotion still <id> out/x.png --frame=N` 여러 컷 눈 확인 → `npx remotion render <id> out/x.mp4`(백그라운드) → ffmpeg(Gyan 풀빌드 풀경로)로 프레임 추출 최종 확인.

## ★함정 (반복 실패 방지)
1. **폰트 delayRender throttle** — 다중탭 렌더에서 백그라운드 탭 타이머 throttle로 delayRender가 안 풀려 렌더 실패. 정지컷(단일탭)은 통과해서 속기 쉬움. → **base64 인라인 + delayRender 없이 style만**. fetch=0이면 안 멈춤.
2. **Git Bash 한글 인자 깨짐** → 파일/경로 작업은 PowerShell/Node.
3. **background 렌더 pipe가 exit code 가림**(`| tail`) → mp4 **존재/크기**로 실검증(성공처럼 보이는 실패 주의).
4. **AI 슬라이드 룩** — 트랜지션·그레인으로 안 고쳐짐. 근본해법 = footage/photo-first(§4).
5. **AI 생성 영상 uncanny** — xAI Grok Imagine 영상은 대표님이 "가식적"이라 반려·폐기. **진짜 제품 사진의 시네마틱 편집이 낫다.** (xAI 배치 코드 `scripts/xai_*.mjs`는 기술 참고용 보존)
6. **ffmpeg** = Gyan 풀빌드 풀경로 `C:\Users\user\AppData\Local\Microsoft\WinGet\...\ffmpeg-8.1.1-full_build\bin`.

## 핵심 교훈
- AI 티 제거 = footage/photo-first. · AI 생성영상 < 실사 사진 시네마틱 편집. · 렌더 안정성 = 네트워크 fetch 0. · 완성형 레퍼런스는 BtcLongform(스크립트→TTS→싱크→렌더 전 과정).

## 연동
- **SPARK**(스크립트) → 본 스킬(제작) ← **PULSE**(내레이션 TTS, [[pulse_apikey_strategy]]) · **COINS**(코인 차트 데이터/해설) · **human-edit**(편집 크래프트).
- 상세 작업일지: `D:\grandeur-remotion\REMOTION_WORKLOG.md`. 메모리: [[remotion-video-process]], [[grandeur-remotion-project]].
