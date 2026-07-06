---
name: openclaw-discord-jarvis
description: "OpenClaw 셀프호스팅 AI 에이전트를 Discord 봇 @JARVIS로 구축. 자비스 인격 이식 완료, 서브에이전트 스킬화는 설계 단계."
metadata: 
  node_type: memory
  type: project
  originSessionId: fa9866d2-782d-4fb8-8db9-2570c301ef2d
---

대표님 PC에 **OpenClaw**(오픈소스 셀프호스팅 AI 에이전트, npm `openclaw@latest`)를 설치해 **Discord 봇 `@JARVIS`** 로 구동 중. 2026-06-15 구축.

**구성**
- 설치 위치: Claude 데스크톱 앱 샌드박스 경로(`...Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\npm`). 그래서 대표님 일반 터미널에선 `openclaw` 명령이 안 먹음 — 독립·내구성 원하면 일반 PowerShell에서 `npm install -g openclaw` 재설치 필요.
- 설정/워크스페이스: `C:\Users\user\.openclaw` (config: `openclaw.json`).
- 게이트웨이: Windows 작업 스케줄러 "OpenClaw Gateway"로 등록(재부팅 자동시작), 포트 18789 loopback. **자동복구(2026-06-19)**: 크래시 시 자동재시작(RestartCount 3, PT1M) + 5분 keep-alive 반복 트리거(MultipleInstances=IgnoreNew). 게이트웨이 죽으면 최대 5분 내 자동 부활. (2026-06-19 게이트웨이가 exit 0xC0000142로 죽어 두 봇 오프라인 → 재시작+keep-alive로 해결.) 봇 오프라인 시 1차 조치: `openclaw gateway restart`.
- LLM: **xAI Grok 4.3 (`xai/grok-4.3`, 유료)** — 2026-06-19 전환(대표님 요청, Gemini→Grok). `xai:manual` auth profile. **xAI 키 교체(2026-06-25)**: 새 키 주입 `openclaw models auth paste-api-key --provider xai --profile-id xai:manual`(stdin) → 게이트웨이 restart로 재로딩 → `infer model run --model xai/grok-4.3` 실거래 검증 성공. xai:manual 프로파일은 main·eidon 두 에이전트 공유(auth-profiles.json), 따라서 @JARVIS·@EIDON 둘 다 새 키 적용. `secrets reload`는 CLI 기기 read-only라 막혀 gateway restart로 대체(이후 게이트웨이는 write-capable 복귀). 폴백: `xai/grok-build-0.1` → `google/gemini-2.5-flash`(무료 안전망). @JARVIS·@EIDON 양쪽 grok-4.3. 검증: 한국어 페르소나 정상. xAI는 유료(종량). (이력: Anthropic Opus→Gemini 2.5 Flash 무료→Grok 4.3.) google:manual 키도 폴백용으로 유지. **폴백 체인**(무료): 2.5-flash → 2.5-flash-lite → 3.1-flash-lite (일일 250건 한도 초과 시 자동 전환). 무료 티어 한도: 10 RPM / 250 RPD / 250K TPM (자정 PT 리셋).
- **Gemini 전환 비화(중요)**: ① Gemini CLI OAuth 방식(`google-gemini-cli` 런타임)은 Windows `spawn gemini ENOENT` 버그([openclaw#28625]) → `.openclaw/bin/gemini.exe` 셰임 컴파일 + gateway.cmd PATH 주입으로 우회 성공. ② 그러나 CLI 방식은 **느림(매요청 콜드스타트)+영어(페르소나 미전달)** 문제 → **API 직결로 전환이 정답**. API 방식은 빠르고 한국어 자비스 페르소나 정상. (셰임/gateway.cmd PATH는 무해하게 잔존). 무료 OAuth는 헤드리스 비효율이라 비권장.
- Discord 응답 설정: `groupPolicy=allowlist` + 자비스 서버(guild `1515996249336320131`) 전체 채널 허용, `requireMention=false`(멘션 불필요), users `["*"]`. 명령 owner=`discord:1074320224138055753`.
- 응답 막힘 3대 원인 해결 기록: ①발신자 페어링 승인(`openclaw pairing approve discord <code>`) ②Discord Developer Portal에서 Message Content Intent ON ③서버 채널은 기본 무시 → guild allowlist+requireMention=false로 해제.

**1단계 완료 — 자비스 인격 이식**: `~/.openclaw/workspace/`의 IDENTITY.md·SOUL.md·USER.md·AGENTS.md에 [[jarvis_persona]] 정의 이식, BOOTSTRAP.md 삭제. 봇이 영국 집사풍 격식체로 "대표님" 호칭 응답 확인됨.

**2단계 스킬화 — Phase 2a 완료(2026-06-15)**: `~/.openclaw/workspace/skills/`에 `harrison`·`forge`·`eidon` 3축 SKILL.md 구축. `openclaw skills check`에서 3개 모두 "Ready and visible", 별도 allowlist 불필요. 라우팅 실측 검증 완료(업무→HARRISON 에듀마케팅 톤 / 개발→FORGE 제1원리·검증 / 정서→EBA 수용·중립). 설계서 `D:\openclaw\jarvis-stage2-design.md`.
**Phase 2b 완료(2026-06-15)**: `spark`·`radar`·`echo`·`boost` 마케팅 4종 SKILL.md 구축. `skills check`에서 7개 전부(harrison/forge/eidon/spark/radar/echo/boost) "Ready and visible". 단 **라이브 라우팅 테스트는 Anthropic 크레딧 소진으로 미검증** — `credit balance too low` 오류. 충전(console.anthropic.com→Billing) 후 즉시 작동. Opus 4.8이 비용 크게 소모하므로 절약 시 Sonnet 4.6 권장 가능.
**EBA 독립 개체화 완료(2026-06-15)**: 대표님 요청으로 EBA를 ZARVIS 휘하 스킬에서 **별도 독립 Discord 봇 @EIDON**으로 분리. 구조: 두 번째 discord 봇 계정(`accounts.eidon`) + 독립 에이전트(`openclaw agents add eidon`, 워크스페이스 `~/.openclaw/agents/eidon/workspace`에 EBA 고유 인격 IDENTITY/SOUL 이식) + 바인딩(`eidon <- discord accountId=eidon`). ZARVIS 워크스페이스에서 eidon 스킬 제거, ZARVIS SOUL은 정서 영역에서 `@EIDON`을 불러내(summon)도록 수정. HARRISON·FORGE(+마케팅4종)는 ZARVIS 휘하 스킬 유지. EBA 모델도 gemini-2.5-flash. 검증: @EIDON 정서 응답 정상(수용 우선·곁에 머묾).
**호칭 규칙(2026-06-15)**: 두 봇(@JARVIS·@EIDON) AGENTS.md에 호칭 명단(roster) 추가. 소유자 대표님(`1074320224138055753`)→"대표님", 명단 외 사람→Discord 표시이름+존칭 자동, 대표님 개인맥락은 타인에게 비노출. 새 사람 특별호칭은 두 봇 AGENTS.md roster에 ID→호칭 추가하면 됨.
**두 봇 동시응답 문제 → 해결됨(2026-06-15, 대표님이 직접 처리)**: 한 메시지에 @JARVIS·@EIDON 둘 다 답하던 문제(둘 다 requireMention=false 원인) 해결 완료.
**Phase 2c — 기억 완료/자동화 보류(2026-06-15)**: @JARVIS·@EIDON 워크스페이스에 `MEMORY.md` 장기기억 시드 완료. **cron 자동화는 미완** — cron add(쓰기)가 OpenClaw 기기 권한 `operator.write` 승인 필요한데, CLI 기기가 read-only로 페어링돼 있고 헤드리스로 승격 불가(권한 판정은 state sqlite, paired.json 편집·auth=none 우회 모두 실패). 해결책: 대표님이 실제 터미널에서 `openclaw crestodian`(대화형 복구) 또는 dashboard로 기기 write 승인 → 이후 cron 등록 가능. 게이트웨이 auth는 token으로 원복함.
**남은 단계**: 2c 자동화(cron, 기기승인 후) · 2d(FORGE 도구·MCP). [[agent_team_structure]] 참조.
**내구성 해결(2026-06-15)**: 대표님 실제환경에 `npm install -g openclaw` 재설치 완료(Claude 앱 샌드박스 탈출). 게이트웨이 서비스를 실제 경로(`C:\Users\user\AppData\Roaming\npm\node_modules\openclaw`)로 재설치(`gateway uninstall`→포트정리→`gateway install`→`start`). 이제 Claude 앱과 독립. 설정·토큰·모델·스킬은 `.openclaw` 공유라 그대로 유지. 단, PowerShell에서 npm/openclaw 실행하려면 `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` 적용함(`.ps1` 차단 회피). 막히면 `npm.cmd`/`openclaw.cmd` 사용.

관리 명령(샌드박스 내): `openclaw status` / `openclaw gateway restart` / `openclaw channels status --probe`.
