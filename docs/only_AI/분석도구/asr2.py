import sys, json, wave, numpy as np
from faster_whisper import WhisperModel
PROMPT = {
 "dl1": "2017년 6월 12일 구글 연구자 8명. 논문 Attention Is All You Need. 어텐션, 셀프 어텐션, 멀티 헤드 어텐션, 트랜스포머, 순환 신경망 RNN, LSTM, 합성곱, 인코더, 디코더, 리온 존스, 일리야 수츠케버, 조경현 교수, 요슈아 벤지오, 엔비디아 GPU, 오픈AI, GPT, BERT, ChatGPT, 젠슨 황, 노암 셰이저, 알파폴드, 딥마인드, 위스퍼, 소라.",
 "dl2": "데미스 하사비스, 딥마인드, 구글 딥마인드, 셰인 레그, 무스타파 술레이만, 알파고, 이세돌, 알파제로, 알파폴드, 존 점퍼, 노벨 화학상, 해마, 기억상실, 테마파크, 불프로그, 아타리, 벽돌깨기, 제미나이, 바드, 챗GPT, 오픈AI, 앤트로픽, 월드 모델, 지니, 시마, AGI, 범용 인공지능, 재귀 개선, 코딩 에이전트.",
}
m = WhisperModel(sys.argv[2], device="cpu", compute_type="int8", cpu_threads=4)
for d in sys.argv[3:]:
    w = wave.open(f"{sys.argv[1]}/{d}/audio.wav"); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)/32768
    segs, info = m.transcribe(a, language="ko", vad_filter=True, beam_size=5, word_timestamps=True,
                              initial_prompt=PROMPT[d], condition_on_previous_text=True)
    out = []
    with open(f"{sys.argv[1]}/{d}/transcript2.txt", "w") as f:
        for s in segs:
            out.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                        "words": [[x.start, x.end, x.word] for x in (s.words or [])]})
            f.write(f"[{int(s.start)//60:02d}:{s.start%60:04.1f}-{s.end%60:04.1f}] {s.text.strip()}\n"); f.flush()
    json.dump(out, open(f"{sys.argv[1]}/{d}/transcript2.json", "w"), ensure_ascii=False)
    print("done", d, flush=True)
