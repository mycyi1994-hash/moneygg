import json,sys
d=json.load(open(sys.argv[1])); r=d.get("result",d)
for g in r:
    f=g["found"]; c=g["check"] or {}
    v={x["id"]:x for x in c.get("verdicts",[])}
    L=[f"# {g['k']}"]
    for x in f.get("rows") or f.get("facts"):
        w=v.get(x["id"],{})
        L.append(f"\n## {x['id']} [{w.get('status','검증 없음')}] {x.get('fact') or x['who_or_year']+' | '+x['value']}")
        for k in ("series","quote","source","url","opened","primary","as_of","assumptions","caveat"):
            if k in x: L.append(f"- {k}: {x[k]}")
        if w: L.append(f"- 검증: {w['evidence']}\n- 안전한 문장: {w['safe_wording']}")
    for k in ("notes","gaps"):
        if f.get(k): L.append(f"\n## {k}\n"+"\n".join("- "+y for y in f[k]))
    if c.get("best_series"): L.append("\n## best_series\n"+c["best_series"])
    for k in ("warnings","missing"):
        if c.get(k): L.append(f"\n## {k}\n"+"\n".join("- "+y for y in c[k]))
    open(f"scratchpad/nps/{g['k']}.md","w").write("\n".join(L)); print(g["k"],len("\n".join(L)))
