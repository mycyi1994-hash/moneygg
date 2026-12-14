// scenes/paper_weimar.js — 종이 콜라주 '1923 독일 초인플레이션 (옛 신문)' 편에만 쓰는 장면 (M.PAPER.V 에 'weimar_' 로 등록)
// weimar_press(돈 찍는 인쇄기, vis.stop = 멈추는 cue) · weimar_cart(반토막 지폐 + 손수레 돈 자루) ·
// weimar_bill(식사 중 두 배가 되는 밥값) · weimar_zeros(1조 마르크의 0 12개를 지움). 모두 끝에 items 조각을 위에 그림.
'use strict';
(() => {
  const X = M.PAPER, C = X.C, V = X.V;
  const seg = M.seg, eo = M.ease.outCubic, PI2 = Math.PI * 2;
  const A = (v, k, d) => (v.at && v.at[k] != null ? v.at[k] : d);
  const K = (age, t0, d = 0.28) => seg(age, t0, t0 + d);

  // ---------------------------------------------------------------- 돈 찍는 인쇄기
  function roller(ctx, x, y, r, ang) {
    ctx.save(); ctx.translate(x, y); X.ink(ctx, { width: 5 });
    ctx.fillStyle = '#a9a398'; ctx.beginPath(); ctx.arc(0, 0, r, 0, PI2); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(0, 0, r * 0.3, 0, PI2); ctx.stroke();
    for (let i = 0; i < 6; i++) { const a = ang + i * Math.PI / 3; ctx.beginPath(); ctx.moveTo(Math.cos(a) * r * 0.3, Math.sin(a) * r * 0.3); ctx.lineTo(Math.cos(a) * r * 0.86, Math.sin(a) * r * 0.86); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(255,255,255,0.5)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, r * 0.92, -2.5, -1.6); ctx.stroke();
    ctx.restore();
  }
  function gear(ctx, x, y, r, ang) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); X.ink(ctx, { width: 4 }); ctx.fillStyle = '#8f897e';
    ctx.beginPath();
    for (let i = 0; i < 24; i++) { const a = i * PI2 / 24, rr = i % 2 ? r : r * 1.18; ctx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); }
    ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#5b574f'; ctx.beginPath(); ctx.arc(0, 0, r * 0.3, 0, PI2); ctx.fill();
    ctx.restore();
  }
  function smallNote(ctx, x, y, rot, s = 0.3) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); X.I.note(ctx, 0, 0, s, { label: '' }); ctx.restore();
  }
  // run: 0~1 속도. 멈춘 시각 ts(비트 기준) 이후 0.8초 동안 서서히 멈춤
  function spin(age, ts, w) {
    if (ts == null || age <= ts) return w * age;
    const d = 0.8, tau = Math.min(age - ts, d);
    return w * ts + w * (tau - tau * tau / (2 * d));
  }
  V.weimar_press = (ctx, v, gage, t, b) => {
    const age = t - b.t0, ts = v.stop ? A(v, v.stop, null) : null;
    const running = ts == null || age < ts, ang = spin(age, ts, 7);
    // 창문: 해 ↔ 달 (밤낮없이)
    const night = Math.floor((age + 0.2) / 0.7) % 2 === 1 && running;
    if (!v.stop) {
    ctx.save(); X.ink(ctx, { width: 6 });
    ctx.fillStyle = night ? '#3b3a44' : '#dfe6ea'; ctx.fillRect(110, 500, 230, 170); ctx.strokeRect(110, 500, 230, 170);
    ctx.beginPath(); ctx.moveTo(225, 500); ctx.lineTo(225, 670); ctx.moveTo(110, 585); ctx.lineTo(340, 585); ctx.stroke();
    if (night) { ctx.fillStyle = '#f6f1e6'; ctx.beginPath(); ctx.arc(170, 545, 26, 0, PI2); ctx.fill(); ctx.fillStyle = '#3b3a44'; ctx.beginPath(); ctx.arc(182, 538, 24, 0, PI2); ctx.fill(); }
    else { ctx.fillStyle = '#f6f1e6'; ctx.beginPath(); ctx.arc(170, 545, 26, 0, PI2); ctx.fill(); ctx.stroke(); }
    ctx.restore();
    }
    if (v.at && v.at.night != null) X.text(ctx, '밤낮없이', 225, 730, { font: 'hand', size: 50, color: C.red, alpha: K(age, A(v, 'night', 1.5), 0.3) });
    // 바닥 그림자 · 종이 두루마리 · 종이 띠
    ctx.save(); ctx.fillStyle = 'rgba(40,30,15,0.18)'; ctx.beginPath(); ctx.ellipse(560, 1262, 420, 26, 0, 0, PI2); ctx.fill(); ctx.restore();
    ctx.save(); X.ink(ctx, { width: 5 });
    ctx.fillStyle = '#f2ecdd'; ctx.beginPath(); ctx.moveTo(225, 936); ctx.lineTo(470, 990); ctx.lineTo(470, 1004); ctx.lineTo(225, 1074); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#efe8d8'; ctx.beginPath(); ctx.arc(225, 1005, 70, 0, PI2); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 3; ctx.beginPath(); for (let i = 0; i < 40; i++) { const a = -ang * 0.6 + i * 0.5, rr = 20 + i * 1.2; ctx.lineTo(225 + Math.cos(a) * rr, 1005 + Math.sin(a) * rr); } ctx.stroke();
    ctx.fillStyle = '#5b574f'; ctx.beginPath(); ctx.arc(225, 1005, 16, 0, PI2); ctx.fill();
    ctx.restore();
    // 기계 몸통 · 받침
    ctx.save(); X.ink(ctx, { width: 6 });
    ctx.fillStyle = '#77736a'; ctx.beginPath(); ctx.moveTo(400, 1230); ctx.lineTo(420, 820); ctx.lineTo(690, 820); ctx.lineTo(710, 1230); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#4f4b45'; ctx.fillRect(350, 1222, 420, 38); ctx.strokeRect(350, 1222, 420, 38);
    ctx.fillStyle = 'rgba(255,255,255,0.12)'; ctx.fillRect(428, 830, 20, 390);
    ctx.restore();
    roller(ctx, 555, 915, 84, ang); roller(ctx, 555, 1080, 84, -ang);
    gear(ctx, 655, 860, 38, -ang * 1.4); gear(ctx, 455, 1180, 30, ang * 1.8);
    // 증기
    if (running) { ctx.save(); ctx.fillStyle = 'rgba(120,115,105,0.3)'; for (let i = 0; i < 4; i++) { const u = (age * 0.8 + i / 4) % 1; ctx.beginPath(); ctx.arc(600 + u * 40, 800 - u * 170, 16 + u * 30, 0, PI2); ctx.fill(); } ctx.restore(); }
    // 받침대 + 쌓이는 지폐 더미
    const pileH = Math.min(150, 40 + (t - b.gs) * 22 + (b.vis.pile0 || 0));
    ctx.save(); X.ink(ctx, { width: 5 }); ctx.fillStyle = '#8a7a62'; ctx.beginPath(); ctx.moveTo(700, 1000); ctx.lineTo(735, 1000); ctx.lineTo(905, 1150); ctx.lineTo(870, 1150); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
    for (let i = 0; i < pileH / 9; i++) {
      const r = M.rng(300 + i);
      ctx.save(); ctx.translate(835 + (r() - 0.5) * 50, 1238 - i * 9); ctx.rotate((r() - 0.5) * 0.5); X.I.note(ctx, 0, 0, 0.36, { label: '' }); ctx.restore();
    }
    // 날아가는 지폐
    const span = 0.85, every = 0.1, last = running ? age : ts;
    for (let k = Math.max(0, Math.floor((age - span) / every)); k * every <= last; k++) {
      const a = age - k * every;
      if (a < 0 || a > span) continue;
      const u = a / span, r = M.rng(900 + k);
      const x = 690 + u * (150 + r() * 70), y = 995 - Math.sin(u * Math.PI) * (110 + r() * 50) + u * u * (230 - pileH * 0.6);
      smallNote(ctx, x, y, u * 5 + k, 0.32);
    }
    V.items(ctx, v, gage, t, b);
  };

  // ---------------------------------------------------------------- 반토막 지폐 + 손수레 돈 자루
  function sack(ctx, x, y, s) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 5 }); ctx.fillStyle = '#d8ccb0';
    ctx.beginPath(); ctx.moveTo(-18, -62); ctx.quadraticCurveTo(-70, -20, -56, 30); ctx.quadraticCurveTo(-46, 62, 0, 62); ctx.quadraticCurveTo(46, 62, 56, 30);
    ctx.quadraticCurveTo(70, -20, 18, -62); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-18, -62); ctx.lineTo(-30, -84); ctx.lineTo(0, -74); ctx.lineTo(30, -84); ctx.lineTo(18, -62); ctx.closePath(); ctx.fill(); ctx.stroke();
    smallNote(ctx, 22, -78, -0.5, 0.18);
    X.text(ctx, '돈', 0, 26, { font: 'hand', size: 52, color: C.ink });
    ctx.restore();
  }
  function cart(ctx, x, y, roll) {
    ctx.save(); ctx.translate(x, y); X.ink(ctx, { width: 6 });
    ctx.beginPath(); ctx.moveTo(-175, -96); ctx.lineTo(-270, -150); ctx.stroke();                               // 손잡이
    ctx.fillStyle = '#8a6a48'; ctx.fillRect(-180, -112, 360, 30); ctx.strokeRect(-180, -112, 360, 30);       // 짐칸
    ctx.fillRect(-180, -150, 14, 40); ctx.strokeRect(-180, -150, 14, 40); ctx.fillRect(166, -150, 14, 40); ctx.strokeRect(166, -150, 14, 40);
    sack(ctx, -100, -180, 0.95); sack(ctx, 105, -180, 0.95); sack(ctx, 0, -205, 1.05);
    [-110, 110].forEach((wx) => {                                                                                  // 바퀴
      ctx.save(); ctx.translate(wx, -46); X.ink(ctx, { width: 5 }); ctx.fillStyle = '#e8e1cf'; ctx.beginPath(); ctx.arc(0, 0, 46, 0, PI2); ctx.fill(); ctx.stroke();
      for (let i = 0; i < 6; i++) { const a = roll + i * Math.PI / 3; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a) * 44, Math.sin(a) * 44); ctx.stroke(); }
      ctx.restore();
    });
    ctx.restore();
  }
  V.weimar_cart = (ctx, v, gage, t, b) => {
    const age = t - b.t0, pm = A(v, 'pm', 0.2), half = A(v, 'half', 1.4), ct = A(v, 'cart', 2.6), sk = A(v, 'sack', 3.6);
    // 시계: 12시 → 오후 3시
    X.I.clock(ctx, 200, 640, 0.95, { t: 180 * M.ease.inOutCubic(seg(age, pm, pm + 1.2)) });
    X.text(ctx, '오후', 200, 790, { font: 'hand', size: 54, color: C.ink, alpha: K(age, pm + 0.4, 0.3) });
    // 지폐: 반토막
    const nx = 640, ny = 650, nw = 280 * 1.4, nh = 130 * 1.4, cut = seg(age, half, half + 0.3), fall = seg(age, half + 0.35, half + 1.1);
    const draw = (clipL) => {
      ctx.save(); ctx.beginPath(); clipL ? ctx.rect(nx - nw / 2 - 10, ny - nh, nw / 2 + 10, nh * 2) : ctx.rect(nx, ny - nh, nw / 2 + 10, nh * 2); ctx.clip();
      X.slap(ctx, nx, ny, K(age, 0.05, 0.3), () => X.I.note(ctx, 0, 0, 1.4, { label: '1,000', sub: '마르크', size: 46 }), { seed: 6, amp: 0.5 });
      ctx.restore();
    };
    draw(true);
    if (fall < 1) {
      ctx.save(); ctx.globalAlpha *= 1 - fall; ctx.translate(nx + 40 * fall, ny + 260 * fall * fall); ctx.rotate(0.6 * fall); ctx.translate(-nx, -ny); draw(false); ctx.restore();
    }
    if (cut > 0 && fall < 0.3) {
      ctx.save(); ctx.setLineDash([14, 10]); X.ink(ctx, { color: C.red, width: 6 }); ctx.beginPath(); ctx.moveTo(nx, ny - nh / 2 - 20); ctx.lineTo(nx, ny - nh / 2 - 20 + (nh + 40) * cut); ctx.stroke(); ctx.restore();
    }
    // 바닥 · 공장 문 · 손수레
    ctx.save(); X.ink(ctx, { width: 4 }); ctx.beginPath(); ctx.moveTo(0, 1252); for (let x = 0; x <= 1080; x += 40) ctx.lineTo(x, 1252 + Math.sin(x * 0.05) * 2); ctx.stroke(); ctx.restore();
    X.I.factory(ctx, 860, 1100, 0.85, {});
    X.text(ctx, '공장 문', 860, 1215, { font: 'hand', size: 42, color: C.gray });
    const ck = eo(seg(age, ct - 0.2, ct + 1.5)), cx = -320 + (600 + 320) * ck;
    if (ck > 0) {
      cart(ctx, cx, 1252, (cx + 320) / 46);
      X.I.person(ctx, cx - 330, 1150, 0.95, { tie: false });
      ctx.save(); X.ink(ctx, { width: 6 }); ctx.beginPath(); ctx.moveTo(cx - 300, 1110); ctx.lineTo(cx - 268, 1104); ctx.stroke(); ctx.restore();
    }
    X.slap(ctx, cx, 960, K(age, sk - 0.05, 0.25), () => X.text(ctx, '돈 자루', 0, 0, { font: 'hand', size: 60, color: C.red, stroke: '#fbf8f1' }), { seed: 12 });
    V.items(ctx, v, gage, t, b);
  };

  // ---------------------------------------------------------------- 먹는 사이 두 배가 되는 밥값
  V.weimar_bill = (ctx, v, gage, t, b) => {
    const age = t - b.t0, eat = A(v, 'eat', 0.6), dbl = A(v, 'double', 2.0);
    // 접시 + 음식 (먹을수록 줄어듦)
    ctx.save(); X.ink(ctx, { width: 5 });
    ctx.fillStyle = 'rgba(0,0,0,0.25)'; ctx.beginPath(); ctx.ellipse(395, 830, 232, 168, 0, 0, PI2); ctx.fill();
    ctx.fillStyle = '#f7f3ea'; ctx.beginPath(); ctx.ellipse(380, 815, 228, 164, 0, 0, PI2); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(380, 815, 170, 120, 0, 0, PI2); ctx.stroke();
    ctx.restore();
    const bite = (i) => 1 - seg(age, eat + 0.4 + i * 0.45, eat + 0.7 + i * 0.45);
    [[300, 770, 1], [460, 860, 0], [330, 880, 2]].forEach(([x, y, i]) => {
      const s = bite(i); if (s <= 0) return;
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 4 });
      if (i === 0) { ctx.fillStyle = '#b5774a'; ctx.beginPath(); ctx.roundRect(-80, -24, 160, 48, 24); ctx.fill(); ctx.stroke(); }
      else if (i === 1) { ctx.fillStyle = '#e3c58c'; [[-30, 0], [10, -14], [40, 10]].forEach(([px, py]) => { ctx.beginPath(); ctx.arc(px, py, 26, 0, PI2); ctx.fill(); ctx.stroke(); }); }
      else { ctx.fillStyle = '#c9a36a'; ctx.beginPath(); ctx.roundRect(-55, -36, 110, 72, 18); ctx.fill(); ctx.stroke(); }
      ctx.restore();
    });
    ctx.save(); X.ink(ctx, { width: 7, color: '#cfd3d6' });                                                    // 포크·나이프
    ctx.beginPath(); ctx.moveTo(110, 700); ctx.lineTo(110, 950); ctx.moveTo(650, 700); ctx.lineTo(650, 950); ctx.stroke(); ctx.restore();
    // 시계: 분침이 빨리 돎
    X.I.clock(ctx, 860, 560, 0.75, { t: 30 + age * 22, fill: '#fbf8f1' });
    // 계산서
    ctx.save(); ctx.translate(800, 900); ctx.rotate(0.06);
    X.shadowed(ctx, () => { ctx.fillStyle = '#fbf8f1'; ctx.fillRect(-150, -170, 300, 340); }, { blur: 16, lift: 8 });
    X.text(ctx, '계산서', 0, -112, { font: 'serif', size: 48, color: C.ink });
    ctx.fillStyle = 'rgba(35,54,94,0.3)'; for (let i = 0; i < 3; i++) ctx.fillRect(-110, -70 + i * 34, 220 - i * 30, 10);
    X.text(ctx, '합계', -60, 72, { font: 'hand', size: 50, color: C.ink });
    ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.strokeRect(10, 30, 110, 56);
    const dk = seg(age, dbl, dbl + 0.35);
    if (dk > 0) { X.ink(ctx, { color: C.red, width: 7 }); ctx.beginPath(); ctx.moveTo(14, 82); ctx.lineTo(14 + 102 * dk, 34 + 0 * dk); ctx.stroke(); }
    ctx.restore();
    X.text(ctx, '먹는 동안…', 380, 1040, { font: 'hand', size: 56, color: '#f1eee4', alpha: K(age, eat + 0.2, 0.3) });
    V.items(ctx, v, gage, t, b);
  };

  // ---------------------------------------------------------------- 1조 마르크의 0 12개를 지움
  V.weimar_zeros = (ctx, v, gage, t, b) => {
    const age = t - b.t0, t0 = A(v, 'old', 1.6), tz = A(v, 'z', 3.2);
    const s = '1,000,000,000,000', chars = Array.from(s), size = 104;
    ctx.save(); ctx.font = X.serifF(800, size);
    const ws = chars.map((ch) => ctx.measureText(ch).width), W = ws.reduce((a, c) => a + c, 0), sc = Math.min(1, 940 / W);
    ctx.restore();
    const shown = Math.floor(chars.length * seg(age, t0, t0 + 0.9) + 1e-6);
    ctx.save(); ctx.translate(540, 790); ctx.scale(sc, sc);
    let x = -W / 2, zi = 0;
    const r = M.rng(4);
    chars.forEach((ch, i) => {
      if (i < shown) X.text(ctx, ch, x + ws[i] / 2, (r() - 0.5) * 4, { font: 'serif', size, color: C.ink });
      if (ch === '0') {
        const k = seg(age, tz + zi * 0.06, tz + zi * 0.06 + 0.1);
        if (k > 0) { ctx.save(); X.ink(ctx, { color: C.red, width: 9 }); ctx.beginPath(); ctx.moveTo(x + 4, 6); ctx.lineTo(x + 4 + (ws[i] - 8) * k, 6 - 74 * k); ctx.stroke(); ctx.restore(); }
        zi++;
      }
      x += ws[i];
    });
    ctx.restore();
    X.text(ctx, '마르크', 540, 880, { font: 'hand', size: 60, color: C.ink, alpha: K(age, t0 + 0.6, 0.3) });
    const n = Math.min(12, Math.floor(seg(age, tz, tz + 12 * 0.06 + 0.1) * 12 + 1e-6));
    if (age >= tz) X.text(ctx, `지운 0: ${n}개`, 540, 990, { font: 'hand', size: 66, color: C.red });
    if (age >= tz + 0.85) X.circle(ctx, 540 - W * sc / 2 + ws[0] * sc / 2, 760, 52, 70, seg(age, tz + 0.85, tz + 1.2), { seed: 6 });
    V.items(ctx, v, gage, t, b);
  };
})();
