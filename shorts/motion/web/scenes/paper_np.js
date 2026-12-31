// scenes/paper_np.js — 경제 롱폼 9편 '국민연금' 전용 조각 (2026-12-29). 통장·번호표·기금 저수조 판. 모두 제 색(X.RAWC).
//   np_bg 장소: desk 통장 속지 · bank 연금 창구 · vault 기금 운용실 · oldhome 1990년대 안방 · room 지금 방 · street82 1982년 미국 주택가 · office82 재무부 방 · dark
//   np_book 통장(줄이 찍힘) · np_ticket 번호표(태어난 해) · np_stack 돈다발 · np_tank 기금 저수조 · np_pie 도넛 · np_crowd 100명이 몇 명을 맡나 ·
//   np_years 연도 자 · np_bars 동전 기둥 · np_slip 명세서·법 · np_check 미국 수표 · np_mailbox · np_jars 세 기금 항아리 · np_phone · np_sub · np_grade
'use strict';
(() => {
  const X = M.PAPER, D = X.D;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const at = (info, v) => (v == null ? 0 : typeof v === 'number' ? info.at(0) + v : info.at(v));
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const seg = (v, a, b) => clamp((v - a) / (b - a));
  const eo = (k) => 1 - Math.pow(1 - k, 3);
  const eio = (k) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
  const TAU = Math.PI * 2;
  const INK = '#15242b', SANS = '"Pretendard", sans-serif', SERIF = '"Hahmlet", serif';
  const TEAL = '#0f7f78', GOLD = '#ffc83d', CORAL = '#e4572e';
  function toScreen(ctx, x0, y0, x1, y1) {
    const m = ctx.getTransform(), q = [[x0, y0], [x1, y1], [x0, y1], [x1, y0]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
    const xs = q.map((p) => p[0]), ys = q.map((p) => p[1]);
    return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)].map(Math.round);
  }
  const recT = (ctx, x0, y0, x1, y1, t, s) => { if (M.RECA && ctx.globalAlpha > 0.3) M.RECA.push({ k: 't', t, s: String(s == null ? t : s).slice(0, 24), plate: 1, b: toScreen(ctx, x0, y0, x1, y1) }); };
  const recM = (ctx, x0, y0, x1, y1, t) => { if (M.RECA) M.RECA.push({ k: 'm', t, b: toScreen(ctx, x0, y0, x1, y1) }); };
  function T(ctx, s, x, y, size, col, o = {}) {
    ctx.save(); ctx.font = `${o.weight || 800} ${size}px ${o.font || SANS}`; ctx.textAlign = o.align || 'center'; ctx.textBaseline = 'middle';
    const w = ctx.measureText(s).width, x0 = o.align === 'left' ? x : o.align === 'right' ? x - w : x - w / 2;
    if (o.plate) { ctx.fillStyle = o.plate; ctx.beginPath(); ctx.roundRect(x0 - 20, y - size * 0.74, w + 40, size * 1.48, 8); ctx.fill(); }
    ctx.fillStyle = col; ctx.fillText(s, x, y); ctx.restore();
    if (o.rec !== false) recT(ctx, x0 - (o.plate ? 20 : 0), y - size * 0.62, x0 + w + (o.plate ? 20 : 0), y + size * 0.62, o.tag || 'np_text', s);
    return w;
  }
  const box = (ctx, x, y, w, h, r, fill, lw = 0, st = INK) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = st; ctx.stroke(); } };
  const poly = (ctx, pts, fill, lw = 0, st = INK) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = st; ctx.stroke(); } };
  const ln = (ctx, x0, y0, x1, y1, lw, c) => { ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.lineWidth = lw; ctx.strokeStyle = c; ctx.stroke(); };
  const keyv = (info, arr, age, def, dur = 1.0) => {
    if (!arr || !arr.length) return def;
    const a = arr.map((e) => [at(info, e[0]), e[1], e[2]]);
    let cur = a[0][1], prev = a[0][1], t0 = -1e9, d = dur;
    for (const [t, v, dd] of a) if (age >= t) { prev = cur; cur = v; t0 = t; d = dd || dur; }
    const k = eio(seg(age, t0, t0 + d));
    if (typeof cur === 'number') return prev + (cur - prev) * k;
    return cur.map((v, i) => (prev[i] == null ? v : prev[i] + (v - prev[i]) * k));
  };
  const grad = (ctx, y0, y1, stops) => { const g = ctx.createLinearGradient(0, y0, 0, y1); stops.forEach((c, i) => g.addColorStop(i / (stops.length - 1), c)); return g; };

  // ============================================================ 인물 (모두 지어낸 얼굴)
  const P = X.grP || (X.grP = {});
  X.grHair = X.grHair || {};
  X.grHair.np_bun = (ctx, p, front) => {                              // 쪽 찐 파마머리
    ctx.fillStyle = p.hairC; ctx.lineWidth = 5; ctx.strokeStyle = '#1c1712';
    if (!front) { ctx.beginPath(); ctx.arc(0, -178, 52, 0, TAU); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.ellipse(0, -44, 134, 126, 0, 0, TAU); ctx.fill(); ctx.stroke(); return; }
    ctx.beginPath(); ctx.moveTo(-118, -8); ctx.bezierCurveTo(-138, -130, -60, -184, 0, -178); ctx.bezierCurveTo(60, -184, 138, -130, 118, -8); ctx.bezierCurveTo(100, -74, 60, -112, 6, -112); ctx.bezierCurveTo(-60, -112, -100, -74, -118, -8); ctx.closePath(); ctx.fill(); ctx.stroke();
  };
  X.grHair.np_bob = (ctx, p, front) => {                              // 단발
    ctx.fillStyle = p.hairC; ctx.lineWidth = 5; ctx.strokeStyle = '#1c1712';
    if (!front) { ctx.beginPath(); ctx.roundRect(-140, -150, 280, 268, [130, 130, 50, 50]); ctx.fill(); ctx.stroke(); return; }
    ctx.beginPath(); ctx.moveTo(-122, 20); ctx.bezierCurveTo(-140, -140, -50, -182, 10, -178); ctx.bezierCurveTo(90, -176, 138, -110, 122, 20); ctx.bezierCurveTo(112, -44, 84, -74, 40, -84); ctx.bezierCurveTo(-20, -74, -96, -70, -122, 20); ctx.closePath(); ctx.fill(); ctx.stroke();
  };
  Object.assign(P, {
    np_gran: { pants: '#5a4a5e', skin: '#ecc4a0', hair: 'np_bun', hairC: '#d6d3cc', coat: '#8a5a78', lapel: '#754a65', shirt: '#8a5a78', tie: null, sweater: true, brow: '#a8a298', smile: 0.35 },
    np_gpa: { pants: '#3a3f48', skin: '#e6bb92', hair: 'part', hairC: '#26221f', coat: '#4f6a5a', lapel: '#425a4c', shirt: '#e9e4d2', tie: null, sweater: true, brow: '#26221f', smile: 0.3 },
    np_young: { pants: '#2c3e63', skin: '#f0cba8', hair: 'np_bob', hairC: '#2a201c', coat: '#ffb02e', lapel: '#ea9a18', shirt: '#ffb02e', tie: null, sweater: true, brow: '#2a201c', smile: 0.2 },
    np_90: { pants: '#2b3340', skin: '#eec39d', hair: 'side', hairC: '#1f1a18', coat: '#2f7f86', lapel: '#276b71', shirt: '#f3f1e8', tie: 'tie', tieC: '#d0603a', brow: '#1f1a18', smile: 0.15 },
    np_sec: { pants: '#23262e', skin: '#eec6a6', hair: 'swept', hairC: '#b9b4aa', hairC2: '#d8d4ca', coat: '#2a3342', lapel: '#20283a', shirt: '#f4f1e8', tie: 'tie', tieC: '#8c2f2f', brow: '#8f897e', smile: -0.1 },
    np_post: { pants: '#44566e', skin: '#e7b88f', hair: 'hat', hairC: '#4a3022', hatC: '#5b7191', coat: '#7d97b8', lapel: '#6c86a6', shirt: '#7d97b8', tie: null, sweater: true, brow: '#4a3022', smile: 0.4 },
    np_usold: { pants: '#4c4338', skin: '#f0cbb0', hair: 'bald', hairC: '#d8d3c8', coat: '#a5533a', lapel: '#8f4631', shirt: '#a5533a', tie: null, sweater: true, glasses: true, brow: '#bdb7aa', smile: 0.25 },
  });

  // ============================================================ 바탕
  const cloud = (ctx, x, y, s, a) => { ctx.fillStyle = `rgba(255,255,255,${a})`; [[0, 0, 1], [-0.7, 0.16, 0.66], [0.72, 0.14, 0.7]].forEach(([dx, dy, r]) => { ctx.beginPath(); ctx.ellipse(x + dx * s, y + dy * s, s * 0.62 * r, s * 0.3 * r, 0, 0, TAU); ctx.fill(); }); };
  RAW('np_bg', (ctx, it, k, age) => {
    const kind = it.kind || 'desk';
    ctx.save(); ctx.translate(-960, -440);
    const full = (g) => { ctx.fillStyle = g; ctx.fillRect(-160, -140, 2240, 1240); };
    if (kind === 'desk') {                                            // 통장 속지: 청록 물결무늬가 천천히 흐름
      full(grad(ctx, -140, 1100, ['#e6f0ea', '#f4f1e2', '#e3ece4']));
      ctx.lineWidth = 1.6;
      for (let j = 0; j < 30; j++) { ctx.beginPath(); for (let x = -160; x <= 2080; x += 28) { const y = -100 + j * 42 + Math.sin(x * 0.0065 + age * 0.45 + j * 0.42) * 30 + Math.sin(x * 0.017 - age * 0.3 + j) * 7; x === -160 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.strokeStyle = j % 3 ? 'rgba(15,127,120,0.17)' : 'rgba(212,120,60,0.20)'; ctx.stroke(); }
      for (let i = 0; i < 3; i++) { ctx.save(); ctx.translate(200 + i * 760, 180 + (i % 2) * 520); ctx.rotate(age * 0.05 * (i % 2 ? 1 : -1)); ctx.strokeStyle = 'rgba(15,127,120,0.16)'; ctx.lineWidth = 2; for (let a = 0; a < 18; a++) { ctx.rotate(TAU / 18); ctx.beginPath(); ctx.ellipse(110, 0, 120, 44, 0, 0, TAU); ctx.stroke(); } ctx.restore(); }
    } else if (kind === 'bank') {                                     // 연금 창구: 밝은 벽 · 유리 칸막이 · 번호 표시판 · 시계
      full(grad(ctx, -140, 800, ['#d9e9e6', '#eef4ef', '#dfe6da']));
      ctx.fillStyle = '#0f7f78'; ctx.fillRect(-160, -140, 2240, 180); ctx.fillStyle = '#0b6660'; ctx.fillRect(-160, 40, 2240, 12);
      for (let i = 0; i < 4; i++) { const x = 80 + i * 500; box(ctx, x, 110, 420, 470, 8, `rgba(190,226,226,${0.5 + 0.04 * Math.sin(age + i)})`, 8, '#9fb8b2'); ctx.save(); ctx.beginPath(); ctx.rect(x, 110, 420, 470); ctx.clip(); poly(ctx, [[x + ((age * 40 + i * 120) % 900) - 300, 110], [x + ((age * 40 + i * 120) % 900) - 200, 110], [x + ((age * 40 + i * 120) % 900) - 380, 580], [x + ((age * 40 + i * 120) % 900) - 480, 580]], 'rgba(255,255,255,0.30)'); ctx.restore(); }
      ctx.save(); ctx.translate(1840, 130); ctx.beginPath(); ctx.arc(0, 0, 62, 0, TAU); ctx.fillStyle = '#fff'; ctx.fill(); ctx.lineWidth = 8; ctx.strokeStyle = '#33454a'; ctx.stroke(); ctx.save(); ctx.rotate(age * 0.6); ln(ctx, 0, 8, 0, -44, 4, '#d4382c'); ctx.restore(); ctx.save(); ctx.rotate(age * 0.02 + 1); ln(ctx, 0, 6, 0, -34, 7, '#33454a'); ctx.restore(); ctx.restore();
      ctx.fillStyle = grad(ctx, 590, 1100, ['#c08a54', '#a87340', '#7b5029']); ctx.fillRect(-160, 640, 2240, 600); ctx.fillStyle = '#e2b27c'; ctx.fillRect(-160, 610, 2240, 40);
    } else if (kind === 'vault') {                                    // 기금 운용실: 밤 · 점으로 찍은 세계 · 흐르는 그래프
      full(grad(ctx, -140, 1100, ['#06252b', '#0a3a40', '#05191f']));
      const r = M.rng(12), blobs = [[330, 240, 230, 130], [470, 560, 110, 180], [930, 230, 150, 90], [980, 480, 130, 180], [1350, 250, 330, 140], [1560, 600, 120, 70], [1300, 420, 90, 80]];
      for (let y = 20; y < 780; y += 26) for (let x = -40; x < 1980; x += 26) { let ins = 0; blobs.forEach(([cx, cy, a, b]) => { const u = ((x - cx) / a) ** 2 + ((y - cy) / b) ** 2; if (u < 0.75 + 0.35 * Math.sin(x * 0.05 + y * 0.07)) ins = 1; }); if (!ins) continue; const tw = 0.22 + 0.16 * Math.sin(age * 1.6 + x * 0.02 + y * 0.05); ctx.fillStyle = `rgba(110,232,214,${tw})`; ctx.beginPath(); ctx.arc(x, y, 5.5, 0, TAU); ctx.fill(); }
      for (let i = 0; i < 7; i++) { const a = [1560, 330], b = [[330, 240], [470, 560], [930, 230], [980, 480], [1560, 600], [420, 200], [1300, 420]][i], u = (age * 0.28 + i * 0.37) % 1; const mx = (a[0] + b[0]) / 2, my = Math.min(a[1], b[1]) - 150; ctx.beginPath(); ctx.moveTo(...a); ctx.quadraticCurveTo(mx, my, ...b); ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(255,200,61,0.20)'; ctx.stroke(); const q = 1 - u, px = q * q * a[0] + 2 * q * u * mx + u * u * b[0], py = q * q * a[1] + 2 * q * u * my + u * u * b[1]; ctx.beginPath(); ctx.arc(px, py, 9, 0, TAU); ctx.fillStyle = GOLD; ctx.fill(); }
      ctx.beginPath(); for (let x = -160; x <= 2080; x += 16) { const u = x + age * 70, y = 830 - (x + 160) * 0.05 + Math.sin(u * 0.011) * 26 + Math.sin(u * 0.037) * 13 + Math.sin(u * 0.09) * 6; x === -160 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.lineWidth = 5; ctx.strokeStyle = 'rgba(110,232,214,0.75)'; ctx.stroke(); ctx.lineTo(2080, 1100); ctx.lineTo(-160, 1100); ctx.closePath(); ctx.fillStyle = 'rgba(110,232,214,0.10)'; ctx.fill();
    } else if (kind === 'oldhome') {                                  // 1990년대 안방: 꽃무늬 벽지 · 창호 · 자개장 · 장판
      full(grad(ctx, -140, 800, ['#e8d6b4', '#e3cba2', '#d8bb8c']));
      for (let y = -100, j = 0; y < 700; y += 120, j++) for (let x = -120 + (j % 2) * 70; x < 2080; x += 140) { ctx.fillStyle = 'rgba(178,92,72,0.22)'; for (let a = 0; a < 5; a++) { ctx.beginPath(); ctx.ellipse(x + Math.cos(a * TAU / 5) * 13, y + Math.sin(a * TAU / 5) * 13, 10, 10, 0, 0, TAU); ctx.fill(); } ctx.fillStyle = 'rgba(90,120,80,0.25)'; ctx.beginPath(); ctx.arc(x, y, 7, 0, TAU); ctx.fill(); }
      box(ctx, 120, -30, 470, 420, 4, grad(ctx, -30, 390, ['#ffe9b8', '#ffd894']), 18, '#7a5230'); for (let i = 1; i < 5; i++) ln(ctx, 120 + i * 94, -30, 120 + i * 94, 390, 6, '#7a5230'); for (let i = 1; i < 4; i++) ln(ctx, 120, -30 + i * 105, 590, -30 + i * 105, 6, '#7a5230');
      ctx.save(); ctx.globalAlpha = 0.24 + 0.04 * Math.sin(age * 0.6); poly(ctx, [[130, 390], [580, 390], [1100, 1100], [330, 1100]], '#fff0c0'); ctx.restore();
      box(ctx, 1500, 60, 460, 660, 6, '#2b1a14', 10, '#120a07'); for (let i = 0; i < 2; i++) { box(ctx, 1524 + i * 212, 90, 196, 600, 4, '#3a231a', 4, '#6b4630'); for (let j = 0; j < 12; j++) { const rr = M.rng(j + i * 20), hx = 1545 + i * 212 + rr() * 150, hy = 120 + rr() * 530, sh = 0.45 + 0.4 * Math.sin(age * 1.3 + j * 2 + i); ctx.fillStyle = `rgba(${180 + 60 * rr()},230,${210 + 40 * rr()},${sh})`; ctx.beginPath(); ctx.ellipse(hx, hy, 15, 7, rr() * 3, 0, TAU); ctx.fill(); } }
      ctx.fillStyle = grad(ctx, 690, 1100, ['#d29a4a', '#b87f36']); ctx.fillRect(-160, 710, 2240, 500); ctx.fillStyle = 'rgba(80,45,12,0.35)'; ctx.fillRect(-160, 700, 2240, 14); for (let x = -160; x < 2080; x += 230) ln(ctx, x, 714, x - 120, 1100, 3, 'rgba(110,65,20,0.28)');
    } else if (kind === 'room') {                                     // 지금 방: 저녁 창밖 아파트 불빛 · 스탠드 · 책상
      full(grad(ctx, -140, 900, ['#2c3a5a', '#3f4a6c', '#51546e']));
      box(ctx, 1010, -60, 780, 560, 6, grad(ctx, -60, 500, ['#1c2850', '#7a5a7c', '#f0a070']), 16, '#e9e5da');
      ctx.save(); ctx.beginPath(); ctx.rect(1018, -52, 764, 544); ctx.clip(); const r = M.rng(21); let x = 1010; while (x < 1800) { const w = 90 + r() * 50, h = 200 + r() * 190; ctx.fillStyle = '#232a44'; ctx.fillRect(x, 500 - h, w, h); for (let yy = 514 - h; yy < 490; yy += 28) for (let xx = x + 10; xx < x + w - 14; xx += 24) { const on = Math.sin(xx * 3.1 + yy * 7.7 + Math.floor(age * 0.5 + xx) * 0.9) > 0.1; ctx.fillStyle = on ? '#ffdf9a' : '#38405e'; ctx.fillRect(xx, yy, 13, 15); } x += w + 8; } ctx.restore(); ln(ctx, 1400, -60, 1400, 500, 12, '#e9e5da');
      ctx.fillStyle = grad(ctx, 740, 1100, ['#b57f50', '#7c5230']); ctx.fillRect(-160, 740, 2240, 460); ctx.fillStyle = 'rgba(255,225,170,0.35)'; ctx.fillRect(-160, 740, 2240, 8);
      const g = ctx.createRadialGradient(240, 420, 20, 240, 520, 900); g.addColorStop(0, `rgba(255,214,140,${0.50 + 0.03 * Math.sin(age * 1.7)})`); g.addColorStop(1, 'rgba(255,214,140,0)'); ctx.fillStyle = g; ctx.fillRect(-160, -140, 2240, 1240);
      ln(ctx, 120, 740, 180, 480, 12, '#20242c'); ln(ctx, 180, 480, 250, 380, 12, '#20242c'); poly(ctx, [[200, 340], [290, 330], [350, 430], [190, 450]], '#d4582c', 5); ctx.fillStyle = '#20242c'; ctx.fillRect(60, 728, 130, 16);
    } else if (kind === 'street82') {                                 // 1982년 11월 미국 주택가: 이른 저녁 · 낙엽 · 현관불
      full(grad(ctx, -140, 760, ['#33466e', '#8c6d80', '#eea468']));
      for (let i = 0; i < 4; i++) cloud(ctx, ((age * (9 + i * 3) + i * 620) % 2600) - 300, 70 + i * 60, 190, 0.18);
      const house = (hx, w, h, c, rf) => { box(ctx, hx, 660 - h, w, h, 0, c, 5); for (let y = 676 - h; y < 655; y += 20) ln(ctx, hx, y, hx + w, y, 1.5, 'rgba(0,0,0,0.16)'); poly(ctx, [[hx - 40, 660 - h], [hx + w / 2, 660 - h - w * 0.36], [hx + w + 40, 660 - h]], rf, 5); [0.14, 0.62].forEach((u) => { const wx = hx + w * u; box(ctx, wx, 690 - h, w * 0.22, h * 0.36, 0, `rgba(255,214,130,${0.86 + 0.1 * Math.sin(age * 1.2 + hx + u * 9)})`, 6, '#f2ead8'); ln(ctx, wx + w * 0.11, 690 - h, wx + w * 0.11, 690 - h + h * 0.36, 5, '#f2ead8'); }); box(ctx, hx + w * 0.42, 660 - h * 0.48, w * 0.15, h * 0.48, 0, '#7a2f28', 5); };
      house(40, 480, 300, '#d9d3bf', '#5a3f38'); house(700, 520, 330, '#b9c8c2', '#3f4650'); house(1400, 500, 300, '#e0c79c', '#6a4438');
      ctx.fillStyle = grad(ctx, 650, 1100, ['#6b7a45', '#4b5a34']); ctx.fillRect(-160, 660, 2240, 500); ctx.fillStyle = '#8d8a86'; ctx.fillRect(-160, 790, 2240, 70);
      for (let i = 0; i < 26; i++) { const rr = M.rng(i + 3), lx = ((rr() * 2400 + age * (40 + rr() * 60)) % 2400) - 200, ly = 120 + ((rr() * 720 + age * (30 + rr() * 26)) % 720); ctx.save(); ctx.translate(lx, ly); ctx.rotate(age * (1 + rr()) + i); ctx.fillStyle = ['#d8752c', '#c4472a', '#e2a63a'][i % 3]; ctx.beginPath(); ctx.ellipse(0, 0, 13, 6, 0, 0, TAU); ctx.fill(); ctx.restore(); }
    } else if (kind === 'office82') {                                 // 1982년 재무부 방: 나무 벽 · 높은 창 · 초록 스탠드 · 장부 책상
      full(grad(ctx, -140, 900, ['#2a1c16', '#4a3226', '#241711']));
      for (let i = 0; i < 9; i++) box(ctx, -120 + i * 250, 20, 210, 560, 4, 'rgba(0,0,0,0.12)', 4, 'rgba(255,205,140,0.13)');
      [250, 1370].forEach((wx, i) => { box(ctx, wx, -60, 300, 560, [150, 150, 0, 0], grad(ctx, -60, 500, ['#0f1c38', '#37486c']), 16, '#c9b48c'); ln(ctx, wx + 150, -60, wx + 150, 500, 8, '#c9b48c'); ln(ctx, wx, 220, wx + 300, 220, 8, '#c9b48c'); ctx.save(); ctx.beginPath(); ctx.rect(wx + 8, -50, 284, 540); ctx.clip(); const r = M.rng(5 + i); ctx.strokeStyle = 'rgba(200,220,255,0.35)'; ctx.lineWidth = 2; for (let j = 0; j < 26; j++) { const rx = wx + r() * 300, ry = -60 + ((r() * 560 + age * 620) % 560); ctx.beginPath(); ctx.moveTo(rx, ry); ctx.lineTo(rx - 8, ry + 34); ctx.stroke(); } ctx.restore(); });
      ctx.fillStyle = grad(ctx, 700, 1100, ['#6b3f22', '#3a2010']); ctx.fillRect(-160, 720, 2240, 480); ctx.fillStyle = 'rgba(255,210,150,0.28)'; ctx.fillRect(-160, 720, 2240, 8);
      const g = ctx.createRadialGradient(960, 330, 30, 960, 460, 900); g.addColorStop(0, `rgba(255,226,150,${0.36 + 0.03 * Math.sin(age * 2)})`); g.addColorStop(1, 'rgba(255,226,150,0)'); ctx.fillStyle = g; ctx.fillRect(-160, -140, 2240, 1240);
    } else {
      full('#04090c'); const g = ctx.createRadialGradient(960, 440, 40, 960, 440, 900); g.addColorStop(0, `rgba(30,96,96,${0.30 + 0.08 * Math.sin(age * 1.4)})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(-160, -140, 2240, 1240);
    }
    ctx.restore();
  }, 0.02);

  // ============================================================ 통장: 줄이 한 줄씩 찍힘 {title, cols, rows:[{a, b, t, c}], w, rh}
  RAW('np_book', (ctx, it, k, age, info) => {
    const W = it.w || 1180, rows = it.rows || [], rh = it.rh || 118, H = 120 + rows.length * rh + 36, x0 = -W / 2, y0 = -H / 2;
    ctx.save(); ctx.rotate((it.rot == null ? -0.012 : it.rot) + Math.sin(age * 0.6) * 0.004);
    ctx.save(); ctx.shadowColor = 'rgba(10,30,30,0.38)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 18; box(ctx, x0, y0, W, H, 16, '#fbf8ea'); ctx.restore();
    ctx.fillStyle = TEAL; ctx.beginPath(); ctx.roundRect(x0, y0, W, 100, [16, 16, 0, 0]); ctx.fill(); T(ctx, it.title || '', x0 + 46, y0 + 52, 50, '#fff', { align: 'left', tag: 'np_book' });
    for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.arc(-x0 - 60 - i * 34, y0 + 50, 9, 0, TAU); ctx.fillStyle = `rgba(255,255,255,${0.35 + 0.3 * Math.sin(age * 2 - i)})`; ctx.fill(); }
    rows.forEach((r, i) => { const y = y0 + 120 + i * rh; ctx.fillStyle = i % 2 ? 'rgba(15,127,120,0.05)' : 'rgba(15,127,120,0.12)'; ctx.fillRect(x0 + 16, y, W - 32, rh - 8);
      const t0 = at(info, r.t || 0), q = seg(age, t0, t0 + 0.55); T(ctx, r.a, x0 + 56, y + rh / 2 - 4, r.as || 48, '#33474a', { align: 'left', weight: 700, tag: 'np_book' }); if (q <= 0) return; ctx.save(); ctx.beginPath(); ctx.rect(x0, y - 10, W * q, rh + 10); ctx.clip();
      T(ctx, r.b, -x0 - 56, y + rh / 2 - 4, r.size || 66, r.c || INK, { align: 'right', font: SERIF, tag: 'np_book' }); ctx.restore();
      if (q < 1) { ctx.fillStyle = '#26363a'; ctx.fillRect(x0 + W * q - 10, y - 4, 20, rh); } });
    recM(ctx, x0, y0, -x0, -y0, 'np_book'); ctx.restore();
  }, 0.1);

  // ============================================================ 번호표: 태어난 해 {yr, sub}
  RAW('np_ticket', (ctx, it, k, age, info) => {
    const W = it.w || 430, H = it.h || 520, q = eo(seg(age, at(info, it.t0 || 0), at(info, it.t0 || 0) + 0.8));
    box(ctx, -W / 2 - 50, -H / 2 - 74, W + 100, 84, 14, '#2a3a40', 5); ctx.fillStyle = '#0d1518'; ctx.fillRect(-W / 2 - 14, -H / 2 - 16, W + 28, 14);
    ctx.save(); ctx.beginPath(); ctx.rect(-W, -H / 2 - 8, W * 2, H + 200); ctx.clip(); ctx.translate(0, -(1 - q) * H); ctx.rotate(Math.sin(age * 1.4) * 0.012);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.3)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12; ctx.beginPath(); ctx.moveTo(-W / 2, -H / 2); ctx.lineTo(W / 2, -H / 2); ctx.lineTo(W / 2, H / 2); for (let i = 0; i < 14; i++) ctx.lineTo(W / 2 - ((i + 0.5) * W) / 14, H / 2 + (i % 2 ? 0 : 16)); ctx.lineTo(-W / 2, H / 2); ctx.closePath(); ctx.fillStyle = '#fffdf3'; ctx.fill(); ctx.restore();
    T(ctx, it.head || '태어난 해', 0, -H / 2 + 76, 46, TEAL, { tag: 'np_ticket' }); ln(ctx, -W / 2 + 36, -H / 2 + 122, W / 2 - 36, -H / 2 + 122, 4, 'rgba(15,127,120,0.5)');
    T(ctx, String(it.yr), 0, -4, it.size || 150, INK, { font: SERIF, tag: 'np_ticket' }); if (it.sub) T(ctx, it.sub, 0, H / 2 - 82, 46, '#c8361f', { tag: 'np_ticket' });
    recM(ctx, -W / 2, -H / 2, W / 2, H / 2, 'np_ticket'); ctx.restore();
  }, 0.1);

  // ============================================================ 돈다발 두 더미 (바닥 0) {items:[{s, v, lab, t, c}], h, bw, gap, unit}
  function bundle(ctx, x, y, w, h, c) { box(ctx, x - w / 2, y - h, w, h, 5, c || '#7fb59a', 3.5); ctx.fillStyle = 'rgba(255,255,255,0.32)'; ctx.fillRect(x - w / 2 + 4, y - h + 4, w - 8, h * 0.24); box(ctx, x - w * 0.09, y - h, w * 0.18, h, 0, '#f3ecd6', 2.5); }
  RAW('np_stack', (ctx, it, k, age, info) => {
    const a = it.items || [], H = it.h || 540, bw = it.bw || 270, gap = it.gap || 380, mx = it.vmax || Math.max(...a.map((b) => b.v)), x0 = -((a.length - 1) * (bw + gap)) / 2, U = it.rows || 26, hh = H / U;
    a.forEach((b, i) => { const t0 = at(info, b.t || 0), x = x0 + i * (bw + gap), m = (b.v / mx) * U, q = eio(seg(age, t0, t0 + (b.d || 1.5))), n = Math.max(1, Math.ceil(m)); let top = 0;
      if (age >= t0) for (let j = 0; j < n; j++) { const qq = clamp(q * n - j), hj = j === n - 1 ? hh * Math.max(0.22, m - (n - 1)) : hh; if (qq <= 0) break; const jx = Math.sin(j * 5.1 + i) * 6; ctx.save(); ctx.globalAlpha *= qq; bundle(ctx, x + jx, -j * hh - (1 - qq) * 120, bw, hj, b.c); ctx.restore(); top = j * hh + hj; }
      if (b.lab && age >= t0) { ctx.save(); ctx.globalAlpha *= seg(age, t0 + 0.15, t0 + 0.5); T(ctx, b.lab, x, -top - 66, b.size || 92, b.lc || INK, { font: SERIF, tag: 'np_stack', plate: b.plate || 'rgba(255,253,243,0.9)' }); ctx.restore(); }
      T(ctx, b.s, x, 48, it.ls || 48, it.ink || INK, { tag: 'np_stack', plate: 'rgba(255,253,243,0.88)' }); recM(ctx, x - bw / 2, -top, x + bw / 2, 0, 'np_stack'); });
  }, 0.1);

  // ============================================================ 기금 저수조 {lvl:[[t, 0~1]], inn, inv, out (흐름 0~1 또는 [[t,v]]), labs, w, h}
  RAW('np_tank', (ctx, it, k, age, info) => {
    const W = it.w || 760, H = it.h || 560, v = keyv(info, it.lvl, age, 0.7, it.dur || 2.4), f = (q) => (Array.isArray(q) ? keyv(info, q, age, 0, 1.2) : q || 0), inn = f(it.inn), inv = f(it.inv), out = f(it.flo), x0 = -W / 2, y0 = -H / 2;
    const flow = (x, y, w, h, q, c) => { if (q <= 0.01) return; const ww = w * q; ctx.fillStyle = c; ctx.fillRect(x - ww / 2, y, ww, h); ctx.fillStyle = 'rgba(255,255,255,0.45)'; for (let i = 0; i < 5; i++) { const yy = y + ((age * 420 + i * (h / 5)) % h); ctx.fillRect(x - ww * 0.3, yy, ww * 0.18, Math.min(34, y + h - yy)); } };
    const pipe = (x, y, dir, lab) => { box(ctx, x - 60, y - 130, 120, 96, 6, '#5d747a', 5); box(ctx, x - 74, y - 48, 148, 34, 6, '#7b949a', 5); if (lab) T(ctx, lab, x + dir * 0, y - 172, 46, '#fff', { tag: 'np_tank', plate: 'rgba(6,37,43,0.9)' }); };
    const surf = y0 + H - (H - 24) * clamp(v);
    if (it.inn != null) { flow(-W * 0.27, y0 - 20, 60, surf - y0 + 20, inn, '#ffd76a'); pipe(-W * 0.27, y0, 1, (it.labs || [])[0]); }
    if (it.inv != null) { flow(W * 0.24, y0 - 20, 60, surf - y0 + 20, inv, '#7ee8d6'); pipe(W * 0.24, y0, 1, (it.labs || [])[1]); }
    ctx.fillStyle = 'rgba(210,245,240,0.10)'; ctx.fillRect(x0, y0, W, H);
    ctx.save(); ctx.beginPath(); ctx.moveTo(x0, y0 + H); ctx.lineTo(x0, surf); for (let x = x0; x <= -x0; x += 16) ctx.lineTo(x, surf + Math.sin(x * 0.02 + age * 2.6) * 7 + Math.sin(x * 0.045 - age * 1.9) * 4); ctx.lineTo(-x0, y0 + H); ctx.closePath(); ctx.fillStyle = grad(ctx, y0, y0 + H, ['#ffd968', '#f0b42e', '#c98a1c']); ctx.fill(); ctx.clip();
    for (let i = 0; i < 40; i++) { const r = M.rng(i + 7), cx = x0 + r() * W, cy = y0 + H - r() * H * 0.95 + Math.sin(age * 0.9 + i) * 8, s = 17 + r() * 10; ctx.beginPath(); ctx.ellipse(cx, cy, s, s * (0.5 + 0.45 * Math.abs(Math.sin(age * 0.8 + i))), 0, 0, TAU); ctx.fillStyle = 'rgba(255,240,170,0.55)'; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(140,90,10,0.45)'; ctx.stroke(); } ctx.restore();
    ctx.lineWidth = 12; ctx.strokeStyle = '#d8efec'; ctx.beginPath(); ctx.moveTo(x0, y0 - 6); ctx.lineTo(x0, y0 + H); ctx.lineTo(-x0, y0 + H); ctx.lineTo(-x0, y0 - 6); ctx.stroke(); ctx.fillStyle = 'rgba(255,255,255,0.16)'; ctx.fillRect(x0 + 26, y0 + 20, 26, H - 50);
    if (it.flo != null) { box(ctx, -x0 + 4, y0 + H - 92, 110, 62, 6, '#5d747a', 5); flow(-x0 + 104, y0 + H - 30, 64, 170, out * clamp(v * 12), '#f0b42e'); if ((it.labs || [])[2]) T(ctx, it.labs[2], -x0 + 130, y0 + H - 142, 46, '#fff', { tag: 'np_tank', plate: 'rgba(150,40,24,0.92)' }); }
    recM(ctx, x0, y0, -x0, y0 + H, 'np_tank');
  }, 0.1);

  // ============================================================ 도넛: 어디에 넣었나 {items:[{s, v, lab, c, t}], r}
  RAW('np_pie', (ctx, it, k, age, info) => {
    const a = it.items, R = it.r || 270, tot = 100; let s = -Math.PI / 2;
    ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.lineWidth = R * 0.42; ctx.strokeStyle = 'rgba(255,255,255,0.10)'; ctx.stroke();
    a.forEach((b, i) => { const t0 = at(info, b.t || 0), q = eio(seg(age, t0, t0 + 0.9)), d = (b.v / tot) * TAU; if (q > 0) { const pul = 1 + 0.02 * Math.sin(age * 2 + i); ctx.beginPath(); ctx.arc(0, 0, R * pul, s + 0.012, s + d * q - 0.012); ctx.lineWidth = R * 0.42; ctx.strokeStyle = b.c; ctx.stroke(); } s += d; });
    if (it.mid) { T(ctx, it.mid[0], 0, -30, 48, '#cfe9e6', { tag: 'np_pie' }); T(ctx, it.mid[1], 0, 40, 76, '#fff', { font: SERIF, tag: 'np_pie' }); }
    recM(ctx, -R * 1.22, -R * 1.22, R * 1.22, R * 1.22, 'np_pie');
  }, 0.1);

  // ============================================================ 100명이 몇 명을 맡나 {old:[[t, n]]}
  function dude(ctx, x, y, s, c, cane) { ctx.fillStyle = c; ctx.beginPath(); ctx.arc(x, y - s * 0.62, s * 0.25, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.roundRect(x - s * 0.27, y - s * 0.34, s * 0.54, s * 0.72, s * 0.2); ctx.fill(); if (cane) ln(ctx, x + s * 0.42, y - s * 0.12, x + s * 0.42, y + s * 0.38, s * 0.09, c); }
  RAW('np_crowd', (ctx, it, k, age, info) => {
    const v = keyv(info, it.old, age, 29, it.dur || 2.4), n1 = it.pay || 100, C = 10, g = 58, ps = 40, hop = (i) => Math.max(0, Math.sin(age * 2 + i * 0.7)) * 4;
    for (let i = 0; i < n1; i++) dude(ctx, -720 + (i % C) * g, -250 + Math.floor(i / C) * g, ps, `rgba(255,208,90,${0.8 + 0.2 * Math.sin(age * 1.4 + i)})`, 0);
    const n2 = Math.ceil(v), C2 = 15; for (let i = 0; i < n2; i++) { const q = clamp(v - i); ctx.save(); ctx.globalAlpha *= q; dude(ctx, 0 + (i % C2) * g, -250 + Math.floor(i / C2) * g - hop(i) - (1 - q) * 30, ps, i < 29 ? '#7ee8d6' : '#ff8d6a', 1); ctx.restore(); }
    recM(ctx, -750, -300, -170, 310, 'np_crowd'); recM(ctx, -30, -300, 30 + C2 * g, -250 + Math.ceil(n2 / C2) * g, 'np_crowd');
  }, 0.1);

  // ============================================================ 연도 자 (저수조 아래·위): {a, b, marks:[{yr, s, t, c, up}], cur:[[t, yr]]}
  RAW('np_years', (ctx, it, k, age, info) => {
    const W = it.w || 1500, X0 = (y) => ((y - it.a) / (it.b - it.a) - 0.5) * W, ink = it.ink || '#dff5f1', st = it.step || 10;
    ln(ctx, -W / 2, 0, W / 2, 0, 8, ink); for (let y = it.a; y <= it.b; y += st) { ln(ctx, X0(y), -16, X0(y), 16, 5, ink); T(ctx, String(y), X0(y), 52, 40, ink, { weight: 700, tag: 'np_years', rec: it.recy !== false }); }
    if (it.cur) { const c = X0(keyv(info, it.cur, age, it.a, it.dur || 2)); ln(ctx, X0(it.a), 0, c, 0, 16, GOLD); ctx.beginPath(); ctx.arc(c, 0, 22 + 3 * Math.sin(age * 4), 0, TAU); ctx.fillStyle = GOLD; ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke(); }
    (it.marks || []).forEach((m) => { const t0 = at(info, m.t || 0), q = eo(seg(age, t0, t0 + 0.45)); if (q <= 0) return; const x = X0(m.yr), y = -(70 + (m.lv || 0) * 110) * q; ln(ctx, x, 0, x, y, 7, m.c || CORAL); ctx.save(); ctx.globalAlpha *= q; T(ctx, m.s, clamp(x + (m.dx || 0), -820, 820), y - 40, m.size || 54, m.lc || '#fff', { plate: m.c || CORAL, tag: 'np_mark' }); ctx.restore(); });
    recM(ctx, -W / 2, -20, W / 2, 76, 'np_years');
  }, 0.05);

  // ============================================================ 기둥 (동전 기둥, 바닥 0) {items:[{s, v, lab, c, t}], h, bw, gap, vmax}
  RAW('np_bars', (ctx, it, k, age, info) => {
    const a = it.items || [], H = it.h || 460, bw = it.bw || 210, gap = it.gap || 130, mx = it.vmax || Math.max(...a.map((b) => b.v)), x0 = -((a.length - 1) * (bw + gap)) / 2, ink = it.ink || INK;
    ln(ctx, x0 - bw * 0.8, 0, -x0 + bw * 0.8, 0, 6, ink);
    a.forEach((b, i) => { const t0 = at(info, b.t || 0) + (b.t ? 0 : i * 0.14), q = eo(seg(age, t0, t0 + 0.9)), h = Math.max(2, (H * b.v) / mx) * q, x = x0 + i * (bw + gap), c = b.c || TEAL;
      if (q > 0) { const n = Math.max(1, Math.round(h / 24)), hh = h / n; for (let j = 0; j < n; j++) { const dx = Math.sin(j * 2.3 + i) * 3; box(ctx, x - bw / 2 + dx, -(j + 1) * hh, bw, hh, Math.min(10, hh / 2), j % 2 ? c : (b.c2 || c), 2.5, 'rgba(12,28,32,0.65)'); ctx.fillStyle = 'rgba(255,255,255,0.25)'; ctx.fillRect(x - bw / 2 + dx + 12, -(j + 1) * hh + 4, bw * 0.16, hh - 8); } }
      if (b.lab && q > 0.4) { ctx.save(); ctx.globalAlpha *= seg(q, 0.4, 0.9); T(ctx, b.lab, x, -h - 58, b.size || it.lsz || 80, b.lc || ink, { font: SERIF, tag: 'np_bar', plate: it.plate || 'rgba(255,253,243,0.88)' }); ctx.restore(); }
      if (b.s) T(ctx, b.s, x, 50, it.ls || 46, ink, { tag: 'np_bar', plate: 'rgba(255,253,243,0.88)' }); recM(ctx, x - bw / 2, -h, x + bw / 2, 0, 'np_bars'); });
  }, 0.1);

  // ============================================================ 급여명세서 {rows:[[이름, 값]], hot:{row, t}}  /  법 조문도 같은 종이
  RAW('np_slip', (ctx, it, k, age, info) => {
    const W = it.w || 900, rows = it.rows || [], rh = it.rh || 112, H = 130 + rows.length * rh + 30, x0 = -W / 2, y0 = -H / 2;
    ctx.save(); ctx.rotate(0.012 + Math.sin(age * 0.7) * 0.005); ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 34; ctx.shadowOffsetY = 16; box(ctx, x0, y0, W, H, 4, '#ffffff'); ctx.restore();
    for (let i = 0; i < H / 40; i++) { [x0 + 18, -x0 - 18].forEach((x) => { ctx.beginPath(); ctx.arc(x, y0 + 24 + i * 40, 7, 0, TAU); ctx.fillStyle = 'rgba(30,50,60,0.22)'; ctx.fill(); }); }
    T(ctx, it.title || '급여명세서', 0, y0 + 66, 54, INK, { tag: 'np_slip' }); ln(ctx, x0 + 50, y0 + 112, -x0 - 50, y0 + 112, 5, INK);
    rows.forEach(([a, b], i) => { const y = y0 + 130 + i * rh, t0 = it.hot && it.hot.row === i ? at(info, it.hot.t) : 1e9, q = eo(seg(age, t0, t0 + 0.5)); if (q > 0) { ctx.fillStyle = 'rgba(255,200,61,0.75)'; ctx.fillRect(x0 + 44, y + 12, (W - 88) * q, rh - 20); } if (b) { T(ctx, a, x0 + 66, y + rh / 2 + 2, 46, '#3a4d54', { align: 'left', weight: 700, tag: 'np_slip' }); T(ctx, b, -x0 - 66, y + rh / 2 + 2, 60, INK, { align: 'right', font: SERIF, tag: 'np_slip' }); } else T(ctx, a, 0, y + rh / 2 + 2, it.ts || 58, INK, { font: SERIF, tag: 'np_slip' }); ln(ctx, x0 + 50, y + rh, -x0 - 50, y + rh, 2, 'rgba(30,50,60,0.22)'); });
    if (it.gap) { const t0 = at(info, it.gap.t), q = eo(seg(age, t0, t0 + 0.5)); if (q > 0) { ctx.save(); ctx.globalAlpha *= q; ctx.translate(it.gap.dx || 0, H / 2 - (it.gap.dy || 80)); ctx.rotate(-0.05); box(ctx, -(it.gap.w || 720) / 2, -58, it.gap.w || 720, 116, 12, 'rgba(255,255,255,0.95)', 9, '#c8361f'); T(ctx, it.gap.s, 0, 2, 58, '#c8361f', { tag: 'np_stamp' }); ctx.restore(); } }
    recM(ctx, x0, y0, -x0, -y0, 'np_slip'); ctx.restore();
  }, 0.1);

  // ============================================================ 1982년 연금 수표 {n (여러 장이 날아감), amt, w, fall:t}
  function check(ctx, s) {
    const W = 760, H = 330; ctx.save(); ctx.scale(s, s); ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.4)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 14; box(ctx, -W / 2, -H / 2, W, H, 8, '#cfe2c0'); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 8); ctx.clip(); ctx.strokeStyle = 'rgba(60,110,70,0.20)'; ctx.lineWidth = 2; for (let i = 0; i < 22; i++) { ctx.beginPath(); for (let x = -W / 2; x <= W / 2; x += 20) { const y = -H / 2 + i * 16 + Math.sin(x * 0.03 + i * 0.5) * 6; x === -W / 2 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.stroke(); } ctx.restore();
    const r = M.rng(82); ctx.fillStyle = '#22362a'; for (let i = 0; i < 24; i++) ctx.fillRect(-W / 2 + 40 + Math.floor(r() * 40) * 17, -H / 2 + 26 + Math.floor(r() * 9) * 31, 9, 22);   // 천공 자국
    ctx.save(); ctx.translate(-W / 2 + 96, -20); ctx.beginPath(); ctx.arc(0, 0, 56, 0, TAU); ctx.fillStyle = 'rgba(207,226,192,0.95)'; ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = '#2f5a3e'; ctx.stroke(); T(ctx, '$', 0, 4, 76, '#2f5a3e', { font: SERIF, rec: false }); ctx.restore();
    ctx.fillStyle = 'rgba(207,226,192,0.95)'; ctx.fillRect(-180, -H / 2 + 20, 520, 70); T(ctx, 'UNITED STATES TREASURY', 80, -H / 2 + 56, 38, '#22402e', { font: SERIF, rec: false }); ln(ctx, -170, 60, 200, 60, 4, '#22402e'); ln(ctx, 40, 120, 330, 120, 4, '#22402e'); box(ctx, 210, -20, 140, 66, 3, 'rgba(255,255,255,0.8)', 4, '#22402e'); ln(ctx, 232, 14, 330, 14, 8, 'rgba(34,64,46,0.6)'); ctx.restore();
  }
  RAW('np_check', (ctx, it, k, age, info) => {
    const n = it.n || 1, s = it.cs || 1;
    if (n === 1) { const q = eo(seg(age, at(info, it.t0 || 0), at(info, it.t0 || 0) + 0.7)); ctx.save(); ctx.translate((1 - q) * 500, (1 - q) * -260); ctx.rotate(-0.05 + Math.sin(age * 0.9) * 0.018 + (1 - q) * 0.5); check(ctx, s); if (it.stamp) { const t0 = at(info, it.stamp.t), z = seg(age, t0, t0 + 0.16); if (z > 0) { ctx.save(); ctx.rotate(-0.1); const zz = 1.8 - 0.8 * eo(z); ctx.scale(zz, zz); box(ctx, -300 * s, -70 * s, 600 * s, 140 * s, 12, 'rgba(255,255,255,0.92)', 12, '#c8281c'); T(ctx, it.stamp.s, 0, 4, 84 * s, '#c8281c', { tag: 'np_stamp' }); ctx.restore(); } } recM(ctx, -380 * s, -165 * s, 380 * s, 165 * s, 'np_check'); ctx.restore(); return; }
    for (let i = 0; i < n; i++) { const r = M.rng(i + 31), u = ((age * (0.10 + 0.05 * r()) + r()) % 1), z = 0.16 + 0.26 * r(), x = -1200 + u * 2400, y = -330 + r() * 560 + Math.sin(age * 1.5 + i) * 34; ctx.save(); ctx.translate(x, y); ctx.rotate(Math.sin(age * 0.9 + i * 2) * 0.35); check(ctx, z * s); ctx.restore(); }
  }, 0.1);
  RAW('np_mailbox', (ctx, it, k, age, info) => {                      // 미국식 우편함 (기둥 바닥 0)
    const s = it.ms || 1, t0 = at(info, it.t0 || 0.6), q = eio(seg(age, t0, t0 + 0.7)), f = eo(seg(age, t0 + 0.9, t0 + 1.3)); ctx.save(); ctx.scale(s, s);
    box(ctx, -20, -210, 40, 220, 3, '#7a5230', 5); ctx.beginPath(); ctx.moveTo(-190, -210); ctx.lineTo(-190, -330); ctx.arc(-110, -330, 80, Math.PI, 0); ctx.lineTo(-30, -210); ctx.closePath(); ctx.fillStyle = '#1c2126'; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
    ctx.save(); ctx.translate(-560 + 330 * q, -420 + 130 * q); ctx.rotate(-0.25 * (1 - q)); ctx.globalAlpha *= 1 - seg(q, 0.94, 1) * 0.0; check(ctx, 0.36); ctx.restore();
    ctx.beginPath(); ctx.moveTo(-110, -410); ctx.lineTo(180, -410); ctx.arc(180, -330, 80, -Math.PI / 2, 0); ctx.lineTo(260, -210); ctx.lineTo(-30, -210); ctx.lineTo(-30, -330); ctx.arc(-110, -330, 80, 0, -Math.PI / 2, true); ctx.closePath(); ctx.fillStyle = grad(ctx, -410, -210, ['#c3ced4', '#93a2aa', '#74838b']); ctx.fill(); ctx.stroke();
    ctx.save(); ctx.translate(120, -300); ctx.rotate(-Math.PI / 2 * f); ctx.fillStyle = '#d4382c'; ctx.fillRect(0, -7, 100, 14); ctx.fillRect(66, -34, 40, 34); ctx.restore(); T(ctx, 'U.S. MAIL', 110, -244, 36, '#3a464c', { rec: false }); recM(ctx, -190, -410, 260, 0, 'np_mailbox'); ctx.restore();
  }, 0.1);

  // ============================================================ 세 기금 항아리 (정점) {jars:[{s, lvl:[[t,v]], c}], flow:[{a, b, t, lab}]}
  RAW('np_jars', (ctx, it, k, age, info) => {
    const J = it.jars, W = it.w || 330, H = it.h || 400, gx = it.gx || 540, x0 = -((J.length - 1) * gx) / 2;
    J.forEach((j, i) => { const x = x0 + i * gx, v = clamp(keyv(info, j.lvl, age, 0.5, j.dur || 1.6)), top = H * v; ctx.save(); ctx.translate(x, 0); ctx.fillStyle = 'rgba(214,236,240,0.14)'; ctx.beginPath(); ctx.roundRect(-W / 2, -H, W, H, 40); ctx.fill(); ctx.save(); ctx.beginPath(); ctx.roundRect(-W / 2, -H, W, H, 40); ctx.clip(); const n = Math.floor(top / 26); for (let r = 0; r < n; r++) for (let c = 0; c < 6; c++) { box(ctx, -W / 2 + 12 + c * (W - 16) / 6 + (r % 2) * 8, -(r + 1) * 26, (W - 16) / 6 - 8, 24, 10, (r + c) % 2 ? '#e8bb4a' : '#d6a02f', 2.5, '#5b3d0c'); } ctx.restore();
      ctx.beginPath(); ctx.roundRect(-W / 2, -H, W, H, 40); ctx.lineWidth = 9; const low = v < 0.06; ctx.strokeStyle = low ? `rgba(255,110,80,${0.65 + 0.35 * Math.sin(age * 7)})` : '#cfe0e2'; ctx.stroke(); box(ctx, -W / 2 - 14, -H - 30, W + 28, 44, 10, '#8a6a48', 5); ctx.fillStyle = 'rgba(255,255,255,0.18)'; ctx.fillRect(-W / 2 + 24, -H + 40, 20, H - 90);
      T(ctx, j.s, 0, 54, 46, '#fff', { plate: low ? 'rgba(170,40,24,0.94)' : 'rgba(20,14,10,0.86)', tag: 'np_jar' }); recM(ctx, -W / 2, -H, W / 2, 0, 'np_jars'); ctx.restore(); });
    (it.flow || []).forEach((f) => { const t0 = at(info, f.t), q = seg(age, t0, t0 + 0.6), e = seg(age, t0 + (f.d || 3), t0 + (f.d || 3) + 0.5); if (q <= 0) return; const xa = x0 + f.a * gx, xb = x0 + f.b * gx, y = -H - 60, my = y - 190 - (f.hi || 0); for (let i = 0; i < 16; i++) { const u = ((age - t0) * 0.7 + i / 16) % 1; if (u > (age - t0) * 0.9 || e >= 1) continue; const w = 1 - u, px = w * w * xa + 2 * w * u * (xa + xb) / 2 + u * u * xb, py = w * w * y + 2 * w * u * my + u * u * y; ctx.save(); ctx.globalAlpha *= 1 - e; ctx.beginPath(); ctx.ellipse(px, py, 20, 20 * (0.4 + 0.6 * Math.abs(Math.sin(age * 6 + i))), 0, 0, TAU); ctx.fillStyle = '#ffcf4a'; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = '#5b3d0c'; ctx.stroke(); ctx.restore(); } });
  }, 0.1);

  // ============================================================ 전화기 (지금 확인할 3가지) {title, rows:[{s, sub, t}]}
  RAW('np_phone', (ctx, it, k, age, info) => {
    const W = it.w || 900, H = it.h || 640, x0 = -W / 2, y0 = -H / 2, rows = it.rows || [], rh = (H - 150) / Math.max(3, rows.length);
    ctx.save(); ctx.rotate(Math.sin(age * 0.8) * 0.005); ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 20; box(ctx, x0 - 18, y0 - 18, W + 36, H + 36, 52, '#1a2126'); ctx.restore(); box(ctx, x0, y0, W, H, 38, '#f3f8f6'); ctx.fillStyle = TEAL; ctx.beginPath(); ctx.roundRect(x0, y0, W, 116, [38, 38, 0, 0]); ctx.fill(); T(ctx, it.title || '', 0, y0 + 62, 50, '#fff', { tag: 'np_phone' });
    rows.forEach((r, i) => { const y = y0 + 136 + i * rh, t0 = at(info, r.t || 0), q = eo(seg(age, t0, t0 + 0.45)); box(ctx, x0 + 28, y, W - 56, rh - 18, 18, q > 0 ? '#ffffff' : '#e6eeeb', 4, q > 0 ? TEAL : '#c3d0cb'); const bx = x0 + 88, by = y + (rh - 18) / 2; box(ctx, bx - 34, by - 34, 68, 68, 14, q > 0 ? TEAL : '#fff', 5, q > 0 ? TEAL : '#a9bab4'); if (q > 0) { ctx.beginPath(); ctx.moveTo(bx - 18, by); ctx.lineTo(bx - 4, by + 15); ctx.lineTo(bx - 4 + 26 * q, by + 15 - 32 * q); ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.strokeStyle = '#fff'; ctx.stroke(); } T(ctx, r.s, x0 + 152, r.sub ? by - 26 : by, 48, q > 0 ? INK : '#7c908a', { align: 'left', tag: 'np_phone' }); if (r.sub) T(ctx, r.sub, x0 + 152, by + 34, 40, q > 0 ? '#c8461f' : '#9fb0aa', { align: 'left', weight: 700, tag: 'np_phone' }); });
    recM(ctx, x0, y0, -x0, -y0, 'np_phone'); ctx.restore();
  }, 0.1);

  // ============================================================ 녹음 자막 · 시대 색
  RAW('np_sub', (ctx, it, k, age) => {
    const ko = it.ko || [], W = it.w || 1100, q = eo(seg(age, 0, 0.4)), H = ko.length * 74 + 90; ctx.save(); ctx.globalAlpha *= q; box(ctx, -W / 2, -H / 2, W, H, 10, 'rgba(8,20,24,0.84)'); for (let i = 0; i < 40; i++) { const h = 6 + 34 * Math.abs(Math.sin(age * (5 + (i % 5)) + i * 1.7)); ctx.fillStyle = GOLD; ctx.fillRect(-W / 2 + 40 + i * ((W - 80) / 40), -H / 2 + 34 - h / 2, 9, h); } ko.forEach((s, i) => T(ctx, s, 0, -H / 2 + 106 + i * 74, 50, '#fff', { tag: 'np_sub' })); ctx.restore();
  }, 0.1);
  RAW('np_grade', (ctx, it) => {
    const era = it.era || 'now', C = { now: 'rgba(120,230,210,0.14)', vault: 'rgba(60,210,200,0.18)', warm: 'rgba(255,190,110,0.26)', us82: 'rgba(255,170,100,0.26)', night: 'rgba(130,150,255,0.18)' };
    ctx.save(); ctx.translate(-960, -440); ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = C[era] || C.now; ctx.fillRect(-160, -140, 2240, 1240); ctx.globalCompositeOperation = 'source-over';
    const v = ctx.createRadialGradient(960, 440, 620, 960, 440, 1300), d = era === 'now' ? 0.2 : era === 'vault' ? 0.4 : 0.42; v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${d})`); ctx.fillStyle = v; ctx.fillRect(-160, -140, 2240, 1240); ctx.restore();
  }, 0);
})();
