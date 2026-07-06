"""PULSE Key Resolver (B안 — 계층적 Key Resolver).

ElevenLabs API 키를 평문 하드코딩 없이 우선순위에 따라 해석한다.
  (1) 환경변수 ELEVENLABS_API_KEY
  (2) 로컬 시크릿 파일 ~/.claude/.secrets/elevenlabs.key  (셸 재시작 없이 즉시 동작)
  (3) D드라이브 원본 D:\\장승훈\\elevenlabs-apikey.txt        (fallback)

시크릿은 스킬 폴더 *밖* .secrets 에 두어 백업/Git 스코프에서 구조적으로 제외한다.
사용: from pulse_keyring import get_api_key
"""

from __future__ import annotations

import os
from pathlib import Path

_SECRET_FILE = Path.home() / ".claude" / ".secrets" / "elevenlabs.key"
_D_FALLBACK = Path(r"D:\장승훈\elevenlabs-apikey.txt")


def _read(path: Path) -> str | None:
    try:
        if path.is_file():
            value = path.read_text(encoding="utf-8").strip()
            return value or None
    except OSError:
        return None
    return None


def get_api_key() -> str:
    """우선순위에 따라 ElevenLabs API 키를 반환. 없으면 RuntimeError."""
    # (1) 환경변수
    env = os.environ.get("ELEVENLABS_API_KEY")
    if env and env.strip():
        return env.strip()

    # (2) 로컬 시크릿 파일
    secret = _read(_SECRET_FILE)
    if secret:
        return secret

    # (3) D드라이브 fallback
    fallback = _read(_D_FALLBACK)
    if fallback:
        return fallback

    raise RuntimeError(
        "ElevenLabs API key를 찾을 수 없습니다. 다음 중 하나를 설정하세요:\n"
        "  (1) 환경변수 ELEVENLABS_API_KEY\n"
        f"  (2) 시크릿 파일 {_SECRET_FILE}\n"
        f"  (3) D드라이브 fallback {_D_FALLBACK}"
    )


def check() -> str:
    """키 소스 진단(값은 노출하지 않음). 어느 계층에서 해석됐는지만 보고."""
    if os.environ.get("ELEVENLABS_API_KEY", "").strip():
        return "OK: 환경변수 ELEVENLABS_API_KEY"
    if _read(_SECRET_FILE):
        return f"OK: 시크릿 파일 {_SECRET_FILE}"
    if _read(_D_FALLBACK):
        return f"OK: D드라이브 fallback {_D_FALLBACK}"
    return "MISSING: 3계층(env / .secrets / D fallback) 모두 키 없음"


if __name__ == "__main__":
    print(check())
