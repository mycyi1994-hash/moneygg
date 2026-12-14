import sys, json, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
for d in sys.argv[2:]:
    w = wave.open(f"{sys.argv[1]}/{d}/audio.wav"); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)/32768
    segs, info = m.transcribe(a, language="ko", vad_filter=True, beam_size=1)
    with open(f"{sys.argv[1]}/{d}/transcript.txt", "w") as f:
        for s in segs:
            f.write(f"[{int(s.start)//60:02d}:{int(s.start)%60:02d}] {s.text.strip()}\n"); f.flush()
    print("done", d, flush=True)
