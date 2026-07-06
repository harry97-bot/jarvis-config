---
name: pulse-apikey-strategy
description: PULSE의 ElevenLabs API 키 내장 전략 — B안(계층적 Key Resolver) 확정.
metadata: 
  node_type: memory
  type: project
  originSessionId: 39ff08dc-c72b-477c-bbef-218372d25d25
---

PULSE 사운드 에이전트의 ElevenLabs API 키 내장 방식은 **B안(계층적 Key Resolver)**으로 확정되었다(2026-06-23).

핵심: 키 값을 스킬 파일에 평문으로 박지 않고, "키를 찾는 로직"만 내장한다. 탐색 우선순위는 ① 환경변수 `ELEVENLABS_API_KEY` → ② 로컬 시크릿 파일 `~/.claude/.secrets/elevenlabs.key`(셸 재시작 없이 즉시 동작하는 핵심 장치) → ③ D드라이브 원본 `D:\장승훈\elevenlabs-apikey.txt` fallback.

**Why:** PULSE 스킬은 Downloads\JARVIS_System_Backup 백업·jarvis-config Git 리포·Cowork 클라우드로 전파되므로 평문 하드코딩(A안)은 키 유출 치명적. B안은 시크릿을 스킬 폴더 *밖* `.secrets`에 두어 백업/Git 스코프에서 구조적으로 제외하면서, 환경변수 셸 재시작 문제(D안의 단점)도 로컬 시크릿 파일로 해소한다. C안(Windows DPAPI)은 더 안전하나 Windows 종속·이식성 저하로 멀티머신 자비스 구조에 부적합해 보류(필요 시 2차 레이어).

**2026-06-23 설치 갱신:** 이 머신(`C:\Users\user`)에도 `pulse-agent` 스킬 정식 구축 완료 — `SKILL.md`(사운드 에이전트 정의: 내레이션 TTS·BGM·SFX, 4채널 보이스 톤, REEL에 오디오 공급) + `pulse_keyring.py`(B안 Resolver 로직). HARRISON 산하 7번째 서브에이전트로 라우팅 편입(HARRISON/CLAUDE.md 갱신). 파이프라인 SPARK→REEL(⟵PULSE)→STAGE. 관련 [[reel-stage-agents]].

**2026-06-23 키 등록 완료(이 머신):** 대표님이 ElevenLabs 키 위치 제보(`D:\elevenlabsapikey.txt`, sk_ 신형 51자). 키링 ② 계층 `~/.claude/.secrets/elevenlabs.key`에 설치 + ACL 잠금(소유자 `장PDCOMPUTER\user` 단독 FullControl, 상속 차단). 실호출 검증 통과 — **Creator 플랜, 약 12.9만/13.1만 크레딧 가용**. 이제 이 머신에서 PULSE 실제 TTS·사운드 생성 작동. (env·D fallback은 그대로 D에 평문 존재 — 보안상 D 평문 삭제는 미실시, 필요 시 정리.) 주의: 키 값은 대화·로그·메모리에 평문 기재 금지, 반드시 keyring 경유.

**How to apply:** 셋업 스크립트 `Downloads\Setup-PulseKeyring.ps1`(UTF-8 BOM)를 PULSE 설치 머신(`C:\Users\Owner\.claude\skills\pulse-agent`)에서 1회 실행 → .secrets 생성·ACL 잠금·키 이동·`pulse_keyring.py` 생성·.gitignore 갱신·`--check` 검증. 이후 수동 2건: (a) `elevenlabs_music.py`를 `from pulse_keyring import get_api_key` 로 패치, (b) 검증 후 D드라이브 평문 .txt 삭제. 백업 robocopy에 `/XD .secrets /XF *.key *apikey*` 제외 플래그 필수. 단, 본 결정이 내려진 세션 머신(`C:\Users\user`)에는 PULSE 미설치 — 실제 적용은 Owner 머신. 관련 [[forge_agent]].
