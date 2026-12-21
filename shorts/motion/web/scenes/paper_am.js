// scenes/paper_am.js — 경제 롱폼 7편 'AI 시대 중산층이 사라지는 이유' 전용 조각 (2026-12-21). 모두 제 색(X.RAWC).
//   am_bg     장소: 'night' 2026 밤 도시(청록 하늘·먼 빌딩 창 깜빡임·구름) · 'lobby' 사무 빌딩 로비(유리 격자·바닥 반사·엘리베이터 빛) ·
//             'class' 직업 훈련 교실(나무 벽·칠판 글 board:[{t, s}]·창 빛줄기) · 'dawn' 새벽 옥상(남색→주황·해가 떠오름·크레인) ·
//             'desk' 밤 사무실 책상 앞(창밖 도시·책상 면)
//   am_tower  소득 빌딩 (이 편을 꿰는 소품): 10층 = 소득 10칸. lit:[[t,[1층…10층 켜진 창 수]]] · hi:[{f:[층…], t, out, c, s}] ·
//             build:[{t, side:'top'|'annex', s}] 새 층 · zoom:[[t, z, 층]] · ends:['아래 글','위 글']
//   am_stairs 경력 계단 {n, labels, gone:[[t, i]] 무너지는 칸, glow:[[t, i]]}
//   am_dots   사람 100명 점 {n, cols, ps(사람 크기 — s 는 조각 배율이라 쓰지 않음), paint:[{t, a, b, c}] (a~b번째 색칠), label}
//   am_bands  소득 세 띠 (위·가운데·아래) {vals:[[t,[위, 가운데, 아래]]], names, unit}
//   am_env    월급 봉투 {share:[[t, v]]} 100칸 중 v 칸이 월급 쪽, 나머지는 '이익' 쪽으로 옮겨 감
//   am_scale  저울 {l, r, tilt:[[t, v(-1~1)]]}
//   am_clock  책상 시계 {sweep:[t0, t1], to:분, label}
//   am_laptop 노트북 화면 막대 {bars:[{s, v, t, c}]}
//   am_grade  시대 색 (맨 위): 'now' 청록 형광 · 'warm' 오후 빛 · 'dawn' 새벽
//   인물: am_young 청년(가벼운 몸·짧은 덥수룩 머리·스웨터) · am_vet 50대 경력자(회색 옆머리·안경·카디건·어깨 넓음)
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
  const OUT = '#10181a', SANS = '"Pretendard", sans-serif', SERIF = '"Hahmlet", serif', PEN = '"NanumPen", "Gaegu", cursive';
  const CY = '#7ff3ff', WARM = '#ffe9b8', RED = '#ff5a52', GREEN = '#6ff0a8';
  function recText(ctx, x0, y0, x1, y1, t, str) {
    if (!M.RECA || ctx.globalAlpha <= 0.3) return;
    const m = ctx.getTransform(), q = [[x0, y0], [x1, y1], [x0, y1], [x1, y0]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
    const xs = q.map((p) => p[0]), ys = q.map((p) => p[1]);
    M.RECA.push({ k: 't', t, s: String(str == null ? t : str).slice(0, 24), plate: 1, b: [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)].map(Math.round) });
  }
  function T(ctx, s, x, y, size, col, o = {}) {
    ctx.save(); ctx.font = `${o.weight || 800} ${size}px ${o.font || SANS}`; ctx.textAlign = o.align || 'center'; ctx.textBaseline = 'middle';
    const w = ctx.measureText(s).width, x0 = o.align === 'left' ? x : o.align === 'right' ? x - w : x - w / 2;
    if (o.plate) { ctx.fillStyle = o.plate; ctx.beginPath(); ctx.roundRect(x0 - 18, y - size * 0.72, w + 36, size * 1.44, 10); ctx.fill(); }
    if (o.glow) { ctx.shadowColor = o.glow; ctx.shadowBlur = o.blur || 18; }
    if (o.stroke) { ctx.lineWidth = o.stroke; ctx.strokeStyle = o.strokeC || 'rgba(0,0,0,0.6)'; ctx.lineJoin = 'round'; ctx.strokeText(s, x, y); }
    ctx.fillStyle = col; ctx.fillText(s, x, y);
    ctx.restore();
    if (o.rec !== false) recText(ctx, x0, y - size * 0.6, x0 + w, y + size * 0.6, o.tag || 'am_text', s);
    return w;
  }
  const box = (ctx, x, y, w, h, r, fill, lw = 0, st = OUT) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = st; ctx.stroke(); } };
  const poly = (ctx, pts, fill, lw = 0, st = OUT) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = st; ctx.stroke(); } };
  const keyv = (info, arr, age, def, dur = 0.8) => {                             // [[t, 값]] → 지금 값 (숫자·배열은 0.8초 동안 이어 바뀜)
    if (!arr || !arr.length) return def;
    const a = arr.map((e) => [at(info, e[0]), e[1]]);
    let cur = a[0][1], prev = a[0][1], t0 = -1e9;
    for (const [t, v] of a) if (age >= t) { prev = cur; cur = v; t0 = t; }
    const k = eio(seg(age, t0, t0 + dur));
    if (typeof cur === 'number') return prev + (cur - prev) * k;
    if (Array.isArray(cur)) return cur.map((v, i) => (typeof v === 'number' ? (prev[i] == null ? v : prev[i] + (v - prev[i]) * k) : v));
    return cur;
  };
  const grainy = (ctx, col, a, n, seed) => { const r = M.rng(seed); ctx.globalAlpha = a; ctx.fillStyle = col; for (let i = 0; i < n; i++) ctx.fillRect(-140 + r() * 2200, -120 + r() * 1200, 2, 2); ctx.globalAlpha = 1; };
  const sky = (ctx, stops, y1) => { const g = ctx.createLinearGradient(0, -120, 0, y1); stops.forEach((c, i) => g.addColorStop(i / (stops.length - 1), c)); ctx.fillStyle = g; ctx.fillRect(-140, -120, 2200, y1 + 120); };

  // ============================================================ 인물
  const P = X.grP || (X.grP = {});
  Object.assign(P, {
    am_young: { pants: '#2c3440', skin: '#f2cfae', hair: 'messy', hairC: '#1e1a18', coat: '#5f8fb0', lapel: '#4f7d9c', shirt: '#5f8fb0', tie: null, sweater: true, brow: '#1e1a18', smile: 0.2 },
    am_vet: { pants: '#3a3430', skin: '#e9bf9c', hair: 'side', hairC: '#b8b3ab', coat: '#7a5a44', lapel: '#6a4c38', shirt: '#e8e4da', tie: null, sweater: true, glasses: true, brow: '#9a948c', smile: 0.35 },
  });

  // ============================================================ 바탕 (x=960 y=440, 맨 아래)
  function cityRow(ctx, seed, y, hMin, hMax, col, winA, age, scale = 1) {
    const r = M.rng(seed); let x = -160;
    while (x < 2100) {
      const w = (60 + r() * 120) * scale, h = hMin + r() * (hMax - hMin);
      ctx.fillStyle = col; ctx.fillRect(x, y - h, w, h + 400);
      if (winA > 0) {
        for (let wy = y - h + 14; wy < y - 8; wy += 22 * scale) for (let wx = x + 8; wx < x + w - 10; wx += 16 * scale) {
          const q = r(); if (q < 0.55) continue;
          const tw = 0.6 + 0.4 * Math.sin(age * (0.3 + q) + wx * 0.07 + wy);
          ctx.fillStyle = q > 0.93 ? `rgba(255,236,190,${winA * tw})` : `rgba(150,240,255,${winA * 0.7 * tw})`;
          ctx.fillRect(wx, wy, 7 * scale, 10 * scale);
        }
      }
      x += w + 6 + r() * 30;
    }
  }
  RAW('am_bg', (ctx, it, k, age, info) => {
    const kind = it.kind || 'night', W = 2200, H = 1200;
    ctx.save(); ctx.translate(-960, -440);
    if (kind === 'night') {                                           // 2026 밤 도시: 청록 하늘 · 구름 · 먼 빌딩 세 겹
      sky(ctx, ['#03121a', '#07303c', '#0f5260'], 900);
      for (let i = 0; i < 5; i++) { const x = ((age * (8 + i * 3) + i * 520) % 2600) - 300, y = 60 + i * 70; ctx.fillStyle = `rgba(160,230,240,${0.05 + i * 0.01})`; ctx.beginPath(); ctx.ellipse(x, y, 320, 40, 0, 0, TAU); ctx.fill(); }
      cityRow(ctx, 3, 760, 160, 420, '#06222b', 0.35, age, 0.8);
      cityRow(ctx, 7, 860, 120, 300, '#041a21', 0.55, age, 1.0);
      ctx.fillStyle = '#020d11'; ctx.fillRect(-140, 860, W, 400);
      ctx.strokeStyle = 'rgba(127,243,255,0.25)'; ctx.lineWidth = 2;
      for (let i = 0; i < 6; i++) { const u = ((age * 0.12 + i / 6) % 1); ctx.beginPath(); ctx.moveTo(-140 + u * 2300, 900 + i * 18); ctx.lineTo(-40 + u * 2300, 900 + i * 18); ctx.stroke(); }   // 길의 차 불빛
      grainy(ctx, '#9ff', 0.04, 1500, 11);
    } else if (kind === 'lobby') {                                    // 로비: 유리 격자 벽 · 반사 바닥 · 엘리베이터 문 빛
      sky(ctx, ['#0a2a33', '#0e3944', '#11414c'], 700);
      ctx.strokeStyle = 'rgba(160,240,255,0.18)'; ctx.lineWidth = 3;
      for (let x = -140; x < 2060; x += 180) { ctx.beginPath(); ctx.moveTo(x, -120); ctx.lineTo(x, 700); ctx.stroke(); }
      for (let y = 40; y < 700; y += 160) { ctx.beginPath(); ctx.moveTo(-140, y); ctx.lineTo(2060, y); ctx.stroke(); }
      cityRow(ctx, 21, 700, 80, 300, 'rgba(4,26,32,0.8)', 0.3, age, 0.7);
      const g = ctx.createLinearGradient(0, 700, 0, 1080); g.addColorStop(0, '#1c3c44'); g.addColorStop(1, '#081a1f'); ctx.fillStyle = g; ctx.fillRect(-140, 700, W, 500);
      ctx.fillStyle = 'rgba(127,243,255,0.06)'; for (let x = -140; x < 2060; x += 180) ctx.fillRect(x, 700, 90, 380);
      const fl = 0.7 + 0.3 * Math.sin(age * 0.7);
      ctx.fillStyle = `rgba(255,240,200,${0.18 * fl})`; ctx.fillRect(1660, 260, 180, 440); box(ctx, 1660, 260, 180, 440, 4, null, 4, 'rgba(200,240,255,0.4)');
      grainy(ctx, '#bff', 0.03, 1200, 13);
    } else if (kind === 'class') {                                    // 직업 훈련 교실: 나무 벽 · 칠판 · 창 빛줄기 · 책상 줄
      ctx.fillStyle = '#6b4a32'; ctx.fillRect(-140, -120, W, H);
      ctx.fillStyle = 'rgba(0,0,0,0.12)'; for (let x = -140; x < 2060; x += 64) ctx.fillRect(x, -120, 3, 900);
      box(ctx, 320, 40, 1280, 420, 8, '#1f3a2e', 14, '#4a3222');
      ctx.fillStyle = 'rgba(255,255,255,0.05)'; for (let i = 0; i < 14; i++) ctx.fillRect(360 + i * 90, 70 + (i * 37 % 300), 70, 6);
      (it.board || []).forEach((b, i) => {                              // 칠판 글: 분필처럼 왼→오로 써짐
        const t0 = at(info, b.t || 0), kk = seg(age, t0, t0 + 0.9);
        if (kk <= 0) return;
        ctx.save(); ctx.beginPath(); ctx.rect(340, 60, 1240 * kk + 20, 380); ctx.clip();
        T(ctx, b.s, 960, 150 + i * 110, b.size || 64, 'rgba(244,244,236,0.92)', { font: PEN, weight: 700, tag: 'am_board' });
        ctx.restore();
      });
      ctx.save(); ctx.globalCompositeOperation = 'screen';
      for (let i = 0; i < 3; i++) { const x = -60 + i * 160 + Math.sin(age * 0.2 + i) * 8; poly(ctx, [[x, -120], [x + 90, -120], [x + 520, 1080], [x + 300, 1080]], `rgba(255,226,160,${0.09 + 0.02 * Math.sin(age * 0.5 + i)})`); }
      ctx.restore();
      ctx.fillStyle = '#4a3222'; ctx.fillRect(-140, 820, W, 400);
      ctx.fillStyle = '#8a6040'; for (let x = 80; x < 1900; x += 460) { box(ctx, x, 760, 340, 40, 6, '#9a7050', 4); ctx.fillRect(x + 20, 800, 16, 120); ctx.fillRect(x + 304, 800, 16, 120); }
      for (let i = 0; i < 30; i++) { const u = ((age * 0.03 + i / 30) % 1), x = 100 + (i * 173 % 900) + u * 400, y = 900 - u * 900; ctx.fillStyle = `rgba(255,236,190,${0.35 * Math.sin(u * Math.PI)})`; ctx.fillRect(x, y, 3, 3); }
      grainy(ctx, '#ffd', 0.05, 1500, 17);
    } else if (kind === 'dawn') {                                     // 새벽 옥상: 남색→주황 · 해가 천천히 · 크레인 두 대 · 도시
      sky(ctx, ['#0b1636', '#38345a', '#c86a4a', '#ffb070'], 820);
      const sy = 760 - Math.min(140, age * 6);
      const g = ctx.createRadialGradient(1360, sy, 10, 1360, sy, 420); g.addColorStop(0, 'rgba(255,220,150,0.95)'); g.addColorStop(0.15, 'rgba(255,190,120,0.6)'); g.addColorStop(1, 'rgba(255,160,100,0)'); ctx.fillStyle = g; ctx.fillRect(900, 300, 900, 700);
      cityRow(ctx, 31, 820, 120, 420, '#1a1a30', 0.2, age, 0.9);
      [[420, 0], [1560, 1]].forEach(([x, i]) => { const sw = Math.sin(age * 0.25 + i * 2) * 0.12;
        ctx.strokeStyle = '#141428'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(x, 820); ctx.lineTo(x, 180); ctx.stroke();
        ctx.save(); ctx.translate(x, 190); ctx.rotate(sw); ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(-120, 0); ctx.lineTo(360, 0); ctx.stroke();
        ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(260, 0); ctx.lineTo(260, 160 + Math.sin(age * 0.8 + i) * 20); ctx.stroke(); ctx.fillStyle = '#141428'; ctx.fillRect(244, 160 + Math.sin(age * 0.8 + i) * 20, 32, 26); ctx.restore(); });
      ctx.fillStyle = '#0d0d1c'; ctx.fillRect(-140, 820, W, 400);
      ctx.strokeStyle = 'rgba(255,190,120,0.3)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-140, 822); ctx.lineTo(2060, 822); ctx.stroke();
      grainy(ctx, '#fdb', 0.04, 1500, 19);
    } else if (kind === 'desk') {                                     // 밤 사무실 책상: 창밖 도시 + 책상 면 + 스탠드 빛
      sky(ctx, ['#041219', '#0a2a33', '#0d3640'], 700);
      cityRow(ctx, 41, 700, 140, 500, '#05202a', 0.5, age, 0.9);
      ctx.strokeStyle = '#0a1c22'; ctx.lineWidth = 28; for (let x = 240; x < 1900; x += 480) { ctx.beginPath(); ctx.moveTo(x, -120); ctx.lineTo(x, 700); ctx.stroke(); }
      const g = ctx.createLinearGradient(0, 680, 0, 1080); g.addColorStop(0, '#3a3028'); g.addColorStop(1, '#1a1410'); ctx.fillStyle = g; ctx.fillRect(-140, 680, W, 500);
      const lg = ctx.createRadialGradient(560, 760, 20, 560, 760, 700); lg.addColorStop(0, 'rgba(255,226,170,0.35)'); lg.addColorStop(1, 'rgba(255,226,170,0)'); ctx.fillStyle = lg; ctx.fillRect(-140, 200, 1600, 900);
      grainy(ctx, '#ffe', 0.04, 1300, 23);
    }
    ctx.restore();
  }, 0.4);

  // ============================================================ 소득 빌딩
  function silo(ctx, x, y, w, h, seed, age, lit) {                  // 창 안 사람 (머리·어깨·모니터 빛)
    const r = M.rng(seed), bob = Math.sin(age * (2 + r() * 2) + seed) * 1.5;
    ctx.fillStyle = 'rgba(10,30,36,0.85)';
    ctx.beginPath(); ctx.arc(x + w * 0.45, y + h * 0.48 + bob, h * 0.15, 0, TAU); ctx.fill();
    ctx.beginPath(); ctx.ellipse(x + w * 0.45, y + h * 0.92 + bob, w * 0.28, h * 0.24, 0, Math.PI, TAU); ctx.fill();
    ctx.fillStyle = `rgba(200,250,255,${0.5 * lit})`; ctx.fillRect(x + w * 0.66, y + h * 0.5, w * 0.18, h * 0.26);
  }
  RAW('am_tower', (ctx, it, k, age, info) => {
    const n = it.floors || 10, cols = it.cols || 8, W = it.w || 860, FH = it.fh || 66, H = n * FH;
    const zk = keyv(info, (it.zoom || []).map(([t, z, f]) => [t, [z, f == null ? (n + 1) / 2 : f]]), age, [1, (n + 1) / 2], 1.4);
    ctx.save();
    ctx.translate(0, (zk[1] - (n + 1) / 2) * FH * (zk[0] - 1) / zk[0] * zk[0]);
    ctx.scale(zk[0], zk[0]);
    const y0 = H / 2;                                                 // 1층 바닥
    // 새 층 (MIT: 위·아래 끝에서 새 일이 생김)
    (it.build || []).forEach((b) => {
      const T0 = at(info, b.t), kk = eo(seg(age, T0, T0 + 1.4)); if (kk <= 0) return;
      if (b.side === 'top') {
        const add = b.n || 2;
        for (let i = 0; i < add; i++) { const yy = -y0 - (i + 1) * FH, show = clamp(kk * add - i);
          ctx.save(); ctx.globalAlpha *= show; box(ctx, -W / 2 + 40, yy, W - 80, FH - 6, 2, '#173f49', 4, '#6fd8e8');
          for (let c = 0; c < cols - 1; c++) { const wx = -W / 2 + 70 + c * (W - 140) / (cols - 1); ctx.fillStyle = 'rgba(255,240,190,0.9)'; ctx.fillRect(wx, yy + 12, (W - 140) / (cols - 1) - 14, FH - 30); silo(ctx, wx, yy + 12, (W - 140) / (cols - 1) - 14, FH - 30, 300 + i * 9 + c, age, 1); }
          ctx.restore(); }
        ctx.strokeStyle = `rgba(255,200,120,${0.7 * (1 - kk)})`; ctx.lineWidth = 4; for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.moveTo(-W / 2 + 40 + i * (W - 80) / 5, -y0 - add * FH - 30); ctx.lineTo(-W / 2 + 40 + i * (W - 80) / 5, -y0); ctx.stroke(); }
        if (b.s) T(ctx, b.s, W / 2 + 40, -y0 - add * FH / 2, 50, WARM, { align: 'left', plate: 'rgba(4,20,26,0.8)', tag: 'am_tower' });
      } else {
        const aw = W * 0.7, ah = FH * 2;
        ctx.save(); ctx.globalAlpha *= kk; ctx.translate(W / 2 + 30 + (1 - kk) * 120, 0);
        box(ctx, 0, y0 - ah, aw, ah, 2, '#173f49', 4, '#6fd8e8');
        for (let r2 = 0; r2 < 2; r2++) for (let c = 0; c < 5; c++) { const wx = 20 + c * (aw - 40) / 5, wy = y0 - ah + 10 + r2 * FH; ctx.fillStyle = 'rgba(255,240,190,0.9)'; ctx.fillRect(wx, wy, (aw - 40) / 5 - 14, FH - 26); silo(ctx, wx, wy, (aw - 40) / 5 - 14, FH - 26, 400 + r2 * 7 + c, age, 1); }
        ctx.restore();
        if (b.s) T(ctx, b.s, W / 2 + 30 + aw / 2, y0 + 50, 50, WARM, { plate: 'rgba(4,20,26,0.8)', tag: 'am_tower' });
      }
    });
    // 몸체
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 40; box(ctx, -W / 2, -y0 - 20, W, H + 20, 4, '#0c2a32', 6, '#3f8f9c'); ctx.restore();
    ctx.fillStyle = '#123842'; ctx.fillRect(-W / 2 + 20, -y0 - 50, W - 40, 30);
    const lit = keyv(info, it.lit, age, new Array(n).fill(cols));
    const lit0 = it.lit && it.lit.length ? it.lit[0][1] : new Array(n).fill(cols);
    for (let f = 0; f < n; f++) {
      const yy = y0 - (f + 1) * FH, r = M.rng(f * 31 + 5);
      const order = Array.from({ length: cols }, (_, i) => i).sort(() => r() - 0.5);
      const on = lit[f] == null ? cols : lit[f];
      ctx.fillStyle = 'rgba(0,0,0,0.25)'; ctx.fillRect(-W / 2 + 6, yy + FH - 6, W - 12, 6);
      for (let j = 0; j < cols; j++) {
        const c = order[j], wx = -W / 2 + 28 + c * (W - 56) / cols, ww = (W - 56) / cols - 12, wy = yy + 10, wh = FH - 22;
        const v = clamp(on - j);                                       // 0 꺼짐 ~ 1 켜짐 (중간 = 깜빡이며 꺼지는 중)
        const fl = v > 0 && v < 1 ? (Math.sin(age * 40 + j) > 0 ? v : v * 0.3) : v;
        ctx.fillStyle = '#0a1e24'; ctx.fillRect(wx, wy, ww, wh);
        if (fl > 0) { ctx.fillStyle = `rgba(${f < 3 ? '255,236,190' : f > 6 ? '200,250,255' : '235,250,240'},${0.85 * fl})`; ctx.fillRect(wx, wy, ww, wh); silo(ctx, wx, wy, ww, wh, f * 17 + c, age, fl); }
        else if ((lit0[f] || 0) > j) { ctx.strokeStyle = 'rgba(127,243,255,0.18)'; ctx.lineWidth = 2; ctx.strokeRect(wx + 2, wy + 2, ww - 4, wh - 4); }   // 비어 버린 자리 (원래 켜졌던 창)
      }
    }
    if (it.ends) { T(ctx, it.ends[0], -W / 2 - 30, y0 - FH / 2, 44, '#bfe8ee', { align: 'right', tag: 'am_tower' }); T(ctx, it.ends[1], -W / 2 - 30, -y0 + FH / 2, 44, '#bfe8ee', { align: 'right', tag: 'am_tower' }); }
    (it.hi || []).forEach((h) => {                                     // 층 강조 띠 + 오른쪽 글
      const T0 = at(info, h.t), kk = eo(seg(age, T0, T0 + 0.5)), ko = h.out != null ? seg(age, at(info, h.out), at(info, h.out) + 0.4) : 0;
      if (kk <= 0 || ko >= 1) return;
      const fs = h.f, top = y0 - Math.max(...fs) * FH, bot = y0 - (Math.min(...fs) - 1) * FH, col = h.c || RED;
      ctx.save(); ctx.globalAlpha *= kk * (1 - ko);
      ctx.strokeStyle = col; ctx.lineWidth = 8; ctx.shadowColor = col; ctx.shadowBlur = 22 * (0.7 + 0.3 * Math.sin(age * 4));
      ctx.strokeRect(-W / 2 - 14, top - 4, (W + 28) * kk, bot - top + 8);
      ctx.restore();
      if (h.s && kk > 0.6) { ctx.save(); ctx.globalAlpha *= 1 - ko; T(ctx, h.s, h.side === 'left' ? -W / 2 - 40 : W / 2 + 40, (top + bot) / 2, h.size || 54, col, { align: h.side === 'left' ? 'right' : 'left', plate: 'rgba(4,20,26,0.82)', tag: 'am_tower' }); ctx.restore(); }
    });
    ctx.restore();
    if (M.RECA) { const m = ctx.getTransform(), sc = Math.hypot(m.a, m.b) * zk[0]; M.RECA.push({ k: 'm', t: 'am_tower', b: [m.e - W / 2 * sc, m.f - (y0 + 50) * sc, m.e + W / 2 * sc, m.f + y0 * sc].map(Math.round) }); }
  }, 0.4);

  // ============================================================ 경력 계단
  RAW('am_stairs', (ctx, it, k, age, info) => {
    const n = it.n || 5, sw = it.sw || 240, sh = it.sh || 110, labels = it.labels || [];
    const x0 = -n * sw / 2;
    for (let i = 0; i < n; i++) {
      let gone = 0, glow = 0;
      (it.gone || []).forEach(([t, j]) => { if (j === i) gone = eo(seg(age, at(info, t), at(info, t) + 1.1)); });
      (it.glow || []).forEach(([t, j]) => { if (j === i) glow = seg(age, at(info, t), at(info, t) + 0.4); });
      const x = x0 + i * sw, top = 240 - (i + 1) * sh;
      ctx.save();
      if (gone > 0) { ctx.translate(Math.sin(i * 3) * 30 * gone, gone * 420); ctx.rotate(gone * 0.35 * (i % 2 ? 1 : -1)); ctx.globalAlpha *= 1 - gone; }
      const g = ctx.createLinearGradient(0, top, 0, 240); g.addColorStop(0, '#2f6f7c'); g.addColorStop(1, '#123a44');
      box(ctx, x, top, sw - 6, 240 - top, 4, g, 5, glow ? CY : '#4fb0c0');
      if (glow) { ctx.save(); ctx.shadowColor = CY; ctx.shadowBlur = 30 * glow; box(ctx, x, top, sw - 6, 14, 3, CY); ctx.restore(); }
      else box(ctx, x, top, sw - 6, 14, 3, '#7fd8e6');
      ctx.restore();
      if (labels[i] && gone < 0.5) T(ctx, labels[i], x + sw / 2 - 3, top + 52, 44, '#e8fbff', { tag: 'am_stairs' });
    }
    if (M.RECA) { const m = ctx.getTransform(), sc = Math.hypot(m.a, m.b); M.RECA.push({ k: 'm', t: 'am_stairs', b: [m.e + x0 * sc, m.f + (240 - n * sh) * sc, m.e - x0 * sc, m.f + 240 * sc].map(Math.round) }); }
  }, 0.2);

  // ============================================================ 사람 점 100명
  function person(ctx, x, y, s, col) { ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, y - s * 0.55, s * 0.28, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(x, y + s * 0.2, s * 0.36, s * 0.42, 0, Math.PI, TAU); ctx.fill(); ctx.fillRect(x - s * 0.36, y + s * 0.2, s * 0.72, s * 0.22); }
  RAW('am_dots', (ctx, it, k, age, info) => {
    const n = it.n || 100, cols = it.cols || 20, s = it.ps || 62, gap = it.gap || 74, rows = Math.ceil(n / cols);
    const x0 = -(cols - 1) * gap / 2, y0 = -(rows - 1) * gap / 2;
    for (let i = 0; i < n; i++) {
      const cx = x0 + (i % cols) * gap, cy = y0 + Math.floor(i / cols) * gap;
      const kin = eo(seg(age, i * 0.008, i * 0.008 + 0.4));
      let col = it.base || 'rgba(190,232,238,0.55)', pop = 0;
      (it.paint || []).forEach((p) => { if (i >= p.a && i < p.b) { const T0 = at(info, p.t) + (i - p.a) * (p.step == null ? 0.012 : p.step), kk = seg(age, T0, T0 + 0.25); if (kk > 0) { col = p.c; pop = Math.max(pop, Math.sin(kk * Math.PI) * 0.25); } } });
      ctx.save(); ctx.globalAlpha *= kin; person(ctx, cx, cy + (1 - kin) * 20, s * (1 + pop), col); ctx.restore();
    }
    (it.tags || []).forEach((g) => { const T0 = at(info, g.t), kk = eo(seg(age, T0, T0 + 0.4)); if (kk <= 0) return; ctx.save(); ctx.globalAlpha *= kk; T(ctx, g.s, g.x || 0, g.y == null ? y0 - gap : g.y, g.size || 56, g.c || '#fff', { plate: 'rgba(4,20,26,0.82)', tag: 'am_dots' }); ctx.restore(); });
    if (M.RECA) { const m = ctx.getTransform(), sc = Math.hypot(m.a, m.b); M.RECA.push({ k: 'm', t: 'am_dots', b: [m.e + (x0 - s) * sc, m.f + (y0 - s) * sc, m.e - (x0 - s) * sc, m.f - (y0 - s) * sc].map(Math.round) }); }
  }, 0.15);

  // ============================================================ 소득 세 띠 (위·가운데·아래)
  RAW('am_bands', (ctx, it, k, age, info) => {
    const names = it.names || ['고소득', '중간소득', '저소득'], cols = it.cols || [WARM, CY, '#ffb38a'], v = keyv(info, it.vals, age, [0, 0, 0], 1.2);
    const W = it.w || 1100, bh = it.bh || 120, gap = it.gapY || 50, vmax = it.vmax || 70, unit = it.unit == null ? '%' : it.unit;
    names.forEach((nm, i) => {
      const y = -((names.length - 1) * (bh + gap)) / 2 + i * (bh + gap), w = W * clamp(v[i] / vmax);
      T(ctx, nm, -W / 2 - 40, y, 50, '#e8fbff', { align: 'right', tag: 'am_bands' });
      box(ctx, -W / 2, y - bh / 2, W, bh, 10, 'rgba(255,255,255,0.06)', 3, 'rgba(160,240,255,0.25)');
      ctx.save(); ctx.shadowColor = cols[i]; ctx.shadowBlur = 16; box(ctx, -W / 2, y - bh / 2, Math.max(0, w), bh, 10, cols[i]); ctx.restore();
      const lb = it.lab && it.lab[i];                                  // lab: 숫자 대신 말로 ({t, s}: cue 에 나타남) — 지어낸 지수 숫자를 띄우지 않음
      if (lb) { const kk = eo(seg(age, at(info, lb.t), at(info, lb.t) + 0.4)); if (kk > 0) { ctx.save(); ctx.globalAlpha *= kk; T(ctx, lb.s, -W / 2 + Math.max(w, 0) + 24, y, 52, '#ffffff', { align: 'left', plate: 'rgba(4,20,26,0.82)', tag: 'am_bands' }); ctx.restore(); } }
      else if (!it.lab) T(ctx, `${(Math.round(v[i] * 10) / 10).toFixed(it.dec || 0)}${unit}`, -W / 2 + Math.max(w, 0) + 24, y, 64, '#ffffff', { align: 'left', font: SERIF, stroke: 6, tag: 'am_bands' });
    });
  }, 0.1);

  // ============================================================ 월급 봉투 (100칸 중 v 칸이 월급)
  RAW('am_env', (ctx, it, k, age, info) => {
    const v = keyv(info, it.share, age, 100, 1.4), n = 20, bw = 54, bh = 26;
    box(ctx, -720, -180, 560, 360, 18, '#e8dcc0', 6, '#5a4a30');                         // 봉투 (왼쪽)
    poly(ctx, [[-720, -180], [-440, -20], [-160, -180]], '#d8caa8', 5, '#5a4a30');
    T(ctx, it.left || '월급', -440, 100, 60, '#3a2a18', { font: SERIF, tag: 'am_env' });
    box(ctx, 160, -180, 560, 360, 18, 'rgba(20,40,46,0.9)', 6, '#6fd8e8');                 // 이익 상자 (오른쪽)
    T(ctx, it.right || '이익', 440, 100, 60, CY, { font: SERIF, tag: 'am_env' });
    for (let i = 0; i < n; i++) {                                     // 5달러짜리 20장 → 경계를 넘은 장은 오른쪽으로 날아감
      const share = (i + 0.5) / n * 100, toR = share > v ? 1 : 0, r = M.rng(i * 7);
      const ox = -440 + ((i % 4) - 1.5) * 60, oy = -40 - Math.floor(i / 4) * 22, tx = 440 + ((i % 4) - 1.5) * 60, ty = -40 - Math.floor((n - 1 - i) / 4) * 22;
      const u = eio(clamp(toR)), x = ox + (tx - ox) * u, y = oy + (ty - oy) * u - Math.sin(u * Math.PI) * 120;
      ctx.save(); ctx.translate(x, y); ctx.rotate((r() - 0.5) * 0.2 + u * 0.3 * Math.sin(age + i));
      box(ctx, -bw / 2, -bh / 2, bw, bh, 3, toR ? '#8fd8b0' : '#b8e6a0', 2, '#2a5a3a'); ctx.restore();
    }
    let lab = `${(Math.round(v * 10) / 10).toFixed(1)}달러`;
    (it.labels || []).forEach(([t, s]) => { if (age >= at(info, t)) lab = s; });          // 글을 직접 줌 ('60달러 넘게' 같은 범위 말)
    T(ctx, lab, -440, -250, 74, WARM, { font: SERIF, stroke: 6, tag: 'am_env' });
  }, 0.1);

  // ============================================================ 저울
  RAW('am_scale', (ctx, it, k, age, info) => {
    const tilt = keyv(info, it.tilt, age, 0, 1.2) * 0.22 + Math.sin(age * 1.3) * 0.01;
    ctx.fillStyle = '#c8a85a'; poly(ctx, [[-90, 330], [90, 330], [20, 40], [-20, 40]], '#8a7040', 4);
    ctx.save(); ctx.translate(0, 40); ctx.rotate(tilt);
    box(ctx, -520, -14, 1040, 28, 10, '#c8a85a', 4, '#5a4a20');
    [[-460, it.l], [460, it.r]].forEach(([x, lab], i) => { const yy = (i ? -1 : 1) * Math.sin(tilt) * 0 + 0;
      ctx.save(); ctx.translate(x, 0); ctx.rotate(-tilt);
      ctx.strokeStyle = '#8a7040'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-150, 200); ctx.moveTo(0, 0); ctx.lineTo(150, 200); ctx.stroke();
      poly(ctx, [[-190, 200], [190, 200], [150, 250], [-150, 250]], '#d8b868', 4, '#5a4a20');
      if (lab) T(ctx, lab, 0, 150 + yy, 52, '#ffffff', { plate: 'rgba(10,20,24,0.85)', tag: 'am_scale' });
      ctx.restore(); });
    ctx.restore();
  }, 0.1);

  // ============================================================ 책상 시계
  RAW('am_clock', (ctx, it, k, age, info) => {
    const R = it.r || 260, t0 = at(info, (it.sweep || [0, 1])[0]), t1 = at(info, (it.sweep || [0, 1])[1]);
    const mins = (it.to || 220) * eio(seg(age, t0, t1));
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fillStyle = '#f4f0e4'; ctx.fill(); ctx.restore();
    ctx.lineWidth = 14; ctx.strokeStyle = '#2a3a3e'; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke();
    ctx.save(); ctx.globalAlpha *= 0.35; ctx.fillStyle = it.fill || '#38c0d0'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R - 20, -Math.PI / 2, -Math.PI / 2 + mins / 60 * TAU / 12 * 1, false); ctx.closePath(); ctx.fill(); ctx.restore();
    for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; ctx.lineWidth = i % 3 ? 4 : 9; ctx.strokeStyle = '#2a3a3e'; ctx.beginPath(); ctx.moveTo(Math.sin(a) * (R - 34), -Math.cos(a) * (R - 34)); ctx.lineTo(Math.sin(a) * (R - 64), -Math.cos(a) * (R - 64)); ctx.stroke(); }
    const ah = mins / 60 / 12 * TAU, am = (mins % 60) / 60 * TAU;
    ctx.lineCap = 'round'; ctx.strokeStyle = '#1a2428'; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.sin(ah) * R * 0.5, -Math.cos(ah) * R * 0.5); ctx.stroke();
    ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.sin(am) * R * 0.78, -Math.cos(am) * R * 0.78); ctx.stroke();
    ctx.strokeStyle = RED; ctx.lineWidth = 3; const as = age * TAU / 60 * 6; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.sin(as) * R * 0.84, -Math.cos(as) * R * 0.84); ctx.stroke();
    ctx.fillStyle = '#1a2428'; ctx.beginPath(); ctx.arc(0, 0, 14, 0, TAU); ctx.fill();
    if (it.label && age >= t1 - 0.2) T(ctx, it.label, 0, R + 80, 64, WARM, { font: SERIF, stroke: 6, tag: 'am_clock' });
    if (M.RECA) { const m = ctx.getTransform(), sc = Math.hypot(m.a, m.b); M.RECA.push({ k: 'm', t: 'am_clock', b: [m.e - R * sc, m.f - R * sc, m.e + R * sc, m.f + R * sc].map(Math.round) }); }
  }, 0.1);

  // ============================================================ 노트북 화면 막대
  RAW('am_laptop', (ctx, it, k, age, info) => {
    const W = it.w || 1100, H = it.h || 600;
    poly(ctx, [[-W / 2 - 80, H / 2 + 20], [W / 2 + 80, H / 2 + 20], [W / 2 + 140, H / 2 + 80], [-W / 2 - 140, H / 2 + 80]], '#2a3236', 4);
    box(ctx, -W / 2 - 26, -H / 2 - 26, W + 52, H + 52, 22, '#1a2024', 5);
    const g = ctx.createLinearGradient(0, -H / 2, 0, H / 2); g.addColorStop(0, '#0f3a44'); g.addColorStop(1, '#082228'); box(ctx, -W / 2, -H / 2, W, H, 8, g);
    (it.bars || []).forEach((b, i) => {
      const T0 = at(info, b.t || 0), kk = eio(seg(age, T0, T0 + 1.1)); if (kk <= 0) return;
      const y = -H / 2 + 150 + i * 220, bw = (W - 140) * clamp(b.v / 100) * kk;
      T(ctx, b.s, -W / 2 + 70, y - 60, 48, '#e8fbff', { align: 'left', tag: 'am_laptop' });
      box(ctx, -W / 2 + 70, y - 20, W - 140, 64, 8, 'rgba(255,255,255,0.08)');
      ctx.save(); ctx.shadowColor = b.c || CY; ctx.shadowBlur = 14; box(ctx, -W / 2 + 70, y - 20, bw, 64, 8, b.c || CY); ctx.restore();
      if (b.val) T(ctx, b.val, -W / 2 + 70 + Math.max(bw, 40) + 20, y + 12, 56, '#ffffff', { align: 'left', font: SERIF, tag: 'am_laptop' });
    });
    const cur = Math.floor(age * 2) % 2; if (cur) { ctx.fillStyle = CY; ctx.fillRect(W / 2 - 80, H / 2 - 70, 18, 40); }
  }, 0.1);

  // ============================================================ 시대 색 (맨 위, x=960 y=440)
  RAW('am_grade', (ctx, it, k, age) => {
    const era = it.era || 'now';
    ctx.save(); ctx.translate(-960, -440);
    if (era === 'now') {
      ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = 'rgba(40,200,220,0.35)'; ctx.fillRect(-140, -120, 2200, 1200);
      ctx.globalCompositeOperation = 'screen';
      for (let i = 0; i < 3; i++) { const x = ((age * 30 + i * 700) % 2600) - 300; const g = ctx.createLinearGradient(x, 0, x + 260, 0); g.addColorStop(0, 'rgba(127,243,255,0)'); g.addColorStop(0.5, 'rgba(127,243,255,0.05)'); g.addColorStop(1, 'rgba(127,243,255,0)'); ctx.fillStyle = g; ctx.fillRect(x, -120, 260, 1200); }
    } else if (era === 'warm') {
      ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = 'rgba(255,190,110,0.4)'; ctx.fillRect(-140, -120, 2200, 1200);
    } else if (era === 'dawn') {
      ctx.globalCompositeOperation = 'soft-light'; const g = ctx.createLinearGradient(0, -120, 0, 1080); g.addColorStop(0, 'rgba(80,80,200,0.35)'); g.addColorStop(1, 'rgba(255,150,80,0.35)'); ctx.fillStyle = g; ctx.fillRect(-140, -120, 2200, 1200);
    }
    ctx.globalCompositeOperation = 'source-over';
    const v = ctx.createRadialGradient(960, 440, 500, 960, 440, 1250); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.45)'); ctx.fillStyle = v; ctx.fillRect(-140, -120, 2200, 1200);
    ctx.restore();
  }, 0);
})();
