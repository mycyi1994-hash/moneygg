"""housing(4편) 화면 = 세 토막을 모음 (비트 이름 = _hp_script.S 의 k). 도우미 = _hp_items.py · 편 전용 부품 = web/scenes/paper_hp*.js · 설계 = docs/편/housing/06_샷표.md.
  _hp_vis_a  0:00~2:01  o_buy … c2_pay
  _hp_vis_b  2:01~4:05  c6_cap … c4_8y (정점)
  _hp_vis_c  4:05~끝    c5_gangnam … e_ask
"""
from __future__ import annotations

import importlib
import os

PARTS = {"a": ("o_buy", "c2_pay"), "b": ("c6_cap", "c4_8y"), "c": ("c5_gangnam", "e_ask")}
VIS: dict = {}
HOOKS: set = set()
MISSING: list = []
_ONLY = os.environ.get("HP_ONLY", "")                                # 만드는 중: HP_ONLY=a 면 그 토막만 불러옴 (다른 토막이 고쳐지는 중이어도 안 멈춤)

for _p in PARTS:
    if _ONLY and _p not in _ONLY:
        MISSING.append(_p)
        continue
    try:
        _m = importlib.import_module(f"{__package__}._hp_vis_{_p}")
    except ModuleNotFoundError as e:
        if not str(e.name or "").endswith(f"_hp_vis_{_p}"):
            raise
        MISSING.append(_p)                                          # 아직 안 만든 토막 → housing.py 가 임시 화면으로
        continue
    assert not set(VIS) & set(_m.VIS), f"비트가 두 토막에 있음: {set(VIS) & set(_m.VIS)}"
    VIS.update(_m.VIS)
    HOOKS |= set(getattr(_m, "HOOKS", ()))
