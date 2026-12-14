// 엔비디아 편 쇼츠 2 (nv_s2 '하루 −30.7%, 그래도 연구비를 늘린 회사') 전용 맞춤 그림 조각 — 이름은 반드시 nxnvs2_ 로 시작. 세로 1080×1920, 화면 절대 좌표.
// ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초). 본편 조각(nxnvb_… 등)은 고치지 않고 이름 그대로 부름.
//   nxnvs2_arrows  반대 방향 두 화살: 왼쪽 붉은 화살은 아래로(매출 −16%), 조각 시작(cue)에 오른쪽 금빛 화살이 아래에서 위로 솟음(연구개발비 +24%) · 화살 끝에 빛
//   nxnvs2_cards   진열대의 게임용 그래픽카드 상자 격자(세로 화면 안에 고정): stamp 부터 왼쪽 위 상자부터 차례로 금빛 'CUDA' 도장이 찍힘
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', RED = '#d0655b';
  const glow = (ctx, x, y, r, rgb, a) => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const arrow = (ctx, x, y0, y1, p, col, wd) => {                        // 세로 화살 (y0 → y1 을 p 만큼)
    if (p <= 0) return; const y = y0 + (y1 - y0) * p, dir = Math.sign(y1 - y0) || 1;
    ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x, y0); ctx.lineTo(x, y); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x - wd * 2.6, y - dir * wd * 2.8); ctx.lineTo(x, y); ctx.lineTo(x + wd * 2.6, y - dir * wd * 2.8); ctx.stroke();
    return y;
  };

  // ---------------------------------------------------------------- it: w 두 화살 사이 · h 길이 · (0,0) = 가운데. 조각은 cue 시각에 시작(t)
  D.nxnvs2_arrows = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 480, Hh = (it.h || 150) / 2;
    const pr = E.inOutSine(seg(age, 0, 0.6)), pg = E.outCubic(seg(age, 0.25, 1.1)), pul = 0.85 + 0.15 * Math.sin(t * 2.4);
    ctx.save();
    ctx.globalAlpha *= 0.75; ctx.shadowBlur = 8; ctx.shadowColor = 'rgba(208,101,91,0.6)';
    arrow(ctx, -W / 2, -Hh, Hh, pr, RED, 7);
    ctx.restore();
    ctx.save(); ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(255,212,130,0.9)';
    const yg = arrow(ctx, W / 2, Hh, -Hh, pg, GOLD, 9);
    ctx.restore();
    if (pg > 0) glow(ctx, W / 2, yg, 60, '255,212,130', 0.35 * pg * pul);
  };
  X.SELF.nxnvs2_arrows = 0.01;
  // ---------------------------------------------------------------- 그래픽카드 상자 격자 + CUDA 도장: it: cols rows · bw bh 상자 크기 · gx gy 간격 · stamp(cue|초) · step · (0,0) = 격자 가운데
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
  D.nxnvs2_cards = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, C = it.cols || 3, R = it.rows || 3, bw = it.bw || 250, bh = it.bh || 120, gx = it.gx || 40, gy = it.gy || 46;
    const ts = tt(info, it.stamp, 1.0), st = it.step || 0.22, W = C * bw + (C - 1) * gx, H = R * bh + (R - 1) * gy;
    ctx.save();
    for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
      const i = r * C + c, x = -W / 2 + bw / 2 + c * (bw + gx), y = -H / 2 + bh / 2 + r * (bh + gy), ap = E.outCubic(seg(age, i * 0.06, i * 0.06 + 0.5));
      if (ap <= 0) continue;
      ctx.save(); ctx.translate(x, y - (1 - ap) * 16); ctx.globalAlpha *= ap;
      ctx.fillStyle = 'rgba(16,18,24,0.94)'; ctx.fillRect(-bw / 2, -bh / 2, bw, bh);
      ctx.strokeStyle = 'rgba(239,232,216,0.9)'; ctx.lineWidth = 3; ctx.lineJoin = 'round'; ctx.shadowBlur = 8; ctx.shadowColor = 'rgba(240,226,196,0.35)';
      ctx.strokeRect(-bw / 2, -bh / 2, bw, bh);
      const cx = -bw * 0.18, fw = bw * 0.5, fh = bh * 0.56;                     // 상자 그림: 그래픽카드 (팬 둘)
      ctx.lineWidth = 2; ctx.strokeRect(cx - fw / 2, -fh / 2, fw, fh);
      [cx - fw * 0.24, cx + fw * 0.24].forEach((fx) => { ctx.beginPath(); ctx.arc(fx, 0, fh * 0.32, 0, TAU); ctx.stroke();
        for (let b = 0; b < 4; b++) { const a = t * 4 + b * TAU / 4 + i; ctx.beginPath(); ctx.moveTo(fx, 0); ctx.lineTo(fx + Math.cos(a) * fh * 0.26, Math.sin(a) * fh * 0.26); ctx.stroke(); } });
      ctx.restore();
      const sp = seg(age, ts + i * st, ts + i * st + 0.3);                     // 금빛 도장
      if (sp > 0) {
        const sc = 1 + 0.5 * (1 - E.outCubic(sp));
        ctx.save(); ctx.translate(x + bw * 0.27, y); ctx.rotate(-0.12); ctx.scale(sc, sc); ctx.globalAlpha *= sp;
        glow(ctx, 0, 0, 60, '255,212,130', 0.25 * sp);
        ctx.strokeStyle = GOLD; ctx.lineWidth = 3; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(255,212,130,0.9)'; ctx.strokeRect(-48, -20, 96, 40);
        ctx.shadowBlur = 0; X.text(ctx, 'CUDA', 0, 11, { font: 'sans', size: 28, weight: 800, color: GOLD });
        ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxnvs2_cards = 0.01;
})();
