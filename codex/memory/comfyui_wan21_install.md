---
name: comfyui-wan21-install
description: "ComfyUI + Wan2.1 I2V 14B 설치 완료. D:\\ComfyUI, 쇼츠 제작용 image→video 파이프라인. RTX3080."
metadata: 
  node_type: memory
  type: project
  originSessionId: 1e9abf03-061b-47a6-81a2-12f32e6df073
---

쇼츠 제작용 ComfyUI를 **D:\ComfyUI**에 git clone 방식으로 설치 완료 (2026-06-23, FORGE 구축). 목적: 1080×1920 세로 쇼츠 — 이미지 생성(IP-Adapter 일관성) → Wan2.1 I2V → VFI 보간 → 업스케일 → Video Combine(오디오+FPS).

**환경**
- venv: `D:\ComfyUI\venv` (Python 3.12.10, `C:\Users\user\AppData\Local\Programs\Python\Python312`에 winget 설치)
- PyTorch 2.11.0+cu128, CUDA·RTX3080(10GB) 인식 검증 완료
- 시스템 Python은 없었고 Store 스텁만 있었음 → 풀경로로 venv 다룸
- 실행: `D:\ComfyUI\run_comfyui.bat` (→ http://127.0.0.1:8188)

**커스텀 노드 5종** (custom_nodes): ComfyUI-Manager, ComfyUI_IPAdapter_plus, ComfyUI-WanVideoWrapper(kijai), ComfyUI-Frame-Interpolation(Fannovel16, no-cupy), ComfyUI-VideoHelperSuite. 전부 임포트 성공.

**Wan2.1 모델** (fp8 경로, Kijai/WanVideo_comfy에서 hf download, 전수 검증):
- diffusion_models\Wan2_1-I2V-14B-480P_fp8_e4m3fn.safetensors (16.2GB) — **I2V는 14B만 존재, 1.3B은 T2V 전용**
- text_encoders\umt5-xxl-enc-fp8_e4m3fn.safetensors (6.4GB)
- clip_vision\open-clip-xlm-roberta-large-vit-huge-14_visual_fp16.safetensors (1.2GB)
- vae\Wan2_1_VAE_bf16.safetensors (242MB)
- loras\Lightx2v\lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors (704MB, 스텝 30→4~8 속도 LoRA)

**스타터 워크플로**: `D:\ComfyUI\user\default\workflows\ZETVIS_Wan21_I2V_starter.json` — 공식 I2V 예제(wanvideo_2_1_14B_I2V_example_03)를 우리 파일 경로로 보정. 다운로드 스크립트는 `D:\ComfyUI\download_wan21.ps1`.

**10GB 운용 핵심**: I2V는 480×832로 생성 후 1080×1920 업스케일([[realesrgan-tool]] 연결 가능). WanVideoModelLoader block_swap(20~40블록→32GB RAM) 필수. 찰흙애니 등 스타일은 Civitai Wan2.1 LoRA를 models\loras에 추가. 관련: [[forge-agent]], 영상 파이프라인 [[kaitssue-video-pipeline]].

**2026-06-23 증설 (1~3번 + ZETVIS 연동):**
- 커스텀 노드 추가: ComfyUI-KJNodes(ImageResizeKJv2 등, 스타터 필수 의존), ComfyUI_IPAdapter_plus.
- 모델 추가: SDXL base 1.0(checkpoints), ip-adapter-plus_sdxl_vit-h(ipadapter), CLIP-ViT-H-14(clip_vision, IP-Adapter용), RealESRGAN_x4plus_anime_6B.pth(upscale_models, ※기존 D:\tools\realesrgan의 .bin은 ncnn이라 ComfyUI 비호환), plasticine-claymation-wan14b-t2v.safetensors(loras, Civitai 1878834 — Wan14B T2V지만 I2V에도 대개 적용).
- 워크플로 3종(user\default\workflows): `ZETVIS_IPAdapter_SDXL_imagegen`(#1 일관성 832×1216), `ZETVIS_Wan21_FULL_pipeline`(#2,#3 I2V→RIFE VFI×2→ESRGAN 업스케일→VideoCombine fps16→32, 오디오 bypass 대기, Lightx2v→clay LoRA 체인). 전 노드 타입 검증.
- **ZETVIS 연동 클라이언트 `D:\ComfyUI\zetvis\`**: `zetvis_image.py`(xAI Grok 이미지 생성, 9:16, 키 [[comfyui-xai-key]]에서 런타임 해석·실호출 검증), `zetvis_comfy.py`(/prompt 드라이버 submit→poll→회수, 실호출 검증), `README.md`(FRAME/REEL/FORGE 구동 레시피). 이미지 생성은 xAI Grok(대표님 키, 직접 과금) 또는 로컬 SDXL+IP-Adapter 두 경로.
- 주의: 내장 Grok 노드(comfy_api_nodes)는 comfy.org 크레딧 경유라 대표님 키 미사용 → 직접 키는 zetvis_image.py로만. /prompt는 API포맷 필요(GUI Save API Format 권장).

**2026-06-23 [근본 해결] RTX3080에서 실제 렌더 성공 — 14B 폐기, 5B 채택:**
- ⚠️ **결정적**: Windows 데스크톱이 VRAM ~2GB 점유 → 10GB 카드의 **실가용 ~8GB**. 14B fp8(16GB)는 block_swap 40+tiled VAE에도 반복 OOM = 물리적으로 불가. 14B 경로 폐기.
- ✅ **작동 구성**: **Wan2.2 TI2V 5B GGUF Q6_K**(4GB, QuantStack/Wan2.2-TI2V-5B-GGUF) — 8GB에 통째로 들어가 block swap 없이 **24초 렌더**(480×832, 25프레임, 20스텝). kijai 래퍼가 GGUF 네이티브 로드(unet_gguf). 모델 dropdown에 자동 인식.
- 필수 동반: Wan2_2_VAE_bf16.safetensors(vae), umt5 fp8(T5). 5B는 clip vision 불필요(VAE 인코드로 이미지 컨디셔닝).
- **Windows 함정**: WanVideoTorchCompileSettings 노드는 triton 필요(Windows 미설치)→제거. attention_mode는 sageattn 아닌 **sdpa**. scheduler **unipc**(flowmatch_pusa는 RoPE 후 stall). WIP 예제의 native-CLIP 가지(node 46/48/49/50)·옵션 args(90/91/94)는 제거.
- 워크플로: `ZETVIS_Wan22_5B_I2V.json` (+ _api.json). 14B FULL은 업스케일 노드(72/73) 제거됨.
- **업스케일은 오프라인**: 그래프 내부 업스케일은 25프레임×4배 VRAM 폭탄 → 삭제. 대신 `D:\ComfyUI\zetvis\zetvis_upscale.ps1`(ffmpeg+Real-ESRGAN ncnn `realesrgan-x4plus-anime`, 프레임 단위 저메모리) → 1080×1920. ffmpeg=Gyan(PATH). ※ PowerShell 네이티브 stderr 함정: ErrorAction Continue + $LASTEXITCODE 검증(2>$null 금지).
- 첫 쇼츠 산출: `D:\ComfyUI\output\ZETVIS_firstshort_1080x1920.mp4` (1080×1920, 24fps).
- VHS_VideoCombine save_output=False면 output 아닌 **temp\** 에 저장됨.

**2026-06-23 [AI 인플루언서 쇼츠 공장] 목표·분담 확정:**
- 최종 목적: 대표님 이미지(폴더 투입)+대본 → **AI 인플루언서 쇼츠**. 이미지 생성은 대표님이 직접(xAI 자동생성 불필요).
- 공정 분담: 이미지(대표님) → **비디오(FORGE/ComfyUI 5B I2V)** → **오디오(PULSE=ElevenLabs, [[pulse-apikey-strategy]])** → 결합(FORGE).
- ✅ `D:\ComfyUI\zetvis\zetvis_img2vid.py` — 폴더 일괄 이미지→1080×1920 클립(검증됨). 입력 `zetvis\influencer_images\`, 출력 `zetvis\influencer_clips\`. 이미지별 `<name>.txt`로 모션 프롬프트. 내부적으로 zetvis_comfy(5B 템플릿 제출)+zetvis_upscale 조합.
- **2026-06-24 [1편 풀 생성 완료]**: PULSE 핸드오프·assemble 둘 다 구축·검증. ① `zetvis\pulse_tts.py`(ElevenLabs 내레이션, pulse_keyring B안 경유, 기본 보이스 Sarah=EXAVITQu4vr4xnSDxMaL 여성 멀티링궐 — 한국어 약억양). ② `zetvis\zetvis_assemble.py`(대본 Scene 파싱→씬별 TTS=마스터클럭→씬별 5B I2V→영상 부메랑루프로 오디오 길이 동기→Malgun Gothic 한글 자막 번인→concat). 첫 산출물 `output\ZETVIS_influencer_ep01.mp4`(1080×1920/24fps/AAC/59.75초/5씬, 프레임 육안검증). 씬 내레이션 `output\narration\scene_0N.mp3`. ⚠️cp949 함정: 스크립트 상단 `sys.stdout.reconfigure(encoding='utf-8')` 필수(이모지 print가 exit1 유발). 개선여지: 한국어 보이스 클론, 자막 분할, 립싱크(5B는 립싱크 없음).
- **전체 상세 진행상황·재현 가이드: `D:\ComfyUI\zetvis\PROGRESS.md`** (이 메모리의 권위 있는 확장판).
