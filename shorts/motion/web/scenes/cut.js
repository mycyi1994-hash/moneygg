// 물건 판 (2027-01-01) — 생활 물건이 숫자를 말하는 편집. 기준서 docs/편집법.md · 시간표는 shorts/motion/cutroom.py 가 만듦.
// d = {total, shots:[{t0,t1,bg,els,trans,cam,k}], caps:[{t0,t1,s}], chaps:[{q0,q1,t1,y,q}], images, footage}
// 편 전용 물건은 scenes/cut_<약칭>.js 에서 M.CUT.kind('이름', fn(ctx, e, τ, S)) 로 등록. τ = 그 조각이 나온 뒤 초, S = {t, T, shot, C}
(() => {
  const W = 1920, H = 1080, K = {}, TEX = {}, C = M.CUT = { W, H, K };
  C.kind = (n, f, o) => { if (K[n]) throw new Error('물건 이름이 겹침: ' + n); K[n] = f; if (o && o.enter === 'none') f.enter = 'none'; };       // enter:'none' 만 받음 — 스스로 움직이는 물건이 컷마다 흐리게 떠오르지 않게
  // ---------------------------------------------------------------- 셈
  const cl = C.cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const lerp = C.lerp = (a, b, k) => a + (b - a) * k;
  const eo = C.eo = (x) => 1 - (1 - cl(x)) ** 3, eio = C.eio = (x) => { x = cl(x); return x < 0.5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2; };
  const e5 = C.e5 = (x) => 1 - (1 - cl(x)) ** 5;
  C.key = (ks, t, f = eio) => { if (typeof ks === 'number') return ks; if (t <= ks[0][0]) return ks[0][1];      // [[초, 값], …]
    for (let i = 1; i < ks.length; i++) if (t <= ks[i][0]) { const [a, x] = ks[i - 1], [b, y] = ks[i]; return lerp(x, y, f((t - a) / Math.max(1e-6, b - a))); }
    return ks[ks.length - 1][1]; };
  const rnd = C.rnd = (s) => () => { s |= 0; s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const mk = C.mk = (w = W, h = H) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const COL = C.COL = { y: '#ffd333', r: '#e0392b', R: '#ff6a55', b: '#1f5fc4', B: '#74b0ff', g: '#1f8f5c', G: '#67e0a0', w: '#ffffff', k: '#191b1f', n: '#1d2a44', s: '#77746a', c: '#f3eddf' };
  const col = C.col = (c) => COL[c] || c;
  const FONT = { serif: (s) => `900 ${s}px "Hahmlet"`, sans: (s) => `900 ${s}px "Pretendard"`, mid: (s) => `700 ${s}px "Pretendard"`, pen: (s) => `${s}px "NanumPen"`, led: (s) => `700 ${s}px "Galmuri"`, sign: (s) => `${s}px "BlackHanSans"`, code: (s) => `700 ${s}px "Coding"` };
  C.font = (f, s) => FONT[f || 'sans'](s);
  // ---------------------------------------------------------------- 겹 (같은 크기 캔버스를 돌려 씀)
  const POOL = []; let pi = 0;
  const layer = C.layer = () => { const c = POOL[pi] || (POOL[pi] = mk()); pi++; const g = c.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = 'none'; g.globalCompositeOperation = 'source-over'; g.shadowColor = 'transparent'; g.clearRect(0, 0, W, H); return g; };
  const free = C.free = (n = 1) => { pi -= n; };
  const smear = C.smear = (ctx, src, dx, dy, a = 1) => {                 // 움직이는 쪽으로 번짐: 겹을 여러 번 옮겨 평균
    const d = Math.hypot(dx, dy), n = Math.min(41, Math.max(1, Math.round(d / 6)));
    if (n < 2) { ctx.save(); ctx.globalAlpha *= a; ctx.drawImage(src, 0, 0); ctx.restore(); return; }
    const g = layer(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = 1 / n;
    for (let i = 0; i < n; i++) { const k = i / (n - 1) - 0.5; g.drawImage(src, dx * k, dy * k); }
    ctx.save(); ctx.globalAlpha *= a; ctx.drawImage(g.canvas, 0, 0); ctx.restore(); free();
  };
  // ---------------------------------------------------------------- 글자
  const REC = (ctx, s, px, x0, y0, x1, y1, id) => { if (!C.rec || ctx.globalAlpha < 0.5) return; const m = ctx.getTransform(), q = [[x0, y0], [x1, y0], [x0, y1], [x1, y1]].map(([x, y]) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f]), X = q.map(v => v[0]), Y = q.map(v => v[1]);
    C.rec.push({ s, px: Math.round(px * Math.hypot(m.a, m.b)), b: [Math.min(...X), Math.min(...Y), Math.max(...X), Math.max(...Y)].map(Math.round), id }); };
  // e: {s | runs:[{s,size,c,f}], x, y(가운데), size, c, f, al:'l|c|r', o:테두리(사진 위), sp:자간}
  C.text = (ctx, e, show = 1) => {
    const lines = e.runs ? [e.runs] : String(e.s).split('\n').map((s) => [{ s }]), lh = (e.lh || 1.22) * (e.size || 60);
    lines.forEach((rs, li) => {
      const R = rs.map((r) => ({ size: e.size || 60, c: e.c || 'w', f: e.f || 'sans', ...r }));
      ctx.save(); ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left'; ctx.lineJoin = 'round';
      R.forEach((r) => { ctx.font = C.font(r.f, r.size); ctx.letterSpacing = `${(e.sp ?? -0.03) * r.size}px`; r.w = ctx.measureText(r.s).width; });
      const w = R.reduce((a, r) => a + r.w, 0), big = Math.max(...R.map((r) => r.size)), al = e.al || 'l';
      const k = e.maxW && w > e.maxW ? e.maxW / w : 1;
      const x0 = -(al === 'c' ? w * k / 2 : al === 'r' ? w * k : 0), by = big * 0.36 + li * lh - (lines.length - 1) * lh / 2;
      ctx.translate(e.x + x0, e.y + by * k); ctx.scale(k, k);
      if (show < 1) { ctx.beginPath(); ctx.rect(-20, -big * 1.3, (w + 30) * show, big * 1.9); ctx.clip(); }
      let x = 0;
      R.forEach((r) => {
        ctx.font = C.font(r.f, r.size); ctx.letterSpacing = `${(e.sp ?? -0.03) * r.size}px`;
        if (e.o) { ctx.shadowColor = 'rgba(0,0,0,0.75)'; ctx.shadowBlur = r.size * 0.16; ctx.shadowOffsetY = r.size * 0.03; ctx.strokeStyle = 'rgba(10,11,14,0.94)'; ctx.lineWidth = Math.max(6, r.size * 0.13); ctx.strokeText(r.s, x, 0); ctx.shadowColor = 'transparent'; }
        ctx.fillStyle = col(r.c); ctx.fillText(r.s, x, 0); x += r.w;
      });
      REC(ctx, R.map((r) => r.s).join(''), Math.min(...R.map((r) => r.size)), 0, -big * 0.78, w, big * 0.1, e.id);
      ctx.restore();
    });
  };
  C.measure = (s, f, size, sp = -0.03) => { const g = C.mg || (C.mg = mk(8, 8).getContext('2d')); g.font = C.font(f, size); g.letterSpacing = `${sp * size}px`; return g.measureText(s).width; };
  const rr = C.rr = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
  const shade = C.shade = (ctx, b = 26, y = 12, a = 0.42) => { ctx.shadowColor = `rgba(0,0,0,${a})`; ctx.shadowBlur = b; ctx.shadowOffsetY = y; };
  const noSh = C.noSh = (ctx) => { ctx.shadowColor = 'transparent'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0; };
  // ---------------------------------------------------------------- 바탕 질감 (한 번 그려 두고 씀)
  const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const grain = C.grain = (g, x, y, w, h, base, o = {}) => {             // 여러 크기의 얼룩 + 고운 알갱이. o: {blot, fine, sx, sy, seed, size}
    const R = rnd(o.seed || 7), [r, gg, b] = hex(base), im = g.createImageData(w, h), D = im.data, sz = o.size || 90;
    const gw = Math.ceil(w / sz) + 2, gh = Math.ceil(h / sz) + 2, A = Float32Array.from({ length: gw * gh }, () => R() - 0.5);
    const s2 = sz / 4, gw2 = Math.ceil(w / s2) + 2, gh2 = Math.ceil(h / s2) + 2, B = Float32Array.from({ length: gw2 * gh2 }, () => R() - 0.5);
    const sm = (G, gx, X, Y) => { const i = X | 0, j = Y | 0; let u = X - i, v = Y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); const p = j * gx + i; return (G[p] * (1 - u) + G[p + 1] * u) * (1 - v) + (G[p + gx] * (1 - u) + G[p + gx + 1] * u) * v; };
    const bl = o.blot ?? 16, fi = o.fine ?? 9;
    for (let j = 0, p = 0; j < h; j++) for (let i = 0; i < w; i++, p += 4) {
      const v = (sm(A, gw, i / sz, j / sz) * 0.6 + sm(B, gw2, i / s2, j / s2) * 0.4) * bl * 2 + (R() - 0.5) * fi * 2;
      D[p] = r + v; D[p + 1] = gg + v; D[p + 2] = b + v * 0.94; D[p + 3] = 255;
    }
    const c = mk(w, h); c.getContext('2d').putImageData(im, 0, 0); g.drawImage(c, x, y);
  };
  const vig = (g, a) => { const v = g.createRadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 1.08); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${a})`); g.fillStyle = v; g.fillRect(0, 0, W, H); };
  const streak = (g, x, y, w, h, n, c, a, vert, seed) => { const R = rnd(seed); g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); for (let i = 0; i < n; i++) { g.globalAlpha = a * R(); g.fillStyle = R() < 0.5 ? c : '#000'; vert ? g.fillRect(x + R() * w, y, 1 + R() * 2, h) : g.fillRect(x, y + R() * h, w, 1 + R() * 2); } g.restore(); };
  const MAKE = {
    wall: (g) => { grain(g, 0, 0, W, 620, '#d6d0c0', { blot: 5, fine: 6, seed: 3, size: 60 }); grain(g, 0, 620, W, 460, '#86a795', { blot: 6, fine: 6, seed: 5, size: 60 }); g.fillStyle = '#45463f'; g.fillRect(0, 614, W, 9); g.fillStyle = 'rgba(0,0,0,0.14)'; g.fillRect(0, 623, W, 8); vig(g, 0.2); },
    wood: (g) => { const R = rnd(11); for (let i = 0; i < 4; i++) { const y = i * 270, k = ['#4b2f1b', '#442a18', '#50331e', '#472c19'][i]; grain(g, 0, y, W, 270, k, { blot: 7, fine: 4, seed: 20 + i, size: 200 }); g.save(); g.beginPath(); g.rect(0, y, W, 270); g.clip(); for (let j = 0; j < 46; j++) { const yy = y + R() * 270, a = R() * 18; g.strokeStyle = `rgba(${R() < 0.5 ? '18,9,3' : '122,82,50'},${0.05 + R() * 0.17})`; g.lineWidth = 1 + R() * 3; g.beginPath(); g.moveTo(0, yy); for (let x = 0; x <= W; x += 80) g.lineTo(x, yy + Math.sin(x / (210 + R() * 20) + j) * a * 0.5); g.stroke(); } g.restore(); g.fillStyle = 'rgba(0,0,0,0.55)'; g.fillRect(0, y, W, 4); } vig(g, 0.42); },
    cork: (g) => { grain(g, 0, 0, W, H, '#a87543', { blot: 15, fine: 15, seed: 9, size: 40 }); const R = rnd(4); for (let i = 0; i < 2600; i++) { g.fillStyle = R() < 0.6 ? `rgba(74,42,16,${R() * 0.4})` : `rgba(231,186,128,${R() * 0.34})`; g.beginPath(); g.ellipse(R() * W, R() * H, 2 + R() * 9, 2 + R() * 5, R() * 3, 0, 7); g.fill(); } vig(g, 0.25); },
    concrete: (g) => { grain(g, 0, 0, W, H, '#4a4e54', { blot: 12, fine: 5, seed: 14, size: 150 }); g.strokeStyle = 'rgba(0,0,0,0.24)'; g.lineWidth = 3; [640, 1280].forEach((x) => { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke(); }); [540].forEach((y) => { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }); g.fillStyle = 'rgba(0,0,0,0.28)'; for (let x = 160; x < W; x += 320) for (let y = 135; y < H; y += 270) { g.beginPath(); g.arc(x, y, 9, 0, 7); g.fill(); } vig(g, 0.36); },
    steel: (g) => { grain(g, 0, 0, W, H, '#aeb3b8', { blot: 4, fine: 3, seed: 2, size: 300 }); streak(g, 0, 0, W, H, 900, '#fff', 0.13, true, 8); vig(g, 0.3); },
    dark: (g) => { grain(g, 0, 0, W, H, '#34383e', { blot: 3, fine: 3, seed: 2, size: 300 }); streak(g, 0, 0, W, H, 700, '#fff', 0.05, true, 9); vig(g, 0.45); },
    paper: (g) => { grain(g, 0, 0, W, H, '#e5d8b4', { blot: 10, fine: 6, seed: 31, size: 130 }); [640, 1280].forEach((x) => { const q = g.createLinearGradient(x - 16, 0, x + 16, 0); q.addColorStop(0, 'rgba(90,70,30,0)'); q.addColorStop(0.5, 'rgba(90,70,30,0.16)'); q.addColorStop(0.55, 'rgba(255,255,240,0.3)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(x - 16, 0, 32, H); }); [540].forEach((y) => { const q = g.createLinearGradient(0, y - 14, 0, y + 14); q.addColorStop(0, 'rgba(90,70,30,0)'); q.addColorStop(0.5, 'rgba(90,70,30,0.14)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, y - 14, W, 28); }); vig(g, 0.2); },
    dots: (g) => { grain(g, 0, 0, W, H, '#eef3f1', { blot: 2, fine: 3, seed: 6 }); g.fillStyle = 'rgba(120,170,160,0.2)'; for (let y = 0, j = 0; y < H + 40; y += 34, j++) for (let x = (j % 2) * 30; x < W + 40; x += 60) { g.beginPath(); g.ellipse(x, y, 11, 5, j % 2 ? 0.7 : -0.7, 0, 7); g.fill(); } },
    sheet: (g) => { grain(g, 0, 0, W, H, '#f4efe3', { blot: 3, fine: 3, seed: 16 }); vig(g, 0.1); },
    mint: (g) => { grain(g, 0, 0, W, H, '#c9dfce', { blot: 3, fine: 3, seed: 17 }); vig(g, 0.12); },
    sand: (g) => { grain(g, 0, 0, W, H, '#eedcc7', { blot: 3, fine: 3, seed: 18 }); vig(g, 0.12); },
    navy: (g) => { grain(g, 0, 0, W, H, '#14203a', { blot: 2, fine: 2, seed: 19 }); vig(g, 0.35); },
    blue: (g) => { grain(g, 0, 0, W, H, '#1c478c', { blot: 3, fine: 2, seed: 12 }); g.strokeStyle = 'rgba(255,255,255,0.08)'; g.lineWidth = 2; for (let x = 0; x < W; x += 60) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke(); } for (let y = 0; y < H; y += 60) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); } vig(g, 0.25); },
    board: (g) => { grain(g, 0, 0, W, H, '#3c6650', { blot: 5, fine: 4, seed: 13 }); vig(g, 0.25); },
    black: (g) => { g.fillStyle = '#07080a'; g.fillRect(0, 0, W, H); },
  };
  C.tex = (n) => { if (!TEX[n]) { if (!MAKE[n]) throw new Error('없는 바탕: ' + n); const c = mk(); MAKE[n](c.getContext('2d')); TEX[n] = c; } return TEX[n]; };
  C.addTex = (n, f) => { MAKE[n] = f; };
  // ---------------------------------------------------------------- 사진·영상
  const IMG = {}, FILM = {};
  const film = (name, sec) => { const f = FILM[name]; if (!f) throw new Error('없는 영상: ' + name); const i = Math.max(0, Math.min(f.n - 1, Math.floor(sec * f.fps)));
    const q = window.__pendingLoads = window.__pendingLoads || [], get = (k) => { if (f.im[k]) return f.im[k]; const im = new Image(); q.push(new Promise((r) => { im.onload = im.onerror = () => r(); })); im.src = `${f.dir}/${String(k + 1).padStart(4, '0')}.jpg`; return (f.im[k] = im); };
    const im = get(i); for (let k = i + 1; k < Math.min(f.n, i + 6); k++) get(k); Object.keys(f.im).forEach((k) => { if (k < i - 8 || k > i + 20) delete f.im[k]; });
    return im.complete && im.naturalWidth ? im : null; };
  C.pic = (e, t) => { if (e.film) return film(e.film, (e.at || 0) + t * (e.rate || 1)); const im = IMG[e.img]; if (!im) throw new Error('없는 그림: ' + e.img); return im; };
  C.cover = (ctx, im, x, y, w, h, fx = 0.5, fy = 0.5, z = 1) => { if (!im) return; const iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height, k = Math.max(w / iw, h / ih) * z, sw = w / k, sh = h / k; ctx.drawImage(im, cl((iw - sw) * fx, 0, iw - sw), cl((ih - sh) * fy, 0, ih - sh), sw, sh, x, y, w, h); };
  const gradRect = (ctx, side, a) => { const g = { b: [0, H, 0, H * 0.38], t: [0, 0, 0, H * 0.5], l: [0, 0, W * 0.62, 0], r: [W, 0, W * 0.38, 0] }[side]; const q = ctx.createLinearGradient(...g); q.addColorStop(0, `rgba(6,8,12,${a})`); q.addColorStop(0.55, `rgba(6,8,12,${a * 0.55})`); q.addColorStop(1, 'rgba(6,8,12,0)'); ctx.fillStyle = q; ctx.fillRect(0, 0, W, H); };
  const back = (ctx, b, t, T, D) => {                                     // b: {tex} | {img|film, z:[1.02,1.08], fx, fy, dark, grad:'bl', ga, gray, blur, tint}
    if (b.tex) { ctx.drawImage(C.tex(b.tex), 0, 0); return; }
    const k = cl(t / Math.max(0.1, D)), z = Array.isArray(b.z) ? lerp(b.z[0], b.z[1], k) : (b.z || lerp(1.02, 1.075, k));
    const fx = Array.isArray(b.fx) ? lerp(b.fx[0], b.fx[1], k) : (b.fx ?? 0.5), fy = Array.isArray(b.fy) ? lerp(b.fy[0], b.fy[1], k) : (b.fy ?? 0.5);
    ctx.save(); const im = C.pic(b, t); ctx.fillStyle = '#111'; ctx.fillRect(0, 0, W, H);
    ctx.filter = `${b.gray ? 'grayscale(1) ' : ''}saturate(${b.sat ?? 0.92}) contrast(${b.con ?? 1.04}) brightness(${b.br ?? 1}) ${b.blur ? `blur(${b.blur}px)` : ''}`;
    C.cover(ctx, im, b.blur ? -40 : 0, b.blur ? -40 : 0, W + (b.blur ? 80 : 0), H + (b.blur ? 80 : 0), fx, fy, z); ctx.restore();
    if (b.tint) { ctx.fillStyle = b.tint; ctx.fillRect(0, 0, W, H); }
    ctx.fillStyle = `rgba(8,10,16,${b.dark ?? 0.16})`; ctx.fillRect(0, 0, W, H);
    [...(b.grad ?? 'b')].forEach((s) => gradRect(ctx, s, b.ga ?? 0.72));
  };
  // ---------------------------------------------------------------- 조각 (공용)
  const ENTER = { fade: 0.17, type: 0.25, slide: 0.27, stamp: 0.14, left: 0.27, right: 0.27, drop: 0.27, none: 0 };
  const draw = C.draw = (ctx, els, t, S) => { (els || []).forEach((e, i) => { const t0 = e.t || 0; if (t < t0 - 1e-6 || (e.te != null && t >= e.te + 0.18)) return; one(ctx, e, t - t0, { ...S, t }, i); }); };
  const one = (ctx, e, u, S) => {
    const f = K[e.k]; if (!f) throw new Error('없는 조각: ' + e.k);
    const en = e.in || (f.enter || 'fade'), d = e.ind || ENTER[en], p = d ? cl(u / d) : 1;
    let a = e.a ?? 1; if (e.te != null && S.t > e.te) a *= 1 - cl((S.t - e.te) / 0.18);
    const body = (g, show) => { g.save(); if (e.rot || e.sc) { const px = e.px ?? e.x ?? 0, py = e.py ?? e.y ?? 0; g.translate(px, py); g.rotate((e.rot || 0) * Math.PI / 180); const s = e.sc ? C.key(e.sc, u) : 1; g.scale(s, s); g.translate(-px, -py); } if (e.mv) g.translate(C.key(e.mv.map(([q, x]) => [q, x]), u), C.key(e.mv.map(([q, , y]) => [q, y]), u)); f(g, e, u, S, show); g.restore(); };
    if (p >= 1) { if (a >= 0.999) body(ctx, 1); else { const g = layer(); body(g, 1); ctx.save(); ctx.globalAlpha *= a; ctx.drawImage(g.canvas, 0, 0); ctx.restore(); free(); } return; }
    if (en === 'type' && f.reveal) { ctx.save(); ctx.globalAlpha *= a; body(ctx, Math.max(0.02, p)); ctx.restore(); return; }
    const g = layer(); body(g, 1); ctx.save(); ctx.globalAlpha *= a;
    if (en === 'stamp') { const q = eo(p), s = lerp(2.1, 1, q), cx = e.x || W / 2, cy = e.y || H / 2; ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy); ctx.globalAlpha *= cl(p * 2.2); ctx.filter = `blur(${(1 - q) * 7}px)`; ctx.drawImage(g.canvas, 0, 0); }
    else if (['slide', 'left', 'right', 'drop'].includes(en)) { const q = e5(p), q0 = e5(p - 0.13), L = e.dist || 620, v = { slide: [0, 1], drop: [0, -1], left: [-1, 0], right: [1, 0] }[en], off = (1 - q) * L, sp = (q - q0) * L * 0.9; ctx.translate(v[0] * off, v[1] * off); smear(ctx, g.canvas, v[0] * sp, v[1] * sp); }
    else { ctx.globalAlpha *= p; ctx.filter = `blur(${(1 - p) * 9}px)`; ctx.drawImage(g.canvas, 0, 0); }
    ctx.restore(); free();
  };
  const reg = (n, f, o = {}) => { K[n] = Object.assign(f, o); };
  reg('t', (c, e, u, S, show) => { let q = e; if (e.cnt) { const k = eo(u / (e.cd || 0.7)), v = lerp(e.cnt[0], e.cnt[1], k), d = e.dec || 0, n = v.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d }); q = { ...e, runs: (e.runs || [{ s: e.s }]).map((r) => ({ ...r, s: r.s.replace('#', n) })) }; } C.text(c, { ...q, o: e.o ?? S.photo }, show); }, { reveal: 1 });
  reg('src', (c, e, u, S, show) => { const sz = e.size || 30, w = C.measure(e.s, 'mid', sz) + 28, x = e.al === 'r' ? e.x - w : e.al === 'c' ? e.x - w / 2 : e.x; c.fillStyle = 'rgba(14,16,20,0.86)'; const ww = show < 1 ? w * Math.min(1, show * 1.15) : w; c.fillRect(x, e.y - sz * 0.8, ww, sz * 1.62); C.text(c, { s: e.s, x: x + 14, y: e.y, size: sz, f: 'mid', c: 'w' }, show); }, { enter: 'type', reveal: 1 });
  reg('tag', (c, e, u, S, show) => { const sz = e.size || 50, w = C.measure(e.s, e.f || 'sans', sz) + sz * 0.62, x = e.al === 'r' ? e.x - w : e.al === 'c' ? e.x - w / 2 : e.x; c.save(); shade(c, 10, 5, 0.3); c.fillStyle = col(e.bg || 'y'); c.fillRect(x, e.y - sz * 0.72, w * Math.min(1, show * 1.1), sz * 1.44); c.restore(); C.text(c, { s: e.s, x: x + sz * 0.3, y: e.y, size: sz, f: e.f || 'sans', c: e.c || (['y', '#fff', 'w'].includes(e.bg || 'y') ? 'k' : 'w') }, show); }, { enter: 'type', reveal: 1 });
  reg('rect', (c, e) => { if (e.sh) shade(c); c.fillStyle = col(e.c || 'k'); rr(c, e.x, e.y, e.w, e.h, e.r || 0); c.fill(); noSh(c); });
  reg('bar', (c, e, u) => { const k = e.to ? 1 : eio(u / (e.d || 0.8)), h = e.to ? C.key(e.to, u) : e.h * k; c.fillStyle = col(e.c || 'r'); c.fillRect(e.x, e.y - h, e.w, h); }, { enter: 'none' });                     // 아래에서 자람 (y = 바닥)
  reg('hbar', (c, e, u) => { const w = e.to ? C.key(e.to, u) : e.w * eio(u / (e.d || 0.8)); c.fillStyle = col(e.c || 'r'); c.fillRect(e.x, e.y, w, e.h); }, { enter: 'none' });
  reg('line', (c, e, u) => { const P = e.pts, k = e.d === 0 ? 1 : (e.ease === 'lin' ? cl(u / (e.d || 1)) : eio(u / (e.d || 1))); let L = 0; const seg = P.slice(1).map((p, i) => { const l = Math.hypot(p[0] - P[i][0], p[1] - P[i][1]); L += l; return l; }); let left = L * k, last = P[0]; c.save(); c.lineJoin = c.lineCap = 'round'; c.strokeStyle = col(e.c || 'r'); c.lineWidth = e.w || 9; if (e.dash) c.setLineDash(e.dash); c.beginPath(); c.moveTo(...P[0]); const Q = [P[0]]; for (let i = 0; i < seg.length && left > 0; i++) { const q = Math.min(1, left / seg[i]); last = [lerp(P[i][0], P[i + 1][0], q), lerp(P[i][1], P[i + 1][1], q)]; c.lineTo(...last); Q.push(last); left -= seg[i]; } c.stroke(); if (e.fill != null) { c.setLineDash([]); c.globalAlpha *= 0.2; c.fillStyle = col(e.c || 'r'); c.beginPath(); Q.forEach((p, i) => i ? c.lineTo(...p) : c.moveTo(...p)); c.lineTo(last[0], e.fill); c.lineTo(P[0][0], e.fill); c.fill(); c.globalAlpha /= 0.2; } if (e.dot) { c.setLineDash([]); c.fillStyle = col(e.dc || e.c || 'r'); c.strokeStyle = '#fff'; c.lineWidth = 4; c.beginPath(); c.arc(...last, e.dot, 0, 7); c.fill(); c.stroke(); } c.restore(); }, { enter: 'none' });
  reg('dot', (c, e) => { c.fillStyle = col(e.c || 'y'); c.strokeStyle = 'rgba(0,0,0,0.5)'; c.lineWidth = 4; c.beginPath(); c.arc(e.x, e.y, e.r || 14, 0, 7); c.fill(); if (e.o !== 0) c.stroke(); });
  reg('arrow', (c, e, u) => { const k = eio(u / (e.d || 0.35)), x = lerp(e.x, e.x2, k), y = lerp(e.y, e.y2, k), a = Math.atan2(e.y2 - e.y, e.x2 - e.x), s = e.s || 24; c.strokeStyle = c.fillStyle = col(e.c || 'y'); c.lineWidth = e.w || 9; c.beginPath(); c.moveTo(e.x, e.y); c.lineTo(x - Math.cos(a) * s * 0.8, y - Math.sin(a) * s * 0.8); c.stroke(); c.save(); c.translate(x, y); c.rotate(a); c.beginPath(); c.moveTo(0, 0); c.lineTo(-s * 1.3, -s * 0.8); c.lineTo(-s * 1.3, s * 0.8); c.fill(); c.restore(); }, { enter: 'none' });
  reg('strike', (c, e, u) => { const k = eo(u / 0.2); c.strokeStyle = col(e.c || 'r'); c.lineWidth = e.w || 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(e.x, e.y); c.lineTo(lerp(e.x, e.x2, k), lerp(e.y, e.y2 ?? e.y - 10, k)); c.stroke(); }, { enter: 'none' });
  reg('ring', (c, e, u) => { const k = eio(u / (e.d || 0.45)); c.strokeStyle = col(e.c || 'r'); c.lineWidth = e.lw || 8; c.lineCap = 'round'; c.beginPath(); for (let i = 0; i <= 60 * k; i++) { const a = -2.5 + (i / 60) * 6.7, r = 1 + 0.035 * Math.sin(a * 2.3) + i * 0.0007; const X = e.x + Math.cos(a) * e.rx * r, Y = e.y + Math.sin(a) * e.ry * r; i ? c.lineTo(X, Y) : c.moveTo(X, Y); } c.stroke(); }, { enter: 'none' });
  reg('mark', (c, e, u) => { const k = eio(u / (e.d || 0.35)); c.save(); c.globalCompositeOperation = e.mul === 0 ? 'source-over' : 'multiply'; c.fillStyle = e.c ? col(e.c) : '#ffd84a'; c.fillRect(e.x, e.y, e.w * k, e.h); c.restore(); }, { enter: 'none' });
  reg('stamp', (c, e) => { const sz = e.size || 92, w = C.measure(e.s, 'sans', sz) + sz * 0.7, h = sz * 1.5; c.save(); c.translate(e.x, e.y); c.rotate((e.r ?? -5) * Math.PI / 180); c.strokeStyle = c.fillStyle = col(e.c || 'r'); c.lineWidth = sz * 0.07; c.strokeRect(-w / 2, -h / 2, w, h); c.lineWidth = sz * 0.02; c.strokeRect(-w / 2 + sz * 0.1, -h / 2 + sz * 0.1, w - sz * 0.2, h - sz * 0.2); C.text(c, { s: e.s, x: 0, y: 0, size: sz, al: 'c', c: e.c || 'r' }); c.restore(); }, { enter: 'stamp' });
  reg('tri', (c, e) => { const s = e.s || 40; c.fillStyle = col(e.c || 'r'); c.save(); c.translate(e.x, e.y); c.rotate({ u: 0, r: 90, d: 180, l: 270 }[e.dir || 'u'] * Math.PI / 180); c.beginPath(); c.moveTo(0, -s * 0.8); c.lineTo(s, s * 0.8); c.lineTo(-s, s * 0.8); c.fill(); c.restore(); });
  const sheetTex = {};
  const sheet = C.sheet = (c, x, y, w, h, base = '#f3efe4', r = 0) => { const k = base + w + 'x' + h; if (!sheetTex[k]) { const q = mk(Math.ceil(w), Math.ceil(h)), g = q.getContext('2d'); grain(g, 0, 0, Math.ceil(w), Math.ceil(h), base, { blot: 4, fine: 4, seed: 41 }); const v = g.createLinearGradient(0, 0, w, h); v.addColorStop(0, 'rgba(255,255,255,0.12)'); v.addColorStop(1, 'rgba(70,50,20,0.1)'); g.fillStyle = v; g.fillRect(0, 0, w, h); sheetTex[k] = q; } c.save(); shade(c); c.fillStyle = base; rr(c, x, y, w, h, r); c.fill(); noSh(c); c.clip(); c.drawImage(sheetTex[k], x, y); c.restore(); };
  reg('card', (c, e, u, S) => { const x = e.x - e.w / 2, y = e.y - e.h / 2; sheet(c, x, y, e.w, e.h, e.bg || '#f3efe4', e.r || 0); if (e.hd) { c.fillStyle = col(e.hc || 'n'); c.fillRect(x, y, e.w, e.hh || 78); C.text(c, { s: e.hd, x: e.ha === 'c' ? e.x : x + 34, y: y + (e.hh || 78) / 2, size: e.hs || 42, c: 'w', f: e.hf || 'sans', al: e.ha || 'l' }); } if (e.edge) { c.strokeStyle = col(e.edge); c.lineWidth = e.ew || 16; c.strokeRect(x, y, e.w, e.h); } c.save(); c.translate(x, y); draw(c, e.els, u, { ...S, photo: 0 }); c.restore(); }, { enter: 'slide' });      // els 좌표 = 카드 왼쪽 위 기준, 시각 = 카드가 나온 뒤
  reg('pola', (c, e, u) => { const x = e.x - e.w / 2, y = e.y - e.h / 2, m = 18, b = e.cap ? 84 : 18; sheet(c, x, y, e.w, e.h, '#f6f1e4'); c.save(); c.beginPath(); c.rect(x + m, y + m, e.w - 2 * m, e.h - m - b); c.clip(); if (e.gray) c.filter = 'grayscale(1)'; C.cover(c, C.pic(e, u), x + m, y + m, e.w - 2 * m, e.h - m - b, e.fx ?? 0.5, e.fy ?? 0.5, lerp(1.02, 1.07, cl(u / 6))); c.restore(); if (e.cap) C.text(c, { s: e.cap, x: e.x, y: y + e.h - b / 2, size: e.cs || 42, f: 'serif', c: 'k', al: 'c', maxW: e.w - 50 }); }, { enter: 'left' });
  reg('tank', (c, e, u, S) => { const lv = C.key(e.lv, u), x = e.x, y = e.y, w = e.w, h = e.h, top = y + h * (1 - lv), A = e.wave ?? 7; c.save(); c.beginPath(); c.moveTo(x, y + h); for (let i = 0; i <= 40; i++) c.lineTo(x + w * i / 40, top + Math.sin(i / 40 * 9 + S.T * 2.6) * A * (lv > 0.01 ? 1 : 0)); c.lineTo(x + w, y + h); c.closePath(); c.fillStyle = col(e.c || 'R'); c.fill(); c.strokeStyle = col(e.ec || 'n'); c.lineWidth = e.lw || 12; c.lineJoin = 'miter'; c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + h); c.lineTo(x + w, y + h); c.lineTo(x + w, y); c.stroke(); c.restore(); }, { enter: 'none' });
  reg('pic', (c, e, u) => { c.save(); rr(c, e.x - e.w / 2, e.y - e.h / 2, e.w, e.h, e.r || 0); c.clip(); c.filter = `${e.gray ? 'grayscale(1) ' : ''}brightness(${e.br ?? 1})`; C.cover(c, C.pic(e, u), e.x - e.w / 2, e.y - e.h / 2, e.w, e.h, e.fx ?? 0.5, e.fy ?? 0.5, lerp(1.02, 1.08, cl(u / 6))); c.filter = 'none'; if (e.dark) { c.fillStyle = `rgba(8,10,16,${e.dark})`; c.fillRect(0, 0, W, H); } c.restore(); }, { enter: 'none' });                                                         // 나눈 화면의 한쪽 · 물건 속 그림
  reg('fn', (c, e, u, S) => { }, {});
  // ---------------------------------------------------------------- 장면·넘김
  let D = null; const qblur = {};
  const shotAt = (ctx, i, t) => {
    const s = D.shots[i], u = t - s.t0, L = s.t1 - s.t0, S = { T: t, shot: s, photo: !!(s.bg.img || s.bg.film || s.bg.q), C };
    ctx.save();
    if (s.bg.q) { if (!qblur[i]) { const g = layer(), b = mk(480, 270), h = b.getContext('2d'); if (i) shotAt(g, i - 1, s.t0 - 0.02); h.filter = 'blur(9px) brightness(0.3) saturate(0.7)'; h.drawImage(g.canvas, -12, -7, 504, 284); free(); qblur[i] = b; } ctx.imageSmoothingQuality = 'high'; ctx.drawImage(qblur[i], 0, 0, W, H); }
    else {
      const z = s.cam ? 1 : lerp(1, 1.016, cl(u / Math.max(2, L)));
      if (s.cam) { const x = C.key(s.cam.map((k) => [k[0], k[1]]), u), y = C.key(s.cam.map((k) => [k[0], k[2]]), u), zz = C.key(s.cam.map((k) => [k[0], k[3]]), u); ctx.translate(W / 2, H / 2); ctx.scale(zz, zz); ctx.translate(-x, -y); }
      else if (s.bg.tex) { ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-W / 2, -H / 2); }
      back(ctx, s.bg, u, t, L);
    }
    draw(ctx, s.els, u, S); ctx.restore();
  };
  const TD = C.TD = { whip: 0.24, peel: 0.3, dissolve: 0.34, push: 0.3, strips: 0.4, black: 0.42 };
  const world = (ctx, t) => {
    let i = D.shots.findIndex((s) => t < s.t1); if (i < 0) i = D.shots.length - 1;
    const s = D.shots[i], tr = s.trans || 'cut', d = TD[tr], p = d ? (t - s.t0) / d : 1, nx = D.shots[i + 1];
    if (p < 1 && i && tr !== 'black') {
      const A = layer(), B = layer(); shotAt(A, i - 1, t); shotAt(B, i, t);
      if (tr === 'dissolve') { ctx.drawImage(A.canvas, 0, 0); ctx.globalAlpha = eio(p); ctx.drawImage(B.canvas, 0, 0); ctx.globalAlpha = 1; }
      else if (tr === 'whip' || tr === 'push') { const v = tr === 'whip' ? [1, 0] : [0, 1], L = tr === 'whip' ? W : H, q = eio(p), sp = Math.min(260, Math.abs(eio(p + 0.07) - eio(p - 0.07)) * L * 0.55); const g = layer(); g.drawImage(A.canvas, -v[0] * L * q, -v[1] * L * q); g.drawImage(B.canvas, v[0] * L * (1 - q), v[1] * L * (1 - q)); smear(ctx, g.canvas, v[0] * sp, v[1] * sp); free(); }
      else if (tr === 'strips') { ctx.drawImage(A.canvas, 0, 0); const n = 8, h = H / n; for (let k = 0; k < n; k++) { const q = eio(p * 1.5 - k * 0.07), y = k * h, hh = h * q; if (hh > 0) { ctx.drawImage(B.canvas, 0, y, W, hh, 0, y, W, hh); if (q < 1) { ctx.fillStyle = '#fff'; ctx.fillRect(0, y + hh - 5, W, 7); } } } }
      else if (tr === 'peel') {                                           // 오른쪽 아래에서 말려 올라가는 종이: 접는 선을 대각선으로 밀고, 넘어간 쪽은 뒤집어 그림
        const q = eio(p), nx0 = 0.86, ny0 = 0.51, far = W * nx0 + H * ny0, k = lerp(far, -far * 0.35, q); const side = (g, sgn) => { g.beginPath(); const cx = nx0 * k, cy = ny0 * k, dx = -ny0, dy = nx0; g.moveTo(cx + dx * 4000, cy + dy * 4000); g.lineTo(cx - dx * 4000, cy - dy * 4000); g.lineTo(cx - dx * 4000 + sgn * nx0 * 6000, cy - dy * 4000 + sgn * ny0 * 6000); g.lineTo(cx + dx * 4000 + sgn * nx0 * 6000, cy + dy * 4000 + sgn * ny0 * 6000); g.closePath(); };
        ctx.drawImage(B.canvas, 0, 0); ctx.save(); side(ctx, -1); ctx.clip(); ctx.drawImage(A.canvas, 0, 0); ctx.restore();
        ctx.save(); side(ctx, -1); ctx.clip(); const a = 1 - 2 * nx0 * nx0, b = -2 * nx0 * ny0, dd = 1 - 2 * ny0 * ny0; ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 50; ctx.transform(a, b, b, dd, 2 * k * nx0, 2 * k * ny0); ctx.filter = 'brightness(0.72)'; ctx.drawImage(A.canvas, 0, 0); ctx.restore();
      }
      free(2);
    } else shotAt(ctx, i, t);
    if (tr === 'black' && p < 1) { ctx.fillStyle = `rgba(0,0,0,${1 - eo(p)})`; ctx.fillRect(0, 0, W, H); }
    if (nx && nx.trans === 'black' && t > s.t1 - 0.42) { ctx.fillStyle = `rgba(0,0,0,${cl((t - s.t1 + 0.42) / 0.34)})`; ctx.fillRect(0, 0, W, H); }
  };
  const chapters = (ctx, t) => (D.chaps || []).forEach((h) => {           // 가운데 질문 → 작아지며 왼쪽 위 꼬리표
    if (t < h.q0 || t >= h.t1) return; const k = h.chip ? 1 : eio((t - h.q1) / 0.36), g = layer();
    const a = cl((t - h.q0 - 0.16) / 0.2), b = cl((t - h.q0 - 0.42) / 0.25), full = (q) => { C.text(q, { s: h.y, x: W / 2, y: 448, size: 128, f: 'serif', c: 'y', al: 'c' }); q.globalAlpha = b; C.text(q, { s: h.q, x: W / 2, y: 594, size: 92, f: 'serif', c: 'c', al: 'c', maxW: 1640 }); q.globalAlpha = 1; };
    if (k < 1) { full(g); const s = lerp(1, 0.3, k), o = k ? (eio((t - h.q1 + 0.05) / 0.36) - k) * 480 : 0; ctx.save(); ctx.globalAlpha = a * (1 - cl((k - 0.75) * 4)); ctx.translate(lerp(0, 40, k), lerp(0, -70, k)); ctx.scale(s, s); smear(ctx, g.canvas, 0, o); ctx.restore(); }
    if (k > 0.75) { const sz = 40, wy = C.measure(h.y, 'sans', sz), wq = C.measure(h.q, 'sans', sz); ctx.save(); ctx.globalAlpha = h.chip ? cl((t - h.q0) / 0.25) : cl((k - 0.75) * 4); ctx.fillStyle = 'rgba(14,16,20,0.88)'; ctx.fillRect(40, 20, wy + wq + 54, 68); C.text(ctx, { s: h.y, x: 58, y: 54, size: sz, c: 'y', id: 'chip' }); C.text(ctx, { s: h.q, x: 70 + wy, y: 54, size: sz, c: 'w', id: 'chip' }); ctx.restore(); }
    free();
  });
  const captions = (ctx, t) => { const c = (D.caps || []).find((x) => t >= x.t0 && t < x.t1); if (!c) return; const sz = 60, w = c.w || (c.w = C.measure(c.s, 'sans', sz)), x = (W - w) / 2, p = cl((t - c.t0) / 0.2); ctx.fillStyle = 'rgba(13,15,20,0.9)'; ctx.fillRect(x - 26, 944, w + 52, 86); C.text(ctx, { s: c.s, x, y: 987, size: sz, c: 'w', id: 'cap' }, p < 1 ? Math.max(0.03, p) : 1); };
  M.scenes.cut = {
    async init(d) {
      D = d; Object.keys(qblur).forEach((k) => delete qblur[k]);
      await Promise.all(Object.entries(d.images || {}).map(([k, src]) => new Promise((res, rej) => { const im = new Image(); im.onload = () => { IMG[k] = im; res(); }; im.onerror = () => rej(new Error('그림을 못 불러옴: ' + src)); im.src = src; })));
      Object.entries(d.footage || {}).forEach(([k, f]) => { FILM[k] = { ...f, im: {} }; });
      const bad = new Set(); const walk = (L) => (L || []).forEach((e) => { if (!K[e.k]) bad.add(e.k); walk(e.els); }); d.shots.forEach((s) => walk(s.els)); if (bad.size) throw new Error('없는 물건: ' + [...bad].join(', '));
      return { duration: d.total, sfx: d.sfx || [], plan: d.plan || [], cues: [], bgm: d.bgm !== false, intro: 1, animEnd: d.total };
    },
    frame(ctx, t) { pi = 0; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); world(ctx, t); chapters(ctx, t); captions(ctx, t); },
  };
  window.__cutrec = (t) => { C.rec = []; M.ctx.save(); M.scene.frame(M.ctx, t); M.ctx.restore(); const r = C.rec; C.rec = null; return r; };
})();
