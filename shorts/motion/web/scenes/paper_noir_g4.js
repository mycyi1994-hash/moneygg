// 오픈AI 편 어두운 판 — 구간 g4 전용 맞춤 그림 조각 (이름은 반드시 nxg4_ 로 시작). 공통 조각은 paper_noir.js (고치지 말고 필요하면 여기로 복사해 새 이름으로).
// 4장 '닷새' 끝 ~ 영리 전환 ~ 머스크 소송 ~ 5장 첫 계단 (k 100~132). 파이썬 쪽 = eps/_oa_vis_g4.py
//   nxg4_hq     분필빛 사무실 건물 (밤 창 불빛 · 꼭대기 층 빈 의자 창 → 금빛) — 오픈AI·마이크로소프트
//   nxg4_face   둥근(또는 네모) 인물 사진 메달 — 호를 그리며 다른 곳으로 날아가고, 색이 빠지거나 빛남
//   nxg4_letter 직원 770명의 빛 점 → 700명 넘게 금빛 → 편지로 날아가 서명 줄이 됨
//   nxg4_gears  맞물려 도는 분필 톱니 (빨라짐) + 위 간판으로 이어지는 막대
//   nxg4_slab   '첫 약속'이 새겨진 주춧돌 (빛남 · 금이 감)
//   nxg4_coins  위에서 떨어져 쌓이는 금화 기둥
//   nxg4_pmorph 선 모양이 다른 모양으로 바뀜 (곧은 약속 선 → 금화 둘레 · 뼈대 선이 떨어져 다시 짜임)
//   nxg4_coin   지분 금화: 조각(쐐기)이 차례로 떨어져 나감
//   nxg4_glass  모래시계 (모래가 다 내려감)
//   nxg4_clock  분필 시계 (시곗바늘이 두 시간 못 미쳐 멈춤, 지나간 시간은 금빛 부채꼴)
//   nxg4_stair  칩 계단 (칩 하나 = 학습 계산 10배): 칸이 솟고, 점선 '다음 칸', 실제 칸이 그보다 낮게 멈춤, 분필 사람
//   nxg4_hang2  '믿음' 실에 매달린 문 — 매다는 점이 한 사람에게서 다른 사람에게로 옮겨 감
//   nxg4_doc    분필 서류 (줄 · 서명 줄 · 돋보기가 훑음 · 금빛 봉인 · 끈으로 묶여 열리지 않음)
//   nxg4_route  빛 머리가 앞서 가며 그려지는 길 (점선 · 화살촉)
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : v);
  const glow = (ctx, x, y, R, a, rgb = '255,226,160') => {
    if (a <= 0.002 || R <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, R);
    g.addColorStop(0, `rgba(${rgb},${Math.min(1, a)})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, R, 0, TAU); ctx.fill();
  };
  const chalk = (ctx, col = IVORY, w = 4, blur = 10, sc = 'rgba(240,226,196,0.35)') => {
    ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = blur; ctx.shadowColor = sc;
  };
  const poly = (ctx, pts, ox = 0, oy = 0) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x - ox, y - oy) : ctx.moveTo(x - ox, y - oy))); };
  const plen = (ps) => ps.reduce((a, q, i) => a + (i ? Math.hypot(q[0] - ps[i - 1][0], q[1] - ps[i - 1][1]) : 0), 0);
  // 길이 budget 까지만 그린 폴리라인 → 끝점 돌려줌
  const partial = (ctx, ps, budget, ox, oy) => {
    let end = [ps[0][0] - ox, ps[0][1] - oy];
    ctx.beginPath(); ctx.moveTo(end[0], end[1]);
    for (let i = 1; i < ps.length && budget > 0; i++) {
      const [ax, ay] = ps[i - 1], [bx, by] = ps[i], l = Math.hypot(bx - ax, by - ay), u = Math.min(1, budget / Math.max(1e-6, l));
      end = [M.lerp(ax, bx, u) - ox, M.lerp(ay, by, u) - oy]; ctx.lineTo(end[0], end[1]); budget -= l;
    }
    return end;
  };

  // ---------------------------------------------------------------- 분필빛 사무실 건물 (item 위치 = 바닥 가운데)
  // it: w h floors cols · draw 그려지는 시간 · lit(cue|초) 창에 불 · on 켜진 창 비율 · ceo true 꼭대기 층 가운데 넓은 창(빈 의자) · ceoOn(cue|초) 그 창이 금빛
  //     sign true 꼭대기 띠를 비워 둠(간판 글 자리) · gold(cue|초) 모든 창이 금빛으로 환해짐 · rise(cue|초) 아래에서 솟아오름 · seed
  D.nxg4_hq = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 440, h = it.h || 460, F = it.floors || 5, Cn = it.cols || 4;
    const tr = it.rise != null ? tt(info, it.rise) : null, ru = tr == null ? 1 : M.ease.outCubic(seg(age, tr, tr + 1.3));
    if (ru <= 0) return;
    const dr = it.draw == null ? 1.2 : it.draw, p = M.ease.inOutSine(seg(age, 0, Math.max(0.01, dr)));
    const tl = tt(info, it.lit, dr * 0.6), lit = seg(age, tl, tl + 0.8);
    const tg = it.gold != null ? tt(info, it.gold) : null, gd = tg == null ? 0 : seg(age, tg, tg + 1.0);
    const tc = it.ceoOn != null ? tt(info, it.ceoOn) : null, con = tc == null ? 0 : M.ease.outCubic(seg(age, tc, tc + 0.9));
    const sign = it.sign ? h * 0.2 : 0, lobby = h * 0.16, mx = w * 0.09, top = -h + h * 0.05 + sign;
    const gw = (w - 2 * mx) / Cn, gh = (h - h * 0.05 - sign - lobby) / F, R = M.rng(it.seed || 5);
    ctx.save();
    if (ru < 1) { ctx.beginPath(); ctx.rect(-w, -h - 40, w * 2, h + 42); ctx.clip(); ctx.translate(0, (1 - ru) * (h + 40)); }
    ctx.globalAlpha *= Math.min(1, age / 0.25);
    glow(ctx, 0, 0, w * 0.9, 0.12 + 0.1 * gd);                                   // 바닥의 따뜻한 빛
    ctx.fillStyle = 'rgba(11,13,18,0.86)'; ctx.fillRect(-w / 2, -h, w, h);       // 어두운 유리 몸체
    const cw0 = w * 0.4, ch0 = gh * 0.8, cy0 = top + gh * 0.1;                     // 꼭대기 층 가운데 넓은 창 (CEO 자리)
    for (let f = 0; f < F; f++) for (let c = 0; c < Cn; c++) {
      const x = -w / 2 + mx + c * gw + gw * 0.17, y = top + f * gh + gh * 0.18, ww = gw * 0.66, hh = gh * 0.58, r = R(), ph = R() * 6;
      if (it.ceo && f === 0 && Math.abs(x + ww / 2) < cw0 / 2 + gw * 0.2) continue;
      let on = lit * (r < (it.on == null ? 0.55 : it.on) ? 1 : 0.12);
      on = Math.max(on, gd * (0.75 + 0.25 * r));
      on *= 0.82 + 0.18 * Math.sin(t * (0.8 + r * 1.6) + ph);
      ctx.fillStyle = `rgba(255,${Math.round(200 + 20 * gd)},${Math.round(130 + 20 * gd)},${0.08 + 0.62 * on})`; ctx.fillRect(x, y, ww, hh);
      ctx.strokeStyle = 'rgba(239,232,216,0.22)'; ctx.lineWidth = 1.2; ctx.strokeRect(x, y, ww, hh);
    }
    if (it.ceo) {                                                                  // 빈 의자 창 → 금빛
      const x0 = -cw0 / 2;
      ctx.fillStyle = `rgba(255,214,140,${0.06 + 0.6 * con})`; ctx.fillRect(x0, cy0, cw0, ch0);
      if (con > 0) glow(ctx, 0, cy0 + ch0 / 2, cw0 * 1.1, 0.45 * con);
      chalk(ctx, con > 0.3 ? GOLD : 'rgba(239,232,216,0.7)', 2.6, 8); ctx.strokeRect(x0, cy0, cw0, ch0);
      const s = ch0 / 100, bx = 0, by = cy0 + ch0 * 0.92;                         // 의자 (등받이 · 앉는 판 · 다리)
      chalk(ctx, con > 0.3 ? '#3a2a10' : 'rgba(239,232,216,0.8)', 3, 0);
      ctx.beginPath(); ctx.moveTo(bx - 16 * s, by - 70 * s); ctx.lineTo(bx - 16 * s, by - 30 * s); ctx.lineTo(bx + 20 * s, by - 30 * s);
      ctx.moveTo(bx - 12 * s, by - 30 * s); ctx.lineTo(bx - 12 * s, by); ctx.moveTo(bx + 16 * s, by - 30 * s); ctx.lineTo(bx + 16 * s, by); ctx.stroke();
    }
    ctx.save(); ctx.beginPath(); ctx.rect(-w, -h * p - 6, w * 2, h * p + 12); ctx.clip();     // 외곽선이 아래에서 위로 그려짐
    chalk(ctx, it.color || 'rgba(239,232,216,0.92)', 4.5, 12); ctx.strokeRect(-w / 2, -h, w, h);
    ctx.lineWidth = 1.4; ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(239,232,216,0.28)';
    for (let f = 1; f < F; f++) { const y = top + f * gh - gh * 0.05; ctx.beginPath(); ctx.moveTo(-w / 2, y); ctx.lineTo(w / 2, y); ctx.stroke(); }
    if (sign) { ctx.beginPath(); ctx.moveTo(-w / 2, -h + sign); ctx.lineTo(w / 2, -h + sign); ctx.stroke(); }
    const dw = w * 0.2, dh = lobby * 0.78;                                         // 문
    chalk(ctx, 'rgba(239,232,216,0.8)', 3, 6); ctx.strokeRect(-dw / 2, -dh, dw, dh);
    ctx.beginPath(); ctx.moveTo(0, -dh); ctx.lineTo(0, 0); ctx.stroke();
    if (lit > 0) { ctx.fillStyle = `rgba(255,214,140,${0.25 * lit + 0.3 * gd})`; ctx.fillRect(-dw / 2 + 3, -dh + 3, dw - 6, dh - 3); }
    ctx.restore();
    ctx.restore();
  };
  X.SELF.nxg4_hq = 0.01;

  // ---------------------------------------------------------------- 인물 사진 메달 (둥근 또는 네모)
  // it: img zoom fx fy grade · r 반지름 (rect [w,h] 면 네모) · ring 색 · fin · to [x,y] 패널 절대 · mv(cue|초) · md · bend 호 높이 · s1 도착 크기 배율 · fade1 도착 뒤 사라짐
  //     ghost(cue|초) 색이 빠지고 흐린 분필 테두리 · glow(cue|초) 테두리가 금빛으로 빛남 · dim 처음부터 흐림(0~1) · sink(cue|초) 아래로 가라앉으며 어두워짐
  D.nxg4_face = (ctx, it, k, age, info) => {
    const img = X.imgs[it.img], r = it.r || 100, a = M.ease.outCubic(seg(age, 0, it.fin || 0.6));
    let ox = 0, oy = 0, sc = 1, fa = 1;
    if (it.to) {
      const tm = tt(info, it.mv, 0), md = it.md || 1.4, u = M.ease.inOutCubic(seg(age, tm, tm + md));
      const dx = it.to[0] - (it.x || 0), dy = it.to[1] - (it.y || 0), bend = it.bend || 0;
      ox = dx * u; oy = dy * u - Math.sin(u * Math.PI) * bend; sc = M.lerp(1, it.s1 || 1, u);
      if (it.fade1) fa = 1 - it.fade1 * seg(u, 0.75, 1);
      if (u > 0 && u < 1 && it.trail !== false) for (let i = 1; i <= 16; i++) {
        const v = Math.max(0, u - i * 0.022), tx = dx * v, ty = dy * v - Math.sin(v * Math.PI) * bend;
        glow(ctx, tx, ty, 6 + 10 * (1 - i / 16), 0.55 * (1 - i / 16) * a);
      }
    }
    const ts = it.sink != null ? tt(info, it.sink) : null, sk = ts == null ? 0 : M.ease.inOutCubic(seg(age, ts, ts + 1.2));
    oy += sk * (it.sinkBy || 120);
    const tg = it.ghost != null ? tt(info, it.ghost) : null, gh = Math.max(it.dim || 0, tg == null ? 0 : seg(age, tg, tg + 0.9), sk * 0.75);
    const tgl = it.glow != null ? tt(info, it.glow) : null, gl = tgl == null ? 0 : seg(age, tgl, tgl + 0.6);
    const W = it.rect ? it.rect[0] : r * 2, H = it.rect ? it.rect[1] : r * 2;
    const shape = () => { ctx.beginPath(); if (it.rect) ctx.rect(-W / 2, -H / 2, W, H); else ctx.arc(0, 0, r, 0, TAU); };
    ctx.save(); ctx.globalAlpha *= a * fa; ctx.translate(ox, oy); ctx.scale(sc, sc);
    glow(ctx, 0, 0, Math.max(W, H) * 0.85, 0.16 * (1 - gh) + 0.28 * gl);
    ctx.save(); shape(); ctx.clip(); ctx.fillStyle = '#101114'; ctx.fill();
    if (img) {
      ctx.globalAlpha *= 1 - 0.8 * gh; ctx.filter = it.grade || 'saturate(0.72) brightness(0.92) contrast(1.1)';
      X.drawImg(ctx, img, W, H, { zoom: it.zoom || 1, fx: it.fx, fy: it.fy }); ctx.filter = 'none';
    }
    ctx.restore();
    chalk(ctx, gh > 0.5 ? 'rgba(239,232,216,0.55)' : (it.ring || GOLD), 3 + 2 * gl, 12 + 16 * gl, 'rgba(232,199,90,0.65)'); shape(); ctx.stroke();
    ctx.restore();
  };
  X.SELF.nxg4_face = 0.01;

  // ---------------------------------------------------------------- 직원 770명의 빛 점 → 700명 넘게 금빛 → 편지로 날아가 서명이 됨
  // it: n cols gap (격자 가운데 = item 위치) · n1 켜질 수 · lit(cue|초) · ldur · go(cue|초) · gdur · page [x, y, w, h] 패널 절대 · rows 서명 줄 수
  const orderCache = {};
  D.nxg4_letter = (ctx, it, k, age, info) => {
    const n = it.n || 770, C = it.cols || 35, g = it.gap || 21, n1 = it.n1 || 710, Rr = Math.ceil(n / C);
    const W = (C - 1) * g, H = (Rr - 1) * g, key = `${n}:${n1}:${it.seed || 3}`;
    if (!orderCache[key]) {                                                       // 켜질 점 고르기 (섞기) — 켜지는 차례는 왼쪽 위에서 퍼져 나감
      const r = M.rng(it.seed || 3), idx = Array.from({ length: n }, (_, i) => i);
      for (let i = n - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
      const on = idx.slice(0, n1).sort((p, q) => ((p % C) + Math.floor(p / C) * 0.8) - ((q % C) + Math.floor(q / C) * 0.8));
      const rank = new Array(n).fill(-1); on.forEach((i, j) => { rank[i] = j; });
      orderCache[key] = rank;
    }
    const rank = orderCache[key];
    const tl = tt(info, it.lit, 1), ld = it.ldur || 1.4, tg = tt(info, it.go, 99), gd = it.gdur || 1.8;
    const pg = it.page || [1500, 440, 380, 500], px = pg[0] - (it.x || 0), py = pg[1] - (it.y || 0), pw = pg[2], ph = pg[3], rows = it.rows || 16;
    const pa = M.ease.outCubic(seg(age, tg - 0.7, tg));
    let arrived = 0;
    const tf = (j) => tg + gd * 0.85 * (j / n1);
    if (age > tg) for (let j = 0; j < n1; j++) { if (age > tf(j) + 0.6) arrived++; else break; }
    if (pa > 0) {                                                                  // 편지: 분필 종이 + 서명 줄이 도착한 만큼 그려짐
      ctx.save(); ctx.globalAlpha *= pa;
      ctx.fillStyle = 'rgba(16,18,24,0.9)'; ctx.fillRect(px - pw / 2, py - ph / 2, pw, ph);
      chalk(ctx, 'rgba(239,232,216,0.9)', 3.5, 10); ctx.beginPath();
      ctx.moveTo(px - pw / 2, py - ph / 2); ctx.lineTo(px + pw / 2 - 40, py - ph / 2); ctx.lineTo(px + pw / 2, py - ph / 2 + 40); ctx.lineTo(px + pw / 2, py + ph / 2); ctx.lineTo(px - pw / 2, py + ph / 2); ctx.closePath(); ctx.stroke();
      ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(px + pw / 2 - 40, py - ph / 2); ctx.lineTo(px + pw / 2 - 40, py - ph / 2 + 40); ctx.lineTo(px + pw / 2, py - ph / 2 + 40); ctx.stroke();
      ctx.strokeStyle = 'rgba(239,232,216,0.45)'; ctx.lineWidth = 2.4;             // 머리 글 (본문 두 줄)
      [[0.12, 0.7], [0.18, 0.55]].forEach(([v, l]) => { ctx.beginPath(); ctx.moveTo(px - pw / 2 + 28, py - ph / 2 + ph * v); ctx.lineTo(px - pw / 2 + 28 + (pw - 56) * l, py - ph / 2 + ph * v); ctx.stroke(); });
      const fr = arrived / n1, R = M.rng(77);
      ctx.strokeStyle = GOLD; ctx.lineWidth = 2.2; ctx.shadowColor = 'rgba(232,199,90,0.6)'; ctx.shadowBlur = 8;
      for (let rI = 0; rI < rows; rI++) {
        const y = py - ph / 2 + ph * 0.28 + rI * (ph * 0.66 / rows), f = Math.max(0, Math.min(1, fr * rows - rI));
        if (f <= 0) break;
        const x0 = px - pw / 2 + 28, x1 = x0 + (pw - 56) * f;
        ctx.beginPath(); ctx.moveTo(x0, y);
        for (let x = x0; x <= x1; x += 5) ctx.lineTo(x, y + Math.sin(x * 0.21 + rI * 1.7) * 4 + Math.sin(x * 0.07 + rI) * 3 + (R() - 0.5) * 2);
        ctx.stroke();
      }
      ctx.restore();
    }
    ctx.save();
    for (let i = 0; i < n; i++) {
      const c = i % C, rw = Math.floor(i / C), x0 = -W / 2 + c * g, y0 = -H / 2 + rw * g;
      const ap = seg(age, rw * 0.035, rw * 0.035 + 0.5); if (ap <= 0) continue;
      const j = rank[i];
      const isLit = j >= 0 && age > tl + ld * (j / n1);
      if (!isLit) { ctx.globalAlpha = 0.34 * ap; ctx.fillStyle = IVORY; ctx.beginPath(); ctx.arc(x0, y0, 3.1, 0, TAU); ctx.fill(); continue; }
      const t0 = tf(j), u = M.ease.inOutCubic(seg(age, t0, t0 + 0.6));
      if (u >= 1) continue;
      const rI = Math.floor((j / n1) * rows), tx = px - pw / 2 + 28 + (pw - 56) * (((j / n1) * rows) % 1), ty = py - ph / 2 + ph * 0.28 + rI * (ph * 0.66 / rows);
      const mxp = (x0 + tx) / 2, myp = Math.min(y0, ty) - 160;
      const v = 1 - u, x = v * v * x0 + 2 * v * u * mxp + u * u * tx, y = v * v * y0 + 2 * v * u * myp + u * u * ty;
      const fl = seg(age, tl + ld * (j / n1), tl + ld * (j / n1) + 0.25);
      ctx.globalAlpha = 1; glow(ctx, x, y, 9, 0.45 * fl);
      ctx.fillStyle = GOLD; ctx.beginPath(); ctx.arc(x, y, 3.4 + 1.2 * (1 - fl), 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxg4_letter = 0.01;

  // ---------------------------------------------------------------- 맞물려 도는 분필 톱니 (+ 위로 이어진 막대)
  // it: gears [[x, y, r, 톱니 수, 글(문자열|[줄…]), 글색, 등장 cue|초, 글크기]] (item 기준 상대) · spin 기본 빠르기(rad/s) · fast(cue|초) · fx 빨라지는 배율
  //     rod [x, y] 첫 톱니 가장자리에서 이 점(item 기준 상대)까지 크랭크 막대 · color 선 색
  D.nxg4_gears = (ctx, it, k, age, info) => {
    const G = it.gears || [], base = it.spin == null ? 0.6 : it.spin, a0 = M.ease.outCubic(seg(age, 0, it.draw || 0.7));
    const tf = it.fast != null ? tt(info, it.fast) : null, fx = it.fx || 3;
    const ang0 = base * (age + (fx - 1) * (tf == null ? 0 : Math.max(0, age - tf) - 0.5 * Math.min(Math.max(0, age - tf), 0.8)));
    const r0 = G.length ? G[0][2] : 100;
    ctx.save(); ctx.globalAlpha *= a0;
    if (it.rod && G.length) {                                                      // 크랭크 막대
      const [gx, gy, gr] = G[0], th = ang0, ex = gx + Math.cos(th) * gr * 0.62, ey = gy + Math.sin(th) * gr * 0.62;
      chalk(ctx, 'rgba(239,232,216,0.75)', 4, 8); ctx.beginPath(); ctx.moveTo(ex, ey); ctx.lineTo(it.rod[0], it.rod[1]); ctx.stroke();
      ctx.fillStyle = IVORY; ctx.beginPath(); ctx.arc(ex, ey, 7, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.arc(it.rod[0], it.rod[1], 7, 0, TAU); ctx.fill();
    }
    G.forEach((gq, i) => {
      const [x, y, r, n, label, lcol, on, ls] = gq;
      const ton = on == null ? 0 : tt(info, on), ga = M.ease.outCubic(seg(age, ton, ton + 0.7)); if (ga <= 0) return;
      const dir = i % 2 ? -1 : 1, ang = dir * ang0 * (r0 / r) + (i % 2 ? Math.PI / n : 0), td = Math.max(12, r * 0.14);
      ctx.save(); ctx.translate(x, y); ctx.globalAlpha *= ga; ctx.scale(0.85 + 0.15 * ga, 0.85 + 0.15 * ga);
      glow(ctx, 0, 0, r * 1.5, 0.08 + (tf != null ? 0.1 * seg(age, tf, tf + 1) : 0), lcol === RED || lcol === '#d0655b' ? '208,101,91' : '255,226,160');
      ctx.save(); ctx.rotate(ang);
      ctx.fillStyle = 'rgba(14,16,21,0.88)';
      ctx.beginPath();
      for (let j = 0; j < n; j++) {
        const a1 = (j / n) * TAU, a2 = ((j + 0.18) / n) * TAU, a3 = ((j + 0.32) / n) * TAU, a4 = ((j + 0.5) / n) * TAU;
        ctx.lineTo(Math.cos(a1) * r, Math.sin(a1) * r); ctx.lineTo(Math.cos(a2) * (r + td), Math.sin(a2) * (r + td));
        ctx.lineTo(Math.cos(a3) * (r + td), Math.sin(a3) * (r + td)); ctx.lineTo(Math.cos(a4) * r, Math.sin(a4) * r);
      }
      ctx.closePath(); ctx.fill();
      chalk(ctx, it.color || 'rgba(239,232,216,0.9)', 3.5, 10); ctx.stroke();
      ctx.lineWidth = 2; ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(239,232,216,0.4)';
      ctx.beginPath(); ctx.arc(0, 0, r * 0.72, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, r * 0.12, 0, TAU); ctx.stroke();
      for (let s = 0; s < 4; s++) { const a = (s / 4) * TAU; ctx.beginPath(); ctx.moveTo(Math.cos(a) * r * 0.12, Math.sin(a) * r * 0.12); ctx.lineTo(Math.cos(a) * r * 0.72, Math.sin(a) * r * 0.72); ctx.stroke(); }
      ctx.restore();
      if (label) {
        const lines = Array.isArray(label) ? label : [label], sz = ls || Math.round(r * 0.36);
        ctx.fillStyle = 'rgba(14,16,21,0.8)'; ctx.beginPath(); ctx.arc(0, 0, r * 0.6, 0, TAU); ctx.fill();
        lines.forEach((s, li) => X.text(ctx, s, 0, sz * 0.36 + (li - (lines.length - 1) / 2) * sz * 1.08, { font: 'serif', size: sz, color: lcol || IVORY, weight: 800 }));
      }
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxg4_gears = 0.01;

  // ---------------------------------------------------------------- '첫 약속'이 새겨진 주춧돌 (item 위치 = 가운데)
  // it: w h · text 새긴 글 · size · draw · lit(cue|초) 글이 금빛 · crack(cue|초) 금이 감 · cx 금 시작 x(상대)
  D.nxg4_slab = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1000, h = it.h || 120, p = M.ease.inOutSine(seg(age, 0, it.draw || 1.0));
    const tl = it.lit != null ? tt(info, it.lit) : null, li = tl == null ? 0 : seg(age, tl, tl + 0.8);
    const tk = it.crack != null ? tt(info, it.crack) : null, ck = tk == null ? 0 : seg(age, tk, tk + 0.9);
    ctx.save(); ctx.globalAlpha *= Math.min(1, age / 0.4);
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 - 10, -h / 2 - 10, (w + 20) * p, h + 20); ctx.clip();
    const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, 'rgba(58,58,62,0.95)'); g.addColorStop(1, 'rgba(30,30,34,0.95)');
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    const R = M.rng(it.seed || 12); ctx.fillStyle = 'rgba(239,232,216,0.08)';
    for (let i = 0; i < 160; i++) ctx.fillRect(-w / 2 + R() * w, -h / 2 + R() * h, 2 + R() * 3, 1 + R() * 2);
    chalk(ctx, 'rgba(239,232,216,0.85)', 4, 10); ctx.strokeRect(-w / 2, -h / 2, w, h);
    if (it.text) {
      if (li > 0) glow(ctx, 0, 0, w * 0.45, 0.22 * li);
      X.text(ctx, it.text, 0, (it.size || 54) * 0.36, { font: 'serif', size: it.size || 54, color: li > 0.5 ? GOLD : 'rgba(239,232,216,0.72)', weight: 800, maxW: w - 60 });
    }
    ctx.restore();
    if (ck > 0) {                                                                  // 붉은 금 (위에서 아래로, 가지가 뻗음) + 부스러기
      const cx = it.cx || 0, main = [[cx + 4, -h / 2 - 6], [cx - 18, -h * 0.2], [cx + 14, 0], [cx - 10, h * 0.22], [cx + 8, h / 2 + 6]];
      const br = [[[cx - 18, -h * 0.2], [cx - 80, -h * 0.32], [cx - 150, -h * 0.1], [cx - 210, -h * 0.26]], [[cx + 14, 0], [cx + 80, h * 0.1], [cx + 160, -h * 0.08], [cx + 230, h * 0.12]], [[cx - 10, h * 0.22], [cx - 70, h * 0.4]]];
      const fl = 0.8 + 0.2 * Math.sin(t * 19);
      glow(ctx, cx, 0, h * 1.3, 0.35 * ck * fl, '208,101,91');
      chalk(ctx, RED, 6.5, 18, `rgba(208,101,91,${0.9 * fl})`); partial(ctx, main, plen(main) * ck, 0, 0); ctx.stroke();
      ctx.lineWidth = 3.6; br.forEach((b) => { partial(ctx, b, plen(b) * seg(ck, 0.35, 1), 0, 0); ctx.stroke(); });
      ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(239,232,216,0.6)';
      const dr = M.rng(31); for (let i = 0; i < 10; i++) { const d = age - tk - dr() * 0.4; if (d <= 0) continue; ctx.globalAlpha = Math.max(0, 1 - d / 1.4); ctx.fillRect(cx + (dr() - 0.5) * 60, h / 2 + d * d * 220, 3, 3); }
    }
    ctx.restore();
  };
  X.SELF.nxg4_slab = 0.01;

  // ---------------------------------------------------------------- 금화 기둥 (item 위치 = 바닥 가운데): 위에서 떨어져 하나씩 쌓임
  // it: n · grow(cue|초) · gdur · rx · th 두께
  D.nxg4_coins = (ctx, it, k, age, info) => {
    const n = it.n || 14, tg = tt(info, it.grow, 0), gd = it.gdur || 1.6, rx = it.rx || 70, th = it.th || 16, ry = rx * 0.28;
    ctx.save();
    for (let i = 0; i < n; i++) {
      const ti = tg + gd * (i / n), f = seg(age, ti, ti + 0.32); if (f <= 0) break;
      const y = M.lerp(-i * th - 420, -i * th, M.ease.inQuad(f)) - th / 2, a = Math.min(1, f * 3);
      ctx.globalAlpha = a;
      ctx.fillStyle = '#7d5f1c'; ctx.fillRect(-rx, y - th / 2, rx * 2, th);
      ctx.beginPath(); ctx.ellipse(0, y + th / 2, rx, ry, 0, 0, Math.PI); ctx.fill();
      ctx.strokeStyle = 'rgba(255,226,160,0.5)'; ctx.lineWidth = 1.2; for (let q = -rx + 8; q < rx; q += 9) { ctx.beginPath(); ctx.moveTo(q, y - th / 2 + 2); ctx.lineTo(q, y + th / 2 + Math.sqrt(Math.max(0, 1 - (q / rx) ** 2)) * ry - 2); ctx.stroke(); }
      const g = ctx.createLinearGradient(-rx, 0, rx, 0); g.addColorStop(0, '#b8902e'); g.addColorStop(0.5, '#f3d77c'); g.addColorStop(1, '#a8801f');
      ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(0, y - th / 2, rx, ry, 0, 0, TAU); ctx.fill();
      ctx.strokeStyle = 'rgba(90,64,12,0.8)'; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.ellipse(0, y - th / 2, rx * 0.72, ry * 0.72, 0, 0, TAU); ctx.stroke();
    }
    ctx.restore();
    glow(ctx, 0, -Math.min(n, Math.max(0, (age - tg) / gd * n)) * th, rx * 2, 0.15 * seg(age, tg, tg + 0.5));
  };
  X.SELF.nxg4_coins = 0.01;

  // ---------------------------------------------------------------- 선 모양이 다른 모양으로 바뀜
  // it: a [[[x,y]…]…] · b 같은 모양 수·점 수 (패널 절대) · draw 처음 그려지는 시간 · at(cue|초) · dur · stagger 점마다 늦음(0~1) · color · width · color2 바뀐 뒤 색 · dash2 바뀐 뒤 점선
  D.nxg4_pmorph = (ctx, it, k, age, info) => {
    const A = it.a || [], B = it.b || A, p = M.ease.inOutSine(seg(age, 0, it.draw || 1.0)), ta = tt(info, it.at, 1e9), du = it.dur || 1.6, st = it.stagger || 0;
    const ox = it.x || 0, oy = it.y || 0, done = seg(age, ta, ta + du);
    ctx.save();
    A.forEach((pa, pi) => {
      const pb = B[pi] || pa, n = pa.length, ps = [];
      for (let i = 0; i < n; i++) {
        const d0 = st * (i / Math.max(1, n - 1)) * du, u = M.ease.inOutCubic(seg(age, ta + d0, ta + d0 + du * (1 - st)));
        ps.push([M.lerp(pa[i][0], pb[i][0], u), M.lerp(pa[i][1], pb[i][1], u)]);
      }
      const col = done > 0.5 && it.color2 ? it.color2 : (it.color || GOLD);
      chalk(ctx, col, M.lerp(it.width || 4, it.width2 || it.width || 4, done), 14, col === GOLD ? 'rgba(232,199,90,0.6)' : 'rgba(240,226,196,0.4)');
      if (it.dash2 && done > 0.3) ctx.setLineDash([14, 12]); else ctx.setLineDash([]);
      partial(ctx, ps, plen(ps) * p, ox, oy); if (it.close && p >= 1) ctx.closePath(); ctx.stroke();
    });
    ctx.setLineDash([]);
    ctx.restore();
  };
  X.SELF.nxg4_pmorph = 0.01;

  // ---------------------------------------------------------------- 지분 금화: 쐐기 조각이 차례로 떨어져 나감 (item 위치 = 가운데)
  // it: r · draw · slices [[시작 0~1, 끝, 'rgb', cue|초, 거리]] (12시에서 시계 방향) · spin 처음 굴러 들어오는 회전
  D.nxg4_coin = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.r || 220, a = M.ease.outCubic(seg(age, 0, it.draw || 0.9)), S = it.slices || [];
    const wedge = (s0, s1) => { ctx.beginPath(); if (s1 - s0 >= 0.999) { ctx.arc(0, 0, R, 0, TAU); return; } ctx.moveTo(0, 0); ctx.arc(0, 0, R, -Math.PI / 2 + s0 * TAU, -Math.PI / 2 + s1 * TAU); ctx.closePath(); };
    const face = (s0, s1, tint, ta) => {                                           // 금화 면 한 조각
      ctx.save(); wedge(s0, s1); ctx.clip();
      const g = ctx.createRadialGradient(-R * 0.3, -R * 0.35, R * 0.1, 0, 0, R); g.addColorStop(0, '#f6dd8c'); g.addColorStop(0.6, '#c99a35'); g.addColorStop(1, '#7c5a17');
      ctx.fillStyle = g; ctx.fillRect(-R, -R, R * 2, R * 2);
      if (tint && ta > 0) { ctx.fillStyle = `rgba(${tint},${0.55 * ta})`; ctx.fillRect(-R, -R, R * 2, R * 2); }
      ctx.strokeStyle = 'rgba(80,56,12,0.7)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, 0, R * 0.82, 0, TAU); ctx.stroke();
      ctx.lineWidth = 1.4; for (let i = 0; i < 120; i++) { const q = (i / 120) * TAU; ctx.beginPath(); ctx.moveTo(Math.cos(q) * R * 0.9, Math.sin(q) * R * 0.9); ctx.lineTo(Math.cos(q) * R * 0.98, Math.sin(q) * R * 0.98); ctx.stroke(); }
      const sh = (t * 0.25) % 2 - 0.5, gs = ctx.createLinearGradient(-R + sh * R * 2, -R, R + sh * R * 2, R);   // 지나가는 반짝임
      gs.addColorStop(0.42, 'rgba(255,248,220,0)'); gs.addColorStop(0.5, 'rgba(255,248,220,0.28)'); gs.addColorStop(0.58, 'rgba(255,248,220,0)');
      ctx.fillStyle = gs; ctx.fillRect(-R, -R, R * 2, R * 2);
      ctx.restore();
      ctx.strokeStyle = 'rgba(30,22,6,0.9)'; ctx.lineWidth = 3; wedge(s0, s1); ctx.stroke();
    };
    ctx.save(); ctx.globalAlpha *= a; ctx.scale(0.8 + 0.2 * a, 0.8 + 0.2 * a);
    glow(ctx, 0, 0, R * 1.7, 0.2);
    const cuts = S.map(([s0, s1, tint, cue, dist]) => { const tc = tt(info, cue, 99), u = M.ease.outCubic(seg(age, tc, tc + 1.0)); return { s0, s1, tint, u, dist: dist || R * 0.45 }; });
    const sorted = cuts.filter((c) => c.u > 0).sort((p, q) => p.s0 - q.s0);
    let cur = 0; const rest = [];                                                  // 아직 붙어 있는 부분
    sorted.forEach((c) => { if (c.s0 > cur) rest.push([cur, c.s0]); cur = Math.max(cur, c.s1); });
    if (cur < 1) rest.push([cur, 1]);
    rest.forEach(([s0, s1]) => face(s0, s1, null, 0));
    sorted.forEach((c) => {
      const mid = -Math.PI / 2 + ((c.s0 + c.s1) / 2) * TAU;
      ctx.save(); ctx.translate(Math.cos(mid) * c.dist * c.u, Math.sin(mid) * c.dist * c.u);
      glow(ctx, Math.cos(mid) * R * 0.5, Math.sin(mid) * R * 0.5, R * 0.7, 0.25 * c.u, c.tint || '255,226,160');
      face(c.s0, c.s1, c.tint, c.u); ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxg4_coin = 0.01;

  // ---------------------------------------------------------------- 모래시계 (item 위치 = 가운데)
  // it: h w · left 처음 위쪽 모래(0~1) · run [시작 cue|초, 끝 cue|초] 이 사이에 위 모래가 다 내려감 · draw
  D.nxg4_glass = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, H = it.h || 420, W = it.w || 240, p = M.ease.inOutSine(seg(age, 0, it.draw || 1.0));
    const run = it.run || [0, 1], r0 = tt(info, run[0]), r1 = tt(info, run[1]), left0 = it.left == null ? 0.5 : it.left;
    const top = left0 * (1 - seg(age, r0, r1)), flowing = age > r0 && age < r1 + 0.25, bot = 1 - top;
    const half = (sd) => { ctx.beginPath(); ctx.moveTo(-W / 2, sd * H / 2); ctx.bezierCurveTo(-W / 2, sd * H * 0.18, -W * 0.06, sd * H * 0.08, -W * 0.05, 0); ctx.lineTo(W * 0.05, 0); ctx.bezierCurveTo(W * 0.06, sd * H * 0.08, W / 2, sd * H * 0.18, W / 2, sd * H / 2); ctx.closePath(); };
    ctx.save(); ctx.globalAlpha *= Math.min(1, age / 0.3);
    ctx.save(); half(-1); ctx.clip();                                              // 위쪽 모래
    if (top > 0.002) { const y = -H / 2 + (H / 2) * (1 - top) * 0.95; ctx.fillStyle = 'rgba(232,199,90,0.85)'; ctx.fillRect(-W / 2, y, W, H / 2 - (y + H / 2) + 2); }
    ctx.restore();
    ctx.save(); half(1); ctx.clip();                                               // 아래 무더기
    const ph = (H / 2) * 0.82 * Math.sqrt(bot), pw = W * 0.5;
    ctx.fillStyle = 'rgba(232,199,90,0.85)'; ctx.beginPath(); ctx.moveTo(-W / 2, H / 2); ctx.quadraticCurveTo(-pw * 0.3, H / 2 - ph * 1.1, 0, H / 2 - ph); ctx.quadraticCurveTo(pw * 0.3, H / 2 - ph * 1.1, W / 2, H / 2); ctx.closePath(); ctx.fill();
    ctx.restore();
    if (flowing) { ctx.strokeStyle = 'rgba(232,199,90,0.9)'; ctx.lineWidth = 3; ctx.setLineDash([6, 5]); ctx.lineDashOffset = -t * 60; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, H / 2 - ph); ctx.stroke(); ctx.setLineDash([]); }
    ctx.save(); ctx.beginPath(); ctx.rect(-W, -H / 2 - 30, W * 2, (H + 60) * p); ctx.clip();
    chalk(ctx, 'rgba(239,232,216,0.92)', 4.5, 12); half(-1); ctx.stroke(); half(1); ctx.stroke();
    ctx.lineWidth = 7; [-1, 1].forEach((sd) => { ctx.beginPath(); ctx.moveTo(-W / 2 - 34, sd * (H / 2 + 12)); ctx.lineTo(W / 2 + 34, sd * (H / 2 + 12)); ctx.stroke(); });
    ctx.lineWidth = 4; [-1, 1].forEach((sd) => { ctx.beginPath(); ctx.moveTo(sd * (W / 2 + 22), -H / 2 - 12); ctx.lineTo(sd * (W / 2 + 22), H / 2 + 12); ctx.stroke(); });
    ctx.restore();
    ctx.restore();
  };
  X.SELF.nxg4_glass = 0.01;

  // ---------------------------------------------------------------- 분필 시계 (item 위치 = 가운데)
  // it: r · sweep(cue|초) · sdur · end 몇 시간까지 (예 1.8) · mark 빨간 눈금 (시간, 예 2) · draw
  D.nxg4_clock = (ctx, it, k, age, info) => {
    const R = it.r || 150, p = M.ease.inOutSine(seg(age, 0, it.draw || 0.8)), ts = tt(info, it.sweep, 0.5), u = M.ease.inOutSine(seg(age, ts, ts + (it.sdur || 1.6)));
    const hrs = (it.end || 1.8) * u, ha = -Math.PI / 2 + (hrs / 12) * TAU, ma = -Math.PI / 2 + (hrs % 1) * TAU + Math.floor(hrs) * TAU;
    ctx.save(); ctx.globalAlpha *= Math.min(1, age / 0.3);
    if (u > 0) {                                                                   // 지나간 시간 = 금빛 부채꼴
      ctx.fillStyle = 'rgba(232,199,90,0.32)'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R * 0.92, -Math.PI / 2, ha); ctx.closePath(); ctx.fill();
      glow(ctx, 0, 0, R * 1.2, 0.12 * u);
    }
    chalk(ctx, 'rgba(239,232,216,0.92)', 4.5, 12);
    ctx.beginPath(); ctx.arc(0, 0, R, -Math.PI / 2, -Math.PI / 2 + TAU * p); ctx.stroke();
    for (let i = 0; i < 12; i++) {
      const a = -Math.PI / 2 + (i / 12) * TAU; if (seg(p, i / 12, i / 12 + 0.05) <= 0) continue;
      const isM = it.mark != null && i === it.mark;
      chalk(ctx, isM ? RED : 'rgba(239,232,216,0.85)', isM ? 6 : 3.5, isM ? 12 : 6, isM ? 'rgba(208,101,91,0.7)' : 'rgba(240,226,196,0.35)');
      ctx.beginPath(); ctx.moveTo(Math.cos(a) * R * (isM ? 0.74 : 0.84), Math.sin(a) * R * (isM ? 0.74 : 0.84)); ctx.lineTo(Math.cos(a) * R * 0.96, Math.sin(a) * R * 0.96); ctx.stroke();
    }
    if (p >= 1) {
      chalk(ctx, GOLD, 7, 12, 'rgba(232,199,90,0.7)'); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(ha) * R * 0.55, Math.sin(ha) * R * 0.55); ctx.stroke();
      chalk(ctx, 'rgba(239,232,216,0.9)', 4, 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(ma) * R * 0.8, Math.sin(ma) * R * 0.8); ctx.stroke();
      ctx.fillStyle = IVORY; ctx.beginPath(); ctx.arc(0, 0, 8, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxg4_clock = 0.01;

  // ---------------------------------------------------------------- 칩 계단 (칩 하나 = 학습 계산 10배). item 위치 = 계단 바닥 가운데
  // it: cols [[이름, 높이(칩, 소수 가능), 등장 cue|초, 이름색]] · cdt 칸마다 늦음 · rate 칩마다 늦음 · cw 칸 폭 · gap · ch 칩 높이 · next [높이, cue|초, 글] 점선 다음 칸
  //     rise [높이, 시작 cue|초, 끝 cue|초, 이름, 이름색] 다음 칸 자리에 실제 칸이 솟아 멈춤 · fig [칸, cue|초, 다음 칸 cue|초] 분필 사람 · level [칸, cue|초] 그 칸 꼭대기 가로 금빛 선 · ls 이름 글자 크기
  D.nxg4_stair = (ctx, it, k, age, info) => {
    const C = it.cols || [], cw = it.cw || 150, gap = it.gap || 40, ch = it.ch || 58, nslot = C.length + (it.next || it.rise ? 1 : 0);
    const W = nslot * cw + (nslot - 1) * gap, x0 = -W / 2, sx = (i) => x0 + i * (cw + gap) + cw / 2, ls = it.ls || 38;
    const chip = (x, y, w, h, col, a) => {                                         // 칩 한 개 (둥근 네모 + 양옆 다리 + 가운데 코어)
      ctx.save(); ctx.globalAlpha *= a; chalk(ctx, col, 2.6, 6);
      ctx.fillStyle = 'rgba(16,18,23,0.9)'; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h, w, h, 6); ctx.fill(); ctx.stroke();
      ctx.lineWidth = 1.6; ctx.beginPath(); ctx.roundRect(x - w * 0.22, y - h * 0.72, w * 0.44, h * 0.44, 3); ctx.stroke();
      for (let q = 0; q < 3; q++) { const yy = y - h * (0.25 + q * 0.25); ctx.beginPath(); ctx.moveTo(x - w / 2 - 7, yy); ctx.lineTo(x - w / 2, yy); ctx.moveTo(x + w / 2, yy); ctx.lineTo(x + w / 2 + 7, yy); ctx.stroke(); }
      ctx.restore();
    };
    const column = (i, hgt, t0, col, rate) => {                                    // 칸: 칩이 아래에서 위로 하나씩 (소수는 맨 위 칩이 잘림)
      const x = sx(i), nfull = Math.ceil(hgt - 1e-6);
      for (let j = 0; j < nfull; j++) {
        const f = seg(age, t0 + j * rate, t0 + j * rate + 0.25); if (f <= 0) break;
        const frac = Math.min(1, hgt - j), y = -j * ch;
        if (frac < 1) { ctx.save(); ctx.beginPath(); ctx.rect(x - cw, y - ch * frac, cw * 2, ch * frac + 2); ctx.clip(); chip(x, y - 4, cw * 0.86, ch * 0.84, col, f); ctx.restore(); }
        else chip(x, y - 4, cw * 0.86, ch * 0.84, col, f);
      }
    };
    ctx.save();
    chalk(ctx, 'rgba(167,162,150,0.8)', 3, 4); ctx.beginPath(); ctx.moveTo(x0 - 40, 0); ctx.lineTo(-x0 + 40, 0); ctx.stroke();
    C.forEach(([name, hgt, cue, lc], i) => {
      const t0 = tt(info, cue, 0) + i * (it.cdt || 0);
      column(i, hgt, t0, 'rgba(239,232,216,0.9)', it.rate || 0.05);
      if (age > t0) X.text(ctx, name, sx(i), 50, { font: 'hand', size: ls, color: lc || '#a7a296', alpha: seg(age, t0, t0 + 0.4) });
    });
    const ni = C.length;
    if (it.next) {                                                                 // 점선 '다음 칸' (그려짐)
      const [hgt, cue, txt] = it.next, t0 = tt(info, cue, 0), p = seg(age, t0, t0 + 1.0);
      if (p > 0) {
        const x = sx(ni), ht = hgt * ch, pts = [[x - cw * 0.45, 0], [x - cw * 0.45, -ht], [x + cw * 0.45, -ht], [x + cw * 0.45, 0]];
        ctx.save(); chalk(ctx, GOLD, 3, 10, 'rgba(232,199,90,0.6)'); ctx.setLineDash([12, 10]); partial(ctx, pts, plen(pts) * p, 0, 0); ctx.stroke(); ctx.setLineDash([]); ctx.restore();
        if (txt) X.text(ctx, txt, x, -ht - 22, { font: 'hand', size: ls + 6, color: GOLD, alpha: seg(p, 0.6, 1) });
      }
    }
    let riseTop = null;
    if (it.rise) {                                                                 // 실제 칸이 솟다가 멈춤
      const [hgt, c0, c1, name, lc] = it.rise, ta = tt(info, c0, 0), tb = tt(info, c1, ta + 2), u = M.ease.outCubic(seg(age, ta, tb));
      if (u > 0) {
        const hh = hgt * u, x = sx(ni), nfull = Math.ceil(hh - 1e-6);
        for (let j = 0; j < nfull; j++) {
          const frac = Math.min(1, hh - j), y = -j * ch;
          ctx.save(); ctx.beginPath(); ctx.rect(x - cw, y - ch * frac, cw * 2, ch * frac + 2); ctx.clip(); chip(x, y - 4, cw * 0.86, ch * 0.84, '#efb8a8', 1); ctx.restore();
        }
        riseTop = [x, -hh * ch];
        if (name) X.text(ctx, name, x, 50, { font: 'hand', size: ls, color: lc || RED, alpha: seg(age, ta, ta + 0.4) });
      }
    }
    if (it.level) {                                                                // 그 칸 꼭대기 높이의 가로 금빛 선
      const [ci, cue] = it.level, t0 = tt(info, cue, 0), p = M.ease.inOutSine(seg(age, t0, t0 + 0.8));
      if (p > 0 && C[ci]) {
        const y = -C[ci][1] * ch, xa = sx(ci) - cw * 0.5, xb = M.lerp(xa, sx(ni) + cw * 0.7, p);
        ctx.save(); chalk(ctx, GOLD, 3.5, 12, 'rgba(232,199,90,0.7)'); ctx.setLineDash([4, 9]); ctx.beginPath(); ctx.moveTo(xa, y); ctx.lineTo(xb, y); ctx.stroke(); ctx.setLineDash([]); ctx.restore();
      }
    }
    if (it.fig) {                                                                  // 분필 사람: 칸 꼭대기에 서 있다가 다음 칸 쪽으로 한 발
      const [ci, cue, cue2] = it.fig, t0 = tt(info, cue, 0), a = seg(age, t0, t0 + 0.5);
      if (a > 0 && C[ci]) {
        const t2 = cue2 != null ? tt(info, cue2, 99) : 99, u = M.ease.inOutSine(seg(age, t2, t2 + 1.0));
        const bx = sx(ci) + cw * 0.15 + u * cw * 0.45, by = -C[ci][1] * ch - 4, lift = Math.sin(u * Math.PI) * 26, s = 1.15;
        ctx.save(); ctx.globalAlpha *= a; chalk(ctx, IVORY, 4, 8); ctx.translate(bx, by); ctx.scale(s, s);
        ctx.beginPath(); ctx.arc(0, -92, 15, 0, TAU); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(0, -77); ctx.lineTo(0, -36); ctx.moveTo(0, -36); ctx.lineTo(-12, 0); ctx.moveTo(0, -36); ctx.lineTo(14 + 16 * u, -lift - 4 * u);
        ctx.moveTo(0, -66); ctx.lineTo(-20, -44 + 10 * u); ctx.moveTo(0, -66); ctx.lineTo(22 + 10 * u, -86 - 18 * u); ctx.stroke();
        ctx.restore();
      }
    }
    if (riseTop && it.riseMark) {
      const [cue] = it.riseMark, t0 = tt(info, cue, 99), p = seg(age, t0, t0 + 0.45);
      if (p > 0) { ctx.save(); chalk(ctx, RED, 5, 14, 'rgba(208,101,91,0.7)'); ctx.beginPath(); ctx.ellipse(riseTop[0], riseTop[1] + 16, cw * 0.72, 30, 0, -Math.PI / 2, -Math.PI / 2 + TAU * p); ctx.stroke(); ctx.restore(); }
    }
    ctx.restore();
  };
  X.SELF.nxg4_stair = 0.01;

  // ---------------------------------------------------------------- '믿음' 실에 매달린 문 — 매다는 점이 옮겨 감 (nx_hang 의 'gate' 몸을 복사해 고침)
  // it: len r · to [x, y] 매다는 점이 옮겨 갈 곳 (패널 절대) · mv(cue|초) · md · fray 실 가운데 풀린 자국 (앞 장면에서 그어진 자리)
  D.nxg4_hang2 = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, len = it.len || 320, R = it.r || 80, a = Math.min(1, age / 0.8);
    let ax = 0, ay = 0, kick = 0;
    if (it.to) {
      const tm = tt(info, it.mv, 99), md = it.md || 1.4, u = M.ease.inOutCubic(seg(age, tm, tm + md)), dx = it.to[0] - (it.x || 0), dy = it.to[1] - (it.y || 0), sg = Math.sign(dx) || 1;
      ax = dx * u; ay = dy * u - Math.sin(u * Math.PI) * 50;
      const since = age - tm;
      if (since > 0) kick = since < md ? sg * 0.22 * Math.sin(u * Math.PI) : -sg * 0.16 * Math.exp(-(since - md) / 1.1) * Math.sin((since - md) * 4.4);
    }
    const ang = Math.sin(t * 0.6) * 0.035 + kick, yc = len * 0.42;
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(ax, ay);
    glow(ctx, 0, 0, 34, 0.6);                                                       // 매다는 점 (빛나는 매듭)
    ctx.fillStyle = '#fff4d6'; ctx.beginPath(); ctx.arc(0, 0, 6, 0, TAU); ctx.fill();
    ctx.rotate(ang);
    ctx.strokeStyle = 'rgba(232,199,90,0.9)'; ctx.lineWidth = 2.2; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(240,210,150,0.6)';
    const bodyTop = len - R * 1.2;
    if (it.fray) {                                                                 // 앞 장면에서 붉은 선이 그은 자리: 가닥이 벌어진 채
      const gap = 14;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, yc - gap); ctx.moveTo(0, yc + gap); ctx.lineTo(0, bodyTop); ctx.stroke();
      ctx.lineWidth = 1; [-1, 1].forEach((sd) => { ctx.beginPath(); ctx.moveTo(0, yc - gap); ctx.quadraticCurveTo(sd * 9, yc - 2, sd * 3, yc + gap); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(0, yc - gap); ctx.lineTo(sd * 16, yc - gap + 6); ctx.stroke(); ctx.beginPath(); ctx.moveTo(0, yc + gap); ctx.lineTo(sd * 15, yc + gap - 5); ctx.stroke(); });
      chalk(ctx, 'rgba(208,101,91,0.75)', 3, 8, 'rgba(208,101,91,0.5)'); ctx.beginPath(); ctx.moveTo(-26, yc + 10); ctx.lineTo(26, yc - 10); ctx.stroke();
    } else { ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, bodyTop); ctx.stroke(); }
    ctx.shadowBlur = 0;
    const gw = R * 1.5, gh = R * 2.1, by = len + R * 0.9, R2 = M.rng(41);
    glow(ctx, 0, by - gh * 0.5, gw * 1.6, 0.45, '255,232,180');
    const arch = () => { ctx.beginPath(); ctx.moveTo(-gw / 2, by); ctx.lineTo(-gw / 2, by - gh + gw / 2); ctx.arc(0, by - gh + gw / 2, gw / 2, Math.PI, 0); ctx.lineTo(gw / 2, by); ctx.closePath(); };
    ctx.save(); arch(); ctx.fillStyle = 'rgba(255,226,170,0.16)'; ctx.fill(); ctx.clip();
    for (let c = 0; c < 4; c++) for (let r = 0; r < 9; r++) { const on = 0.4 + 0.6 * Math.max(0, Math.sin(t * (1.4 + R2() * 2) + R2() * 6)); ctx.fillStyle = `rgba(255,214,140,${0.75 * on})`; ctx.fillRect(-gw * 0.4 + c * gw * 0.22, by - gh + gw * 0.35 + r * (gh - gw * 0.45) / 9, gw * 0.12, 2.4); }
    ctx.restore();
    arch(); ctx.strokeStyle = GOLD; ctx.lineWidth = 4; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(255,215,140,0.8)'; ctx.stroke(); ctx.shadowBlur = 0;
    ctx.beginPath(); ctx.moveTo(-gw / 2, by - gh + gw / 2); ctx.lineTo(0, bodyTop); ctx.lineTo(gw / 2, by - gh + gw / 2); ctx.strokeStyle = 'rgba(232,199,90,0.6)'; ctx.lineWidth = 1.4; ctx.stroke();
    ctx.restore();
  };
  X.SELF.nxg4_hang2 = 0.01;

  // ---------------------------------------------------------------- 분필 서류 (item 위치 = 가운데)
  // it: w h · draw · lines 줄 수 · sig true 면 줄이 서명처럼 구불구불 · skip [줄 번호…] 비워 둘 줄 · scan [cue|초, 길이] 돋보기가 줄을 훑음 · seal(cue|초) 금빛 봉인
  //     tie(true|cue|초) 붉은 끈으로 묶여 열리지 않음 · dim(cue|초) 어두워짐 · col 선 색
  D.nxg4_doc = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 320, h = it.h || 420, dr = it.draw == null ? 1.0 : it.draw, p = M.ease.inOutSine(seg(age, 0, Math.max(0.01, dr)));
    const td = it.dim != null ? tt(info, it.dim) : null, dm = td == null ? 0 : seg(age, td, td + 0.8);
    const L = it.lines || 9, skip = new Set(it.skip || []), R = M.rng(it.seed || 9), col = it.col || 'rgba(239,232,216,0.9)';
    const rows = [];
    for (let i = 0; i < L; i++) rows.push({ y: -h / 2 + h * 0.16 + i * (h * 0.74 / Math.max(1, L - 1)), l: i === L - 1 ? 0.45 : 0.62 + R() * 0.3, ph: R() * 6 });
    const drawRows = (mag) => {
      rows.forEach((r, i) => {
        if (skip.has(i)) return;
        const f = seg(p, 0.25 + i * 0.05, 0.45 + i * 0.05); if (f <= 0) return;
        const xa = -w / 2 + 26, xb = xa + (w - 52) * r.l * f;
        ctx.beginPath(); ctx.moveTo(xa, r.y);
        if (it.sig) for (let x = xa; x <= xb; x += 4) ctx.lineTo(x, r.y + Math.sin(x * 0.19 + r.ph) * 5 + Math.sin(x * 0.06 + i) * 4);
        else ctx.lineTo(xb, r.y);
        ctx.stroke();
      });
    };
    ctx.save(); ctx.globalAlpha *= Math.min(1, age / 0.25) * (1 - 0.6 * dm);
    ctx.fillStyle = 'rgba(16,18,24,0.9)'; ctx.fillRect(-w / 2, -h / 2, w, h);
    const edge = [[-w / 2, -h / 2], [w / 2 - 34, -h / 2], [w / 2, -h / 2 + 34], [w / 2, h / 2], [-w / 2, h / 2], [-w / 2, -h / 2]];
    chalk(ctx, col, 3.5, 10); partial(ctx, edge, plen(edge) * p, 0, 0); ctx.stroke();
    if (p >= 1) { ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(w / 2 - 34, -h / 2); ctx.lineTo(w / 2 - 34, -h / 2 + 34); ctx.lineTo(w / 2, -h / 2 + 34); ctx.stroke(); }
    chalk(ctx, it.sig ? 'rgba(232,199,90,0.8)' : 'rgba(239,232,216,0.5)', it.sig ? 2.2 : 3, 4); drawRows(false);
    if (it.scan) {                                                                 // 돋보기가 지그재그로 줄을 훑음 (렌즈 안은 크고 밝게)
      const s0 = tt(info, it.scan[0]), sd = it.scan[1] || 1.6, u = seg(age, s0, s0 + sd), ap = seg(age, s0 - 0.3, s0) * (1 - seg(age, s0 + sd, s0 + sd + 0.4));
      if (ap > 0) {
        const rowF = u * (L - 1), ri = Math.min(L - 1, Math.floor(rowF)), fr = rowF - ri, dir = ri % 2 ? -1 : 1;
        const lx = dir > 0 ? M.lerp(-w * 0.3, w * 0.3, fr) : M.lerp(w * 0.3, -w * 0.3, fr), ly = M.lerp(rows[ri].y, rows[Math.min(L - 1, ri + 1)].y, M.ease.inOutSine(seg(fr, 0.75, 1))), LR = w * 0.2;
        ctx.save(); ctx.globalAlpha *= ap; ctx.beginPath(); ctx.arc(lx, ly, LR, 0, TAU); ctx.clip();
        ctx.fillStyle = 'rgba(40,44,56,0.95)'; ctx.fillRect(lx - LR, ly - LR, LR * 2, LR * 2);
        ctx.translate(lx, ly); ctx.scale(1.6, 1.6); ctx.translate(-lx, -ly); chalk(ctx, IVORY, 3, 8); drawRows(true); ctx.restore();
        ctx.save(); ctx.globalAlpha *= ap; chalk(ctx, IVORY, 4, 12); ctx.beginPath(); ctx.arc(lx, ly, LR, 0, TAU); ctx.stroke();
        ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(lx + LR * 0.72, ly + LR * 0.72); ctx.lineTo(lx + LR * 1.6, ly + LR * 1.6); ctx.stroke(); ctx.restore();
      }
    }
    if (it.seal != null) {                                                         // 금빛 봉인 (원 + 체크)
      const ts = tt(info, it.seal), sp = M.ease.outBack(seg(age, ts, ts + 0.5));
      if (sp > 0) {
        const sx = w / 2 - 60, sy = h / 2 - 64;
        glow(ctx, sx, sy, 90, 0.35 * Math.min(1, sp));
        ctx.save(); ctx.translate(sx, sy); ctx.scale(sp, sp); chalk(ctx, GOLD, 5, 14, 'rgba(232,199,90,0.8)');
        ctx.beginPath(); ctx.arc(0, 0, 40, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-17, 1); ctx.lineTo(-4, 15); ctx.lineTo(20, -14); ctx.stroke(); ctx.restore();
      }
    }
    if (it.tie != null && it.tie !== false) {                                      // 붉은 끈 (가로·세로 + 매듭) — 묶인 채 열리지 않음
      const tq = it.tie === true ? 0 : tt(info, it.tie), q = M.ease.inOutSine(seg(age, tq, tq + 0.9));
      if (q > 0) {
        chalk(ctx, 'rgba(208,101,91,0.92)', 6, 10, 'rgba(208,101,91,0.5)');
        ctx.beginPath(); ctx.moveTo(-w / 2 - 6, 0); ctx.lineTo(M.lerp(-w / 2 - 6, w / 2 + 6, q), 0); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(0, -h / 2 - 6); ctx.lineTo(0, M.lerp(-h / 2 - 6, h / 2 + 6, q)); ctx.stroke();
        if (q >= 1) { ctx.lineWidth = 4; [-1, 1].forEach((sd) => { ctx.beginPath(); ctx.ellipse(sd * 18, -6, 18, 10, sd * 0.5, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(sd * 24, 34); ctx.stroke(); }); }
      }
    }
    ctx.restore();
  };
  X.SELF.nxg4_doc = 0.01;

  // ---------------------------------------------------------------- 빛 머리가 앞서 가며 그려지는 길 (item 시작부터 draw 초 동안)
  // it: paths [[[x,y]…]…] 패널 절대 · draw · color · width · dash · head 빛 머리 · arrow 끝 화살촉 · glowEnd 다 그린 뒤 끝점 빛
  D.nxg4_route = (ctx, it, k, age, info) => {
    const P = it.paths || [], p = M.ease.inOutSine(seg(age, 0, it.draw || 1.2)), ox = it.x || 0, oy = it.y || 0, col = it.color || GOLD;
    ctx.save();
    P.forEach((ps) => {
      chalk(ctx, col, it.width || 4, 12, col === GOLD ? 'rgba(232,199,90,0.6)' : 'rgba(240,226,196,0.35)');
      if (it.dash) { ctx.setLineDash([14, 11]); ctx.lineDashOffset = -(info ? info.t : age) * (it.flowDash || 0); }
      const end = partial(ctx, ps, plen(ps) * p, ox, oy); ctx.stroke(); ctx.setLineDash([]);
      if (it.head !== false && p > 0 && p < 1) { glow(ctx, end[0], end[1], 34, 0.8); ctx.fillStyle = '#fff4d6'; ctx.beginPath(); ctx.arc(end[0], end[1], 5, 0, TAU); ctx.fill(); }
      if (it.arrow && p >= 0.98) {
        const n = ps.length, [ax, ay] = ps[n - 2], [bx, by] = ps[n - 1], an = Math.atan2(by - ay, bx - ax), L = it.arrow === true ? 24 : it.arrow;
        ctx.beginPath(); ctx.moveTo(bx - ox - Math.cos(an - 0.5) * L, by - oy - Math.sin(an - 0.5) * L); ctx.lineTo(bx - ox, by - oy); ctx.lineTo(bx - ox - Math.cos(an + 0.5) * L, by - oy - Math.sin(an + 0.5) * L); ctx.stroke();
      }
      if (it.glowEnd && p >= 1) { const e = ps[ps.length - 1]; glow(ctx, e[0] - ox, e[1] - oy, 60, 0.4 + 0.1 * Math.sin((info ? info.t : age) * 3)); }
    });
    ctx.restore();
  };
  X.SELF.nxg4_route = 0.01;
})();
