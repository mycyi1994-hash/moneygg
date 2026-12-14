"""'3D 미제사건' 쇼츠 (한국어, 약 40초) — three.js 3D 장면을 브라우저에서 그려 MP4 로.

편마다 3D 기법이 다름 (사용자 2026-11 "이것저것 조합해서 다른 기법으로 3개"):
  cooper  — 3D 지도 비행: 지형·강·도시 불빛 위로 비행 경로를 그리고, 비 내리는 밤 727 뒷계단 낙하·흩날리는 지폐·테나 바 모래 속 돈다발
  gardner — 3D 공간 재구성: 밤의 미술관 전시실(액자·조명·손전등)에서 실제 명화(퍼블릭 도메인)가 사라지고 빈 액자만 남음
  celeste — 2.5D 그림 입체화 + 3D 바다: 1861년 이 배의 그림을 깊이로 밀어내 카메라가 파고들고, 안개 낀 3D 바다·술통 1,701개 창고

화면: 위 검정(제목 2줄) · 가운데 3D 패널(y 400~1400) · 아래 자막(낱말이 톡) · 오른쪽 위 '3D 재구성' 꼬리표.
엔진: web/scenes/m3d.js (공통: 카메라 키프레임·지형·비·지폐·관 모양 선·그림 입체화·HUD) + web/scenes/m3d_<키>.js (편마다 3D 세계).
목소리 Typecast 필재(paper.narrate) · 음악 noir · 시간표·훅 검사는 paper.build 를 그대로 씀.

    python -m shorts m3d cooper gardner celeste            # 완성 MP4 → output/m3d/
    python -m shorts m3d cooper --preview                   # 비트마다 PNG
"""

from __future__ import annotations

from pathlib import Path

from ..tts.typecast import SUHO, TEMPOS
from .eps._kit import TEMPO, VOICE
from .paper import build, narrate, pbeat
from .lab import srt, tighten

TEX = "assets3d"            # web/assets3d/ (퍼블릭 도메인 그림)
OLD = {"cooper", "gardner", "celeste"}   # '필재'로 만든 편 (새 편은 기본 '수호')


def _ep(key, title, yt, desc, beats, tex=None, **kw) -> dict:
    return {"key": key, "title": title, "yt_title": yt, "file": key, "desc": desc, "beats": beats, "tex": tex or {},
            "voice": VOICE if key in OLD else SUHO, "tempo": TEMPO if key in OLD else TEMPOS[SUHO], "mood": "noir", "style": "cine", "hook_gap": 21, "page": 26, **kw}


# ================================================================ 1. D.B. 쿠퍼 — 3D 지도 비행
def cooper() -> dict:
    ransom, found = 200_000, 5_800
    rest = ransom - found
    assert rest == 194_200
    years = 2026 - 1971
    later = 1980 - 1971
    man = f"{rest // 10000}만 {rest % 10000:,}"
    beats = [
        pbeat(5, "1971년, 여객기를 납치한 남자가| *20만 달러*를 들고| 밤하늘로 뛰어내렸습니다.",
              {"shot": "jump"}, hook=True, mus="hook", cue={"money": "20만", "sky": "밤하늘로"}, amb=("wind", 0.22)),
        pbeat(3, f"그리고 {years}년이 지난 지금까지| ~아무도~ 그를 찾지 못했죠.", {"shot": "dark"}, cue={"nobody": "아무도"}),
        pbeat(5, "11월 24일, 포틀랜드에서 시애틀로 가던 여객기.| 댄 쿠퍼라는 이름으로 탄 남자가| 쪽지를 건넵니다.",
              {"shot": "route"}, mus="setup", cue={"pdx": "포틀랜드에서", "sea": "시애틀로", "note": "쪽지를"}),
        pbeat(2, "*가방 안에 폭탄이 있다.*", {"shot": "bomb", "cut": "dip"}, hook=True, cue={"bomb": "폭탄이"},
              sfx=[{"cue": "bomb", "type": "boom", "gain": 0.5}]),
        pbeat(4, "시애틀에 내린 그는| 돈과 낙하산 *4개*를 받아 내고| 비행기를 다시 띄우게 합니다.",
              {"shot": "tarmac"}, mus="build1", cue={"chutes": "4개를", "fly": "비행기를"}, amb=("rain", 0.18)),
        pbeat(5, "그리고 밤 8시쯤, 비 내리는 숲 위에서| 뒷계단을 열고| *사라졌습니다*.",
              {"shot": "stairs"}, hook=True, hook_cue="gone", cue={"open": "뒷계단을", "gone": "사라졌습니다"},
              mus="tension", amb=("rain", 0.22)),
        pbeat(4, "FBI가 몇 달을 뒤졌지만| 낙하산도, 시신도| ~없었어요~.", {"shot": "grid"}, cue={"none": "없었어요"}),
        pbeat(5, f"그런데 {later}년 뒤, 강가에 놀러 온 8살 아이가| 모래 속에서 *5,800달러*를 파냅니다.",
              {"shot": "tena"}, hook=True, hook_cue="cash", mus="build2", mus_extra=[("drop", "cash")],
              cue={"river": "강가에", "cash": "5,800달러를"}, amb=("sea", 0.12)),
        pbeat(5, "일련번호가 *쿠퍼의 돈*과 딱 맞았죠.| 하지만 뛰어내린 곳과는| 한참 떨어진 강가였습니다.",
              {"shot": "distance"}, cue={"match": "일련번호가", "far": "한참"}),
        pbeat(4, f"나머지 *{man}달러*는| 지금까지 ~한 장도~ 나오지 않았어요.",
              {"shot": "rest"}, hook=True, hook_cue="rest", cue={"rest": man.split()[0], "zero": "한"}),
        pbeat(5, "FBI는 2016년 수사를 접었고,| 그가 누구였는지는| 지금도 *아무도* 모릅니다.",
              {"shot": "ending"}, mus="outro", cue={"close": "접었고", "end": "아무도"}),
    ]
    desc = f"""1971년 11월 24일, 노스웨스트 오리엔트 항공 305편을 납치한 남자 '댄 쿠퍼'는 20만 달러와 낙하산 4개를 받아 낸 뒤
비 내리는 밤 워싱턴주 남서부 숲 위에서 보잉 727 뒷계단으로 뛰어내렸습니다. {years}년째 그는 찾지 못했습니다.
1980년 2월 10일, 8살 브라이언 잉그럼이 컬럼비아강 테나 바 모래에서 약 5,800달러를 찾았고 일련번호가 몸값과 맞았습니다.
나머지 {rest:,}달러는 지금까지 나오지 않았고, FBI는 2016년 7월 적극 수사를 끝냈습니다.

자료: FBI 'D.B. Cooper Hijacking' (fbi.gov/history/famous-cases) · HistoryLink.org 23059 · AP(2016) · 3D 장면은 기록을 바탕으로 다시 짠 재구성 화면입니다.
#DB쿠퍼 #미제사건 #납치 #FBI #3D"""
    return _ep("cooper", ["20만 달러 들고 *뛰어내린* 남자", f"{years}년째 아무도 못 찾았다"],
               f"20만 달러를 들고 비행기에서 뛰어내린 남자, {years}년째 못 찾은 이유", desc, beats)


# ================================================================ 2. 가드너 미술관 — 3D 공간 재구성
def gardner() -> dict:
    minutes, works, reward = 81, 13, 10_000_000
    years = 2026 - 1990
    beats = [
        pbeat(5, f"단 {minutes}분 만에| *5억 달러*어치 그림이| 사라졌습니다.",
              {"shot": "vanish"}, hook=True, mus="hook", cue={"val": "5억", "gone": "사라졌습니다"}, amb=("room", 0.16)),
        pbeat(4, "그런데 이 미술관은 지금도| *빈 액자*를 그대로 걸어 두고 있죠.", {"shot": "empty"}, cue={"frame": "빈"}),
        pbeat(5, "1990년 3월 18일 새벽, 보스턴.| 경찰복을 입은 두 남자가| 미술관 문을 두드립니다.",
              {"shot": "door"}, mus="setup", cue={"cops": "경찰복을", "knock": "두드립니다"}, amb=("street", 0.14)),
        pbeat(4, "*신고가 들어왔다*는 말에| 경비원은 문을 열어 줬고,| 곧바로 수갑이 채워졌습니다.",
              {"shot": "guard"}, hook=True, hook_cue="cuff", cue={"open": "문을", "cuff": "수갑이"},
              sfx=[{"cue": "cuff", "type": "clang", "gain": 0.45}]),
        pbeat(4, "경비원 두 명은 지하실에 묶인 채| 아침까지 발견되지 않았죠.", {"shot": "basement", "cut": "dip"},
              mus="build1", cue={"tied": "묶인"}, amb=("room", 0.2)),
        pbeat(6, "도둑들은 렘브란트의 유일한 바다 그림,| *갈릴리 바다의 폭풍*을| 칼로 액자에서 오려 냈습니다.",
              {"shot": "cut"}, hook=True, hook_cue="knife", cue={"sea": "바다", "knife": "칼로"}),
        pbeat(5, f"세상에 40점도 안 남은| 페르메이르의 *합주*까지,| 모두 *{works}점*.",
              {"shot": "concert"}, cue={"vermeer": "페르메이르의", "n": f"{works}점"}),
        pbeat(5, f"현상금은 무려 *1,000만 달러*.| 그런데 {years}년 동안| ~단 한 점도~ 돌아오지 않았습니다.",
              {"shot": "reward"}, hook=True, hook_cue="money", mus="build2", mus_extra=[("drop", "money")],
              cue={"money": "1,000만", "zero": "단"}),
        pbeat(5, "설립자 가드너는 유언으로| 전시를 바꾸지 말라고 했고,| 그래서 *빈 액자*만 남았죠.",
              {"shot": "will"}, cue={"will": "유언으로", "frames": "빈"}),
        pbeat(5, f"사라진 {works}점이 어디 있는지는| 지금도 *아무도* 모릅니다.",
              {"shot": "ending"}, mus="outro", cue={"end": "아무도"}),
    ]
    assert reward == 10_000_000
    desc = f"""1990년 3월 18일 새벽, 경찰복을 입은 두 남자가 보스턴 이자벨라 스튜어트 가드너 미술관에 들어가 {minutes}분 만에
작품 {works}점을 가져갔습니다. 렘브란트의 유일한 바다 그림 '갈릴리 바다의 폭풍', 페르메이르의 '합주'를 포함해 지금 가치는 5억 달러가 넘는다고 알려져 있습니다.
미술관은 2017년 현상금을 1,000만 달러로 올렸지만 {years}년째 한 점도 돌아오지 않았고, 빈 액자는 지금도 전시실에 걸려 있습니다.

자료: 이자벨라 스튜어트 가드너 미술관 'Theft' 안내 · FBI 보스턴 지부 · AP(2017·2026) · 그림 이미지 = 위키미디어 공용(퍼블릭 도메인 원작 사진)
3D 전시실·건물·인물은 기록을 바탕으로 다시 짠 재구성 화면입니다.
#가드너미술관 #미제사건 #명화도난 #렘브란트 #페르메이르 #3D"""
    return _ep("gardner", ["*5억 달러* 그림이 사라진 81분", f"{years}년째 빈 액자만 걸려 있다"],
               f"81분 만에 5억 달러어치 그림이 사라졌다, {years}년째 빈 액자만 걸린 미술관", desc, beats,
               tex={"storm": f"{TEX}/storm.jpg", "concert": f"{TEX}/concert.jpg"})


# ================================================================ 3. 메리 셀레스트 — 2.5D 그림 입체화 + 3D 바다
def celeste() -> dict:
    people, barrels, empty, months = 10, 1_701, 9, 6
    assert people == 7 + 3                                          # 선원 7 + 선장·아내·두 살 딸
    beats = [
        pbeat(5, "1872년 대서양 한가운데서| 사람이 ~한 명도~ 없는 배가| 발견됐습니다.",
              {"shot": "drift"}, hook=True, mus="hook", cue={"none": "명도", "found": "발견됐습니다"}, amb=("sea", 0.24)),
        pbeat(4, f"식량은 *{months}개월 치*, 물도 넉넉했고| 배는 멀쩡히 떠 있었죠.", {"shot": "food"}, cue={"food": f"{months}개월"}),
        pbeat(5, "이 배의 이름은 *메리 셀레스트*.| 뉴욕에서 이탈리아 제노바로| 술을 싣고 가던 배였습니다.",
              {"shot": "route"}, mus="setup", cue={"ny": "뉴욕에서", "ge": "제노바로"}),
        pbeat(4, f"타고 있던 사람은 {people}명.| 선장과 아내, 그리고| *두 살 딸*까지요.",
              {"shot": "crew"}, hook=True, hook_cue="ten", cue={"ten": f"{people}명", "girl": "두"}, amb=("sea", 0.2)),
        pbeat(4, "그런데 발견됐을 땐| 구명보트 한 척만| ~사라져~ 있었습니다.", {"shot": "boat"}, hook=True, hook_cue="gone",
              cue={"gone": "사라져"}),
        pbeat(5, f"배에 실린 술통은 *{barrels:,}개*.| 그중 딱 *{empty}개*가| 비어 있었죠.",
              {"shot": "barrels", "cut": "dip"}, mus="build1", cue={"all": f"{barrels:,}개", "nine": f"{empty}개가"}, amb=("room", 0.16)),
        pbeat(4, f"그 {empty}개만 *붉은 참나무*로 만든 통,| 술이 새기 쉬운 나무였습니다.", {"shot": "oak"}, cue={"red": "붉은"}),
        pbeat(6, "새어 나온 술 냄새에 폭발할까 겁이 나| 보트로 잠깐 피했다가| 밧줄이 끊어졌다는 *추측*이 나오는 이유죠.",
              {"shot": "theory"}, hook=True, hook_cue="snap", mus="build2", mus_extra=[("drop", "snap")],
              cue={"fear": "폭발할까", "snap": "밧줄이"}, amb=("sea", 0.24)),
        pbeat(5, f"하지만 {people}명은 끝내 돌아오지 않았고,| 그날 무슨 일이 있었는지는| 지금도 *아무도* 모릅니다.",
              {"shot": "ending"}, mus="outro", cue={"end": "아무도"}),
    ]
    desc = f"""1872년 12월, 영국 배 데이 그라티아호 선원들이 아조레스 제도 동쪽 대서양에서 사람이 한 명도 없는 채 떠 있는 메리 셀레스트호를 발견했습니다.
뉴욕에서 제노바로 가던 배에는 선장 벤저민 브리그스, 아내 세라, 두 살 딸 소피아와 선원 7명, 모두 {people}명이 타고 있었습니다.
식량은 약 {months}개월 치가 남아 있었고 구명보트 한 척만 없었습니다. 실려 있던 공업용 알코올 {barrels:,}통 가운데 {empty}통이 비어 있었는데,
이 {empty}통은 다른 통(흰 참나무)보다 잘 새는 붉은 참나무 통이었습니다. 새어 나온 알코올이 폭발할까 두려워 잠시 보트로 피했다는 설명은 유력한 '추측'일 뿐,
{people}명은 끝내 발견되지 않았습니다.

자료: 브리태니커 'Mary Celeste' · 스미스소니언 매거진 'Abandoned Ship: The Mary Celeste' · American Heritage · 1861년 그림 'Amazon'(이 배의 처음 이름, 퍼블릭 도메인)
3D 바다·배·창고는 기록을 바탕으로 다시 짠 재구성 화면입니다.
#메리셀레스트 #유령선 #미제사건 #바다미스터리 #3D"""
    return _ep("celeste", [f"선원 {people}명이 *사라진* 배", f"식량은 {months}개월 치 그대로였다"],
               f"선원 {people}명이 사라진 유령선, 식량 {months}개월 치와 술 {barrels:,}통은 그대로였다", desc, beats,
               tex={"ship": f"{TEX}/celeste.jpg"}, json={"world": "assets/geo/world.json"}, geo="world")


EPISODES = {"cooper": cooper, "gardner": gardner, "celeste": celeste}


# ================================================================ 언리얼 연결 (사용자 PC, RTX 3080)
# 흐름: export_cams(키) → output/m3d/unreal/<키>/<장면>.json (프레임마다 카메라, 언리얼 좌표 cm)
#      → 사용자 PC 언리얼에서 shorts/unreal/build_shot.py 가 같은 카메라로 시퀀스를 만들고 Movie Render Queue 로 1080×1000 PNG 렌더
#      → 그림을 web/assets/unreal/<키>/<장면>/0001.png… 에 두면 make() 가 그 장면만 three.js 대신 언리얼 그림을 바탕으로 씀
#        (카메라가 같으므로 이름표·숫자 쾅·자막 등 HUD 는 그대로 맞음)
UE_DIR = Path(__file__).parent / "web" / "assets" / "unreal"


def unreal_frames(key: str) -> dict:
    """web/assets/unreal/<키>/<장면>/0001.png … 가 있으면 {장면: {dir, n, fps}}."""
    out = {}
    root = UE_DIR / key
    for d in sorted(root.glob("*")) if root.exists() else []:
        frames = sorted(d.glob("[0-9][0-9][0-9][0-9].png")) or sorted(d.glob("[0-9][0-9][0-9][0-9].jpg"))
        if frames:
            out[d.name] = {"dir": f"assets/unreal/{key}/{d.name}", "n": len(frames), "fps": 30, "ext": frames[0].suffix[1:]}
    return out


def export_cams(key: str, out_dir: Path, shots: list[str] | None = None, fps: int = 30) -> list[str]:
    """장면마다 프레임별 카메라(언리얼 좌표)를 JSON 으로. 목소리 시각 그대로 (make 와 같은 순서로 시간표를 만듦)."""
    import json

    from playwright.sync_api import sync_playwright

    from .assets import ensure_fonts
    from .render import _open
    ep = EPISODES[key]()
    take = tighten(narrate(ep, out_dir / "voice" / key), min_gap=0.32, keep=0.22)
    data, _ = build(ep, take)
    if ep.get("geo"):
        from .assets import ensure_geo
        ensure_geo(ep["geo"])
    data.update(ep=key, tex=ep["tex"], json=ep.get("json", {}), bgseq={})
    ensure_fonts()
    res, cams = [], {}
    with sync_playwright() as p:
        browser, page, httpd, _meta, _err = _open(p, "m3d", data)
        try:
            for b in data["beats"]:
                name = b["vis"]["shot"]
                if shots and name not in shots:
                    continue
                n = int(round((b["t1"] - b["t0"]) * fps))
                cams[name] = {"episode": key, "shot": name, "fps": fps, "frames": n, "t0": b["t0"], "size": [1080, 1000],
                              "cues": b["vis"].get("at", {}), "cam": [page.evaluate("t => window.__m3dcam(t)", b["t0"] + k / fps) for k in range(n)]}
        finally:
            browser.close()
            httpd.shutdown()
    d = out_dir / "unreal" / key
    d.mkdir(parents=True, exist_ok=True)
    for name, c in cams.items():
        path = d / f"{name}.json"
        path.write_text(json.dumps(c, ensure_ascii=False), encoding="utf-8")
        res.append(str(path))
    return res


def make(key: str, out_dir: Path, voice: bool = True, preview: bool = False, times=None) -> dict:
    from .render import preview as _preview, render as _render
    ep = EPISODES[key]()
    out_dir.mkdir(parents=True, exist_ok=True)
    take = None
    if voice:
        take = narrate(ep, out_dir / "voice" / key)
        take = tighten(take, min_gap=0.32, keep=0.22)
    data, clips = build(ep, take)
    if ep.get("geo"):
        from .assets import ensure_geo
        ensure_geo(ep["geo"])
    data.update(ep=key, tex=ep["tex"], json=ep.get("json", {}))
    data["bgseq"] = unreal_frames(key)
    res = {"total": data["total"], "voice": bool(clips)}
    if preview:
        ts = times or [round(b["t0"] + min(1.8, (b["t1"] - b["t0"]) * 0.7), 2) for b in data["beats"]]
        res["png"] = _preview("m3d", data, ts, out_dir / "preview" / key)
        return res
    stem = ep["file"] + ("" if clips else "_novoice")
    mp4 = _render("m3d", data, out_dir / f"{stem}.mp4", mood="noir", voice=clips or None, crf=19, workers=ep.get("workers", 1))
    srt_beats = [{"t0": b["t0"] + (c[0] or 0), "t1": (b["caps"][k + 1][0] + b["t0"]) if k + 1 < len(b["caps"]) else b["t1"],
                  "cap": c[1]} for b in data["beats"] for k, c in enumerate(b["caps"])]
    (out_dir / f"{stem}.srt").write_text(srt({"beats": srt_beats}), encoding="utf-8")
    txt = out_dir / f"{ep['yt_title'].rstrip('.')}.txt"
    txt.write_text(ep["desc"].strip() + "\n", encoding="utf-8")
    res.update(mp4=mp4, srt=str(out_dir / f"{stem}.srt"), txt=str(txt))
    return res
