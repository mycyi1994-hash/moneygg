// 앤트로픽 편 화면 담당 a 전용 조각 (콜드 오픈 · 1장 '나스닥 앞의 안전 회사' · 2장 '키우면 된다는 확신'): 이름은 모두 nxana_ 로 시작, eps/_an_vis_a.py 에서 씀.
// 공통 조각은 paper_noir.js · 오픈AI 편(paper_noir_g*.js · _h*.js)·엔비디아 편(paper_noir_nv*.js) 조각도 이름 그대로 불러 씀 (고치지 않음).
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. 절대 좌표를 받는 조각은 it.x, it.y 를 빼서 씀. cue 시각은 info.at('이름') (조각 시작 기준 초).
// 끊김 금지 (2026-11-11): 큰 덩어리는 0.3초 넘게 서서히 나타나고, 번쩍임·한 프레임씩 바뀌는 효과 없음 (빛은 천천히 숨 쉬듯).
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease, lerp = M.lerp;
  const GOLD = '#e8c75a', RED = '#d0655b', LIGHT = '#f3efe6', GRAY = '#a7a296';
  const CH = 'rgba(239,232,216,0.92)';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const chalk = (ctx, w, col) => { ctx.strokeStyle = col || CH; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 9; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const glowGold = (ctx, b) => { ctx.shadowBlur = b == null ? 16 : b; ctx.shadowColor = 'rgba(255,212,130,0.85)'; };
  const txt = (ctx, s, x, y, o) => X.text(ctx, s, x, y, Object.assign({ font: 'hand', size: 44, color: LIGHT }, o || {}));
  const lab = (ctx, s, x, y, a, o) => { if (a <= 0) return; ctx.save(); ctx.globalAlpha *= a; txt(ctx, s, x, y, o); ctx.restore(); };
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
    if (a <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${col || '255,236,190'},${a})`); g.addColorStop(1, `rgba(${col || '255,236,190'},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  }
  function along(ps, u) {                                                 // 꺾은선 위 u(0~1) 자리 + 방향
    const L = plen(ps); let d = Math.max(0, Math.min(1, u)) * L;
    for (let i = 1; i < ps.length; i++) {
      const [ax, ay] = ps[i - 1], [bx, by] = ps[i], l = Math.hypot(bx - ax, by - ay);
      if (d <= l || i === ps.length - 1) { const f = l ? Math.min(1, d / l) : 0; return [ax + (bx - ax) * f, ay + (by - ay) * f, Math.atan2(by - ay, bx - ax)]; }
      d -= l;
    }
    return [ps[0][0], ps[0][1], 0];
  }
  // 작은 분필 로봇 (발 가운데 = (x, y), 키 약 120·s). eye: 0~1 붉은 눈빛 · col 선 색
  function robot(ctx, x, y, s, p, o) {
    o = o || {};
    const hw = 34 * s, hh = 28 * s, bw = 46 * s, bh = 44 * s, top = y - 118 * s, step = o.step || 0;
    const legL = Math.sin(step) * 7 * s, legR = -legL;
    const paths = [
      [[x - hw, top], [x + hw, top], [x + hw, top + hh * 2], [x - hw, top + hh * 2], [x - hw, top]],     // 머리
      [[x, top], [x, top - 16 * s]],                                                                       // 더듬이
      [[x - bw, top + hh * 2 + 8 * s], [x + bw, top + hh * 2 + 8 * s], [x + bw, top + hh * 2 + 8 * s + bh], [x - bw, top + hh * 2 + 8 * s + bh], [x - bw, top + hh * 2 + 8 * s]],
      [[x - bw, top + hh * 2 + 18 * s], [x - bw - 18 * s, top + hh * 2 + 46 * s + legL]],                   // 팔
      [[x + bw, top + hh * 2 + 18 * s], [x + bw + 18 * s, top + hh * 2 + 46 * s + legR]],
      [[x - 18 * s, y - 14 * s], [x - 18 * s + legL, y]], [[x + 18 * s, y - 14 * s], [x + 18 * s + legR, y]],  // 다리
    ];
    ctx.save(); chalk(ctx, (o.lw || 3.4) * Math.max(0.6, s), o.col);
    if (o.fill !== false && p > 0.3) { ctx.save(); ctx.shadowBlur = 0; ctx.fillStyle = `rgba(14,15,18,${0.9 * seg(p, 0.3, 0.7)})`; ctx.fillRect(x - hw, top, hw * 2, hh * 2); ctx.fillRect(x - bw, top + hh * 2 + 8 * s, bw * 2, bh); ctx.restore(); }
    drawPaths(ctx, paths, p);
    ctx.restore();
    const ea = (o.eye || 0) * seg(p, 0.7, 1);
    [-1, 1].forEach((sd) => {
      const ex = x + sd * 14 * s, ey = top + hh;
      if (ea > 0) glowDot(ctx, ex, ey, 18 * s, 0.55 * ea, '220,90,80');
      ctx.fillStyle = ea > 0 ? `rgba(240,120,100,${0.4 + 0.6 * ea})` : `rgba(239,232,216,${0.8 * seg(p, 0.6, 1)})`;
      ctx.beginPath(); ctx.arc(ex, ey, 5 * s, 0, TAU); ctx.fill();
    });
    glowDot(ctx, x, top - 18 * s, 10 * s, 0.7 * seg(p, 0.5, 1), o.ant || '255,236,190');
  }
  // 분필 사람 (발 가운데 = (x, y), 키 약 70·s). head 빛 · lamp 등불을 듦 · step 걸음
  function person(ctx, x, y, s, a, o) {
    o = o || {};
    if (a <= 0) return;
    const st = o.step || 0, sw = Math.sin(st) * 8 * s;
    ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 3 * Math.max(0.7, s), o.col);
    ctx.beginPath(); ctx.moveTo(x, y - 52 * s); ctx.lineTo(x, y - 22 * s); ctx.moveTo(x, y - 22 * s); ctx.lineTo(x - 9 * s + sw, y); ctx.moveTo(x, y - 22 * s); ctx.lineTo(x + 9 * s - sw, y);
    ctx.moveTo(x, y - 46 * s); ctx.lineTo(x - 12 * s, y - 30 * s - sw * 0.4);
    if (o.lamp) { ctx.moveTo(x, y - 46 * s); ctx.lineTo(x + 16 * s, y - 50 * s); ctx.lineTo(x + 18 * s, y - 70 * s); }
    else { ctx.moveTo(x, y - 46 * s); ctx.lineTo(x + 12 * s, y - 30 * s + sw * 0.4); }
    ctx.stroke();
    ctx.beginPath(); ctx.arc(x, y - 62 * s, 9 * s, 0, TAU); ctx.stroke();
    ctx.restore();
    if (o.head) glowDot(ctx, x, y - 62 * s, 22 * s, 0.5 * a * o.head, '255,236,190');
    if (o.lamp) { const t = o.t || 0, fl = 0.85 + 0.15 * Math.sin(t * 2.3 + x * 0.05); glowDot(ctx, x + 18 * s, y - 76 * s, 30 * s, 0.75 * a * fl, '255,214,130');
      ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = 'rgba(255,230,170,0.95)'; ctx.beginPath(); ctx.arc(x + 18 * s, y - 76 * s, 4.5 * s, 0, TAU); ctx.fill(); ctx.restore(); }
  }

  // ================================================================ 콜드 오픈
  // ---------------------------------------------------------------- k0 로봇 하나 (처음부터 그려져 있음 · eye 에 붉은 눈빛) · draw 0 = 다 그린 상태
  D.nxana_bot = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, dr = it.draw || 0, p = dr <= 0 ? 1 : E.inOutSine(seg(age, 0, dr)), te = tt(info, it.eye, 99);
    const eye = seg(age, te, te + 0.8) * (0.8 + 0.2 * Math.sin(t * 1.6));
    robot(ctx, 0, 0, it.bs || 1, p, { eye, lw: 3.6 });                  // 크기는 엔진이 it.sc 로 한 번만 키움
    if (it.halo) glowDot(ctx, 0, -100 * (it.bs || 1), 160 * (it.bs || 1), 0.10 * (0.8 + 0.2 * Math.sin(t * 1.1)), '208,101,91');
  };
  X.SELF.nxana_bot = 0.01;

  // ---------------------------------------------------------------- k0 큰 숫자: 0초 첫 프레임부터 다 보이고(from 배 크기) dur 동안 제자리로 내려앉음 · 뒤에 낮은 빨강 빛이 천천히 숨 쉼
  D.nxana_num = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, dur = it.dur || 0.5, u = E.outCubic(seg(age, 0, dur)), sc = lerp(it.from || 1.25, 1, u), size = it.size || 280;
    glowDot(ctx, 0, -size * 0.3, size * 1.5, 0.16 * (0.85 + 0.15 * Math.sin(t * 1.2)), it.gc || '208,101,91');
    ctx.save(); ctx.scale(sc, sc); ctx.shadowBlur = 24; ctx.shadowColor = 'rgba(208,101,91,0.45)';
    txt(ctx, it.s || '84%', 0, 0, { font: 'serif', size, color: it.color || RED, weight: 800 }); ctx.restore();
  };
  X.SELF.nxana_num = 0.01;

  // ---------------------------------------------------------------- k1 갈림길: 아래에서 올라온 길이 '교체'(왼쪽 · 전원 끄기) ↔ '협박'(오른쪽 · 봉투) 둘로만 갈림
  //   walk 로봇이 갈림목까지 걸어옴 · pick 오른쪽(협박)으로 걸어가 서고 그 위에 작은 '84%' · wall 가운데 다른 길이 붉은 막대로 막히고 둘레에 점선 '시험 상자'
  D.nxana_fork = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tw = tt(info, it.walk, 0.6), tp = tt(info, it.pick, 3), twl = tt(info, it.wall, 6);
    const S = [0, 330], F = [0, 40], L = [-470, -250], R = [470, -250], MID = [0, -230], BX = it.box || [-640, -390, 1280, 720];
    const dr = E.inOutSine(seg(age, 0, 1.3));
    const edge = (a, b, off) => { const an = Math.atan2(b[1] - a[1], b[0] - a[0]) + Math.PI / 2; return [[a[0] + Math.cos(an) * off, a[1] + Math.sin(an) * off], [b[0] + Math.cos(an) * off * 0.7, b[1] + Math.sin(an) * off * 0.7]]; };
    ctx.save();
    // 길 (가장자리 두 줄)
    chalk(ctx, 3.4);
    const roads = [[S, F], [F, L], [F, R]];
    drawPaths(ctx, roads.flatMap(([a, b]) => [edge(a, b, 40), edge(a, b, -40)]), dr);
    ctx.save(); ctx.setLineDash([14, 14]); chalk(ctx, 2, 'rgba(239,232,216,0.35)'); drawPaths(ctx, roads, dr); ctx.restore();
    // 가운데 다른 길 (희미한 점선) → wall 에 막힘
    const wl = seg(age, twl, twl + 0.9);
    ctx.save(); ctx.globalAlpha *= 0.45 * dr * (1 - 0.6 * wl); ctx.setLineDash([10, 12]); chalk(ctx, 2.6); drawPaths(ctx, [edge(F, MID, 34), edge(F, MID, -34)], 1); ctx.restore();
    if (wl > 0) {
      ctx.save(); chalk(ctx, 9, RED); ctx.shadowColor = 'rgba(208,101,91,0.6)'; ctx.shadowBlur = 14;
      const by = -120; ctx.beginPath(); ctx.moveTo(-70 * E.outCubic(wl), by); ctx.lineTo(70 * E.outCubic(wl), by); ctx.stroke();
      ctx.restore();
      ctx.save(); ctx.globalAlpha *= wl; ctx.setLineDash([16, 12]); chalk(ctx, 2.6, 'rgba(232,199,90,0.8)');     // 시험 상자 (일부러 짠 상황)
      drawPaths(ctx, [box(...BX)], E.inOutSine(wl)); ctx.restore();
    }
    // 끝의 그림: 왼쪽 전원 끄기 기호(교체) · 오른쪽 봉투(협박)
    const ia = seg(age, 0.9, 1.6);
    if (ia > 0) {
      ctx.save(); ctx.globalAlpha *= ia; chalk(ctx, 4);
      ctx.beginPath(); ctx.arc(L[0], L[1] - 60, 34, -Math.PI / 2 + 0.5, -Math.PI / 2 - 0.5 + TAU); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(L[0], L[1] - 104); ctx.lineTo(L[0], L[1] - 62); ctx.stroke();
      chalk(ctx, 4, RED); ctx.shadowColor = 'rgba(208,101,91,0.5)';
      const ex = R[0], ey = R[1] - 60; ctx.strokeRect(ex - 46, ey - 30, 92, 60); ctx.beginPath(); ctx.moveTo(ex - 46, ey - 30); ctx.lineTo(ex, ey + 6); ctx.lineTo(ex + 46, ey - 30); ctx.stroke();
      ctx.restore();
      lab(ctx, it.la || '교체', L[0], L[1] - 128, ia, { font: 'serif', size: 64, color: LIGHT, weight: 800 });
      lab(ctx, it.lb || '협박', R[0], R[1] - 128, ia, { font: 'serif', size: 64, color: RED, weight: 800 });
    }
    // 로봇: S → F (walk) → 오른쪽 길 3분의 2 (pick)
    const w1 = E.inOutSine(seg(age, tw, tw + 1.7)), w2 = E.inOutSine(seg(age, tp, tp + 1.7));
    const P2 = [lerp(F[0], R[0], 0.6), lerp(F[1], R[1], 0.6)];
    const px = w2 > 0 ? lerp(F[0], P2[0], w2) : lerp(S[0], F[0], w1), py = w2 > 0 ? lerp(F[1], P2[1], w2) : lerp(S[1], F[1], w1);
    const moving = (w1 > 0 && w1 < 1) || (w2 > 0 && w2 < 1), sc = lerp(1.0, 0.72, w2 > 0 ? 1 : w1) * lerp(1, 0.85, w2);
    const ra = seg(age, 0.4, 1.0);
    if (ra > 0) { ctx.save(); ctx.globalAlpha *= ra; robot(ctx, px, py + (moving ? -Math.abs(Math.sin(t * 7)) * 5 : 0), sc, 1, { step: moving ? t * 7 : 0, eye: seg(age, tp + 1.4, tp + 2.2) }); ctx.restore(); }
    const na = seg(age, tp + 1.6, tp + 2.3);
    if (na > 0) { glowDot(ctx, P2[0], P2[1] - 170, 90, 0.2 * na, '208,101,91'); lab(ctx, '84%', P2[0], P2[1] - 140, na, { font: 'serif', size: 66, color: RED, weight: 800 }); }
    ctx.restore();
  };
  X.SELF.nxana_fork = 0.01;

  // ---------------------------------------------------------------- k2 두루마리: 위 막대에서 종이가 아래로 펼쳐지고 금빛 글줄이 한 줄씩 · 다 펼치면 은은히 빛남
  D.nxana_scroll = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 300, h = it.h || 380, u = E.inOutCubic(seg(age, 0, it.dur || 1.4)), a = seg(age, 0, 0.4);
    if (a <= 0) return;
    const y0 = -h / 2, yb = y0 + 30 + (h - 30) * u, n = it.lines || 7;
    ctx.save(); ctx.globalAlpha *= a;
    glowDot(ctx, 0, 0, w * 1.2, 0.12 * seg(age, 1.0, 2.0) * (0.85 + 0.15 * Math.sin(t * 1.3)), '255,214,130');
    ctx.fillStyle = 'rgba(40,34,22,0.85)'; ctx.fillRect(-w / 2 + 10, y0 + 10, w - 20, yb - y0 - 10);
    chalk(ctx, 3); ctx.beginPath(); ctx.moveTo(-w / 2 + 10, y0 + 10); ctx.lineTo(-w / 2 + 10, yb); ctx.moveTo(w / 2 - 10, y0 + 10); ctx.lineTo(w / 2 - 10, yb); ctx.stroke();
    [y0, yb].forEach((yy) => { ctx.beginPath(); ctx.ellipse(0, yy, w / 2 + 14, 13, 0, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(-w / 2 - 14, yy, 9, 0, TAU); ctx.arc(w / 2 + 14, yy, 9, 0, TAU); ctx.stroke(); });
    ctx.save(); ctx.strokeStyle = 'rgba(232,199,90,0.85)'; ctx.lineCap = 'round'; glowGold(ctx, 8);
    const R = M.rng(it.seed || 5);
    if (it.title !== false) { const ty = y0 + 52; if (ty < yb - 10) { ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-w * 0.22, ty); ctx.lineTo(w * 0.22, ty); ctx.stroke(); } }
    for (let i = 0; i < n; i++) {
      const ly = y0 + 92 + i * ((h - 120) / n), lw = (w - 90) * (0.55 + 0.45 * R()); if (ly > yb - 14) break;
      const la = seg(age, 0.4 + i * 0.12, 0.8 + i * 0.12); ctx.lineWidth = 3; ctx.globalAlpha = a * la;
      ctx.beginPath(); ctx.moveTo(-w / 2 + 44, ly); ctx.lineTo(-w / 2 + 44 + lw * la, ly); ctx.stroke();
      ctx.fillStyle = GOLD; ctx.beginPath(); ctx.arc(-w / 2 + 30, ly, 3.2, 0, TAU); ctx.fill();
    }
    ctx.restore(); ctx.restore();
  };
  X.SELF.nxana_scroll = 0.01;

  // ---------------------------------------------------------------- 말풍선: 그려지고 글 s · strike 에 붉은 줄 + 풍선이 흐려짐 · stamp 붉은 글 · fix 에 뒤집혀 금빛 테두리 새 풍선(s2)
  //   w h · tail 'left'|'right'|'down' · size 글 크기 · lines 글 대신 줄 n개(추상 답) · font
  D.nxana_bubble = (ctx, it, k, age, info) => {
    const w = it.w || 420, h = it.h || 170, ts = tt(info, it.strike, 99), tf = tt(info, it.fix, 99), dr = it.draw == null ? 0.8 : it.draw;
    const p = dr <= 0 ? 1 : E.inOutSine(seg(age, 0, dr)), st = E.inOutSine(seg(age, ts, ts + 0.6));
    const fl = seg(age, tf, tf + 0.9), sx = fl > 0 ? Math.abs(Math.cos(fl * Math.PI)) : 1, second = fl >= 0.5;
    const tail = it.tail || 'left', r = Math.min(40, h / 2);
    const shape = () => {
      const pts = [];
      arcPts(-w / 2 + r, -h / 2 + r, r, r, Math.PI, Math.PI * 1.5, 6).forEach((q) => pts.push(q));
      arcPts(w / 2 - r, -h / 2 + r, r, r, Math.PI * 1.5, TAU, 6).forEach((q) => pts.push(q));
      if (tail === 'right') { pts.push([w / 2, h * 0.05], [w / 2 + 40, h / 2 + 30], [w / 2 - 50, h / 2]); }
      arcPts(w / 2 - r, h / 2 - r, r, r, 0, Math.PI / 2, 6).forEach((q) => pts.push(q));
      if (tail === 'down') { pts.push([w * 0.1, h / 2], [-w * 0.05, h / 2 + 52], [-w * 0.12, h / 2]); }
      if (tail === 'left') { pts.push([-w / 2 + 70, h / 2], [-w / 2 - 34, h / 2 + 34], [-w / 2 + 6, h * 0.1]); }
      arcPts(-w / 2 + r, h / 2 - r, r, r, Math.PI / 2, Math.PI, 6).forEach((q) => pts.push(q));
      pts.push(pts[0]);
      return pts;
    };
    ctx.save(); ctx.scale(sx, 1);
    const gold = second, dim = second ? 1 : 1 - 0.45 * st;
    ctx.save(); ctx.globalAlpha *= dim;
    ctx.fillStyle = gold ? 'rgba(40,33,18,0.9)' : 'rgba(18,19,24,0.9)'; ctx.beginPath(); shape().forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.globalAlpha *= p; ctx.fill(); ctx.globalAlpha /= p || 1;
    chalk(ctx, 3.6, gold ? GOLD : (it.color || CH)); if (gold) glowGold(ctx, 14); drawPaths(ctx, [shape()], p);
    ctx.restore();
    const s = second ? (it.s2 == null ? '' : it.s2) : (it.s || '');
    const ta = seg(p, 0.6, 1) * dim;
    if (it.lines && !s) {
      const R = M.rng(it.seed || 9), n = it.lines;
      ctx.save(); ctx.globalAlpha *= ta; ctx.lineCap = 'round'; ctx.lineWidth = 5; ctx.strokeStyle = second ? GOLD : (it.lc || 'rgba(239,232,216,0.75)');
      for (let i = 0; i < n; i++) { const yy = -h / 2 + (h * (i + 0.7)) / (n + 0.4), lw = (w - 110) * (i === n - 1 ? 0.55 : 0.8 + 0.2 * R()); ctx.beginPath(); ctx.moveTo(-w / 2 + 55, yy); ctx.lineTo(-w / 2 + 55 + lw, yy); ctx.stroke(); }
      ctx.restore();
    } else if (s) lab(ctx, s, 0, (it.size || 50) * 0.36, ta, { font: it.font || 'serif', size: it.size || 50, color: second ? GOLD : (it.tc || LIGHT), weight: 800, maxW: w - 50 });
    if (st > 0 && !second) {
      ctx.save(); chalk(ctx, 7, RED); ctx.shadowColor = 'rgba(208,101,91,0.6)'; ctx.shadowBlur = 12;
      ctx.beginPath(); ctx.moveTo(-w / 2 - 20, h * 0.18); ctx.lineTo(-w / 2 - 20 + (w + 40) * st, -h * 0.18); ctx.stroke(); ctx.restore();
    }
    ctx.restore();
    if (it.stamp && !second) lab(ctx, it.stamp, it.stx || 0, it.sty == null ? -h / 2 - 34 : it.sty, seg(age, ts + 0.4, ts + 0.9), { font: 'serif', size: it.ss || 58, color: RED, weight: 800 });
  };
  X.SELF.nxana_bubble = 0.01;

  // ---------------------------------------------------------------- k4 시세판: 어두운 판에 작은 불빛 점들이 흐르고, 가운데 줄로 금빛 점 글자 'ANT' 가 미끄러져 들어와 멈춤 (at)
  const FONT5 = {
    A: ['01110', '10001', '10001', '11111', '10001', '10001', '10001'],
    N: ['10001', '11001', '11001', '10101', '10011', '10011', '10001'],
    T: ['11111', '00100', '00100', '00100', '00100', '00100', '00100'],
  };
  D.nxana_ticker = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 1320, H = it.h || 400, ta = tt(info, it.at, 0.6), a = seg(age, 0, 0.7);
    if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.fillStyle = 'rgba(8,9,12,0.92)'; ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 18); ctx.fill();
    chalk(ctx, 3); ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 18); ctx.stroke();
    ctx.shadowBlur = 0;
    const sp = 13, rows = [[-H / 2 + 52, 0.55, 3], [H / 2 - 52, -0.4, 5]];
    ctx.save(); ctx.beginPath(); ctx.roundRect(-W / 2 + 14, -H / 2, W - 28, H, 18); ctx.clip();
    rows.forEach(([ry, dir, sd]) => {                                    // 위·아래 줄: 미끄러지듯 흐르는 작은 점 무늬 (읽을 수 있는 글자 없음)
      const sh = t * 60 * dir, base = Math.floor(sh / sp), frac = sh - base * sp, n = Math.ceil(W / sp) + 2;
      for (let c = -1; c < n; c++) for (let r = -3; r <= 3; r++) {
        const x = -W / 2 + 24 + c * sp - frac, col = c + base, on = ((Math.sin(col * 12.9898 + r * 78.233 + sd) * 43758.5453) % 1 + 1) % 1 > 0.62 && ((col % 6) + 6) % 6 < 4;
        ctx.fillStyle = on ? 'rgba(239,232,216,0.42)' : 'rgba(239,232,216,0.07)'; ctx.fillRect(x - 1.6, ry + r * sp * 0.5 - 1.6, 3.2, 3.2);
      }
    });
    ctx.restore();
    ctx.strokeStyle = 'rgba(239,232,216,0.18)'; ctx.lineWidth = 1.5;
    [-H / 2 + 100, H / 2 - 100].forEach((yy) => { ctx.beginPath(); ctx.moveTo(-W / 2 + 20, yy); ctx.lineTo(W / 2 - 20, yy); ctx.stroke(); });
    const big = 15, gw = 5 * big + big * 2, word = it.word || 'ANT', tw = word.length * gw - big * 2;
    const u = E.outCubic(seg(age, ta, ta + 1.8)), x0 = lerp(W / 2 + 40, -tw / 2, u);
    ctx.save(); ctx.beginPath(); ctx.rect(-W / 2 + 10, -H / 2 + 105, W - 20, H - 210); ctx.clip();
    for (let x = -W / 2 + 20; x < W / 2 - 20; x += big) for (let r = 0; r < 7; r++) { ctx.fillStyle = 'rgba(239,232,216,0.06)'; ctx.beginPath(); ctx.arc(x, -3 * big + r * big, 2.6, 0, TAU); ctx.fill(); }
    const glow = seg(age, ta + 1.6, ta + 2.4) * (0.85 + 0.15 * Math.sin(t * 1.5));
    [...word].forEach((ch, ci) => (FONT5[ch] || []).forEach((row, r) => [...row].forEach((b, c) => {
      if (b !== '1') return; const x = x0 + ci * gw + c * big, y = -3 * big + r * big;
      if (glow > 0) glowDot(ctx, x, y, 16, 0.22 * glow, '255,214,130');
      ctx.fillStyle = GOLD; ctx.beginPath(); ctx.arc(x, y, 5.6, 0, TAU); ctx.fill();
    })));
    ctx.restore(); ctx.restore();
  };
  X.SELF.nxana_ticker = 0.01;

  // ---------------------------------------------------------------- k5 전파 망원경: 받침 위 접시가 오른쪽 위 하늘을 향하고, sig 부터 접시에서 빛 물결이 별 쪽으로 퍼져 나감. (0,0) = 받침 바닥
  D.nxana_scope = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, p = E.inOutSine(seg(age, 0, it.draw || 1.8)), tsg = tt(info, it.sig, 1.8);
    const an = -0.75, cx = 0, cy = -230, R = 170;
    const dish = arcPts(0, 0, R, R * 0.36, 0, Math.PI, 20).map(([x, y]) => [cx + x * Math.cos(an) - y * Math.sin(an), cy + x * Math.sin(an) + y * Math.cos(an)]);
    const rim = arcPts(0, 0, R, R * 0.36, Math.PI, TAU, 20).map(([x, y]) => [cx + x * Math.cos(an) - y * Math.sin(an), cy + x * Math.sin(an) + y * Math.cos(an)]);
    const nx = Math.sin(-an), ny = -Math.cos(-an), fx = cx + Math.cos(an - Math.PI / 2) * 150, fy = cy + Math.sin(an - Math.PI / 2) * 150;
    ctx.save(); chalk(ctx, 4);
    drawPaths(ctx, [[[-120, 0], [120, 0]], [[-70, 0], [-20, -150], [20, -150], [70, 0]], [[-20, -150], [cx, cy]], [[20, -150], [cx, cy]], dish, rim,
      [[dish[3][0], dish[3][1]], [fx, fy], [dish[17][0], dish[17][1]]]], p);
    ctx.restore(); void nx; void ny;
    if (seg(age, 1.2, 1.8) > 0) glowDot(ctx, fx, fy, 26, 0.8 * seg(age, 1.2, 1.8), '255,224,160');
    const sa = seg(age, tsg, tsg + 0.8);
    if (sa > 0) {                                                          // 빛 물결 (천천히 퍼지며 옅어짐)
      ctx.save(); ctx.lineCap = 'round';
      for (let i = 0; i < 5; i++) {
        const ph = ((t - tsg) * 0.28 + i / 5) % 1, rr = 60 + ph * 620, al = sa * (1 - ph) * 0.7;
        ctx.strokeStyle = `rgba(255,220,150,${al})`; ctx.lineWidth = 3; glowGold(ctx, 10);
        const dir = it.dir == null ? -0.8 : it.dir; ctx.beginPath(); ctx.arc(fx, fy, rr, dir - 0.35, dir + 0.35); ctx.stroke();
      }
      ctx.restore();
    }
  };
  X.SELF.nxana_scope = 0.01;

  // ---------------------------------------------------------------- k6 경주로 (원근): 차선이 소실점으로 모이고 바닥 표시가 앞으로 흐름. 불빛들이 달리고 맨 앞 하나만 금빛 + 붉은 '84%' 꼬리표
  //   lead(cue|초) 맨 앞 불빛이 커지며 빛남 · (0,0) = 화면 아래 가운데 쪽 트랙 바닥 · vy 소실점 높이(상대)
  D.nxana_track = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, vy = it.vy == null ? -560 : it.vy, HW = it.hw || 1100, lanes = it.lanes || 6, a = seg(age, 0, 1.0), tl = tt(info, it.lead, 1.5);
    const P = (l, u) => { const d = 1 / (1 + 7 * u); return [l * HW * d, vy + (0 - vy) * d, d]; };
    ctx.save(); ctx.globalAlpha *= a;
    for (let i = 0; i <= lanes; i++) {                                     // 차선
      const l = -1 + (2 * i) / lanes, [x0, y0] = P(l, 0), [x1, y1] = P(l, 3.2);
      const g = ctx.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, 'rgba(239,232,216,0.55)'); g.addColorStop(1, 'rgba(239,232,216,0)');
      ctx.strokeStyle = g; ctx.lineWidth = i === 0 || i === lanes ? 4.5 : 2.6; ctx.shadowBlur = 8; ctx.shadowColor = 'rgba(240,226,196,0.3)'; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); ctx.shadowBlur = 0;
    }
    for (let j = 0; j < 16; j++) {                                         // 가로 표시가 앞으로 흐름
      const u = ((j / 16) - t * 0.05) % 1, uu = (u + 1) % 1 * 3, [xa, ya, d] = P(-1, uu), [xb] = P(1, uu);
      ctx.strokeStyle = `rgba(239,232,216,${0.3 * d})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(xa, ya); ctx.lineTo(xb, ya); ctx.stroke();
    }
    const R = M.rng(it.seed || 21), runners = it.n || 9;
    const pts = [];
    for (let i = 0; i < runners; i++) { const ln = -1 + (2 * (Math.floor(R() * lanes) + 0.5)) / lanes, u = 0.08 + R() * 0.32; pts.push([ln, u + Math.sin(t * (0.6 + R()) + i) * 0.015, i]); }
    pts.sort((p1, p2) => p2[1] - p1[1]).forEach(([ln, u]) => {
      const [x, y, d] = P(ln, u); glowDot(ctx, x, y - 30 * d, 110 * d + 10, 0.5, '239,232,216'); ctx.fillStyle = 'rgba(239,232,216,0.95)'; ctx.beginPath(); ctx.arc(x, y - 30 * d, 14 * d + 3, 0, TAU); ctx.fill();
    });
    const lu = 0.62 + Math.sin(t * 0.8) * 0.01, [lx, ly, ld] = P(it.ll == null ? 0.17 : it.ll, lu), g = seg(age, tl, tl + 1.0), pul = 0.88 + 0.12 * Math.sin(t * 1.6);
    glowDot(ctx, lx, ly - 40 * ld, (90 + 120 * g) * ld * 2.2, (0.5 + 0.35 * g) * pul, '255,214,130');
    ctx.fillStyle = 'rgba(255,240,200,1)'; ctx.beginPath(); ctx.arc(lx, ly - 40 * ld, 10 + 6 * g, 0, TAU); ctx.fill();
    if (it.tag !== false) {                                              // 붉은 꼬리표 '84%' (스스로 내놓은 위험의 증거)
      const tx = lx + 46, ty = ly - 92;
      ctx.save(); chalk(ctx, 2, 'rgba(208,101,91,0.9)'); ctx.beginPath(); ctx.moveTo(lx + 8, ly - 50 * ld); ctx.lineTo(tx - 4, ty + 14); ctx.stroke(); ctx.restore();
      lab(ctx, it.tagS || '84%', tx + 34, ty + 12, seg(age, 0.5, 1.2), { font: 'serif', size: 40, color: RED, weight: 800 });
    }
    ctx.restore();
  };
  X.SELF.nxana_track = 0.01;

  // ================================================================ 1장
  // ---------------------------------------------------------------- k9 데이터센터 (청사진 선): 긴 건물이 그려지고 · own 에 둘레가 금빛 · fill 에 안쪽 선반에 작은 GPU 점이 왼→오로 가득 번짐
  D.nxana_dc = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 1060, H = it.h || 300, dx = 120, dy = -90, p = E.inOutSine(seg(age, 0, it.draw || 1.6));
    const to = tt(info, it.own, 99), tf = tt(info, it.fill, 99), og = seg(age, to, to + 1.0), fg = seg(age, tf, tf + (it.fdur || 2.6));
    const x0 = -W / 2, y0 = -H / 2;
    ctx.save();
    ctx.fillStyle = `rgba(10,16,30,${0.8 * seg(p, 0.3, 0.8)})`; ctx.fillRect(x0, y0, W, H);
    if (og > 0) { glowDot(ctx, 0, 0, W * 0.75, 0.16 * og * (0.85 + 0.15 * Math.sin(t * 1.4)), '255,214,130'); }
    chalk(ctx, 3.4, og > 0 ? `rgba(${Math.round(lerp(239, 232, og))},${Math.round(lerp(232, 199, og))},${Math.round(lerp(216, 90, og))},0.95)` : CH);
    if (og > 0) glowGold(ctx, 14 * og);
    drawPaths(ctx, [box(x0, y0, W, H), [[x0, y0], [x0 + dx, y0 + dy], [x0 + W + dx, y0 + dy], [x0 + W, y0]], [[x0 + W + dx, y0 + dy], [x0 + W + dx, y0 + H + dy], [x0 + W, y0 + H]]], p);
    ctx.restore();
    const cols = it.cols || 18, rows = it.rows || 3, rw = (W - 80) / cols, rh = (H - 60) / rows;   // 선반 칸 + 점
    const ra = seg(p, 0.6, 1);
    if (ra > 0) {
      ctx.save(); ctx.globalAlpha *= ra; ctx.strokeStyle = 'rgba(160,200,230,0.35)'; ctx.lineWidth = 1.3;
      for (let c = 0; c < cols; c++) for (let r = 0; r < rows; r++) ctx.strokeRect(x0 + 40 + c * rw + 4, y0 + 30 + r * rh + 4, rw - 8, rh - 8);
      ctx.restore();
    }
    if (fg > 0) {
      const R = M.rng(it.seed || 11), per = it.per || 30;
      for (let c = 0; c < cols; c++) for (let r = 0; r < rows; r++) {
        const cu = (c + r * 0.3) / (cols + 1), on = seg(fg, cu * 0.85, cu * 0.85 + 0.15); if (on <= 0) continue;
        const bx = x0 + 40 + c * rw + 8, by = y0 + 30 + r * rh + 8, bw = rw - 16, bh = rh - 16;
        for (let q = 0; q < per; q++) { if (q / per > on) break; const px = bx + R() * bw, py = by + R() * bh, tw = 0.6 + 0.4 * Math.sin(t * (1 + R() * 2) + q);
          ctx.fillStyle = `rgba(255,${200 + Math.round(40 * R())},130,${0.85 * tw})`; ctx.fillRect(px - 1.6, py - 1.6, 3.2, 3.2); }
        glowDot(ctx, bx + bw / 2, by + bh / 2, rw * 0.8, 0.10 * on, '255,214,130');
      }
    }
  };
  X.SELF.nxana_dc = 0.01;

  // ---------------------------------------------------------------- 분필 송전탑 줄 (오른쪽에서 건물로 전기): pts 탑 자리들(상대) · draw · flow 금빛 알갱이
  D.nxana_power = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ps = it.pts || [[400, 0], [0, 0]], p = E.inOutSine(seg(age, 0, it.draw || 1.4)), fl = seg(age, tt(info, it.flow, 1.2), tt(info, it.flow, 1.2) + 0.6);
    ctx.save(); chalk(ctx, 2.8);
    const paths = [];
    ps.slice(0, -1).forEach(([x, y]) => paths.push([[x - 40, y + 150], [x, y - 40], [x + 40, y + 150]], [[x - 46, y], [x + 46, y]], [[x - 30, y + 60], [x + 30, y + 60]]));
    drawPaths(ctx, paths, p);
    const wire = []; ps.forEach(([x, y], i) => { if (i) { const [ax, ay] = ps[i - 1]; for (let q = 1; q <= 10; q++) { const v = q / 10; wire.push([lerp(ax, x, v), lerp(ay, y, v) + Math.sin(v * Math.PI) * 26]); } } else wire.push([x, y]); });
    chalk(ctx, 2, 'rgba(239,232,216,0.7)'); drawPaths(ctx, [wire], p);
    ctx.restore();
    if (fl > 0) for (let i = 0; i < 14; i++) { const u = ((t * 0.35 + i / 14) % 1), [x, y] = along(wire, u); glowDot(ctx, x, y, 12, 0.8 * fl * Math.sin(u * Math.PI), '255,220,140'); }
  };
  X.SELF.nxana_power = 0.01;

  // ---------------------------------------------------------------- k10 구름 셋 (이름만): 차례로 그려지고 · thread 에 금빛 실 하나가 셋을 꿰뚫어 왼→오 · bead 금빛 구슬(클로드)이 실을 따라 오감
  D.nxana_clouds = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, xs = it.xs || [-460, 0, 460], names = it.names || ['', '', ''], th = tt(info, it.thread, 2.5), tb = tt(info, it.bead, 99);
    const cloud = (cx, cy, s) => {
      const pts = []; const bumps = [[-110, 10, 52], [-60, -30, 62], [10, -52, 74], [80, -26, 60], [118, 14, 46]];
      bumps.forEach(([bx, by, br], i) => arcPts(cx + bx * s, cy + by * s, br * s, br * s, i === 0 ? Math.PI * 0.6 : Math.PI * 1.05, i === bumps.length - 1 ? TAU + Math.PI * 0.4 : TAU - 0.15, 10).forEach((q) => pts.push(q)));
      pts.push([cx + 118 * s, cy + 58 * s], [cx - 130 * s, cy + 58 * s], pts[0]);
      return pts;
    };
    const cs = it.cs || 1.15;
    xs.forEach((cx, i) => {
      const ti = tt(info, (it.ts || [])[i], 0.2 + i * 0.35), p = E.inOutSine(seg(age, ti, ti + 1.0)); if (p <= 0) return;
      const fy = Math.sin(t * 0.7 + i * 2) * 6;
      ctx.save(); ctx.fillStyle = `rgba(18,20,26,${0.85 * p})`; ctx.beginPath(); cloud(cx, fy, cs).forEach(([x, y], j) => (j ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.fill();
      chalk(ctx, 3.6); drawPaths(ctx, [cloud(cx, fy, cs)], p); ctx.restore();
      lab(ctx, names[i], cx, (it.ny || 150) + fy, seg(p, 0.6, 1), { font: 'serif', size: 52, color: LIGHT, weight: 800 });
    });
    const tp = E.inOutSine(seg(age, th, th + 1.8));
    const thread = []; for (let q = 0; q <= 120; q++) { const v = q / 120, x = lerp(xs[0] - 330, xs[xs.length - 1] + 330, v); thread.push([x, Math.sin(v * Math.PI * 3) * 26 * cs + 10 * cs]); }
    if (tp > 0) { ctx.save(); chalk(ctx, 5, GOLD); glowGold(ctx, 16); drawPaths(ctx, [thread], tp);
      const [hx, hy] = along(thread, tp); if (tp < 1) glowDot(ctx, hx, hy, 40, 0.9, '255,236,190'); ctx.restore(); }
    const ba = seg(age, tb, tb + 0.6);
    if (ba > 0) { const u = ((age - tb) * 0.22) % 1, [bx, by] = along(thread, u); glowDot(ctx, bx, by, 60, 0.75 * ba, '255,214,130'); ctx.fillStyle = `rgba(255,244,214,${ba})`; ctx.beginPath(); ctx.arc(bx, by, 11, 0, TAU); ctx.fill(); }
  };
  X.SELF.nxana_clouds = 0.01;

  // ---------------------------------------------------------------- k14·k19 분필 건물 (창 + 문 + 간판 sign): open 에 문이 열리며 빛이 새어 나옴. (0,0) = 바닥 가운데
  D.nxana_hall = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 520, H = it.h || 420, p = it.pre ? 1 : E.inOutSine(seg(age, 0, it.draw || 1.2)), to = tt(info, it.open, 99), op = E.inOutSine(seg(age, to, to + 0.9));
    const dw = 92, dh = 150;
    ctx.save();
    ctx.fillStyle = `rgba(14,15,18,${0.9 * seg(p, 0.2, 0.7)})`; ctx.fillRect(-W / 2, -H, W, H);
    if (op > 0) { const g = ctx.createRadialGradient(0, -dh / 2, 0, 0, -dh / 2, 260); g.addColorStop(0, `rgba(255,226,160,${0.4 * op})`); g.addColorStop(1, 'rgba(255,226,160,0)'); ctx.fillStyle = g; ctx.fillRect(-300, -dh - 140, 600, dh + 200);
      ctx.fillStyle = `rgba(255,232,180,${0.7 * op})`; ctx.fillRect(-dw / 2, -dh, dw, dh); }
    chalk(ctx, 3.4);
    const win = [];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) { const wx = -W / 2 + 50 + c * ((W - 100) / 4), wy = -H + 50 + r * 80; if (r === 2 && (c === 1 || c === 2)) continue; win.push(box(wx + 8, wy, (W - 100) / 4 - 30, 46)); }
    drawPaths(ctx, [box(-W / 2, -H, W, H), [[-W / 2 - 30, -H], [W / 2 + 30, -H]], box(-dw / 2, -dh, dw, dh), ...win], p);
    if (op > 0) { chalk(ctx, 3); ctx.beginPath(); ctx.moveTo(-dw / 2, -dh); ctx.lineTo(-dw / 2 - dw * 0.55 * op, -dh + 16 * op); ctx.lineTo(-dw / 2 - dw * 0.55 * op, -16 * op); ctx.lineTo(-dw / 2, 0); ctx.stroke(); }
    ctx.restore();
    ctx.save(); ctx.globalAlpha *= 0.45 * seg(p, 0.5, 1);                 // 창 불빛 (천천히)
    for (let i = 0; i < win.length; i++) { const [[wx, wy]] = win[i], on = 0.5 + 0.5 * Math.sin(t * 0.5 + i * 1.7); ctx.fillStyle = `rgba(255,214,140,${0.25 * on})`; ctx.fillRect(wx + 2, wy + 2, (W - 100) / 4 - 34, 42); }
    ctx.restore();
    if (it.sign) { lab(ctx, it.sign, 0, -dh - 30, seg(p, 0.6, 1), { font: 'sans', size: it.ss || 40, color: LIGHT, weight: 700 }); }
  };
  X.SELF.nxana_hall = 0.01;

  // ---------------------------------------------------------------- 걸어 나가는 사람들: from → to (상대 좌표) 를 n 명이 줄지어 걸음 · go(cue|초) 출발 · dur · lamp 등불 · post 도착점 가로등이 light(cue|초)에 켜짐
  //   orb true 면 사람 대신 작은 빛 하나 (k14) · gap 사람 사이 간격(0~1)
  D.nxana_walkers = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 7, A = it.from || [-400, 0], B = it.to || [400, 0], tg = tt(info, it.go, 0.3), dur = it.dur || 3.2, gap = it.gap == null ? 0.07 : it.gap;
    const tl = tt(info, it.light, 99), lg = seg(age, tl, tl + 1.2), s = it.ps || 1.2;
    if (it.post) {                                                         // 도착점 등불 기둥
      const [px, py] = it.post, pa = seg(age, it.postT == null ? 0.2 : tt(info, it.postT, 0.2), (it.postT == null ? 0.2 : tt(info, it.postT, 0.2)) + 1.0);
      ctx.save(); chalk(ctx, 3.4); drawPaths(ctx, [[[px, py], [px, py - 190]], [[px - 24, py - 190], [px + 24, py - 190], [px + 16, py - 230], [px - 16, py - 230], [px - 24, py - 190]], [[px - 30, py], [px + 30, py]]], pa); ctx.restore();
      if (lg > 0) { const fl = 0.9 + 0.1 * Math.sin(t * 1.7); glowDot(ctx, px, py - 210, 260 * lg, 0.55 * lg * fl, '255,214,130'); glowDot(ctx, px, py - 210, 40, 0.95 * lg, '255,244,214'); }
    }
    for (let i = 0; i < n; i++) {
      const u0 = E.inOutSine(seg(age, tg + i * 0.18, tg + i * 0.18 + dur)), u = Math.max(0, u0 - i * gap * (1 - u0) * 0), off = i * gap;
      const uu = Math.max(0, Math.min(1, u * (1 - off * 0) - 0)), x = lerp(A[0], B[0] - off * (B[0] - A[0]) * (it.spread == null ? 1 : it.spread), uu), y = lerp(A[1], B[1], uu);
      const vis = seg(age, tg + i * 0.18 - 0.2, tg + i * 0.18 + 0.3) * (it.fadeIn === false ? 1 : 1);
      if (vis <= 0) continue;
      const mv = u0 > 0 && u0 < 1;
      if (it.orb) { glowDot(ctx, x, y - 40, 70, 0.6 * vis, '255,214,130'); ctx.fillStyle = `rgba(255,244,214,${vis})`; ctx.beginPath(); ctx.arc(x, y - 40, 9, 0, TAU); ctx.fill(); continue; }
      person(ctx, x, y + (mv ? -Math.abs(Math.sin(t * 6 + i)) * 3 : 0), s, vis, { step: mv ? t * 6 + i : 0, lamp: it.lamp, head: it.head == null ? 0.6 : it.head, t, col: it.col });
    }
  };
  X.SELF.nxana_walkers = 0.01;

  // ================================================================ 2장
  // ---------------------------------------------------------------- k15 원자 → 세포 → 신경망: a·b·c 에 차례로 그려지고, 앞 그림에서 다음 그림으로 금빛 선이 이어짐
  D.nxana_journey = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, gx = it.gx || 560, T = [tt(info, it.a, 0.2), tt(info, it.b, 2), tt(info, it.c, 4)];
    const P = T.map((x) => E.inOutSine(seg(age, x, x + 1.2)));
    // 원자 (-gx, 0)
    if (P[0] > 0) {
      ctx.save(); ctx.translate(-gx, 0); chalk(ctx, 3);
      for (let i = 0; i < 3; i++) { ctx.save(); ctx.rotate(i * Math.PI / 3); drawPaths(ctx, [arcPts(0, 0, 150, 52, 0, TAU, 40)], P[0]); ctx.restore(); }
      glowDot(ctx, 0, 0, 40, 0.8 * P[0], '255,224,160');
      for (let i = 0; i < 3; i++) { const a = t * (1.1 + i * 0.3) + i * 2, x = Math.cos(a) * 150, y = Math.sin(a) * 52, r = i * Math.PI / 3;
        glowDot(ctx, x * Math.cos(r) - y * Math.sin(r), x * Math.sin(r) + y * Math.cos(r), 14, 0.9 * seg(P[0], 0.7, 1), '239,232,216'); }
      ctx.restore();
    }
    // 세포 (0, 0): 막 + 핵 + 작은 기관
    if (P[1] > 0) {
      ctx.save(); chalk(ctx, 3);
      const mem = arcPts(0, 0, 150, 120, 0, TAU, 48).map(([x, y], i) => [x + Math.sin(i * 0.8 + t * 0.6) * 5, y + Math.cos(i * 0.6 + t * 0.5) * 5]);
      drawPaths(ctx, [mem, arcPts(-14, -6, 52, 44, 0, TAU, 28), arcPts(70, 50, 22, 12, 0, TAU, 14), arcPts(-80, 60, 18, 10, 0, TAU, 12), arcPts(60, -62, 16, 9, 0, TAU, 12)], P[1]);
      glowDot(ctx, -14, -6, 46, 0.35 * seg(P[1], 0.7, 1) * (0.8 + 0.2 * Math.sin(t * 1.4)), '255,214,130');
      ctx.restore();
    }
    // 신경망 (gx, 0)
    if (P[2] > 0) {
      ctx.save(); ctx.translate(gx, 0);
      const L = [3, 4, 4, 2], nodes = L.map((n, i) => Array.from({ length: n }, (_, j) => [-130 + i * (260 / (L.length - 1)), -110 + (220 * (j + 0.5)) / n]));
      ctx.strokeStyle = 'rgba(127,179,200,0.5)'; ctx.lineWidth = 1.5;
      for (let i = 0; i < L.length - 1; i++) { const gi = seg(P[2], i / L.length, (i + 1) / L.length); nodes[i].forEach((p) => nodes[i + 1].forEach((q) => { ctx.globalAlpha = gi; ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(lerp(p[0], q[0], gi), lerp(p[1], q[1], gi)); ctx.stroke();
        const ph = (t * 0.5 + (p[1] + q[1]) * 0.003) % 1; if (gi >= 1) { ctx.fillStyle = 'rgba(239,232,216,0.8)'; ctx.beginPath(); ctx.arc(lerp(p[0], q[0], ph), lerp(p[1], q[1], ph), 2.4, 0, TAU); ctx.fill(); } })); }
      ctx.globalAlpha = 1;
      nodes.forEach((col, i) => col.forEach(([x, y]) => { const ga = seg(P[2], i / L.length, i / L.length + 0.3); glowDot(ctx, x, y, 20, 0.5 * ga, '239,232,216'); ctx.fillStyle = `rgba(239,232,216,${ga})`; ctx.beginPath(); ctx.arc(x, y, 6, 0, TAU); ctx.fill(); }));
      ctx.restore();
    }
    // 잇는 금빛 선
    [[-gx + 170, -170, 1], [170, gx - 170, 2]].forEach(([xa, xb, i]) => {
      const u = E.inOutSine(seg(age, T[i] - 0.3, T[i] + 0.6)); if (u <= 0) return;
      const pts = []; for (let q = 0; q <= 20; q++) { const v = q / 20; pts.push([lerp(xa, xb, v), -Math.sin(v * Math.PI) * 60]); }
      ctx.save(); chalk(ctx, 3.5, GOLD); glowGold(ctx, 10); drawPaths(ctx, [pts], u);
      if (u >= 1) { const [x, y, an] = along(pts, 1); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 16 * Math.cos(an - 0.5), y - 16 * Math.sin(an - 0.5)); ctx.moveTo(x, y); ctx.lineTo(x - 16 * Math.cos(an + 0.5), y - 16 * Math.sin(an + 0.5)); ctx.stroke(); }
      ctx.restore();
    });
  };
  X.SELF.nxana_journey = 0.01;

  // ---------------------------------------------------------------- k16 음성 인식: 왼쪽 마이크에서 소리 물결(on) → 가운데 상자(작은 신경망)로 들어가고 → out 에 오른쪽에 글줄이 한 줄씩 쳐짐
  D.nxana_speech = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, p = E.inOutSine(seg(age, 0, 1.0)), ton = tt(info, it.on, 0.6), tout = tt(info, it.outT, 2.5);   // outT (it.out 은 엔진의 사라짐 시각)
    const on = seg(age, ton, ton + 0.6), ot = age - tout;
    ctx.save(); chalk(ctx, 3.4);
    drawPaths(ctx, [arcPts(-620, -40, 38, 62, 0, TAU, 28), [[-620, 22], [-620, 90]], [[-660, 90], [-580, 90]], arcPts(-620, -20, 56, 70, 0.2, Math.PI - 0.2, 16), box(-120, -110, 240, 220)], p);
    ctx.restore();
    if (on > 0) {                                                          // 소리 물결 (마이크 → 상자)
      ctx.save(); ctx.strokeStyle = `rgba(239,232,216,${0.85 * on})`; ctx.lineWidth = 3; ctx.shadowBlur = 8; ctx.shadowColor = 'rgba(240,226,196,0.4)';
      ctx.beginPath();
      for (let x = -560; x <= -130; x += 4) { const v = (x + 560) / 430, env = Math.sin(v * Math.PI) * (0.5 + 0.5 * Math.sin(x * 0.045 - t * 3)), y = Math.sin(x * 0.12 - t * 9) * 70 * env * on;
        x === -560 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); }
      ctx.stroke(); ctx.restore();
    }
    if (p > 0.5) {                                                         // 상자 안 작은 신경망
      ctx.save(); ctx.globalAlpha *= seg(p, 0.5, 1);
      const N = [[-70, -50], [-70, 0], [-70, 50], [0, -60], [0, -20], [0, 20], [0, 60], [70, -30], [70, 30]];
      ctx.strokeStyle = 'rgba(160,200,230,0.4)'; ctx.lineWidth = 1.3;
      N.slice(0, 3).forEach((a) => N.slice(3, 7).forEach((b) => { ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.stroke(); }));
      N.slice(3, 7).forEach((a) => N.slice(7).forEach((b) => { ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.stroke(); }));
      N.forEach(([x, y], i) => { const lit = on * (0.5 + 0.5 * Math.sin(t * 4 - i)); glowDot(ctx, x, y, 16, 0.5 * lit, '255,214,130'); ctx.fillStyle = 'rgba(239,232,216,0.9)'; ctx.beginPath(); ctx.arc(x, y, 5, 0, TAU); ctx.fill(); });
      ctx.restore();
    }
    if (ot > 0) {                                                          // 글줄이 쳐짐 (오른쪽) + 상자에서 나가는 화살
      ctx.save(); chalk(ctx, 3.4, GOLD); glowGold(ctx, 10); drawPaths(ctx, [[[130, 0], [230, 0]], [[210, -14], [230, 0], [210, 14]]], seg(ot, 0, 0.5)); ctx.restore();
      const R = M.rng(it.seed || 3), rows = it.rows || 4;
      for (let r = 0; r < rows; r++) {
        const st = 0.3 + r * 0.55, u = seg(ot, st, st + 0.6); if (u <= 0) continue;
        const y = -90 + r * 62, n = 5 + Math.floor(R() * 3); let x = 280;
        for (let w = 0; w < n; w++) { const ww = 28 + R() * 46; if ((x - 280) / 420 > u) break; ctx.save(); chalk(ctx, 4, LIGHT); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + ww, y); ctx.stroke(); ctx.restore(); x += ww + 18; }
        if (u < 1) { ctx.fillStyle = GOLD; ctx.fillRect(x, y - 18, 4, 30); }
      }
    }
  };
  X.SELF.nxana_speech = 0.01;

  // ---------------------------------------------------------------- k17·k18 점 그래프: 가로 '크기' · 세로 '성능' 축이 그려지고, 점이 at 부터 step 초마다 한 칸 위·오른쪽에 찍힘 · line 에 곧은 금빛 선이 점들을 꿰뚫음
  //   w h · n · pre(처음부터 다 그려짐) · xl yl 축 글 · warn(cue|초) 직선 끝에 붉은 경고 표지가 솟음
  D.nxana_plot = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 900, H = it.h || 520, n = it.n || 7, pre = !!it.pre;
    const ax = pre ? 1 : E.inOutSine(seg(age, 0, 1.0)), ta = tt(info, it.at, 0.8), step = it.step || 0.45, tl = tt(info, it.line, 99);
    const x0 = -W / 2, y0 = H / 2;
    ctx.save(); chalk(ctx, 3.4);
    drawPaths(ctx, [[[x0, -H / 2 - 20], [x0, y0], [W / 2 + 20, y0]], [[x0 - 12, -H / 2 - 4], [x0, -H / 2 - 22], [x0 + 12, -H / 2 - 4]], [[W / 2 + 4, y0 - 12], [W / 2 + 22, y0], [W / 2 + 4, y0 + 12]]], ax);
    ctx.restore();
    lab(ctx, it.xl || '', W / 2 - 10, y0 + 56, seg(ax, 0.6, 1), { size: 40, color: GRAY, align: 'right' });
    lab(ctx, it.yl || '', x0 + 20, -H / 2 - 30, seg(ax, 0.6, 1), { size: 40, color: GRAY, align: 'left' });
    const pts = Array.from({ length: n }, (_, i) => { const v = (i + 0.6) / (n + 0.2); return [x0 + v * W, y0 - v * H * 0.88 + Math.sin(i * 2.7) * 14]; });
    const lu = pre ? 1 : E.inOutSine(seg(age, tl, tl + 1.1));
    if (lu > 0) {
      const a = [x0 + 0.02 * W, y0 - 0.02 * H * 0.88 - 6], b = [x0 + 1.03 * W, y0 - 1.03 * H * 0.88 - 6];
      ctx.save(); chalk(ctx, 5, GOLD); glowGold(ctx, 20); ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(lerp(a[0], b[0], lu), lerp(a[1], b[1], lu)); ctx.stroke(); ctx.restore();
    }
    pts.forEach(([x, y], i) => {
      const d = pre ? 1 : seg(age, ta + i * step, ta + i * step + 0.35); if (d <= 0) return;
      const g = lu > 0 ? seg(lu, i / n, i / n + 0.2) : 0;
      if (!pre && d < 1 && i) { ctx.save(); ctx.setLineDash([6, 8]); chalk(ctx, 2, 'rgba(239,232,216,0.4)'); ctx.beginPath(); ctx.moveTo(pts[i - 1][0], pts[i - 1][1]); ctx.lineTo(lerp(pts[i - 1][0], x, d), lerp(pts[i - 1][1], y, d)); ctx.stroke(); ctx.restore(); }
      glowDot(ctx, x, y, 34, (0.35 + 0.4 * g) * d, g > 0 ? '255,214,130' : '239,232,216');
      ctx.fillStyle = g > 0.5 ? GOLD : LIGHT; ctx.globalAlpha = d; ctx.beginPath(); ctx.arc(x, y, 9 * E.outBack(d), 0, TAU); ctx.fill(); ctx.globalAlpha = 1;
    });
    const tw = tt(info, it.warn, 99), wa = E.outBack(seg(age, tw, tw + 0.7));
    if (wa > 0) {                                                          // 직선 끝의 붉은 경고 표지
      const cx = x0 + 1.03 * W, cy = y0 - 1.03 * H * 0.88 - 70, s = 52 * wa;
      glowDot(ctx, cx, cy, 120, 0.25 * wa * (0.85 + 0.15 * Math.sin(t * 1.6)), '208,101,91');
      ctx.save(); chalk(ctx, 5, RED); ctx.shadowColor = 'rgba(208,101,91,0.6)'; ctx.beginPath(); ctx.moveTo(cx, cy - s); ctx.lineTo(cx + s * 1.05, cy + s * 0.75); ctx.lineTo(cx - s * 1.05, cy + s * 0.75); ctx.closePath(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx, cy - s * 0.4); ctx.lineTo(cx, cy + s * 0.25); ctx.stroke(); ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(cx, cy + s * 0.5, 4, 0, TAU); ctx.fill(); ctx.restore();
    }
  };
  X.SELF.nxana_plot = 0.01;

  // ---------------------------------------------------------------- k22·k23 식물 가득한 작은 사무실 (분필): 책상·화분·사람들·서랍장, 오른쪽 큰 창 밖 밤 도시
  //   box(cue|초) 책상 위에 빛 상자(첫 클로드)가 생김 · drawer(cue|초) 서랍이 열리고 상자가 들어간 뒤 닫힘 (닫힌 틈으로 빛이 조금 샘)
  D.nxana_office = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, p = E.inOutSine(seg(age, 0, it.draw || 1.8)), tb = tt(info, it.box, 99), td = tt(info, it.drawer, 99);
    const bx = seg(age, tb, tb + 0.9), dIn = E.inOutSine(seg(age, td, td + 0.7)), dMove = E.inOutCubic(seg(age, td + 0.5, td + 1.5)), dOut = E.inOutSine(seg(age, td + 1.5, td + 2.2));
    const open = dIn * (1 - dOut);
    ctx.save(); chalk(ctx, 3.2);
    const floor = 300, R = M.rng(7);
    const plants = [[-800, floor, 1.3], [300, floor, 1.2], [-560, -120, 0.75], [-330, -120, 0.6], [480, floor, 1.05]];
    const leafPaths = [];
    plants.forEach(([x, y, s]) => { leafPaths.push([[x - 34 * s, y], [x - 26 * s, y - 56 * s], [x + 26 * s, y - 56 * s], [x + 34 * s, y]]);
      for (let l = 0; l < 7; l++) { const an = -Math.PI / 2 + (l - 3) * 0.38, len = (90 + R() * 70) * s, cx = x + Math.cos(an) * len * 0.5 - 20 * s * Math.sign(l - 3), cy = y - 56 * s + Math.sin(an) * len * 0.5;
        leafPaths.push([[x, y - 56 * s], [cx, cy - 10 * s], [x + Math.cos(an) * len, y - 56 * s + Math.sin(an) * len]]); } });
    const desk = [box(-660, 120, 880, 180)];
    const mons = [box(-560, 30, 130, 84), [[-495, 114], [-495, 120]], box(-330, 30, 130, 84), [[-265, 114], [-265, 120]], box(-120, 36, 120, 78), [[-60, 114], [-60, 120]]];
    const shelf = [[[-960, -120], [-200, -120]]];
    const cab = box(-300, 150, 200, 150);   // 책상 앞 서랍장
    const win = [box(560, -330, 360, 400), [[740, -330], [740, 70]], [[560, -130], [920, -130]]];
    // 책상 뒤 사람들 (머리 빛) — 책상이 몸을 가림
    [[-640, 0.55], [-380, 0.65], [-150, 0.75], [120, 0.85]].forEach(([x, d], i) => person(ctx, x, floor - 60, 3.4, seg(p, d - 0.1, d + 0.15), { head: 0.4, t, step: i % 2 ? 0.3 : -0.3 }));
    if (p > 0.15) { ctx.fillStyle = `rgba(16,20,18,${0.96 * seg(p, 0.15, 0.4)})`; ctx.fillRect(-660, 120, 880, 180); }
    drawPaths(ctx, [[[-980, floor], [980, floor]], ...desk, ...shelf, cab, ...win, ...leafPaths], p);
    chalk(ctx, 2.6); drawPaths(ctx, mons, seg(p, 0.4, 1));
    ctx.restore();
    if (p > 0.6) [[-495, 72], [-265, 72], [-60, 75]].forEach(([mx, my], i) => glowDot(ctx, mx, my, 60, 0.18 * seg(p, 0.6, 1) * (0.85 + 0.15 * Math.sin(t * 0.9 + i)), '127,179,200'));
    // 창 밖 도시 불빛
    if (p > 0.6) { ctx.save(); ctx.beginPath(); ctx.rect(562, -328, 356, 396); ctx.clip(); const RR = M.rng(19);
      for (let i = 0; i < 9; i++) { const hx = 570 + i * 40, hh = 60 + RR() * 140; ctx.fillStyle = 'rgba(30,34,44,0.9)'; ctx.fillRect(hx, 68 - hh, 34, hh);
        for (let j = 0; j < 6; j++) if (RR() > 0.5) { ctx.fillStyle = `rgba(255,214,140,${0.25 + 0.2 * Math.sin(t * 0.4 + i + j)})`; ctx.fillRect(hx + 6 + (j % 2) * 14, 76 - hh + Math.floor(j / 2) * 18, 6, 6); } }
      ctx.restore(); }
    // 서랍 (열림)
    const dx0 = -290, dy0 = 170, dw = 180, dh = 50, ox = open * 120;
    ctx.save(); chalk(ctx, 3.2); ctx.fillStyle = 'rgba(14,15,18,0.95)';
    if (p > 0.8) { ctx.fillRect(dx0 + ox, dy0, dw, dh); drawPaths(ctx, [box(dx0 + ox, dy0, dw, dh), [[dx0 + ox + dw / 2 - 20, dy0 + dh / 2], [dx0 + ox + dw / 2 + 20, dy0 + dh / 2]]], 1); }
    ctx.restore();
    // 빛 상자 (첫 클로드)
    if (bx > 0) {
      const sx = -60, sy = 120 - 40, ex = dx0 + 120 + dw / 2, ey = dy0 + dh / 2;
      const cx = lerp(sx, ex, dMove), cy = lerp(sy, ey, dMove) - Math.sin(dMove * Math.PI) * 120, sz = lerp(70, 36, dMove), vis = dMove >= 1 ? 1 - seg(age, td + 1.4, td + 1.6) : 1;
      const pul = 0.85 + 0.15 * Math.sin(t * 2);
      if (vis > 0) { glowDot(ctx, cx, cy, sz * 3 * bx, 0.7 * bx * vis * pul, '255,214,130');
        ctx.save(); ctx.globalAlpha *= bx * vis; ctx.fillStyle = 'rgba(255,236,190,0.95)'; ctx.strokeStyle = GOLD; ctx.lineWidth = 3; ctx.fillRect(cx - sz / 2, cy - sz / 2, sz, sz); ctx.strokeRect(cx - sz / 2, cy - sz / 2, sz, sz); ctx.restore(); }
      const leak = seg(age, td + 2.0, td + 2.8);                           // 닫힌 서랍 틈의 빛
      if (leak > 0) { ctx.save(); ctx.globalAlpha *= leak * (0.75 + 0.25 * Math.sin(t * 1.2)); glowDot(ctx, dx0 + dw / 2, dy0 + 2, 90, 0.4, '255,214,130'); ctx.fillStyle = 'rgba(255,224,160,0.9)'; ctx.fillRect(dx0 + 6, dy0 - 2, dw - 12, 3); ctx.restore(); }
    }
  };
  X.SELF.nxana_office = 0.01;

  // ---------------------------------------------------------------- k23 먼 불꽃: at 에 빛줄기가 솟아 터지고 알갱이가 천천히 퍼지며 옅어짐 (every 초마다 다시 · 번쩍임 없이)
  D.nxana_firework = (ctx, it, k, age, info) => {
    const ta = tt(info, it.at, 0.2), every = it.every || 2.6, R0 = it.r || 160;
    for (let c = 0; c < (it.n || 3); c++) {
      const st = ta + c * every, a = age - st; if (a < 0) continue;
      const R = M.rng(31 + c * 7), ox = (R() - 0.5) * (it.spread || 140), oy = (R() - 0.5) * 60, rise = seg(a, 0, 0.9);
      if (rise < 1) { const y = lerp(it.from || 260, oy, E.outCubic(rise)); glowDot(ctx, ox, y, 18, 0.9, '255,230,170'); ctx.save(); ctx.strokeStyle = 'rgba(255,220,150,0.5)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(ox, y); ctx.lineTo(ox, Math.min(it.from || 260, y + 90)); ctx.stroke(); ctx.restore(); continue; }
      const b = a - 0.9, ex = E.outCubic(seg(b, 0, 1.6)), fade = 1 - seg(b, 0.8, 2.6); if (fade <= 0) continue;
      glowDot(ctx, ox, oy, R0 * 1.2 * ex, 0.18 * fade * seg(b, 0, 0.4), '255,214,130');
      for (let i = 0; i < 48; i++) { const an = (i / 48) * TAU + R() * 0.1, rr = R0 * ex * (0.75 + R() * 0.35), x = ox + Math.cos(an) * rr, y = oy + Math.sin(an) * rr + b * b * 14;
        ctx.fillStyle = i % 3 ? `rgba(255,220,150,${0.85 * fade})` : `rgba(239,232,216,${0.8 * fade})`; ctx.beginPath(); ctx.arc(x, y, 2.6, 0, TAU); ctx.fill(); }
    }
  };
  X.SELF.nxana_firework = 0.01;

  // ---------------------------------------------------------------- k24 퍼즐: cols×rows 조각, miss 자리는 점선 빈칸 → fill(cue|초) 에 붉은 조각이 위에서 날아와 맞춰짐
  D.nxana_puzzle = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, C = it.cols || 5, Rw = it.rows || 3, S = it.cell || 74, miss = it.miss || [2, 6, 13], tf = tt(info, it.fill, 99), p = E.inOutSine(seg(age, 0, 1.0));
    const x0 = -(C * S) / 2, y0 = -(Rw * S) / 2;
    const piece = (x, y, s) => { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + s * 0.38, y); ctx.arc(x + s * 0.5, y, s * 0.12, Math.PI, 0); ctx.lineTo(x + s, y); ctx.lineTo(x + s, y + s * 0.38); ctx.arc(x + s, y + s * 0.5, s * 0.12, -Math.PI / 2, Math.PI / 2); ctx.lineTo(x + s, y + s); ctx.lineTo(x, y + s); ctx.closePath(); };
    for (let r = 0; r < Rw; r++) for (let c = 0; c < C; c++) {
      const i = r * C + c, x = x0 + c * S, y = y0 + r * S, d = seg(p, i / (C * Rw) * 0.7, i / (C * Rw) * 0.7 + 0.3); if (d <= 0) continue;
      const mi = miss.indexOf(i);
      ctx.save(); ctx.globalAlpha *= d;
      if (mi < 0) { ctx.fillStyle = 'rgba(239,232,216,0.10)'; piece(x + 3, y + 3, S - 6); ctx.fill(); chalk(ctx, 2.4, 'rgba(239,232,216,0.75)'); ctx.stroke(); }
      else {
        ctx.setLineDash([7, 7]); chalk(ctx, 2.2, 'rgba(239,232,216,0.45)'); piece(x + 3, y + 3, S - 6); ctx.stroke(); ctx.setLineDash([]);
        const f = E.outCubic(seg(age, tf + mi * 0.35, tf + mi * 0.35 + 0.8));
        if (f > 0) { const fy = y - (1 - f) * 260; glowDot(ctx, x + S / 2, fy + S / 2, S * 1.1, 0.35 * f * (0.85 + 0.15 * Math.sin(t * 2)), '208,101,91');
          ctx.globalAlpha *= f; ctx.fillStyle = 'rgba(208,101,91,0.55)'; piece(x + 3, fy + 3, S - 6); ctx.fill(); chalk(ctx, 2.6, RED); ctx.stroke(); }
      }
      ctx.restore();
    }
  };
  X.SELF.nxana_puzzle = 0.01;

  // ---------------------------------------------------------------- k110 계단 (옆에서 본 분필 계단) 꼭대기에 '안전' 깃발: flag(cue|초) 깃발이 섬 · 불빛들이 한 칸씩 오름 · gold(cue|초) 금빛 불빛 옆에 금화가 쌓임(사업 성공) · race(cue|초) 모두 깃발 쪽으로 빨라짐
  D.nxana_stairs = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 8, sw = it.sw || 130, sh = it.sh || 64, p = it.pre ? 1 : E.inOutSine(seg(age, 0, 1.4));
    const tf = tt(info, it.flag, 99), tg = tt(info, it.gold, 99), tr = tt(info, it.race, 99);
    const x0 = -(n * sw) / 2, y0 = (n * sh) / 2, pts = [[x0 - 80, y0]];
    for (let i = 0; i < n; i++) { pts.push([x0 + i * sw, y0 - i * sh], [x0 + i * sw, y0 - (i + 1) * sh]); }
    pts.push([x0 + n * sw + 90, y0 - n * sh]);
    ctx.save(); chalk(ctx, 3.6); drawPaths(ctx, [pts], p); ctx.restore();
    const top = [x0 + n * sw + 30, y0 - n * sh], fa = E.outBack(seg(age, tf, tf + 0.8));
    if (fa > 0) {                                                          // 깃발 '안전'
      const wav = (x) => Math.sin(x * 0.05 - t * 3) * 6;
      ctx.save(); chalk(ctx, 4); ctx.beginPath(); ctx.moveTo(top[0], top[1]); ctx.lineTo(top[0], top[1] - 200 * fa); ctx.stroke();
      ctx.fillStyle = 'rgba(232,199,90,0.85)'; glowGold(ctx, 20); ctx.beginPath(); ctx.moveTo(top[0], top[1] - 200 * fa);
      for (let x = 0; x <= 170; x += 10) ctx.lineTo(top[0] + x * fa, top[1] - 200 * fa + wav(x)); for (let x = 170; x >= 0; x -= 10) ctx.lineTo(top[0] + x * fa, top[1] - 120 * fa + wav(x)); ctx.closePath(); ctx.fill(); ctx.restore();
      lab(ctx, it.fs || '안전', top[0] + 85 * fa, top[1] - 146 * fa, seg(fa, 0.6, 1), { font: 'serif', size: 46, color: '#1b1610', weight: 800 });
    }
    const L = it.lights || [[0.15, 0], [0.32, 1], [0.5, 2], [0.24, 3]], race = seg(age, tr, tr + 2.4);
    L.forEach(([s0, ci], i) => {
      const isG = ci === (it.gi == null ? 2 : it.gi), gOn = isG ? seg(age, tg, tg + 0.8) : 0;
      const base = s0 + Math.max(0, age - 0.8) * (isG ? 0.035 : 0.025) + race * (isG ? 0.18 : 0.28 - i * 0.03);
      const u = Math.min(0.94 - i * 0.025, base), stepI = Math.floor(u * n), fr = u * n - stepI, hop = Math.sin(Math.min(1, fr * 3) * Math.PI) * 26;
      const x = x0 + stepI * sw + Math.min(1, fr * 3) * sw * 0.9 + sw * 0.05, y = y0 - (stepI + (fr * 3 >= 1 ? 1 : fr * 3)) * sh - hop - 18;
      const a = seg(p, 0.5, 1);
      glowDot(ctx, x, y, isG ? 110 : 70, (isG ? 0.55 + 0.3 * gOn : 0.45) * a, isG && gOn > 0 ? '255,214,130' : '239,232,216');
      ctx.fillStyle = isG && gOn > 0 ? `rgba(255,236,190,${a})` : `rgba(239,232,216,${0.9 * a})`; ctx.beginPath(); ctx.arc(x, y, isG ? 16 : 12, 0, TAU); ctx.fill();
      if (isG && gOn > 0) {                                                  // 금화 더미 (같이 오름)
        const nC = Math.floor(gOn * 6 + seg(age, tg + 0.8, tg + 3) * 4);
        for (let c = 0; c < nC; c++) { const cy = y + 40 - c * 9; ctx.save(); ctx.fillStyle = 'rgba(120,92,34,0.95)'; ctx.strokeStyle = GOLD; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.ellipse(x - 46, cy, 20, 6, 0, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore(); }
      }
    });
  };
  X.SELF.nxana_stairs = 0.01;

  // ---------------------------------------------------------------- k26 연기가 되는 낱말: 말풍선 속 '안전' 글자가 go 에 알갱이로 흩어져 위로 피어오르고 · q 에 알갱이가 모여 금빛 물음표가 됨
  //   s 글 · size · qx qy 물음표 자리(상대) · qs 물음표 크기
  D.nxana_smoke = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, s = it.s || '안전', size = it.size || 150, tg = tt(info, it.go, 1.5), tq = tt(info, it.q, 3.5);
    const key = `nxana-smoke-${s}-${size}`;
    if (!D.nxana_smoke.cache) D.nxana_smoke.cache = {};
    let P = D.nxana_smoke.cache[key];
    if (!P) {
      const cw = Math.ceil(size * s.length * 1.2 + 40), chh = Math.ceil(size * 1.5);
      const cv = document.createElement('canvas'); cv.width = cw; cv.height = chh;
      const c2 = cv.getContext('2d'); c2.translate(cw / 2, chh * 0.68); X.text(c2, s, 0, 0, { font: 'serif', size, color: '#ffffff', weight: 800 });
      const d = c2.getImageData(0, 0, cw, chh).data; P = [];
      for (let y = 0; y < chh; y += 4) for (let x = 0; x < cw; x += 4) if (d[(y * cw + x) * 4 + 3] > 128) P.push([x - cw / 2, y - chh * 0.68 + size * 0.3]);
      D.nxana_smoke.cache[key] = P;
    }
    const go = seg(age, tg, tg + 2.6), qa = E.inOutCubic(seg(age, tq, tq + 1.8)), a = seg(age, 0, 0.6);
    const Q = (() => { const arc = []; for (let an = 200; an <= 395; an += 7) arc.push([Math.cos(an * Math.PI / 180) * 80, -110 + Math.sin(an * Math.PI / 180) * 80]);
      const tail = []; for (let v = 0; v <= 1; v += 0.1) tail.push([lerp(28, 0, v), lerp(-10, 50, v)]); return arc.concat(tail, [[0, 100], [3, 100], [-3, 100]]); })();
    const qs = it.qs || 1.3, qx = it.qx || 0, qy = it.qy || -60, R = M.rng(it.seed || 13);
    P.forEach(([x, y], i) => {
      const r1 = R(), r2 = R(), r3 = R(), dly = r1 * 0.6, g = E.inOutSine(seg(go, dly * 0.6, Math.min(1, dly * 0.6 + 0.55)));
      const sx = x + Math.sin(t * (0.8 + r2) + i) * 40 * g + (r2 - 0.5) * 160 * g, sy = y - g * (120 + r3 * 260);
      const [qxx, qyy] = Q[i % Q.length], tx = qx + qxx * qs + (r1 - 0.5) * 10, ty = qy + qyy * qs + (r2 - 0.5) * 10;
      const px = lerp(sx, tx, qa), py = lerp(sy, ty, qa);
      const al = a * (g > 0 ? lerp(0.85, 0.35, g) : 1) * (qa > 0 ? lerp(1, 1.4, qa) : 1);
      ctx.fillStyle = qa > 0.5 ? `rgba(255,214,130,${Math.min(1, al)})` : `rgba(239,232,216,${Math.min(1, al)})`;
      const sz = g > 0 ? lerp(4.2, 2.8, g) : 4.2; ctx.fillRect(px - sz / 2, py - sz / 2, sz, sz);
    });
    if (qa > 0.6) glowDot(ctx, qx, qy - 40 * qs, 180 * qs, 0.22 * seg(qa, 0.6, 1) * (0.85 + 0.15 * Math.sin(t * 1.5)), '255,214,130');
  };
  X.SELF.nxana_smoke = 0.01;
})();
