// 엔비디아 편 쇼츠 1 (nv_s1 '우라늄 공장 터의 집세 보증인') 전용 맞춤 그림 조각 — 이름은 반드시 nxnvs1_ 로 시작. 세로 1080×1920, 화면 절대 좌표.
// ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초). 본편 조각(nxnva_… 등)은 고치지 않고 이름 그대로 부름.
//   nxnvs1_gw   같은 터의 두 캠퍼스: 왼쪽(처음 확보한 몫)은 금빛 선반으로 차 있고, opt 에 오른쪽 점선 캠퍼스(더 확보할 수 있는 몫)가 그려지며 금빛으로 빛남
//   nxnvs1_seal 보증 도장: at 에 위에서 내려와 '보증' 원 도장이 찍히고 둘레가 천천히 빛남 (번쩍임 없음)
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', CH = 'rgba(239,232,216,0.92)';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
  const chalk = (ctx, w, col) => { ctx.strokeStyle = col || CH; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 9; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const glowGold = (ctx, b) => { ctx.shadowBlur = b == null ? 16 : b; ctx.shadowColor = 'rgba(255,212,130,0.85)'; };
  const glow = (ctx, x, y, r, rgb, a) => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const plen = (ps) => { let l = 0; for (let i = 1; i < ps.length; i++) l += Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]); return l; };
  function drawPaths(ctx, paths, p) {
    if (p <= 0) return;
    let bud = p * paths.reduce((a, ps) => a + plen(ps), 0);
    paths.forEach((ps) => {
      if (bud <= 0 || ps.length < 2) return;
      ctx.beginPath(); ctx.moveTo(ps[0][0], ps[0][1]);
      for (let i = 1; i < ps.length && bud > 0; i++) {
        const [ax, ay] = ps[i - 1], [bx, by] = ps[i], l = Math.hypot(bx - ax, by - ay) || 1e-6, u = Math.min(1, bud / l);
        ctx.lineTo(ax + (bx - ax) * u, ay + (by - ay) * u); bud -= l;
      }
      ctx.stroke();
    });
  }
  const box = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y]];

  // ---------------------------------------------------------------- 같은 터의 두 캠퍼스 (원근 없는 위에서 본 판)
  // it: w h 캠퍼스 하나 크기 · gap 사이 · rows cols 선반 칸 · opt(cue|초) 오른쪽 점선 캠퍼스 · (0,0) = 두 캠퍼스 가운데
  D.nxnvs1_gw = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 380, H = it.h || 300, gap = it.gap || 70, R = it.rows || 5, C = it.cols || 6;
    const to = tt(info, it.opt, 2.0), pa = E.inOutSine(seg(age, 0, 1.0)), po = E.inOutSine(seg(age, to, to + 1.2)), go = seg(age, to + 0.8, to + 1.6);
    const L = -gap / 2 - W, Rx = gap / 2, y0 = -H / 2;
    const racks = (x0, a, gold) => {
      for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
        const f = seg(a, (r * C + c) / (R * C) * 0.7, (r * C + c) / (R * C) * 0.7 + 0.3); if (f <= 0) continue;
        const x = x0 + 26 + c * ((W - 52) / C), y = y0 + 30 + r * ((H - 60) / R), w = (W - 52) / C - 12, h = (H - 60) / R - 14;
        ctx.fillStyle = gold ? `rgba(232,199,90,${0.55 * f * (0.85 + 0.15 * Math.sin(t * 2 + r + c))})` : `rgba(239,232,216,${0.18 * f})`;
        ctx.fillRect(x, y, w, h);
      }
    };
    ctx.save();
    // 왼쪽: 처음 확보한 캠퍼스 (금빛)
    glow(ctx, L + W / 2, 0, W * 0.8, '255,212,130', 0.18 * pa);
    ctx.save(); ctx.fillStyle = `rgba(16,18,24,${0.9 * pa})`; ctx.fillRect(L, y0, W, H); chalk(ctx, 4, GOLD); glowGold(ctx, 14); drawPaths(ctx, [box(L, y0, W, H)], pa); ctx.restore();
    ctx.save(); racks(L, seg(age, 0.4, 1.6), true); ctx.restore();
    // 오른쪽: 더 확보할 수 있는 몫 (점선 → 금빛)
    if (po > 0) {
      ctx.save(); ctx.setLineDash([16, 12]); ctx.lineDashOffset = -t * 20;
      chalk(ctx, 4, go > 0 ? `rgba(232,199,90,${0.55 + 0.4 * go})` : CH); if (go > 0) glowGold(ctx, 12 * go);
      drawPaths(ctx, [box(Rx, y0, W, H)], po); ctx.restore();
      ctx.save(); racks(Rx, go, false); ctx.restore();
      if (go > 0) glow(ctx, Rx + W / 2, 0, W * 0.7, '255,212,130', 0.12 * go * (0.85 + 0.15 * Math.sin(t * 2.2)));
      // 두 캠퍼스를 잇는 금빛 화살
      const ar = E.inOutSine(seg(age, to + 0.3, to + 1.1));
      if (ar > 0) { ctx.save(); chalk(ctx, 4, GOLD); glowGold(ctx, 10); const xa = L + W + 8, xb = Rx - 8;
        drawPaths(ctx, [[[xa, 0], [xa + (xb - xa) * ar, 0]]], 1);
        if (ar > 0.95) { ctx.beginPath(); ctx.moveTo(xb, 0); ctx.lineTo(xb - 16, -12); ctx.moveTo(xb, 0); ctx.lineTo(xb - 16, 12); ctx.stroke(); }
        ctx.restore(); }
    }
    ctx.restore();
  };
  X.SELF.nxnvs1_gw = 0.01;

  // ---------------------------------------------------------------- 보증 도장 (원 + 글): at 에 위에서 내려와 찍힘 · s 글 · r 반지름
  D.nxnvs1_seal = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.at, 0.3), r = it.r || 110, u = E.outCubic(seg(age, ta, ta + 0.45)); if (u <= 0) return;
    const pul = 0.85 + 0.15 * Math.sin(t * 2);
    ctx.save(); ctx.translate(0, -(1 - u) * 120); ctx.rotate(it.rot == null ? -0.12 : it.rot); ctx.globalAlpha *= seg(u, 0, 0.4);
    glow(ctx, 0, 0, r * 1.6, '255,212,130', 0.16 * pul * u);
    chalk(ctx, 6, `rgba(232,199,90,${0.9 * pul})`); glowGold(ctx, 14);
    ctx.beginPath(); ctx.arc(0, 0, r, 0, TAU); ctx.stroke(); ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(0, 0, r - 14, 0, TAU); ctx.stroke();
    ctx.shadowBlur = 0; X.text(ctx, it.s || '보증', 0, 22, { font: 'serif', size: it.size || 64, color: GOLD, weight: 800 });
    ctx.restore();
  };
  X.SELF.nxnvs1_seal = 0.01;
})();
