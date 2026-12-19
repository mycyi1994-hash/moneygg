"""AI 골드러시 편 부품 시험 (캐릭터·직독직해)."""
from ..paper import pbeat
from ._kit import I
from ._items import V


def grtest():
    v1 = V([
        I("gr_char", 0, who="brannan", x=420, y=560, s=0.95, talk=[[0.3, 2.6]], arm=[[0.4, 2.6]], look=0.4, say={"s": "금이다! 아메리칸강에서/금이 나왔다!", "en": "Gold! Gold from the American River!", "t": 0.5}, **{"in": "none"}),
        I("gr_char", 0, who="jensen", x=1500, y=560, s=0.95, look=-0.4, mood="smug", flip=False, seed=5, **{"in": "none"}),
    ], set="desk", drift=0.05)
    v2 = V([
        I("gr_char", 0, who="levi", x=300, y=460, s=0.7, **{"in": "none"}),
        I("gr_char", 0, who="altman", x=760, y=460, s=0.7, mood="worry", seed=2, **{"in": "none"}),
        I("gr_char", 0, who="chambers", x=1220, y=460, s=0.7, mood="shock", seed=4, **{"in": "none"}),
        I("gr_char", 0, who="miner", x=1650, y=460, s=0.7, talk=[[0, 3]], seed=8, **{"in": "none"}),
    ], drift=0.05)
    v3 = V([
        I("gr_dual", 0, x=960, y=420, w=1500, head="The Californian · 1848년 5월 29일", lines=[
            {"en": "The whole country resounds with the sordid cry of gold!", "ko": "온 나라가 '금!'이라는 천박한 외침으로 들끓는다", "t": 0.3, "hl": [33, 55]},
            {"en": "the field is left half planted", "ko": "밭은 반쯤 심다 만 채 버려졌다", "t": 2.2}], **{"in": "none"}),
    ], set="desk", drift=0.05)
    v4 = V([I("gr_flow", 0, x=960, y=440, stations=[
        {"kind": "phone", "x": 0, "label": "내 휴대폰", "sub": "월 구독료", "t": 0.5, "price": "월 2만 9천 원"},
        {"kind": "lab", "x": 1100, "label": "AI 회사", "sub": "적자", "t": 4},
        {"kind": "dc", "x": 2200, "label": "데이터센터", "t": 8},
        {"kind": "gpu", "x": 3300, "label": "엔비디아 GPU", "t": 12},
        {"kind": "hbm", "x": 4400, "label": "HBM 메모리", "sub": "12층", "t": 16},
        {"kind": "fab", "x": 5500, "label": "이천 공장", "sub": "영업이익률 80%", "t": 20}], **{"in": "none"})], set="desk", drift=0.0)
    beats = [pbeat(4, "브래넌이 거리를 뛰어다니며 외쳤습니다.", v1, hook=True), pbeat(4, "인물 넷을 한 화면에.", v2), pbeat(5, "직독직해 시험.", v3), pbeat(24, "롱테이크 시험.", v4)]
    return {"key": "grtest", "look": "mint", "still": True, "file": "grtest", "yt_title": "grtest", "desc": "", "title": ["", ""], "beats": beats,
            "images": {}, "size": [1920, 1080], "style": "collage", "mood": "mintnoir", "mascot": False, "qa": False, "page": 30, "outro": 0.5, "hook_gap": 99,
            "test": True}                                         # 엔진 시험용 (실제 편 규칙 검사에서 뺌)


EPISODE = {"grtest": grtest}
