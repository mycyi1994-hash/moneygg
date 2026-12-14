// 오픈AI 편 대본 v2 (2026-11-11) — 화면 h1 전용 맞춤 그림 조각 (콜드 오픈 · 1장 '기가와트의 약속'). 이름은 모두 nxh1_ 로 시작, eps/_oa_vis_h1.py 에서 씀.
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. 절대 좌표를 받는 조각은 it.x, it.y 를 빼서 씀. cue 시각은 info.at('이름') (조각 시작 기준 초).
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b', LIGHT = '#f3efe6';
  const CH = 'rgba(239,232,216,0.92)';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const chalk = (ctx, w, col) => { ctx.strokeStyle = col || CH; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 9; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const glowGold = (ctx, b) => { ctx.shadowBlur = b == null ? 16 : b; ctx.shadowColor = 'rgba(255,212,130,0.85)'; };
  const txt = (ctx, s, x, y, o) => X.text(ctx, s, x, y, Object.assign({ font: 'hand', size: 40, color: LIGHT }, o || {}));
  const quadPt = (a, c, b, u) => [(1 - u) * (1 - u) * a[0] + 2 * (1 - u) * u * c[0] + u * u * b[0], (1 - u) * (1 - u) * a[1] + 2 * (1 - u) * u * c[1] + u * u * b[1]];
  function plen(ps) { let l = 0; for (let i = 1; i < ps.length; i++) l += Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]); return l; }
  function drawPaths(ctx, paths, p) {                                     // 길이를 따라 p(0~1) 만큼 그림
    let bud = p * paths.reduce((a, ps) => a + plen(ps), 0);
    paths.forEach((ps) => {
      if (bud <= 0 || ps.length < 2) return;
      ctx.beginPath(); ctx.moveTo(ps[0][0], ps[0][1]);
      for (let i = 1; i < ps.length && bud > 0; i++) {
        const [ax, ay] = ps[i - 1], [bx, by] = ps[i], l = Math.hypot(bx - ax, by - ay), u = Math.min(1, bud / l);
        ctx.lineTo(ax + (bx - ax) * u, ay + (by - ay) * u); bud -= l;
      }
      ctx.stroke();
    });
  }
  const merc = (pr) => { const m = (d) => Math.log(Math.tan(Math.PI / 4 + (d * Math.PI) / 360)), R = (pr.kx * 180) / Math.PI; return (lo, la) => [(lo - pr.lon0) * pr.kx, -(m(la) - m(pr.lat0)) * R]; };
  function usRings(P) {                                                    // 미국 본토 윤곽 (geo/world.json)
    const G = X.geo; if (!G || !G.c) return [];
    const us = G.c.find((c) => c.iso === 'USA'), rings = [];
    (us ? us.r : []).forEach((ring) => { if (ring.length < 12) return; const lo = ring.reduce((a, q) => a + q[0], 0) / ring.length, la = ring.reduce((a, q) => a + q[1], 0) / ring.length;
      if (lo > -126 && lo < -65 && la > 24 && la < 50) rings.push(ring.map(([a, b]) => P(a, b))); });
    return rings;
  }
  function mapBase(ctx, rings, p, a, lw) {
    ctx.save(); ctx.globalAlpha *= a;
    ctx.fillStyle = `rgba(30,34,42,${0.55 * p})`; rings.forEach((r) => { ctx.beginPath(); r.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); ctx.fill(); });
    chalk(ctx, lw || 3, 'rgba(239,232,216,0.8)'); drawPaths(ctx, rings.map((r) => r.concat([r[0]])), p);
    ctx.restore();
  }
  function beam(ctx, x, y, f, col, hh, wd) {                               // 빛기둥 + 바닥 빛
    const w2 = wd || 9;
    const g = ctx.createLinearGradient(0, y - hh, 0, y); g.addColorStop(0, `rgba(${col},0)`); g.addColorStop(1, `rgba(${col},${0.6 * f})`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x - w2, y); ctx.lineTo(x + w2, y); ctx.lineTo(x + w2 / 3, y - hh * f); ctx.lineTo(x - w2 / 3, y - hh * f); ctx.closePath(); ctx.fill();
    const gl = ctx.createRadialGradient(x, y, 0, x, y, w2 * 3.4); gl.addColorStop(0, `rgba(255,244,214,${0.95 * f})`); gl.addColorStop(1, `rgba(${col},0)`);
    ctx.fillStyle = gl; ctx.beginPath(); ctx.arc(x, y, w2 * 3.4, 0, TAU); ctx.fill();
  }
  function coolTower(ctx, x, y, w, h, t, steam) {                          // 작은 분필 냉각탑 (바닥 가운데 = x, y)
    if (steam > 0) for (let i = 0; i < 8; i++) {
      const u = (t * 0.09 + i / 8) % 1, sx = x + Math.sin(t * 0.4 + i * 1.7) * w * 0.06 + u * w * 0.35, sy = y - h - u * h * 0.8, r = w * (0.16 + u * 0.4);
      const g = ctx.createRadialGradient(sx, sy, 0, sx, sy, r); g.addColorStop(0, `rgba(226,230,236,${0.2 * steam * Math.sin(u * Math.PI)})`); g.addColorStop(1, 'rgba(226,230,236,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(sx, sy, r, 0, TAU); ctx.fill();
    }
    ctx.beginPath(); ctx.moveTo(x - w / 2, y); ctx.bezierCurveTo(x - w * 0.36, y - h * 0.35, x - w * 0.27, y - h * 0.62, x - w * 0.33, y - h); ctx.lineTo(x + w * 0.33, y - h);
    ctx.bezierCurveTo(x + w * 0.27, y - h * 0.62, x + w * 0.36, y - h * 0.35, x + w / 2, y); ctx.closePath();
    ctx.fillStyle = 'rgba(16,19,25,0.95)'; ctx.fill(); ctx.stroke();
    ctx.save(); ctx.shadowBlur = 0; ctx.lineWidth = Math.max(1, ctx.lineWidth * 0.5); ctx.beginPath(); ctx.ellipse(x, y - h, w * 0.33, w * 0.06, 0, 0, TAU); ctx.stroke();
    [0.3, 0.55, 0.8].forEach((v) => { const hw = v < 0.62 ? M.lerp(w / 2, w * 0.27, v / 0.62) : M.lerp(w * 0.27, w * 0.33, (v - 0.62) / 0.38); ctx.globalAlpha *= 0.4; ctx.beginPath(); ctx.ellipse(x, y - h * v, hw, hw * 0.1, 0, 0, Math.PI); ctx.stroke(); ctx.globalAlpha /= 0.4; });
    ctx.restore();
  }

  function towerLines(ctx, w, h) {                                         // 냉각탑 테두리 선만 (x, y = 0, 0)
    ctx.beginPath(); ctx.moveTo(-w / 2, 0); ctx.bezierCurveTo(-w * 0.36, -h * 0.35, -w * 0.27, -h * 0.62, -w * 0.33, -h); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(w / 2, 0); ctx.bezierCurveTo(w * 0.36, -h * 0.35, w * 0.27, -h * 0.62, w * 0.33, -h); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-w / 2, 0); ctx.lineTo(w / 2, 0); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(0, -h, w * 0.33, w * 0.06, 0, 0, TAU); ctx.stroke();
    ctx.save(); ctx.lineWidth = 1.4; ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(214,226,236,0.3)';
    [0.3, 0.55, 0.8].forEach((v) => { const hw = v < 0.62 ? M.lerp(w / 2, w * 0.27, v / 0.62) : M.lerp(w * 0.27, w * 0.33, (v - 0.62) / 0.38); ctx.beginPath(); ctx.ellipse(0, -h * v, hw, hw * 0.1, 0, 0, Math.PI); ctx.stroke(); });
    [0.6, 0.75, 0.88].forEach((f) => { ctx.beginPath(); ctx.moveTo(f * w / 2, 0); ctx.bezierCurveTo(f * w * 0.36, -h * 0.35, f * w * 0.27, -h * 0.62, f * w * 0.33, -h); ctx.stroke(); });
    ctx.restore();
  }

  // ---------------------------------------------------------------- k1 미국 지도로 내려앉는 금빛 불씨 → 애빌린으로 빨려 들어감
  // proj {lon0, lat0, kx} · home [lon, lat] · draw 지도 그리는 시간 · land 불씨가 닿는 때 · lab · labT 이름 · dive 빨려 들기 시작 · ddur · zmax · cx cy 끌려가는 화면 점(절대)
  D.nxh1_dive = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, P = merc(it.proj), H = P(...it.home), dr = E.inOutSine(seg(age, 0, it.draw || 1.0));
    const td = tt(info, it.dive, 99), u = seg(age, td, td + (it.ddur || 1.0)); if (u >= 1) return;
    const e = E.inCubic(u), zs = Math.pow(it.zmax || 8, e), fade = 1 - seg(u, 0.5, 1);
    const cx = (it.cx == null ? 960 : it.cx) - (it.x || 0), cy = (it.cy == null ? 440 : it.cy) - (it.y || 0), m = E.inOutSine(u);
    ctx.save(); ctx.globalAlpha *= fade;
    ctx.translate(M.lerp(H[0], cx, m), M.lerp(H[1], cy, m)); ctx.scale(zs, zs); ctx.translate(-H[0], -H[1]);
    mapBase(ctx, usRings(P), dr, 1, 3 / zs);
    const tl = tt(info, it.land, 0.9), cu = seg(age, tl - 0.8, tl);
    if (cu > 0 && cu < 1) {                                                    // 하늘에서 내려오는 금빛 불씨 + 꼬리
      const S = [H[0] + 320, H[1] - 620], C = [H[0] + 260, H[1] - 140], ee = E.inQuad ? E.inQuad(cu) : cu * cu, hp = quadPt(S, C, H, ee);
      ctx.save(); ctx.strokeStyle = 'rgba(255,214,130,0.45)'; ctx.lineWidth = 2.5 / zs; ctx.beginPath(); ctx.moveTo(S[0], S[1]);
      for (let q = 1; q <= 24; q++) { const pp = quadPt(S, C, H, (q / 24) * ee); ctx.lineTo(pp[0], pp[1]); } ctx.stroke();
      const g = ctx.createRadialGradient(hp[0], hp[1], 0, hp[0], hp[1], 34); g.addColorStop(0, 'rgba(255,246,220,1)'); g.addColorStop(1, 'rgba(255,214,130,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(hp[0], hp[1], 34, 0, TAU); ctx.fill(); ctx.restore();
    }
    const lf = seg(age, tl, tl + 0.5);
    if (lf > 0) {
      beam(ctx, H[0], H[1], lf * (0.85 + 0.15 * Math.sin(t * 3)), '255,212,130', 150 / Math.sqrt(zs), 9 / Math.sqrt(zs));
      for (let q = 0; q < 3; q++) { const r = seg(age, tl + q * 0.45, tl + q * 0.45 + 1.8); if (r <= 0 || r >= 1) continue;   // 닿은 자리에서 퍼지는 고리
        ctx.strokeStyle = `rgba(255,214,130,${0.7 * (1 - r)})`; ctx.lineWidth = (3 * (1 - r) + 1) / zs; ctx.beginPath(); ctx.ellipse(H[0], H[1], 20 + r * 260, (20 + r * 260) * 0.55, 0, 0, TAU); ctx.stroke(); }
    }
    const la = seg(age, tt(info, it.labT, 99), tt(info, it.labT, 99) + 0.4) * (1 - seg(u, 0, 0.35));
    if (la > 0 && it.lab) { ctx.save(); ctx.globalAlpha *= la; ctx.translate(H[0], H[1]); ctx.scale(1 / zs, 1 / zs); ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(0,0,0,0.95)';
      txt(ctx, it.lab, 230, -110, { size: 52, color: LIGHT, plate: 'rgba(6,7,10,0.8)' }); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxh1_dive = 0.01;

  // ---------------------------------------------------------------- k1·k20 위성 타임랩스와 맞춘 날짜 (영상 s2_all: 34장, 한 장 = 10프레임, 2024.1 → 2026.10)
  // start 영상이 시작하는 cue|초 · rate 영상 재생 배율 · fixed 고정 번호(0 = 2024.1, 33 = 2026.10)
  D.nxh1_ym = (ctx, it, k, age, info) => {
    const a = seg(age, 0, 0.5); if (a <= 0) return;
    let idx = it.fixed;
    if (idx == null) { const ts = tt(info, it.start, 99), fr = Math.floor(Math.max(0, age - ts) * 30 * (it.rate || 1)); idx = Math.max(0, Math.min(33, Math.floor((fr - 4) / 10))); }
    const y = 2024 + Math.floor(idx / 12), m = (idx % 12) + 1, W = 300;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.fillStyle = 'rgba(6,7,10,0.74)'; ctx.beginPath(); ctx.roundRect(-W / 2, -58, W, 132, 18); ctx.fill();
    X.text(ctx, `${y}.${m}`, 0, 14, { font: 'serif', size: 66, color: GOLD, weight: 800 });
    const bw = W - 60, p = idx / 33;
    ctx.fillStyle = 'rgba(239,232,216,0.22)'; ctx.fillRect(-bw / 2, 44, bw, 5);
    ctx.fillStyle = GOLD; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(255,212,130,0.8)'; ctx.fillRect(-bw / 2, 44, bw * p, 5);
    ctx.restore();
  };
  X.SELF.nxh1_ym = 0.01;

  // ---------------------------------------------------------------- k20·k433 위성 사진 위 건물 테두리가 금빛으로 그려지고 안이 빛남. rects [[x0,y0,x1,y1]] 절대 좌표 · step 차례 간격 · fill false 면 테두리만
  D.nxh1_rects = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, st = it.step == null ? 0.1 : it.step, dur = it.dur || 0.6;
    (it.rects || []).forEach(([x0, y0, x1, y1], i) => {
      const p = E.inOutSine(seg(age, i * st, i * st + dur)); if (p <= 0) return;
      const ps = [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]].map(([x, y]) => [x - ox, y - oy]);
      if (it.fill !== false) { const f = seg(age, i * st + dur * 0.7, i * st + dur + 0.5), pul = 0.78 + 0.22 * Math.sin(t * 2.4 + i * 0.9);
        if (f > 0) { ctx.fillStyle = `rgba(255,206,120,${(it.fa || 0.26) * pul * f})`; ctx.fillRect(x0 - ox, y0 - oy, x1 - x0, y1 - y0); } }
      ctx.save(); chalk(ctx, it.lw || 4, it.color || GOLD); glowGold(ctx, 14); drawPaths(ctx, [ps], p); ctx.restore();
    });
  };
  X.SELF.nxh1_rects = 0.01;

  // ---------------------------------------------------------------- k3 크기를 키울수록: 작은 신경망 → 중간 → 큰 신경망이 차례로 켜지고, 클수록 더 밝게 빛남 (바닥은 오른쪽으로 오르는 금빛 점선)
  D.nxh1_grow3 = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 760, H = it.h || 300, step = it.step || 0.5;
    const specs = [[[2, 3, 2], 0.36], [[3, 4, 4, 3], 0.62], [[3, 5, 7, 5, 3], 1.0]];
    const xs = [-W * 0.38, -W * 0.08, W * 0.3];
    const R0 = M.rng(it.seed || 5);
    const lp = E.inOutSine(seg(age, 0, step * 2 + 0.8));                     // 오르는 금빛 바닥선
    if (lp > 0) { ctx.save(); ctx.setLineDash([10, 10]); chalk(ctx, 2.5, 'rgba(232,199,90,0.75)'); drawPaths(ctx, [[[xs[0] - 60, H / 2 + 26], [xs[2] + 170, H / 2 - 34]]], lp); ctx.restore(); }
    specs.forEach(([L, sc], i) => {
      const t0 = i * step, g = E.outCubic(seg(age, t0, t0 + 0.8)); if (g <= 0) return;
      const h = H * sc, w = h * 1.05, cx = xs[i], by = H / 2 - i * 22, cy = by - h / 2;
      const nodes = L.map((n, a) => Array.from({ length: n }, (_, j) => [cx - w / 2 + (w * a) / (L.length - 1), cy - h / 2 + (h * (j + 0.5)) / n + (R0() - 0.5) * 6]));
      const br = 0.45 + 0.55 * sc, col = i === 2 ? '255,214,140' : '239,232,216';
      ctx.save(); ctx.lineCap = 'round';
      for (let a = 0; a < L.length - 1; a++) nodes[a].forEach((p, x1) => nodes[a + 1].forEach((q, x2) => {
        ctx.strokeStyle = `rgba(${col},${0.22 * g * br})`; ctx.lineWidth = 1.3; ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(M.lerp(p[0], q[0], g), M.lerp(p[1], q[1], g)); ctx.stroke();
        if (g >= 1 && (a + x1 + x2) % 2 === 0) { const ph = (t * (0.35 + sc * 0.4) + (x1 * 7 + x2 * 3 + a * 11) * 0.137) % 1;
          ctx.fillStyle = `rgba(255,244,214,${0.85 * br * Math.sin(ph * Math.PI)})`; ctx.beginPath(); ctx.arc(M.lerp(p[0], q[0], ph), M.lerp(p[1], q[1], ph), 2.2 + sc, 0, TAU); ctx.fill(); }
      }));
      nodes.forEach((cl) => cl.forEach((p) => {
        const pul = 0.7 + 0.3 * Math.sin(t * 1.4 + p[0] * 0.02 + p[1] * 0.03), rr = 10 + 12 * sc;
        const gg = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], rr); gg.addColorStop(0, `rgba(${col},${0.6 * g * br * pul})`); gg.addColorStop(1, `rgba(${col},0)`);
        ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(p[0], p[1], rr, 0, TAU); ctx.fill();
        ctx.fillStyle = `rgba(${col},${g})`; ctx.beginPath(); ctx.arc(p[0], p[1], 3 + 2.5 * sc, 0, TAU); ctx.fill();
      }));
      if (i === 2 && g >= 1) { const hg = ctx.createRadialGradient(cx, cy, 0, cx, cy, h * 0.9); hg.addColorStop(0, `rgba(255,214,140,${0.12 + 0.05 * Math.sin(t * 2)})`); hg.addColorStop(1, 'rgba(255,214,140,0)');
        ctx.fillStyle = hg; ctx.beginPath(); ctx.arc(cx, cy, h * 0.9, 0, TAU); ctx.fill(); }
      ctx.restore();
    });
  };
  X.SELF.nxh1_grow3 = 0.01;

  // ---------------------------------------------------------------- k6 '뜻밖에 단순': 서버 선반의 불빛 알갱이들이 한 점으로 모여 깜빡이는 커서 하나가 됨
  // box [x, y, w, h] 절대 · to [x, y] 절대 · n · dur · until(cue|초) 사라짐
  D.nxh1_gather = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, [bx, by, bw, bh] = it.box, n = it.n || 110, R = M.rng(it.seed || 13), dur = it.dur || 1.0;
    const tu = tt(info, it.until, 99), fade = (1 - seg(age, tu, tu + 0.35)) * seg(age, 0, 0.25); if (fade <= 0) return;
    const tx = it.to[0] - ox, ty = it.to[1] - oy;
    ctx.save(); ctx.globalAlpha *= fade;
    for (let i = 0; i < n; i++) {
      const sx = bx + R() * bw - ox, sy = by + R() * bh - oy, d = R() * 0.4, lift = R(), u = E.inOutCubic(seg(age, d, d + dur));
      if (u >= 1) continue;
      const x = M.lerp(sx, tx, u), y = M.lerp(sy, ty, u) - Math.sin(u * Math.PI) * 80 * lift;
      ctx.fillStyle = R() < 0.2 ? `rgba(160,210,232,${0.9 * (1 - u * 0.5)})` : `rgba(255,214,140,${0.9 * (1 - u * 0.5)})`;
      ctx.beginPath(); ctx.arc(x, y, 2.4 + (1 - u) * 1.4, 0, TAU); ctx.fill();
    }
    const cg = seg(age, dur + 0.15, dur + 0.5);
    if (cg > 0) {
      const cs = it.cs || 1, R0 = 80 * cs;
      const g = ctx.createRadialGradient(tx, ty, 0, tx, ty, R0); g.addColorStop(0, `rgba(255,224,160,${0.5 * cg})`); g.addColorStop(1, 'rgba(255,224,160,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(tx, ty, R0, 0, TAU); ctx.fill();
      if (Math.floor(age * 2.2) % 2 === 0) { ctx.fillStyle = GOLD; glowGold(ctx, 18); ctx.fillRect(tx - 3.5 * cs, ty - 26 * cs, 7 * cs, 52 * cs); }
    }
    ctx.restore();
  };
  X.SELF.nxh1_gather = 0.01;

  // ---------------------------------------------------------------- k400 분필 저울: 왼쪽 접시엔 낱말 하나(금빛 쪽지), drop 에 오른쪽 접시로 냉각탑이 떨어져 크게 기욺 · q 에 받침점 위 금빛 물음표
  D.nxh1_tilt = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, bl = it.bl || 420, Hp = it.post || 380, sl = it.str || 150, pr = it.pan || 120;
    const td = tt(info, it.drop, 1), tq = tt(info, it.q, 99);
    const spring = (x) => (x <= 0 ? 0 : 1 - Math.exp(-x * 2.4) * (Math.cos(x * 7) + 0.34 * Math.sin(x * 7)));
    const ang = (it.tilt || 0.33) * spring(age - (td + 0.42));
    const a0 = E.outCubic(seg(age, 0, 0.8));
    ctx.save(); ctx.globalAlpha *= a0; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    chalk(ctx, 6, 'rgba(239,232,216,0.92)'); ctx.shadowBlur = 12;
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, Hp); ctx.moveTo(-140, Hp); ctx.lineTo(140, Hp); ctx.stroke();
    const ends = [-1, 1].map((sd) => [Math.cos(ang) * bl * sd, Math.sin(ang) * bl * sd]);
    ctx.beginPath(); ctx.moveTo(ends[0][0], ends[0][1]); ctx.lineTo(ends[1][0], ends[1][1]); ctx.stroke();
    const pans = ends.map(([ex, ey]) => {
      const py = ey + sl;
      ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(ex, ey); ctx.lineTo(ex - pr * 0.8, py); ctx.moveTo(ex, ey); ctx.lineTo(ex + pr * 0.8, py); ctx.stroke();
      ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(ex, py, pr, pr * 0.22, 0, 0, Math.PI); ctx.stroke(); ctx.beginPath(); ctx.moveTo(ex - pr, py); ctx.lineTo(ex + pr, py); ctx.stroke();
      return [ex, py];
    });
    ctx.shadowBlur = 0;
    { const [px, py] = pans[0], w = 150, h = 62;                                   // 왼쪽: 낱말 하나 (휴대폰에서 고른 금빛 쪽지)
      ctx.save(); ctx.fillStyle = 'rgba(232,199,90,0.16)'; ctx.strokeStyle = GOLD; ctx.lineWidth = 3; glowGold(ctx, 18);
      ctx.beginPath(); ctx.roundRect(px - w / 2, py - h - 4, w, h, 14); ctx.fill(); ctx.stroke(); ctx.shadowBlur = 0;
      X.text(ctx, it.word || '치킨', px, py - h / 2 + 8, { font: 'sans', size: 34, color: GOLD, weight: 700 }); ctx.restore(); }
    { const f = seg(age, td, td + 0.42); if (f > 0) {                              // 오른쪽: 냉각탑이 떨어짐 (원자로 한 기 남짓의 전기)
      const [px, py] = pans[1], ty = M.lerp(py - 560, py - 4, E.inCubic(f));
      ctx.save(); chalk(ctx, 4, 'rgba(214,226,236,0.95)'); coolTower(ctx, px, ty, 170, 230, t, seg(age, td + 0.5, td + 1.5)); ctx.restore();
      if (f >= 1) { const fl = Math.exp(-(age - td - 0.42) * 3.5); if (fl > 0.01) { ctx.save(); ctx.strokeStyle = `rgba(239,232,216,${0.6 * fl})`; ctx.lineWidth = 2;   // 쿵: 접시 아래 먼지 선
        for (let q = -2; q <= 2; q++) { ctx.beginPath(); ctx.moveTo(px + q * 40, py + 18); ctx.lineTo(px + q * 60, py + 18 + 30 * (1 - fl)); ctx.stroke(); } ctx.restore(); } }
    } }
    const lab = (s, x, y, on, col, size) => { if (s && on > 0) { ctx.save(); ctx.globalAlpha *= on; X.text(ctx, s, x, y, { font: 'serif', size, color: col, weight: 800 }); ctx.restore(); } };
    lab(it.la, pans[0][0], pans[0][1] + 92, seg(age, 0.3, 0.8), LIGHT, 54);
    lab(it.lb, pans[1][0], pans[1][1] + 92, seg(age, td + 0.5, td + 1.0), LIGHT, 46);
    const q = E.outBack ? E.outBack(seg(age, tq, tq + 0.5)) : E.outCubic(seg(age, tq, tq + 0.5));
    if (q > 0) { ctx.save(); ctx.translate(0, -150); ctx.scale(q, q); glowGold(ctx, 26); X.text(ctx, '?', 0, 50, { font: 'serif', size: 170, color: GOLD, weight: 800 }); ctx.restore(); }
    ctx.fillStyle = q > 0 ? '#fff4d6' : RED; ctx.beginPath(); ctx.arc(0, 0, 12, 0, TAU); ctx.fill();
    ctx.restore();
  };
  X.SELF.nxh1_tilt = 0.01;

  // ---------------------------------------------------------------- k404 청문회 기록 한 쪽 (인화한 문서처럼): 그늘 · 눌린 색 · 형광펜 hl [[u0,v0,u1,v1,cue]] 이 왼→오로 칠해짐 · pool [u,v] 빛 웅덩이
  D.nxh1_doc = (ctx, it, k, age, info) => {
    const img = X.imgs[it.img]; if (!img) return;
    const w = it.w || 800, h = it.h || (w * img.height) / img.width, a = Math.min(1, age / (it.fin || 0.8));
    ctx.save(); ctx.globalAlpha *= a; ctx.rotate(it.rot || 0);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.75)'; ctx.shadowBlur = 46; ctx.shadowOffsetY = 18; ctx.fillStyle = '#1c1a17'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.restore();
    ctx.filter = it.grade || 'sepia(0.28) brightness(0.8) contrast(1.06)'; ctx.drawImage(img, -w / 2, -h / 2, w, h); ctx.filter = 'none';
    (it.hl || []).forEach(([u0, v0, u1, v1, c]) => {
      const tc = tt(info, c, 99), p = E.inOutSine(seg(age, tc, tc + (it.hdur || 0.7))); if (p <= 0) return;
      const x0 = -w / 2 + u0 * w, y0 = -h / 2 + v0 * h, hh = (v1 - v0) * h;
      ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = it.hc || 'rgba(244,196,70,0.92)';
      ctx.beginPath(); ctx.roundRect(x0 - 4, y0 - hh * 0.22, ((u1 - u0) * w + 8) * p, hh * 1.44, 3); ctx.fill(); ctx.restore();
    });
    (it.ul || []).forEach(([u0, v, u1, c]) => {                                      // 금빛 밑줄
      const tc = tt(info, c, 99), p = E.inOutSine(seg(age, tc, tc + 0.6)); if (p <= 0) return;
      ctx.save(); ctx.strokeStyle = 'rgba(200,150,40,0.95)'; ctx.lineWidth = Math.max(2, h * 0.004); ctx.beginPath(); ctx.moveTo(-w / 2 + u0 * w, -h / 2 + v * h); ctx.lineTo(-w / 2 + (u0 + (u1 - u0) * p) * w, -h / 2 + v * h); ctx.stroke(); ctx.restore();
    });
    if (it.pool) { const [pu, pv] = it.pool, gx = -w / 2 + pu * w, gy = -h / 2 + pv * h, R = Math.max(w, h) * (it.poolR || 0.75);
      const g = ctx.createRadialGradient(gx, gy, 0, gx, gy, R); g.addColorStop(0, 'rgba(14,15,18,0)'); g.addColorStop(0.45, 'rgba(14,15,18,0.18)'); g.addColorStop(1, 'rgba(14,15,18,0.8)');
      ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h); }
    ctx.restore();
  };
  X.SELF.nxh1_doc = 0.01;

  // ---------------------------------------------------------------- k405 서버실 통로(실사) 위에 그리는 것: leds 선반마다 불빛이 줄지어 켜짐 · heat 붉은 열기가 피어오름 · cool 바닥 타일에서 찬 공기(청록)가 오름 · power 천장 선로로 금빛 전기가 흘러 들어옴
  // img · w h · zoom [시작, 끝] · kb · fx fy · vp [u, v] 소실점 (사진 안 0~1)
  D.nxh1_aisle = (ctx, it, k, age, info) => {
    const img = X.imgs[it.img]; if (!img) return;
    const t = info ? info.t : age, w = it.w || 1920, h = it.h || 880, a = Math.min(1, age / (it.fin || 0.8));
    const zz = it.zoom || [1, 1.15], z = M.lerp(zz[0], zz[1], E.inOutSine(seg(age, 0, it.kb || 10)));
    const ir = img.width / img.height, r = w / h; let sw = img.width, sh = img.height; if (ir > r) sw = img.height * r; else sh = img.width / r; sw /= z; sh /= z;
    const fx = it.fx == null ? 0.5 : it.fx, fy = it.fy == null ? 0.5 : it.fy, sx0 = (img.width - sw) * fx, sy0 = (img.height - sh) * fy;
    const U = (u, v) => [((u * img.width - sx0) / sw - 0.5) * w, ((v * img.height - sy0) / sh - 0.5) * h];
    const VP = it.vp || [0.5, 0.553], sc = (w / sw) * img.width / 1920;            // sc: 사진 폭 1920 기준 확대 배율
    const wall = (side, d, hg) => U(M.lerp(side < 0 ? 0.06 : 0.94, VP[0], d), M.lerp(M.lerp(0.82, 0.2, hg), VP[1], d));
    ctx.save(); ctx.globalAlpha *= a; ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    ctx.filter = it.grade || 'saturate(0.6) brightness(0.8) contrast(1.15)'; ctx.drawImage(img, sx0, sy0, sw, sh, -w / 2, -h / 2, w, h); ctx.filter = 'none';
    const DS = [0.17, 0.3, 0.42, 0.52, 0.6, 0.67, 0.73, 0.78, 0.82, 0.855];
    const tl = tt(info, it.leds, 99);
    if (age > tl) [-1, 1].forEach((side) => DS.forEach((d, ci) => {               // 선반마다 줄지어 켜지는 불빛 (가까운 칸부터 소실점 쪽으로)
      const on = seg(age, tl + ci * 0.14, tl + ci * 0.14 + 0.35); if (on <= 0) return;
      const RR = M.rng(100 + ci * 7 + (side > 0 ? 3 : 0));
      for (let r2 = 0; r2 < 7; r2++) {
        if (RR() < 0.25) continue;
        const hg = 0.16 + r2 * 0.095, [x, y] = wall(side, d + 0.03, hg), s = ((1 - d) * 3.2 + 1.2) * sc;
        const fl = 0.45 + 0.55 * Math.max(0, Math.sin(t * (2.2 + ((ci * 3 + r2) % 5) * 0.7) + ci * 1.3 + r2 * 1.7 + side));
        ctx.fillStyle = (r2 + ci) % 5 === 0 ? `rgba(150,214,236,${0.95 * on * fl})` : `rgba(255,206,120,${0.95 * on * fl})`;
        ctx.shadowBlur = 10 * sc; ctx.shadowColor = 'rgba(255,200,120,0.9)';
        ctx.beginPath(); ctx.arc(x, y, s, 0, TAU); ctx.fill();
      }
    }));
    ctx.shadowBlur = 0;
    const th = tt(info, it.heat, 99), hf = seg(age, th, th + 0.9);
    if (hf > 0) [-1, 1].forEach((side) => [0.1, 0.26, 0.4, 0.52, 0.61].forEach((d, ci) => {   // 열기: 선반 앞에 붉은 빛이 번지고, 짧은 아지랑이가 위로 피어오르며 사라짐
      const dep = (1 - d) * sc, inw = -side * 36 * dep, [gx0, gy0] = wall(side, d, 0.5), R = 160 * dep + 26;
      const g = ctx.createRadialGradient(gx0 + inw, gy0, 0, gx0 + inw, gy0, R); g.addColorStop(0, `rgba(226,96,62,${0.24 * hf * (0.85 + 0.15 * Math.sin(t * 2 + ci))})`); g.addColorStop(1, 'rgba(226,96,62,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(gx0 + inw, gy0, R, 0, TAU); ctx.fill();
      for (let j = 0; j < 3; j++) {
        const u = (t * 0.32 + j / 3 + ci * 0.21 + (side > 0 ? 0.5 : 0)) % 1, h0 = 0.3 + u * 0.62, h1 = h0 + 0.17, al = hf * Math.sin(u * Math.PI);
        const [xb, yb] = wall(side, d, h0), [xt, yt] = wall(side, d, h1), off = inw + (j - 1) * 22 * dep;
        ctx.strokeStyle = j === 1 ? `rgba(255,156,100,${0.9 * al})` : `rgba(226,96,70,${0.8 * al})`; ctx.lineWidth = (1.6 + 2.4 * (1 - d)) * sc; ctx.lineCap = 'round';
        ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(230,110,80,0.85)';
        ctx.beginPath(); for (let q = 0; q <= 10; q++) { const f = q / 10, x = M.lerp(xb, xt, f) + off + Math.sin(f * 7 + t * 4 + ci + j * 2) * 8 * dep, y = M.lerp(yb, yt, f); q ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke();
      }
      ctx.shadowBlur = 0;
    }));
    const tc = tt(info, it.cool, 99), cf = seg(age, tc, tc + 0.8);
    if (cf > 0) { const R = M.rng(37);                                              // 찬 공기: 선반 아래쪽 앞에서 청록 알갱이가 올라 선반 안으로 빨려 듦
      ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(127,190,214,0.9)';
      for (let i = 0; i < 110; i++) {
        const side = R() < 0.5 ? -1 : 1, d = 0.08 + R() * 0.62, sp = 0.28 + R() * 0.22, u = (t * sp + R()) % 1, dep = (1 - d) * sc;
        const [xa, ya] = wall(side, d, 0.04 + u * 0.42), x = xa - side * (1 - u) * 70 * dep;
        ctx.fillStyle = `rgba(160,220,240,${0.9 * cf * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(x, ya, (1.4 + 2.4 * (1 - d)) * sc, 0, TAU); ctx.fill();
      }
      ctx.shadowBlur = 0;
      [-1, 1].forEach((side) => [0.3, 0.55].forEach((d, i) => {                    // 선반 쪽으로 휘는 청록 화살표
        const dep = (1 - d) * sc, [x0, y0] = wall(side, d, 0.12), bob = ((t * 0.7 + i * 0.4) % 1), x = x0 - side * 60 * dep, y = y0 - bob * 40 * dep, s = 26 * dep;
        ctx.save(); ctx.strokeStyle = `rgba(160,220,240,${0.9 * cf * Math.sin(bob * Math.PI)})`; ctx.lineWidth = Math.max(2, 4.5 * dep); ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(127,179,200,0.9)'; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(x - s, y + s * 0.5); ctx.lineTo(x, y - s * 0.4); ctx.lineTo(x + s, y + s * 0.5); ctx.stroke(); ctx.restore();
      }));
    }
    const tp = tt(info, it.power, 99), pf = seg(age, tp, tp + 0.6);
    if (pf > 0) {                                                                   // 전기: 통로 천장 양쪽 모서리(선로)를 따라 금빛이 안쪽으로 흘러 들어감
      [[0.47, 0.5, 0.33, 0.31], [0.53, 0.5, 0.67, 0.31]].forEach(([ua, va, ub, vb]) => {
        const A = U(ua, va), B = U(ub, vb);
        ctx.save(); const lg = ctx.createLinearGradient(B[0], B[1], A[0], A[1]); lg.addColorStop(0, `rgba(232,199,90,${0.7 * pf})`); lg.addColorStop(1, 'rgba(232,199,90,0.05)');
        ctx.strokeStyle = lg; ctx.lineWidth = 2.5 * sc; glowGold(ctx, 12); ctx.beginPath(); ctx.moveTo(B[0], B[1]); ctx.lineTo(A[0], A[1]); ctx.stroke();
        ctx.shadowBlur = 0; for (let q = 0; q < 18; q++) { const u = (t * 0.45 + q / 18) % 1, e = 1 - Math.pow(1 - u, 2), x = M.lerp(B[0], A[0], e), y = M.lerp(B[1], A[1], e);
          ctx.fillStyle = `rgba(255,232,170,${pf * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(x, y, (1.2 + 4.5 * (1 - e)) * sc, 0, TAU); ctx.fill(); }
        ctx.restore();
      });
    }
    const fe = it.feather == null ? 0.06 : it.feather, bd = '14,15,18';
    [[[-w / 2, 0, -w / 2 + w * fe, 0], [-w / 2, -h / 2, w * fe, h]], [[w / 2, 0, w / 2 - w * fe, 0], [w / 2 - w * fe, -h / 2, w * fe, h]],
     [[0, -h / 2, 0, -h / 2 + h * fe], [-w / 2, -h / 2, w, h * fe]], [[0, h / 2, 0, h / 2 - h * fe], [-w / 2, h / 2 - h * fe, w, h * fe]]].forEach(([g4, rc]) => {
      const g = ctx.createLinearGradient(...g4); g.addColorStop(0, `rgba(${bd},1)`); g.addColorStop(1, `rgba(${bd},0)`); ctx.fillStyle = g; ctx.fillRect(...rc);
    });
    ctx.restore();
  };
  X.SELF.nxh1_aisle = 0.01;

  // ---------------------------------------------------------------- k25·k305 분필 미국 지도 + 빛기둥 (조각 위치 = 투영 (lon0, lat0))
  // proj · draw · home [lon, lat] + homeT · sites [[lon, lat, cue]] 애빌린에서 불씨가 날아가 청록 빛기둥 · pins [[lon, lat, cue, 'r,g,b', lx, ly]] 빛기둥 + 이름표(절대 lx, ly)로 가는 가는 선 · lineOut 선이 사라지는 초 · dim
  D.nxh1_map = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, P = merc(it.proj), ox = it.x || 0, oy = it.y || 0;
    const p = E.inOutSine(seg(age, 0, it.draw || 1.2)), td = tt(info, it.dim, 99), dim = 1 - 0.5 * seg(age, td, td + 0.8);
    mapBase(ctx, usRings(P), p, dim, 2.6);
    ctx.save();
    const H = P(...(it.home || [-99.73, 32.45])), th = tt(info, it.homeT, 0.4), hf = seg(age, th, th + 0.6), pul = 0.82 + 0.18 * Math.sin(t * 3);
    if (hf > 0) beam(ctx, H[0], H[1], hf * pul, '255,212,130', it.homeH || 150, 10);
    (it.sites || []).forEach(([lo, la, c], i) => {
      const tc = tt(info, c, 99) + i * (it.sstep || 0.25), u = seg(age, tc, tc + 0.7), S = P(lo, la); if (u <= 0) return;
      const C = [(H[0] + S[0]) / 2, Math.min(H[1], S[1]) - 70 - Math.hypot(S[0] - H[0], S[1] - H[1]) * 0.3];
      if (u < 1) { const e = E.inOutSine(u), pt = quadPt(H, C, S, e);
        ctx.strokeStyle = 'rgba(255,214,130,0.5)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(H[0], H[1]); for (let q = 1; q <= 20; q++) { const pp = quadPt(H, C, S, (q / 20) * e); ctx.lineTo(pp[0], pp[1]); } ctx.stroke();
        const g = ctx.createRadialGradient(pt[0], pt[1], 0, pt[0], pt[1], 24); g.addColorStop(0, 'rgba(255,246,220,1)'); g.addColorStop(1, 'rgba(255,214,130,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(pt[0], pt[1], 24, 0, TAU); ctx.fill(); }
      else { ctx.strokeStyle = `rgba(255,214,130,${0.22 * dim})`; ctx.lineWidth = 1.5; ctx.setLineDash([6, 8]); ctx.beginPath(); ctx.moveTo(H[0], H[1]); ctx.quadraticCurveTo(C[0], C[1], S[0], S[1]); ctx.stroke(); ctx.setLineDash([]); }
      const f = seg(age, tc + 0.6, tc + 1.1); if (f > 0) beam(ctx, S[0], S[1], f * (0.85 + 0.15 * Math.sin(t * 3 + i)) * dim, '169,205,226', 95, 7);
    });
    const lo2 = it.lineOut == null ? 99 : it.lineOut, lfade = 1 - seg(age, lo2, lo2 + 0.4);
    (it.pins || []).forEach(([lo, la, c, col, lx, ly], i) => {
      const tc = tt(info, c, 99), S = P(lo, la), f = seg(age, tc, tc + 0.6); if (f <= 0) return;
      const drop = E.outCubic(f);
      for (let q = 0; q < 2; q++) { const r = seg(age, tc + q * 0.4, tc + q * 0.4 + 1.4); if (r <= 0 || r >= 1) continue;   // 꽂힐 때 퍼지는 고리
        ctx.strokeStyle = `rgba(${col},${0.7 * (1 - r)})`; ctx.lineWidth = 2.5 * (1 - r) + 0.8; ctx.beginPath(); ctx.ellipse(S[0], S[1], 12 + r * 120, (12 + r * 120) * 0.55, 0, 0, TAU); ctx.stroke(); }
      beam(ctx, S[0], S[1], drop * (0.85 + 0.15 * Math.sin(t * 3 + i * 1.3)), col, it.pinH || 150, 10);
      if (lx != null && lfade > 0) {                                               // 이름표로 가는 가는 선
        const dp = E.inOutSine(seg(age, tc + 0.2, tc + 0.8)), A = [S[0], S[1] - 6], B = [lx - ox, ly - oy], Cc = [M.lerp(A[0], B[0], 0.65), Math.min(A[1], B[1])];
        if (dp > 0) {
          ctx.save(); ctx.globalAlpha *= lfade; ctx.strokeStyle = `rgba(${col},0.8)`; ctx.lineWidth = 2.2; ctx.setLineDash([2, 7]); ctx.lineCap = 'round';
          ctx.beginPath(); ctx.moveTo(A[0], A[1]); for (let q = 1; q <= 24; q++) { const pp = quadPt(A, Cc, B, (q / 24) * dp); ctx.lineTo(pp[0], pp[1]); } ctx.stroke(); ctx.setLineDash([]);
          if (dp >= 1) { ctx.fillStyle = `rgba(${col},0.95)`; ctx.beginPath(); ctx.arc(B[0], B[1], 5, 0, TAU); ctx.fill(); }
          ctx.restore();
        }
      }
    });
    ctx.restore();
  };
  X.SELF.nxh1_map = 0.01;

  // ---------------------------------------------------------------- k401 같은 계산: 여러 빛기둥 꼭대기에서 빛줄기가 휘어 한 점(to)으로 모이고, 모인 곳이 빛나는 핵이 됨. src [[x, y, 'r,g,b']] 절대 · to [x, y] 절대
  D.nxh1_conv = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, T = [it.to[0] - ox, it.to[1] - oy], dur = it.dur || 1.6, st = it.step == null ? 0.18 : it.step;
    (it.src || []).forEach(([sx, sy, col], i) => {
      const S = [sx - ox, sy - oy], C = [M.lerp(S[0], T[0], 0.35), Math.min(S[1], T[1]) - 150 - i * 26], d0 = i * st, u = E.inOutSine(seg(age, d0, d0 + dur)); if (u <= 0) return;
      const cl = col || '255,214,130';
      ctx.save(); ctx.strokeStyle = `rgba(${cl},0.6)`; ctx.lineWidth = 3; ctx.shadowBlur = 16; ctx.shadowColor = `rgba(${cl},0.9)`; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(S[0], S[1]); for (let q = 1; q <= 40; q++) { const pp = quadPt(S, C, T, (q / 40) * u); ctx.lineTo(pp[0], pp[1]); } ctx.stroke();
      ctx.shadowBlur = 0;
      for (let q = 0; q < 9; q++) { const v = ((t * 0.42 + q / 9 + i * 0.07) % 1) * u, pp = quadPt(S, C, T, v);
        ctx.fillStyle = `rgba(255,244,214,${0.95 * Math.sin((v / Math.max(u, 1e-3)) * Math.PI)})`; ctx.beginPath(); ctx.arc(pp[0], pp[1], 3.4, 0, TAU); ctx.fill(); }
      if (u < 1) { const hp = quadPt(S, C, T, u), g = ctx.createRadialGradient(hp[0], hp[1], 0, hp[0], hp[1], 26); g.addColorStop(0, 'rgba(255,246,220,1)'); g.addColorStop(1, `rgba(${cl},0)`);
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(hp[0], hp[1], 26, 0, TAU); ctx.fill(); }
      ctx.restore();
    });
    const n = (it.src || []).length, g = seg(age, (n - 1) * st + dur - 0.2, (n - 1) * st + dur + 0.8);
    if (g > 0) { const pul = 0.85 + 0.15 * Math.sin(t * 2.6), R = (it.r || 90) * (0.6 + 0.4 * g);
      const gg = ctx.createRadialGradient(T[0], T[1], 0, T[0], T[1], R * 2.4); gg.addColorStop(0, `rgba(255,240,200,${0.85 * g * pul})`); gg.addColorStop(0.3, `rgba(232,199,90,${0.35 * g})`); gg.addColorStop(1, 'rgba(232,199,90,0)');
      ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(T[0], T[1], R * 2.4, 0, TAU); ctx.fill();
      ctx.save(); ctx.translate(T[0], T[1]); for (let q = 0; q < 2; q++) { ctx.save(); ctx.rotate(t * (0.2 + q * 0.13) * (q ? -1 : 1)); ctx.scale(1, 0.34 + q * 0.16);
        ctx.strokeStyle = `rgba(232,199,90,${0.45 * g})`; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.arc(0, 0, R * (1.1 + q * 0.3), 0, TAU); ctx.stroke(); ctx.restore(); }
      ctx.fillStyle = `rgba(255,246,222,${0.95 * g})`; ctx.beginPath(); ctx.arc(0, 0, R * 0.2, 0, TAU); ctx.fill(); ctx.restore(); }
  };
  X.SELF.nxh1_conv = 0.01;

  // ---------------------------------------------------------------- k433 위에서 내려와 흔들리는 가격표 (조각 위치 = 매다는 점). lines [[글, 크기, 색, 글꼴]] · len 줄 길이 · w h
  D.nxh1_tag = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, L = it.len || 150, W = it.w || 470, Hh = it.h || 250, d = E.outCubic(seg(age, 0, 0.7));
    if (d <= 0) return;
    const sw = (it.swing || 0.22) * Math.exp(-age * 1.5) * Math.cos(age * 4.0 + 0.6) + 0.015 * Math.sin(t * 1.3);
    ctx.save(); ctx.globalAlpha *= Math.min(1, age / 0.3); ctx.rotate(sw);
    const y0 = -L * (1 - d);                                                         // 줄이 위에서 내려옴
    ctx.strokeStyle = 'rgba(239,232,216,0.8)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(0, Math.min(0, y0) - 400); ctx.lineTo(0, y0 + L); ctx.stroke();
    ctx.translate(0, y0 + L);
    const n = 46, body = new Path2D();                                              // 꼭지가 깎인 가격표 모양
    body.moveTo(-n, 0); body.lineTo(n, 0); body.lineTo(W / 2, n); body.lineTo(W / 2, Hh); body.lineTo(-W / 2, Hh); body.lineTo(-W / 2, n); body.closePath();
    ctx.fillStyle = 'rgba(14,16,22,0.94)'; ctx.fill(body);
    ctx.strokeStyle = GOLD; ctx.lineWidth = 4; glowGold(ctx, 18); ctx.stroke(body); ctx.shadowBlur = 0;
    ctx.strokeStyle = 'rgba(239,232,216,0.85)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, 22, 9, 0, TAU); ctx.stroke();
    let y = n + 18; (it.lines || []).forEach(([s, size, col, font]) => { y += size * 0.95; X.text(ctx, s, 0, y, { font: font || 'serif', size, color: col || LIGHT, weight: font === 'hand' ? undefined : 800 }); y += size * 0.32; });
    ctx.restore();
  };
  X.SELF.nxh1_tag = 0.01;

  // ---------------------------------------------------------------- k402 '클수록 똑똑해진다' 글자가 작아지며 위로 물러나고, 아래 시간 띠가 2026 → 2012 로 감김 (끝에 2012 금빛)
  // s 글 · from to 연도 · at(cue|초) · dur · sp 1년 간격(px) · ry 띠 높이(상대)
  D.nxh1_rewind = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, y0 = it.from || 2026, y1 = it.to || 2012, sp = it.sp || 170, ry = it.ry == null ? 170 : it.ry;
    const ta = tt(info, it.at, 0.3), dur = it.dur || 2.6, u = E.inOutCubic(seg(age, ta, ta + dur)), cur = M.lerp(y0, y1, u), a = seg(age, 0, 0.6);
    const vel = Math.abs(y1 - y0) * (E.inOutCubic(seg(age + 0.03, ta, ta + dur)) - E.inOutCubic(seg(age - 0.03, ta, ta + dur))) / 0.06;
    const ws = M.lerp(1, it.ws || 0.58, E.inOutSine(seg(age, ta, ta + dur))), wy = M.lerp(it.wy0 == null ? -40 : it.wy0, it.wy1 == null ? -150 : it.wy1, E.inOutSine(seg(age, ta, ta + dur)));
    ctx.save(); ctx.globalAlpha *= a;
    ctx.save(); ctx.translate(0, wy); ctx.scale(ws, ws); ctx.shadowBlur = 20; ctx.shadowColor = 'rgba(255,230,180,0.35)';
    X.text(ctx, it.s || '', 0, 0, { font: 'serif', size: it.size || 110, color: LIGHT, weight: 800 }); ctx.restore();
    const HW = 880, fadeX = (x) => Math.max(0, 1 - Math.pow(Math.abs(x) / HW, 2.2));
    ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 2;
    for (let x = -HW; x < HW; x += 40) { [ry - 46, ry + 46].forEach((yy) => { ctx.globalAlpha = a * 0.7 * fadeX(x); ctx.beginPath(); ctx.moveTo(x, yy); ctx.lineTo(x + 40, yy); ctx.stroke(); }); }
    ctx.globalAlpha = a;
    const lo = Math.min(y0, y1) - 6, hi = Math.max(y0, y1), blur = Math.min(5, vel * 0.25);
    for (let Y = lo; Y <= hi; Y++) {
      for (let g = 0; g <= Math.ceil(blur); g++) {                                   // 빨리 감길 때 잔상
        const x = (Y - cur) * sp - g * vel * 0.012 * sp, fa = fadeX(x) * (g ? 0.22 / (g + 0.5) : 1); if (fa <= 0.01) continue;
        const end = Y === y1 ? seg(age, ta + dur - 0.2, ta + dur + 0.4) : 0, col = end > 0 ? GOLD : LIGHT;
        ctx.globalAlpha = a * fa * (Y === y1 ? 1 : 0.75);
        ctx.strokeStyle = col; ctx.lineWidth = Y % 5 === 0 ? 3 : 2; ctx.beginPath(); ctx.moveTo(x, ry - 46); ctx.lineTo(x, ry - (Y % 5 === 0 ? 20 : 30)); ctx.stroke();
        X.text(ctx, String(Y), x, ry + 16, { font: 'serif', size: Y === y1 ? M.lerp(44, 64, end) : 44, color: col, weight: 800 });
        for (let q = 1; q < 4; q++) { const xm = x + (q * sp) / 4; ctx.globalAlpha = a * fadeX(xm) * 0.4; ctx.lineWidth = 1.2; ctx.strokeStyle = LIGHT; ctx.beginPath(); ctx.moveTo(xm, ry - 46); ctx.lineTo(xm, ry - 36); ctx.stroke(); }
      }
    }
    ctx.globalAlpha = a;
    const e = seg(age, ta + dur - 0.2, ta + dur + 0.5);                              // 가운데 표시 + 끝에 금빛
    ctx.fillStyle = GOLD; glowGold(ctx, 16); ctx.beginPath(); ctx.moveTo(-16, ry - 92); ctx.lineTo(16, ry - 92); ctx.lineTo(0, ry - 66); ctx.closePath(); ctx.fill();
    if (e > 0) { const g = ctx.createRadialGradient(0, ry, 0, 0, ry, 190); g.addColorStop(0, `rgba(255,224,160,${0.32 * e * (0.85 + 0.15 * Math.sin(t * 2.4))})`); g.addColorStop(1, 'rgba(255,224,160,0)');
      ctx.shadowBlur = 0; ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, ry, 190, 0, TAU); ctx.fill(); }
    ctx.restore();
  };
  X.SELF.nxh1_rewind = 0.01;
  // ---------------------------------------------------------------- k20 분필 냉각탑 (아래에서 위로 그려지고 김은 낮게) — (x, y) = 바닥 가운데
  D.nxh1_tower = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 300, h = it.h || 420, p = E.inOutSine(seg(age, 0, it.draw || 1.2)), st = (it.sa || 0.7) * seg(age, it.draw || 1.2, (it.draw || 1.2) + 1.2);
    ctx.save();
    const gb = ctx.createRadialGradient(0, 0, 0, 0, 0, w); gb.addColorStop(0, `rgba(255,210,140,${0.22 * p})`); gb.addColorStop(1, 'rgba(255,210,140,0)');
    ctx.fillStyle = gb; ctx.fillRect(-w, -w * 0.4, w * 2, w * 0.7);
    const fa = seg(age, 0, 0.6);                                                    // 몸통 그늘은 한 번에 옅게 → 테두리만 아래에서 위로 그려짐
    ctx.save(); ctx.globalAlpha *= 0.85 * fa; ctx.strokeStyle = 'rgba(0,0,0,0)'; coolTower(ctx, 0, 0, w, h, t, 0); ctx.restore();
    if (st > 0) { ctx.save(); ctx.strokeStyle = 'rgba(0,0,0,0)'; ctx.globalAlpha *= 0.999; coolTower(ctx, 0, 0, w, h, t, st); ctx.restore(); }
    ctx.save(); ctx.beginPath(); ctx.rect(-w, -h * p - 4, w * 2, h * p + 10); ctx.clip();
    chalk(ctx, 4.5, 'rgba(214,226,236,0.95)'); ctx.shadowColor = 'rgba(200,220,236,0.5)'; ctx.shadowBlur = 14; ctx.fillStyle = 'rgba(0,0,0,0)';
    towerLines(ctx, w, h);
    ctx.restore(); ctx.restore();
  };
  X.SELF.nxh1_tower = 0.01;
})();
