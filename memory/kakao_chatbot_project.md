---
name: kakao-chatbot-project
description: "D:\\kakao-chatbot 카카오톡 챗봇 스킬 서버(애드오토 우선). xAI Grok 두뇌, 카카오 i 오픈빌더 연동."
metadata: 
  node_type: memory
  type: project
  originSessionId: f21ec4cd-d3fc-4d9d-8576-133056f94874
---

대표님이 회사(나우카)에서 AI 개발로 역할을 넓히기 위한 데모 겸 실서비스 프로젝트. 각 유튜브 채널 카카오톡에 카카오 챗봇을 붙여 ①상담원 연결 전 1차 문의 자동해결 ②연결 후 C/S를 목표로 한다.

**D:\kakao-chatbot** — 카카오 i 오픈빌더 스킬(웹훅) 서버. Vercel 서버리스(`api/*.js`, ESM, 무의존성 순수 Node). 두뇌는 **xAI Grok(기본 `grok-4.3`, OpenAI 호환 `https://api.x.ai/v1/chat/completions`)** — 대표님이 Claude 아닌 xAI 사용 지정. 키는 `XAI_API_KEY` env(로컬 참조 키: D:\comfyui-xai-api-key.txt, [[comfyui_xai_key]]).

키 파일: **D:\addautobotxaiapikey.txt**(xai- 84자, 애드오토봇 전용, 대표님 승인하에 사용). ComfyUI용 키(D:\comfyui-xai-api-key.txt)와 별개.

핵심 설계: ①지식베이스는 나우카 영업매뉴얼(nowcar-platform/src/lib/sales-manual.ts, `Confidential/Sales Internal`)에서 **고객 안전 사실만** 발췌(`lib/knowledge.js`) — 내부 영업전략(DISC·클로징) 노출 금지. ②금융상품(렌트/리스) 광고법 가드레일 + 환각 방지(견적/금리 지어내기 금지)는 `lib/channels.js`. ③채널 확장은 `?channel=<key>`로 서버 1개 공유.

**중요(2026-07-06 실측):** grok-4.3 응답 5~9초(reasoning_effort=low도 5.7초)로 카카오 5초 제한 초과 → 동기 불가. 그래서 **FAQ 즉답 레이어 추가**(`lib/faq.js`): 렌트vs리스·부가세·번호판·서류·운전자·만기·비용처리를 정규식 매칭해 미리 작성한 정답 즉시 반환(LLM 미사용, <100ms, 과금0). FAQ 미매칭 새 질문만 Grok(콜백). 콜백도 구현(callbackUrl 있으면 "준비중" ack 후 `@vercel/functions` waitUntil 백그라운드 POST) — 실서비스 롱테일용. grok.js에 reasoning_effort:"low" 적용(지연·비용↓).

⚠️ **Git Bash(윈도우) 한글 인코딩 함정**: curl -d로 한글 보내면 깨져서 정규식 매칭 실패 → 테스트는 반드시 Node(scripts/prod-test.js)로. 오픈빌더/실카톡은 정상 UTF-8이라 문제없음.

**배포 완료(2026-07-06):** Vercel 팀 `zetvis-team`, 프로젝트 `kakao-chatbot`(projectId prj_3LpRnipMHUaBkXgJuBcoSW6DcDLl, orgId team_cYYDfFLdGgjCmP1BesddPpt4). 안정 주소 **https://kakao-chatbot-kappa.vercel.app** (스킬 URL: `/api/skill?channel=adauto`, health: `/api/health`). XAI_API_KEY=Production 환경변수 등록(Sensitive). SSO 보호(ssoProtection) 해제함(공개 웹훅 필수). Vercel 토큰: D:\vercel-token.txt(vcp…60자). 배포는 npx vercel CLI(전역 미설치, --scope zetvis-team --token). 프로덕션 콜백 흐름 실검증 완료(webhook.site 캡처로 실제 Grok 답변 수신 확인).

상태: 실 Grok 호출 검증 완료 — 답변 품질·사실정확도·가드레일(견적 질문 시 상담원 유도) 모두 양호. 오프라인 스모크 6/6 통과(콜백 경로 포함). 미완: 카카오 오픈빌더 연결(대표님 본인인증 필요, AI콜백 반드시 ON). 애드오토 페르소나=자동차 백과사전 교육채널, 상담은 나우카로 유도. 관련 [[edauto_shortform_format]] [[nowca_license_plate_fact]] [[nowca_vat_inbound_facts]].
