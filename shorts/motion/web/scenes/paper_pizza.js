// scenes/paper_pizza.js — 종이 콜라주 '비트코인 피자' 편에만 쓰는 장면 (M.PAPER.V 에 'pizza_' 로 시작하는 이름으로 등록)
// 공통 조각은 scenes/paper_kinds.js 의 items (photo·card·clip·text·num·stamp·chart·map …) 로 먼저 짜고, 거기 없는 연출만 여기에.
// V.pizza_scene = 이 편 전용 소품(props: 피자 상자·상자 탑·그래픽카드·신용카드·영수증·게시판 창·자동차·번개·반쪽 피자·코인 비)
//                 을 그리고 그 위에 items 를 얹음. 소품도 t(cue)·dt·enter(slap·drop·pop·place·none)·out 을 items 처럼 받음.
'use strict';
(() => {
  const X = M.PAPER, C = X.C, V = X.V;
  const seg = M.seg, eo = M.ease.outCubic, eb = M.ease.outBack;
  const bounce = (x) => {
    const n = 7.5625, d = 2.75;
    if (x < 1 / d) return n * x * x;
    if (x < 2 / d) return n * (x -= 1.5 / d) * x + 0.75;
    if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + 0.9375;
    return n * (x -= 2.625 / d) * x + 0.984375;
  };
  const when = (bj, v) => (typeof v === 'number' ? v : v == null ? 0 : (bj.vis.at && bj.vis.at[v] != null ? bj.vis.at[v] : 0));

  // ---------------------------------------------------------------- 그림 (모두 (0,0) 가운데)
  function box(ctx, o = {}) {                                     // 위에서 본 피자 상자 (상표 없는 흔한 상자)
    const w = 230, r = M.rng(o.seed || 3);
    X.shadowed(ctx, () => { ctx.fillStyle = o.fill || '#f1dfb8'; ctx.beginPath(); ctx.roundRect(-w / 2, -w / 2, w, w, 10); ctx.fill(); }, { blur: 14 });
    X.ink(ctx, { width: 4 }); ctx.beginPath(); ctx.roundRect(-w / 2, -w / 2, w, w, 10); ctx.stroke();
    ctx.lineWidth = 2.5; ctx.strokeStyle = 'rgba(35,54,94,0.45)'; ctx.strokeRect(-w / 2 + 16, -w / 2 + 16, w - 32, w - 32);
    ctx.fillStyle = 'rgba(120,80,30,0.16)';                         // 기름 얼룩
    for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.arc((r() - 0.5) * 150, (r() - 0.5) * 150, 10 + r() * 16, 0, Math.PI * 2); ctx.fill(); }
    X.text(ctx, o.label || 'PIZZA', 0, -22, { font: 'serif', size: 46, color: C.red, weight: 800 });
    X.I.pizza(ctx, 0, 46, 0.36, {});
  }
  function slab(ctx, o = {}) {                                    // 옆에서 본 피자 상자 한 장 (탑 쌓기용, 가로 260 · 높이 34)
    X.ink(ctx, { width: 3.5 }); ctx.fillStyle = o.fill || '#f1dfb8';            // ink() 가 채움색도 바꾸므로 먼저
    ctx.beginPath(); ctx.moveTo(-130, -17); ctx.lineTo(130, -17); ctx.lineTo(130, 17); ctx.lineTo(-130, 17); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(35,54,94,0.18)'; ctx.fillRect(-130, -3, 260, 4);
    X.text(ctx, 'PIZZA', 0, 10, { font: 'serif', size: 22, color: C.red, weight: 800 });
  }
  function gpu(ctx, o = {}, t = 0) {                              // 2010년쯤 그래픽카드: 기판 · 덮개 · 팬 둘 · 금빛 단자 · 철판
    const spin = t * (o.rpm || 9);
    X.shadowed(ctx, () => { ctx.fillStyle = '#2f6b5e'; ctx.fillRect(-200, -80, 400, 160); }, { blur: 16 });
    X.ink(ctx, { width: 4 }); ctx.strokeRect(-200, -80, 400, 160);
    ctx.fillStyle = '#c9a43a'; ctx.fillRect(-120, 80, 210, 18); ctx.strokeRect(-120, 80, 210, 18);   // 금빛 단자
    ctx.strokeStyle = '#7a5e1c'; ctx.lineWidth = 2; for (let x = -114; x < 86; x += 9) { ctx.beginPath(); ctx.moveTo(x, 82); ctx.lineTo(x, 96); ctx.stroke(); }
    ctx.fillStyle = '#b9c0c6'; X.ink(ctx, { width: 4 }); ctx.fillRect(-232, -96, 34, 200); ctx.strokeRect(-232, -96, 34, 200);   // 철판
    ctx.fillStyle = '#5b6168'; for (let i = 0; i < 5; i++) ctx.fillRect(-224, -78 + i * 34, 18, 18);
    ctx.fillStyle = '#e7e2d6'; ctx.beginPath(); ctx.roundRect(-188, -70, 376, 136, 18); ctx.fill(); ctx.stroke();   // 덮개
    [-92, 92].forEach((fx) => {                                    // 팬 (돌아감)
      ctx.fillStyle = '#3d434b'; ctx.beginPath(); ctx.arc(fx, -2, 56, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.save(); ctx.translate(fx, -2); ctx.rotate(spin); ctx.fillStyle = '#9aa3ad';
      for (let i = 0; i < 7; i++) { ctx.rotate(Math.PI * 2 / 7); ctx.beginPath(); ctx.moveTo(6, -4); ctx.quadraticCurveTo(30, -26, 48, -8); ctx.quadraticCurveTo(30, -2, 6, 4); ctx.closePath(); ctx.fill(); }
      ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(0, 0, 13, 0, Math.PI * 2); ctx.fill(); ctx.restore();
    });
    X.text(ctx, o.label || 'GPU', 0, 58, { font: 'sans', weight: 900, size: 26, color: C.ink });
  }
  function ccard(ctx, o = {}) {                                   // 신용카드 (상표 없음)
    X.shadowed(ctx, () => { ctx.fillStyle = o.fill || '#e66a8a'; ctx.beginPath(); ctx.roundRect(-150, -95, 300, 190, 18); ctx.fill(); }, { blur: 14 });
    X.ink(ctx, { width: 4 }); ctx.beginPath(); ctx.roundRect(-150, -95, 300, 190, 18); ctx.stroke();
    ctx.fillStyle = '#e9c46a'; ctx.beginPath(); ctx.roundRect(-118, -40, 58, 44, 8); ctx.fill(); ctx.stroke();      // 칩
    ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-118, -18); ctx.lineTo(-60, -18); ctx.moveTo(-89, -40); ctx.lineTo(-89, 4); ctx.stroke();
    X.text(ctx, '**** **** **** 2010', -118, 52, { font: 'sans', weight: 800, size: 26, color: '#fffdf6', align: 'left' });
    if (o.label) X.text(ctx, o.label, 118, -50, { font: 'hand', size: 40, color: '#fffdf6', align: 'right' });
  }
  function car(ctx, o = {}, t = 0) {                              // 여행 가는 옛날 자동차 (옆모습)
    const bob = Math.sin(t * 14) * 2.5;
    ctx.save(); ctx.translate(0, bob);
    X.ink(ctx, { width: 4.5 }); ctx.fillStyle = o.fill || '#5aa6b0';
    ctx.beginPath(); ctx.moveTo(-160, 30); ctx.lineTo(-160, -10); ctx.quadraticCurveTo(-150, -30, -110, -34); ctx.lineTo(-70, -36);
    ctx.quadraticCurveTo(-40, -86, 20, -86); ctx.lineTo(70, -86); ctx.quadraticCurveTo(110, -80, 124, -36); ctx.lineTo(150, -30); ctx.quadraticCurveTo(170, -20, 166, 30); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#dff1f2'; ctx.beginPath(); ctx.moveTo(-50, -40); ctx.quadraticCurveTo(-30, -76, 14, -76); ctx.lineTo(14, -40); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(30, -76); ctx.lineTo(66, -76); ctx.quadraticCurveTo(98, -72, 108, -40); ctx.lineTo(30, -40); ctx.closePath(); ctx.fill(); ctx.stroke();
    if (o.luggage) { ctx.fillStyle = '#e9c46a'; ctx.fillRect(-40, -116, 90, 30); ctx.strokeRect(-40, -116, 90, 30); ctx.fillStyle = C.red; ctx.fillRect(10, -122, 60, 36); ctx.strokeRect(10, -122, 60, 36); }
    ctx.restore();
    [-100, 104].forEach((wx) => {
      ctx.save(); ctx.translate(wx, 34); ctx.rotate(t * 10);
      ctx.fillStyle = '#2b2b30'; ctx.beginPath(); ctx.arc(0, 0, 32, 0, Math.PI * 2); ctx.fill(); X.ink(ctx, { width: 4 }); ctx.stroke();
      ctx.fillStyle = '#c9ced4'; ctx.beginPath(); ctx.arc(0, 0, 12, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = '#c9ced4'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-24, 0); ctx.lineTo(24, 0); ctx.moveTo(0, -24); ctx.lineTo(0, 24); ctx.stroke();
      ctx.restore();
    });
  }
  function receipt(ctx, o = {}) {                                 // 영수증 (o.rows = 글줄, 아래 지그재그)
    const w = o.w || 300, h = o.h || 380;
    X.shadowed(ctx, () => {
      ctx.fillStyle = '#fbf9f2'; ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.lineTo(w / 2, -h / 2); ctx.lineTo(w / 2, h / 2);
      for (let x = w / 2; x > -w / 2; x -= 20) { ctx.lineTo(x - 10, h / 2 - 12); ctx.lineTo(x - 20, h / 2); }
      ctx.closePath(); ctx.fill();
    }, { blur: 12 });
    const rs = o.rs || 40;
    (o.rows || []).forEach((r, i) => X.text(ctx, r, 0, -h / 2 + 30 + rs + i * rs * 1.6, { font: 'sans', weight: 800, size: i === 0 ? rs : rs * 0.9, color: C.ink, maxW: w - 40 }));
    ctx.fillStyle = 'rgba(35,54,94,0.5)'; ctx.setLineDash([]);
    for (let i = 0; i < 26; i++) ctx.fillRect(-w / 2 + 40 + i * 9, h / 2 - 82, i % 3 ? 3 : 6, 46);   // 바코드
  }
  function win(ctx, o = {}, age = 0, info = {}) {                // 옛날 게시판 창: 제목줄 · 글쓴이 줄 · 타자기로 찍히는 글줄
    const w = o.w || 900, h = o.h || 560, x0 = -w / 2, y0 = -h / 2;
    X.shadowed(ctx, () => { ctx.fillStyle = '#fbfaf5'; ctx.fillRect(x0, y0, w, h); }, { blur: 18, lift: 10 });
    X.ink(ctx, { width: 4 }); ctx.strokeRect(x0, y0, w, h);
    ctx.fillStyle = o.bar || '#5a8fa0'; ctx.fillRect(x0, y0, w, 64); ctx.strokeRect(x0, y0, w, 64);
    ['#e66a8a', '#e9c46a', '#8fc0a0'].forEach((cl, i) => { ctx.fillStyle = cl; ctx.beginPath(); ctx.arc(x0 + 36 + i * 34, y0 + 32, 11, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); });
    X.text(ctx, o.title || '비트코인 게시판', x0 + 150, y0 + 45, { font: 'sans', weight: 800, size: 34, color: '#ffffff', align: 'left', maxW: w - 190 });
    if (o.author) {
      ctx.fillStyle = 'rgba(35,54,94,0.12)'; ctx.fillRect(x0 + 24, y0 + 88, 70, 70); X.I.person(ctx, x0 + 59, y0 + 128, 0.28, {});
      X.text(ctx, o.author, x0 + 116, y0 + 118, { font: 'sans', weight: 800, size: 36, color: C.ink, align: 'left' });
      if (o.date) X.text(ctx, o.date, x0 + 116, y0 + 154, { font: 'sans', weight: 600, size: 30, color: C.gray, align: 'left' });
      ctx.fillStyle = 'rgba(35,54,94,0.25)'; ctx.fillRect(x0 + 24, y0 + 176, w - 48, 2);
    }
    let start = null;
    (o.lines || []).forEach((ln) => {                              // 글줄: 앞 줄이 끝나면 다음 줄 (ln.t 가 있으면 그때)
      const t0 = ln.t != null ? info.at(ln.t) + (ln.dt || 0) : (start == null ? 0 : start);
      const n = Array.from(ln.s).length, dur = n / (ln.cps || 26);
      start = t0 + dur + 0.05;
      const k = ln.pre ? 1 : seg(age, t0, t0 + dur);
      if (k <= 0) return;
      X.typed(ctx, ln.s, x0 + 36, y0 + (ln.y || 230), k, { font: ln.font || 'sans', size: ln.size || 40, color: ln.color || C.ink, align: 'left', maxW: w - 72, weight: ln.weight || 700, seed: 3 });
    });
  }
  function stack(ctx, o = {}, age = 0, info = {}) {               // 피자 상자 탑: n0 → n1 장으로 쌓임 (dur 동안)
    const n = Math.floor(M.lerp(o.n0 || 1, o.n1 || 10, eo(seg(age, 0, info.dur || 1.6))) + 1e-6), r = M.rng(o.seed || 7);
    const offs = Array.from({ length: o.n1 || 10 }, () => (r() - 0.5) * 26);
    for (let i = 0; i < n; i++) {
      const born = (i - (o.n0 || 1) + 1) / Math.max(1, (o.n1 || 10) - (o.n0 || 1)) * (info.dur || 1.6);
      const dk = i < (o.n0 || 1) ? 1 : seg(age - born, 0, 0.18);
      ctx.save(); ctx.translate(offs[i], -i * 34 - (1 - dk) * 120); ctx.globalAlpha *= Math.min(1, dk * 3); slab(ctx, o); ctx.restore();
    }
  }
  function bolt(ctx, o = {}) {                                    // 번개 (라이트닝 결제)
    X.ink(ctx, { width: 5 }); ctx.fillStyle = o.fill || '#ffd23a';
    ctx.beginPath(); ctx.moveTo(20, -110); ctx.lineTo(-56, 14); ctx.lineTo(-6, 14); ctx.lineTo(-26, 110); ctx.lineTo(56, -20); ctx.lineTo(6, -20); ctx.closePath(); ctx.fill(); ctx.stroke();
  }
  function half(ctx, o = {}, age = 0, info = {}) {                // 피자 한 판 → cue(o.cut) 에 오른쪽 반이 날아감 (+ '?' 자리)
    const cut = o.cut != null ? info.at(o.cut) : 1e9, k = seg(age, cut, cut + 0.7), e = eo(k);
    ctx.save(); ctx.beginPath(); ctx.rect(-400, -400, 400, 800); ctx.clip(); X.I.pizza(ctx, 0, 0, o.ps || 2.2, {}); ctx.restore();
    if (k < 1) {
      ctx.save(); ctx.globalAlpha *= 1 - k; ctx.translate(e * 460, -e * 120 + k * k * 260); ctx.rotate(e * 0.9);
      ctx.beginPath(); ctx.rect(0, -400, 400, 800); ctx.clip(); X.I.pizza(ctx, 0, 0, o.ps || 2.2, {}); ctx.restore();
    }
    if (k > 0) {
      ctx.save(); ctx.globalAlpha *= seg(k, 0.3, 0.8); ctx.setLineDash([16, 12]); X.ink(ctx, { color: C.red, width: 6 });
      const R = 100 * (o.ps || 2.2); ctx.beginPath(); ctx.arc(0, 0, R, -Math.PI / 2, Math.PI / 2); ctx.stroke(); ctx.restore();
      X.dust(ctx, 120, 0, age - cut, { seed: 5, power: 1.1 });
    }
  }
  function rain(ctx, o = {}, age = 0) {                           // 비트코인이 쏟아져 바닥(o.floor)에 쌓임
    const rate = o.rate || 10, n = Math.min(o.max || 40, Math.floor(age * rate)), r = M.rng(o.seed || 11), fl = o.floor || 200;
    for (let i = 0; i < n; i++) {
      const vx = (r() - 0.5) * (o.spread || 520), vy = -260 - r() * 260, a = age - i / rate;
      const px = vx * Math.min(a, 1.4), py0 = vy * a + 1200 * a * a / 2;
      const pile = fl - Math.floor(i / 9) * 18 - (i % 2) * 6;
      X.I.bitcoin(ctx, px, Math.min(py0, pile), o.cs || 0.28, {});
    }
  }
  const DRAW = { box: (c, o) => box(c, o), slab: (c, o) => slab(c, o), gpu: (c, o, a, i) => gpu(c, o, i.t), ccard: (c, o) => ccard(c, o),
    car: (c, o, a, i) => car(c, o, i.t), receipt: (c, o) => receipt(c, o), win, stack, bolt: (c, o) => bolt(c, o), half, rain };
  const DUR = { slap: 0.28, drop: 0.6, pop: 0.3, place: 1.0, fade: 0.35, none: 0.01 };

  function drawProp(ctx, p, bj, t, n) {
    const T0 = bj.t0 + when(bj, p.t) + (p.dt || 0), kind = p.enter || 'slap';
    const dur = p.dur || DUR[kind] || 0.3, lead = kind === 'place' ? dur * 0.5 : 0, age = t - T0;
    if (age < -lead) return;
    let ok = 0;
    if (p.out != null) { const T1 = p.out === 'end' ? bj.t1 - 0.32 : bj.t0 + when(bj, p.out) + (p.odt || 0); ok = seg(t - T1, 0, 0.3); if (ok >= 1) return; }
    const x = p.x || 0, y = p.y || 0, rot = p.rot || 0, s = p.s || 1;
    const info = { t, dur: p.span || 1.6, at: (name) => bj.t0 + when(bj, name) - T0 };
    const body = () => { ctx.save(); ctx.scale(s, s); (DRAW[p.type] || (() => {}))(ctx, p, age, info); ctx.restore(); };
    ctx.save(); ctx.globalAlpha *= 1 - ok;
    if (p.to && p.move) {                                          // 움직이는 소품 (자동차): x,y → to 로 move 초 동안
      const mk = M.ease.inOutSine(seg(age, 0, p.move));
      ctx.translate(M.lerp(x, p.to[0], mk) - x, M.lerp(y, p.to[1], mk) - y);
    }
    if (kind === 'none') { ctx.translate(x, y); ctx.rotate(rot); body(); }
    else if (kind === 'fade') { ctx.globalAlpha *= seg(age, 0, dur); ctx.translate(x, y); ctx.rotate(rot); body(); }
    else if (kind === 'pop') { const e = eb(seg(age, 0, dur)); if (e > 0) { ctx.translate(x, y); ctx.rotate(rot); ctx.scale(e, e); body(); } }
    else if (kind === 'drop') { const k = seg(age, 0, dur); if (k > 0) { ctx.translate(x, y - 760 * (1 - bounce(k))); ctx.rotate(rot + (1 - k) * 0.25); body(); } }
    else if (kind === 'place') X.reach(ctx, x, y, seg(age + lead, 0, dur), body, { from: p.hand || 'bottom', w: (p.w || 260) * s, h: (p.h || 260) * s, rot, seed: n + 5 });
    else X.slap(ctx, x, y, seg(age, 0, dur), body, { rot, seed: n + 3, amp: 0.5 });
    ctx.restore();
  }

  // 이 편 전용 장면: 소품(props, 아래) → items(위) → 소품 중 over:true (맨 위)
  V.pizza_scene = (ctx, v, gage, t, b) => {
    const BB = X.S.B || [b], group = BB.filter((bj) => bj.gs === b.gs && bj.t0 <= b.t0);
    group.forEach((bj) => (bj.vis.props || []).forEach((p, n) => { if (!p.over) drawProp(ctx, p, bj, t, n); }));
    V.items(ctx, v, gage, t, b);
    group.forEach((bj) => (bj.vis.props || []).forEach((p, n) => { if (p.over) drawProp(ctx, p, bj, t, n); }));
  };
})();
