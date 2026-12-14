"""최종 영상 소리를 받아쓰기(faster-whisper large-v3-turbo)해 자막 줄마다 대본과 비교 → 뭉개짐·오독 후보."""
import sys, re, json, wave, difflib
import numpy as np
from faster_whisper import WhisperModel
wav, srt, out = sys.argv[1], sys.argv[2], sys.argv[3]
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
w = wave.open(wav); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
segs, _ = m.transcribe(a, language="ko", vad_filter=False, beam_size=3, word_timestamps=True, condition_on_previous_text=False)
words = []
for s in segs:
    for wd in s.words or []:
        words.append((wd.start, wd.end, wd.word))
def ts(x):
    h, mi, s = x.split(":"); s, ms = s.split(","); return int(h) * 3600 + int(mi) * 60 + int(s) + int(ms) / 1000
cues = []
for blk in open(srt, encoding="utf-8").read().strip().split("\n\n"):
    L = blk.splitlines()
    if len(L) >= 3 and "-->" in L[1]:
        t0, t1 = [ts(x.strip()) for x in L[1].split("-->")]
        cues.append((t0, t1, " ".join(L[2:])))
norm = lambda s: re.sub(r"[^0-9A-Za-z가-힣]", "", s)
res = []
# 낱말 하나는 한 줄에만 (가운데 시각이 그 줄 시작 ~ 다음 줄 시작 사이). 예전엔 앞뒤 0.05초씩 겹쳐 경계 낱말을 두 번 세어
# '챗GPT였습니다 챗GPT였습니다' 같은 거짓 되풀이가 나왔음 (2026-11-12 오픈AI 10:52 · 3:48 — 소리를 직접 받아써 보니 한 번).
starts = [c[0] for c in cues] + [1e9]
own = [[] for _ in cues]
for wd in words:
    mid = (wd[0] + wd[1]) / 2
    k = max(0, sum(1 for s0 in starts[:-1] if s0 - 0.05 <= mid) - 1)
    own[k].append(wd[2])
for (t0, t1, txt), ws in zip(cues, own):
    hyp = "".join(ws)
    r = difflib.SequenceMatcher(None, norm(txt), norm(hyp)).ratio() if norm(txt) else 1.0
    res.append({"t0": round(t0, 2), "t1": round(t1, 2), "ref": txt, "hyp": hyp.strip(), "sim": round(r, 3)})
json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
print("done", out, len(res), "cues")
