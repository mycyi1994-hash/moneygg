"""설정(config.yaml)과 스타일 파일들을 읽어오는 모듈."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import yaml

# 프로젝트 루트 (이 파일 기준 한 단계 위)
ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
OUTPUT_DIR = ROOT / "output"


def _read_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_config() -> dict[str, Any]:
    """config/config.yaml 을 읽는다. 없으면 config.example.yaml 로 대체(경고 출력)."""
    real = CONFIG_DIR / "config.yaml"
    example = CONFIG_DIR / "config.example.yaml"
    if real.exists():
        cfg = _read_yaml(real)
    else:
        cfg = _read_yaml(example)
        print(
            "⚠  config/config.yaml 이 없어 예시 설정으로 실행합니다.\n"
            "   실제 사용 전에:  cp config/config.example.yaml config/config.yaml\n"
        )
    # 환경변수로 키를 덮어쓸 수 있게(선택): NAVER_CLIENT_ID 등
    _apply_env_overrides(cfg)
    return cfg


def _apply_env_overrides(cfg: dict[str, Any]) -> None:
    keys = cfg.setdefault("api_keys", {})
    env_map = {
        "NAVER_CLIENT_ID": "naver_client_id",
        "NAVER_CLIENT_SECRET": "naver_client_secret",
        "PEXELS_API_KEY": "pexels",
        "PIXABAY_API_KEY": "pixabay",
        "COINGECKO_DEMO_KEY": "coingecko_demo",
        "ELEVENLABS_API_KEY": "elevenlabs",
    }
    for env, field in env_map.items():
        val = os.environ.get(env)
        if val:
            keys[field] = val


def load_style_guide() -> dict[str, Any]:
    return _read_yaml(CONFIG_DIR / "style_guide.yaml")


def load_hook_bank() -> dict[str, Any]:
    return _read_yaml(CONFIG_DIR / "hook_bank.yaml")


def load_structure() -> dict[str, Any]:
    return _read_yaml(CONFIG_DIR / "structure_template.yaml")


def load_pacing() -> dict[str, Any]:
    return _read_yaml(CONFIG_DIR / "pacing.yaml")


def load_examples(limit: int = 8) -> list[tuple[str, str]]:
    """config/examples/*.md 에서 내 대본 예시를 (파일명, 내용)으로 읽는다."""
    ex_dir = CONFIG_DIR / "examples"
    out: list[tuple[str, str]] = []
    if not ex_dir.exists():
        return out
    for p in sorted(ex_dir.glob("*.md")):
        if p.name.lower() == "readme.md":
            continue
        out.append((p.name, p.read_text(encoding="utf-8")))
        if len(out) >= limit:
            break
    return out


def api_key(cfg: dict[str, Any], name: str) -> str:
    return (cfg.get("api_keys") or {}).get(name, "") or ""
