---
name: carvalue-project
description: D:\carvalue — CARVALUE 종합 자동차 라이프 플랫폼(Next.js+Supabase). 시세·A/B투표·커뮤니티·포인트. FORGE 구축.
metadata:
  node_type: memory
  type: project
  originSessionId: 7be789c9-bb50-4f10-835f-081aa7f3569d
---

**CARVALUE** — "내 차의 가치를 찾다" 종합 자동차 라이프 플랫폼. 2026-06-24 기획문서 4건(PRD·서비스기획·화면설계·DB설계, `D:\carvalue\docs\`) 기반 **전면 재구축**(이전 Expo 단일 시세앱 폐기→`D:\carvalue_expo_backup`).

- **방향 전환:** 단일 시세도구 → 5탭 플랫폼(홈/투표/커뮤니티/내차/프로필). 핵심 차별화=**A/B 투표(Topicky식)**+포인트/뱃지/상점(현금X). 내차시세→나우카, 에너지맵(Oilnice), 드라이브코스, 소모임/게시글.
- **스택:** **Next.js 16.2 (App Router, TS, Tailwind v4) + @supabase/ssr** at `D:\carvalue`. Toss 라이트 스타일(#F7F8FA, blue #3182F6), 모바일퍼스트 app-shell(max-480px). 모바일웹 우선, 추후 PWA/네이티브.
- **Supabase:** 프로젝트 `carvalue` ref `zukjeitiyetamxuoxdes`(서울, JARVIS org, 월$10). 키 URL+publishable는 `.env.local`(NEXT_PUBLIC_*). 신규 스키마 19테이블(profiles/user_cars/car_value_estimates/votes/vote_responses/point_transactions/badges/shop_items/clubs/posts/comments/likes/reports/drive_courses/partner_links 등) 전부 RLS. UID=`CV-2026-NNNNNN`(시퀀스). **포인트는 전부 SECURITY DEFINER 함수에서**: handle_new_user(가입+100P), submit_vote(중복방지+10P), register_car(첫차 50P), purchase_item, award_points(내부). 보안어드바이저 정리(의도된 anon 공개읽기 제외).
- **나우카 제휴:** partner_links 테이블 관리. URL=`https://www.xn--910b023bopf.com/m/buildcar/quick.php`. 자체 감가모델 `src/lib/depreciation.ts`(시세 추정치±범위 정직표기).
- **완료(Phase 0~1):** 스캐폴드+스키마+함수+RLS하드닝+시드(투표5/소모임3/코스3/뱃지5/상점5) + 5탭/홈/투표(submit_vote)/내차(시세+register_car)/프로필/커뮤니티/로그인(이메일). `npm run build` 그린, 6라우트 전부 HTTP200 렌더 검증. dev `localhost:3000`(폰 `172.30.1.82:3000`).
- **⚠️ 대표님 대시보드 필요:** ① **익명 로그인 OFF**(가입 100P 트리거라 포팜 위험, 구앱때 ON됨) ② 이메일 확인 ON/OFF 결정(검증 엄격·레이트리밋, 테스트엔 OFF 편함) ③ 누출비번보호 선택. 인증 round-trip은 이 설정 후 브라우저 검증.
- **인증 E2E 실증(2026-06-24):** 대표님 익명로그인 OFF·이메일확인 OFF 설정 후 가입→100P→투표 10P→중복방지→차량등록 50P→최종 160P 전부 통과. 테스트계정 정리·집계 원복 완료.
- **GitHub:** `https://github.com/harry97-bot/carvalue` (PUBLIC, main). 커밋 `11d76cb` 푸시 완료. **docs/(기획문서)는 .gitignore로 제외**(공개 저장소라 사업전략 보호). git user harry97-bot, GCM 인증(대표님 직접 `!` 푸시). gh CLI 미설치. CLI 한글 호스트명 버그(로그인 단계 한정).
- **Phase 2~3 완료(2026-06-24):** 내 차고(등록차량+시세) / 소모임 상세·가입 / 게시글 작성(+20P)·상세 / 댓글(+5P) / 좋아요 토글. DB함수 join_club·leave_club·create_post·create_comment·toggle_like 추가. 로컬 커밋 `0c3ccf7`(미푸시 — GitHub은 Phase1 `11d76cb`까지만).
- **Vercel 재배포 완료:** 옛 Expo 정적 → **새 Next.js 앱으로 교체**, 라이브 `https://carvalue-lime.vercel.app`(zetvis-team). 함정: 기존 carvalue 프로젝트에 Expo 잔재설정(install/build=echo, output=dist) 남아 빌드실패 → **Vercel API PATCH `/v9/projects/carvalue`로 framework=nextjs·override들 null 초기화** 후 성공. 빌드env는 `--build-env NEXT_PUBLIC_SUPABASE_*`로 주입. vercel.json에 framework nextjs 명시.
- **Phase4 + 복구배포 완료(2026-06-24, 정전복구):** 드라이브코스·에너지맵·상점·출석체크 커밋(`59666ba`). Phase2~3(`0c3ccf7`)+Phase4 GitHub 푸시 완료. **진짜 함정=Vercel에 NEXT_PUBLIC_SUPABASE_* 환경변수 미등록 → GitHub트리거 빌드는 성공해도 런타임 전라우트 500**("Supabase URL/Key required"). 옛 배포가 됐던 건 로컬CLI빌드 때 값이 번들에 인라인됐던 것. **해결: 대표님이 Vercel 대시보드 Settings→Environment Variables에 2개(URL=`https://zukjeitiyetamxuoxdes.supabase.co`, ANON_KEY=`sb_publishable_...`) 등록**(공개키라 노출무해) → 빈커밋 push로 재빌드. 이제 push만 하면 자동 정상배포. Vercel: team `team_cYYDfFLdGgjCmP1BesddPpt4`, project `prj_a14dvcIxfS8CJIuhA10k7stIpeVY`. Vercel CLI는 머신 한글 호스트명(장PD)으로 로그인 HTTP헤더 깨져 사용불가→대시보드/MCP로.
- **DB 스키마 백업(2026-06-24):** Supabase 적용 마이그레이션 10개를 base64무손실+md5대조로 추출해 `supabase/migrations/`에 커밋(`9f23179`). `supabase/seed.sql`(시드)·`supabase/README.md`(복원절차)·`.gitattributes`(*.sql LF). DB유실 재현불가 리스크 해소. 마이그레이션 원문은 `supabase_migrations.schema_migrations.statements`에서 추출. (주의: MCP execute_sql로 SECURITY DEFINER+anon grant 생성은 auto-mode 보안차단됨 — 정상.)
- **PWA 설치형(2026-06-24):** `app/manifest.ts`(standalone, CV모노그램 아이콘 192/512/maskable, sharp로 SVG→PNG 생성) + `public/sw.js`(보수적 SW: 네비 네트워크우선+오프라인폴백, GET·동일출처만, 인증/Supabase 비간섭) + `ServiceWorkerRegister`(클라) + layout appleWebApp메타 + next.config `/sw.js` no-cache. 홈화면 설치 가능. 검증: manifest/sw/아이콘 전부 HTTP200. 푸시알림은 VAPID키 필요→미구현(후속옵션). ⚠️ Next16 modified판이라 코드 전 `node_modules/next/dist/docs/` 참조 필수(AGENTS.md 지시).
- **다음:** 소셜로그인(카카오·구글·애플 OAuth) / 푸시알림(VAPID) / 커스텀 도메인 / `middleware`→`proxy` 리네임(Next16 deprecated 경고).
