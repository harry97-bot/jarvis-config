---
name: comfyui-xai-key
description: xAI(Grok) API 키 위치 D:\comfyui-xai-api-key.txt. ComfyUI 쇼츠 이미지 생성용.
metadata: 
  node_type: memory
  type: reference
  originSessionId: 1e9abf03-061b-47a6-81a2-12f32e6df073
---

대표님 **xAI(Grok) API 키**가 `D:\comfyui-xai-api-key.txt`에 평문 저장됨(xai-... 84자). 용도: ComfyUI 쇼츠 파이프라인의 베이스 이미지 생성([[comfyui-wan21-install]]).

**사용 규칙**: 키 값을 출력·로그·커밋하지 말 것. 런타임에 파일에서 읽는다(env XAI_API_KEY 우선, 없으면 파일) — `D:\ComfyUI\zetvis\zetvis_image.py`가 이 계층적 Resolver 구현. PULSE 키 전략([[pulse-apikey-strategy]])과 동일 원칙.

**API**: `POST https://api.x.ai/v1/images/generations`, `Authorization: Bearer`, body `{model: grok-imagine-image-quality, prompt, n, aspect_ratio(9:16), resolution(1k|2k), response_format(b64_json|url)}`, 응답 `data[0].b64_json|url` + `usage.cost_in_usd_ticks`. 대표님 키 직접 과금(comfy.org 크레딧 아님). 2026-06-23 실호출 검증(이미지는 JPEG 반환).
