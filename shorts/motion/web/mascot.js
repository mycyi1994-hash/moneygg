// mascot.js — 채널 마스코트 '개미' (개미 투자자, 빨간 넥타이). 모든 스타일 공통.
//   M.MASCOT.draw(ctx, x, y, s, mood, t, o)  — (x,y)=발 아래 가운데, s=크기(1 ≈ 키 300px)
//   mood: idle · happy(환호) · shock(놀람) · sad(좌절) · proud(국뽕 선글라스) · think(갸웃) · point(가리키기)
//   M.MASCOT.pop(ctx, x, y, s, mood, t, t0, o) — 튀어나오며 등장
//   M.MASCOT.say(ctx, text, x, y, o) — 말풍선
'use strict';
M.MASCOT = (() => {
  const COL = { head: '#9a5129', head2: '#7a3c1c', body: '#8a4522', ink: '#1a1a1a', tie: '#e8202a', cheek: '#ff8fa0', shoe: '#2b2b2b' };
  const TAU = Math.PI * 2;

  function ell(ctx, x, y, rx, ry, fill, lw, rot = 0) {
    ctx.beginPath(); ctx.ellipse(x, y, Math.max(0.1, rx), Math.max(0.1, ry), rot, 0, TAU);
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = COL.ink; ctx.stroke(); }
  }
  function limb(ctx, x0, y0, x1, y1, w, lw) {
    ctx.save(); ctx.lineCap = 'round';
    ctx.strokeStyle = COL.ink; ctx.lineWidth = w + lw * 2; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    ctx.strokeStyle = COL.body; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    ctx.restore();
  }

  function draw(ctx, x, y, s = 1, mood = 'idle', t = 0, o = {}) {
    const u = 100 * s;                              // 기준 단위
    const lw = o.outline === false ? 0 : Math.max(2, 0.07 * u);
    // 몸 움직임
    let bob = Math.sin(t * 3.2) * 0.04 * u, dx = 0, tilt = 0;
    if (mood === 'happy') bob = -Math.abs(Math.sin(t * 7)) * 0.22 * u;
    if (mood === 'shock') dx = Math.sin(t * 45) * 0.035 * u;
    if (mood === 'sad') { bob = 0.06 * u; tilt = -0.12; }
    if (mood === 'think') tilt = 0.14 * Math.sin(t * 1.5) + 0.1;
    if (mood === 'proud') tilt = -0.05;
    ctx.save();
    ctx.translate(x + dx, y + bob);
    if (o.flip) ctx.scale(-1, 1);
    // 그림자
    ctx.save(); ctx.globalAlpha *= 0.25; ell(ctx, 0, 0.02 * u - bob, 0.55 * u, 0.09 * u, '#000', 0); ctx.restore();
    // 다리 + 신발
    const hipY = -0.62 * u;
    [-1, 1].forEach((k) => {
      const fx = k * 0.22 * u + (mood === 'happy' ? k * 0.06 * u : 0);
      limb(ctx, k * 0.12 * u, hipY, fx, -0.1 * u, 0.09 * u, lw * 0.6);
      ell(ctx, fx + k * 0.05 * u, -0.07 * u, 0.13 * u, 0.07 * u, COL.shoe, lw * 0.6);
    });
    // 배(아랫몸)
    ell(ctx, 0, -0.78 * u, 0.36 * u, 0.32 * u, COL.body, lw);
    // 가슴
    ctx.save(); ctx.rotate(tilt * 0.5);
    ell(ctx, 0, -1.16 * u, 0.27 * u, 0.24 * u, COL.body, lw);
    // 넥타이
    ctx.beginPath(); ctx.moveTo(-0.06 * u, -1.36 * u); ctx.lineTo(0.06 * u, -1.36 * u); ctx.lineTo(0.08 * u, -1.0 * u); ctx.lineTo(0, -0.92 * u); ctx.lineTo(-0.08 * u, -1.0 * u); ctx.closePath();
    ctx.fillStyle = COL.tie; ctx.fill(); ctx.lineWidth = lw * 0.5; ctx.strokeStyle = COL.ink; ctx.stroke();
    // 팔
    const sh = { L: [-0.22 * u, -1.25 * u], R: [0.22 * u, -1.25 * u] };
    let hands;
    const wave = Math.sin(t * 10) * 0.12 * u;
    switch (mood) {
      case 'happy': hands = { L: [-0.62 * u, -1.85 * u + wave], R: [0.62 * u, -1.85 * u - wave] }; break;
      case 'shock': hands = { L: [-0.36 * u, -1.62 * u], R: [0.36 * u, -1.62 * u] }; break;
      case 'sad': hands = { L: [-0.3 * u, -0.72 * u], R: [0.3 * u, -0.72 * u] }; break;
      case 'proud': hands = { L: [-0.34 * u, -0.88 * u], R: [0.6 * u, -1.5 * u] }; break;
      case 'think': hands = { L: [-0.32 * u, -0.8 * u], R: [0.2 * u, -1.55 * u] }; break;
      case 'point': hands = { L: [-0.34 * u, -0.85 * u], R: [0.72 * u, -1.32 * u + Math.sin(t * 6) * 0.04 * u] }; break;
      default: hands = { L: [-0.42 * u, -0.86 * u], R: [0.42 * u, -0.86 * u + Math.sin(t * 3) * 0.03 * u] };
    }
    ['L', 'R'].forEach((k) => {
      limb(ctx, sh[k][0], sh[k][1], hands[k][0], hands[k][1], 0.08 * u, lw * 0.6);
      ell(ctx, hands[k][0], hands[k][1], 0.09 * u, 0.09 * u, COL.head, lw * 0.6);
    });
    if (mood === 'proud') {           // 엄지 척
      ctx.save(); ctx.translate(hands.R[0], hands.R[1]);
      ell(ctx, 0.02 * u, -0.1 * u, 0.04 * u, 0.08 * u, COL.head, lw * 0.5);
      ctx.restore();
    }
    ctx.restore();
    // 머리
    ctx.save();
    ctx.translate(0, -1.72 * u); ctx.rotate(tilt);
    // 더듬이
    [-1, 1].forEach((k) => {
      const wig = Math.sin(t * 5 + k) * 0.08 * u + (mood === 'sad' ? 0.25 * u : 0);
      const ex = k * 0.42 * u + wig * k * 0.5, ey = -0.95 * u + (mood === 'sad' ? 0.35 * u : 0) + (mood === 'shock' ? -0.1 * u : 0);
      ctx.save(); ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(k * 0.16 * u, -0.45 * u); ctx.quadraticCurveTo(k * 0.18 * u, -0.85 * u, ex, ey);
      ctx.strokeStyle = COL.ink; ctx.lineWidth = Math.max(2, 0.05 * u); ctx.stroke(); ctx.restore();
      ell(ctx, ex, ey, 0.08 * u, 0.08 * u, COL.head2, lw * 0.6);
    });
    ell(ctx, 0, 0, 0.56 * u, 0.5 * u, COL.head, lw);
    ctx.save(); ctx.globalAlpha *= 0.25; ell(ctx, -0.18 * u, -0.22 * u, 0.2 * u, 0.12 * u, '#ffffff', 0, -0.4); ctx.restore();
    // 볼
    if (mood !== 'sad' && mood !== 'proud') {
      ctx.save(); ctx.globalAlpha *= 0.75;
      ell(ctx, -0.34 * u, 0.14 * u, 0.09 * u, 0.06 * u, COL.cheek, 0); ell(ctx, 0.34 * u, 0.14 * u, 0.09 * u, 0.06 * u, COL.cheek, 0);
      ctx.restore();
    }
    // 눈
    const blink = (t % 3.3) > 3.18 && mood !== 'shock';
    const look = o.look || 0;
    if (mood === 'proud') {            // 선글라스
      ctx.fillStyle = '#111';
      ctx.beginPath(); ctx.roundRect(-0.44 * u, -0.2 * u, 0.38 * u, 0.24 * u, 0.08 * u); ctx.fill();
      ctx.beginPath(); ctx.roundRect(0.06 * u, -0.2 * u, 0.38 * u, 0.24 * u, 0.08 * u); ctx.fill();
      ctx.fillRect(-0.08 * u, -0.14 * u, 0.16 * u, 0.04 * u);
      ctx.save(); ctx.globalAlpha *= 0.8; ctx.fillStyle = '#fff';
      const sx = ((t * 0.8) % 1) * 0.3 * u;
      ctx.beginPath(); ctx.moveTo(-0.4 * u + sx, -0.18 * u); ctx.lineTo(-0.34 * u + sx, -0.18 * u); ctx.lineTo(-0.42 * u + sx, 0.02 * u); ctx.lineTo(-0.48 * u + sx, 0.02 * u); ctx.closePath(); ctx.fill();
      ctx.restore();
    } else if (mood === 'happy') {      // ^ ^
      ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = COL.ink; ctx.lineWidth = Math.max(3, 0.06 * u);
      [-1, 1].forEach((k) => { ctx.beginPath(); ctx.arc(k * 0.2 * u, -0.02 * u, 0.11 * u, Math.PI * 1.1, Math.PI * 1.9); ctx.stroke(); });
      ctx.restore();
    } else {
      const big = mood === 'shock' ? 1.25 : 1;
      [-1, 1].forEach((k) => {
        const ex = k * 0.2 * u, ey = -0.04 * u;
        if (blink) { ctx.save(); ctx.strokeStyle = COL.ink; ctx.lineWidth = Math.max(3, 0.05 * u); ctx.beginPath(); ctx.moveTo(ex - 0.1 * u, ey); ctx.lineTo(ex + 0.1 * u, ey); ctx.stroke(); ctx.restore(); return; }
        ell(ctx, ex, ey, 0.15 * u * big, 0.19 * u * big, '#ffffff', lw * 0.6);
        const pr = mood === 'shock' ? 0.045 * u : 0.08 * u;
        ell(ctx, ex + look * 0.05 * u + (mood === 'think' ? 0.04 * u : 0), ey + (mood === 'sad' ? 0.05 * u : 0.02 * u) - (mood === 'think' ? 0.06 * u : 0), pr, pr, COL.ink, 0);
        ell(ctx, ex + 0.03 * u, ey - 0.04 * u, pr * 0.35, pr * 0.35, '#ffffff', 0);
        if (mood === 'sad') {          // 처진 눈꺼풀
          ctx.save(); ctx.fillStyle = COL.head; ctx.beginPath();
          ctx.moveTo(ex - 0.17 * u, ey - 0.2 * u); ctx.lineTo(ex + 0.17 * u, ey - 0.2 * u); ctx.lineTo(ex + k * 0.17 * u, ey - 0.03 * u); ctx.closePath(); ctx.fill(); ctx.restore();
        }
      });
    }
    // 입
    ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = COL.ink; ctx.lineWidth = Math.max(3, 0.05 * u);
    if (mood === 'happy') {
      ctx.beginPath(); ctx.moveTo(-0.2 * u, 0.16 * u); ctx.quadraticCurveTo(0, 0.48 * u, 0.2 * u, 0.16 * u); ctx.closePath();
      ctx.fillStyle = '#b3122a'; ctx.fill(); ctx.stroke();
      ell(ctx, 0, 0.3 * u, 0.08 * u, 0.04 * u, '#ff7a8a', 0);
    } else if (mood === 'shock') {
      ell(ctx, 0, 0.26 * u, 0.1 * u, 0.13 * u, '#b3122a', Math.max(3, 0.05 * u));
    } else if (mood === 'sad') {
      ctx.beginPath(); ctx.arc(0, 0.36 * u, 0.13 * u, Math.PI * 1.15, Math.PI * 1.85); ctx.stroke();
    } else if (mood === 'proud') {
      ctx.beginPath(); ctx.moveTo(-0.14 * u, 0.22 * u); ctx.quadraticCurveTo(0.05 * u, 0.32 * u, 0.18 * u, 0.16 * u); ctx.stroke();
    } else if (mood === 'think') {
      ctx.beginPath(); ctx.moveTo(-0.1 * u, 0.24 * u); ctx.lineTo(0.12 * u, 0.2 * u); ctx.stroke();
    } else {
      ctx.beginPath(); ctx.arc(0, 0.12 * u, 0.12 * u, Math.PI * 0.2, Math.PI * 0.8); ctx.stroke();
    }
    ctx.restore();
    ctx.restore();
    // 효과
    if (mood === 'happy' && o.fx !== false) {
      for (let i = 0; i < 4; i++) {
        const a = (t * 1.6 + i / 4) % 1;
        const ang = -Math.PI / 2 + (i - 1.5) * 0.7;
        const r = (0.9 + a * 0.5) * u;
        ctx.save(); ctx.globalAlpha *= 1 - a; ctx.translate(Math.cos(ang) * r, -1.7 * u + Math.sin(ang) * r);
        M.FX.starPath(ctx, 0, 0, 0.11 * u, 0.05 * u, 5); ctx.fillStyle = '#ffd600'; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = COL.ink; ctx.stroke();
        ctx.restore();
      }
    }
    if (mood === 'shock' && o.fx !== false) {
      [[-0.7, -2.3], [0.72, -2.2]].forEach(([px, py], i) => {
        const a = (t * 2 + i * 0.5) % 1;
        ctx.save(); ctx.globalAlpha *= 1 - a * 0.6; ctx.translate(px * u, py * u + a * 0.2 * u);
        ctx.beginPath(); ctx.moveTo(0, -0.1 * u); ctx.quadraticCurveTo(0.07 * u, 0.02 * u, 0, 0.06 * u); ctx.quadraticCurveTo(-0.07 * u, 0.02 * u, 0, -0.1 * u);
        ctx.fillStyle = '#7fd3ff'; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = COL.ink; ctx.stroke();
        ctx.restore();
      });
      M.text(ctx, '!', 0.62 * u, -2.45 * u, { fam: 'title', size: 0.5 * u, color: '#ff2e3a', stroke: { color: COL.ink, width: 0.06 * u } });
    }
    if (mood === 'sad' && o.fx !== false) {
      [-1, 1].forEach((k) => {
        const a = (t * 1.4 + (k > 0 ? 0.5 : 0)) % 1;
        ctx.save(); ctx.globalAlpha *= 1 - a; ctx.translate(k * 0.22 * u, -1.6 * u + a * 0.5 * u);
        ell(ctx, 0, 0, 0.04 * u, 0.06 * u, '#4fb6ff', 0);
        ctx.restore();
      });
      ctx.save(); ctx.globalAlpha *= 0.5; ctx.strokeStyle = '#3a4a8a'; ctx.lineWidth = 3;
      for (let i = 0; i < 4; i++) { const gx = (-0.3 + i * 0.2) * u; ctx.beginPath(); ctx.moveTo(gx, -2.5 * u); ctx.lineTo(gx, -2.25 * u); ctx.stroke(); }
      ctx.restore();
    }
    if (mood === 'think' && o.fx !== false) {
      M.text(ctx, '?', 0.62 * u, -2.3 * u + Math.sin(t * 3) * 0.05 * u, { fam: 'title', size: 0.45 * u, color: '#1e6bff', stroke: { color: COL.ink, width: 0.05 * u } });
    }
    ctx.restore();
  }

  // 튀어나오며 등장 (t0 = 등장 시각)
  function pop(ctx, x, y, s, mood, t, t0, o = {}) {
    const age = t - t0;
    if (age < 0) return;
    const k = M.ease.outBack(M.seg(age, 0, 0.35));
    ctx.save();
    ctx.translate(x, y); ctx.scale(k, k); ctx.rotate((1 - k) * -0.5);
    draw(ctx, 0, 0, s, mood, t, o);
    ctx.restore();
  }

  // 말풍선 (스타일 무관 기본형)
  function say(ctx, text, x, y, o = {}) {
    if (M.CMX && o.comic !== false) { M.CMX.bubble(ctx, text, x, y, { size: o.size || 40, tx: o.tx, ty: o.ty, fill: o.fill }); return; }
    const size = o.size || 40, lines = String(text).split('\n');
    const w = Math.max(...lines.map((l) => M.measure(ctx, l, { size, weight: 900 }))) + size * 1.4, h = lines.length * size * 1.25 + size * 0.8;
    ctx.save();
    ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, size * 0.6); ctx.fillStyle = o.fill || '#fff'; ctx.fill();
    ctx.lineWidth = 4; ctx.strokeStyle = o.border || 'rgba(0,0,0,0.15)'; ctx.stroke();
    lines.forEach((l, i) => M.text(ctx, l, x, y - h / 2 + size * 0.4 + size * 1.25 * i + size * 0.95, { size, weight: 900, color: o.color || '#111', align: 'center' }));
    ctx.restore();
  }
  return { draw, pop, say, COL };
})();
