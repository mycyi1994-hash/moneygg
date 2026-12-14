// scenes/paper_mint_x3.js — 버핏 편 3단계 도우미 3 조각 (2026-11-14): 화면이 멈춰 보이지 않게 하는 조용한 움직임 두 가지 (제 색 그대로, X.RAWC)
//   mint_x3_ring  천천히 도는 기요셰 고리 (포스터·금고 장면의 숫자 둘레)
//   mint_x3_glow  화면을 천천히 가로지르는 부드러운 빛 덩이 (빛에 비춤·포스터 장면)
'use strict';
(() => {
  const X = M.PAPER, D = X.D, TAU = Math.PI * 2;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };

  RAW('mint_x3_ring', (ctx, it, k, age) => {
    const R = it.R || 300, n = it.n || 3, col = it.color || '201,162,74', a = (it.a == null ? 0.5 : it.a) * Math.min(1, age / (it.fin || 0.8));
    ctx.save(); ctx.lineWidth = it.lw || 1.2;
    for (let q = 0; q < n; q++) {
      ctx.strokeStyle = `rgba(${col},${a * (1 - q * 0.18)})`;
      X.rosette(ctx, 0, 0, R - q * (it.gap || 12), (R - q * 12) / (it.lobes || 26), (it.d || 30) + q * 5, 2400, age * (it.speed || 0.05) * (q % 2 ? -1 : 1) + q * 0.07);
    }
    ctx.restore();
  }, 0.01);

  RAW('mint_x3_glow', (ctx, it, k, age) => {
    const dur = it.dur || 8, u = M.ease.inOutSine(Math.min(1, Math.max(0, age / dur)));
    const [x0, y0] = it.from || [-600, 0], [x1, y1] = it.to || [600, 0], x = M.lerp(x0, x1, u), y = M.lerp(y0, y1, u);
    const r = it.r || 520, a = (it.a == null ? 0.35 : it.a) * Math.min(1, age / 0.8), col = it.color || '255,236,190';
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`);
    ctx.save(); ctx.globalCompositeOperation = it.op || 'screen'; ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2); ctx.restore();
  }, 0.01);
})();
