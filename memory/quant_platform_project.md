---
name: quant-platform-project
description: 대표님 개인용 암호화폐 자동매매 플랫폼 QUANT (D:\quant). Binance·실거래·Next.js. FORGE 구축 중.
metadata: 
  node_type: memory
  type: project
  originSessionId: 3289e812-17ce-4a53-8ff1-8d91c64cb268
---

대표님의 개인/내부용 암호화폐 자동매매 플랫폼. 위치 `D:\quant` (pnpm 모노레포).

- **거래소:** Binance (ccxt) · **실거래·메인넷** (실제 자금 — Type 1) · 본인 전용
- **구조:** `packages/core`(전략·지표·리스크 공유) + `apps/engine`(24/7 워커, VPS) + `apps/dashboard`(Next.js/Vercel, 미구축)
- **전략:** 지표 기반(RSI+EMA 크로스) + 그리드/DCA 분할매수 둘 다
- **안전:** `TRADE_MODE=dryrun` 기본, 같은 코드가 플래그로 실거래 전환. 출금권한 OFF 키 전제.
- **진행:** Phase 0 골격 ✅ + Phase 1 드라이런 ✅ (실시간 시세로 모의체결 검증 완료, 2026-06-23).
  다음: Phase 2 대시보드 → 3 Supabase → 4 실거래(소액) → 5 VPS 배포.
- 계획서: `C:\Users\user\.claude\plans\serene-rolling-locket.md`

[[forge-agent]]가 담당. EIDON 플랫폼([[bestcareview-hub-project]])과 별개 신규 자산.
