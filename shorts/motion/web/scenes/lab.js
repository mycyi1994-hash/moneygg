// scenes/lab.js — 영어 'Mystery Lab' 1-Minute Mystery 범용 장면. 파이썬(shorts/motion/lab.py)이 준 비트를 순서대로 그림.
// d = {title:[윗줄, 아랫줄], channel, total, beats:[{t0, t1, cap|caps, hook, vis:{kind, group, ...}}], sfx}
// 그림 종류는 M.LAB.V[kind](ctx, vis, gage, t, beat) — gage = 같은 group 이 시작된 뒤 지난 시간
'use strict';
M.scenes.lab = (() => {
  let D, B;
  const idx = (t) => { let i = 0; for (let j = 0; j < B.length; j++) if (t >= B[j].t0) i = j; return i; };
  const punch = (age) => (age < 0 ? 0 : Math.exp(-age / 0.16) * Math.min(1, age / 0.03));

  function init(d) {
    D = d; B = d.beats;
    // 같은 group 이 이어지는 비트는 그림을 끊지 않고 이어서 (gs = group 시작 시각)
    B.forEach((b, i) => { const p = B[i - 1]; b.gs = p && b.vis.group && p.vis.group === b.vis.group ? p.gs : b.t0; });
    return Promise.resolve({
      duration: d.total, intro: 0, animEnd: d.end || d.total, cues: [], sfx: d.sfx || [], plan: d.plan || null, triumphant: true,
      intensityAt: (s) => { const b = B[idx(s)]; return b.hook && s - b.t0 < 2 ? 0.9 : b.energy == null ? 0.6 : b.energy; },
    });
  }
  function drawVis(ctx, b, t) {
    const fn = M.LAB.V[b.vis.kind];
    if (!fn) return;
    ctx.save(); fn(ctx, b.vis, t - b.gs, t, b); ctx.restore();
  }

  function frame(ctx, t) {
    const X = M.LAB, P = X.L.P;
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, M.W, M.H);
    X.panel(ctx, t);
    const i = idx(t), b = B[i], p = B[i - 1];
    const age = t - b.t0;
    ctx.save();
    ctx.beginPath(); ctx.rect(P.x, P.y, P.w, P.h); ctx.clip();
    const pk = i > 0 ? punch(age) * (b.hook ? 1 : 0.45) : 0;          // 장면마다 살짝 펀치 (훅은 더 세게)
    const sc = 1 + 0.035 * pk;
    ctx.translate(X.L.cx, X.L.cy); ctx.scale(sc, sc); ctx.translate(-X.L.cx, -X.L.cy);
    const xf = !p || b.gs !== b.t0 ? 1 : M.ease.inOutSine(M.seg(age, 0, 0.18));     // 빠른 컷 전환
    if (xf < 1) { ctx.save(); ctx.globalAlpha = 1 - xf; drawVis(ctx, p, t); ctx.restore(); }
    ctx.save(); ctx.globalAlpha = xf; drawVis(ctx, b, t); ctx.restore();
    ctx.restore();
    X.badge(ctx, D.series, t);
    X.timer(ctx, t, D.total);
    X.logo(ctx, t, D.channel);
    X.title(ctx, D.title, t);
    const caps = b.caps || (b.cap ? [[0, b.cap]] : []);
    let cur = null, at = 0;
    caps.forEach(([a, s]) => { if (age >= a) { cur = s; at = a; } });
    if (cur) X.caption(ctx, cur, i === 0 && at === 0 && !b.wt ? 1 : age - at, { times: at === 0 ? b.wt : null });
  }
  return { init, frame };
})();
