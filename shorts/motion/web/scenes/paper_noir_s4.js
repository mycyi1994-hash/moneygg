// 오픈AI 편 쇼츠 4 전용 맞춤 그림 조각 (이름은 반드시 nxs4_ 로 시작) — 세로 1080×1920, 화면 절대 좌표 (조각 위치는 보통 0, 0)
//   nxs4_ground  세로 패널용 원근 밤 들판 (지평선 hy → 바닥 bot) — nx_ground 를 세로에 맞게 복사
//   nxs4_steps   칩 계단 (로그): 같은 높이를 오르는데 받침 칩 더미가 10배씩 — nxg1_steps 를 세로에 맞게 복사 (바닥선 gx0~gx1)
//   nxs4_bubble  분필 말풍선: 테두리가 한 획으로 그려지고 꼬리가 붙음, strike(cue|초)에 안쪽에 붉은 줄
//   nxs4_tower   칩 판을 쌓은 탑 (nxg5_monolith 를 고쳐 복사): 0초부터 칩 판이 위에서 떨어져 한 장씩 쌓이며 자람 · set 에 뒤로 해가 짐 · dawn 에 해가 떠오름
//   nxs4_gpus    원근 들판 위 GPU 불빛 격자: at 에 한 점에서 물결처럼 퍼지며 켜짐 (멀수록 작게)
//   nxs4_ladder  세로 전용 '한 칸 = 자원 ×10': 위로 갈수록 넓어지는 칩 층 (1 → 10 → 100), 분필 사람이 한 층씩 뛰어오름
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
  const chalk = (ctx, w, col) => { ctx.strokeStyle = col || 'rgba(239,232,216,0.92)'; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 9; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const glowGold = (ctx, b) => { ctx.shadowBlur = b == null ? 16 : b; ctx.shadowColor = 'rgba(255,212,130,0.85)'; };
  const glow = (ctx, x, y, r, rgb, a) => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const plen = (ps) => { let l = 0; for (let i = 1; i < ps.length; i++) l += Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]); return l; };
  function drawPaths(ctx, paths, p) {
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

  // ---------------------------------------------------------------- 세로 패널 원근 밤 들판
  // it: hy 지평선 · bot 바닥 · vx 소실점 x (화면 절대, 조각 위치 0,0) · speed · a · color
  D.nxs4_ground = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, a = (it.a == null ? 1 : it.a) * Math.min(1, age / (it.fin || 1.0));
    const ox = it.x || 0, oy = it.y || 0, hy = (it.hy == null ? 900 : it.hy) - oy, bot = (it.bot == null ? 1390 : it.bot) - oy, vx = (it.vx == null ? 540 : it.vx) - ox;
    const W2 = 1600, col = it.color || '214,205,186', depth = bot - hy;
    ctx.save(); ctx.globalAlpha *= a; ctx.lineWidth = 1.2;
    const g = ctx.createLinearGradient(0, hy - 160, 0, hy + 20);
    g.addColorStop(0, 'rgba(255,214,150,0)'); g.addColorStop(1, 'rgba(255,214,150,0.08)');
    ctx.fillStyle = g; ctx.fillRect(vx - W2, hy - 160, W2 * 2, 180);
    ctx.strokeStyle = `rgba(${col},0.4)`; ctx.beginPath(); ctx.moveTo(vx - W2, hy); ctx.lineTo(vx + W2, hy); ctx.stroke();
    for (let i = -12; i <= 12; i++) {
      const xb = vx + i * 110; ctx.strokeStyle = `rgba(${col},${0.10 + 0.06 * (1 - Math.abs(i) / 12)})`;
      ctx.beginPath(); ctx.moveTo(vx + (xb - vx) * 0.03, hy); ctx.lineTo(xb + (xb - vx) * 1.4 * depth / 290, bot); ctx.stroke();
    }
    const sp = it.speed == null ? 0.06 : it.speed;
    for (let j = 0; j < 12; j++) {
      const u = ((j / 12 + t * sp) % 1), d = Math.pow(u, 2.2), y = hy + d * depth;
      ctx.strokeStyle = `rgba(${col},${0.04 + 0.18 * d})`; ctx.beginPath(); ctx.moveTo(vx - W2, y); ctx.lineTo(vx + W2, y); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.nxs4_ground = 0.01;

  // ---------------------------------------------------------------- 칩 계단 (세로판)
  // steps [[x, 윗면 y, 열, 행, 칸 크기, cue, ghost]] (화면 절대, 바닥 = ground) · gx0 gx1 바닥선 · man 분필 사람 크기 · fill 채우는 시간
  function stick(ctx, x, y, s) {
    ctx.beginPath(); ctx.arc(x, y - 58 * s, 11 * s, 0, TAU); ctx.moveTo(x, y - 47 * s); ctx.lineTo(x, y - 20 * s); ctx.moveTo(x, y - 20 * s); ctx.lineTo(x - 10 * s, y);
    ctx.moveTo(x, y - 20 * s); ctx.lineTo(x + 10 * s, y); ctx.moveTo(x, y - 40 * s); ctx.lineTo(x + 14 * s, y - 56 * s); ctx.moveTo(x, y - 40 * s); ctx.lineTo(x - 13 * s, y - 28 * s); ctx.stroke();
  }
  D.nxs4_steps = (ctx, it, k, age, info) => {
    const ox = it.x || 0, oy = it.y || 0, gyA = it.ground || 1240, steps = it.steps || [];
    ctx.save(); ctx.translate(-ox, -oy);
    chalk(ctx, 3, 'rgba(214,232,244,0.7)'); ctx.shadowColor = 'rgba(160,200,230,0.3)'; ctx.beginPath(); ctx.moveTo(it.gx0 || 80, gyA); ctx.lineTo(it.gx1 || 1000, gyA); ctx.stroke(); ctx.shadowBlur = 0;
    const tops = [];
    steps.forEach(([x, ty, cols, rows, cs, c, ghost]) => {
      const tc = tt(info, c, 99), w = cols * cs, h = gyA - ty;
      if (ghost) {
        const u = E.inOutSine(seg(age, tc, tc + 1.0)); if (u <= 0) return;
        ctx.save(); ctx.setLineDash([12, 10]); chalk(ctx, 3, 'rgba(232,199,90,0.9)'); glowGold(ctx, 10);
        drawPaths(ctx, [[[x, gyA], [x, ty], [x + w, ty], [x + w, gyA]]], u); ctx.restore();
        const g2 = seg(age, tc + 0.6, tc + 1.6);
        if (g2 > 0) { ctx.save(); ctx.globalAlpha *= g2 * 0.5; ctx.strokeStyle = 'rgba(214,232,244,0.35)'; ctx.lineWidth = 1;
          for (let q = 1; q < cols; q += 1) { ctx.beginPath(); ctx.moveTo(x + q * cs, ty + 4); ctx.lineTo(x + q * cs, gyA); ctx.stroke(); }
          for (let q = 1; q < rows; q += 1) { ctx.beginPath(); ctx.moveTo(x, ty + q * (h / rows)); ctx.lineTo(x + w, ty + q * (h / rows)); ctx.stroke(); } ctx.restore(); }
        tops.push([x + w / 2, ty, tc + 99]); return;
      }
      const ch = h / rows, N = cols * rows, fd = it.fill || 0.9;
      for (let i = 0; i < N; i++) {
        const r = Math.floor(i / cols), q = i % cols, st = tc + (i / N) * fd, f = seg(age, st, st + 0.18); if (f <= 0) continue;
        const cx = x + q * cs, cy = gyA - (r + 1) * ch;
        ctx.save(); ctx.globalAlpha *= f; ctx.fillStyle = 'rgba(12,22,34,0.9)'; ctx.fillRect(cx + 1.5, cy + 1.5, cs - 3, ch - 3);
        ctx.strokeStyle = 'rgba(214,232,244,0.85)'; ctx.lineWidth = cs > 30 ? 2 : 1.2; ctx.strokeRect(cx + 1.5, cy + 1.5, cs - 3, ch - 3);
        if (cs > 24) { ctx.strokeStyle = 'rgba(232,199,90,0.8)'; ctx.strokeRect(cx + cs * 0.32, cy + ch * 0.32, cs * 0.36, ch * 0.36); } else { ctx.fillStyle = 'rgba(232,199,90,0.75)'; ctx.fillRect(cx + cs * 0.35, cy + ch * 0.35, cs * 0.3, ch * 0.3); }
        ctx.restore();
      }
      const pf = seg(age, tc + fd, tc + fd + 0.3);
      if (pf > 0) { ctx.save(); chalk(ctx, 6, GOLD); glowGold(ctx, 12); ctx.beginPath(); ctx.moveTo(x - 10, ty); ctx.lineTo(x - 10 + (w + 20) * pf, ty); ctx.stroke(); ctx.restore(); }
      tops.push([x + w / 2, ty, tc + fd + 0.2]);
    });
    let pos = null, prev = null, tj = -1;
    tops.forEach((q) => { if (age >= q[2]) { prev = pos; pos = q; tj = q[2]; } });
    if (pos) {
      const u = prev ? E.inOutSine(seg(age, tj, tj + 0.6)) : 1, x = prev ? M.lerp(prev[0], pos[0], u) : pos[0], y = prev ? M.lerp(prev[1], pos[1], u) - Math.sin(u * Math.PI) * 80 : pos[1];
      ctx.save(); chalk(ctx, 4, '#f3efe6'); stick(ctx, x, y - 3, it.man || 1.2); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxs4_steps = 0.01;

  // ---------------------------------------------------------------- 분필 말풍선
  // (x, y) = 가운데. it: rx ry · tail [x, y] (조각 기준 꼬리 끝) · draw · col · strike(cue|초) 붉은 줄 [x0, x1, y] (조각 기준)
  D.nxs4_bubble = (ctx, it, k, age, info) => {
    const rx = it.rx || 380, ry = it.ry || 130, p = E.inOutSine(seg(age, 0, it.draw || 0.9)), tl = it.tail || [-rx * 0.45, ry + 70];
    const N = 64, pts = [];
    const a0 = Math.PI * 0.62, a1 = a0 + TAU - 0.32;                                  // 꼬리 자리를 남기고 한 바퀴
    for (let i = 0; i <= N; i++) { const a = M.lerp(a0, a1, i / N); pts.push([Math.cos(a) * rx, Math.sin(a) * ry]); }
    const tail = [pts[pts.length - 1], tl, pts[0]];
    ctx.save(); ctx.fillStyle = `rgba(14,15,18,${0.55 * p})`; ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, 0, TAU); ctx.fill();
    chalk(ctx, it.width || 3.5, it.col || 'rgba(239,232,216,0.92)'); drawPaths(ctx, [pts.concat(tail.slice(1))], p);
    if (it.strike != null) {
      const ts = tt(info, it.strike, 99), u = E.inOutSine(seg(age, ts, ts + 0.5)), [sx0, sx1, sy] = it.sline || [-rx * 0.7, rx * 0.7, 0];
      if (u > 0) { ctx.strokeStyle = '#d0655b'; ctx.lineWidth = 7; ctx.shadowColor = 'rgba(208,101,91,0.7)'; ctx.shadowBlur = 12; ctx.beginPath(); ctx.moveTo(sx0, sy); ctx.lineTo(M.lerp(sx0, sx1, u), sy - 6 * u); ctx.stroke(); }
    }
    ctx.restore();
  };
  X.SELF.nxs4_bubble = 0.01;
  // ---------------------------------------------------------------- 칩 판을 쌓은 탑 (조각 위치 = 탑 바닥 가운데 = 지평선)
  // it: w · h 다 자란 높이 · grow(cue|초) 자라기 시작 · gdur · h0 처음 높이 · pre 다 자란 채 · set(cue|초) 해가 짐 · dawn(cue|초) 해가 떠오름
  //     sunX sunY 해 자리(조각 기준, sunY = 지평선 위 높이) · sun false 면 해 없음 · hw 지평선 반폭 · ground false 면 땅 어둠·지평선을 그리지 않음 · crown(cue|초) 꼭대기 금빛
  D.nxs4_tower = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 200, hw = it.hw || 520, Hf = it.h || 520, LH = 34;
    const tg = tt(info, it.grow, 0), gu = it.pre ? 1 : E.outCubic(seg(age, tg, tg + (it.gdur || 2.6)));
    const H = M.lerp(it.h0 || 0, Hf, gu);
    const ts = it.set != null ? tt(info, it.set, 1e9) : 1e9, us = E.inOutSine(seg(age, ts, ts + 2.4));
    const td = it.dawn != null ? tt(info, it.dawn, 1e9) : null, ud = td == null ? 0 : E.inOutSine(seg(age, td, td + 2.2));
    const sx = it.sunX == null ? -280 : it.sunX, sY = it.sunY || 360;
    const sy = td != null ? M.lerp(170, -sY, ud) : M.lerp(-sY, 170, us), sunA = td != null ? ud : 1 - us * 0.3;
    const a0 = Math.min(1, age / 0.5);
    ctx.save(); ctx.globalAlpha *= a0;
    if (it.sun !== false && sunA > 0.01) {                                              // 노을 / 새벽빛 + 해 (지평선 위로만)
      glow(ctx, sx, Math.min(sy, 40), 640, '255,170,90', 0.32 * (td != null ? ud : 1 - us * 0.85));
      ctx.save(); ctx.beginPath(); ctx.rect(-hw - 400, -1400, hw * 2 + 800, 1400); ctx.clip();
      glow(ctx, sx, sy, 230, '255,200,120', 0.75 * sunA);
      const g = ctx.createRadialGradient(sx - 18, sy - 18, 8, sx, sy, 78);
      g.addColorStop(0, `rgba(255,246,214,${0.98 * sunA})`); g.addColorStop(0.6, `rgba(255,196,110,${0.95 * sunA})`); g.addColorStop(1, `rgba(232,120,60,${0.85 * sunA})`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(sx, sy, 78, 0, TAU); ctx.fill();
      ctx.strokeStyle = `rgba(255,214,150,${0.18 * sunA})`; ctx.lineWidth = 2;               // 해 둘레에서 천천히 도는 빛살
      for (let i = 0; i < 16; i++) { const an = i / 16 * TAU + t * 0.08; ctx.beginPath(); ctx.moveTo(sx + Math.cos(an) * 100, sy + Math.sin(an) * 100); ctx.lineTo(sx + Math.cos(an) * (150 + 30 * Math.sin(t + i)), sy + Math.sin(an) * (150 + 30 * Math.sin(t + i))); ctx.stroke(); }
      ctx.restore();
    }
    if (it.ground !== false) {
      ctx.save(); ctx.beginPath(); ctx.rect(-hw - 300, 0, hw * 2 + 600, 420); ctx.clip(); ctx.scale(1, 0.32);
      const gg = ctx.createRadialGradient(0, 0, 0, 0, 0, hw * 1.1); gg.addColorStop(0, 'rgba(10,11,14,0.96)'); gg.addColorStop(0.7, 'rgba(10,11,14,0.75)'); gg.addColorStop(1, 'rgba(10,11,14,0)');
      ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(0, 0, hw * 1.1, 0, TAU); ctx.fill(); ctx.restore();
      const hl = ctx.createLinearGradient(-hw, 0, hw, 0); hl.addColorStop(0, 'rgba(239,232,216,0)'); hl.addColorStop(0.2, 'rgba(239,232,216,0.6)'); hl.addColorStop(0.8, 'rgba(239,232,216,0.6)'); hl.addColorStop(1, 'rgba(239,232,216,0)');
      ctx.strokeStyle = hl; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(-hw, 0); ctx.lineTo(hw, 0); ctx.stroke();
    }
    const nf = H / LH, ns = Math.floor(nf), fr = nf - ns, rim = Math.max(1 - us, td != null ? 0.6 + 0.4 * ud : 0);
    const tc = it.crown != null ? tt(info, it.crown, 1e9) : 1e9, cr = seg(age, tc, tc + 0.8);
    const layer = (i, dy, al) => {                                                     // 칩 판 한 장: 미색 테 · 금빛 옆 테 · 빛나는 창 (해가 지면 함께 꺼짐)
      const y = -(i + 1) * LH + dy, ww = w * (1 - i * 0.004), on = rim;
      ctx.save(); ctx.globalAlpha *= al;
      ctx.fillStyle = `rgba(${Math.round(22 + 16 * on)},${Math.round(24 + 14 * on)},${Math.round(30 + 8 * on)},0.97)`; ctx.fillRect(-ww / 2, y, ww, LH - 4);
      ctx.shadowBlur = 10 * on; ctx.shadowColor = 'rgba(255,214,140,0.7)';
      ctx.strokeStyle = `rgba(243,239,230,${0.55 + 0.4 * on})`; ctx.lineWidth = 2.5; ctx.strokeRect(-ww / 2, y, ww, LH - 4);
      for (let q = 0; q < 6; q++) {
        const fl = 0.55 + 0.45 * Math.sin(t * 2.6 + i * 1.7 + q * 2.1);
        ctx.fillStyle = `rgba(255,${Math.round(206 + 30 * fl)},${Math.round(120 + 60 * fl)},${(0.35 + 0.6 * fl) * on})`; ctx.fillRect(-ww / 2 + 14 + q * (ww - 28) / 6, y + 10, 18, 8);
      }
      ctx.strokeStyle = `rgba(232,199,90,${0.95 * on})`; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(ww / 2, y); ctx.lineTo(ww / 2, y + LH - 4); ctx.moveTo(-ww / 2, y); ctx.lineTo(-ww / 2, y + LH - 4); ctx.stroke();
      ctx.restore();
    };
    if (rim > 0.05 && ns > 0) glow(ctx, 0, -H * 0.5, Math.max(w, H) * 0.75, '255,214,140', 0.16 * rim);   // 탑 둘레의 따뜻한 빛
    for (let i = 0; i < ns; i++) layer(i, 0, 1);
    if (fr > 0.02 && !it.pre) layer(ns, -(1 - E.outCubic(fr)) * 110, Math.min(1, fr * 2.5));   // 위에서 떨어져 내려앉는 새 칩 판
    if (cr > 0) { glow(ctx, 0, -H, w * 1.4, '255,226,150', 0.55 * cr); ctx.strokeStyle = `rgba(232,199,90,${cr})`; ctx.lineWidth = 5; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(232,199,90,0.9)';
      ctx.strokeRect(-w / 2 - 6, -H - 4, w + 12, H + 4); ctx.shadowBlur = 0; }
    ctx.restore();
  };
  X.SELF.nxs4_tower = 0.01;

  // ---------------------------------------------------------------- 원근 들판 위 GPU 불빛 격자
  // it (화면 절대, 조각 위치 0,0): quad [[먼 왼], [먼 오른], [가까운 오른], [가까운 왼]] · cols rows · at(cue|초) · dur 퍼지는 시간 · from [u, v] 퍼지기 시작하는 곳(0~1) · cell 가까운 쪽 칸 크기
  D.nxs4_gpus = (ctx, it, k, age, info) => {
    const Q = it.quad, C = it.cols || 40, Rw = it.rows || 16, ta = tt(info, it.at, 0), du = it.dur || 1.6, t = info ? info.t : age;
    const u0 = seg(age, ta, ta + du); if (u0 <= 0 || !Q) return;
    const [fu, fv] = it.from || [0.5, 0.5], cell = it.cell || 16;
    const pt = (u, v) => { const lx = M.lerp(Q[0][0], Q[3][0], v), ly = M.lerp(Q[0][1], Q[3][1], v), rx = M.lerp(Q[1][0], Q[2][0], v), ry = M.lerp(Q[1][1], Q[2][1], v); return [M.lerp(lx, rx, u), M.lerp(ly, ry, u)]; };
    ctx.save();
    for (let r = 0; r < Rw; r++) for (let q = 0; q < C; q++) {
      const u = (q + 0.5) / C, v = (r + 0.5) / Rw, d = Math.hypot(u - fu, (v - fv) * 0.8) / 0.9, f = Math.min(1, (u0 * 1.15 - d) * 6); if (f <= 0) continue;
      const [x, y] = pt(u, v), sc = M.lerp(0.35, 1, v), c = cell * sc, hs = Math.sin(q * 12.9898 + r * 78.233) * 43758.5453, ph = hs - Math.floor(hs);
      const tw = 0.6 + 0.4 * Math.sin(t * (2 + ph * 3) + ph * 6), fl = f < 1 ? 1.8 : 1;
      ctx.fillStyle = `rgba(10,11,14,${0.6 * f})`; ctx.fillRect(x - c * 0.5, y - c * 0.32, c, c * 0.64);
      ctx.strokeStyle = `rgba(232,199,90,${0.75 * f})`; ctx.lineWidth = 1; ctx.strokeRect(x - c * 0.42, y - c * 0.26, c * 0.84, c * 0.52);
      ctx.fillStyle = `rgba(255,226,160,${Math.min(1, 0.95 * f * tw * fl)})`; ctx.fillRect(x - c * 0.16, y - c * 0.1, c * 0.32, c * 0.2);
      if (ph > 0.55) glow(ctx, x, y, c * 0.9, '255,214,140', 0.22 * f * tw);
    }
    ctx.restore();
  };
  X.SELF.nxs4_gpus = 0.01;
  // ---------------------------------------------------------------- 세로 전용: 위로 갈수록 넓어지는 칩 층 (똑똑함 한 칸 = 자원 ×10)
  // it (화면 절대, 조각 위치 0,0): levels [[윗면 y, 줄, 칸, 칸 크기, cue|초, ghost]] (가운데 x = cx) · cx · fill 채우는 시간 · man 분필 사람 크기
  function stick2(ctx, x, y, s) {
    ctx.beginPath(); ctx.arc(x, y - 58 * s, 11 * s, 0, TAU); ctx.moveTo(x, y - 47 * s); ctx.lineTo(x, y - 20 * s); ctx.moveTo(x, y - 20 * s); ctx.lineTo(x - 10 * s, y);
    ctx.moveTo(x, y - 20 * s); ctx.lineTo(x + 10 * s, y); ctx.moveTo(x, y - 40 * s); ctx.lineTo(x + 14 * s, y - 56 * s); ctx.moveTo(x, y - 40 * s); ctx.lineTo(x - 13 * s, y - 28 * s); ctx.stroke();
  }
  D.nxs4_ladder = (ctx, it, k, age, info) => {
    const cx = it.cx || 540, fd = it.fill || 0.6, tops = [];
    (it.levels || []).forEach(([ty, rows, cols, cs, c, ghost]) => {
      const tc = tt(info, c, 99), w = cols * cs, h = rows * cs, x0 = cx - w / 2, y0 = ty + 10;
      if (age < tc) { tops.push(null); return; }
      const N = rows * cols;
      for (let i = 0; i < N; i++) {                                                      // 칩이 가운데 아래부터 채워짐
        const r = rows - 1 - Math.floor(i / cols), q0 = i % cols, q = (q0 % 2 ? (cols - 1 - (q0 >> 1)) : (q0 >> 1));
        const st = tc + (i / N) * fd, f = seg(age, st, st + 0.16); if (f <= 0) continue;
        const x = x0 + q * cs, y = y0 + r * cs;
        ctx.save(); ctx.globalAlpha *= f;
        if (ghost) { ctx.setLineDash([5, 5]); ctx.strokeStyle = 'rgba(232,199,90,0.85)'; ctx.lineWidth = 1.6; ctx.strokeRect(x + 3, y + 3, cs - 6, cs - 6); }
        else {
          ctx.fillStyle = 'rgba(12,22,34,0.92)'; ctx.fillRect(x + 2, y + 2, cs - 4, cs - 4);
          ctx.strokeStyle = 'rgba(214,232,244,0.9)'; ctx.lineWidth = 2; ctx.strokeRect(x + 2, y + 2, cs - 4, cs - 4);
          ctx.fillStyle = 'rgba(232,199,90,0.85)'; ctx.fillRect(x + cs * 0.33, y + cs * 0.33, cs * 0.34, cs * 0.34);
        }
        ctx.restore();
      }
      const pf = seg(age, tc + fd, tc + fd + 0.3);                                       // 발판 (윗면)
      if (pf > 0) { ctx.save(); if (ghost) ctx.setLineDash([14, 10]); chalk(ctx, 6, GOLD); glowGold(ctx, 12); ctx.beginPath(); ctx.moveTo(cx - (w / 2 + 14) * pf, ty); ctx.lineTo(cx + (w / 2 + 14) * pf, ty); ctx.stroke(); ctx.restore(); }
      tops.push(ghost ? null : [cx, ty, tc + fd + 0.2]);
    });
    let pos = null, prev = null, tj = -1;
    tops.forEach((q) => { if (q && age >= q[2]) { prev = pos; pos = q; tj = q[2]; } });
    if (pos) {
      const u = prev ? E.inOutSine(seg(age, tj, tj + 0.55)) : 1, x = prev ? M.lerp(prev[0], pos[0], u) : pos[0], y = prev ? M.lerp(prev[1], pos[1], u) - Math.sin(u * Math.PI) * 90 : pos[1];
      ctx.save(); chalk(ctx, 4.5, '#f3efe6'); stick2(ctx, x, y - 3, it.man || 1.5); ctx.restore();
    }
  };
  X.SELF.nxs4_ladder = 0.01;
})();
