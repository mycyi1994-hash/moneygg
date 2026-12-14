// 엔비디아 편 쇼츠 3 (nv_s3 'GPU 12개 = CPU 2,000개') 전용 맞춤 그림 조각 — 이름은 반드시 nxnvs3_ 로 시작. 세로 1080×1920, 화면 절대 좌표.
// ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초). 본편 조각(nxnvb_ · nxnvc_ …)은 고치지 않고 이름 그대로 부름.
//   nxnvs3_twelve  GPU 칩 12개가 한 줄로 그려지고 왼쪽부터 하나씩 금빛으로 켜짐 (at · step), 칩마다 작은 팬
//   nxnvs3_door    세로용 문: 세운 그래픽카드 두 장이 문짝 · open 에 양쪽으로 열리며 안쪽 빛 · path 에 아래에서 문으로 금빛 길 · 길 끝에 빛
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', CH = 'rgba(239,232,216,0.92)';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
  const chalk = (ctx, w, col) => { ctx.strokeStyle = col || CH; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 9; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const glow = (ctx, x, y, r, rgb, a) => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  // 분필 그래픽카드 (가운데 0,0 · 가로 w · 세로 h): 기판 + 팬 둘 + 금빛 꽂는 끝
  function card(ctx, w, h, lit, spin, col) {
    ctx.save(); ctx.fillStyle = 'rgba(16,18,24,0.94)'; ctx.fillRect(-w / 2, -h / 2, w, h);
    chalk(ctx, 3, col || CH); ctx.strokeRect(-w / 2, -h / 2, w, h);
    [-w * 0.22, w * 0.22].forEach((fx) => {
      const r = Math.min(w * 0.18, h * 0.36); ctx.beginPath(); ctx.arc(fx, 0, r, 0, TAU); ctx.stroke();
      for (let b = 0; b < 5; b++) { const a = spin + b * TAU / 5; ctx.beginPath(); ctx.moveTo(fx, 0); ctx.lineTo(fx + Math.cos(a) * r * 0.8, Math.sin(a) * r * 0.8); ctx.stroke(); }
    });
    ctx.shadowBlur = 0; ctx.fillStyle = `rgba(232,199,90,${0.5 + 0.4 * lit})`; ctx.fillRect(-w * 0.3, h / 2, w * 0.6, 7);
    ctx.restore();
  }

  // ---------------------------------------------------------------- GPU 칩 12개 한 줄: it: n(12) · sz 칩 크기 (s 는 엔진의 배율이라 쓰지 않음) · gap · at(cue|초) · step · (0,0) = 줄 가운데
  D.nxnvs3_twelve = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 12, s = it.sz || 56, gap = it.gap || 18, ta = tt(info, it.at, 0.3), st = it.step || 0.12;
    const W = n * s + (n - 1) * gap, x0 = -W / 2 + s / 2, ap = E.outCubic(seg(age, 0, 0.5));
    ctx.save(); ctx.globalAlpha *= ap;
    for (let i = 0; i < n; i++) {
      const x = x0 + i * (s + gap), on = E.outCubic(seg(age, ta + i * st, ta + i * st + 0.35)), pul = 0.85 + 0.15 * Math.sin(t * 2.4 + i);
      if (on > 0) glow(ctx, x, 0, s * 1.1, '255,212,130', 0.28 * on * pul);
      ctx.save(); ctx.translate(x, -(1 - on) * 10);
      ctx.fillStyle = 'rgba(16,18,24,0.95)'; ctx.fillRect(-s / 2, -s / 2, s, s);
      chalk(ctx, 2.6, on > 0 ? `rgba(232,199,90,${0.5 + 0.5 * on})` : CH); if (on > 0) { ctx.shadowBlur = 12 * on; ctx.shadowColor = 'rgba(255,212,130,0.9)'; }
      ctx.strokeRect(-s / 2, -s / 2, s, s); ctx.strokeRect(-s * 0.26, -s * 0.26, s * 0.52, s * 0.52);
      for (let p = 0; p < 4; p++) { const u = -s / 2 + (p + 0.5) * s / 4; ctx.beginPath(); ctx.moveTo(u, -s / 2); ctx.lineTo(u, -s / 2 - 7); ctx.moveTo(u, s / 2); ctx.lineTo(u, s / 2 + 7); ctx.stroke(); }
      if (on > 0) { ctx.shadowBlur = 0; ctx.fillStyle = `rgba(232,199,90,${0.35 * on})`; ctx.fillRect(-s * 0.26, -s * 0.26, s * 0.52, s * 0.52); }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnvs3_twelve = 0.01;

  // ---------------------------------------------------------------- 세로용 문: it: cw ch 문짝(카드) 하나의 폭·높이 · open(cue|초) · path(cue|초) · (0,0) = 문 바닥 가운데
  D.nxnvs3_door = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, cw = it.cw || 150, chh = it.ch || 330, to = tt(info, it.open, 0.8), tp = tt(info, it.path, 99), L = it.len || 300;
    const ap = E.outCubic(seg(age, 0, 0.8)), op = E.inOutCubic(seg(age, to, to + 1.6)), pp = E.inOutSine(seg(age, tp, tp + 1.4));
    ctx.save(); ctx.globalAlpha *= ap;
    if (op > 0) {                                                                // 문 안쪽 빛 (서서히, 번쩍임 없음)
      const g = ctx.createLinearGradient(0, -chh, 0, 0); g.addColorStop(0, `rgba(255,236,190,${0.5 * op})`); g.addColorStop(1, `rgba(255,214,140,${0.8 * op})`);
      ctx.fillStyle = g; ctx.fillRect(-cw, -chh, cw * 2, chh); glow(ctx, 0, -chh * 0.45, chh * 1.2, '255,212,130', 0.3 * op);
    }
    chalk(ctx, 4); ctx.strokeRect(-cw - 10, -chh - 10, cw * 2 + 20, chh + 10);
    ctx.beginPath(); ctx.moveTo(-cw - 120, 0); ctx.lineTo(cw + 120, 0); ctx.stroke();
    [-1, 1].forEach((sd) => {                                                    // 문짝 = 세운 그래픽카드 (경첩 = 바깥쪽)
      const sx = Math.cos(op * 1.25);
      ctx.save(); ctx.translate(sd * cw, -chh / 2); ctx.scale(sx, 1); ctx.translate(-sd * cw / 2, 0); ctx.rotate(Math.PI / 2);
      card(ctx, chh, cw, 0.3 + 0.5 * op, t * 3 * sd); ctx.restore();
    });
    if (pp > 0) {                                                                // 아래에서 문으로 오는 금빛 길
      ctx.save(); chalk(ctx, 6, GOLD); ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(255,212,130,0.9)';
      const A = [-90, L], C = [-30, L * 0.45], B = [0, 6], N = 40; ctx.beginPath(); ctx.moveTo(A[0], A[1]); let hx = A[0], hy = A[1];
      for (let q = 1; q <= N * pp; q++) { const u = q / N; hx = (1 - u) * (1 - u) * A[0] + 2 * (1 - u) * u * C[0] + u * u * B[0]; hy = (1 - u) * (1 - u) * A[1] + 2 * (1 - u) * u * C[1] + u * u * B[1]; ctx.lineTo(hx, hy); }
      ctx.stroke(); ctx.restore();
      if (pp < 1) glow(ctx, hx, hy, 34, '255,236,190', 0.8);
    }
    ctx.restore();
  };
  X.SELF.nxnvs3_door = 0.01;
})();
