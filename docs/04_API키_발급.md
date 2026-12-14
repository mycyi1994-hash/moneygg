# 04. 무료 API 키 발급 방법

**중요:** 키가 하나도 없어도 **뉴스 수집·대본 브리핑·자막·차트·CapCut 묶음**은 다 됩니다.
아래는 "이미지"나 "정확한 음성 자막"까지 원할 때만 하세요.

발급받은 키는 `config/config.yaml` 의 `api_keys:` 아래 해당 칸에 붙여넣으면 됩니다.
> `config/config.yaml` 은 깃에 올라가지 않으니(=.gitignore) 키가 안전하게 보관됩니다.
> 절대 `config.example.yaml` 에는 넣지 마세요(그건 공유 파일).

---

## 1. 네이버 검색 API (무료) — 뉴스 보강 + 화제성
1. [developers.naver.com](https://developers.naver.com/) 로그인 → **Application → 애플리케이션 등록**
2. 사용 API에서 **검색** 선택, 환경은 아무거나(웹)
3. 발급된 **Client ID / Client Secret** 을 config에:
   ```yaml
   naver_client_id: "여기에"
   naver_client_secret: "여기에"
   ```
- 무료 하루 25,000회 → 우리 용도엔 넘칩니다.

---

## 2. 이미지 (무료) — Pexels 또는 Pixabay (하나만 있어도 됨)
- **Pexels**: [pexels.com/api](https://www.pexels.com/api/) → 가입 → API 키 발급 → `pexels:` 칸에
- **Pixabay**: [pixabay.com/api/docs](https://pixabay.com/api/docs/) → 가입하면 키가 보임 → `pixabay:` 칸에

경제 이미지는 영어 검색어가 잘 나옵니다: `stock market, chart, korean won, trading, bank`.

---

## 3. CoinGecko Demo 키 (무료, 선택) — 코인 데이터 안정화
1. [coingecko.com/en/api](https://www.coingecko.com/en/api) → Demo(무료) 플랜 → 키 발급
2. `coingecko_demo:` 칸에. (없어도 인기 코인 조회는 되지만, 키가 있으면 더 안정적)

---

## 4. ElevenLabs (음성 TTS, 선택) — 정확한 타이밍 자막까지
1. [elevenlabs.io](https://elevenlabs.io/) 가입 → 프로필에서 **API Key** 복사 → `elevenlabs:` 칸에
2. 목소리를 하나 고르고 그 **voice_id** 를 `tts.elevenlabs_voice_id` 에
3. `tts.provider` 를 `elevenlabs` 로 변경
- ⚠ **무료 티어는 상업적 이용(수익화) 불가** → 채널 수익화하려면 월 $5 Starter 이상.
- 한국어 자연스러움을 최우선한다면 **네이버 CLOVA Voice / Supertone / Typecast** 도 고려
  (대신 자막 타이밍은 `stable-ts`로 따로 맞춰야 함 — 고급).

---

## 환경변수로 넣기 (선택, 더 안전)
config 파일 대신 환경변수로도 됩니다:
```bash
export NAVER_CLIENT_ID="..."      # Windows: set NAVER_CLIENT_ID=...
export PEXELS_API_KEY="..."
export ELEVENLABS_API_KEY="..."
```
프로그램이 자동으로 읽어 config보다 우선 적용합니다.

---

막히면 Claude Code에게 "네이버 API 키 발급 방법 알려줘" 처럼 물어보면 단계별로 안내해 줍니다.
