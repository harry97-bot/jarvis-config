---
name: realesrgan-tool
description: 이미지 AI 초해상도 업스케일 도구(Real-ESRGAN) 설치 위치와 사용법.
metadata: 
  node_type: memory
  type: reference
  originSessionId: 74bdfaad-ba3a-4342-bce3-90666ab7b1c0
---

이미지 고해상도화(AI 초해상도 업스케일)가 필요할 때 사용하는 도구.

- **위치:** `D:\tools\realesrgan\realesrgan-ncnn-vulkan.exe` (GPU Vulkan 가속, 오프라인 동작)
- **사진용 모델:** `realesrgan-x4plus` (자동차 카탈로그 등 실사 이미지에 적합). 애니용 `realesrgan-x4plus-anime`, 영상프레임용 `realesr-animevideov3`도 포함.
- **단일 파일:** `& exe -i in.png -o out.png -n realesrgan-x4plus -s 4`
- **폴더 일괄:** `-i 입력폴더 -o 출력폴더`(비재귀). 하위폴더는 폴더별로 반복 호출해 구조 미러링.
- **성능:** RTX 3080 기준 약 1MP 이미지 4x에 1~6초. 85장 일괄이 약 1.5분.

**주의:** Windows PowerShell 5.1은 BOM 없는 UTF-8 `.ps1` 파일(Write 도구 기본 저장)을 ANSI로 오독해 한글 경로가 깨진다. 한글 경로 배치는 `.ps1` 파일 대신 PowerShell 도구로 **인라인 실행**할 것.

첫 활용: 더 뉴 그랜저 [[bestcareview_hub_project]] 카탈로그v2 85장을 4x 업스케일(`카탈로그v2_HD` 폴더).
