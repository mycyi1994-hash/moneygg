// 앤트로픽 편 쇼츠 1 (an_s1 'AI에게 준 헌법, 원칙 16개') 전용 맞춤 그림 조각 — 이름은 반드시 nxans1_ 로 시작. 세로 1080×1920, 화면 절대 좌표.
// ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초). 본편 조각(nxanb_… 등)은 고치지 않고 이름 그대로 부름.
// 번쩍임 없음: 빛은 0.3초 넘게 천천히 번지고, 큰 덩어리는 서서히 나타남.
//   nxans1_teach  AI 빛 둘(왼쪽 'AI 심판' · 오른쪽 'AI'): 처음엔 왼쪽 자리에 점선 사람 실루엣이 흐리게 있다가 사라지고,
//                 t 에 왼쪽 AI 빛이 켜지며 금빛 화살이 오른쪽 AI 로 흐르고(고른 답 쪽지), 오른쪽 AI 가 천천히 밝아짐 → 고리 화살이 계속 돎
//   nxans1_stop   앤트로픽의 지시 둘: 왼쪽 카드 '틀렸다고 보는 지시'에 no 에서 붉은 ✗ + '따르지 않아도 됨', 오른쪽 팔각 표지 '멈춰'가 stop 에서
//                 금빛으로 밝아지며 화살이 아래 AI 빛으로 흐르고 AI 빛의 고리가 천천히 멈춤(일시정지 표시) + '따름'
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GD = '232,199,90', IV = '239,232,216';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
  const chalk = (ctx, a, w, col) => { ctx.strokeStyle = `rgba(${col || IV},${0.92 * a})`; ctx.lineWidth = w || 3; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 9; ctx.shadowColor = `rgba(${col || IV},0.35)`; };
  const glow = (ctx, x, y, r, rgb, a) => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  function orb(ctx, x, y, r, a, t) {                                  // AI 빛 (본편 nxanb 의 AI 빛과 같은 결)
    glow(ctx, x, y, r * 3.0, GD, 0.22 * a); glow(ctx, x, y, r * 1.6, '255,236,190', 0.32 * a);
    ctx.save(); ctx.globalAlpha *= a;
    const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, 0, x, y, r); g.addColorStop(0, '#fff6dc'); g.addColorStop(0.6, '#e9cf7c'); g.addColorStop(1, 'rgba(160,120,40,0.9)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
    chalk(ctx, 0.5, 1.6, GD); [0, 1].forEach((j) => { ctx.beginPath(); ctx.ellipse(x, y, r * 1.35, r * 0.42, t * 0.4 + j * 1.6, 0, TAU); ctx.stroke(); });
    X.text(ctx, 'AI', x, y + r * 0.3, { font: 'sans', size: Math.max(22, r * 0.78), weight: 800, color: '#3a2a08' });
    ctx.restore();
  }
  function bust(ctx, x, y, s, a) {                                    // 점선 사람 실루엣
    ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 0.8, 2.6); ctx.setLineDash([6, 8]);
    ctx.beginPath(); ctx.arc(x, y - 30 * s, 30 * s, 0, TAU); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x - 68 * s, y + 70 * s); ctx.quadraticCurveTo(x - 64 * s, y + 8 * s, x, y + 6 * s); ctx.quadraticCurveTo(x + 64 * s, y + 8 * s, x + 68 * s, y + 70 * s); ctx.stroke();
    ctx.restore();
  }

  // ---------------------------------------------------------------- AI 가 AI 를 가르침: it: r 빛 반지름 · gap 두 빛 사이(가운데 기준 반) · lab [왼쪽 글, 오른쪽 글] · t(시작)
  D.nxans1_teach = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, r = it.r || 44, gp = it.gap || 280, L = it.lab || ['AI 심판', 'AI'];
    const ap = E.outCubic(seg(age, 0, 0.7)), on = E.inOutSine(seg(age, 0.2, 1.1)), fl = seg(age, 0.6, 2.0), lit = E.inOutSine(seg(age, 1.4, 2.4));
    if (ap <= 0) return;
    ctx.save(); ctx.globalAlpha *= ap;
    const xl = -gp, xr = gp;
    bust(ctx, xl, 0, 1, 0.5 * (1 - on));                               // 사람 자리 → 사라짐
    orb(ctx, xl, 0, r, on, t);
    orb(ctx, xr, 0, r * (0.8 + 0.2 * lit), 0.45 + 0.55 * lit, t + 1.3);
    // 위 화살 (심판 → 학생) · 아래 고리 (다시 배운 AI 가 다음 답을 냄)
    const P = (u, up) => { const x = xl + (xr - xl) * u, y = (up ? -1 : 1) * (r + 26 + Math.sin(Math.PI * u) * 70); return [x, y]; };
    ctx.save(); chalk(ctx, 0.9, 4, GD); ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(255,212,130,0.8)';
    const n = 40, e = E.inOutSine(fl);
    ctx.beginPath(); for (let i = 0; i <= n * e; i++) { const [x, y] = P(i / n, true); if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y); } ctx.stroke();
    if (e >= 1) { const [x2, y2] = P(1, true), [x1, y1] = P(0.95, true), ang = Math.atan2(y2 - y1, x2 - x1);
      ctx.beginPath(); ctx.moveTo(x2 + Math.cos(ang + 2.6) * 18, y2 + Math.sin(ang + 2.6) * 18); ctx.lineTo(x2, y2); ctx.lineTo(x2 + Math.cos(ang - 2.6) * 18, y2 + Math.sin(ang - 2.6) * 18); ctx.stroke(); }
    ctx.restore();
    if (lit > 0) {                                                    // 아래 점선: 학생 AI → 심판에게 다음 답 두 개
      ctx.save(); ctx.globalAlpha *= lit * 0.7; chalk(ctx, 1, 2.4, IV); ctx.setLineDash([4, 10]); ctx.lineDashOffset = -t * 30;
      ctx.beginPath(); for (let i = 0; i <= n; i++) { const [x, y] = P(1 - i / n, false); if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y); } ctx.stroke(); ctx.restore();
    }
    if (fl > 0 && fl < 1) {                                           // 고른 답 쪽지가 화살을 따라감
      const [mx, my] = P(E.inOutSine(fl), true);
      glow(ctx, mx, my, 46, GD, 0.35); ctx.save(); ctx.fillStyle = 'rgba(40,34,18,0.95)'; ctx.fillRect(mx - 28, my - 20, 56, 40); chalk(ctx, 1, 2.4, GD); ctx.strokeRect(mx - 28, my - 20, 56, 40); ctx.restore();
    }
    for (let i = 0; i < 6; i++) {                                     // 학생 AI 둘레로 금빛 알갱이가 천천히 돎
      const a = t * 0.9 + i * TAU / 6, rr = r * 1.7;
      glow(ctx, xr + Math.cos(a) * rr, Math.sin(a) * rr * 0.5, 10, GD, 0.5 * lit);
    }
    X.text(ctx, L[0], xl, r + 66, { font: 'hand', size: 48, color: '#e8c75a', alpha: on });
    X.text(ctx, L[1], xr, r + 66, { font: 'hand', size: 48, color: '#f3efe6' });
    ctx.restore();
  };
  X.SELF.nxans1_teach = 0.01;
  // ---------------------------------------------------------------- 지시 둘 (거절해도 됨 · 멈춤만은 따름): it: no stop (cue|초) · r AI 빛 반지름 · gap 둘 사이(반) · cy 카드 y · oy AI 빛 y
  D.nxans1_stop = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, r = it.r || 52, gp = it.gap || 245, cy = it.cy == null ? -40 : it.cy, oy = it.oy == null ? 230 : it.oy;
    const ap = E.outCubic(seg(age, 0, it.fin == null ? 0.5 : Math.max(0.01, it.fin))); if (ap <= 0) return;
    const tn = tt(info, it.no, 0.8), ts = tt(info, it.stop, 2.5);
    const xp = E.inOutSine(seg(age, tn, tn + 0.7)), sp = E.inOutSine(seg(age, ts, ts + 0.9)), fl = E.inOutSine(seg(age, ts + 0.3, ts + 1.3));
    ctx.save(); ctx.globalAlpha *= ap;
    X.text(ctx, it.head || '앤트로픽의 지시', 0, cy - 165, { font: 'hand', size: 46, color: '#a7a296' });
    // 왼쪽 카드
    const lx = -gp, cw = 400, ch = 210;
    ctx.save(); ctx.fillStyle = 'rgba(18,19,23,0.95)'; ctx.shadowBlur = 20; ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.beginPath(); ctx.roundRect(lx - cw / 2, cy - ch / 2, cw, ch, 18); ctx.fill(); ctx.restore();
    ctx.save(); chalk(ctx, 0.85 - 0.35 * xp, 3); ctx.beginPath(); ctx.roundRect(lx - cw / 2, cy - ch / 2, cw, ch, 18); ctx.stroke(); ctx.restore();
    const L = it.la || ['틀렸다고', '보는 지시'];
    L.forEach((s2, i) => X.text(ctx, s2, lx, cy - (L.length - 1) * 33 + i * 66 + 18, { font: 'serif', size: 54, weight: 700, color: '#f3efe6', alpha: 1 - 0.4 * xp }));
    if (xp > 0) {                                                     // 붉은 ✗ (두 획)
      ctx.save(); ctx.strokeStyle = 'rgba(208,101,91,0.95)'; ctx.lineWidth = 12; ctx.lineCap = 'round'; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(208,101,91,0.7)';
      const a1 = seg(xp, 0, 0.5), a2 = seg(xp, 0.5, 1), q = 90;
      ctx.beginPath(); ctx.moveTo(lx - q, cy - q); ctx.lineTo(lx - q + 2 * q * a1, cy - q + 2 * q * a1); ctx.stroke();
      if (a2 > 0) { ctx.beginPath(); ctx.moveTo(lx + q, cy - q); ctx.lineTo(lx + q - 2 * q * a2, cy - q + 2 * q * a2); ctx.stroke(); }
      ctx.restore();
      X.text(ctx, it.lna || '따르지 않아도 됨', lx, cy + ch / 2 + 62, { font: 'hand', size: 52, color: '#d0655b', alpha: xp });
    }
    // 오른쪽 팔각 표지 '멈춰'
    const rx = gp, R = 112, oct = (rr) => { ctx.beginPath(); for (let i = 0; i < 8; i++) { const an = Math.PI / 8 + i * TAU / 8, px = rx + Math.cos(an) * rr, py = cy + Math.sin(an) * rr; if (i) ctx.lineTo(px, py); else ctx.moveTo(px, py); } ctx.closePath(); };
    glow(ctx, rx, cy, R * 2.0, GD, 0.32 * sp * (0.85 + 0.15 * Math.sin(t * 2)));
    ctx.save(); ctx.fillStyle = sp > 0 ? `rgba(${Math.round(18 + 40 * sp)},${Math.round(19 + 30 * sp)},${Math.round(23 + 4 * sp)},0.96)` : 'rgba(18,19,23,0.95)'; oct(R); ctx.fill(); ctx.restore();
    ctx.save(); chalk(ctx, 0.9, 4, sp > 0.5 ? GD : IV); ctx.shadowBlur = 10 + 10 * sp; oct(R); ctx.stroke(); ctx.restore();
    X.text(ctx, it.lb || '멈춰', rx, cy + 22, { font: 'serif', size: 66, weight: 800, color: sp > 0.5 ? '#e8c75a' : '#f3efe6' });
    if (sp > 0) X.text(ctx, it.lnb || '따름', rx, cy + ch / 2 + 62, { font: 'hand', size: 56, color: '#e8c75a', alpha: sp });
    // 아래 AI 빛 · 고리가 천천히 멈춤 · 금빛 화살 (멈춰 → AI)
    const ae = age < ts ? age : ts + 0.6 * (1 - Math.exp(-(age - ts) / 0.6));      // 고리 회전이 stop 뒤 천천히 멈춤
    orb(ctx, 0, oy, r, 1, t - age + ae);
    if (fl > 0) {
      const P0 = [rx - 40, cy + R + 8], P1 = [r * 1.2, oy - r * 0.9], C = [rx - 60, oy - 40];
      ctx.save(); chalk(ctx, 0.95, 4, GD); ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(255,212,130,0.8)';
      const n = 30; ctx.beginPath();
      for (let i = 0; i <= n * fl; i++) { const u = i / n, x = (1 - u) * (1 - u) * P0[0] + 2 * (1 - u) * u * C[0] + u * u * P1[0], y = (1 - u) * (1 - u) * P0[1] + 2 * (1 - u) * u * C[1] + u * u * P1[1]; if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y); }
      ctx.stroke(); ctx.restore();
      ctx.save(); ctx.globalAlpha *= seg(fl, 0.7, 1); ctx.fillStyle = 'rgba(232,199,90,0.95)';             // 일시정지 표시
      ctx.fillRect(r * 1.9, oy - 26, 14, 52); ctx.fillRect(r * 1.9 + 24, oy - 26, 14, 52); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxans1_stop = 0.01;
})();
