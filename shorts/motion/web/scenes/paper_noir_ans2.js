// 앤트로픽 편 쇼츠 2 (an_s2 '대통령과 맞선 AI 회사, 안 된다고 한 2가지') 전용 맞춤 그림 조각 — 이름은 반드시 nxans2_ 로 시작. 세로 1080×1920, 화면 절대 좌표.
// ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초). 본편 조각(nxanc_… 등)은 고치지 않고 이름 그대로 부름.
// 번쩍임 없음: 빛은 0.3초 넘게 천천히 번짐.
//   nxans2_tick  금빛 분필 체크 표시 하나가 그어지고(0.7초) 둘레에 빛이 천천히 숨 쉼 (it: w 크기)
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const glow = (ctx, x, y, r, rgb, a) => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };

  D.nxans2_tick = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 140, p = E.inOutSine(seg(age, 0, 0.7));
    if (p <= 0) return;
    const P = [[-w * 0.45, 0], [-w * 0.12, w * 0.32], [w * 0.5, -w * 0.4]];
    const L1 = Math.hypot(P[1][0] - P[0][0], P[1][1] - P[0][1]), L2 = Math.hypot(P[2][0] - P[1][0], P[2][1] - P[1][1]), d = p * (L1 + L2);
    glow(ctx, 0, 0, w * 1.1, '232,199,90', 0.22 * p * (0.85 + 0.15 * Math.sin(t * 2)));
    ctx.save(); ctx.strokeStyle = 'rgba(232,199,90,0.96)'; ctx.lineWidth = Math.max(8, w * 0.09); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(255,212,130,0.85)';
    ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]);
    if (d <= L1) ctx.lineTo(P[0][0] + (P[1][0] - P[0][0]) * d / L1, P[0][1] + (P[1][1] - P[0][1]) * d / L1);
    else { ctx.lineTo(P[1][0], P[1][1]); const u = (d - L1) / L2; ctx.lineTo(P[1][0] + (P[2][0] - P[1][0]) * u, P[1][1] + (P[2][1] - P[1][1]) * u); }
    ctx.stroke(); ctx.restore();
  };
  X.SELF.nxans2_tick = 0.01;
})();
