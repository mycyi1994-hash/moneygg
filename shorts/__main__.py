"""명령줄 진입점.

    python -m shorts news              # 오늘의 핫한 경제 뉴스 Top N
    python -m shorts brief 3           # 다이제스트 3번으로 제작 브리핑
    python -m shorts brief --topic "한국은행 금리 동결"   # 자유 주제로
    python -m shorts media <슬러그>     # 이미지/차트 수집
    python -m shorts voice <슬러그>     # 음성(TTS)+자막(SRT)
    python -m shorts package <슬러그>   # CapCut용 묶음 생성
    python -m shorts list              # 만든 프로젝트 목록
    python -m shorts timelapse 비트코인 --years 10 --seconds 60   # 가격 타임랩스 영상
    python -m shorts race race.csv --title "비트코인 vs 금"      # 자산 레이스 영상
    python -m shorts motion gdp                               # 고퀄리티 모션그래픽 영상
    python -m shorts lab fold                                 # 영어 Mystery Lab 1분 미스터리 (ElevenLabs 내레이션)
    python -m shorts receipt salary                           # '영수증' 경제 채널 쇼츠
    python -m shorts paper tulip                              # 한국어 종이 콜라주 해설 쇼츠 (Typecast 내레이션)
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .config import OUTPUT_DIR, load_config, load_pacing


def _cmd_news(args) -> int:
    from .news.digest import build_digest, save_digest
    cfg = load_config()
    stories = build_digest(cfg)
    if not stories:
        print("\n❌ 수집된 뉴스가 없습니다. 인터넷/네트워크 정책 또는 RSS 주소를 확인하세요.")
        return 1
    md_path, json_path = save_digest(stories)
    print("\n" + "=" * 60)
    print(md_path.read_text(encoding="utf-8"))
    print("=" * 60)
    print(f"\n✅ 저장됨:\n   {md_path}\n   {json_path}")
    print("\n다음 단계:  python -m shorts brief <번호>   (예: python -m shorts brief 1)")
    return 0


def _cmd_brief(args) -> int:
    from .news.digest import load_latest_digest
    from .script.brief import build_brief, save_brief
    cfg = load_config()
    target = args.seconds or int(cfg.get("channel", {}).get("target_seconds", 45))

    if args.topic:
        source = {"type": "topic", "topic": args.topic, "key_title": args.topic}
    else:
        if args.pick is None:
            print("사용법: python -m shorts brief <번호>  또는  --topic \"주제\"")
            return 2
        digest = load_latest_digest()
        if not digest:
            print("❌ 먼저 뉴스를 뽑으세요:  python -m shorts news")
            return 1
        stories = digest.get("stories", [])
        idx = args.pick - 1
        if idx < 0 or idx >= len(stories):
            print(f"❌ 1~{len(stories)} 사이 번호를 고르세요.")
            return 1
        source = stories[idx]
        source["type"] = "story"

    brief = build_brief(source, target)
    proj_dir = save_brief(brief)
    print(f"✅ 제작 브리핑 생성: {proj_dir/'brief.md'}")
    print(f"   슬러그: {brief['slug']}  ·  목표 {target}초 ≈ {brief['char_budget']}자")
    print("\n다음: brief.md 를 Claude Code/ChatGPT에 주고 대본을 받아 "
          f"{proj_dir/'script.md'} 에 저장하세요.")
    print(f"그다음:  python -m shorts media {brief['slug']}  등")
    return 0


def _resolve_project(slug: str) -> Path | None:
    proj = OUTPUT_DIR / "projects" / slug
    return proj if proj.exists() else None


def _cmd_media(args) -> int:
    from .media.charts import make_chart, resolve_ticker
    from .media.images import fetch_images
    cfg = load_config()
    proj = _resolve_project(args.slug)
    if not proj:
        print(f"❌ 프로젝트를 찾을 수 없습니다: {args.slug}  (python -m shorts list)")
        return 1
    media_dir = proj / "media"

    # 이미지 키워드: 인자 우선, 없으면 기본 경제 키워드
    keywords = args.keywords or ["stock market", "korean won", "economy chart", "trading"]
    print("이미지 수집 중…")
    imgs = fetch_images(keywords, media_dir, cfg)
    print(f"   → 이미지 {len(imgs)}장")

    # 차트: --chart 로 지정한 종목들
    charts = []
    for name in (args.chart or []):
        p = make_chart(name, media_dir, label=name)
        if p:
            charts.append(p)
    if charts:
        print(f"   → 차트 {len(charts)}개")
    print(f"✅ 저장 위치: {media_dir}")
    return 0


def _cmd_voice(args) -> int:
    from .tts.narrate import narrate
    cfg = load_config()
    proj = _resolve_project(args.slug)
    if not proj:
        print(f"❌ 프로젝트를 찾을 수 없습니다: {args.slug}")
        return 1
    try:
        res = narrate(proj, cfg)
    except (FileNotFoundError, ValueError) as e:
        print(f"❌ {e}")
        return 1
    print(f"✅ 자막: {res['srt']}  (자막 {res['caption_count']}줄)")
    if res.get("audio"):
        print(f"✅ 음성: {res['audio']}")
    return 0


def _cmd_package(args) -> int:
    from .capcut.package import build_package
    cfg = load_config()
    proj = _resolve_project(args.slug)
    if not proj:
        print(f"❌ 프로젝트를 찾을 수 없습니다: {args.slug}")
        return 1
    bundle = build_package(proj, cfg)
    print(f"✅ CapCut 묶음 생성: {bundle}")
    print(f"   → {bundle/'세팅안내.md'} 를 열어 그대로 따라 하세요.")
    return 0


def _cmd_timelapse(args) -> int:
    from .media.timelapse import make_timelapse
    from .util import slugify
    title = args.title or f"{args.name}을 {args.years}년 전에 샀으면?"
    slug = slugify(title)
    out = OUTPUT_DIR / "projects" / slug / "timelapse.mp4"
    print(f"타임랩스 영상 생성 중… ({args.name}, {args.seconds}초)")
    path = make_timelapse(args.name, out, years=args.years, seconds=args.seconds,
                          title=title, invest=args.invest, currency=args.currency,
                          csv=args.csv, start=args.start, dca=args.dca,
                          music=not args.no_music)
    if not path:
        return 1
    print(f"✅ 영상 완성: {path}")
    return 0


def _cmd_race(args) -> int:
    from .media.timelapse import make_race
    from .util import slugify
    title = args.title or "자산 수익 레이스"
    out = OUTPUT_DIR / "projects" / slugify(title) / "timelapse.mp4"
    print(f"레이스 영상 생성 중… ({args.csv})")
    path = make_race(Path(args.csv), out, title=args.title or "", invest=args.invest,
                     seconds=args.seconds, note=args.note or "", music=not args.no_music)
    if not path:
        return 1
    print(f"✅ 영상 완성: {path}")
    return 0


def _cmd_motion(args) -> int:
    from .motion.presets import PRESETS
    if args.list or not args.names:
        print("만들 수 있는 모션 영상:")
        for key, (desc, _) in PRESETS.items():
            print(f"  · {key:10s} {desc}")
        print("\n예)  python -m shorts motion gdp      (여러 개: python -m shorts motion gdp fx oil)")
        return 0
    from .motion.render import render
    ok = 0
    for name in args.names:
        if name not in PRESETS:
            print(f"❌ 없는 영상 이름: {name}  (python -m shorts motion --list)")
            continue
        desc, build = PRESETS[name]
        print(f"🎬 {desc} 만드는 중…")
        try:
            scene, data, mood = build()
        except Exception as e:  # noqa: BLE001
            print(f"❌ 데이터 준비 실패: {e}")
            continue
        out = OUTPUT_DIR / "motion" / f"{name}.mp4"
        path = render(scene, data, out, mood=mood, music=not args.no_music)
        if path:
            ok += 1
            print(f"✅ 완성: {path}")
    return 0 if ok else 1


def _cmd_receipt(args) -> int:
    from .motion.receipt import EPISODES, make
    if args.list or not args.names:
        print("영수증 채널 영상:", ", ".join(EPISODES))
        print("\n예)  python -m shorts receipt salary   (검수 PNG: --preview)")
        return 0
    ok = 0
    for name in args.names:
        if name not in EPISODES:
            print(f"❌ 없는 영상: {name}")
            continue
        print(f"🧾 영수증 '{name}' 만드는 중…")
        res = make(name, OUTPUT_DIR / "receipt", preview=args.preview)
        if res.get("png"):
            print(f"✅ 미리보기 {len(res['png'])}장: {Path(res['png'][0]).parent}")
            ok += 1
        elif res.get("mp4"):
            print(f"✅ 완성 ({res['total']:.1f}초): {res['mp4']}\n   자막: {res['srt']}\n   설명란: {res['txt']}")
            ok += 1
    return 0 if ok else 1


def _cmd_lab(args) -> int:
    from .motion.lab import EPISODES, make
    if args.list or not args.names:
        print("Mystery Lab 에피소드:", ", ".join(EPISODES))
        print("\n예)  python -m shorts lab fold   (음악만: --no-voice, 검수 PNG: --preview)")
        return 0
    voice = not args.no_voice
    if voice:
        from .tts.eleven import api_key
        if not api_key():
            print("❌ ElevenLabs 키가 없습니다. 환경 변수 ELEVENLABS_API_KEY 를 설정하거나 --no-voice 로 만드세요.")
            return 1
    ok = 0
    for name in args.names:
        if name not in EPISODES:
            print(f"❌ 없는 에피소드: {name}")
            continue
        print(f"🎬 Mystery Lab '{name}' 만드는 중…")
        res = make(name, OUTPUT_DIR / "lab", voice=voice, preview=args.preview)
        if res.get("png"):
            print(f"✅ 미리보기 {len(res['png'])}장: {Path(res['png'][0]).parent}")
            ok += 1
        elif res.get("mp4"):
            print(f"✅ 완성 ({res['total']:.1f}초): {res['mp4']}\n   자막: {res['srt']}\n   설명란: {res['txt']}")
            ok += 1
    return 0 if ok else 1


def _cmd_paper(args) -> int:
    from .motion.paper import episodes, make
    EPISODES = episodes()
    if args.list or not args.names:
        print("종이 콜라주 해설 쇼츠:", ", ".join(EPISODES))
        print("\n예)  python -m shorts paper tulip   (음악만: --no-voice, 검수 PNG: --preview)")
        return 0
    if args.check:                             # 8.5 대본·썸네일 검사만 (목소리·렌더 없이, 몇 초)
        from .motion.paper import script_check
        bad = 0
        for n in args.names:
            if n not in EPISODES:
                print(f"❌ 없는 에피소드: {n}")
                bad += 1
                continue
            bad += bool(script_check(EPISODES[n](), strict=False)["problems"])
        return 1 if bad else 0
    if args.shots:                             # 샷 표만 (목소리·렌더 없이): 컷 길이·몰아치기·붙들기·롱테이크·넘김 소리
        from .motion.paper import shot_table
        for n in args.names:
            if n in EPISODES:
                print(f"🎞  샷 표: {n} (길이는 음절 수로 어림)")
                shot_table(EPISODES[n]())
            else:
                print(f"❌ 없는 에피소드: {n}")
        return 0
    if args.thumb:                             # 썸네일만 (<유튜브 제목>.jpg)
        from .motion.eps import load_thumbs
        from .motion.paper_thumb import SPECS, make_thumbs
        names = [n for n in args.names if n in SPECS or n in load_thumbs()]
        for n in set(args.names) - set(names):
            print(f"❌ 썸네일 설정이 없는 에피소드: {n}")
        for path in make_thumbs(names, OUTPUT_DIR / "paper"):
            print(f"✅ 썸네일: {path}")
        return 0 if names else 1
    from .tts.typecast import TypecastError
    voice = not args.no_voice
    ok = 0
    for name in args.names:
        if name not in EPISODES:
            print(f"❌ 없는 에피소드: {name}")
            continue
        print(f"🎬 종이 콜라주 '{name}' 만드는 중…")
        try:                                   # 이미 만든 목소리는 저장해 둔 걸 쓰므로 키가 없어도 다시 만들 수 있음
            res = make(name, OUTPUT_DIR / "paper", voice=voice, preview=args.preview, qa=not args.no_qa,
                       redo=args.redo, src=args.src, resound=args.resound)
        except TypecastError as e:
            print(f"❌ {e}. 환경 변수 TYPECAST_API_KEY 를 설정하거나 --no-voice 로 만드세요.")
            continue
        if res.get("png"):
            print(f"✅ 미리보기 {len(res['png'])}장: {Path(res['png'][0]).parent}")
            ok += 1
        elif res.get("redo") or res.get("resound"):
            print(f"✅ 부분 다시 그리기 {', '.join(f'{a:.1f}~{b:.1f}초' for a, b in res['redo']) or '없음'}: {res['mp4']} (소리는 {'새로 섞어 끼움' if res.get('resound') else '원본 그대로'})")
            ok += 1
        elif res.get("mp4"):
            print(f"✅ 완성 ({res['total']:.1f}초): {res['mp4']}\n   자막: {res['srt']}\n   설명란: {res['txt']}")
            ok += 1
    return 0 if ok else 1


def _cmd_m3d(args) -> int:
    from .motion.m3d import EPISODES, make
    if args.list or not args.names:
        print("3D 미제사건 쇼츠:", ", ".join(EPISODES))
        return 0
    ok = 0
    for name in args.names:
        if name not in EPISODES:
            print(f"❌ 없는 에피소드: {name}")
            continue
        print(f"🎬 3D 미제사건 '{name}' 만드는 중…")
        res = make(name, OUTPUT_DIR / "m3d", voice=not args.no_voice, preview=args.preview)
        if res.get("png"):
            print(f"✅ 미리보기 {len(res['png'])}장: {Path(res['png'][0]).parent}")
        elif res.get("mp4"):
            print(f"✅ 완성 ({res['total']:.1f}초): {res['mp4']}\n   설명란: {res['txt']}")
        ok += 1
    return 0 if ok else 1


def _cmd_list(args) -> int:
    proj_dir = OUTPUT_DIR / "projects"
    if not proj_dir.exists() or not any(proj_dir.iterdir()):
        print("아직 만든 프로젝트가 없습니다.  python -m shorts news → brief 로 시작하세요.")
        return 0
    print("프로젝트 목록:")
    for p in sorted(proj_dir.iterdir()):
        if p.is_dir():
            has_script = (p / "script.md").exists()
            print(f"  · {p.name}" + ("  (대본 있음)" if has_script else "  (대본 대기)"))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="shorts", description="경제 뉴스 쇼츠 자동화")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("news", help="오늘의 핫한 경제 뉴스 Top N")

    p_brief = sub.add_parser("brief", help="뉴스 번호/주제로 제작 브리핑 생성")
    p_brief.add_argument("pick", nargs="?", type=int, help="다이제스트 번호")
    p_brief.add_argument("--topic", help="자유 주제")
    p_brief.add_argument("--seconds", type=int, help="영상 길이(초). 기본 config 값")

    p_media = sub.add_parser("media", help="이미지/차트 수집")
    p_media.add_argument("slug")
    p_media.add_argument("--keywords", nargs="*", help="이미지 검색어(영어 권장)")
    p_media.add_argument("--chart", nargs="*", help="차트 종목 (예: 코스피 환율 비트코인)")

    p_voice = sub.add_parser("voice", help="음성(TTS)+자막(SRT) 생성")
    p_voice.add_argument("slug")

    p_pkg = sub.add_parser("package", help="CapCut용 묶음 생성")
    p_pkg.add_argument("slug")

    sub.add_parser("list", help="프로젝트 목록")

    p_tl = sub.add_parser("timelapse", help="N년 전부터 오늘까지 가격 타임랩스 영상(MP4)")
    p_tl.add_argument("name", help="종목 (예: 비트코인, 나스닥, 삼성전자)")
    p_tl.add_argument("--years", type=int, default=10)
    p_tl.add_argument("--seconds", type=int, default=60)
    p_tl.add_argument("--title", help="영상 상단 제목")
    p_tl.add_argument("--invest", type=float, default=1_000_000, help="가정 투자금(기본 100만원)")
    p_tl.add_argument("--currency", default="KRW", help="KRW(원화 환산) 또는 USD")
    p_tl.add_argument("--csv", help="시세 파일(date,price 원화) — 인터넷 대신 사용")
    p_tl.add_argument("--start", help="이 날짜(YYYY-MM-DD)에 투자금을 넣은 '고점매수' 포맷")
    p_tl.add_argument("--dca", type=float, help="매달 이 금액씩 사는 '적립식' 포맷")
    p_tl.add_argument("--no-music", action="store_true", help="BGM 없이")

    p_mo = sub.add_parser("motion", help="고퀄리티 모션그래픽 영상 (GDP 레이스·환율·1조원 등)")
    p_mo.add_argument("names", nargs="*", help="영상 이름 (목록: --list)")
    p_mo.add_argument("--list", action="store_true")
    p_mo.add_argument("--no-music", action="store_true")

    p_lab = sub.add_parser("lab", help="영어 Mystery Lab 1분 미스터리 영상 (ElevenLabs 내레이션)")
    p_lab.add_argument("names", nargs="*", help="에피소드 이름 (예: fold)")
    p_lab.add_argument("--list", action="store_true")
    p_lab.add_argument("--no-voice", action="store_true", help="내레이션 없이 음악+효과음만")
    p_lab.add_argument("--preview", action="store_true", help="검수용 PNG 만 뽑기")

    p_rc = sub.add_parser("receipt", help="'영수증' 경제 채널 쇼츠 (영수증 프린터 스타일)")
    p_rc.add_argument("names", nargs="*", help="영상 이름 (예: salary)")
    p_rc.add_argument("--list", action="store_true")
    p_rc.add_argument("--preview", action="store_true", help="검수용 PNG 만 뽑기")
    p_pa = sub.add_parser("paper", help="한국어 종이 콜라주 해설 쇼츠 (Typecast 내레이션, 1분 20초~3분)")
    p_pa.add_argument("names", nargs="*", help="에피소드 이름 (예: tulip)")
    p_pa.add_argument("--list", action="store_true")
    p_pa.add_argument("--no-voice", action="store_true", help="내레이션 없이 음악+효과음만")
    p_pa.add_argument("--preview", action="store_true", help="검수용 PNG 만 뽑기")
    p_pa.add_argument("--thumb", action="store_true", help="썸네일 JPG 만 만들기 (<유튜브 제목>.jpg)")
    p_pa.add_argument("--no-qa", action="store_true", help="렌더 전 화면 검사(빈 화면·작은 그림) 건너뛰기")
    p_pa.add_argument("--check", action="store_true", help="8.5 대본·썸네일 검사만 (목소리·렌더 없이)")
    p_pa.add_argument("--shots", action="store_true", help="샷 표만 (컷 길이·몰아치기·붙들기·롱테이크·넘김 소리, 목소리·렌더 없이)")
    p_pa.add_argument("--redo", help="완성 영상의 이 구간만 다시 그려 끼움 (예: 3:10-3:25,7:02-7:10 → <파일>_redo.mp4, 소리는 원본)")
    p_pa.add_argument("--resound", action="store_true", help="완성 영상의 그림은 두고 소리만 지금 설정으로 다시 섞어 끼움 (--redo 와 함께 쓸 수 있음, 자막·설명란도 새로 씀)")
    p_pa.add_argument("--src", help="--redo 의 원본 완성 영상 (기본 output/paper/<파일>.mp4)")

    p_m3 = sub.add_parser("m3d", help="3D 미제사건 쇼츠 (three.js 3D 장면 + Typecast 내레이션, 약 40초)")
    p_m3.add_argument("names", nargs="*", help="에피소드 이름 (cooper·gardner·celeste)")
    p_m3.add_argument("--list", action="store_true")
    p_m3.add_argument("--no-voice", action="store_true")
    p_m3.add_argument("--preview", action="store_true", help="검수용 PNG 만 뽑기")

    p_race = sub.add_parser("race", help="여러 자산 수익 레이스 영상 (비트코인 vs 금 vs …)")
    p_race.add_argument("csv", help="date + 자산별 원화가격 열들 (첫 열이 주인공)")
    p_race.add_argument("--title")
    p_race.add_argument("--invest", type=float, default=1_000_000)
    p_race.add_argument("--seconds", type=int, default=60)
    p_race.add_argument("--note", help="부제 끝 문구 (예: 원화 기준 · 월평균)")
    p_race.add_argument("--no-music", action="store_true")

    args = parser.parse_args(argv)
    if not args.cmd:
        parser.print_help()
        return 0

    dispatch = {
        "news": _cmd_news, "brief": _cmd_brief, "media": _cmd_media,
        "voice": _cmd_voice, "package": _cmd_package, "list": _cmd_list,
        "timelapse": _cmd_timelapse, "race": _cmd_race, "motion": _cmd_motion, "lab": _cmd_lab,
        "receipt": _cmd_receipt,
        "paper": _cmd_paper, "m3d": _cmd_m3d,
    }
    return dispatch[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
