// 엔비디아 편 화면 담당 a 전용 조각 (콜드 오픈 · 1장 '5조 달러의 회사' · 2장 '쫓아내지 않는 식당'): 이름은 모두 nxnva_ 로 시작, eps/_nv_vis_a.py 에서 씀.
// 공통 조각은 paper_noir.js · 오픈AI 편 조각(paper_noir_g*.js · _h*.js)도 이름 그대로 불러 씀 (고치지 않음).
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. 절대 좌표를 받는 조각은 it.x, it.y 를 빼서 씀. cue 시각은 info.at('이름') (조각 시작 기준 초).
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease, lerp = M.lerp;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', RED = '#d0655b', LIGHT = '#f3efe6', GRAY = '#a7a296', TEAL = '#7fb3c8';
  const CH = 'rgba(239,232,216,0.92)';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const chalk = (ctx, w, col) => { ctx.strokeStyle = col || CH; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 9; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const glowGold = (ctx, b) => { ctx.shadowBlur = b == null ? 16 : b; ctx.shadowColor = 'rgba(255,212,130,0.85)'; };
  const noGlow = (ctx) => { ctx.shadowBlur = 0; };
  const txt = (ctx, s, x, y, o) => X.text(ctx, s, x, y, Object.assign({ font: 'hand', size: 44, color: LIGHT }, o || {}));
  function plen(ps) { let l = 0; for (let i = 1; i < ps.length; i++) l += Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]); return l; }
  function drawPaths(ctx, paths, p) {                                     // 길이를 따라 p(0~1) 만큼 그림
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
  const arcPts = (cx, cy, rx, ry, a0, a1, n) => Array.from({ length: (n || 24) + 1 }, (_, i) => { const a = lerp(a0, a1, i / (n || 24)); return [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]; });
  function glowDot(ctx, x, y, r, a, col) {
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${col || '255,236,190'},${a})`); g.addColorStop(1, `rgba(${col || '255,236,190'},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  }
  function boltPath(ctx, x, y, s) {                                       // 번개 모양 (가운데 x, y)
    const P = [[0.15, -1], [-0.45, 0.1], [-0.02, 0.1], [-0.2, 1], [0.48, -0.18], [0.04, -0.18], [0.3, -1]];
    ctx.beginPath(); P.forEach(([a, b], i) => (i ? ctx.lineTo(x + a * s, y + b * s) : ctx.moveTo(x + a * s, y + b * s))); ctx.closePath();
  }
  function coin(ctx, x, y, rx, fill, line) {                             // 옆으로 누운 금화 한 닢
    const ry = rx * 0.32;
    ctx.fillStyle = fill || 'rgba(232,199,90,0.85)'; ctx.strokeStyle = line || 'rgba(255,236,190,0.9)'; ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.ellipse(x, y + ry * 0.45, rx, ry, 0, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0, 0, TAU); ctx.fill(); ctx.stroke();
  }
  // 분필 칩: 가운데 (0,0), 몸 w×h, 사방 핀, 안쪽 다이. p = 그려진 정도. lab 글
  function chipDraw(ctx, w, h, p, o) {
    o = o || {};
    const pins = o.pins || 9, pl = o.pl || 22, paths = [box(-w / 2, -h / 2, w, h), box(-w * 0.3, -h * 0.3, w * 0.6, h * 0.6)];
    for (let i = 0; i < pins; i++) {
      const u = -w / 2 + (w * (i + 0.5)) / pins, v = -h / 2 + (h * (i + 0.5)) / pins;
      paths.push([[u, -h / 2], [u, -h / 2 - pl]], [[u, h / 2], [u, h / 2 + pl]], [[-w / 2, v], [-w / 2 - pl, v]], [[w / 2, v], [w / 2 + pl, v]]);
    }
    ctx.save();
    if (o.fill !== false && p > 0.2) { ctx.fillStyle = `rgba(16,18,24,${0.92 * seg(p, 0.2, 0.6)})`; ctx.fillRect(-w / 2, -h / 2, w, h); }
    chalk(ctx, o.lw || 3.5, o.color); drawPaths(ctx, paths, p);
    ctx.restore();
    if (o.lab && p > 0.6) { ctx.save(); ctx.globalAlpha *= seg(p, 0.6, 1); txt(ctx, o.lab, 0, o.ly == null ? 14 : o.ly, { font: 'serif', size: o.ls || 40, color: o.lc || LIGHT }); ctx.restore(); }
  }
  // 분필 커피잔 (받침 포함). (x, y) = 받침 가운데, s 크기
  function cupPaths(x, y, s) {
    const w = 90 * s, h = 80 * s;
    return [
      arcPts(x, y, 80 * s, 16 * s, 0, TAU, 32),                                                    // 받침
      [[x - w / 2, y - h], [x - w * 0.42, y - h * 0.15], ...arcPts(x, y - h * 0.15, w * 0.42, 12 * s, Math.PI, 0, 12), [x + w / 2, y - h]],
      arcPts(x, y - h, w / 2, 12 * s, 0, TAU, 28),                                                 // 잔 입구
      arcPts(x + w * 0.56, y - h * 0.55, 20 * s, 24 * s, -Math.PI / 2, Math.PI / 2, 12),          // 손잡이
    ];
  }
  function steam(ctx, x, y, s, t, a, n) {                                 // 김 (위로 흔들리며 오름)
    ctx.save(); ctx.lineWidth = 2.4 * s; ctx.lineCap = 'round';
    for (let i = 0; i < (n || 3); i++) {
      const ph = (t * 0.35 + i / (n || 3)) % 1, xo = x + (i - 1) * 18 * s, al = a * Math.sin(ph * Math.PI) * 0.75;
      ctx.strokeStyle = `rgba(239,232,216,${al})`; ctx.beginPath();
      for (let q = 0; q <= 14; q++) { const v = q / 14, yy = y - v * 120 * s - ph * 40 * s, xx = xo + Math.sin(v * 5 + t * 1.6 + i * 2) * 10 * s * (0.4 + v); q ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); }
      ctx.stroke();
    }
    ctx.restore();
  }
  const lab = (ctx, s, x, y, a, o) => { if (a <= 0) return; ctx.save(); ctx.globalAlpha *= a; txt(ctx, s, x, y, o); ctx.restore(); };

  // ================================================================ 콜드 오픈
  // ---------------------------------------------------------------- k0 상한선: at 에 가운데에서 양쪽으로 금빛 선이 그어지고 눈금이 내려옴 · lab 오른쪽 끝 글
  D.nxnva_ceil = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.at, 0.2), W = it.w || 700, p = E.inOutSine(seg(age, ta, ta + 0.9)); if (p <= 0) return;
    ctx.save(); chalk(ctx, 4, GOLD); glowGold(ctx, 18);
    ctx.setLineDash([22, 12]); ctx.beginPath(); ctx.moveTo(-W * p, 0); ctx.lineTo(W * p, 0); ctx.stroke(); ctx.setLineDash([]);
    for (let i = -6; i <= 6; i++) { const x = (i / 6) * W, f = seg(p, Math.abs(i) / 6 - 0.15, Math.abs(i) / 6 + 0.1); if (f <= 0) continue;
      ctx.globalAlpha = f * 0.7; ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, 16); ctx.stroke(); }
    ctx.globalAlpha = 1; noGlow(ctx);
    const pul = 0.75 + 0.25 * Math.sin(t * 2.2);
    const g = ctx.createLinearGradient(0, 0, 0, 120); g.addColorStop(0, `rgba(255,212,130,${0.16 * p * pul})`); g.addColorStop(1, 'rgba(255,212,130,0)');
    ctx.fillStyle = g; ctx.fillRect(-W * p, 0, W * 2 * p, 120);
    lab(ctx, it.lab || '상한', W - 10, -22, seg(age, ta + 0.6, ta + 1.1), { font: 'serif', size: 44, color: GOLD, align: 'right' });
    ctx.restore();
  };
  X.SELF.nxnva_ceil = 0.01;

  // ---------------------------------------------------------------- k4 임대료 그릇: 처음엔 오픈AI 관에서 미색이 차오르고 · stop 에 흐름이 끊겨 수위가 내려가며 빈 칸이 붉은 점선 '모자라는 만큼'
  //   · fill 에 오른쪽 위 '엔비디아'에서 금화가 떨어져 빈 칸을 채움 · back 에 오픈AI → 엔비디아로 휘는 점선 화살표 '나중에 갚음'. (0,0) = 그릇 바닥 가운데
  D.nxnva_fill = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 300, H = it.h || 430, low = it.low || 0.38;
    const tS = tt(info, it.stop, 2.5), tF = tt(info, it.fill, 4.5), tB = tt(info, it.back, 7);
    const dr = E.inOutSine(seg(age, 0, 1.0)); if (dr <= 0) return;
    ctx.save();
    // 그릇
    const vessel = [[-W / 2, -H - 20], [-W / 2, -24], ...arcPts(-W / 2 + 24, -24, 24, 24, Math.PI, Math.PI / 2, 8).slice(1), [W / 2 - 24, 0], ...arcPts(W / 2 - 24, -24, 24, 24, Math.PI / 2, 0, 8).slice(1), [W / 2, -H - 20]];
    // 물(미색: 오픈AI) 높이
    const rise = E.inOutSine(seg(age, 0.6, Math.min(tS, 2.2))), drop = E.inOutCubic(seg(age, tS, tS + 1.0));
    const lvl = rise * (1 - drop * (1 - low)), gold = E.inOutSine(seg(age, tF + 0.2, tF + 1.6)) * (1 - low);
    const yL = -lvl * H, wob = (x) => Math.sin(x * 0.04 + t * 2.4) * 4;
    ctx.save(); ctx.beginPath(); ctx.rect(-W / 2 + 3, -H - 30, W - 6, H + 27); ctx.clip();
    if (lvl > 0.005) { ctx.fillStyle = 'rgba(214,208,192,0.42)'; ctx.beginPath(); ctx.moveTo(-W / 2, 0);
      for (let x = -W / 2; x <= W / 2; x += 10) ctx.lineTo(x, yL + wob(x)); ctx.lineTo(W / 2, 0); ctx.closePath(); ctx.fill(); }
    if (gold > 0.005) { const yG = yL - gold * H; const g = ctx.createLinearGradient(0, yG, 0, yL); g.addColorStop(0, 'rgba(255,214,130,0.9)'); g.addColorStop(1, 'rgba(214,160,60,0.75)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-W / 2, yL); for (let x = -W / 2; x <= W / 2; x += 10) ctx.lineTo(x, yG + wob(x + 40)); ctx.lineTo(W / 2, yL); ctx.closePath(); ctx.fill(); }
    ctx.restore();
    chalk(ctx, 4); drawPaths(ctx, [vessel], dr);
    // 가득 찰 자리 (보장 가치) 눈금
    const fa = seg(age, 0.8, 1.4);
    if (fa > 0) { ctx.save(); ctx.globalAlpha *= fa * 0.8; ctx.setLineDash([8, 8]); chalk(ctx, 2, 'rgba(239,232,216,0.7)'); ctx.beginPath(); ctx.moveTo(-W / 2 - 30, -H); ctx.lineTo(W / 2 + 30, -H); ctx.stroke(); ctx.restore();
      lab(ctx, it.full || '보장된 임대료', W / 2 + 40, -H + 12, fa, { size: 40, color: GRAY, align: 'left' }); }
    // 왼쪽 위 관 (오픈AI)
    const px0 = -W / 2 - (it.pipe || 260), py = -H - 70;
    chalk(ctx, 4); drawPaths(ctx, [[[px0, py], [-W * 0.18, py], [-W * 0.18, py + 34]], [[px0, py - 26], [-W * 0.18 + 26, py - 26], [-W * 0.18 + 26, py + 34]]], seg(age, 0.2, 1.0));
    lab(ctx, it.la || '오픈AI', px0 + 30, py - 50, seg(age, 0.5, 1.0), { size: 46, color: LIGHT, align: 'left' });
    const flowA = seg(age, 0.6, 0.9) * (1 - seg(age, tS - 0.1, tS + 0.25));
    if (flowA > 0) for (let i = 0; i < 14; i++) { const u = (t * 1.6 + i / 14) % 1, x = -W * 0.18 + 13 + Math.sin(i * 3.1) * 4, y = py + 34 + u * (H + 34 - lvl * H - 34 + 40);
      if (y > yL - 4 - H * 0) { /* 물속 */ } ctx.fillStyle = `rgba(226,220,204,${0.75 * flowA})`; ctx.beginPath(); ctx.arc(x, Math.min(y, -lvl * H), 3.4, 0, TAU); ctx.fill(); }
    // 끊김 표시
    const xa = seg(age, tS, tS + 0.4) * (1 - seg(age, tF, tF + 0.6));
    if (xa > 0) { ctx.save(); ctx.globalAlpha *= xa; chalk(ctx, 5, RED); const cx = -W * 0.18 + 13, cy = py + 60; ctx.beginPath(); ctx.moveTo(cx - 18, cy - 18); ctx.lineTo(cx + 18, cy + 18); ctx.moveTo(cx + 18, cy - 18); ctx.lineTo(cx - 18, cy + 18); ctx.stroke(); ctx.restore(); }
    // 빈 칸 (모자라는 만큼)
    const ga = seg(age, tS + 0.6, tS + 1.1) * (1 - 0.6 * seg(age, tF + 1.2, tF + 1.8));
    if (ga > 0) { ctx.save(); ctx.globalAlpha *= ga; ctx.setLineDash([12, 9]); chalk(ctx, 3.5, RED); ctx.shadowColor = 'rgba(208,101,91,0.6)';
      ctx.strokeRect(-W / 2 + 12, -H, W - 24, H * (1 - low) - 6); ctx.restore();
      lab(ctx, it.lg || '모자라는 만큼', W / 2 + 40, -H * (1 + low) / 2 + 14, ga, { size: 48, color: RED, align: 'left' }); }
    // 오른쪽 위 금화 (엔비디아)
    const nx = W / 2 + (it.nxo || 170), ny = -H - 80, na = seg(age, tF - 0.4, tF);
    lab(ctx, it.lb || '엔비디아', nx, ny - 40, na, { size: 50, color: GOLD });
    if (na > 0) { ctx.save(); ctx.globalAlpha *= na; for (let i = 0; i < 4; i++) coin(ctx, nx, ny + 30 - i * 9, 46); ctx.restore(); }
    const fc = seg(age, tF, tF + 1.7);
    if (fc > 0 && fc < 1) for (let i = 0; i < 9; i++) {
      const u = seg(fc, i * 0.07, i * 0.07 + 0.45); if (u <= 0 || u >= 1) continue;
      const sx = nx, sy = ny + 20, ex = -W * 0.25 + (i % 5) * W * 0.12, ey = -H * 0.75, cx = (sx + ex) / 2 + 40, cy = sy - 120;
      const x = (1 - u) * (1 - u) * sx + 2 * (1 - u) * u * cx + u * u * ex, y = (1 - u) * (1 - u) * sy + 2 * (1 - u) * u * cy + u * u * ey;
      ctx.save(); glowGold(ctx, 10); coin(ctx, x, y, 22); ctx.restore();
    }
    // 갚는 화살표 (오픈AI → 엔비디아)
    const ba = E.inOutSine(seg(age, tB, tB + 1.2));
    if (ba > 0) {
      const S = [px0 + 90, py - 100], C2 = [(px0 + nx) / 2, -H - 330], Tt = [nx - 60, ny - 90], pts = [];
      for (let q = 0; q <= 40; q++) { const u = q / 40; pts.push([(1 - u) * (1 - u) * S[0] + 2 * (1 - u) * u * C2[0] + u * u * Tt[0], (1 - u) * (1 - u) * S[1] + 2 * (1 - u) * u * C2[1] + u * u * Tt[1]]); }
      ctx.save(); ctx.setLineDash([14, 10]); chalk(ctx, 3.5, IVORY); drawPaths(ctx, [pts], ba); ctx.setLineDash([]);
      if (ba > 0.95) { const [ax, ay] = pts[40], [bx, by] = pts[37], an = Math.atan2(ay - by, ax - bx); ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(ax - 22 * Math.cos(an - 0.45), ay - 22 * Math.sin(an - 0.45)); ctx.moveTo(ax, ay); ctx.lineTo(ax - 22 * Math.cos(an + 0.45), ay - 22 * Math.sin(an + 0.45)); ctx.stroke(); }
      ctx.restore();
      lab(ctx, it.lr || '나중에 갚음', C2[0], -H - 210, seg(age, tB + 0.6, tB + 1.2), { size: 46, color: IVORY });
    }
    ctx.restore();
  };
  X.SELF.nxnva_fill = 0.01;

  // ---------------------------------------------------------------- k5 항공사진 위 캠퍼스: pts(절대 좌표) 둘레 길이 금빛으로 그려지고(draw) · lit [[cue, 0~1]] 에 안쪽 불빛이 단계로 켜짐
  //   · bar {x0, x1, y, at, n} 아래 20칸 띠가 왼→오로 켜짐 (한 칸 = 1년)
  D.nxnva_site = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, P = (it.pts || []).map(([x, y]) => [x - ox, y - oy]);
    const td = tt(info, it.draw, 0.3), p = E.inOutSine(seg(age, td, td + (it.dur || 2.2)));
    ctx.save();
    let level = 0; (it.lit || []).forEach(([c, v]) => { const tc = tt(info, c, 99); level = Math.max(level, v * E.inOutSine(seg(age, tc, tc + (it.ldur || 0.9)))); });
    if (level > 0 && P.length > 2) {                                       // 안쪽 불빛 (둘레 안만)
      ctx.save(); ctx.beginPath(); P.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); ctx.clip();
      ctx.fillStyle = `rgba(255,200,110,${0.13 * level * (0.85 + 0.15 * Math.sin(t * 1.7))})`; ctx.fillRect(-4000, -4000, 8000, 8000);
      const xs = P.map((q) => q[0]), ys = P.map((q) => q[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
      const r = M.rng(it.seed || 17), N = it.n || 150;
      for (let i = 0; i < N; i++) {                                       // 불빛 점 (켜지는 순서 = 아래 → 위)
        const x = x0 + r() * (x1 - x0), y = y0 + r() * (y1 - y0), ord = 1 - (y - y0) / (y1 - y0 + 1), on = seg(level, ord * 0.85, ord * 0.85 + 0.15);
        if (on <= 0) continue;
        const tw = 0.7 + 0.3 * Math.sin(t * 2 + i);
        glowDot(ctx, x, y, 16, 0.55 * on * tw, '255,214,140'); ctx.fillStyle = `rgba(255,244,214,${0.9 * on})`; ctx.fillRect(x - 1.6, y - 1.6, 3.2, 3.2);
      }
      ctx.restore();
    }
    if (p > 0) {                                                            // 둘레 금빛 선
      const ring = P.concat([P[0]]);
      ctx.save(); ctx.strokeStyle = 'rgba(255,206,120,0.35)'; ctx.lineWidth = 16; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.filter = 'blur(6px)'; drawPaths(ctx, [ring], p); ctx.filter = 'none';
      chalk(ctx, 4.5, GOLD); glowGold(ctx, 14); drawPaths(ctx, [ring], p);
      if (p < 1) { let bud = p * plen(ring), q = ring[0]; for (let i = 1; i < ring.length; i++) { const l = Math.hypot(ring[i][0] - ring[i - 1][0], ring[i][1] - ring[i - 1][1]); if (bud <= l) { const u = bud / l; q = [lerp(ring[i - 1][0], ring[i][0], u), lerp(ring[i - 1][1], ring[i][1], u)]; break; } bud -= l; }
        glowDot(ctx, q[0], q[1], 36, 0.9); }
      ctx.restore();
    }
    const B = it.bar;
    if (B) {                                                                // 20년 띠
      const tb = tt(info, B.at, 99), n = B.n || 20, a = seg(age, tb - 0.2, tb + 0.3), bw = (B.x1 - B.x0) / n;
      if (a > 0) { ctx.save(); ctx.globalAlpha *= a;
        ctx.fillStyle = 'rgba(6,7,10,0.72)'; ctx.beginPath(); ctx.roundRect(B.x0 - ox - 24, B.y - oy - 34, B.x1 - B.x0 + 48, 68, 16); ctx.fill();
        for (let i = 0; i < n; i++) { const f = seg(age, tb + i * (B.step || 0.07), tb + i * (B.step || 0.07) + 0.3), x = B.x0 - ox + i * bw;
          ctx.strokeStyle = 'rgba(239,232,216,0.5)'; ctx.lineWidth = 1.5; ctx.strokeRect(x + 3, B.y - oy - 16, bw - 6, 32);
          if (f > 0) { ctx.fillStyle = `rgba(232,199,90,${0.85 * f})`; ctx.fillRect(x + 3, B.y - oy - 16, bw - 6, 32); } }
        ctx.restore(); }
    }
    ctx.restore();
  };
  X.SELF.nxnva_site = 0.01;

  // ---------------------------------------------------------------- k6 장난감: 분필 조이스틱 + 게임 패드가 그려짐 (s 크기). glow 에 금빛으로
  D.nxnva_toy = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, p = E.inOutSine(seg(age, 0, it.draw || 1.6)), tg = tt(info, it.glow, 99), gl = seg(age, tg, tg + 0.6);
    const col = gl > 0 ? `rgba(${Math.round(lerp(239, 232, gl))},${Math.round(lerp(232, 199, gl))},${Math.round(lerp(216, 90, gl))},0.95)` : CH;
    const paths = [];
    // 조이스틱 (왼쪽): 받침 상자(원근) + 막대 + 공 + 버튼 둘
    const jx = -150, jy = 40;
    paths.push([[jx - 110, jy], [jx + 110, jy], [jx + 140, jy + 60], [jx - 80, jy + 60], [jx - 110, jy]], [[jx + 110, jy], [jx + 110, jy + 30], [jx + 140, jy + 90], [jx + 140, jy + 60]], [[jx - 80, jy + 60], [jx - 80, jy + 90], [jx + 140, jy + 90]]);
    paths.push([[jx, jy + 26], [jx - 14, jy - 120]], arcPts(jx - 16, jy - 140, 24, 24, 0, TAU, 20), arcPts(jx, jy + 28, 30, 10, 0, TAU, 18));
    paths.push(arcPts(jx + 74, jy + 22, 14, 6, 0, TAU, 12), arcPts(jx + 104, jy + 36, 14, 6, 0, TAU, 12));
    // 게임 패드 (오른쪽)
    const gx = 170, gy = 30, pad = [];
    for (let q = 0; q <= 40; q++) { const a = (q / 40) * TAU, rx = 120 + 16 * Math.cos(2 * a), ry = 58 + 30 * Math.max(0, Math.sin(a)) ** 2; pad.push([gx + Math.cos(a) * rx, gy + Math.sin(a) * ry]); }
    paths.push(pad, [[gx - 80, gy - 12], [gx - 40, gy - 12]], [[gx - 60, gy - 32], [gx - 60, gy + 8]], arcPts(gx + 60, gy - 22, 10, 10, 0, TAU, 12), arcPts(gx + 86, gy, 10, 10, 0, TAU, 12), arcPts(gx + 34, gy, 10, 10, 0, TAU, 12), arcPts(gx + 60, gy + 22, 10, 10, 0, TAU, 12));
    ctx.save(); chalk(ctx, 3.6, col); if (gl > 0) glowGold(ctx, 16 * gl); drawPaths(ctx, paths, p); ctx.restore();
    if (gl > 0) { ctx.save(); glowDot(ctx, jx - 16, jy - 140, 50, 0.4 * gl * (0.8 + 0.2 * Math.sin(t * 3)), '255,212,130'); ctx.restore(); }
  };
  X.SELF.nxnva_toy = 0.01;

  // ---------------------------------------------------------------- k2 1990년대 그래픽카드 (기판 + 칩 + 모니터 단자 + 금빛 꽂는 끝) 위에 작은 브라운관 게임 화면 (픽셀 우주선이 움직임)
  D.nxnva_card90 = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, p = E.inOutSine(seg(age, 0, it.draw || 1.4)), s = it.sc2 || 1;
    ctx.save(); ctx.scale(s, s);
    const W = 360, H = 170, paths = [box(-W / 2, -H / 2, W, H), [[-W / 2, -H / 2 - 20], [-W / 2, H / 2 + 30]], [[-W / 2 - 14, -H / 2 - 20], [-W / 2, -H / 2 - 20]]];
    for (let i = 0; i < 14; i++) paths.push([[-W / 2 + 90 + i * 16, H / 2], [-W / 2 + 90 + i * 16, H / 2 + 16]]);
    paths.push([[-W / 2 + 84, H / 2 + 16], [W / 2 - 50, H / 2 + 16]], box(-W / 2 + 12, -40, 36, 80));
    for (let i = 0; i < 4; i++) paths.push(box(W / 2 - 150 + i * 34, -H / 2 + 20, 24, 40));
    ctx.save(); if (p > 0.3) { ctx.fillStyle = `rgba(14,16,20,${0.9 * seg(p, 0.3, 0.6)})`; ctx.fillRect(-W / 2, -H / 2, W, H); } chalk(ctx, 3.2); drawPaths(ctx, paths, p); ctx.restore();
    ctx.save(); ctx.translate(-10, 20); chipDraw(ctx, 76, 76, seg(p, 0.3, 1), { pins: 5, pl: 10, lw: 2.6 }); ctx.restore();
    // 브라운관 + 픽셀 게임
    const sa = seg(age, it.screen == null ? 0.8 : tt(info, it.screen, 0.8), (it.screen == null ? 0.8 : tt(info, it.screen, 0.8)) + 0.6);
    if (sa > 0) {
      ctx.save(); ctx.globalAlpha *= sa; ctx.translate(0, -H / 2 - 170);
      ctx.fillStyle = 'rgba(8,10,14,0.95)'; ctx.beginPath(); ctx.roundRect(-130, -95, 260, 190, 26); ctx.fill(); chalk(ctx, 3.2); ctx.stroke();
      ctx.beginPath(); ctx.roundRect(-110, -78, 220, 150, 18); ctx.stroke(); noGlow(ctx);
      const px = 10; ctx.fillStyle = 'rgba(255,214,130,0.9)';
      const ship = ['..#..', '.###.', '#####', '#.#.#'], sx = Math.round(Math.sin(t * 1.3) * 5) * px;
      ship.forEach((row, r) => [...row].forEach((ch, c) => { if (ch === '#') ctx.fillRect(sx - 25 + c * px, 30 + r * px * 0.8, px - 1, px * 0.8 - 1); }));
      ctx.fillStyle = 'rgba(239,232,216,0.85)'; for (let i = 0; i < 3; i++) { const ex = -70 + i * 60 + Math.round(Math.sin(t * 0.8 + i)) * 10; ctx.fillRect(ex, -50, 22, 12); ctx.fillRect(ex + 4, -38, 14, 6); }
      const by = 20 - ((t * 120) % 90); ctx.fillStyle = GOLD; ctx.fillRect(sx - 2, by, 4, 12);
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnva_card90 = 0.01;

  // ---------------------------------------------------------------- k2 큰 데이터센터 윤곽 (선반 줄 + 불빛). draw 시간 · (0,0) = 바닥 가운데
  D.nxnva_dc = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 640, H = it.h || 300, n = it.n || 9, p = E.inOutSine(seg(age, 0, it.draw || 1.6));
    const paths = [[[-W / 2 - 60, 0], [W / 2 + 60, 0]], [[-W / 2, 0], [-W / 2, -H], [W / 2, -H], [W / 2, 0]], [[-W / 2 + 40, -H], [-W / 2 + 40, -H - 30], [-W / 2 + 160, -H - 30], [-W / 2 + 160, -H]], [[W / 2 - 200, -H], [W / 2 - 200, -H - 22], [W / 2 - 60, -H - 22], [W / 2 - 60, -H]]];
    const rw = (W - 80) / n;
    for (let i = 0; i < n; i++) paths.push(box(-W / 2 + 40 + i * rw + 6, -H + 40, rw - 12, H - 60));
    ctx.save(); if (p > 0.3) { ctx.fillStyle = `rgba(12,14,18,${0.85 * seg(p, 0.3, 0.7)})`; ctx.fillRect(-W / 2, -H, W, H); } chalk(ctx, 3.2); drawPaths(ctx, paths, p); noGlow(ctx);
    const la = seg(age, (it.lit == null ? 1.2 : tt(info, it.lit, 1.2)), (it.lit == null ? 1.2 : tt(info, it.lit, 1.2)) + 0.8);
    if (la > 0) for (let i = 0; i < n; i++) for (let j = 0; j < 9; j++) {
      const x = -W / 2 + 40 + i * rw + rw / 2 - 8 + ((i + j) % 3) * 6, y = -H + 54 + j * ((H - 90) / 9), on = 0.5 + 0.5 * Math.sin(t * (2 + (i * 7 + j * 3) % 5) + i + j * 2);
      ctx.fillStyle = (i + j) % 4 === 0 ? `rgba(232,199,90,${la * (0.4 + 0.6 * on)})` : `rgba(127,179,200,${la * 0.5 * on})`; ctx.fillRect(x, y, 5, 3);
    }
    ctx.restore();
  };
  X.SELF.nxnva_dc = 0.01;

  // ---------------------------------------------------------------- k3 무거운 계산 하나 → split 에 작은 조각 수천 개로 쪼개져 칩 위 계산 칸으로 한꺼번에 쏟아짐 → cuda 에 칩 위에 'CUDA' 가 새겨짐
  //   (0,0) = 칩 가운데. 짐은 위쪽 (0, -360)
  D.nxnva_quake = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ts = tt(info, it.split, 2.0), tc = tt(info, it.cuda, 5.0), CW = it.cw || 420;
    const bp = E.inOutSine(seg(age, 0, 1.0)), by = -380 + 10 * Math.sin(t * 1.5) * (1 - seg(age, ts, ts + 0.2));
    const sp = seg(age, ts, ts + 1.6), cp = E.inOutSine(seg(age, it.chip == null ? 0.6 : tt(info, it.chip, 0.6), (it.chip == null ? 0.6 : tt(info, it.chip, 0.6)) + 1.0));
    // 칩 + 계산 칸 격자
    ctx.save(); chipDraw(ctx, CW, CW * 0.62, cp, { pins: 12, pl: 22, fill: true }); ctx.restore();
    const G = 16, gw = (CW * 0.6) / G, gh = (CW * 0.62 * 0.6) / 8, gx0 = -CW * 0.3, gy0 = -CW * 0.62 * 0.3;
    const lit = seg(age, ts + 0.9, ts + 1.4) * (1 - 0.5 * seg(age, tc, tc + 0.6));
    if (cp > 0.7) for (let i = 0; i < G; i++) for (let j = 0; j < 8; j++) {
      const x = gx0 + i * gw + 1.5, y = gy0 + j * gh + 1.5;
      ctx.strokeStyle = 'rgba(239,232,216,0.25)'; ctx.lineWidth = 1; ctx.strokeRect(x, y, gw - 3, gh - 3);
      if (lit > 0) { ctx.fillStyle = `rgba(255,212,130,${lit * (0.55 + 0.35 * Math.sin(t * 6 + i * 0.7 + j))})`; ctx.fillRect(x, y, gw - 3, gh - 3); }
    }
    // 무거운 짐 (쪼개지기 전)
    const bw = 300, bh = 150;
    if (sp < 0.12 && bp > 0) {
      ctx.save(); ctx.globalAlpha *= 1 - seg(sp, 0, 0.12); ctx.translate(0, by);
      ctx.fillStyle = 'rgba(30,32,38,0.95)'; ctx.fillRect(-bw / 2, -bh / 2, bw, bh); chalk(ctx, 4); drawPaths(ctx, [box(-bw / 2, -bh / 2, bw, bh), [[-bw / 2, -bh / 2], [-bw / 2 + 30, -bh / 2 - 26], [bw / 2 + 30, -bh / 2 - 26], [bw / 2 + 30, bh / 2 - 26], [bw / 2, bh / 2]], [[bw / 2, -bh / 2], [bw / 2 + 30, -bh / 2 - 26]]], bp);
      ctx.restore();
      lab(ctx, it.lb || '무거운 계산', 0, by + 16, bp * (1 - seg(sp, 0, 0.1)), { font: 'serif', size: 52, color: LIGHT });
      // 무게로 처진 줄 (흔들림)
      ctx.save(); ctx.globalAlpha *= bp * 0.4; chalk(ctx, 2); ctx.beginPath(); ctx.moveTo(0, by - bh / 2 - 26); ctx.lineTo(0, -560); ctx.stroke(); ctx.restore();
    }
    // 쪼개진 조각들이 쏟아짐
    if (sp > 0) {
      const r = M.rng(it.seed || 5), N = it.n || 900;
      ctx.save();
      for (let i = 0; i < N; i++) {
        const sx = (r() - 0.5) * bw, sy = by + (r() - 0.5) * bh, gi = Math.floor(r() * G), gj = Math.floor(r() * 8), del = r() * 0.25;
        const ex = gx0 + gi * gw + gw / 2 + (r() - 0.5) * gw * 0.6, ey = gy0 + gj * gh + gh / 2;
        const u = E.inOutCubic(seg(sp, 0.08 + del, 0.62 + del)); if (u >= 1) continue;
        const burst = Math.sin(seg(sp, 0.05, 0.35) * Math.PI) * 60 * (r() - 0.5);
        const x = lerp(sx + burst, ex, u), y = lerp(sy, ey, u * u);
        const sz = lerp(5, 2.4, u);
        ctx.fillStyle = u > 0.85 ? `rgba(255,224,160,${1 - seg(u, 0.85, 1)})` : `rgba(239,232,216,${0.9})`;
        ctx.fillRect(x - sz / 2, y - sz / 2, sz, sz);
      }
      ctx.restore();
    }
    // CUDA 새김
    const ca = E.outCubic(seg(age, tc, tc + 0.9));
    if (ca > 0) {
      ctx.save(); ctx.fillStyle = `rgba(10,11,14,${0.75 * ca})`; ctx.fillRect(-CW * 0.3, -CW * 0.62 * 0.3, CW * 0.6, CW * 0.62 * 0.6);
      ctx.beginPath(); ctx.rect(-CW * 0.3, -100, CW * 0.6 * ca, 200); ctx.clip();
      glowGold(ctx, 24); X.text(ctx, 'CUDA', 0, 26, { font: 'serif', size: 92, color: GOLD, weight: 800 }); ctx.restore();
    }
  };
  X.SELF.nxnva_quake = 0.01;

  // ================================================================ 1장
  // ---------------------------------------------------------------- 시가총액 그래프 (조 달러). 자료 = 나스닥 공식 종가 × SEC 공시 주식 수 (scratchpad/nv_a/mcap.json)
  const MCAP = [1999.0575,0.0009,1999.1425,0.0010,1999.2274,0.0009,1999.3151,0.0007,1999.4000,0.0008,1999.4877,0.0008,1999.5726,0.0009,1999.6603,0.0012,1999.7452,0.0009,1999.8329,0.0011,1999.9178,0.0018,2000.0055,0.0021,2000.0902,0.0018,2000.1776,0.0027,2000.2623,0.0044,2000.3497,0.0041,2000.4344,0.0056,2000.5219,0.0056,2000.6066,0.0060,2000.6940,0.0064,2000.7787,0.0057,2000.8661,0.0054,2000.9508,0.0038,2001.0411,0.0040,2001.1260,0.0054,2001.2110,0.0058,2001.2959,0.0077,2001.3836,0.0082,2001.4685,0.0084,2001.5562,0.0062,2001.6411,0.0076,2001.7288,0.0055,2001.8137,0.0090,2001.9014,0.0098,2001.9863,0.0127,2002.0740,0.0124,2002.1589,0.0093,2002.2466,0.0080,2002.3315,0.0062,2002.4192,0.0058,2002.5068,0.0035,2002.5918,0.0016,2002.6767,0.0017,2002.7644,0.0014,2002.8493,0.0027,2002.9370,0.0024,2003.0219,0.0022,2003.1096,0.0018,2003.1945,0.0025,2003.2822,0.0025,2003.3671,0.0038,2003.4548,0.0044,2003.5397,0.0040,2003.6274,0.0030,2003.7123,0.0037,2003.8000,0.0031,2003.8849,0.0036,2003.9726,0.0039,2004.0574,0.0043,2004.1448,0.0043,2004.2295,0.0045,2004.3169,0.0041,2004.4016,0.0041,2004.4891,0.0037,2004.5738,0.0028,2004.6612,0.0023,2004.7459,0.0027,2004.8333,0.0027,2004.9180,0.0036,2005.0055,0.0043,2005.0904,0.0045,2005.1781,0.0051,2005.2630,0.0043,2005.3507,0.0043,2005.4356,0.0052,2005.5233,0.0052,2005.6082,0.0052,2005.6959,0.0059,2005.7808,0.0058,2005.8685,0.0063,2005.9534,0.0067,2006.0438,0.0078,2006.1288,0.0087,2006.2137,0.0088,2006.2986,0.0106,2006.3863,0.0088,2006.4712,0.0074,2006.5589,0.0071,2006.6438,0.0097,2006.7315,0.0113,2006.8164,0.0124,2006.9041,0.0129,2006.9890,0.0136,2007.0767,0.0110,2007.1616,0.0112,2007.2493,0.0105,2007.3342,0.0122,2007.4219,0.0128,2007.5068,0.0159,2007.5945,0.0157,2007.6795,0.0192,2007.7671,0.0206,2007.8521,0.0185,2007.9397,0.0188,2008.0246,0.0155,2008.1120,0.0137,2008.1967,0.0108,2008.2842,0.0098,2008.3689,0.0130,2008.4563,0.0115,2008.5410,0.0062,2008.6284,0.0072,2008.7131,0.0060,2008.8005,0.0043,2008.8852,0.0032,2008.9727,0.0044,2009.0575,0.0041,2009.1452,0.0040,2009.2301,0.0058,2009.3178,0.0060,2009.4027,0.0058,2009.4904,0.0063,2009.5753,0.0071,2009.6630,0.0080,2009.7479,0.0076,2009.8356,0.0066,2009.9205,0.0077,2010.0082,0.0103,2010.0932,0.0088,2010.1808,0.0094,2010.2658,0.0096,2010.3534,0.0082,2010.4384,0.0065,2010.5260,0.0060,2010.6110,0.0051,2010.6986,0.0061,2010.7836,0.0064,2010.8712,0.0075,2010.9562,0.0083,2011.0466,0.0134,2011.1315,0.0149,2011.2164,0.0105,2011.3014,0.0110,2011.3890,0.0108,2011.4740,0.0097,2011.5616,0.0089,2011.6466,0.0075,2011.7342,0.0083,2011.8192,0.0092,2011.9068,0.0091,2011.9918,0.0085,2012.0792,0.0090,2012.1639,0.0093,2012.2514,0.0094,2012.3361,0.0078,2012.4235,0.0073,2012.5082,0.0085,2012.5956,0.0087,2012.6803,0.0085,2012.7678,0.0082,2012.8525,0.0079,2012.9399,0.0077,2013.0247,0.0076,2013.1123,0.0078,2013.1973,0.0079,2013.2849,0.0079,2013.3699,0.0090,2013.4575,0.0084,2013.5425,0.0084,2013.6301,0.0087,2013.7151,0.0092,2013.8027,0.0092,2013.8877,0.0087,2013.9753,0.0090,2014.0603,0.0091,2014.1479,0.0108,2014.2329,0.0099,2014.3205,0.0103,2014.4055,0.0106,2014.4932,0.0103,2014.5781,0.0098,2014.6685,0.0106,2014.7534,0.0099,2014.8384,0.0108,2014.9233,0.0114,2015.0110,0.0108,2015.0959,0.0111,2015.1836,0.0124,2015.2685,0.0124,2015.3562,0.0113,2015.4411,0.0117,2015.5288,0.0107,2015.6137,0.0126,2015.7014,0.0122,2015.7863,0.0148,2015.8740,0.0164,2015.9589,0.0176,2016.0492,0.0147,2016.1339,0.0164,2016.2186,0.0184,2016.3033,0.0197,2016.3907,0.0237,2016.4754,0.0259,2016.5628,0.0297,2016.6475,0.0329,2016.7350,0.0344,2016.8197,0.0378,2016.9071,0.0508,2016.9918,0.0601,2017.0795,0.0594,2017.1644,0.0583,2017.2521,0.0638,2017.3370,0.0611,2017.4247,0.0881,2017.5096,0.0854,2017.5973,0.1026,2017.6822,0.1000,2017.7699,0.1113,2017.8548,0.1232,2017.9425,0.1179,2018.0274,0.1357,2018.1151,0.1381,2018.2000,0.1508,2018.2877,0.1400,2018.3726,0.1498,2018.4603,0.1610,2018.5452,0.1530,2018.6329,0.1507,2018.7178,0.1619,2018.8055,0.1406,2018.8932,0.0885,2018.9781,0.0775,2019.0630,0.0963,2019.1507,0.0962,2019.2356,0.1074,2019.3233,0.1087,2019.4082,0.0847,2019.4959,0.1012,2019.5808,0.1004,2019.6712,0.1000,2019.7562,0.1108,2019.8411,0.1282,2019.9260,0.1277,2020.0137,0.1451,2020.0984,0.1556,2020.1858,0.1502,2020.2705,0.1609,2020.3579,0.1974,2020.4426,0.2164,2020.5301,0.2473,2020.6148,0.2815,2020.7022,0.3177,2020.7869,0.3448,2020.8743,0.3346,2020.9590,0.3303,2021.0493,0.3225,2021.1342,0.3702,2021.2192,0.3270,2021.3041,0.3683,2021.3918,0.3891,2021.4767,0.4786,2021.5644,0.4808,2021.6493,0.5517,2021.7370,0.5415,2021.8219,0.6235,2021.9096,0.8344,2021.9945,0.7397,2022.0137,0.7044,2022.0329,0.6644,2022.0521,0.6038,2022.0712,0.5486,2022.0904,0.5987,2022.1096,0.6456,2022.1288,0.6127,2022.1479,0.5937,2022.1671,0.5928,2022.1863,0.5665,2022.2055,0.6216,2022.2247,0.7066,2022.2438,0.6849,2022.2630,0.6076,2022.2822,0.5336,2022.3014,0.5066,2022.3205,0.4965,2022.3397,0.4730,2022.3589,0.4060,2022.3781,0.4298,2022.3973,0.4463,2022.4164,0.4898,2022.4356,0.4512,2022.4548,0.3900,2022.4740,0.4056,2022.4932,0.3790,2022.5123,0.3965,2022.5315,0.3843,2022.5507,0.4512,2022.5699,0.4496,2022.5890,0.4804,2022.6082,0.4486,2022.6274,0.4693,2022.6466,0.4460,2022.6658,0.3470,2022.6849,0.3484,2022.7041,0.3219,2022.7233,0.3128,2022.7425,0.3043,2022.7616,0.3269,2022.7808,0.2978,2022.8000,0.3036,2022.8192,0.3281,2022.8384,0.3342,2022.8575,0.3922,2022.8767,0.3857,2022.8986,0.4002,2022.9178,0.4151,2022.9370,0.4182,2022.9562,0.4076,2022.9753,0.3741,2022.9945,0.3595,2023.0137,0.3655,2023.0329,0.4157,2023.0521,0.4388,2023.0712,0.5010,2023.0904,0.5191,2023.1096,0.5231,2023.1288,0.5283,2023.1479,0.5752,2023.1671,0.5901,2023.1863,0.5672,2023.2055,0.6354,2023.2247,0.6614,2023.2438,0.6861,2023.2712,0.6812,2023.2904,0.6669,2023.3096,0.6679,2023.3288,0.7141,2023.3479,0.7200,2023.3671,0.7151,2023.3863,0.7700,2023.4082,0.9907,2023.4274,0.9548,2023.4466,1.0132,2023.4658,1.0821,2023.4849,1.0343,2023.5068,1.0452,2023.5260,1.0844,2023.5452,1.1628,2023.5644,1.1227,2023.5836,1.0934,2023.6027,1.0511,2023.6219,1.0741,2023.6411,1.1638,2023.6603,1.2168,2023.6795,1.1624,2023.6986,1.1235,2023.7178,1.0433,2023.7370,1.0490,2023.7562,1.0878,2023.7753,1.1561,2023.7945,1.0422,2023.8137,1.0319,2023.8329,1.0454,2023.8521,1.1504,2023.8712,1.2075,2023.8904,1.2033,2023.9096,1.1891,2023.9288,1.1239,2023.9479,1.1878,2023.9671,1.1883,2023.9863,1.2206,2024.0082,1.1856,2024.0301,1.3513,2024.0574,1.4735,2024.0792,1.5505,2024.1011,1.7314,2024.1230,1.7947,2024.1448,1.9704,2024.1721,2.1309,2024.1940,2.2978,2024.2158,2.2593,2024.2377,2.2589,2024.2596,2.2002,2024.2869,2.1500,2024.3087,2.0606,2024.3306,2.0760,2024.3525,2.2187,2024.3743,2.3120,2024.4044,2.8020,2024.4262,3.0120,2024.4481,3.1884,2024.4699,3.1136,2024.4973,3.0578,2024.5191,3.2319,2024.5410,2.9026,2024.5628,2.7621,2024.5847,2.6388,2024.6120,2.6819,2024.6339,3.1303,2024.6557,3.0812,2024.6776,2.6299,2024.6995,2.9215,2024.7268,2.8519,2024.7486,2.8700,2024.7705,3.2539,2024.7923,3.3589,2024.8142,3.4720,2024.8415,3.3373,2024.8634,3.6376,2024.8852,3.5728,2024.9098,3.3857,2024.9372,3.3995,2024.9590,3.1933,2024.9836,3.4269,2025.0055,3.5381,2025.0247,3.3284,2025.0438,3.3725,2025.0630,3.4928,2025.0822,2.9405,2025.1014,3.1798,2025.1205,3.4004,2025.1397,3.2801,2025.1589,3.0480,2025.1781,2.7496,2025.1973,2.9687,2025.2164,2.8719,2025.2356,2.6759,2025.2548,2.3012,2025.2740,2.7067,2025.3014,2.3646,2025.3205,2.6530,2025.3397,2.7772,2025.3589,3.0012,2025.3781,3.3079,2025.4000,3.3062,2025.4192,3.4458,2025.4384,3.5126,2025.4575,3.5165,2025.4767,3.6088,2025.4959,3.7405,2025.5151,3.9040,2025.5342,4.1651,2025.5534,4.0755,2025.5726,4.2824,2025.5918,4.3495,2025.6110,4.4691,2025.6301,4.2856,2025.6493,4.4170,2025.6685,4.1500,2025.6877,4.1495,2025.7068,4.2496,2025.7260,4.3358,2025.7452,4.5339,2025.7644,4.4965,2025.7836,4.3747,2025.8027,4.4022,2025.8219,4.8850,2025.8247,5.0311,2025.8411,4.8282,2025.8603,4.6938,2025.8795,4.4070,2025.8986,4.3210,2025.9178,4.4095,2025.9370,4.4948,2025.9562,4.3186,2025.9753,4.5978,2025.9945,4.5572,2026.0137,4.5499,2026.0329,4.5152,2026.0521,4.3271,2026.0712,4.5810,2026.0904,4.3823,2026.1096,4.5815,2026.1288,4.4948,2026.1479,4.6863,2026.1671,4.3752,2026.1863,4.4899,2026.2055,4.4209,2026.2247,4.2574,2026.2438,4.2379,2026.2630,4.3278,2026.2822,4.7752,2026.3014,4.8571,2026.3205,5.1800,2026.3397,4.7749,2026.3589,5.3650,2026.3781,5.3388,2026.3973,5.1996,2026.4164,5.3922,2026.4356,5.0382,2026.4548,5.0193,2026.4740,4.8410,2026.4932,4.8422,2026.5123,4.7657,2026.5315,5.1256,2026.5479,4.9194,2026.5507,5.0164,2026.5534,5.1319,2026.5562,5.0520,2026.5589,5.0055,2026.5671,4.7555,2026.5699,4.7676,2026.5726,4.5982,2026.5753,4.7200,2026.5781,4.8582,2026.5863,5.0007,2026.5890,5.1289,2026.5918,5.3051,2026.5945,5.2996,2026.5973,5.4198,2026.6055,5.2647,2026.6082,5.2635,2026.6110,5.4230,2026.6137,5.4523,2026.6164,5.4489,2026.6247,5.4452,2026.6274,5.3177,2026.6301,5.2650,2026.6329,5.2478,2026.6356,5.1748,2026.6438,5.0244,2026.6466,5.1345,2026.6493,5.0528,2026.6521,5.4943,2026.6548,5.2430,2026.6630,5.3208,2026.6658,5.2403,2026.6685,5.4083,2026.6712,5.5056,2026.6740,5.5517,2026.6849,5.4401,2026.6877,5.3904,2026.6904,5.2625,2026.6932,5.2608,2026.7014,5.0841,2026.7041,5.1133,2026.7068,5.1550,2026.7096,5.2861,2026.7123,5.3567,2026.7205,5.4799,2026.7233,5.5158,2026.7260,5.4348,2026.7288,5.4124,2026.7315,5.4242,2026.7397,5.5155,2026.7425,5.4758,2026.7452,5.5040,2026.7479,5.5637,2026.7507,5.6382,2026.7589,5.7575,2026.7616,5.7657,2026.7644,5.7230,2026.7671,5.5546,2026.7699,5.5256,2026.7781,5.4543,2026.7808,5.5073,2026.7836,5.3333,2026.7863,5.2352,2026.7890,5.1605,2026.7973,5.2319,2026.8000,5.2169,2026.8027,5.3495,2026.8055,5.1143,2026.8082,5.0841,2026.8164,5.2056,2026.8192,5.2524,2026.8219,5.1907,2026.8247,5.1492,2026.8274,4.9318,2026.8356,4.8696,2026.8384,4.9812,2026.8411,4.8231,2026.8438,4.3766,2026.8466,4.4980,2026.8548,4.3059,2026.8575,4.0702];   // [해, 조 달러, …] 1999.1.22 ~ 2026.11.10 (2022년 전 달마다 · 2026.7.20 전 주마다 · 그 뒤 날마다)
  // it: box [x0, y0, x1, y1] 절대 · r0 [해, 해] 처음 범위 · r1 [해, 해] zoom 에 바뀌는 범위 · zoom(cue|초) · zdur · ymax
  //     line [[해 끝, cue|초, 걸리는 초]…] 그 시각부터 해당 해까지 선이 그려짐 (처음 값 = from) · from 처음부터 그려져 있는 해 · red [해 시작, 해 끝, cue|초, 초] 붉은 구간
  //     marks [[해, 값, 글, cue|초, 색, dx, dy]] · axis 'wide'|'zoom' 해 눈금 · ylab true 면 1~5조 눈금
  D.nxnva_mcap = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, [bx0, by0, bx1, by1] = (it.box || [200, 120, 1720, 760]).map((v, i) => v - (i % 2 ? it.y || 0 : it.x || 0));
    const a = seg(age, 0, it.fin || 0.6); if (a <= 0) return;
    const zt = tt(info, it.zoom, 999), zu = E.inOutCubic(seg(age, zt, zt + (it.zdur || 1.4)));
    const r0 = it.r0 || [1999, 2027], r1 = it.r1 || r0, ya = lerp(r0[0], r1[0], zu), yb = lerp(r0[1], r1[1], zu), ymax = it.ymax || 6.2;
    const X_ = (yr) => bx0 + ((yr - ya) / (yb - ya)) * (bx1 - bx0), Y_ = (v) => by1 - (v / ymax) * (by1 - by0);
    let head = it.from || r0[0];
    (it.line || []).forEach(([yEnd, c, d]) => { const tc = tt(info, c, 0), u = E.inOutSine(seg(age, tc, tc + (d || 2))); if (u > 0) head = Math.max(head, lerp(head, yEnd, u)); });
    let redHead = null; const R = it.red;
    if (R) { const tc = tt(info, R[2], 99), u = E.inOutSine(seg(age, tc, tc + (R[3] || 1.2))); if (u > 0) redHead = lerp(R[0], R[1], u); }
    ctx.save(); ctx.globalAlpha *= a; ctx.beginPath(); ctx.rect(bx0 - 160, by0 - 200, bx1 - bx0 + 200, by1 - by0 + 280); ctx.clip();
    // 눈금
    ctx.lineWidth = 1.2;
    if (it.ylab !== false) for (let v = 1; v <= 5; v++) { const y = Y_(v); ctx.strokeStyle = 'rgba(239,232,216,0.12)'; ctx.beginPath(); ctx.moveTo(bx0, y); ctx.lineTo(bx1, y); ctx.stroke();
      txt(ctx, `${v}조`, bx0 - 16, y + 12, { font: 'sans', size: 30, color: 'rgba(167,162,150,0.85)', align: 'right', weight: 600 }); }
    ctx.strokeStyle = 'rgba(239,232,216,0.45)'; ctx.beginPath(); ctx.moveTo(bx0, by1); ctx.lineTo(bx1, by1); ctx.stroke();
    const span = yb - ya, stepY = span > 12 ? 5 : 1;
    for (let y = Math.ceil(ya / stepY) * stepY; y <= yb; y += stepY) { const x = X_(y); if (x < bx0 - 2 || x > bx1 + 2) continue;
      ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.beginPath(); ctx.moveTo(x, by1); ctx.lineTo(x, by1 + 10); ctx.stroke();
      txt(ctx, String(y), x, by1 + 46, { font: 'sans', size: 30, color: 'rgba(167,162,150,0.9)', weight: 600 }); }
    // 선
    const pts = []; for (let i = 0; i < MCAP.length; i += 2) { const yr = MCAP[i]; if (yr > head) break; if (yr < ya - 0.5) continue; pts.push([X_(yr), Y_(MCAP[i + 1])]); }
    if (pts.length > 1) {
      const g = ctx.createLinearGradient(0, by0, 0, by1); g.addColorStop(0, 'rgba(232,199,90,0.22)'); g.addColorStop(1, 'rgba(232,199,90,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(pts[0][0], by1); pts.forEach(([x, y]) => ctx.lineTo(x, y)); ctx.lineTo(pts[pts.length - 1][0], by1); ctx.closePath(); ctx.fill();
      ctx.save(); chalk(ctx, 4, GOLD); glowGold(ctx, 12); ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); ctx.restore();
      const [hx, hy] = pts[pts.length - 1]; if (redHead == null) glowDot(ctx, hx, hy, 28, 0.8);
    }
    if (redHead != null) {
      const rp = []; for (let i = 0; i < MCAP.length; i += 2) { const yr = MCAP[i]; if (yr < R[0] - 1e-4) continue; if (yr > redHead) break; rp.push([X_(yr), Y_(MCAP[i + 1])]); }
      if (rp.length > 1) { ctx.save(); chalk(ctx, 5, RED); ctx.shadowColor = 'rgba(208,101,91,0.8)'; ctx.shadowBlur = 14; ctx.beginPath(); rp.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); ctx.restore();
        const [hx, hy] = rp[rp.length - 1]; glowDot(ctx, hx, hy, 26, 0.8, '230,120,110'); }
    }
    ctx.restore();
    // 점 + 글 (자르지 않음)
    (it.marks || []).forEach(([yr, v, s, c, col, dx, dy]) => {
      const tc = tt(info, c, 0), m = E.outCubic(seg(age, tc, tc + 0.6)); if (m <= 0) return;
      const x = X_(yr), y = Y_(v), cl = col === 'red' ? RED : col === 'ivory' ? LIGHT : GOLD;
      ctx.save(); ctx.globalAlpha *= a;
      glowDot(ctx, x, y, 40 * m, 0.7 * m, col === 'red' ? '230,120,110' : '255,224,160');
      ctx.fillStyle = cl; ctx.beginPath(); ctx.arc(x, y, 9 * m, 0, TAU); ctx.fill();
      if (s) { ctx.globalAlpha *= m; chalk(ctx, 2, 'rgba(239,232,216,0.5)'); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + (dx || -40) * 0.7, y + (dy || -60) * 0.7); ctx.stroke(); noGlow(ctx);
        X.text(ctx, s, x + (dx || -40), y + (dy || -60), { font: 'hand', size: 50, color: cl, align: (dx || -40) < 0 ? 'right' : 'left', plate: 'rgba(6,7,10,0.72)' }); }
      ctx.restore();
    });
    const A = it.arrow;                                                     // [해0, 값0, 해1, 값1, 글, cue]
    if (A) { const tc = tt(info, A[5], 99), u = E.inOutSine(seg(age, tc, tc + 0.7)); if (u > 0) {
      const x0 = X_(A[0]) + 60, y0 = Y_(A[1]), x1 = X_(A[2]) + 60, y1 = Y_(A[3]);
      ctx.save(); chalk(ctx, 6, RED); ctx.shadowColor = 'rgba(208,101,91,0.7)'; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0, lerp(y0, y1, u)); ctx.stroke();
      if (u > 0.9) { ctx.beginPath(); ctx.moveTo(x0 - 16, y1 - 22); ctx.lineTo(x0, y1); ctx.lineTo(x0 + 16, y1 - 22); ctx.stroke(); }
      ctx.restore(); lab(ctx, A[4], A[6] != null ? A[6] - (it.x || 0) : x0 + 30, A[7] != null ? A[7] - (it.y || 0) : (y0 + y1) / 2 + 20, seg(u, 0.5, 1), { font: 'serif', size: 64, color: RED, align: A[6] != null ? 'center' : 'left', weight: 800, plate: 'rgba(6,7,10,0.72)' }); } }
  };
  X.SELF.nxnva_mcap = 0.01;

  // ---------------------------------------------------------------- k8 시가총액 = 주식 한 장 × 주식 더미 → 저울 위 회사 건물 + 값표. a b c grow (cue)
  D.nxnva_worth = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.a, 0.3), tb = tt(info, it.b, 1.5), tc = tt(info, it.c, 3), tg = tt(info, it.grow, 5);
    const ticket = (x, y, w, h, p, o) => {
      ctx.save(); ctx.translate(x, y); if (o && o.rot) ctx.rotate(o.rot);
      if (p > 0.3) { ctx.fillStyle = `rgba(18,20,24,${0.95 * seg(p, 0.3, 0.6)})`; ctx.fillRect(-w / 2, -h / 2, w, h); }
      chalk(ctx, 3, o && o.col); drawPaths(ctx, [box(-w / 2, -h / 2, w, h), box(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20)], p); ctx.restore();
    };
    // 한 장
    const pa = E.inOutSine(seg(age, ta, ta + 0.8));
    ticket(-600, -40, 210, 130, pa);
    lab(ctx, '주식 1주', -600, -40, seg(pa, 0.6, 1), { font: 'serif', size: 40, color: LIGHT });
    lab(ctx, it.price || '207달러', -600, 70, seg(age, ta + 0.6, ta + 1.0), { size: 46, color: GOLD });
    lab(ctx, '×', -420, 10, seg(age, tb - 0.3, tb), { font: 'serif', size: 80, color: GRAY });
    // 더미
    const pb = seg(age, tb, tb + 1.2);
    for (let i = 0; i < 12; i++) { const f = E.outCubic(seg(pb, i / 14, i / 14 + 0.3)); if (f <= 0) continue; ticket(-250 + (i % 3) * 8, 40 - i * 16 + (1 - f) * -60, 190, 110, 1, { rot: (i % 2 ? 0.03 : -0.02) }); }
    lab(ctx, it.count || '약 243억 주', -240, 140, seg(pb, 0.7, 1), { size: 46, color: GOLD });
    lab(ctx, '=', -60, 10, seg(age, tc - 0.3, tc), { font: 'serif', size: 80, color: GRAY });
    // 저울 위 회사 건물
    const pc = E.inOutSine(seg(age, tc, tc + 1.0)), gr = E.inOutSine(seg(age, tg, tg + 1.6));
    const sx = 330, sy = 200;
    ctx.save(); chalk(ctx, 3.5); drawPaths(ctx, [[[sx - 200, sy], [sx + 200, sy]], [[sx, sy], [sx, sy + 80]], [[sx - 90, sy + 80], [sx + 90, sy + 80]]], pc); ctx.restore();
    const bs = 1 + 0.32 * gr, BW = 220 * bs, BH = 230 * bs;
    ctx.save(); ctx.translate(sx, sy - 4);
    if (pc > 0.3) { ctx.fillStyle = `rgba(14,16,20,${0.9 * seg(pc, 0.3, 0.6)})`; ctx.fillRect(-BW / 2, -BH, BW, BH); }
    const bp = [box(-BW / 2, -BH, BW, BH), [[-BW / 2 - 14, -BH], [0, -BH - 70 * bs], [BW / 2 + 14, -BH]]];
    for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) bp.push(box(-BW / 2 + 22 * bs + c * 48 * bs, -BH + 26 * bs + r * 50 * bs, 26 * bs, 30 * bs));
    chalk(ctx, 3.2, gr > 0 ? GOLD : CH); if (gr > 0) glowGold(ctx, 14 * gr); drawPaths(ctx, bp, pc); ctx.restore();
    // 값표
    const tg2 = seg(pc, 0.6, 1);
    if (tg2 > 0) { const lx = sx + BW / 2 + 70, ly = sy - BH - 30 + Math.sin(t * 1.4) * 4;
      ctx.save(); ctx.globalAlpha *= tg2; chalk(ctx, 2.5); ctx.beginPath(); ctx.moveTo(sx + BW / 2 - 10, sy - BH + 30); ctx.lineTo(lx - 80, ly); ctx.stroke(); noGlow(ctx);
      ctx.fillStyle = 'rgba(8,9,12,0.85)'; ctx.beginPath(); ctx.roundRect(lx - 90, ly - 54, 300, 104, 14); ctx.fill(); chalk(ctx, 2.5, GOLD); ctx.stroke(); noGlow(ctx);
      X.text(ctx, '회사의 몸값', lx + 60, ly - 10, { font: 'hand', size: 40, color: LIGHT }); X.text(ctx, it.val || '5조 달러', lx + 60, ly + 38, { font: 'serif', size: 44, color: GOLD, weight: 800 }); ctx.restore(); }
    if (gr > 0) { const top = sy - 4 - BH - 70 * bs, ay0 = top - 20, ay1 = top - 20 - 130 * gr;
      ctx.save(); chalk(ctx, 5, GOLD); glowGold(ctx, 14); ctx.beginPath(); ctx.moveTo(sx, ay0); ctx.lineTo(sx, ay1); ctx.stroke(); ctx.beginPath(); ctx.moveTo(sx - 16, ay1 + 20); ctx.lineTo(sx, ay1); ctx.lineTo(sx + 16, ay1 + 20); ctx.stroke(); ctx.restore();
      lab(ctx, it.gl || '1년 가까이 더', sx + 40, (ay0 + ay1) / 2 + 14, seg(gr, 0.4, 1), { size: 46, color: GOLD, align: 'left' }); }
  };
  X.SELF.nxnva_worth = 0.01;

  // ---------------------------------------------------------------- 막대 비교: bars [[이름, 값, 값 글, cue|초, 'solid'|'dash'|'gold', 아래 글]] · max · H 높이 · bw 막대 폭 · gap
  //   third [막대 번호, 글, cue] 그 막대의 1/3 높이에 점선 · ratio [i, j, 글, cue] 두 막대 사이 화살 글
  D.nxnva_bars = (ctx, it, k, age, info) => {
    const B = it.bars || [], n = B.length, H = it.H || 520, bw = it.bw || 220, gap = it.gap || 160, max = it.max || Math.max(...B.map((b) => b[1]));
    const W = n * bw + (n - 1) * gap, x0 = -W / 2;
    const ba = seg(age, 0, 0.5); if (ba <= 0) return;
    ctx.save(); ctx.globalAlpha *= ba; chalk(ctx, 3); ctx.beginPath(); ctx.moveTo(x0 - 80, 0); ctx.lineTo(x0 + W + 80, 0); ctx.stroke(); ctx.restore();
    const tops = [];
    B.forEach(([name, v, vs, c, sty, sub], i) => {
      const tc = tt(info, c, 0.3), g = E.outCubic(seg(age, tc, tc + (it.gdur || 1.0))), x = x0 + i * (bw + gap), h = (v / max) * H * g;
      tops.push([x + bw / 2, -(v / max) * H]);
      lab(ctx, name, x + bw / 2, 56, seg(age, tc - 0.3, tc + 0.2), { size: 44, color: GRAY });
      if (sub) lab(ctx, sub, x + bw / 2, 108, seg(age, tc, tc + 0.4), { size: 36, color: 'rgba(167,162,150,0.85)' });
      if (g <= 0) return;
      ctx.save();
      if (sty === 'dash') { ctx.setLineDash([14, 10]); chalk(ctx, 3.5, 'rgba(239,232,216,0.7)'); ctx.strokeRect(x, -h, bw, h); ctx.fillStyle = 'rgba(239,232,216,0.05)'; ctx.fillRect(x, -h, bw, h); }
      else if (sty === 'gold') { const gg = ctx.createLinearGradient(0, -h, 0, 0); gg.addColorStop(0, 'rgba(255,214,130,0.95)'); gg.addColorStop(1, 'rgba(200,150,60,0.75)'); ctx.fillStyle = gg; glowGold(ctx, 18); ctx.fillRect(x, -h, bw, h); }
      else { ctx.fillStyle = 'rgba(239,232,216,0.28)'; ctx.fillRect(x, -h, bw, h); chalk(ctx, 3); ctx.strokeRect(x, -h, bw, h); }
      ctx.restore();
      lab(ctx, vs, x + bw / 2, -h - 26, seg(g, 0.6, 1), { font: 'serif', size: it.vsize || 58, color: sty === 'gold' ? GOLD : LIGHT, weight: 800 });
    });
    const T3 = it.third;
    if (T3) { const tc = tt(info, T3[2], 99), u = E.inOutSine(seg(age, tc, tc + 0.7)); if (u > 0) { const [cx] = tops[T3[0]], y = tops[T3[0]][1] / 3;
      ctx.save(); ctx.setLineDash([10, 8]); chalk(ctx, 3.5, RED); ctx.beginPath(); ctx.moveTo(cx - bw / 2 - 30, y); ctx.lineTo(cx - bw / 2 - 30 + (bw + gap + bw + 60) * u, y); ctx.stroke(); ctx.restore();
      lab(ctx, T3[1], cx - bw / 2 - 40, y + 14, seg(u, 0.6, 1), { size: 40, color: RED, align: 'right' }); } }
    const RT = it.ratio;
    if (RT) { const tc = tt(info, RT[3], 99), u = E.inOutSine(seg(age, tc, tc + 0.8)); if (u > 0) { const [ax, ay] = tops[RT[0]], [bx, by2] = tops[RT[1]];
      const S = [ax + 20, ay - 90], Cc = [(ax + bx) / 2, Math.min(ay, by2) - (it.rh || 230)], T = [bx - 30, by2 - 100], pts = [];
      for (let q = 0; q <= 30; q++) { const v = q / 30; pts.push([(1 - v) * (1 - v) * S[0] + 2 * (1 - v) * v * Cc[0] + v * v * T[0], (1 - v) * (1 - v) * S[1] + 2 * (1 - v) * v * Cc[1] + v * v * T[1]]); }
      ctx.save(); chalk(ctx, 4, GOLD); glowGold(ctx, 12); drawPaths(ctx, [pts], u);
      if (u > 0.95) { const [px, py] = pts[30], [qx, qy] = pts[27], an = Math.atan2(py - qy, px - qx); ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px - 20 * Math.cos(an - 0.5), py - 20 * Math.sin(an - 0.5)); ctx.moveTo(px, py); ctx.lineTo(px - 20 * Math.cos(an + 0.5), py - 20 * Math.sin(an + 0.5)); ctx.stroke(); }
      ctx.restore(); lab(ctx, RT[2], Cc[0], Cc[1] + 50, seg(u, 0.5, 1), { font: 'serif', size: 54, color: GOLD, weight: 800 }); } }
  };
  X.SELF.nxnva_bars = 0.01;

  // ---------------------------------------------------------------- k13 지폐 10장: go 에 9장 남짓이 오른쪽 데이터센터로 날아가고, 1장 남짓만 왼쪽 게임 패드 쪽에 남음 (frac = 데이터센터 몫)
  D.nxnva_bills = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tg = tt(info, it.go, 1.5), frac = it.frac || 0.925, n = 10, bw = 120, bh = 62, gap = 18, W = n * bw + (n - 1) * gap;
    const L = it.left || [-640, 250], R = it.right || [600, 250];
    const ap = seg(age, 0, 1.0);
    // 왼쪽 게임 패드 · 오른쪽 데이터센터 (그려짐)
    ctx.save(); ctx.translate(L[0], L[1]);
    const pad = []; for (let q = 0; q <= 40; q++) { const a = (q / 40) * TAU, rx = 110 + 14 * Math.cos(2 * a), ry = 52 + 26 * Math.max(0, Math.sin(a)) ** 2; pad.push([Math.cos(a) * rx, Math.sin(a) * ry]); }
    chalk(ctx, 3.4); drawPaths(ctx, [pad, [[-76, -10], [-36, -10]], [[-56, -30], [-56, 10]], arcPts(56, -18, 9, 9, 0, TAU, 10), arcPts(80, 2, 9, 9, 0, TAU, 10)], E.inOutSine(ap)); ctx.restore();
    ctx.save(); ctx.translate(R[0], R[1] + 70);
    const dw = 330, dh = 190, dp = [[[-dw / 2 - 40, 0], [dw / 2 + 40, 0]], [[-dw / 2, 0], [-dw / 2, -dh], [dw / 2, -dh], [dw / 2, 0]]];
    for (let i = 0; i < 6; i++) dp.push(box(-dw / 2 + 20 + i * 50, -dh + 24, 36, dh - 40));
    if (ap > 0.3) { ctx.fillStyle = 'rgba(12,14,18,0.9)'; ctx.fillRect(-dw / 2, -dh, dw, dh); }
    chalk(ctx, 3.4); drawPaths(ctx, dp, E.inOutSine(ap)); noGlow(ctx);
    const got = seg(age, tg + 0.4, tg + 2.2);
    for (let i = 0; i < 6; i++) for (let j = 0; j < 7; j++) { const on = 0.5 + 0.5 * Math.sin(t * 3 + i * 2 + j); ctx.fillStyle = `rgba(232,199,90,${(0.15 + 0.8 * got) * on})`; ctx.fillRect(-dw / 2 + 30 + i * 50, -dh + 36 + j * 20, 14, 4); }
    ctx.restore();
    // 지폐
    const bill = (x, y, w, h, a, col, cut) => {
      ctx.save(); ctx.translate(x, y); ctx.globalAlpha *= a;
      ctx.fillStyle = col === 'gold' ? 'rgba(80,66,30,0.92)' : 'rgba(26,28,32,0.95)'; ctx.fillRect(-w / 2, -h / 2, w, h);
      chalk(ctx, 2.6, col === 'gold' ? GOLD : CH); ctx.strokeRect(-w / 2, -h / 2, w, h); ctx.strokeRect(-w / 2 + 7, -h / 2 + 7, w - 14, h - 14);
      noGlow(ctx); if (!cut) { ctx.beginPath(); ctx.ellipse(0, 0, h * 0.3, h * 0.3, 0, 0, TAU); ctx.stroke(); X.text(ctx, '$', 0, 10, { font: 'serif', size: 28, color: col === 'gold' ? GOLD : LIGHT }); }
      ctx.restore();
    };
    for (let i = 0; i < n; i++) {
      const bx = -W / 2 + bw / 2 + i * (bw + gap), by = -250, ai = E.outCubic(seg(age, 0.2 + i * 0.06, 0.6 + i * 0.06)); if (ai <= 0) continue;
      const del = i * 0.11, u = E.inOutCubic(seg(age, tg + del, tg + del + 0.9));
      if (i < 9) {
        const ex = R[0] - 90 + (i % 3) * 70, ey = R[1] - 160 - Math.floor(i / 3) * 18, cx = (bx + ex) / 2, cy = Math.min(by, ey) - 160;
        const x = (1 - u) * (1 - u) * bx + 2 * (1 - u) * u * cx + u * u * ex, y = (1 - u) * (1 - u) * by + 2 * (1 - u) * u * cy + u * u * ey, s = lerp(1, 0.6, u);
        bill(x, y, bw * s, bh * s, ai, u > 0.3 ? 'gold' : null);
      } else {                                                                 // 마지막 한 장: frac 몫(조각)만 오른쪽, 나머지는 왼쪽 패드 쪽으로
        const fr = (frac * 10) - 9, cutW = bw * fr, restW = bw - cutW, us = E.inOutCubic(seg(age, tg + 1.3, tg + 2.3));
        if (us <= 0) bill(bx, by, bw, bh, ai, null);
        else {
          const ex = R[0] + 120, ey = R[1] - 200, x1 = lerp(bx + bw / 2 - cutW / 2 + 10 * Math.min(1, us * 6), ex, us), y1 = lerp(by, ey, us) - Math.sin(us * Math.PI) * 140;
          bill(x1, y1, cutW * lerp(1, 0.6, us), bh * lerp(1, 0.6, us), ai, 'gold', true);
          const lx = lerp(bx - bw / 2 + restW / 2 - 10 * Math.min(1, us * 6), L[0], us), ly = lerp(by, L[1] - 130, us) - Math.sin(us * Math.PI) * 120;
          bill(lx, ly, restW, bh, ai, null, true);
        }
      }
    }
  };
  X.SELF.nxnva_bills = 0.01;

  // ---------------------------------------------------------------- k204 사람 점 (한 점 = 100명): 가운데서 번져 화면을 채우고 · rd 에 왼쪽부터 gold 개가 금빛으로
  D.nxnva_people = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, C = it.cols || 30, Rw = it.rows || 14, N = it.n || 420, G = it.gold || 310, sp = it.sp || 48, tr = tt(info, it.rd, 99);
    const W = (C - 1) * sp, H = (Rw - 1) * sp * 1.15;
    for (let i = 0; i < N; i++) {
      const c = Math.floor(i / Rw), r = i % Rw, x = -W / 2 + c * sp, y = -H / 2 + r * sp * 1.15, d = Math.hypot(x, y * 1.6) / Math.hypot(W / 2, H * 0.8);
      const a = E.outCubic(seg(age, d * 1.1, d * 1.1 + 0.35)); if (a <= 0) continue;
      const gi = i < G ? E.outCubic(seg(age, tr + (c / C) * 1.1, tr + (c / C) * 1.1 + 0.35)) : 0;
      ctx.save(); ctx.translate(x, y + (1 - a) * 8); ctx.globalAlpha *= a;
      const col = gi > 0 ? `rgba(${Math.round(lerp(220, 255, gi))},${Math.round(lerp(214, 206, gi))},${Math.round(lerp(200, 120, gi))},${lerp(0.55, 0.98, gi)})` : 'rgba(220,214,200,0.5)';
      ctx.fillStyle = col; ctx.beginPath(); ctx.arc(0, -9, 6.5, 0, TAU); ctx.fill();
      ctx.beginPath(); ctx.moveTo(-10, 12); ctx.quadraticCurveTo(-10, -1, 0, -1); ctx.quadraticCurveTo(10, -1, 10, 12); ctx.closePath(); ctx.fill();
      ctx.restore();
    }
    const gw = seg(age, tr + 0.3, tr + 1.4);                               // 금빛 무리 뒤 옅은 빛 (점마다 그림자를 주지 않고 한 번에)
    if (gw > 0) { const gx1 = -W / 2 + (Math.ceil(G / Rw) - 1) * sp, cx = (-W / 2 + gx1) / 2, g = ctx.createRadialGradient(cx, 0, 0, cx, 0, (gx1 + W / 2) * 0.75);
      g.addColorStop(0, `rgba(255,206,120,${0.16 * gw})`); g.addColorStop(1, 'rgba(255,206,120,0)'); ctx.fillStyle = g; ctx.fillRect(-W / 2 - 40, -H / 2 - 40, gx1 + W / 2 + 80, H + 80); }
    const ba = seg(age, tr + 1.2, tr + 1.7);                               // 금빛 묶음 괄호
    if (ba > 0) { const gx1 = -W / 2 + (Math.ceil(G / Rw) - 1) * sp + sp / 2; ctx.save(); ctx.globalAlpha *= ba; chalk(ctx, 3.5, GOLD); glowGold(ctx, 10);
      ctx.beginPath(); ctx.moveTo(-W / 2 - 14, H / 2 + 30); ctx.lineTo(-W / 2 - 14, H / 2 + 46); ctx.lineTo(gx1, H / 2 + 46); ctx.lineTo(gx1, H / 2 + 30); ctx.stroke(); ctx.restore(); }
  };
  X.SELF.nxnva_people = 0.01;

  // ---------------------------------------------------------------- 도넛 원그래프: slices [[몫(0~1), 'gold'|'ivory'|'red', cue|초, 글, 글 반지름 배율]] (12시부터 시계 방향) · rest 나머지 회색 글
  D.nxnva_pie = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.r || 230, th = it.th || 86, a = seg(age, 0, 0.6); if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.strokeStyle = 'rgba(167,162,150,0.22)'; ctx.lineWidth = th; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke();
    chalk(ctx, 2, 'rgba(239,232,216,0.4)'); ctx.beginPath(); ctx.arc(0, 0, R + th / 2, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, R - th / 2, 0, TAU); ctx.stroke(); noGlow(ctx);
    let acc = -Math.PI / 2;
    (it.slices || []).forEach(([f, col, c, s, lr]) => {
      const tc = tt(info, c, 0.3), u = E.inOutSine(seg(age, tc, tc + 0.9)), a0 = acc, a1 = acc + f * TAU; acc = a1;
      if (u <= 0) return;
      const cl = col === 'ivory' ? 'rgba(239,232,216,0.85)' : col === 'red' ? 'rgba(208,101,91,0.9)' : 'rgba(232,199,90,0.95)';
      ctx.save(); ctx.strokeStyle = cl; ctx.lineWidth = th - 4; if (col !== 'ivory') glowGold(ctx, 16); ctx.beginPath(); ctx.arc(0, 0, R, a0, lerp(a0, a1, u)); ctx.stroke(); ctx.restore();
      ctx.save(); ctx.strokeStyle = 'rgba(10,11,14,1)'; ctx.lineWidth = 4; [a0, lerp(a0, a1, u)].forEach((aa) => { ctx.beginPath(); ctx.moveTo(Math.cos(aa) * (R - th / 2), Math.sin(aa) * (R - th / 2)); ctx.lineTo(Math.cos(aa) * (R + th / 2), Math.sin(aa) * (R + th / 2)); ctx.stroke(); }); ctx.restore();
      if (s) { const am = (a0 + a1) / 2, rr = R * (lr || 1.62); lab(ctx, s, Math.cos(am) * rr, Math.sin(am) * rr + 16, seg(u, 0.6, 1), { font: 'serif', size: it.ls || 54, color: col === 'ivory' ? LIGHT : col === 'red' ? RED : GOLD, weight: 800 }); }
    });
    if (it.center) lab(ctx, it.center, 0, (it.cs || 46) * 0.36, seg(age, 0.4, 0.9), { size: it.cs || 46, color: it.cc === 'gold' ? GOLD : GRAY, font: (it.cs || 46) > 60 ? 'serif' : 'hand', weight: 800 });
    ctx.restore();
  };
  X.SELF.nxnva_pie = 0.01;

  // ---------------------------------------------------------------- k17 두 빛 이름표 사이 굵은 금빛 선(link) + 아래 원근 바닥에 서버 선반이 가운데부터 줄지어 깔림(racks)
  D.nxnva_link = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, D2 = it.d || 560, tl = tt(info, it.link, 2), trk = tt(info, it.racks, 3.5);
    [[-D2, it.la || '엔비디아', 0.2], [D2, it.lb || '오픈AI', tt(info, it.bT, 0.6)]].forEach(([x, s, t0]) => {
      const a = E.outCubic(seg(age, t0, t0 + 0.7)); if (a <= 0) return;
      ctx.save(); ctx.globalAlpha *= a; glowDot(ctx, x, -40, 150, 0.22 * (0.85 + 0.15 * Math.sin(t * 1.5 + x))); chalk(ctx, 3); ctx.beginPath(); ctx.arc(x, -40, 92, 0, TAU); ctx.stroke(); noGlow(ctx);
      ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.ellipse(x, -40, 130, 40, t * 0.3, 0, TAU); ctx.stroke(); ctx.restore();
      lab(ctx, s, x, -22, a, { font: 'serif', size: 50, color: LIGHT, weight: 800 });
    });
    const u = E.inOutCubic(seg(age, tl, tl + 1.0));
    if (u > 0) { const x0 = -D2 + 100, x1 = D2 - 100;
      ctx.save(); ctx.strokeStyle = 'rgba(255,206,120,0.35)'; ctx.lineWidth = 26; ctx.lineCap = 'round'; ctx.filter = 'blur(8px)'; ctx.beginPath(); ctx.moveTo(x0, -40); ctx.lineTo(lerp(x0, x1, u), -40); ctx.stroke(); ctx.filter = 'none';
      chalk(ctx, 10, GOLD); glowGold(ctx, 20); ctx.beginPath(); ctx.moveTo(x0, -40); ctx.lineTo(lerp(x0, x1, u), -40); ctx.stroke(); ctx.restore();
      if (u >= 1) for (let i = 0; i < 18; i++) { const v = (t * 0.5 + i / 18) % 1; glowDot(ctx, lerp(x0, x1, v), -40, 10, 0.9 * Math.sin(v * Math.PI)); } }
    // 원근 바닥 위 선반
    const ra = it.pre ? Math.max(0.35 * seg(age, 0.6, 1.4), seg(age, trk, trk + 0.5)) : seg(age, trk, trk + 0.5);
    if (ra > 0) {
      const hy = 120, vx = 0, rows = 3, per = 9;
      ctx.save(); ctx.globalAlpha *= ra; ctx.strokeStyle = 'rgba(239,232,216,0.18)'; ctx.lineWidth = 1.2;
      for (let i = -8; i <= 8; i++) { ctx.beginPath(); ctx.moveTo(vx + i * 30, hy); ctx.lineTo(vx + i * 260, 420); ctx.stroke(); } ctx.restore();
      for (let r = rows - 1; r >= 0; r--) for (let j = 0; j < per; j++) {
        const side = j % 2 ? 1 : -1, idx = Math.ceil(j / 2), on0 = E.outCubic(seg(age, trk + idx * 0.16 + r * 0.25, trk + idx * 0.16 + r * 0.25 + 0.4)), on = it.pre ? Math.max(0.3 * seg(age, 0.6 + idx * 0.1, 1.2 + idx * 0.1), on0) : on0; if (on <= 0) continue;
        const depth = 0.45 + r * 0.25, x = vx + side * idx * 120 * depth, yb = hy + 70 + r * 90, w = 64 * depth, h = 120 * depth;
        ctx.save(); ctx.globalAlpha *= on; ctx.translate(x, yb + (1 - on) * 30);
        ctx.fillStyle = 'rgba(14,16,20,0.95)'; ctx.fillRect(-w / 2, -h, w, h); chalk(ctx, 2.2); ctx.strokeRect(-w / 2, -h, w, h); noGlow(ctx);
        for (let q = 0; q < 6 && on0 > 0; q++) { const bl = (0.5 + 0.5 * Math.sin(t * 4 + q + j * 1.7 + r)) * on0; ctx.fillStyle = (q + j) % 3 ? `rgba(127,179,200,${0.6 * bl})` : `rgba(232,199,90,${0.9 * bl})`; ctx.fillRect(-w / 2 + 6, -h + 8 + q * (h - 14) / 6, 6 * depth + 2, 3); }
        ctx.restore();
      }
    }
  };
  X.SELF.nxnva_link = 0.01;

  // ---------------------------------------------------------------- k18 번개 10개(gw 에 차례로 켜짐) + 그 아래 금화 더미가 차례로 쌓임(coin) · ghost true 면 다 쌓인 모습을 흐린 점선으로 (k19)
  D.nxnva_bolts = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = 10, sp = it.sp || 150, W = (n - 1) * sp, tg = tt(info, it.gw, 0.3), tc = tt(info, it.coin, 2.5), gh = it.ghost;
    const ga = gh ? seg(age, 0, 0.6) * (1 - 0.65 * seg(age, tt(info, it.dim, 99), tt(info, it.dim, 99) + 1.0)) : 1;
    ctx.save(); ctx.globalAlpha *= ga;
    if (gh && it.paper) { const PW = W + 260, PH = 560; ctx.save(); ctx.fillStyle = 'rgba(30,29,26,0.9)'; ctx.beginPath(); ctx.moveTo(-PW / 2, -PH / 2 - 120); ctx.lineTo(PW / 2 - 50, -PH / 2 - 120); ctx.lineTo(PW / 2, -PH / 2 - 70); ctx.lineTo(PW / 2, PH / 2 - 60); ctx.lineTo(-PW / 2, PH / 2 - 60); ctx.closePath(); ctx.fill(); ctx.setLineDash([12, 9]); chalk(ctx, 2.5, 'rgba(239,232,216,0.55)'); ctx.stroke(); ctx.restore(); }
    for (let i = 0; i < n; i++) {
      const x = -W / 2 + i * sp, on = gh ? 1 : E.outCubic(seg(age, tg + i * 0.12, tg + i * 0.12 + 0.35));
      const pre = gh ? 0 : seg(age, i * 0.05, i * 0.05 + 0.5) * (1 - on);
      if (pre > 0) { ctx.save(); ctx.globalAlpha *= pre * 0.55; boltPath(ctx, x, -200, 62); ctx.setLineDash([6, 6]); chalk(ctx, 2.2, 'rgba(239,232,216,0.7)'); ctx.stroke(); ctx.restore(); }
      if (on > 0) { ctx.save(); boltPath(ctx, x, -200, 62);
        if (!gh) { ctx.fillStyle = `rgba(232,199,90,${0.85 * on})`; glowGold(ctx, 22 * on); ctx.fill(); }
        chalk(ctx, 3, gh ? 'rgba(239,232,216,0.85)' : GOLD); if (gh) ctx.setLineDash([8, 7]); ctx.stroke(); ctx.restore();
        if (!gh) glowDot(ctx, x, -200, 70, 0.25 * on * (0.8 + 0.2 * Math.sin(t * 5 + i))); }
      const cs = gh ? 1 : E.outCubic(seg(age, tc + i * 0.2, tc + i * 0.2 + 0.5)), nc = 9;
      for (let q = 0; q < nc; q++) { const f = gh ? 1 : seg(cs, q / nc, (q + 1) / nc); if (f <= 0) continue;
        const y = 140 - q * 16 - (1 - f) * 40;
        ctx.save(); ctx.globalAlpha *= f;
        if (gh) { ctx.setLineDash([6, 6]); ctx.strokeStyle = 'rgba(232,199,90,0.75)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(x, y, 48, 15, 0, 0, TAU); ctx.stroke(); }
        else coin(ctx, x, y, 48, 'rgba(232,199,90,0.32)', 'rgba(255,224,160,0.85)');
        ctx.restore(); }
      if (!gh && cs > 0 && cs < 1) { ctx.save(); ctx.strokeStyle = `rgba(255,214,130,${0.5 * (1 - cs)})`; ctx.lineWidth = 2; ctx.setLineDash([6, 8]); ctx.beginPath(); ctx.moveTo(x, -140); ctx.lineTo(x, 140 - 9 * 16); ctx.stroke(); ctx.restore(); }
    }
    ctx.restore();
  };
  X.SELF.nxnva_bolts = 0.01;

  // ---------------------------------------------------------------- k21 광장: 원근 타원 광장 둘레에 노점(모델 가게) · 작은 모델 상자들이 오감 · flag 에 가운데 깃발 · open 에 네 문이 열리고 다른 색 칩들이 들어옴
  D.nxnva_plaza = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, RX = it.rx || 620, RY = it.ry || 190, tf = tt(info, it.flag, 3), to = tt(info, it.open, 6);
    const dp = E.inOutSine(seg(age, 0, 1.4));
    ctx.save(); chalk(ctx, 3.2); drawPaths(ctx, [arcPts(0, 0, RX, RY, 0, TAU, 72), arcPts(0, 0, RX * 0.55, RY * 0.55, 0, TAU, 48)], dp); ctx.restore();
    const NS = 12, stalls = [];
    for (let i = 0; i < NS; i++) { const a = (i / NS) * TAU + 0.13, x = Math.cos(a) * RX * 0.86, y = Math.sin(a) * RY * 0.86; stalls.push([x, y]); }
    stalls.slice().sort((p, q) => p[1] - q[1]).forEach(([x, y], i) => {                 // 노점 (뒤 → 앞)
      const sa = E.outCubic(seg(age, 0.4 + i * 0.06, 0.8 + i * 0.06)); if (sa <= 0) return; const sc = 0.75 + 0.25 * ((y + RY) / (2 * RY));
      ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.globalAlpha *= sa;
      ctx.fillStyle = 'rgba(12,16,28,0.9)'; ctx.fillRect(-34, -62, 68, 50); chalk(ctx, 2.4); ctx.strokeRect(-34, -62, 68, 50);
      ctx.beginPath(); ctx.moveTo(-42, -62); ctx.lineTo(0, -88); ctx.lineTo(42, -62); ctx.stroke(); noGlow(ctx);
      for (let q = 0; q < 3; q++) { ctx.fillStyle = `rgba(239,232,216,${0.4 + 0.3 * Math.sin(t * 2 + q + i)})`; ctx.fillRect(-24 + q * 18, -50, 12, 12); }
      ctx.restore();
    });
    // 오가는 모델 상자
    const ma = seg(age, 1.0, 1.6);
    if (ma > 0) { const r = M.rng(it.seed || 21);
      for (let i = 0; i < 22; i++) { const a = Math.floor(r() * NS), b = (a + 1 + Math.floor(r() * (NS - 1))) % NS, sp2 = 0.12 + r() * 0.12, u = (t * sp2 + r()) % 1;
        const [ax, ay] = stalls[a], [bx, by] = stalls[b], x = lerp(ax, bx, u), y = lerp(ay, by, u) - Math.sin(u * Math.PI) * 40, s = 8 + 4 * ((y + RY) / (2 * RY));
        ctx.save(); ctx.globalAlpha *= ma * Math.sin(u * Math.PI); ctx.fillStyle = i % 4 === 0 ? 'rgba(232,199,90,0.95)' : 'rgba(239,232,216,0.85)'; ctx.fillRect(x - s / 2, y - s / 2, s, s); ctx.restore(); } }
    // 깃발
    const fa = E.outCubic(seg(age, tf, tf + 0.9));
    if (fa > 0) { const ph = 260 * fa;
      ctx.save(); chalk(ctx, 4, GOLD); glowGold(ctx, 14); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -ph); ctx.stroke(); noGlow(ctx);
      if (fa > 0.6) { const fw = 230 * seg(fa, 0.6, 1); ctx.fillStyle = 'rgba(232,199,90,0.92)'; ctx.beginPath(); ctx.moveTo(0, -ph);
        for (let q = 0; q <= 12; q++) { const v = q / 12; ctx.lineTo(v * fw, -ph + Math.sin(v * 4 + t * 4) * 7 * v); }
        for (let q = 12; q >= 0; q--) { const v = q / 12; ctx.lineTo(v * fw, -ph + 74 + Math.sin(v * 4 + t * 4) * 7 * v); } ctx.closePath(); ctx.fill();
        X.text(ctx, it.fl || '엔비디아', fw / 2, -ph + 50, { font: 'serif', size: 38, color: '#141413', weight: 800, alpha: seg(fa, 0.8, 1) }); }
      ctx.restore(); glowDot(ctx, 0, 0, 80, 0.3 * fa); }
    // 열린 문 + 다른 칩
    const oa = E.inOutSine(seg(age, to, to + 1.0));
    if (oa > 0) { const gates = [0.0, Math.PI / 2, Math.PI, Math.PI * 1.5].map((a) => a + 0.39);
      gates.forEach((a, gi) => { const gx = Math.cos(a) * RX, gy = Math.sin(a) * RY;
        ctx.save(); chalk(ctx, 4, GOLD); glowGold(ctx, 12 * oa); ctx.beginPath(); ctx.moveTo(gx - 26, gy); ctx.lineTo(gx - 26 - 16 * oa, gy - 70); ctx.moveTo(gx + 26, gy); ctx.lineTo(gx + 26 + 16 * oa, gy - 70); ctx.stroke(); ctx.restore();
        for (let q = 0; q < 4; q++) { const u = ((t * 0.18 + q / 4 + gi * 0.13) % 1) * oa, x = lerp(gx * 1.5, gx * 0.6, u), y = lerp(gy * 1.5, gy * 0.6, u);
          ctx.save(); ctx.globalAlpha *= oa * Math.sin(u * Math.PI); ctx.fillStyle = ['rgba(127,179,200,0.95)', 'rgba(208,101,91,0.95)', 'rgba(169,188,203,0.95)', 'rgba(200,190,170,0.95)'][gi]; ctx.fillRect(x - 9, y - 9, 18, 18); ctx.restore(); } }); }
  };
  X.SELF.nxnva_plaza = 0.01;

  // ---------------------------------------------------------------- k22 바닥 판 위에 칩 · 금화 · 공장이 차례로 놓임 (a b c) → all 에 금빛 선으로 이어짐
  D.nxnva_trio = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 1200, cues = [it.a, it.b, it.c].map((c, i) => tt(info, c, 0.5 + i * 1.5)), tA = tt(info, it.all, 99);
    const pa = it.instant ? 1 : E.inOutSine(seg(age, 0, 0.9));
    ctx.save(); if (pa > 0.2) { ctx.fillStyle = 'rgba(20,21,26,0.92)'; ctx.beginPath(); ctx.moveTo(-W / 2, 0); ctx.lineTo(W / 2, 0); ctx.lineTo(W / 2 + 60, 60); ctx.lineTo(-W / 2 - 60, 60); ctx.closePath(); ctx.fill(); }
    chalk(ctx, 3.5); drawPaths(ctx, [[[-W / 2, 0], [W / 2, 0], [W / 2 + 60, 60], [-W / 2 - 60, 60], [-W / 2, 0]], [[-W / 2 - 60, 60], [-W / 2 - 60, 78], [W / 2 + 60, 78], [W / 2 + 60, 60]]], pa); ctx.restore();
    const xs = [-W * 0.33, 0, W * 0.33], gA = seg(age, tA, tA + 0.8);
    xs.forEach((x, i) => {
      const u = E.outCubic(seg(age, cues[i], cues[i] + 0.7)); if (u <= 0) return;
      const y = 30 - (1 - u) * 260, col = gA > 0 ? GOLD : CH;
      ctx.save(); ctx.translate(x, y); ctx.globalAlpha *= seg(u, 0, 0.3);
      if (i === 0) { ctx.translate(0, -90); chipDraw(ctx, 150, 150, 1, { pins: 7, pl: 14, color: col }); }
      else if (i === 1) { ctx.save(); glowGold(ctx, 14); for (let q = 0; q < 6; q++) coin(ctx, 0, -14 - q * 16, 70); ctx.restore(); }
      else { const bp = [[[-110, 0], [-110, -120], [-50, -160], [-50, -120], [10, -160], [10, -120], [70, -160], [70, -200], [110, -200], [110, 0], [-110, 0]], box(-80, -70, 36, 40), box(-20, -70, 36, 40), box(40, -70, 36, 40)];
        ctx.fillStyle = 'rgba(14,16,20,0.95)'; ctx.beginPath(); bp[0].forEach(([a, b], q) => (q ? ctx.lineTo(a, b) : ctx.moveTo(a, b))); ctx.fill(); chalk(ctx, 3.4, col); drawPaths(ctx, bp, 1); }
      ctx.restore();
    });
    if (gA > 0) { ctx.save(); chalk(ctx, 4, GOLD); glowGold(ctx, 16); ctx.globalAlpha *= gA; ctx.beginPath(); ctx.moveTo(xs[0], 40); ctx.lineTo(xs[2], 40); ctx.stroke(); ctx.restore();
      xs.forEach((x) => glowDot(ctx, x, -60, 170, 0.18 * gA * (0.85 + 0.15 * Math.sin(t * 2 + x)))); }
  };
  X.SELF.nxnva_trio = 0.01;

  // ---------------------------------------------------------------- 분필 칩 하나 (가운데 0,0): w h · lab 글 · pins · glow cue 에 금빛 · draw
  D.nxnva_chip = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, p = E.inOutSine(seg(age, 0, it.draw || 1.2)), tg = tt(info, it.glow, 99), g = seg(age, tg, tg + 0.6);
    if (g > 0) glowDot(ctx, 0, 0, (it.w || 200) * 1.3, 0.3 * g * (0.85 + 0.15 * Math.sin(t * 2.5)));
    ctx.save(); if (g > 0) glowGold(ctx, 18 * g); chipDraw(ctx, it.w || 200, it.h || it.w || 200, p, { pins: it.pins || 8, pl: it.pl || 18, lab: it.lab, ls: it.ls || 44, lc: g > 0 ? GOLD : LIGHT, color: g > 0 ? GOLD : CH, ly: it.ly }); ctx.restore();
  };
  X.SELF.nxnva_chip = 0.01;

  // ================================================================ 2장
  // ---------------------------------------------------------------- k24 밤의 24시간 식당 (분필): 큰 창 · 밖의 붉은 네온 · 칸막이 의자 · 탁자 · 매달린 등 · cups 에 커피잔 셋. (0,0) = 탁자 가운데
  D.nxnva_diner = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, p = E.inOutSine(seg(age, 0, it.draw || 2.0)), tc = tt(info, it.cups, 1.6), tn = tt(info, it.neon, 0.8);
    // 창 (뒤)
    const wx0 = -620, wx1 = 620, wy0 = -560, wy1 = -170;
    ctx.save(); { const wa = seg(p, 0.12, 0.5); if (wa > 0) { const g = ctx.createLinearGradient(0, wy0, 0, wy1); g.addColorStop(0, 'rgba(10,14,26,0.95)'); g.addColorStop(1, 'rgba(20,18,26,0.95)'); ctx.save(); ctx.globalAlpha *= wa; ctx.fillStyle = g; ctx.fillRect(wx0, wy0, wx1 - wx0, wy1 - wy0); ctx.restore(); } }   // 창 바탕은 천천히 (한 프레임에 튀지 않게, 2026-11-11 화면 평가 3:45)
    // 창밖 별 · 가로등
    const sa = seg(p, 0.5, 1); if (sa > 0) { const r = M.rng(9); for (let i = 0; i < 40; i++) { const x = lerp(wx0 + 10, wx1 - 10, r()), y = lerp(wy0 + 10, wy0 + 180, r()), tw = 0.5 + 0.5 * Math.sin(t * (1 + r() * 2) + i); ctx.fillStyle = `rgba(239,232,216,${0.6 * sa * tw})`; ctx.fillRect(x, y, 2, 2); }
      glowDot(ctx, 430, -380, 60, 0.35 * sa, '255,220,170'); ctx.strokeStyle = `rgba(239,232,216,${0.3 * sa})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(430, -370); ctx.lineTo(430, wy1); ctx.stroke(); }
    // 네온 (밖, 거꾸로 비친 글자가 아니라 밖의 간판)
    const na = seg(age, tn, tn + 0.3) * (0.9 + 0.1 * Math.sin(t * 9) * Math.sin(t * 2.3));
    if (na > 0) { ctx.save(); ctx.globalAlpha *= na; ctx.shadowBlur = 26; ctx.shadowColor = 'rgba(230,110,95,0.95)';
      X.text(ctx, it.sign || 'OPEN 24 HOURS', -300, -430, { font: 'sans', size: 52, color: 'rgba(240,140,120,0.95)', weight: 700 });
      ctx.restore(); const g2 = ctx.createRadialGradient(-300, -440, 0, -300, -440, 420); g2.addColorStop(0, `rgba(208,101,91,${0.16 * na})`); g2.addColorStop(1, 'rgba(208,101,91,0)'); ctx.fillStyle = g2; ctx.fillRect(wx0, wy0, wx1 - wx0, wy1 - wy0 + 300); }
    const paths = [box(wx0, wy0, wx1 - wx0, wy1 - wy0), [[-210, wy0], [-210, wy1]], [[210, wy0], [210, wy1]], [[wx0, wy0 + 60], [wx1, wy0 + 60]]];
    // 매달린 등
    paths.push([[0, -620], [0, -470]], [[-70, -400], [0, -470], [70, -400], [-70, -400]]);
    // 칸막이 의자 (왼쪽·오른쪽, 등받이 높게)
    paths.push([[-560, 260], [-560, -150], [-500, -170], [-450, -150], [-450, 60], [-300, 60], [-300, 260]], [[-560, 260], [-300, 260]]);
    paths.push([[560, 260], [560, -150], [500, -170], [450, -150], [450, 60], [300, 60], [300, 260]], [[560, 260], [300, 260]]);
    // 탁자 (원근)
    paths.push([[-330, -30], [330, -30], [380, 40], [-380, 40], [-330, -30]], [[-380, 40], [-380, 56], [380, 56], [380, 40]], [[0, 56], [0, 250]], [[-90, 250], [90, 250]]);
    chalk(ctx, 3.4); drawPaths(ctx, paths, p); ctx.restore();
    // 창밖 먼 건물 윤곽 + 길 + 지나가는 차 불빛 · 창 반사
    const ea = seg(p, 0.6, 1);
    if (ea > 0) { ctx.save(); ctx.beginPath(); ctx.rect(wx0, wy0, wx1 - wx0, wy1 - wy0); ctx.clip(); ctx.globalAlpha *= ea;
      ctx.strokeStyle = 'rgba(239,232,216,0.28)'; ctx.lineWidth = 2; ctx.beginPath(); let x = wx0; const r2 = M.rng(5); ctx.moveTo(x, wy1 - 70);
      while (x < wx1) { const h = 40 + r2() * 90, w = 50 + r2() * 90; ctx.lineTo(x, wy1 - 70 - h); ctx.lineTo(x + w, wy1 - 70 - h); ctx.lineTo(x + w, wy1 - 70); x += w; } ctx.stroke();
      ctx.strokeStyle = 'rgba(239,232,216,0.22)'; ctx.setLineDash([24, 18]); ctx.beginPath(); ctx.moveTo(wx0, wy1 - 30); ctx.lineTo(wx1, wy1 - 30); ctx.stroke(); ctx.setLineDash([]);
      const cu = ((t + 2.5) % 7) / 7, cx = lerp(wx1 + 200, wx0 - 300, cu);                       // 차 한 대가 지나감 (전조등 + 꼬리 빛)
      const g = ctx.createLinearGradient(cx, 0, cx + 260, 0); g.addColorStop(0, 'rgba(255,236,190,0.5)'); g.addColorStop(1, 'rgba(255,236,190,0)'); ctx.fillStyle = g; ctx.fillRect(cx, wy1 - 58, 260, 16);
      glowDot(ctx, cx, wy1 - 50, 26, 0.9, '255,240,210'); glowDot(ctx, cx + 120, wy1 - 50, 18, 0.7, '230,110,95');
      ctx.strokeStyle = 'rgba(239,232,216,0.07)'; ctx.lineWidth = 26; for (let q = 0; q < 3; q++) { const rx = wx0 + 180 + q * 420; ctx.beginPath(); ctx.moveTo(rx, wy0); ctx.lineTo(rx - 160, wy1); ctx.stroke(); }
      ctx.restore();
      // 탁자 위 냅킨 통 · 설탕 병
      ctx.save(); ctx.globalAlpha *= ea; chalk(ctx, 2.4); drawPaths(ctx, [box(-300, -64, 50, 40), [[-292, -64], [-286, -86], [-262, -86], [-258, -64]], box(250, -76, 34, 52), arcPts(267, -76, 17, 6, 0, TAU, 12), [[260, -82], [262, -98], [272, -98], [274, -82]]], 1); ctx.restore(); }
    // 등불
    const la = seg(p, 0.7, 1); if (la > 0) { glowDot(ctx, 0, -395, 160, 0.4 * la * (0.92 + 0.08 * Math.sin(t * 1.3)), '255,214,150');
      const g3 = ctx.createRadialGradient(0, 0, 0, 0, 0, 420); g3.addColorStop(0, `rgba(255,214,150,${0.12 * la})`); g3.addColorStop(1, 'rgba(255,214,150,0)'); ctx.fillStyle = g3; ctx.beginPath(); ctx.ellipse(0, 0, 420, 140, 0, 0, TAU); ctx.fill(); }
    // 커피잔 셋
    [[-200, 10], [0, -10], [200, 10]].forEach(([x, y], i) => {
      const u = E.inOutSine(seg(age, tc + i * 0.35, tc + i * 0.35 + 0.8)); if (u <= 0) return;
      ctx.save(); chalk(ctx, 3); drawPaths(ctx, cupPaths(x, y, 0.62), u); ctx.restore();
      if (u >= 1) steam(ctx, x, y - 58, 0.6, t + i, 0.9);
    });
  };
  X.SELF.nxnva_diner = 0.01;

  // ---------------------------------------------------------------- k25 탁자 위 이름 카드 (원근으로 누운 카드). s 글 · sub 작은 글 · gold true 면 금빛 테두리
  D.nxnva_ncard = (ctx, it, k, age, info) => {
    const u = E.outCubic(seg(age, 0, 0.7)); if (u <= 0) return;
    const W = it.w || 300, H = it.h || 120;
    ctx.save(); ctx.translate(0, (1 - u) * -120); ctx.rotate((it.rot || 0) * (1 + (1 - u) * 2)); ctx.globalAlpha *= u;
    ctx.fillStyle = 'rgba(236,230,214,0.94)'; ctx.beginPath(); ctx.moveTo(-W / 2 + 18, -H / 2); ctx.lineTo(W / 2 - 18, -H / 2); ctx.lineTo(W / 2, H / 2); ctx.lineTo(-W / 2, H / 2); ctx.closePath();
    ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 8; ctx.fill(); ctx.shadowColor = 'transparent';
    if (it.gold) { ctx.strokeStyle = GOLD; ctx.lineWidth = 4; ctx.stroke(); }
    X.text(ctx, it.s || '', 0, 14, { font: 'serif', size: it.size || 46, color: '#1b1b1f', weight: 800, maxW: W - 30 });
    ctx.restore();
  };
  X.SELF.nxnva_ncard = 0.01;

  // ---------------------------------------------------------------- k26 큰 커피잔 + 김 · pour 에 위에서 커피 주전자가 기울어 따름 (끝없이 채워 줌)
  D.nxnva_cup = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, s = it.s2 || 2.2, p = E.inOutSine(seg(age, 0, 1.2)), tp = tt(info, it.pour, 1.5);
    ctx.save(); chalk(ctx, 3.6); drawPaths(ctx, cupPaths(0, 0, s), p); ctx.restore();
    const w = 90 * s, h = 80 * s, lvl = 0.55 + 0.3 * E.inOutSine(seg(age, tp + 0.6, tp + 3.0));
    if (p > 0.6) { ctx.save(); ctx.globalAlpha *= seg(p, 0.6, 1); ctx.fillStyle = 'rgba(70,46,28,0.9)'; ctx.beginPath(); ctx.ellipse(0, -h + (1 - lvl) * h * 0.5 + 14, w / 2 - 8, 10 * s * 0.8, 0, 0, TAU); ctx.fill(); ctx.restore(); }
    if (p >= 1) steam(ctx, 0, -h - 10, s * 0.9, t, 0.85, 4);
    const pa = E.inOutSine(seg(age, tp, tp + 0.8)) * (1 - E.inOutSine(seg(age, tp + 3.6, tp + 4.4)));
    if (pa > 0) {                                                             // 주전자
      ctx.save(); ctx.translate(170 + (1 - pa) * 200, -h - 210); ctx.rotate(-0.55 * pa); ctx.globalAlpha *= pa;
      const pot = [[-70, -90], [70, -90], [86, 60], [-86, 60], [-70, -90]], spout = [[-86, 20], [-150, -40], [-138, -50], [-82, -16]], hand = arcPts(100, -14, 40, 52, -Math.PI / 2, Math.PI / 2, 14);
      ctx.fillStyle = 'rgba(18,20,24,0.95)'; ctx.beginPath(); pot.forEach(([a, b], i) => (i ? ctx.lineTo(a, b) : ctx.moveTo(a, b))); ctx.fill();
      chalk(ctx, 3.4); drawPaths(ctx, [pot, spout, hand, [[-70, -90], [-40, -120], [40, -120], [70, -90]]], 1); ctx.restore();
      const fl = seg(age, tp + 0.7, tp + 0.9) * (1 - seg(age, tp + 3.3, tp + 3.6));
      if (fl > 0) { ctx.save(); ctx.strokeStyle = `rgba(120,80,48,${0.95 * fl})`; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(56, -h - 190); ctx.quadraticCurveTo(20, -h - 120, 6, -h + 10); ctx.stroke(); ctx.restore(); }
    }
  };
  X.SELF.nxnva_cup = 0.01;

  // ---------------------------------------------------------------- k27 15살의 데니스: 위 작은 그림 셋(접시 닦기 a · 테이블 치우기 b · 서빙 c) + cups 에 손 위로 커피잔이 탑처럼 쌓임
  D.nxnva_busboy = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ts = [it.a, it.b, it.c].map((c, i) => tt(info, c, 0.5 + i)), tc = tt(info, it.cups, 4);
    const vig = [
      () => [arcPts(0, 10, 70, 22, 0, TAU, 28), arcPts(0, 10, 40, 12, 0, TAU, 20), ...[0, 1, 2, 3].map((q) => arcPts(-40 + q * 26, -30 - (q % 2) * 18, 9, 9, 0, TAU, 10))],
      () => [[[-90, 0], [90, 0], [110, 26], [-110, 26], [-90, 0]], [[-80, 26], [-80, 80]], [[80, 26], [80, 80]], [[-30, -16], [10, -30], [40, -8], [0, 6], [-30, -16]]],
      () => [arcPts(0, 0, 80, 16, 0, TAU, 28), [[0, 16], [0, 50]], ...cupPaths(-20, -6, 0.42), ...cupPaths(36, -6, 0.42)],
    ];
    [-420, 0, 420].forEach((x, i) => { const u = E.inOutSine(seg(age, ts[i], ts[i] + 0.9)); if (u <= 0) return;
      ctx.save(); ctx.translate(x, -330); chalk(ctx, 3); drawPaths(ctx, vig[i](), u); ctx.restore(); });
    // 손 + 잔 탑
    const ha = E.inOutSine(seg(age, tc - 0.6, tc + 0.4));
    if (ha > 0) {
      const hx = 0, hy = 300;
      ctx.save(); chalk(ctx, 3.4); drawPaths(ctx, [[[-360, hy + 120], [-120, hy + 40], [-40, hy + 20], [70, hy + 20], [90, hy + 8], [60, hy - 2], [-30, hy - 4]], [[-360, hy + 170], [-110, hy + 80], [80, hy + 46]]], ha); ctx.restore();
      const n = it.n || 7;
      for (let i = 0; i < n; i++) { const u = E.outCubic(seg(age, tc + i * 0.28, tc + i * 0.28 + 0.4)); if (u <= 0) continue;
        const y = hy - 14 - i * 52 - (1 - u) * 80, sway = Math.sin(t * 1.4) * i * 1.2;
        ctx.save(); ctx.globalAlpha *= u; ctx.translate(sway, 0); chalk(ctx, 3, i === n - 1 ? GOLD : CH); drawPaths(ctx, cupPaths(hx, y, 0.6), 1); ctx.restore(); }
    }
  };
  X.SELF.nxnva_busboy = 0.01;

  // ---------------------------------------------------------------- k28 3D: 금빛 정이십면체 선이 천천히 돎 (면 몇 개는 옅게 칠함). r 크기
  const ICO = (() => { const f = (1 + Math.sqrt(5)) / 2, V = [[-1, f, 0], [1, f, 0], [-1, -f, 0], [1, -f, 0], [0, -1, f], [0, 1, f], [0, -1, -f], [0, 1, -f], [f, 0, -1], [f, 0, 1], [-f, 0, -1], [-f, 0, 1]].map((v) => { const l = Math.hypot(...v); return v.map((c) => c / l); });
    const F = [[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]]; return { V, F }; })();
  const rotP = (v, ax, ay) => { const [x, y, z] = v, cy = Math.cos(ay), sy = Math.sin(ay), cx = Math.cos(ax), sx = Math.sin(ax); const x1 = x * cy + z * sy, z1 = -x * sy + z * cy, y1 = y * cx - z1 * sx, z2 = y * sx + z1 * cx; return [x1, y1, z2]; };
  D.nxnva_ico = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.r || 200, a = E.outCubic(seg(age, 0, 0.9)); if (a <= 0) return;
    const ay = t * 0.5, ax = 0.4 + Math.sin(t * 0.3) * 0.2, P = ICO.V.map((v) => rotP(v, ax, ay));
    ctx.save(); ctx.globalAlpha *= a;
    const L = [0.3, -0.6, 0.75];
    ICO.F.map((f) => ({ f, z: f.reduce((s, i) => s + P[i][2], 0) })).sort((p, q) => q.z - p.z).forEach(({ f }) => {
      const [A, B, C] = f.map((i) => P[i]), u = [B[0] - A[0], B[1] - A[1], B[2] - A[2]], v = [C[0] - A[0], C[1] - A[1], C[2] - A[2]], nz = u[0] * v[1] - u[1] * v[0];
      const nx = u[1] * v[2] - u[2] * v[1], ny = u[2] * v[0] - u[0] * v[2], nl = Math.hypot(nx, ny, nz) || 1, lit = Math.max(0, (nx * L[0] + ny * L[1] + nz * L[2]) / nl);
      ctx.beginPath(); f.forEach((i, q) => (q ? ctx.lineTo(P[i][0] * R, P[i][1] * R) : ctx.moveTo(P[i][0] * R, P[i][1] * R))); ctx.closePath();
      if (nz < 0) { ctx.fillStyle = `rgba(232,199,90,${0.06 + 0.3 * lit * (it.fill == null ? 1 : it.fill)})`; ctx.fill(); }
      ctx.strokeStyle = nz < 0 ? 'rgba(255,224,160,0.95)' : 'rgba(232,199,90,0.25)'; ctx.lineWidth = nz < 0 ? 3 : 1.5; ctx.stroke();
    });
    ctx.restore();
  };
  X.SELF.nxnva_ico = 0.01;

  // ---------------------------------------------------------------- k29 주전자 → 삼각형 그물 → 입체 · hq 에 삼각형들이 날아가 본사 건물의 삼각 지붕이 됨
  const TEA = (() => {                                                       // 회전체(몸통·뚜껑) + 주둥이 + 손잡이 → 삼각형
    const prof = [[0, 1.0], [0.55, 0.98], [0.78, 0.8], [0.9, 0.5], [0.92, 0.2], [0.84, -0.08], [0.62, -0.28], [0.5, -0.32], [0.56, -0.36], [0.2, -0.44], [0.06, -0.56], [0, -0.58]];
    const NS = 14, tris = [], ring = (i, j) => { const [r, y] = prof[i], a = (j / NS) * TAU; return [Math.cos(a) * r, y, Math.sin(a) * r]; };
    for (let i = 0; i < prof.length - 1; i++) for (let j = 0; j < NS; j++) { const a = ring(i, j), b = ring(i, j + 1), c = ring(i + 1, j), d = ring(i + 1, j + 1); tris.push([a, b, d], [a, d, c]); }
    const tube = (pts, rads, nS) => { for (let i = 0; i < pts.length - 1; i++) for (let j = 0; j < nS; j++) { const q = (p0, r0, jj) => { const a = (jj / nS) * TAU; return [p0[0], p0[1] + Math.cos(a) * r0, p0[2] + Math.sin(a) * r0]; };
      const a = q(pts[i], rads[i], j), b = q(pts[i], rads[i], j + 1), c = q(pts[i + 1], rads[i + 1], j), d = q(pts[i + 1], rads[i + 1], j + 1); tris.push([a, b, d], [a, d, c]); } };
    tube([[-0.88, 0.45, 0], [-1.12, 0.25, 0], [-1.3, -0.05, 0], [-1.45, -0.32, 0]], [0.2, 0.15, 0.11, 0.09], 6);
    const hp = []; for (let i = 0; i <= 6; i++) { const a = -Math.PI / 2 + (i / 6) * Math.PI; hp.push([0.88 + Math.cos(a) * 0.38, 0.32 + Math.sin(a) * 0.38, 0]); } tube(hp, hp.map(() => 0.07), 5);
    return tris;
  })();
  D.nxnva_teapot = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.r || 210, tw = tt(info, it.wire, 0.2), ts = tt(info, it.solid, 2), th = tt(info, it.hq, 99);
    const wa = seg(age, tw, tw + 1.2), sa = E.inOutSine(seg(age, ts, ts + 1.0)), hm = E.inOutCubic(seg(age, th, th + 1.8));
    if (wa <= 0) return;
    const ay = t * 0.45 + 0.6, ax = 0.32, L = [0.35, -0.65, -0.65];
    const proj = (v) => { const p = rotP(v, ax, ay); return [p[0] * R, p[1] * R, p[2]]; };
    // 지붕 자리 (본사): 큰 삼각형을 작은 삼각형으로 (원근 눕힘) — 화면 오른쪽 아래쪽 hqx, hqy
    const HX = (it.hqx || 0) - (it.x || 0), HY = (it.hqy || 0) - (it.y || 0), HW = it.hqw || 760, nR = 9, roof = [];
    const rp = (u, v) => [HX + (u - 0.5 * v) * HW * 0.98 + v * HW * 0.49 - HW * 0.49 + (v * HW * 0.0), HY - v * HW * 0.42 * 0.55];
    for (let r = 0; r < nR; r++) for (let c = 0; c < nR - r; c++) {
      const P0 = [HX - HW / 2 + (c + r * 0.5) * (HW / nR), HY - r * (HW * 0.3 / nR)], P1 = [P0[0] + HW / nR, P0[1]], P2 = [P0[0] + HW / nR / 2, P0[1] - HW * 0.3 / nR];
      roof.push([P0, P1, P2]); if (c < nR - r - 1) roof.push([P1, [P1[0] + HW / nR / 2, P2[1]], P2]);
    }
    const T = TEA.map((tr) => { const p = tr.map(proj); const z = (p[0][2] + p[1][2] + p[2][2]) / 3; return { p, z, tr }; });
    const order = T.map((o, i) => i).sort((a, b) => T[b].z - T[a].z);
    ctx.save();
    if (hm < 1) order.forEach((i, q) => {
      const { p, tr } = T[i], ap = seg(wa, (q / order.length) * 0.6, (q / order.length) * 0.6 + 0.4); if (ap <= 0) return;
      const ri = i % roof.length, dst = roof[ri], mine = i < roof.length * 2 && i % 2 === 0, mv = mine ? hm : 0;
      const pts = p.map((v, j) => [lerp(v[0], dst[j][0], mv), lerp(v[1], dst[j][1], mv)]);
      const u = [p[1][0] - p[0][0], p[1][1] - p[0][1]], w = [p[2][0] - p[0][0], p[2][1] - p[0][1]], back = u[0] * w[1] - u[1] * w[0] > 0;
      const a3 = [tr[1][0] - tr[0][0], tr[1][1] - tr[0][1], tr[1][2] - tr[0][2]], b3 = [tr[2][0] - tr[0][0], tr[2][1] - tr[0][1], tr[2][2] - tr[0][2]];
      const n = rotP([a3[1] * b3[2] - a3[2] * b3[1], a3[2] * b3[0] - a3[0] * b3[2], a3[0] * b3[1] - a3[1] * b3[0]], ax, ay), nl = Math.hypot(...n) || 1, lit = Math.abs((n[0] * L[0] + n[1] * L[1] + n[2] * L[2]) / nl);
      ctx.save(); ctx.globalAlpha *= ap * (mine ? 1 : 1 - hm);
      ctx.beginPath(); pts.forEach(([x, y], j) => (j ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath();
      if (sa > 0 && !back) { ctx.fillStyle = `rgba(${Math.round(150 + 105 * lit)},${Math.round(120 + 90 * lit)},${Math.round(60 + 60 * lit)},${0.85 * sa * (1 - seg(hm, 0.75, 1))})`; ctx.fill(); }   // 지붕으로 모일 때 면은 서서히 (2026-11-12: 한 프레임에 꺼지던 것)
      if (!back || sa < 0.5) { ctx.strokeStyle = mv > 0.5 ? 'rgba(255,224,160,0.95)' : `rgba(239,232,216,${back ? 0.18 : 0.75 - 0.4 * sa})`; ctx.lineWidth = 1.4; ctx.stroke(); }
      ctx.restore();
    });
    if (hm > 0.75) { ctx.save(); ctx.globalAlpha *= seg(hm, 0.75, 1); chalk(ctx, 1.6, 'rgba(255,224,160,0.9)'); glowGold(ctx, 8); roof.forEach((tri) => { ctx.beginPath(); tri.forEach(([x, y], j) => (j ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); ctx.stroke(); }); ctx.restore(); }
    // 본사 벽 (지붕 아래)
    const wb = E.inOutSine(seg(age, th + 1.5, th + 2.6));
    if (wb > 0) { const yb = HY + 150; ctx.save(); chalk(ctx, 3.2); drawPaths(ctx, [[[HX - HW / 2, HY], [HX - HW / 2, yb]], [[HX + HW / 2, HY], [HX + HW / 2, yb]], [[HX - HW / 2 - 80, yb], [HX + HW / 2 + 80, yb]], [[HX, HY], [HX, yb]]], wb);
      noGlow(ctx); for (let i = 0; i < 12; i++) { ctx.strokeStyle = `rgba(239,232,216,${0.35 * wb})`; ctx.lineWidth = 1.2; const x = HX - HW / 2 + (i + 0.5) * HW / 12; ctx.beginPath(); ctx.moveTo(x, HY + 20); ctx.lineTo(x, yb - 10); ctx.stroke(); } ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxnva_teapot = 0.01;

  // ---------------------------------------------------------------- k30 빛과 그림자: 원근 바닥 · 공 하나 · 등에서 빛줄기가 점점 많이 쏘아짐(rays) · 공 뒤로 그림자 · chip 에 빛줄기가 아래 칩으로 모임
  D.nxnva_rays = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tr = tt(info, it.rays, 1.0), tcp = tt(info, it.chip, 99), lx = -560, ly = -250, bx = 80, by = 120, br = 110, fy = 230;
    const p = E.inOutSine(seg(age, 0, 1.0));
    ctx.save(); ctx.strokeStyle = `rgba(239,232,216,${0.16 * p})`; ctx.lineWidth = 1.2;           // 바닥 격자
    for (let i = -10; i <= 10; i++) { ctx.beginPath(); ctx.moveTo(i * 40, fy - 60); ctx.lineTo(i * 180, fy + 260); ctx.stroke(); }
    for (let j = 0; j < 6; j++) { const y = fy - 60 + Math.pow(j / 5, 1.6) * 320; ctx.beginPath(); ctx.moveTo(-900, y); ctx.lineTo(900, y); ctx.stroke(); } ctx.restore();
    // 그림자
    const sh = seg(age, tr + 0.8, tr + 2.4);
    if (sh > 0) { const dx = bx - lx, dy = fy + 10 - ly, sxx = bx + dx * 0.55, g = ctx.createRadialGradient(sxx, fy + 30, 10, sxx, fy + 30, 260);
      g.addColorStop(0, `rgba(0,0,0,${0.75 * sh})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(sxx, fy + 30, 260, 50, 0, 0, TAU); ctx.fill(); }
    // 빛줄기 (늘어남)
    const nr = Math.floor(lerp(0, it.n || 160, E.inOutSine(seg(age, tr, tr + 3.2)))), conv = E.inOutCubic(seg(age, tcp, tcp + 1.2)), r = M.rng(it.seed || 3);
    ctx.save(); ctx.lineWidth = 1.2;
    for (let i = 0; i < (it.n || 160); i++) {
      const tx = -700 + r() * 1400, ty = fy - 40 + r() * 280, ph = r(); if (i >= nr) continue;
      // 공에 맞는지 (선분과 원)
      const dx = tx - lx, dy = ty - ly, fx = lx - bx, fy2 = ly - (by - 0), A = dx * dx + dy * dy, Bq = 2 * (fx * dx + fy2 * dy), Cq = fx * fx + fy2 * fy2 - br * br, disc = Bq * Bq - 4 * A * Cq;
      let ex = tx, ey = ty, hit = false; if (disc > 0) { const s = (-Bq - Math.sqrt(disc)) / (2 * A); if (s > 0 && s < 1) { ex = lx + dx * s; ey = ly + dy * s; hit = true; } }
      const fl = 0.35 + 0.35 * Math.sin(t * 3 + ph * 20);
      const ra = 1 - 0.8 * conv;
      ctx.strokeStyle = hit ? `rgba(255,224,160,${(fl + 0.2) * ra})` : `rgba(239,232,216,${fl * 0.6 * ra})`; ctx.beginPath(); ctx.moveTo(lx, ly); ctx.lineTo(ex, ey); ctx.stroke();
      ctx.fillStyle = hit ? 'rgba(255,224,160,0.9)' : 'rgba(239,232,216,0.5)'; ctx.fillRect(ex - 1.5, ey - 1.5, 3, 3);
      if (conv > 0 && i % 2 === 0) { const u = (t * 0.5 + ph) % 1, px = lerp(ex, 0, u * u), py = lerp(ey, 470, u * u);   // 계산(빛 점)이 칩으로 흘러듦
        ctx.fillStyle = `rgba(255,224,160,${0.9 * conv * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(px, py, 2.6, 0, TAU); ctx.fill(); }
    }
    ctx.restore();
    // 공 (빛 받는 쪽 밝게)
    if (p > 0) { const g = ctx.createRadialGradient(bx - 40, by - 50, 10, bx, by, br); g.addColorStop(0, `rgba(255,236,190,${0.8 * seg(age, tr, tr + 1)})`); g.addColorStop(0.6, 'rgba(120,100,70,0.5)'); g.addColorStop(1, 'rgba(20,20,24,0.95)');
      ctx.save(); ctx.globalAlpha *= p; ctx.fillStyle = g; ctx.beginPath(); ctx.arc(bx, by, br, 0, TAU); ctx.fill(); chalk(ctx, 3); ctx.stroke(); ctx.restore(); }
    // 등
    glowDot(ctx, lx, ly, 120, 0.5 * p * (0.9 + 0.1 * Math.sin(t * 2))); ctx.save(); ctx.fillStyle = 'rgba(255,244,214,0.95)'; ctx.beginPath(); ctx.arc(lx, ly, 14, 0, TAU); ctx.fill(); ctx.restore();
    // 칩
    if (conv > 0) { ctx.save(); ctx.translate(0, 470); glowDot(ctx, 0, 0, 220, 0.4 * conv); glowGold(ctx, 16); chipDraw(ctx, 170, 110, conv, { pins: 8, pl: 14, color: GOLD }); ctx.restore(); }
  };
  X.SELF.nxnva_rays = 0.01;

  // ---------------------------------------------------------------- 칩 + 줄 + 꽂는 끝 (mode 'own' 별 모양 독자 규격 · 'miss' 표준 콘센트에 안 맞아 튕김 · 'fit' 표준 꽂는 끝이 콘센트에 맞아 빛이 흐름)
  //   lab 칩 글 · at(cue) 움직임 시작 · sockets 개수 (miss·fit) · (0,0) = 칩 가운데, 콘센트는 오른쪽 sx
  function plugShape(ctx, x, y, kind, s) {
    ctx.beginPath();
    if (kind === 'star') { for (let i = 0; i <= 10; i++) { const a = -Math.PI / 2 + (i / 10) * TAU, r = (i % 2 ? 22 : 46) * s; i ? ctx.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r) : ctx.moveTo(x + Math.cos(a) * r, y + Math.sin(a) * r); } ctx.closePath(); }
    else { ctx.roundRect(x - 40 * s, y - 40 * s, 80 * s, 80 * s, 14 * s); ctx.moveTo(x - 14 * s + 6 * s, y - 12 * s); ctx.arc(x - 14 * s, y - 12 * s, 6 * s, 0, TAU); ctx.moveTo(x + 14 * s + 6 * s, y - 12 * s); ctx.arc(x + 14 * s, y - 12 * s, 6 * s, 0, TAU); ctx.moveTo(x - 10 * s, y + 18 * s); ctx.lineTo(x + 10 * s, y + 18 * s); }
  }
  D.nxnva_plug = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, mode = it.mode || 'own', ta = tt(info, it.at, 1.2), SX = it.sx || 560, p = E.inOutSine(seg(age, 0, 1.0));
    const kind = mode === 'fit' ? 'std' : 'star', ch = it.chipless ? 0 : 1;
    if (ch) { ctx.save(); chipDraw(ctx, 220, 220, p, { pins: 8, pl: 18, lab: it.lab, ls: 46, lc: mode === 'fit' ? GOLD : LIGHT, color: mode === 'fit' && seg(age, ta + 1, ta + 1.4) > 0 ? GOLD : CH }); ctx.restore(); }
    // 콘센트 줄 (miss · fit)
    const n = it.sockets || 0, sa = E.outCubic(seg(age, it.st == null ? 0.3 : tt(info, it.st, 0.3), (it.st == null ? 0.3 : tt(info, it.st, 0.3)) + 0.8));
    if (n && sa > 0) for (let i = 0; i < n; i++) { const y = (i - (n - 1) / 2) * 190;
      ctx.save(); ctx.globalAlpha *= sa; ctx.fillStyle = 'rgba(12,14,18,0.95)'; ctx.beginPath(); ctx.roundRect(SX - 60, y - 60, 120, 120, 20); ctx.fill(); chalk(ctx, 3.2); ctx.stroke(); plugShape(ctx, SX, y, 'std', 0.95); ctx.setLineDash([5, 5]); ctx.stroke(); ctx.restore(); }
    if (it.media != null) { const tm = tt(info, it.media, 0.6);                    // 3D · 영상 · 소리를 한 칩에 (NV1 = 멀티미디어 가속기, 1999 공모 설명서)
      [[-230, -150, 'cube'], [-250, 120, 'film'], [0, -230, 'wave']].forEach(([mx, my, kind], i) => { const u = E.inOutSine(seg(age, tm + i * 0.35, tm + i * 0.35 + 0.8)); if (u <= 0) return;
        ctx.save(); ctx.translate(mx, my); chalk(ctx, 2.6, 'rgba(239,232,216,0.85)'); const P = [];
        if (kind === 'cube') P.push(box(-34, -20, 50, 50), [[-34, -20], [-16, -38], [34, -38], [16, -20]], [[34, -38], [34, 12], [16, 30]]);
        else if (kind === 'film') { P.push(box(-50, -32, 100, 64)); for (let q = 0; q < 5; q++) P.push(box(-44 + q * 20, -28, 8, 8), box(-44 + q * 20, 20, 8, 8)); P.push(box(-30, -12, 60, 24)); }
        else { const w = []; for (let q = 0; q <= 40; q++) w.push([-60 + q * 3, Math.sin(q * 0.6) * 22 * Math.sin((q / 40) * Math.PI)]); P.push(w); }
        drawPaths(ctx, P, u); ctx.restore();
        ctx.save(); ctx.globalAlpha *= 0.35 * u; ctx.setLineDash([4, 6]); chalk(ctx, 1.6); ctx.beginPath(); ctx.moveTo(mx * 0.75, my * 0.75); ctx.lineTo(mx * 0.48, my * 0.48); ctx.stroke(); ctx.restore(); }); }
    if (it.empty != null) { const te = tt(info, it.empty, 99), ea = E.outCubic(seg(age, te, te + 0.7)); if (ea > 0) { ctx.save(); ctx.globalAlpha *= ea; ctx.setLineDash([10, 9]); chalk(ctx, 3, 'rgba(239,232,216,0.7)'); ctx.beginPath(); ctx.roundRect(SX - 70, -70, 140, 140, 22); ctx.stroke(); ctx.restore(); lab(ctx, '?', SX, 30, ea, { font: 'serif', size: 96, color: 'rgba(239,232,216,0.6)' }); } }
    // 줄 + 꽂는 끝 위치
    let px = 300, py = 0, shake = 0, bad = 0, good = 0;
    if (mode === 'miss') { const u = seg(age, ta, ta + 0.8); px = lerp(300, SX - 70, E.inOutCubic(Math.min(1, u * 1.25))); const hb = seg(age, ta + 0.65, ta + 1.4); if (hb > 0) { px = SX - 70 - Math.sin(hb * Math.PI) * 120 * (1 - hb * 0.5) - 40 * hb; shake = Math.sin(age * 40) * 8 * (1 - hb); bad = seg(age, ta + 0.7, ta + 0.95); } }
    if (mode === 'fit') { const u = E.inOutCubic(seg(age, ta, ta + 1.0)); px = lerp(300, SX, u); good = seg(age, ta + 1.0, ta + 1.4); }
    const ca = mode === 'own' ? E.outCubic(seg(age, ta, ta + 0.7)) : seg(age, 0.6, 1.3); if (ca <= 0) return;
    if (mode === 'own') glowDot(ctx, px, py, 120, 0.35 * ca * (0.85 + 0.15 * Math.sin(t * 2.4)));
    ctx.save(); ctx.globalAlpha *= ca; chalk(ctx, 4, good > 0 ? GOLD : CH); if (good > 0) glowGold(ctx, 14 * good);
    ctx.beginPath(); ctx.moveTo(ch ? 130 : -200, 0); ctx.bezierCurveTo(lerp(130, px, 0.4), 80, lerp(130, px, 0.6), -80, px - 50, py); ctx.stroke();
    ctx.translate(shake, 0); ctx.fillStyle = 'rgba(20,22,28,0.98)'; plugShape(ctx, px, py, kind, 1); ctx.fill(); chalk(ctx, 3.6, mode === 'own' || mode === 'miss' ? GOLD : good > 0 ? GOLD : CH); ctx.stroke();
    ctx.restore();
    if (bad > 0) { ctx.save(); ctx.globalAlpha *= bad; chalk(ctx, 7, RED); ctx.shadowColor = 'rgba(208,101,91,0.8)'; const cx = SX, cy = -140; ctx.beginPath(); ctx.moveTo(cx - 30, cy - 30); ctx.lineTo(cx + 30, cy + 30); ctx.moveTo(cx + 30, cy - 30); ctx.lineTo(cx - 30, cy + 30); ctx.stroke(); ctx.restore(); }
    if (good > 0) for (let i = 0; i < 16; i++) { const v = (t * 0.6 + i / 16) % 1, x = lerp(130, SX - 50, v); glowDot(ctx, x, Math.sin(v * Math.PI * 2) * -40 * (1 - Math.abs(v - 0.5)), 12, 0.9 * good * Math.sin(v * Math.PI)); }
  };
  X.SELF.nxnva_plug = 0.01;

  // ---------------------------------------------------------------- k33 계약서가 내려놓이고(drop) · 작은 회사 건물이 기울다(tilt) · help 에 오른쪽에서 큰 손이 받쳐 바로 세움
  D.nxnva_prop = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, td = tt(info, it.drop, 1.5), tl = tt(info, it.tilt, 3), th = tt(info, it.help, 5), fin = it.final;
    const p = fin ? 1 : E.inOutSine(seg(age, 0, 1.0));
    // 계약서 (왼쪽)
    const da = fin ? 1 : E.inOutCubic(seg(age, td, td + 1.0)), cx = -520, cy = lerp(-120, 150, da), cr = lerp(-0.05, -0.35, da);
    if (!it.nocon) {
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(cr); ctx.scale(1, lerp(1, 0.45, da));
    ctx.fillStyle = 'rgba(30,30,34,0.95)'; ctx.fillRect(-130, -170, 260, 340); chalk(ctx, 3); drawPaths(ctx, [box(-130, -170, 260, 340), ...[0, 1, 2, 3, 4, 5].map((q) => [[-96, -110 + q * 40], [96 - (q === 5 ? 80 : 0), -110 + q * 40]]), [[30, 120], [60, 100], [80, 130], [100, 110]]], p);
    ctx.restore();
    if (it.lc !== '') lab(ctx, it.lc || '게임기 칩 계약', cx, -340 + da * 0, p * (1 - 0.4 * da), { size: 44, color: GRAY });
    }
    // 건물 (가운데)
    const tilt = fin ? 0 : -0.22 * E.inOutSine(seg(age, tl, tl + 1.2)) * (1 - E.inOutCubic(seg(age, th + 0.6, th + 1.6))) + Math.sin(t * 3) * 0.015 * seg(age, tl, tl + 0.5) * (1 - seg(age, th + 0.6, th + 1.2));
    ctx.save(); ctx.translate(120, 260); ctx.rotate(tilt);
    const bp = [box(-130, -280, 260, 280), [[-150, -280], [0, -360], [150, -280]]]; for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) bp.push(box(-100 + c * 76, -240 + r * 74, 44, 46));
    ctx.fillStyle = 'rgba(14,16,20,0.95)'; ctx.fillRect(-130, -280, 260, 280); chalk(ctx, 3.4); drawPaths(ctx, bp, p); ctx.restore();
    ctx.save(); chalk(ctx, 3); drawPaths(ctx, [[[-200, 262], [520, 262]]], p); ctx.restore();
    // 큰 손 (오른쪽)
    const ha = fin ? 1 : E.outCubic(seg(age, th, th + 1.0));
    if (ha > 0) { const hx = lerp(820, 330, ha), hy = 60;
      const hand = [[[hx + 400, hy + 120], [hx + 120, hy + 70], [hx + 40, hy + 40], [hx - 10, hy - 40], [hx + 20, hy - 60], [hx + 60, hy - 20], [hx + 80, hy - 120], [hx + 110, hy - 130], [hx + 120, hy - 40], [hx + 140, hy - 150], [hx + 170, hy - 150], [hx + 170, hy - 40], [hx + 200, hy - 130], [hx + 230, hy - 120], [hx + 220, hy + 0], [hx + 400, hy + 30]]];
      ctx.save(); chalk(ctx, 3.6, GOLD); glowGold(ctx, 12); drawPaths(ctx, hand, Math.min(1, ha * 1.2)); ctx.restore(); glowDot(ctx, hx + 60, hy, 160, 0.18 * ha); }
  };
  X.SELF.nxnva_prop = 0.01;

  // ---------------------------------------------------------------- k199 주식 분할: 한 장이 at 부터 여섯 번 쪼개짐 (×2 ×2 ×2 ×1.5 ×4 ×10 = 480) · 아래 해 표
  D.nxnva_split = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.at, 1.0), st = it.step || 0.55, S = [[2000, 2, '×2'], [2001, 4, '×2'], [2006, 8, '×2'], [2007, 12, '×1.5'], [2021, 48, '×4'], [2024, 480, '×10']];
    let idx = -1; S.forEach((s, i) => { if (age >= ta + i * st) idx = i; });
    const n = idx < 0 ? 1 : S[idx][1], prevN = idx <= 0 ? 1 : S[idx - 1][1], u = idx < 0 ? 1 : E.outCubic(seg(age, ta + idx * st, ta + idx * st + 0.4));
    const AW = it.w || 760, AH = it.h || 420, a = seg(age, 0, 0.5); if (a <= 0) return;
    const grid = (N) => { const cols = Math.max(1, Math.min(N, Math.ceil(Math.sqrt(N * AW / AH)))), rows = Math.ceil(N / cols); return { cols, rows, cw: AW / cols, chh: AH / rows }; };
    const G = grid(n), Gp = grid(prevN);
    ctx.save(); ctx.globalAlpha *= a;
    for (let i = 0; i < n; i++) {
      const c = i % G.cols, r = Math.floor(i / G.cols), x = -AW / 2 + c * G.cw, y = -AH / 2 + r * G.chh;
      const pi = Math.floor(i * prevN / n), pc = pi % Gp.cols, pr = Math.floor(pi / Gp.cols), px = -AW / 2 + pc * Gp.cw, py = -AH / 2 + pr * Gp.chh;
      const X0 = lerp(px, x, u), Y0 = lerp(py, y, u), W0 = lerp(Gp.cw, G.cw, u), H0 = lerp(Gp.chh, G.chh, u), m = Math.max(1, Math.min(10, W0 * 0.06));
      ctx.fillStyle = idx === S.length - 1 ? 'rgba(232,199,90,0.8)' : 'rgba(232,199,90,0.55)'; ctx.fillRect(X0 + m, Y0 + m, W0 - 2 * m, H0 - 2 * m);
      if (W0 > 40) { ctx.strokeStyle = 'rgba(255,236,190,0.9)'; ctx.lineWidth = 2; ctx.strokeRect(X0 + m, Y0 + m, W0 - 2 * m, H0 - 2 * m); }
    }
    if (n === 1) X.text(ctx, '1주', 0, 26, { font: 'serif', size: 96, color: '#141413', weight: 800 });
    ctx.restore();
    // 오른쪽 위 세는 수
    lab(ctx, `${n}주`, 0, -AH / 2 - 40, a * (idx < 0 ? 0 : 1), { font: 'serif', size: 84, color: GOLD, weight: 800 });
    // 아래 해 표
    S.forEach(([yr, , f], i) => { const x = -AW / 2 + (i + 0.5) * (AW / S.length), on = seg(age, ta + i * st, ta + i * st + 0.3);
      lab(ctx, String(yr), x, AH / 2 + 70, a * (0.35 + 0.65 * on), { font: 'sans', size: 34, color: on > 0.5 ? LIGHT : GRAY, weight: 700 });
      lab(ctx, f, x, AH / 2 + 120, on, { font: 'serif', size: 40, color: GOLD, weight: 800 }); });
  };
  X.SELF.nxnva_split = 0.01;

  // ---------------------------------------------------------------- k38·k41 CPU 상자(큰 코어 몇 개) · GPU 상자(작은 칸 여럿). mode 'move' = bag 에 '변환·조명' 짐이 CPU → GPU 로 · 'same' = 같은 짐이 둘 위에 하나씩 내려옴
  D.nxnva_cg = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, mode = it.mode || 'move', tb = tt(info, it.bag, 2), tg = tt(info, it.gpuT, 0), tcp = tt(info, it.cpuT, 0), tbi = tt(info, it.bagIn, 0.6), DX = it.dx || 430;
    const p = E.inOutSine(seg(age, tcp, tcp + 1.0)), gp = E.inOutSine(seg(age, tg, tg + 1.0));
    const boxD = (x, w, h, pp, inner) => { ctx.save(); ctx.translate(x, 0); if (pp > 0.3) { ctx.fillStyle = `rgba(14,16,20,${0.92 * seg(pp, 0.3, 0.6)})`; ctx.fillRect(-w / 2, -h / 2, w, h); } chalk(ctx, 3.5); drawPaths(ctx, [box(-w / 2, -h / 2, w, h)], pp); noGlow(ctx); if (pp > 0.6) { ctx.globalAlpha *= seg(pp, 0.6, 1); inner(); } ctx.restore(); };
    boxD(-DX, 340, 300, p, () => { for (let i = 0; i < 4; i++) { const x = -150 + (i % 2) * 160, y = -125 + Math.floor(i / 2) * 130; ctx.strokeStyle = 'rgba(239,232,216,0.6)'; ctx.lineWidth = 2; ctx.strokeRect(x + 10, y + 10, 120, 100); } });
    lab(ctx, 'CPU', -DX, 210, p, { font: 'serif', size: 60, color: LIGHT, weight: 800 });
    if (it.cpuSub) lab(ctx, it.cpuSub, -DX, 262, seg(p, 0.6, 1), { size: 38, color: GRAY });
    boxD(DX, 340, 300, gp, () => { for (let i = 0; i < 16; i++) for (let j = 0; j < 12; j++) { ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 1; ctx.strokeRect(-150 + i * 18.75 + 2, -130 + j * 21.6 + 2, 14.75, 17.6); } });
    lab(ctx, 'GPU', DX, 210, gp, { font: 'serif', size: 60, color: GOLD, weight: 800 });
    if (it.gpuSub) lab(ctx, it.gpuSub, DX, 262, seg(gp, 0.6, 1), { size: 38, color: GRAY });
    const bagD = (x, y, a, s) => { ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.scale(s, s);
      ctx.fillStyle = 'rgba(60,50,28,0.95)'; ctx.beginPath(); ctx.roundRect(-160, -62, 320, 124, 18); ctx.fill(); chalk(ctx, 3.2, GOLD); glowGold(ctx, 10); ctx.stroke(); noGlow(ctx);
      ctx.strokeStyle = 'rgba(255,224,160,0.9)'; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.arc(-118, 0, 24, 0.3, TAU - 0.3); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-118 + 24 * Math.cos(-0.3), 24 * Math.sin(-0.3)); ctx.lineTo(-104, -6); ctx.stroke();
      ctx.beginPath(); ctx.arc(-60, 0, 11, 0, TAU); ctx.stroke(); for (let q = 0; q < 6; q++) { const a2 = (q / 6) * TAU; ctx.beginPath(); ctx.moveTo(-60 + Math.cos(a2) * 16, Math.sin(a2) * 16); ctx.lineTo(-60 + Math.cos(a2) * 24, Math.sin(a2) * 24); ctx.stroke(); }
      X.text(ctx, it.bl || '변환·조명', -26, 14, { font: 'hand', size: 44, color: GOLD, align: 'left', maxW: 175 }); ctx.restore(); };
    if (mode === 'move') {
      const ba = seg(age, tbi, tbi + 0.6), mv = E.inOutCubic(seg(age, tb, tb + 1.3)), x = lerp(-DX, DX, mv), y = -250 - Math.sin(mv * Math.PI) * 140;
      if (ba > 0) bagD(x, y, ba, 1);
      if (mv > 0 && mv < 1) { ctx.save(); ctx.setLineDash([10, 10]); chalk(ctx, 2.5, 'rgba(232,199,90,0.6)'); ctx.beginPath(); for (let q = 0; q <= 20; q++) { const v = q / 20 * mv; const xx = lerp(-DX, DX, v), yy = -250 - Math.sin(v * Math.PI) * 140; q ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke(); ctx.restore(); }
    } else {
      [-DX, DX].forEach((x, i) => { const u = E.outCubic(seg(age, tb + i * 0.3, tb + i * 0.3 + 0.8)); if (u > 0) bagD(x, lerp(-480, -250, u), u, 0.9); });
    }
  };
  X.SELF.nxnva_cg = 0.01;

  // ---------------------------------------------------------------- k205 매달린 이름표 (줄 + 꼬리표, 흔들림). s 글 · len 줄 길이 · (0,0) = 매다는 점
  D.nxnva_tag = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, u = E.outCubic(seg(age, 0, 0.8)); if (u <= 0) return;
    const L = (it.len || 160) * u, sw = Math.sin(t * 1.6) * 0.06 * (1 + (1 - u) * 3);
    ctx.save(); ctx.rotate(sw); chalk(ctx, 2.5); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, L); ctx.stroke(); noGlow(ctx);
    ctx.translate(0, L); const W = it.w || 230, H = it.h || 100;
    ctx.fillStyle = 'rgba(232,199,90,0.95)'; ctx.beginPath(); ctx.moveTo(-W / 2 + 26, 0); ctx.lineTo(W / 2, 0); ctx.lineTo(W / 2, H); ctx.lineTo(-W / 2, H); ctx.lineTo(-W / 2, 26); ctx.closePath(); glowGold(ctx, 16); ctx.fill(); noGlow(ctx);
    ctx.fillStyle = '#141413'; ctx.beginPath(); ctx.arc(-W / 2 + 26, 26, 7, 0, TAU); ctx.fill();
    X.text(ctx, it.s || 'GPU', 10, H / 2 + 20, { font: 'serif', size: it.size || 56, color: '#141413', weight: 800 });
    ctx.restore();
  };
  X.SELF.nxnva_tag = 0.01;

  // ---------------------------------------------------------------- 흐린 다른 칩 실루엣 (이름 없음, 점선) — k205
  D.nxnva_ghost = (ctx, it, k, age, info) => {
    const a = seg(age, 0, 1.0); if (a <= 0) return; const t = info ? info.t : age, W = it.w || 380;
    ctx.save(); ctx.globalAlpha *= a * (0.75 + 0.1 * Math.sin(t * 1.3)); ctx.setLineDash([10, 9]); chipDraw(ctx, W, W, 1, { pins: 10, pl: 20, color: 'rgba(239,232,216,0.55)', fill: true }); ctx.restore();
    lab(ctx, '?', 0, 40, a * 0.8, { font: 'serif', size: 120, color: 'rgba(239,232,216,0.45)' });
  };
  X.SELF.nxnva_ghost = 0.01;
  // ---------------------------------------------------------------- k27 작은 식당 가게 앞 (분필): 건물 · 차양 줄무늬 · 큰 창 불빛 · 지붕 위 '24' 붉은 네온 · 문. (0,0) = 바닥 가운데
  D.nxnva_store = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, p = E.inOutSine(seg(age, 0, it.draw || 1.4)), W = it.w || 420, H = it.h || 260;
    const paths = [box(-W / 2, -H, W, H), box(-W / 2 + 30, -H + 90, W * 0.55, H - 120), box(W / 2 - 120, -H + 100, 80, H - 100), [[-W / 2 - 40, 0], [W / 2 + 40, 0]],
      [[-W / 2 - 16, -H + 30], [W / 2 + 16, -H + 30], [W / 2 - 4, -H + 70], [-W / 2 + 4, -H + 70], [-W / 2 - 16, -H + 30]], box(-80, -H - 80, 160, 70), [[-40, -H - 10], [-40, -H]], [[40, -H - 10], [40, -H]]];
    for (let i = 1; i < 9; i++) { const x = -W / 2 - 16 + (i * (W + 32)) / 9; paths.push([[x, -H + 30], [x - 2, -H + 70]]); }
    ctx.save(); if (p > 0.4) { ctx.fillStyle = `rgba(14,16,20,${0.9 * seg(p, 0.4, 0.8)})`; ctx.fillRect(-W / 2, -H, W, H); }
    const wa = seg(p, 0.7, 1) * (0.9 + 0.1 * Math.sin(t * 1.3));
    if (wa > 0) { const g = ctx.createLinearGradient(0, -H + 90, 0, -30); g.addColorStop(0, `rgba(255,214,150,${0.35 * wa})`); g.addColorStop(1, `rgba(255,214,150,${0.12 * wa})`); ctx.fillStyle = g; ctx.fillRect(-W / 2 + 30, -H + 90, W * 0.55, H - 120); }
    chalk(ctx, 3); drawPaths(ctx, paths, p); ctx.restore();
    const na = seg(age, 0.8, 1.1) * (0.88 + 0.12 * Math.sin(t * 8) * Math.sin(t * 2.1));
    if (na > 0) { ctx.save(); ctx.globalAlpha *= na; ctx.shadowBlur = 22; ctx.shadowColor = 'rgba(230,110,95,0.95)'; X.text(ctx, it.sign || '24 HOURS', 0, -H - 30, { font: 'sans', size: 34, color: 'rgba(240,140,120,0.95)', weight: 700 }); ctx.restore();
      glowDot(ctx, 0, -H - 45, 160, 0.16 * na, '208,101,91'); }
  };
  X.SELF.nxnva_store = 0.01;

  // ---------------------------------------------------------------- k37 칩 속(다이) 그림: 가장자리 패드 고리 · 안쪽 기능 덩어리들(나눔 무늬)이 차례로 드러나고 · 비스듬한 빛이 천천히 훑음 · glow 에 금빛
  const dieBlocks = (seed, W) => {
    const r = M.rng(seed), out = [], split = (x, y, w, h, d) => {
      if (d > 3 || (d > 1 && r() < 0.25) || w < W * 0.12 || h < W * 0.12) { out.push([x, y, w, h, Math.floor(r() * 4), r()]); return; }
      if (w > h ? r() < 0.75 : r() < 0.25) { const c = w * (0.35 + r() * 0.3); split(x, y, c, h, d + 1); split(x + c, y, w - c, h, d + 1); }
      else { const c = h * (0.35 + r() * 0.3); split(x, y, w, c, d + 1); split(x, y + c, w, h - c, d + 1); }
    };
    split(-W / 2 + W * 0.09, -W / 2 + W * 0.09, W * 0.82, W * 0.82, 0); return out;
  };
  D.nxnva_die = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 520, p = E.inOutSine(seg(age, 0, it.draw || 1.8)), tg = tt(info, it.glow, 99), gl = seg(age, tg, tg + 0.8);
    if (p <= 0) return;
    ctx.save();
    if (gl > 0) glowDot(ctx, 0, 0, W * 1.1, 0.25 * gl * (0.85 + 0.15 * Math.sin(t * 2)));
    ctx.fillStyle = 'rgba(16,15,14,0.96)'; ctx.fillRect(-W / 2, -W / 2, W, W);
    chalk(ctx, 3, gl > 0 ? GOLD : CH); ctx.strokeRect(-W / 2, -W / 2, W, W); noGlow(ctx);
    const np = 22, pd = W / np;                                                     // 가장자리 패드
    for (let i = 0; i < np; i++) [[-W / 2 + i * pd + pd * 0.25, -W / 2 + 6], [-W / 2 + i * pd + pd * 0.25, W / 2 - 6 - pd * 0.4], [-W / 2 + 6, -W / 2 + i * pd + pd * 0.25], [W / 2 - 6 - pd * 0.4, -W / 2 + i * pd + pd * 0.25]].forEach(([x, y]) => {
      ctx.fillStyle = `rgba(232,199,90,${0.55 * seg(p, 0.1, 0.4)})`; ctx.fillRect(x, y, pd * 0.45, pd * 0.4); });
    dieBlocks(it.seed || 11, W).forEach(([x, y, w, h, kind, rr], i, arr) => {
      const a = seg(p, 0.25 + (i / arr.length) * 0.6, 0.4 + (i / arr.length) * 0.6); if (a <= 0) return;
      ctx.save(); ctx.globalAlpha *= a; ctx.beginPath(); ctx.rect(x + 3, y + 3, w - 6, h - 6); ctx.clip();
      const col = kind === 0 ? '232,199,90' : kind === 1 ? '127,179,200' : kind === 2 ? '239,232,216' : '208,150,90';
      ctx.fillStyle = `rgba(${col},0.07)`; ctx.fillRect(x, y, w, h);
      ctx.strokeStyle = `rgba(${col},0.55)`; ctx.lineWidth = 1;
      if (kind === 0) for (let q = y + 4; q < y + h; q += 6) { ctx.beginPath(); ctx.moveTo(x, q); ctx.lineTo(x + w, q); ctx.stroke(); }
      else if (kind === 1) for (let q = x + 4; q < x + w; q += 7) { ctx.beginPath(); ctx.moveTo(q, y); ctx.lineTo(q, y + h); ctx.stroke(); }
      else if (kind === 2) { const g2 = Math.max(8, Math.min(w, h) / 7); for (let qx = x + g2 / 2; qx < x + w; qx += g2) for (let qy = y + g2 / 2; qy < y + h; qy += g2) ctx.strokeRect(qx - g2 * 0.3, qy - g2 * 0.3, g2 * 0.6, g2 * 0.6); }
      else { const rr2 = M.rng(Math.floor(rr * 1e6)); for (let q = 0; q < 40; q++) { ctx.fillStyle = `rgba(${col},${0.3 + rr2() * 0.5})`; ctx.fillRect(x + rr2() * w, y + rr2() * h, 2, 2); } }
      ctx.restore();
      ctx.strokeStyle = `rgba(239,232,216,${0.45 * a})`; ctx.lineWidth = 1.5; ctx.strokeRect(x + 3, y + 3, w - 6, h - 6);
    });
    const sw = ((t * 0.12) % 1.6) - 0.3;                                              // 비스듬한 빛 훑기
    ctx.save(); ctx.beginPath(); ctx.rect(-W / 2, -W / 2, W, W); ctx.clip(); ctx.globalCompositeOperation = 'screen';
    const g = ctx.createLinearGradient(-W / 2 + sw * W * 1.4 - W * 0.3, -W / 2, -W / 2 + sw * W * 1.4, W / 2);
    const swA = Math.sin(Math.PI * (((t * 0.12) % 1.6) / 1.6));                    // 한 바퀴 끝에서 0 — 처음 자리로 돌아갈 때 한 프레임에 튀지 않게 (엔비디아 5:20)
    g.addColorStop(0, 'rgba(255,220,160,0)'); g.addColorStop(0.5, `rgba(255,220,160,${0.14 * p * swA})`); g.addColorStop(1, 'rgba(255,220,160,0)'); ctx.fillStyle = g; ctx.fillRect(-W / 2, -W / 2, W, W); ctx.restore();
    ctx.restore();
  };
  X.SELF.nxnva_die = 0.01;
})();
