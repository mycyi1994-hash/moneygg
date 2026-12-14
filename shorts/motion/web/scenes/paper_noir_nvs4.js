// 엔비디아 편 쇼츠 4 (nv_s4 '엔비디아 라벨을 떼고 SANDKYAN') 전용 맞춤 그림 조각 — 이름은 반드시 nxnvs4_ 로 시작. 세로 1080×1920, 화면 절대 좌표.
// ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초). 본편 조각(nxnvd_… 등)은 고치지 않고 이름 그대로 부름.
//   nxnvs4_crowd  이름 없는 회색 칩(다른 회사) 둘레로 사람 점(개발자·고객)이 사방에서 모여 겹겹이 무리가 커짐 (at · dur · n) · 왼쪽 위에 흐린 금빛 칩 하나(엔비디아)는 점이 떠남
//   nxnvs4_crown  왕관을 쓴 분필 칩: 처음엔 금빛으로 빛나다 q 에 왕관이 기울며 흐려지고 둘레에 작은 칩 빛들이 다가옴 (판정 없이 '?')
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
  const hash = (i, s = 1) => { const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };
  function chip(ctx, x, y, w, col, fill) {                                      // 분필 칩 (가운데 x, y)
    ctx.save(); ctx.translate(x, y); ctx.fillStyle = fill || 'rgba(16,18,24,0.95)'; ctx.fillRect(-w / 2, -w / 2, w, w);
    chalk(ctx, 3, col); ctx.strokeRect(-w / 2, -w / 2, w, w); ctx.strokeRect(-w * 0.28, -w * 0.28, w * 0.56, w * 0.56);
    const n = 6; for (let i = 0; i < n; i++) { const u = -w / 2 + (i + 0.5) * w / n;
      ctx.beginPath(); ctx.moveTo(u, -w / 2); ctx.lineTo(u, -w / 2 - 12); ctx.moveTo(u, w / 2); ctx.lineTo(u, w / 2 + 12);
      ctx.moveTo(-w / 2, u); ctx.lineTo(-w / 2 - 12, u); ctx.moveTo(w / 2, u); ctx.lineTo(w / 2 + 12, u); ctx.stroke(); }
    ctx.restore();
  }

  // ---------------------------------------------------------------- 무리가 커지는 다른 칩: it: n 점 수 · at(cue|초) · dur · cw 칩 크기 · R 무리 반지름 · nv [x, y] 엔비디아 칩 자리(조각 기준)
  D.nxnvs4_crowd = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 240, ta = tt(info, it.at, 0.3), dur = it.dur || 2.6, cw = it.cw || 130, R = it.R || 300;
    const ap = E.outCubic(seg(age, 0, 0.6)), nv = it.nv || [-330, -150];
    ctx.save(); ctx.globalAlpha *= ap;
    // 엔비디아 칩 (흐린 금빛, 점이 떠남)
    const fade = seg(age, ta, ta + dur);
    glow(ctx, nv[0], nv[1], 120, '255,212,130', 0.18 * (1 - 0.6 * fade));
    ctx.save(); ctx.globalAlpha *= 1 - 0.45 * fade; chip(ctx, nv[0], nv[1], cw * 0.7, `rgba(232,199,90,0.9)`); ctx.restore();
    // 다른 칩 (회색, 이름 없음)
    glow(ctx, 0, 0, R * 0.9, '200,210,220', 0.12 * fade);
    chip(ctx, 0, 0, cw, 'rgba(200,206,214,0.9)');
    ctx.shadowBlur = 0;
    for (let i = 0; i < n; i++) {
      const st = ta + hash(i, 3) * dur * 0.8, u = E.inOutCubic(seg(age, st, st + 1.0)); if (u <= 0) continue;
      const fromNv = hash(i, 9) < 0.3, a0 = hash(i, 1) * TAU, r0 = 700;
      const sx = fromNv ? nv[0] + Math.cos(a0) * 40 : Math.cos(a0) * r0, sy = fromNv ? nv[1] + Math.sin(a0) * 40 : Math.sin(a0) * r0 * 0.8;
      const ring = cw * 0.75 + Math.sqrt(hash(i, 2)) * (R - cw * 0.75), a1 = hash(i, 5) * TAU + t * 0.08 * (hash(i, 6) - 0.5);
      const ex = Math.cos(a1) * ring, ey = Math.sin(a1) * ring * 0.8;
      const x = sx + (ex - sx) * u, y = sy + (ey - sy) * u, tw = 0.7 + 0.3 * Math.sin(t * 2 + i);
      ctx.fillStyle = `rgba(239,232,216,${0.85 * tw * Math.min(1, u * 3)})`; ctx.beginPath(); ctx.arc(x, y, 3.4, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxnvs4_crowd = 0.01;

  // ---------------------------------------------------------------- 왕관 칩: it: cw 칩 크기 · q(cue|초) 왕관이 기울며 흐려지고 둘레 빛들이 다가옴 · n 둘레 빛 수
  D.nxnvs4_crown = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, cw = it.cw || 200, tq = tt(info, it.q, 99), n = it.n || 7;
    const ap = E.outCubic(seg(age, 0, 0.8)), qp = E.inOutSine(seg(age, tq, tq + 1.4)), pul = 0.85 + 0.15 * Math.sin(t * 2);
    ctx.save(); ctx.globalAlpha *= ap;
    glow(ctx, 0, 0, cw * 1.6, '255,212,130', 0.25 * pul * (1 - 0.5 * qp));
    chip(ctx, 0, 0, cw, `rgba(232,199,90,${0.95 - 0.35 * qp})`);
    // 왕관
    ctx.save(); ctx.translate(0, -cw * 0.5 - 30); ctx.rotate(-0.22 * qp); ctx.translate(18 * qp, -6 * qp);
    const w = cw * 0.62, h = cw * 0.32;
    chalk(ctx, 4.5, `rgba(232,199,90,${0.95 - 0.4 * qp})`); ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(255,212,130,0.9)';
    ctx.beginPath(); ctx.moveTo(-w / 2, 0); ctx.lineTo(-w / 2, -h); ctx.lineTo(-w / 4, -h * 0.45); ctx.lineTo(0, -h * 1.15); ctx.lineTo(w / 4, -h * 0.45); ctx.lineTo(w / 2, -h); ctx.lineTo(w / 2, 0); ctx.closePath(); ctx.stroke();
    ctx.restore();
    // 둘레에서 다가오는 다른 칩 빛
    if (qp > 0) for (let i = 0; i < n; i++) {
      const a = (i / n) * TAU + 0.4, r = M.lerp(cw * 2.6, cw * 1.45, qp), x = Math.cos(a) * r, y = Math.sin(a) * r * 0.75;
      glow(ctx, x, y, 34, i % 2 ? '200,214,232' : '255,212,130', 0.55 * qp * (0.8 + 0.2 * Math.sin(t * 3 + i)));
      ctx.save(); ctx.globalAlpha *= qp * 0.8; chalk(ctx, 2, 'rgba(239,232,216,0.7)'); ctx.strokeRect(x - 14, y - 14, 28, 28); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnvs4_crown = 0.01;
})();
