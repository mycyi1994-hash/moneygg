// scenes/paper_mint_x1.js — 버핏 편 3단계 도우미 1 조각 (2026-11-14)
//   mint_rawoff  옛 영상을 off 초 뒤부터 (같은 구간의 다른 장면) — mint_raw 를 그대로 쓰고 프레임만 밀어 줌
//   mint_beam    어두운 금고 바탕 위 한 줄기 빛 (위에서 비스듬히 내려오는 원뿔 + 떠다니는 먼지)
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };

  RAW('mint_rawoff', (ctx, it, k, age, info) => {
    const cl = X.clips && X.clips[it.clip]; if (!cl) return;
    const fi = Math.min(cl.n - 1, Math.max(0, Math.floor((Math.max(0, age) + (it.off || 0)) * cl.fps * (it.rate || 1))));
    D.mint_raw(ctx, { ...it, frame: fi }, k, age, info);
  }, 0.01);

  RAW('mint_beam', (ctx, it, k, age) => {
    const a = (it.a || 0.22) * M.ease.inOutSine(seg(age, 0, it.fin || 1.2)) * (1 + 0.06 * Math.sin(age * 0.9));
    const top = it.top || 120, bot = it.bot || 760, h = it.h || 1000, sk = it.skew || 0;
    ctx.save(); ctx.globalCompositeOperation = 'screen';
    const sw = (it.sway == null ? 0.055 : it.sway) * Math.sin(age * 0.7 + (it.seed || 7));   // 등불처럼 천천히 흔들림 (어두운 장면이 멈춰 보이지 않게)
    ctx.translate(0, -h / 2); ctx.rotate(sw); ctx.translate(0, h / 2);
    const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2);
    g.addColorStop(0, `rgba(255,226,170,${a})`); g.addColorStop(0.75, `rgba(255,214,150,${a * 0.45})`); g.addColorStop(1, 'rgba(255,214,150,0)');
    ctx.fillStyle = g; ctx.filter = 'blur(18px)';
    ctx.beginPath(); ctx.moveTo(-top / 2 + sk, -h / 2); ctx.lineTo(top / 2 + sk, -h / 2); ctx.lineTo(bot / 2, h / 2); ctx.lineTo(-bot / 2, h / 2); ctx.closePath(); ctx.fill();
    ctx.filter = 'none';
    const r = M.rng(it.seed || 7);                                       // 빛 속 먼지
    for (let i = 0; i < (it.motes || 46); i++) {
      const u = r(), v0 = r(), sp = 8 + r() * 16, ph = r() * TAU;
      const v = ((v0 * h + age * sp) % h) - h / 2, wv = M.lerp(top, bot, (v + h / 2) / h) / 2;
      const x = (u - 0.5) * 2 * wv * 0.8 + Math.sin(age * 0.4 + ph) * 12 + sk * (1 - (v + h / 2) / h);
      ctx.fillStyle = `rgba(255,236,200,${(0.25 + 0.35 * Math.sin(age * 0.8 + ph) ** 2) * Math.min(1, a * 4)})`;
      ctx.beginPath(); ctx.arc(x, v, 1 + r() * 1.8, 0, TAU); ctx.fill();
    }
    ctx.restore();
  }, 1.2);
})();
