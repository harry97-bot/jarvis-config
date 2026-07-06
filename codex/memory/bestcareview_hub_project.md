---
name: bestcareview-hub-project
description: "대표님이 D:\\nowcar-platform에 구축 중인 'EIDON AI'(자동차 찐 매니아들의 성지) 플랫폼 — 내부 대시보드+외부 커뮤니티+해리슨 챗봇, 유튜브 실시간 연동. 도메인 eidon.ai.kr(가비아)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 7e569dbe-30a0-489d-9bdf-bdf2a78214d5
---

## ★ v2 대전환 (2026-06-05) — 「(주)나우카 JARVIS 시스템」
EIDON AI(익명 공개 커뮤니티) → **나우카 4채널 임직원/담당자 전용 운영 플랫폼**으로 전환.
- **메인 `/`** = 「(주)나우카 JARVIS 시스템」 로그인 랜딩 + 회원가입. **외부 영역은 `/feed`로 이전**(로그인 필수).
- **인증 2종**: ① 전략기획부(하드코딩, role=strategy): 대표님·정서호대표님(admin), 편집자(staff@nowcar.kr). 내부(/dashboard,/admin) 접근 가능. ② 회원(role=member): 회원가입(`/api/auth/signup`)→**관리자 승인**(`/api/members` PATCH, /admin의 회원승인 섹션)→로그인. 외부(/feed)만 가능. 회원 DB `MEMBERS_DB=37601602-5c3e-8185-a8f4-d4e5c6db50bc`(status pending/approved/rejected). 비번 sha256(`hash.ts`, salt 코드내장).
- **챗봇 → JARVIS**(`ChatbotWidget`, `/api/chat`): 무료견적·무료상담전화 **제거**. **담당자연결전화 010-2244-0598 + 카카오톡 채널 '카잇슈'(http://pf.kakao.com/_ZlxosX)** 추가. JARVIS 페르소나(영국 집사풍). **영업 실전 스크립트 매뉴얼 지식 탑재**(`sales-manual.ts`, PDF 59p 추출, system에 prompt-caching). "실전 스크립트 예시" 요청 시 "(이름)님, 실전 스크립트 예시를 알려드릴게요."로 시작. userName 전달.
- **InternalShell**: role!=="strategy"면 /feed로 차단. 관리자 nav는 user.admin.
- **외부 메뉴 4종 (Phase 2 — 완료)** `/feed`:
  - **전체영상** = CommunityFeed(채널·포맷 필터, 댓글 DB).
  - **채널구성** = `ChannelStatsView`(/api/youtube/stats) — 4채널 구독자·총조회수·주간조회수 + 주별 그래프.
  - **촬영·편집 일정표** = `ScheduleCalendar`(/api/schedule, `SCHEDULE_DB=37601602-5c3e-818c-a8e7-cc5ff4c7b7a5`) — 월 캘린더, 주말 빨강, 4채널 태그, 전략기획부(canEdit)만 등록/삭제.
  - **스크립트 제작** = `ScriptStudio`(/api/script) — 자동차 장기렌트 전문 숏폼≤45s/롱폼≤10min, 컷 타이밍 표기, **PDF·이미지 업로드→Claude document/image 블록으로 분석**(4MB 이하), navigator.clipboard로 복사(NoCopyGuard 우회).
  - **자비스 소개** = `AboutJarvis` — 조각상 이미지(`public/jarvis-main.png`) + 작가-신(作家-神) 메타포 소개 + **최초의 개발자: NoNamed** 명시.
  - **게임** = `GameView` — 「8비트 점령전(팀 탭 배틀)」. 15:15(30명) 자동배정, 관리자 시작→10분 연타, 줄다리기 점령 바, 승패. 8비트 한글폰트 Galmuri(globals.css `@import`), `.pixel`/`.pixel-box` 유틸. **관리자(user.admin)만** 시작/종료/초기화. 백엔드 = **Vercel KV(Upstash Redis)** 필수(`KV_REST_API_URL`/`KV_REST_API_TOKEN`, `src/lib/kv.ts` Upstash REST 래퍼, `src/lib/game.ts`, `/api/game` GET상태·POST join/tap/admin). 1.2초 폴링 + 탭 배치 전송(0.9초). KV 미연결 시 "준비 중" graceful.
- 메인 로그인 `/`도 JARVIS 조각상 풀스크린 배경.
- **Phase 3 (다음 후보)**: 회원 승인 이메일 알림, httpOnly 세션+미들웨어 라우트보호, 일정표 권한 서버검증, 챗봇 로그 KV화.

**EIDON AI · 자동차 찐 매니아들의 성지** — (주)나우카 4채널 통합 플랫폼. 위치 `D:\nowcar-platform` (Next.js 16, Tailwind v4, App Router, TS). 폴더명 nowcar-platform. 브랜드명 변천: NOWCAR HUB → BESTCAREVIEW HUB → **EIDON AI**(현재). 도메인 **eidon.ai.kr** 예정(등록처 **가비아** — 배포 시 Vercel 도메인 추가 + 가비아 DNS의 A/CNAME 설정).

**구성**
- 외부(공개·익명) `/` : 실시간 커뮤니티 피드. 4채널(@now_car 나우카, @chatagogaja 차타고가자, @add_auto 애드오토, @autotree 오토트리)의 **실제 유튜브 영상**을 채널별·포맷별(가로/숏폼) 필터로 표시. 숏폼=릴스형 세로 임베드, 가로=와이드 임베드. 우하단 원형 AI 챗봇 **해리슨(HARRISON)**(채널톡 스타일).
- 해리슨 챗봇: 인트로 "안녕하세요, 저는 해리슨이에요…". 견적 직접 산정 금지 → **무료견적 신청 폼**(성함/업체명·연락처·차종·상담시간 + 필수동의 2종: 개인정보, 마케팅수신). **무료상담전화 토글 1666-3230**. **영상 클릭 시 챗봇 자동 오픈 + 그 영상과 연동**(영상 소개/요약/부가/추가 설명 — 현재 영상 description 기반 목업, 2차 Claude 요약으로 교체). 컨텍스트 공유는 `VideoChatProvider`. 두뇌 Claude(`ANTHROPIC_API_KEY`, claude-haiku-4-5).
- 내부(인증) : `/login` 직원 로그인(목업, admin@nowcar.kr/nowcar) → `/dashboard` 4채널 KPI·주간차트·파이프라인 칸반·액션·알림·시그니처, `/admin` 연동상태·운영자동화·직원관리. 노션 「나우카 4채널 운영허브」 5개 DB 구조 반영.

**커뮤니티 검열/보안**(`src/lib/moderation.ts`, `NoCopyGuard`, `CommentSection`, `ShortsFeed`): 댓글·대댓글 시스템(익명). 링크 등록 차단, 전체 복사/우클릭/드래그 차단(입력필드 예외), **전화번호 형태(휴대폰·지역번호·1666류) 입력 시 익명유저 영구차단**(localStorage+서버 명단). 외부 임베드 유입 차단 헤더(`next.config.ts`: X-Frame-Options SAMEORIGIN, CSP frame-ancestors 'self'). ⚠️ **Referrer-Policy는 반드시 `strict-origin-when-cross-origin`** — `no-referrer`로 하면 유튜브 임베드가 오류153으로 깨짐. **숏폼은 세로 스냅 피드(한 화면에 하나씩, `ShortsFeed`)**. 관리자페이지(`/admin`)에 **챗봇 사용 로그 + 영구차단 명단** 표시(`/api/chatbot-log`, `/api/moderation/ban`, 인메모리 `server-logs.ts`).

**인증/로그인**: 서버 검증 `/api/auth/login`(비밀번호는 `.env.local`의 `AUTH_*`에만, 클라이언트 노출 X). 계정 2개 — 관리자=대표님(mohae8282@gmail.com), 직원=보조편집자(staff@nowcar.kr). 비번은 secret.txt(`C:\Users\user\Documents\secret.txt`) 출처. 로그인창 데모계정 안내 박스 제거됨. (2차: httpOnly 서명쿠키+미들웨어로 라우트 보호)

**해리슨 실두뇌**: `/api/chat`(서버) → Anthropic Messages API(fetch, 모델 `ANTHROPIC_MODEL`). 가드: 견적 직접 산정 금지→상담원/1666-3230/무료견적 폼 유도, 영상 컨텍스트 주입(title+description). ChatbotWidget이 호출(타이핑 표시). 검증 완료(가드 정상).

**대시보드 데이터원(2026-06-04)**: KPI(구독자·주간 총조회수=최근7일 업로드 조회·총업로드수·누적조회) + 주간 조회수 추이 차트 = **YouTube Data API**(`/api/youtube/stats`, `getChannelStats` — channels.list statistics + 업로드 주별 집계). 파이프라인·액션·알림·시그니처 = **노션 라이브**(`/api/notion/dashboard`, 30초 폴링 + 양방향 쓰기 `/api/notion/page`). 파이프라인 37건 전부 표시(상태 드롭다운=노션 쓰기), 액션 완료체크=노션 쓰기.

**직원 관리 CRUD**: `/api/staff`(GET/POST/PATCH/DELETE) → **노션 DB 영구 저장**(`STAFF_DB=37601602-5c3e-817e-9720-f14304ff26ae`). 관리자(role=admin)만 수정·삭제·추가 UI. 시드 5명(정서호대표님·대표님·보조편집자·박PD·최촬영).
**챗봇 로그/차단 명단도 노션 DB 영구화**: 챗봇로그 `LOG_DB=37601602-5c3e-8131-b542-f7116bdefe5b`(`/api/chatbot-log`), 차단명단 `BAN_DB=37601602-5c3e-810c-9929-c100add94f60`(`/api/moderation/ban`). 함수는 notion.ts의 nStaff*/nLog*/nBan*. 구 인메모리 staff-store.ts·server-logs.ts는 미사용.
⚠️⚠️ **인코딩 교훈 2가지**: (1) **Vercel 환경변수는 비ASCII(한글)를 런타임에 Latin-1로 깨뜨려 주입** → 표시용 한글(이름 등)은 env 말고 **소스 코드에 직접** 둘 것(로그인 라우트 name은 하드코딩). (2) **PowerShell Invoke-RestMethod는 UTF-8 JSON 응답을 Latin-1로 잘못 디코딩**해 한글이 깨져 보임 → 한글 데이터 검증은 **Node 또는 브라우저(eval)**로 할 것. 노션에 PowerShell ConvertTo-Json로 한글 값 쓰면 깨지므로 **브라우저/Node로 write**.

**영상별 익명 댓글**: `comments.ts` `commentsFor(videoId)` — 영상ID 해시로 결정적 생성, 영상마다 다른 3~5개(실사용자풍 기본 댓글). **+ DB 영구 저장**: 사용자 작성 댓글은 노션 「EIDON AI 커뮤니티 댓글」 DB(`37601602-5c3e-8111-8327-f32da51ceab2`, ASCII 속성 content/videoId/videoTitle/anon/parentId)에 저장. `/api/comments`(GET ?videoId / POST, 서버측 링크·전화번호 검열). CommentSection이 기본댓글+DB댓글 병합 → **videoId 기준이라 전체/숏폼/롱폼 어디서 열어도 동일 댓글(호환)**. ⚠️ 교훈: 노션 속성명은 **반드시 ASCII로** — 한글 속성명은 유니코드 정규화(NFC/NFD) 불일치로 "property not found" 발생.

**유튜브 연동**: `src/lib/youtube.ts`(Data API v3, 핸들→ID 해석, 숏폼 자동분류=길이≤60s+/shorts/ HEAD), `/api/youtube/webhook`(WebSub 실시간 푸시 수신), `/api/youtube/subscribe`(허브 구독), `/api/youtube/feed?live=1`(폴링). 키는 `.env.local`(`YOUTUBE_API_KEY`, `ANTHROPIC_API_KEY`) — 서버 전용, 커밋·배포 제외.

**상태(2026-06-04 — 공개 배포 완료)**: Vercel 프로덕션 배포됨. 팀 `jarvis-nowcar-team`, 프로젝트 `nowcar-platform`(projectId `prj_mWfWj7ZWNeka6CzqiuI2UyWQb9ep`). URL **https://nowcar-platform.vercel.app** (공개·인증벽 없음). 환경변수 12종 프로젝트 영구 저장(production). 로그인·Claude·실영상 모두 프로덕션 검증 완료.
- **도메인**: `eidon.ai.kr` 프로젝트에 추가됨. **가비아 DNS에 `A @ 76.76.21.21` 추가 필요**(현재 NS는 가비아 유지). 추가 후 Vercel 자동 검증+SSL.
- **실시간 푸시 점화됨**: `/api/youtube/subscribe` 호출로 4채널 WebSub 구독(HTTP 202). 콜백 `https://nowcar-platform.vercel.app/api/youtube/webhook`. 채널맵 `UCjOExsGOSGjmLMlvvVYHHWA:nowcar,UCH-S3iLZJnEbsKJmHMQwFtg:chata,UCQnztw_yOlqAj-dKNRIqYNw:addauto,UC8NdZPs719fSETr63Z-KJzQ:autotree`. ⚠️ WebSub 구독은 ~5일 만료 → cron으로 주기 재구독 필요(2차).
- ⚠️ **배포 교훈**: PowerShell stdin 파이프로 `vercel env add` 시 값에 **UTF-8 BOM 주입**돼 키·비번 오염(로그인 401·API 깨짐). → **Vercel REST API**(`POST /v10/projects/{id}/env?upsert=true&teamId=`, body는 ConvertTo-Json로 \uXXXX 이스케이프)로 덮어쓰면 깨끗함. 배포는 `--scope jarvis-nowcar-team` 필수(개인계정 스코프 불가).
- VERCEL_TOKEN은 `.env.local`에 있음(배포 후 vercel.com/account/tokens에서 삭제 가능).

**dev 서버**: `D:\.claude\launch.json`의 `nowcar-dev`. ⚠️ 미리보기 MCP 프로세스 PATH에 node 없음 → runtimeExecutable에 `node.exe` 절대경로 사용. Node는 winget으로 설치됨(C:\Program Files\nodejs).

**2차 TODO**: 노션 양방향 라이브 연동, HARRISON Claude 실연동, 유튜브→스레드·인스타 자동게시 파이프라인, 수신저장소 KV/DB화(현재 인메모리), 실제 인증/RBAC.
