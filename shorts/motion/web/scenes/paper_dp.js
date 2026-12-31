// scenes/paper_dp.js — 경제 롱폼 8편 '대공황 전 가장 먼저 무너지는 산업' 전용 조각 (2026-12-23). 모두 제 색(X.RAWC).
//   dp_bg     장소: 'blue' 청사진(1920년대) · 'site' 회색 하늘 공사장(지금 한국) · 'hall' 1929년 강연장 · 'kitchen' 1932년 밤 부엌 ·
//             'home' 지금 집 식탁(낮) · 'street' 지금 동네 골목 · 'dark' 정점의 어둠
//   dp_ruler  줄자 시간표 (이 편을 꿰는 소품) {yr:[[t, 가운데 연도]], span, marks:[{yr, s, t, c, lv(1~3), up}], snap:t (되감겨 사라짐)}
//   dp_row    집 줄 {n, vals:[[t, v]], cols} v 채만 지어지고 나머지는 점선
//   dp_frame  나무 뼈대 집 {prog:[[t, 0~1]], wood:t (목재가 노랗게), third:t (3분의 1 만 밝게)}
//   dp_cal    31개월 달력 {n, y0, m0, step, t0, rest}
//   dp_apt    아파트 뼈대 {vals:[[t, 0~1]], floors, lab, h}
//   dp_people 사람 줄 {n, cols, dark:[{t, i:[…]}], c, helmet, ps}
//   dp_sacks  밀 자루 {vals:[[t, 개수]], max}
//   dp_paper  대출 서류 {title, rows:[[이름, 값]], ring:[{t, row}], stamp:{t, s}}
//   dp_store  동네 가게 줄 {n, shut:[[t, [0~1…]]], signs:[…], rent:[…]}
//   dp_bars   기둥 {items:[{s, v, lab, c, t}], h, bw, gap}
//   dp_page   옛 지면 {img, view:[[t, [가운데x, 가운데y, 배율]]], hl:[{t, x0, x1, y, h}]} (그림 안 0~1 좌표)
//   dp_sub    녹음 자막 {en, ko:[줄], w}
//   dp_grade  시대 색 (맨 위): 'blue' · 'now' · 'night' · 'day'
//   인물: dp_worker 지금 건설 노동자(안전모) · dp_carp 1920년대 목수 · dp_fisher 어빙 피셔(안경·흰 턱수염)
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
  const INK = '#10202e', SANS = '"Pretendard", sans-serif', SERIF = '"Hahmlet", serif';
  const LINE = '#dcecff', YEL = '#ffd23f', ORG = '#ff8a2a', RED = '#ff5f4d';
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
    if (o.rec !== false) recT(ctx, x0 - (o.plate ? 20 : 0), y - size * 0.62, x0 + w + (o.plate ? 20 : 0), y + size * 0.62, o.tag || 'dp_text', s);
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

  // ============================================================ 인물
  const P = X.grP || (X.grP = {});
  Object.assign(P, {
    dp_worker: { pants: '#3c4652', skin: '#e9bd96', hair: 'helmet', hairC: '#1e1a18', helmC: '#f4f1e6', coat: '#ff8a2a', lapel: '#e3711a', shirt: '#ff8a2a', tie: null, sweater: true, brow: '#1e1a18', smile: 0.15, beard: 'stubble' },
    dp_carp: { pants: '#3a4a60', skin: '#eec39d', hair: 'hat', hairC: '#5a3a22', hatC: '#b08a58', coat: '#4a6486', lapel: '#3c5474', shirt: '#e8e0cc', tie: null, sweater: true, brow: '#4a2f1c', smile: 0.2 },
    dp_fisher: { pants: '#2b2d33', skin: '#eec6a6', hair: 'part', hairC: '#b9b4aa', beard: 'full', beardC: '#d2cdc2', coat: '#33363f', lapel: '#262931', shirt: '#f2eee2', tie: 'tie', tieC: '#5a2f34', glasses: true, brow: '#a49e92', smile: 0.4 },
  });

  // ============================================================ 바탕 (x=960 y=440)
  function crane(ctx, x, y, h, ang, col) {                             // 타워크레인: 팔이 천천히 돎 (팔 길이가 cos 로 줄었다 늘어남)
    ctx.strokeStyle = col; ctx.lineCap = 'butt';
    ln(ctx, x - 14, y, x - 14, y - h, 6, col); ln(ctx, x + 14, y, x + 14, y - h, 6, col);
    for (let i = 0; i < h / 40; i++) { ln(ctx, x - 14, y - i * 40, x + 14, y - (i + 1) * 40, 3, col); ln(ctx, x + 14, y - i * 40, x - 14, y - (i + 1) * 40, 3, col); }
    const L = 460 * Math.cos(ang), B = -150 * Math.cos(ang), top = y - h;
    ln(ctx, x + B, top, x + L, top, 9, col); ln(ctx, x, top - 70, x + L * 0.9, top - 4, 3, col); ln(ctx, x, top - 70, x + B, top - 4, 3, col); ln(ctx, x, top, x, top - 70, 8, col);
    ctx.fillStyle = col; ctx.fillRect(x + B - 20, top, 40, 46);
    const hx = x + L * 0.72; ln(ctx, hx, top, hx, top + 170, 2, col); ctx.fillStyle = ORG; ctx.fillRect(hx - 32, top + 170, 64, 12);
  }
  RAW('dp_bg', (ctx, it, k, age) => {
    const kind = it.kind || 'blue';
    ctx.save(); ctx.translate(-960, -440);
    const full = (g) => { ctx.fillStyle = g; ctx.fillRect(-160, -140, 2240, 1240); };
    if (kind === 'blue') {                                            // 청사진: 파란 종이 + 천천히 흐르는 모눈 + 접힌 자국 + 옅은 집 도면
      full(grad(ctx, -140, 1100, ['#123f74', '#0f3767', '#0b2b54']));
      const dx = (age * 6) % 48;
      for (let x = -160 - dx, i = 0; x < 2080; x += 48, i++) ln(ctx, x, -140, x, 1100, 1.2, 'rgba(190,220,255,0.10)');
      for (let y = -140; y < 1100; y += 48) ln(ctx, -160, y, 2080, y, 1.2, 'rgba(190,220,255,0.10)');
      const d2 = (age * 6) % 240; for (let x = -160 - d2; x < 2300; x += 240) ln(ctx, x, -140, x, 1100, 2, 'rgba(200,226,255,0.16)');
      for (let y = 100; y < 1100; y += 240) ln(ctx, -160, y, 2080, y, 2, 'rgba(200,226,255,0.16)');
      ctx.save(); ctx.globalAlpha = 0.16; ctx.strokeStyle = LINE; ctx.lineWidth = 3;    // 구석의 평면도
      ctx.strokeRect(1500, 560, 360, 250); ln(ctx, 1640, 560, 1640, 700, 3, LINE); ln(ctx, 1500, 700, 1720, 700, 3, LINE); ctx.beginPath(); ctx.arc(1640, 700, 60, 0, Math.PI / 2); ctx.stroke();
      ctx.strokeRect(70, 60, 300, 200); ln(ctx, 220, 60, 220, 180, 3, LINE); ctx.beginPath(); ctx.arc(220, 180, 50, Math.PI / 2, Math.PI); ctx.stroke(); ctx.restore();
      [640, 1290].forEach((x) => { const g = ctx.createLinearGradient(x - 26, 0, x + 26, 0); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.45, 'rgba(255,255,255,0.07)'); g.addColorStop(0.55, 'rgba(0,0,0,0.14)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(x - 26, -140, 52, 1240); });
    } else if (kind === 'site') {                                     // 지금 한국 공사장: 회색 하늘 · 먼 아파트 · 크레인 · 가림막
      full(grad(ctx, -140, 860, ['#77858f', '#a5b0b5', '#d3cfc4']));
      for (let i = 0; i < 6; i++) { const x = ((age * (7 + i * 2) + i * 430) % 2700) - 350; ctx.fillStyle = 'rgba(255,255,255,0.13)'; ctx.beginPath(); ctx.ellipse(x, 60 + i * 52, 360, 46, 0, 0, TAU); ctx.fill(); }
      const r = M.rng(5); let x = -160;
      while (x < 2080) { const w = 80 + r() * 70, h = 190 + r() * 230; ctx.fillStyle = '#8f9aa0'; ctx.fillRect(x, 780 - h, w, h + 60); ctx.fillStyle = 'rgba(70,84,94,0.35)'; for (let yy = 800 - h; yy < 770; yy += 24) for (let xx = x + 10; xx < x + w - 12; xx += 22) ctx.fillRect(xx, yy, 12, 12); x += w + 14 + r() * 40; }
      crane(ctx, 1730, 800, 660, Math.sin(age * 0.16) * 0.9 + 0.3, '#4d5b64');
      ctx.fillStyle = '#6f6a60'; ctx.fillRect(-160, 780, 2240, 400);
      for (let i = 0; i < 20; i++) { box(ctx, -150 + i * 116, 730, 112, 76, 2, i % 2 ? '#e9ecea' : '#d9dedd', 2, '#8b9599'); ctx.fillStyle = ORG; ctx.fillRect(-150 + i * 116, 746, 112, 9); }
    } else if (kind === 'hall') {                                     // 1929년 강연장: 나무 벽 · 커튼 · 연단 · 청중 뒷머리
      full(grad(ctx, -140, 1000, ['#3a2718', '#5c3f28', '#2c1c11']));
      for (let i = 0; i < 9; i++) { box(ctx, -120 + i * 250, 30, 210, 520, 6, 'rgba(0,0,0,0.12)', 4, 'rgba(255,214,150,0.12)'); }
      const g = ctx.createRadialGradient(960, 120, 30, 960, 320, 900); g.addColorStop(0, `rgba(255,220,150,${0.34 + 0.03 * Math.sin(age * 1.1)})`); g.addColorStop(1, 'rgba(255,220,150,0)'); ctx.fillStyle = g; ctx.fillRect(-160, -140, 2240, 1240);
      const r = M.rng(9); for (let row = 0; row < 2; row++) for (let i = 0; i < 15; i++) { const x = -90 + i * 146 + row * 70 + r() * 20, y = 840 + row * 70 + Math.sin(age * 0.8 + i * 2.1 + row) * 5; ctx.fillStyle = row ? '#120b06' : '#1d120a'; ctx.beginPath(); ctx.ellipse(x, y, 42, 50, 0, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(x, y + 110, 86, 70, 0, 0, TAU); ctx.fill(); }
    } else if (kind === 'kitchen') {                                  // 1932년 밤 부엌: 창밖 눈 · 흔들리는 등 · 식탁
      full(grad(ctx, -140, 900, ['#1d2a30', '#2f3a3a', '#1a2023']));
      for (let xx = -140; xx < 2080; xx += 70) ln(ctx, xx, -140, xx, 700, 2, 'rgba(255,255,255,0.035)');
      box(ctx, 230, 70, 330, 380, 4, '#0b1a2a', 16, '#5a4632'); ln(ctx, 395, 70, 395, 450, 10, '#5a4632'); ln(ctx, 230, 260, 560, 260, 10, '#5a4632');
      const r = M.rng(4); ctx.fillStyle = 'rgba(230,240,255,0.7)'; for (let i = 0; i < 50; i++) { const sx = 246 + r() * 298, sy = 84 + ((r() * 352 + age * (26 + r() * 30)) % 352); ctx.beginPath(); ctx.arc(sx, sy, 2 + r() * 2, 0, TAU); ctx.fill(); }
      const lx = 960 + Math.sin(age * 0.7) * 16; ln(ctx, 960, -140, lx, 70, 4, '#111'); poly(ctx, [[lx - 34, 66], [lx + 34, 66], [lx + 90, 130], [lx - 90, 130]], '#8a5a2c', 4);
      const g = ctx.createRadialGradient(lx, 140, 20, lx, 480, 900); g.addColorStop(0, 'rgba(255,214,130,0.62)'); g.addColorStop(0.5, 'rgba(255,190,100,0.16)'); g.addColorStop(1, 'rgba(255,190,100,0)'); ctx.fillStyle = g; ctx.fillRect(-160, -140, 2240, 1240);
      ctx.fillStyle = grad(ctx, 720, 1000, ['#7a5230', '#3c2614']); ctx.fillRect(-160, 740, 2240, 400); ctx.fillStyle = 'rgba(255,214,150,0.18)'; ctx.fillRect(-160, 740, 2240, 8);
    } else if (kind === 'home') {                                     // 지금 집 식탁: 낮 창빛 · 벽 · 나무 상판
      full(grad(ctx, -140, 900, ['#e9e1d3', '#ddd2bf', '#cfc0a6']));
      box(ctx, 1290, -40, 470, 470, 6, grad(ctx, -40, 430, ['#a9cbe0', '#dbe9ec']), 14, '#f7f3ea'); ln(ctx, 1525, -40, 1525, 430, 10, '#f7f3ea');
      for (let i = 0; i < 3; i++) { const cx = 1310 + ((age * 9 + i * 170) % 430); ctx.save(); ctx.beginPath(); ctx.rect(1298, -34, 454, 456); ctx.clip(); ctx.fillStyle = 'rgba(255,255,255,0.55)'; ctx.beginPath(); ctx.ellipse(cx, 60 + i * 70, 70, 18, 0, 0, TAU); ctx.fill(); ctx.restore(); }
      ctx.save(); ctx.globalAlpha = 0.22 + 0.03 * Math.sin(age * 0.5); poly(ctx, [[1300, 430], [1760, 430], [1180, 1000], [500, 1000]], '#fff6d8'); ctx.restore();
      ctx.fillStyle = grad(ctx, 760, 1000, ['#b98a58', '#8a6238']); ctx.fillRect(-160, 770, 2240, 400); ctx.fillStyle = 'rgba(255,255,255,0.25)'; ctx.fillRect(-160, 770, 2240, 6);
    } else if (kind === 'street') {                                   // 지금 동네 골목: 해 질 녘 · 전깃줄 · 길
      full(grad(ctx, -140, 800, ['#2f4058', '#8a6a72', '#f0a868']));
      const r = M.rng(8); let x = -160; while (x < 2080) { const w = 150 + r() * 120, h = 420 + r() * 200; ctx.fillStyle = '#3c3a48'; ctx.fillRect(x, 780 - h, w, h); for (let yy = 800 - h; yy < 380; yy += 60) for (let xx = x + 18; xx < x + w - 40; xx += 50) { ctx.fillStyle = r() < 0.35 ? `rgba(255,214,140,${0.6 + 0.2 * Math.sin(age + xx)})` : 'rgba(20,24,36,0.6)'; ctx.fillRect(xx, yy, 28, 32); } x += w + 6; }
      ctx.strokeStyle = '#1c1c26'; ctx.lineWidth = 3; [40, 74, 100].forEach((y, i) => { ctx.beginPath(); ctx.moveTo(-160, y); ctx.quadraticCurveTo(960, y + 90 + Math.sin(age * 0.6 + i) * 8, 2080, y - 10); ctx.stroke(); });
      ctx.fillStyle = grad(ctx, 760, 1100, ['#4b4650', '#2c2a34']); ctx.fillRect(-160, 770, 2240, 400);
    } else {                                                          // 어둠
      full('#05080c');
      const g = ctx.createRadialGradient(960, 440, 40, 960, 440, 900); g.addColorStop(0, `rgba(60,90,130,${0.22 + 0.06 * Math.sin(age * 1.4)})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(-160, -140, 2240, 1240);
    }
    ctx.restore();
  }, 0.02);

  // ============================================================ 줄자 시간표
  RAW('dp_ruler', (ctx, it, k, age, info) => {
    const W = 2160, H = 128, span = it.span || 4, px = (it.w || 1600) / span, cy = keyv(info, it.yr, age, 1929, it.dur || 1.8);
    let off = 0, sag = 0;
    if (it.snap != null) { const s0 = at(info, it.snap), q = seg(age, s0, s0 + 0.55); off = -2600 * q * q; sag = Math.sin(q * 16) * 60 * (1 - q); }
    const xOf = (y) => (y - cy) * px + off;
    ctx.save(); ctx.translate(0, sag);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 14;
    ctx.fillStyle = grad(ctx, -H / 2, H / 2, ['#e2ac1c', '#ffd84a', '#ffe27a', '#f2bf2c']); ctx.fillRect(-W / 2 + off, -H / 2, W, H); ctx.restore();
    const a = Math.floor(cy - span), b = Math.ceil(cy + span);
    for (let y = a; y <= b; y++) for (let m = 0; m < 12; m++) {
      const x = xOf(y + m / 12); if (x < -W / 2 + Math.min(0, off) || x > W / 2 + off) continue;
      if (px < 130 && m % 3) continue;
      const h = m === 0 ? H : m % 6 === 0 ? 50 : m % 3 === 0 ? 38 : 24;
      ctx.fillStyle = m === 0 ? '#b3261a' : INK; ctx.fillRect(x - (m === 0 ? 2.5 : 1.5), -H / 2, m === 0 ? 5 : 3, h);
      if (m === 0) { ctx.save(); ctx.font = `900 ${px < 200 ? 46 : 60}px ${SANS}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = INK; ctx.fillText(String(y), x + 12, 26); ctx.restore(); }
    }
    ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fillRect(-W / 2 + off, -H / 2 + 5, W, 7);
    if (off > -40) recM(ctx, -920, -H / 2, 920, H / 2, 'dp_ruler');
    (it.marks || []).forEach((mk) => {
      const t0 = at(info, mk.t || 0), q = eo(seg(age, t0, t0 + 0.45)); if (q <= 0) return;
      const x = xOf(mk.yr), up = mk.up === false ? 1 : -1, lv = mk.lv || 1, L = (60 + lv * 92) * q; if (x < -900 || x > 900) return;
      const c = mk.c || YEL, y1 = up * (H / 2 + L);
      ln(ctx, x, up * (H / 2 - 20), x, y1, 6, c); ctx.fillStyle = c; ctx.beginPath(); ctx.arc(x, up * (H / 2 - 20), 13, 0, TAU); ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = INK; ctx.stroke();
      ctx.save(); ctx.globalAlpha *= q; ctx.font = `800 ${mk.size || 48}px ${SANS}`; const w = ctx.measureText(mk.s).width; ctx.restore();
      const dir = mk.align === 'left' ? -1 : mk.align === 'mid' ? 0 : 1, tx = dir === 0 ? x : x + dir * (w / 2 + 18);
      ctx.save(); ctx.globalAlpha *= q; T(ctx, mk.s, clamp(tx, -900 + w / 2, 900 - w / 2), y1 + up * 6, mk.size || 48, mk.dark ? '#fff' : INK, { plate: c, tag: 'dp_mark' }); ctx.restore();
    });
    if (it.link) {                                                    // 두 표시 사이 화살 (몇 년 앞섰나)
      const L = it.link, t0 = at(info, L.t), q = eo(seg(age, t0, t0 + 0.8)); if (q > 0) { const xa = xOf(L.a), xb = xOf(L.b), y = H / 2 + (L.dy || 70), xe = xa + (xb - xa) * q; ln(ctx, xa, y, xe, y, 10, L.c || '#fff'); poly(ctx, [[xe, y - 24], [xe + 34, y], [xe, y + 24]], L.c || '#fff'); ln(ctx, xa, y - 26, xa, y + 26, 8, L.c || '#fff'); if (q > 0.6) T(ctx, L.s, (xa + xb) / 2, y + 74, L.size || 64, L.c || '#fff', { tag: 'dp_link', plate: L.c ? 'rgba(255,255,255,0.88)' : null }); }
    }
    ctx.restore();
  }, 0.05);

  // ============================================================ 집
  function house(ctx, x, y, s, q, ghost) {                             // 바닥 가운데 (x, y) · 크기 s(폭) · q 지어진 정도 · ghost 점선만
    const w = s, h = s * 0.62, rf = s * 0.46;
    ctx.save(); ctx.translate(x, y);
    ctx.setLineDash([12, 10]); ctx.lineWidth = 3.5; ctx.strokeStyle = ghost ? 'rgba(220,236,255,0.6)' : 'rgba(220,236,255,0.4)';
    ctx.beginPath(); ctx.rect(-w / 2, -h, w, h); ctx.moveTo(-w * 0.6, -h); ctx.lineTo(0, -h - rf); ctx.lineTo(w * 0.6, -h); ctx.closePath(); ctx.stroke(); ctx.setLineDash([]);
    if (q > 0) {
      ctx.save(); ctx.beginPath(); ctx.rect(-w, -(h + rf + 60) * q, w * 2, (h + rf + 60) * q + 6); ctx.clip();
      box(ctx, -w / 2, -h, w, h, 2, '#f1e6cc', 5); for (let i = 1; i < 6; i++) ln(ctx, -w / 2, -h + (h * i) / 6, w / 2, -h + (h * i) / 6, 1.5, 'rgba(90,70,40,0.35)');
      box(ctx, w * 0.2, -h - rf * 0.95, w * 0.13, rf * 0.6, 0, '#a5523a', 4); poly(ctx, [[-w * 0.6, -h], [0, -h - rf], [w * 0.6, -h]], '#b4573d', 5);
      box(ctx, -w * 0.1, -h * 0.62, w * 0.2, h * 0.62, 2, '#5d4630', 4); [-0.36, 0.2].forEach((u) => { box(ctx, w * u, -h * 0.7, w * 0.17, h * 0.3, 0, '#ffe08a', 4); ln(ctx, w * (u + 0.085), -h * 0.7, w * (u + 0.085), -h * 0.4, 3, INK); });
      ctx.restore();
    }
    ctx.restore();
  }
  RAW('dp_row', (ctx, it, k, age, info) => {
    const n = it.n || 10, cols = it.cols || n, s = it.hs || 130, gx = it.gx || s * 1.34, gy = it.gy || s * 1.7, rows = Math.ceil(n / cols), v = keyv(info, it.vals, age, n, 1.4);
    const x0 = -((cols - 1) * gx) / 2, y0 = -((rows - 1) * gy) / 2 + s * 0.5;
    for (let i = 0; i < n; i++) { const q = clamp(v - i); const wob = 1 + 0.012 * Math.sin(age * 1.6 + i * 1.3); ctx.save(); ctx.translate(x0 + (i % cols) * gx, y0 + Math.floor(i / cols) * gy); ctx.scale(1, wob); house(ctx, 0, 0, s, eo(q), q <= 0); ctx.restore(); }
    recM(ctx, x0 - s * 0.6, y0 - s * 1.1, -x0 + s * 0.6, y0 + (rows - 1) * gy, 'dp_row');
  }, 0.1);
  RAW('dp_frame', (ctx, it, k, age, info) => {                       // 나무 뼈대: 부재가 하나씩 붙음
    const q = keyv(info, it.prog, age, 1, it.dur || 4), W = it.w || 860, h = W * 0.42, rf = W * 0.3, B = [];
    B.push([-W / 2, 0, W / 2, 0]); for (let i = 0; i <= 10; i++) { const x = -W / 2 + (W * i) / 10; B.push([x, 0, x, -h]); }
    B.push([-W / 2, -h, W / 2, -h]); B.push([-W / 2, 0, -W / 2 + W * 0.2, -h]); B.push([W / 2, 0, W / 2 - W * 0.2, -h]);
    for (let i = 0; i <= 8; i++) { const o = i * 0.012 * W; B.push([-W * 0.56 + (W * 0.56 * i) / 9, -h - (rf * i) / 9, W * 0.56 - (W * 0.56 * i) / 9, -h - (rf * i) / 9 + o * 0]); }
    B.push([-W * 0.58, -h + 8, 0, -h - rf]); B.push([W * 0.58, -h + 8, 0, -h - rf]); B.push([0, -h, 0, -h - rf]);
    const nB = B.length, on = q * nB;
    B.forEach(([a, b, c, d], i) => { const u = clamp(on - i); ctx.setLineDash([10, 10]); ln(ctx, a, b, c, d, 2.5, 'rgba(220,236,255,0.35)'); ctx.setLineDash([]); if (u > 0) { const ex = a + (c - a) * eo(u), ey = b + (d - b) * eo(u); ctx.lineCap = 'square'; ln(ctx, a, b, ex, ey, 24, INK); ln(ctx, a, b, ex, ey, 16, i % 3 ? '#e0a860' : '#cf9148'); ctx.lineCap = 'butt'; } });
    recM(ctx, -W * 0.58, -h - rf, W * 0.58, 10, 'dp_frame');
  }, 0.1);

  // ============================================================ 31개월 달력
  RAW('dp_cal', (ctx, it, k, age, info) => {
    const n = it.n || 31, cols = it.cols || 8, w = it.tw || 118, h = it.th || 104, g = 12, t0 = at(info, it.t0 || 0), st = it.step || 0.1, rows = Math.ceil(n / cols);
    const x0 = -(cols * (w + g) - g) / 2, y0 = -(rows * (h + g) - g) / 2;
    for (let i = 0; i < n; i++) {
      const mm = (it.m0 - 1 + i) % 12 + 1, yy = it.y0 + Math.floor((it.m0 - 1 + i) / 12), x = x0 + (i % cols) * (w + g), y = y0 + Math.floor(i / cols) * (h + g), q = it.done ? 1 : seg(age, t0 + i * st, t0 + i * st + 0.35);
      const sx = Math.abs(Math.cos(q * Math.PI)); ctx.save(); ctx.translate(x + w / 2, y + h / 2); ctx.scale(Math.max(0.05, sx), 1);
      const on = q > 0.5, pul = on && i === n - 1 ? 0.5 + 0.5 * Math.sin(age * 4) : 0;
      box(ctx, -w / 2, -h / 2, w, h, 10, on ? '#c9441f' : '#f4f1e8', 4, pul ? `rgba(255,240,200,${0.4 + 0.6 * pul})` : '#39444b');
      ctx.fillStyle = on ? 'rgba(0,0,0,0.25)' : '#8b979d'; ctx.beginPath(); ctx.roundRect(-w / 2 + 2, -h / 2 + 2, w - 4, 20, [8, 8, 0, 0]); ctx.fill();
      ctx.font = `800 38px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = on ? '#fff' : '#39444b'; ctx.fillText(`${String(yy).slice(2)}.${mm}`, 0, on ? -4 : 10);
      if (on) poly(ctx, [[-13, 24], [13, 24], [0, 42]], '#ffd9b0'); ctx.restore();
    }
    recM(ctx, x0, y0, -x0, -y0, 'dp_cal');
  }, 0.1);

  // ============================================================ 아파트 뼈대 (바닥 가운데가 0,0)
  RAW('dp_apt', (ctx, it, k, age, info) => {
    const F = it.floors || 20, H = it.h || 600, W = it.w || 330, fh = H / F, v = keyv(info, it.vals, age, 1, it.dur || 2.0), up = v * F, pre = info.exp || 0;
    ctx.setLineDash([14, 10]); ctx.lineWidth = 4; ctx.strokeStyle = 'rgba(32,46,56,0.75)'; ctx.strokeRect(-W / 2, -H, W, H); ctx.setLineDash([]);
    const n = Math.ceil(up);
    for (let i = 0; i < n; i++) {
      const q = clamp(up - i), y = -(i + 1) * fh; ctx.save(); ctx.globalAlpha *= q;
      ctx.fillStyle = '#6f7b82'; ctx.fillRect(-W / 2, y, W, fh); ctx.fillStyle = '#b9c1c2'; ctx.fillRect(-W / 2 - 8, y + fh - 7, W + 16, 7);
      const done = i < up - 4; for (let c = 0; c < 6; c++) { ctx.fillStyle = done ? (Math.sin(i * 7.3 + c * 3.1) > 0.35 ? '#ffe3a0' : '#cfe0e6') : '#4a565d'; ctx.fillRect(-W / 2 + 14 + (c * (W - 20)) / 6, y + 4, W / 6 - 12, fh - 14); }
      if (!done) { ctx.fillStyle = 'rgba(255,138,42,0.55)'; ctx.fillRect(-W / 2, y, W, fh - 7); }
      ctx.restore();
    }
    ctx.lineWidth = 5; ctx.strokeStyle = '#26323a'; ctx.strokeRect(-W / 2, -up * fh, W, up * fh);
    if (it.mark != null) { const q = eo(seg(age, at(info, it.mark), at(info, it.mark) + 0.5)); ctx.save(); ctx.globalAlpha *= 0.5 * q; ctx.fillStyle = '#c84414'; ctx.fillRect(-W / 2, -up * fh, W, up * fh); ctx.restore(); }
    if (it.lab && (it.labt == null || age >= at(info, it.labt))) T(ctx, it.lab, 0, 44, it.ls || 48, it.lc || INK, { tag: 'dp_apt', plate: 'rgba(255,255,255,0.86)' });
    recM(ctx, -W / 2, -H, W / 2, 0, 'dp_apt');
  }, 0.1);

  // ============================================================ 사람
  function man(ctx, x, y, s, c, helmet, bob) {
    ctx.save(); ctx.translate(x, y - bob); ctx.lineWidth = 4; ctx.strokeStyle = INK;
    ctx.beginPath(); ctx.roundRect(-s * 0.3, -s * 0.1, s * 0.6, s * 0.75, s * 0.2); ctx.fillStyle = c; ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.roundRect(-s * 0.24, s * 0.5, s * 0.2, s * 0.5, 8); ctx.roundRect(s * 0.04, s * 0.5, s * 0.2, s * 0.5, 8); ctx.fillStyle = '#3c4652'; ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.arc(0, -s * 0.36, s * 0.23, 0, TAU); ctx.fillStyle = c === '#5b6670' ? '#8a9298' : '#efc8a2'; ctx.fill(); ctx.stroke();
    if (helmet) { ctx.beginPath(); ctx.arc(0, -s * 0.42, s * 0.27, Math.PI, 0); ctx.closePath(); ctx.fillStyle = c === '#5b6670' ? '#a9b0b4' : '#fff7e2'; ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.roundRect(-s * 0.33, -s * 0.45, s * 0.66, s * 0.08, 4); ctx.fill(); ctx.stroke(); }
    ctx.restore();
  }
  RAW('dp_people', (ctx, it, k, age, info) => {
    const n = it.n || 4, cols = it.cols || n, s = it.ps || 150, pl = eo(seg(age, at(info, it.t0 || 0), at(info, it.t0 || 0) + 0.4)), gx = it.gx || s * 0.95, gy = s * 1.6, rows = Math.ceil(n / cols), x0 = -((cols - 1) * gx) / 2, y0 = -((rows - 1) * gy) / 2;
    if (it.plank !== false) { const hw = ((cols - 1) * gx) / 2 + s * 0.6; ctx.save(); ctx.globalAlpha *= pl; for (let q = 0; q <= 4; q++) { const px = -hw + 30 + (q * (2 * hw - 60)) / 4; ctx.fillStyle = '#7d868a'; ctx.fillRect(px - 5, y0 + s * 1.04, 10, 90); } box(ctx, -hw, y0 + s * 1.0, hw * 2, 24, 3, '#c98f4a', 4); ctx.restore(); }   // 비계 발판 (공중에 떠 보이지 않게)
    for (let i = 0; i < n; i++) {
      const T0 = at(info, it.t0 || 0) + i * (it.step == null ? 0.12 : it.step), q = eo(seg(age, T0, T0 + 0.35)); if (q <= 0) continue;
      let c = it.c || ORG, dq = 0; (it.dark || []).forEach((d) => { if (d.i.includes(i) && age >= at(info, d.t)) { c = '#5b6670'; dq = eo(seg(age, at(info, d.t), at(info, d.t) + 0.6)); } });
      ctx.save(); ctx.globalAlpha *= q; man(ctx, x0 + (i % cols) * gx, y0 + Math.floor(i / cols) * gy + (1 - q) * 60 + dq * 26, s, c, it.helmet !== false, dq ? 0 : Math.max(0, Math.sin(age * 2.2 + i)) * 7); ctx.restore();
    }
    recM(ctx, x0 - s * 0.35, y0 - s * 0.7, -x0 + s * 0.35, y0 + (rows - 1) * gy + s, 'dp_people');
  }, 0.1);

  RAW('dp_sacks', (ctx, it, k, age, info) => {                       // 밀 자루: 같은 빚을 갚는 데 필요한 자루 수
    const v = keyv(info, it.vals, age, 1, 0.9), s = it.ps || 150, m = it.max || 4;
    for (let i = 0; i < m; i++) { const q = clamp(v - i); if (q <= 0) continue; const x = (i - (m - 1) / 2) * s * 1.2, y = -(1 - eo(q)) * 260; ctx.save(); ctx.translate(x, y); ctx.rotate(Math.sin(i * 2) * 0.03 + Math.sin(age * 1.3 + i) * 0.008); ctx.globalAlpha *= clamp(q * 3);
      ctx.beginPath(); ctx.moveTo(-s * 0.42, s * 0.55); ctx.bezierCurveTo(-s * 0.58, 0, -s * 0.44, -s * 0.4, -s * 0.2, -s * 0.5); ctx.lineTo(s * 0.2, -s * 0.5); ctx.bezierCurveTo(s * 0.44, -s * 0.4, s * 0.58, 0, s * 0.42, s * 0.55); ctx.closePath(); ctx.fillStyle = '#d9b67a'; ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke();
      poly(ctx, [[-s * 0.2, -s * 0.5], [s * 0.2, -s * 0.5], [s * 0.3, -s * 0.72], [-s * 0.3, -s * 0.72]], '#c79f5e', 5); ln(ctx, -s * 0.22, -s * 0.5, s * 0.22, -s * 0.5, 9, '#7a5a2c');
      for (let j = 0; j < 5; j++) { ctx.save(); ctx.translate(0, s * 0.28 - j * s * 0.1); [-1, 1].forEach((d) => { ctx.beginPath(); ctx.ellipse(d * s * 0.08, 0, s * 0.075, s * 0.035, d * -0.7, 0, TAU); ctx.fillStyle = '#8a5f1e'; ctx.fill(); }); ctx.restore(); } ln(ctx, 0, s * 0.42, 0, -s * 0.18, 4, '#8a5f1e'); ctx.restore(); }
    recM(ctx, -m * s * 0.6, -s * 0.72, m * s * 0.6, s * 0.56, 'dp_sacks');
  }, 0.1);

  // ============================================================ 대출 서류
  RAW('dp_paper', (ctx, it, k, age, info) => {
    const W = it.w || 980, rows = it.rows || [], rh = 120, H = 150 + rows.length * rh + 40 + (it.extra || 0), x0 = -W / 2, y0 = -H / 2;
    ctx.save(); ctx.rotate(-0.012 + Math.sin(age * 0.5) * 0.004);
    ctx.save(); ctx.shadowColor = 'rgba(30,20,10,0.4)'; ctx.shadowBlur = 34; ctx.shadowOffsetY = 16; box(ctx, x0, y0, W, H, 6, '#fffdf6'); ctx.restore();
    ctx.fillStyle = '#2f5d8c'; ctx.fillRect(x0, y0, W, 104); T(ctx, it.title || '', x0 + 44, y0 + 54, 54, '#fff', { align: 'left', tag: 'dp_paper' });
    rows.forEach(([a, b], i) => { const y = y0 + 150 + i * rh + 30; T(ctx, a, x0 + 84, y, 48, '#33424d', { align: 'left', weight: 700, tag: 'dp_paper' }); T(ctx, b, -x0 - 96, y, 52, INK, { align: 'right', tag: 'dp_paper' }); ln(ctx, x0 + 40, y + 56, -x0 - 40, y + 56, 2, 'rgba(40,60,80,0.25)'); });
    (it.ring || []).forEach((r) => { const q = eo(seg(age, at(info, r.t), at(info, r.t) + 0.7)); if (q <= 0) return; const y = y0 + 180 + r.row * rh; ctx.beginPath(); for (let j = 0; j <= 60 * q; j++) { const th = -2.6 + (j / 60) * TAU * 1.08, xx = Math.cos(th) * (W * 0.485 + j * 0.15), yy = y + Math.sin(th) * (54 + j * 0.08); j ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.strokeStyle = RED; ctx.stroke(); });
    if (it.stamp) { const t0 = at(info, it.stamp.t), q = seg(age, t0, t0 + 0.18); if (q > 0) { ctx.save(); ctx.translate(it.stamp.x || 0, it.stamp.y || H * 0.32); ctx.rotate(-0.09); const z = 1.7 - 0.7 * eo(q); ctx.scale(z, z); ctx.globalAlpha *= q; box(ctx, -330, -66, 660, 132, 12, 'rgba(255,253,246,0.94)', 10, '#c8281c'); T(ctx, it.stamp.s, 0, 2, 72, '#c8281c', { tag: 'dp_stamp' }); ctx.restore(); } }
    recM(ctx, x0, y0, -x0, -y0, 'dp_paper'); ctx.restore();
  }, 0.1);

  // ============================================================ 동네 가게
  RAW('dp_store', (ctx, it, k, age, info) => {
    const n = it.n || 4, w = it.sw || 400, h = it.h || 430, sh = keyv(info, it.shut, age, new Array(n).fill(0), 1.6), x0 = -(n * w) / 2, cols = ['#c9553d', '#3f7f78', '#d99a34', '#5a6fa8', '#8a5a8a'];
    for (let i = 0; i < n; i++) {
      const x = x0 + i * w, v = clamp(sh[i] || 0); box(ctx, x + 6, -h, w - 12, h, 4, '#cfc6b6', 5);
      box(ctx, x + 6, -h, w - 12, 88, 4, v > 0.95 ? '#6b6660' : cols[i % 5], 5); T(ctx, (it.signs || [])[i] || '', x + w / 2, -h + 46, 48, v > 0.95 ? '#a8a29a' : '#fff', { tag: 'dp_store' });
      const ix = x + 28, iy = -h + 104, iw = w - 56, ih = h - 116; const lit = 0.85 + 0.12 * Math.sin(age * 1.7 + i * 2);
      box(ctx, ix, iy, iw, ih, 2, `rgba(255,226,150,${lit})`, 5); ln(ctx, ix + iw * 0.62, iy, ix + iw * 0.62, iy + ih, 6, '#6a5a48');
      ctx.fillStyle = 'rgba(110,74,40,0.55)'; ctx.fillRect(ix + 16, iy + ih * 0.55, iw * 0.5, 12); for (let j = 0; j < 4; j++) { ctx.beginPath(); ctx.arc(ix + 40 + j * 46, iy + ih * 0.5, 16, 0, TAU); ctx.fill(); }
      if (v > 0) { const yy = ih * eo(v); ctx.save(); ctx.beginPath(); ctx.rect(ix, iy, iw, yy); ctx.clip(); ctx.fillStyle = '#8f979b'; ctx.fillRect(ix, iy, iw, ih); for (let q = 0; q < ih; q += 22) { ctx.fillStyle = 'rgba(0,0,0,0.2)'; ctx.fillRect(ix, iy + q, iw, 5); ctx.fillStyle = 'rgba(255,255,255,0.2)'; ctx.fillRect(ix, iy + q + 6, iw, 3); } ctx.restore(); ctx.fillStyle = '#4c5357'; ctx.fillRect(ix, iy + yy - 10, iw, 12); }
      if ((it.rent || []).includes(i) && v > 0.97) { box(ctx, ix + iw / 2 - 90, iy + ih * 0.34, 180, 92, 4, '#fffdf4', 5); T(ctx, '임대', ix + iw / 2, iy + ih * 0.34 + 48, 60, '#c8281c', { tag: 'dp_rent' }); }
    }
    recM(ctx, x0, -h, -x0, 0, 'dp_store');
  }, 0.1);

  // ============================================================ 기둥 (바닥 0)
  RAW('dp_bars', (ctx, it, k, age, info) => {
    const a = it.items || [], H = it.h || 480, bw = it.bw || 220, gap = it.gap || 150, mx = it.vmax || Math.max(...a.map((b) => b.v)), x0 = -((a.length - 1) * (bw + gap)) / 2, col = it.ink || LINE;
    ln(ctx, x0 - bw, 0, -x0 + bw, 0, 5, col);
    a.forEach((b, i) => { const t0 = at(info, b.t || 0) + (b.t ? 0 : i * 0.15), q = eo(seg(age, t0, t0 + 0.9)), h = Math.max(3, (H * b.v) / mx) * q, x = x0 + i * (bw + gap), c = b.c || YEL;
      if (it.stack) { const u = it.stack, m = Math.round((b.v / mx) * u), hh = H / u; for (let j = 0; j < m; j++) { const qq = eo(clamp(q * m - j)); if (qq <= 0) continue; ctx.save(); ctx.globalAlpha *= qq; box(ctx, x - bw / 2, -(j + 1) * hh - (1 - qq) * 80, bw, hh - 6, 4, j % 2 ? c : b.c2 || c, 4); for (let z = 1; z < 7; z++) ln(ctx, x - bw / 2 + (bw * z) / 7, -(j + 1) * hh + 8, x - bw / 2 + (bw * z) / 7, -j * hh - 14, 3, 'rgba(0,0,0,0.22)'); ctx.restore(); } }
      else { const g = ctx.createLinearGradient(x - bw / 2, 0, x + bw / 2, 0); g.addColorStop(0, c); g.addColorStop(1, c); ctx.fillStyle = g; ctx.fillRect(x - bw / 2, -h, bw, h); ctx.fillStyle = 'rgba(255,255,255,0.22)'; ctx.fillRect(x - bw / 2, -h, 26, h); ctx.lineWidth = 4; ctx.strokeStyle = INK; ctx.strokeRect(x - bw / 2, -h, bw, h); }
      if (b.lab && q > 0.4) { ctx.save(); ctx.globalAlpha *= seg(q, 0.4, 0.9); T(ctx, b.lab, x, -h - 62, b.size || 84, b.lc || c, { font: SERIF, weight: 800, tag: 'dp_bar' }); ctx.restore(); }
      T(ctx, b.s, x, 50, it.ls || 48, col, { tag: 'dp_bar', plate: it.ink ? 'rgba(255,255,255,0.88)' : null }); recM(ctx, x - bw / 2, -h, x + bw / 2, 0, 'dp_bars'); });
  }, 0.1);

  // ============================================================ 옛 지면 (화면 가득, 형광펜)
  RAW('dp_page', (ctx, it, k, age, info) => {
    const img = X.imgs[it.img]; if (!img || !img.width) return;
    const W = 2040, H = 1180, v = keyv(info, it.view, age, [0.5, 0.5, 1], it.dur || 5), sc = (W / img.width) * v[2], iw = img.width * sc, ih = img.height * sc, dx = -v[0] * iw + Math.sin(age * 0.35) * 5, dy = -v[1] * ih + Math.cos(age * 0.3) * 5;
    ctx.save(); ctx.beginPath(); ctx.rect(-W / 2, -H / 2, W, H); ctx.clip(); ctx.fillStyle = '#b9ab90'; ctx.fillRect(-W / 2, -H / 2, W, H);
    ctx.filter = 'contrast(1.25) brightness(1.22) sepia(0.35)'; ctx.drawImage(img, dx, dy, iw, ih); ctx.filter = 'none';
    ctx.globalCompositeOperation = 'multiply'; (it.hl || []).forEach((h) => { const t0 = at(info, h.t), q = eio(seg(age, t0, t0 + (h.d || 0.9))); if (q <= 0) return; ctx.fillStyle = h.c || 'rgba(255,214,60,0.8)'; ctx.fillRect(dx + h.x0 * iw, dy + h.y * ih, (h.x1 - h.x0) * iw * q, h.h * ih); });
    ctx.globalCompositeOperation = 'source-over'; const g = ctx.createRadialGradient(0, 0, 420, 0, 0, 1180); g.addColorStop(0, 'rgba(30,18,6,0)'); g.addColorStop(1, 'rgba(30,18,6,0.62)'); ctx.fillStyle = g; ctx.fillRect(-W / 2, -H / 2, W, H); ctx.restore();
    const q = toScreen(ctx, -W / 2, -H / 2, W / 2, H / 2); if (M.RECA) M.RECA.push({ k: 'm', t: 'nx_cine', b: q }); if (X.L.mint && X.MR) X.MR.push(q);
  }, 0.01);

  // ============================================================ 녹음 자막 (오른쪽 칸)
  RAW('dp_sub', (ctx, it, k, age) => {
    const W = it.w || 560, ko = it.ko || [], en = it.en || [], H = 130 + ko.length * 68 + en.length * 46 + 30, x0 = -W / 2, y0 = -H / 2, q = eo(seg(age, 0, 0.4));
    ctx.save(); ctx.globalAlpha *= q; ctx.fillStyle = YEL; ctx.fillRect(x0, y0, 8, H);
    for (let i = 0; i < 26; i++) { const h = 8 + 44 * Math.abs(Math.sin(age * (5 + (i % 5)) + i * 1.7)) * (0.4 + 0.6 * Math.abs(Math.sin(i * 0.6 + age * 2))); ctx.fillStyle = YEL; ctx.fillRect(x0 + 34 + i * 18, y0 + 44 - h / 2, 9, h); }
    let y = y0 + 124; ko.forEach((s) => { T(ctx, s, x0 + 34, y, 48, '#fff', { align: 'left', tag: 'dp_sub' }); y += 68; }); y += 10; en.forEach((s) => { T(ctx, s, x0 + 34, y, 36, '#b9c6d2', { align: 'left', weight: 500, tag: 'dp_sub' }); y += 46; });
    ctx.restore();
  }, 0.1);

  // ============================================================ 시대 색
  RAW('dp_grade', (ctx, it) => {
    const era = it.era || 'now', C = { now: 'rgba(255,190,130,0.20)', blue: 'rgba(60,130,220,0.22)', night: 'rgba(255,170,90,0.22)', day: 'rgba(255,236,190,0.22)' };
    ctx.save(); ctx.translate(-960, -440); ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = C[era] || C.now; ctx.fillRect(-160, -140, 2240, 1240); ctx.globalCompositeOperation = 'source-over';
    const v = ctx.createRadialGradient(960, 440, 620, 960, 440, 1300), d = era === 'day' || era === 'now' ? 0.26 : 0.46; v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${d})`); ctx.fillStyle = v; ctx.fillRect(-160, -140, 2240, 1240); ctx.restore();
  }, 0);
})();
