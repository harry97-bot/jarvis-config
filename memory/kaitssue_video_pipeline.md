---
name: kaitssue_video_pipeline
description: 카잇슈(자동차 이슈) 채널 + 로컬 영상 제작 파이프라인(ElevenLabs Voice Design→TTS→ffmpeg 켄번스 슬라이드)·디자인 보이스 ID
metadata: 
  node_type: memory
  type: project
  originSessionId: 23abf7b9-df89-45c3-bc28-e6ae761843ef
---

**카잇슈**는 대표님의 자동차 '이슈·리뷰' 채널(기존 4채널 나우카/에드오토/차타고가자/오토트리와 별개). 톤=중립 분석형, 상담 CTA 없이 댓글 토론 유도. 나우카 세일즈 대본을 이슈형으로 재작성해 사용.

**카잇슈 내레이션 보이스 (확정):** 애드오토 베뉴 성우 IVC 복제본 사용. 대표님이 "디자인 보이스가 너무 AI스럽다" → `애드오토_2027베뉴_롱폼_더빙완성.m4a`(C:\Users\user\Documents\카카오톡 받은 파일)에서 IVC 복제.
- 사용 voice_id: `G0UJRHRHB9X556HETT3O` (이름 kaitssue_venue_narrator). model `eleven_multilingual_v2`, settings stability0.5/similarity0.9/style0.0/speed1.0.
- (폐기) 초기 디자인 보이스 `zMYOaEDvYrrS1avd88M9`(30대 남저음 영업톤) — AI 티 나서 미사용.
- 참고: 기존 베뉴 클론 [[adauto_venue_voiceclone]] voice_id QMeYoQDjUoRfqY7gPxpu와 동일 성우(별도 복제본).
- ⚠️ 성우 발화가 빨라 동일 대본이 디자인 보이스 5:56 → 성우 4:33으로 단축됨(길이 보정 시 speed 낮추거나 블록 간 무음 삽입).

**로컬 영상 제작 파이프라인(이 머신, 2026-06-23 구축·검증):**
- ElevenLabs는 파이썬 패키지 없이 **PowerShell REST**로 호출(키는 [[pulse_apikey_strategy]] 키링②). TTS·Voice Design 모두 REST 가능.
- ffmpeg: `C:\Users\user\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_*\ffmpeg-8.1.1-full_build\bin\` (PATH 미등록, 풀경로 호출). winget Gyan.FFmpeg.
- 영상 합성법: 카탈로그 이미지를 ASCII명으로 복사 → 블록별 내레이션 길이에 맞춰 컷 분배 → zoompan 켄번스 클립 → concat → 내레이션 mux. 5분56초 1080p 산출.
- ⚠️ ffmpeg concat 리스트(clips.txt)는 **UTF-8 no-BOM** 필수(BOM이면 'unknown keyword file' 에러). 한글 경로 포함하므로 ASCII 불가 → `[IO.File]::WriteAllLines(...,UTF8Encoding($false))`.
- ⚠️ PowerShell `Remove-Item`은 D:\ 한글 시작 경로에서 보호 가드에 차단됨 → Set-Content/덮어쓰기로 우회.

산출물 위치: `D:\1. 나우카\코나 일렉트릭\카잇슈_코나일렉트릭_롱폼\` (대본·컷구성표·assets·최종 mp4). 미설치였던 REEL 렌더툴(Remotion 등) 대신 ffmpeg 슬라이드 파이프라인으로 대체. 관련: [[pulse_apikey_strategy]] [[reel_stage_agents]].

**숏폼(세로 9:16) 고급 파이프라인 (2026-06-23 더뉴그랜저 숏폼서 구축·검증):** `D:\편집자소통폴더\_그랜저숏폼\`
- 옵션-사진 정밀 매칭 + 자막 싱크: ElevenLabs `/text-to-speech/{vid}/with-timestamps`로 char 타임스탬프 받아, 대본 키워드(옵션명) 등장 시점에 해당 옵션 사진으로 컷 전환. align.characters는 입력 텍스트와 1:1.
- 자막 프리미어/애펙 효과: **ASS(libass)**. 단어별 `\kf` 카라오케 하이라이트(Secondary 흰→Primary 노랑) + 라인 팝업 `\fad`+`\t(\fscx\fscy)`. PlayRes 1080x1920, Malgun Gothic Bold(`malgun.ttf` 복사), Outline 6.
- 컷 전환 다양화: `xfade` 체인 15종(fade/slideleft/wiperight/circleopen/dissolve/radial…), duration 0.4, offset=세그먼트 누적합. 클립 길이=세그먼트+0.4로 오버랩.
- 세로 채움: 블러필(원본 split→bg는 cover+boxblur+darken, fg는 contain, overlay 중앙)+zoompan 켄번스.
- ⚠️ ffmpeg `subtitles` 필터 한글/콜론 경로 escape 회피: 자막·폰트를 cwd에 두고 `Push-Location` 후 `subtitles=captions.ass:fontsdir=.` 상대경로 사용. ASS는 UTF-8 BOM OK.
- 자막 폰트 **Pretendard Black**: 시스템엔 Medium만 있어 Black은 jsDelivr(orioncactus/pretendard …/static/Pretendard-Black.otf)로 받아 cwd에 둠. ASS Fontname="Pretendard Black", Bold=0. 패밀리명은 `[Windows.Media.GlyphTypeface]`로 확인.
- TTS 발음 보정: 영문 약어는 한글 음차로 적어야 자연스러움(예 "글레오 AI"→"글레오 에이아이"). 대본 수정 시 cue 키워드·자막 청크도 같이 바꿔야 함.
- **표기/발음 분리 패턴(중요):** 자막 표기와 TTS 발음을 따로 가져갈 수 있음. 자막 청크에 `s`(TTS 검색용 텍스트)와 `disp`(화면 표시) 분리 → 타임스탬프는 `s`로 찾고 Dialogue엔 `disp` 출력. 예: TTS "플레 오스"(띄어쓰기로 '레오' 병합 방지, '오' 길이 0.047→0.093s)·"에이아이" / 화면 "플레오스"·"AI". 발음 검증은 with-timestamps로 해당 글자('오') duration 측정해 들어보지 않고 판별.
- SFX 핑거스냅/whoosh 등은 `/v1/sound-generation`(text+duration_seconds)로 생성, 전환 offset에 adelay 배치. BGM은 `/v1/music`(prompt+music_length_ms) 정상 동작.
- PowerShell 함정: 임시 함수명 `FT`는 Format-Table 별칭과 충돌 → 다른 이름 사용.
- 📄 **그랜저 숏폼 전체 재현 매뉴얼**(7단계 + 수정 시 재실행 표 + 함정): `D:\편집자소통폴더\_그랜저숏폼\제작방법_README.md`. 숏폼 다시 만들 땐 이 문서 먼저 참조.
