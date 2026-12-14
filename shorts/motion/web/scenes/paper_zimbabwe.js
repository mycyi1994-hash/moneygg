// scenes/paper_zimbabwe.js — 종이 콜라주 '짐바브웨 100조 달러' 편에만 쓰는 장면 (리소 그림체)
// 지폐는 실제 도안을 베끼지 않은 '내가 그린' 지폐 (숫자 · 균형 바위 낙서 · 테두리). 아이콘은 X.I.zim_* 로도 등록 → items 에서 씀.
// zimbabwe_hook(0이 14개 + 100조 쾅) · zimbabwe_flip(지폐가 두 번 뒤집힘) · zimbabwe_double(24.7시간마다 ×2) ·
// zimbabwe_cut(가위로 0을 3·10·12개 잘라 냄 → 25개) · zimbabwe_chapter(칠판 반전 카드)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, V = X.V, I = X.I;
  const seg = M.seg, eo = M.ease.outCubic, eb = M.ease.outBack;
  const A = (v, k, d) => (v.at && v.at[k] != null ? v.at[k] : d);
  const K = (age, t0, d = 0.28) => seg(age, t0, t0 + d);
  const DIG = '100000000000000';                                    // 100조 = 1 뒤에 0이 14개
  const GROUP = [3, 3, 3, 3, 3];

  // ---------------------------------------------------------------- 지폐 (가운데 0,0 · 520×250)
  // o.hl = 0 동그라미 진행(0~14) · o.back = 뒷면(물음표) · o.big = 숫자 크기
  function noteLayout(ctx, F) {
    ctx.font = X.serifF(800, F);
    const cw = ctx.measureText('0').width, gap = cw * 0.38;
    const pos = []; let x = 0;
    DIG.split('').forEach((ch, i) => { if (i && i % 3 === 0) x += gap; pos.push(x + cw / 2); x += cw; });
    return { pos: pos.map((p) => p - x / 2), cw, w: x };
  }
  function note(ctx, o = {}) {
    const w = 520, h = 250;
    X.shadowed(ctx, () => { ctx.fillStyle = o.fill || '#bcd5e3'; ctx.fillRect(-w / 2, -h / 2, w, h); }, { blur: 16, lift: 8 });
    const g = ctx.createLinearGradient(-w / 2, 0, w / 2, 0);
    g.addColorStop(0, 'rgba(242,190,150,0.0)'); g.addColorStop(0.55, 'rgba(242,190,150,0.25)'); g.addColorStop(1, 'rgba(242,190,150,0.7)');
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    X.ink(ctx, { width: 3 });
    ctx.strokeRect(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20); ctx.lineWidth = 1.5; ctx.strokeRect(-w / 2 + 18, -h / 2 + 18, w - 36, h - 36);
    ctx.strokeStyle = 'rgba(35,54,94,0.18)'; ctx.lineWidth = 1.2;                    // 기요셰 물결
    for (let k = 0; k < 6; k++) { ctx.beginPath(); for (let x = -w / 2 + 20; x <= w / 2 - 20; x += 6) { const y = 70 + k * 7 + Math.sin(x / 18 + k) * 5; x === -w / 2 + 20 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.stroke(); }
    if (o.back) {                                                     // 뒷면: 큰 물음표
      X.text(ctx, '?', 0, 60, { font: 'serif', size: 180, color: C.pink });
      return;
    }
    // 왼쪽 동그라미 속 '균형 바위' 낙서
    ctx.save(); ctx.translate(-178, 34); X.ink(ctx, { width: 3 }); ctx.fillStyle = 'rgba(35,54,94,0.1)';
    ctx.beginPath(); ctx.arc(0, 0, 58, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(150,120,90,0.45)';
    [[0, 30, 34, 16], [-4, 6, 24, 12], [3, -12, 18, 10]].forEach(([x, y, rx, ry]) => { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0.1, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); });
    ctx.restore();
    // 큰 숫자 (한 자씩 → 0 동그라미 위치와 같음)
    const F = 46, L = noteLayout(ctx, F);
    ctx.save(); ctx.translate(0, -58); ctx.font = X.serifF(800, F); ctx.textAlign = 'center'; ctx.fillStyle = C.ink;
    DIG.split('').forEach((ch, i) => ctx.fillText(ch, L.pos[i], 16));
    const n = Math.max(0, Math.min(14, o.hl || 0));
    for (let i = 0; i < Math.ceil(n); i++) {                         // 0 하나하나에 빨간 동그라미
      const kk = Math.min(1, n - i);
      X.circle(ctx, L.pos[i + 1], -F * 0.02, L.cw * 0.5, F * 0.5, kk, { color: C.red, width: 3, seed: 10 + i });
    }
    ctx.restore();
    X.text(ctx, o.label || '100조 달러', 120, 54, { font: 'serif', size: 40, color: C.ink, maxW: 260 });
    X.text(ctx, 'DOLLARS', 120, 92, { font: 'serif', size: 30, color: 'rgba(35,54,94,0.7)' });
  }
  I.zim_note = (ctx, x = 0, y = 0, s = 1, o = {}) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); note(ctx, o); ctx.restore(); };
  // 액자 속 지폐 (수집품)
  I.zim_frame = (ctx, x = 0, y = 0, s = 1, o = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    X.shadowed(ctx, () => { ctx.fillStyle = '#c99a3c'; ctx.fillRect(-330, -190, 660, 380); }, { blur: 20, lift: 10 });
    X.ink(ctx, { width: 4 }); ctx.strokeRect(-330, -190, 660, 380);
    ctx.fillStyle = '#e6c06a'; ctx.fillRect(-306, -166, 612, 332); ctx.strokeRect(-306, -166, 612, 332);
    ctx.fillStyle = '#f6efe0'; ctx.fillRect(-288, -148, 576, 296);
    for (let i = 0; i < 4; i++) { const [cx, cy] = [[-318, -178], [318, -178], [-318, 178], [318, 178]][i]; ctx.fillStyle = '#b08030'; ctx.beginPath(); ctx.arc(cx, cy, 14, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); }
    ctx.save(); ctx.scale(1.0, 1.0); note(ctx, {}); ctx.restore();
    if (o.plate) { ctx.fillStyle = '#e6c06a'; ctx.fillRect(-120, 196, 240, 50); ctx.strokeRect(-120, 196, 240, 50); X.text(ctx, o.plate, 0, 232, { font: 'serif', size: 32, color: C.ink, maxW: 220 }); }
    ctx.restore();
  };
  // 돈 찍는 기계 (롤러가 돌고 지폐가 쉴 새 없이 튀어나옴). o.stop = 멈춤(빨간 X)
  I.zim_press = (ctx, x = 0, y = 0, s = 1, o = {}) => {
    const t = X.S.t || 0, run = !o.stop;
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    if (run) for (let i = 0; i < 7; i++) {                           // 날아가는 지폐
      const u = (t * 0.9 + i / 7) % 1, r = M.rng(70 + i);
      ctx.save(); ctx.translate(150 + u * 360, -10 - u * 220 + u * u * 300 + (r() - 0.5) * 40); ctx.rotate(u * 4 + r() * 2); ctx.globalAlpha *= 1 - u * 0.5;
      ctx.scale(0.28, 0.28); note(ctx, {}); ctx.restore();
    }
    X.ink(ctx, { width: 5 });
    ctx.fillStyle = '#8fa9b8'; ctx.beginPath(); ctx.roundRect(-190, -150, 340, 230, 18); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#6d8796'; ctx.fillRect(-190, 60, 340, 30); ctx.strokeRect(-190, 60, 340, 30);
    [[-90, -60, 54], [40, -60, 54]].forEach(([cx, cy, r]) => {
      ctx.fillStyle = '#d8d2c4'; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      const a = run ? t * 5 : 0;
      ctx.lineWidth = 4; for (let k = 0; k < 4; k++) { const aa = a + k * Math.PI / 2; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(aa) * r * 0.8, cy + Math.sin(aa) * r * 0.8); ctx.stroke(); }
      ctx.lineWidth = 5;
    });
    ctx.fillStyle = '#f6f1e6'; ctx.fillRect(150, -30, 70, 26); ctx.strokeRect(150, -30, 70, 26);
    ctx.beginPath(); ctx.moveTo(-150, 90); ctx.lineTo(-170, 150); ctx.moveTo(110, 90); ctx.lineTo(130, 150); ctx.stroke();
    if (o.label) X.text(ctx, o.label, -20, 40, { font: 'serif', size: 36, color: '#fff', maxW: 300 });
    if (o.stop) {
      ctx.strokeStyle = C.red; ctx.lineWidth = 16; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(-210, -170); ctx.lineTo(170, 110); ctx.moveTo(170, -170); ctx.lineTo(-210, 110); ctx.stroke();
    }
    ctx.restore();
  };
  // 담뱃잎
  I.zim_leaf = (ctx, x = 0, y = 0, s = 1, o = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(o.rot || -0.3); X.ink(ctx, { width: 4 });
    ctx.fillStyle = o.fill || '#7fa35a';
    ctx.beginPath(); ctx.moveTo(0, -90); ctx.bezierCurveTo(60, -60, 64, 40, 0, 90); ctx.bezierCurveTo(-64, 40, -60, -60, 0, -90); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, -80); ctx.lineTo(0, 110); ctx.stroke();
    for (let k = -2; k <= 2; k++) { ctx.beginPath(); ctx.moveTo(0, k * 30); ctx.lineTo(-34, k * 30 - 18); ctx.moveTo(0, k * 30); ctx.lineTo(34, k * 30 - 18); ctx.stroke(); }
    ctx.restore();
  };
  // 관보 표지 (640×820). 오른쪽 위 가격 상자 가운데 = (+168, −296) — 파이썬이 동그라미·카메라를 여기에 맞춤
  I.zim_gazette = (ctx, x = 0, y = 0, s = 1, o = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    const w = 640, h = 820;
    X.shadowed(ctx, () => { ctx.fillStyle = '#f2ecdc'; ctx.fillRect(-w / 2, -h / 2, w, h); }, { blur: 18, lift: 9 });
    X.ink(ctx, { width: 3 }); ctx.strokeRect(-w / 2 + 16, -h / 2 + 16, w - 32, h - 32);
    X.text(ctx, 'ZIMBABWE', -150, -334, { font: 'serif', size: 30, color: C.ink, align: 'left' });
    ctx.fillStyle = C.ink; ctx.fillRect(-w / 2 + 30, -324, 300, 2);
    ctx.strokeStyle = C.red; ctx.lineWidth = 4; ctx.strokeRect(46, -336, 244, 82);                 // 가격 상자
    X.text(ctx, 'Price', 168, -306, { font: 'serif', size: 30, color: C.red });
    X.text(ctx, '$1 900 000 000', 168, -268, { font: 'serif', size: 34, color: C.red, maxW: 230 });
    X.text(ctx, 'GOVERNMENT', 0, -196, { font: 'serif', size: 62, color: C.ink, maxW: 560 });
    X.text(ctx, 'GAZETTE', 0, -128, { font: 'serif', size: 62, color: C.ink, maxW: 560 });
    ctx.fillStyle = C.ink; ctx.fillRect(-w / 2 + 40, -100, w - 80, 4); ctx.fillRect(-w / 2 + 40, -90, w - 80, 1.5);
    X.text(ctx, o.date || '2009. 1. 15', 0, -46, { font: 'serif', size: 38, color: C.ink });
    X.text(ctx, o.head || '100조 달러 지폐 발행', 0, 30, { font: 'serif', size: 48, color: C.red, maxW: 560 });
    ctx.fillStyle = 'rgba(40,35,25,0.3)';
    for (let i = 0; i < 12; i++) ctx.fillRect(-w / 2 + 50, 80 + i * 24, w - 100 - (i % 4 === 3 ? 160 : 0), 8);
    ctx.restore();
  };
  // 가위 (o.open 0~1: 벌어짐)
  function scissors(ctx, x, y, s, open, rot = 0) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); X.ink(ctx, { width: 4 });
    const a = 0.08 + 0.32 * open;
    [-1, 1].forEach((sd) => {
      ctx.save(); ctx.rotate(sd * a);
      ctx.fillStyle = '#d9dde2'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-150, sd * 8); ctx.lineTo(-150, sd * -6); ctx.lineTo(0, sd * -14); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.fillStyle = sd < 0 ? C.pink : '#e8a33d'; ctx.beginPath(); ctx.ellipse(54, sd * 26, 34, 22, sd * 0.4, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#fbf8f1'; ctx.beginPath(); ctx.ellipse(54, sd * 26, 18, 10, sd * 0.4, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.restore();
    });
    ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(0, 0, 7, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  I.zim_scissors = (ctx, x = 0, y = 0, s = 1, o = {}) => scissors(ctx, x, y, s, o.open == null ? 0.6 : o.open, o.rot || 0);

  // ---------------------------------------------------------------- 0초: 0이 14개 + 100조 달러 쾅
  V.zimbabwe_hook = (ctx, v, gage, t, b) => {
    const age = t - b.t0, ez = A(v, 'zero', 1.2), en = A(v, 'note', 2.2);
    X.blob(ctx, 540, 800, 380, 'rgba(198,75,95,0.10)', 6);
    X.hand(ctx, v.top, 540, 545, { size: 54, color: C.ink, rot: -0.02 });
    const sc = 1.22 - 0.22 * eb(seg(age, 0.05, 0.36));               // 0초부터 크게 → 0.3초 '쾅'
    ctx.save(); ctx.translate(540, 790); ctx.scale(1.62 * sc, 1.62 * sc); ctx.rotate(-0.03); X.boil(ctx, 3, 0.5);
    note(ctx, { hl: Math.max(0, (age - ez) / 0.06) });
    ctx.restore();
    X.dust(ctx, 540, 790, age - 0.3, { seed: 3, power: 1.2 });
    const n = Math.min(14, Math.max(0, Math.floor((age - ez) / 0.06) + 1));
    if (age >= ez) X.sticker(ctx, `0 × ${n}`, 845, 585, K(age, ez, 0.25), { size: 70, color: C.red, rot: 0.08 });
    X.slap(ctx, 540, 1200, K(age, en - 0.03, 0.22), () => X.serif(ctx, v.big, 0, 0, { size: 128, color: C.red, maxW: 900 }), { from: 2.3, seed: 5 });
    X.dust(ctx, 540, 1160, age - en - 0.15, { seed: 9, power: 1.1 });
  };

  // ---------------------------------------------------------------- 지폐가 두 번 뒤집힘 (반전 예고)
  V.zimbabwe_flip = (ctx, v, gage, t, b) => {
    const age = t - b.t0, f0 = A(v, 'flip', 2.0);
    X.slap(ctx, 540, 545, K(age, 0.1, 0.25), () => X.hand(ctx, v.head, 0, 0, { size: 60, color: C.ink }), { seed: 21 });
    const k1 = seg(age, f0, f0 + 0.28), k2 = seg(age, f0 + 0.4, f0 + 0.68);
    const ang = Math.PI * (M.ease.inOutCubic(k1) + M.ease.inOutCubic(k2));
    const sx = Math.cos(ang), back = sx < 0;
    ctx.save(); ctx.translate(540, 835 - Math.sin(ang) * 40); ctx.scale(1.35 * Math.max(0.04, Math.abs(sx)) * Math.sign(sx || 1), 1.35); ctx.rotate(0.02);
    if (back) ctx.scale(-1, 1);
    X.boil(ctx, 4, 0.5); note(ctx, { back });
    ctx.restore();
    [[330, 1085, -0.08, v.t1, f0 + 0.22, 31], [750, 1085, 0.08, v.t2, f0 + 0.62, 32]].forEach(([x, y, rot, s, d0, seed]) => {
      X.card(ctx, x, y, 330, 130, rot, { k: K(age, d0, 0.28), seed, from: 1.8, inner: () => X.serif(ctx, s, 0, 20, { size: 60, color: C.red }) });
    });
  };

  // ---------------------------------------------------------------- 24.7시간마다 ×2 (시계가 돌고 값표가 두 배씩)
  V.zimbabwe_double = (ctx, v, gage, t, b) => {
    const age = t - b.t0, d0 = A(v, 'dbl', 1.6), e0 = A(v, 'date', 0.2);
    X.card(ctx, 540, 560, 520, 110, -0.02, { k: K(age, e0, 0.25), seed: 41, inner: () => X.typed(ctx, v.date, 0, 20, seg(age, e0 + 0.1, e0 + 0.9), { size: 56, color: C.ink }) });
    const spin = age > d0 ? (age - d0) * 9 : 0;
    I.clock(ctx, 290, 860, 1.35, { t: spin * 60 * 12 / (Math.PI * 2) + 10 * 60 });
    const steps = Math.max(0, Math.floor((age - d0) / 0.3) + 1), val = Math.pow(2, Math.min(steps, 14));
    ctx.save(); ctx.translate(760, 820); ctx.rotate(0.05 + Math.sin(t * 2.4) * 0.03);
    X.ink(ctx, { width: 3, color: C.gray }); ctx.beginPath(); ctx.moveTo(-60, -170); ctx.quadraticCurveTo(-30, -150, 0, -120); ctx.stroke();
    X.shadowed(ctx, () => {
      ctx.beginPath(); ctx.moveTo(-150, -120); ctx.lineTo(110, -120); ctx.lineTo(160, -60); ctx.lineTo(160, 120); ctx.lineTo(-150, 120); ctx.closePath();
      ctx.fillStyle = '#f3e6c4'; ctx.fill();
    }, { blur: 12 });
    ctx.fillStyle = 'rgba(80,60,30,0.5)'; ctx.beginPath(); ctx.arc(110, -86, 9, 0, Math.PI * 2); ctx.fill();
    X.text(ctx, v.tag, 0, -54, { font: 'hand', size: 44, color: C.gray });
    const pop = steps > 0 ? 1 + 0.25 * Math.exp(-((age - d0) % 0.3) / 0.06) : 1;
    ctx.save(); ctx.translate(0, 60); ctx.scale(pop, pop); X.text(ctx, X.num(val), 0, 0, { font: 'serif', size: 96, color: C.red, maxW: 290 }); ctx.restore();
    ctx.restore();
    if (steps > 0) X.sticker(ctx, '×2', 905, 650, seg((age - d0) % 0.3, 0, 0.12), { size: 64, color: C.pink, rot: 0.15, seed: steps });
    X.slap(ctx, 540, 1200, K(age, d0 - 0.03, 0.22), () => X.serif(ctx, v.big, 0, 0, { size: 104, color: C.red, maxW: 920 }), { from: 2.2, seed: 6 });
    X.dust(ctx, 540, 1170, age - d0 - 0.15, { seed: 11 });
  };

  // ---------------------------------------------------------------- 가위로 0을 잘라 냄: 1 + 0×25 → 3개 · 10개 · 12개 → '1'
  // phase 0: 자르기 (cue y06·y08·y09) · phase 1: 남은 '1' 이 가운데로 커지고 '0 × 25' 도장, 1980년 돈으로 쓴 긴 숫자
  V.zimbabwe_cut = (ctx, v, gage, t, b) => {
    const age = t - b.t0, N = 26, F = 66;
    ctx.save(); ctx.font = X.serifF(800, F); const cw = ctx.measureText('0').width * 1.04; ctx.restore();
    const x0 = 540 - (N * cw) / 2 + cw / 2, y0 = 820;
    const cuts = v.phase ? [[0, 23], [0, 13], [0, 1]] : [[A(v, 'y06', 1.4), 23], [A(v, 'y08', 2.6), 13], [A(v, 'y09', 3.8), 1]];
    const T = v.phase ? 99 : age;
    const cutAt = (i) => { for (const [tc, from] of cuts) if (i >= from) return tc; return Infinity; };
    // 남은 '1' 의 자리 (phase 1 에서 가운데로 커짐)
    const gk = v.phase ? M.ease.inOutCubic(seg(age, 0.05, 0.6)) : 0;
    for (let i = 0; i < N; i++) {
      const tc = i === 0 ? Infinity : (v.phase ? -9 : cutAt(i)), ca = T - tc - 0.12;
      let x = x0 + i * cw, y = y0, rot = 0, a = 1, sc = 1;
      if (i === 0) { x = M.lerp(x, 540, gk); y = M.lerp(y0, 760, gk); sc = 1 + 2.6 * gk; }
      else if (ca > 0) {                                                // 잘린 0 은 떨어지며 돌다 사라짐
        const r = M.rng(200 + i);
        x += (r() - 0.5) * 160 * ca; y += 700 * ca * ca + 60 * ca; rot = (r() - 0.5) * 8 * ca; a = 1 - seg(ca, 0.5, 1.1);
        if (a <= 0) continue;
      }
      ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc);
      X.text(ctx, i === 0 ? '1' : '0', 0, F * 0.36, { font: 'serif', size: F, color: i === 0 ? C.red : C.ink });
      ctx.restore();
    }
    if (!v.phase) {
      X.text(ctx, v.head, 540, 610, { font: 'hand', size: 56, color: C.ink, alpha: K(age, 0.1, 0.3) });
      cuts.forEach(([tc, from], j) => {                                // 가위: 자르기 직전 벌어졌다가 싹둑
        const ka = age - tc;
        if (ka < -0.6 || ka > 0.5) return;
        const xc = x0 + (from - 0.5) * cw, open = ka < -0.12 ? 1 : ka < 0.05 ? 1 - (ka + 0.12) / 0.17 : 0.2;
        scissors(ctx, xc, y0 - 6, 0.9, Math.max(0, open), Math.PI / 2);
      });
      [[A(v, 'y06', 1.4), '2006년', '0 3개', 230], [A(v, 'y08', 2.6), '2008년', '0 10개', 540], [A(v, 'y09', 3.8), '2009년', '0 12개', 850]].forEach(([tc, yr, n, x], j) => {
        X.card(ctx, x, 1110, 270, 170, (j - 1) * 0.05, { k: K(age, tc - 0.02, 0.28), seed: 50 + j, from: 1.6, inner: () => {
          X.text(ctx, yr, 0, -22, { font: 'hand', size: 46, color: C.ink }); X.text(ctx, n, 0, 48, { font: 'serif', size: 58, color: C.red });
        } });
      });
    } else {
      X.stamp(ctx, v.stamp, 830, 690, 112, -0.2, K(age, A(v, 'tot', 0.3), 0.22), C.red);
      const y8 = A(v, 'y80', 1.6);
      X.card(ctx, 520, 1130, 860, 210, 0.01, { k: K(age, y8 - 0.1, 0.3), seed: 61, inner: () => {
        X.text(ctx, v.l1, 0, -40, { font: 'hand', size: 44, color: C.gray });
        X.typed(ctx, v.l2, 0, 52, seg(age, y8 + 0.1, y8 + 1.4), { size: 52, color: C.ink, maxW: 800 });
      } });
    }
  };

  // ---------------------------------------------------------------- 댓글 A/B 조각 (튤립 편 ab 와 같되, 리소 그림체에서 아래 글씨가 잘 읽히게 남색)
  // items 조각: I("zimbabwe_ab", 0, q, a, b, foot, ca/cb/cf = A·B·댓글 cue 이름)
  X.D.zimbabwe_ab = (ctx, it, k, age, info) => {
    const at = (n, d) => (n ? info.at(n) : d);
    X.slap(ctx, 540, 580, K(age, 0.2, 0.25), () => X.serif(ctx, it.q, 0, 0, { size: 78, color: C.ink, maxW: 900 }), { seed: 41 });
    const da = at(it.ca, 1.0), db = at(it.cb, 1.8);
    [[300, -0.05, 'A', it.a, C.pink, da], [770, 0.05, 'B', it.b, C.ink, db]].forEach(([x, rot, lab, txt, col, d0]) => {
      X.card(ctx, x, 900, 360, 400, rot, { k: K(age, d0 - 0.05, 0.3), seed: lab === 'A' ? 41 : 42, from: 1.5, inner: () => {
        ctx.fillStyle = col; ctx.beginPath(); ctx.arc(0, -100, 58, 0, Math.PI * 2); ctx.fill();
        X.serif(ctx, lab, 0, -76, { size: 70, color: '#fff' });
        String(txt).split('\n').forEach((ln, i) => X.serif(ctx, ln, 0, 50 + i * 68, { size: 60, color: col, maxW: 320 }));
      } });
    });
    X.serif(ctx, 'VS', 540, 930, { size: 64, color: C.red, alpha: seg(age, db, db + 0.2) });
    const f0 = at(it.cf, 3.0);
    X.marker(ctx, 250, 1232, 600, seg(age, f0, f0 + 0.4), { width: 40, alpha: 0.55 });
    X.slap(ctx, 560, 1250, K(age, f0 - 0.05), () => X.hand(ctx, it.foot, 0, 0, { size: 64, color: C.ink }), { seed: 43, from: 1.6 });
  };
  X.SELF.zimbabwe_ab = 0.01;

  // ---------------------------------------------------------------- 칠판 반전 카드 (kicker · head · head2 쓰윽 · 낱말 동그라미 · 아이콘)
  V.zimbabwe_chapter = (ctx, v, gage, t, b) => {
    const age = t - b.t0, e0 = A(v, 'reveal', 1.0), e1 = A(v, 'word', e0 + 0.6);
    X.slap(ctx, 540, 560, K(age, 0.12, 0.25), () => X.hand(ctx, v.kicker, 0, 0, { size: 76, color: '#ffd84a' }), { seed: 24 });
    X.wipe(ctx, 60, 640, 960, 120, seg(age, 0.2, 0.7), () => X.serif(ctx, v.head, 540, 730, { size: 82, color: C.chalk, maxW: 940 }));
    const fontPx = 98;
    X.wipe(ctx, 40, 780, 1000, 140, seg(age, e0, e0 + 0.55), () => X.serif(ctx, v.head2, 540, 880, { size: fontPx, color: '#ffffff', maxW: 960 }));
    X.marker(ctx, 120, 912, 840, seg(age, e0 + 0.4, e0 + 0.9), { alpha: 0.9, color: C.pink, width: 9 });
    if (v.word) {
      ctx.save(); ctx.font = X.serifF(800, fontPx);
      const full = ctx.measureText(v.head2).width, sc = Math.min(1, 960 / full);
      const pre = ctx.measureText(v.head2.slice(0, v.head2.indexOf(v.word))).width * sc, ww = ctx.measureText(v.word).width * sc;
      ctx.restore();
      X.circle(ctx, 540 - full * sc / 2 + pre + ww / 2, 852, Math.max(70, ww * 0.75), 70, seg(age, e1, e1 + 0.4), { color: '#ff6b6b', seed: 4, width: 9 });
    }
    if (v.icon && I[v.icon]) X.slap(ctx, 540, 1170, K(age, e0 + 0.3, 0.3), () => { ctx.globalAlpha *= 0.9; I[v.icon](ctx, 0, 0, v.is || 0.8, v.io || {}); }, { seed: 25, from: 1.6 });
    ctx.save(); ctx.fillStyle = C.chalk; const r = M.rng(9);                                         // 분필 가루
    for (let i = 0; i < 26; i++) { const a = age - e0 - r() * 0.5; if (a > 0 && a < 1) { ctx.globalAlpha = 0.45 * (1 - a); ctx.fillRect(160 + r() * 760, 900 + a * 120 + r() * 30, 3, 3); } }
    ctx.restore();
  };
})();
