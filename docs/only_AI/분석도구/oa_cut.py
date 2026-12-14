import json, ast, subprocess, sys, pathlib
S = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
f = json.load(open(S / "footage.json"))
SHORT = {"sen_jud_2023_05_16": "sen23", "sen_jud_2023_07_25": "sen23b", "sen_jud_2024_09_17": "sen24", "sen_com_2025_05_08": "sen25",
         "sen_hsgac_2026_09_30": "sen26", "wh_stargate_2025_01_21": "wh25", "wh_son_clip_2025": "whson", "nasa_svs_5634": "nasa"}
done = {}
for it in f["sources"]:
    sid = it["id"]
    if sid not in SHORT:
        continue
    segs = it["segments"]; segs = ast.literal_eval(segs) if isinstance(segs, str) else segs
    for s in segs:
        if s["len"] > 400:
            continue
        name = f"oa_{SHORT[sid]}_{int(s['start'])}"
        dst = OUT / f"_{name}.mp4"
        if dst.exists() and dst.stat().st_size > 100000:
            done[name] = (sid, s["start"], s["len"], s["what"]); continue
        cmd = ["ffmpeg", "-loglevel", "error", "-y", "-ss", str(s["start"]), "-i", it["direct_url"], "-t", str(s["len"]),
               "-vf", "scale=1280:-2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-an", str(dst)]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
        ok = dst.exists() and dst.stat().st_size > 100000
        print(("OK  " if ok else "FAIL"), name, s["len"], r.stderr[-200:] if not ok else "", flush=True)
        if ok:
            done[name] = (sid, s["start"], s["len"], s["what"])
json.dump(done, open(S / "cuts.json", "w"), ensure_ascii=False, indent=0)
print("done", len(done))
