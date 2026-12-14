// 오픈AI 편 어두운 판 — 구간 g1 전용 맞춤 그림 조각 (이름은 반드시 nxg1_ 로 시작). 공통 조각은 paper_noir.js (고치지 말고 필요하면 여기로 복사해 새 이름으로).
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. 절대 좌표를 받는 조각은 it.x, it.y 를 빼서 씀. cue 시각은 info.at('이름') (조각 시작 기준 초).
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b';
  const CH = 'rgba(239,232,216,0.92)';                                   // 분필빛
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const E = M.ease;
  const chalk = (ctx, w, col) => { ctx.strokeStyle = col || CH; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 9; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const glowGold = (ctx, b) => { ctx.shadowBlur = b == null ? 16 : b; ctx.shadowColor = 'rgba(255,212,130,0.85)'; };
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
  const quadPt = (a, c, b, u) => [(1 - u) * (1 - u) * a[0] + 2 * (1 - u) * u * c[0] + u * u * b[0], (1 - u) * (1 - u) * a[1] + 2 * (1 - u) * u * c[1] + u * u * b[1]];
  const txt = (ctx, s, x, y, o) => X.text(ctx, s, x, y, Object.assign({ font: 'hand', size: 40, color: '#f3efe6' }, o || {}));

  // ---------------------------------------------------------------- 건물 여덟 칸 배터리: on [[몇 칸까지, cue]] 에 금빛으로 차례로 켜지고, est 에 남은 칸이 점선으로 깜빡이며 켜짐
  D.nxg1_cells = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 8, W = it.w || 1120, H = it.h || 130, gap = 14, cw = (W - gap * (n - 1)) / n;
    const a = E.outCubic(seg(age, 0, 0.7)); if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.fillStyle = 'rgba(8,9,12,0.8)'; ctx.beginPath(); ctx.roundRect(-W / 2 - 22, -H / 2 - 22, W + 44, H + 44, 22); ctx.fill();
    chalk(ctx, 3.5); ctx.stroke();
    ctx.beginPath(); ctx.roundRect(W / 2 + 22, -H * 0.22, 20, H * 0.44, 5); ctx.stroke();      // 단자
    ctx.shadowBlur = 0;
    const on = new Array(n).fill(null); let prev = 0;
    (it.on || []).forEach(([m, c]) => { const tc = tt(info, c, 0); for (let i = prev; i < m; i++) on[i] = tc + (i - prev) * (it.step || 0.22); prev = Math.max(prev, m); });
    const te = tt(info, it.est, 99);
    for (let i = 0; i < n; i++) {
      const x = -W / 2 + i * (cw + gap), y = -H / 2, est = on[i] == null, t0 = est ? te + (i - prev) * 0.4 : on[i], f = seg(age, t0, t0 + 0.35);
      ctx.save(); ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(239,232,216,0.25)'; ctx.beginPath(); ctx.roundRect(x, y, cw, H, 8); ctx.stroke();
      if (f > 0) {
        if (!est) {
          const g = ctx.createLinearGradient(0, y + H, 0, y); g.addColorStop(0, `rgba(232,199,90,${0.5 * f})`); g.addColorStop(1, `rgba(232,199,90,${0.14 * f})`);
          ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = `rgba(232,199,90,${0.95 * f})`; ctx.lineWidth = 3.5; glowGold(ctx, 16 * f); ctx.stroke();
        } else {
          const fl = 0.35 + 0.65 * Math.max(0, Math.sin(t * 7 + i * 2.1));
          ctx.setLineDash([10, 8]); ctx.strokeStyle = `rgba(232,199,90,${0.9 * f})`; ctx.lineWidth = 3; ctx.stroke(); ctx.setLineDash([]);
          ctx.fillStyle = `rgba(232,199,90,${0.18 * f * fl})`; ctx.fill();
        }
        ctx.shadowBlur = 0;
        for (let r = 0; r < 2; r++) for (let c = 0; c < 3; c++) {                       // 창문 불빛
          const on2 = est ? 0.25 + 0.75 * Math.max(0, Math.sin(t * (2.5 + c) + r * 2 + i)) : 1;
          ctx.fillStyle = `rgba(255,226,160,${0.9 * f * on2})`; ctx.fillRect(x + cw * (0.15 + c * 0.26), y + H * (0.28 + r * 0.3), cw * 0.17, H * 0.14);
        }
      }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg1_cells = 0.01;

  // ---------------------------------------------------------------- 분필 데이터센터 (옆모습): 선이 그려지고 안쪽 서버 선반 · ruler(줄자) · count(대수 세기) · dim(흐려짐) · plug(오른쪽 벽 → to 로 전선)
  // (0,0) = 건물 바닥 가운데. to = 전선 끝 [x, y] 절대 좌표 · flow = 전선 위 빛 알갱이 방향(-1: 끝 → 건물)
  D.nxg1_hall = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 620, h = it.h || 260, n = it.racks || 8, dr = it.draw || 1.2, p = E.inOutSine(seg(age, 0, dr));
    const dim = it.dim != null ? 1 - 0.65 * seg(age, tt(info, it.dim, 99), tt(info, it.dim, 99) + 0.5) : 1;
    ctx.save();
    ctx.fillStyle = `rgba(16,18,22,${0.5 * p})`; ctx.fillRect(-w / 2, -h, w, h);
    chalk(ctx, 4);
    drawPaths(ctx, [[[-w / 2 - 90, 0], [w / 2 + 90, 0]], [[-w / 2, 0], [-w / 2, -h], [w / 2, -h], [w / 2, 0]],
      [[-w * 0.32, -h], [-w * 0.32, -h - 30], [-w * 0.14, -h - 30], [-w * 0.14, -h]], [[w * 0.1, -h], [w * 0.1, -h - 30], [w * 0.28, -h - 30], [w * 0.28, -h]]], p);
    const pr = seg(age, dr * 0.6, dr + 0.6), rw = (w - 60) / n;
    if (pr > 0) {
      for (let i = 0; i < n; i++) {
        const x = -w / 2 + 30 + i * rw + rw * 0.14, ww = rw * 0.72, top = -h + 70;
        ctx.save(); ctx.globalAlpha *= pr; ctx.lineWidth = 2.2; ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(239,232,216,0.7)'; ctx.strokeRect(x, top, ww, -top - 16);
        for (let r = 0; r < 8; r++) { const on = 0.35 + 0.65 * Math.max(0, Math.sin(t * (1.6 + (i * 7 + r) % 5 * 0.4) + i + r * 1.7));
          ctx.fillStyle = `rgba(255,214,140,${0.75 * on * dim})`; ctx.fillRect(x + ww * 0.62, top + 12 + r * ((-top - 40) / 8), ww * 0.22, 3);
          ctx.fillStyle = 'rgba(239,232,216,0.22)'; ctx.fillRect(x + 4, top + 12 + r * ((-top - 40) / 8), ww * 0.4, 2); }
        ctx.restore();
      }
    }
    if (it.ruler != null) {                                                       // 줄자: 바닥 아래로 길이를 잼
      const tr = tt(info, it.ruler, 99), u = E.outCubic(seg(age, tr, tr + 0.9));
      if (u > 0) {
        ctx.save(); ctx.globalAlpha *= dim; chalk(ctx, 3, 'rgba(232,199,90,0.95)'); const y = 46, x0 = -w / 2, x1 = x0 + w * u;
        ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y); ctx.stroke();
        for (let q = 0; q <= 24; q++) { const x = x0 + (w * q) / 24; if (x > x1) break; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - (q % 4 ? 10 : 22)); ctx.stroke(); }
        ctx.beginPath(); ctx.moveTo(x0, y - 26); ctx.lineTo(x0, y + 8); ctx.moveTo(x1, y - 26); ctx.lineTo(x1, y + 8); ctx.stroke();
        ctx.restore();
      }
    }
    if (it.count != null) {                                                       // 대수 세기: 선반 위에 1, 2, 3 …
      const tc = tt(info, it.count, 99);
      for (let i = 0; i < n; i++) {
        const f = seg(age, tc + i * 0.13, tc + i * 0.13 + 0.2); if (f <= 0) continue;
        ctx.save(); ctx.globalAlpha *= f * dim; txt(ctx, String(i + 1), -w / 2 + 30 + i * rw + rw * 0.5, -h + 52, { size: 34, color: GOLD }); ctx.restore();
      }
    }
    if (it.plug != null && it.to) {                                               // 전선: 오른쪽 벽 → to (처지며 그려지고, 빛 알갱이가 흐름)
      const tp = tt(info, it.plug, 99), u = E.inOutSine(seg(age, tp, tp + 0.8));
      if (u > 0) {
        const A = [w / 2, -h * 0.4], B = [it.to[0] - (it.x || 0), it.to[1] - (it.y || 0)], C = [(A[0] + B[0]) / 2, Math.max(A[1], B[1]) + 90];
        ctx.save(); chalk(ctx, 4); ctx.beginPath(); ctx.moveTo(A[0], A[1]);
        for (let q = 1; q <= 40; q++) { const pt = quadPt(A, C, B, (q / 40) * u); ctx.lineTo(pt[0], pt[1]); } ctx.stroke();
        if (u >= 1) {
          ctx.shadowBlur = 0; const R = M.rng(5);
          for (let q = 0; q < 26; q++) { const v0 = (t * 0.45 + R()) % 1, v = it.flow === 1 ? v0 : 1 - v0, pt = quadPt(A, C, B, v);
            ctx.fillStyle = `rgba(255,214,120,${0.9 * Math.sin(v0 * Math.PI)})`; ctx.beginPath(); ctx.arc(pt[0], pt[1], 3, 0, TAU); ctx.fill(); }
        }
        ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxg1_hall = 0.01;

  // ---------------------------------------------------------------- 분필 전력계 (반원 눈금판): 그려지고 swing 에 바늘이 to(0~1)까지 튀어 오름 · unit 글
  D.nxg1_gauge = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.r || 220, p = E.inOutSine(seg(age, 0, it.draw || 1.0)), A0 = Math.PI * 1.05, A1 = Math.PI * 1.95;
    ctx.save();
    ctx.fillStyle = `rgba(12,14,18,${0.6 * p})`; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R + 30, A0, A1); ctx.closePath(); ctx.fill();
    chalk(ctx, 5); ctx.beginPath(); ctx.arc(0, 0, R, A0, A0 + (A1 - A0) * p); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-R - 40, 0); ctx.lineTo(-R - 40 + (2 * R + 80) * p, 0); ctx.stroke();
    for (let i = 0; i <= 20; i++) { if (i / 20 > p) break; const a = A0 + ((A1 - A0) * i) / 20, l = i % 5 ? 14 : 32; ctx.lineWidth = i % 5 ? 2.5 : 4;
      ctx.beginPath(); ctx.moveTo(Math.cos(a) * (R - l), Math.sin(a) * (R - l)); ctx.lineTo(Math.cos(a) * R, Math.sin(a) * R); ctx.stroke(); }
    const ts = tt(info, it.swing, 99), sp = age - ts, to = it.to == null ? 0.8 : it.to;
    const v = sp > 0 ? to * (1 - Math.exp(-sp * 3.0) * (Math.cos(sp * 7) + 0.25 * Math.sin(sp * 7))) + 0.006 * Math.sin(t * 9) : 0.02 * p;
    const a = A0 + (A1 - A0) * Math.max(0, Math.min(1.04, v));
    if (sp > 0) { ctx.save(); ctx.strokeStyle = 'rgba(232,199,90,0.85)'; ctx.lineWidth = 9; glowGold(ctx, 18); ctx.beginPath(); ctx.arc(0, 0, R + 16, A0, a); ctx.stroke(); ctx.restore(); }
    if (p > 0.3) {
      ctx.save(); ctx.globalAlpha *= seg(p, 0.3, 0.8); ctx.strokeStyle = sp > 0 ? GOLD : IVORY; ctx.lineWidth = 7; if (sp > 0) glowGold(ctx, 14);
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a) * (R - 30), Math.sin(a) * (R - 30)); ctx.stroke();
      ctx.fillStyle = sp > 0 ? GOLD : IVORY; ctx.beginPath(); ctx.arc(0, 0, 16, 0, TAU); ctx.fill(); ctx.restore();
    }
    if (it.unit && p > 0.6) { ctx.save(); ctx.globalAlpha *= seg(p, 0.6, 1); ctx.shadowBlur = 0; X.text(ctx, it.unit, 0, -R * 0.36, { font: 'serif', size: it.us || 64, color: sp > 0 ? GOLD : 'rgba(239,232,216,0.6)', weight: 800 }); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxg1_gauge = 0.01;

  // ---------------------------------------------------------------- 분필 송전탑 줄: 먼 곳(from)에서 가까운 곳(to)으로 차례로 서고 전선이 이어짐, 전선 위로 빛이 흘러 들어옴 (절대 좌표)
  function pylon(ctx, x, y, h, f) {
    const w = h * 0.44;
    ctx.save(); ctx.beginPath(); ctx.rect(x - h, y - h * f - 4, 2 * h, h * f + 8); ctx.clip();
    ctx.beginPath();
    ctx.moveTo(x - w / 2, y); ctx.lineTo(x - w * 0.1, y - h); ctx.moveTo(x + w / 2, y); ctx.lineTo(x + w * 0.1, y - h);
    [0.25, 0.5, 0.72].forEach((q) => { const hw = M.lerp(w / 2, w * 0.1, q); ctx.moveTo(x - hw, y - h * q); ctx.lineTo(x + hw, y - h * q); });
    [[0, 0.25], [0.25, 0.5], [0.5, 0.72]].forEach(([q0, q1]) => { const a = M.lerp(w / 2, w * 0.1, q0), b = M.lerp(w / 2, w * 0.1, q1);
      ctx.moveTo(x - a, y - h * q0); ctx.lineTo(x + b, y - h * q1); ctx.moveTo(x + a, y - h * q0); ctx.lineTo(x - b, y - h * q1); });
    ctx.moveTo(x - w * 0.62, y - h * 0.8); ctx.lineTo(x + w * 0.62, y - h * 0.8); ctx.moveTo(x - w * 0.46, y - h * 0.64); ctx.lineTo(x + w * 0.46, y - h * 0.64);
    ctx.stroke(); ctx.restore();
  }
  D.nxg1_pylons = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, n = it.n || 6, td = tt(info, it.draw, 0), step = it.step || 0.22;
    const A = [it.from[0] - ox, it.from[1] - oy], B = [it.to[0] - ox, it.to[1] - oy], hF = it.hFar || 60, hN = it.hNear || 300;
    const P = []; for (let i = 0; i < n; i++) { const e = Math.pow(i / (n - 1), 1.6); P.push([M.lerp(A[0], B[0], e), M.lerp(A[1], B[1], e), M.lerp(hF, hN, e)]); }
    ctx.save(); chalk(ctx, 2.6);
    P.forEach(([x, y, h], i) => { const f = E.outCubic(seg(age, td + i * step, td + i * step + 0.5)); if (f > 0) { ctx.lineWidth = 1.4 + h / 110; pylon(ctx, x, y, h, f); } });
    const wires = [];
    for (let i = 1; i < n; i++) {                                                  // 앞뒤 탑의 팔 끝을 잇는 처진 전선
      const f = seg(age, td + i * step + 0.3, td + i * step + 0.7); if (f <= 0) continue;
      const [x0, y0, h0] = P[i - 1], [x1, y1, h1] = P[i];
      [-1, 1].forEach((sd) => { const a = [x0 + sd * h0 * 0.27, y0 - h0 * 0.8], b = [x1 + sd * h1 * 0.27, y1 - h1 * 0.8], c = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 12 + h1 * 0.05];
        ctx.lineWidth = 1.2 + h1 / 260; ctx.beginPath(); ctx.moveTo(a[0], a[1]); for (let q = 1; q <= 16; q++) { const pt = quadPt(a, c, b, (q / 16) * f); ctx.lineTo(pt[0], pt[1]); } ctx.stroke(); wires.push([a, c, b]); });
    }
    if (it.end && wires.length) {                                                  // 마지막 탑 → end (건물)로 들어가는 전선
      const [x1, y1, h1] = P[n - 1], f = seg(age, td + n * step + 0.2, td + n * step + 0.7), b = [it.end[0] - ox, it.end[1] - oy];
      [-1, 1].forEach((sd) => { const a = [x1 + sd * h1 * 0.27, y1 - h1 * 0.8], c = [(a[0] + b[0]) / 2, Math.max(a[1], b[1]) + 30];
        if (f > 0) { ctx.beginPath(); ctx.moveTo(a[0], a[1]); for (let q = 1; q <= 16; q++) { const pt = quadPt(a, c, b, (q / 16) * f); ctx.lineTo(pt[0], pt[1]); } ctx.stroke(); }
        if (f >= 1) wires.push([a, c, b]); });
    }
    const tf = td + n * step + 0.6;
    if (age > tf) {                                                                // 전선 위 빛 알갱이 (먼 곳 → 가까운 곳)
      ctx.shadowBlur = 0; const R = M.rng(11), fa = seg(age, tf, tf + 0.6);
      wires.forEach(([a, c, b], j) => { for (let q = 0; q < 3; q++) { const u = (t * 0.6 + R() + q / 3) % 1, pt = quadPt(a, c, b, u);
        ctx.fillStyle = `rgba(255,214,120,${0.9 * fa * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(pt[0], pt[1], 2 + j * 0.15, 0, TAU); ctx.fill(); } });
    }
    ctx.restore();
  };
  X.SELF.nxg1_pylons = 0.01;


  // ---------------------------------------------------------------- 분필 미국 지도 + 빛기둥: home(애빌린)에서 금빛 불씨가 날아가 sites 마다 빛기둥이 솟고 이름이 붙음
  // proj {lon0, lat0, kx} (조각 위치 = (lon0, lat0)) · draw 지도 그리는 시간 · home [lon, lat] · sites [[lon, lat, cue, 글, dx, dy]] · color2
  D.nxg1_usmap = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, G = X.geo, pr = it.proj || { lon0: -96, lat0: 38, kx: 22 };
    const m = (d) => Math.log(Math.tan(Math.PI / 4 + (d * Math.PI) / 360)), Rr = (pr.kx * 180) / Math.PI, P = (lo, la) => [(lo - pr.lon0) * pr.kx, -(m(la) - m(pr.lat0)) * Rr];
    const p = E.inOutSine(seg(age, 0, it.draw || 1.6));
    ctx.save();
    if (G && G.c) {
      const us = G.c.find((c) => c.iso === 'USA'), rings = [];
      (us ? us.r : []).forEach((ring) => { if (ring.length < 12) return; const lo = ring.reduce((a, q) => a + q[0], 0) / ring.length, la = ring.reduce((a, q) => a + q[1], 0) / ring.length;
        if (lo > -126 && lo < -65 && la > 24 && la < 50) rings.push(ring.map(([a, b]) => P(a, b))); });
      ctx.fillStyle = `rgba(30,34,42,${0.55 * p})`; rings.forEach((r) => { ctx.beginPath(); r.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); ctx.fill(); });
      chalk(ctx, 3, 'rgba(239,232,216,0.8)'); drawPaths(ctx, rings.map((r) => r.concat([r[0]])), p);
    }
    ctx.shadowBlur = 0;
    const H = P(...(it.home || [-99.73, 32.45])), pul = 0.8 + 0.2 * Math.sin(t * 3);
    const beam = (x, y, f, col, hh) => {                                          // 빛기둥 + 바닥 고리
      const g = ctx.createLinearGradient(0, y - hh, 0, y); g.addColorStop(0, `rgba(${col},0)`); g.addColorStop(1, `rgba(${col},${0.55 * f})`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x - 9, y); ctx.lineTo(x + 9, y); ctx.lineTo(x + 3, y - hh * f); ctx.lineTo(x - 3, y - hh * f); ctx.closePath(); ctx.fill();
      const gl = ctx.createRadialGradient(x, y, 0, x, y, 30); gl.addColorStop(0, `rgba(255,240,205,${0.95 * f})`); gl.addColorStop(1, `rgba(${col},0)`);
      ctx.fillStyle = gl; ctx.beginPath(); ctx.arc(x, y, 30, 0, TAU); ctx.fill();
    };
    const hf = seg(age, 0.3, 1.0), hg = 1 + 0.6 * E.outCubic(seg(age, tt(info, it.grow, 99), tt(info, it.grow, 99) + 1.2)); if (hf > 0) beam(H[0], H[1], hf * pul, '255,212,130', (it.homeH || 150) * hg);
    if (it.ripple != null) { const tr0 = tt(info, it.ripple, 99); for (let q = 0; q < 3; q++) { const u = seg(age, tr0 + q * 0.5, tr0 + q * 0.5 + 2.2); if (u <= 0 || u >= 1) continue;
      ctx.strokeStyle = `rgba(255,214,130,${0.7 * (1 - u)})`; ctx.lineWidth = 3 * (1 - u) + 1; ctx.beginPath(); ctx.ellipse(H[0], H[1], 40 + u * 520, (40 + u * 520) * 0.55, 0, 0, TAU); ctx.stroke(); } }
    (it.sites || []).forEach(([lo, la, c, s, dx, dy], i) => {
      const tc = tt(info, c, 99), u = seg(age, tc, tc + 0.7), S = P(lo, la); if (u <= 0) return;
      const C = [(H[0] + S[0]) / 2, Math.min(H[1], S[1]) - 90 - Math.hypot(S[0] - H[0], S[1] - H[1]) * 0.25];
      if (u < 1) { const e = E.inOutSine(u), pt = quadPt(H, C, S, e);                     // 날아가는 불씨 + 꼬리
        ctx.strokeStyle = 'rgba(255,214,130,0.5)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(H[0], H[1]); for (let q = 1; q <= 20; q++) { const pp = quadPt(H, C, S, (q / 20) * e); ctx.lineTo(pp[0], pp[1]); } ctx.stroke();
        const g = ctx.createRadialGradient(pt[0], pt[1], 0, pt[0], pt[1], 26); g.addColorStop(0, 'rgba(255,246,220,1)'); g.addColorStop(1, 'rgba(255,214,130,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(pt[0], pt[1], 26, 0, TAU); ctx.fill(); }
      else { ctx.strokeStyle = 'rgba(255,214,130,0.22)'; ctx.lineWidth = 1.5; ctx.setLineDash([6, 8]); ctx.beginPath(); ctx.moveTo(H[0], H[1]); ctx.quadraticCurveTo(C[0], C[1], S[0], S[1]); ctx.stroke(); ctx.setLineDash([]); }
      const f = seg(age, tc + 0.6, tc + 1.1);
      if (f > 0) { beam(S[0], S[1], f * (0.85 + 0.15 * Math.sin(t * 3 + i)), it.color2 || '169,205,226', 110);
        if (s) { ctx.save(); ctx.globalAlpha *= f; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(0,0,0,0.95)'; txt(ctx, s, S[0] + (dx || 0), S[1] + (dy || 0), { size: 44, color: '#f3efe6' }); ctx.restore(); } }
    });
    ctx.restore();
  };
  X.SELF.nxg1_usmap = 0.01;

  // ---------------------------------------------------------------- 청사진 칩 기판: 소켓에 칩이 내려앉고(cue) 가운데(hub)로 금빛 선이 이어짐. kind 'design' 은 점선 설계도가 그려지다 solid 에 진짜 칩이 됨
  // sockets [[x, y, cue, kind, solidCue]] (조각 기준) · hub [x, y] · w h 기판 · cs 칩 크기 (it.s 는 엔진이 배율로 씀)
  D.nxg1_board = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 1500, Hh = it.h || 640, S = it.cs || 150, p = E.inOutSine(seg(age, 0, it.draw || 1.2)), hub = it.hub || [0, 0];
    ctx.save();
    chalk(ctx, 3, 'rgba(214,232,244,0.75)'); ctx.shadowColor = 'rgba(160,200,230,0.3)';
    drawPaths(ctx, [[[-W / 2 + 30, -Hh / 2], [W / 2 - 30, -Hh / 2], [W / 2, -Hh / 2 + 30], [W / 2, Hh / 2 - 30], [W / 2 - 30, Hh / 2], [-W / 2 + 30, Hh / 2], [-W / 2, Hh / 2 - 30], [-W / 2, -Hh / 2 + 30], [-W / 2 + 30, -Hh / 2]]], p);
    ctx.lineWidth = 1.2; ctx.strokeStyle = `rgba(214,232,244,${0.16 * p})`; const R = M.rng(7);    // 희미한 회로 선
    for (let i = 0; i < 26; i++) { const x = (R() - 0.5) * W * 0.9, y = (R() - 0.5) * Hh * 0.85, l = 60 + R() * 160; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + l, y); ctx.lineTo(x + l + 24, y + (R() < 0.5 ? 24 : -24)); ctx.stroke(); }
    ctx.shadowBlur = 0;
    const hr = 70, hp = seg(age, 0.4, 1.2);                                      // 가운데 고리 (오픈AI)
    if (hp > 0) { ctx.save(); ctx.translate(hub[0], hub[1]); ctx.globalAlpha *= hp; chalk(ctx, 4, GOLD); glowGold(ctx, 14); ctx.beginPath(); ctx.arc(0, 0, hr, 0, TAU); ctx.stroke();
      ctx.rotate(t * 0.5); ctx.setLineDash([12, 10]); ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(0, 0, hr + 16, 0, TAU); ctx.stroke(); ctx.restore(); }
    (it.sockets || []).forEach(([sx, sy, c, kind, sc], j) => {
      const tc = tt(info, c, 99), sp = seg(age, 0.3 + j * 0.15, 1.0 + j * 0.15);
      ctx.save(); ctx.translate(sx, sy);
      if (sp > 0) { ctx.globalAlpha *= sp; ctx.strokeStyle = 'rgba(214,232,244,0.6)'; ctx.lineWidth = 2; ctx.strokeRect(-S / 2 - 16, -S / 2 - 16, S + 32, S + 32);
        for (let q = 0; q < 8; q++) { const o = -S / 2 + (S * (q + 0.5)) / 8; [[o, -S / 2 - 16, o, -S / 2 - 4], [o, S / 2 + 4, o, S / 2 + 16], [-S / 2 - 16, o, -S / 2 - 4, o], [S / 2 + 4, o, S / 2 + 16, o]].forEach(([a, b, c2, d]) => { ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(c2, d); ctx.stroke(); }); }
        ctx.globalAlpha /= sp; }
      if (kind === 'design') {
        const u = seg(age, tc, tc + 1.4), ts = tt(info, sc, 99), so = seg(age, ts, ts + 0.5);
        if (u > 0) { ctx.save(); ctx.setLineDash([9, 7]); chalk(ctx, 3, `rgba(214,232,244,${0.95 * (1 - so * 0.6)})`);
          drawPaths(ctx, [[[-S / 2, -S / 2], [S / 2, -S / 2], [S / 2, S / 2], [-S / 2, S / 2], [-S / 2, -S / 2]], [[-S * 0.25, -S * 0.25], [S * 0.25, -S * 0.25], [S * 0.25, S * 0.25], [-S * 0.25, S * 0.25], [-S * 0.25, -S * 0.25]],
            [[-S / 2, 0], [-S * 0.25, 0]], [[S * 0.25, 0], [S / 2, 0]], [[0, -S / 2], [0, -S * 0.25]], [[0, S * 0.25], [0, S / 2]], [[-S * 0.4, -S * 0.4], [-S * 0.25, -S * 0.25]], [[S * 0.4, S * 0.4], [S * 0.25, S * 0.25]]], u);
          ctx.restore(); }
        if (u >= 1 && so < 1) { const sc2 = ((age - tc - 1.4) * 0.7) % 1, yy = -S / 2 + S * sc2; ctx.save(); ctx.globalAlpha *= 1 - so;
          const gs = ctx.createLinearGradient(0, yy - 30, 0, yy + 4); gs.addColorStop(0, 'rgba(160,210,240,0)'); gs.addColorStop(1, 'rgba(190,226,250,0.55)'); ctx.fillStyle = gs; ctx.fillRect(-S / 2 - 30, yy - 30, S + 60, 34);
          ctx.strokeStyle = 'rgba(214,236,250,0.9)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-S / 2 - 30, yy); ctx.lineTo(S / 2 + 30, yy); ctx.stroke(); ctx.restore(); }
        if (so > 0) chip(ctx, S, so, t);
      } else { const f = seg(age, tc, tc + 0.45); if (f > 0) { ctx.save(); const e = E.outCubic(f); ctx.translate(0, -(1 - e) * 140); ctx.scale(1 + (1 - e) * 0.25, 1 + (1 - e) * 0.25); chip(ctx, S, f, t); ctx.restore(); } }
      ctx.restore();
      const ton = kind === 'design' ? tt(info, sc, 99) : tc, lf = seg(age, ton + 0.4, ton + 1.0);   // 소켓 → 가운데 금빛 선
      if (lf > 0) { const a = [sx, sy], b = hub, mid = [sx, hub[1]], pts = Math.abs(sx - hub[0]) < 10 ? [a, b] : [a, mid, b];
        ctx.save(); chalk(ctx, 4, GOLD); glowGold(ctx, 12); const ln = pts.map((q) => [q[0], q[1]]);
        ln[0] = [sx, sy + (sy < hub[1] ? S / 2 + 16 : -S / 2 - 16)]; if (ln.length === 2) ln[1] = [hub[0], hub[1] + (sy < hub[1] ? -hr : hr)]; else ln[2] = [hub[0] + (sx < hub[0] ? -hr : hr), hub[1]];
        if (ln.length === 3) ln[1] = [sx, hub[1]];
        drawPaths(ctx, [ln], lf);
        if (lf >= 1) { ctx.shadowBlur = 0; for (let q = 0; q < 5; q++) { const u = (t * 0.5 + q / 5) % 1, L = plen(ln); let d = u * L, pt = ln[0];
          for (let i = 1; i < ln.length; i++) { const l = Math.hypot(ln[i][0] - ln[i - 1][0], ln[i][1] - ln[i - 1][1]); if (d <= l) { pt = [M.lerp(ln[i - 1][0], ln[i][0], d / l), M.lerp(ln[i - 1][1], ln[i][1], d / l)]; break; } d -= l; }
          ctx.fillStyle = `rgba(255,236,190,${0.95 * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(pt[0], pt[1], 4, 0, TAU); ctx.fill(); } }
        ctx.restore(); }
    });
    ctx.restore();
  };
  function chip(ctx, S, f, t) {                                                   // 칩 한 개 (어두운 몸통 · 금빛 테 · 안쪽 다이 · 빛)
    ctx.save(); ctx.globalAlpha *= f;
    const g = ctx.createRadialGradient(0, 0, 0, 0, 0, S * 1.1); g.addColorStop(0, `rgba(255,214,140,${0.3 * f})`); g.addColorStop(1, 'rgba(255,214,140,0)'); ctx.fillStyle = g; ctx.fillRect(-S * 1.1, -S * 1.1, S * 2.2, S * 2.2);
    ctx.fillStyle = 'rgba(18,20,26,0.96)'; ctx.fillRect(-S / 2, -S / 2, S, S); ctx.strokeStyle = GOLD; ctx.lineWidth = 3.5; glowGold(ctx, 12); ctx.strokeRect(-S / 2, -S / 2, S, S);
    ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(60,64,76,0.95)'; ctx.fillRect(-S * 0.27, -S * 0.27, S * 0.54, S * 0.54);
    ctx.strokeStyle = 'rgba(232,199,90,0.55)'; ctx.lineWidth = 1.2; for (let q = 1; q < 5; q++) { const o = -S * 0.27 + (S * 0.54 * q) / 5; ctx.beginPath(); ctx.moveTo(o, -S * 0.27); ctx.lineTo(o, S * 0.27); ctx.moveTo(-S * 0.27, o); ctx.lineTo(S * 0.27, o); ctx.stroke(); }
    const sh = ((t * 0.4) % 1.6) - 0.3; ctx.fillStyle = 'rgba(255,240,210,0.18)'; ctx.beginPath(); ctx.moveTo(-S / 2 + S * sh, -S / 2); ctx.lineTo(-S / 2 + S * sh + 24, -S / 2); ctx.lineTo(-S / 2 + S * sh - S * 0.3 + 24, S / 2); ctx.lineTo(-S / 2 + S * sh - S * 0.3, S / 2); ctx.closePath(); ctx.fill();
    ctx.restore();
  }
  X.SELF.nxg1_board = 0.01;

  // ---------------------------------------------------------------- 냉각탑 들판: 원근 땅 위에 n 기의 냉각탑이 at 부터 span 초 동안 차례로 솟음 (처음 하나는 처음부터). (0,0) = 패널 원점
  D.nxg1_towers = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 30, ta = tt(info, it.at, 1), span = it.span || 2.4, hy = it.hy || 430, vx = it.vx || 960, F = it.F || 440, Hc = it.Hc || 1.5;
    const cols = it.cols || 6, rows = Math.ceil(n / cols), R = M.rng(it.seed || 3), T = [];
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols && T.length < n; c++) { const Z = 2.1 + r * 1.25 + R() * 0.3, Xw = (c - (cols - 1) / 2) * 1.25 + (R() - 0.5) * 0.35 + (r % 2 ? 0.3 : -0.3); T.push([Xw, Z]); }
    const first = T.reduce((b, q, i) => (Math.abs(q[0]) + q[1] * 0.2 < Math.abs(T[b][0]) + T[b][1] * 0.2 ? i : b), 0);
    const order = T.map((q, i) => [i, Math.hypot(q[0] - T[first][0], (q[1] - T[first][1]) * 0.8)]).sort((a, b) => a[1] - b[1]).map((q) => q[0]);
    const when = {}; order.forEach((i, j) => { when[i] = i === first ? 0 : ta + ((j - 1) / Math.max(1, n - 2)) * span; });
    const idx = T.map((q, i) => i).sort((a, b) => T[b][1] - T[a][1]);              // 먼 것부터
    ctx.save();
    idx.forEach((i) => {
      const [Xw, Z] = T[i], s = F / Z, x = vx + Xw * s, y = hy + Hc * s, h = 1.25 * s, w = 0.78 * s, f = E.outCubic(seg(age, when[i], when[i] + 0.7)); if (f <= 0) return;
      const st = seg(age, when[i] + 0.4, when[i] + 1.4);
      for (let q = 0; q < 5; q++) { const u = (t * 0.08 + q / 5 + i * 0.13) % 1, sx = x + Math.sin(t * 0.4 + q + i) * w * 0.08 + u * w * 0.4, sy = y - h * f - u * h * 0.7, rr = w * (0.18 + u * 0.4);
        const g = ctx.createRadialGradient(sx, sy, 0, sx, sy, rr); g.addColorStop(0, `rgba(226,230,236,${0.14 * st * Math.sin(u * Math.PI)})`); g.addColorStop(1, 'rgba(226,230,236,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(sx, sy, rr, 0, TAU); ctx.fill(); }
      const hh = h * f;
      ctx.beginPath(); ctx.moveTo(x - w / 2, y); ctx.bezierCurveTo(x - w * 0.36, y - hh * 0.35, x - w * 0.27, y - hh * 0.62, x - w * 0.33, y - hh); ctx.lineTo(x + w * 0.33, y - hh);
      ctx.bezierCurveTo(x + w * 0.27, y - hh * 0.62, x + w * 0.36, y - hh * 0.35, x + w / 2, y); ctx.closePath();
      ctx.fillStyle = 'rgba(16,19,25,0.96)'; ctx.fill(); const hot = i === first; chalk(ctx, 1.2 + s / 260, hot ? GOLD : 'rgba(239,232,216,0.85)'); if (hot) glowGold(ctx, 14); ctx.stroke();
      ctx.shadowBlur = 0; ctx.beginPath(); ctx.ellipse(x, y - hh, w * 0.33, w * 0.07, 0, 0, TAU); ctx.stroke();
      const g = ctx.createRadialGradient(x, y, 0, x, y, w * 0.9); g.addColorStop(0, `rgba(255,214,140,${(hot ? 0.45 : 0.25) * f})`); g.addColorStop(1, 'rgba(255,214,140,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(x, y, w * 0.9, w * 0.25, 0, 0, TAU); ctx.fill();
    });
    ctx.restore();
  };
  X.SELF.nxg1_towers = 0.01;

  // ---------------------------------------------------------------- 같은 길: 소실점(vp)으로 모이는 여러 차선, 차선마다 cue 에 빛줄기가 달려감 · 소실점의 빛 · fork cue 에 위로 갈라지는 점선 샛길 (절대 좌표)
  // lanes [[왼쪽 끝 위 y, 아래 y, cue|null, 색 'r,g,b']] · base false 면 바닥·소실점 없이 빛줄기만 (다음 비트에서 차선 하나를 더 켤 때)
  D.nxg1_road = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, vp = [it.vp[0] - ox, it.vp[1] - oy], xl = (it.xl == null ? -80 : it.xl) - ox, a = Math.min(1, age / 0.8);
    const lanes = it.lanes || [], at = (yL, u) => [M.lerp(xl, vp[0], u), M.lerp(yL - oy, vp[1], u)];
    ctx.save(); ctx.globalAlpha *= a;
    if (it.base !== false) {
      const g = ctx.createRadialGradient(vp[0], vp[1], 0, vp[0], vp[1], 420); g.addColorStop(0, 'rgba(255,232,180,0.55)'); g.addColorStop(0.2, 'rgba(232,199,90,0.16)'); g.addColorStop(1, 'rgba(232,199,90,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(vp[0], vp[1], 420, 0, TAU); ctx.fill();
      ctx.fillStyle = 'rgba(255,246,222,0.95)'; ctx.beginPath(); ctx.arc(vp[0], vp[1], 10 + 2 * Math.sin(t * 2), 0, TAU); ctx.fill();
      const ys = []; lanes.forEach(([y0, y1]) => { ys.push(y0, y1); });
      const uniq = [...new Set(ys)];
      uniq.forEach((y) => { ctx.strokeStyle = 'rgba(239,232,216,0.38)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(xl, y - oy); ctx.lineTo(vp[0], vp[1]); ctx.stroke(); });
      lanes.forEach(([y0, y1, c]) => {                                            // 차선 가운데 점선 (앞으로 흘러감)
        const ym = (y0 + y1) / 2, on = c != null && age > tt(info, c, 99);
        ctx.strokeStyle = on ? 'rgba(239,232,216,0.32)' : 'rgba(239,232,216,0.12)'; ctx.lineWidth = 2;
        for (let q = 0; q < 14; q++) { const u0 = ((q / 14 + t * 0.05) % 1), u1 = u0 + 0.025, e0 = 1 - Math.pow(1 - u0, 0.6), e1 = 1 - Math.pow(1 - Math.min(1, u1), 0.6);
          const p0 = at(ym, e0), p1 = at(ym, e1); ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p1[0], p1[1]); ctx.stroke(); }
      });
    }
    lanes.forEach(([y0, y1, c, col], j) => {                                      // 빛줄기
      if (c == null) return; const tc = tt(info, c, 99), f = seg(age, tc, tc + 0.6); if (f <= 0) return;
      const R = M.rng(40 + j), cl = col || '255,214,130';
      const g = ctx.createLinearGradient(xl, 0, vp[0], 0); g.addColorStop(0, `rgba(${cl},${0.13 * f})`); g.addColorStop(1, `rgba(${cl},0)`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(xl, y0 - oy); ctx.lineTo(vp[0], vp[1]); ctx.lineTo(xl, y1 - oy); ctx.closePath(); ctx.fill();
      for (let q = 0; q < 22; q++) {
        const off = R(), lane = 0.2 + R() * 0.6, sp = 0.32 + R() * 0.2, u = (t * sp + off) % 1, e = 1 - Math.pow(1 - u, 1.8), e2 = Math.max(0, e - 0.1 * (1 - e));
        const yl = M.lerp(y0, y1, lane), p0 = at(yl, e2), p1 = at(yl, e), wd = 4.5 * (1 - e) + 0.6;
        ctx.strokeStyle = `rgba(${cl},${f * Math.min(1, u * 5) * (1 - e * 0.5)})`; ctx.lineWidth = wd * 1.5; ctx.lineCap = 'round';
        ctx.shadowBlur = 10; ctx.shadowColor = `rgba(${cl},0.8)`; ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p1[0], p1[1]); ctx.stroke();
      }
      ctx.shadowBlur = 0;
    });
    if (it.fork != null) {                                                        // 갈라지는 샛길 (청록 점선이 위로 휘어 별 쪽으로)
      const tf = tt(info, it.fork, 99), u = E.inOutSine(seg(age, tf, tf + 1.4)), F = it.forkPts.map(([x, y]) => [x - ox, y - oy]);
      if (u > 0) {
        ctx.save(); ctx.setLineDash([16, 12]); ctx.strokeStyle = 'rgba(150,200,222,0.98)'; ctx.lineWidth = 7; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(127,179,200,0.8)';
        ctx.beginPath(); ctx.moveTo(F[0][0], F[0][1]); for (let q = 1; q <= 40; q++) { const pt = quadPt(F[0], F[1], F[2], (q / 40) * u); ctx.lineTo(pt[0], pt[1]); } ctx.stroke(); ctx.setLineDash([]);
        if (u >= 1) { ctx.shadowBlur = 0; for (let q = 0; q < 10; q++) { const v = (t * 0.25 + q / 10) % 1, pt = quadPt(F[0], F[1], F[2], v);
          ctx.fillStyle = `rgba(190,226,240,${0.9 * Math.sin(v * Math.PI)})`; ctx.beginPath(); ctx.arc(pt[0], pt[1], 3.5, 0, TAU); ctx.fill(); } }
        const end = quadPt(F[0], F[1], F[2], u), g = ctx.createRadialGradient(end[0], end[1], 0, end[0], end[1], 60); g.addColorStop(0, 'rgba(190,226,240,0.8)'); g.addColorStop(1, 'rgba(127,179,200,0)');
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(end[0], end[1], 60, 0, TAU); ctx.fill(); ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxg1_road = 0.01;

  // ---------------------------------------------------------------- 돈의 고리: 타원 위쪽(왼→오)은 금화, 아래쪽(오→왼)은 칩이 돎. a 위쪽 켜짐 · b 아래쪽 켜짐 · c 빨라지고 붉은 점선 고리
  D.nxg1_loop = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, rx = it.rx || 480, ry = it.ry || 200, ta = tt(info, it.a, 0), tb = tt(info, it.b, 99), tc = tt(info, it.c, 99);
    ctx.save(); chalk(ctx, 2.5, 'rgba(239,232,216,0.35)'); ctx.setLineDash([4, 10]); ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, 0, TAU); ctx.stroke(); ctx.setLineDash([]); ctx.shadowBlur = 0;
    const s0 = it.speed || 0.16, ph = age * s0 + (age > tc ? (age - tc) * s0 * 1.2 * seg(age, tc, tc + 2) : 0);
    const n = 22;
    for (let i = 0; i < n; i++) {
      const th = Math.PI + ((ph + i / n) % 1) * TAU, x = Math.cos(th) * rx, y = Math.sin(th) * ry, top = y < 0;   // θ: π(왼쪽) → 3π/2(위) → 2π(오른쪽) → 아래 → π
      const on = top ? seg(age, ta, ta + 0.6) : seg(age, tb, tb + 0.6);
      if (on <= 0) continue;
      const edge = Math.min(1, Math.abs(Math.sin(th)) * 4);
      ctx.save(); ctx.translate(x, y); ctx.globalAlpha *= on * (0.35 + 0.65 * edge);
      if (top) { ctx.fillStyle = 'rgba(70,56,24,0.95)'; ctx.beginPath(); ctx.ellipse(0, 0, 15, 15, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = GOLD; ctx.lineWidth = 2.5; glowGold(ctx, 10); ctx.stroke(); ctx.shadowBlur = 0; ctx.beginPath(); ctx.arc(0, 0, 8, 0, TAU); ctx.stroke(); }
      else { ctx.fillStyle = 'rgba(14,26,32,0.95)'; ctx.fillRect(-12, -12, 24, 24); ctx.strokeStyle = TEAL; ctx.lineWidth = 2.5; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(127,179,200,0.8)'; ctx.strokeRect(-12, -12, 24, 24);
        ctx.shadowBlur = 0; for (let q = -1; q <= 1; q++) { ctx.beginPath(); ctx.moveTo(q * 7, -12); ctx.lineTo(q * 7, -18); ctx.moveTo(q * 7, 12); ctx.lineTo(q * 7, 18); ctx.stroke(); } }
      ctx.restore();
    }
    const rc = seg(age, tc, tc + 0.8);
    if (rc > 0) { ctx.save(); ctx.strokeStyle = `rgba(208,101,91,${0.9 * rc})`; ctx.lineWidth = 5; ctx.setLineDash([22, 14]); ctx.lineDashOffset = -t * 60; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(208,101,91,0.7)';
      ctx.beginPath(); ctx.ellipse(0, 0, rx + 50, ry + 50, 0, Math.PI, Math.PI + TAU * rc); ctx.stroke(); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxg1_loop = 0.01;

  // ---------------------------------------------------------------- 한쪽으로 쏠리는 저울: a 부터 왼쪽 접시에 칩·금화·번개·건물이 쏟아지고 저울이 끝까지 기욺 (0,0) = 받침점
  D.nxg1_tip = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, bl = it.bl || 360, H = it.post || 380, sl = 160, pr = 150, ta = tt(info, it.a, 0.3), dur = it.dur || 2.2, N = it.n || 14;
    const a0 = E.outCubic(seg(age, 0, 0.6)); ctx.save(); ctx.globalAlpha *= a0;
    const fill = seg(age, ta, ta + dur), ex = Math.max(0, age - ta - dur);
    const ang = -0.34 * E.outCubic(fill) - 0.03 * Math.exp(-ex * 3) * Math.sin(ex * 12) * (ex > 0 ? 1 : 0);
    chalk(ctx, 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, H); ctx.moveTo(-130, H); ctx.lineTo(130, H); ctx.stroke();
    const ends = [-1, 1].map((sd) => [Math.cos(ang) * bl * sd, Math.sin(ang) * bl * sd]);
    ctx.beginPath(); ctx.moveTo(ends[0][0], ends[0][1]); ctx.lineTo(ends[1][0], ends[1][1]); ctx.stroke();
    const pans = ends.map(([x, y]) => { const py = -y * 0 + y + sl; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - pr * 0.8, py); ctx.moveTo(x, y); ctx.lineTo(x + pr * 0.8, py); ctx.stroke();
      ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(x, py, pr, pr * 0.22, 0, 0, Math.PI); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x - pr, py); ctx.lineTo(x + pr, py); ctx.stroke(); return [x, py]; });
    ctx.shadowBlur = 0;
    const R = M.rng(13), kinds = ['chip', 'coin', 'bolt', 'chip', 'bldg', 'coin', 'chip', 'bolt', 'coin', 'chip', 'bldg', 'coin', 'chip', 'bolt'];
    for (let i = 0; i < N; i++) {                                                 // 쌓이는 자리 (아래 줄부터)
      const st = ta + (i / N) * dur, f = seg(age, st, st + 0.32), row = Math.floor(i / 4), col = i % 4, jx = (R() - 0.5) * 10;
      if (f <= 0) continue;
      const [px, py] = pans[0], tx = px - 105 + col * 70 + (row % 2) * 30 + jx, ty = py - 30 - row * 52, y = M.lerp(ty - 520, ty, E.inCubic(f));
      ctx.save(); ctx.translate(tx, y); ctx.rotate((R() - 0.5) * 0.5 * (1 - f)); ctx.scale(1.45, 1.45);
      const kd = kinds[i % kinds.length];
      if (kd === 'coin') { ctx.fillStyle = 'rgba(70,56,24,0.95)'; ctx.beginPath(); ctx.ellipse(0, 0, 22, 9, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = GOLD; ctx.lineWidth = 2.5; ctx.stroke(); }
      else if (kd === 'bolt') { ctx.strokeStyle = GOLD; ctx.lineWidth = 3.5; glowGold(ctx, 10); ctx.beginPath(); ctx.moveTo(6, -24); ctx.lineTo(-8, 2); ctx.lineTo(4, 2); ctx.lineTo(-6, 24); ctx.stroke(); }
      else if (kd === 'bldg') { ctx.fillStyle = 'rgba(22,25,32,0.95)'; ctx.fillRect(-26, -20, 52, 38); ctx.strokeStyle = IVORY; ctx.lineWidth = 2; ctx.strokeRect(-26, -20, 52, 38); ctx.fillStyle = 'rgba(255,220,150,0.9)'; for (let q = 0; q < 4; q++) ctx.fillRect(-20 + q * 12, -8, 6, 5); }
      else { ctx.fillStyle = 'rgba(18,20,26,0.95)'; ctx.fillRect(-17, -17, 34, 34); ctx.strokeStyle = IVORY; ctx.lineWidth = 2.2; ctx.strokeRect(-17, -17, 34, 34); ctx.strokeRect(-8, -8, 16, 16); }
      ctx.restore();
    }
    if (it.la) { const f = seg(age, ta, ta + 0.5); ctx.save(); ctx.globalAlpha *= f; X.text(ctx, it.la, pans[0][0], pans[0][1] + 110, { font: 'serif', size: 84, color: '#f3efe6', weight: 800 }); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxg1_tip = 0.01;

  // ---------------------------------------------------------------- 칩 계단 (로그): 같은 높이를 오르는데 받침 칩 더미가 10배씩 — steps [[x, 윗면 y, 열, 행, 칸 크기, cue, ghost]] (절대 좌표, 바닥 = ground)
  // man: 분필 사람이 지금 계단 위에 서 있다가 다음 계단 cue 에 뛰어오름
  function stick(ctx, x, y, s) {                                                 // (x, y) = 발
    ctx.beginPath(); ctx.arc(x, y - 58 * s, 11 * s, 0, TAU); ctx.moveTo(x, y - 47 * s); ctx.lineTo(x, y - 20 * s); ctx.moveTo(x, y - 20 * s); ctx.lineTo(x - 10 * s, y);
    ctx.moveTo(x, y - 20 * s); ctx.lineTo(x + 10 * s, y); ctx.moveTo(x, y - 40 * s); ctx.lineTo(x + 14 * s, y - 56 * s); ctx.moveTo(x, y - 40 * s); ctx.lineTo(x - 13 * s, y - 28 * s); ctx.stroke();
  }
  D.nxg1_steps = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, gy = (it.ground || 780) - oy, steps = it.steps || [];
    ctx.save(); ctx.translate(-ox, -oy);
    const gyA = gy + oy;
    chalk(ctx, 3, 'rgba(214,232,244,0.7)'); ctx.shadowColor = 'rgba(160,200,230,0.3)'; ctx.beginPath(); ctx.moveTo(150, gyA); ctx.lineTo(1800, gyA); ctx.stroke(); ctx.shadowBlur = 0;
    const tops = [];
    steps.forEach(([x, ty, cols, rows, cs, c, ghost], j) => {
      const tc = tt(info, c, 99), w = cols * cs, h = gyA - ty;
      if (ghost) {                                                                // 다음 자릿수: 점선 상자 (아직 없음)
        const u = E.inOutSine(seg(age, tc, tc + 1.2)); if (u <= 0) return;
        ctx.save(); ctx.setLineDash([12, 10]); chalk(ctx, 3, 'rgba(232,199,90,0.9)'); glowGold(ctx, 10);
        drawPaths(ctx, [[[x, gyA], [x, ty], [x + w, ty], [x + w, gyA]]], u); ctx.restore();
        const g2 = seg(age, tc + 0.8, tc + 2.0);
        if (g2 > 0) { ctx.save(); ctx.globalAlpha *= g2 * 0.5; ctx.strokeStyle = 'rgba(214,232,244,0.35)'; ctx.lineWidth = 1;
          for (let q = 1; q < cols; q += 1) { ctx.beginPath(); ctx.moveTo(x + q * cs, ty + 4); ctx.lineTo(x + q * cs, gyA); ctx.stroke(); }
          for (let q = 1; q < rows; q += 1) { ctx.beginPath(); ctx.moveTo(x, ty + q * (h / rows)); ctx.lineTo(x + w, ty + q * (h / rows)); ctx.stroke(); } ctx.restore(); }
        tops.push([x + w / 2, ty, tc + 99]); return;
      }
      const ch = h / rows, N = cols * rows, fd = it.fill || 0.9;
      for (let i = 0; i < N; i++) {                                               // 칩이 아래 줄부터 채워짐
        const r = Math.floor(i / cols), q = i % cols, st = tc + (i / N) * fd, f = seg(age, st, st + 0.18); if (f <= 0) continue;
        const cx = x + q * cs, cy = gyA - (r + 1) * ch;
        ctx.save(); ctx.globalAlpha *= f; ctx.fillStyle = 'rgba(12,22,34,0.9)'; ctx.fillRect(cx + 1.5, cy + 1.5, cs - 3, ch - 3);
        ctx.strokeStyle = 'rgba(214,232,244,0.85)'; ctx.lineWidth = cs > 30 ? 2 : 1.2; ctx.strokeRect(cx + 1.5, cy + 1.5, cs - 3, ch - 3);
        if (cs > 24) { ctx.strokeStyle = 'rgba(232,199,90,0.8)'; ctx.strokeRect(cx + cs * 0.32, cy + ch * 0.32, cs * 0.36, ch * 0.36); } else { ctx.fillStyle = 'rgba(232,199,90,0.75)'; ctx.fillRect(cx + cs * 0.35, cy + ch * 0.35, cs * 0.3, ch * 0.3); }
        ctx.restore();
      }
      const pf = seg(age, tc + fd, tc + fd + 0.3);                                 // 윗면 (발판)
      if (pf > 0) { ctx.save(); chalk(ctx, 6, GOLD); glowGold(ctx, 12); ctx.beginPath(); ctx.moveTo(x - 10, ty); ctx.lineTo(x - 10 + (w + 20) * pf, ty); ctx.stroke(); ctx.restore(); }
      tops.push([x + w / 2, ty, tc + fd + 0.2]);
    });
    let pos = null, prev = null, tj = -1;                                         // 분필 사람: 가장 최근에 생긴 발판 위로 뛰어오름
    tops.forEach((q, j) => { if (age >= q[2]) { prev = pos; pos = q; tj = q[2]; } });
    if (pos) {
      const u = prev ? E.inOutSine(seg(age, tj, tj + 0.6)) : 1, x = prev ? M.lerp(prev[0], pos[0], u) : pos[0], y = prev ? M.lerp(prev[1], pos[1], u) - Math.sin(u * Math.PI) * 80 : pos[1];
      ctx.save(); chalk(ctx, 4, '#f3efe6'); stick(ctx, x, y - 3, it.man || 1.2); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg1_steps = 0.01;

  // ---------------------------------------------------------------- 작은 연구소 (분필 건물): draw · lit 창에 불 · door 문이 열리고 빛이 쏟아짐 · paper 문에서 종이 한 장이 날아옴. (0,0) = 바닥 가운데
  D.nxg1_lab = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = 300, h = 210, dr = it.draw || 1.4, p = E.inOutSine(seg(age, 0, dr));
    const tl = tt(info, it.lit, dr), td = tt(info, it.door, 99), tp = tt(info, it.paper, 99), L = seg(age, tl, tl + 0.8), Dd = E.inOutSine(seg(age, td, td + 1.0));
    ctx.save();
    if (Dd > 0) {                                                                 // 문에서 땅으로 쏟아지는 빛
      const g = ctx.createLinearGradient(0, 0, 0, 260); g.addColorStop(0, `rgba(255,224,160,${0.55 * Dd})`); g.addColorStop(1, 'rgba(255,224,160,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-34, 0); ctx.lineTo(34, 0); ctx.lineTo(150, 260); ctx.lineTo(-150, 260); ctx.closePath(); ctx.fill();
      const R = M.rng(9); for (let q = 0; q < 30; q++) { const u = (t * 0.18 + R()) % 1, x = (R() - 0.5) * 60 + (R() - 0.5) * 300 * u, y = -40 - u * 260;
        ctx.fillStyle = `rgba(255,226,160,${0.8 * Dd * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(x, y, 1.5 + R() * 2, 0, TAU); ctx.fill(); }
    }
    ctx.fillStyle = `rgba(16,18,22,${0.85 * p})`; ctx.fillRect(-w / 2, -h, w, h); ctx.beginPath(); ctx.moveTo(-w / 2 - 20, -h); ctx.lineTo(0, -h - 110); ctx.lineTo(w / 2 + 20, -h); ctx.closePath(); ctx.fill();
    chalk(ctx, 4);
    drawPaths(ctx, [[[-w / 2 - 140, 0], [w / 2 + 140, 0]], [[-w / 2, 0], [-w / 2, -h], [w / 2, -h], [w / 2, 0]], [[-w / 2 - 20, -h], [0, -h - 110], [w / 2 + 20, -h]],
      [[-34, 0], [-34, -112], [34, -112], [34, 0]], [[-120, -170], [-60, -170], [-60, -125], [-120, -125], [-120, -170]], [[60, -170], [120, -170], [120, -125], [60, -125], [60, -170]], [[70, -h - 40], [70, -h - 82], [96, -h - 82], [96, -h - 56]]], p);
    ctx.shadowBlur = 0;
    if (L > 0) {                                                                  // 창 하나에 불
      const fl = 0.9 + 0.1 * Math.sin(t * 5);
      const g = ctx.createRadialGradient(-90, -148, 0, -90, -148, 150); g.addColorStop(0, `rgba(255,224,160,${0.45 * L * fl})`); g.addColorStop(1, 'rgba(255,224,160,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(-90, -148, 150, 0, TAU); ctx.fill();
      ctx.fillStyle = `rgba(255,226,160,${0.92 * L * fl})`; ctx.fillRect(-118, -168, 56, 41);
      ctx.strokeStyle = 'rgba(16,18,22,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-90, -168); ctx.lineTo(-90, -127); ctx.moveTo(-118, -148); ctx.lineTo(-62, -148); ctx.stroke();
    }
    if (Dd > 0) {                                                                 // 문이 안쪽으로 열림 (빛 사각형이 넓어짐)
      ctx.fillStyle = `rgba(255,232,180,${0.95 * Dd})`; ctx.fillRect(-32, -110, 64 * Dd, 110);
      ctx.fillStyle = 'rgba(16,18,22,0.95)'; ctx.fillRect(-32 + 64 * Dd, -110, 64 * (1 - Dd), 110);
      ctx.strokeStyle = CH; ctx.lineWidth = 3; ctx.strokeRect(-32 + 64 * Dd, -110, Math.max(2, 64 * (1 - Dd)), 110);
    }
    const pp = seg(age, tp, tp + 1.2);
    if (pp > 0) {                                                                 // 종이 한 장이 문에서 날아옴 (커지며 앞으로)
      const e = E.inCubic(pp), sc = 0.3 + e * 3.2, y = -60 - e * 140;
      ctx.save(); ctx.translate(Math.sin(pp * 5) * 20 * (1 - e), y); ctx.rotate(Math.sin(pp * 6) * 0.25 * (1 - e)); ctx.scale(sc, sc);
      ctx.fillStyle = 'rgba(239,232,216,0.95)'; ctx.shadowBlur = 20; ctx.shadowColor = 'rgba(255,224,160,0.8)'; ctx.fillRect(-26, -34, 52, 68); ctx.shadowBlur = 0;
      ctx.fillStyle = 'rgba(40,42,48,0.7)'; for (let q = 0; q < 6; q++) ctx.fillRect(-18, -24 + q * 9, q === 0 ? 30 : 36 - (q % 3) * 6, 2.5); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg1_lab = 0.01;

  // ---------------------------------------------------------------- 흩어진 작은 빛(스타트업들)이 go 에 한 점으로 모여 빛나는 핵이 됨 · grow 에 커짐 · red 에 붉게 (절대 좌표: c = [x, y])
  D.nxg1_swarm = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, C = [it.c[0] - ox, it.c[1] - oy], n = it.n || 260, R = M.rng(it.seed || 21);
    const tg = tt(info, it.go, 99), tgr = tt(info, it.grow, 99), tr = tt(info, it.red, 99), a = Math.min(1, age / 0.8);
    let got = 0;
    ctx.save(); ctx.globalAlpha *= a;
    for (let i = 0; i < n; i++) {
      const x0 = 80 + R() * 1760 - ox, y0 = 70 + R() * 700 - oy, dl = R() * 1.6, sp = 1.0 + R() * 0.8, bend = (R() - 0.5) * 600, ph = R() * 6, sz = 2.2 + R() * 3.2;
      const u = E.inOutSine(seg(age, tg + dl, tg + dl + sp)); if (u >= 1) { got++; continue; }
      const mx = (x0 + C[0]) / 2 + bend * 0.5, my = (y0 + C[1]) / 2 - Math.abs(bend) * 0.25, pt = quadPt([x0, y0], [mx, my], C, u);
      const tw = 0.45 + 0.55 * Math.max(0, Math.sin(t * 2.2 + ph));
      if (u <= 0) { const gg = ctx.createRadialGradient(pt[0], pt[1], 0, pt[0], pt[1], sz * 4); gg.addColorStop(0, `rgba(255,226,170,${0.35 * tw})`); gg.addColorStop(1, 'rgba(255,226,170,0)'); ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(pt[0], pt[1], sz * 4, 0, TAU); ctx.fill(); }
      ctx.fillStyle = `rgba(255,${226 - 40 * u},${170 - 60 * u},${(0.75 + 0.25 * u) * (u > 0 ? 1 : tw)})`; ctx.beginPath(); ctx.arc(pt[0], pt[1], sz * (1 + u * 0.5), 0, TAU); ctx.fill();
      if (u > 0.05) { ctx.strokeStyle = `rgba(255,214,140,${0.25 * u})`; ctx.lineWidth = sz; const q2 = quadPt([x0, y0], [mx, my], C, Math.max(0, u - 0.05)); ctx.beginPath(); ctx.moveTo(q2[0], q2[1]); ctx.lineTo(pt[0], pt[1]); ctx.stroke(); }
    }
    const fr = got / n, gr = E.inOutSine(seg(age, tgr, tgr + 2.0)), rd = seg(age, tr, tr + 1.2);
    if (fr > 0) {
      const Rr = (it.r || 70) * (0.4 + 0.6 * Math.sqrt(fr)) * (1 + 1.9 * gr), pul = 0.92 + 0.08 * Math.sin(t * 2.4);
      const c1 = `${255},${Math.round(M.lerp(236, 150, rd))},${Math.round(M.lerp(190, 130, rd))}`, c2 = `${Math.round(M.lerp(232, 208, rd))},${Math.round(M.lerp(199, 101, rd))},${Math.round(M.lerp(90, 91, rd))}`;
      const g = ctx.createRadialGradient(C[0], C[1], 0, C[0], C[1], Rr * 3); g.addColorStop(0, `rgba(${c1},${0.85 * pul})`); g.addColorStop(0.3, `rgba(${c2},${0.35 * pul})`); g.addColorStop(1, `rgba(${c2},0)`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(C[0], C[1], Rr * 3, 0, TAU); ctx.fill();
      for (let q = 0; q < 3; q++) { ctx.save(); ctx.translate(C[0], C[1]); ctx.rotate(t * (0.15 + q * 0.07) * (q % 2 ? -1 : 1)); ctx.scale(1, 0.3 + q * 0.12); ctx.strokeStyle = `rgba(${c2},0.4)`; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.arc(0, 0, Rr * (1.2 + q * 0.3), 0, TAU); ctx.stroke(); ctx.restore(); }
      ctx.fillStyle = `rgba(255,246,222,${0.95 * Math.min(1, fr * 2)})`; ctx.beginPath(); ctx.arc(C[0], C[1], Rr * 0.3, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxg1_swarm = 0.01;

  // ---------------------------------------------------------------- 금빛 사슬: (0,0)~(len,0) 고리들. brk 에 가운데가 끊어지고 두 토막이 아래로 처지며 떨어져 사라짐
  D.nxg1_chain = (ctx, it, k, age, info) => {
    const len = it.len || 900, lw = it.lw || 46, n = 2 * Math.round(len / (lw * 0.78) / 2), tb = tt(info, it.brk, 99), dr = it.draw || 0.8;
    const b = Math.max(0, age - tb), sw = b > 0 ? Math.min(1.3, b * b * 3.0) : 0, fall = b > 0.45 ? (b - 0.45) * (b - 0.45) * 1100 : 0, fa = b > 0 ? 1 - seg(b, 0.8, 1.5) : 1;
    if (fa <= 0) return;
    ctx.save(); ctx.globalAlpha *= fa;
    for (let i = 0; i < n; i++) {
      const f = seg(age, (i / n) * dr, (i / n) * dr + 0.15); if (f <= 0) continue;
      const left = i < n / 2, d = left ? (i + 0.5) * (len / n) : (n - i - 0.5) * (len / n);   // 각 토막의 고정점(왼쪽 끝 · 오른쪽 끝)에서 거리
      const x = left ? Math.cos(sw) * d : len - Math.cos(sw) * d, y = Math.sin(sw) * d + fall;
      ctx.save(); ctx.translate(x, y); ctx.rotate(left ? sw : -sw); ctx.globalAlpha *= f;
      ctx.strokeStyle = GOLD; ctx.lineWidth = i % 2 ? 4 : 5; glowGold(ctx, 10);
      ctx.beginPath(); if (i % 2) ctx.ellipse(0, 0, lw * 0.5, 4, 0, 0, TAU); else ctx.ellipse(0, 0, lw * 0.5, lw * 0.3, 0, 0, TAU); ctx.stroke();
      ctx.restore();
    }
    if (b > 0 && b < 0.5) { const g = ctx.createRadialGradient(len / 2, 0, 0, len / 2, 0, 120); g.addColorStop(0, `rgba(255,240,200,${0.9 * (1 - b / 0.5)})`); g.addColorStop(1, 'rgba(255,240,200,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(len / 2, 0, 120, 0, TAU); ctx.fill(); }
    ctx.restore();
  };
  X.SELF.nxg1_chain = 0.01;

  // ---------------------------------------------------------------- 사람들 줄: n 명의 작은 분필 사람, lit 에 가운데부터 바깥으로 금빛이 번짐. (0,0) = 줄 가운데 발
  D.nxg1_crowd = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 40, w = it.w || 1500, tl = tt(info, it.lit, 99), a = E.outCubic(seg(age, 0, 0.8)), R = M.rng(it.seed || 4);
    ctx.save(); ctx.globalAlpha *= a;
    for (let i = 0; i < n; i++) {
      const x = -w / 2 + (w * (i + 0.5)) / n + (R() - 0.5) * 10, s = 0.7 + R() * 0.35, d = Math.abs(x) / (w / 2), f = seg(age, tl + d * 1.2, tl + d * 1.2 + 0.5);
      if (f > 0) { const g = ctx.createRadialGradient(x, -40 * s, 0, x, -40 * s, 70 * s); g.addColorStop(0, `rgba(255,220,150,${0.35 * f})`); g.addColorStop(1, 'rgba(255,220,150,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, -40 * s, 70 * s, 0, TAU); ctx.fill(); }
      ctx.strokeStyle = f > 0 ? `rgba(${Math.round(M.lerp(239, 255, f))},${Math.round(M.lerp(232, 214, f))},${Math.round(M.lerp(216, 140, f))},0.95)` : 'rgba(239,232,216,0.55)';
      ctx.lineWidth = 3; ctx.lineCap = 'round'; ctx.shadowBlur = f > 0 ? 8 : 0; ctx.shadowColor = 'rgba(255,214,140,0.8)';
      stick(ctx, x, -f * 6, s);
    }
    ctx.restore();
  };
  X.SELF.nxg1_crowd = 0.01;

  // ---------------------------------------------------------------- 약속의 항아리: 분필 유리병, drops [[시작 x, 시작 y, cue]] (조각 기준) 마다 금화가 떨어져 쌓임 (점선 = 아직 약속)
  D.nxg1_jar = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 260, h = it.h || 330, p = E.inOutSine(seg(age, 0, it.draw || 1.0));
    ctx.save(); chalk(ctx, 4);
    drawPaths(ctx, [[[-w * 0.3, -h], [-w * 0.3, -h + 30], [-w / 2, -h + 80], [-w / 2, -20], [-w / 2 + 20, 0], [w / 2 - 20, 0], [w / 2, -20], [w / 2, -h + 80], [w * 0.3, -h + 30], [w * 0.3, -h]], [[-w * 0.34, -h], [w * 0.34, -h]]], p);
    ctx.shadowBlur = 0;
    const drops = it.drops || [], per = it.per || 3;
    let level = 0;
    drops.forEach(([fx, fy, c, dd], j) => {
      const tc = tt(info, c, 99) + (dd || 0);
      for (let q = 0; q < per; q++) {
        const st = tc + q * 0.12, f = seg(age, st, st + 0.55); if (f <= 0) continue;
        const idx = j * per + q, row = Math.floor(idx / 3), col = idx % 3, tx = -w * 0.28 + col * w * 0.28 + (row % 2 ? 14 : -6), ty = -18 - row * 20;
        const e = E.inCubic(f), x = M.lerp(fx, tx, e), y = M.lerp(fy, ty, e) - Math.sin(e * Math.PI) * 60;
        ctx.save(); ctx.translate(x, y); ctx.fillStyle = `rgba(232,199,90,${0.2 + 0.15 * f})`; ctx.beginPath(); ctx.ellipse(0, 0, 32, 10, 0, 0, TAU); ctx.fill();
        ctx.setLineDash(it.promise ? [7, 5] : []); ctx.strokeStyle = GOLD; ctx.lineWidth = 3; glowGold(ctx, 10); ctx.stroke(); ctx.restore();
        if (f >= 1) level = Math.max(level, row + 1);
      }
    });
    ctx.restore();
  };
  X.SELF.nxg1_jar = 0.01;

  // ---------------------------------------------------------------- 알렉스넷 그림 (분필 입체 판들): 입력 사진 → 합성곱 판 다섯 → 완전 연결 셋. draw cue 부터 왼→오로, flow cue 에 빛이 지나감. (0,0) = 왼쪽 가운데
  function cuboid(ctx, x, w, h, d) {                                             // 앞면 (x ~ x+w, 높이 h) + 위·옆 (깊이 d, 비스듬히)
    const dx = d * 0.55, dy = -d * 0.4;
    ctx.beginPath(); ctx.rect(x, -h / 2, w, h);
    ctx.moveTo(x, -h / 2); ctx.lineTo(x + dx, -h / 2 + dy); ctx.lineTo(x + w + dx, -h / 2 + dy); ctx.lineTo(x + w, -h / 2);
    ctx.moveTo(x + w + dx, -h / 2 + dy); ctx.lineTo(x + w + dx, h / 2 + dy); ctx.lineTo(x + w, h / 2); ctx.stroke();
  }
  D.nxg1_alex = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, td = tt(info, it.draw, 0), tf = tt(info, it.flow, 99), L = it.layers || [[0, 200, 200, 200, 'in'], [230, 26, 170, 120], [330, 36, 130, 160], [440, 44, 90, 200], [560, 44, 90, 200], [680, 36, 90, 160], [820, 14, 230, 14], [890, 14, 230, 14], [960, 14, 110, 14]];
    ctx.save();
    L.forEach(([x, w, h, d, kind], i) => {
      const f = E.outCubic(seg(age, td + i * 0.22, td + i * 0.22 + 0.5)); if (f <= 0) return;
      ctx.save(); ctx.globalAlpha *= f; ctx.translate(0, (1 - f) * 20);
      if (kind === 'in') {                                                        // 입력: 사진 한 장 (안에 작은 배 그림)
        ctx.fillStyle = 'rgba(20,22,26,0.8)'; ctx.fillRect(x, -h / 2, w, h); chalk(ctx, 3.5); cuboid(ctx, x, w, h, 10);
        ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x + w * 0.2, h * 0.12); ctx.lineTo(x + w * 0.8, h * 0.12); ctx.lineTo(x + w * 0.7, h * 0.26); ctx.lineTo(x + w * 0.3, h * 0.26); ctx.closePath();
        ctx.moveTo(x + w * 0.5, h * 0.12); ctx.lineTo(x + w * 0.5, -h * 0.3); ctx.lineTo(x + w * 0.72, h * 0.06); ctx.lineTo(x + w * 0.5, h * 0.06); ctx.moveTo(x + w * 0.1, h * 0.34); ctx.quadraticCurveTo(x + w * 0.3, h * 0.28, x + w * 0.5, h * 0.34); ctx.quadraticCurveTo(x + w * 0.7, h * 0.4, x + w * 0.9, h * 0.34); ctx.stroke();
      } else { ctx.fillStyle = 'rgba(20,22,26,0.7)'; ctx.fillRect(x, -h / 2, w, h); chalk(ctx, 3); cuboid(ctx, x, w, h, d);
        if (i < 6) { ctx.lineWidth = 1.2; ctx.strokeStyle = 'rgba(239,232,216,0.35)'; for (let q = 1; q < 4; q++) { ctx.beginPath(); ctx.moveTo(x + (w * q) / 4, -h / 2); ctx.lineTo(x + (w * q) / 4, h / 2); ctx.stroke(); } } }
      ctx.restore();
      if (i > 0 && f >= 1) { const [px, pw] = L[i - 1]; ctx.save(); ctx.strokeStyle = 'rgba(239,232,216,0.28)'; ctx.lineWidth = 1.4; ctx.setLineDash([4, 6]);
        ctx.beginPath(); ctx.moveTo(px + pw + 6, 0); ctx.lineTo(x - 4, 0); ctx.stroke(); ctx.restore(); }
    });
    if (age > tf) {                                                               // 신호가 판들을 지나감
      const R = M.rng(3), last = L[L.length - 1], X1 = last[0] + last[1] + 40;
      for (let q = 0; q < 26; q++) { const u = (t * 0.45 + R()) % 1, x = M.lerp(L[0][0] + L[0][1] * 0.5, X1, u), y = (R() - 0.5) * 120 * (1 - u * 0.8);
        ctx.fillStyle = `rgba(255,214,130,${0.9 * Math.sin(u * Math.PI) * seg(age, tf, tf + 0.5)})`; ctx.beginPath(); ctx.arc(x, y, 3, 0, TAU); ctx.fill(); }
    }
    ctx.restore();
  };
  X.SELF.nxg1_alex = 0.01;

  // ---------------------------------------------------------------- 천 칸 벽 (40 × 25 = 1,000): draw 에 칸이 그려지고 · sort 에 빛 알갱이가 from 에서 날아와 칸을 하나씩 켬 · red [개수, cue] 칸이 붉게 · win 에 금빛 테
  D.nxg1_wall = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, cols = it.cols || 40, rows = it.rows || 25, cs = it.cs || 18, W = cols * cs, H = rows * cs, td = tt(info, it.draw, 0), x0 = -W / 2, y0 = -H / 2;
    const N = cols * rows, R = M.rng(it.seed || 77), perm = Array.from({ length: N }, (_, i) => i);
    for (let i = N - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [perm[i], perm[j]] = [perm[j], perm[i]]; }
    const ts = tt(info, it.sort, 99), rate = it.rate || 60, nLit = it.sort != null ? Math.max(0, Math.min(it.maxLit || 400, Math.floor((age - ts) * rate))) : 0;
    const red = it.red ? [it.red[0], tt(info, it.red[1], 99)] : null, nRed = red ? Math.max(0, Math.min(red[0], Math.floor(red[0] * seg(age, red[1], red[1] + (it.rdur || 1.4))))) : 0;
    const state = new Uint8Array(N); for (let i = 0; i < nLit; i++) state[perm[i]] = 1; for (let i = 0; i < nRed; i++) state[perm[N - 1 - i]] = 2;
    ctx.save();
    for (let i = 0; i < N; i++) {
      const c = i % cols, r = Math.floor(i / cols), f = seg(age, td + ((c + r) / (cols + rows)) * 1.2, td + ((c + r) / (cols + rows)) * 1.2 + 0.25); if (f <= 0) continue;
      const x = x0 + c * cs, y = y0 + r * cs;
      if (state[i] === 2) { ctx.fillStyle = 'rgba(208,101,91,0.92)'; ctx.fillRect(x + 1.5, y + 1.5, cs - 3, cs - 3); }
      else if (state[i] === 1) { ctx.fillStyle = 'rgba(232,199,90,0.75)'; ctx.fillRect(x + 1.5, y + 1.5, cs - 3, cs - 3); }
      else { ctx.strokeStyle = `rgba(${it.cell || '239,232,216'},${0.42 * f})`; ctx.lineWidth = 1.2; ctx.strokeRect(x + 1.5, y + 1.5, cs - 3, cs - 3); }
    }
    if (it.sort != null && age > ts && it.from) {                                // 날아드는 빛 알갱이
      const fx = it.from[0], fy = it.from[1];
      for (let q = 0; q < 10; q++) { const i = nLit + q; if (i >= Math.min(N, it.maxLit || 400)) break; const c = perm[i] % cols, r = Math.floor(perm[i] / cols), u = 1 - q / 10;
        const tx = x0 + c * cs + cs / 2, ty = y0 + r * cs + cs / 2, pt = quadPt([fx, fy], [(fx + tx) / 2, Math.min(fy, ty) - 80], [tx, ty], u);
        ctx.fillStyle = `rgba(255,232,170,${0.9 * u})`; ctx.beginPath(); ctx.arc(pt[0], pt[1], 3.5, 0, TAU); ctx.fill(); }
    }
    const tw = tt(info, it.win, 99), wf = seg(age, tw, tw + 0.6);
    if (wf > 0) { ctx.strokeStyle = GOLD; ctx.lineWidth = 5; glowGold(ctx, 18); ctx.beginPath(); ctx.rect(x0 - 12, y0 - 12, W + 24, H + 24); ctx.setLineDash([(2 * (W + H) + 96) * wf, 9999]); ctx.stroke(); }
    ctx.restore();
  };
  X.SELF.nxg1_wall = 0.01;

  // ---------------------------------------------------------------- 날짜가 흐름: n 개의 해 궤적(반원)이 at 부터 차례로 그려지고 해가 지나감. 마지막 dash 개는 점선 (닷새에서 엿새)
  D.nxg1_days = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 6, r = it.r || 70, gap = it.gap || 12, ta = tt(info, it.at, 0), step = it.step || 0.32, dash = it.dash || 1, W = n * 2 * r + (n - 1) * gap;
    ctx.save();
    for (let i = 0; i < n; i++) {
      const cx = -W / 2 + r + i * (2 * r + gap), st = ta + i * step, u = E.inOutSine(seg(age, st, st + 0.6)); if (u <= 0) continue;
      const ghost = i >= n - dash;
      ctx.save(); ctx.strokeStyle = ghost ? 'rgba(232,199,90,0.7)' : 'rgba(239,232,216,0.85)'; ctx.lineWidth = 3; if (ghost) ctx.setLineDash([8, 7]);
      ctx.beginPath(); ctx.arc(cx, 0, r, Math.PI, Math.PI + Math.PI * u); ctx.stroke(); ctx.setLineDash([]);
      ctx.beginPath(); ctx.moveTo(cx - r - 4, 0); ctx.lineTo(cx + r + 4, 0); ctx.stroke();
      const a = Math.PI + Math.PI * u, sx = cx + Math.cos(a) * r, sy = Math.sin(a) * r;
      const g = ctx.createRadialGradient(sx, sy, 0, sx, sy, 26); g.addColorStop(0, ghost ? 'rgba(232,199,90,0.6)' : 'rgba(255,240,200,1)'); g.addColorStop(1, 'rgba(255,214,130,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(sx, sy, 26, 0, TAU); ctx.fill();
      if (!ghost) { ctx.fillStyle = GOLD; ctx.beginPath(); ctx.arc(sx, sy, 8, 0, TAU); ctx.fill(); } else { ctx.strokeStyle = GOLD; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(sx, sy, 8, 0, TAU); ctx.stroke(); }
      ctx.restore();
    }
    ctx.restore(); void t;
  };
  X.SELF.nxg1_days = 0.01;

  // ---------------------------------------------------------------- 분필 모래시계: 위쪽에 칩·책(데이터)이 담겨 있고 flow 에 금빛 모래가 떨어져 아래에 쌓임. (0,0) = 가운데 잘록한 곳
  D.nxg1_glass = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 260, h = it.h || 300, p = E.inOutSine(seg(age, 0, it.draw || 1.0)), tf = tt(info, it.flow, 99), fl = seg(age, tf, tf + (it.fdur || 4.0));
    ctx.save(); chalk(ctx, 4);
    drawPaths(ctx, [[[-w / 2 - 20, -h - 14], [w / 2 + 20, -h - 14]], [[-w / 2 - 20, h + 14], [w / 2 + 20, h + 14]],
      [[-w / 2, -h], [-w / 2, -h * 0.72], [-12, -16], [-12, 16], [-w / 2, h * 0.72], [-w / 2, h]], [[w / 2, -h], [w / 2, -h * 0.72], [12, -16], [12, 16], [w / 2, h * 0.72], [w / 2, h]]], p);
    ctx.shadowBlur = 0;
    const top = 1 - fl;                                                          // 위쪽 내용물 (칩·책 줄) — 줄어듦
    if (p > 0.6 && top > 0) {
      ctx.save(); ctx.beginPath(); ctx.moveTo(-w / 2 + 6, -h + 6); ctx.lineTo(w / 2 - 6, -h + 6); ctx.lineTo(w / 2 - 6, -h * 0.72); ctx.lineTo(10, -14); ctx.lineTo(-10, -14); ctx.lineTo(-w / 2 + 6, -h * 0.72); ctx.closePath(); ctx.clip();
      const lev = M.lerp(-16, -h + 20, top);
      ctx.beginPath(); ctx.rect(-w, lev, 2 * w, h); ctx.clip();
      for (let r = 0; r < 9; r++) for (let c = 0; c < 6; c++) { const x = -w / 2 + 14 + c * ((w - 28) / 6), y = -h + 16 + r * 32;
        if ((r + c) % 3 === 0) { ctx.strokeStyle = 'rgba(232,199,90,0.85)'; ctx.lineWidth = 2; ctx.strokeRect(x + 4, y + 4, 22, 22); ctx.strokeRect(x + 10, y + 10, 10, 10); }
        else { ctx.strokeStyle = 'rgba(239,232,216,0.7)'; ctx.lineWidth = 2; ctx.strokeRect(x + 2, y + 8, 30, 14); ctx.beginPath(); ctx.moveTo(x + 6, y + 15); ctx.lineTo(x + 26, y + 15); ctx.stroke(); } }
      ctx.restore();
    }
    if (fl > 0 && fl < 1) {                                                       // 떨어지는 모래
      const R = M.rng(6); for (let q = 0; q < 30; q++) { const u = (t * 1.4 + R()) % 1, y = M.lerp(-10, h * (1 - 0.55 * fl) - 10, u);
        ctx.fillStyle = 'rgba(255,214,130,0.9)'; ctx.beginPath(); ctx.arc((R() - 0.5) * 5, y, 2, 0, TAU); ctx.fill(); }
    }
    if (fl > 0) {                                                                 // 아래에 쌓이는 금빛 더미
      const ph = h * 0.62 * fl;
      ctx.fillStyle = 'rgba(232,199,90,0.55)'; ctx.strokeStyle = GOLD; ctx.lineWidth = 2.5; glowGold(ctx, 12);
      ctx.beginPath(); ctx.moveTo(-w / 2 + 6, h); ctx.lineTo(-w / 2 + 6, h - ph * 0.45); ctx.quadraticCurveTo(0, h - ph * 1.25, w / 2 - 6, h - ph * 0.45); ctx.lineTo(w / 2 - 6, h); ctx.closePath(); ctx.fill(); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.nxg1_glass = 0.01;
})();
