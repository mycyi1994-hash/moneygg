"""종이 콜라주 해설 쇼츠 2편부터의 에피소드 모음. 이 폴더의 모듈마다 EPISODE = {"키": 함수} 를 두면 자동으로 등록됨.

    python -m shorts paper --list        # 등록된 에피소드
    python -m shorts paper crash1929     # 만들기

에피소드 그림은 shorts/motion/web/scenes/paper_<키>.js (그 편에만 쓰는 장면), 공통 조각은 scenes/paper_kinds.js (items).
"""

from __future__ import annotations

import importlib
import pkgutil


def _with_assets(fn):
    """에피소드 함수 감싸기: 돌려준 dict 에 assets(영화·구간·그림 표)가 있으면 공용 표에 더함 → 편마다 자료를 eps/<키>.py 안에만 둠."""
    def run(*a, **k):
        ep = fn(*a, **k)
        if isinstance(ep, dict) and ep.get("assets"):
            from .. import assets
            assets.register(ep["assets"])
        return ep
    run.__name__, run.__doc__ = getattr(fn, "__name__", "episode"), fn.__doc__
    return run


def _mods():
    """편 모듈들 (만드는 중이라 불러오다 오류가 나는 편은 알리고 건너뜀 → 두 편을 동시에 만들어도 서로 막지 않게)."""
    import sys
    for m in pkgutil.iter_modules(__path__):
        if m.name.startswith("_"):
            continue
        try:
            yield importlib.import_module(f"{__name__}.{m.name}")
        except Exception as e:                                   # noqa: BLE001
            print(f"⚠  에피소드 '{m.name}' 을(를) 불러오지 못해 건너뜀: {type(e).__name__} {e}", file=sys.stderr)


def load() -> dict:
    out = {}
    for mod in _mods():
        out.update({k: _with_assets(f) for k, f in getattr(mod, "EPISODE", {}).items()})
    return out


def reload() -> None:
    """편 모듈을 처음부터 다시 불러옴 (그림을 받은 뒤 그림 크기로 짓는 화면을 다시 계산할 때 — paper.make)."""
    import sys
    for name in [m for m in sys.modules if m.startswith(f"{__name__}.")]:
        del sys.modules[name]


def load_thumbs() -> dict:
    """편 모듈의 THUMBS = {"키": 함수(ep) → 썸네일 장면} 모음 (paper_thumb.SPECS 에 더해짐 → 두 편을 동시에 만들어도 공용 파일을 안 고침)."""
    out = {}
    for mod in _mods():
        out.update(getattr(mod, "THUMBS", {}))
    return out
