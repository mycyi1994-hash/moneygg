// 엔비디아 편 화면 담당 d 전용 조각: 이름은 반드시 nxnvd_ 로 시작 (eps/_nv_vis_d.py 에서 I("nxnvd_이름", …)).
// 7장 '하루 만의 24%' · 8장 '국경과 메모리' (k 110 ~ 146). 공통 조각은 paper_noir.js · 오픈AI 편 조각(paper_noir_g*.js · _h*.js)을 이름 그대로 부름.
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초).
//   nxnvd_bubble  어둠 속에서 켜지는 대화 말풍선 (점 셋이 깜빡이다 답 줄이 쳐짐)
//   nxnvd_asks    질문 말풍선이 하나씩 늘고, 말풍선마다 아래 작은 칩 불빛이 켜짐 (사람이 늘수록 불빛도)
//   nxnvd_infer   질문 쪽지 → 칩 → 답 쪽지 (분필), more 에 사람이 늘고 화살표가 굵어지며 칩이 달아오름
//   nxnvd_hand    손에 쥔 휴대폰 (화면이 켜지고 작은 말풍선)
//   nxnvd_daybars 하루하루 주가 등락 막대 (나스닥 공식 시세), 한 날의 막대만 크게 솟거나 꺼짐
//   nxnvd_racks   데이터센터 선반 줄: 회색(범용) → 하나씩 금빛(가속)으로 바뀜
//   nxnvd_shop    불 켜 둔 빈 가게(간판) → 문이 열리고 사람 점들이 쏟아져 들어옴
//   nxnvd_stairs  매출 계단 막대 (빛 점이 칸마다 뛰어오름)
//   nxnvd_wafer   웨이퍼 위 최대 크기 틀 → 두 조각이 떠올라 빛의 다리로 이어져 한 칩이 됨 (청사진)
//   nxnvd_scale   저울: 왼쪽 '적은 계산'으로 기울다가 오른쪽에 '추론' 칩이 얹혀 균형
//   nxnvd_world   분필 세계 지도 (나라 테두리가 빛남 · 칩이 국경에 걸림 · 뒷길 점선)
//   nxnvd_crate   창고의 칩 상자: 라벨이 떨어지고 가짜 라벨이 붙음 · 압수 더미
//   nxnvd_doors   국경의 문 두 짝: 한쪽이 열리고 다른 쪽이 닫힘 · 쌓이는 재고
//   nxnvd_inspect 검사대를 지나는 칩 상자에 '25%' 꼬리표 → 꼬리표만 엔비디아 쪽에 남음
//   nxnvd_pie     데이터센터 매출 원 안 머리카락처럼 가는 조각
//   nxnvd_bars    막대 둘 (앞 막대는 흐려짐 · 속이 메모리 칩으로 채워짐)
//   nxnvd_lockchip 칩 위에 위치 핀(전파) · 자물쇠가 잠기며 칩 불빛이 약해짐
//   nxnvd_die     칩 다이: 계산 칸은 반짝이는데 메모리 길목은 밀려 정체 → 벽돌 벽이 솟음
//   nxnvd_paint   붓 든 화가 수백 명 · 늦게 오는 물감 통 · 곁에 붙은 HBM 에서 물감이 한꺼번에 쏟아져 점이 칠해짐
//   nxnvd_hbm     메모리 세대 계단 HBM3 → HBM3e → HBM4 (칸마다 칩이 붙음)
//   nxnvd_stack   HBM 단면 (층이 하나씩 쌓이고 수직 통로에 빛이 오름)
//   nxnvd_dinner  저녁 식탁 위 칩 더미가 만날 때마다 커짐
//   nxnvd_ring    '의향서' 둥근 표시 (분필 이중 원 + 글)
//   nxnvd_snack   과자 봉지 'HBM 칩' → 글자가 '허니 · 바나나 · 맛'으로 풀림
//   nxnvd_peak    산꼭대기의 작은 칩 깃발 + 아래 빈 터
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', RED = '#d0655b', LIGHT = '#f3efe6', GRAY = '#a7a296', TEAL = '#7fb3c8';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const glow = (ctx, x, y, r, a, rgb = '255,226,160') => {
    if (a <= 0 || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const chalk = (ctx, col = 'rgba(239,232,216,0.92)', w = 4, blur = 10, sc = 'rgba(240,226,196,0.35)') => {
    ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = blur; ctx.shadowColor = sc;
  };
  const line = (ctx, pts) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); };
  const plen = (ps) => { let l = 0; for (let i = 1; i < ps.length; i++) l += Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]); return l; };
  const part = (ctx, pts, p) => {                                 // 꺾은선을 p(0~1) 만큼 그림 → 끝점
    if (pts.length < 2 || p <= 0) return pts[0];
    let bud = plen(pts) * Math.min(1, p), hx = pts[0][0], hy = pts[0][1];
    ctx.beginPath(); ctx.moveTo(hx, hy);
    for (let i = 1; i < pts.length && bud > 0; i++) {
      const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]), u = Math.min(1, bud / Math.max(1e-6, l));
      hx = M.lerp(pts[i - 1][0], pts[i][0], u); hy = M.lerp(pts[i - 1][1], pts[i][1], u); ctx.lineTo(hx, hy); bud -= l;
    }
    ctx.stroke(); return [hx, hy];
  };
  const along = (pts, u) => {                                     // 꺾은선 위 비율 u 의 점
    let bud = plen(pts) * Math.max(0, Math.min(1, u));
    for (let i = 1; i < pts.length; i++) {
      const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
      if (bud <= l) { const f = bud / Math.max(1e-6, l); return [M.lerp(pts[i - 1][0], pts[i][0], f), M.lerp(pts[i - 1][1], pts[i][1], f)]; }
      bud -= l;
    }
    return pts[pts.length - 1];
  };
  const rr = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
  const say = (ctx, s, x, y, o) => X.text(ctx, s, x, y, o);
  const spring = (x) => (x <= 0 ? 0 : 1 - Math.exp(-x * 3.4) * (Math.cos(x * 9) + 0.38 * Math.sin(x * 9)));
  const fade = (age, it) => E.outCubic(seg(age, 0, it.fin || 0.6));

  // ---- 공통 그림: 칩 (가운데 x, y · 크기 s · 빛 g 0~1 · 색)
  function chip(ctx, x, y, s, o = {}) {
    const S = 60 * s, col = o.color || 'rgba(239,232,216,0.92)', g = o.glow || 0;
    if (g > 0) glow(ctx, x, y, S * 2.4, 0.55 * g, o.rgb || '255,214,130');
    ctx.save(); chalk(ctx, col, Math.max(1.5, 3.2 * s), 8 * Math.min(1, s));
    ctx.fillStyle = o.fill || 'rgba(14,16,21,0.94)'; rr(ctx, x - S, y - S, S * 2, S * 2, S * 0.14); ctx.fill(); ctx.stroke();
    const pins = 5;
    for (let i = 0; i < pins; i++) {
      const u = -S * 0.7 + (S * 1.4 * i) / (pins - 1);
      line(ctx, [[x + u, y - S], [x + u, y - S * 1.28]]); line(ctx, [[x + u, y + S], [x + u, y + S * 1.28]]);
      line(ctx, [[x - S, y + u], [x - S * 1.28, y + u]]); line(ctx, [[x + S, y + u], [x + S * 1.28, y + u]]);
    }
    ctx.shadowBlur = 0;
    if (o.core != null) { ctx.fillStyle = `rgba(255,220,140,${0.25 + 0.6 * o.core})`; rr(ctx, x - S * 0.55, y - S * 0.55, S * 1.1, S * 1.1, S * 0.06); ctx.fill(); }
    ctx.strokeStyle = col; ctx.lineWidth = Math.max(1, 2 * s); rr(ctx, x - S * 0.55, y - S * 0.55, S * 1.1, S * 1.1, S * 0.06); ctx.stroke();
    if (o.label) say(ctx, o.label, x, y + S * 0.18, { font: 'sans', size: o.ls || S * 0.42, color: o.lc || IVORY, weight: 800 });
    ctx.restore();
  }
  // ---- 공통 그림: 작은 분필 사람 (발 x, y · 크기 s)
  function person(ctx, x, y, s, col = 'rgba(239,232,216,0.9)', arm = null) {
    ctx.save(); chalk(ctx, col, Math.max(1.4, 3 * s), 6 * s);
    ctx.beginPath(); ctx.arc(x, y - 62 * s, 13 * s, 0, TAU); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x - 22 * s, y); ctx.quadraticCurveTo(x - 24 * s, y - 42 * s, x, y - 44 * s); ctx.quadraticCurveTo(x + 24 * s, y - 42 * s, x + 22 * s, y); ctx.stroke();
    if (arm) { line(ctx, [[x + 14 * s, y - 34 * s], [x + 14 * s + arm[0] * s, y - 34 * s + arm[1] * s]]); }
    ctx.restore();
  }
  // ---- 공통 그림: 상자 (가운데 x, y, 앞면 w h, 깊이 d)
  function crate(ctx, x, y, w, h, o = {}) {
    const d = o.d == null ? w * 0.28 : o.d, col = o.color || 'rgba(239,232,216,0.85)';
    ctx.save(); chalk(ctx, col, o.lw || 3, 6);
    ctx.fillStyle = o.fill || 'rgba(18,20,26,0.96)';
    ctx.beginPath(); ctx.moveTo(x - w / 2, y - h / 2); ctx.lineTo(x - w / 2 + d, y - h / 2 - d * 0.6); ctx.lineTo(x + w / 2 + d, y - h / 2 - d * 0.6); ctx.lineTo(x + w / 2 + d, y + h / 2 - d * 0.6); ctx.lineTo(x + w / 2, y + h / 2); ctx.lineTo(x - w / 2, y + h / 2); ctx.closePath(); ctx.fill();
    ctx.strokeRect(x - w / 2, y - h / 2, w, h);
    line(ctx, [[x - w / 2, y - h / 2], [x - w / 2 + d, y - h / 2 - d * 0.6], [x + w / 2 + d, y - h / 2 - d * 0.6], [x + w / 2 + d, y + h / 2 - d * 0.6], [x + w / 2, y + h / 2]]);
    line(ctx, [[x + w / 2, y - h / 2], [x + w / 2 + d, y - h / 2 - d * 0.6]]);
    if (o.tape) { ctx.globalAlpha *= 0.5; line(ctx, [[x, y - h / 2], [x, y + h / 2]]); ctx.globalAlpha /= 0.5; }
    ctx.restore();
  }
  // ---- 공통 그림: HBM 더미 (바닥 가운데 x, y · 폭 w · 층 n · 층 높이 lh · 쌓인 정도 p · 빛 f)
  function stack(ctx, x, y, w, n, lh, p, f, t, o = {}) {
    const shown = n * Math.max(0, Math.min(1, p)), full = Math.floor(shown), sk = w * 0.22;
    ctx.save(); chalk(ctx, o.color || 'rgba(239,232,216,0.9)', o.lw || 2.6, 6);
    ctx.fillStyle = 'rgba(16,18,24,0.96)'; ctx.fillRect(x - w / 2, y - lh * 1.3, w, lh * 1.3); ctx.strokeRect(x - w / 2, y - lh * 1.3, w, lh * 1.3);   // 바닥 논리 다이
    for (let i = 0; i < Math.ceil(shown); i++) {
      const fr = i < full ? 1 : shown - full, yy = y - lh * 1.3 - (i + 1) * lh - (1 - E.outCubic(fr)) * 90;
      ctx.globalAlpha = fr; ctx.fillStyle = `rgba(${o.rgb || '40,44,54'},0.96)`;
      ctx.beginPath(); ctx.moveTo(x - w / 2, yy + lh); ctx.lineTo(x - w / 2, yy); ctx.lineTo(x - w / 2 + sk, yy - sk * 0.4); ctx.lineTo(x + w / 2 + sk, yy - sk * 0.4); ctx.lineTo(x + w / 2 + sk, yy + lh - sk * 0.4); ctx.lineTo(x + w / 2, yy + lh); ctx.closePath(); ctx.fill();
      ctx.strokeRect(x - w / 2, yy, w, lh - 2);
      line(ctx, [[x - w / 2, yy], [x - w / 2 + sk, yy - sk * 0.4], [x + w / 2 + sk, yy - sk * 0.4], [x + w / 2 + sk, yy + lh - sk * 0.4 - 2], [x + w / 2, yy + lh - 2]]);
    }
    ctx.globalAlpha = 1; ctx.shadowBlur = 0;
    if (f > 0 && full > 0) {                                     // 층을 꿰뚫는 수직 통로에 빛이 오름
      const top = y - lh * 1.3 - full * lh;
      for (let c = 0; c < 6; c++) {
        const xx = x - w * 0.36 + c * w * 0.144; ctx.strokeStyle = `rgba(255,214,130,${0.35 * f})`; ctx.lineWidth = 1.6; line(ctx, [[xx, y - 4], [xx, top + 4]]);
        const u = ((t * 0.9 + c * 0.17) % 1), yy = M.lerp(y - 6, top + 6, u); glow(ctx, xx, yy, 10, 0.9 * f * Math.sin(u * Math.PI));
      }
    }
    ctx.restore();
    return y - lh * 1.3 - full * lh;
  }

  // ================================================================ 대화 말풍선 (k110)
  // it: w h · at 켜짐(cue|초) · reply 답 줄(cue|초) · rows 줄 수
  D.nxnvd_bubble = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 560, h = it.h || 300, ta = tt(info, it.at, 0), ty = tt(info, it.reply, ta + 1.6);
    const p = E.inOutSine(seg(age, ta, ta + 1.1)), lit = seg(age, ta + 0.5, ta + 1.6);
    if (p <= 0) return;
    ctx.save();
    glow(ctx, 0, 0, w * 0.95, 0.22 * lit * (0.9 + 0.1 * Math.sin(t * 1.6)));
    const pts = [[-w / 2 + 30, h / 2], [-w / 2 + 40, h / 2 + 70], [-w / 2 + 110, h / 2]];
    ctx.fillStyle = `rgba(30,27,20,${0.85 * lit})`; rr(ctx, -w / 2, -h / 2, w, h, 46); ctx.fill();
    chalk(ctx, `rgba(232,199,90,${0.95})`, 5, 18, 'rgba(255,215,140,0.75)');
    ctx.setLineDash([plen([[0, 0], [w * 2 + h * 2, 0]]) * p, 99999]); rr(ctx, -w / 2, -h / 2, w, h, 46); ctx.stroke(); ctx.setLineDash([]);
    if (p > 0.6) part(ctx, pts, seg(p, 0.6, 1));
    ctx.shadowBlur = 0;
    const tw = seg(age, ta + 1.0, ty), rows = it.rows || 3;
    if (age < ty) {                                                   // 점 셋이 깜빡임 (생각 중)
      for (let i = 0; i < 3; i++) { const b = 0.5 + 0.5 * Math.sin(t * 6 - i * 0.9); ctx.fillStyle = `rgba(255,236,190,${(0.35 + 0.6 * b) * tw})`; ctx.beginPath(); ctx.arc(-46 + i * 46, -6 * b, 13, 0, TAU); ctx.fill(); }
    } else {                                                          // 답 줄이 차례로 쳐짐
      for (let r = 0; r < rows; r++) {
        const f = E.outCubic(seg(age, ty + r * 0.45, ty + r * 0.45 + 0.6)), lw = (r === rows - 1 ? 0.55 : 0.86) * (w - 110);
        ctx.fillStyle = 'rgba(255,236,190,0.85)'; rr(ctx, -w / 2 + 55, -h / 2 + 70 + r * 64, lw * f, 20, 10); ctx.fill();
      }
    }
    ctx.restore();
  };
  X.SELF.nxnvd_bubble = 0.01;

  // ================================================================ 질문 말풍선이 늘고 칩 불빛이 켜짐 (k111)
  // it: w h 영역 · n · at 시작(cue|초) · dur 다 늘어나는 시간 · seed · ch 칩 줄 y(상대)
  D.nxnvd_asks = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 760, H = it.h || 420, n = it.n || 60, t0 = tt(info, it.at, 0), du = it.dur || 4, R = M.rng(it.seed || 11);
    const cy = it.ch == null ? H / 2 + 40 : it.ch;
    const pts = []; for (let i = 0; i < n; i++) pts.push([(R() - 0.5) * W, -H / 2 + R() * (H * 0.62), R()]);
    ctx.save();
    const on = seg(age, t0, t0 + 0.6);
    chalk(ctx, `rgba(239,232,216,${0.55 * on})`, 2, 0); line(ctx, [[-W / 2 - 30, cy + 26], [W / 2 + 30, cy + 26]]);
    pts.forEach(([x, y, r], i) => {
      const tb = t0 + du * Math.pow(i / n, 0.55), f = seg(age, tb, tb + 0.35); if (f <= 0) return;
      const e = E.outBack ? E.outBack(f) : E.outCubic(f), cx = Math.round(x / 38) * 38;
      const hot = Math.exp(-Math.max(0, age - tb) * 1.4), steady = 0.35 + 0.25 * Math.sin(t * 2 + r * 9);
      ctx.strokeStyle = `rgba(255,214,130,${0.22 * f})`; ctx.lineWidth = 1.2; line(ctx, [[x, y + 18], [cx, cy - 10]]);    // 말풍선 → 칩 빛줄
      glow(ctx, cx, cy, 34, (0.25 + 0.6 * hot) * f);
      ctx.fillStyle = `rgba(255,${200 + 30 * hot},${120 + 60 * hot},${(steady + 0.5 * hot) * f})`; ctx.fillRect(cx - 9, cy - 9, 18, 18);
      ctx.save(); ctx.translate(x, y); ctx.scale(e * (0.7 + 0.5 * r), e * (0.7 + 0.5 * r));
      chalk(ctx, 'rgba(239,232,216,0.9)', 2.4, 6); ctx.fillStyle = 'rgba(16,18,24,0.92)';
      rr(ctx, -28, -20, 56, 36, 12); ctx.fill(); ctx.stroke(); line(ctx, [[-14, 16], [-18, 28], [-4, 16]]);
      ctx.shadowBlur = 0; say(ctx, '?', 0, 9, { font: 'sans', size: 26, color: GOLD, weight: 800 });
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxnvd_asks = 0.01;

  // ================================================================ 추론: 질문 쪽지 → 칩 → 답 쪽지 (k112)
  // it: q c a (cue|초 각 그림이 그려짐) · more (사람이 늘고 굵어짐) · gap 사이 거리
  D.nxnvd_infer = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, G = it.gap || 520, tq = tt(info, it.q, 0), tc = tt(info, it.c, 0.6), ta = tt(info, it.a, 1.2), tm = tt(info, it.more, 99);
    const m = E.inOutSine(seg(age, tm, tm + 3.2));
    ctx.save();
    const note = (x, y, s, f, col) => { if (f <= 0) return; ctx.save(); ctx.globalAlpha *= f; ctx.translate(x, y - (1 - E.outCubic(f)) * 30); ctx.rotate(-0.04);
      chalk(ctx, col, 3.4, 8); ctx.fillStyle = 'rgba(16,18,24,0.95)'; rr(ctx, -95, -70, 190, 140, 8); ctx.fill(); ctx.stroke();
      ctx.shadowBlur = 0; say(ctx, s, 0, 30, { font: 'serif', size: 96, color: col, weight: 800 }); ctx.restore(); };
    const fq = seg(age, tq, tq + 0.5), fc = seg(age, tc, tc + 0.7), fa = seg(age, ta, ta + 0.5);
    note(-G, 0, '?', fq, LIGHT);
    // 화살표 (굵어짐) + 흐르는 빛
    [[-G + 115, -150 + 0, G - 115]].forEach(() => {});
    const arrow = (x0, x1, f) => { if (f <= 0) return; const lw = 4 + 14 * m; chalk(ctx, `rgba(232,199,90,0.9)`, lw, 14, 'rgba(255,215,140,0.6)');
      const xe = M.lerp(x0, x1, E.outCubic(f)); line(ctx, [[x0, 0], [xe, 0]]); if (f >= 1) line(ctx, [[x1 - 24 - lw, -18 - lw], [x1, 0], [x1 - 24 - lw, 18 + lw]]);
      ctx.shadowBlur = 0; const nq = 4 + Math.round(18 * m);
      for (let i = 0; i < nq; i++) { const u = ((t * (0.5 + 0.6 * m) + i / nq) % 1); glow(ctx, M.lerp(x0, x1, u), (i % 3 - 1) * 4 * m, 9 + 6 * m, 0.85 * f * Math.sin(u * Math.PI), '255,236,190'); } };
    arrow(-G + 115, -150, seg(age, tc - 0.3, tc + 0.3));
    arrow(150, G - 115, seg(age, ta - 0.3, ta + 0.3));
    if (fc > 0) { const heat = 0.3 + 0.7 * m * (0.85 + 0.15 * Math.sin(t * 7)); ctx.save(); ctx.globalAlpha *= fc; chip(ctx, 0, 0, 1.7, { glow: heat, core: heat, label: 'GPU', ls: 46 }); ctx.restore(); }
    note(G, 0, '!', fa, GOLD);
    if (m > 0) {                                                       // 질문하는 사람이 늘어남 (질문 쪽지 아래)
      const N = Math.round(1 + 23 * m), R = M.rng(5);
      for (let i = 0; i < 24; i++) { const f = seg(N - i, 0, 1); if (f <= 0) continue; const col = i % 7 === 0 ? 'rgba(232,199,90,0.95)' : 'rgba(239,232,216,0.85)';
        const r = Math.floor(i / 8), c = i % 8; person(ctx, -G - 175 + c * 50 + (r % 2) * 22 + (R() - 0.5) * 8, 250 + r * 62, 0.62, col); }
    } else if (age > tq) person(ctx, -G, 250, 0.62);
    ctx.restore();
  };
  X.SELF.nxnvd_infer = 0.01;

  // ================================================================ 손에 쥔 휴대폰 (k113)
  // it: at 올라옴(cue|초) · lit 화면 켜짐 · s 크기
  D.nxnvd_hand = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.at, 0), tl = tt(info, it.lit, ta + 0.8), up = E.outCubic(seg(age, ta, ta + 1.2)), L = seg(age, tl, tl + 0.9);
    if (up <= 0) return;
    ctx.save(); ctx.translate(0, (1 - up) * 380); ctx.globalAlpha *= up; ctx.rotate(-0.08);
    const W = 250, H = 480;
    glow(ctx, 0, -H * 0.1, 420, 0.35 * L * (0.92 + 0.08 * Math.sin(t * 1.3)));
    const gb = ctx.createLinearGradient(0, -H / 2 - 520, 0, -H / 2);                  // 위로 번지는 빛
    gb.addColorStop(0, 'rgba(255,220,150,0)'); gb.addColorStop(1, `rgba(255,220,150,${0.18 * L})`);
    ctx.fillStyle = gb; ctx.beginPath(); ctx.moveTo(-W * 0.45, -H / 2); ctx.lineTo(W * 0.45, -H / 2); ctx.lineTo(W * 1.3, -H / 2 - 520); ctx.lineTo(-W * 1.3, -H / 2 - 520); ctx.closePath(); ctx.fill();
    ctx.fillStyle = 'rgba(12,13,17,0.98)'; rr(ctx, -W / 2, -H / 2, W, H, 38); ctx.fill();
    const sg = ctx.createLinearGradient(0, -H / 2, 0, H / 2); sg.addColorStop(0, `rgba(255,232,180,${0.75 * L})`); sg.addColorStop(1, `rgba(232,180,90,${0.45 * L})`);
    ctx.fillStyle = sg; rr(ctx, -W / 2 + 16, -H / 2 + 40, W - 32, H - 80, 18); ctx.fill();
    chalk(ctx, 'rgba(239,232,216,0.95)', 4.5, 14); rr(ctx, -W / 2, -H / 2, W, H, 38); ctx.stroke();
    ctx.shadowBlur = 0;
    if (L > 0.5) { ctx.fillStyle = 'rgba(40,32,18,0.8)'; rr(ctx, -W / 2 + 34, -H / 2 + 80, W - 100, 56, 16); ctx.fill(); rr(ctx, -W / 2 + 64, -H / 2 + 160, W - 100, 56, 16); ctx.fill();
      rr(ctx, -W / 2 + 34, -H / 2 + 240, W - 120, 56, 16); ctx.fill(); }
    // 손: 엄지(왼쪽) · 손가락 넷(오른쪽) · 손바닥 아래
    chalk(ctx, 'rgba(239,232,216,0.92)', 4.5, 10);
    ctx.fillStyle = 'rgba(14,15,20,0.97)';
    ctx.beginPath(); ctx.moveTo(-W / 2 - 40, H / 2 + 260); ctx.bezierCurveTo(-W / 2 - 70, H / 2 + 60, -W / 2 - 60, H * 0.12, -W / 2 + 6, H * 0.02);
    ctx.bezierCurveTo(-W / 2 + 40, -H * 0.02, -W / 2 + 46, H * 0.1, -W / 2 + 16, H * 0.2); ctx.bezierCurveTo(-W / 2 + 4, H * 0.3, W / 2 + 10, H * 0.36, W / 2 + 40, H * 0.42);
    ctx.lineTo(W / 2 + 70, H / 2 + 260); ctx.closePath(); ctx.fill(); ctx.stroke();
    for (let i = 0; i < 4; i++) { const y = -H * 0.18 + i * 62; ctx.beginPath(); ctx.ellipse(W / 2 + 6, y, 30, 25, 0, -Math.PI / 2, Math.PI / 2); ctx.fill(); ctx.stroke(); }
    ctx.restore();
  };
  X.SELF.nxnvd_hand = 0.01;

  // ================================================================ 하루하루 등락 막대 (k114 · k118)
  // it: vals [[날짜, %]…] · hi 크게 보일 막대 번호 · hit(cue|초) 그 막대가 솟음 · at 나머지 막대 시작 · step · w (전체 폭) · px (1% 높이)
  //     lab 막대 끝 큰 글 · sub 막대 아래 작은 글 · ls 큰 글 크기 · dim(cue|초) 막대들이 흐려짐
  D.nxnvd_daybars = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, V = it.vals || [], n = V.length, W = it.w || 1200, px = it.px || 14, bw = W / n * 0.62;
    const t0 = tt(info, it.at, 0), th = tt(info, it.hit, 2), st = it.step || 0.06, dimT = tt(info, it.dim, 99);
    const dm = 1 - 0.65 * seg(age, dimT, dimT + 0.6), a0 = fade(age, it);
    ctx.save(); ctx.globalAlpha *= a0 * dm;
    chalk(ctx, 'rgba(239,232,216,0.55)', 2, 0); line(ctx, [[-W / 2 - 40, 0], [W / 2 + 40, 0]]);
    say(ctx, '0', -W / 2 - 64, 10, { font: 'sans', size: 26, color: GRAY, weight: 600 });
    V.forEach(([d, v], i) => {
      const x = -W / 2 + (i + 0.5) * (W / n), isHi = i === it.hi, tb = isHi ? th : t0 + i * st, f = E.outCubic(seg(age, tb, tb + (isHi ? 0.9 : 0.35)));
      if (f <= 0) return;
      const h = -v * px * f, up = v >= 0, col = isHi ? (up ? '232,199,90' : '208,101,91') : up ? '239,232,216' : '208,101,91';
      if (isHi) glow(ctx, x, h, 160 + 40 * Math.sin(t * 2), 0.35 * f, up ? '255,214,130' : '230,120,100');
      ctx.fillStyle = `rgba(${col},${isHi ? 0.95 : 0.45})`; ctx.fillRect(x - bw / 2, Math.min(0, h), bw, Math.abs(h));
      if (isHi) { ctx.strokeStyle = `rgba(${col},1)`; ctx.lineWidth = 3; ctx.shadowBlur = 16; ctx.shadowColor = `rgba(${col},0.8)`; ctx.strokeRect(x - bw / 2, Math.min(0, h), bw, Math.abs(h)); ctx.shadowBlur = 0;
        const lo = it.labOut == null ? 1 : 1 - seg(age, tt(info, it.labOut, 99), tt(info, it.labOut, 99) + 0.4);
        if (it.lab && f > 0.6 && lo > 0) say(ctx, it.lab, x + (it.lx || 0), h + (up ? -30 : 100), { font: 'serif', size: it.ls || 104, color: up ? GOLD : RED, weight: 800, alpha: seg(f, 0.6, 1) * lo });
        if (it.sub) say(ctx, it.sub, x, up ? 54 : -24, { font: 'sans', size: 30, color: LIGHT, weight: 600, alpha: f }); }
    });
    ctx.restore();
  };
  X.SELF.nxnvd_daybars = 0.01;

  // ================================================================ 데이터센터 선반: 범용(회색) → 가속(금빛) (k115)
  // it: n 선반 수 · rw rh 선반 크기 · gap · acc(cue|초) 바뀌기 시작 · step
  D.nxnvd_racks = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 9, rw = it.rw || 86, rh = it.rh || 300, gp = it.gap || 26, ta = tt(info, it.acc, 99), st = it.step || 0.22;
    const W = n * rw + (n - 1) * gp, a0 = fade(age, it), R = M.rng(it.seed || 21);
    ctx.save(); ctx.globalAlpha *= a0;
    for (let i = 0; i < n; i++) {
      const x = -W / 2 + i * (rw + gp), g = E.inOutSine(seg(age, ta + i * st, ta + i * st + 0.6));
      if (g > 0) glow(ctx, x + rw / 2, -rh / 2, rh * 0.7, 0.18 * g);
      ctx.fillStyle = 'rgba(14,16,21,0.95)'; ctx.fillRect(x, -rh, rw, rh);
      chalk(ctx, g > 0.5 ? 'rgba(232,199,90,0.95)' : 'rgba(167,162,150,0.75)', 2.6, g * 12, 'rgba(255,215,140,0.6)'); ctx.strokeRect(x, -rh, rw, rh); ctx.shadowBlur = 0;
      for (let r = 0; r < 12; r++) {
        const y = -rh + 14 + r * (rh - 24) / 12, on = 0.35 + 0.65 * Math.max(0, Math.sin(t * (1.2 + R() * 3) + R() * 6));
        ctx.fillStyle = `rgba(167,162,150,${0.35 * (1 - g)})`; ctx.fillRect(x + 8, y, rw - 16, 3);
        if (g > 0) { ctx.fillStyle = `rgba(255,214,140,${0.85 * g * on})`; ctx.fillRect(x + 8, y, (rw - 30) * (0.4 + 0.6 * R()), 3); ctx.fillRect(x + rw - 14, y - 1, 5, 5); }
      }
    }
    chalk(ctx, 'rgba(239,232,216,0.4)', 2, 0); line(ctx, [[-W / 2 - 40, 2], [W / 2 + 40, 2]]);
    ctx.restore();
  };
  X.SELF.nxnvd_racks = 0.01;

  // ================================================================ 빈 가게 → 손님이 쏟아져 들어옴 (k187)
  // it: sign 간판 글 · open(cue|초) 문이 열림 · flood(cue|초) 사람 점이 몰려옴 · n · w h
  D.nxnvd_shop = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 560, h = it.h || 380, to = tt(info, it.open, 1), tf = tt(info, it.flood, to + 0.6), n = it.n || 140;
    const a0 = fade(age, it), op = E.inOutSine(seg(age, to, to + 1.0)), fl = seg(age, tf, tf + 0.5);
    ctx.save(); ctx.globalAlpha *= a0;
    const lit = 0.55 + 0.45 * op;
    glow(ctx, 0, -h * 0.45, w * 0.9, 0.18 * lit);
    chalk(ctx, 'rgba(239,232,216,0.92)', 4, 10);
    ctx.fillStyle = 'rgba(14,16,21,0.96)'; ctx.fillRect(-w / 2, -h, w, h); ctx.strokeRect(-w / 2, -h, w, h);
    line(ctx, [[-w / 2 - 40, -h], [0, -h - 120], [w / 2 + 40, -h]]);                             // 지붕
    // 간판
    ctx.fillStyle = 'rgba(30,26,16,0.95)'; rr(ctx, -w * 0.36, -h - 98, w * 0.72, 74, 10); ctx.fill();
    chalk(ctx, 'rgba(232,199,90,0.95)', 3.5, 14, 'rgba(255,215,140,0.6)'); rr(ctx, -w * 0.36, -h - 98, w * 0.72, 74, 10); ctx.stroke(); ctx.shadowBlur = 0;
    if (it.sign) say(ctx, it.sign, 0, -h - 46, { font: 'sans', size: 44, color: GOLD, weight: 800 });
    // 창 (따뜻한 불빛)
    [[-w * 0.36, -h * 0.72], [w * 0.14, -h * 0.72]].forEach(([x, y]) => {
      const g = ctx.createLinearGradient(0, y, 0, y + h * 0.36); g.addColorStop(0, `rgba(255,226,160,${0.55 * lit})`); g.addColorStop(1, `rgba(232,180,90,${0.25 * lit})`);
      ctx.fillStyle = g; ctx.fillRect(x, y, w * 0.22, h * 0.34); chalk(ctx, 'rgba(239,232,216,0.85)', 2.6, 0); ctx.strokeRect(x, y, w * 0.22, h * 0.34);
      line(ctx, [[x + w * 0.11, y], [x + w * 0.11, y + h * 0.34]]);
    });
    // 문 (열리면 안쪽 빛이 쏟아짐)
    const dw = w * 0.2, dh = h * 0.52, dx = -dw / 2;
    if (op > 0) { const g = ctx.createRadialGradient(0, -dh / 2, 0, 0, -dh / 2, dh * 1.6); g.addColorStop(0, `rgba(255,236,190,${0.9 * op})`); g.addColorStop(1, 'rgba(255,236,190,0)');
      ctx.fillStyle = `rgba(255,232,170,${0.85 * op})`; ctx.fillRect(dx, -dh, dw, dh); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(dx, 0); ctx.lineTo(dx + dw, 0); ctx.lineTo(dx + dw + 260 * op, 120); ctx.lineTo(dx - 260 * op, 120); ctx.closePath(); ctx.fill(); }
    chalk(ctx, 'rgba(239,232,216,0.92)', 3.5, 8); ctx.strokeRect(dx, -dh, dw, dh);
    ctx.fillStyle = 'rgba(20,22,28,0.98)'; const lw = dw * (1 - 0.82 * op);                       // 문짝이 안쪽으로 열림 (폭이 줄어듦)
    ctx.beginPath(); ctx.moveTo(dx, 0); ctx.lineTo(dx, -dh); ctx.lineTo(dx + lw, -dh + 14 * op); ctx.lineTo(dx + lw, -14 * op); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.shadowBlur = 0;
    chalk(ctx, 'rgba(239,232,216,0.45)', 2, 0); line(ctx, [[-960, 0], [960, 0]]);
    if (fl > 0) {                                                                                 // 사람 점들이 양쪽에서 문으로
      const R = M.rng(it.seed || 41);
      for (let i = 0; i < n; i++) {
        const side = R() < 0.5 ? -1 : 1, sx = side * (520 + R() * 560), sy = 40 + R() * 300, born = tf + R() * 3.2, sp = 0.35 + R() * 0.35;
        const u = (age - born) * sp; if (u <= 0) continue; const uu = u % 1.0, cyc = Math.floor(u);
        if (cyc > 2) continue;
        const e = E.inCubic(uu), x = M.lerp(sx, 0, e), y = M.lerp(sy, -10, e), s = M.lerp(1, 0.4, e);
        const col = R() < 0.18 ? '232,199,90' : '239,232,216', al = Math.min(1, uu * 6) * (1 - Math.pow(uu, 8));
        ctx.fillStyle = `rgba(${col},${0.9 * al})`; ctx.beginPath(); ctx.arc(x, y - 22 * s, 7 * s, 0, TAU); ctx.fill();
        ctx.fillRect(x - 6 * s, y - 14 * s, 12 * s, 16 * s);
      }
    }
    ctx.restore();
  };
  X.SELF.nxnvd_shop = 0.01;

  // ================================================================ 매출 계단 (k116)
  // it: vals [[값, cue|초, 아래 글, 위 글(비우면 없음)]…] · hmax · bw · gap · vmax
  D.nxnvd_stairs = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, V = it.vals || [], H = it.hmax || 520, bw = it.bw || 200, gp = it.gap || 70, vmax = it.vmax || Math.max(...V.map((v) => v[0]));
    const W = V.length * bw + (V.length - 1) * gp, a0 = fade(age, it);
    ctx.save(); ctx.globalAlpha *= a0;
    chalk(ctx, 'rgba(239,232,216,0.5)', 2, 0); line(ctx, [[-W / 2 - 50, 0], [W / 2 + 50, 0]]);
    if (it.ghost !== false) { const gp2 = E.inOutSine(seg(age, 0, 1.4)); ctx.save(); ctx.setLineDash([10, 10]); ctx.strokeStyle = 'rgba(239,232,216,0.28)'; ctx.lineWidth = 2;
      V.forEach(([v], i) => { const x = -W / 2 + i * (bw + gp), hh = H * v / vmax; if (i / V.length <= gp2) ctx.strokeRect(x, -hh, bw, hh); }); ctx.restore(); }
    let prev = null;
    V.forEach(([v, c, lab, top, hide], i) => {
      const tb = tt(info, c, i * 0.8), f = E.outCubic(seg(age, tb, tb + 0.8)), x = -W / 2 + i * (bw + gp), h = H * v / vmax * f;
      if (f <= 0) { prev = null; return; }
      const last = i === V.length - 1;
      glow(ctx, x + bw / 2, -h, bw * 1.1, (last ? 0.32 : 0.14) * f);
      const g = ctx.createLinearGradient(0, -h, 0, 0); g.addColorStop(0, `rgba(232,199,90,${last ? 0.95 : 0.7})`); g.addColorStop(1, 'rgba(232,199,90,0.18)');
      ctx.fillStyle = g; ctx.fillRect(x, -h, bw, h);
      chalk(ctx, 'rgba(255,226,160,0.95)', 3, 14, 'rgba(255,215,140,0.6)'); ctx.strokeRect(x, -h, bw, h); ctx.shadowBlur = 0;
      if (lab) say(ctx, lab, x + bw / 2, 52, { font: 'sans', size: it.lsz || 30, color: LIGHT, weight: 600, alpha: f });
      const th = hide == null ? 99 : tt(info, hide, 99), ha = 1 - seg(age, th, th + 0.5);
      if (top && ha > 0) say(ctx, top, x + bw / 2, -h - 26, { font: 'serif', size: it.tsz || 56, color: last ? GOLD : LIGHT, weight: 800, alpha: seg(f, 0.5, 1) * ha });
      if (prev && f < 1) {                                                   // 빛 점이 앞 칸 꼭대기에서 뛰어오름
        const u = E.inOutSine(f), px0 = prev[0], py0 = prev[1], px1 = x + bw / 2, py1 = -h;
        const hx = M.lerp(px0, px1, u), hy = M.lerp(py0, py1, u) - Math.sin(u * Math.PI) * 120; glow(ctx, hx, hy, 34, 0.95);
      }
      prev = [x + bw / 2, -H * v / vmax];
    });
    ctx.restore();
  };
  X.SELF.nxnvd_stairs = 0.01;

  // ================================================================ 웨이퍼 → 두 조각이 이어진 한 칩 (k117)
  // it: R 웨이퍼 반지름 · ret(cue|초) 최대 크기 틀 · two 두 조각 빛 · join 조각이 떠올라 오른쪽에서 이어짐 · to [x, y] 이어질 곳(상대) · grow 키움 (sc 는 엔진 배율이라 쓰지 않음)
  D.nxnvd_wafer = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.R || 300, cw = it.cw || 64, ch = it.ch || 80, tr = tt(info, it.ret, 1), t2 = tt(info, it.two, tr + 1), tj = tt(info, it.join, t2 + 1);
    const a0 = fade(age, it), to = it.to || [700, 0], sc = it.grow || 2.6;
    ctx.save(); ctx.globalAlpha *= a0;
    ctx.save(); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.clip();
    const g = ctx.createRadialGradient(-R * 0.3, -R * 0.3, 0, 0, 0, R); g.addColorStop(0, 'rgba(127,179,200,0.22)'); g.addColorStop(1, 'rgba(60,90,120,0.08)');
    ctx.fillStyle = g; ctx.fillRect(-R, -R, R * 2, R * 2);
    ctx.strokeStyle = 'rgba(200,225,240,0.35)'; ctx.lineWidth = 1.2;
    for (let x = -R; x <= R; x += cw) line(ctx, [[x, -R], [x, R]]);
    for (let y = -R; y <= R; y += ch) line(ctx, [[-R, y], [R, y]]);
    // 무지개 빛 반사
    const sh = (t * 0.15) % 2 - 0.5; const gs = ctx.createLinearGradient(-R + sh * R * 2, -R, R + sh * R * 2, R);
    gs.addColorStop(0.3, 'rgba(255,255,255,0)'); gs.addColorStop(0.5, 'rgba(220,240,255,0.10)'); gs.addColorStop(0.7, 'rgba(255,255,255,0)');
    ctx.fillStyle = gs; ctx.fillRect(-R, -R, R * 2, R * 2);
    ctx.restore();
    chalk(ctx, 'rgba(220,235,245,0.9)', 3.5, 10, 'rgba(160,210,235,0.5)'); ctx.beginPath(); ctx.arc(0, 0, R, 0.14, TAU - 0.14); ctx.stroke(); ctx.shadowBlur = 0;
    // 최대 크기 틀 (한 번에 찍을 수 있는 가장 큰 조각 = 칸 2×3)
    const rw = cw * 2, rh = ch * 3, d1 = [-cw * 2, -ch * 1.5], d2 = [0, -ch * 1.5];
    const fr = E.outCubic(seg(age, tr, tr + 0.8));
    if (fr > 0) { ctx.save(); ctx.setLineDash([12, 9]); chalk(ctx, `rgba(232,199,90,${fr})`, 3.5, 12, 'rgba(255,215,140,0.6)');
      const ox = M.lerp(-R * 0.9, d1[0], fr); ctx.strokeRect(ox, d1[1], rw, rh); ctx.restore(); }
    const f2 = seg(age, t2, t2 + 0.6), fj = E.inOutSine(seg(age, tj, tj + 1.6));
    [d1, d2].forEach(([x, y], i) => {
      const ff = i === 0 ? f2 : seg(age, t2 + 0.4, t2 + 1.0); if (ff <= 0) return;
      ctx.fillStyle = `rgba(232,199,90,${0.35 * ff * (1 - 0.6 * fj)})`; ctx.fillRect(x, y, rw, rh);
      if (fj <= 0) { chalk(ctx, `rgba(255,226,160,${ff})`, 3, 12, 'rgba(255,215,140,0.6)'); ctx.strokeRect(x, y, rw, rh); ctx.shadowBlur = 0; }
    });
    if (fj > 0) {                                                       // 두 조각이 떠올라 커지며 오른쪽에서 맞붙음
      const S = M.lerp(1, sc, fj), gap = 22 * sc;
      [d1, d2].forEach(([x, y], i) => {
        const tx = to[0] + (i === 0 ? -gap / 2 - rw * sc : gap / 2), ty = to[1] - rh * sc / 2;
        const cx = M.lerp(x, tx, fj), cy = M.lerp(y, ty, fj) - Math.sin(fj * Math.PI) * 120;
        ctx.fillStyle = 'rgba(30,26,16,0.96)'; ctx.fillRect(cx, cy, rw * S, rh * S);
        const gg = ctx.createLinearGradient(cx, cy, cx + rw * S, cy + rh * S); gg.addColorStop(0, 'rgba(232,199,90,0.35)'); gg.addColorStop(1, 'rgba(232,199,90,0.12)');
        ctx.fillStyle = gg; ctx.fillRect(cx, cy, rw * S, rh * S);
        chalk(ctx, 'rgba(255,226,160,0.95)', 3.5, 16, 'rgba(255,215,140,0.7)'); ctx.strokeRect(cx, cy, rw * S, rh * S); ctx.shadowBlur = 0;
        ctx.strokeStyle = 'rgba(255,226,160,0.22)'; ctx.lineWidth = 1; for (let q = 1; q < 6; q++) line(ctx, [[cx + 10, cy + q * rh * S / 6], [cx + rw * S - 10, cy + q * rh * S / 6]]);
      });
      const fb = seg(fj, 0.85, 1);
      if (fb > 0) {                                                   // 빛의 다리 + 둘을 감싸는 한 칩 테두리
        const bx0 = to[0] - gap / 2 - 4, bx1 = to[0] + gap / 2 + 4, H = rh * sc;
        for (let q = 0; q < 7; q++) { const yy = to[1] - H * 0.36 + q * H * 0.12; ctx.strokeStyle = `rgba(255,236,190,${0.95 * fb})`; ctx.lineWidth = 5; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(255,215,140,0.9)'; line(ctx, [[bx0, yy], [bx1, yy]]); }
        ctx.shadowBlur = 0;
        for (let q = 0; q < 14; q++) { const u = ((t * 1.4 + q / 14) % 1), yy = to[1] - H * 0.36 + (q % 7) * H * 0.12; glow(ctx, M.lerp(q < 7 ? bx0 - 60 : bx1 + 60, q < 7 ? bx1 + 60 : bx0 - 60, u), yy, 12, 0.9 * fb * Math.sin(u * Math.PI), '255,246,220'); }
        ctx.save(); ctx.setLineDash([]); chalk(ctx, `rgba(239,232,216,${0.9 * fb})`, 4, 12); rr(ctx, to[0] - gap / 2 - rw * sc - 34, to[1] - H / 2 - 34, rw * sc * 2 + gap + 68, H + 68, 18); ctx.stroke(); ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxnvd_wafer = 0.01;

  // ================================================================ 저울 (k119): a 에 왼쪽 접시('적은 계산') 쪽으로 기울고, b 에 오른쪽 접시로 '추론' 칩이 떨어져 균형
  // it: a b (cue|초) · la lb 접시 아래 글 · bl 팔 길이 · post 기둥 높이
  D.nxnvd_scale = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, bl = it.bl || 400, H = it.post || 420, sl = 170, pr = 125, ta = tt(info, it.a, 1), tb = tt(info, it.b, 3);
    const ang = 0.16 * spring(age - (ta + 0.25)) - 0.16 * spring(age - (tb + 0.55));
    const a0 = E.outCubic(seg(age, 0, 0.8));
    ctx.save(); ctx.globalAlpha *= a0;
    chalk(ctx, 'rgba(239,232,216,0.92)', 6, 12);
    line(ctx, [[0, 0], [0, H]]); line(ctx, [[-140, H], [140, H]]);
    const ends = [-1, 1].map((sd) => [Math.cos(ang) * bl * sd, Math.sin(ang) * bl * sd * -1]);
    line(ctx, [ends[0], ends[1]]);
    const pans = ends.map(([ex, ey]) => { const py = ey + sl; ctx.lineWidth = 2.5; line(ctx, [[ex, ey], [ex - pr * 0.8, py]]); line(ctx, [[ex, ey], [ex + pr * 0.8, py]]);
      ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(ex, py, pr, pr * 0.22, 0, 0, Math.PI); ctx.stroke(); line(ctx, [[ex - pr, py], [ex + pr, py]]); return [ex, py]; });
    ctx.shadowBlur = 0;
    // 왼쪽: '적은 계산' 추 (가볍게 떨어짐)
    const fa = seg(age, ta, ta + 0.3);
    if (fa > 0) { const [px, py] = pans[0], y = M.lerp(py - 420, py - 34, E.inCubic(fa)); chip(ctx, px, y, 0.42, { glow: 0.2 }); }
    // 오른쪽: '추론' 칩 셋 (하나씩)
    for (let i = 0; i < 3; i++) { const st = tb + i * 0.18, f = seg(age, st, st + 0.32); if (f <= 0) continue;
      const [px, py] = pans[1], tx = px + (i - 1) * 64, ty = py - 34 - (i === 1 ? 52 : 0); chip(ctx, tx, M.lerp(ty - 440, ty, E.inCubic(f)), 0.42, { glow: 0.8, core: 0.8 }); }
    const fb = seg(age, tb + 0.6, tb + 1.4);
    if (fb > 0) glow(ctx, 0, 0, 90, 0.8 * fb * (0.85 + 0.15 * Math.sin(t * 3)));
    ctx.fillStyle = fb > 0 ? '#fff4d6' : '#d0655b'; ctx.beginPath(); ctx.arc(0, 0, 13, 0, TAU); ctx.fill();
    const lab = (s, x, y, on, col) => { if (s && on > 0) say(ctx, s, x, y, { font: 'serif', size: it.lsz || 68, color: col, weight: 800, alpha: on }); };
    lab(it.la, pans[0][0], pans[0][1] + 110, seg(age, ta, ta + 0.4), LIGHT);
    lab(it.lb, pans[1][0], pans[1][1] + 110, seg(age, tb, tb + 0.4), GOLD);
    ctx.restore();
  };
  X.SELF.nxnvd_scale = 0.01;

  // ================================================================ 분필 세계 지도 (k124 · k125 · k126 · k127 · k138)
  // it: proj {lon0, lat0, kx} (조각 위치 = (lon0, lat0)) · box [lon0, lat0, lon1, lat1] 그릴 범위 · draw 그리는 시간(0 = 이미) · base false 면 바탕 없이 빛만
  //     hi [[iso, cue|초, 'gold'|'red', 채움]] 나라 테두리가 빛남 · chips [[lon0, lat0, lon1, lat1, cue|초, 멈추는 비율, 글, 'x'|'']]
  //     road [[lon, lat]…] + roadT 뒷길 점선 · fade(cue|초) 지도 흐려짐
  const mercP = (pr) => { const m = (d) => Math.log(Math.tan(Math.PI / 4 + (d * Math.PI) / 360)), Rr = (pr.kx * 180) / Math.PI; return (lo, la) => [(lo - pr.lon0) * pr.kx, -(m(la) - m(pr.lat0)) * Rr]; };
  const ringsCache = {};
  function worldRings(pr, box) {
    const key = JSON.stringify([pr, box]); if (ringsCache[key]) return ringsCache[key];
    const G = X.geo; if (!G || !G.c) return { all: [], by: {} };
    const P = mercP(pr), all = [], by = {};
    G.c.forEach((c) => (c.r || []).forEach((ring) => {
      if (ring.length < 6) return;
      const lo = ring.reduce((a, q) => a + q[0], 0) / ring.length, la = ring.reduce((a, q) => a + q[1], 0) / ring.length;
      if (box && (lo < box[0] - 15 || lo > box[2] + 15 || la < box[1] - 10 || la > box[3] + 10)) return;
      const pts = ring.map(([a, b]) => P(a, b)); all.push(pts); (by[c.iso] = by[c.iso] || []).push(pts);
    }));
    return (ringsCache[key] = { all, by });
  }
  D.nxnvd_world = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, pr = it.proj || { lon0: 60, lat0: 30, kx: 6 }, P = mercP(pr), W = worldRings(pr, it.box);
    const dr = it.draw == null ? 1.6 : it.draw, p = dr > 0 ? E.inOutSine(seg(age, 0, dr)) : 1, ft = tt(info, it.fade, 99), fd = 1 - (it.fadeTo == null ? 0.7 : 1 - it.fadeTo) * seg(age, ft, ft + 0.8);
    const a0 = Math.min(1, age / (it.fin || 0.6));
    ctx.save(); ctx.globalAlpha *= a0 * fd;
    if (it.base !== false) {
      ctx.fillStyle = `rgba(30,34,42,${0.5 * p})`;
      W.all.forEach((r) => { ctx.beginPath(); r.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); ctx.fill(); });
      ctx.strokeStyle = 'rgba(239,232,216,0.62)'; ctx.lineWidth = it.lw || 1.8; ctx.lineJoin = 'round';
      if (p >= 1) W.all.forEach((r) => { ctx.beginPath(); r.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); ctx.stroke(); });
      else W.all.forEach((r) => part(ctx, r.concat([r[0]]), p));
    }
    (it.hi || []).forEach(([iso, c, col, fillA]) => {
      const tc = tt(info, c, 0), f = seg(age, tc, tc + 1.0); if (f <= 0) return;
      const rgb = col === 'red' ? '230,110,95' : col === 'teal' ? '127,179,200' : '255,214,130', rs = W.by[iso] || [];
      ctx.save(); ctx.fillStyle = `rgba(${rgb},${(fillA == null ? 0.16 : fillA) * f})`;
      rs.forEach((r) => { ctx.beginPath(); r.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); ctx.fill(); });
      const pul = 0.8 + 0.2 * Math.sin(t * 2.4 + iso.length);
      ctx.strokeStyle = `rgba(${rgb},${0.95 * pul})`; ctx.lineWidth = (it.hw || 3.2); ctx.shadowBlur = 16; ctx.shadowColor = `rgba(${rgb},0.9)`; ctx.lineJoin = 'round';
      rs.forEach((r) => part(ctx, r.concat([r[0]]), E.inOutSine(f)));
      ctx.restore();
    });
    if (it.road) {                                                                 // 뒷길: 빛 점선이 국경을 돌아감
      const pts = it.road.map(([a, b]) => P(a, b)), tr = tt(info, it.roadT, 0), f = E.inOutSine(seg(age, tr, tr + (it.rdur || 2.0)));
      if (f > 0) { ctx.save(); ctx.setLineDash([14, 12]); ctx.lineDashOffset = -t * 30; chalk(ctx, 'rgba(208,101,91,0.95)', 4, 12, 'rgba(230,110,95,0.7)'); const hd = part(ctx, pts, f); ctx.restore(); if (f < 1) glow(ctx, hd[0], hd[1], 26, 0.9, '255,170,150'); }
    }
    (it.chips || []).forEach(([lo0, la0, lo1, la1, c, stop, lab, mark], i) => {
      const tc = tt(info, c, 0), A = P(lo0, la0), B = P(lo1, la1), st = stop == null ? 1 : stop; if (age < tc) return;
      const u = Math.min(st, (age - tc) / 1.6), e = E.outCubic(u / st) * st, x = M.lerp(A[0], B[0], e), y = M.lerp(A[1], B[1], e) - Math.sin(e * Math.PI) * 30;
      const hitT = tc + 1.6 * st, hit = seg(age, hitT, hitT + 0.4), shake = hit > 0 && hit < 1 ? Math.sin(age * 60) * 6 * (1 - hit) : 0;
      chip(ctx, x + shake, y, it.cs || 0.42, { glow: 0.5, label: lab, ls: 26 });
      if (mark === 'x' && hit > 0) { ctx.save(); chalk(ctx, `rgba(230,110,95,${hit})`, 6, 14, 'rgba(230,110,95,0.8)'); const s = 36; line(ctx, [[x - s, y - s], [x + s, y + s]]); line(ctx, [[x + s, y - s], [x - s, y + s]]); ctx.restore(); }
    });
    ctx.restore();
  };
  X.SELF.nxnvd_world = 0.01;

  // ================================================================ 창고의 칩 상자 (k128 · k129)
  // it: mode 'label' | 'pile' · peel(cue|초) 라벨이 떨어짐 · fake(cue|초) 가짜 라벨이 붙음 · ghost(cue|초) 있지도 않은 회사 점선 건물
  //     seize(cue|초) 압수 띠 · n 상자 수(pile)
  D.nxnvd_crate = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, a0 = fade(age, it);
    ctx.save(); ctx.globalAlpha *= a0;
    if (it.shelves !== false) {                                                     // 뒤쪽 창고 선반 (흐린 분필)
      ctx.save(); ctx.globalAlpha *= 0.32; chalk(ctx, 'rgba(239,232,216,0.8)', 2, 0);
      for (let s = -2; s <= 2; s++) { const x = s * 360; line(ctx, [[x - 150, -420], [x - 150, 120]]); line(ctx, [[x + 150, -420], [x + 150, 120]]);
        for (let r = 0; r < 4; r++) { const y = -400 + r * 130; line(ctx, [[x - 150, y], [x + 150, y]]); for (let b = 0; b < 3; b++) ctx.strokeRect(x - 135 + b * 95, y + 30, 80, 70); } }
      ctx.restore();
      const g = ctx.createRadialGradient(0, -300, 0, 0, -300, 700); g.addColorStop(0, 'rgba(255,226,160,0.10)'); g.addColorStop(1, 'rgba(255,226,160,0)'); ctx.fillStyle = g; ctx.fillRect(-900, -700, 1800, 1000);
    }
    if (it.mode === 'pile') {
      const n = it.n || 12, R = M.rng(it.seed || 7), ts = tt(info, it.seize, 99), sz = seg(age, ts, ts + 0.6);
      const spots = []; let row = 0, col = 0, per = 5; for (let i = 0; i < n; i++) { spots.push([(col - (per - 1) / 2) * 150 + row * 40, -row * 120]); col++; if (col >= per) { row++; col = 0; per--; } }
      spots.forEach(([x, y], i) => { const tb = (it.at || 0) + i * 0.12, f = seg(age, tb, tb + 0.4); if (f <= 0) return;
        crate(ctx, x, y - 60 - (1 - E.outCubic(f)) * 200, 130, 110, { tape: true }); ctx.save(); ctx.globalAlpha *= f; say(ctx, 'GPU', x, y - 48, { font: 'sans', size: 26, color: GRAY, weight: 700 }); ctx.restore(); });
      for (let i = 0; i < 3; i++) { const f = seg(age, (it.at || 0) + 1.2 + i * 0.15, (it.at || 0) + 1.6 + i * 0.15); if (f <= 0) continue;   // 돈다발
        const x = 420 + i * 18, y = -20 - i * 34; ctx.save(); ctx.globalAlpha *= f; chalk(ctx, 'rgba(232,199,90,0.9)', 3, 8); ctx.fillStyle = 'rgba(30,26,16,0.95)'; rr(ctx, x - 70, y - 16, 140, 34, 4); ctx.fill(); ctx.stroke(); line(ctx, [[x - 14, y - 16], [x - 14, y + 18]]); line(ctx, [[x + 14, y - 16], [x + 14, y + 18]]); ctx.restore(); }
      if (sz > 0) {                                                                 // 압수 띠 두 줄이 가로지름
        [[-560, -360, 620, -10], [-600, -80, 640, -300]].forEach(([x0, y0, x1, y1], q) => { const f = E.outCubic(seg(sz, q * 0.3, q * 0.3 + 0.7)); if (f <= 0) return;
          const xe = M.lerp(x0, x1, f), ye = M.lerp(y0, y1, f), an = Math.atan2(y1 - y0, x1 - x0), L = Math.hypot(xe - x0, ye - y0);
          ctx.save(); ctx.translate(x0, y0); ctx.rotate(an); ctx.fillStyle = 'rgba(208,160,60,0.92)'; ctx.fillRect(0, -24, L, 48);
          ctx.beginPath(); ctx.rect(0, -24, L, 48); ctx.clip(); for (let s = 0; s < L; s += 300) say(ctx, '압수 · SEIZED', s + 150, 13, { font: 'sans', size: 30, color: '#1d1c1a', weight: 800 }); ctx.restore(); });
      }
      ctx.restore(); return;
    }
    // 상자 하나 + 라벨 바꿔 달기
    const tp = tt(info, it.peel, 1), tf = tt(info, it.fake, 2.5), tg = tt(info, it.ghost, 99);
    crate(ctx, 0, 0, 520, 360, { lw: 4 });
    const pl = seg(age, tp, tp + 1.1);
    if (pl < 1) {                                                                   // 원래 라벨: 한쪽부터 들리며 떨어짐
      ctx.save(); const fall = E.inCubic(seg(pl, 0.35, 1)), lift = E.outCubic(seg(pl, 0, 0.4));
      ctx.translate(-150, -70); ctx.rotate(-0.35 * lift - 0.9 * fall); ctx.translate(fall * 60, fall * 520);
      ctx.globalAlpha *= 1 - seg(pl, 0.85, 1);
      ctx.fillStyle = 'rgba(230,225,210,0.94)'; ctx.fillRect(0, 0, 300, 140); chalk(ctx, 'rgba(60,58,52,0.9)', 2.5, 0); ctx.strokeRect(6, 6, 288, 128);
      say(ctx, 'NVIDIA', 150, 76, { font: 'sans', size: 52, color: '#3a3833', weight: 800 }); say(ctx, 'H100', 150, 116, { font: 'sans', size: 26, color: '#5d584d', weight: 700 });
      ctx.restore();
    }
    const ff = seg(age, tf, tf + 0.35);
    if (ff > 0) {                                                                   // 가짜 라벨이 탁 붙음
      const sc = 1 + 0.35 * (1 - E.outCubic(ff));
      ctx.save(); ctx.translate(0, 0); ctx.scale(sc, sc); ctx.globalAlpha *= ff;
      ctx.fillStyle = 'rgba(240,232,214,0.96)'; ctx.fillRect(-170, -75, 340, 150);
      chalk(ctx, 'rgba(160,60,50,0.95)', 3, 0); ctx.strokeRect(-162, -67, 324, 134);
      say(ctx, it.fake_s || 'SANDKYAN', 0, 22, { font: 'sans', size: 54, color: '#8a2f28', weight: 800 });
      ctx.restore();
    }
    const fg = seg(age, tg, tg + 0.9);
    if (fg > 0) {                                                                   // 있지도 않은 회사: 점선 건물이 깜빡이다 흩어짐
      const x = 540, y = 210; ctx.save(); ctx.globalAlpha *= fg * (0.55 + 0.35 * Math.sin(t * 5)); ctx.setLineDash([10, 10]); chalk(ctx, 'rgba(208,101,91,0.95)', 3, 8);
      ctx.strokeRect(x - 110, y - 260, 220, 260); line(ctx, [[x - 130, y - 260], [x, y - 340], [x + 130, y - 260]]); ctx.setLineDash([]);
      say(ctx, '?', x, y - 90, { font: 'serif', size: 120, color: RED, weight: 800 }); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnvd_crate = 0.01;

  // ================================================================ 국경의 문 두 짝 (k130): open 에 왼쪽(미국) 문이 열리고, shut 에 오른쪽(중국) 문이 닫힘, stock 에 상자가 쌓임
  D.nxnvd_doors = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, to = tt(info, it.open, 1), ts = tt(info, it.shut, 2.5), tk = tt(info, it.stock, 3.5), a0 = fade(age, it);
    const dw = 230, dh = 420, gx = it.gap || 380;
    ctx.save(); ctx.globalAlpha *= a0;
    // 국경선 (가운데 세로 점선)
    ctx.save(); ctx.setLineDash([16, 12]); chalk(ctx, 'rgba(232,199,90,0.55)', 3, 10, 'rgba(255,215,140,0.5)'); line(ctx, [[0, -dh - 120], [0, 120]]); ctx.restore();
    chalk(ctx, 'rgba(239,232,216,0.4)', 2, 0); line(ctx, [[-900, 0], [900, 0]]);
    const door = (cx, open, col, glowRgb) => {                                       // 문틀 + 문짝(열림 정도 open 0~1)
      if (open > 0) { glow(ctx, cx, -dh / 2, dh * 0.9, 0.3 * open, glowRgb); ctx.fillStyle = `rgba(${glowRgb},${0.55 * open})`; ctx.fillRect(cx - dw / 2, -dh, dw, dh); }
      chalk(ctx, col, 5, 12); ctx.strokeRect(cx - dw / 2 - 16, -dh - 16, dw + 32, dh + 16);
      const lw = dw * (1 - 0.85 * open); ctx.fillStyle = 'rgba(20,22,28,0.98)';
      ctx.beginPath(); ctx.moveTo(cx - dw / 2, 0); ctx.lineTo(cx - dw / 2, -dh); ctx.lineTo(cx - dw / 2 + lw, -dh + 22 * open); ctx.lineTo(cx - dw / 2 + lw, -22 * open); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.shadowBlur = 0; ctx.fillStyle = col; ctx.beginPath(); ctx.arc(cx - dw / 2 + lw - 26, -dh / 2, 7, 0, TAU); ctx.fill();
    };
    const op = E.inOutSine(seg(age, to, to + 1.1));
    const sh = seg(age, ts, ts + 0.35), slam = sh > 0 ? 1 - E.inCubic(sh) : 1;              // 오른쪽 문: 처음엔 반쯤 열려 있다 쾅 닫힘
    door(-gx, op, 'rgba(239,232,216,0.92)', '255,226,160');
    door(gx, 0.55 * slam, sh >= 1 ? 'rgba(230,110,95,0.95)' : 'rgba(239,232,216,0.92)', '255,226,160');
    if (sh >= 1) { const q = Math.exp(-(age - ts - 0.35) * 5); if (q > 0.02) { ctx.save(); ctx.translate(gx + Math.sin(age * 70) * 8 * q, 0); ctx.restore(); }
      ctx.save(); chalk(ctx, 'rgba(230,110,95,0.95)', 7, 16, 'rgba(230,110,95,0.8)'); line(ctx, [[gx - dw / 2 - 30, -dh / 2 - 40], [gx + dw / 2 + 30, -dh / 2 + 40]]); ctx.restore(); }
    // 상자: 왼쪽 문을 지나 가운데에 쌓임
    const n = it.n || 9, sk = seg(age, tk, tk + 2.4);
    for (let i = 0; i < n; i++) {
      const tb = to + 0.8 + i * 0.35, f = seg(age, tb, tb + 0.9); if (f <= 0) continue;
      const col = i % 3, row = Math.floor(i / 3), tx = -110 + col * 110 + (row % 2) * 30, ty = -50 - row * 95;
      const e = E.inOutSine(f), x = M.lerp(-gx, tx, e), y = M.lerp(-50, ty, e) - Math.sin(e * Math.PI) * 40;
      crate(ctx, x, y, 96, 82, { tape: true, color: i < n * sk ? 'rgba(232,199,90,0.85)' : 'rgba(239,232,216,0.85)' });
      if (f >= 1) say(ctx, 'H20', x, y + 10, { font: 'sans', size: 24, color: GRAY, weight: 700 });
    }
    ctx.restore();
  };
  X.SELF.nxnvd_doors = 0.01;

  // ================================================================ 검사대와 25% 꼬리표 (k131)
  // it: go(cue|초) 상자 출발 · tag(cue|초) 꼬리표가 붙음 · keep(cue|초) 꼬리표가 떨어져 왼쪽에 남음 · L 길 길이
  D.nxnvd_inspect = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, L = it.L || 1500, tg = tt(info, it.go, 0.5), tgt = tt(info, it.tag, tg + 2), tk = tt(info, it.keep, tgt + 2), a0 = fade(age, it);
    ctx.save(); ctx.globalAlpha *= a0;
    chalk(ctx, 'rgba(239,232,216,0.8)', 3, 8);                                       // 벨트
    line(ctx, [[-L / 2, 0], [L / 2, 0]]); line(ctx, [[-L / 2, 26], [L / 2, 26]]);
    for (let x = -L / 2; x < L / 2; x += 60) { const xx = x + ((t * 60) % 60); ctx.beginPath(); ctx.arc(xx, 13, 9, 0, TAU); ctx.stroke(); }
    // 검사대 아치 (가운데 왼쪽)
    const gx = -120, gw = 260, gh = 340, scan = 0.5 + 0.5 * Math.sin(t * 3);
    chalk(ctx, 'rgba(127,179,200,0.95)', 5, 16, 'rgba(127,179,200,0.7)'); line(ctx, [[gx - gw / 2, 0], [gx - gw / 2, -gh], [gx + gw / 2, -gh], [gx + gw / 2, 0]]);
    ctx.shadowBlur = 0; ctx.fillStyle = `rgba(127,179,200,${0.10 + 0.08 * scan})`; ctx.fillRect(gx - gw / 2 + 6, -gh + 6, gw - 12, gh - 6);
    ctx.strokeStyle = `rgba(160,210,235,${0.6})`; ctx.lineWidth = 3; const sy = -gh + 10 + (gh - 20) * scan; line(ctx, [[gx - gw / 2 + 8, sy], [gx + gw / 2 - 8, sy]]);
    // 상자
    const tc = tt(info, it.chk, tgt - 0.6), u1 = E.inOutSine(seg(age, tg, tc)), u2 = E.inOutSine(seg(age, tgt + 0.5, tgt + 3.0));
    const bx = u2 > 0 ? M.lerp(gx, L / 2 - 110, u2) : M.lerp(-L / 2 + 90, gx, u1), by = -64;
    crate(ctx, bx, by, 150, 120, { tape: true, color: 'rgba(239,232,216,0.92)' }); say(ctx, 'H200', bx, by + 12, { font: 'sans', size: 30, color: LIGHT, weight: 800 });
    // 꼬리표: 검사대에서 붙고, keep 에 떨어져 왼쪽(엔비디아 쪽) 더미로
    const fa = seg(age, tgt, tgt + 0.4), fk = E.inOutSine(seg(age, tk, tk + 1.3));
    if (fa > 0) {
      const hx = bx + 70, hy = by - 60, px = M.lerp(hx, it.home ? it.home[0] : -L / 2 + 120, fk), py = M.lerp(hy, it.home ? it.home[1] : 150, fk) - Math.sin(fk * Math.PI) * 160;
      const sw = Math.sin(t * 2.4) * 0.12 * (1 - fk);
      ctx.save(); ctx.translate(px, py); ctx.rotate(sw + fk * 0.1); ctx.scale(0.6 + 0.4 * E.outCubic(fa), 0.6 + 0.4 * E.outCubic(fa));
      chalk(ctx, 'rgba(239,232,216,0.7)', 2, 0); if (fk < 0.05) line(ctx, [[0, 0], [0, 40]]);
      glow(ctx, 0, 80, 110, 0.35);
      ctx.fillStyle = 'rgba(34,28,16,0.97)'; ctx.beginPath(); ctx.moveTo(-70, 40); ctx.lineTo(70, 40); ctx.lineTo(70, 120); ctx.lineTo(-70, 120); ctx.closePath(); ctx.fill();
      chalk(ctx, 'rgba(232,199,90,0.98)', 3.5, 14, 'rgba(255,215,140,0.7)'); ctx.stroke(); ctx.shadowBlur = 0;
      say(ctx, '25%', 0, 98, { font: 'serif', size: 50, color: GOLD, weight: 800 });
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnvd_inspect = 0.01;

  // ================================================================ 원그래프 (k207): r 반지름 · cut(cue|초) 가는 조각 · deg 조각 각도
  D.nxnvd_pie = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.r || 300, tc = tt(info, it.cut, 1.5), deg = (it.deg || 3.0) * Math.PI / 180, a0 = E.outCubic(seg(age, 0, 1.0));
    const fc = seg(age, tc, tc + 0.8), A0 = -Math.PI / 2;
    ctx.save();
    glow(ctx, 0, 0, R * 1.5, 0.14 * a0);
    ctx.fillStyle = 'rgba(232,199,90,0.16)'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R, A0, A0 + TAU * a0); ctx.closePath(); ctx.fill();
    chalk(ctx, 'rgba(255,226,160,0.92)', 4, 14, 'rgba(255,215,140,0.6)'); ctx.beginPath(); ctx.arc(0, 0, R, A0, A0 + TAU * a0); ctx.stroke();
    ctx.shadowBlur = 0;
    if (fc > 0) {
      const e = E.outCubic(fc), ax = A0 + deg;
      ctx.fillStyle = `rgba(230,110,95,${0.95 * e})`; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R + 8, A0, A0 + deg * e); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = `rgba(230,110,95,${e})`; ctx.lineWidth = 2.5; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(230,110,95,0.9)';
      line(ctx, [[0, 0], [Math.cos(A0) * (R + 8), Math.sin(A0) * (R + 8)]]); line(ctx, [[0, 0], [Math.cos(ax) * (R + 8), Math.sin(ax) * (R + 8)]]);
      ctx.shadowBlur = 0;
      const lx = Math.cos(A0 + deg / 2) * (R + 10), ly = Math.sin(A0 + deg / 2) * (R + 10);           // 지시선
      ctx.strokeStyle = `rgba(230,110,95,${seg(fc, 0.5, 1)})`; ctx.lineWidth = 2.5; line(ctx, [[lx, ly], [lx + 120, ly + 70], [lx + (it.lx || 320), ly + 70]]);
      const lp = 0.6 + 0.4 * Math.sin(t * 4); glow(ctx, lx, ly, 26, 0.7 * e * lp, '255,170,150');
    }
    ctx.restore();
  };
  X.SELF.nxnvd_pie = 0.01;

  // ================================================================ 막대 둘 (k216 · k142)
  // it: vals [[값, cue|초, 'ghost'|'gold'|'red', 아래 글]…] · hmax · bw · gap · vmax · fill(cue|초) 막대 속이 메모리 칩으로 채워짐 · dim(cue|초) 첫 막대 흐려짐
  D.nxnvd_bars = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, V = it.vals || [], H = it.hmax || 460, bw = it.bw || 220, gp = it.gap || 160, vmax = it.vmax || Math.max(...V.map((v) => v[0]));
    const W = V.length * bw + (V.length - 1) * gp, tf = tt(info, it.fill, 99), td = tt(info, it.dim, 99), dm = seg(age, td, td + 0.6);
    ctx.save(); ctx.globalAlpha *= fade(age, it);
    chalk(ctx, 'rgba(239,232,216,0.5)', 2, 0); line(ctx, [[-W / 2 - 60, 0], [W / 2 + 60, 0]]);
    if (it.ghost) { const gp2 = E.inOutSine(seg(age, 0, 1.2)); ctx.save(); ctx.setLineDash([10, 10]); ctx.strokeStyle = 'rgba(239,232,216,0.28)'; ctx.lineWidth = 2;
      V.forEach(([v], i) => { const x = -W / 2 + i * (bw + gp), hh = H * v / vmax * gp2; ctx.strokeRect(x, -hh, bw, hh); }); ctx.restore(); }
    V.forEach(([v, c, col, lab], i) => {
      const tb = tt(info, c, i * 0.8), f = E.outCubic(seg(age, tb, tb + 0.9)), x = -W / 2 + i * (bw + gp), h = H * v / vmax * f; if (f <= 0) return;
      const rgb = col === 'red' ? '230,110,95' : col === 'ghost' ? '167,162,150' : '232,199,90', al = i === 0 ? 1 - 0.55 * dm : 1;
      ctx.save(); ctx.globalAlpha *= al;
      if (col !== 'ghost') glow(ctx, x + bw / 2, -h, bw, 0.25 * f, rgb);
      ctx.fillStyle = `rgba(${rgb},${col === 'ghost' ? 0.12 : 0.28})`; ctx.fillRect(x, -h, bw, h);
      chalk(ctx, `rgba(${rgb},0.95)`, 3.5, col === 'ghost' ? 0 : 14, `rgba(${rgb},0.6)`); if (col === 'ghost') ctx.setLineDash([12, 9]); ctx.strokeRect(x, -h, bw, h); ctx.setLineDash([]); ctx.shadowBlur = 0;
      if (lab) say(ctx, lab, x + bw / 2, 56, { font: 'sans', size: it.lsz || 34, color: LIGHT, weight: 600, alpha: f });
      if (tf < 99) {                                                                  // 메모리 칩(작은 직사각형)이 아래부터 차오름
        const ff = seg(age, tf + i * 0.3, tf + i * 0.3 + 1.6), rows = Math.floor((h - 16) / 34), filled = Math.floor(rows * ff);
        for (let r = 0; r < filled; r++) for (let q = 0; q < 3; q++) { const yy = -18 - r * 34, xx = x + 18 + q * (bw - 36) / 3;
          ctx.fillStyle = 'rgba(16,18,24,0.95)'; ctx.fillRect(xx, yy - 22, (bw - 36) / 3 - 10, 24); ctx.strokeStyle = `rgba(${rgb},0.85)`; ctx.lineWidth = 1.6; ctx.strokeRect(xx, yy - 22, (bw - 36) / 3 - 10, 24);
          ctx.fillStyle = `rgba(255,226,160,${0.5 + 0.4 * Math.sin(t * 3 + r + q)})`; ctx.fillRect(xx + 6, yy - 14, 8, 8); }
      }
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxnvd_bars = 0.01;

  // ================================================================ 위치 핀 · 자물쇠가 달리는 칩 (k133)
  // it: pin(cue|초) 핀이 떨어지고 전파 · lock(cue|초) 자물쇠가 잠기며 칩 빛이 약해짐 · s 칩 크기
  D.nxnvd_lockchip = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, s = it.cs || 3.2, tp = tt(info, it.pin, 1), tl = tt(info, it.lock, 3), a0 = fade(age, it);
    const lk = seg(age, tl, tl + 0.5), dim = 1 - 0.75 * seg(age, tl + 0.3, tl + 1.4);
    ctx.save(); ctx.globalAlpha *= a0;
    const core = dim * (0.75 + 0.25 * Math.sin(t * 6)) * (lk > 0 ? 0.6 + 0.4 * Math.max(0, Math.sin(t * 1.5)) : 1);
    chip(ctx, 0, 0, s, { glow: 0.7 * dim, core, label: '', color: lk >= 1 ? 'rgba(239,232,216,0.7)' : 'rgba(239,232,216,0.92)' });
    const fp = seg(age, tp, tp + 0.5);
    if (fp > 0) {                                                                    // 위치 핀 (칩 오른쪽 위)
      const px = 60 * s * 0.55, py = -60 * s * 0.3 - (1 - E.outCubic(fp)) * 300;
      for (let q = 0; q < 3; q++) { const u = ((age - tp - 0.5) * 0.7 + q / 3) % 1; if (age < tp + 0.5) break; ctx.strokeStyle = `rgba(127,179,200,${0.75 * (1 - u)})`; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.ellipse(px, -60 * s * 0.3 + 4, 30 + u * 220, (30 + u * 220) * 0.35, 0, 0, TAU); ctx.stroke(); }
      ctx.save(); ctx.translate(px, py); chalk(ctx, 'rgba(127,179,200,0.98)', 5, 16, 'rgba(127,179,200,0.8)'); ctx.fillStyle = 'rgba(20,32,40,0.96)';
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.bezierCurveTo(-30, -40, -50, -70, -50, -100); ctx.arc(0, -100, 50, Math.PI, 0); ctx.bezierCurveTo(50, -70, 30, -40, 0, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.arc(0, -100, 18, 0, TAU); ctx.stroke(); ctx.restore();
    }
    const fl = seg(age, tl - 0.4, tl);
    if (fl > 0) {                                                                    // 자물쇠 (칩 왼쪽 아래): 고리가 내려와 잠김
      const lx = -60 * s * 0.5, ly = 60 * s * 0.45, drop = (1 - E.outCubic(fl)) * -260, sh = (1 - lk) * 34;
      ctx.save(); ctx.translate(lx, ly + drop); chalk(ctx, lk >= 1 ? 'rgba(230,110,95,0.98)' : 'rgba(239,232,216,0.95)', 7, 16, lk >= 1 ? 'rgba(230,110,95,0.8)' : 'rgba(240,226,196,0.4)');
      ctx.beginPath(); ctx.arc(0, -70 - sh, 46, Math.PI, 0); ctx.lineTo(46, -40 - sh * 0.4); ctx.moveTo(-46, -70 - sh); ctx.lineTo(-46, -40); ctx.stroke();
      ctx.fillStyle = 'rgba(24,20,20,0.97)'; rr(ctx, -72, -44, 144, 112, 14); ctx.fill(); ctx.stroke();
      ctx.shadowBlur = 0; ctx.fillStyle = lk >= 1 ? RED : IVORY; ctx.beginPath(); ctx.arc(0, 2, 12, 0, TAU); ctx.fill(); ctx.fillRect(-4, 4, 8, 30); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnvd_lockchip = 0.01;

  // ================================================================ 칩 다이: 계산 칸 반짝 · 메모리 길목 정체 · 벽 (k134)
  // it: w h 다이 · jam(cue|초) 길목에 화살표가 밀림 · wall(cue|초) 벽돌 벽이 솟음 · zoom(cue|초) 다이가 커지며 나타남
  D.nxnvd_die = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 640, h = it.h || 520, tj = tt(info, it.jam, 1.5), tw = tt(info, it.wall, 3), tz = tt(info, it.zoom, 0);
    const z = E.inOutCubic(seg(age, tz, tz + 1.4)); if (z <= 0) return;
    ctx.save(); ctx.globalAlpha *= Math.min(1, z * 1.6); ctx.scale(0.25 + 0.75 * z, 0.25 + 0.75 * z);
    const dx = -w / 2 - 180;                                                         // 다이는 왼쪽, 길목·메모리는 오른쪽
    glow(ctx, dx + w / 2, 0, w * 0.8, 0.2);
    ctx.fillStyle = 'rgba(16,18,24,0.97)'; ctx.fillRect(dx, -h / 2, w, h);
    chalk(ctx, 'rgba(239,232,216,0.95)', 4, 12); ctx.strokeRect(dx, -h / 2, w, h); ctx.shadowBlur = 0;
    const C = 12, Rn = 10, cw = (w - 60) / C, chh = (h - 60) / Rn, R = M.rng(9);                 // 계산 칸 (빠르게 반짝)
    for (let r = 0; r < Rn; r++) for (let c = 0; c < C; c++) { const on = Math.max(0, Math.sin(t * (6 + R() * 6) + R() * 6));
      ctx.fillStyle = `rgba(255,${200 + 30 * on},${120 + 60 * on},${0.18 + 0.7 * on})`; ctx.fillRect(dx + 30 + c * cw + 3, -h / 2 + 30 + r * chh + 3, cw - 6, chh - 6); }
    // 오른쪽: 메모리(HBM) 더미 둘 + 좁은 길목
    const mx = w / 2 + 220; [[-h * 0.28], [h * 0.28]].forEach(([yy]) => { stack(ctx, mx, yy + 80, 150, 6, 22, 1, 0.3, t); });
    const rx0 = dx + w, rx1 = mx - 90;
    chalk(ctx, 'rgba(239,232,216,0.85)', 3, 6); line(ctx, [[rx0, -18], [rx1, -18]]); line(ctx, [[rx0, 18], [rx1, 18]]); ctx.shadowBlur = 0;
    const jm = seg(age, tj, tj + 1.5), n = 14;
    for (let i = 0; i < n; i++) {                                                     // 화살표(계산할 거리)가 길목을 지남 — jam 뒤엔 줄지어 밀림
      const free = ((t * 0.5 + i / n) % 1), slow = ((t * 0.07 + i / n) % 1), u = M.lerp(free, Math.pow(slow, 0.35), jm);
      const x = M.lerp(rx1 - 10, rx0 + 14, u), y = 0;
      ctx.fillStyle = jm > 0.5 && u > 0.82 ? 'rgba(230,110,95,0.95)' : 'rgba(255,226,160,0.9)';
      ctx.beginPath(); ctx.moveTo(x - 10, y - 10); ctx.lineTo(x - 22, y); ctx.lineTo(x - 10, y + 10); ctx.lineTo(x - 4, y + 10); ctx.lineTo(x - 16, y); ctx.lineTo(x - 4, y - 10); ctx.closePath(); ctx.fill();
    }
    if (jm > 0) {                                                                     // 다이 쪽 계산 칸이 놀고 있음 (몇 칸이 꺼짐)
      ctx.fillStyle = `rgba(10,11,14,${0.55 * jm})`; ctx.fillRect(dx + 30, -h / 2 + 30, w - 60, h - 60);
    }
    const wl = seg(age, tw, tw + 1.2);
    if (wl > 0) {                                                                     // 벽돌 벽이 길목 앞에 솟음
      const bx = rx0 + 40, bh = 30, bwd = 60, rows = 12, ww = 2;
      for (let r = 0; r < rows; r++) for (let c = 0; c < ww; c++) { const st = r * 0.07 + c * 0.03, f = E.outCubic(seg(wl, st, st + 0.3)); if (f <= 0) continue;
        const x = bx + c * bwd + (r % 2 ? bwd / 2 : 0) - bwd / 2, y = h * 0.45 - (r + 1) * bh - (1 - f) * 120;
        ctx.fillStyle = 'rgba(70,34,30,0.95)'; ctx.fillRect(x, y, bwd - 4, bh - 4); ctx.strokeStyle = 'rgba(230,110,95,0.9)'; ctx.lineWidth = 2; ctx.strokeRect(x, y, bwd - 4, bh - 4); }
    }
    ctx.restore();
  };
  X.SELF.nxnvd_die = 0.01;

  // ================================================================ 화가와 물감 (k137)
  // it: late(cue|초) 물감 통이 늦게 옴 · stop(cue|초) 붓이 허공에서 멈춤 · hbm(cue|초) 곁에 HBM 이 붙고 물감이 쏟아짐
  //     cols rows 화가 수 · gc gr 점 그림 칸 수
  D.nxnvd_paint = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tl = tt(info, it.late, 1), ts = tt(info, it.stop, 2.5), th = tt(info, it.hbm, 4), a0 = fade(age, it);
    const st = seg(age, ts, ts + 0.5), hb = seg(age, th, th + 0.8), pour = seg(age, th + 0.6, th + 2.6);
    ctx.save(); ctx.globalAlpha *= a0;
    // 오른쪽 위: 점 그림판
    const GX = 140, GY = -330, gc = it.gc || 28, gr = it.gr || 16, cs = 24;
    chalk(ctx, 'rgba(239,232,216,0.8)', 3, 8); ctx.strokeRect(GX - 16, GY - 16, gc * cs + 32, gr * cs + 32); ctx.shadowBlur = 0;
    const R = M.rng(13);
    for (let r = 0; r < gr; r++) for (let c = 0; c < gc; c++) {
      const u = c / (gc - 1), v = r / (gr - 1), shape = Math.hypot((u - 0.62) * 1.6, v - 0.45) < 0.32 || (v > 0.78 && Math.sin(u * 18) > -0.2);   // 그림 모양 (해 + 물결)
      const early = (r * gc + c) < 12 + 18 * seg(age, 0, ts) ? 1 : 0, fill = Math.max(early, pour > 0 ? seg(pour, R() * 0.5, R() * 0.5 + 0.35) : 0);
      const x = GX + c * cs + cs / 2, y = GY + r * cs + cs / 2;
      ctx.fillStyle = fill > 0 ? (shape ? `rgba(232,199,90,${0.35 + 0.6 * fill})` : `rgba(127,179,200,${0.25 + 0.5 * fill})`) : 'rgba(239,232,216,0.10)';
      ctx.beginPath(); ctx.arc(x, y, 6.5, 0, TAU); ctx.fill();
    }
    // 왼쪽 아래: 붓 든 화가들 (팔이 위아래로 칠함 → stop 뒤엔 허공에서 멈춤, 흐려짐)
    const PC = it.cols || 14, PR = it.rows || 4;
    for (let r = 0; r < PR; r++) for (let c = 0; c < PC; c++) {
      const x = -820 + c * 50 + (r % 2) * 25, y = 110 + r * 70, ph = R() * 6;
      const mv = (1 - st + st * 0) * Math.sin(t * 7 + ph), frozen = st > 0 && hb < 1 ? 1 : 0, act = pour > 0 ? Math.sin(t * 9 + ph) : frozen ? 0 : mv;
      const arm = [16 + 6 * act, -30 - 10 * act];
      const col = hb >= 1 ? 'rgba(232,199,90,0.95)' : st > 0 ? 'rgba(167,162,150,0.75)' : 'rgba(239,232,216,0.9)';
      person(ctx, x, y, 0.5, col, arm);
      if (st > 0 && hb < 1 && (r + c) % 5 === 0) { ctx.fillStyle = `rgba(167,162,150,${0.7 * st})`; for (let q = 0; q < 3; q++) { ctx.beginPath(); ctx.arc(x - 8 + q * 8, y - 56, 2.2, 0, TAU); ctx.fill(); } }
    }
    // 물감 통: 먼 길에서 느릿느릿 (한 통씩)
    const road = it.road || [[-940, -300], [-760, -180], [-600, -60], [-520, 30]];
    chalk(ctx, 'rgba(239,232,216,0.35)', 2, 0); ctx.setLineDash([10, 10]); line(ctx, road); ctx.setLineDash([]);
    if (age > tl) for (let i = 0; i < 3; i++) { const u = ((age - tl) * 0.09 + i * 0.33) % 1, [x, y] = along(road, u), hbF = 1 - hb;
      if (hbF <= 0) break; ctx.save(); ctx.globalAlpha *= hbF; chalk(ctx, 'rgba(232,199,90,0.9)', 3, 8); ctx.fillStyle = 'rgba(30,26,16,0.95)';
      ctx.beginPath(); ctx.moveTo(x - 22, y - 44); ctx.lineTo(x - 18, y); ctx.lineTo(x + 18, y); ctx.lineTo(x + 22, y - 44); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.arc(x, y - 44, 22, Math.PI, 0); ctx.stroke(); ctx.restore(); }
    // HBM: 화가들 바로 곁에 붙는 메모리 더미, 물감(금빛 흐름)이 한꺼번에 쏟아짐
    if (hb > 0) {
      const sx = it.hx == null ? 10 : it.hx, sy = it.hy == null ? 330 : it.hy; ctx.save(); ctx.globalAlpha *= hb; const top = stack(ctx, sx, sy, 170, 8, 26, hb, pour, t); ctx.restore();
      if (pour > 0) for (let i = 0; i < 90; i++) { const R2 = M.rng(500 + i), u = ((t * 0.55 + R2()) % 1), tx = GX + R2() * gc * cs, ty = GY + R2() * gr * cs;
        const x = M.lerp(sx, tx, u), y = M.lerp(top, ty, u) - Math.sin(u * Math.PI) * 120; glow(ctx, x, y, 7, 0.9 * pour * Math.sin(u * Math.PI), '255,220,140'); }
    }
    ctx.restore();
  };
  X.SELF.nxnvd_paint = 0.01;

  // ================================================================ 물감 길 (k137 · 3장 b 의 nxnvb_canvas 화가들과 함께): 먼 길에서 물감 통이 느릿느릿 오고,
  // stop 에 화가들 머리 위로 '멈춤' 표시, hbm 에 화가들 바로 곁에 HBM 더미가 붙고 금빛 물감이 화가들에게 한꺼번에 쏟아짐
  // it: road [[x,y]…](조각 기준) · late · stop · hbm (cue|초) · box [x0,y0,x1,y1] 화가들 자리(조각 기준) · hx hy HBM 바닥 가운데(조각 기준)
  D.nxnvd_supply = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tl = tt(info, it.late, 0.5), ts = tt(info, it.stop, 2.5), th = tt(info, it.hbm, 4);
    const st = seg(age, ts, ts + 0.5), hb = seg(age, th, th + 0.8), pour = seg(age, th + 0.5, th + 3.0), bx = it.box || [-300, -200, 0, 200];
    const road = it.road || [[600, 300], [300, 300], [60, 300]];
    ctx.save(); ctx.globalAlpha *= fade(age, it);
    ctx.save(); ctx.setLineDash([10, 10]); chalk(ctx, 'rgba(239,232,216,0.4)', 2.5, 0); line(ctx, road); ctx.restore();
    if (age > tl) for (let i = 0; i < 3; i++) {                                   // 물감 통: 한 통씩 아주 느리게 (HBM 이 오면 사라짐)
      const u = ((age - tl) * 0.08 + i * 0.34) % 1, [x, y] = along(road, u), a = (1 - hb) * Math.min(1, u * 5) * (1 - Math.pow(u, 6)); if (a <= 0) continue;
      ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 'rgba(232,199,90,0.92)', 3, 8); ctx.fillStyle = 'rgba(30,26,16,0.95)';
      ctx.beginPath(); ctx.moveTo(x - 24, y - 48); ctx.lineTo(x - 19, y); ctx.lineTo(x + 19, y); ctx.lineTo(x + 24, y - 48); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.arc(x, y - 48, 24, Math.PI, 0); ctx.stroke(); ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(232,199,90,0.8)'; ctx.fillRect(x - 17, y - 44, 34, 9); ctx.restore();
    }
    if (st > 0 && hb < 1) {                                                        // 멈춤: 화가들 위로 '‖' 표시가 깜빡이고 흐린 막이 덮임
      const a = st * (1 - hb); ctx.fillStyle = `rgba(10,11,14,${0.35 * a})`; ctx.fillRect(bx[0] - 10, bx[1] - 10, bx[2] - bx[0] + 20, bx[3] - bx[1] + 20);
      const cx = (bx[0] + bx[2]) / 2, cy = bx[1] - 46, bl = 0.65 + 0.35 * Math.sin(t * 4);
      ctx.fillStyle = `rgba(239,232,216,${0.9 * a * bl})`; rr(ctx, cx - 30, cy - 34, 20, 68, 4); ctx.fill(); rr(ctx, cx + 10, cy - 34, 20, 68, 4); ctx.fill();
    }
    if (hb > 0) {                                                                  // HBM: 화가들 바로 곁에 쌓이고, 물감이 한꺼번에 쏟아짐
      const hx = it.hx == null ? bx[2] + 120 : it.hx, hy = it.hy == null ? bx[3] : it.hy;
      ctx.save(); ctx.globalAlpha *= hb; const top = stack(ctx, hx, hy, 170, 8, 26, hb, pour, t); ctx.restore();
      if (pour > 0) for (let i = 0; i < 110; i++) { const R2 = M.rng(700 + i), u = ((t * 0.7 + R2()) % 1), tx = M.lerp(bx[0], bx[2], R2()), ty = M.lerp(bx[1], bx[3], R2());
        const x = M.lerp(hx - 40 + R2() * 80, tx, u), y = M.lerp(top + 10, ty, u) - Math.sin(u * Math.PI) * 90; glow(ctx, x, y, 7, 0.95 * pour * Math.sin(u * Math.PI), '255,220,140'); }
    }
    ctx.restore();
  };
  X.SELF.nxnvd_supply = 0.01;

  // ================================================================ HBM 세대 계단 (k192): steps [[층 수, cue|초, 이름, 칩 글]…] · sw 칸 폭 · sh 칸 높이
  D.nxnvd_hbm = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, S = it.steps || [], sw = it.sw || 420, sh = it.sh || 120, W = S.length * sw;
    ctx.save(); ctx.globalAlpha *= fade(age, it);
    S.forEach(([n, c, name, lab], i) => {
      const tb = tt(info, c, i), f = seg(age, tb, tb + 1.2); if (f <= 0) return;
      const x0 = -W / 2 + i * sw, y0 = -i * sh;
      chalk(ctx, 'rgba(239,232,216,0.85)', 3.5, 8); line(ctx, [[x0, y0], [x0, y0 - sh * (i ? 1 : 0)]]); line(ctx, [[x0, y0 - (i ? sh : 0)], [x0 + sw * E.outCubic(f), y0 - (i ? sh : 0)]]);
      ctx.shadowBlur = 0;
      const base = y0 - (i ? sh : 0), sx = x0 + sw * 0.62;
      ctx.save(); ctx.globalAlpha *= seg(f, 0.2, 0.6); const top = stack(ctx, sx, base - 8, 120, n, 16, seg(f, 0.2, 1), 1, t, { rgb: '44,40,30' }); ctx.restore();
      ctx.save(); ctx.globalAlpha *= seg(f, 0.5, 0.9); chip(ctx, x0 + sw * 0.24, base - 70, 0.85, { glow: 0.6, core: 0.6, label: lab || '', ls: 24 }); ctx.restore();
      ctx.strokeStyle = `rgba(255,214,130,${0.7 * seg(f, 0.6, 1)})`; ctx.lineWidth = 3; line(ctx, [[x0 + sw * 0.24 + 74, base - 60], [sx - 64, base - 60]]);
      if (name) say(ctx, name, sx + 20, top - 34, { font: 'sans', size: 44, color: i === S.length - 1 ? GOLD : LIGHT, weight: 800, alpha: seg(f, 0.5, 1) });
    });
    ctx.restore();
  };
  X.SELF.nxnvd_hbm = 0.01;

  // ================================================================ HBM 단면 하나 (k140): n 층 · at(cue|초) 쌓이기 · w · lh · rgb
  D.nxnvd_stack = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.at, 0), p = seg(age, ta, ta + (it.dur || 1.6));
    ctx.save(); ctx.globalAlpha *= fade(age, it);
    glow(ctx, 0, -(it.n || 12) * (it.lh || 26) * 0.5, (it.w || 300) * 1.1, 0.16 * p);
    stack(ctx, 0, 0, it.w || 300, it.n || 12, it.lh || 26, p, seg(age, ta + 1, ta + 2), t, { rgb: it.rgb });
    ctx.restore();
  };
  X.SELF.nxnvd_stack = 0.01;

  // ================================================================ 저녁 식탁 (k139): more(cue|초) 칩 더미가 만날 때마다 커짐 · next(cue|초) 다음 만남 점선 더미 + '?'
  D.nxnvd_dinner = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tm = tt(info, it.more, 1), tn = tt(info, it.next, 3);
    ctx.save(); ctx.globalAlpha *= fade(age, it);
    glow(ctx, 0, -260, 520, 0.16);
    chalk(ctx, 'rgba(239,232,216,0.92)', 4, 10);
    line(ctx, [[-560, 0], [560, 0]]); line(ctx, [[-560, 0], [-600, 22], [600, 22], [560, 0]]); line(ctx, [[-480, 22], [-480, 300]]); line(ctx, [[480, 22], [480, 300]]);
    [-1, 1].forEach((sd) => { const x = sd * 720; line(ctx, [[x - sd * 60, 300], [x - sd * 60, 90], [x + sd * 60, 90]]); line(ctx, [[x + sd * 60, 300], [x + sd * 60, 90]]); line(ctx, [[x - sd * 60, 90], [x - sd * 70, -150]]);
      ctx.beginPath(); ctx.ellipse(sd * 380, -8, 90, 16, 0, 0, TAU); ctx.stroke(); line(ctx, [[sd * 380 + 120, -50], [sd * 380 + 120, -4]]); });
    [-90, 90].forEach((x) => { line(ctx, [[x, -6], [x, -120]]); const fl = 0.8 + 0.2 * Math.sin(t * 9 + x); glow(ctx, x, -136, 46 * fl, 0.85, '255,214,130');
      ctx.fillStyle = 'rgba(255,236,190,0.95)'; ctx.beginPath(); ctx.ellipse(x, -134, 7, 14 * fl, 0, 0, TAU); ctx.fill(); });
    ctx.shadowBlur = 0;
    // 칩 더미: 0 → 3 → 6 → 9 (만날 때마다)
    const lv = [[tm, 3], [tm + 1.1, 6], [tm + 2.2, 9]]; let n = 0; lv.forEach(([tc, v]) => { if (age > tc) n = Math.max(n, Math.min(v, Math.floor(v - 3 + 3 * seg(age, tc, tc + 0.6)) + 0)); });
    for (let i = 0; i < n; i++) chip(ctx, (i % 3 - 1) * 64 + 0, -40 - Math.floor(i / 3) * 70, 0.42, { glow: 0.3, core: 0.4 });
    const fn = seg(age, tn, tn + 0.8);
    if (fn > 0) { ctx.save(); ctx.globalAlpha *= fn; ctx.setLineDash([8, 8]); chalk(ctx, 'rgba(232,199,90,0.9)', 3, 12, 'rgba(255,215,140,0.6)');
      for (let i = 0; i < 3; i++) rr(ctx, -110, -260 - i * 70, 220, 56, 6), ctx.stroke(); ctx.setLineDash([]); ctx.shadowBlur = 0;
      say(ctx, '?', 190, -330, { font: 'serif', size: 110, color: GOLD, weight: 800 }); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxnvd_dinner = 0.01;

  // ================================================================ 둥근 표시 (k193): s 글 · r 반지름 · at(cue|초)
  D.nxnvd_ring = (ctx, it, k, age, info) => {
    const ta = tt(info, it.at, 0), f = seg(age, ta, ta + 0.7); if (f <= 0) return;
    const R = it.r || 110, sc = 1 + 0.3 * (1 - E.outCubic(f));
    ctx.save(); ctx.globalAlpha *= f; ctx.scale(sc, sc); ctx.rotate(-0.12);
    const rgb = it.rgb || '232,199,90';
    chalk(ctx, `rgba(${rgb},0.95)`, it.lw || 5, 16, `rgba(${rgb},0.6)`);
    ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU * E.outCubic(f)); ctx.stroke(); ctx.lineWidth = (it.lw || 5) * 0.55; ctx.beginPath(); ctx.arc(0, 0, R - 16, 0, TAU * E.outCubic(f)); ctx.stroke();
    ctx.shadowBlur = 0; say(ctx, it.s || '', 0, R * 0.2, { font: 'serif', size: it.size || R * 0.5, color: `rgb(${rgb})`, weight: 800 });
    ctx.restore();
  };
  X.SELF.nxnvd_ring = 0.01;

  // ================================================================ 과자 봉지 (k145): open(cue|초) 'HBM' 글자가 '허니 · 바나나 · 맛'으로 풀림 · w h
  D.nxnvd_snack = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 420, h = it.h || 540, to = tt(info, it.open, 2), op = E.inOutSine(seg(age, to, to + 1.4));
    ctx.save(); ctx.globalAlpha *= fade(age, it); ctx.rotate(-0.05 + 0.02 * Math.sin(t * 0.8));
    glow(ctx, 0, 0, w, 0.18);
    const zig = (y, dir) => { const pts = []; for (let i = 0; i <= 14; i++) pts.push([-w / 2 + (w * i) / 14, y + (i % 2 ? 14 : -2) * dir]); return pts; };
    ctx.fillStyle = 'rgba(34,30,18,0.96)';
    ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.bezierCurveTo(-w / 2 - 30, -h / 6, -w / 2 - 30, h / 6, -w / 2, h / 2); ctx.lineTo(w / 2, h / 2); ctx.bezierCurveTo(w / 2 + 30, h / 6, w / 2 + 30, -h / 6, w / 2, -h / 2); ctx.closePath(); ctx.fill();
    chalk(ctx, 'rgba(239,232,216,0.92)', 4, 10); ctx.stroke(); line(ctx, zig(-h / 2 + 30, 1)); line(ctx, zig(h / 2 - 30, -1));
    ctx.shadowBlur = 0;
    // 과자 조각 (둥근 칩)
    for (let i = 0; i < 3; i++) { const x = -110 + i * 110, y = 150 + (i % 2) * 20; ctx.fillStyle = 'rgba(232,199,90,0.55)'; ctx.beginPath(); ctx.ellipse(x, y, 46, 30, i * 0.6, 0, TAU); ctx.fill(); ctx.strokeStyle = 'rgba(255,226,160,0.9)'; ctx.lineWidth = 2; ctx.stroke(); }
    // 글자: H B M → 허니 · 바나나 · 맛
    const L = [['H', '허니'], ['B', '바나나'], ['M', '맛']];
    L.forEach(([a, b], i) => {
      const x0 = -110 + i * 110, y0 = -60, x1 = w / 2 + 210, y1 = -220 + i * 120, x = M.lerp(x0, x1, op), y = M.lerp(y0, y1, op);
      say(ctx, a, x, y, { font: 'serif', size: 110 - 30 * op, color: GOLD, weight: 800 });
      if (op > 0.6) say(ctx, b, x + 80, y, { font: 'serif', size: 72, color: LIGHT, weight: 800, align: 'left', alpha: seg(op, 0.6, 1) });
    });
    if (op < 0.4) say(ctx, '칩', 0, 60, { font: 'serif', size: 64, color: LIGHT, weight: 800, alpha: 1 - op * 2.5 });
    ctx.restore();
  };
  X.SELF.nxnvd_snack = 0.01;

  // ================================================================ 분필 도시 실루엣 (k145 서울): 건물이 왼→오로 그려지고 창에 불이 하나씩, 언덕 위 탑
  // it: w · draw · seed · tower (언덕 위 탑을 그림)
  D.nxnvd_city = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 760, p = E.inOutSine(seg(age, 0, it.draw || 1.8)), R = M.rng(it.seed || 45);
    ctx.save(); ctx.globalAlpha *= fade(age, it);
    const bl = []; let x = -W / 2; while (x < W / 2 - 20) { const w = 40 + R() * 60, h = 60 + R() * 170; bl.push([x, w, h]); x += w + 6; }
    if (it.tower !== false) {                                                        // 언덕 + 탑 (뒤쪽)
      chalk(ctx, 'rgba(239,232,216,0.55)', 2.5, 6); part(ctx, [[-W * 0.1, 0], [W * 0.08, -120], [W * 0.28, -150], [W * 0.46, -90], [W * 0.6, 0]], p);
      if (p > 0.6) { const a = seg(p, 0.6, 1), tx = W * 0.28, ty = -150; ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 'rgba(239,232,216,0.85)', 3, 8);
        line(ctx, [[tx - 10, ty], [tx - 5, ty - 160], [tx + 5, ty - 160], [tx + 10, ty]]); ctx.beginPath(); ctx.ellipse(tx, ty - 165, 22, 9, 0, 0, TAU); ctx.stroke();
        line(ctx, [[tx, ty - 174], [tx, ty - 230]]); glow(ctx, tx, ty - 232, 26, 0.6 * (0.7 + 0.3 * Math.sin(t * 3)), '255,190,150'); ctx.restore(); }
    }
    bl.forEach(([bx, w, h], i) => { const f = seg(p, i / bl.length * 0.8, i / bl.length * 0.8 + 0.25); if (f <= 0) return;
      ctx.fillStyle = 'rgba(16,18,24,0.96)'; ctx.fillRect(bx, -h * f, w, h * f); chalk(ctx, 'rgba(239,232,216,0.8)', 2.4, 6); ctx.strokeRect(bx, -h * f, w, h * f); ctx.shadowBlur = 0;
      if (f >= 1) for (let r = 0; r < Math.floor(h / 26); r++) for (let c = 0; c < Math.floor(w / 18); c++) { const on = Math.sin(t * 0.7 + i * 3.1 + r * 1.7 + c * 2.3) > 0.2;
        if (on) { ctx.fillStyle = 'rgba(255,214,140,0.7)'; ctx.fillRect(bx + 6 + c * 18, -h + 12 + r * 26, 8, 10); } } });
    chalk(ctx, 'rgba(239,232,216,0.45)', 2, 0); line(ctx, [[-W / 2 - 30, 0], [W / 2 + 30, 0]]);
    ctx.restore();
  };
  X.SELF.nxnvd_city = 0.01;

  // ================================================================ 산꼭대기 칩 깃발 + 빈 터 (k146): flag(cue|초) · lot(cue|초) 아래 빈 터 점선
  D.nxnvd_peak = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tf = tt(info, it.flag, 1.5), tl = tt(info, it.lot, 2.5), p = E.inOutSine(seg(age, 0, it.draw || 1.8));
    const ridge = it.ridge || [[-1000, 230], [-620, 110], [-420, 140], [-170, -90], [0, -250], [160, -110], [350, 0], [560, 50], [1000, 210]];
    ctx.save();
    ctx.fillStyle = `rgba(22,25,32,${0.9 * p})`; ctx.beginPath(); ridge.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.lineTo(900, 600); ctx.lineTo(-900, 600); ctx.closePath(); ctx.fill();
    chalk(ctx, 'rgba(239,232,216,0.9)', 4, 12); part(ctx, ridge, p); ctx.shadowBlur = 0;
    const ff = E.outCubic(seg(age, tf, tf + 0.9));
    if (ff > 0) { const [px, py] = [0, -250], ph = it.pole || 140; glow(ctx, px, py - 90, 160, 0.4 * ff);
      chalk(ctx, 'rgba(239,232,216,0.95)', 4, 8); line(ctx, [[px, py], [px, py - ph * ff]]); ctx.shadowBlur = 0;
      const wv = Math.sin(t * 3) * 6; ctx.fillStyle = 'rgba(232,199,90,0.9)'; ctx.beginPath(); ctx.moveTo(px, py - ph * ff); ctx.quadraticCurveTo(px + 60, py - ph * ff - 10 + wv, px + 120 * ff, py - (ph - 20) * ff + wv); ctx.lineTo(px, py - (ph - 60) * ff); ctx.closePath(); ctx.fill();
      if (ff > 0.8) chip(ctx, px + 52, py - ph + 28, 0.24, { color: 'rgba(30,26,16,0.95)', fill: 'rgba(232,199,90,0)' }); }
    const fl = seg(age, tl, tl + 1.0);
    if (fl > 0) { ctx.save(); ctx.globalAlpha *= fl; ctx.setLineDash([12, 10]); chalk(ctx, 'rgba(232,199,90,0.85)', 3, 10, 'rgba(255,215,140,0.5)');
      const L = it.lotBox || [-260, 250, 380, 370]; ctx.beginPath(); ctx.moveTo(L[0], L[1]); ctx.lineTo(-L[0], L[1]); ctx.lineTo(L[2], L[3]); ctx.lineTo(-L[2], L[3]); ctx.closePath(); ctx.stroke(); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxnvd_peak = 0.01;
})();
