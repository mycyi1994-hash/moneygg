"""네트워크 없이 되는 핵심 로직 검증.

    python -m pytest tests/            (pytest 있으면)
    python tests/test_offline.py       (그냥 실행해도 됨)
"""

import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from shorts.models import Article
from shorts.news import sources
from shorts.news.rank import cluster, score_stories
from shorts.script.brief import build_brief, render_brief_md
from shorts.tts.srt import estimate_srt, parse_script, total_estimated_seconds

SAMPLE_RSS = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <item><title>코스피, 외국인 매수에 2% 급등</title>
    <link>http://ex.com/1</link>
    <pubDate>Mon, 06 Jul 2026 09:00:00 +0900</pubDate>
    <description>코스피가 상승 마감했다.</description></item>
  <item><title>원달러 환율 1390원 돌파</title>
    <link>http://ex.com/2</link>
    <pubDate>Mon, 06 Jul 2026 08:30:00 +0900</pubDate></item>
</channel></rss>"""


def test_rss_parse():
    # fetch_rss 내부 파싱 로직을 직접 검증(네트워크 없이)
    root = ET.fromstring(SAMPLE_RSS)
    items = [e for e in root.iter() if sources._localname(e.tag) == "item"]
    assert len(items) == 2
    title = sources._find_text(items[0], "title")
    assert "코스피" in title
    date = sources.parse_date(sources._find_text(items[0], "pubDate"))
    assert date is not None and date.year == 2026
    print("✓ RSS 파싱 OK")


def test_cluster_and_rank():
    now = datetime.now()
    arts = [
        Article("코스피 외국인 매수에 2% 급등", "u1", "한경", now - timedelta(hours=1)),
        Article("코스피 2% 급등 마감 외국인 순매수", "u2", "매경", now - timedelta(hours=1)),
        Article("코스피 상승 외국인 매수세 지속", "u3", "이데일리", now - timedelta(hours=2)),
        Article("원달러 환율 1390원 돌파", "u4", "한경", now - timedelta(hours=1)),
        Article("비트코인 5% 상승", "u5", "코인데스크", now - timedelta(hours=3)),
    ]
    stories = cluster(arts, threshold=0.3)
    # 코스피 3건이 한 스토리로 묶여야 함
    top_cov = max(s.coverage for s in stories)
    assert top_cov >= 3, f"코스피 묶기 실패: {[s.coverage for s in stories]}"
    ranked = score_stories(stories, {"coverage": 0.45, "recency": 0.25,
                                     "naver_volume": 0.15, "gdelt_volume": 0.15})
    assert ranked[0].coverage >= 3, "커버리지 높은 게 1위여야 함"
    assert ranked[0].score > 0
    print(f"✓ 클러스터/순위 OK (1위 커버리지 {ranked[0].coverage}곳, 점수 {ranked[0].score:.3f})")


def test_script_and_srt():
    script = """[HOOK] 환율이 하루 만에 20원 뛰었습니다.
[CONTEXT] 원달러가 1390원을 넘었어요. [강조: 한 달 새 40원] 올랐습니다.
[PAYOFF] 기름값, 밀가루, 직구 전부 조용히 비싸집니다.
[CTA] 당신은 어떻게 보세요? 댓글로."""
    caps = parse_script(script)
    assert len(caps) >= 4, f"자막 분해 실패: {len(caps)}"
    assert any(c.emphasis for c in caps), "강조 자막 감지 실패"
    assert not any("[강조" in c.text for c in caps), "강조 마커가 자막에 남음"
    srt = estimate_srt(caps, 5.0)
    assert "-->" in srt and "1\n" in srt
    dur = total_estimated_seconds(caps, 5.0)
    assert 5 < dur < 60, f"예상 길이 이상: {dur}"
    print(f"✓ 대본→자막 OK (자막 {len(caps)}줄, 예상 {dur:.1f}초)")


def test_brief():
    source = {"type": "topic", "topic": "한국은행 기준금리 동결", "key_title": "한국은행 기준금리 동결"}
    brief = build_brief(source, 45)
    assert brief["char_budget"] > 100
    md = render_brief_md(brief)
    assert "제작 브리핑" in md and "대본 생성 프롬프트" in md and "45초" in md
    print(f"✓ 브리핑 생성 OK (글자예산 {brief['char_budget']}자, 슬러그 {brief['slug']})")


def test_timelapse_helpers():
    from shorts.media.timelapse import format_won
    assert format_won(151_480_000) == "1억 5,148만원"
    assert format_won(1_000_000) == "100만원" and format_won(1e8) == "1억원"
    assert format_won(0.2523) == "0.25원" and format_won(3.94) == "3.9원"
    print("✓ 타임랩스 금액표기 OK")


def test_bgm():
    try:
        import scipy  # noqa: F401
    except ImportError:
        print("- BGM 테스트 건너뜀 (scipy 없음)")
        return
    from shorts.media.bgm import compose_epic, SR
    x = compose_epic(8, 1, 6, hits=[3])
    assert x.shape == (2, 8 * SR) and 0.5 < abs(x).max() <= 1.0
    print("✓ 에픽 BGM 합성 OK")


def test_motion_presets():
    from shorts.motion.countries import info
    from shorts.motion.presets import compound, lotto, trillion
    assert info("KOR")["flag"] == "kr" and info("KOR")["name"] == "한국"
    _, d, _ = lotto()
    assert d["outro"][1]["t"].endswith("8,145,060")
    _, d, _ = compound()
    final = d["scenarios"][2]["values"][-1]
    assert 6.09e8 < final < 6.11e8, final
    _, d, _ = trillion()
    assert len(d["stages"]) == 8 and d["stages"][4]["amount"] == 1e12
    print("✓ 모션 영상 프리셋 OK (로또·복리·1조원)")


def test_dopamine_series():
    import numpy as np
    from shorts.media import hype
    rng = np.random.default_rng(0)
    for k in ("hit", "whoosh", "pop", "coin", "kaching", "stamp", "punch", "ko", "rewind", "drop", "slot", "applause"):
        x = hype.sfx(k, rng)
        assert len(x) > 100 and np.all(np.isfinite(x)), k
    for st in hype.HYPE_STYLES:
        a = hype.compose_hype(st, 8, 1.7, 6, sfx_list=[{"t": 0.3, "type": "hit"}, {"t": 1.7, "type": "drop"}])
        assert a.shape == (2, 8 * 44100) and np.all(np.isfinite(a)), st
    from shorts.motion.new_b import loan_data
    d = loan_data()
    assert d["pay"] == 2387076 and 3.59e8 < d["totalInterest"] < 3.6e8, (d["pay"], d["totalInterest"])
    from shorts.motion.presets import PRESETS
    for name in ("d_passport", "d_gold", "b_loan", "b_half", "c_hanil", "c_coins"):
        assert name in PRESETS, name
    print("✓ 도파민 시리즈 (효과음·음악·대출 계산·프리셋 등록) OK")


def test_clean_shorts():
    """S안 '요즘 쇼츠': 훅 규칙 자동 검사 + 시범편 데이터."""
    import numpy as np
    from shorts.media import hype
    from shorts.motion.new_s import beat, build, hook, ask
    x = hype.sfx("thud", np.random.default_rng(0))
    assert len(x) > 100 and np.all(np.isfinite(x))
    ok = [hook("big", 3.3, "a", value=1), hook("big", 3.3, "b", value=2), hook("text", 3.4, "c", lines=["x"]),
          beat("text", 9.5, "d", lines=["x"]), hook("big", 3.5, "e", value=3), beat("text", 16.0, "f", lines=["x"]),
          hook("big", 3.5, "g", value=4), beat("text", 9.0, "h", lines=["x"])]
    d = build(["윗줄", "*아랫줄*"], ok, ask("질문?", "A", "B"), source="자료")
    assert 55 <= d["total"] <= 66 and d["beats"][0]["instant"] and d["outro"]["t0"] == d["beats"][-1]["t1"]
    bad = [hook("big", 3.3, "a", value=1), beat("text", 30, "b", lines=["x"]), beat("text", 22, "c", lines=["x"])]
    try:
        build(["a", "b"], bad, ask("q", "A", "B"), source="s")
        raise AssertionError("훅 규칙 위반을 못 잡음")
    except ValueError:
        pass
    from shorts.motion.presets import PRESETS
    scene, data, mood = PRESETS["s_nikkei"][1]()
    hooks = [b["t0"] for b in data["beats"] if b.get("hook")]
    assert scene == "sx" and mood == "clean" and hooks[0] == 0 and len([h for h in hooks if h <= 10]) >= 3
    s3 = ["s_nikkei", "s_buldak", "s_defense", "s_beauty", "s_kospi", "s_seohak", "s_pension", "s_birth", "s_hagwon",
          "s_jayoung", "s_worktime", "s_pir", "s_top1", "s_hhdebt", "s_deposit", "s_chanel", "s_usdebt", "s_buffett",
          "s_hyper", "s_jjajang"]
    for name in s3:                       # 3탄 20편: 등록 + 훅 규칙 통과(build 가 검사)
        assert name in PRESETS, name
        PRESETS[name][1]()
    print(f"✓ S안 요즘 쇼츠 (훅 규칙 검사·시범편 {data['total']}초·3탄 {len(s3)}편) OK")


def test_mystery_lab():
    """영어 Mystery Lab: 사실 계산 · 시간표 · 음악 구간표 · 덩어리 내레이션 → 장면 길이·자막 낱말 · 미스터리 음악."""
    import numpy as np
    from shorts.media.mystery import compose_mystery, hit_times
    from shorts.motion import lab
    ep = lab.fold()
    f = ep["facts"]
    assert f["moon_km"] == 439805 and f["strip_k"] == 107000 and (f["n_inv"], f["inv_m"]) == (21, 210), f
    assert (f["n_star"], f["n_univ"]) == (69, 103) and [r["m"] for r in f["rows"]] == [13.8, 55.1, 219.9, 879.1]
    d = lab.build(ep["title"], ep["beats"], series=ep["series"])["data"]
    assert 25 <= d["total"] <= 50, d["total"]
    hooks = [b["t0"] for b in d["beats"] if b.get("hook")]
    assert hooks[0] == 0 and all(b - a <= 10 for a, b in zip(hooks, hooks[1:] + [d["total"]])), hooks
    kinds = [p["kind"] for p in d["plan"]]
    assert kinds[0] == "hook" and kinds.index("build2") < kinds.index("drop") and "stop" in kinds, kinds
    assert all(0 <= e["t"] <= d["total"] for e in d["sfx"]) and 0.0 in hit_times(d["plan"], d["sfx"])
    first, last = d["beats"][0]["vis"], d["beats"][-1]["vis"]
    assert first["kind"] == last["kind"] == "tower" and last["grow"] == "start"         # 루프: 끝 화면 = 첫 화면
    # 덩어리 내레이션 흉내: 글자 시각으로 비트 길이와 자막 낱말 시각이 나옴
    groups = lab.chunk_beats(ep["beats"])
    assert [len(g["idx"]) for g in groups][1] == 1 and groups[1]["voice"] == {"speed": 1.0}   # 공개 문장은 따로 읽음
    takes = []
    for g in groups:
        text = g["text"]
        takes.append({"path": "x.mp3", "text": text, "cstart": [0.05 * i for i in range(len(text))],
                      "s0": 0.0, "s1": 0.05 * len(text)})
    timing, clips = lab.voice_timeline(ep["beats"], groups, takes)
    v = lab.build(ep["title"], ep["beats"], timing, clips, series=ep["series"])["data"]
    b2 = v["beats"][2]
    assert len(clips) == len(groups) and b2["cap"] == "Every fold *doubles* the thickness." and len(b2["wt"]) == 5
    assert all(b["t1"] > b["t0"] for b in v["beats"]) and abs(v["beats"][1]["t0"] - (0.03 + 0.05 * 46 - 0.06)) < 1e-6
    press = next(b for b in v["beats"] if b["vis"]["kind"] == "press")
    assert press["vis"]["hit"] == round(press["wt"][-1] - 0.03, 3) and press["sfx"][0]["at"] == press["vis"]["hit"]
    assert "00:00:00,000 -->" in lab.srt(d) and "*" not in lab.srt(d)
    a = compose_mystery(8, [{"t": 0, "kind": "hook"}, {"t": 1.5, "kind": "setup"}, {"t": 3, "kind": "stop"},
                            {"t": 3.4, "kind": "build2"}, {"t": 6, "kind": "drop"}], [{"t": 0, "type": "thud"}])
    assert a.shape == (2, 8 * 44100) and np.all(np.isfinite(a)) and 0.5 < np.abs(a).max() <= 1.0
    assert np.abs(a[:, int(5.6 * 44100):int(5.95 * 44100)]).max() < 0.2                    # 공개 직전 정적
    print(f"✓ Mystery Lab EP.06 ({d['total']}초, 훅 {len(hooks)}번, 음악 구간 {len(kinds)}개) OK")

def test_paper_collage():
    """한국어 종이 콜라주: 사실 계산 · 자막 쪽(조사 붙음·강조·'|') · Typecast 낱말 시각 → 장면·cue·카메라·흔들림·음악 전환 ·
    전환 효과음 · 지도 투영 · 다큐 음악 + 종이 효과음."""
    import numpy as np
    from shorts.media.docu import compose_paper, paper_fx
    from shorts.motion import paper
    ep = paper.tulip()
    assert ep["title"][0] == "튤립 하나에 *연봉 33년 치*" and "33년" in ep["yt_title"] and "|" not in ep["beats"][2]["say"]
    d, clips = paper.build(ep)
    assert 80 <= d["total"] <= 180 and not clips, d["total"]                     # 사용자 지시: 1분 20초 ~ 3분
    assert d["style"] == "collage" and paper.build({**ep, "style": "riso"})[0]["style"] == "riso"   # 그림체 3가지
    hooks = [b["t0"] + b.get("hook_at", 0) for b in d["beats"] if b.get("hook")]
    assert hooks[0] == 0 and all(b - a <= 21 for a, b in zip(hooks, hooks[1:] + [d["total"]])), hooks
    caps, _ = paper.pages("값은 순식간에 곤두박질쳤고, 역사상 첫 *거품 붕괴*로 남았습니다.", None)
    assert [c[1] for c in caps] == ["값은 순식간에 곤두박질쳤고,", "역사상 첫 *거품 붕괴*로 남았습니다."], caps
    caps, _ = paper.pages("이상한 건,| 그 겨울 구근은 전부 땅속에 있었다는 겁니다.", None)
    assert [c[1] for c in caps] == ["이상한 건,", "그 겨울 구근은 전부 땅속에 있었다는 겁니다."], caps
    # Typecast 흉내: 낱말마다 0.3초 → 비트 길이 · 자막 낱말 시각 · cue(그 낱말을 말하는 순간) · 카메라·흔들림·한마디
    words = [w for b in ep["beats"] for w in b["say"].split()]
    take = {"path": "x.wav", "end": 0.3 * len(words),
            "words": [{"text": w, "start": 0.3 * i, "end": 0.3 * i + 0.25} for i, w in enumerate(words)]}
    v, clips = paper.build(ep, take)
    b0 = v["beats"][0]
    assert clips == [{"t": 0.0, "path": "x.wav"}] and all(b["capT"][0] is not None for b in v["beats"])
    assert b0["vis"]["at"] == {"eq": 1.5, "yrs": 1.8}                                 # '숙련공'·'33년' = 6·7번째 낱말
    assert b0["cam"][0] == {"t": 1.5, "x": 700, "y": 1010, "z": 1.07} and {"t": 1.8, "a": 0.8} in b0["shakes"]
    assert b0["quip"] == {"t": 2.5, "s": "헐…"}
    assert any(abs(e["t"] - 1.8) < 1e-6 and e["type"] == "stamp" for e in v["sfx"])
    arch = next(b for b in v["beats"] if b["vis"]["kind"] == "archive")
    drop = round(arch["t0"] + arch["vis"]["at"]["big"], 3)
    assert {"t": drop, "kind": "drop"} in v["plan"] and {"t": arch["t0"], "kind": "build2"} in v["plan"]   # 빌드 → 공개 낱말에 쾅
    assert arch["hook_at"] == arch["vis"]["at"]["big"]
    tear = next(b for b in v["beats"] if b["vis"].get("trans") == "tear")
    assert any(e["type"] == "rip" and abs(e["t"] - tear["t0"] - 0.02) < 1e-6 for e in v["sfx"])            # 찢어지는 전환엔 찢는 소리
    assert paper._merc(9.0, 50.0) == (540.0, 910.0) and paper._merc(4.9, 52.37) == (449.8, 826.8)          # 지도 투영 (JS 와 같은 식)
    rng = np.random.default_rng(0)
    assert all(np.all(np.isfinite(paper_fx(k, rng))) for k in ("slap", "rip", "scribble", "chalk", "shutter", "clang", "poof", "crunch", "roll"))
    a = compose_paper(8, [{"t": 0, "kind": "hook"}, {"t": 1.5, "kind": "setup"}, {"t": 3, "kind": "stop"},
                          {"t": 3.4, "kind": "build2"}, {"t": 6, "kind": "drop"}],
                      [{"t": 0, "type": "thud"}, {"t": 1.5, "type": "whoosh", "dur": 0.45}, {"t": 2.0, "type": "rip"}])
    assert a.shape == (2, 8 * 44100) and np.all(np.isfinite(a)) and 0.5 < np.abs(a).max() <= 1.0
    assert np.abs(a[:, int(5.6 * 44100):int(5.95 * 44100)]).max() < 0.2                    # 공개 직전 정적
    print(f"✓ 종이 콜라주 튤립 ({d['total']}초, 훅 {len(hooks)}번, 비트 {len(d['beats'])}개) OK")


def test_paper_engine3():
    """종이 콜라주 3판 엔진: 조각(items) 자동 효과음 · cue 오타 검사 · 새 전환 소리 · 새 효과음 · 2편부터 모든 에피소드 규칙."""
    import re

    import numpy as np
    from shorts.media.docu import paper_fx
    from shorts.motion import paper
    from shorts.motion.assets import IMAGES
    from shorts.motion.eps._kit import I, year
    assert year("1929-09-03") == 1929.6712 and I("photo", "a", enter="place")["in"] == "place"
    ep = {"title": ["가", "나"], "images": {}, "beats": [
        paper.pbeat(4, "첫 *쾅* 숫자.", {"kind": "items", "items": [
            I("num", 0, v=25, enter="big"), I("stamp", "b", s="본전"), I("text", 0.5, s="타자기", enter="type"),
            I("yarn", "b", x=0, y=0, to=[100, 0]), I("bubble", 0, pop="b"), I("photo", "a", enter="place")]},
            hook=True, cue={"a": "첫", "b": "숫자."}),
        paper.pbeat(4, "다음 장면.", {"kind": "items", "trans": "crumple", "items": []}, hook=True),
        paper.pbeat(4, "불 장면.", {"kind": "items", "trans": "burn", "items": []}),
        paper.pbeat(4, "책장 장면.", {"kind": "items", "trans": "page", "items": []})]}
    d, _ = paper.build(ep)
    ty = {e["type"] for e in d["sfx"]}
    assert {"stamp", "type", "pin", "pop", "slap", "crumple", "flame", "page"} <= ty, ty
    assert not [1 for a, b in zip(d["sfx"], d["sfx"][1:]) if a["type"] == b["type"] and b["t"] - a["t"] < 0.07]
    bad = {**ep, "beats": [paper.pbeat(4, "첫 숫자.", {"kind": "items", "items": [I("stamp", "없는cue", s="x")]}, hook=True)]}
    try:
        paper.build(bad)
        raise AssertionError("cue 오타를 못 잡음")
    except AssertionError as e:
        assert "없는cue" in str(e), e
    rng = np.random.default_rng(0)
    assert all(np.all(np.isfinite(paper_fx(k, rng))) for k in ("crumple", "flame", "page", "type", "ding", "pin", "projector"))
    eps = {k: f for k, f in paper.episodes().items() if k != "tulip" and not f().get("size")}   # 가로 롱폼은 test_paper_long
    made = {f for m in list(sys.modules.values()) if (m.__name__ or "").startswith("shorts.motion.eps.")   # 손으로 만든 그림(LOCAL 에 적힌 것) — 출처는
            for a in ("LOCAL", "_LOCAL", "REMOTE", "_REMOTE") for v in (getattr(m, a, None) or {}).values()
            for f in [v if isinstance(v, str) else (v[0] if isinstance(v, tuple) and len(v) == 2 and not v[1] else None)] if f}                 # 편 자료 파일 머리말, 파일은 백업 브랜치(manifest)
    from shorts.motion import retention
    emoji = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
    for key, fn in eps.items():                                    # 2편부터: 길이·훅·그림체·제목·설명·그림 출처
        e = fn()
        d, _ = paper.build(e)
        hooks = [b["t0"] + b.get("hook_at", 0) for b in d["beats"] if b.get("hook")]
        if e.get("series") == "only-AI":                         # only-AI 홍보 쇼츠: 55~65초 (말 길이는 음절로 어림, 실제는 렌더 뒤 qa)
            est = retention.estimate(e)["total"]
            assert 50 <= est <= 70, (key, est)
        else:
            assert 80 <= d["total"] <= 180, (key, d["total"])
        assert hooks[0] == 0 and all(b - a <= 21 for a, b in zip(hooks, hooks[1:] + [d["total"]])), (key, hooks)
        assert e["style"] in ("collage", "news", "riso") and len(e["title"]) == 2, key
        assert "?" not in e["yt_title"] and not emoji.search(e["yt_title"] + e["desc"]), key
        caps_all = " ".join(b["cap"] for b in e["beats"])
        if e.get("series") == "only-AI":                          # 2026-11-10 사용자 지시: A/B 선택지·댓글 유도 없음, 끝은 열린 질문
            assert "댓글" not in e["desc"] + caps_all and "구독" not in caps_all and "?" in e["beats"][-1]["cap"] + e["beats"][-2]["cap"], key
        else:
            assert "댓글" in e["desc"] and "구독" not in caps_all, key
        local = Path("shorts/motion/web") if e.get("series") == "only-AI" else None   # only-AI: 위성·정지 화면·썸네일은 직접 만든 파일
        assert all(Path(p).name in IMAGES or (local and ((local / p).exists() or Path(p).name in made)) for p in e.get("images", {}).values()), key
        assert e["beats"][-1]["vis"]["kind"] in ("ab", "items") and (e.get("series") == "only-AI" or "댓글" in e["beats"][-1]["cap"]), key
    print(f"✓ 종이 콜라주 3판 엔진 (효과음 {len(ty)}종, 에피소드 {len(eps)}편 규칙) OK")



def test_paper_long():
    """롱폼 16:9: 가로 화면 크기 전달 · 숫자 계산(10-K) · 길이·훅 간격 · Edge 낱말 맞춤 · 썸네일 등록."""
    from shorts.motion import paper
    from shorts.motion.paper_thumb import SPECS
    from shorts.motion.render import size_of
    from shorts.tts.edge import align
    from shorts.motion.eps import _mcd_data as m
    from shorts.motion import retention
    assert (m.RENT_EOK, m.ROYALTY_EOK, m.RENT_X, m.MIN_RENT_EOK) == (104, 60, 1.7, 315)
    longs = {k: e for k, e in ((k, f()) for k, f in paper.episodes().items()) if e.get("size") and e["size"][0] > e["size"][1] and e.get("style") != "cine" and not e.get("test")}   # 실사 다큐 시안은 따로 · 세로 크기를 적은 지폐 판 쇼츠(buffett_short)는 빼고
    assert "mcd" in longs and "mcd" in SPECS
    for key, e in longs.items():
        d, _ = paper.build(e)
        assert d["size"] == [1920, 1080] and size_of(d) == (1920, 1080), key
        if e.get("series") == "only-AI":                                         # only-AI 롱폼: 편마다 정한 길이(분, 기본 25~40) — 음절 어림은 쉼(breathe)을 빼서 실제보다 짧음 → 아래쪽 0.8배까지
            est = retention.estimate(e)["total"]
            lo, hi = e.get("length", (25, 40))
            assert lo * 60 * 0.8 <= est <= hi * 60, (key, est, (lo, hi))
        else:
            est = retention.estimate(e)["total"]                               # 5~11분, 목소리 없이 글자 수로 어림 (비트 길이는 목소리 전엔 자리표 5초라 비트 수 × 5 가 됨 — 2026-12-31 갈래를 합치며 바로잡음)
            assert 240 <= est <= 660, (key, est)
        hooks = [b["t0"] + b.get("hook_at", 0) for b in d["beats"] if b.get("hook")]
        lp = retention.loop_stats(d)                                           # 궁금증 고리를 단 편(제작팀 2판): 훅 간격 대신 고리 공백 ≤ 2분
        assert hooks[0] == 0 and (lp["gap"] <= e.get("loop_gap", 120) if lp else
                                  all(b - a <= e["hook_gap"] for a, b in zip(hooks, hooks[1:] + [d["total"]]))), (key, hooks, lp)
        open_end = e.get("series") in ("only-AI", "econ")                      # only-AI·경제 손그림 롱폼: 참여 유도 없이 열린 질문으로 끝
        tail = e["beats"][-5:] if open_end else e["beats"][-1:]                 # only-AI 롱폼: 질문 뒤 첫 장면 회수·다음 편 예고
        if open_end:                                                           # 끝은 시청자에게 묻는 질문. 경제 롱폼은 댓글로 답해 달라는 말을 써도 됨
            assert any("?" in b["cap"] for b in tail), key                         # (사용자가 직접 쓴 국민연금 편의 끝: "여러분은 어느 쪽인가요? … 몇 년생이신지와 함께 댓글로 남겨 주세요")
            assert e.get("series") == "econ" or "댓글" not in e["desc"] + " ".join(b["cap"] for b in e["beats"]), key
        else:
            assert "댓글" in e["desc"] and any("댓글" in b["cap"] for b in tail), key
        assert "?" not in e["yt_title"], key
        assert any(b.get("chap") for b in e["beats"]), key                     # 왼쪽 위 장 이름표
    assert size_of({}) == (1080, 1920)                                          # 쇼츠는 그대로 세로
    import numpy as np
    from shorts.media.docu import paper_fx
    from shorts.motion.assets import FILMS, FOOTAGE
    rng = np.random.default_rng(1)                                             # 환경음 (BGM 말고 소리로 풍성하게)
    assert all(np.all(np.isfinite(paper_fx(k, rng, 1.5))) for k in ("propeller", "sizzle", "phone", "crowd"))
    film = Path("shorts/motion/web/assets/film")                                # only-AI: 청문회·위성 영상은 손으로 잘라 둔 파일(_oa_*.mp4) — 옛 컨테이너와 함께 사라짐
    assert all(dur > 0 for _f, _, dur, *_ in FOOTAGE.values())                  # 옛 기록 영상 구간 (4번째 값 = 프레임 가로)
    used = {n for k, e in longs.items() if e.get("series") != "only-AI" for n in (e.get("footage") or [])}   # 경제·역사 편: 원본 영화 주소가 꼭 있어야 새 기계에서 다시 뽑힘
    assert all(FOOTAGE[n][0] in FILMS or (film / f"_{FOOTAGE[n][0]}.mp4").exists() for n in used), [n for n in used if FOOTAGE[n][0] not in FILMS]
    w = align("1.9퍼센트, 그중 0.5퍼센트는 형제 몫.", [("1.9퍼센트", 0.1, 0.6), ("그중", 0.8, 0.3), ("0.5퍼센트는", 1.2, 0.7),
                                                      ("형제", 2.0, 0.3), ("몫", 2.4, 0.2)])
    assert [x["text"] for x in w] == ["1.9퍼센트,", "그중", "0.5퍼센트는", "형제", "몫."] and w[2]["start"] == 1.2
    w2 = align("가 나다 라", [("가", 0.0, 0.2), ("라", 1.0, 0.2)])               # Edge 가 빠뜨린 낱말은 앞뒤 사이로 채움
    assert len(w2) == 3 and 0.2 <= w2[1]["start"] < w2[1]["end"] <= 1.0
    print(f"✓ 롱폼 16:9 ({', '.join(longs)}: {d['total']:.0f}초, 훅 {len(hooks)}번) OK")

def test_rich_rules():
    """풍성함 행동강령 도구: 편안한 음악(calm) · 환경음 · 키네틱 글자 도우미 · 화면 검사(빈 화면·작은 그림·풍성함 점수)."""
    import numpy as np
    from shorts.media.calm import compose_calm
    from shorts.media.docu import AMB, paper_fx
    from shorts.motion.eps._kit import film, kin
    from shorts.motion.qa import _layout, _mask_skip, report, stats
    plan = [{"t": 0.0, "kind": "hook"}, {"t": 3.0, "kind": "setup"}, {"t": 6.0, "kind": "stop"}, {"t": 6.45, "kind": "tension"},
            {"t": 8.0, "kind": "build2"}, {"t": 10.0, "kind": "drop"}]
    bed, fx = compose_calm(12.0, plan, [{"t": 1.0, "type": "slap", "gain": 0.4}, {"t": 2.0, "type": "mine", "dur": 4.0, "gain": 0.2}])
    assert bed.shape == fx.shape and bed.shape[0] == 2 and np.isfinite(bed).all() and np.isfinite(fx).all() and np.abs(bed).max() > 0
    off, _ = compose_calm(5.0, plan[:2], [], music=False)                        # bgm: False → 음악 없음
    assert not np.any(off)
    rng = np.random.default_rng(3)
    assert all(np.isfinite(paper_fx(k, rng, 2.0)).all() and np.abs(paper_fx(k, rng, 2.0)).max() > 0 for k in AMB)
    k = kin("다이아몬드는 / *영원히* [빛난다]", "a")
    assert [w[0] for w in k["words"]] == ["다이아몬드는", "\n", "영원히", "빛난다"] and k["words"][2][2] == {"hl": "box"}
    assert film(0, [("a", 1.5), ("b", 2.0)])["seq"] == [["a", 1.5], ["b", 2.0]]
    lay = _layout((1920, 1080))
    keep = _mask_skip((220, 480), lay, 0.25)
    blank = np.full((220, 480), 200, np.uint8)
    full = blank.copy()
    full[40:170, 100:380] = 60                                                   # 큰 사진 하나 (패널의 약 35%)
    full[45:165, 105:375:6] = 230
    tiny = blank.copy()
    tiny[100:112, 300:312] = 40                                                  # 작은 그림 하나
    sb, sf, st = stats(blank, keep), stats(full, keep), stats(tiny, keep)
    assert sb["fill"] < 0.07 and sf["big"] > 0.3 and st["big"] < 0.1
    samples = [{"t": i * 0.5, "m": "probe", "mot": 2.0, **(sb if 4 <= i < 8 else sf)} for i in range(16)]
    rep = report(samples)
    kinds = [p["kind"] for p in rep["problems"]]
    assert "빈 화면" in kinds and rep["summary"]["rich"] > 0.5, rep
    print("✓ 풍성함 도구 (calm 음악·환경음 %d종·키네틱 글자·화면 검사) OK" % len(AMB))


def test_cine():
    """실사 다큐 모드: cine 그림체·noir 음악·개미 끔·종이 소리 빠짐·새 전환·오늘 돈 환산·신문 IIIF 잘라내기 주소."""
    import numpy as np
    from shorts.media.noir import compose_noir
    from shorts.motion import paper
    from shorts.motion.assets import IMAGES
    from shorts.motion.eps import ponzi as pz
    e = paper.episodes()["ponzi"]()
    assert (e["style"], e["mood"], e["mascot"]) == ("cine", "noir", False)
    d, _ = paper.build(e)
    assert d["mascot"] is False and d["style"] == "cine"
    kinds = {s["type"] for s in d["sfx"]}
    assert not kinds & {"slap", "scribble", "pin", "pop"}, kinds                 # 종이 소리는 빠지고
    assert {"thud", "crowd"} <= kinds, kinds                                      # 쿵·환경음은 남음
    assert {"dissolve", "black"} <= {b["vis"].get("trans") for b in d["beats"]}
    hooks = [b["t0"] + b.get("hook_at", 0) for b in d["beats"] if b.get("hook")]
    assert hooks[0] == 0 and all(b - a <= e["hook_gap"] for a, b in zip(hooks, hooks[1:] + [d["total"]]))
    assert round(pz.WEEK_KRW / 1e8) == 214 and round(pz.CASH_KRW / 1e8) == 2053
    for k in pz.IMAGES:                                                            # 그림마다 받을 곳(주소 또는 원본 TIFF)이 있음
        name = pz.IMAGES[k].split("/")[-1]
        assert name in IMAGES, name
    assert IMAGES["pz_ew0812_banner.jpg"][0].endswith("/60,110,5380,830/full/0/default.jpg")
    bed, fx = compose_noir(12.0, [{"t": 0, "kind": "hook"}, {"t": 4, "kind": "stop"}, {"t": 6, "kind": "drop"}], [{"t": 3, "type": "thud"}])
    assert bed.shape == fx.shape and np.all(np.isfinite(bed)) and 0.01 < np.abs(bed).max() < 5
    # 본편 (15분): cue 낱말·그림 주소·옛 영상 구간(1920 보스턴은 시간 숫자를 잘라 냄)·Typecast 나눠 읽기(2,000자 이하)
    from shorts.motion.assets import FILM_VF, FOOTAGE
    from shorts.motion.eps import ponzi_full as pf
    from shorts.tts.typecast import synth_chunks  # noqa: F401
    f = paper.episodes()["ponzi_full"]()
    f["hook_gap"] = 999                                                             # 훅 간격은 목소리 시각으로만 검사 (글자 비례 시각은 부정확)
    d2, _ = paper.build(f)
    assert len(d2["beats"]) > 100 and sum(len(b["say"]) for b in f["beats"]) > 6000
    for k in pf.IMAGES:
        assert pf.IMAGES[k].split("/")[-1] in IMAGES, k
    assert all(c in FOOTAGE for c in f["footage"]) and "crop" in FILM_VF["boston1920"]
    assert max(len(b["say"]) for b in f["beats"]) < 1900 and round(pf.DAY_KRW / 1e8) == 43 and 15 < pf.RATIO < 16
    print(f"✓ 실사 다큐 모드 (폰지 시안 {d['total']:.0f}초, 훅 {len(hooks)}번, 효과음 {len(kinds)}종 · 본편 비트 {len(d2['beats'])}개) OK")


def test_nine_rules():
    """9점 행동강령 검사: 폰지 1편(옛 영상 2편·구간 반복·글자 화면·음악 2가지)은 걸리고, 편별 자료 등록·새 음악 분위기가 됨."""
    import numpy as np
    from shorts.media.noir import compose_noir
    from shorts.motion import assets, paper
    from shorts.motion.qa import NINE, _edge_boxes, clip_uses, mood_runs, nine
    f = paper.episodes()["ponzi_full"]()
    assert f["nine"] is False                                                      # 행동강령 이전 편은 꺼 둠
    f["hook_gap"] = 999
    d, _ = paper.build(f)
    res = nine(d, assets.FOOTAGE)
    txt = " / ".join(res["problems"])
    assert res["stats"]["films"] == 2 and "옛 영상 2편" in txt and "같은 구간" in txt and "음악 분위기" in txt, txt
    assert max(len(u) for u in clip_uses(d).values()) > NINE["max_clip_uses"]
    assert {m for m, _, _ in mood_runs(d)} == {"noir", "jazz"}
    assert _edge_boxes([{"type": "text", "s": "a", "x0": 1500, "x1": 1915, "y0": 300, "y1": 360}], 1920, 880)       # 오른쪽 끝에 닿은 글자
    assert not _edge_boxes([{"type": "ponzi_doc", "s": "a", "x0": -50, "x1": 400, "y0": 300, "y1": 360}], 1920, 880)  # 서류 속 글자는 뺌
    assets.register({"films": {"_t": "x"}, "footage": {"_t_a": ("_t", 1.0, 2.0, 1280)}, "images": {"_t.jpg": "y"}})
    assert assets.FOOTAGE["_t_a"][0] == "_t" and "_t.jpg" in assets.IMAGES
    for k in ("_t",):
        assets.FILMS.pop(k, None)
    assets.FOOTAGE.pop("_t_a", None)
    assets.IMAGES.pop("_t.jpg", None)
    plan = [{"t": 0, "kind": "setup"}, {"t": 4, "kind": "urgent"}, {"t": 8, "kind": "elegy"}, {"t": 12, "kind": "grand"}]
    bed, fx = compose_noir(16.0, plan)
    seg = [float(np.abs(bed[:, int(a * 44100): int((a + 4) * 44100)]).max()) for a in (4, 8, 12)]
    assert all(x > 0.005 for x in seg), seg                                        # 새 분위기 구간마다 소리가 남
    print(f"✓ 9점 행동강령 검사 (1편 문제 {len(res['problems'])}건 잡음 · 편별 자료 등록 · 음악 분위기 3종) OK")


def test_r85_rules():
    """8.5 행동강령 v2 대본 검사: 미주일기식 약점(늦은 숫자·질문 공백·복합 위험·구독 요청·추락 위치)은 막고,
    기준을 지킨 대본은 통과. 밀도 문제가 하나뿐이면 경고만 (v1 은 완성 8편을 전부 막았음)."""
    from shorts.motion import paper, retention

    def page(t, s, **kw):
        return {"t0": t, "t1": t + 9.9, "caps": [[0, s]], **kw}
    eps = paper.episodes()
    assert not retention.on(eps["whitney"]()) and not retention.on(eps["tulip"]())          # 옛 편·쇼츠는 꺼짐
    assert retention.on({"key": "new", "size": [1920, 1080]}) and retention.on({"key": "x", "style": "cine"})
    assert retention._count_nums("1929년 10월 24일 12살 소년이 1,017만 주를 9달러 50센트에, 10시간 동안") == 4
    assert not retention._SUB.search("넷플릭스는 구독과 광고로 돈을 법니다") and retention._SUB.search("구독과 좋아요 부탁드립니다")
    good = [page(0, "하루 만에 *1,000억 달러*. 구글의 하사비스는 왜 코딩 대신 상상을 고집할까?", hook=True, hook_at=0)]
    for k in range(1, 60):                                                          # 10초마다 한 쪽, 약 10분
        s = f"하사비스는 {k}번째 장면에서 또 다른 길을 걷습니다." if k % 6 else "그런데 하사비스의 선택은 달랐을까?"
        good.append(page(k * 10, s, hook=k % 2 == 0, hook_at=0))
    good[-1]["caps"] = [[0, "코딩일까요, 상상일까요? 댓글로 골라 주세요?"]]
    ep = {"key": "_t", "size": [1920, 1080], "hero": ["하사비스"], "promise": ["1,000억 달러"], "next": "다음 편",
          "story": {"claim": "지능은 상상하는 힘", "words": ["상상"], "fall": 27, "turn": 40}}
    data = {"total": 600.0, "beats": good}
    res = retention.check(data, ep, thumbs=False)
    assert not res["problems"], res["problems"]
    assert res["stats"]["fall"] == 0.45 and res["stats"]["turn"] == 0.67
    late = " / ".join(retention.check(data, {**ep, "story": {**ep["story"], "fall": 5, "turn": 3}}, thumbs=False)["problems"])
    assert "추락 위치" in late and "반전 위치" in late and "앞에 있음" in late, late
    bad = [dict(b) for b in good]
    bad[0] = page(0, "지능을 해결하고, 그 지능으로 다른 모든 것을 해결한다.", hook=True, hook_at=0)
    bad[6] = page(60, "본격적인 영상 시작 전에 구독과 좋아요 부탁드립니다.")
    bad[20] = page(200, "아르곤은 딥스위 77.9%, LV벤치 91.7%, ERQA 87%, 지능 지수 59점, 1위 3관왕 2.5배 4.0 기록")
    for k in range(7, 59):
        if "?" in bad[k]["caps"][0][1]:
            bad[k] = page(k * 10, "하사비스는 다른 길을 걷습니다.")
    txt = " / ".join(retention.check({"total": 600.0, "beats": bad}, {**ep, "jargon": ["아르곤", "딥스위", "지능 지수"]}, thumbs=False)["problems"])
    for want in ("첫 숫자", "약속 낱말", "질문·열린 고리 공백", "복합 위험", "구독 요청"):
        assert want in txt, (want, txt)
    one = [dict(b) for b in good]                                                   # 숫자 연타 하나만 → 막지 않고 경고
    one[20] = page(200, "하사비스는 77.9%, 91.7%, 87%, 59점, 3관왕, 2.5배, 4.0 기록을 냈습니다.")
    r1 = retention.check({"total": 600.0, "beats": one}, ep, thumbs=False)
    assert not r1["problems"] and any("숫자" in w for w in r1["warnings"]), (r1["problems"], r1["warnings"])
    tt = dict(retention.thumb_texts(eps["whitney"]()))                              # 썸네일 글자 꺼내기
    assert "도둑 이었다" in tt and min(tt.values()) >= 76
    d = retention.estimate(eps["iceland"]())                                        # 음절로 길이 어림 (실제 7분 38초)
    assert 400 < d["total"] < 500 and all(b["t1"] > b["t0"] for b in d["beats"])
    print(f"✓ 8.5 행동강령 v2 대본 검사 (약점 잡음 · 단독 밀도 문제는 경고 · 추락·반전 위치 · 길이 어림 {d['total'] / 60:.1f}분) OK")


def test_ai_music():
    """mood 'ai' (only-AI 채널): 경이·신호·겨울·돌파 네 분위기가 다 소리를 내고, 정적은 조용하고, 9점 검사가 분위기로 셈."""
    import numpy as np
    from shorts.media.aimusic import compose_ai
    from shorts.motion.qa import MOOD
    plan = [{"t": 0, "kind": "wonder"}, {"t": 6, "kind": "signal"}, {"t": 12, "kind": "winter"}, {"t": 17.5, "kind": "stop"},
            {"t": 18, "kind": "breakthrough"}]
    bed, fx = compose_ai(24.0, plan, [{"t": 3.0, "type": "whoosh"}])
    rms = [float(np.sqrt((bed[:, int(a * 44100):int(b * 44100)] ** 2).mean())) for a, b in ((1, 6), (7, 12), (13, 17), (19, 23))]
    quiet = float(np.sqrt((bed[:, int(17.6 * 44100):int(17.9 * 44100)] ** 2).mean()))
    assert min(rms) > 0 and quiet < min(rms) * 0.5 and np.isfinite(bed).all() and np.abs(fx).max() > 0, (rms, quiet)
    assert {MOOD[k] for k in ("wonder", "signal", "winter", "breakthrough")} == {"wonder", "signal", "winter", "breakthrough"}
    print(f"✓ AI 음악 4분위기 (구간 크기 {min(rms) / max(rms):.2f}배 안 · 정적) OK")


def test_voice_default():
    """목소리 (2026-11-09): 새 편 기본은 Typecast '수호' 1.0, 그 전에 만든 편은 '필재' 그대로 (캐시·완성본과 같게)."""
    from shorts.motion import m3d, paper
    from shorts.tts import typecast
    assert typecast.DEFAULT_VOICE == typecast.SUHO == "tc_656825f6e05ddffee8b0ef5e" and typecast.TEMPOS[typecast.SUHO] == 1.0
    allx = {k: e for k, e in ((k, f()) for k, f in paper.episodes().items()) if not e.get("test")}   # 엔진 시험용 편(grtest)은 빼고
    old = {k: e for k, e in allx.items() if e.get("series") != "only-AI"}
    new = {k: e for k, e in allx.items() if e.get("series") == "only-AI"}
    assert new and all((e.get("voice") or typecast.DEFAULT_VOICE) == typecast.SUHO for e in new.values()), list(new)
    assert all(e.get("voice") == typecast.PILJAE for e in old.values()), [k for k, e in old.items() if e.get("voice") != typecast.PILJAE]
    assert all(f()["voice"] == typecast.PILJAE for f in m3d.EPISODES.values())
    assert m3d._ep("_new", ["", ""], "", "", [])["voice"] == typecast.SUHO
    print(f"✓ 목소리 기본값 (새 편 수호 1.0 · 옛 편 {len(old) + len(m3d.EPISODES)}편 필재 고정) OK")


def test_mint_look():
    """지폐 판(경제 롱폼): 겹침 검사 · 효과음 바꿔 달기 · 꼭지 위치 · 전환 돌려 쓰기."""
    from shorts.motion.qa import _overlap_pairs
    from shorts.media.sfxlib import KINDS, convert, names
    from shorts.motion.eps._bf_kit import TAP, tank
    from shorts.motion.paper import _mint_trans
    rec = [{"k": "t", "s": "1967 · $19.4M", "plate": False, "b": [100, 300, 400, 360]}, {"k": "p", "p": [[250, 250], [250, 420]]},
           {"k": "t", "s": "다른 글", "plate": False, "b": [600, 300, 800, 360]}, {"k": "p", "p": [[600, 200], [800, 200]]}]
    kinds = [k for k, a, _b in _overlap_pairs(rec, 880)]
    assert kinds == ["선이 글자를 지남"], kinds                               # 선이 지나는 글자만 걸림
    assert _overlap_pairs([{"k": "t", "s": "a", "b": [300, 300, 400, 340]}, {"k": "n", "s": "b", "b": [350, 310, 460, 360]}], 880)[0][0] == "숫자와 글자 겹침"
    mine, rest = convert([{"t": 0, "type": "thud", "gain": 0.5}, {"t": 0.1, "type": "slap"}, {"t": 1, "type": "whoosh", "gain": 0.2},
                          {"t": 2, "type": "street", "gain": 0.2}, {"t": 3, "type": "m_stamp"}, {"t": 3.2, "type": "m_sub"}])
    assert [e["type"] for e in mine if e["type"] != "m_amb"] == ["m_knock", "m_flip", "m_stamp"], (mine, rest)
    assert [e.get("name", e["type"]) for e in mine + rest if e["type"] in ("m_amb", "street")] == ["street"], (mine, rest)   # 장소 소리: 실제 녹음(m_amb)이 있으면 그것, 없으면 합성
    assert all(names(k) for k in ("flip", "coin", "coins", "type", "slide", "place", "knock", "bell", "rustle")) and "m_stamp" in KINDS
    w, h = 520, 420
    sp = tank(960, 520, w, h)[1]                                                # 꼭지는 통 오른쪽 옆 (아래 이름표를 가로지르지 않음)
    assert max(y for _x, y in sp) <= 520 + h / 2 and min(x for x, _y in sp) >= 960 + w / 2 and sp[-1] == (960 + TAP(w, h)[0], 520 + TAP(w, h)[1])
    beats = [{"vis": {"items": [], "trans": "dissolve"}} for _ in range(8)]
    beats[2]["vis"]["items"] = [{"type": "nxh1_doc", "t": 0}]
    beats[3]["vis"]["items"] = [{"type": "nxana_num", "t": 0.1}]
    _mint_trans(beats)
    tr = [b["vis"]["trans"] for b in beats]
    assert tr[2] == "page" and tr[3] == "press" and all(a != b for a, b in zip(tr[1:], tr[2:])), tr
    print("✓ 지폐 판 (겹침 검사 · 실제 녹음 효과음 · 옆 꼭지 · 전환 돌려 쓰기) OK")


def test_gold_final():
    """AI 골드러시 3.1판 (2026-11-19 최종 검수): 화면 전체 조각은 가운데 좌표, 옛 영화 구간은 글자 카드 앞에서 끊음,
    꼬리표와 같은 말을 하는 생각 구름 없음, 막대는 첫 막대가 비트 시작에."""
    from shorts.motion.eps import gold
    from shorts.motion.eps._gr_assets import FOOTAGE
    ep = gold.gold()
    assert len(ep["beats"]) == 90
    for i, b in enumerate(ep["beats"]):
        its = b["vis"].get("items") or []
        for it in its:
            if it.get("type") in ("gr_air", "gr_grade", "gr_depth"):
                assert (it.get("x"), it.get("y")) == (960, 440), (i, it["type"])
        if i in (84, 88):                                             # 꼬리표(손님: … / 브래넌?)와 같은 말을 하던 구름은 뺌
            assert not any(it.get("bubbles") for it in its if it.get("type") == "gr_char"), (i, "꼬리표 + 생각 구름")
    assert FOOTAGE["gr_line"][2] <= 3.6 and FOOTAGE["gr_camp"][2] <= 4.8
    for k in (31, 47, 57):
        bars = [it for it in ep["beats"][k]["vis"]["items"] if it.get("type") == "gr_bars"][0]["bars"]
        assert isinstance(bars[0].get("t"), (int, float)) and bars[0]["t"] <= 0.5, k
    js = (Path(__file__).resolve().parent.parent / "shorts/motion/web/scenes/paper_gr.js").read_text()
    assert "h * 0.56 + r" in js and "t: 'gr_axis'" in js and "-385 * s" in js
    print("✓ AI 골드러시 3.1판 (가운데 좌표 · 글자 카드 앞 끊기 · 구름 · 첫 막대 · 겹침 상자) OK")


def test_volcker():
    """경제 롱폼 3편 '대통령 대 중앙은행' (2026-12-08): 93비트 · 같은 샷 종류 연속 없음 · 화면 전체 조각 가운데 좌표 ·
    글자는 제 색(raw, 지폐 판 잉크 바꾸기 끔) · 옅은 바탕 판은 글자 띠 대상 아님 · 새 음악 mood 'seventies' ·
    직독직해 줄 맞춤 · 메모 카드 줄 크기 · 사람 줄 go=0."""
    from shorts.motion.eps import volcker
    from shorts.motion.eps._vk_vis import SHOT
    from shorts.motion.eps._vk_script import S
    from shorts.media import vkmusic
    ep = volcker.volcker()
    assert len(ep["beats"]) == 93 and not volcker.STALE
    keys = [kw["k"] for _, _, kw in S]
    kind = lambda s: s.split("(")[0].split("+")[0]                                 # noqa: E731
    assert all(kind(SHOT[a]) != kind(SHOT[b]) for a, b in zip(keys, keys[1:]))
    for i, b in enumerate(ep["beats"]):
        for it in b["vis"].get("items") or []:
            if it.get("type") in ("vk_air", "vk_grade", "gr_depth", "vk_bg"):
                assert (it.get("x"), it.get("y")) == (960, 440), (i, it["type"])
            if it.get("type") == "text":
                assert it.get("raw"), (i, it.get("s"))
            if it.get("type") == "mint_raw" and it.get("z") == -1:
                assert it.get("media") is False, (i, "바탕 판")
    assert ep["mood"] == "seventies" and {"soul", "funk", "volcker", "answer"} <= set(vkmusic.KINDS)
    web = Path(__file__).resolve().parent.parent / "shorts/motion/web"
    assert "if (wide > W) size *= W / wide;" in (web / "scenes/paper_gr.js").read_text()
    assert "go = it.go == null ? 3 : it.go" in (web / "scenes/paper_gr.js").read_text()
    assert "const ls = ln.size || sz" in (web / "scenes/paper_mint_sets.js").read_text()
    assert "o.rawText && lumOf(o.color) < 0.5" in (web / "kits/paper.js").read_text()
    print("✓ 대통령 대 중앙은행 (93비트 · 샷 연속 없음 · 제 색 글자 · seventies · 직독직해 맞춤) OK")


def test_drive_args():
    """드라이브 올리기: --in 부모 폴더 안에 --folder 묶음 폴더 (커넥터로 옮기지 않음, 2026-12-08)."""
    from shorts.drive import parse_args
    a = parse_args(["env", "v.mp4", "v.txt", "--folder", "경제 롱폼 3편", "--in", "도파민 쇼츠", "--names", "제목.mp4", "제목.txt"])
    assert a == {"auth": "env", "files": ["v.mp4", "v.txt"], "names": ["제목.mp4", "제목.txt"], "folder": "경제 롱폼 3편", "inside": "도파민 쇼츠"}, a
    b = parse_args(["tok.txt", "v.mp4"])
    assert b["folder"] is None and b["inside"] is None and b["files"] == ["v.mp4"] and b["names"] == []
    print("✓ 드라이브 인자 (--folder · --in · --names) OK")


def test_checker41():
    """검사기 고침 (2026-12-19, 볼커 편 피드백): 인용 속 '?' 는 질문 아님 · 날짜(기간 빼고) · 시청자 몫 · 모든 글자 자동 검사 · 4.1 표."""
    from shorts.motion import bar41, retention

    def B(t0, t1, cap, **kw):
        return {"t0": t0, "t1": t1, "caps": [[0, cap]], "vis": {"items": kw.pop("items", [])}, **kw}
    beats = [B(0, 10, "1981년 10월, 금리는 18.6%였습니다."), B(10, 20, "닉슨은 \u201c갈 데까지 간 건가?\u201d 하고 물었습니다."),
             B(20, 30, "10년 뒤, 90일 동안 이어졌습니다."), B(30, 40, "지금 우리로 치면 내 대출은 어떻게 될까요?"), B(40, 400, "그리고 긴 이야기.")]
    data = {"beats": beats, "total": 400}
    assert retention.viewer_asks(data) == [30], retention.viewer_asks(data)          # 인용 속 '?' 는 빼고
    tagged = {"beats": [dict(b) for b in beats], "total": 400}
    tagged["beats"][4]["ask"] = "Q2"
    assert retention.viewer_asks(tagged) == [40]                                     # ask 표시가 있으면 그것만
    ds = retention.date_stats(data)
    assert ds["n"] == 1 and ds["starts"] == 1, ds                                    # '10년 뒤'·'90일 동안'은 날짜 아님
    me = retention.viewer_share(data)
    assert me["sec"] == 10 and me["gap"] == 360 and not me["tagged"], me            # 구간 안은 공백 아님 → 40~400
    # 모든 글자 기록으로: 작은 손글씨 · 글자끼리 겹침 · 띠에 먹힘 · 엉뚱한 한글 · 인물 잘림 · 빈 상자 · 줄이 늦게
    its = [{"type": "gr_page", "s": "1억"}, {"type": "mint_mtag", "s": "약 3.7배"}, {"type": "vk_flap", "s": "4.00%", "from": "3.75%"},
           {"type": "gr_char", "who": "burns"}, {"type": "gr_board", "rows": ["기준금리", "집 대출", "19%", "18.6%"]}]
    d2 = {"beats": [{"t0": 0, "t1": 10, "caps": [[0, "x"]], "vis": {"trans": "cut", "items": its}}], "total": 10}
    def G(i, s, b, px=50, f="Pretendard"):
        return {"id": f"0.{i}", "s": s, "b": b, "px": px, "a": 1, "f": f}
    recs = []
    for k in range(8):
        t = k * 0.5
        gl = [G(0, "1억 원을", [100, 100, 300, 130], px=30, f="NanumPen"), G(1, "약 3.7배", [1360, 300, 1640, 400]),
              G(2, "18.6%", [1300, 380, 1500, 440])] + ([G(2, "억", [900, 400, 980, 500], px=120)] if k == 5 else [])   # 넘김 중 한 장만 스침
        if t >= 2.0:
            gl += [G(4, s, [600, 100 * j, 800, 100 * j + 40]) for j, s in enumerate(["기준금리", "집 대출", "19%", "18.6%"][: 2 + (t >= 3.0) + (t >= 3.5)])]
        ra = [{"k": "x", "id": "9.9", "t": "vk_bg", "b": [1280, 350, 1700, 460]}, {"k": "m", "t": "gr_char", "id": "0.3", "b": [1700, 400, 2000, 880]}]
        recs.append({"t": t, "gl": gl, "ra": ra, "dr": [{"id": "0.4", "ty": "gr_board", "a": 1}] + [{"id": f"0.{i}", "a": 1} for i in range(4)]})
    scan = {"recs": recs, "samples": [], "panel": (1920, 880)}
    kinds = {f["kind"] for f in bar41.glyph_issues(scan, d2)}
    assert kinds >= {"작은 글자", "글자끼리 겹침", "띠·장식에 먹힘", "엉뚱한 글자", "인물이 화면 끝에서 잘림"}, kinds
    small = [f for f in bar41.glyph_issues(scan, d2) if f["kind"] == "작은 글자"]
    assert small and "손글씨" in small[0]["b"]
    eb = bar41.empty_boxes(scan, d2)
    assert [f["kind"] for f in eb] == ["빈 상자"] and eb[0]["t1"] - eb[0]["t0"] >= 2.0, eb
    recs2 = [{**r, "dr": [{"id": "0.4", "a": 1}], "gl": [g for g in r["gl"] if g["id"] == "0.4"] or [G(4, "기준금리", [600, 0, 800, 40])]} for r in recs]
    eb2 = bar41.empty_boxes({**scan, "recs": recs2}, d2)
    assert [f["kind"] for f in eb2] == ["줄이 늦게 채워짐"], eb2
    # 4.1 표: 원문 카드 · 정점 · 챕터 · 제목 검색어
    # 다른 부품끼리의 빈 칸: 이름표 '기준금리'는 0초, 값 '19%'는 2초 뒤 바로 위 · 글을 적는 판(surf)이 먼저, 그 위 글은 2초 뒤
    its3 = [{"type": "text", "s": "기준금리"}, {"type": "text", "s": "19%"}, {"type": "gr_prop", "kind": "lumber"}, {"type": "mint_scrawl", "s": "To: Mr. Paul Volcker"}]
    d4 = {"beats": [{"t0": 0, "t1": 6, "caps": [[0, "x"]], "vis": {"trans": "cut", "items": its3}}], "total": 6}
    recs4 = [{"t": k * 0.5, "dr": [], "gl": [G(0, "기준금리", [330, 660, 500, 710])] + ([G(1, "19%", [250, 425, 560, 540], px=132), G(3, "To: Mr. Paul Volcker", [730, 544, 1218, 611])] if k >= 4 else []),
              "ra": [{"k": "m", "t": "gr_prop", "surf": 1, "id": "0.2", "b": [700, 500, 1250, 640]}]} for k in range(12)]
    ls = bar41.late_slots({"recs": recs4, "panel": (1920, 880)}, d4)
    assert sorted(f["kind"] for f in ls) == ["빈 칸(값이 늦게)", "빈 판(글이 늦게)"], ls
    assert bar41.chapters("0:00 시작\n1:20 금리\n10:05 끝") == [(0, "시작"), (80, "금리"), (605, "끝")]
    d3 = {"beats": [B(0, 50, "a", k="p1", items=[{"type": "gr_dual"}, {"type": "gr_dual", "cont": True}]), B(50, 100, "b", k="p2")],
          "total": 100, "plan": [{"t": 49.0, "kind": "stop"}]}
    assert bar41.cards(d3) == 1
    pk = bar41.peak(d3, {"peak": ["p1", "p2"]})
    assert pk["len"] == 100 and pk["stop"], pk
    card = bar41.scorecard(d3, {"yt_title": "볼커가 말한 금리", "keywords": ["볼커"], "desc": "0:00 a\n0:30 b\n1:00 c", "peak": ["p1", "p2"]})
    rows = {r[1]: r[4] for r in card["rows"]}
    assert rows["제목 검색어"] and rows["설명란 챕터"] and rows["정점 길이"] and rows["원문 카드"], rows
    assert bar41.on({"bar": "4.1"}) and not bar41.on({"look": "mint"})
    d5 = {"beats": [B(0, 10, "a", items=[{"type": "gr_char", "who": "burns"}, {"type": "gr_people"}])], "total": 10, "mascot": False}
    assert bar41.people(d5) == {"gr_char": 1, "gr_people": 1} and bar41.people({**d5, "beats": [], "mascot": True}) == {"마스코트": 1}
    rows5 = {r[1]: r[4] for r in bar41.scorecard(d5, {})["rows"]}
    assert rows5["만화 인물"] is False                                              # 인물은 새 편 금지 (2026-12-19)
    # 화면 검사 전 '가장 센 진짜 자료' (2026-12-20 topcap): 녹음이 없으면 화면 계획 속 화면 가득·또렷한 옛 영상 조각만 셈
    fullit = {"type": "footage", "clip": "c1", "t": 2.0, "w": 1920, "h": 880}
    d6 = {"size": [1920, 1080], "total": 30, "beats": [B(0, 10, "a", items=[{"type": "text", "s": "메모: 0초부터 영상 화면 가득"}]),
                                                        B(10, 30, "b", items=[dict(fullit, w=600, h=400), dict(fullit, alpha=0.3), dict(fullit, t="c0"), fullit])]}
    assert bar41.planned_strongest(d6) == 12.0                                        # 작은 창·옅은 깔개·낱말 시각은 빼고, 메모 글은 안 셈
    assert bar41.planned_strongest({**d6, "beats": d6["beats"][:1]}) is None
    rows6 = {r[1]: (r[2], r[4]) for r in bar41.scorecard(d6, {})["rows"]}
    assert rows6["가장 센 진짜 자료"][1] and "화면 계획" in rows6["가장 센 진짜 자료"][0], rows6["가장 센 진짜 자료"]
    late = {**d6, "beats": [B(0, 20, "a"), B(20, 30, "b", items=[fullit])]}
    assert {r[1]: r[4] for r in bar41.scorecard(late, {})["rows"]}["가장 센 진짜 자료"] is False   # 22초 > 15초
    tape = {**d6, "beats": [B(0, 10, "a", tape={"kind": "x", "at": 0.3}), d6["beats"][1]]}
    assert bar41.strongest(tape, None) == 0.3 and "화면 계획" not in {r[1]: r[2] for r in bar41.scorecard(tape, {})["rows"]}["가장 센 진짜 자료"]
    print("✓ 검사기 4.1 (인용 속 '?' · 날짜 · 시청자 몫 · 글자 자동 검사 · 빈 상자 · 성적표) OK")


def test_shotline():
    """샷 시간표 (2026-12-19): 한 문장 안 컷(shots)·돌아오기(resume) · 그림 넘김 시점(pic: J·L 컷) · 붙들기(hold).
    자막은 원래와 같은 순간에 같은 글(문장 시작 0.15초 빼고), 흔들림·말 구간은 절대 시각 그대로, 샷 표가 몰아치기·말 중간 컷을 셈."""
    import copy
    from shorts.motion import bar41, retention
    from shorts.motion.paper import build, pbeat, srt_pages

    def I(t, s, **kw):
        return {"type": "text", "t": t, "s": s, "x": 960, "y": 400, "size": 60, **kw}

    def ep(on):
        B = [pbeat(3, "첫 문장은 그냥 갑니다.", {"kind": "items", "group": "G", "items": [I(0, "판 G")]}, hook=True),
             pbeat(3, "둘째 문장은 중간에 삽입 컷이 들어갔다가| 원래 그림으로 돌아옵니다.", {"kind": "items", "group": "G", "items": [I("a", "G 둘째")]},
                   cue={"a": "둘째", "ins": "삽입", "back": "원래"}, shake=["ins"],
                   **({"shots": [{"at": "ins", "items": [I(0, "삽입!")], "bg": "desk"}, {"at": "back", "resume": True}]} if on else {})),
             pbeat(3, "셋째 문장은 소리가 먼저 넘어갑니다.", {"kind": "items", "items": [I(0, "셋째")]}, **({"pic": 0.8} if on else {})),
             pbeat(3, "넷째 문장은 같은 그림을 붙듭니다.", {"kind": "items", "items": [I(0.2, "넷째", y=600)]}, **({"hold": True} if on else {})),
             pbeat(3, "다섯째 문장은 그림이 먼저 옵니다.", {"kind": "items", "items": [I(0, "다섯째")]}, **({"pic": -0.7} if on else {}))]
        return {"title": "샷 시험", "beats": B, "hook_gap": 1e9, "page": 18}

    e0, e1 = ep(False), ep(True)
    words, t = [], 0.3
    for b in e0["beats"]:
        for w in b["say"].split():
            words.append({"start": round(t, 3), "end": round(t + 0.3, 3), "text": w})
            t += 0.38
        t += 0.9
    take = {"words": words, "end": round(t, 3), "path": "x.wav"}
    d0, _ = build(e0, take)
    d1, _ = build(copy.deepcopy(e1), take)
    B = d1["beats"]
    assert len(B) == 7 and all(abs(a["t1"] - b["t0"]) < 1e-6 for a, b in zip(B, B[1:]))

    def shown(d, t):
        bb = d["beats"][max(k for k, b in enumerate(d["beats"]) if b["t0"] <= t + 1e-9)]
        cur = None
        for c in bb["caps"]:
            if t - bb["t0"] >= c[0] - 1e-6:
                cur = (c[1], round(bb["t0"] + c[0], 3))
        return cur
    starts = [b["t0"] for b in d0["beats"]]
    for k in range(int(d0["total"] / 0.02)):
        t = round(k * 0.02 + 0.005, 3)
        if any(s <= t < s + 0.15 for s in starts):
            continue
        if (shown(d1, t) or ("x",))[0] == "":                                  # 긴 쉼·끝 여운에서 내린 자막 (2026-12-24): 말이 끝나고 0.9초 뒤, 다음 말까지 2.5초 넘게 빈 곳에서만
            assert t >= max(w["end"] for w in words if w["end"] <= t) + 0.89 and not any(t < w["start"] < t + 1.5 for w in words), t
            continue
        assert shown(d0, t) == shown(d1, t), (t, shown(d0, t), shown(d1, t))
    pg = lambda d: sorted((round(b["t0"] + c[0], 3), c[1]) for b in d["beats"] for c in b["caps"] if len(c) < 3 and c[1])   # noqa: E731
    assert pg(d0) == pg(d1)                                                    # 이어 붙인 쪽 빼면 쪽은 한 번씩
    assert [x["cap"] for x in srt_pages(d1)] == [c for _, c in pg(d0)]
    sh = lambda d: sorted(round(b["t0"] + s["t"], 3) for b in d["beats"] for s in b["shakes"])   # noqa: E731
    assert sh(d0) == sh(d1)
    ins = [b for b in B if b["of"] == 1]
    assert ins[1]["vis"]["hardcut"] and ins[1]["vis"]["items"][0]["in"] == "none" and ins[2]["gs"] == B[0]["gs"]   # 진짜 컷 · 다 된 그림 · 돌아오기
    assert B[5]["gs"] == B[4]["gs"]                                            # 붙들기
    assert abs(next(b for b in B if b["of"] == 2)["t0"] - (d0["beats"][2]["t0"] + 0.8)) < 1e-6   # J 컷
    assert len(retention.sentences(d1)) == 5 and len(retention.pages_of(d1)) == len(retention.pages_of(d0))
    st = bar41.shot_stats(d1)
    assert st["n"] == 5 and st["rush"] == 1 and st["mid"] == 3, {k: v for k, v in st.items() if k != "shots"}
    st0 = bar41.shot_stats(d0)
    assert st0["rush"] == 0 and st0["mid"] == 0 and st0["mech"] == 0.0     # 샷 없는 편: 말 끝 0.9초 뒤 (0.2~0.6 아님)
    print("✓ 샷 시간표 (한 문장 안 컷 · 돌아오기 · J·L 컷 · 붙들기 · 자막 따로 · 샷 표) OK")


def test_real_tools():
    """진짜 자료 도구 (2026-12-19): 사진 자동 입체(auto) · 이름 있는 카메라(camera) · 화면 속으로(portal) · 사람 없는 세트(gr_set)."""
    from shorts.motion import depth, paper
    from shorts.motion.paper import build, pbeat
    for k in depth.MOVES:                                              # 카메라 이름마다 키프레임 시각이 앞으로만 감
        mv = depth.move(k, {"c": [0.7, 0.4]}, 6.0)
        ts = [c[0] for c in mv["cam"]]
        assert ts == sorted(ts) and ts[-1] <= 6.0 + 1e-9, (k, ts)
    assert depth.layers({"ok": True, "area": 0.1, "key": "x__fg"})[-1]["mask"] == "x__fg"
    assert "mask" not in str(depth.layers(None))                      # 나눌 수 없으면 바닥 띠만
    orig = depth.info
    depth.info = lambda n: {"key": "ph__fg", "png": "assets/img/_mask/ph.png", "c": [0.6, 0.45], "area": 0.3, "ok": True}
    try:
        AIR = {"type": "text", "t": 0, "s": "글", "x": 960, "y": 300, "size": 60}
        B = [pbeat(4, "첫 장면은 거실입니다.", {"kind": "items", "items": [{"type": "gr_set", "t": 0, "x": 960, "y": 440, "room": "living",
                                                                    "screen": {"img": "ph"}}, AIR]}, hook=True, camera=("push", 1290, 330)),
             pbeat(4, "그 화면 속으로 들어갑니다.", {"kind": "items", "trans": "portal", "group": "P",
                                                 "items": [{"type": "gr_depth", "t": 0, "x": 960, "y": 440, "img": "ph", "auto": "rack"}]}),
             pbeat(4, "같은 사진을 계속 봅니다.", {"kind": "items", "group": "P", "items": [AIR]}),
             pbeat(4, "다시 거실로 나옵니다.", {"kind": "items", "trans": "unportal", "items": [{"type": "gr_set", "t": 0, "x": 960, "y": 440, "room": "office"}]})]
        d, _ = build({"title": "도구 시험", "beats": B, "hook_gap": 1e9, "size": [1920, 1080], "images": {"ph": "assets/img/ph.jpg"}}, None)
    finally:
        depth.info = orig
    b0, b1, b3 = d["beats"][0], d["beats"][1], d["beats"][3]
    assert b0["cam"][0]["x"] == 1290 and b0["cam"][0]["d"] == 4.0 and b0["vis"]["drift"] == 0.004   # 이름 → 그림판 끝까지 이어지는 키프레임 + 흐름 끔
    it = b1["vis"]["items"][0]
    assert "auto" not in it and it["layers"][-1]["mask"] == "ph__fg" and it["blurMax"] == 6
    assert abs(it["cam"][-1][0] - 8.0) < 1e-6, it["cam"]               # 길이 = 같은 그림판(P) 두 비트를 합친 8초
    assert d["images"]["ph__fg"] == "assets/img/_mask/ph.png"
    assert b3["cam"] and b3["cam"][0]["z"] == 1.07                     # 세트 장면은 이름이 없어도 천천히 다가감
    assert b1["vis"]["trans"] == "portal" and b3["vis"]["trans"] == "unportal"
    assert any(e["type"] == "whoosh" and abs(e["t"] - b1["t0"] - 0.12) < 1e-6 for e in d["sfx"])
    msg = ""
    try:
        build({"title": "x", "beats": [pbeat(3, "틀린 이름.", {"kind": "items", "items": [AIR]}, hook=True, camera="zoomzoom")], "hook_gap": 1e9}, None)
    except AssertionError as e:
        msg = str(e)
    assert "zoomzoom" in msg, "없는 카메라 이름을 통과시킴"
    web = Path(paper.__file__).parent / "web"
    assert "scenes/paper_set.js" in (web / "frame.html").read_text(encoding="utf-8")
    js = (web / "scenes" / "paper_set.js").read_text(encoding="utf-8")
    assert all(f"'{k}'" in js for k in ("gr_set", "gr_screen", "living", "office", "kitchen", "bank", "window", "frame", "phone", "monitor"))
    assert "portal" in (web / "scenes" / "paper.js").read_text(encoding="utf-8")
    print("✓ 진짜 자료 도구 (자동 입체 · 이름 있는 카메라 · 화면 속으로 · 사람 없는 세트) OK")


def test_score_music():
    """5단계 (2026-12-19): 악보를 데이터로 · 비트 lvl 음량 곡선 · 음량 폭을 살리는 마지막 맞춤."""
    import numpy as np

    from shorts.media import score as S
    from shorts.motion.render import level_env, master_af
    assert S.note("C4") == 60 and S.note("Bb3") == 58 and S.note("F#5") == 78
    bass, voic = S.chord("Am7")
    assert bass % 12 == 9 and {m % 12 for m in voic} == {0, 4, 7} and all(55 <= m <= 66 for m in voic)
    assert S.chord("C/G")[0] % 12 == 7
    sec = {"bpm": 96, "prog": [["Dm7", "G7", "Cmaj7", "A7b9"]], "drums": "soul",
           "parts": {"k": {"inst": "rhodes", "play": "offbeat"}, "b": {"inst": "finger_bass", "play": "walk"},
                     "l": {"inst": "flute", "theme": [[0, "D5", 1], [1, "F5", 1]], "every": "A"}}}
    T, prog = S.compose(sec, 8, 3)
    assert 9 in T and min(b for b, *_ in T[9]) >= 8, "드럼은 3마디부터 (처음 2마디는 들어오는 길)"
    assert prog[0][0] == S.INSTR["rhodes"] and all(0 < v < 128 for ch in T.values() for *_, v in ch)
    assert not S.check({"sections": {"a": sec}, "alias": {"setup": "a"}})
    errs = S.check({"sections": {"a": {**sec, "parts": {"x": {"inst": "kazoo", "play": "pad"}}}, "b": {**sec, "drums": "polka"}}, "alias": {"hook": "zz"}})
    assert len(errs) == 3 and any("kazoo" in e for e in errs) and any("polka" in e for e in errs), errs
    e = 20 * np.log10(level_env([[1, 3, -12.0], [3, 5, 0.0]], 600, 100))
    assert abs(e[50]) < 1e-6 and abs(e[250] + 12) < 1e-4 and abs(e[400]) < 1e-4
    assert -12 < e[110] < -1 and e[307] > -0.5, "내려갈 땐 천천히, 6dB 넘게 올라갈 땐 바로 (정적 → 쾅)"
    assert master_af("없는.wav").startswith("loudnorm"), "옛 편: 기본 맞춤 그대로"
    from shorts.motion import paper
    src = open(paper.__file__, encoding="utf-8").read()
    assert '"linear" if ep.get("bar")' in src and '"levels"' in src and '"score"' in src
    from shutil import which
    if which("fluidsynth"):                                       # 실제 악기 소리로 짧게 연주해 봄
        try:
            from shorts.media.vkmusic import soundfont
            soundfont()
        except RuntimeError:
            return
        bed, fx, amb = S.compose_score(8.0, [{"t": 0, "kind": "setup"}, {"t": 5, "kind": "stop"}], [],
                                       score={"sections": {"a": sec}, "alias": {"setup": "a"}})
        rms = lambda x: float(np.sqrt(np.mean(x ** 2)))   # noqa: E731
        assert bed.shape == fx.shape == amb.shape and rms(bed[:, :4 * 44100]) > 20 * rms(bed[:, int(5.6 * 44100):int(7.5 * 44100)])
    print("✓ 악보 음악 · 음량 곡선 · 마지막 맞춤")


def test_score_studio():
    """악기마다 따로 연주해 섞는 구간(studio, housing 편 2026-12-24): 겹친 같은 음이 꺼지지 않음 · 오류는 연주 전에 문장으로 · 편 악보가 말 시각과 맞음."""
    import numpy as np

    from shorts.media import score as S
    out = S.untangle([(0.0, 2.2, 60, 70), (2.0, 4.0, 60, 70), (2.0, 4.0, 64, 70), (2.005, 3.0, 64, 50)])
    same = [e for e in out if e[2] == 60]
    assert len(same) == 2 and same[0][1] < same[1][0] and same[1][1] == 4.0, "앞 음은 다음 같은 음 바로 앞에서 끊음"
    assert len([e for e in out if e[2] == 64]) == 1, "같은 순간에 두 번 = 하나로"
    sec = {"bpm": 120, "prog": [["Fm9", "Fm9", "Fm9", "Fm9"]], "parts": {"p": {"inst": "pad_warm", "bus": "pad", "db": -10, "notes": [[0, "C4", 4.3, 70], [4, "C4", 4.3, 70], [8, "C4", 4, 70]]}},
           "studio": {"bars": 4, "hits": [[0, "kick", 80]], "kick_db": -12, "top_db": -12}}
    assert not S.check({"sections": {"a": sec}})
    part = sec["parts"]["p"]
    for bad, word in (({"parts": {"p": {**part, "inst": "kazoo"}}}, "kazoo"), ({"parts": {"p": {**part, "bus": "hall"}}}, "hall"), ({"parts": {"p": {**part, "notes": [[99, "C4", 1, 70]]}}}, "99"),
                      ({"studio": {**sec["studio"], "hits": [[0, "gong", 80]]}}, "gong"), ({"studio": {**sec["studio"], "loop": [2, 9]}}, "loop")):
        errs = S.check({"sections": {"a": {**sec, **bad}}})
        assert len(errs) == 1 and word in errs[0], errs
    from shorts.motion.eps._hp_sound import SCORE, marks
    assert S.check(SCORE) == [] and all(abs(a - b) < 1.0 for _, a, b in marks()), "housing 악보가 말 시각에서 1초 넘게 어긋남"
    from shutil import which
    if which("fluidsynth"):
        try:
            from shorts.media.vkmusic import soundfont
            soundfont()
        except RuntimeError:
            return
        pr: dict = {}
        x = S.render_studio(sec, 6.0, 1, probe=pr)
        rms = lambda a, b: float(np.sqrt(np.mean(pr["p"][:, int(a * 44100):int(b * 44100)] ** 2)))   # noqa: E731
        assert x.shape[0] == 2 and rms(2.8, 4.0) > 0.4 * rms(0.8, 2.0), "겹쳐 적은 같은 음이 뒤 음을 꺼 버림 (깔림이 통째로 빠짐)"
    print("✓ 악기마다 따로 연주 (겹친 음 · 악보 오류 · housing 시각)")


def test_repro():
    """6단계 (2026-12-19): 자료 목록 · 그림 크기 어림은 기록 · 부분 다시 그리기 시각."""
    from shorts.motion import assets, manifest
    from shorts.motion.paper import _sec, episodes
    assert _sec("3:10") == 190 and _sec("1:02:05") == 3725 and _sec("12.5") == 12.5
    assets.GUESSED.clear()
    assert assets.img_ratio("없는그림_테스트.jpg") == 4 / 3 and "없는그림_테스트.jpg" in assets.GUESSED
    assert "없는그림_테스트.jpg" not in assets._RATIO, "어림값은 기억하지 않음 (그림을 받은 뒤엔 진짜 값)"
    assets.GUESSED.clear()
    ep = episodes()["volcker"]()
    nd = manifest.needs(ep)
    assert len(nd["images"]) >= 70 and all("orig" in (s or {}) for s in nd["images"].values()), "볼커 편 그림은 원래 주소(sources)가 적혀 있음"
    assert nd["footage"] and all(f["url"] and f["fps"] == 30 for f in nd["footage"].values())
    lst = manifest.DOCS / "volcker.json"
    if lst.exists():
        import json
        d = json.loads(lst.read_text(encoding="utf-8"))
        assert set(d["images"]) == set(nd["images"]) and all(len(r["sha"]) == 16 for r in d["images"].values())
    st = {"images": {"a.jpg": {"have": False, "src": None}, "b.jpg": {"have": True, "src": {"url": "x"}, "diff": "0"}},
          "footage": {"f": {"n": 0}}, "geo": None, "listed": False}
    rep = manifest.report("x", st)
    assert len(rep) == 3 and "받을 주소가 없는 것 1장" in rep[0], rep
    assert "asset-cache-" in open(manifest.__file__, encoding="utf-8").read()
    print("✓ 재현성 (자료 목록 · 어림 기록 · 부분 다시 그리기 시각)")


def test_film_still():
    """옛 영화 한 장면 → 그림 (2026-12-22 시총 1위 썸네일 D) · 168px 글자 크기는 그리는 화면 가로로 셈."""
    import subprocess
    import tempfile
    from pathlib import Path

    from shorts.motion import assets, bar41
    with tempfile.TemporaryDirectory() as td:
        mp4 = Path(td) / "t.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=320x180:rate=10:duration=2",
                        "-pix_fmt", "yuv420p", str(mp4)], check=True)
        jpg = assets._film_jpg({"film": str(mp4), "at": 1.0, "w": 160})
        from io import BytesIO

        from PIL import Image
        assert jpg[:2] == b"\xff\xd8" and Image.open(BytesIO(jpg)).size == (160, 90)
    src = open(assets.__file__, encoding="utf-8").read()
    assert '_film_jpg(spec) if "film" in spec' in src, "ensure_images 가 {'film': …} 표를 그림으로 바꿈"
    from shorts.motion.paper import episodes
    ep = episodes()["topcap"]()
    assert "tc_wall_flags_1921.jpg" in assets.IMAGES and assets.IMAGES["tc_wall_flags_1921.jpg"]["film"] == "tc_nyc21"
    n, px = bar41.thumb_lines(ep)
    big = max(s for _, s in __import__("shorts.motion.retention", fromlist=["x"]).thumb_texts(ep))
    assert n == 2 and px == round(112 * 168 / 1920, 1) and big == 200, (n, px, big)
    print(f"✓ 옛 영화 한 장면 → 그림 · 썸네일 168px 글자 {px}px (1920 화면 기준) OK")


def test_parts():
    """부품 정리 (2026-12-19): 부품 이름이 실수로 겹치지 않음(일부러 덮어쓰기는 X.override) · 편끼리 의존 0 · 공용 도우미 · 옛 이름 호환."""
    from shorts.motion import kinds
    assert kinds.eps_deps() == [], kinds.eps_deps()
    from shorts.motion.eps import _items, _kit, _nx, _oa, _oa_nx
    assert _oa.V is _items.V and _oa_nx.space is _nx.space and callable(_kit.cues_ok) and callable(_kit.fill_boxes)
    R = kinds.registry()
    assert not R["errors"], R["errors"]
    dup = {k: v for k, v in R["reg"].items() if len(set(v)) > 1}
    assert all(set(v[1:]) <= set(R["over"].get(k, [])) for k, v in dup.items()), dup
    assert len(R["reg"]) > 600 and "gr_set" in R["reg"] and R["reg"]["gr_set"] == ["scenes/paper_set.js"]
    print(f"✓ 부품 정리 (부품 {len(R['reg'])}개 · 일부러 덮어쓰기 {len(R['over'])}개 · 편끼리 의존 0) OK")


def test_plan_check():
    """제작팀 3판 (2026-12-31): 기획 관문(plan_check research·script·shots) 이 좋은 기획은 통과·나쁜 기획은 막음 ·
    대본이 한 단계씩 멈춤(줄거리·지도·기·승·전·결·전체) · 역할 파일·워크플로 둘·스킬·문서가 서로 맞음."""
    import re as _re
    import tempfile
    import types
    from shorts.motion import plan_check as pc

    def tbl(head, rows):
        return "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "".join("| " + " | ".join(map(str, r)) + " |\n" for r in rows)

    def fixture(d, bad=False):
        d.mkdir(parents=True, exist_ok=True)
        (d / "00_주제.md").write_text("# 시험\n주제 문장: 세계 1위 부자 가문은 어떻게 돈을 벌었나\n약칭: zz\n목표: 10분\n", encoding="utf-8")
        (d / "02_사실표.md").write_text(tbl(["번호", "사실", "원문 인용", "출처 URL", "기준일", "신뢰도"],
            [[f"F{i:02d}", f"사실 {i}", '"x"', f"https://fred.example/{i}", "1981-10", "상"] for i in range(1, 13)]), encoding="utf-8")
        A = []
        for i in range(1, 62):
            kind = "녹음" if i == 1 else "영상" if i <= 20 else "사진"
            right = "AP" if (bad and i == 7) else "퍼블릭 도메인"
            A.append([f"A{i:02d}", kind, f"자료 {i}", f"https://archive.example/{i}", right, i, 20 if kind != "사진" else "", f"a{i}"])
        (d / "03_자료표.md").write_text(tbl(["번호", "종류", "설명", "출처 URL", "권리", "순위", "길이", "파일"], A), encoding="utf-8")
        (d / "04_한국다리.md").write_text(tbl(["번호", "다리", "수치", "출처 URL", "기준일"],
            [[f"K{i:02d}", f"다리 {i}", "1,863만 원", f"https://ecos.example/{i}", "2026-10"] for i in range(1, 7)]), encoding="utf-8")
        (d / "05a_논지.md").write_text("논지: 1등 가게를 뺏긴 기억이 세계 1위 가문의 설계도가 됐다\n논지 낱말: 설계도\n", encoding="utf-8")
        kinds = ["초근접", "전경", "근접 · 몰아치기", "삽입", "중간 · 붙들기", "분할", "롱테이크", "매치컷", "세트", "화면가득"]
        cams = ["push", "pull", "pan", "tilt", "away", "still"]
        trs = ["컷", "녹아들기", "매치컷"]
        S = [[f"b{i}", "0:00", kinds[i % 10], cams[i % 6], trs[i % 3], "gr_char 인물" if (bad and i == 3) else f"A{i + 1:02d}",
              "효과", "70년대 은행", [0, -10, 3][i % 3], ""] for i in range(32)]
        SC = [[f"s{i}", "기승전결"[i // 2], f"장소{i // 2}", f"b{i * 4}~b{i * 4 + 3}", "0:05" if bad else "0:20", "카메라 다가감 · 새 조각 하나", "매치컷" if i % 2 == 0 else "이어짐"] for i in range(8)]
        head = "" if bad else "## 판\n- 바탕: 밤 창 벽 + 진짜 자료\n- 색: 남색 · 흰 글 · 노랑 강조\n\n"
        (d / "06_샷표.md").write_text(head + "## 장면\n" + tbl(["장면", "파트", "장소", "비트", "길이", "그 안에서 달라지는 것", "들어오는 길"], SC) + "\n## 샷\n"
                                     + tbl(["비트", "시각", "샷", "카메라", "전환", "그림", "소리", "장소 소리", "음량", "메모"], S), encoding="utf-8")

    mod = types.ModuleType("shorts.motion.eps._zz_script")
    mod.S = [("1981년 미국 주택담보대출 금리는 18.63%였습니다.", "", {"k": "a", "ids": "F01", "mat": "A01", "loop": "L1"}),
             ("그런데 그때 한국에는 그런 대출이 거의 없었습니다.", "", {"k": "b", "mat": "A02", "me": True}),
             ("그래서 지금 우리로 치면 이자가 1,863만 원입니다.", "", {"k": "c", "ids": "K01", "mat": "A03", "pay": "L1", "loop": "L2"}),
             ("하지만 은행은 다르게 계산했습니다.", "", {"k": "d", "mat": "A04", "pay": "L2", "loop": "L3"}),
             ("그 결과 금리는 3년 만에 내려갔습니다.", "", {"k": "e", "ids": "F02", "mat": "A05", "pay": "L3"}),
             ("내 대출이라면 지금 고정과 변동 가운데 무엇을 고르시겠습니까?", "", {"k": "f", "mat": "A06", "ask": "Q2"})]
    sys.modules[mod.__name__] = mod
    old = pc.DOCS
    try:
        with tempfile.TemporaryDirectory() as tmp:
            pc.DOCS = Path(tmp)
            fixture(Path(tmp) / "good")
            syl = sum(len(_re.findall(r"[가-힣0-9]", c)) for c, _, _ in mod.S)
            pc.SYL_PER_SEC = syl / 600                                    # 시험 대본(6문장)을 목표 10분 길이로 침
            r = pc.run("good", quiet=True)
            assert not r["fails"], r["fails"]
            assert tuple(pc.STAGES) == ("research", "script", "shots")
            fixture(Path(tmp) / "bad", bad=True)
            good_S = list(mod.S)
            mod.S = good_S + [("2026년 금리는 4%", "", {"k": "g"}), ("이제 따라가 보겠습니다", "", {"k": "h", "mat": "A99"})]
            f = " / ".join(pc.run("bad", quiet=True)["fails"])
            for need in ("자료 권리", "사실 번호", "자료 번호(mat=)", "mat 이 자료표", "강의 예고", "만화 인물", "판 약속", "한 장면 평균"):
                assert need in f, (need, f)
            mod.S = good_S + [("그럼 그 돈은 어디로 갔을까요?", "", {"k": "g", "mat": "A07"}), ("놀랍게도 답은 바로 은행이었죠.", "", {"k": "h", "mat": "A08"}),
                              ("마지막 질문입니다.", "", {"k": "i", "mat": "A09"}), ("끝.", "", {"k": "j", "mat": "A10"})]
            f = " / ".join(pc.run("good", ("script",), quiet=True)["fails"])
            for need in ("'~죠' 끝", "판에 박힌 말"):
                assert need in f, (need, f)
            assert pc.main(["bad", "shots"]) == 1 and pc.main(["없는편"]) == 1
            assert pc.main(["good", "scenes"]) == 0 and pc.main(["bad", "scenes"]) == 1          # 판·장면만 따로 (econ-plan step "look")
            # 같은 결론(논지 낱말)을 장마다 되풀이 → 논지 되풀이 ✗ (시총 1위 시험: '꼭대기' 6비트, 패널 '같은 말 다섯 번째')
            mod.S = good_S[:4] + [(f"그 가게도 설계도가 됐습니다 {i}.", "", {"k": f"r{i}", "mat": "A07"}) for i in range(pc.CLAIM_MAX + 1)]
            assert "논지 되풀이" in " / ".join(pc.run("good", ("script",), quiet=True)["fails"])
            mod.S = good_S + [("그 계약이 설계도가 됐습니다.", "", {"k": "r", "mat": "A07"})]
            assert "논지 되풀이" not in " / ".join(pc.run("good", ("script",), quiet=True)["fails"])
            mod.S, pc.SYL_PER_SEC = good_S, pc.SYL_PER_SEC / 2              # 같은 대본이 목표의 두 배 길이 → 길이 관문 ✗
            assert "길이 어림" in " / ".join(pc.run("good", ("script",), quiet=True)["fails"])
    finally:
        pc.DOCS, pc.SYL_PER_SEC = old, 4.94
        sys.modules.pop(mod.__name__, None)

    # 역할 파일 · 워크플로 · 스킬 · 문서가 서로 맞음
    root = Path(__file__).resolve().parents[1]
    roles = {}
    for f in sorted((root / ".claude" / "agents").glob("*.md")):
        m = _re.match(r"---\n(.*?)\n---\n(.+)", f.read_text(encoding="utf-8"), _re.S)
        assert m, f.name
        fm = {k.strip(): v.strip() for k, v in (ln.split(":", 1) for ln in m.group(1).splitlines() if ":" in ln)}
        assert fm.get("name") == f.stem and fm.get("model") in ("opus", "sonnet", "haiku") and fm.get("tools") and fm.get("description"), (f.name, fm)
        roles[f.stem] = fm["model"]
    assert len(roles) == 18, sorted(roles)
    script_team = ("chief-editor", "hook-writer", "part-writer", "writer", "audience-panel")
    assert all(roles[r] == "opus" for r in script_team), {r: roles[r] for r in script_team}
    for name, gates in (("econ-plan", ("research", "shots")), ("script-room", ("script",))):
        wf = (root / ".claude" / "workflows" / f"{name}.js").read_text(encoding="utf-8")
        assert wf.startswith("export const meta = {") and f"name: '{name}'" in wf
        assert "Date.now" not in wf and "Math.random" not in wf
        used = {u for u in _re.findall(r"'([a-z]+(?:-[a-z]+)+)'", wf)} - {name, "script-room"}
        assert used and used <= set(roles), used - set(roles)
        for st in gates:
            assert f"plan_check ${{KEY}} {st}" in wf, (name, st)
        # 다른 폴더에서 연 세션(args.root): 역할 파일을 직접 읽게 하는 감싸개, 모델은 역할 파일 머리말과 같게
        assert "function ag(" in wf and ("agentType: role" in wf or "agentType: '" in wf)
        # 스스로 말한 통과를 믿지 않음(시총 1위 첫 시험에서 판정원이 ✗ 를 적고도 ok=true) — gate_ok 를 직접 조건으로 쓰지 않음
        assert not _re.search(r"!\s*\w+\.(gate_ok|ok)\b", wf), name
        rm = dict(_re.findall(r"'?([a-z-]+)'?: '(sonnet|opus)'", wf.split("function ag(")[0].split("const ROLE_MODEL = ")[1]))
        assert all(roles[r] == m for r, m in rm.items()) and {r for r in used if roles[r] != "opus"} <= set(rm), (name, rm)
    ep = (root / ".claude" / "workflows" / "econ-plan.js").read_text(encoding="utf-8")
    assert "workflow(" not in ep and "['prep', 'look', 'stage'].includes(STEP)" in ep, "대본은 econ-plan 밖에서 한 단계씩"
    look_at, stage_at = ep.index("if (STEP === 'look')"), ep.index("phase('연출팀')")
    assert look_at < stage_at and "return {" in ep[look_at:stage_at] and "sound-designer" not in ep[look_at:stage_at], "판·장면 단계는 소리·권리를 돌리기 전에 멈춤"
    assert "plan_check ${KEY} scenes" in ep
    _script_room_sim(root)
    team = (root / "docs" / "제작팀.md").read_text(encoding="utf-8")
    assert all(f"`{r}`" in team for r in roles), [r for r in roles if f"`{r}`" not in team]
    for head in ("| 번호 | 사실 | 원문 인용 | 출처 URL | 기준일 | 신뢰도 |", "| 비트 | 시각 | 샷 | 카메라 | 전환 | 그림 | 소리 | 장소 소리 | 음량 | 메모 |", "| 문장 앞머리 | 번호 | 자료 |", "| 사실 | 파트 | 왜 거기 |",
                 "| 다리 | 앞 파트가 남기는 궁금증 | 뒤 파트가 받는 첫 장면 | 잇는 방법 |"):
        assert head in team, head
    sk = (root / ".claude" / "skills" / "new-episode" / "SKILL.md").read_text(encoding="utf-8")
    assert sk.startswith("---\nname: new-episode\n") and "econ-plan" in sk and "script-room" in sk and "05c_원고.md" in sk
    cl = (root / "CLAUDE.md").read_text(encoding="utf-8")
    assert "new-episode" in cl and "docs/대본법.md" in cl and "script-room" in cl
    assert all(f'step: "{x}"' in sk for x in ("story", "map", "gi", "seung", "jeon", "gyeol", "whole")) and '"step": "prep"' in sk and 'step: "look"' in sk and 'step: "stage"' in sk and "00_진행.md" in sk
    print(f"✓ 제작팀 3판 (관문 3단계 · 역할 {len(roles)} · 대본 여덟 단계 · 워크플로 둘·스킬·문서 맞음) OK")


def _script_room_sim(root):
    """script-room 을 가짜 일꾼으로 단계마다 돌림: 한 단계만 하고 멈춤 · 다리는 앞·현 책임자 둘이 놓고 총 파트장이 고름 · 튀면 다시 둘이 ·
    (2026-12-31 검증 뒤: 다리는 새 파트 책임자 혼자 세 안 → 독자 둘이 순서를 뒤집어 들음 · 전체 단계에 한 목소리 손질과 다시 세기)
    두 번에도 안 되면 통과라고 하지 않음 · 지도 문제는 지도로 돌려보냄 · 첫 독자에게 사용자 말·지도가 새지 않음."""
    import json
    import shutil
    import subprocess
    if not shutil.which("node"):
        print("  (node 없음 → 워크플로 모의 실행 건너뜀)")
        return
    js = r"""
const src = require('fs').readFileSync(process.argv[1], 'utf8').replace('export const meta', 'const meta')
const AF = Object.getPrototypeOf(async function () {}).constructor
const P = (n, part, o = {}) => ({ n, part, kind: '새것', note: 'x', moved: true, jump: false, ...o })
const BASE = [P(1, '기'), P(2, '승'), P(3, '승'), P(4, '전'), P(5, '전'), P(6, '결')]
const R = (paras = BASE, o = {}) => ({ paras, swap_ok: false, turn: 4, leave_at: '', leave_why: '', retell: 'r', best: [], dull: [], voice: 4, voice_breaks: [], ...o })
const JUMP = R([P(1, '기'), P(2, '승', { jump: true }), P(3, '승', { kind: '되풀이' })])
async function run(a, o = {}) {
  const calls = [], reads = [...(o.reads || [])], verdicts = [...(o.verdicts || [])], picks = [...(o.picks || [])]
  const agent = async (p, q) => { calls.push({ role: q.agentType, label: q.label, prompt: p }); const k = Object.keys(q.schema.properties), has = (x) => k.includes(x)
    if (has('retell')) return reads.shift() || R()
    if (has('fixes')) return verdicts.shift() || { ok: true, why: '', fixes: [] }
    if (has('worry')) return { worry: 'w', cannot: o.cannot || '', items: o.cannot ? [] : ['결과', '궁금증'].map(way => ({ way, tail: 'T', link: '', head: 'H ' + way, screen: '' })) }
    if (has('edit')) return picks.length ? picks.shift() : { id: '나', why: '', edit: '' }
    if (has('ranking')) return { ranking: [], per: o.heard || [] }
    if (has('stop')) return { stop: [2, 1], per: [] }
    if (has('top')) return { top: [2, 1, 3], why: '' }
    if (has('order')) return { order: [], why: '', per: [] }
    if (has('titles')) return { titles: ['엔비디아'], thumbs: [{ lines: ['x'] }], keywords: ['엔비디아'], summary: '' }
    if (has('can')) return { can: true, problems: [], asks: o.asks || [] }
    if (has('per')) return { per: [{ file: 'docs/편/k/05_줄거리_2.md', ok: [], broken: ['F9 틀림'], unknown: [] }] }
    if (has('must')) return { must: o.must || [], file: 'f' }
    if (has('items')) return { items: ['짧은 후킹 하나', '짧은 후킹 둘', '짧은 후킹 셋', '가'.repeat(40)].map(text => ({ text, kind: 'x', ids: 'F1', screen: '', sound: '' })) }
    return { files: [], summary: 's', changed: [], asks: [], fails: /남은 ✗ 줄을 fails/.test(p) ? (o.fails || []) : [] } }
  try { const out = await new AF('args', 'agent', 'parallel', 'phase', 'log', src)({ key: 'k', short: 'zz', ...a }, agent, fs => Promise.all(fs.map(f => f())), () => {}, () => {}); return { calls, out } }
  catch (e) { return { calls, error: e.message } }
}
const NO = { ok: false, why: '', fixes: [{ owner: '다리', where: 'w', problem: 'p', fix: 'f' }] }
;(async () => console.log(JSON.stringify({
  story: await run({ step: 'story' }), map: await run({ step: 'map', pick: 2 }, { asks: ['x'] }), gi: await run({ step: 'gi' }), gi2: await run({ step: 'gi', pick: 3 }),
  seung: await run({ step: 'seung', say: '더 짧게' }), jump: await run({ step: 'seung' }, { reads: [JUMP] }),
  stuck: await run({ step: 'seung' }, { verdicts: [NO, NO, NO] }), flat: await run({ step: 'jeon' }, { reads: [R(BASE, { turn: 0 }), R(BASE, { turn: 0 }), R(BASE, { turn: 0 })] }),
  tomap: await run({ step: 'jeon' }, { verdicts: [{ ok: false, why: '', fixes: [{ owner: '지도', where: 'w', problem: 'p', fix: 'f' }] }] }),
  nobridge: await run({ step: 'gyeol' }, { cannot: '이어지지 않음' }), nopick2: await run({ step: 'gyeol' }, { picks: [{ id: '', why: '다 이상', edit: '' }, { id: '', why: '또', edit: '' }] }),
  whole: await run({ step: 'whole' }, { must: ['F1 틀림'], reads: [R(BASE, { voice: 3, voice_breaks: [5] })] }), wholebad: await run({ step: 'whole' }, { fails: ['✗ 길이'] }),
  wholeworse: await run({ step: 'whole' }, { reads: [R(), R([...BASE.slice(0, 5), P(6, '결', { kind: '되풀이' })])] }),
  bothjump: await run({ step: 'seung' }, { heard: [{ id: '안 가', jump: true, where: 'w', wonder: 'x' }, { id: '나', jump: false, where: '', wonder: 'y' }] }),
  nostep: await run({}), nopick: await run({ step: 'map' }) })))()
"""
    r = subprocess.run(["node", "-e", js, str(root / ".claude" / "workflows" / "script-room.js")], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr[-800:]
    X = json.loads(r.stdout)
    who = lambda k: [c["role"] for c in X[k]["calls"]]
    labels = lambda k: [c["label"] for c in X[k]["calls"]]
    assert who("story") == ["writer"] * 3 + ["fact-researcher", "writer", "chief-editor"] and "F9 틀림" in X["story"]["calls"][4]["prompt"]        # 틀린 기둥은 보여 주기 전에 고침
    assert who("map") == ["chief-editor"] + ["part-writer"] * 4 + ["fact-researcher", "chief-editor", "packager"]
    assert who("gi") == ["hook-writer"] + ["audience-panel"] * 3 + ["chief-editor", "part-writer", "audience-panel", "chief-editor"]
    assert X["gi"]["out"]["passed"] and [h["text"] for h in X["gi"]["out"]["hooks"]] == ["짧은 후킹 둘", "짧은 후킹 하나", "짧은 후킹 셋"]
    assert "가" * 40 not in X["gi"]["calls"][1]["prompt"] and "짧은 후킹 둘" in X["gi"]["calls"][5]["prompt"]                              # 5초 넘는 후킹은 뺌
    assert who("gi2") == ["part-writer", "audience-panel", "chief-editor"] and "3번" in X["gi2"]["calls"][0]["prompt"]
    assert labels("seung") == ["승 책임자", "승 책임자: 다리", "첫 독자: 다리 1", "첫 독자: 다리 2", "총 파트장: 기→승 다리", "승 책임자: 합치기", "첫 독자", "총 파트장: 승 판정"], labels("seung")
    b1, b2 = (next(c["prompt"] for c in X["seung"]["calls"] if c["label"] == f"첫 독자: 다리 {i}") for i in (1, 2))
    assert b1.index("[안 가]") < b1.index("[안 나]") and b2.index("[안 나]") < b2.index("[안 가]"), "독자 둘은 순서를 뒤집어 들음"
    tally = next(c["prompt"] for c in X["bothjump"]["calls"] if c["label"] == "총 파트장: 기→승 다리")
    assert '"id":"가","way":"결과","튄다고_한_독자":2' in tally and '"id":"나","way":"궁금증","튄다고_한_독자":0' in tally, tally[-400:]
    assert X["seung"]["out"]["passed"] and X["seung"]["out"]["bridge"]["from_to"] == "기→승"
    for k in X:                                                            # 첫 독자에게는 사용자 말·지도·근거·누구 안인지가 새지 않음
        for c in X[k]["calls"]:
            if c["role"] == "audience-panel":
                assert not any(w in c["prompt"] for w in ("더 짧게", "05_지도", "05b_근거", "_script.py", "책임자", "way", "worry")), c["prompt"]
            elif k == "seung":
                assert "더 짧게" in c["prompt"], c["label"]
    j = labels("jump")                                                     # 넘어가는 문단이 튀면 두 책임자가 다시, 되풀이는 현 책임자가
    assert j.count("승 책임자: 다리") == 2 and "기 책임자: 다리" not in j and "승 책임자: 다리 바꿈" in j and "승 책임자: 고침 1" in j and X["jump"]["out"]["passed"], j
    assert "3번 문단은 되풀이" in next(c["prompt"] for c in X["jump"]["calls"] if c["label"] == "승 책임자: 고침 1")
    assert not X["stuck"]["out"]["passed"] and X["stuck"]["out"]["left"] and "먼저 말할 것" in X["stuck"]["out"]["next"] and labels("stuck").count("첫 독자") == 1
    assert not X["flat"]["out"]["passed"] and any("뒤집히지 않음" in x for x in X["flat"]["out"]["left"])                                   # 총 파트장이 통과시켜도 전이 안 뒤집히면 ✗
    for k in ("tomap", "nobridge", "nopick2"):
        assert X[k]["out"]["map_problem"] and not X[k]["out"]["passed"], k
    assert who("whole") == ["audience-panel", "fact-checker", "chief-editor", "writer", "chief-editor", "audience-panel", "writer"], who("whole")
    voice = X["whole"]["calls"][3]
    assert voice["label"] == "작가: 한 목소리 손질" and "F1 틀림" in voice["prompt"] and "5번 문단은 다른 사람이 말하는 것처럼" in voice["prompt"] and X["whole"]["out"]["passed"]
    assert X["whole"]["out"]["story"]["before"]["한_목소리_5점"] == 3 and X["whole"]["out"]["story"]["after"]["한_목소리_5점"] == 4
    assert labels("wholebad").count("작가: 한 목소리 손질") == 1 and X["wholebad"]["out"]["fails"] == ["✗ 길이"] and not X["wholebad"]["out"]["passed"] and who("wholebad").count("writer") == 3
    assert not X["wholeworse"]["out"]["passed"] and any("6번 문단은 되풀이" in x for x in X["wholeworse"]["out"]["left"])               # 손질이 새 되풀이를 만들면 통과 아님
    assert "step" in X["nostep"]["error"] and "pick" in X["nopick"]["error"] and not X["nostep"]["calls"] + X["nopick"]["calls"]
    print("  부르는 횟수(한 번에 통과): " + " · ".join(f"{k} {len(X[k]['calls'])}" for k in ("story", "map", "gi", "seung", "whole")) + f" / 두 번 다 돌려보낸 승 {len(X['stuck']['calls'])}")


def test_one_line():
    """2026-12-20 사용자 '훅 부족 초반부'·'이야기가 중구난방' (시총 1위 2판): 한 줄기·훅 검사가 2판 꼴은 막고 3판 꼴은 통과."""
    from shorts.motion import plan_check as pc

    def b(cap, k, **kw):
        return (cap, "", {"k": k, **kw})

    good = [b("세계 1위가 된 날 샀다면, 본전까지 25년 8개월이 걸렸습니다.", "o1", chap="open", ids="F37"),
            b("그 자리에서 엔비디아가 4위까지 밀렸습니다.", "o2", ids="F70", me=True),
            b("엔비디아는 1위로 돌아올까요?", "o3", ask="Q0", me=True),
            b("1929년 가을, 1위는 AT&T입니다.", "k1", chap="crash", ids="F17"),
            b("엔비디아가 내려온 날은 달랐습니다.", "k5", me=True),
            b("1964년 IBM은 큰돈을 겁니다.", "d1", chap="bet", ids="F24"),
            b("1960년대 후반부터 1위였습니다.", "d2", ids="F23"),
            b("1987년 도쿄의 NTT입니다.", "g1", chap="bubble", ids="F27"),
            b("2019년 아람코가 1위가 됩니다.", "l1", chap="oil", ids="F49"),
            b("한때의 사정이면 1년 안에 돌아왔습니다.", "e2", chap="end")]
    ok = pc.one_line(good, ["돌아올", "돌아왔"], ["F37"])
    assert len(ok) == 3 and all(x[1] for x in ok), ok
    bad = list(good)
    bad[0] = b("오늘 밤 뉴욕 장 마감, 엔비디아가 내려오고 애플이 올라섭니다.", "o1", chap="open", ids="F68")   # 뉴스 전달로 엶
    bad[2] = b("왜 자꾸 주인이 바뀔까요?", "o3", ask="Q0", me=True)                                   # 질문 ≠ 끝 답
    bad[8] = b("1911년 스탠더드오일이 쪼개집니다.", "l1", chap="oil", ids="F05")                      # 뒤로 튐
    f = " / ".join(n for n, okk, _ in pc.one_line(bad, ["돌아올", "돌아왔"], ["F37"]) if not okk)
    for need in ("첫 15초", "끝 답", "한 방향"):
        assert need in f, (need, f)
    assert not pc.one_line(good[:3], ["돌아올"], ["F37"])                               # 장 표시 셋 미만 → 건너뜀
    assert [n[:8] for n, _, _ in pc.one_line(good, [], [])] == ["콜드 오픈 뒤 "]                     # 05a 에 줄이 없으면 그 검사만 건너뜀


def test_scriptcraft():
    """대본 말맛·구조 검사 (2026-12-19): 슬롭·연대기 나열을 잡고 좋은 대본은 통과 · 원고(마크다운) 읽기 · 끝 질문 꼴 비교 · 볼커 편 진단 고정."""
    from shorts.motion import scriptcraft as sc
    slop = [("1950년 미국에서 첫 가게가 열렸죠.", "", {"k": "a"}), ("1951년 그리고 두 번째 가게가 열렸죠.", "", {"k": "b"}),
            ("1952년 석유도, 반도체도, 은행도 아닙니다.", "", {"k": "c"}), ("1953년 이상하지 않나요? 왜 그랬을까요?", "", {"k": "d"}),
            ("1954년 답은 계산대가 아니라 종이였습니다.", "", {"k": "e"}), ("1955년 놀랍게도 그 값은 3배, 4배, 5배가 됐습니다. 왜 그럴까요?", "", {"k": "f"}),
            ("1956년 그리고 다음은 마트가 아니라 창고였습니다.", "", {"k": "g"}), ("여러분은 몇 주나 갖고 계신가요?", "", {"k": "h", "ask": "Q2"})]
    bad = {n for n, ok, _ in sc.check(slop) if not ok}
    for need in ("'~죠' 끝 ≤ 3%", "'~가 아니라 ~' 뒤집기 ≤ 2", "수사 질문 ≤ 2 (0초·끝 질문 제외)", "판에 박힌 말 0", "날짜로 시작하는 비트 ≤ 20%",
                 "연대기 나열 아님 (해 순서 비율 ≤ 85%)", "인과·반전으로 여는 비트 ≥ 15%"):
        assert need in bad, (need, bad)
    good = [("월마트를 만든 샘 월튼은 첫 가게를 집주인 아들에게 뺏겼습니다.", "", {"k": "a"}),
            ("그래서 그는 남의 땅 대신 아무도 안 가는 작은 마을을 골랐습니다.", "", {"k": "b"}),
            ("그런데 작은 마을에는 손님이 적었습니다.", "", {"k": "c"}), ("대신 땅값이 쌌고 경쟁 가게가 없었습니다.", "", {"k": "d"}),
            ("그 결과 1970년 회사는 주식시장에 올라갑니다.", "", {"k": "e"}),
            ("매일 장 보는 회사 주식, 다음 달에 한 주라도 사 보시겠습니까?", "", {"k": "f", "ask": "Q2"})]
    assert all(ok for _, ok, _ in sc.check(good)), [r for r in sc.check(good) if not r[1]]
    md = "# 원고\n\n## 2. 대본\n\n`[화면]` 사진\n첫 문장입니다. **[확인]**\n둘째 문장입니다.\n\n> 녹음\n\n그래서 셋째 문단입니다.\n"
    S = sc.from_text(md)
    assert [c for c, _, _ in S] == ["첫 문장입니다. 둘째 문장입니다.", "그래서 셋째 문단입니다."], S
    same = sc._sim("지금 여러분 계좌에서 삼성전자는 몇 %인가요?", "지금 여러분 수입에서 가장 큰 한 곳은 몇 %인가요?")
    diff = sc._sim("지금 여러분 계좌에서 삼성전자는 몇 %인가요?", "앞으로 1위 기업은 어디라고 생각하시나요?")
    assert same > 0.35 >= diff, (same, diff)
    vk = sc.measure(sc.load("vk"))
    assert len(vk["jyo"]) >= 10 and len(vk["cause"]) < 0.2 * vk["beats"], (len(vk["jyo"]), len(vk["cause"]))
    print(f"✓ 말맛 검사 (슬롭·연대기 잡음 · 좋은 대본 통과 · 볼커 '~죠' {len(vk['jyo'])} · 끝 질문 꼴 {same:.2f}/{diff:.2f}) OK")

def test_sound_switches():
    """2026-12-24 (housing): hook_sfx=False · 말 기준 효과음(base="beat") · amb 다듬기 dict · 이어지는 m_click · 소리 0 인 이름을 문장으로 막음 · score 의 장소 소리."""
    import copy
    import numpy as np
    from shorts.media import score, sfxlib
    from shorts.media.bgm import SR
    from shorts.motion.paper import build, check, mute_sounds, pbeat

    def I(s, **kw):
        return {"type": "text", "t": 0, "s": s, "x": 960, "y": 400, "size": 60, **kw}

    def ep(**kw):
        B = [pbeat(3, "첫 문장은 그냥 갑니다.", {"items": [I("하나")]}, hook=True),
             pbeat(3, "둘째 문장은 그림이 늦게 넘어옵니다.", {"items": [I("둘")], "trans_sfx": False}, hook=True, **kw),
             pbeat(3, "셋째 문장은 한 번 자릅니다.", {"items": [I("셋")], "trans_sfx": False}, cue={"c": "한"}, shots=[{"at": "c", "items": [I("컷")]}], hook=True, **kw)]
        return {"title": "소리 시험", "beats": B, "hook_gap": 1e9, "page": 18, "look": "mint", "size": [1920, 1080]}
    words, t = [], 0.3
    for b in ep()["beats"]:
        for w in b["say"].split():
            words.append({"start": round(t, 3), "end": round(t + 0.3, 3), "text": w})
            t += 0.38
        t += 0.9
    take = {"words": words, "end": round(t, 3), "path": "x.wav"}

    def sfx(**kw):
        d = build(copy.deepcopy(ep(**kw)), take)[0]
        return d["sfx"], d
    (s0, d0), (s1, _) = sfx(), sfx(hook_sfx=False)
    subs = [[e["t"] for e in s if e["type"] == "m_sub"] for s in (s0, s1)]
    assert len(subs[0]) == 2 and not subs[1], subs                       # 켜고 끄기, 컷으로 나뉜 비트도
    assert [e for e in s0 if e["type"] != "m_sub"] == s1                 # 다른 소리는 그대로
    T = [b["t0"] for b in d0["beats"] if not b.get("caps") or b["caps"][0][0] >= 0]
    own = [{"type": "m_click", "at": 1.0, "base": "beat", "gain": 0.2, "pitch": 0.85}, {"type": "citynight", "at": 0.5, "base": "beat", "dur": 2.0, "gain": 0.2, "lp": 700}]
    got = [[(e["type"], e["t"]) for e in sfx(sfx=own, pic=p)[0] if e["type"] in ("m_click", "citynight")] for p in (0, 0.8, -0.4)]
    assert len(got[0]) == 4 and got[0] == got[1] == got[2], got          # 그림 넘김을 옮겨도 말 기준 소리는 제자리
    e = next(e for e in sfx(sfx=own)[0] if e["type"] == "citynight")
    assert e["lp"] == 700 and "base" not in e and "at" not in e, e
    far = [e["t"] for e in sfx(sfx=[{"type": "m_click", "at": 1.0}], pic=0.8)[0] if e["type"] == "m_click"]
    near = [t for k, t in got[0] if k == "m_click"]
    assert abs(far[0] - near[0] - 0.8) < 0.02, (far, near)         # base 가 없으면 예전대로 그림 시작 기준
    a = next(e for e in sfx(amb=("street", 0.3, {"lp": 700, "clip": 2}))[0] if e["type"] == "street")
    b = next(e for e in sfx(amb=("street", 0.3))[0] if e["type"] == "street")
    assert a == {**b, "lp": 700, "clip": 2}, (a, b)

    row = [{"type": "m_click", "at": round(0.05 * i, 2), "gain": 0.2} for i in range(25)]
    clicks = [e for e in sfx(sfx=row)[0] if e["type"] == "m_click"]
    assert len(clicks) == 50 and len(sfxlib.convert(clicks)[0]) == 50    # 25번 이어져도 안 줄어듦 (비트 둘)
    old = [{"t": round(0.05 * i, 2), "type": "m_type", "gain": 0.2} for i in range(25)]
    assert len(sfxlib.convert(old)[0]) < 5
    assert len(sfxlib.convert([{**e, "type": "m_tap"} for e in old])[0]) == 25   # 작은 도장 '탁'도 하나씩
    buf = np.zeros((2, 2 * SR))
    assert sfxlib.render(buf, [{"t": 0.5, "type": "m_click", "gain": 0.5}]) == 1
    hot = np.where(np.abs(buf).max(0) > 1e-3)[0] / SR
    assert 0.45 < hot[0] and hot[-1] < 0.75 and 0.1 < np.abs(buf).max() < 0.6, (hot[0], hot[-1], np.abs(buf).max())

    lu = {}
    for name in ("citynight", "subway", "shovel", "night", "birds", "room", "river", "riverside"):   # 조용히 소리 0 이던 이름들
        fx, amb = score._fx(6.0, [{"t": 0.0, "type": name, "gain": 0.3, "dur": 5.0}], 5, "cc0")
        assert amb.shape == (2, 6 * SR) and not np.any(fx) and np.isfinite(amb).all()
        lu[name] = score._place_lu(amb[0, SR:4 * SR]) - 20 * np.log10(0.3)
        assert np.abs(amb).max() < 0.35 and np.abs(amb[:, -SR // 4:]).max() < 0.01, (name, np.abs(amb).max())   # 튀는 봉우리 없음 · 끝에서 사라짐
    assert all(abs(v - score.PLACE_LU) < 7 for v in lu.values()), lu
    one = [{"t": 0.0, "type": "citynight", "gain": 0.3, "dur": 5.0}]
    raw, cut = score._fx(6.0, one, 5, "cc0")[1], score._fx(6.0, [{**one[0], "lp": 500}], 5, "cc0")[1]
    hi = [np.sum(np.abs(np.fft.rfft(x[0]))[int(2000 * 6):] ** 2) for x in (raw, cut)]
    assert hi[1] < 0.02 * hi[0], hi                                      # 유리 너머 = 고음이 깎임
    env = score._fx(6.0, [{**one[0], "env": [[0, 0], [2.4, 0], [2.6, 1]]}], 5, "cc0")[1]
    assert np.abs(env[:, :2 * SR]).max() == 0 < np.abs(env[:, 3 * SR:4 * SR]).max()

    ev = [{"t": 1.0, "type": "street"}, {"t": 3.0, "type": "m_clik"}, {"t": 4.0, "type": "birds"}]
    assert sfxlib.silent(ev, "score") == {"m_clik": 3.0} and sfxlib.silent(ev, "seventies") == {"m_clik": 3.0, "birds": 4.0}
    assert sfxlib.silent([{"t": 0, "type": k} for k in ("bell3", "telegraph", "shiphorn", "clock", "whoosh")], "noir") == {}
    data = {"sfx": ev, "beats": [{"t0": 0.0, "k": "a"}, {"t0": 2.0, "k": "b"}]}
    msg = mute_sounds(data, "score")
    assert len(msg) == 1 and "m_clik" in msg[0] and "비트 b" in msg[0] and "3.0초" in msg[0], msg
    try:
        check(data, strict=True, ep={"mood": "score"})
        raise SystemExit("모르는 소리 이름을 그냥 넘어감")
    except RuntimeError as e:
        assert "소리가 안 나는 이름" in str(e) and "m_clik" in str(e)
    print("✓ 소리 스위치 (훅 쿵 끔·말 기준 효과음·amb 다듬기·딸깍·작은 도장 25번·장소 소리 8가지·모르는 이름 막음) OK")


def test_housing_sound_table():
    """housing 의 소리 표 _hp_sound.SFX 를 비트에 잇기 · 화면 속 어디에 있든(seq 포함) 영상 구간 이름 모으기."""
    from shorts.motion.eps import _hp_sound, housing as H
    assert H._clips({"type": "hp_lit", "seq": [["hp_r_arrive", 0, 3.2, 1.6], ["hp_r_people", 2]], "s": ["서울", 1]}) == {"hp_r_arrive", "hp_r_people"}
    old = getattr(_hp_sound, "SFX", None)
    try:
        _hp_sound.SFX = {"o_say": [{"type": "m_click", "at": 1.5, "gain": 0.1}, {"type": "train", "at": 0, "dur": 3, "gain": 0.2, "base": "pic"}]}
        ep = H.housing()
        b = next(b for b in ep["beats"] if b["k"] == "o_say")
        assert b["sfx"][-2:] == [{"base": "beat", "type": "m_click", "at": 1.5, "gain": 0.1}, {"base": "pic", "type": "train", "at": 0, "dur": 3, "gain": 0.2}], b["sfx"]
        _hp_sound.SFX = {"없는비트": [{"type": "m_click", "at": 0}]}
        try:
            H.housing()
            raise SystemExit("대본에 없는 비트 이름을 그냥 넘어감")
        except AssertionError as e:
            assert "없는비트" in str(e)
    finally:
        if old is None:
            del _hp_sound.SFX
        else:
            _hp_sound.SFX = old
    print("✓ housing 소리 표·영상 구간 이름 OK")


def test_film_blur_and_slow():
    """영상 구간 뽑기: 움직이는 자리 흐림(film_blur) · 사이 장면 채운 느린 구간(footage_slow) · 둘 다 안 쓰는 구간은 예전 명령과 같은 그림."""
    import hashlib
    import shutil
    import subprocess
    import tempfile

    import numpy as np
    from PIL import Image

    from shorts.motion import assets as A
    assert A.blur_boxes([[(10, 0, 0, 10, 10), (20, 100, 50, 20, 10)]], 15) == [(50.0, 25.0, 15.0, 10.0)] and A.blur_boxes([[(10, 0, 0, 10, 10), (20, 1, 1, 1, 1)]], 21) == []
    assert [A.blur_boxes([[(7, 5, 6, 8, 9)]], i) for i in (6, 7, 8)] == [[], [(5, 6, 8, 9)], []]      # 한 장만 가리는 자취
    assert A.blur_boxes([[(10, 0, 0, 10, 10, 1), (20, 100, 50, 20, 10, 1)]], 15) == [(50.0, 25.0, 15.0, 10.0, 1)]                               # 끝자리 1 = 고른 색으로 채움
    board = Image.fromarray(np.tile(np.where(np.arange(60) // 4 % 2, 220, 60).astype("uint8"), (40, 1)))
    flat = np.asarray(A._blur_plane(board, [(30, 20, 40, 24, 1)], 1.0), dtype=float)
    assert np.abs(np.diff(flat[14:26, 16:44], axis=1)).max() < 12 and (flat[:, :8] == np.asarray(board)[:, :8]).all()                         # 안은 글자(무늬) 없이, 밖은 그대로
    if not shutil.which("ffmpeg"):
        return
    keep, tables = A.ASSET_DIR, [dict(t) for t in (A.FILMS, A.FOOTAGE, A.FILM_BLUR, A.FOOTAGE_SLOW)]
    with tempfile.TemporaryDirectory() as td:
        try:
            A.ASSET_DIR = Path(td)
            (Path(td) / "film").mkdir()
            for f in ("t_a", "t_b"):                                     # 체크무늬가 있는 시험 영상 3초
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                                "nullsrc=s=320x180:r=24:d=3,geq=lum='if(mod(floor((X+N)/5)+floor(Y/5),2),210,50)':cb=128:cr=128", "-pix_fmt", "yuv420p", "-c:v", "mpeg4", "-q:v", "2",
                                str(Path(td) / "film" / f"_{f}.mp4")], check=True)
            A.register({"films": {"t_a": "", "t_b": ""}, "film_blur": {"t_b": [[(24, 80, 90, 60, 60), (47, 240, 90, 60, 60)]]}, "footage_slow": {"t_slow": 0.5},
                        "footage": {"t_plain": ("t_a", 1.0, 1.0, 320), "t_hide": ("t_b", 1.0, 1.0, 320), "t_slow": ("t_a", 1.0, 0.5, 320)}})
            got = A.ensure_footage(["t_plain", "t_hide", "t_slow"], fps=30, width=320)
            assert got["t_plain"]["n"] in (30, 31) and abs(got["t_hide"]["n"] - got["t_plain"]["n"]) <= 1 and got["t_slow"]["n"] == 30, got   # 0.5초를 0.5 배속 = 1초
            film = Path(td) / "film"
            assert sorted(p.name for p in film.iterdir() if p.is_dir()) == ["t_hide@30", "t_plain@30", "t_slow@30"]    # 덜 뽑힌 임시 폴더가 안 남음
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "1.0", "-t", "1.0", "-i", str(film / "_t_a.mp4"), "-vf", "fps=30,scale=320:-2", "-q:v", "3", f"{td}/%04d.jpg"], check=True)
            sha = lambda p: hashlib.sha1(p.read_bytes()).hexdigest()     # noqa: E731
            assert [sha(p) for p in sorted((film / "t_plain@30").glob("*.jpg"))] == [sha(p) for p in sorted(Path(td).glob("0*.jpg"))]          # 예전 명령 그대로
            im = lambda n, k: np.asarray(Image.open(sorted((film / f"{n}@30").glob("*.jpg"))[k]).convert("L"), dtype=float)                  # noqa: E731
            rough = lambda x, cx: np.abs(np.diff(x[70:110, cx - 20:cx + 20], axis=1)).mean()                                                 # noqa: E731
            for k, cx in ((0, 80), (-1, 238)):                           # 첫 장 = 왼쪽, 끝 장 = 오른쪽 상자
                far = 240 if k == 0 else 80
                assert rough(im("t_hide", k), cx) < 0.25 * rough(im("t_plain", k), cx) + 0.3, (k, rough(im("t_hide", k), cx), rough(im("t_plain", k), cx))
                assert np.abs(im("t_hide", k)[60:120, far - 20:far + 20] - im("t_plain", k)[60:120, far - 20:far + 20]).mean() < 6               # 상자 밖은 그대로
        finally:
            A.ASSET_DIR = keep
            for t, o in zip((A.FILMS, A.FOOTAGE, A.FILM_BLUR, A.FOOTAGE_SLOW), tables):
                t.clear()
                t.update(o)
    from shorts.motion.eps import _hp_assets as H
    assert set(H.FOOTAGE_SLOW) <= set(H.FOOTAGE) and set(H.FILM_BLUR) <= set(H.FILMS)
    for f, tracks in H.FILM_BLUR.items():
        for tr in tracks:
            assert tr and all(len(p) == 5 or (len(p) == 6 and p[5] == 1) for p in tr) and all(a[0] < b[0] for a, b in zip(tr, tr[1:])), f
    print("✓ 영상 구간 흐림·느린 채우기 (안 쓰면 예전 그림 그대로) OK")


def test_shot_captions_and_levels():
    """2026-12-24 (housing 조립): 긴 쉼에서 자막 내리기 · 컷 있는 비트의 음량(lvl)이 문장 전체에 · 첫 비트 hook_sfx=False · 샷 표의 trans_sfx=False · 썸네일 줄 수 · 말을 따라 차는 부품."""
    from shorts.motion import bar41, retention
    from shorts.motion.paper import _sfx, build, pbeat, srt_pages

    def I(t, s, **kw):
        return {"type": "text", "t": t, "s": s, "x": 960, "y": 400, "size": 60, **kw}
    B = [pbeat(3, "첫 문장입니다.", {"kind": "items", "items": [I(0, "하나")]}, hook=True, hook_sfx=False),
         pbeat(3, "둘째 문장은 중간에 컷이 있습니다.", {"kind": "items", "items": [I(0, "둘")]}, lvl=-6, cue={"c": "중간에"},
               shots=[{"at": "c", "items": [I(0, "컷")], "trans_sfx": False}]),
         pbeat(3, "셋째 문장입니다.", {"kind": "items", "items": [I(0, "셋")]})]
    words, t = [], 0.3
    for i, b in enumerate(B):
        for w in b["say"].split():
            words.append({"start": round(t, 3), "end": round(t + 0.3, 3), "text": w})
            t += 0.38
        t += 5.0 if i == 1 else 0.9                                  # 둘째 문장 뒤 5초 쉼
    d, _ = build({"title": "쉼 시험", "look": "mint", "beats": B, "hook_gap": 1e9, "page": 18}, {"words": words, "end": round(t, 3), "path": "x.wav"})
    end2 = [w["end"] for w in words][len(B[0]["say"].split()) + len(B[1]["say"].split()) - 1]
    blank = [b["t0"] + c[0] for b in d["beats"] for c in b["caps"] if not c[1]]
    assert any(abs(x - end2 - 0.9) < 0.02 for x in blank) and all(x >= end2 for x in blank), (blank, end2)   # 말 끝 0.9초 뒤에 내림
    pages = srt_pages(d)
    assert all(p["cap"] for p in pages) and all(c for _, c, _ in retention.pages_of(d))
    two = [b for b in d["beats"] if b["of"] == 1]
    assert len(two) == 2 and d["levels"] == [[two[0]["t0"], two[-1]["t1"], -6.0]]                          # 컷이 아니라 문장 전체
    assert not [e for e in _sfx(d["beats"], look="mint") if e["t"] < 0.3 and e["type"] in ("m_stamp", "m_sub", "thud")]
    assert all(not x["sfx"] for x in bar41.shot_list(d, "mint") if x["mid"])                              # 끈 넘김 소리는 샷 표에도 없음
    # 썸네일: 같은 높이에 나란히 놓인 조각은 한 줄, 높이가 다르면 다른 줄
    keep = retention.thumb_places
    try:
        retention.thumb_places = lambda ep: [("서울만", 160, 300), ("오른", 120, 310), ("이유", 160, 500)]
        assert bar41.thumb_lines({"key": "x"})[0] == 2
        retention.thumb_places = lambda ep: [("하나", 100, 200), ("둘", 100, 320), ("셋|넷", 100, 440)]
        assert bar41.thumb_lines({"key": "x"})[0] == 4
    finally:
        retention.thumb_places = keep
    # 말을 따라 차는 부품: 줄이 느는 것은 넘어가되, 떠 있는데 글이 하나도 없는 때는 가운데라도 잡음
    assert bar41.FILL_TEXT.isdisjoint(bar41.NO_TEXT_OK)
    print("✓ 쉬는 곳 자막 내리기 · 컷 비트의 음량 · 끈 소리 · 썸네일 줄 수 OK")


def test_caption_ends_with_speech():
    """2026-12-28 (housing 화면 비평): bar "4.1" 편은 자막이 말 끝 0.3초 뒤, 또는 그 뒤 첫 그림 넘김에서 사라짐. 문장 중간 컷은 이어 둠. SRT 도 같음. 옛 편은 그대로."""
    from shorts.motion.paper import build, pbeat, srt_pages

    def I(t, s, **kw):
        return {"type": "text", "t": t, "s": s, "x": 960, "y": 400, "size": 60, **kw}

    def run(gaps, **ep):
        """gaps = 문장마다 끝난 뒤 쉬는 초 (비트 안 문장도). 낱말 하나 0.3초 + 0.08초."""
        B = [pbeat(3, "첫 문장입니다.", {"kind": "items", "items": [I(0, "하나")]}, hook=True),
             pbeat(3, "둘째 문장은 중간에 컷이 있습니다.", {"kind": "items", "items": [I(0, "둘")]}, cue={"c": "중간에"}, shots=[{"at": "c", "items": [I(0, "컷")]}]),
             pbeat(3, "셋째 문장입니다.| 넷째 문장도 있습니다.", {"kind": "items", "items": [I(0, "셋")]}),
             pbeat(3, "다섯째 문장입니다.", {"kind": "items", "items": [I(0, "다섯")]})]
        words, t, ends = [], 0.3, []
        for b in B:
            for w in b["say"].split():
                words.append({"start": round(t, 3), "end": round(t + 0.3, 3), "text": w})
                t += 0.38
                if w.endswith("."):
                    ends.append(round(t - 0.08, 3))
                    t += gaps[len(ends) - 1]
        d, _ = build({"title": "자막 끝", "look": "mint", "beats": B, "hook_gap": 1e9, "page": 18, **ep}, {"words": words, "end": round(t, 3), "path": "x.wav"})
        return d, ends

    def shown(d, t):
        b = [b for b in d["beats"] if b["t0"] <= t + 1e-9][-1]
        s = ""
        for c in b["caps"]:
            if t - b["t0"] >= c[0] - 1e-6:
                s = c[1]
        return s
    gaps = [0.9, 1.2, 0.8, 1.0, 1.5]
    for jcut in (0.25, None):                                            # 그림 넘김이 말 끝 0.25초 뒤 / 다음 말 바로 앞
        d, ends = run(gaps, bar="4.1", jcut=jcut)
        turns = [b["t0"] for b in d["beats"][1:]]
        pages = srt_pages(d)
        assert len(ends) == 5
        for e in ends:
            off = min([e + 0.3] + [t for t in turns if t >= e])
            assert shown(d, e - 0.02) and shown(d, off - 0.02) == shown(d, e - 0.02), (e, off)              # 말이 끝나도 그때까지는 그대로
            assert shown(d, off + 0.02) == "" and shown(d, off + 0.3) == "", (jcut, e, off, shown(d, off + 0.02))
            assert any(abs(p["t1"] - off) < 0.005 for p in pages), (e, off, pages)                          # 자막 파일도 같은 순간에
        assert all(p["cap"] for p in pages)
        mid = d["beats"][2]                                              # 문장 중간 컷: 앞 쪽이 그대로 이어짐 (다시 튀어나오지 않음)
        assert mid["of"] == 1 and shown(d, mid["t0"] + 0.01) and shown(d, mid["t0"] - 0.02)
    d, ends = run([0.9, 1.2, 0.08, 1.0, 1.5], bar="4.1", jcut=0.25)          # 문장 사이가 아주 짧으면 자막을 껐다 켜지 않음 (깜빡임)
    assert shown(d, ends[2] + 0.03) and shown(d, ends[2] + 0.12)
    old, ends = run(gaps, jcut=0.25)                                       # bar 없는 옛 편: 다음 쪽이 올 때까지 남음 (예전 그대로)
    blank = [b["t0"] + c[0] for b in old["beats"] for c in b["caps"] if not c[1]]
    assert all(abs(x - ends[-1] - 0.9) < 0.02 for x in blank), blank        # 옛 편의 빈 쪽은 긴 쉼(여기선 끝 여운) 0.9초 뒤 하나뿐
    assert shown(old, ends[2] + 0.5) == "셋째 문장입니다."
    assert "_ends" not in str(d) and "_ends" not in str(old)
    print("✓ 말이 끝나면 자막도 끝 (4.1 편만 · SRT 같음 · 문장 중간 컷은 이어 둠) OK")


def test_real_chapters():
    """설명란 챕터 = 실제 목소리 시각 (지을 때의 어림 시각이 그대로 나가지 않게). 앞 문장 꼬리가 안 들리게 반올림, 손으로 적은 다른 꼴은 그대로."""
    from shorts.motion.paper import real_chapters
    beats = [{"t0": 0, "chap": "open"}, {"t0": 20.0}, {"t0": 61.85, "chap": "a"}, {"t0": 80, "chap": "a"}, {"t0": 183.93, "chap": "end"}]
    desc = "첫 줄\n\n0:00 시작\n0:55 1장 2025년\n2:54 끝\n\n[숫자 기준]\n- 10:15 대책"
    out = real_chapters(desc, beats).split("\n")
    assert out[2:5] == ["0:00 시작", "1:02 1장 2025년", "3:04 끝"] and out[7] == "- 10:15 대책"
    assert real_chapters("0:00 하나\n0:30 둘", beats) == "0:00 하나\n0:30 둘" and real_chapters("챕터 없음", beats) == "챕터 없음"


def test_still_glide_reach_data():
    """2026-12-28: 에피소드 still(글자 떨림 끔)·glide(긴 카메라 한결같은 속도)가 렌더 데이터까지 가는지 — 데이터에 없어서 조용히 안 먹고 있었음.
    멈춤 눈금 = 완성본 검사와 같은 0.25초 간격."""
    from shorts.motion import qa, retention
    from shorts.motion.paper import episodes
    d = retention.estimate(episodes()["housing"]())
    assert d.get("still") is True and d.get("glide") is True
    assert "glide" not in retention.estimate(episodes()["volcker"]())
    assert qa.FINE["step"] == 0.25 and qa.FINE["still"] < qa.MOT["video"]["still"]


def test_breathe_keeps_word_tails(tmp_path):
    """쉼을 넣을 때 말끝의 울림을 자르지 않음 (2026-12-28 집값 편 0:24 '많았습니다': '다'가 두 동강 나 다음 문장 앞에서 따로 들림) · 문장 크기 고르기."""
    import numpy as np
    from scipy.io import wavfile

    from shorts.media.bgm import SR
    from shorts.motion.paper import breathe
    n = int(2.2 * SR)
    x = 0.003 * np.random.default_rng(1).normal(size=n) * 0
    tone = lambda a, b, g: np.sin(2 * np.pi * 180 * np.arange(int((b - a) * SR)) / SR) * g      # noqa: E731
    for a, b, g in ((0.0, 0.90, 0.3), (1.05, 2.1, 0.06)):          # 첫 문장의 소리는 0.90초까지, 낱말 시각은 0.80초에서 끝남
        x[int(a * SR):int(a * SR) + int((b - a) * SR)] += tone(a, b, g)
    src = tmp_path / "v.wav"
    wavfile.write(str(src), SR, (x * 32767).astype(np.int16))
    take = {"path": str(src), "end": 2.1, "words": [{"text": "많았습니다.", "start": 0.0, "end": 0.80}, {"text": "바로.", "start": 1.0, "end": 2.1}]}
    beats = [{"say": "많았습니다. 바로."}]
    out = breathe(take, beats, 0.6, 0.85, 1.4)
    sr, y = wavfile.read(out["path"])
    y = y.astype(float) / 32767
    lit = np.flatnonzero(np.abs(y) > 0.02)
    gap = np.flatnonzero(np.diff(lit) > 0.05 * sr)
    assert len(gap) == 1                                             # 소리 덩이가 둘뿐 (토막 없음)
    assert abs(lit[gap[0]] / sr - 0.90) < 0.02 and abs(out["words"][1]["start"] - 1.4) < 0.01 and abs(len(y) - len(x) - 0.4 * sr) < 3
    ev = breathe(take, beats, 0.6, 0.85, 1.4, 2.0)                  # 둘째 문장이 14dB 작음 → 차이를 4dB(±2) 안으로
    _, z = wavfile.read(ev["path"])
    z = z.astype(float) / 32767
    r = lambda q, a, b: 20 * np.log10(np.sqrt(np.mean(q[int(a * sr):int(b * sr)] ** 2)))        # noqa: E731
    assert r(y, 0.1, 0.8) - r(y, 1.5, 2.4) > 13 and r(z, 0.1, 0.8) - r(z, 1.5, 2.4) < 4.3 and ev["path"] != out["path"]


def test_respeak_splices_phrase(tmp_path, monkeypatch):
    """발음이 뭉개진 구절만 다시 읽혀 끼움: 앞은 그대로, 뒤 낱말은 길이 차이만큼 밀림, 크기는 바꾸기 전에 맞춤."""
    import numpy as np
    from scipy.io import wavfile

    from shorts.media.bgm import SR
    from shorts.motion.paper import respeak
    from shorts.tts import typecast

    def wav(name, spans, end, g, f):
        x = np.zeros(int(end * SR))
        for a, b in spans:
            n = int((b - a) * SR)
            x[int(a * SR):int(a * SR) + n] = np.sin(2 * np.pi * f * np.arange(n) / SR) * g
        wavfile.write(str(tmp_path / name), SR, (x * 32767).astype(np.int16))
        return str(tmp_path / name)

    take = {"path": wav("v.wav", [(0, 1), (1.4, 2.4), (2.8, 3.8)], 3.8, 0.2, 200), "text": "앞말. 대출로 메우는데, 뒷말.", "end": 3.8,
            "words": [{"text": "앞말.", "start": 0.0, "end": 1.0}, {"text": "대출로", "start": 1.4, "end": 1.9}, {"text": "메우는데,", "start": 1.9, "end": 2.4}, {"text": "뒷말.", "start": 2.8, "end": 3.8}]}
    new = wav("n.wav", [(0.1, 1.6)], 1.6, 0.6, 400)
    monkeypatch.setattr(typecast, "synth", lambda say, d, **k: {"path": new, "words": [{"text": "대출로", "start": 0.1, "end": 0.8}, {"text": "메우는데,", "start": 0.8, "end": 1.6}]})
    out = respeak(take, [("대출로 메우는데,", 10, 10, {"tempo": 1.3})], tmp_path)
    w = out["words"]
    assert w[0] == take["words"][0] and abs(w[1]["start"] - 1.4) < 0.01 and abs(w[2]["end"] - 2.9) < 0.02 and abs(w[3]["start"] - 3.3) < 0.02
    sr, y = wavfile.read(out["path"])
    y = y / 32767
    assert abs(np.abs(y[int(1.8 * sr):int(2.5 * sr)]).max() - 0.2) < 0.02      # 새 구절도 옛 크기로
    assert np.abs(y[int(1.05 * sr):int(1.35 * sr)]).max() < 0.01 and np.abs(y[int(3.35 * sr):int(4.2 * sr)]).max() > 0.19


def test_voice_fix_touches_only_named_spots(tmp_path):
    """목소리 손질(breathe 의 fix): 말끝 뒤에서 자르기 · 군소리 지우기 · 한 문장만 키우고 천천히 — 전체 길이와 다른 낱말의 시각은 그대로."""
    import numpy as np
    from scipy.io import wavfile

    from shorts.media.bgm import SR
    from shorts.motion.paper import breathe
    x = np.zeros(int(6.0 * SR))
    for a, b, g in ((0.0, 1.0, 0.3), (1.05, 1.15, 0.3), (1.2, 2.2, 0.3), (2.6, 2.8, 0.2), (3.0, 4.0, 0.1), (5.0, 6.0, 0.3)):   # 1.05~1.15 = 낱말 끝 시각 뒤에 남은 '다' · 2.6~2.8 = 군소리
        k = np.arange(int((b - a) * SR))
        x[int(a * SR):int(a * SR) + len(k)] = np.sin(2 * np.pi * 220 * k / SR) * g
    wavfile.write(str(tmp_path / "v.wav"), SR, (x * 32767).astype(np.int16))
    W = [("첫말입니다.", 0.0, 1.06), ("둘째입니다.", 1.2, 2.2), ("작은말입니다.", 3.0, 4.0), ("끝말입니다.", 5.0, 6.0)]
    take = {"path": str(tmp_path / "v.wav"), "words": [{"text": t, "start": a, "end": b} for t, a, b in W], "end": 6.0}
    beats = [{"say": " ".join(w[0] for w in W)}]
    fix = [{"say": "첫말입니다.", "cut": 0.115}, {"before": "작은말입니다.", "mute": 0.45}, {"say": "작은말입니다.", "gain": 6.0, "stretch": 1.2}]
    plain, out = breathe(take, beats, 0.6), breathe(take, beats, 0.6, fix=fix)
    d = 0.6 - 0.14                                                   # 첫 문장 뒤에 넣은 쉼
    y, z = (wavfile.read(q["path"])[1].astype(float) / 32767 for q in (plain, out))
    top = lambda q, a, b: np.abs(q[int(a * SR):int(b * SR)]).max()     # noqa: E731
    assert len(y) == len(z) and top(z, 1.06, 1.14) > 0.25 and top(z, 1.2, 1.2 + d - 0.02) < 0.01      # '다'가 앞말에 붙어 있고 쉼은 비어 있음
    assert top(y, 2.62 + d, 2.78 + d) > 0.15 and top(z, 2.62 + d, 2.78 + d) < 0.01                     # 군소리만 사라짐
    assert abs(top(z, 3.2 + d, 3.9 + d) - 0.2) < 0.02 and top(z, 4.05 + d, 4.15 + d) > 0.15             # 두 배 크기로, 1.2배 길게
    assert [w["start"] for w in out["words"]][3] == [w["start"] for w in plain["words"]][3] and abs(out["words"][2]["end"] - (4.2 + d)) < 0.05
    assert breathe(take, beats, 0.6, fix=fix)["words"] == out["words"]                              # 저장한 것을 다시 읽어도 같은 낱말 시각


def test_housing_material():
    """2026-12-28 housing: 때 표시 꼴 · 북쪽이 위인 위성 사진 좌표 · 쓰지 않기로 한 영상 목록 · 2009 지하철 구간."""
    from shorts.motion import assets
    from shorts.motion.eps import _hp_assets as H
    from shorts.motion.eps._hp_items import when
    a, b, c = when(2009), when(2018, "압구정동"), when(2013, t=0.5, out=3)
    assert (a["s"], b["s"], c["s"], c["t"], c["out"]) == ("2009년 촬영", "2018년 압구정동 촬영", "2013년 촬영", 0.5, 3)
    o, p = when("2013 서울", 1.3, **{"in": "fade"}), when("2020 당산철교", "cue")        # 옛 꼴: 글은 준 대로, 둘째 값은 시각
    assert (o["s"], o["t"], o["in"], p["t"]) == ("2013 서울", 1.3, "fade", "cue")
    assert all(x["x"] == 1800 and x["align"] == "right" and x["size"] >= 38 and x["y"] < 120 for x in (a, b, c, o, p))
    assert when(2009, x=240, align="left")["x"] == 240
    # 한 영상을 다음 비트로 이어 틀 때 (off 가 다름): 엔진이 '이어지는 같은 그림'(cont, 나이 +30초)으로 묶어 끝 장에 멈추지 않게
    from shorts.motion.eps._hp_items import street
    from shorts.motion.paper import build, pbeat
    d, _ = build({"title": "이어 틀기", "hook_gap": 1e9, "beats": [
        pbeat(3, "앞 문장입니다.", {"kind": "items", "items": [street("hp_r_arrive", push=0)]}, hook=True),
        pbeat(3, "뒤 문장입니다.", {"kind": "items", "trans": "cut", "hardcut": True, "items": [street("hp_r_arrive", off=3.24, push=0)]})]})
    assert not d["beats"][1]["vis"]["items"][0].get("cont") and d["beats"][1]["vis"]["items"][0]["off"] == 3.24
    # 위성 사진: 서울 모양 — 여의도가 왼쪽, 잠실이 오른쪽, 노원이 북쪽(위)
    for n in H.NORTH:
        if n == "hp_iss61n":
            continue
        y, g, j, w = (H.spot(n, k) for k in ("여의도", "강남", "잠실", "노원"))
        assert y[0] < g[0] < j[0] and w[1] < min(y[1], g[1], j[1]) - 300, (n, y, g, j, w)
    s, u, g = (H.spot("hp_iss61n", k) for k in ("서울", "부산", "광주"))
    assert s[1] < u[1] and g[0] < u[0] and all(0 < x < 1920 and 0 < y < 880 for x, y in (s, u, g))            # 남한 전체가 화면 안
    assert 0 < H.spot("hp_iss62n", "노원")[1] < 880 and H.km_px("hp_iss62n", 10) > 300
    assert all(H.IMAGES[n + ".jpg"]["w"] == 2400 for n in H.NORTH) and getattr(assets._master_jpg, "north", False)   # 파일이 없으면 저절로 다시 만듦
    # 쓰지 않기로 한 영상(2013): 쓰는 비트를 알려 줌, 2009 지하철은 해당 없음
    assert H.DEAD and not [k for k in H.DEAD if k.startswith("hp_r_") or "subway" in k]
    dead = sorted(H.DEAD)[0]
    assert H.dead_clips({"가": {"vis": {"items": [{"clip": dead}]}}, "나": {"vis": {"items": [{"clip": "hp_r_arrive"}]}}}) == [f"가: {dead}"]
    assert H.dead_clips([{"k": "다", "shots": [{"items": [{"clip": dead}]}]}, {"vis": {}}]) == [f"다: {dead}"]
    R = sorted((v[0], v[1], v[1] + v[2]) for k, v in H.FOOTAGE.items() if k.startswith("hp_r_"))
    assert len(R) == 5 and all(x[0] != y[0] or x[2] <= y[1] for x, y in zip(R, R[1:]))                       # 같은 때를 두 번 쓰지 않음
    print("✓ housing 때 표시 · 북쪽이 위인 위성 사진 · 쓰지 않는 영상 목록 OK")


def test_cutroom():
    """물건 판 (2027-01-01, docs/편집법.md): 낱말에 맞춘 조각 시각 · 장 질문 카드 · 자막 쪽이 컷을 넘어 남음 · 수치 · 그려 보기(없는 물건은 오류)."""
    from shorts.motion import cutroom as cr
    from shorts.motion.eps._cutkit import num, shot, src, tag, title
    from shorts.motion.paper import pbeat
    vis = {"kind": "items", "items": []}
    B = [pbeat(3, "공장 전기가 더 쌀 것 같지만,|지금은 181원으로 더 비쌉니다.", vis, k="a", part="기"), pbeat(3, "우리 집은 158원이었습니다.", vis, k="b"),
         pbeat(3, "2024년에 공장만 올렸습니다.", vis, k="c", part="승", card=("2024년", "왜 공장만 올렸을까?"), pre=2.2)]
    VIS = {"a": [shot("wall", num("181원으로", "181.90", "원"), src("181원으로+0.3", "전력통계"), at=None), shot("wood", tag(0.1, "비쌈", 300, 300), at="더 비쌉니다", trans="whip")],
           "c": [shot("paper", title("공장만", "공장만"), {"k": "hbar", "t": "공장만", "x": 100, "y": 400, "h": 90, "w": 800, "to": [["공장만", 0], ["올렸습니다", 800]]})]}
    d = cr.build({"beats": B, "key": "x", "mood": "score"}, VIS)
    S = d["shots"]
    assert [s["k"] for s in S] == ["a", "a.1", "c?", "c"] and S[3]["trans"] == "push" and S[2]["bg"]["q"] and S[0]["t1"] == S[1]["t0"]
    w = next(x for x in d["caps"] if x["s"].startswith("지금은"))
    assert abs(S[0]["t0"] + S[0]["els"][0]["t"] - w["t0"]) < 1.2
    assert S[3]["els"][1]["to"][0][0] == 0 and S[3]["els"][1]["to"][1][0] > 0.3
    h = d["chaps"][0]
    assert h["q1"] - h["q0"] > 1.4 and h["t1"] == d["total"] and all(not (c["t0"] < h["q0"] < c["t1"]) for c in d["caps"])
    assert all(a["t1"] <= b["t0"] + 1e-6 for a, b in zip(d["caps"], d["caps"][1:])) and cr._pages("가나다 라마바 사아자|차카타 파하") == [3, 2]
    st = cr.stats(d)
    assert st["cards"] == 1 and st["photo"] == 0 and not any(e["k"] == "src" for s in d["shots"] for e in s["els"]) and d["notes"][0]["s"] == "전력통계" and not st["nosrc"] and any(e["type"] == "m_slide" for e in d["sfx"])
    for bad in ({"a": [shot("wall", num("없는낱말", "1"))]}, {"zz": [shot("wall")]}):
        try:
            cr.build({"beats": B, "key": "x"}, bad)
            raise SystemExit("잡았어야 함")
        except AssertionError:
            pass
    q = cr.scan(d, step=1.0)
    assert not q["errors"] and not q["small"] and not q["off"], q
    print("✓ 물건 판 (낱말 시각 · 장 질문 · 자막 · 수치 · 그려 보기) OK")


def test_look():
    """겉모습 재기 (2026-12-31, 채널 세 편을 보고): 5초 뒤 새 판 · 같은 바탕 조각이면 같은 장면 · 말을 받아 적은 큰 글 · 파트 나누기 · 성적표 4.2 줄."""
    import numpy as np
    from shorts.motion import bar41, look
    from shorts.motion.paper import build, pbeat
    rng = np.random.default_rng(3)
    dark, light = np.full((220, 480), 20.0), np.full((220, 480), 235.0)
    photo = np.kron(rng.choice([15.0, 120.0, 240.0], (11, 24)), np.ones((20, 20)))   # 밝고 어두운 덩어리가 섞인 그림
    assert look.plate_key(look.sig(dark)) == "어두운 판" and look.plate_key(look.sig(light)) == "밝은 판" and look.plate_key(look.sig(photo)) == "자료"
    held = dark.copy()
    held[150:190, 60:300] = 230                                                  # 같은 판에 글 한 줄이 더 뜸 → 같은 판
    assert look.dist(look.sig(dark), look.sig(held)) < look.NEW_D < look.dist(look.sig(dark), look.sig(light))
    deck = look.stats([look.sig(x) for x in (dark, light, photo, dark, light, photo)])   # 5초마다 다른 판
    calm = look.stats([look.sig(x) for x in (dark, held, held, dark, light, light)])
    assert deck["new"] == 1.0 and deck["run"] == 5.0 and calm["new"] == 0.2 and calm["longest"] == 20.0, (deck, calm)
    moved = look.stats([look.sig(dark), look.sig(light)], bases=["3.0", "3.0"])          # 지문은 달라도 같은 바탕 조각이 이어지면 같은 장면 (카메라가 크게 움직임)
    assert moved["new"] == 0.0 and look.base_of({"dr": [{"id": "1.4", "ty": "gr_air", "a": 1}, {"id": "1.0", "ty": "mint_raw", "a": 1}]}) == "1.0"
    B = [pbeat(5, "서울 아파트값이 19년 만에 가장 많이 올랐습니다.", {"kind": "items", "items": []}, hook=True, part="기"),
         pbeat(5, "그런데 인구는 줄고 있었습니다.", {"kind": "items", "items": []}),
         pbeat(5, "산 사람은 누구였을까요.", {"kind": "items", "items": []}, part="승")]
    d, _ = build({"title": "겉모습 시험", "beats": B, "hook_gap": 1e9, "page": 18}, None)
    assert look.part_spans(d) == {"기": (0.0, 10.0), "승": (10.0, 15.0)}, look.part_spans(d)

    def gl(s, x, y, px=80, i="0.1"):
        return {"s": s, "b": [x, y, x + px * len(s) * 0.6, y + px], "px": px, "a": 1, "f": "sans", "id": i, "ty": "text"}
    recs = [{"t": float(t), "gl": g, "dr": []} for t, g in (
        (0, [gl("19년 만에 가장 많이", 200, 300), gl("19년 만에 가장 많이", 203, 303)]),      # 말하는 문장을 그대로 (그림자까지 두 번 그림 → 한 줄)
        (1, [gl("19년", 200, 300, 160)]),                                                  # 숫자 하나 = 강조, 안 셈
        (2, [gl("2025년 한국부동산원 조사", 200, 300)]),                                    # 말에 없는 것 = 더한 정보, 안 셈
        (3, [gl("19년", 200, 300), gl("만에", 420, 300), gl("가장", 560, 300), gl("많이", 700, 300)]),   # 낱말을 하나씩 그려도 한 줄로
        (12, [gl("19년 만에 가장 많이", 200, 300)]))]                                       # 그 말을 한 지 한참 뒤 → 받아 적은 것이 아님
    ec = look.echo({"recs": recs, "panel": (1920, 880)}, d)
    assert ec["share"] == 0.4 and [s for _, s in ec["list"]] == ["19년 만에 가장 많이"], ec
    samples = [{"t": float(i), "sg": look.sig(x)} for i, x in enumerate((dark, light, photo) * 5)]
    for bar, want in (("4.1", None), ("4.2", False)):
        card = bar41.scorecard(d, {"title": "x", "bar": bar}, scan={"samples": samples, "recs": recs, "panel": (1920, 880)})
        rows = {r[1]: r for r in card["rows"]}
        assert rows["5초 뒤 새 판(한 장면 오래)"][4] is want and rows["말을 받아 적은 큰 글"][4] is want, (bar, rows)
    assert bar41.on({"bar": "4.2"}) and bar41.on({"bar": "4.1"}) and not bar41.on({})
    from shorts.motion.eps._kit import script_meta
    assert script_meta({"part": "전", "k": "x", "ids": "F01"}) == {"part": "전"}
    print("✓ 겉모습 (5초 뒤 새 판 · 같은 바탕 조각 · 말을 받아 적은 큰 글 · 파트 나누기 · 성적표 4.2) OK")


def test_mcap_music():
    """경제 롱폼 6편 시총 1위 편 음악 mood 'mcap' (2026-12-16): 구간 7개가 저마다 다른 진행·BPM, 장소 소리 5종 등록, 짧은 곡이 실제로 만들어짐."""
    import shutil
    import numpy as np
    from shorts.media import mcmusic as M
    from shorts.media.bgm import SR
    from shorts.motion.qa import AMBIENT
    assert set(M.KINDS) == {"voc", "oil", "phone", "tokyo", "net", "now", "end"}
    progs = [tuple(M.PROG[k][0]) for k in M.KINDS]
    assert len(set(progs)) == len(progs), "구간끼리 같은 화음 진행"
    assert len({M.KINDS[k][0] for k in M.KINDS}) == len(M.KINDS), "구간끼리 같은 BPM"
    assert M.SYNTH_AMB <= AMBIENT
    rng = np.random.default_rng(1)
    for a in M.SYNTH_AMB:
        x = M.amb_sound(a, 3.0, rng)
        assert x.shape == (3 * SR,) and np.isfinite(x).all() and np.abs(x).max() > 1e-3, a
    if not shutil.which("fluidsynth"):
        print("ℹ  fluidsynth 없음 → mcap 곡 연주 시험은 건너뜀")
        return
    plan = [{"t": 0.0, "kind": "voc"}, {"t": 4.0, "kind": "stop"}, {"t": 5.5, "kind": "net"}]
    bed, fx, amb = M.compose_mcap(10.0, plan, [{"t": 1.0, "type": "dock", "dur": 3.0, "gain": 0.3}], seed=3)
    assert bed.shape == fx.shape == amb.shape == (2, 10 * SR)
    rms = lambda a, b: float(np.sqrt(np.mean(bed[:, int(a * SR):int(b * SR)] ** 2)))   # noqa: E731
    assert rms(1, 3.5) > 1e-3 and rms(6.5, 9) > 1e-3, "음악이 비어 있음"
    assert rms(4.4, 5.1) < rms(1, 3.5) * 0.2, "정적(stop) 구간이 조용하지 않음"
    assert np.abs(amb[:, int(1.5 * SR):int(3.5 * SR)]).max() > 1e-3, "항구 소리 없음"
    print("✓ 시총 1위 편 음악 mcap (구간 7개 · 진행·BPM 다름 · 장소 소리 5종 · 정적) OK")


if __name__ == "__main__":
    fns = [test_rss_parse, test_cluster_and_rank, test_script_and_srt, test_brief,
           test_timelapse_helpers, test_bgm, test_motion_presets, test_dopamine_series, test_clean_shorts,
           test_mystery_lab, test_paper_collage, test_paper_engine3, test_paper_long, test_rich_rules, test_cine,
           test_nine_rules, test_r85_rules, test_voice_default, test_ai_music, test_gold_final, test_volcker, test_drive_args, test_checker41, test_shotline, test_real_tools, test_score_music, test_score_studio, test_repro, test_parts, test_plan_check, test_scriptcraft, test_sound_switches, test_housing_sound_table, test_film_blur_and_slow, test_shot_captions_and_levels,
           test_caption_ends_with_speech, test_housing_material, test_film_still, test_one_line, test_mcap_music, test_look, test_cutroom]
    failed = 0
    for fn in fns:
        try:
            fn()
        except AssertionError as e:
            failed += 1
            print(f"✗ {fn.__name__} 실패: {e}")
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"✗ {fn.__name__} 오류: {type(e).__name__}: {e}")
    print(f"\n{'모두 통과 🎉' if failed == 0 else f'{failed}건 실패'}")
    sys.exit(1 if failed else 0)


def test_estimate_split_sentence_lengths():
    """2026-12-21: 컷으로 나뉜 문장(shots)의 어림 길이 — 첫 컷을 고쳐 쓴 뒤 다음 컷 비율을 잘못 재어 뒤 비트가 수백 초로 늘던 것."""
    from shorts.motion.eps.housing import housing
    from shorts.motion.retention import estimate
    d = estimate(housing())
    lens = [b["t1"] - b["t0"] for b in d["beats"]]
    assert max(lens) < 60 and d["total"] < 15 * 60
    assert all(a["t1"] == b["t0"] for a, b in zip(d["beats"], d["beats"][1:]))
