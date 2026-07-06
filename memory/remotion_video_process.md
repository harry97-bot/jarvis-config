---
name: remotion-video-process
description: Remotion으로 나우카/유스로그 유튜브 영상 무음 드래프트 만드는 반복 프로세스(FORGE). 템플릿=D:\grandeur-remotion.
metadata: 
  node_type: memory
  type: reference
  originSessionId: f21ec4cd-d3fc-4d9d-8576-133056f94874
---

FORGE가 스크립트 → Remotion 무음 드래프트 mp4까지 만드는 표준 절차. 최초 구현 [[grandeur-remotion-project]](D:\grandeur-remotion)를 템플릿으로 복제·재사용. 16:9 1920×1080 30fps, 보라 브랜드, Pretendard 기본.

**1. 스크립트 재구성(SPARK):** 평면 스크립트 → 리텐션 구조(오픈루프·자가진단·함정 회수). 가격·옵션 등 팩트는 한 자도 변경 금지. 씬 단위로 쪼개고 화면/자막 큐 부여.

**2. 프로젝트 스캐폴드:** package.json(remotion@^4, @remotion/cli, react18), tsconfig(moduleResolution:Bundler, jsx:react-jsx), remotion.config.ts(setConcurrency 4), src/index.ts(registerRoot)→Root.tsx(Composition id 'GrandeurVideo', SCENES를 Sequence로 이어붙임, dur=sec*fps 전달)→scenes.tsx(SCENES 배열 `{comp,sec,name}` + 씬 컴포넌트)→primitives.tsx(Stage/PhotoBg/FeatureImg/Reveal/Won/Bullet)→theme.ts(COLORS 보라 + FONT Pretendard)→assets.ts(이미지 key→{file,kind photo|feature} 맵 + staticFile).

**3. 이미지:** 카탈로그 폴더(한글 경로)에서 필요한 것만 **PowerShell로 ASCII 이름 복사** → public/img (한글 경로 빌드/staticFile 이슈 회피). assets.ts에 매핑. photo=풀블리드 켄번스, feature=밝은 카드 안에.

**4. 폰트(★함정):** Pretendard woff2를 jsDelivr **npm 경로**(`cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/woff2/...`; gh 경로는 404)로 받되, 렌더용은 반드시 **base64 인라인**. scripts/genfontcss.mjs로 woff2→src/fonts.css.ts(@font-face data URI, ~6MB) 생성 후, src/fonts.ts는 **delayRender 없이 style만 주입**. ⚠️ staticFile fetch + delayRender 방식은 다중탭 렌더에서 탭 throttle로 타임아웃→실패(정지컷은 통과해서 속기 쉬움). fetch=0이어야 안 멈춤.

**5. 씬 길이:** SCENES의 sec는 내레이션 전 placeholder(추정). 내레이션 받으면 씬별 싱크 + 각 씬 `<Audio>` 삽입 후 최종 렌더.

**6. 검증 순서(필수):** `npm install` → `npx tsc --noEmit`(무오류) → `npx remotion still GrandeurVideo out/x.png --frame=N` 여러 컷 Read로 눈 확인 → `npx remotion render GrandeurVideo out/x.mp4`(백그라운드). 렌더 후 **ffmpeg(Gyan: C:\Users\user\AppData\Local\Microsoft\WinGet\...\ffmpeg-8.1.1-full_build\bin)로 mp4에서 프레임 추출** 폰트/이미지 최종 확인.

**7. 함정 요약:** ①Git Bash 한글 인자 깨짐 → 파일 작업은 PowerShell/Node. ②Remotion 폰트 delayRender throttle → 인라인. ③background 렌더는 pipe(|tail)가 exit code 가려 실패를 성공처럼 보이게 함 → mp4 존재/크기로 실검증.

**8. ★AI 티 제거 = footage-first (2026-07-06 핵심 교훈):** 그라디언트+카드+칩+큰 텍스트 = AI 슬라이드 룩. 트랜지션·그레인 얹어도 안 고쳐짐. 진짜 해법 = **실사 영상을 배경으로, 자막은 방송형 로어서드로 얹기**. 정지 카탈로그 사진을 **xAI Grok Imagine으로 실사 영상 클립화**해서 B롤로 씀. cine.tsx(FootageBg=OffthreadVideo 풀블리드+그레이드+스크림+비네트, LowerThird, StatRow, Letterbox). 데이터(가격)는 카드 대신 **어두운 좌측 스크림 + 에디토리얼 리스트**.

**9. xAI Grok Imagine 영상 생성(image-to-video, ⚠️폐기·참고보존):** POST `https://api.x.ai/v1/videos/generations` (Bearer XAI키), body `{model:"grok-imagine-video", prompt, image:{url:"data:image/png;base64,..."}, duration:1-15, aspect_ratio:"16:9", resolution:"720p"|"1080p"}`. **image는 반드시 `{url:...}` 객체**(문자열 주면 422). 비동기: `{request_id}` → `GET /v1/videos/{id}` 폴링(status "done" → video.url, 임시 URL 즉시 다운로드). 6초 720p ~$0.42, 오디오 포함 생성. 키 D:\xai-api-key.txt. 배치=동시 발주 후 일괄 폴링(scripts/xai_batch.mjs). ⚠️대표님이 "가식적(uncanny)"이라 반려 → **AI 생성 영상 폐기, 실사 카탈로그 사진 시네마틱 편집이 낫다.** 코드만 참고 보존.

**10. ★TTS 내레이션 싱크(완성형 레퍼런스 = BtcLongform, 2026-07-06):** `src/narration.json`(섹션별 text) → `scripts/tts.mjs`(ElevenLabs `eleven_multilingual_v2`, `previous_text`/`next_text`로 문맥 전달, stability 0.5·similarity 0.85, 3회 재시도) → `public/audio/{id}.mp3` → ffprobe로 실측 → `src/durations.json`(total+섹션별 dur) → 씬 `sec`를 실측 길이로 싱크 + `<Audio src={staticFile(...)}/>` 삽입. BtcLongform=11섹션 463초 렌더 완료(out/btc-longform.mp4). 그랜저 내레이션도 이 절차 그대로.

**11. 템플릿 다중 컴포지션화:** D:\grandeur-remotion는 이제 단일 영상이 아니라 재사용 템플릿. `src/Root.tsx`에 **3개 Composition**(GrandeurVideo=자동차, BtcChart=코인차트 PoC, BtcLongform=코인 롱폼) 등록. 신규 영상 = Root.tsx에 `<Composition>` 추가 + 전용 tsx. 전체 매뉴얼 = **D:\grandeur-remotion\REMOTION_WORKLOG.md**, 스킬 = `remotion-video`(C:\Users\user\.claude\skills\remotion-video). 백업 zip = D:\backups\grandeur-remotion_backup_2026-07-06.zip.
