import json, re, sys, numpy as np, pandas as pd
S = sys.argv[1]; W = 30
d = pd.read_csv(f"{S}/ref/vis/flow2.csv"); dt = 0.25
tm = np.hypot(d.tx.fillna(0), d.ty.fillna(0)); zs = (d.scale.fillna(1) - 1)
ok = (d.inl > 0.6) & (d.n >= 30)
mv = ok & ((tm > 0.05) | (zs.abs() > 0.0002))
still = (~mv) & (d.local < 0.002) & (d.rawdiff < 0.6)
ev = (d.local > 0.01).astype(int); evst = ((ev.diff() == 1)).astype(int)
tr = json.load(open(f"{S}/ref/dl2/transcript2.json"))
words = [(w[0], w[2].strip()) for s in tr for w in s["words"]]
JARGON = r"(멀티모달|모듈|벤치|에이전트|재귀|컨텍스트|토큰|API|AGI|알고리즘|아르곤|카본|딥싱크|딥 ?스위|SWE|ERQA|LV|아티피셜|애널리시스|지능 ?지수|데이터베이스|픽셀|연산|컴퓨팅|프로그래밍|네이티브|모델|플랫폼|시뮬레이션)"
HUMAN = r"(태어|살 |살에|살때|배운|기권|비웃|회의감|결심|진학|거절|선택|돌아보|직감|지친|소년|매료|웃|눈물|두뇌|선수|환자|사람|친구|아내|상금|부모)"
TURN = r"(그런데|하지만|그러자|반면|예상치 못한|위기|수모|결국|오히려|사실)"
NUM = r"\d"
rows = []
T = int(tr[-1]["end"]) + 1
for a in range(0, T, W):
    b = a + W
    seg = " ".join(w for t, w in words if a <= t < b)
    m = (d.t >= a) & (d.t < b)
    sm = still[m].values; run = best = 0
    for x in sm:
        run = run + 1 if x else 0; best = max(best, run)
    rows.append(dict(
        win=f"{a//60}:{a%60:02d}", jarg=len(re.findall(JARGON, seg)), num=len(re.findall(r"\d[\d,.]*", seg)),
        human=len(re.findall(HUMAN, seg)), turn=len(re.findall(TURN, seg)), q=seg.count("?"),
        new=int(evst[m].sum()), cam=round(mv[m].mean()*100), still=round(best*dt, 1),
        text=seg[:46]))
df = pd.DataFrame(rows)
# risk: more jargon/numbers, fewer human/turn/new elements -> higher
z = lambda c: (df[c] - df[c].mean()) / (df[c].std() + 1e-9)
df["risk"] = (z("jarg") + 0.6*z("num") - z("human") - 0.8*z("turn") - 0.7*z("new") + 0.4*z("still")).round(1)
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 48)
print(df.to_string(index=False))
