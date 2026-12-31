---
name: new-episode
description: 경제 롱폼 새 편을 만든다 — 주제 문장을 정하고, 조사한 뒤, 줄거리 → 기승전결 나누기 → 기(후킹) → 승 → 전 → 결 → 전체 순서로 한 단계씩 사용자에게 보이며 대본을 쓰고, 연출·화면·목소리·렌더·화면 검수·쇼츠까지 이어 간다. "새 편 만들자", "다음 편", "4편" 같은 부탁에 쓴다.
---

# 새 편 만들기 (PD = 이 세션)

팀 구성·문서 형식·관문은 `docs/제작팀.md` 가 기준이다. 이 스킬은 PD 가 그 순서를 그대로 밟게 하는 손순서다.
PD 는 직접 조사·대본을 쓰지 않는다 — 역할에게 맡기고, 관문 결과로 통과·반려하고, 사용자에게 한국어로 짧게 보고한다.

## 1. 주제 (사용자가 정하는 것 ①)
1. 사용자가 주제를 말했으면 그 말 그대로가 **주제 문장**이다 — 넓히거나 한국·내 돈 쪽으로 옮기지 않는다. 말하지 않았으면 Agent `topic-scout` → 후보 3개를 AskUserQuestion 으로 고르게 한다.
2. `docs/편/<키>/00_주제.md`: `주제 문장:`(사용자 말 그대로) · `약칭: xx`(2~6자) · `목표: N분`(부자 가문 시리즈 10분 이하) 줄 + 시청자 질문·한국 몫·검색어·왜 지금. 커밋.

## 2. 기본 조사
이 스킬을 부른 것이 곧 워크플로 실행 승인이다. Workflow `name: "econ-plan"`, `args: {"key": "<키>", "short": "<약칭>", "step": "prep"}`.
끝나면 `python -m shorts.motion.plan_check <키> research` 를 직접 돌려 확인하고 커밋·푸시. `python -m shorts.motion.manifest <키> --fetch` 후 `--backup --write`.

## 3. 대본 (사용자가 정하는 것 ②)
Workflow `name: "script-room"` 을 **한 단계씩** 돌리고, 단계가 끝날 때마다 멈춰 사용자에게 보인다. 다음 단계를 미리 하지 않는다. 퀄리티가 속도보다 먼저다.
| `args` 의 step | 사용자에게 보일 것 |
| --- | --- |
| `step: "story"` | 줄거리 셋 전문을 1·2·3 으로 나란히 + 기둥 사실 확인 결과(틀림·못 찾음 먼저) + 총 파트장 추천 한 줄 → 고르게 함 |
| `step: "map", pick: 번호` | 네 파트 한 줄씩과 세 다리, 제목·썸네일 안. 책임자가 못 쓰겠다고 한 것(`cannot`)과 못 찾은 조사(`asks_left`)를 먼저 |
| `step: "gi"` | 후킹 세 안(1번을 씀)과 '기' 전문. 다른 후킹을 고르면 `pick` 에 번호를 넣어 다시 |
| `step: "seung"` · `step: "jeon"` · `step: "gyeol"` | 앞 파트 끝 두 문단 + 새 파트 전문을 이어서(다리가 보이게). 다리를 이은 방법 한 줄 |
| `step: "whole"` | `05c_원고.md` 파일 + 한 목소리 손질로 바뀐 문장(`changed`) · 손질 전후 숫자(`story.before`/`after`) · 사실 검증 결과 |

- **`passed: false` 면 통과라고 말하지 않는다.** 남은 것(`left`)을 먼저 말한다. `map_problem` 이 오면 문장으로 덮지 말고 사용자에게 말한 뒤 `map` 으로 돌아간다.
- 사용자가 고쳐 달라고 하면 그 말을 **그대로** `say` 에 넣어 그 단계만 다시 돌린다. 앞 단계를 바꾸면 그 뒤 단계는 다시 한다. 받은 지적은 `docs/대본법.md` 의 규칙으로 남긴다.
- 사용자가 "알아서 해"라고 하면 총 파트장 추천대로 가되, 무엇을 왜 골랐는지 말한다.
- 단계마다 `docs/편/<키>/` 를 커밋·푸시한다. `whole` 뒤에는 PD 가 직접 `python -m shorts.motion.plan_check <키> script` · `python -m shorts paper <키> --check` 를 돌려 확인한다(보고를 그대로 믿지 않음).
- 원고 전체를 사용자가 본 뒤 `econ-plan` 을 `step: "stage"` 로 돌린다(샷표 → 소리 → 권리 검수).

## 4. 제작 (제작팀 = 조립가 + PD)
1. 화면: Agent `builder` — `06_샷표.md` 를 `eps/_<약칭>_vis.py` 로, 소리 `_<약칭>_sound.py` 연결(mood `score`, bar `"4.1"`), 대본 표시는 `_kit.script_meta`.
2. 목소리: 사용자가 대본을 본 뒤 `python -m shorts paper <키>` 의 narrate 단계 한 번. 캐시는 `voice-cache-<키>` 브랜치로 백업(CLAUDE.md 2절).
3. `python -m shorts paper <키> --shots` 로 실제 샷 수치를 샷표와 대조.
4. 30초 파일럿(콜드 오픈) → 눈으로 → 전체 검사(성적표 4.1 ✗ 0) → 렌더(run_in_background, workers 3) → `python -m shorts.motion.qa <mp4>`.
5. 화면 검수: 비트마다 0.35·0.85 시트를 만들고 Agent `screen-inspector` 에 시트 경로만 준다 → `08_화면검수.md`.
   결함은 `python -m shorts paper <키> --redo <구간들>` 로만 고친다(전체 재렌더 금지).
6. 배포팀: Agent `shorts-editor` → `09_쇼츠.md`(쇼츠 3편 + 설명란), `packager` 가 최종 제목·썸네일(`THUMBS`)·설명란을 영상에 맞춤. 올린 뒤 48시간 수치가 오면 Agent `analyst` → `docs/배운점.md`.
7. 전달: 드라이브(`python -m shorts.drive env …`) + 채팅으로도 완본(CLAUDE.md 2절). 못 맞춘 합격선은 먼저 말한다.

## 5. 하지 않는 것
- PD 가 역할의 일을 대신 쓰지 않는다(급하면 같은 역할을 다시 부름). 검수원에게 PD 의 설명·앞 검수 결과를 주지 않는다.
- 관문을 낮추거나 plan_check 기준을 편 하나 때문에 바꾸지 않는다 — 기준이 틀렸다고 보면 사용자에게 보고하고 `docs/제작팀.md` 에 근거와 함께 고친다.
- 사용자에게 묻는 곳은 주제와 대본 단계뿐이다(다른 데서 '~할까요?' 금지).
