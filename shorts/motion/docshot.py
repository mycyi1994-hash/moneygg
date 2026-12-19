# 사용: python -m shorts.motion.docshot shorts/motion/eps/data/bf_docs.json shorts/motion/web/assets/img  (경제 롱폼 1편 버핏)
"""다시 조판한 인용 문서 (편지·보고서 문장을 미색 종이에 타자기 글씨로) + 형광펜 자리(0~1 비율) 출력.
spec.json = [{"name", "head": "작은 머리글", "lines": ["…", …], "hl": {"key": "찾을 글(한 줄 안)"}, "w": 1600}]
→ <out>/<name>.jpg, <spec>.out.json = {name: {key: [u0, v0, u1, v1]}}"""
import json, sys, random, zlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

spec, outdir = sys.argv[1], sys.argv[2]
MONO = "/usr/share/fonts/truetype/freefont/FreeMono.ttf"
MONOB = "/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf"
res = {}
for d in json.load(open(spec)):
    size = d.get("size", 46); lh = int(size * 1.55); pad = 110
    f, fb = ImageFont.truetype(MONO, size), ImageFont.truetype(MONOB, int(size * 0.62))
    _m = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    W = max(d.get("w", 1400), int(max(_m.textlength(t, font=f) for t in d["lines"] + [""]) + pad * 2),
            int(_m.textlength(d.get("head", ""), font=fb) + pad * 2))
    H = pad * 2 + 90 + lh * len(d["lines"])
    rnd = random.Random(zlib.crc32(d["name"].encode()) & 0xffff)   # hash() 는 실행마다 달라짐
    im = Image.new("RGB", (W, H), (236, 229, 212))
    px = im.load()
    for _ in range(W * H // 18):                                   # 종이 결
        x, y = rnd.randrange(W), rnd.randrange(H); c = px[x, y]; k = rnd.randint(-10, 6)
        px[x, y] = (c[0] + k, c[1] + k, c[2] + k)
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    dr = ImageDraw.Draw(im)
    if d.get("head"):
        dr.text((pad, pad - 10), d["head"], font=fb, fill=(120, 108, 92))
    boxes = {}
    for i, line in enumerate(d["lines"]):
        y = pad + 90 + i * lh
        dr.text((pad, y), line, font=f, fill=(38, 34, 30))
        for key, needle in d.get("hl", {}).items():
            j = line.find(needle)
            if j >= 0 and key not in boxes:
                x0 = pad + dr.textlength(line[:j], font=f); x1 = x0 + dr.textlength(needle, font=f)
                boxes[key] = [round((x0 - 8) / W, 3), round((y - 6) / H, 3), round((x1 + 8) / W, 3), round((y + size * 1.12) / H, 3)]
    im.save(f"{outdir}/{d['name']}.jpg", quality=90)
    res[d["name"]] = boxes
    missing = set(d.get("hl", {})) - set(boxes)
    if missing:
        print("⚠ 형광펜 글을 못 찾음:", d["name"], missing)
json.dump(res, open(spec.replace(".json", ".out.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False))
