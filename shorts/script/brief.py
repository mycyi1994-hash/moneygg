"""'제작 브리핑'을 만든다.

브리핑 = 대본을 쓰기 위한 모든 재료를 한 파일에 모은 것:
  - 뉴스 사실/출처
  - 내 말투 가이드 + 내 실제 대본 예시(few-shot)
  - 훅 유형, 구조 골격
  - 목표 길이 → 글자수 예산
  - 그대로 쓰면 되는 '대본 생성 프롬프트'

이 브리핑을 Claude Code(또는 ChatGPT)에게 주면 내 톤으로 대본을 써줍니다.
즉, 여기서는 '대본을 쓰기 좋은 상태로 세팅'까지 하고, 실제 집필은 AI가 대화로 합니다.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import yaml

from ..config import (OUTPUT_DIR, load_examples, load_hook_bank, load_pacing,
                      load_structure, load_style_guide)
from ..util import slugify


def char_budget(target_seconds: int, pacing: dict) -> int:
    cps = float(pacing.get("chars_per_second", {}).get("default", 5.0))
    return int(round(target_seconds * cps))


def _facts_block(source: dict) -> str:
    """뉴스 스토리 dict 또는 자유 주제에서 사실 블록 생성."""
    if source.get("type") == "topic":
        return f"자유 주제: {source['topic']}\n(추가 사실은 대본 작성 시 조사해서 채우세요.)"
    lines = [f"제목: {source.get('key_title', '')}",
             f"다룬 언론사: {', '.join(source.get('sources', []))}"]
    arts = source.get("articles", [])
    if arts:
        lines.append("관련 기사:")
        for a in arts[:6]:
            lines.append(f"  - [{a.get('source','')}] {a.get('title','')}  {a.get('link','')}")
            if a.get("summary"):
                lines.append(f"    · {a['summary']}")
    return "\n".join(lines)


def build_brief(source: dict, target_seconds: int) -> dict:
    """브리핑에 필요한 모든 조각을 모아 dict 로."""
    style = load_style_guide()
    examples = load_examples()
    hooks = load_hook_bank()
    structure = load_structure()
    pacing = load_pacing()

    budget = char_budget(target_seconds, pacing)
    title = source.get("key_title") or source.get("topic") or "무제"

    return {
        "title": title,
        "slug": slugify(title),
        "target_seconds": target_seconds,
        "char_budget": budget,
        "facts": _facts_block(source),
        "style_guide": style,
        "examples": examples,
        "hooks": hooks,
        "structure": structure,
        "created_at": datetime.now().isoformat(),
        "source": source,
    }


def render_brief_md(brief: dict) -> str:
    style_yaml = yaml.safe_dump(brief["style_guide"], allow_unicode=True, sort_keys=False)
    hooks_yaml = yaml.safe_dump(brief["hooks"], allow_unicode=True, sort_keys=False)

    ex_blocks = []
    for i, (fname, content) in enumerate(brief["examples"], 1):
        ex_blocks.append(f"### 예시 {i} — {fname}\n```\n{content.strip()}\n```")
    examples_md = "\n\n".join(ex_blocks) if ex_blocks else \
        "_(config/examples 에 내 대본이 아직 없습니다. 넣으면 말투가 훨씬 정확해집니다.)_"

    beats = brief["structure"].get("beats", [])
    beat_lines = []
    for b in beats:
        chars = int(brief["char_budget"] * float(b.get("char_ratio", 0)))
        beat_lines.append(f"- **{b['name']}** (~{chars}자): {b['goal']}")
    beats_md = "\n".join(beat_lines)

    sec = brief["target_seconds"]
    budget = brief["char_budget"]

    return f"""# 🎬 제작 브리핑 — {brief['title']}

- 목표 길이: **{sec}초**
- 글자 예산(공백 제외): **약 {budget}자 (±10%)**
- 생성: {brief['created_at']}

---

## 1) 뉴스 사실 / 출처
```
{brief['facts']}
```

## 2) 구조 골격 (이 순서·분량으로)
{beats_md}

## 3) 검증된 훅 유형 (구조만 참고, 문구 복사 금지)
```yaml
{hooks_yaml}```

## 4) 내 말투 가이드 (반드시 준수)
```yaml
{style_yaml}```

## 5) 내 실제 대본 예시 (톤/리듬의 기준)
{examples_md}

---

## 6) ✅ 대본 생성 프롬프트 (이 아래를 Claude Code / ChatGPT 에 그대로 주세요)

> 당신은 위 말투 가이드와 예시 대본의 **말투·리듬·구조를 그대로 복제**해
> 새 주제로 유튜브 쇼츠 대본을 쓰는 전속 작가입니다.
> 규칙:
> 1. 인사("안녕하세요") 금지. 훅은 0~2초, 숫자/손해/역발상 단문 1개.
> 2. 존댓말(해요체) 기본, 훅·결정타만 반말 단문.
> 3. banned_tells 표현이 하나라도 들어가면 실패.
> 4. 사실은 위 '뉴스 사실'에 있는 것만. 모르면 지어내지 말 것.
> 5. 목표 {sec}초 = 공백 제외 **약 {budget}자 (±10%)**. 다 쓰고 스스로 글자수를 세서 맞출 것.
>
> 출력 순서:
> 1. 훅 후보 3개(서로 다른 유형), 그중 best 1개 표시
> 2. 최종 대본 — 비트별 `[HOOK] [CONTEXT] [PAYOFF] [CTA]` 태그.
>    화면에 크게 넣을 숫자/결론은 문장 안에 `[강조: ...]` 로 표시
> 3. 메타: `{{예상 글자수(공백제외), 예상 초, 훅 유형, 말투 자기점검 1줄}}`

완성 대본은 이 폴더의 `script.md` 로 저장하세요. 그다음:
- 이미지/차트:  `python -m shorts media {brief['slug']}`
- 음성+자막:    `python -m shorts voice {brief['slug']}`
- CapCut 묶음:  `python -m shorts package {brief['slug']}`
"""


def save_brief(brief: dict) -> Path:
    proj_dir = OUTPUT_DIR / "projects" / brief["slug"]
    proj_dir.mkdir(parents=True, exist_ok=True)
    (proj_dir / "brief.md").write_text(render_brief_md(brief), encoding="utf-8")
    # 기계용 메타(다음 단계에서 참조)
    meta = {k: brief[k] for k in ("title", "slug", "target_seconds", "char_budget", "created_at")}
    meta["source"] = brief["source"]
    (proj_dir / "project.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    # 대본 자리(빈 파일) — 여기에 완성 대본을 붙여넣으면 됨
    script_path = proj_dir / "script.md"
    if not script_path.exists():
        script_path.write_text(
            "<!-- 여기에 완성된 대본을 붙여넣으세요. "
            "[HOOK]/[CONTEXT]/[PAYOFF]/[CTA] 태그와 [강조: ...] 표시 유지 -->\n",
            encoding="utf-8")
    return proj_dir
