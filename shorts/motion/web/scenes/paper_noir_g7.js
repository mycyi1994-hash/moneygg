// 오픈AI 편 어두운 판 — 구간 g7 전용 맞춤 그림 조각 (이름은 반드시 nxg7_ 로 시작). 공통 조각은 paper_noir.js (고치지 말고 필요하면 여기로 복사해 새 이름으로).
// pos 175~201 (k 191 ~ 220): 전기의 벽 · 크기의 그늘 · 세 벽과 다른 길 · 월드 모델 · 결말(애빌린 들판으로 돌아옴)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b', LIGHT = '#f3efe6';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const glow = (ctx, x, y, r, a, rgb = '255,226,160') => {
    if (a <= 0 || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  // 꺾은선 pts 를 p(0~1) 만큼 그리고 끝점을 돌려줌
  const part = (ctx, pts, p) => {
    if (pts.length < 2 || p <= 0) return pts[0];
    let tot = 0; for (let i = 1; i < pts.length; i++) tot += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    let bud = tot * Math.min(1, p), hx = pts[0][0], hy = pts[0][1];
    ctx.beginPath(); ctx.moveTo(hx, hy);
    for (let i = 1; i < pts.length && bud > 0; i++) {
      const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]), u = Math.min(1, bud / l);
      hx = M.lerp(pts[i - 1][0], pts[i][0], u); hy = M.lerp(pts[i - 1][1], pts[i][1], u); ctx.lineTo(hx, hy); bud -= l;
    }
    ctx.stroke(); return [hx, hy];
  };
  const chalk = (ctx, col = 'rgba(239,232,216,0.92)', w = 4) => { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const rrect = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
  const chip = (ctx, x, y, s, col = IVORY, fill = 'rgba(16,18,24,0.9)') => { if (X.I.oa_chip) X.I.oa_chip(ctx, x, y, s, { color: col, fill, width: 5 }); };
  const say = (ctx, s, x, y, o) => X.text(ctx, s, x, y, o);
  // 막대 사람 (분필): (x, y) = 발, h = 키, ph = 걸음 위상, lean = 기울기
  const stick = (ctx, x, y, h, ph = 0, lean = 0, walk = 1) => {
    const hr = h * 0.13, hip = [x, y - h * 0.48], sh = [x + lean * h * 0.3, y - h * 0.8], sw = Math.sin(ph) * 0.42 * walk;
    ctx.beginPath(); ctx.arc(sh[0] + lean * h * 0.08, sh[1] - hr - h * 0.03, hr, 0, TAU); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(sh[0], sh[1]); ctx.lineTo(hip[0], hip[1]);
    ctx.moveTo(hip[0], hip[1]); ctx.lineTo(x + Math.sin(sw) * h * 0.46, y - (1 - Math.cos(sw)) * h * 0.05);
    ctx.moveTo(hip[0], hip[1]); ctx.lineTo(x - Math.sin(sw) * h * 0.46, y - (1 - Math.cos(sw)) * h * 0.05);
    ctx.moveTo(sh[0], sh[1] + h * 0.05); ctx.lineTo(sh[0] - Math.sin(sw) * h * 0.3, sh[1] + h * 0.33);
    ctx.moveTo(sh[0], sh[1] + h * 0.05); ctx.lineTo(sh[0] + Math.sin(sw) * h * 0.3, sh[1] + h * 0.33);
    ctx.stroke();
  };
  const along = (pts, u) => {                                       // 꺾은선 위 비율 u 의 점
    let tot = 0; const L = [0]; for (let i = 1; i < pts.length; i++) { tot += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(tot); }
    const d = M.clamp(u) * tot; for (let i = 1; i < pts.length; i++) if (d <= L[i]) { const f = (d - L[i - 1]) / Math.max(1e-6, L[i] - L[i - 1]); return [M.lerp(pts[i - 1][0], pts[i][0], f), M.lerp(pts[i - 1][1], pts[i][1], f)]; }
    return pts[pts.length - 1];
  };

  // ================================================================ 175 (k191) 지능의 비용이 에너지의 비용으로 수렴
  // it: w h · c1 곡선이 그려지기 시작(cue) · c2 만나는 곳이 빛남(cue). 바닥선 위로 같은 전자 알갱이가 늘 흐름.
  D.nxg7_conv = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1300, h = it.h || 440, yb = h * 0.25, yt = -h * 0.45, x0 = -w / 2;
    const c1 = tt(info, it.c1, 1.5), c2 = tt(info, it.c2, 3.5), a = Math.min(1, age / 0.6), p = E.inOutSine(seg(age, c1, c1 + 1.7));
    const cy = (u) => yb - (yb - yt) * Math.exp(-4.6 * u) + 6 * Math.exp(-4.6 * u);
    ctx.save(); ctx.globalAlpha *= a;
    chalk(ctx, 'rgba(239,232,216,0.55)', 3); ctx.beginPath(); ctx.moveTo(x0, yb); ctx.lineTo(w / 2, yb); ctx.stroke();      // 바닥선 = 에너지의 비용
    ctx.shadowBlur = 0; const R = M.rng(5);
    for (let i = 0; i < 46; i++) {                                     // 똑같은 전자 알갱이가 흐름 (전자는 전자일 뿐)
      const u = ((t * 0.09 + R()) % 1), x = x0 + u * w, y = yb + (R() - 0.5) * 10;
      ctx.fillStyle = `rgba(214,232,240,${0.85 * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(x, y, 3.2, 0, TAU); ctx.fill();
      glow(ctx, x, y, 10, 0.25 * Math.sin(u * Math.PI), '170,210,235');
    }
    if (p > 0) {                                                       // 지능의 비용: 높은 곳에서 내려와 바닥선으로 붙음
      const N = 90, pts = []; for (let i = 0; i <= N; i++) { const u = i / N; pts.push([x0 + u * w, cy(u)]); }
      chalk(ctx, GOLD, 5); ctx.shadowColor = 'rgba(232,199,90,0.8)'; ctx.shadowBlur = 16;
      const [hx, hy] = part(ctx, pts, p); ctx.shadowBlur = 0;
      if (p < 1) glow(ctx, hx, hy, 40, 0.9, '255,236,190');
      if (p >= 1) for (let i = 0; i < 26; i++) {                     // 곡선 위로도 같은 알갱이 (금빛)
        const u = ((t * 0.12 + i / 26) % 1), [x, y] = [x0 + u * w, cy(u)];
        ctx.fillStyle = `rgba(255,224,150,${0.8 * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(x, y, 3, 0, TAU); ctx.fill();
      }
    }
    const m = seg(age, c2, c2 + 0.8);                                  // 만나는 곳의 빛 (수렴)
    if (m > 0) { const mx = x0 + w * 0.82, pul = 0.85 + 0.15 * Math.sin(t * 4); glow(ctx, mx, yb, 150 * m * pul, 0.55 * m); glow(ctx, mx, yb, 34, 0.95 * m, '255,246,220');
      ctx.strokeStyle = `rgba(232,199,90,${0.6 * m})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(mx, yb, 60 + 30 * ((t * 0.8) % 1), 0, TAU); ctx.stroke(); }
    ctx.restore();
  };
  X.SELF.nxg7_conv = 0.01;

  // ================================================================ 176 (k192) 지능(빛 덩어리)이 에너지(땅의 번개 고리)에 줄로 묶임
  // it: (x,y) = 땅의 고리 · rise(cue) 떠오름 · tie(cue) 줄이 팽팽 · more(cue) 에너지가 늘면 같이 올라감 · L1 L2 줄 길이
  D.nxg7_tether = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tr = tt(info, it.rise, 0.6), ti = tt(info, it.tie, 2.0), tm = tt(info, it.more, 2.8);
    const L1 = it.L1 || 300, L2 = it.L2 || 470, a = Math.min(1, age / 0.5);
    const e1 = E.outCubic(seg(age, tr, tr + 1.3)), e2 = E.inOutSine(seg(age, tm, tm + 1.1));
    const en = 0.12 + 0.45 * e1 + 0.4 * e2, L = M.lerp(L1, L2, e2);
    const want = M.lerp(60, L1 + 90, e1) + (L2 - L1 + 60) * e2;            // 덩어리는 더 오르려 함
    const since = age - ti, tug = since > 0 ? Math.exp(-since * 2.4) * Math.sin(since * 16) * 22 : 0;
    const oy = -Math.min(want, L) + tug * (since > 0 ? 1 : 0), slack = Math.max(0, L - want), sway = Math.sin(t * 0.9) * 10;
    const ox = sway * (slack > 2 ? 1 : 0.4), R = 64 + 26 * en;
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, 0, 130 + 120 * en, 0.25 + 0.35 * en);                       // 땅의 에너지
    ctx.strokeStyle = 'rgba(232,199,90,0.35)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(0, 0, 120, 30, 0, 0, TAU); ctx.stroke();
    ctx.strokeStyle = GOLD; ctx.lineWidth = 6; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(232,199,90,0.9)';
    ctx.beginPath(); ctx.ellipse(0, 0, 120, 30, 0, Math.PI * 0.5, Math.PI * 0.5 + TAU * en); ctx.stroke(); ctx.shadowBlur = 0;   // 고리가 차오름 = 쓸 수 있는 에너지
    if (X.I.oa_bolt) X.I.oa_bolt(ctx, 0, -48, 0.55, { color: GOLD, fill: 'rgba(232,199,90,0.25)', width: 5 });
    const taut = since > 0 || slack < 2, top = [ox, oy + R * 0.9];               // 줄 (느슨하면 처짐, 묶이면 팽팽)
    ctx.strokeStyle = taut ? 'rgba(243,239,230,0.95)' : 'rgba(243,239,230,0.6)'; ctx.lineWidth = taut ? 4 : 3;
    ctx.shadowBlur = taut ? 12 : 0; ctx.shadowColor = 'rgba(240,226,196,0.6)';
    ctx.beginPath(); ctx.moveTo(0, -18); ctx.quadraticCurveTo(-slack * 0.5 + ox * 0.5, (top[1] - 18) / 2, top[0], top[1]); ctx.stroke(); ctx.shadowBlur = 0;
    if (since > 0 && since < 0.6) { ctx.strokeStyle = `rgba(232,199,90,${1 - since / 0.6})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(top[0], top[1], 20 + since * 80, 0, TAU); ctx.stroke(); }
    glow(ctx, ox, oy, R * 2.4, 0.3);                                          // 지능: 빛나는 신경망 덩어리
    ctx.fillStyle = 'rgba(14,22,30,0.85)'; ctx.beginPath(); ctx.arc(ox, oy, R, 0, TAU); ctx.fill();
    ctx.strokeStyle = 'rgba(127,179,200,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(ox, oy, R, 0, TAU); ctx.stroke();
    const Rn = M.rng(9), nodes = []; for (let i = 0; i < 11; i++) { const an = Rn() * TAU, rr = Math.sqrt(Rn()) * R * 0.78; nodes.push([ox + Math.cos(an) * rr, oy + Math.sin(an) * rr]); }
    ctx.lineWidth = 1.4; nodes.forEach((p, i) => nodes.slice(i + 1).forEach((q) => { if (Math.hypot(p[0] - q[0], p[1] - q[1]) < R * 0.75) { ctx.strokeStyle = 'rgba(127,179,200,0.45)'; ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); } }));
    nodes.forEach(([x, y], i) => { const on = 0.5 + 0.5 * Math.sin(t * 3 + i); ctx.fillStyle = `rgba(214,236,244,${0.5 + 0.5 * on * en})`; ctx.beginPath(); ctx.arc(x, y, 4.5, 0, TAU); ctx.fill(); });
    if (it.la) { ctx.save(); ctx.globalAlpha *= seg(age, tr + 0.5, tr + 0.9); say(ctx, it.la, ox + R + 34, oy + 20, { font: 'serif', size: it.ls || 76, color: LIGHT, align: 'left' }); ctx.restore(); }
    if (it.lb) say(ctx, it.lb, 150, 22, { font: 'serif', size: (it.ls || 76) * 0.87, color: GOLD, align: 'left' });
    ctx.restore();
  };
  X.SELF.nxg7_tether = 0.01;

  // ================================================================ 178 (k159) 전력망의 떨리는 파형이 데이터센터를 지나며 고르게 → 집의 요금 고지서를 감싸는 방패
  // it: w · st(cue) 고르게 · sh(cue) 방패
  D.nxg7_grid = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1560, x0 = -w / 2, xd = -170, xh = w / 2 - 170, a = Math.min(1, age / 0.6);
    const ts = tt(info, it.st, 2), th = tt(info, it.sh, 4), sw = E.inOutSine(seg(age, ts, ts + 1.4)), sp = E.outCubic(seg(age, th, th + 1.0));
    const front = M.lerp(xd + 120, xh - 90, sw);                               // 고르게 바뀐 구간의 끝
    const wave = (x, smooth) => {
      const base = Math.sin(x * 0.022 - t * 5) * 34;
      if (smooth) return base;
      const R = M.rng(Math.floor(x / 14) * 31 + Math.floor(t * 10) * 7), sp2 = (R() - 0.5) * 90 * (R() < 0.3 ? 1.6 : 0.6);
      return base * (0.6 + 0.8 * Math.abs(Math.sin(x * 0.007 + t))) + sp2;
    };
    ctx.save(); ctx.globalAlpha *= a; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    const draw = (xa, xb, smooth, col, wd) => {
      if (xb <= xa) return; ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.beginPath();
      for (let x = xa; x <= xb; x += smooth ? 6 : 14) { const y = wave(x, smooth); x === xa ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.stroke();
    };
    ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(208,101,91,0.6)';
    draw(x0, xd - 130, false, 'rgba(208,101,91,0.95)', 4);                    // 들어오는 떨리는 전력
    ctx.shadowColor = 'rgba(232,199,90,0.8)';
    draw(xd + 130, front, true, GOLD, 5);                                       // 데이터센터를 지나 고르게
    ctx.shadowColor = 'rgba(208,101,91,0.6)';
    draw(front, xh - 90, false, 'rgba(208,101,91,0.95)', 4);
    ctx.shadowBlur = 0;
    if (sw > 0 && sw < 1) glow(ctx, front, wave(front, true), 46, 0.8, '255,236,190');
    chalk(ctx, 'rgba(239,232,216,0.95)', 4);                                    // 데이터센터 (분필 건물 + 선반 불빛)
    ctx.beginPath(); ctx.rect(xd - 125, -110, 250, 220); ctx.stroke(); ctx.shadowBlur = 0;
    const Rr = M.rng(19);
    for (let c = 0; c < 4; c++) { const cx = xd - 100 + c * 56; ctx.strokeStyle = 'rgba(239,232,216,0.45)'; ctx.lineWidth = 2; ctx.strokeRect(cx, -88, 40, 176);
      for (let r = 0; r < 9; r++) { const on = 0.4 + 0.6 * Math.max(0, Math.sin(t * (1.4 + Rr() * 2) + Rr() * 6)); ctx.fillStyle = `rgba(255,214,140,${0.75 * on})`; ctx.fillRect(cx + 6, -80 + r * 19, 20, 3); } }
    chalk(ctx, 'rgba(239,232,216,0.95)', 4);                                    // 집 (분필)
    ctx.beginPath(); ctx.moveTo(xh - 90, 80); ctx.lineTo(xh - 90, -30); ctx.lineTo(xh, -110); ctx.lineTo(xh + 90, -30); ctx.lineTo(xh + 90, 80); ctx.closePath(); ctx.stroke();
    ctx.beginPath(); ctx.rect(xh - 22, 20, 44, 60); ctx.stroke(); ctx.shadowBlur = 0;
    glow(ctx, xh, -10, 50, 0.35 + 0.25 * sw);
    const by = -250, bx = xh;                                                   // 요금 고지서 (집 위에 뜸) + 감싸는 방패
    ctx.save(); ctx.translate(bx, by + Math.sin(t * 1.3) * 4);
    ctx.fillStyle = 'rgba(239,232,216,0.10)'; ctx.strokeStyle = 'rgba(239,232,216,0.95)'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(-58, -78); ctx.lineTo(58, -78); ctx.lineTo(58, 70); for (let i = 0; i <= 8; i++) ctx.lineTo(58 - i * 14.5, 70 + (i % 2 ? -10 : 0)); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 2.5; [-50, -28, -6, 16].forEach((y, i) => { ctx.beginPath(); ctx.moveTo(-40, y); ctx.lineTo(i === 3 ? 10 : 40, y); ctx.stroke(); });
    say(ctx, '₩', 30, 52, { font: 'sans', size: 40, color: GOLD, weight: 800 });
    if (sp > 0) {
      const R0 = 125; ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(232,199,90,0.9)';
      ctx.beginPath(); ctx.arc(0, 8, R0, -Math.PI / 2 - Math.PI * sp, -Math.PI / 2 + Math.PI * sp); ctx.stroke(); ctx.shadowBlur = 0;
      ctx.fillStyle = `rgba(232,199,90,${0.08 * sp})`; ctx.beginPath(); ctx.arc(0, 8, R0, 0, TAU); ctx.fill();
      const hit = (age - th - 1.0); if (hit > 0) for (let i = 0; i < 3; i++) { const u = ((hit * 0.8 + i / 3) % 1); ctx.strokeStyle = `rgba(232,199,90,${0.5 * (1 - u)})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(0, 8, R0 + u * 50, 0, TAU); ctx.stroke(); }
    }
    ctx.restore();
    ctx.restore();
  };
  X.SELF.nxg7_grid = 0.01;

  // ================================================================ 179 (k194) 미국 전체 전기 = 불빛 100칸, 데이터센터 몫 4.4칸 → 12칸
  // it: gap · a(cue) 4.4 · b(cue) 12 · v1 v2
  D.nxg7_share = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, g = it.gap || 46, n = 10, ta = tt(info, it.a, 1), tb = tt(info, it.b, 5), a = Math.min(1, age / 0.8);
    const v = (it.v1 || 4.4) * E.outCubic(seg(age, ta, ta + 1.4)) + ((it.v2 || 12) - (it.v1 || 4.4)) * E.inOutSine(seg(age, tb, tb + 1.8));
    ctx.save(); ctx.globalAlpha *= a;
    for (let i = 0; i < 100; i++) {
      const r = 9 - Math.floor(i / n), c = i % n, x = (c - 4.5) * g, y = (r - 4.5) * g, on = M.clamp(v - i), tw = 0.75 + 0.25 * Math.sin(t * 2.3 + i * 1.7);
      const appear = seg(age, (r * 10 + c) * 0.006, (r * 10 + c) * 0.006 + 0.4); if (appear <= 0) continue;
      ctx.globalAlpha = a * appear;
      glow(ctx, x, y, g * 0.55, 0.10 * tw, '214,226,236');
      ctx.fillStyle = `rgba(214,226,236,${0.30 * tw})`; ctx.beginPath(); ctx.arc(x, y, g * 0.2, 0, TAU); ctx.fill();
      if (on > 0) {
        glow(ctx, x, y, g * 0.95, 0.45 * Math.min(1, on), '255,214,140');
        ctx.fillStyle = 'rgba(255,226,160,0.98)'; ctx.beginPath(); ctx.moveTo(x, y); ctx.arc(x, y, g * 0.3, -Math.PI / 2, -Math.PI / 2 + TAU * on); ctx.closePath(); ctx.fill();
      }
    }
    ctx.restore();
  };
  X.SELF.nxg7_share = 0.01;

  // ================================================================ 180 (k195) 크기의 그늘: 낮은 빛 앞의 칩 탑 → 벽의 거대한 그림자가 작은 사람을 덮고, 줄이 사람을 끌어당김
  // it: (x,y) 탑 바닥 · grow(cue) 탑이 자람 · tug(cue) 줄이 당김 · n0 n1 칩 수 · lx ly 빛 · px 사람 x
  D.nxg7_shadow = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tg = tt(info, it.grow, 2), tu = tt(info, it.tug, 3), n0 = it.n0 || 3, n1 = it.n1 || 9;
    const lx = it.lx == null ? -560 : it.lx, ly = it.ly == null ? -50 : it.ly, px = it.px || 520, cs = it.cs || 70, a = Math.min(1, age / 0.6), ph = it.ph || 120;
    const nf = n0 + (n1 - n0) * E.inOutSine(seg(age, tg, tg + 1.2)), H = nf * cs, S = it.sf || 1.9;
    const pull = E.outCubic(seg(age, tu, tu + 0.7)), jig = age > tu ? Math.exp(-(age - tu) * 3) * Math.sin((age - tu) * 22) * 6 : 0;
    ctx.save(); ctx.globalAlpha *= a;
    const pool = ctx.createRadialGradient(lx + 700, ly - 160, 0, lx + 700, ly - 160, 1050);   // 빛이 뒷벽을 비춤
    pool.addColorStop(0, 'rgba(255,214,150,0.30)'); pool.addColorStop(0.5, 'rgba(255,200,130,0.12)'); pool.addColorStop(1, 'rgba(255,200,130,0)');
    ctx.fillStyle = pool; ctx.fillRect(lx - 200, -1000, 2200, 1100);
    const sx = (x) => lx + (x - lx) * S, sy = (y) => ly + (y - ly) * S;          // 그림자 = 빛에서 S 배로 투영
    ctx.save(); ctx.filter = 'blur(5px)'; ctx.fillStyle = 'rgba(4,4,7,0.93)';                // 칩 하나하나의 그림자 (다리까지) — 탑의 실루엣이 뒷벽에 크게
    const hw = cs * 0.4, pin = cs * 0.13;
    for (let i = 0; i < Math.ceil(nf); i++) {
      const f = Math.min(1, nf - i), y = -i * cs - cs / 2; ctx.globalAlpha = f;
      ctx.beginPath(); ctx.roundRect(sx(-hw), sy(y - hw), hw * 2 * S, hw * 2 * S, 8 * S); ctx.fill();
      for (let q = -2; q <= 2; q++) { const o = q * hw * 0.42;
        ctx.fillRect(sx(-hw - pin), sy(y + o) - 2 * S, pin * S, 4 * S); ctx.fillRect(sx(hw), sy(y + o) - 2 * S, pin * S, 4 * S);
        ctx.fillRect(sx(o) - 2 * S, sy(y - hw - pin), 4 * S, pin * S); ctx.fillRect(sx(o) - 2 * S, sy(y + hw), 4 * S, pin * S); }
    }
    ctx.globalAlpha = 1; ctx.restore();
    chalk(ctx, 'rgba(239,232,216,0.55)', 2); ctx.beginPath(); ctx.moveTo(lx - 260, 0); ctx.lineTo(px + 360, 0); ctx.stroke(); ctx.shadowBlur = 0;   // 땅
    glow(ctx, lx, ly, 160, 0.75); glow(ctx, lx, ly, 26, 1, '255,246,220');      // 낮은 빛
    for (let i = 0; i < Math.ceil(nf); i++) { const f = Math.min(1, nf - i); ctx.save(); ctx.globalAlpha *= f; chip(ctx, 0, -i * cs - cs / 2, cs / 195, IVORY); ctx.restore(); }   // 칩 탑
    const lean = -0.35 * pull, fx = px - 60 * pull + jig, hand = [fx - 14 + lean * 20, -ph * 0.65];   // 사람 + 줄
    ctx.strokeStyle = `rgba(239,232,216,${0.55 + 0.4 * pull})`; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(30, -H + 10); ctx.quadraticCurveTo((30 + hand[0]) / 2, M.lerp(-H * 0.2, (-H + hand[1]) / 2, pull), hand[0], hand[1]); ctx.stroke();
    glow(ctx, fx, -ph * 0.5, ph * 0.9, 0.10, '214,226,236'); chalk(ctx, 'rgba(243,239,230,0.98)', 5); stick(ctx, fx, 0, ph, 0, lean, 0); ctx.shadowBlur = 0;
    ctx.restore();
  };
  X.SELF.nxg7_shadow = 0.01;

  // ================================================================ 181 (k196) 열린 자물쇠 (보안 사고) · 안전 기준 막대 밑에서 멈춘 모델
  D.nxg7_lock = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, to = tt(info, it.open, 1), o = E.outBack(seg(age, to, to + 0.6)), dr = E.inOutSine(seg(age, 0, 0.9));
    ctx.save(); chalk(ctx, 'rgba(239,232,216,0.95)', 6);
    ctx.save(); ctx.beginPath(); ctx.rect(-200, -300, 400 * dr, 600); ctx.clip();
    rrect(ctx, -110, -40, 220, 180, 24); ctx.stroke();
    ctx.beginPath(); ctx.arc(0, 40, 18, 0, TAU); ctx.moveTo(0, 58); ctx.lineTo(0, 95); ctx.stroke();
    ctx.save(); ctx.translate(70, -40); ctx.rotate(-0.55 * o); ctx.translate(0, -40 * o);   // 고리가 튀어 열림
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -60); ctx.arc(-70, -60, 70, 0, Math.PI, true); ctx.lineTo(-140, 0); ctx.stroke(); ctx.restore();
    ctx.restore(); ctx.shadowBlur = 0;
    if (o > 0) {
      ctx.strokeStyle = RED; ctx.lineWidth = 4; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(208,101,91,0.9)';
      part(ctx, [[-40, -40], [-20, 0], [-46, 34], [-14, 70], [-36, 140]], seg(age, to + 0.1, to + 0.6)); ctx.shadowBlur = 0;
      const R = M.rng(3); for (let i = 0; i < 26; i++) { const u = ((age - to) * 0.35 + R()) % 1, x = (R() - 0.5) * 160 + Math.sin(t + i) * 10, y = -60 - u * 260;   // 새어 나가는 붉은 알갱이
        ctx.fillStyle = `rgba(208,101,91,${0.85 * Math.sin(u * Math.PI) * Math.min(1, (age - to) * 2)})`; ctx.fillRect(x, y, 5, 5); }
    }
    ctx.restore();
  };
  X.SELF.nxg7_lock = 0.01;
  D.nxg7_bar = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tb = tt(info, it.bar, 1), tr = tt(info, it.rise, 2.5), th = tt(info, it.halt, 4), by = it.by || -150, bw = it.bw || 520;
    const pb = E.inOutSine(seg(age, tb, tb + 0.8)), u = seg(age, tr, tr + 1.1), hit = age - (tr + 1.1);
    const y0 = 260, ystop = by + 70, yy = u < 1 ? M.lerp(y0, ystop - 10, E.inCubic(u)) : ystop + (hit > 0 ? Math.exp(-hit * 3.5) * Math.sin(hit * 18) * 14 + 0 : 0);
    const hl = seg(age, th, th + 0.5);
    ctx.save();
    ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 2; ctx.setLineDash([10, 10]); ctx.beginPath(); ctx.moveTo(0, 330); ctx.lineTo(0, by - 200); ctx.stroke(); ctx.setLineDash([]);
    if (pb > 0) { ctx.strokeStyle = RED; ctx.lineWidth = 9; ctx.shadowBlur = 18 + 12 * hl; ctx.shadowColor = 'rgba(208,101,91,0.9)'; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(-bw / 2, by); ctx.lineTo(-bw / 2 + bw * pb, by); ctx.stroke(); ctx.shadowBlur = 0;
      [-bw / 2, bw / 2].forEach((x, i) => { if (pb > i) { ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x, by - 30); ctx.lineTo(x, by + 30); ctx.stroke(); } }); }
    if (age > tr) {
      const dim = 1 - 0.45 * hl, bwid = 330, bh = 96;
      ctx.save(); ctx.translate(0, yy);
      glow(ctx, 0, 0, 230, 0.35 * dim);
      ctx.fillStyle = 'rgba(22,24,30,0.92)'; rrect(ctx, -bwid / 2, -bh / 2, bwid, bh, 16); ctx.fill();
      ctx.strokeStyle = `rgba(232,199,90,${0.95 * dim})`; ctx.lineWidth = 4; ctx.shadowBlur = 16 * dim; ctx.shadowColor = 'rgba(232,199,90,0.9)'; ctx.stroke(); ctx.shadowBlur = 0;
      say(ctx, 'GPT-6.1', 0, 16, { font: 'sans', size: 46, color: hl > 0.5 ? '#bdb6a6' : GOLD, weight: 800 });
      if (hit > 0) for (let i = 0; i < 2; i++) { const q = ((hit * 0.7 + i / 2) % 1); ctx.strokeStyle = `rgba(208,101,91,${0.6 * (1 - q)})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-bwid / 2 - 10 - q * 40, -bh / 2 - 6 - q * 20); ctx.lineTo(bwid / 2 + 10 + q * 40, -bh / 2 - 6 - q * 20); ctx.stroke(); }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg7_bar = 0.01;

  // ================================================================ 182 (k197) 기억 속 장면: 사진의 윤곽이 분필 선으로 천천히 그려짐 (그다음 실사가 그 위로 떠오름)
  const sketchCache = {};
  function edgesOf(key, img) {                                       // paper_noir.js traceOf 를 복사 (가장자리 → 분필 선)
    if (sketchCache[key]) return sketchCache[key];
    const W = Math.min(1600, img.width), H = Math.round(img.height * W / img.width), c = document.createElement('canvas'); c.width = W; c.height = H;
    const g = c.getContext('2d', { willReadFrequently: true }); g.filter = 'blur(' + (1.2 * W / 480).toFixed(1) + 'px)'; g.drawImage(img, 0, 0, W, H); g.filter = 'none';
    const d = g.getImageData(0, 0, W, H), px = d.data, L = new Float32Array(W * H), Mg = new Float32Array(W * H), Dr = new Uint8Array(W * H);
    for (let i = 0; i < W * H; i++) L[i] = Math.sqrt((px[i * 4] * 0.3 + px[i * 4 + 1] * 0.59 + px[i * 4 + 2] * 0.11) / 255) * 255;
    for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) {
      const i = y * W + x, gx = L[i - W + 1] + 2 * L[i + 1] + L[i + W + 1] - L[i - W - 1] - 2 * L[i - 1] - L[i + W - 1];
      const gy = L[i + W - 1] + 2 * L[i + W] + L[i + W + 1] - L[i - W - 1] - 2 * L[i - W] - L[i - W + 1];
      Mg[i] = Math.hypot(gx, gy); const an = (Math.atan2(gy, gx) * 180 / Math.PI + 180) % 180;
      Dr[i] = an < 22.5 || an >= 157.5 ? 0 : an < 67.5 ? 1 : an < 112.5 ? 2 : 3;
    }
    const out = g.createImageData(W, H), o = out.data, nb = [[1, 0], [1, 1], [0, 1], [-1, 1]];
    for (let y = 2; y < H - 2; y++) for (let x = 2; x < W - 2; x++) {
      const i = y * W + x, m = Mg[i]; if (m < 26) continue;
      const [dx, dy] = nb[Dr[i]]; if (m < Mg[i + dy * W + dx] || m < Mg[i - dy * W - dx]) continue;
      o[i * 4] = 243; o[i * 4 + 1] = 236; o[i * 4 + 2] = 222; o[i * 4 + 3] = Math.min(255, (m - 26) * 3.2);
    }
    g.putImageData(out, 0, 0);
    const c2 = document.createElement('canvas'); c2.width = W; c2.height = H;
    const g2 = c2.getContext('2d'); g2.filter = 'blur(1.2px)'; g2.drawImage(c, 0, 0); g2.filter = 'none'; g2.drawImage(c, 0, 0);
    return (sketchCache[key] = c2);
  }
  // it: img · w h · zoom fx fy · dur(그려지는 시간) — 가운데에서 바깥으로 둥글게 번지며 선이 나타남
  D.nxg7_sketch = (ctx, it, k, age, info) => {
    const img = X.imgs[it.img]; if (!img) return;
    const w = it.w || 1920, h = it.h || 880, du = it.dur || 2.2, u = E.inOutSine(seg(age, 0, du));
    const zz = it.zoom || [1, 1.06], z = M.lerp(zz[0], zz[1], E.inOutSine(seg(age, 0, 9))), o = { zoom: z, fx: it.fx, fy: it.fy };
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    const cx = it.cx || 0, cy = it.cy || 0, R = Math.hypot(w, h) * 0.62 * u;
    if (R > 0) {
      ctx.save(); ctx.beginPath(); ctx.arc(cx, cy, R, 0, TAU); ctx.clip();
      ctx.shadowBlur = 8; ctx.shadowColor = 'rgba(240,226,196,0.7)'; ctx.globalAlpha *= it.a == null ? 0.95 : it.a; const ed = edgesOf(it.img, img); for (let q = 0; q < (it.boost || 1); q++) X.drawImg(ctx, ed, w, h, o); ctx.restore();
      if (u < 1) { ctx.strokeStyle = 'rgba(255,236,190,0.35)'; ctx.lineWidth = 26; ctx.filter = 'blur(10px)'; ctx.beginPath(); ctx.arc(cx, cy, R, 0, TAU); ctx.stroke(); ctx.filter = 'none'; }
    }
    ctx.restore();
  };
  X.SELF.nxg7_sketch = 0.01;

  // ================================================================ 183~184 (k198·199) 크기 앞의 벽 세 개: 글 벽(벽돌이 모자람) · 전기 벽(불꽃 울타리) · 힘 벽(붉은 금이 간 검은 판)
  // it: a b c (cue|초) 벽이 솟음 · orb(cue|초) 크기의 빛이 길을 올라옴 · ww wh gap
  D.nxg7_walls = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ww = it.ww || 400, wh = it.wh || 300, gap = it.gap || 540, a = Math.min(1, age / 0.6);
    const T = [tt(info, it.a, 1), tt(info, it.b, 2), tt(info, it.c, 3)];
    ctx.save(); ctx.globalAlpha *= a;
    if (it.ghost) T.forEach((tw, j) => {                               // 벽 세 자리가 먼저 점선으로 (세 가지)
      const g = E.inOutSine(seg(age, 0.3 + j * 0.25, 1.1 + j * 0.25)) * (1 - seg(age, tw, tw + 0.5)); if (g <= 0) return;
      const cx = (j - 1) * gap, x0 = cx - ww / 2; ctx.save(); ctx.setLineDash([12, 10]); ctx.strokeStyle = `rgba(239,232,216,${0.5 * g})`; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(x0, 0); ctx.lineTo(x0, -wh * g); ctx.lineTo(x0 + ww, -wh * g); ctx.lineTo(x0 + ww, 0); ctx.stroke(); ctx.restore();
    });
    T.forEach((tw, j) => {
      const r = E.outCubic(seg(age, tw, tw + 0.9)); if (r <= 0) return;
      const cx = (j - 1) * gap, H = wh * r, x0 = cx - ww / 2;
      ctx.save(); ctx.beginPath(); ctx.rect(x0 - 20, -H - 20, ww + 40, H + 22); ctx.clip();
      glow(ctx, cx, -H / 2, ww * 0.75, 0.12, j === 1 ? '255,214,140' : j === 2 ? '208,101,91' : '214,226,236');
      if (j === 0) {                                                   // 글 벽돌 (위쪽은 비어 감 = 바닥나는 글)
        const bw = 80, bh = 42, R = M.rng(13);
        for (let row = 0; row < Math.ceil(wh / bh); row++) for (let c = 0; c < 6; c++) {
          const x = x0 + c * bw - (row % 2 ? bw / 2 : 0), y = -(row + 1) * bh; if (x < x0 - 1 || x + bw > x0 + ww + 1) continue;
          const keep = row < 4 || R() < 1.2 - row * 0.16; if (!keep) { R(); continue; }
          ctx.fillStyle = 'rgba(30,32,38,0.92)'; ctx.fillRect(x + 2, y + 2, bw - 4, bh - 4);
          ctx.strokeStyle = 'rgba(239,232,216,0.85)'; ctx.lineWidth = 2; ctx.strokeRect(x + 2, y + 2, bw - 4, bh - 4);
          ctx.strokeStyle = 'rgba(239,232,216,0.4)'; ctx.lineWidth = 1.5; for (let l = 0; l < 3; l++) { const lw = 20 + R() * 40; ctx.beginPath(); ctx.moveTo(x + 10, y + 12 + l * 9); ctx.lineTo(x + 10 + lw, y + 12 + l * 9); ctx.stroke(); }
        }
      } else if (j === 1) {                                            // 전기 울타리: 기둥 + 튀는 불꽃
        ctx.strokeStyle = 'rgba(239,232,216,0.9)'; ctx.lineWidth = 5; for (let p = 0; p < 5; p++) { const x = x0 + p * ww / 4; ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, -wh); ctx.stroke(); }
        for (let l = 0; l < 5; l++) { const y = -wh * (0.15 + l * 0.18), R = M.rng(l * 17 + Math.floor(t * 14));
          ctx.strokeStyle = GOLD; ctx.lineWidth = 3; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(255,214,120,0.95)'; ctx.beginPath(); ctx.moveTo(x0, y);
          for (let x = x0; x <= x0 + ww; x += 22) ctx.lineTo(x, y + (R() - 0.5) * 22); ctx.stroke(); ctx.shadowBlur = 0; }
      } else {                                                         // 힘: 검은 판에 붉은 금
        ctx.fillStyle = 'rgba(8,8,11,0.96)'; ctx.fillRect(x0, -wh, ww, wh);
        ctx.strokeStyle = 'rgba(208,101,91,0.95)'; ctx.lineWidth = 3; ctx.strokeRect(x0, -wh, ww, wh);
        ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(208,101,91,0.9)'; const fl = 0.7 + 0.3 * Math.sin(t * 7);
        ctx.strokeStyle = `rgba(208,101,91,${fl})`; [[[cx - 20, -wh], [cx + 10, -wh * 0.7], [cx - 30, -wh * 0.45], [cx + 20, -wh * 0.2], [cx, 0]], [[cx + 10, -wh * 0.7], [cx + 110, -wh * 0.62]], [[cx - 30, -wh * 0.45], [cx - 130, -wh * 0.5]]]
          .forEach((pts) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); }); ctx.shadowBlur = 0;
      }
      ctx.restore();
    });
    const to = tt(info, it.orb, null);                                 // 크기(금빛 덩어리)가 길을 올라와 벽 앞에서 멈춤
    if (to != null && age > to) {
      const u = E.outCubic(seg(age, to, to + 2.2)), y = M.lerp(it.oy0 || 330, it.oy1 || 70, u), s = M.lerp(1.3, 0.75, u);
      glow(ctx, 0, y, 120 * s, 0.6); glow(ctx, 0, y, 30 * s, 1, '255,246,220');
    }
    ctx.restore();
  };
  X.SELF.nxg7_walls = 0.01;

  // ================================================================ 걷는 막대 사람들 (184·185·194) — pts 절대 좌표 꺾은선을 따라 걷고(원근: 멀수록 작게), 끝에서 흐려짐
  // it: pts · t0(cue|초) · dur · n · gap(사람 사이, 비율) · h0 h1(가까운·먼 키) · y0 y1(키 바꾸는 y 범위) · fade · color · stay(끝에 멈춤)
  D.nxg7_walker = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, t0 = tt(info, it.t0, 0), du = it.dur || 3, n = it.n || 1, gp = it.gap == null ? 0.12 : it.gap, pts = it.pts || [[0, 0], [100, 0]];
    const ox = it.x || 0, oy = it.y || 0, y0 = it.y0 == null ? 880 : it.y0, y1 = it.y1 == null ? 400 : it.y1, h0 = it.h0 || 110, h1 = it.h1 == null ? h0 : it.h1;
    if (age < t0) return;
    ctx.save(); ctx.translate(-ox, -oy);
    for (let i = 0; i < n; i++) {
      const raw = (age - t0) / du - i * gp; if (raw <= 0) continue;
      const u = Math.min(1, raw), [x, y] = along(pts, u), h = M.lerp(h0, h1, M.clamp((y0 - y) / Math.max(1, y0 - y1)));
      const fa = it.fade ? 1 - seg(u, 0.82, 1) : 1, ap = Math.min(1, raw * 4); if (fa <= 0) continue;
      ctx.save(); ctx.globalAlpha *= fa * ap; chalk(ctx, it.color || 'rgba(239,232,216,0.92)', Math.max(2, h * 0.035));
      stick(ctx, x, y, h, u < 1 || !it.stay ? t * 7 + i * 1.3 : 0, 0, u < 1 || !it.stay ? 1 : 0); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg7_walker = 0.01;

  // ================================================================ 186 (k201) 키우기만 해서는 닿지 않음: LLM 블록 탑이 자라도 별은 멀어짐
  // it: (x,y) 탑 바닥 · grow(cue) · miss(cue) · H 별 높이
  D.nxg7_reach = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tg = tt(info, it.grow, 1), tm = tt(info, it.miss, 3), SH = it.H || 600, nmax = it.nmax || 11, bh = 44;
    const nb = nmax * E.inOutSine(seg(age, tg, tg + 1.6)), rec = E.outCubic(seg(age, tm, tm + 1.6));
    const sy = -SH - 110 * rec, a = Math.min(1, age / 0.6), topY = -nb * bh;
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, sy, 140, 0.45 + 0.1 * Math.sin(t * 2)); glow(ctx, 0, sy, 22, 1, '255,246,220');
    ctx.strokeStyle = 'rgba(232,199,90,0.5)'; ctx.lineWidth = 1.5; for (let i = 0; i < 4; i++) { const an = i * Math.PI / 4 + t * 0.1; ctx.beginPath(); ctx.moveTo(Math.cos(an) * 30, sy + Math.sin(an) * 30); ctx.lineTo(Math.cos(an) * 70, sy + Math.sin(an) * 70); ctx.moveTo(-Math.cos(an) * 30, sy - Math.sin(an) * 30); ctx.lineTo(-Math.cos(an) * 70, sy - Math.sin(an) * 70); ctx.stroke(); }
    for (let i = 0; i < Math.ceil(nb); i++) {
      const f = Math.min(1, nb - i), w = M.lerp(260, 150, i / nmax), y = -(i + 1) * bh, wob = rec > 0 && i > nmax - 4 ? Math.sin(t * 5 + i) * 3 * rec : 0;
      ctx.save(); ctx.globalAlpha *= f; ctx.translate(wob, -(1 - f) * 40);
      ctx.fillStyle = 'rgba(20,24,32,0.9)'; ctx.fillRect(-w / 2, y, w, bh - 6);
      ctx.strokeStyle = 'rgba(239,232,216,0.9)'; ctx.lineWidth = 2.5; ctx.strokeRect(-w / 2, y, w, bh - 6);
      ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 1.5; for (let l = 0; l < 3; l++) { ctx.beginPath(); ctx.moveTo(-w / 2 + 14, y + 10 + l * 10); ctx.lineTo(-w / 2 + 14 + (w - 28) * (0.5 + 0.5 * Math.abs(Math.sin(i * 3 + l))), y + 10 + l * 10); ctx.stroke(); }
      ctx.restore();
    }
    if (rec > 0) {                                                       // 남은 틈 (붉은 점선)
      ctx.strokeStyle = `rgba(208,101,91,${0.9 * rec})`; ctx.lineWidth = 4; ctx.setLineDash([10, 10]); ctx.beginPath(); ctx.moveTo(0, topY - 12); ctx.lineTo(0, sy + 40); ctx.stroke(); ctx.setLineDash([]);
      [topY - 12, sy + 40].forEach((y) => { ctx.beginPath(); ctx.moveTo(-26, y); ctx.lineTo(26, y); ctx.stroke(); });
    }
    ctx.restore();
  };
  X.SELF.nxg7_reach = 0.01;

  // ================================================================ 187 (k202) 세상을 보고 배우는 AI: 눈이 뜨이면 눈동자 속 지구가 돌고, '월드'에서 그 지구가 커져 눈을 벗어남
  const globe = (ctx, R, t, a, col = '127,179,200') => {
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, 0, R * 1.35, 0.22, '127,179,200'); const g = ctx.createRadialGradient(-R * 0.3, -R * 0.3, 0, 0, 0, R); g.addColorStop(0, 'rgba(60,104,128,0.9)'); g.addColorStop(1, 'rgba(10,18,28,0.95)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
    ctx.strokeStyle = `rgba(${col},0.95)`; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke();
    ctx.lineWidth = 1.4;
    for (let i = 0; i < 8; i++) { const ph = (i / 8) * Math.PI + t * 0.35, cx = Math.cos(ph); if (Math.sin(ph) < 0) continue;   // 경선 (돈다)
      ctx.strokeStyle = `rgba(${col},${0.4 + 0.55 * Math.sin(ph)})`; ctx.beginPath(); ctx.ellipse(0, 0, Math.abs(cx) * R, R, 0, 0, TAU); ctx.stroke(); }
    for (let j = -2; j <= 2; j++) { const y = j * R * 0.33, rx = Math.sqrt(Math.max(0, R * R - y * y)); ctx.strokeStyle = `rgba(${col},0.7)`; ctx.beginPath(); ctx.ellipse(0, y, rx, rx * 0.16, 0, 0, TAU); ctx.stroke(); }
    const Rn = M.rng(77); for (let i = 0; i < 14; i++) { const lon = Rn() * TAU + t * 0.35, lat = (Rn() - 0.5) * 2.4, x = Math.sin(lon) * Math.cos(lat) * R, y = Math.sin(lat) * R * 0.95; if (Math.cos(lon) < 0) continue;   // 땅 위의 작은 불빛
      ctx.fillStyle = 'rgba(255,214,140,0.9)'; ctx.beginPath(); ctx.arc(x, y, 3.4, 0, TAU); ctx.fill(); }
    ctx.restore();
  };
  D.nxg7_eye = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, to = tt(info, it.open, 1), tw = tt(info, it.world, 2.5), W = it.w || 860, Hh = it.h || 200;
    const op = E.inOutSine(seg(age, to, to + 0.9)), wd = E.inOutCubic(seg(age, tw, tw + 1.4)), a = Math.min(1, age / 0.5);
    const lid = Hh * op, Ri = 150, gx = M.lerp(0, it.wx || 0, wd), gy = M.lerp(0, it.wy || 0, wd), gR = M.lerp(Ri * 0.92, it.wr || 300, wd);
    ctx.save(); ctx.globalAlpha *= a;
    const eye = () => { ctx.beginPath(); ctx.moveTo(-W / 2, 0); ctx.quadraticCurveTo(0, -lid * 2, W / 2, 0); ctx.quadraticCurveTo(0, lid * 2, -W / 2, 0); ctx.closePath(); };
    const ea = 1 - 0.85 * wd;
    ctx.save(); ctx.globalAlpha *= ea; eye(); ctx.clip(); glow(ctx, 0, 0, W * 0.5, 0.18 * op, '214,226,236'); if (wd < 0.05) globe(ctx, gR, t, op); ctx.restore();
    ctx.save(); ctx.globalAlpha *= ea; chalk(ctx, 'rgba(239,232,216,0.95)', 5); eye(); ctx.stroke();
    for (let i = -4; i <= 4; i++) { const x = i * W * 0.09, y = -Math.sqrt(Math.max(0, 1 - (x / (W / 2)) ** 2)) * lid; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x * 1.08, y - 22 - 10 * (1 - Math.abs(i) / 5)); ctx.stroke(); }   // 속눈썹
    ctx.restore();
    if (wd >= 0.05) { ctx.save(); ctx.translate(gx, gy); glow(ctx, 0, 0, gR * 1.6, 0.18 * wd, '127,179,200'); globe(ctx, gR, t, 1); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxg7_eye = 0.01;

  // ================================================================ 189~190 (k205·206) 글줄이 일어나 걸을 수 있는 땅(선 그물 언덕)이 됨 · 오솔길 · 나무가 돋음
  // it: rise(cue|초) 글줄 → 땅 · path(cue|초) 오솔길 · walk(cue|초) 걷는 빛 · trees(cue|초) 나무 · rows cols
  D.nxg7_terrain = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, rows = it.rows || 12, cols = 48, W = it.w || 1500, hz = it.hz == null ? -250 : it.hz, nz = it.nz == null ? 380 : it.nz;
    const u = E.inOutCubic(seg(age, tt(info, it.rise, 1.5), tt(info, it.rise, 1.5) + 1.8)), a = Math.min(1, age / 0.6);
    const hill = (x, z) => 120 * Math.exp(-((x + 380) ** 2) / 90000 - ((z - 0.55) ** 2) / 0.05) + 170 * Math.exp(-((x - 420) ** 2) / 120000 - ((z - 0.8) ** 2) / 0.06) + 34 * Math.sin(x * 0.012 + z * 6) * z;
    const P = (c, r) => {                                               // 줄 r(0 먼 → 1 가까운), 칸 c(0~1)
      const xF = (c - 0.5) * W * 0.78, yF = -210 + r * 420;               // 평평한 글줄
      const z = M.lerp(4.2, 1, r), K = nz - hz, xP = (c - 0.5) * 2600 / z, yP = hz + K / z - hill((c - 0.5) * 2600, 1 - r) / z;
      return [M.lerp(xF, xP, u), M.lerp(yF, yP, u)];
    };
    ctx.save(); ctx.globalAlpha *= a; ctx.lineCap = 'round';
    const R = M.rng(21);
    for (let r = 0; r < rows; r++) {
      const rv = r / (rows - 1), appear = seg(age, r * 0.05, r * 0.05 + 0.5); if (appear <= 0) { for (let q = 0; q < cols; q++) R(); continue; }
      ctx.globalAlpha = a * appear * M.lerp(1, 0.35 + 0.65 * rv, u);
      ctx.strokeStyle = u > 0.5 ? 'rgba(127,179,200,0.85)' : 'rgba(239,232,216,0.8)'; ctx.lineWidth = M.lerp(4, 1.2 + 1.8 * rv, u);
      let on = true; ctx.beginPath();
      for (let q = 0; q < cols; q++) {                                    // 글자처럼 끊긴 토막 → 땅에서는 이어짐
        const c0 = q / cols, c1 = (q + 1) / cols, brk = R() < 0.22, [x0, y0] = P(c0, rv), [x1, y1] = P(c1, rv);
        if (brk && u < 0.6) { on = !on; }
        if (on || u >= 0.6) { ctx.moveTo(x0, y0); ctx.lineTo(x1 - (u < 0.6 ? 6 : 0), y1); }
      }
      ctx.stroke();
    }
    if (u > 0.3) {                                                        // 세로 선 (땅 그물)
      ctx.globalAlpha = a * (u - 0.3) / 0.7 * 0.6; ctx.strokeStyle = 'rgba(127,179,200,0.6)'; ctx.lineWidth = 1.2;
      for (let q = 0; q <= 20; q++) { ctx.beginPath(); for (let r = 0; r < rows; r++) { const [x, y] = P(q / 20, r / (rows - 1)); r ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); }
    }
    ctx.globalAlpha = a;
    const PATH = [[0.5, 1], [0.53, 0.82], [0.47, 0.64], [0.52, 0.46], [0.49, 0.28], [0.51, 0.1]].map(([c, r]) => P(c, r));
    const pp = E.inOutSine(seg(age, tt(info, it.path, 3), tt(info, it.path, 3) + 1.6));
    if (u > 0.9 && pp > 0) { ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.setLineDash([14, 12]); ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(232,199,90,0.8)'; part(ctx, PATH, pp); ctx.setLineDash([]); ctx.shadowBlur = 0; }
    const tr = tt(info, it.trees, null);                                  // 나무가 오솔길 양쪽에 차례로 돋음 (가까운 것부터)
    if (tr != null && u > 0.9) {
      const Rt = M.rng(41);
      for (let i = 0; i < 26; i++) {
        const rr = 0.12 + (i / 26) * 0.86, side = i % 2 ? 1 : -1, c = 0.5 + side * (0.06 + Rt() * 0.16) + (Rt() - 0.5) * 0.02, [x, y] = P(c, rr), sc = M.lerp(0.28, 1.25, rr);
        const g = E.outBack(seg(age, tr + (1 - rr) * 1.2 + Rt() * 0.2, tr + (1 - rr) * 1.2 + 0.6)); if (g <= 0) continue;
        const hh = 90 * sc * g; chalk(ctx, 'rgba(239,232,216,0.9)', Math.max(1.5, 3 * sc));
        ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - hh); ctx.moveTo(x - hh * 0.32, y - hh * 0.35); ctx.lineTo(x, y - hh); ctx.lineTo(x + hh * 0.32, y - hh * 0.35);
        ctx.moveTo(x - hh * 0.24, y - hh * 0.62); ctx.lineTo(x, y - hh * 1.02); ctx.lineTo(x + hh * 0.24, y - hh * 0.62); ctx.stroke(); ctx.shadowBlur = 0;
      }
    }
    const tw = tt(info, it.walk, null);                                   // 걷는 빛 (사람)
    if (tw != null && age > tw && u > 0.9) {
      const v = M.clamp((age - tw) / (it.wdur || 6)), [x, y] = along(PATH, v * 0.85 + (it.w0 || 0)), sc = M.lerp(1.0, 0.4, v);
      glow(ctx, x, y - 30 * sc, 60 * sc, 0.6); chalk(ctx, GOLD, 3.5 * sc); stick(ctx, x, y, 80 * sc, t * 7, 0, 1); ctx.shadowBlur = 0;
    }
    ctx.restore();
  };
  X.SELF.nxg7_terrain = 0.01;

  // ================================================================ 191 (k207) AGI 로 가는 디딤돌: 어두운 물 위 돌이 가까운 것부터 켜지고 빛이 건너뜀, 지평선 끝 AGI
  D.nxg7_stones = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ts = tt(info, it.step, 2), tg = tt(info, it.agi, 1.5), hz = it.hz == null ? -250 : it.hz, a = Math.min(1, age / 0.6);
    const N = 7, S = []; for (let i = 0; i < N; i++) { const r = i / (N - 1), z = M.lerp(1, 6, r); S.push([Math.sin(i * 1.3) * (it.sx || 150) / z * 2.2, hz + (it.K || 520) / z, (it.sw || 240) / z]); }
    const ga = seg(age, tg, tg + 1.0);
    ctx.save(); ctx.globalAlpha *= a;
    const sky = ctx.createLinearGradient(0, hz - 300, 0, hz + 60); sky.addColorStop(0, 'rgba(255,214,150,0)'); sky.addColorStop(1, `rgba(255,214,150,${0.05 + 0.08 * ga})`); ctx.fillStyle = sky; ctx.fillRect(-1100, hz - 300, 2200, 360);
    ctx.strokeStyle = 'rgba(214,226,236,0.35)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(-1100, hz); ctx.lineTo(1100, hz); ctx.stroke();
    for (let j = 0; j < 9; j++) { const y = hz + 20 + Math.pow(j / 8, 1.8) * 620, A = 0.05 + 0.08 * (j / 8); ctx.strokeStyle = `rgba(127,179,200,${A})`; ctx.beginPath(); for (let x = -1000; x <= 1000; x += 40) { const yy = y + Math.sin(x * 0.01 + t * 1.2 + j) * (2 + j); x === -1000 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); } ctx.stroke(); }   // 물결
    const sx = S[N - 1][0], ox = sx * 0.4, oy = hz - 40;                  // AGI 빛 (지평선)
    glow(ctx, ox, oy, 180 + 80 * ga, 0.35 + 0.35 * ga); glow(ctx, ox, oy, 26 + 10 * ga, 1, '255,246,220');
    const refl = ctx.createLinearGradient(0, hz, 0, hz + 420); refl.addColorStop(0, `rgba(255,214,140,${0.25 + 0.3 * ga})`); refl.addColorStop(1, 'rgba(255,214,140,0)');
    ctx.fillStyle = refl; ctx.beginPath(); ctx.moveTo(ox - 8, hz); ctx.lineTo(ox + 8, hz); ctx.lineTo(ox + 60, hz + 420); ctx.lineTo(ox - 60, hz + 420); ctx.closePath(); ctx.fill();
    for (let i = N - 1; i >= 0; i--) {                                   // 돌 (먼 것부터 그림)
      const [x, y, w] = S[i], on = seg(age, ts + i * 0.32, ts + i * 0.32 + 0.4), ap = seg(age, 0.2 + (N - 1 - i) * 0.05, 0.6 + (N - 1 - i) * 0.05);
      ctx.save(); ctx.globalAlpha *= ap;
      if (on > 0) { glow(ctx, x, y, w * 1.4, 0.45 * on); const q = ((age - ts - i * 0.32) * 0.6) % 1; ctx.strokeStyle = `rgba(232,199,90,${0.5 * (1 - q) * on})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(x, y, w * (1 + q * 0.8), w * 0.22 * (1 + q * 0.8), 0, 0, TAU); ctx.stroke(); }
      ctx.fillStyle = 'rgba(30,34,42,0.95)'; ctx.beginPath(); ctx.ellipse(x, y, w, w * 0.24, 0, 0, TAU); ctx.fill();
      ctx.strokeStyle = on > 0 ? `rgba(232,199,90,${0.5 + 0.5 * on})` : 'rgba(239,232,216,0.75)'; ctx.lineWidth = Math.max(1.5, w * 0.02); ctx.stroke();
      ctx.restore();
      if (i === 0) { ctx.save(); ctx.translate(x, y - 70); ctx.scale(0.42, 0.42); globe(ctx, 150, t, ap); ctx.restore(); }   // 첫 돌 위의 작은 세계 (월드 모델)
    }
    if (age > ts) {                                                       // 빛이 돌을 건너뜀
      const q = (age - ts) / 0.32, i0 = Math.min(N - 2, Math.floor(q)), f = q >= N - 1 ? 1 : q - i0, [x0, y0, w0] = S[i0], [x1, y1, w1] = S[Math.min(N - 1, i0 + 1)];
      const x = M.lerp(x0, x1, f), y = M.lerp(y0, y1, f) - Math.sin(f * Math.PI) * 60 * (w0 / 240) - 30 * (M.lerp(w0, w1, f) / 240), s = M.lerp(w0, w1, f) / 240;
      if (q < N + 1) { glow(ctx, x, y, 50 * s + 10, 0.8); glow(ctx, x, y, 10 * s + 3, 1, '255,246,220'); }
    }
    ctx.restore();
  };
  X.SELF.nxg7_stones = 0.01;

  // ================================================================ 192 (k208) 실사 위: 스케일링 손잡이를 끝까지 밀고(금빛 막대가 꼭대기까지) · 붉은 천장에 돌파구 한두 개
  D.nxg7_gauge = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tm = tt(info, it.max, 1), tb = tt(info, it.brk, 3), H = it.h || 420, cw = it.cw || 520, cy = it.cy == null ? -H - 70 : it.cy;
    const f = M.lerp(0.18, 1, E.inOutCubic(seg(age, tm, tm + 1.3))), a = Math.min(1, age / 0.6), jit = f > 0.98 ? Math.sin(t * 30) * 2 : 0;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.fillStyle = 'rgba(10,11,14,0.65)'; rrect(ctx, -44, -H - 10, 88, H + 20, 18); ctx.fill();
    ctx.strokeStyle = 'rgba(243,239,230,0.95)'; ctx.lineWidth = 3; rrect(ctx, -34, -H, 68, H, 12); ctx.stroke();
    for (let i = 1; i < 10; i++) { const y = -H * i / 10; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-34, y); ctx.lineTo(-20, y); ctx.stroke(); }
    const g = ctx.createLinearGradient(0, 0, 0, -H); g.addColorStop(0, 'rgba(232,199,90,0.85)'); g.addColorStop(1, 'rgba(255,236,190,1)');
    ctx.fillStyle = g; ctx.shadowBlur = 20; ctx.shadowColor = 'rgba(232,199,90,0.9)'; rrect(ctx, -26, -H * f + 8 + jit, 52, H * f - 16, 8); ctx.fill(); ctx.shadowBlur = 0;
    ctx.fillStyle = LIGHT; rrect(ctx, -52, -H * f - 10 + jit, 104, 22, 8); ctx.fill();                 // 손잡이
    const pc = E.inOutSine(seg(age, 0.3, 1.1));                           // 붉은 천장
    ctx.strokeStyle = RED; ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(208,101,91,0.9)';
    const gaps = [[-0.18, tb], [0.22, tb + 0.7]].map(([gx, tt2]) => [gx * cw, E.outCubic(seg(age, tt2, tt2 + 0.5)), tt2]);
    const xs = [-cw / 2, ...gaps.flatMap(([gx, o]) => [gx - 40 * o, gx + 40 * o]), cw / 2];
    for (let i = 0; i < xs.length; i += 2) { const xa = xs[i], xb = Math.min(xs[i + 1], -cw / 2 + cw * pc); if (xb > xa) { ctx.beginPath(); ctx.moveTo(xa, cy); ctx.lineTo(xb, cy); ctx.stroke(); } }
    ctx.shadowBlur = 0;
    gaps.forEach(([gx, o, t2]) => {                                     // 돌파구: 천장이 뚫리고 빛이 위로 쏟아짐
      if (o <= 0) return;
      const ray = ctx.createLinearGradient(0, cy, 0, cy - 360); ray.addColorStop(0, `rgba(255,236,190,${0.6 * o})`); ray.addColorStop(1, 'rgba(255,236,190,0)');
      ctx.fillStyle = ray; ctx.beginPath(); ctx.moveTo(gx - 36 * o, cy); ctx.lineTo(gx + 36 * o, cy); ctx.lineTo(gx + 110 * o, cy - 360); ctx.lineTo(gx - 110 * o, cy - 360); ctx.closePath(); ctx.fill();
      glow(ctx, gx, cy, 80 * o, 0.9 * o, '255,246,220');
      const R = M.rng(Math.round(gx)); for (let i = 0; i < 10; i++) { const s = age - t2, d = 30 + s * 160 * (0.6 + R()), an = -Math.PI / 2 + (R() - 0.5) * 2.2; if (s > 1.4) break;
        ctx.fillStyle = `rgba(208,101,91,${1 - s / 1.4})`; ctx.fillRect(gx + Math.cos(an) * d, cy + Math.sin(an) * d + s * s * 80, 6, 6); }
    });
    ctx.restore();
  };
  X.SELF.nxg7_gauge = 0.01;

  // ================================================================ 193 (k209) 크기는 퍼즐의 전부인가, 한 조각인가
  const piece = (ctx, x, y, w, h, tabs) => {                          // tabs = [위, 오른쪽, 아래, 왼쪽] (1 볼록 · -1 오목 · 0 평평)
    const r = Math.min(w, h) * 0.13;
    const side = (ax, ay, bx, by, tb) => {
      if (!tb) { ctx.lineTo(bx, by); return; }
      const dx = bx - ax, dy = by - ay, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, nx = uy * tb, ny = -ux * tb, m0 = 0.38, m1 = 0.62;
      ctx.lineTo(ax + dx * m0, ay + dy * m0);
      ctx.bezierCurveTo(ax + dx * m0 + nx * r * 0.2, ay + dy * m0 + ny * r * 0.2, ax + dx * 0.3 + nx * r * 2, ay + dy * 0.3 + ny * r * 2, ax + dx * 0.5 + nx * r * 2, ay + dy * 0.5 + ny * r * 2);
      ctx.bezierCurveTo(ax + dx * 0.7 + nx * r * 2, ay + dy * 0.7 + ny * r * 2, ax + dx * m1 + nx * r * 0.2, ay + dy * m1 + ny * r * 0.2, ax + dx * m1, ay + dy * m1);
      ctx.lineTo(bx, by);
    };
    ctx.beginPath(); ctx.moveTo(x, y); side(x, y, x + w, y, tabs[0]); side(x + w, y, x + w, y + h, tabs[1]); side(x + w, y + h, x, y + h, tabs[2]); side(x, y + h, x, y, tabs[3]); ctx.closePath();
  };
  D.nxg7_puzzle = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ts = tt(info, it.split, 2), ta = tt(info, it.all, 3), tp = tt(info, it.part, 4), fw = it.fw || 520, fh = it.fh || 400, gx = it.gx || 380;
    const sp = E.inOutCubic(seg(age, ts, ts + 1.0)), pa = seg(age, ta, ta + 0.6), pp = seg(age, tp, tp + 0.8), a = Math.min(1, age / 0.6);
    const gold = (on) => { ctx.fillStyle = `rgba(232,199,90,${0.20 + 0.25 * on})`; ctx.fill(); ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.shadowBlur = 16 + 14 * on; ctx.shadowColor = 'rgba(232,199,90,0.9)'; ctx.stroke(); ctx.shadowBlur = 0; };
    ctx.save(); ctx.globalAlpha *= a;
    if (sp < 1) {                                                        // 가운데 한 조각 '크기' (누구도 버리지 않음)
      ctx.save(); ctx.globalAlpha *= 1 - sp; const bob = Math.sin(t * 1.4) * 6;
      const sc0 = 1 + 0.06 * Math.sin(t * 1.1); ctx.translate(0, bob); ctx.scale(sc0, sc0);
      glow(ctx, 0, 0, 380, 0.35); piece(ctx, -210, -160, 420, 320, [1, -1, 1, -1]); gold(0.6);
      say(ctx, '크기', 0, 38, { font: 'serif', size: 110, color: LIGHT }); ctx.restore();
    }
    if (sp > 0) {
      ctx.save(); ctx.globalAlpha *= sp;
      chalk(ctx, 'rgba(239,232,216,0.5)', 3); ctx.beginPath(); ctx.moveTo(0, -fh / 2 - 30); ctx.lineTo(0, -fh / 2 - 30 + (fh + 60) * sp); ctx.stroke(); ctx.shadowBlur = 0;   // 갈림 선
      const L = -gx, Rx = gx;
      ctx.strokeStyle = 'rgba(239,232,216,0.45)'; ctx.lineWidth = 2; ctx.strokeRect(L - fw / 2, -fh / 2, fw, fh); ctx.strokeRect(Rx - fw / 2, -fh / 2, fw, fh);
      piece(ctx, L - fw / 2 + 16, -fh / 2 + 16, fw - 32, fh - 32, [0, 0, 0, 0]); gold(pa);          // 왼쪽: 크기가 전부
      say(ctx, '크기', L, 30, { font: 'serif', size: 96, color: LIGHT });
      const cw = (fw - 32) / 2, ch = (fh - 32) / 2, x0 = Rx - fw / 2 + 16, y0 = -fh / 2 + 16;          // 오른쪽: 크기는 네 조각 중 하나
      const TB = [[0, 1, -1, 0], [0, 0, 1, -1], [1, -1, 0, 0], [-1, 0, 0, 1]];
      [[0, 0], [1, 0], [0, 1], [1, 1]].forEach(([c, r], i) => {
        const x = x0 + c * cw, y = y0 + r * ch;
        piece(ctx, x + 6, y + 6, cw - 12, ch - 12, TB[i]);
        if (i === 0) { gold(pp); say(ctx, '크기', x + cw / 2, y + ch / 2 + 20, { font: 'serif', size: 56, color: LIGHT }); }
        else { const q = seg(age, tp + 0.2 + i * 0.25, tp + 0.6 + i * 0.25); ctx.save(); ctx.setLineDash([10, 9]); ctx.strokeStyle = `rgba(239,232,216,${0.25 + 0.55 * q})`; ctx.lineWidth = 3; ctx.stroke(); ctx.restore();
          if (q > 0) say(ctx, '?', x + cw / 2, y + ch / 2 + 22, { font: 'serif', size: 64, color: `rgba(232,199,90,${q})` }); }
      });
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg7_puzzle = 0.01;

  // ================================================================ 194 (k210) AI 가 AI 연구를: 빛이 나선을 그리며 오르고 고리마다 연구 쪽지를 남김 → 빨라짐 → 붉은 벽을 뚫음
  D.nxg7_spiral = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, t0 = tt(info, it.start, 1), tf = tt(info, it.fast, 4), tw = tt(info, it.wall, 3), tb = tt(info, it.brk, 6);
    const rx = it.rx || 230, ry = it.ry || 58, y0 = it.y0 || 300, wy = it.wy == null ? -300 : it.wy, ww = it.ww || 760, a = Math.min(1, age / 0.6);
    const s = Math.max(0, age - t0), fastA = Math.max(0, age - tf), nl = it.nl || 4;
    const ph = s * 3.2 + fastA * fastA * 2.5;                              // 고리 각 (빨라짐)
    const yAt = (p) => y0 - (y0 - wy - 40) * Math.min(1, p / (TAU * nl)), brk = seg(age, tb, tb + 0.6);
    ctx.save(); ctx.globalAlpha *= a;
    const pw = E.inOutSine(seg(age, tw, tw + 0.8));                          // 붉은 벽 (크기의 벽)
    if (pw > 0) { ctx.strokeStyle = RED; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(208,101,91,0.9)';
      const gap = 70 * E.outBack(brk);
      ctx.beginPath(); ctx.moveTo(-ww / 2, wy); ctx.lineTo(Math.min(-gap, -ww / 2 + ww * pw), wy); if (-ww / 2 + ww * pw > gap) { ctx.moveTo(gap, wy); ctx.lineTo(-ww / 2 + ww * pw, wy); } ctx.stroke(); ctx.shadowBlur = 0; }
    if (s > 0) {
      const steps = Math.floor(ph / 0.08), from = Math.max(0, steps - 600);
      ctx.lineWidth = 3;
      for (let i = from + 1; i <= steps; i++) {                            // 지나온 나선 (오래될수록 흐림)
        const p0 = (i - 1) * 0.08, p1 = i * 0.08, al = 0.15 + 0.75 * Math.pow((i - from) / Math.max(1, steps - from), 2);
        ctx.strokeStyle = Math.sin(p1) > 0 ? `rgba(160,206,224,${al})` : `rgba(160,206,224,${al * 0.4})`; ctx.lineWidth = Math.sin(p1) > 0 ? 4 : 2.5;
        ctx.beginPath(); ctx.moveTo(Math.cos(p0) * rx, yAt(p0) + Math.sin(p0) * ry); ctx.lineTo(Math.cos(p1) * rx, yAt(p1) + Math.sin(p1) * ry); ctx.stroke();
      }
      for (let l = 1; l <= Math.floor(ph / TAU); l++) {                  // 고리마다 남은 연구 쪽지
        const p = l * TAU - 0.4, x = Math.cos(p) * rx, y = yAt(p) + Math.sin(p) * ry, q = Math.min(1, (ph - l * TAU) * 1.5 + 0.3);
        ctx.save(); ctx.globalAlpha *= q; ctx.translate(x + 26, y - 6); ctx.rotate(-0.12);
        ctx.fillStyle = 'rgba(239,232,216,0.22)'; ctx.fillRect(-26, -34, 52, 68); ctx.strokeStyle = 'rgba(243,239,230,0.98)'; ctx.lineWidth = 2.5; ctx.strokeRect(-26, -34, 52, 68);
        for (let j = 0; j < 5; j++) { ctx.beginPath(); ctx.moveTo(-17, -22 + j * 11); ctx.lineTo(j === 4 ? 2 : 17, -22 + j * 11); ctx.stroke(); } ctx.restore();
      }
      let hx = Math.cos(ph) * rx, hy = yAt(ph) + Math.sin(ph) * ry;
      if (age > tb) { const e = E.outCubic(seg(age, tb, tb + 1.4)); hx = M.lerp(hx, 0, Math.min(1, e * 1.6)); hy = M.lerp(hy, wy - 260, e); }   // 벽을 뚫고 위로
      glow(ctx, hx, hy, 110, 0.8); glow(ctx, hx, hy, 24, 1, '255,246,220');
      if (brk > 0) { const ray = ctx.createLinearGradient(0, wy, 0, wy - 420); ray.addColorStop(0, `rgba(255,236,190,${0.55 * brk})`); ray.addColorStop(1, 'rgba(255,236,190,0)');
        ctx.fillStyle = ray; ctx.beginPath(); ctx.moveTo(-60, wy); ctx.lineTo(60, wy); ctx.lineTo(200, wy - 420); ctx.lineTo(-200, wy - 420); ctx.closePath(); ctx.fill(); }
    }
    ctx.restore();
  };
  X.SELF.nxg7_spiral = 0.01;

  // ================================================================ 195 (k211) 다음 칸으로 가려면 다시 10배: 칩 1개 → 10개 → 100개 자리(점선)가 금빛 알갱이로 차오름
  D.nxg7_blocks = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tn = tt(info, it.next, 3), tf = tt(info, it.fill, 3.5), cs = it.cs || 40, a = Math.min(1, age / 0.6);
    const fillP = E.inOutSine(seg(age, tf, tf + 3.0)), gp = cs + 6;
    ctx.save(); ctx.globalAlpha *= a;
    const cell = (x, y, on, est) => {                                    // 칩 하나 (작은 사각 + 다리)
      if (est) { ctx.save(); ctx.setLineDash([5, 5]); ctx.strokeStyle = 'rgba(239,232,216,0.45)'; ctx.lineWidth = 1.5; ctx.strokeRect(x - cs / 2, y - cs / 2, cs, cs); ctx.restore(); }
      if (on > 0) { ctx.save(); ctx.globalAlpha *= on; ctx.fillStyle = 'rgba(232,199,90,0.35)'; ctx.fillRect(x - cs / 2, y - cs / 2, cs, cs); ctx.strokeStyle = GOLD; ctx.lineWidth = 2.5; ctx.strokeRect(x - cs / 2, y - cs / 2, cs, cs);
        ctx.fillStyle = 'rgba(255,236,190,0.9)'; ctx.fillRect(x - cs * 0.18, y - cs * 0.18, cs * 0.36, cs * 0.36); ctx.restore(); }
    };
    const b1 = it.x1 || -620, b2 = it.x2 || -380, b3 = it.x3 || 260;
    cell(b1, -cs / 2, seg(age, 0.2, 0.6), false);                          // 1
    for (let i = 0; i < 10; i++) cell(b2 + (i % 2) * gp - gp / 2, -cs / 2 - Math.floor(i / 2) * gp, seg(age, 0.5 + i * 0.06, 0.9 + i * 0.06), false);   // 10
    const ap = seg(age, tn, tn + 0.8);
    for (let i = 0; i < 100; i++) {                                        // 100 자리: 점선 → 아래부터 금빛으로 참
      const c = i % 10, r = Math.floor(i / 10), x = b3 + (c - 4.5) * gp, y = -cs / 2 - r * gp;
      if (ap <= 0) break; ctx.save(); ctx.globalAlpha *= ap; cell(x, y, M.clamp(fillP * 100 - i), true); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg7_blocks = 0.01;

  // ================================================================ 198 (k217) 들판의 건물들 (작은 원근 상자, 창에 불)
  D.nxg7_bldgs = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tl = tt(info, it.lit, 1), n = it.n || 4, bw = it.bw || 90, bh = it.bh || 60, dep = it.dep || 26, a = Math.min(1, age / 0.6);
    ctx.save(); ctx.globalAlpha *= a;
    for (let i = 0; i < n; i++) {
      const x = (i - (n - 1) / 2) * (bw + 26), y = (i % 2) * 14, r = E.outCubic(seg(age, tl + i * 0.12, tl + i * 0.12 + 0.6)); if (r <= 0) continue;
      const h = bh * r; ctx.save(); ctx.translate(x, y);
      ctx.fillStyle = 'rgba(26,30,40,0.92)'; ctx.strokeStyle = 'rgba(243,239,230,0.9)'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(-bw / 2, 0); ctx.lineTo(-bw / 2, -h); ctx.lineTo(bw / 2, -h); ctx.lineTo(bw / 2, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-bw / 2, -h); ctx.lineTo(-bw / 2 + dep, -h - dep * 0.5); ctx.lineTo(bw / 2 + dep, -h - dep * 0.5); ctx.lineTo(bw / 2, -h); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(bw / 2, 0); ctx.lineTo(bw / 2 + dep, -dep * 0.5); ctx.lineTo(bw / 2 + dep, -h - dep * 0.5); ctx.lineTo(bw / 2, -h); ctx.closePath(); ctx.fill(); ctx.stroke();
      if (r > 0.8) for (let c = 0; c < 5; c++) for (let rw = 0; rw < 2; rw++) { const on = 0.6 + 0.4 * Math.sin(t * 2 + c + i * 3 + rw); ctx.fillStyle = `rgba(255,214,140,${0.9 * on})`; ctx.shadowBlur = 8; ctx.shadowColor = 'rgba(255,200,120,0.9)'; ctx.fillRect(-bw / 2 + 8 + c * (bw - 16) / 5, -h + 12 + rw * 22, (bw - 16) / 5 - 6, 8); }
      ctx.shadowBlur = 0; ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg7_bldgs = 0.01;

  // ================================================================ 201 (k220) 이 모든 계산을 떠받치는 칩: 칩 속 길(배선)이 도시의 길처럼 가운데부터 불이 켜짐
  D.nxg7_die = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tl = tt(info, it.lit, 1), S = it.size || 520, a = Math.min(1, age / 0.6), dr = E.inOutSine(seg(age, 0, 1.0));
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, 0, S * 1.1, 0.12 + 0.18 * seg(age, tl, tl + 1.5));
    ctx.fillStyle = 'rgba(14,16,22,0.95)'; rrect(ctx, -S / 2, -S / 2, S, S, 18); ctx.fill();
    chalk(ctx, 'rgba(239,232,216,0.95)', 4); ctx.save(); ctx.beginPath(); ctx.rect(-S, -S, S * 2 * dr, S * 2); ctx.clip();
    rrect(ctx, -S / 2, -S / 2, S, S, 18); ctx.stroke();
    for (let i = 0; i < 12; i++) { const p = -S / 2 + 30 + i * (S - 60) / 11; [[p, -S / 2, p, -S / 2 - 34], [p, S / 2, p, S / 2 + 34], [-S / 2, p, -S / 2 - 34, p], [S / 2, p, S / 2 + 34, p]].forEach(([x0, y0, x1, y1]) => { ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); }); }
    ctx.restore(); ctx.shadowBlur = 0;
    const R = M.rng(88), G = 16, cell = (S - 80) / G;                        // 격자 길 (가운데부터 불)
    for (let i = 0; i <= G; i++) for (const hor of [true, false]) {
      const p = -S / 2 + 40 + i * cell, d = Math.abs(i - G / 2) / (G / 2), on = seg(age, tl + d * 1.2 + R() * 0.3, tl + d * 1.2 + 0.6);
      if (R() < 0.35) continue;
      ctx.strokeStyle = `rgba(232,199,90,${0.12 + 0.75 * on})`; ctx.lineWidth = 2; ctx.shadowBlur = 10 * on; ctx.shadowColor = 'rgba(232,199,90,0.9)';
      const a0 = -S / 2 + 40 + Math.floor(R() * 4) * cell, a1 = S / 2 - 40 - Math.floor(R() * 4) * cell;
      ctx.beginPath(); if (hor) { ctx.moveTo(a0, p); ctx.lineTo(a1, p); } else { ctx.moveTo(p, a0); ctx.lineTo(p, a1); } ctx.stroke();
    }
    ctx.shadowBlur = 0;
    for (let i = 0; i < 18; i++) { const x = -S / 2 + 40 + Math.floor(R() * G) * cell, y = -S / 2 + 40 + Math.floor(R() * G) * cell, d = Math.hypot(x, y) / (S / 2), on = seg(age, tl + d * 1.2, tl + d * 1.2 + 0.5);   // 작은 블록 = 불 켜진 건물
      ctx.fillStyle = `rgba(255,214,140,${0.15 + 0.8 * on * (0.75 + 0.25 * Math.sin(t * 3 + i))})`; ctx.fillRect(x + 4, y + 4, cell * 1.6 - 8, cell - 8); }
    glow(ctx, 0, 0, 90, 0.5 * seg(age, tl, tl + 0.8)); ctx.fillStyle = `rgba(255,236,190,${0.9 * seg(age, tl, tl + 0.8)})`; ctx.fillRect(-cell, -cell, cell * 2, cell * 2);
    ctx.restore();
  };
  X.SELF.nxg7_die = 0.01;
})();
