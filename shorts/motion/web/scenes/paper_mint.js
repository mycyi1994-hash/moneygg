// scenes/paper_mint.js — 지폐 판화 판(look='mint') 전용 덮어쓰기 (2026-11-13, 경제 롱폼 고유 판)
//   nx_cine  사진·옛 영상 → 지폐 초상화 같은 '선 판화': 밝기에 따라 굵어지는 물결 가로선 + 어두운 곳 빗금, 가장자리는 선이 가늘어져 종이로 사라짐.
//            처음 나올 때는 위에서 아래로 한 줄씩 새겨지며(조각칼 불빛) 드러남. ink: 'green'(기본, 현대 사진) · 'sepia'(옛 사진·옛 영상)
//   nx_space 별 하늘 → '바탕 인쇄'(무지개 색 띠·물결 선반 무늬·큰 기요셰 메달, 천천히 흐름) · shade 어두운 그늘 → 종이색 베일 · nx_const 별자리 → 잉크 점과 선
//   그 밖의 판에서는 원래 그림 그대로 (X.L.mint 일 때만 바뀜).
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2;
  X.override('nx_cine', 'nx_space', 'shade', 'nx_const', 'nxana_num');   // 일부러 덮어씀: 지폐 판이면 판화로, 아니면 원래 부품(orig)으로 넘김
  const INK = { sepia: [75, 50, 32] };
  const IK = (a) => X.IK(a), OC = (a) => X.OC(a), I2 = (a) => X.I2(a);
  const inkOf = (n) => INK[n] || X.MINT.inkRGB.split(',').map(Number);   // 'green' = 지금 테마의 잉크
  const orig = { cine: D.nx_cine, space: D.nx_space, shade: D.shade, cnst: D.nx_const, num: D.nxana_num };
  let SC = null;                                                    // 밝기 표본용 작은 캔버스 (다시 씀)
  const cache = new Map();

  function sample(src, sx, sy, sw, sh, gw, gh) {
    if (!SC) SC = document.createElement('canvas');
    if (SC.width !== gw || SC.height !== gh) { SC.width = gw; SC.height = gh; }
    const c = SC.getContext('2d', { willReadFrequently: true });
    c.fillStyle = '#fff'; c.fillRect(0, 0, gw, gh);
    c.drawImage(src, sx, sy, sw, sh, 0, 0, gw, gh);
    const d = c.getImageData(0, 0, gw, gh).data, L = new Float32Array(gw * gh);
    let lo = 1, hi = 0;
    for (let i = 0, p = 0; i < d.length; i += 4, p++) { const v = (0.299 * d[i] + 0.587 * d[i + 1] + 0.114 * d[i + 2]) / 255; L[p] = v; }
    const sorted = Array.from(L).sort((a, b) => a - b);             // 자동 대비 (2%~98%)
    lo = sorted[Math.floor(sorted.length * 0.02)]; hi = sorted[Math.floor(sorted.length * 0.98)];
    const span = Math.max(0.15, hi - lo);
    for (let p = 0; p < L.length; p++) L[p] = Math.min(1, Math.max(0, (L[p] - lo) / span));
    return L;
  }
  function cropOf(img, W, H, z, fx, fy) {                         // 화면 비율에 맞게 자르는 원본 영역 (cover) + 확대
    const iw = img.videoWidth || img.naturalWidth || img.width, ih = img.videoHeight || img.naturalHeight || img.height;
    const ir = iw / ih, r = W / H;
    let sw = iw, sh = ih;
    if (ir > r) sw = ih * r; else sh = iw / r;
    sw /= z; sh /= z;
    return [(iw - sw) * (fx == null ? 0.5 : fx), (ih - sh) * (fy == null ? 0.5 : fy), sw, sh];
  }
  // 선 판화를 W×H 캔버스에 그림
  function engrave(src, crop, W, H, o) {
    const sp = o.sp || Math.max(4.2, Math.min(7.5, W / 230)), step = o.step || 3;
    const gw = Math.max(48, Math.round(W / 3)), gh = Math.max(32, Math.round(H / 3));
    const L = sample(src, crop[0], crop[1], crop[2], crop[3], gw, gh);
    const lum = (x, y) => { const gx = Math.min(gw - 1, Math.max(0, Math.round(x / W * (gw - 1)))), gy = Math.min(gh - 1, Math.max(0, Math.round(y / H * (gh - 1)))); return L[gy * gw + gx]; };
    const fe = o.feather == null ? 0.18 : o.feather;
    const ss = (e0, e1, v) => { const u = Math.min(1, Math.max(0, (v - e0) / (e1 - e0))); return u * u * (3 - 2 * u); };
    const fade = (x, y) => (fe <= 0 ? 1 : ss(0, fe * W, Math.min(x, W - x)) * ss(0, fe * H, Math.min(y, H - y)));
    const out = document.createElement('canvas'); out.width = Math.ceil(W); out.height = Math.ceil(H);
    const c = out.getContext('2d'), [r, g, b] = inkOf(o.ink);
    c.fillStyle = `rgb(${r},${g},${b})`;
    let row = 0;
    for (let y = sp / 2; y < H; y += sp, row++) {                  // 1) 밝기에 따라 굵어지는 물결 가로선
      const top = [], bot = [];
      for (let x = 0; x <= W + step; x += step) {
        const xx = Math.min(W, x), v = lum(xx, y), f = fade(xx, y);
        const th = sp * (o.weight || 0.95) * Math.pow(1 - v, o.gamma || 1.15) * f;
        const yy = y + Math.sin(xx * 0.017 + row * 0.33) * sp * 0.22;
        top.push(xx, yy - th / 2); bot.push(xx, yy + th / 2);
      }
      c.beginPath(); c.moveTo(top[0], top[1]);
      for (let i = 2; i < top.length; i += 2) c.lineTo(top[i], top[i + 1]);
      for (let i = bot.length - 2; i >= 0; i -= 2) c.lineTo(bot[i], bot[i + 1]);
      c.closePath(); c.fill();
    }
    const ang = -0.62, ca = Math.cos(ang), sa = Math.sin(ang), sp2 = sp * 1.35, diag = Math.hypot(W, H);   // 2) 어두운 곳에만 비스듬한 빗금
    c.strokeStyle = `rgba(${r},${g},${b},0.85)`; c.lineCap = 'butt';
    for (let d = -diag; d < diag; d += sp2) {
      let prev = null;
      for (let u = -diag; u < diag; u += step * 2) {
        const x = W / 2 + u * ca - d * sa, y = H / 2 + u * sa + d * ca;
        if (x < 0 || y < 0 || x > W || y > H) { prev = null; continue; }
        const v = lum(x, y), th = Math.max(0, 0.42 - v) * sp * 1.1 * fade(x, y);
        if (th > 0.25 && prev) { c.lineWidth = th; c.beginPath(); c.moveTo(prev[0], prev[1]); c.lineTo(x, y); c.stroke(); }
        prev = th > 0.25 ? [x, y] : null;
      }
    }
    return out;
  }
  function frameLines(ctx, w, h, a) {                             // 지폐 초상 틀: 가는 두 줄 + 모서리 작은 장미
    ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = IK(0.55); ctx.lineWidth = 1.4;
    ctx.strokeRect(-w / 2 - 10, -h / 2 - 10, w + 20, h + 20);
    ctx.strokeStyle = OC(0.5); ctx.lineWidth = 0.9; ctx.strokeRect(-w / 2 - 17, -h / 2 - 17, w + 34, h + 34);
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => { ctx.lineWidth = 0.7; X.rosette(ctx, sx * (w / 2 + 14), sy * (h / 2 + 14), 15, 5, 9, 180, 0); });
    ctx.restore();
  }

  // 지폐 초상 타원 틀 (it.oval): 뒤 = 종이색 타원 바탕 + 타원 기요셰 띠(천천히 돎), 앞 = 가는 두 줄 테
  function ovalFrame(ctx, w, h, a, t, back) {
    ctx.save(); ctx.globalAlpha *= a;
    if (back) {
      ctx.fillStyle = 'rgba(244,238,224,0.9)'; ctx.beginPath(); ctx.ellipse(0, 0, w / 2 + 46, h / 2 + 46, 0, 0, TAU); ctx.fill();
      ctx.save(); ctx.scale(1, h / w); ctx.lineWidth = 0.7;
      for (let q = 0; q < 9; q++) { const R = w / 2 + 40 - q * 4, rr = R / 64; ctx.strokeStyle = q % 3 ? IK(0.30) : OC(0.45); X.rosette(ctx, 0, 0, R, rr, rr * 0.85, 2600, t * 0.02 * (q % 2 ? 1 : -1) + q * 0.05); }
      ctx.restore();
    } else {
      ctx.strokeStyle = IK(0.75); ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(0, 0, w / 2 + 4, h / 2 + 4, 0, 0, TAU); ctx.stroke();
      ctx.strokeStyle = OC(0.7); ctx.lineWidth = 1.1; ctx.beginPath(); ctx.ellipse(0, 0, w / 2 + 10, h / 2 + 10, 0, 0, TAU); ctx.stroke();
      ctx.strokeStyle = IK(0.6); ctx.lineWidth = 1.4; ctx.beginPath(); ctx.ellipse(0, 0, w / 2 + 48, h / 2 + 48, 0, 0, TAU); ctx.stroke();
    }
    ctx.restore();
  }

  D.nx_cine = (ctx, it, k, age, info) => {
    if (!X.L.mint) return orig.cine(ctx, it, k, age, info);
    const w = it.w || 1400, h = it.h || 780, kb = M.ease.inOutSine(seg(age, 0, it.kb || 9));
    const zz = it.zoom || [1.0, 1.08], z0 = zz[0], z = M.lerp(zz[0], zz[1], kb);
    const ink = it.ink || (it.clip ? 'sepia' : 'green'), full = w >= 1800 && h >= 800;
    const fin = it.fin == null ? 1.0 : it.fin, cont = fin <= 0.06;
    let canvas = null, scale = 1;
    if (it.clip) {                                                  // 옛 영상: 프레임마다 새김 (조금 작게 새겨 키움)
      const cl = X.clips && X.clips[it.clip]; if (!cl) return;
      const raw = Math.floor(Math.max(0, age) * cl.fps * (it.rate || 1)), fi = it.loop ? raw % cl.n : Math.min(cl.n - 1, raw);
      const im = cl.get(fi); if (!im || !im.width) return;
      const ew = Math.round(w * 0.6), eh = Math.round(h * 0.6);
      canvas = engrave(im, cropOf(im, ew, eh, z, it.fx, it.fy), ew, eh, { ink, feather: full ? 0.06 : (it.feather == null ? 0.18 : it.feather), sp: Math.max(3.6, ew / 230),
        weight: full ? 0.74 : 0.9, gamma: full ? 1.45 : 1.2 });
      scale = w / ew;
    } else {
      const img = X.imgs[it.img]; if (!img) return;
      const key = `${it.img}|${w}|${h}|${z0}|${it.fx}|${it.fy}|${ink}|${full}|${it.feather}|${ink === 'sepia' ? '' : X.MINT.name}`;
      if (!cache.has(key)) cache.set(key, engrave(img, cropOf(img, w, h, z0, it.fx, it.fy), w, h, { ink, feather: full ? 0.06 : (it.feather == null ? 0.18 : it.feather),
        weight: full ? 0.74 : 0.95, gamma: full ? 1.4 : 1.15 }));
      canvas = cache.get(key); scale = z / z0;                        // 켄 번즈: 새긴 판을 천천히 키움
    }
    const rv = cont ? 1 : M.ease.inOutSine(seg(age, 0, Math.max(0.5, Math.min(1.2, fin * 1.1))));   // 위에서 아래로 새겨지며 드러남
    if (it.oval) ovalFrame(ctx, w, h, cont ? 1 : seg(age, 0, 0.9), info ? info.t : age, true);
    ctx.save(); if (full) ctx.globalAlpha *= 0.68;                  // 화면 가득 판화는 종이가 비치게 (글이 읽히게)
    ctx.beginPath(); if (it.oval) ctx.ellipse(0, 0, w / 2, h / 2, 0, 0, TAU); else ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    if (rv < 1) { ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h * rv); ctx.clip(); }
    ctx.scale(scale, scale); ctx.drawImage(canvas, -canvas.width / 2, -canvas.height / 2); ctx.restore();
    if (rv < 1) {                                                   // 조각칼 불빛 (새기는 줄)
      const y = -h / 2 + h * rv, g = ctx.createLinearGradient(-w / 2, 0, w / 2, 0);
      g.addColorStop(0, OC(0)); g.addColorStop(0.5, OC(0.55)); g.addColorStop(1, OC(0));
      ctx.fillStyle = g; ctx.fillRect(-w / 2, y - 1.5, w, 3);
    }
    if (it.oval) ovalFrame(ctx, w, h, cont ? 1 : seg(age, 0.2, 0.9), info ? info.t : age, false);
    else if (!full && it.frame !== false) frameLines(ctx, w, h, cont ? 1 : seg(age, 0.2, 0.9));
  };
  X.SELF.nx_cine = 0.01;

  // nx_space (어두운 판의 별 하늘 바탕) → 지폐 판: '바탕 인쇄' — 지폐 뒤에 깔린 무지개 색 띠 + 가는 물결선(선반 무늬) + 큰 기요셰 메달.
  //   손그림 장면이 빈 종이처럼 보이지 않게 하는 바탕 (그림·글 밑에 옅게). 무늬가 아주 천천히 옆으로 흘러 화면이 멈춰 보이지 않음.
  function underprint(seed, w, h) {
    const key = `up${seed}_${w}_${h}_${X.MINT.name}`;
    if (cache.has(key)) return cache.get(key);
    const c = document.createElement('canvas'); c.width = w; c.height = h;
    const g = c.getContext('2d'), r = M.rng(seed * 31 + 7);
    const tint = g.createLinearGradient(0, 0, w, h);                // 무지개 인쇄: 옅은 녹색 → 황토 → 녹색
    tint.addColorStop(0, I2(0.10)); tint.addColorStop(0.5, OC(0.07)); tint.addColorStop(1, I2(0.10));
    g.fillStyle = tint; g.fillRect(0, 0, w, h);
    g.lineWidth = 0.9;                                              // 선반 무늬: 가로 물결선, 진폭이 천천히 부풀었다 줄어듦
    const f1 = 0.011 + r() * 0.004, f2 = 0.0021 + r() * 0.001, ph0 = r() * 6;
    for (let y = -20, row = 0; y < h + 20; y += 11, row++) {
      g.strokeStyle = row % 4 === 0 ? IK(0.12) : I2(0.075); g.beginPath();
      for (let x = 0; x <= w; x += 6) {
        const amp = 7 + 6 * Math.sin(x * f2 + y * 0.004 + ph0);
        const yy = y + amp * Math.sin(x * f1 + row * 0.38);
        x ? g.lineTo(x, yy) : g.moveTo(x, yy);
      }
      g.stroke();
    }
    const side = seed % 2 ? 0.74 : 0.26, mx = w * side, my = h * (0.46 + (r() - 0.5) * 0.1);   // 큰 메달 (지폐의 비침 무늬 자리)
    g.fillStyle = 'rgba(241,234,219,0.35)'; g.beginPath(); g.arc(mx, my, 330, 0, TAU); g.fill();
    g.lineWidth = 0.6;                                               // 고리 없는 매끈한 물결 고리를 촘촘히 겹쳐 띠로 (진짜 기요셰처럼)
    for (let q = 0; q < 16; q++) { const R = 312 - q * 5, rr = R / 48; g.strokeStyle = IK(0.10 + (q % 4 === 0 ? 0.04 : 0)); X.rosette(g, mx, my, R, rr, rr * 0.85, 3200, q * 0.07); }
    for (let q = 0; q < 10; q++) { const R = 196 - q * 4, rr = R / 30; g.strokeStyle = OC(0.10); X.rosette(g, mx, my, R, rr, rr * 0.8, 2400, q * 0.11); }
    g.strokeStyle = OC(0.16); g.lineWidth = 1.1; g.beginPath(); g.arc(mx, my, 330, 0, TAU); g.stroke();
    g.strokeStyle = IK(0.10); g.lineWidth = 0.8; g.beginPath(); g.arc(mx, my, 340, 0, TAU); g.stroke();
    cache.set(key, c); return c;
  }
  D.nx_space = (ctx, it, k, age, info) => {
    if (!X.L.mint) return orig.space(ctx, it, k, age, info);
    const w = it.w || 2200, h = it.h || 1200, t = info ? info.t : age;
    const a = Math.min(1, age / (it.fin || 1.2)) * Math.min(1, 0.55 + (it.a == null ? 1 : it.a));
    const up = underprint(it.seed || 7, w + 400, h), dx = 200 + Math.sin(t * 0.07) * 160;   // 옆으로 천천히 오가며 흐름 (끝이 드러나지 않게 넉넉히)
    ctx.save(); ctx.globalAlpha *= a; ctx.drawImage(up, -w / 2 - dx, -h / 2); ctx.restore();
  };
  X.SELF.nx_space = 0.01;

  D.shade = (ctx, it, k, age, info) => {                          // 지폐 판: 글을 얹을 쪽을 종이색으로 흐리게 (어둡게가 아니라)
    if (!X.L.mint) return orig.shade(ctx, it, k, age, info);
    const P = X.L.P, a = (it.a == null ? 0.65 : it.a) * 0.85 * M.ease.inOutSine(Math.min(1, k)), sp = it.span || 0.6, sd = it.side || 'left';
    const x0 = P.x - P.w * 0.1, y0 = P.y - P.h * 0.1, W = P.w * 1.2, H = P.h * 1.2;
    const col = (q) => `rgba(236,228,207,${q})`;
    if (sd === 'all') { ctx.fillStyle = col(a); ctx.fillRect(x0, y0, W, H); return; }
    const g = sd === 'left' ? ctx.createLinearGradient(P.x, 0, P.x + P.w * sp, 0)
      : sd === 'right' ? ctx.createLinearGradient(P.x + P.w, 0, P.x + P.w * (1 - sp), 0)
        : sd === 'bottom' ? ctx.createLinearGradient(0, P.y + P.h, 0, P.y + P.h * (1 - sp)) : ctx.createLinearGradient(0, P.y, 0, P.y + P.h * sp);
    g.addColorStop(0, col(a)); g.addColorStop(0.55, col(a * 0.72)); g.addColorStop(1, col(0));
    ctx.fillStyle = g; ctx.fillRect(x0, y0, W, H);
  };

  D.nx_const = (ctx, it, k, age, info) => {                       // 지폐 판: 물음표 별자리 → 잉크 점선과 점
    if (!X.L.mint) return orig.cnst(ctx, it, k, age, info);
    const pts = it.pts || [], p = seg(age, 0.3, (it.draw || 2.2) + 0.3), n = pts.length;
    ctx.save(); ctx.lineCap = 'round'; ctx.setLineDash([2, 7]); ctx.strokeStyle = OC(0.8); ctx.lineWidth = 2.4;
    for (let i = 1; i < n; i++) {
      const e = Math.min(1, Math.max(0, p * (n - 1) - (i - 1))); if (e <= 0) break;
      const [ax, ay] = pts[i - 1], [bx, by] = pts[i];
      ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(M.lerp(ax, bx, e), M.lerp(ay, by, e)); ctx.stroke();
    }
    ctx.setLineDash([]);
    pts.forEach(([x, y], i) => { const on = seg(age, 0.1 + i * 0.12, 0.4 + i * 0.12); if (on <= 0) return;
      ctx.fillStyle = IK(0.9 * on); ctx.beginPath(); ctx.arc(x, y, 4.2, 0, TAU); ctx.fill(); });
    ctx.restore();
  };
  X.SELF.nx_const = 0.01;

  D.nxana_num = (ctx, it, k, age, info) => {                       // 지폐 판: 액면 숫자처럼 — 빛 없이, 속이 판화 빗금으로 차고 테두리 두 줄
    if (!X.L.mint) return orig.num(ctx, it, k, age, info);
    const dur = it.dur || 0.5, u = M.ease.outCubic(seg(age, 0, dur)), sc = M.lerp(it.from || 1.18, 1, u), size = it.size || 280;
    const col = X.mintColor(it.color || '#e8c75a'), font = `800 ${size}px "Hahmlet", "Myeongjo", serif`;
    ctx.save(); ctx.globalAlpha *= Math.min(1, age / 0.18); ctx.scale(sc, sc);
    ctx.font = font; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
    const s = String(it.s || ''), y = size * 0.36, w = ctx.measureText(s).width;
    const tc = document.createElement('canvas'); tc.width = Math.ceil(w + 40); tc.height = Math.ceil(size * 1.35);   // 글자를 따로 그려 속에 밝은 빗금(새긴 결)
    const c2 = tc.getContext('2d'); c2.font = font; c2.textAlign = 'center'; c2.textBaseline = 'alphabetic'; c2.fillStyle = col; c2.fillText(s, tc.width / 2, size * 1.04);
    c2.globalCompositeOperation = 'source-atop'; c2.strokeStyle = 'rgba(241,233,212,0.38)'; c2.lineWidth = Math.max(1, size / 110);
    for (let d = -tc.height; d < tc.width; d += Math.max(5, size / 22)) { c2.beginPath(); c2.moveTo(d, tc.height); c2.lineTo(d + tc.height, 0); c2.stroke(); }
    const fs = seg(age, 0.32, 1.05);                                  // 금박 반짝: 찍힌 뒤 비스듬한 빛 띠가 숫자를 한 번 훑고 지나감
    if (fs > 0 && fs < 1) {
      const bx = -tc.height + fs * (tc.width + tc.height * 2), gq = c2.createLinearGradient(bx - size * 0.35, 0, bx + size * 0.35, 0);
      gq.addColorStop(0, 'rgba(255,248,226,0)'); gq.addColorStop(0.5, 'rgba(255,248,226,0.34)'); gq.addColorStop(1, 'rgba(255,248,226,0)');
      c2.save(); c2.setTransform(1, 0, -0.45, 1, 0, 0); c2.fillStyle = gq; c2.fillRect(bx - size * 0.35, 0, size * 0.7, tc.height); c2.restore();
    }
    const mm = ctx.getTransform(), bx0 = mm.e - w / 2 * mm.a, bx1 = mm.e + w / 2 * mm.a, by0 = mm.f + (y - size * 0.8) * mm.d, by1 = mm.f + (y + size * 0.15) * mm.d;
    if (X.MR && X.MR.some((r) => Math.max(0, Math.min(bx1, r[2]) - Math.max(bx0, r[0])) * Math.max(0, Math.min(by1, r[3]) - Math.max(by0, r[1])) > 0.12 * (bx1 - bx0) * (by1 - by0))) {
      ctx.save(); ctx.shadowColor = 'rgba(241,234,219,0.95)'; ctx.shadowBlur = size * 0.5; ctx.fillStyle = 'rgba(241,234,219,0.86)';   // 판화 위 숫자: 종이색 받침
      ctx.beginPath(); ctx.roundRect(-w / 2 - size * 0.22, y - size * 0.86, w + size * 0.44, size * 1.08, size * 0.3); ctx.fill(); ctx.restore();
    }
    ctx.lineWidth = Math.max(1, size / 140); ctx.strokeStyle = IK(0.5); ctx.strokeText(s, 4, y + 4);   // 살짝 비낀 잉크 그림자 선
    ctx.drawImage(tc, -tc.width / 2, y - size * 1.04);
    const ia = age - dur * 0.15;                                     // 도장 충격: 찍히는 순간 잉크 방울이 튀고(남음), 기요셰 물결 고리가 퍼져 사라짐
    if (ia > 0 && (it.size || 0) >= 90) {
      const cy0 = y - size * 0.34, rr = M.rng(Array.from(s).reduce((q, ch) => q * 31 + ch.charCodeAt(0), 7) % 99991);
      const fade = 1 - seg(ia, 0.18, 0.5);                             // 잉크 방울: 숫자 둘레 바로 바깥에만, 0.5초 안에 사라짐 (남으면 지저분 + 옆 그림까지 튐 — 2026-11-13)
      for (let j = 0; j < 9 && fade > 0; j++) {
        const th = rr() * Math.PI * 2, rx = Math.cos(th) * (w / 2 + 6 + rr() * 14), ry = Math.sin(th) * (size * 0.42 + rr() * 10);
        const sz = (1.5 + rr() * 3.5) * Math.min(1, ia / 0.08);
        ctx.globalAlpha = 0.5 * fade; ctx.fillStyle = col;
        ctx.beginPath(); ctx.ellipse(rx, cy0 + ry, sz, sz * 0.7, th, 0, Math.PI * 2); ctx.fill();
      }
      const q = seg(ia, 0, 0.6);
      if (q < 1) {
        ctx.globalAlpha = 0.5 * (1 - q); ctx.strokeStyle = '#9a5e10'; ctx.lineWidth = 2.2;
        ctx.beginPath();
        const R0 = w * 0.5 + size * 0.12 + q * size * 0.35, Ry = size * 0.5 + q * size * 0.25;   // 물결 고리도 숫자 가까이에서만 퍼짐
        for (let a2 = 0; a2 <= 360; a2 += 3) { const th = a2 * Math.PI / 180, wv = 1 + 0.035 * Math.sin(14 * th + q * 6);
          const px = Math.cos(th) * R0 * wv, py = cy0 + Math.sin(th) * Ry * wv; a2 ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
        ctx.stroke(); ctx.globalAlpha = 1;
      }
    }
    if (M.RECA && ctx.globalAlpha > 0.3) { const m = ctx.getTransform(), q = [[-w / 2, y - size * 0.78], [w / 2, y + size * 0.12]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]); M.RECA.push({ k: 'n', s, b: [q[0][0], q[0][1], q[1][0], q[1][1]].map(Math.round) }); }
    ctx.restore();
  };
  X.SELF.nxana_num = 0.01;

  // ---------------------------------------------------------------- 썸네일 바탕 (지폐 한 장): 위조방지 종이 · 기요셰 · 테두리 · 타원 초상(판화) · 일련번호
  // it: img(초상) · fx fy zoom · ox oy(타원 가운데, 화면 좌표) · rx ry · serial(주홍 일련번호) · ring(타원 둘레 미세 글자)
  D.mint_thumb = (ctx, it) => {
    const W = M.W, H = M.H;
    ctx.save(); ctx.translate(-W / 2, -H / 2);
    const g = ctx.createRadialGradient(W * 0.45, H * 0.45, H * 0.15, W / 2, H / 2, W * 0.75);
    g.addColorStop(0, '#f2ebdc'); g.addColorStop(1, '#ddd0b2'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    ctx.lineWidth = 0.9;
    [[W * 0.04, H * 0.96, 420, 0.13], [W * 0.62, H * 0.08, 300, 0.09]].forEach(([x, y, R, a], j) => {
      for (let q = 0; q < 3; q++) { ctx.strokeStyle = IK(a); X.rosette(ctx, x, y, R - q * 9, R / (26 + j * 4), 30 + q * 6, 1800, q * 0.06); }
    });
    for (let q = 0; q < 6; q++) { ctx.strokeStyle = IK(0.12); ctx.beginPath();          // 아래 물결 띠
      for (let x = 0; x <= W; x += 4) { const y = H - 70 + (q - 3) * 4 + Math.sin(x * 0.04 + q) * 5; x ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); }
    ctx.strokeStyle = IK(0.55); ctx.lineWidth = 3; ctx.strokeRect(30, 30, W - 60, H - 60);
    ctx.strokeStyle = OC(0.6); ctx.lineWidth = 1.5; ctx.strokeRect(44, 44, W - 88, H - 88);
    const ox = it.ox || W * 0.74, oy = it.oy || H * 0.5, rx = it.rx || W * 0.2, ry = it.ry || H * 0.4;
    const im = X.imgs[it.img];
    if (im) {                                                          // 타원 초상 (판화)
      const ew = Math.round(rx * 2), eh = Math.round(ry * 2);
      const cv = engrave(im, cropOf(im, ew, eh, it.zoom || 1, it.fx, it.fy), ew, eh, { ink: 'green', feather: 0, weight: 1.1, gamma: 0.85, sp: Math.max(4.2, ew / 150) });
      ctx.save(); ctx.beginPath(); ctx.ellipse(ox, oy, rx, ry, 0, 0, TAU); ctx.clip();
      ctx.fillStyle = '#efe6d0'; ctx.fillRect(ox - rx, oy - ry, rx * 2, ry * 2); ctx.drawImage(cv, ox - rx, oy - ry); ctx.restore();
    }
    ctx.strokeStyle = '#1f3a32'; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(ox, oy, rx, ry, 0, 0, TAU); ctx.stroke();
    ctx.strokeStyle = OC(0.9); ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(ox, oy, rx + 14, ry + 14, 0, 0, TAU); ctx.stroke();
    ctx.lineWidth = 0.8; ctx.strokeStyle = IK(0.45);                                      // 타원 둘레 꽃잎 띠
    ctx.beginPath(); for (let a = 0; a <= 720; a++) { const th = a / 720 * TAU, k = 1 + 0.025 * Math.sin(th * 90);
      const x = ox + Math.cos(th) * (rx + 28) * k, y = oy + Math.sin(th) * (ry + 28) * k; a ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke();
    if (it.serial) {                                                    // 주홍 일련번호 (지폐처럼 두 군데)
      ctx.font = '700 40px "Coding", monospace'; ctx.fillStyle = '#b0362a'; ctx.textBaseline = 'middle';
      ctx.textAlign = 'left'; ctx.fillText(it.serial, 82, 92);
      ctx.textAlign = 'right'; ctx.fillText(it.serial, W - 82, H - 92);
    }
    ctx.restore();
  };
})();
