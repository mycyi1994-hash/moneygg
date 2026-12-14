# 📈 경제 뉴스 쇼츠 자동화 (CapCut 연동)

> 매일 아침 핫한 경제 뉴스 Top 10을 뽑아주고, 하나를 고르면 **내 말투로 대본 + 한글 자막(SRT) + 이미지/차트**까지 만들어 **CapCut에 바로 세팅**해 줍니다. 당신은 GIF 짤·효과만 얹어 마무리하면 끝.

코딩을 몰라도 됩니다. 명령어 몇 개를 복사해서 붙여넣거나, **Claude Code에게 한국어로 시키기만** 하면 됩니다.

---

## 🧭 먼저 읽어보세요: 왜 이렇게 만들었나 (참고 영상과 다른 점)

참고하신 유튜브 영상들은 대부분 **n8n**이라는 자동화 툴로 "완전 무인 업로드"를 만듭니다.
그런데 **당신의 요구는 다릅니다**:

1. 10개 중 **내가 하나를 고르고**,
2. **CapCut에서 내가 직접** GIF·효과로 마무리한다.

이 두 가지 때문에 n8n은 오히려 불리합니다. n8n(클라우드)은 **내 PC의 CapCut 폴더에 파일을 못 넣거든요.** 그래서 결국 로컬 도구를 또 만들어야 하고, 월 구독료(2~5만원)도 듭니다.

**당신은 이미 Claude Code를 씁니다.** Claude Code는:
- 뉴스 순위 매기기·대본 쓰기(내 말투 학습)를 **추가 API 비용 없이** 해주고,
- **내 PC에서 직접 파일을 만들 수 있어** CapCut 세팅이 됩니다.

그래서 이 프로젝트는 **"Claude Code = 두뇌, 이 코드 = 손발"** 구조로 만들었습니다.
(자세한 비교는 [`docs/01_매일뉴스.md`](docs/01_매일뉴스.md) 참고)

> 📌 **CapCut 관련 중요한 현실:** CapCut 프로젝트 파일을 코드로 직접 만드는 도구들이 있지만, CapCut이 업데이트되면 잘 깨집니다(특히 최신 버전 암호화). 그래서 이 프로젝트는 **항상 되는 방식**을 기본으로 씁니다 → **자막 SRT + 이미지 폴더 + 세팅안내**를 만들어 주고, CapCut에서 `자막 → 로컬 자막 가져오기`로 불러오면 끝. (원하면 초안 자동생성도 실험적으로 켤 수 있어요.)

---

## ⚡ 빠른 시작 (3단계)

> 준비물: 내 컴퓨터에 **Python**과 **CapCut 데스크톱**. Python 설치는 [`docs/00_시작하기.md`](docs/00_시작하기.md)에 그림처럼 적어놨어요.

```bash
# 0) 준비 (처음 한 번만)
pip install -r requirements.txt
cp config/config.example.yaml config/config.yaml   # 설정 파일 만들기

# 1) 오늘의 핫한 경제 뉴스 Top 10
python -m shorts news

# 2) 그 중 3번으로 '제작 브리핑' 만들기 (원하는 번호로)
python -m shorts brief 3
#    또는 자유 주제로:  python -m shorts brief --topic "한국은행 금리 동결"

# 3) 대본을 받아 script.md에 저장한 뒤 → 자막 + 이미지 + CapCut 묶음
python -m shorts voice <슬러그>
python -m shorts media <슬러그> --chart 코스피 환율
python -m shorts package <슬러그>
```

또는 **Claude Code에게 그냥 이렇게 말하세요:**
> "오늘 경제 뉴스 뽑아줘" → "3번으로 45초 쇼츠 대본 내 말투로 써줘" → "자막이랑 차트 만들고 CapCut 묶음까지 만들어줘"

---

## 🔁 매일 쓰는 흐름

| 단계 | 명령어 / 할 일 | 결과물 |
|---|---|---|
| ① 아침 뉴스 | `python -m shorts news` | `output/digest/오늘날짜.md` — Top 10 |
| ② 주제 선택 | `python -m shorts brief 3` | `output/projects/<슬러그>/brief.md` — 제작 브리핑 |
| ③ 대본 집필 | brief.md를 Claude Code/ChatGPT에 주고 대본 받기 | `script.md` (내가 붙여넣기) |
| ④ 자막/음성 | `python -m shorts voice <슬러그>` | `captions.srt` (+선택 `audio.mp3`) |
| ⑤ 이미지/차트 | `python -m shorts media <슬러그> --chart 코스피` | `media/` 폴더 |
| ⑥ CapCut 묶음 | `python -m shorts package <슬러그>` | `_CapCut_묶음/` (SRT+이미지+세팅안내) |
| ⑦ 마무리 | CapCut에서 묶음 불러와 GIF·효과 얹기 | 완성 🎉 |

---

## 📚 자세한 안내서

1. [`docs/00_시작하기.md`](docs/00_시작하기.md) — **완전 초보용 설치**(Python 설치부터)
2. [`docs/01_매일뉴스.md`](docs/01_매일뉴스.md) — 아침 8시 뉴스 자동화 + 순위 원리
3. [`docs/02_대본과영상세팅.md`](docs/02_대본과영상세팅.md) — 주제 → 대본/자막/이미지 → CapCut
4. [`docs/03_말투학습.md`](docs/03_말투학습.md) — **내 대본으로 말투 학습시키기**
5. [`docs/04_API키_발급.md`](docs/04_API키_발급.md) — 무료 키 발급 방법 (없어도 시작은 됨)

---

## 🎛️ 어떤 기능이 어디까지 되나 (솔직하게)

| 기능 | API 키 필요? | 지금 바로? |
|---|---|---|
| 매일 뉴스 Top 10 수집·순위 | ❌ (RSS·GDELT·코인 무료) | ✅ |
| 제작 브리핑 + 말투 학습 세팅 | ❌ | ✅ |
| 예상 자막(SRT) 생성 | ❌ (글자수 기반) | ✅ |
| CapCut 묶음(SRT+미디어+안내) | ❌ | ✅ |
| 차트(코스피/환율/코인) | ❌ (yfinance 무료) | ✅ (media 패키지 설치) |
| 무료 이미지(B-roll) | ✅ Pexels/Pixabay(무료) | 키 넣으면 |
| 정확한 타이밍 자막 + 음성 | ✅ ElevenLabs 등 | 키 넣으면 |
| CapCut 초안 자동생성(실험) | ❌ (capcut-cli 설치) | 선택 |

> 대본 집필 자체는 **Claude Code/ChatGPT가** 담당하므로 별도 글쓰기 API가 필요 없습니다.

---

## 💰 비용

- **필수 비용: 사실상 0원.** 뉴스·순위·브리핑·자막·차트·CapCut 묶음까지 무료로 됩니다.
- 선택: 이미지 API(무료 티어로 충분), 음성 TTS(ElevenLabs 월 $5부터, 안 써도 됨).
- Claude Code 구독($20/월)만 있으면 두뇌 역할은 추가 비용 없이 끝.

---

## 📁 폴더 구조

```
config/           내 설정 (config.yaml) + 말투/훅/구조/속도 규칙 + 내 대본 예시
shorts/           프로그램 본체 (news·script·media·tts·capcut)
output/           결과물 (뉴스 다이제스트, 프로젝트별 대본/자막/묶음) — 깃에 안 올라감
docs/             한글 안내서
tests/            동작 검증 테스트
```

문제가 생기면 Claude Code에게 "이 오류 고쳐줘"라고 붙여넣으면 됩니다. 즐거운 제작 되세요! 🚀
