"""전기요금 편 화면 (물건 판). 파트마다 한 파일(_el_vis_gi · _seung · _jeon · _gyeol)을 모은다. 근거 = docs/편/elec/06_샷표.md, 도우미 = _cutkit.py."""
from __future__ import annotations

import importlib

VIS: dict = {}
for _p in ("gi", "seung", "jeon", "gyeol"):
    _n = f"_el_vis_{_p}"
    try:
        VIS.update(importlib.import_module(f"{__package__}.{_n}").VIS)
    except ModuleNotFoundError as e:                            # 아직 안 만든 파트
        if _n not in str(e):
            raise

if "g_hook" not in VIS:                                          # 한 파트만 만들어 볼 때 자리 채움 (기가 생기면 쓰이지 않음)
    from ._cutkit import shot
    VIS["g_hook"] = [shot("dark", nosrc=True)]
