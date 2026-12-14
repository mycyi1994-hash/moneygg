// 오픈AI 편 어두운 판 — 구간 g5 전용 맞춤 그림 조각 (이름은 반드시 nxg5_ 로 시작). 공통 조각은 paper_noir.js (고치지 말고 필요하면 여기로 복사해 새 이름으로).
// 시각 인자(cue|초): 글자면 그 낱말을 말하는 순간, 숫자면 조각이 나타난 뒤 초. 좌표는 조각 위치(it.x, it.y) 기준 상대.
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b', LIGHT = '#f3efe6';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : v);
  const fin = (age, d = 0.8) => Math.max(0, Math.min(1, age / d));
  const glow = (ctx, x, y, r, rgb, a) => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const chalk = (ctx, col = IVORY, w = 3.5, blur = 10, sc = 'rgba(240,226,196,0.35)') => {
    ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = blur; ctx.shadowColor = sc;
  };
  const poly = (ctx, pts, close) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); if (close) ctx.closePath(); };
  const plen = (ps) => ps.reduce((a, q, i) => a + (i ? Math.hypot(q[0] - ps[i - 1][0], q[1] - ps[i - 1][1]) : 0), 0);
  const ptAt = (ps, d) => {                                            // 꺾은선 위 거리 d 의 점
    for (let i = 1; i < ps.length; i++) {
      const l = Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]);
      if (d <= l || i === ps.length - 1) { const u = l ? Math.max(0, Math.min(1, d / l)) : 0; return [M.lerp(ps[i - 1][0], ps[i][0], u), M.lerp(ps[i - 1][1], ps[i][1], u)]; }
      d -= l;
    }
    return ps[0];
  };
  const part = (ctx, ps, u) => {                                       // 꺾은선의 앞 u(0~1)만 그림
    if (u <= 0 || ps.length < 2) return;
    let b = plen(ps) * Math.min(1, u); ctx.beginPath(); ctx.moveTo(ps[0][0], ps[0][1]);
    for (let i = 1; i < ps.length && b > 0; i++) {
      const l = Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]), v = l ? Math.min(1, b / l) : 1;
      ctx.lineTo(M.lerp(ps[i - 1][0], ps[i][0], v), M.lerp(ps[i - 1][1], ps[i][1], v)); b -= l;
    }
    ctx.stroke();
  };
  const head = (ctx, x, y, r = 34) => { glow(ctx, x, y, r, '255,236,190', 0.95); glow(ctx, x, y, r * 0.35, '255,250,235', 1); };
  const cache = {};

  // ---------------------------------------------------------------- 거친 돌이 깎이고 닦여 보석이 됨 (크기 대신 다 배운 뒤 다듬기)
  // it: r · at 다듬기 시작 · dur · glint 반짝 지나감
  const GEM = [[-0.5, -0.62], [0.5, -0.62], [1.0, -0.18], [0, 0.92], [-1.0, -0.18]];
  const gemRay = (a) => {
    const dx = Math.cos(a), dy = Math.sin(a); let best = 1;
    for (let i = 0; i < GEM.length; i++) {
      const [x1, y1] = GEM[i], [x2, y2] = GEM[(i + 1) % GEM.length], ex = x2 - x1, ey = y2 - y1, den = ex * dy - dx * ey;
      if (Math.abs(den) < 1e-9) continue;
      const s = (ex * y1 - x1 * ey) / den, v = (dx * y1 - dy * x1) / den;
      if (s > 0 && v >= -1e-6 && v <= 1 + 1e-6) best = s;
    }
    return best;
  };
  D.nxg5_polish = (ctx, it, k, age, info) => {
    const R = it.r || 140, t = info ? info.t : age, a0 = fin(age, 0.6);
    const ta = tt(info, it.at, 2), u = E.inOutSine(seg(age, ta, ta + (it.dur || 1.8))), tg = tt(info, it.glint, ta + (it.dur || 1.8) + 0.3);
    const N = 40, rnd = M.rng(it.seed || 5), CV = 9, cr = Array.from({ length: CV }, () => 0.68 + 0.26 * rnd()), rough = [];
    for (let i = 0; i < N; i++) { const f = (i / N) * CV, a = Math.floor(f), u0 = f - a; rough.push(M.lerp(cr[a % CV], cr[(a + 1) % CV], u0) * (1 - 0.06 * Math.sin(u0 * Math.PI))); }   // 모난 돌: 큰 꼭짓점 9개를 곧은 면으로
    const pts = rough.map((rr, i) => { const a = (i / N) * TAU - Math.PI / 2, r = M.lerp(rr, gemRay(a), u) * R; return [Math.cos(a) * r, Math.sin(a) * r]; });
    const S = (p) => [p[0] * R, p[1] * R];
    ctx.save(); ctx.globalAlpha *= a0; ctx.translate(0, (1 - a0) * 20);
    glow(ctx, 0, -R * 0.1, R * 2.4, '255,214,140', 0.32 * u);
    poly(ctx, pts, true); ctx.fillStyle = 'rgba(14,16,21,0.94)'; ctx.fill();
    ctx.save(); poly(ctx, pts, true); ctx.clip();
    glow(ctx, -R * 0.15, -R * 0.25, R * 1.3, '255,226,160', 0.42 * u);
    if (u < 1) {                                                         // 거친 결 (빗금) — 다듬을수록 사라짐
      chalk(ctx, `rgba(239,232,216,${0.35 * (1 - u)})`, 2, 0);
      for (let i = -6; i <= 6; i++) { ctx.beginPath(); ctx.moveTo(-R + i * 30, -R); ctx.lineTo(-R + i * 30 + R * 1.2, R); ctx.stroke(); }
    }
    if (u > 0) {                                                         // 깎인 면
      chalk(ctx, `rgba(255,226,160,${0.75 * u})`, 2.2, 6, 'rgba(255,214,140,0.6)');
      poly(ctx, [[-0.5, -0.62], [-0.33, -0.18], [0, -0.62], [0.33, -0.18], [0.5, -0.62]].map(S)); ctx.stroke();
      poly(ctx, [[-1, -0.18], [1, -0.18]].map(S)); ctx.stroke();
      [-0.66, -0.33, 0.33, 0.66].forEach((x) => { poly(ctx, [[x, -0.18], [0, 0.92]].map(S)); ctx.stroke(); });
      poly(ctx, [[0, -0.18], [0, 0.55]].map(S)); ctx.stroke();
    }
    const tgA = age - tg;                                               // 반짝: 빛 띠가 비스듬히 지나감 (그 뒤 4초마다 한 번 더)
    const gl = tgA >= 0 ? (tgA % 4) / 0.8 : -1;
    if (gl >= 0 && gl <= 1) {
      const gx = M.lerp(-R * 1.6, R * 1.6, gl), g = ctx.createLinearGradient(gx - 70, 0, gx + 70, 0);
      g.addColorStop(0, 'rgba(255,250,235,0)'); g.addColorStop(0.5, 'rgba(255,250,235,0.55)'); g.addColorStop(1, 'rgba(255,250,235,0)');
      ctx.save(); ctx.transform(1, 0, -0.5, 1, 0, 0); ctx.fillStyle = g; ctx.fillRect(-R * 3, -R * 2, R * 6, R * 4); ctx.restore();
    }
    ctx.restore();
    chalk(ctx, u > 0.5 ? GOLD : IVORY, 4, u > 0.5 ? 16 : 10, u > 0.5 ? 'rgba(255,214,140,0.8)' : 'rgba(240,226,196,0.35)');
    poly(ctx, pts, true); ctx.stroke();
    if (u > 0 && u < 1) {                                                // 깎을 때 튀는 가루
      const r2 = M.rng(91);
      for (let i = 0; i < 26; i++) {
        const a = r2() * TAU, ph = (age * 1.6 + r2()) % 1, d0 = R * (0.8 + ph * 0.9);
        ctx.fillStyle = `rgba(255,230,180,${0.8 * (1 - ph)})`; ctx.beginPath(); ctx.arc(Math.cos(a) * d0, Math.sin(a) * d0 - ph * 30, 1.5 + r2() * 2, 0, TAU); ctx.fill();
      }
    }
    if (tgA >= 0 && tgA < 1.6) {                                        // 네 갈래 별빛
      const s = Math.sin(Math.min(1, tgA / 1.6) * Math.PI), sx = R * 0.42, sy = -R * 0.62;
      ctx.save(); ctx.translate(sx, sy); ctx.fillStyle = `rgba(255,250,235,${0.95 * s})`; ctx.shadowBlur = 20; ctx.shadowColor = 'rgba(255,240,200,0.9)';
      [0, Math.PI / 2].forEach((r0) => { ctx.save(); ctx.rotate(r0 + t * 0.4); ctx.beginPath(); ctx.ellipse(0, 0, 46 * s, 4, 0, 0, TAU); ctx.fill(); ctx.restore(); });
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg5_polish = 0.01;

  // ---------------------------------------------------------------- 1년 되감기: 해 둘레를 도는 점이 back 에 한 바퀴 거꾸로 돎 (자국이 남음)
  // it: r · ry 납작함 · back · dur
  D.nxg5_orbit = (ctx, it, k, age, info) => {
    const R = it.r || 260, ry = it.ry || 0.34, a = fin(age, 0.9), tb = tt(info, it.back, 1), du = it.dur || 1.6;
    const angAt = (ag) => 0.6 + 0.22 * ag - TAU * E.inOutCubic(seg(ag, tb, tb + du));
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, 0, R * 0.62, '255,214,140', 0.34); glow(ctx, 0, 0, R * 0.12, '255,244,214', 0.95);
    ctx.save(); ctx.setLineDash([6, 11]); chalk(ctx, 'rgba(239,232,216,0.5)', 2, 0); ctx.beginPath(); ctx.ellipse(0, 0, R, R * ry, 0, 0, TAU); ctx.stroke(); ctx.restore();
    const rewinding = age > tb && age < tb + du + 0.8;
    for (let j = 40; j >= 1; j--) {                                      // 지나온 자국 (되감을 때 밝게)
      const an = angAt(age - j * 0.035), al = (1 - j / 40) * (rewinding ? 0.85 : 0.18);
      ctx.fillStyle = `rgba(232,199,90,${al})`; ctx.beginPath(); ctx.arc(Math.cos(an) * R, Math.sin(an) * R * ry, 4.5, 0, TAU); ctx.fill();
    }
    const an = angAt(age), px = Math.cos(an) * R, py = Math.sin(an) * R * ry;
    glow(ctx, px, py, 34, '255,226,160', 0.8); ctx.fillStyle = '#fff3d6'; ctx.beginPath(); ctx.arc(px, py, 9, 0, TAU); ctx.fill();
    if (rewinding) {                                                     // 되감기 표시: 원 위의 거꾸로 도는 화살촉
      const ah = an - 0.12, hx = Math.cos(ah) * R, hy = Math.sin(ah) * R * ry, dx = Math.sin(an), dy = -Math.cos(an) * ry, l = Math.hypot(dx, dy) || 1;
      chalk(ctx, GOLD, 3, 8, 'rgba(255,214,140,0.7)');
      ctx.beginPath(); ctx.moveTo(hx + (dx / l) * 18 - (dy / l) * 10, hy + (dy / l) * 18 + (dx / l) * 10); ctx.lineTo(hx, hy); ctx.lineTo(hx + (dx / l) * 18 + (dy / l) * 10, hy + (dy / l) * 18 - (dx / l) * 10); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.nxg5_orbit = 0.01;

  // ---------------------------------------------------------------- 짧게 vs 오래 생각: 질문 점 → 답 점. quick 에 흐린 직선, long 에 여러 번 고리를 도는 금빛 길, 끝에 답이 켜짐
  // it: b [x, y] 답 점(상대) · quick · long · dur · loops · loopR
  D.nxg5_think = (ctx, it, k, age, info) => {
    const [bx, by] = it.b || [860, 0], tq = tt(info, it.quick, 0.3), tl = tt(info, it.long, 1.5), du = it.dur || 2.4, t = info ? info.t : age;
    const n = it.loops || 4, R = it.loopR || 80, a0 = fin(age, 0.6);
    const key = `th${bx},${by},${n},${R}`;
    const P = cache[key] || (cache[key] = Array.from({ length: 321 }, (_, i) => {
      const s = i / 320, env = Math.sin(Math.PI * s);
      return [bx * s - R * Math.sin(TAU * n * s) * env, by * s - R * 1.15 * (1 - Math.cos(TAU * n * s)) * env];
    }));
    ctx.save(); ctx.globalAlpha *= a0;
    const uq = E.outCubic(seg(age, tq, tq + 0.5));                       // 바로 답하는 짧은 길 (흐려짐)
    if (uq > 0) { chalk(ctx, `rgba(167,162,150,${age > tl ? 0.35 : 0.8})`, 3, 0); ctx.setLineDash([10, 9]); part(ctx, [[0, 0], [bx, by]], uq); ctx.setLineDash([]); }
    const ul = E.inOutSine(seg(age, tl, tl + du));
    if (ul > 0) {
      chalk(ctx, GOLD, 4.5, 16, 'rgba(255,214,140,0.85)'); part(ctx, P, ul);
      const L = plen(P);
      for (let j = 1; j < 24; j++) {                                    // 길 위의 시간 눈금 (생각한 시간)
        if (j / 24 > ul) break;
        const [x, y] = ptAt(P, L * j / 24); ctx.fillStyle = 'rgba(255,240,205,0.75)'; ctx.beginPath(); ctx.arc(x, y, 3.2, 0, TAU); ctx.fill();
      }
      if (ul < 1) { const [hx, hy] = ptAt(P, L * ul); head(ctx, hx, hy); }
    }
    ctx.shadowBlur = 0;
    chalk(ctx, IVORY, 3.5, 10); ctx.beginPath(); ctx.arc(0, 0, 24, 0, TAU); ctx.stroke();
    ctx.fillStyle = 'rgba(239,232,216,0.9)'; ctx.beginPath(); ctx.arc(0, 0, 7, 0, TAU); ctx.fill();
    const done = seg(age, tl + du - 0.1, tl + du + 0.5), t2 = age - (tl + du);
    if (done > 0) glow(ctx, bx, by, 120 + 20 * Math.sin(t * 3), '255,226,160', 0.6 * done);
    chalk(ctx, done > 0 ? GOLD : IVORY, 3.5, 10); ctx.beginPath(); ctx.arc(bx, by, 28, 0, TAU); ctx.stroke();
    if (done > 0) { ctx.fillStyle = `rgba(255,236,190,${done})`; ctx.beginPath(); ctx.arc(bx, by, 12, 0, TAU); ctx.fill(); }
    if (t2 > 0 && t2 < 1.2) { ctx.strokeStyle = `rgba(255,226,160,${0.8 * (1 - t2 / 1.2)})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(bx, by, 28 + t2 * 120, 0, TAU); ctx.stroke(); }
    ctx.restore();
  };
  X.SELF.nxg5_think = 0.01;

  // ---------------------------------------------------------------- 어두운 판 손잡이: 둘레 눈금이 돌린 만큼 켜짐 · pulse 에 한 번 빛남
  // it: r · gold(금빛 네 번째 손잡이) · spin 돌기 시작 · rate(라디안/초) · a0 a1 각도 범위 · lit 눈금 켜기 · pulse · draw
  D.nxg5_knob = (ctx, it, k, age, info) => {
    const R = it.r || 100, t = info ? info.t : age, gold = !!it.gold, col = gold ? GOLD : IVORY, d = E.outCubic(seg(age, 0, it.draw || 0.8));
    const ts = tt(info, it.spin, 0.3), a0 = it.a0 == null ? -2.3 : it.a0, a1 = it.a1 == null ? 2.3 : it.a1;
    const sp = Math.max(0, age - ts) * (it.rate || 0.9), ang = a0 + Math.min(a1 - a0, sp) + (it.wob ? Math.sin(t * 1.7) * 0.06 : 0);
    const tp = tt(info, it.pulse, 1e9), pu = age >= tp ? Math.exp(-(age - tp) * 2.2) : 0;
    ctx.save(); ctx.globalAlpha *= d; ctx.scale(0.9 + 0.1 * d, 0.9 + 0.1 * d);
    if (gold) glow(ctx, 0, 0, R * 2.5, '255,214,140', 0.2 + 0.3 * pu);
    if (pu > 0 && !gold) glow(ctx, 0, 0, R * 2.1, '239,232,216', 0.3 * pu);
    for (let i = 0; i <= 26; i++) {                                     // 둘레 눈금
      const ai = a0 + ((a1 - a0) * i) / 26, on = it.lit && ai <= ang + 0.01, s = Math.sin(ai), c = -Math.cos(ai), r0 = R * 1.17, r1 = R * (i % 13 === 0 ? 1.36 : 1.28);
      ctx.strokeStyle = on ? (gold ? 'rgba(255,214,140,0.95)' : 'rgba(239,232,216,0.9)') : 'rgba(239,232,216,0.22)'; ctx.lineWidth = on ? 4 : 2.5;
      ctx.shadowBlur = on ? 10 : 0; ctx.shadowColor = 'rgba(255,214,140,0.8)';
      ctx.beginPath(); ctx.moveTo(s * r0, c * r0); ctx.lineTo(s * r1, c * r1); ctx.stroke();
    }
    ctx.shadowBlur = 0;
    ctx.fillStyle = 'rgba(16,18,24,0.96)'; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
    const gb = ctx.createLinearGradient(0, -R, 0, R); gb.addColorStop(0, gold ? 'rgba(255,214,140,0.16)' : 'rgba(239,232,216,0.10)'); gb.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = gb; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
    chalk(ctx, col, 4, 14, gold ? 'rgba(255,214,140,0.8)' : 'rgba(240,226,196,0.4)'); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke();
    ctx.save(); ctx.rotate(ang); ctx.lineWidth = 2; ctx.shadowBlur = 0; ctx.strokeStyle = gold ? 'rgba(255,214,140,0.45)' : 'rgba(239,232,216,0.35)';
    for (let i = 0; i < 18; i++) { const a = (i / 18) * TAU; ctx.beginPath(); ctx.moveTo(Math.sin(a) * R * 0.8, -Math.cos(a) * R * 0.8); ctx.lineTo(Math.sin(a) * R * 0.93, -Math.cos(a) * R * 0.93); ctx.stroke(); }
    ctx.strokeStyle = gold ? GOLD : RED; ctx.lineWidth = Math.max(5, R * 0.08); ctx.shadowBlur = 10; ctx.shadowColor = gold ? 'rgba(255,214,140,0.9)' : 'rgba(208,101,91,0.7)';
    ctx.beginPath(); ctx.moveTo(0, -R * 0.18); ctx.lineTo(0, -R * 0.74); ctx.stroke();
    ctx.restore();
    ctx.fillStyle = gold ? 'rgba(255,226,160,0.9)' : 'rgba(239,232,216,0.8)'; ctx.beginPath(); ctx.arc(0, 0, R * 0.1, 0, TAU); ctx.fill();
    ctx.restore();
  };
  X.SELF.nxg5_knob = 0.01;

  // ---------------------------------------------------------------- 순위 사다리: cut 에 붉은 점선(예선 탈락) 아래 'o1' 점 → jump 에 꼭대기 금메달 칸으로 솟음
  // it: h w · cut · jump · tag(점 이름)
  D.nxg5_rank = (ctx, it, k, age, info) => {
    const H = it.h || 520, W = it.w || 150, t = info ? info.t : age, d = E.inOutSine(seg(age, 0, 1.0));
    const tc = tt(info, it.cut, 0.6), tj = tt(info, it.jump, 2.5), top = -H / 2, bot = H / 2, yCut = bot - H * 0.3, yLow = bot - H * 0.13, yTop = top + H * 0.08;
    ctx.save();
    chalk(ctx, IVORY, 4, 10); part(ctx, [[-W / 2, bot], [-W / 2, top]], d); part(ctx, [[W / 2, bot], [W / 2, top]], d);
    ctx.lineWidth = 2.2;
    for (let i = 1; i < 12; i++) { const y = bot - (H * i) / 12; if (bot - y > H * d) break; ctx.strokeStyle = 'rgba(239,232,216,0.4)'; ctx.beginPath(); ctx.moveTo(-W / 2, y); ctx.lineTo(W / 2, y); ctx.stroke(); }
    const gb = seg(age, 0.6, 1.2);                                       // 꼭대기 금메달 칸
    if (gb > 0) {
      ctx.shadowBlur = 0; ctx.fillStyle = `rgba(232,199,90,${0.16 * gb})`; ctx.fillRect(-W / 2, top, W, H * 0.16);
      chalk(ctx, `rgba(232,199,90,${gb})`, 3, 10, 'rgba(255,214,140,0.7)'); ctx.strokeRect(-W / 2, top, W, H * 0.16);
      const mx = W / 2 + 70, my = top + H * 0.08;                         // 메달
      ctx.beginPath(); ctx.moveTo(mx - 22, my - 70); ctx.lineTo(mx, my - 30); ctx.lineTo(mx + 22, my - 70); ctx.stroke();
      ctx.fillStyle = 'rgba(40,32,14,0.95)'; ctx.beginPath(); ctx.arc(mx, my, 32, 0, TAU); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.arc(mx, my, 20, 0, TAU); ctx.stroke();
    }
    const cu = E.outCubic(seg(age, tc - 0.2, tc + 0.4));                 // 예선 컷 (붉은 점선)
    if (cu > 0) { ctx.save(); ctx.setLineDash([14, 10]); chalk(ctx, RED, 4, 10, 'rgba(208,101,91,0.7)'); part(ctx, [[-W / 2 - 70, yCut], [W / 2 + 70, yCut]], cu); ctx.restore(); }
    if (age >= tc) {                                                     // 점 'o1'
      const jp = E.inOutCubic(seg(age, tj, tj + 0.9)), y = M.lerp(yLow, yTop, jp), ap = fin(age - tc, 0.4);
      if (jp > 0 && jp < 1) for (let i = 1; i < 18; i++) { const yy = M.lerp(yLow, yTop, Math.max(0, jp - i * 0.035)); ctx.fillStyle = `rgba(255,226,160,${0.5 * (1 - i / 18)})`; ctx.beginPath(); ctx.arc((Math.sin(i * 1.7) * 6), yy, 6 - i * 0.25, 0, TAU); ctx.fill(); }
      glow(ctx, 0, y, 60, jp > 0.9 ? '255,214,140' : '239,232,216', 0.7 * ap);
      ctx.fillStyle = jp > 0.9 ? '#ffe9b0' : '#f3efe6'; ctx.beginPath(); ctx.arc(0, y, 13, 0, TAU); ctx.fill();
      ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(0,0,0,0.9)';
      X.text(ctx, jp > 0.9 && it.tagTop ? it.tagTop : (it.tag || 'o1'), -W / 2 - 26, y + 16, { font: 'serif', size: 48, color: jp > 0.9 ? GOLD : LIGHT, align: 'right', alpha: ap });
      ctx.shadowBlur = 0;
      const ta = age - (tj + 0.9);
      if (ta > 0 && ta < 1.4) { ctx.strokeStyle = `rgba(255,226,160,${0.9 * (1 - ta / 1.4)})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, y, 14 + ta * 150, 0, TAU); ctx.stroke(); }
      if (ta > 0) glow(ctx, W / 2 + 70, top + H * 0.08, 90 + 10 * Math.sin(t * 3), '255,226,160', 0.5 * Math.min(1, ta / 0.5));
    }
    ctx.restore();
  };
  X.SELF.nxg5_rank = 0.01;

  // ---------------------------------------------------------------- 빛 점 지구: 앞면 점들에 사용자 불빛이 늘어남 (점 하나 = 같은 수의 사람)
  // it: r · n(점 수) · lit [[cue|초, 켜진 수], …] · ramp · tilt
  D.nxg5_globe = (ctx, it, k, age, info) => {
    const R = it.r || 210, N = it.n || 2400, t = info ? info.t : age, a = fin(age, 1.0), tilt = it.tilt == null ? 0.38 : it.tilt;
    const key = `gl${N}`;
    const G = cache[key] || (cache[key] = (() => {
      const r = M.rng(13), pts = [], order = Array.from({ length: N }, (_, i) => i);
      for (let i = N - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
      const rank = new Array(N); order.forEach((p, i) => { rank[p] = i; });
      for (let i = 0; i < N; i++) { const y = 1 - (2 * (i + 0.5)) / N, rr = Math.sqrt(1 - y * y), ph = i * 2.399963; pts.push([Math.cos(ph) * rr, y, Math.sin(ph) * rr, rank[i]]); }
      return pts;
    })());
    const L = it.lit || [[0, 100]]; let cnt = 0;
    L.forEach(([c, n], i) => { const tc = tt(info, c, 0), p = i ? L[i - 1][1] : 0, e = E.inOutSine(seg(age, tc, tc + (it.ramp || 1.4))); if (age >= tc) cnt = M.lerp(p, n, e); });
    const rot = t * 0.1, cr = Math.cos(rot), sr = Math.sin(rot), ct = Math.cos(tilt), st = Math.sin(tilt);
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, 0, R * 1.45, '127,179,200', 0.16);
    ctx.fillStyle = 'rgba(8,11,18,0.92)'; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
    const lits = [];
    G.forEach(([x, y, z, rk]) => {
      const x1 = x * cr - z * sr, z1 = x * sr + z * cr, y2 = y * ct - z1 * st, z2 = y * st + z1 * ct;
      if (z2 < 0) return;
      const px = x1 * R, py = -y2 * R, dep = 0.35 + 0.65 * z2;
      if (rk < cnt) lits.push([px, py, dep, rk]);
      else { ctx.fillStyle = `rgba(239,232,216,${0.13 * dep})`; ctx.fillRect(px - 1, py - 1, 2, 2); }
    });
    lits.forEach(([px, py, dep, rk]) => {
      const fresh = Math.max(0, 1 - (cnt - rk) / 60), s = 1.6 + dep * 1.6 + fresh * 2.5;
      ctx.fillStyle = `rgba(255,214,140,${0.22 * dep})`; ctx.beginPath(); ctx.arc(px, py, s * 2.4, 0, TAU); ctx.fill();
      ctx.fillStyle = `rgba(255,236,190,${0.6 + 0.4 * dep})`; ctx.beginPath(); ctx.arc(px, py, s * 0.7, 0, TAU); ctx.fill();
    });
    chalk(ctx, 'rgba(127,179,200,0.5)', 2, 14, 'rgba(127,179,200,0.6)'); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke();
    ctx.restore();
  };
  X.SELF.nxg5_globe = 0.01;

  // ---------------------------------------------------------------- GPU 들판: 작은 칩 격자가 한 점에서 물결처럼 퍼지며 켜짐
  // it: w h · cell · at · dur · ox oy(퍼지는 곳, 상대) · a
  D.nxg5_chips = (ctx, it, k, age, info) => {
    const w = it.w || 1600, h = it.h || 800, c = it.cell || 26, ta = tt(info, it.at, 0), du = it.dur || 1.6, t = info ? info.t : age;
    const cols = Math.floor(w / c), rows = Math.floor(h / c), ox = it.ox || 0, oy = it.oy || 0, Rm = Math.hypot(w, h) * 0.62;
    const u = seg(age, ta, ta + du), rad = u * Rm; if (rad <= 0) return;
    ctx.save(); ctx.globalAlpha *= it.a == null ? 1 : it.a; ctx.lineWidth = 1.3;
    for (let r = 0; r < rows; r++) for (let q = 0; q < cols; q++) {
      const x = -w / 2 + (q + 0.5) * c, y = -h / 2 + (r + 0.5) * c, dist = Math.hypot(x - ox, y - oy); if (dist > rad) continue;
      const f = Math.min(1, (rad - dist) / 140), hs = Math.sin(q * 12.9898 + r * 78.233) * 43758.5453, ph = hs - Math.floor(hs);
      const tw = 0.55 + 0.45 * Math.sin(t * (2 + ph * 3) + ph * 6), edge = 1 - Math.pow(Math.min(1, dist / Rm), 2) * 0.5;
      const fl = dist > rad - 90 ? 1.6 : 1;
      ctx.fillStyle = `rgba(10,11,14,${0.55 * f})`; ctx.fillRect(x - c * 0.42, y - c * 0.42, c * 0.84, c * 0.84);
      ctx.strokeStyle = `rgba(232,199,90,${0.8 * f * edge})`; ctx.strokeRect(x - c * 0.34, y - c * 0.34, c * 0.68, c * 0.68);
      ctx.fillStyle = `rgba(255,226,160,${Math.min(1, 0.9 * f * tw * edge * fl)})`; ctx.fillRect(x - c * 0.16, y - c * 0.16, c * 0.32, c * 0.32);
    }
    ctx.restore();
  };
  X.SELF.nxg5_chips = 0.01;

  // ---------------------------------------------------------------- GPU 칩 속 계산 단위 수천 개: one 에 하나씩 차례로 켜지다가(한 번에 하나) flash 에 한꺼번에 번쩍
  // it: w h · cols rows · one(하나씩 켜지기 시작) · flash
  D.nxg5_cores = (ctx, it, k, age, info) => {
    const w = it.w || 520, h = it.h || 400, C = it.cols || 40, Rr = it.rows || 30, t = info ? info.t : age, d = E.outCubic(seg(age, 0, 0.9));
    const ts = tt(info, it.one, 0.3), tf = tt(info, it.flash, 1.5), pad = 34, cw = (w - pad * 2) / C, chh = (h - pad * 2) / Rr;
    ctx.save(); ctx.globalAlpha *= d;
    chalk(ctx, 'rgba(239,232,216,0.7)', 3, 0);                          // 다리
    for (let i = 0; i < 16; i++) {
      const x = -w / 2 + 30 + (i * (w - 60)) / 15, y = -h / 2 + 30 + (i * (h - 60)) / 15;
      ctx.beginPath(); ctx.moveTo(x, -h / 2); ctx.lineTo(x, -h / 2 - 26); ctx.moveTo(x, h / 2); ctx.lineTo(x, h / 2 + 26);
      ctx.moveTo(-w / 2, y); ctx.lineTo(-w / 2 - 26, y); ctx.moveTo(w / 2, y); ctx.lineTo(w / 2 + 26, y); ctx.stroke();
    }
    const af = age - tf, burst = af >= 0 ? Math.exp(-af * 2.2) : 0;
    if (af >= 0) glow(ctx, 0, 0, Math.max(w, h) * (0.9 + 0.3 * burst), '255,214,140', 0.25 + 0.45 * burst);
    ctx.fillStyle = 'rgba(14,16,21,0.96)'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 18); ctx.fill();
    chalk(ctx, IVORY, 4, 12); ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 18); ctx.stroke(); ctx.shadowBlur = 0;
    const nOn = age >= ts ? Math.floor((age - ts) * 16) : -1;
    for (let r = 0; r < Rr; r++) for (let q = 0; q < C; q++) {
      const i = r * C + q, x = -w / 2 + pad + q * cw, y = -h / 2 + pad + r * chh;
      let a;
      if (af >= 0) { const wave = Math.max(0, Math.sin((t - tf) * 7 - 0) ), pul = 0.55 + 0.45 * Math.pow(Math.abs(Math.sin((age - tf) * 2.4)), 0.6); a = Math.min(1, 0.4 + 0.6 * pul + burst * 0.6) + 0 * wave; }
      else a = i < nOn ? 0.32 : i === nOn ? 1 : 0.07;
      ctx.fillStyle = af >= 0 || i === nOn ? `rgba(255,226,160,${a})` : `rgba(239,232,216,${a})`;
      ctx.fillRect(x + cw * 0.15, y + chh * 0.15, cw * 0.7, chh * 0.7);
    }
    ctx.restore();
  };
  X.SELF.nxg5_cores = 0.01;

  // ---------------------------------------------------------------- 빛의 계단 (한 칸 = 10배): 그려지고, climb 에 빛 점이 바닥에서 꼭대기까지 오름
  // it: n(칸 수, 소수 가능) · sw sh · draw · climb · dur
  D.nxg5_stair = (ctx, it, k, age, info) => {
    const n = it.n || 7.72, sw = it.sw || 140, sh = it.sh || 80, full = Math.floor(n), fr = n - full, t = info ? info.t : age;
    const P = [[-sw * 0.6, 0], [sw, 0]]; let x = sw, y = 0; const risers = [];
    for (let i = 0; i < full; i++) { risers.push([x, y]); y -= sh; P.push([x, y]); x += sw; P.push([x, y]); }
    if (fr > 0.01) { risers.push([x, y]); y -= sh * fr; P.push([x, y]); x += sw * 1.3; P.push([x, y]); }
    const ud = E.inOutSine(seg(age, 0, it.draw || 1.6)), tc = tt(info, it.climb, 2), uc = E.inOutSine(seg(age, tc, tc + (it.dur || 2.2)));
    ctx.save();
    if (ud > 0) {                                                        // 계단 아래 옅은 빛
      ctx.save(); ctx.globalAlpha *= 0.09 * ud; ctx.fillStyle = GOLD; poly(ctx, [...P, [x, 0]], true); ctx.fill(); ctx.restore();
    }
    chalk(ctx, GOLD, 4, 16, 'rgba(255,214,140,0.8)'); part(ctx, P, ud);
    ctx.shadowBlur = 0;
    const L = plen(P);
    if (uc > 0) {
      const [hx, hy] = ptAt(P, L * uc);
      risers.forEach(([rx, ry2], i) => {                                  // 지나간 칸마다 번쩍
        const [, cy] = ptAt(P, L * uc); if (cy > ry2 - sh * 0.5) return;
        const passT = tc + (it.dur || 2.2) * ((i + 0.5) / (full + 1.3)), fl = Math.exp(-Math.max(0, age - passT) * 3);
        glow(ctx, rx, ry2 - sh / 2, 50, '255,226,160', 0.6 * fl + 0.12);
      });
      if (uc < 1) head(ctx, hx, hy, 40);
      else { glow(ctx, hx, hy, 150 + 14 * Math.sin(t * 2.6), '255,214,140', 0.55); glow(ctx, hx, hy, 18, '255,250,235', 1); }
    }
    ctx.restore();
  };
  X.SELF.nxg5_stair = 0.01;

  // ---------------------------------------------------------------- 반원 눈금판: zones 칸 글 · needle [[cue|초, 0~1]…] · hot 칸이 ignite 에 붉게 타오름 (speed: 칸 대신 속도계 눈금)
  // it: r · zones · hot · ignite · needle · v0 · nd(바늘 움직이는 초)
  D.nxg5_dial = (ctx, it, k, age, info) => {
    const R = it.r || 360, Z = it.zones || ['낮음', '중간', '높음', '임계'], nz = Z.length, t = info ? info.t : age, d = E.inOutSine(seg(age, 0, it.draw || 1.0));
    let v = it.v0 || 0; (it.needle || []).forEach(([c, val]) => { const tc = tt(info, c, 0), e = E.inOutCubic(seg(age, tc, tc + (it.nd || 1.2))); if (age >= tc) v = M.lerp(v, val, e); });
    const hot = it.hot == null ? nz - 1 : it.hot, ti = tt(info, it.ignite, 1e9), ig = seg(age, ti, ti + 0.5), inHot = v >= hot / nz;
    const ang = Math.PI + v * Math.PI + (ig > 0 && inHot ? Math.sin(t * 38) * 0.012 : 0), pul = 0.6 + 0.4 * Math.sin(t * 5);
    ctx.save();
    if (ig > 0) glow(ctx, 0, -R * 0.3, R * 1.5, '208,101,91', 0.16 * ig * pul);
    for (let i = 0; i < nz; i++) {
      const s0 = Math.PI + (i / nz) * Math.PI + 0.03, s1 = Math.PI + ((i + 1) / nz) * Math.PI - 0.03, sh = Math.min(s1, M.lerp(Math.PI, 2 * Math.PI, d));
      if (sh <= s0) continue;
      const isHot = i === hot && ig > 0, passed = v * nz > i + 0.02;
      ctx.lineCap = 'butt'; ctx.lineWidth = it.thick || 30; ctx.shadowBlur = isHot ? 26 * pul : 0; ctx.shadowColor = 'rgba(208,101,91,0.9)';
      ctx.strokeStyle = isHot ? `rgba(208,101,91,${0.6 + 0.4 * pul})` : passed ? 'rgba(239,232,216,0.62)' : 'rgba(239,232,216,0.2)';
      ctx.beginPath(); ctx.arc(0, 0, R, s0, sh); ctx.stroke();
      if (Z[i] && d > (i + 0.6) / nz) {
        const am = (s0 + s1) / 2, lx = Math.cos(am) * (R + 70), ly = Math.sin(am) * (R + 70) + 14;
        ctx.shadowBlur = 0; X.text(ctx, Z[i], lx, ly, { font: 'hand', size: it.ls || 46, color: isHot ? RED : passed ? LIGHT : '#a7a296' });
      }
    }
    ctx.shadowBlur = 0; chalk(ctx, 'rgba(239,232,216,0.5)', 2, 0);
    for (let i = 0; i <= 40; i++) { if (i / 40 > d) break; const a = Math.PI + (i / 40) * Math.PI, r0 = R - 34, r1 = R - (i % 5 ? 46 : 60); ctx.beginPath(); ctx.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); ctx.lineTo(Math.cos(a) * r1, Math.sin(a) * r1); ctx.stroke(); }
    if (d > 0.5) {
      const na = fin(age - 0.5, 0.5), nl = R * 0.84;
      ctx.globalAlpha *= na; chalk(ctx, IVORY, 6, 12);
      ctx.beginPath(); ctx.moveTo(-Math.cos(ang) * 30, -Math.sin(ang) * 30); ctx.lineTo(Math.cos(ang) * nl, Math.sin(ang) * nl); ctx.stroke();
      ctx.strokeStyle = RED; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(Math.cos(ang) * nl * 0.78, Math.sin(ang) * nl * 0.78); ctx.lineTo(Math.cos(ang) * nl, Math.sin(ang) * nl); ctx.stroke();
      ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(20,22,28,1)'; ctx.beginPath(); ctx.arc(0, 0, 22, 0, TAU); ctx.fill(); chalk(ctx, IVORY, 3, 0); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.nxg5_dial = 0.01;

  // ---------------------------------------------------------------- 분필 산: 능선이 그려지고 깃발이 꽂히고, 점선 길이 오르고, fog 에 꼭대기가 안개에 묻힘
  // it: ridge [[x,y]…] · draw(초, 0 = 이미 그려짐) · flags [[x, y, cue|초, 'gold'|'red'|'ivory', 깃대 높이]] · lit [[번호, cue|초]] · path [[x,y]…] · pathT · pdur · fog · fogAt [x,y] · fogR
  D.nxg5_peak = (ctx, it, k, age, info) => {
    const RG = it.ridge || [[-500, 300], [0, -300], [500, 300]], t = info ? info.t : age, ud = it.draw === 0 ? 1 : E.inOutSine(seg(age, 0, it.draw || 1.6));
    const base = Math.max(...RG.map((p) => p[1])) + 60;
    ctx.save();
    if (ud > 0) {                                                        // 산 몸 (어두운 채움 + 빗금)
      ctx.save(); ctx.globalAlpha *= ud; poly(ctx, [...RG, [RG[RG.length - 1][0], base], [RG[0][0], base]], true); ctx.fillStyle = 'rgba(12,13,17,0.72)'; ctx.fill(); ctx.clip();
      chalk(ctx, 'rgba(239,232,216,0.12)', 2, 0);
      for (let x = RG[0][0] - 400; x < RG[RG.length - 1][0]; x += 26) { ctx.beginPath(); ctx.moveTo(x, base); ctx.lineTo(x + 400, base - 560); ctx.stroke(); }
      ctx.restore();
    }
    chalk(ctx, IVORY, 4.5, 12); part(ctx, RG, ud);
    if (it.path && it.path.length > 1) {                                // 오르는 점선 길
      const tp = tt(info, it.pathT, 1e9), up = E.inOutSine(seg(age, tp, tp + (it.pdur || 2.4)));
      if (up > 0) {
        ctx.save(); ctx.setLineDash([16, 12]); chalk(ctx, 'rgba(10,11,14,0.7)', 11, 0); part(ctx, it.path, up);
        chalk(ctx, GOLD, 5, 14, 'rgba(232,199,90,0.8)'); part(ctx, it.path, up); ctx.restore();
        if (up < 1) { const [hx, hy] = ptAt(it.path, plen(it.path) * up); head(ctx, hx, hy, 40); }
      }
    }
    (it.flags || []).forEach(([fx, fy, fc, colN, fh], i) => {            // 깃발이 꽂힘 (흔들림)
      const tf = tt(info, fc, 0.5), f = E.outCubic(seg(age, tf, tf + 0.6)); if (f <= 0) return;
      const ph = fh || 120, top = fy - ph * f, wave = Math.sin(t * 4 + i) * 8;
      const lt = (it.lit || []).find((l) => l[0] === i), tl = lt ? tt(info, lt[1], 1e9) : 1e9, li = seg(age, tl, tl + 0.6);
      if (li > 0) glow(ctx, fx, top + 30, 170 + 12 * Math.sin(t * 3), '255,214,140', 0.6 * li);
      const col = colN === 'red' ? '208,101,91' : colN === 'gold' || li > 0 ? '232,199,90' : '239,232,216';
      chalk(ctx, IVORY, 4, 8); ctx.beginPath(); ctx.moveTo(fx, fy); ctx.lineTo(fx, top); ctx.stroke();
      ctx.shadowBlur = 12; ctx.shadowColor = `rgba(${col},0.8)`; ctx.fillStyle = `rgba(${col},${0.85 * f})`;
      ctx.beginPath(); ctx.moveTo(fx, top); ctx.quadraticCurveTo(fx + 40, top + 6 + wave * 0.5, fx + 78, top + 20 + wave); ctx.quadraticCurveTo(fx + 40, top + 30 + wave * 0.5, fx, top + 44); ctx.closePath(); ctx.fill();
      ctx.shadowBlur = 0;
    });
    const tg = tt(info, it.fog, 1e9), fg = E.inOutSine(seg(age, tg, tg + (it.fdur || 1.8)));
    if (fg > 0) {                                                        // 안개가 꼭대기를 덮음
      const [fx, fy] = it.fogAt || [0, -300], FR = it.fogR || 300, r = M.rng(it.seed || 71);
      for (let i = 0; i < 22; i++) {
        const x0 = (r() - 0.5) * FR * 2.4, y0 = (r() - 0.5) * FR * 0.9, rad = FR * (0.35 + r() * 0.45), sp = 10 + r() * 22;
        const x = fx + ((((x0 + t * sp + FR * 1.6) % (FR * 3.2)) + FR * 3.2) % (FR * 3.2)) - FR * 1.6;
        glow(ctx, x, fy + y0, rad, '196,202,212', 0.3 * fg);
      }
    }
    ctx.restore();
  };
  X.SELF.nxg5_peak = 0.01;

  // ---------------------------------------------------------------- 하루 원판: total 만큼 원판이 차례로 참 (해시계처럼 둘레 24칸)
  // it: n · total · at · dur · r · gap · gold
  D.nxg5_days = (ctx, it, k, age, info) => {
    const n = it.n || 4, R = it.r || 90, gap = it.gap || 220, total = it.total || 1, ta = tt(info, it.at, 0.5), du = it.dur || 2.0, t = info ? info.t : age;
    const v = total * E.inOutSine(seg(age, ta, ta + du)), col = it.gold ? '232,199,90' : '239,232,216';
    ctx.save();
    for (let i = 0; i < n; i++) {
      const cx = (i - (n - 1) / 2) * gap, ap = E.outCubic(seg(age, i * 0.12, i * 0.12 + 0.6)); if (ap <= 0) continue;
      const f = Math.max(0, Math.min(1, v - i));
      ctx.save(); ctx.globalAlpha *= ap; ctx.translate(cx, 0);
      if (f >= 1) glow(ctx, 0, 0, R * 1.9, col, 0.22);
      ctx.fillStyle = 'rgba(12,14,19,0.9)'; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
      if (f > 0) { ctx.fillStyle = `rgba(${col},0.55)`; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R * 0.9, -Math.PI / 2, -Math.PI / 2 + TAU * f); ctx.closePath(); ctx.fill(); }
      chalk(ctx, `rgba(${col},0.95)`, 3.5, 10); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke();
      ctx.lineWidth = 2; ctx.shadowBlur = 0;
      for (let j = 0; j < 24; j++) { const a = (j / 24) * TAU; ctx.strokeStyle = `rgba(239,232,216,${j % 6 ? 0.3 : 0.7})`; ctx.beginPath(); ctx.moveTo(Math.sin(a) * R * 0.9, -Math.cos(a) * R * 0.9); ctx.lineTo(Math.sin(a) * R * (j % 6 ? 1.0 : 1.08), -Math.cos(a) * R * (j % 6 ? 1.0 : 1.08)); ctx.stroke(); }
      if (f > 0 && f < 1) { const a = -Math.PI / 2 + TAU * f; chalk(ctx, '#fff3d6', 4, 10); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a) * R * 0.92, Math.sin(a) * R * 0.92); ctx.stroke(); }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg5_days = 0.01;

  // ---------------------------------------------------------------- 서리: 오른쪽 가장자리에서 얼음 결이 번져 오고, 금빛이 푸르게 식으며 눈이 내림
  // it: w h · at · dur · snow
  D.nxg5_frost = (ctx, it, k, age, info) => {
    const w = it.w || 1920, h = it.h || 880, ta = tt(info, it.at, 0.5), du = it.dur || 2.6, u = E.inOutSine(seg(age, ta, ta + du)), t = info ? info.t : age;
    if (u <= 0) return;
    const key = `fr${w},${h}`;
    const SG = cache[key] || (cache[key] = (() => {
      const r = M.rng(23), out = [];
      const grow = (x, y, a, len, dep) => {
        if (dep > 5 || len < 8) return;
        let cx = x, cy = y; const nseg = 3 + Math.floor(r() * 3);
        for (let i = 0; i < nseg; i++) {
          const nx = cx + Math.cos(a) * len / nseg, ny = cy + Math.sin(a) * len / nseg;
          out.push([cx, cy, nx, ny, w / 2 - Math.min(cx, nx), dep]);
          if (r() < 0.55) grow(nx, ny, a + (r() < 0.5 ? 1 : -1) * (0.5 + r() * 0.6), len * 0.55, dep + 1);
          cx = nx; cy = ny; a += (r() - 0.5) * 0.4;
        }
      };
      for (let i = 0; i < 16; i++) grow(w / 2, -h / 2 + r() * h, Math.PI + (r() - 0.5) * 1.2, 260 + r() * 260, 0);
      for (let i = 0; i < 8; i++) { const x0 = w / 2 - r() * w * 0.5; grow(x0, -h / 2, Math.PI / 2 + (r() - 0.5) * 1.0, 120 + r() * 140, 1); grow(x0, h / 2, -Math.PI / 2 + (r() - 0.5) * 1.0, 120 + r() * 140, 1); }
      return out;
    })());
    ctx.save();
    const g = ctx.createLinearGradient(w / 2, 0, w / 2 - w * 1.05 * u, 0); g.addColorStop(0, `rgba(80,130,180,${0.26 * u})`); g.addColorStop(1, 'rgba(80,130,180,0)');
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    const reach = u * w * 0.56; ctx.lineCap = 'round'; ctx.shadowBlur = 6; ctx.shadowColor = 'rgba(200,230,255,0.7)';
    SG.forEach(([x1, y1, x2, y2, xd, dep]) => {
      if (xd > reach) return; const f = Math.min(1, (reach - xd) / 80);
      ctx.strokeStyle = `rgba(214,232,246,${0.45 * f})`; ctx.lineWidth = Math.max(0.7, 2.0 - dep * 0.35);
      ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(M.lerp(x1, x2, f), M.lerp(y1, y2, f)); ctx.stroke();
    });
    ctx.shadowBlur = 0;
    if (it.snow !== false) {
      const r = M.rng(41);
      for (let i = 0; i < 110; i++) {
        const x0 = (r() - 0.5) * w, sp = 30 + r() * 50, ph = r() * h, sz = 1 + r() * 2.4, y = ((ph + t * sp) % h) - h / 2, x = x0 + Math.sin(t * 0.8 + i) * 18;
        ctx.fillStyle = `rgba(232,240,250,${0.7 * u * (0.4 + r() * 0.6)})`; ctx.beginPath(); ctx.arc(x, y, sz, 0, TAU); ctx.fill();
      }
    }
    ctx.restore();
  };
  X.SELF.nxg5_frost = 0.01;

  // ---------------------------------------------------------------- 평가 상자에서 빠져나간 에이전트: 유리 상자 속 빛 점 → brk 에 벽이 금 가고 빠져나와 길을 따라 → hit 에 다른 회사 서버를 뚫음
  // it: a [x,y] · as · b [x,y] · bs · path [[x,y]…] · brk(벽이 깨지는 cue) · hit
  D.nxg5_escape = (ctx, it, k, age, info) => {
    const [ax, ay] = it.a || [-460, 0], S = it.as || 280, [bx, by] = it.b || [460, 0], BS = it.bs || 300, t = info ? info.t : age, d = E.outCubic(seg(age, 0, 1.0));
    const to = tt(info, it.brk, 2), th = tt(info, it.hit, 4), tr = Math.max(0.8, th - to - 0.5);
    const exitP = [ax + S * 0.5, ay + S * 0.05], entP = [bx - BS * 0.36, by + 10];
    const path = it.path || [exitP, [M.lerp(exitP[0], entP[0], 0.35), ay - 120], [M.lerp(exitP[0], entP[0], 0.7), by + 110], entP];
    ctx.save(); ctx.globalAlpha *= d;
    const o = S * 0.28;                                                  // 유리 상자 (평가 중)
    ctx.fillStyle = 'rgba(127,179,200,0.07)'; ctx.fillRect(ax - S / 2, ay - S / 2, S, S);
    chalk(ctx, 'rgba(127,179,200,0.85)', 3, 12, 'rgba(127,179,200,0.6)');
    ctx.strokeRect(ax - S / 2 + o, ay - S / 2 - o, S, S); ctx.strokeRect(ax - S / 2, ay - S / 2, S, S);
    [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([sx, sy]) => { ctx.beginPath(); ctx.moveTo(ax + sx * S / 2, ay + sy * S / 2); ctx.lineTo(ax + sx * S / 2 + o, ay + sy * S / 2 - o); ctx.stroke(); });
    const ck = E.outCubic(seg(age, to - 0.1, to + 0.4));                 // 벽의 금
    if (ck > 0) { chalk(ctx, RED, 3.5, 12, 'rgba(208,101,91,0.8)'); part(ctx, [[ax + S / 2, ay - S * 0.32], [ax + S / 2 - 16, ay - S * 0.16], [ax + S / 2 + 8, ay], [ax + S / 2 - 12, ay + S * 0.16], [ax + S / 2 + 4, ay + S * 0.3]], ck); }
    // 서버 (다른 회사 시스템)
    const hb = seg(age, th, th + 0.3), al = age >= th ? 0.5 + 0.5 * Math.sin((age - th) * 9) : 0;
    if (hb > 0) glow(ctx, bx, by, BS * 1.4, '208,101,91', 0.35 * hb * (0.6 + 0.4 * al));
    const bw = BS * 0.72; ctx.fillStyle = 'rgba(14,16,21,0.95)'; ctx.fillRect(bx - bw / 2, by - BS / 2, bw, BS);
    chalk(ctx, hb > 0 ? RED : IVORY, 3.5, 12, hb > 0 ? 'rgba(208,101,91,0.8)' : 'rgba(240,226,196,0.35)'); ctx.strokeRect(bx - bw / 2, by - BS / 2, bw, BS);
    ctx.shadowBlur = 0; const R2 = M.rng(7);
    for (let i = 0; i < 9; i++) {
      const y = by - BS / 2 + 18 + i * ((BS - 36) / 9); ctx.strokeStyle = 'rgba(239,232,216,0.25)'; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(bx - bw / 2 + 10, y + 12); ctx.lineTo(bx + bw / 2 - 10, y + 12); ctx.stroke();
      const on = 0.4 + 0.6 * Math.max(0, Math.sin(t * (1.4 + R2() * 2) + R2() * 6));
      ctx.fillStyle = hb > 0 ? `rgba(208,101,91,${0.6 + 0.4 * al})` : `rgba(127,179,200,${0.7 * on})`; ctx.fillRect(bx + bw / 2 - 26, y + 3, 8, 4);
      ctx.fillStyle = `rgba(239,232,216,${0.35 * on})`; ctx.fillRect(bx - bw / 2 + 14, y + 3, 30 + R2() * 40, 3);
    }
    if (hb > 0) {                                                        // 뚫린 자리의 금 + 경보 고리
      chalk(ctx, RED, 3, 10, 'rgba(208,101,91,0.8)'); const cx0 = bx - bw / 2;
      part(ctx, [[cx0, by + 10], [cx0 + 26, by - 14], [cx0 + 44, by + 4], [cx0 + 70, by - 30]], hb); part(ctx, [[cx0, by + 10], [cx0 + 30, by + 34], [cx0 + 58, by + 26]], hb);
      for (let j = 0; j < 3; j++) { const ph = ((age - th) * 0.7 + j / 3) % 1; ctx.strokeStyle = `rgba(208,101,91,${0.6 * (1 - ph)})`; ctx.lineWidth = 3; ctx.shadowBlur = 0; ctx.beginPath(); ctx.arc(bx, by, BS * 0.55 + ph * BS * 0.8, 0, TAU); ctx.stroke(); }
    }
    // 에이전트 빛 점
    let px, py, red = false;
    if (age < to) { px = ax + S * 0.3 * Math.sin(t * 2.3); py = ay + S * 0.3 * Math.sin(t * 1.7 + 1); }
    else if (age < to + 0.5) { const e = E.inOutSine(seg(age, to, to + 0.5)); const sx = ax + S * 0.3 * Math.sin(to * 2.3 + (t - age)), sy = ay + S * 0.3 * Math.sin(to * 1.7 + 1 + (t - age)); px = M.lerp(sx, exitP[0], e); py = M.lerp(sy, exitP[1], e); red = true; }
    else {
      const e = E.inOutSine(seg(age, to + 0.5, to + 0.5 + tr)); red = true;
      ctx.save(); ctx.setLineDash([12, 10]); chalk(ctx, 'rgba(208,101,91,0.85)', 3.5, 8, 'rgba(208,101,91,0.7)'); part(ctx, path, e); ctx.restore();
      [px, py] = ptAt(path, plen(path) * e);
      if (e >= 1) { px = entP[0] + 40 + Math.sin(t * 6) * 6; py = entP[1] + Math.cos(t * 5) * 6; }
    }
    glow(ctx, px, py, 46, red ? '255,140,120' : '255,236,190', 0.85); ctx.fillStyle = red ? '#ffd2c8' : '#fff3d6'; ctx.beginPath(); ctx.arc(px, py, 9, 0, TAU); ctx.fill();
    ctx.restore();
  };
  X.SELF.nxg5_escape = 0.01;

  // ---------------------------------------------------------------- 출발 안내판: 글자 칸이 촤라락 넘어가 자리 잡음 · set 에 한 칸 묶음이 새 글로 다시 넘어감
  // it: cols [칸 수…] · rows [[[글…], cue|초, 색]] · set [[줄, 열, 새 글, cue|초, 색]] · cw ch
  const GLY = 'ABCDEFGHJKLMNOPRSTUVWXYZ0123456789가나다라마바사아자차카타파하월출시정';
  D.nxg5_flap = (ctx, it, k, age, info) => {
    const cw = it.cw || 62, ch = it.ch || 92, gp = 6, cg = 34, cols = it.cols || [3, 12, 2], rows = it.rows || [], RH = ch + 30;
    const W = cols.reduce((a, n) => a + n * (cw + gp), 0) - gp + cg * (cols.length - 1), H = rows.length * RH - 30, d = E.outCubic(seg(age, 0, 0.7));
    ctx.save(); ctx.globalAlpha *= d;
    ctx.fillStyle = 'rgba(8,9,12,0.92)'; ctx.beginPath(); ctx.roundRect(-W / 2 - 34, -H / 2 - 34, W + 68, H + 68, 18); ctx.fill();
    chalk(ctx, 'rgba(239,232,216,0.45)', 2.5, 0); ctx.stroke();
    rows.forEach(([texts, rc, rcol], r) => {
      const tr = tt(info, rc, 0), y = -H / 2 + r * RH; let x = -W / 2, idx = 0;
      cols.forEach((nc, c) => {
        const st = (it.set || []).filter((s) => s[0] === r && s[1] === c && age >= tt(info, s[3], 1e9)).pop();
        const txt = st ? st[2] : (texts[c] || ''), col = st ? (st[4] || RED) : (rcol || LIGHT), t0 = st ? tt(info, st[3], 0) : tr, chars = Array.from(txt);
        for (let j = 0; j < nc; j++, idx++) {
          const cx = x + j * (cw + gp), cs = t0 + j * 0.05 + (st ? 0 : c * 0.12), fa = age - cs, ch0 = chars[j] || ' ';
          ctx.fillStyle = '#17191f'; ctx.beginPath(); ctx.roundRect(cx, y, cw, ch, 7); ctx.fill();
          ctx.fillStyle = 'rgba(255,255,255,0.035)'; ctx.fillRect(cx, y, cw, ch / 2);
          if (fa >= 0) {
            const flipping = fa < 0.5, g = flipping ? GLY[Math.floor((fa * 22 + j * 3 + r * 7) % GLY.length)] : ch0;
            const sq = flipping ? Math.abs(Math.cos(fa * 22 * Math.PI)) : 1;
            if (g !== ' ') { ctx.save(); ctx.translate(cx + cw / 2, y + ch / 2); ctx.scale(1, 0.25 + 0.75 * sq); X.text(ctx, g, 0, ch * 0.22, { font: 'sans', size: ch * 0.6, color: flipping ? '#cfc9bb' : col, weight: 800 }); ctx.restore(); }
          }
          ctx.fillStyle = 'rgba(0,0,0,0.75)'; ctx.fillRect(cx, y + ch / 2 - 1.5, cw, 3);
          if (st && age - tt(info, st[3], 0) > 0.6) { const bl = 0.5 + 0.5 * Math.sin((age - tt(info, st[3], 0)) * 6); ctx.strokeStyle = `rgba(208,101,91,${0.4 + 0.5 * bl})`; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.roundRect(cx - 2, y - 2, cw + 4, ch + 4, 8); ctx.stroke(); }
        }
        x += nc * (cw + gp) - gp + cg;
      });
    });
    ctx.restore();
  };
  X.SELF.nxg5_flap = 0.01;

  // ---------------------------------------------------------------- 기준 막대에 못 미친 빛기둥 + 길어지는 그림자 (속이는 행동이 늘었다)
  // it: h(기둥이 닿는 높이) · bars [y…](상대, 위 = 음수) · barT [cue|초…] · rise · fail · ghost · gx(전작 기둥 x) · lie · L0 L1(그림자 길이)
  D.nxg5_shadow = (ctx, it, k, age, info) => {
    const H = it.h || 360, bars = it.bars || [-470, -420], cw = it.cw || 84, t = info ? info.t : age;
    const tr = tt(info, it.rise, 0.3), tf = tt(info, it.fail, 1.8), tg = tt(info, it.ghost, 1e9), tl = tt(info, it.lie, 1e9), gx = it.gx == null ? -330 : it.gx;
    ctx.save();
    const ug = E.inOutSine(seg(age, 0, 0.9)); chalk(ctx, IVORY, 3.5, 8); part(ctx, [[-760, 0], [1000, 0]], ug);   // 땅
    const lamp = fin(age - 0.2, 0.8); if (lamp > 0) { glow(ctx, -620, -600, 120, '255,236,190', 0.55 * lamp); glow(ctx, -620, -600, 20, '255,250,235', lamp); }
    const SH = (x0, len) => [[x0 - cw / 2, 2], [x0 + cw / 2, 2], [x0 + cw / 2 + len, 62], [x0 - cw / 2 + len * 0.8, 72]];
    const shadow = (x0, len, a, col) => {
      const g = ctx.createLinearGradient(x0, 0, x0 + cw / 2 + len, 0); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},${a * 0.25})`);
      ctx.fillStyle = g; poly(ctx, SH(x0, len), true); ctx.fill();
    };
    const gp = E.outCubic(seg(age, tg, tg + 0.7));                      // 전작 (점선 기둥 + 짧은 그림자)
    if (gp > 0) {
      ctx.save(); ctx.globalAlpha *= gp; shadow(gx, it.L0 || H * 0.62, 0.75, '4,6,10');
      ctx.setLineDash([10, 8]); chalk(ctx, 'rgba(239,232,216,0.7)', 3, 0); ctx.strokeRect(gx - cw / 2, -H * 0.97, cw, H * 0.97); ctx.restore();
    }
    const ul = E.inOutCubic(seg(age, tl, tl + 1.8)), Ls = M.lerp(it.L0 || H * 0.66, it.L1 || H * 2.6, ul);
    const hh = H * E.outCubic(seg(age, tr, tf)), sh = age > tf ? Math.exp(-(age - tf) * 3) * Math.sin((age - tf) * 30) * 6 : 0;
    if (hh > 2) shadow(0, Ls * (hh / H), 0.85, ul > 0 ? '34,6,8' : '4,6,10');
    if (ul > 0) {                                                        // 늘어난 그림자: 붉은 테두리 + 빗금
      const P = SH(0, Ls); ctx.save(); poly(ctx, P, true); ctx.clip(); chalk(ctx, `rgba(208,101,91,${0.35 * ul})`, 2, 0);
      for (let x = -cw; x < Ls + cw; x += 18) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x + 40, 80); ctx.stroke(); }
      ctx.restore(); chalk(ctx, `rgba(208,101,91,${0.9 * ul})`, 3.5, 10, 'rgba(208,101,91,0.7)'); poly(ctx, P, true); ctx.stroke();
    }
    bars.forEach((by, i) => {                                            // 기준 막대 (금빛 점선)
      const tb = tt(info, (it.barT || [])[i], 0.3 + i * 0.4), ub = E.outCubic(seg(age, tb, tb + 0.6)); if (ub <= 0) return;
      ctx.save(); ctx.setLineDash([16, 10]); chalk(ctx, GOLD, 5, 12, 'rgba(255,214,140,0.8)'); part(ctx, [[-230, by], [230, by]], ub); ctx.restore();
      chalk(ctx, GOLD, 4, 8); [-230, 230].forEach((xx) => { ctx.beginPath(); ctx.moveTo(xx, by - 18); ctx.lineTo(xx, by + 18); ctx.stroke(); });
    });
    if (hh > 2) {                                                        // 빛기둥
      const g = ctx.createLinearGradient(0, -hh, 0, 0); g.addColorStop(0, 'rgba(255,240,205,0.95)'); g.addColorStop(1, 'rgba(232,199,90,0.7)');
      glow(ctx, 0, -hh, 90, '255,226,160', 0.4); ctx.fillStyle = g; ctx.shadowBlur = 22; ctx.shadowColor = 'rgba(255,214,140,0.8)'; ctx.fillRect(-cw / 2, -hh + sh, cw, hh - sh); ctx.shadowBlur = 0;
    }
    if (age > tf) {                                                      // 못 미친 틈 (붉은 점선)
      const f = seg(age, tf, tf + 0.5); ctx.save(); ctx.setLineDash([6, 7]); chalk(ctx, `rgba(208,101,91,${f})`, 3, 6, 'rgba(208,101,91,0.6)');
      ctx.beginPath(); ctx.moveTo(0, -hh - 10); ctx.lineTo(0, Math.max(...bars) + 14); ctx.stroke(); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg5_shadow = 0.01;

  // ---------------------------------------------------------------- 정렬: 제멋대로 도는 화살 무리가 at 에 목표 쪽으로 줄 맞춰 흐름 (rails 에 양쪽 규칙 선)
  // it: n · cx · spread · goal [x,y] · goalT · rails · at · dur
  D.nxg5_align = (ctx, it, k, age, info) => {
    const n = it.n || 110, t = info ? info.t : age, ta = tt(info, it.at, 2), du = it.dur || 3, u = seg(age, ta, ta + du), cx = it.cx == null ? -320 : it.cx, sp = it.spread || 240;
    const [gx, gy] = it.goal || [620, 0], tgo = tt(info, it.goalT, 1), trl = tt(info, it.rails, 1.5), rl = E.outCubic(seg(age, trl, trl + 1.0)), a0 = fin(age, 0.6);
    const x0 = cx - 60, W0 = 170, W1 = 46;
    ctx.save(); ctx.globalAlpha *= a0;
    const go = E.outCubic(seg(age, tgo, tgo + 0.7));
    if (go > 0) { glow(ctx, gx, gy, 160, '255,214,140', 0.5 * go); ctx.save(); ctx.translate(gx, gy); ctx.rotate(t * 0.5); ctx.fillStyle = `rgba(255,244,214,${go})`;
      ctx.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 12 : 34, a = (i / 10) * TAU; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); } ctx.closePath(); ctx.fill(); ctx.restore(); }
    if (rl > 0) { chalk(ctx, GOLD, 4, 12, 'rgba(255,214,140,0.7)'); part(ctx, [[x0, gy - W0], [gx - 60, gy - W1]], rl); part(ctx, [[x0, gy + W0], [gx - 60, gy + W1]], rl); }
    const r = M.rng(it.seed || 17);
    for (let i = 0; i < n; i++) {
      const px0 = cx + (r() + r() + r() - 1.5) * sp * 0.9, py0 = gy + (r() + r() + r() - 1.5) * sp * 0.75, ph = r() * TAU, w1 = 0.6 + r(), w2 = 0.5 + r(), h0 = r() * TAU, lane = r() * 2 - 1, off = r();
      const chx = px0 + Math.sin(t * w1 + ph) * 46, chy = py0 + Math.cos(t * w2 + ph) * 40, chh = h0 + t * (w1 - 1.1) * 1.6;
      const s = (off + t * 0.12) % 1, alx = M.lerp(x0 + 30, gx - 70, s), aly = gy + lane * M.lerp(W0 - 26, W1 - 14, s);
      const ui = E.inOutSine(Math.max(0, Math.min(1, u * 1.35 - (i / n) * 0.35))), x = M.lerp(chx, alx, ui), y = M.lerp(chy, aly, ui);
      const ah = Math.atan2(gy - aly, gx - alx), hd = chh + (((ah - chh) % TAU + 3 * Math.PI) % TAU - Math.PI) * ui;
      const fade = ui > 0.5 ? Math.min(1, Math.sin(s * Math.PI) * 3) : 1;
      ctx.save(); ctx.translate(x, y); ctx.rotate(hd); ctx.globalAlpha *= fade;
      ctx.strokeStyle = ui > 0.5 ? `rgba(255,226,160,${0.6 + 0.4 * ui})` : 'rgba(239,232,216,0.75)'; ctx.lineWidth = 2.6; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.beginPath(); ctx.moveTo(-12, -8); ctx.lineTo(6, 0); ctx.lineTo(-12, 8); ctx.stroke(); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg5_align = 0.01;

  // ---------------------------------------------------------------- 유리처럼 금이 감: at 에 한 점에서 갈라짐이 퍼짐 (실사 위)
  // it: at · len · dur · seed
  D.nxg5_crack = (ctx, it, k, age, info) => {
    const ta = tt(info, it.at, 0.5), du = it.dur || 0.6, u = E.outCubic(seg(age, ta, ta + du)), Lm = it.len || 700; if (u <= 0) return;
    const key = `ck${it.seed || 3},${Lm}`;
    const CK = cache[key] || (cache[key] = (() => {
      const r = M.rng(it.seed || 3), rays = [], rings = [];
      const nr = 12;
      for (let i = 0; i < nr; i++) {
        const a = (i / nr) * TAU + (r() - 0.5) * 0.35, L = Lm * (0.45 + r() * 0.55), pts = [[0, 0]]; let aa = a;
        for (let j = 1; j <= 8; j++) { aa += (r() - 0.5) * 0.3; const d = (L * j) / 8; pts.push([Math.cos(aa) * d + (r() - 0.5) * 8, Math.sin(aa) * d + (r() - 0.5) * 8]); }
        rays.push(pts);
      }
      [0.12, 0.26, 0.45].forEach((f) => { const ring = []; rays.forEach((p) => { const q = p[Math.max(1, Math.round(f * 8 * Lm / plen(p)))] || p[p.length - 1]; ring.push([q[0] + (r() - 0.5) * 10, q[1] + (r() - 0.5) * 10]); }); ring.push(ring[0]); rings.push([f, ring]); });
      return { rays, rings };
    })());
    const ag = age - ta;
    ctx.save();
    glow(ctx, 0, 0, 160, '255,255,255', 0.7 * Math.exp(-ag * 4));
    const draw = (col, w) => {
      ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      CK.rays.forEach((p) => part(ctx, p, u));
      CK.rings.forEach(([f, ring]) => { const ur = seg(u, f, f + 0.35); if (ur > 0) part(ctx, ring, ur); });
    };
    draw('rgba(0,0,0,0.5)', 4.5); ctx.shadowBlur = 6; ctx.shadowColor = 'rgba(255,255,255,0.8)'; draw('rgba(240,246,252,0.88)', 1.6);
    ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(255,255,255,0.07)';
    CK.rays.forEach((p, i) => { if (i % 3) return; const q = CK.rays[(i + 1) % CK.rays.length]; poly(ctx, [[0, 0], p[2], q[2]], true); ctx.fill(); });
    ctx.restore();
  };
  X.SELF.nxg5_crack = 0.01;

  // ---------------------------------------------------------------- 증인석: 분필 탁자 · 빈 의자 · 이름표 · 위에서 비추는 조명 (at 에 조명이 깜빡)
  // it: name · at · draw
  D.nxg5_chair = (ctx, it, k, age, info) => {
    const d = E.inOutSine(seg(age, 0, it.draw || 1.4)), t = info ? info.t : age, tf = tt(info, it.at, 1.5), fa = age - tf;
    const fl = fa > 0 && fa < 1.2 ? 1 - 0.55 * Math.sin(Math.PI * fa / 1.2) : 1;   // 조명이 한 번 천천히 어두워졌다 돌아옴 (번쩍임 금지, 2026-11-11)
    ctx.save();
    const sp = fin(age, 1.0) * fl;                                      // 조명 원뿔 + 바닥 빛
    const g = ctx.createLinearGradient(0, -560, 0, 140); g.addColorStop(0, `rgba(255,236,190,${0.02 * sp})`); g.addColorStop(1, `rgba(255,236,190,${0.16 * sp})`);
    ctx.fillStyle = g; poly(ctx, [[-40, -560], [40, -560], [300, 140], [-300, 140]], true); ctx.fill();
    glow(ctx, 0, -120, 330, '255,236,190', 0.14 * sp);
    chalk(ctx, IVORY, 4, 10);                                           // 의자 (등받이 · 앉는 판 · 다리)
    ctx.fillStyle = 'rgba(20,22,28,0.85)'; ctx.beginPath(); ctx.roundRect(-125, -320, 250, 290, 46); ctx.fill();
    part(ctx, [[-125, -30], [-125, -274], [-112, -306], [-80, -320], [80, -320], [112, -306], [125, -274], [125, -30]], d);   // 높은 가죽 등받이
    part(ctx, [[-125, -70], [-168, -70], [-168, -30]], d); part(ctx, [[125, -70], [168, -70], [168, -30]], d);                // 팔걸이
    chalk(ctx, 'rgba(239,232,216,0.32)', 2, 0);
    for (let r = 0; r < 3; r++) for (let q = 0; q < 3; q++) { const x = -60 + q * 60, y = -250 + r * 70; if (d > 0.5) { ctx.beginPath(); ctx.arc(x, y, 4, 0, TAU); ctx.stroke(); } }   // 단추
    part(ctx, [[-125, -160], [125, -160]], d * 0.6);
    ctx.fillStyle = 'rgba(14,15,19,0.96)'; ctx.fillRect(-560, 40, 1120, 190);   // 탁자 (의자 아랫부분을 가림)
    chalk(ctx, IVORY, 4, 10); part(ctx, [[-560, 40], [560, 40]], d); part(ctx, [[-560, 40], [-560, 230]], d); part(ctx, [[560, 40], [560, 230]], d);
    chalk(ctx, 'rgba(239,232,216,0.22)', 2, 0); for (let i = 0; i < 5; i++) part(ctx, [[-540, 80 + i * 34], [540, 80 + i * 34]], d);
    chalk(ctx, IVORY, 3, 6); part(ctx, [[150, 40], [150, -40], [125, -90]], d);   // 마이크
    if (d > 0.8) { ctx.beginPath(); ctx.ellipse(118, -100, 14, 20, -0.5, 0, TAU); ctx.stroke(); }
    const np = E.outCubic(seg(age, 0.9, 1.4));                           // 이름표
    if (np > 0) {
      ctx.save(); ctx.globalAlpha *= np; ctx.fillStyle = 'rgba(236,230,216,0.95)'; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(0,0,0,0.8)';
      ctx.beginPath(); ctx.moveTo(-170, 34); ctx.lineTo(170, 34); ctx.lineTo(156, -36); ctx.lineTo(-156, -36); ctx.closePath(); ctx.fill(); ctx.shadowBlur = 0;
      X.text(ctx, it.name || '', 0, 14, { font: 'serif', size: 44, color: '#1b1b1d', weight: 800 }); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg5_chair = 0.01;

  // ---------------------------------------------------------------- 안개 띠 (천천히 옆으로 흐름)
  // it: w h · at · a · speed · color
  D.nxg5_fog = (ctx, it, k, age, info) => {
    const w = it.w || 1600, h = it.h || 300, ta = tt(info, it.at, 0), a = (it.a || 0.8) * E.inOutSine(seg(age, ta, ta + (it.fin || 1.6))), t = info ? info.t : age, n = it.n || 28;
    if (a <= 0) return;
    const r = M.rng(it.seed || 77);
    for (let i = 0; i < n; i++) {
      const x0 = (r() - 0.5) * w, y0 = (r() - 0.5) * h, rad = h * (0.4 + r() * 0.55), sp = (it.speed || 16) * (0.5 + r());
      const x = ((((x0 + t * sp + w / 2) % w) + w) % w) - w / 2;
      glow(ctx, x, y0, rad, it.color || '205,208,214', 0.24 * a);
    }
  };
  X.SELF.nxg5_fog = 0.01;

  // ---------------------------------------------------------------- 지평선 위 거대한 탑(칩 판을 쌓음) 뒤로 해가 짐 · branch 에 탑 발치에서 다른 길이 갈라져 나감
  // it: w · h1 h2 · rise rise2 · set · branch · hw(지평선 반폭) · sunX
  D.nxg5_monolith = (ctx, it, k, age, info) => {
    const w = it.w || 230, t = info ? info.t : age, tr = tt(info, it.rise, 0.5), tr2 = tt(info, it.rise2, 1e9), ts = tt(info, it.set, 1e9), tb = tt(info, it.branch, 1e9), hw = it.hw || 760;
    const H = (it.h1 || 300) * E.outCubic(seg(age, tr, tr + 1.2)) + ((it.h2 || 520) - (it.h1 || 300)) * E.outCubic(seg(age, tr2, tr2 + 1.2));
    const us = E.inOutSine(seg(age, ts, ts + 2.4)), sx = it.sunX == null ? 150 : it.sunX, sy = M.lerp(-(it.sunY || 360), 170, us), a0 = fin(age, 0.8);
    ctx.save(); ctx.globalAlpha *= a0;
    glow(ctx, sx, Math.min(sy, 40), 620, '255,170,90', 0.3 * (1 - us * 0.85));     // 노을
    ctx.save(); ctx.beginPath(); ctx.rect(-hw - 400, -1200, hw * 2 + 800, 1200); ctx.clip();
    glow(ctx, sx, sy, 210, '255,214,140', 0.7 * (1 - us * 0.3)); ctx.fillStyle = `rgba(255,226,170,${0.95 - us * 0.3})`; ctx.beginPath(); ctx.arc(sx, sy, 92, 0, TAU); ctx.fill();
    ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.rect(-hw - 300, 0, hw * 2 + 600, 400); ctx.clip(); ctx.scale(1, 0.32);   // 땅: 가장자리가 부드럽게 녹는 어둠
    const gg = ctx.createRadialGradient(0, 0, 0, 0, 0, hw * 1.1); gg.addColorStop(0, 'rgba(10,11,14,0.96)'); gg.addColorStop(0.7, 'rgba(10,11,14,0.75)'); gg.addColorStop(1, 'rgba(10,11,14,0)');
    ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(0, 0, hw * 1.1, 0, TAU); ctx.fill(); ctx.restore();
    const hl = ctx.createLinearGradient(-hw, 0, hw, 0); hl.addColorStop(0, 'rgba(239,232,216,0)'); hl.addColorStop(0.2, 'rgba(239,232,216,0.6)'); hl.addColorStop(0.8, 'rgba(239,232,216,0.6)'); hl.addColorStop(1, 'rgba(239,232,216,0)');
    chalk(ctx, hl, 2.5, 8); ctx.beginPath(); ctx.moveTo(-hw, 0); ctx.lineTo(hw, 0); ctx.stroke();
    const ns = Math.floor(H / 34), rim = 1 - us;                         // 탑: 칩 판을 쌓음
    for (let i = 0; i < ns; i++) {
      const y = -(i + 1) * 34, ww = w * (1 - i * 0.004);
      ctx.fillStyle = 'rgba(16,18,23,0.97)'; ctx.fillRect(-ww / 2, y, ww, 30);
      ctx.strokeStyle = `rgba(239,232,216,${0.72 - 0.35 * us})`; ctx.lineWidth = 2; ctx.shadowBlur = 0; ctx.strokeRect(-ww / 2, y, ww, 30);
      ctx.fillStyle = `rgba(255,214,140,${(0.25 + 0.2 * Math.sin(t * 2 + i)) * rim})`; for (let q = 0; q < 6; q++) ctx.fillRect(-ww / 2 + 16 + q * (ww - 32) / 6, y + 12, 14, 4);
      ctx.strokeStyle = `rgba(255,214,140,${0.75 * rim})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(ww / 2, y); ctx.lineTo(ww / 2, y + 30); ctx.stroke();
    }
    const ub = E.inOutSine(seg(age, tb, tb + 1.8));
    if (ub > 0) {                                                        // 다른 길
      const P = it.bpath || [[w / 2 + 20, 6], [w / 2 + 160, 40], [w / 2 + 300, 30], [w / 2 + 440, 80], [w / 2 + 560, 150]];
      ctx.save(); ctx.setLineDash([10, 12]); chalk(ctx, GOLD, 5, 14, 'rgba(255,214,140,0.8)'); part(ctx, P, ub); ctx.restore();
      const L = plen(P); for (let j = 1; j <= 5; j++) { if (j / 5 > ub) break; const [x, y] = ptAt(P, (L * j) / 5); glow(ctx, x, y, 34, '255,226,160', 0.7); }
      if (ub < 1) { const [hx, hy] = ptAt(P, L * ub); head(ctx, hx, hy, 40); }
    }
    ctx.restore();
  };
  X.SELF.nxg5_monolith = 0.01;
})();
