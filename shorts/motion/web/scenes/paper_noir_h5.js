// 오픈AI 편 대본 v2.2 (2026-11-11) — 화면 h5 전용 맞춤 그림 조각 (이름은 반드시 nxh5_ 로 시작, eps/_oa_vis_h5.py 에서 I("nxh5_이름", …)).
// 공통 조각은 paper_noir.js · 구간 조각은 paper_noir_g*.js · h*.js (고치지 않고 이름 그대로 부름).
//   nxh5_pass   풀이 낱말 하나 = 신경망 전체를 한 번 훑는 빛 · 낱말이 위 줄에 하나씩 쌓이고 오른쪽 계산 눈금(번개)이 한 칸씩 참
//   nxh5_jump   한 번에 뛰어오르기(붉은 점선 포물선이 벼랑에 못 미쳐 떨어짐) ↔ 같은 높이를 작은 계단으로 (금빛 점이 한 칸씩 오름)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', LIGHT = '#f3efe6', RED = '#d0655b', GRAY = '#a7a296';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const glow = (ctx, x, y, r, a, rgb = '255,226,160') => {
    if (a <= 0 || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const chalk = (ctx, col = 'rgba(239,232,216,0.92)', w = 4) => { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };

  // ---------------------------------------------------------------- 풀이 낱말 하나마다 신경망 전체가 한 번 돔
  // it: (x,y) = 신경망 가운데 · w h · layers [점 수…] · at(cue|초) 첫 낱말 · every 낱말 사이 초 · fast(cue|초) 이후 every2 로 빨라짐
  //     toks [낱말…] (위 줄, 신경망 위 ty 에 왼→오) · ty · meter [x, y(바닥), 높이] 계산 눈금 · cells 눈금 칸 수 · bolt(cue|초) 번개 표시
  D.nxh5_pass = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 760, h = it.h || 380, L = it.layers || [4, 7, 7, 7, 4], a0 = E.outCubic(seg(age, 0, 0.8));
    const ta = tt(info, it.at, 0.6), ev = it.every || 0.9, tf = tt(info, it.fast, 1e9), ev2 = it.every2 || 0.35;
    const words = it.toks || ['풀이', '한', '줄', '씩', '…'], ty = it.ty == null ? -h / 2 - 120 : it.ty, sweep = it.sweep || 0.55;
    // i 번째 낱말이 시작되는 시각
    const tok = []; let tc = ta;
    for (let i = 0; i < 60; i++) { tok.push(tc); tc += tc >= tf ? ev2 : ev; }
    const done = tok.filter((s) => age >= s + sweep).length;
    const R = M.rng(it.seed || 3);
    const nodes = L.map((n, li) => Array.from({ length: n }, (_, j) => [-w / 2 + (li / (L.length - 1)) * w, (n === 1 ? 0 : -h / 2 + (j / (n - 1)) * h) + (R() - 0.5) * 18]));
    ctx.save(); ctx.globalAlpha *= a0;
    // 지금 훑는 빛의 위치
    let bx = null, bu = 0;
    for (let i = 0; i < tok.length; i++) { const u = seg(age, tok[i], tok[i] + sweep); if (u > 0 && u < 1) { bx = -w / 2 + u * w; bu = u; } }
    // 선
    for (let li = 0; li < L.length - 1; li++) for (const p of nodes[li]) for (const q of nodes[li + 1]) {
      const mx = (p[0] + q[0]) / 2, on = bx == null ? 0 : Math.max(0, 1 - Math.abs(mx - bx) / 120);
      ctx.strokeStyle = on > 0 ? `rgba(255,224,150,${0.12 + 0.6 * on})` : 'rgba(200,210,220,0.13)'; ctx.lineWidth = on > 0 ? 1.6 + 1.6 * on : 1.1;
      ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke();
    }
    // 점
    nodes.forEach((col) => col.forEach((p) => {
      const on = bx == null ? 0 : Math.max(0, 1 - Math.abs(p[0] - bx) / 70);
      if (on > 0) glow(ctx, p[0], p[1], 34, 0.55 * on);
      ctx.fillStyle = on > 0.2 ? GOLD : 'rgba(239,232,216,0.75)'; ctx.beginPath(); ctx.arc(p[0], p[1], 7 + 3 * on, 0, TAU); ctx.fill();
    }));
    if (bx != null) {                                                   // 훑는 빛 띠
      ctx.save(); ctx.globalCompositeOperation = 'screen';
      const g = ctx.createLinearGradient(bx - 90, 0, bx + 30, 0); g.addColorStop(0, 'rgba(255,220,150,0)'); g.addColorStop(0.8, `rgba(255,226,160,${0.22 * Math.sin(bu * Math.PI)})`); g.addColorStop(1, 'rgba(255,220,150,0)');
      ctx.fillStyle = g; ctx.fillRect(bx - 90, -h / 2 - 40, 120, h + 80); ctx.restore();
    }
    // 위 줄: 끝난 낱말이 하나씩 (나오는 낱말은 금빛, 앞 낱말은 미색)
    const shown = Math.min(done, words.length);
    let x = -w / 2;
    for (let i = 0; i < shown; i++) {
      const s = words[i], sz = it.ws || 46, ww = (X.measure ? X.measure(ctx, s, { font: 'hand', size: sz }) : s.length * sz * 0.9) + 26;
      const ap = seg(age, tok[i] + sweep, tok[i] + sweep + 0.3);
      ctx.save(); ctx.globalAlpha *= ap;
      X.text(ctx, s, x + ww / 2, ty + (1 - ap) * 14, { font: 'hand', size: sz, color: i === shown - 1 ? GOLD : LIGHT });
      ctx.restore(); x += ww;
    }
    if (shown && shown < 60 && done >= words.length) {                  // 낱말이 다 나오면 '…' 가 이어서 깜빡임
      ctx.save(); ctx.globalAlpha *= 0.5 + 0.5 * Math.sin(t * 6); X.text(ctx, '…', x + 30, ty, { font: 'serif', size: 46, color: GOLD }); ctx.restore();
    }
    // 오른쪽: 계산 눈금 (낱말 하나 = 한 칸)
    if (it.meter) {
      const [mx, my, mh] = it.meter, n = it.cells || 14, ch = mh / n, fill = Math.min(n, done);
      chalk(ctx, 'rgba(239,232,216,0.6)', 3); ctx.strokeRect(mx - 50, my - mh, 100, mh); ctx.shadowBlur = 0;
      for (let i = 0; i < fill; i++) {
        const ap = seg(age, tok[i] + sweep, tok[i] + sweep + 0.25), y = my - (i + 1) * ch;
        ctx.fillStyle = `rgba(232,199,90,${0.25 + 0.6 * ap})`; ctx.fillRect(mx - 44, y + 3, 88, ch - 6);
        if (ap < 1) glow(ctx, mx, y + ch / 2, 60, 0.5 * (1 - ap));
      }
      const tb = tt(info, it.bolt, 1e9), bu2 = seg(age, tb, tb + 0.6);
      if (bu2 > 0) {                                                    // 번개: 눈금 위
        ctx.save(); ctx.globalAlpha *= bu2; chalk(ctx, GOLD, 6);
        const bx0 = mx, by0 = my - mh - 30;
        ctx.beginPath(); ctx.moveTo(bx0 + 18, by0 - 70); ctx.lineTo(bx0 - 14, by0 - 20); ctx.lineTo(bx0 + 10, by0 - 20); ctx.lineTo(bx0 - 18, by0 + 34); ctx.stroke();
        glow(ctx, bx0, by0 - 18, 90, 0.35 * (0.7 + 0.3 * Math.sin(t * 9))); ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxh5_pass = 0.01;

  // ---------------------------------------------------------------- 한 번에 뛰기 ↔ 작은 걸음
  // it: (x,y) = 바닥 가운데 · H 벼랑 높이 · gap 두 그림 사이 · jump(cue|초) 왼쪽 한 번에 뛰기 · steps(cue|초) 오른쪽 계단 · n 계단 수
  D.nxh5_jump = (ctx, it, k, age, info) => {
    const H = it.H || 380, G = it.gap || 820, n = it.n || 6, a0 = E.outCubic(seg(age, 0, 0.7)), t = info ? info.t : age;
    const tj = tt(info, it.jump, 0.6), ts = tt(info, it.steps, 2.2);
    ctx.save(); ctx.globalAlpha *= a0;
    // 바닥과 두 벼랑
    chalk(ctx, 'rgba(239,232,216,0.55)', 3); ctx.beginPath(); ctx.moveTo(-G / 2 - 330, 0); ctx.lineTo(G / 2 + 330, 0); ctx.stroke();
    [-G / 2, G / 2].forEach((cx) => {
      chalk(ctx, 'rgba(239,232,216,0.9)', 4); ctx.beginPath(); ctx.moveTo(cx + 40, 0); ctx.lineTo(cx + 40, -H); ctx.lineTo(cx + 300, -H); ctx.stroke();
      ctx.save(); ctx.globalAlpha *= 0.5 + 0.5 * Math.sin(t * 2); ctx.shadowBlur = 0; glow(ctx, cx + 200, -H - 20, 60, 0.4); ctx.restore();
      X.text(ctx, '답', cx + 200, -H - 40, { font: 'serif', size: 48, color: GOLD });
    });
    // 왼쪽: 한 번에 뛰기 — 점선 포물선이 벼랑 끝에 못 미치고 떨어짐
    const ju = seg(age, tj, tj + 1.6);
    if (ju > 0) {
      const sx = -G / 2 - 280, ex = -G / 2 + 30, pts = [];
      for (let i = 0; i <= 40; i++) { const u = i / 40; if (u > ju) break; const x = M.lerp(sx, ex, u), y = -4 * (H * 0.82) * u * (1 - u) + (u > 0.7 ? (u - 0.7) * 260 : 0); pts.push([x, y]); }
      ctx.save(); ctx.setLineDash([14, 12]); chalk(ctx, RED, 5); ctx.shadowBlur = 0; ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); ctx.stroke(); ctx.restore();
      const p = pts[pts.length - 1]; if (p) { ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(p[0], p[1], 13, 0, TAU); ctx.fill(); }
      if (ju >= 1) { ctx.save(); ctx.globalAlpha *= seg(age, tj + 1.6, tj + 2.0); X.text(ctx, '×', ex - 40, -H * 0.35, { font: 'serif', size: 90, color: RED }); ctx.restore(); }
    }
    // 오른쪽: 작은 계단 — 한 칸씩 그려지고 금빛 점이 오름
    const sw = 260 / n, sh = H / n, x0 = G / 2 - 240;
    for (let i = 0; i < n; i++) {
      const u = seg(age, ts + i * 0.3, ts + i * 0.3 + 0.3); if (u <= 0) break;
      chalk(ctx, 'rgba(239,232,216,0.9)', 4); ctx.beginPath();
      ctx.moveTo(x0 + i * sw, -i * sh); ctx.lineTo(x0 + i * sw, -i * sh - sh * u); if (u >= 1) ctx.lineTo(x0 + (i + 1) * sw, -(i + 1) * sh); ctx.stroke(); ctx.shadowBlur = 0;
      if (u >= 1) { ctx.save(); ctx.globalAlpha *= 0.7; chalk(ctx, 'rgba(232,199,90,0.7)', 2); ctx.shadowBlur = 0; ctx.beginPath(); ctx.moveTo(x0 + i * sw + 8, -(i + 1) * sh - 14); ctx.lineTo(x0 + (i + 1) * sw - 8, -(i + 1) * sh - 14); ctx.stroke(); ctx.restore(); }
    }
    const cu = seg(age, ts + 0.3, ts + 0.3 * n + 0.6), ci = Math.min(n, cu * n);
    if (cu > 0) {
      const i0 = Math.floor(ci), f = ci - i0, px = x0 + Math.min(n, i0 + f) * sw - sw / 2 + (i0 >= n ? sw / 2 : 0), py = -Math.min(n, i0 + (f > 0.5 ? 1 : f * 2)) * sh;
      glow(ctx, px, py - 14, 46, 0.7); ctx.fillStyle = GOLD; ctx.beginPath(); ctx.arc(px, py - 14, 13, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxh5_jump = 0.01;
})();
