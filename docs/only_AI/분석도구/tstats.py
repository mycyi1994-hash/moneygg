import json, re, sys
d = json.load(open(sys.argv[1]))
words = [w for s in d for w in s["words"]]
txt = " ".join(s["text"] for s in d)
syl = lambda t: len(re.findall(r"[가-힣]", t)) + len(re.findall(r"[A-Za-z]+", t)) * 2 + len(re.findall(r"\d+", t)) * 2
# speaking time = union of word spans, merging gaps < 0.25s
spans = []; 
for a, b, w in words:
    if spans and a - spans[-1][1] < 0.25: spans[-1][1] = max(spans[-1][1], b)
    else: spans.append([a, b])
speak = sum(b - a for a, b in spans); total = d[-1]["end"]
gaps = [spans[i+1][0] - spans[i][1] for i in range(len(spans)-1)]
S = syl(txt)
print(f"총 길이 {total:.0f}s, 말하는 시간 {speak:.0f}s ({speak/total*100:.0f}%), 음절 {S}")
print(f"말 속도: 말하는 동안 {S/speak:.2f}음절/초, 전체 {S/total:.2f}음절/초")
import statistics as st
g = sorted(gaps); print(f"쉼(0.25s+) {len(g)}개: 중앙 {st.median(g):.2f}s, 0.25-0.6 {sum(0.25<=x<0.6 for x in g)}, 0.6-1.0 {sum(0.6<=x<1.0 for x in g)}, 1.0+ {sum(x>=1.0 for x in g)}")
sents = [x.strip() for x in re.split(r"(?<=[.?!])\s+", txt) if x.strip()]
L = [syl(x) for x in sents]
print(f"문장 {len(sents)}개, 평균 {sum(L)/len(L):.0f}음절, 중앙 {st.median(L):.0f}, 20음절 미만 {sum(l<20 for l in L)}, 60음절 이상 {sum(l>=60 for l in L)}")
print(f"끝맺음: 습니다/었습니다 {sum(bool(re.search(r'니다[.]?$',x)) for x in sents)}, 까요? {sum(x.endswith('까요?') for x in sents)}, 죠 {sum(bool(re.search(r'죠[.?]?$',x)) for x in sents)}, 기타 {sum(not re.search(r'(니다|까요|죠)[.?!]?$',x) for x in sents)}")
first = {}
for x in sents:
    w0 = x.split()[0] if x.split() else ""
    first[w0] = first.get(w0, 0) + 1
print("문장 첫 낱말 상위:", sorted(first.items(), key=lambda kv: -kv[1])[:18])
for kw in ["불과", "만에", "무려", "넘게", "분의", "이상", "약 "]:
    print(f"  '{kw}' {txt.count(kw)}", end="")
print()
verbs = re.findall(r"(회고했습니다|돌아봤습니다|돌아보기도 했습니다|잘라 말합니다|단언합니다|내다봤습니다|지적합니다|의문을 제기합니다|말했습니다|밝혔습니다|비유했습니다|발표했습니다)", txt)
print("인용·전달 동사:", {v: verbs.count(v) for v in set(verbs)})
