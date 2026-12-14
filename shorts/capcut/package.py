"""CapCut용 최종 묶음 생성.

⭐ 설계 원칙(중요):
  CapCut '초안 파일(draft)'을 코드로 직접 만드는 건 CapCut 버전이 올라가면
  깨질 수 있어(특히 6.0+ 암호화 이슈) 초보자에게 '주력'으로 삼기엔 위험합니다.
  그래서 '항상 되는' 버전-무관 묶음을 1순위로 만듭니다:

      _CapCut_묶음/
        captions.srt      ← CapCut에서 [자막 → 로컬 자막 가져오기] 로 불러오면 끝
        media/            ← 이미지/차트 (드래그해서 넣기)
        audio.mp3         ← (있으면) 나레이션
        spec.json         ← 편집 순서/타이밍/강조 정보(기계용)
        세팅안내.md        ← 사람이 읽는 '이대로 따라 하기' 안내

  (선택) capcut-cli 가 설치돼 있고 config에서 켜면 초안 프로젝트까지 시도합니다.
  실패해도 위 묶음은 그대로 남습니다.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

from ..tts.srt import parse_script, total_estimated_seconds


def build_package(project_dir: Path, cfg: dict) -> Path:
    bundle = project_dir / "_CapCut_묶음"
    media_out = bundle / "media"
    media_out.mkdir(parents=True, exist_ok=True)

    # 1) 자막 복사
    srt_src = project_dir / "captions.srt"
    if srt_src.exists():
        shutil.copy(srt_src, bundle / "captions.srt")

    # 2) 오디오 복사
    audio_src = project_dir / "audio.mp3"
    if audio_src.exists():
        shutil.copy(audio_src, bundle / "audio.mp3")

    # 3) 미디어(이미지/차트) 모으기
    media_dir = project_dir / "media"
    copied_media: list[str] = []
    if media_dir.exists():
        for f in sorted(media_dir.iterdir()):
            if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".mp4", ".gif", ".webp"):
                shutil.copy(f, media_out / f.name)
                copied_media.append(f.name)

    # 4) spec.json (편집 순서/타이밍/강조)
    spec = _build_spec(project_dir, cfg, copied_media)
    (bundle / "spec.json").write_text(
        json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")

    # 5) 사람이 읽는 안내
    (bundle / "세팅안내.md").write_text(_render_guide(spec, copied_media), encoding="utf-8")

    # 6) (선택) capcut-cli 초안 시도
    cap_cfg = cfg.get("capcut", {})
    if cap_cfg.get("try_capcut_cli"):
        _try_capcut_cli(bundle, spec, cap_cfg)

    return bundle


def _build_spec(project_dir: Path, cfg: dict, media: list[str]) -> dict:
    script_path = project_dir / "script.md"
    captions = parse_script(script_path.read_text(encoding="utf-8")) if script_path.exists() else []
    cps = float(cfg.get("tts", {}).get("chars_per_second", 5.0))
    proj_meta = {}
    pj = project_dir / "project.json"
    if pj.exists():
        proj_meta = json.loads(pj.read_text(encoding="utf-8"))

    return {
        "title": proj_meta.get("title", project_dir.name),
        "target_seconds": proj_meta.get("target_seconds"),
        "estimated_seconds": round(total_estimated_seconds(captions, cps), 1),
        "aspect_ratio": "9:16",
        "media": media,
        "captions": [
            {"index": i + 1, "text": c.text, "beat": c.beat, "emphasis": c.emphasis}
            for i, c in enumerate(captions)
        ],
        "notes": "emphasis=true 자막은 화면에서 크게/강조색으로. beat=HOOK 구간은 자막 크게.",
    }


def _render_guide(spec: dict, media: list[str]) -> str:
    n_caps = len(spec["captions"])
    emph = [c["text"] for c in spec["captions"] if c["emphasis"]]
    media_list = "\n".join(f"  - {m}" for m in media) if media else "  (이미지 없음 — 직접 넣기)"
    emph_list = "\n".join(f"  - {t}" for t in emph) if emph else "  (강조 표시 없음)"
    return f"""# CapCut 세팅 안내 — {spec['title']}

예상 길이: 약 **{spec['estimated_seconds']}초** (목표 {spec['target_seconds']}초) · 비율 **9:16**

## 이대로 따라 하세요 (CapCut 데스크톱/웹)
1. CapCut 새 프로젝트 → 비율 **9:16** 선택.
2. 이 폴더의 `media/` 이미지를 타임라인에 순서대로 올림:
{media_list}
3. (오디오가 있으면) `audio.mp3` 를 올려 목소리 트랙으로.
4. **자막**: 상단 메뉴 `자막(캡션) → 로컬 자막 가져오기` 에서 이 폴더의
   `captions.srt` 를 선택하면 한글 자막이 타이밍까지 한 번에 들어갑니다.
   - ⚠ 자막 SRT 가져오기는 **데스크톱/웹**에서만 됩니다(모바일 앱 X).
5. 아래 '강조 자막'은 폰트 크게 + 색으로 눈에 띄게:
{emph_list}
6. 여기까지가 자동 세팅입니다. 이제 당신이 GIF 짤·전환효과·BGM·훅 애니메이션을
   얹어 마무리하면 됩니다. 🎉

## 참고
- `captions.srt` 를 불러온 뒤 각 자막을 살짝 밀고 당겨 타이밍을 맞추세요
  (음성 TTS를 켜면 타이밍이 정확해집니다).
- `spec.json` 은 편집 순서/강조 정보를 담은 파일입니다(자동화용).
"""


def _try_capcut_cli(bundle: Path, spec: dict, cap_cfg: dict) -> None:
    """capcut-cli 가 있으면 초안 생성 시도. 없거나 실패해도 조용히 넘어감."""
    if shutil.which("capcut") is None:
        print("ℹ  capcut-cli 가 설치돼 있지 않아 초안 자동생성은 건너뜁니다. "
              "(묶음은 이미 만들어졌습니다. 설치: npm install -g capcut-cli)")
        return
    draft_dir = cap_cfg.get("draft_dir", "")
    try:
        srt = bundle / "captions.srt"
        name = spec["title"][:30]
        cmd = ["capcut", "quickstart", name]
        media_files = list((bundle / "media").glob("*"))
        for m in media_files[:1]:
            cmd += ["--image", str(m)]
        if srt.exists():
            cmd += ["--srt", str(srt)]
        if draft_dir:
            cmd += ["--out", draft_dir]
        print(f"→ capcut-cli 실행: {' '.join(cmd)}")
        subprocess.run(cmd, check=True, timeout=120)
        print("✅ capcut-cli 초안 생성 시도 완료. CapCut을 재시작하면 초안 목록에 보입니다.")
    except Exception as e:  # noqa: BLE001
        print(f"⚠  capcut-cli 초안 생성 실패({type(e).__name__}). "
              "묶음(SRT+미디어)은 정상 생성됐으니 그걸로 진행하세요.")
