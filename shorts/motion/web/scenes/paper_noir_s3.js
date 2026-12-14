// 오픈AI 편 쇼츠 3 전용 맞춤 그림 조각 (이름은 반드시 nxs3_ 로 시작) — 세로 1080×1920, 화면 절대 좌표.
// ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초).
// 주의: 엔진이 it.s · it.sc(숫자) 로 조각 전체를 키우므로 크기 값은 side · scl 같은 다른 이름을 씀.
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
  const chalk = (ctx, a = 1, w = 3, col = '239,232,216') => {
    ctx.strokeStyle = `rgba(${col},${0.92 * a})`; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.shadowBlur = 10; ctx.shadowColor = `rgba(${col},0.35)`;
  };
  const glow = (ctx, x, y, r, rgb, a) => {
    if (a <= 0 || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const poly = (ctx, P) => { ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) ctx.lineTo(P[i][0], P[i][1]); ctx.closePath(); };
  const line = (ctx, P) => { ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) ctx.lineTo(P[i][0], P[i][1]); ctx.stroke(); };
  const seg2 = (ctx, a, b, p) => { if (p <= 0) return; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(M.lerp(a[0], b[0], p), M.lerp(a[1], b[1], p)); ctx.stroke(); };
  const rnd = (i, s = 1) => { const h = Math.sin(i * 12.9898 + s * 78.233) * 43758.5453; return h - Math.floor(h); };

  // ================================================================ 파라미터 상자 (부피 = 개수) — 본편 g3 의 nxg3_cube 를 그대로 복사
  // (x,y) = 앞면 바닥 가운데. it: side 한 변 · land(cue|초) · fall · drop · n · color 'gold'|'ivory' · ghost · side2 + grow · dim
  D.nxs3_cube = (ctx, it, k, age, info) => {
    const tl = tt(info, it.land, 0), fall = it.fall || 0.5, f = seg(age, tl, tl + fall);
    if (f <= 0) return;
    const t = info ? info.t : age, ghost = !!it.ghost;
    const gr = it.side2 ? E.outBack(seg(age, tt(info, it.grow, 99), tt(info, it.grow, 99) + 0.8)) : 0;
    const s = it.side2 ? M.lerp(it.side, it.side2, gr) : it.side, dx = s * 0.42, dy = -s * 0.3;
    const drop = ghost ? 0 : (1 - f * f) * (it.drop == null ? 380 : it.drop);
    const dim = it.dim != null ? 1 - 0.62 * seg(age, tt(info, it.dim), tt(info, it.dim) + 0.8) : 1;
    const gold = it.color !== 'ivory', rgb = gold ? '232,199,90' : '239,232,216', lit = gold ? '255,226,150' : '243,239,230';
    ctx.save(); ctx.translate(0, -drop); ctx.globalAlpha *= (ghost ? E.outCubic(f) * 0.8 : Math.min(1, f * 3)) * dim;
    const F = [[-s / 2, 0], [s / 2, 0], [s / 2, -s], [-s / 2, -s]];
    const Tp = [[-s / 2, -s], [s / 2, -s], [s / 2 + dx, -s + dy], [-s / 2 + dx, -s + dy]];
    const R = [[s / 2, 0], [s / 2 + dx, dy], [s / 2 + dx, -s + dy], [s / 2, -s]];
    const la = age - (tl + fall);
    if (!ghost) {
      if (la > 0 && la < 1.4) glow(ctx, dx / 2, -s / 2, s * 1.2 + 80, '255,226,160', 0.32 * (1 - la / 1.4));
      ctx.fillStyle = `rgba(${rgb},0.10)`; poly(ctx, F); ctx.fill();
      ctx.fillStyle = `rgba(${rgb},0.17)`; poly(ctx, Tp); ctx.fill();
      ctx.fillStyle = `rgba(${rgb},0.06)`; poly(ctx, R); ctx.fill();
      const n = it.n || Math.max(2, Math.min(12, Math.round(s / 11))), pulse = 0.72 + 0.28 * Math.sin(t * 2.2 + s * 0.1);
      const dt = Math.max(1.6, Math.min(5, (s / n) * 0.18));
      ctx.fillStyle = `rgba(${lit},${0.9 * pulse})`;
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) ctx.fillRect(-s / 2 + ((i + 0.5) / n) * s - dt / 2, -((j + 0.5) / n) * s - dt / 2, dt, dt);
      ctx.fillStyle = `rgba(${lit},${0.5 * pulse})`;
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
        const u = (i + 0.5) / n, w = (j + 0.5) / n;
        ctx.fillRect(-s / 2 + u * s + w * dx - dt / 2, -s + w * dy - dt / 2, dt, dt);
        ctx.fillRect(s / 2 + w * dx - dt / 2, -u * s + w * dy - dt / 2, dt, dt);
      }
    }
    ctx.save(); chalk(ctx, 1, Math.max(2, Math.min(4.5, s / 36)), gold && !ghost ? '240,214,140' : '239,232,216');
    if (ghost) { ctx.setLineDash([10, 9]); ctx.shadowBlur = 0; }
    poly(ctx, F); ctx.stroke(); poly(ctx, Tp); ctx.stroke(); poly(ctx, R); ctx.stroke();
    ctx.restore(); ctx.restore();
    if (!ghost && la > 0 && la < 0.9) {                                             // 놓일 때 분필 가루
      const r = M.rng(7 + Math.round(s)); ctx.save();
      for (let i = 0; i < 22; i++) {
        const sd = r() < 0.5 ? -1 : 1, sp = 40 + r() * (s * 0.7 + 60), x = sd * (s / 2 + la * sp), y = -r() * 14 - la * 34 * r();
        ctx.fillStyle = `rgba(239,232,216,${0.4 * (1 - la / 0.9)})`; ctx.beginPath(); ctx.arc(x, y, 1.5 + r() * 3, 0, TAU); ctx.fill();
      }
      ctx.restore();
    }
  };
  X.SELF.nxs3_cube = 0.01;

  // ================================================================ 분필 책 더미 — 본편 g3 의 nxg3_books 를 그대로 복사
  // (x,y) = 바닥 가운데. it: n 처음 권수 · n2 + grow(cue|초) 늘어남 · bw 폭 · bh 두께 · col 'r,g,b' · dim(cue|초)
  D.nxs3_books = (ctx, it, k, age, info) => {
    const n0 = it.n || 3, n2 = it.n2 || n0, tg = tt(info, it.grow, 99), bw = it.bw || 150, bh = it.bh || 26, r = M.rng(it.seed || 5);
    const dim = it.dim != null ? 1 - 0.6 * seg(age, tt(info, it.dim), tt(info, it.dim) + 0.8) : 1, a0 = Math.min(1, age / 0.5);
    const col = it.col || '239,232,216';
    for (let i = 0; i < n2; i++) {
      const w = bw * (0.86 + r() * 0.22), off = (r() - 0.5) * bw * 0.14, rot = (r() - 0.5) * 0.04;
      const st = i < n0 ? i * 0.06 : tg + (i - n0) * 0.12, f = seg(age, st, st + 0.32); if (f <= 0) continue;
      const y = -(i + 1) * bh, drop = (1 - f * f) * (i < n0 ? 30 : 150);
      ctx.save(); ctx.globalAlpha *= a0 * dim * Math.min(1, f * 2.5); ctx.translate(off, y - drop); ctx.rotate(rot);
      ctx.fillStyle = 'rgba(16,18,22,0.85)'; ctx.fillRect(-w / 2, 0, w, bh - 3);
      chalk(ctx, 1, 2.6, col); ctx.strokeRect(-w / 2, 0, w, bh - 3);
      ctx.lineWidth = 1.4; line(ctx, [[-w / 2 + 12, 4], [-w / 2 + 12, bh - 7]]); line(ctx, [[w / 2 - 8, 6], [w / 2 - 30, 6]]);
      ctx.restore();
    }
  };
  X.SELF.nxs3_books = 0.01;

  // ================================================================ 실험 점들 → 그 사이를 지나는 곧은 선 (스케일링 법칙)
  // (x,y) = 가운데. it: a [x,y] b [x,y] (선 끝, 조각 기준) · n 점 수 · at 점이 찍히기 시작(cue|초) · dur 찍히는 시간 · fit 선이 그어짐(cue|초)
  //       spread 흩어짐(px) · axes 축(가로 계산 · 세로 오답) 그림 · aw ah 축 크기
  D.nxs3_dots = (ctx, it, k, age, info) => {
    const A = it.a || [-380, -220], B = it.b || [380, 220], n = it.n || 48, ta = tt(info, it.at, 0.3), du = it.dur || 1.8, tf = tt(info, it.fit, 99), t = info ? info.t : age;
    const sp = it.spread || 26, a0 = Math.min(1, age / 0.6);
    ctx.save(); ctx.globalAlpha *= a0;
    if (it.axes !== false) {                                                           // 희미한 10배 눈금 축
      const aw = it.aw || 900, ah = it.ah || 560, ox = -aw / 2, oy = ah / 2, p = E.inOutSine(seg(age, 0, 0.9));
      chalk(ctx, 0.55, 2.4); ctx.shadowBlur = 0; seg2(ctx, [ox, oy], [ox, oy - ah], p); seg2(ctx, [ox, oy], [ox + aw, oy], p);
      ctx.lineWidth = 1; ctx.strokeStyle = 'rgba(239,232,216,0.10)';
      for (let i = 1; i < 6; i++) { seg2(ctx, [ox + (aw * i) / 6, oy], [ox + (aw * i) / 6, oy - ah], p); seg2(ctx, [ox, oy - (ah * i) / 5], [ox + aw, oy - (ah * i) / 5], p); }
    }
    for (let i = 0; i < n; i++) {
      const u = (i + rnd(i, 3) * 0.8) / n, ti = ta + du * rnd(i, 7), f = seg(age, ti, ti + 0.25); if (f <= 0) continue;
      const x = M.lerp(A[0], B[0], u) + (rnd(i, 11) - 0.5) * sp * 0.6, y = M.lerp(A[1], B[1], u) + (rnd(i, 13) - 0.5) * sp * 2;
      const fl = Math.exp(-Math.max(0, age - ti) * 4);
      glow(ctx, x, y, 16 + 24 * fl, '127,179,200', 0.35 + 0.5 * fl);
      ctx.fillStyle = `rgba(214,232,240,${0.9 * f})`; ctx.beginPath(); ctx.arc(x, y, 4.2, 0, TAU); ctx.fill();
    }
    const pf = E.inOutSine(seg(age, tf, tf + 1.0));
    if (pf > 0) {
      ctx.save(); ctx.strokeStyle = GOLD; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(255,214,140,0.85)';
      seg2(ctx, A, B, pf); ctx.restore();
      if (pf < 1) glow(ctx, M.lerp(A[0], B[0], pf), M.lerp(A[1], B[1], pf), 40, '255,240,205', 0.9);
    }
    ctx.restore();
  };
  X.SELF.nxs3_dots = 0.01;

  // ================================================================ 청사진 손잡이 셋 (크기 · 글 · 계산): on 마다 하나씩 불이 들어오고, spin 에 셋이 함께 돎 (빛 띠로 이어짐)
  // (x,y) = 가운데 손잡이 중심. it: gap 간격 · r 반지름 · on [cue, cue, cue] · spin(cue|초) · sdur
  D.nxs3_knobs = (ctx, it, k, age, info) => {
    const gap = it.gap || 300, R = it.r || 82, on = it.on || [0.2, 0.5, 0.8], ts = tt(info, it.spin, 99), sd = it.sdur || 1.6, t = info ? info.t : age;
    const spin = E.inOutCubic(seg(age, ts, ts + sd)), turn = spin * Math.PI * 1.4 + (age > ts + sd ? 0.04 * Math.sin(t * 2) : 0);
    const link = seg(age, ts - 0.1, ts + 0.4);
    ctx.save();
    if (link > 0) {                                                                    // 셋을 잇는 금빛 띠
      ctx.strokeStyle = `rgba(232,199,90,${0.6 * link})`; ctx.lineWidth = 4; ctx.setLineDash([12, 10]); ctx.lineDashOffset = -t * 40;
      ctx.beginPath(); ctx.moveTo(-gap, R + 22); ctx.lineTo(gap, R + 22); ctx.stroke(); ctx.setLineDash([]);
    }
    [-1, 0, 1].forEach((sx, i) => {
      const cx = sx * gap, tc = tt(info, on[i], 0.2 + i * 0.3), f = seg(age, tc, tc + 0.5), d = E.inOutSine(seg(age, 0, 0.8));
      ctx.save(); ctx.translate(cx, 0);
      if (f > 0) glow(ctx, 0, 0, R * 2.1, '255,214,140', 0.32 * f);
      ctx.fillStyle = 'rgba(14,22,36,0.9)'; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
      chalk(ctx, d, 4, f > 0 ? '240,214,140' : '170,205,235'); ctx.beginPath(); ctx.arc(0, 0, R, -Math.PI / 2, -Math.PI / 2 + TAU * d); ctx.stroke();
      ctx.shadowBlur = 0;
      for (let q = 0; q < 24; q++) {                                                  // 둘레 눈금: 돌린 만큼 켜짐
        const a = -Math.PI * 0.75 + (q / 23) * Math.PI * 1.5, lit = f > 0 && q / 23 <= 0.18 + 0.8 * spin;
        ctx.strokeStyle = lit ? 'rgba(255,214,140,0.95)' : 'rgba(170,205,235,0.35)'; ctx.lineWidth = lit ? 3 : 2;
        ctx.beginPath(); ctx.moveTo(Math.cos(a) * (R + 10), Math.sin(a) * (R + 10)); ctx.lineTo(Math.cos(a) * (R + 22), Math.sin(a) * (R + 22)); ctx.stroke();
      }
      ctx.rotate(-Math.PI * 0.75 + 0.3 * f + turn);                                     // 손잡이 표시선
      ctx.strokeStyle = f > 0 ? GOLD : 'rgba(170,205,235,0.7)'; ctx.lineWidth = 7; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(0, -R * 0.15); ctx.lineTo(0, -R * 0.8); ctx.stroke();
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxs3_knobs = 0.01;

  // ================================================================ 청사진 그래프: 축(10배 눈금) · 곧은 선 · 오답 공이 선을 따라 굴러 내려감
  // (x,y) = 그래프 가운데. it: w h · a b (선 끝, 조각 기준) · line(cue|초) · ball(cue|초) · roll(cue|초) · rdur
  D.nxs3_law = (ctx, it, k, age, info) => {
    const w = it.w || 860, h = it.h || 480, A = it.a || [-360, -190], B = it.b || [360, 190], t = info ? info.t : age;
    const p = E.inOutSine(seg(age, 0, 0.9)), tl = tt(info, it.line, 0.6), pl = E.inOutSine(seg(age, tl, tl + 0.9));
    const tb = tt(info, it.ball, 99), fb = seg(age, tb, tb + 0.4), tr = tt(info, it.roll, 99), pr = E.inOutCubic(seg(age, tr, tr + (it.rdur || 1.4)));
    ctx.save();
    const ox = -w / 2, oy = h / 2;
    chalk(ctx, 1, 3, '170,205,235'); seg2(ctx, [ox, oy], [ox, oy - h], p); seg2(ctx, [ox, oy], [ox + w, oy], p);
    ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(170,205,235,0.18)'; ctx.lineWidth = 1.2;
    for (let i = 1; i <= 6; i++) { seg2(ctx, [ox + (w * i) / 6, oy], [ox + (w * i) / 6, oy - h], p); }
    for (let i = 1; i <= 4; i++) { seg2(ctx, [ox, oy - (h * i) / 4], [ox + w, oy - (h * i) / 4], p); }
    ctx.strokeStyle = 'rgba(170,205,235,0.7)'; ctx.lineWidth = 2;
    for (let i = 0; i <= 6; i++) { const x = ox + (w * i) / 6; if (i / 6 <= p) { ctx.beginPath(); ctx.moveTo(x, oy); ctx.lineTo(x, oy + 12); ctx.stroke(); } }
    if (it.pre) {                                                                       // 앞 장면에서 그은 선이 흐리게 남아 있음 (pre = 밝기)
      ctx.save(); ctx.strokeStyle = `rgba(232,199,90,${it.pre * p * (1 - pl)})`; ctx.lineWidth = 4; ctx.setLineDash([10, 10]); seg2(ctx, A, B, 1); ctx.restore();
    }
    if (pl > 0) {
      ctx.save(); ctx.strokeStyle = GOLD; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(255,214,140,0.85)'; seg2(ctx, A, B, pl); ctx.restore();
    }
    if (fb > 0) {                                                                      // 오답 공 (붉은 빛) — roll 에 선을 따라 굴러 내려가며 작아짐
      const x = M.lerp(A[0], B[0], pr), y = M.lerp(A[1], B[1], pr) - 22, r = 20 * (1 - 0.45 * pr);
      if (pr > 0) for (let q = 1; q <= 8; q++) { const u = Math.max(0, pr - q * 0.03); glow(ctx, M.lerp(A[0], B[0], u), M.lerp(A[1], B[1], u) - 22, r * 1.4, '208,101,91', 0.18 * (1 - q / 9) * fb); }
      glow(ctx, x, y, r * 3, '208,101,91', 0.5 * fb);
      ctx.fillStyle = `rgba(240,150,135,${fb})`; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
      ctx.strokeStyle = 'rgba(255,230,220,0.9)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.nxs3_law = 0.01;

  // ================================================================ 미리 맞힘: 작은 모델 점들(왼쪽 위) → 그 점들로 그은 선을 안개 속으로 점선으로 이어 과녁을 찍음 → hit 에 GPT-4 별이 과녁에 내려앉음
  // (x,y) = 가운데. it: a b (선 끝, 조각 기준) · cut 잰 구간 비율(0~1) · ring(cue|초) 과녁 · small(cue|초) 작은 점들 · ext(cue|초) 점선 · hit(cue|초)
  D.nxs3_pred = (ctx, it, k, age, info) => {
    const A = it.a || [-380, -260], B = it.b || [330, 250], cut = it.cut || 0.36, t = info ? info.t : age;
    const tr = tt(info, it.ring, 0.3), ts = tt(info, it.small, 1.0), te = tt(info, it.ext, 2.0), th = tt(info, it.hit, 3.0);
    const C = [M.lerp(A[0], B[0], cut), M.lerp(A[1], B[1], cut)];
    ctx.save();
    if (it.aw) {                                                                        // 희미한 10배 눈금 판 (앞 장면의 그래프)
      const aw = it.aw, ah = it.ah || 600, ox = -aw / 2, oy = ah / 2, p = E.inOutSine(seg(age, 0, 0.8));
      ctx.save(); chalk(ctx, 0.6 * p, 2.4); ctx.shadowBlur = 0; line(ctx, [[ox, oy - ah], [ox, oy], [ox + aw, oy]]);
      ctx.lineWidth = 1; ctx.strokeStyle = `rgba(239,232,216,${0.10 * p})`;
      for (let i = 1; i < 7; i++) line(ctx, [[ox + (aw * i) / 7, oy], [ox + (aw * i) / 7, oy - ah]]);
      for (let i = 1; i < 5; i++) line(ctx, [[ox, oy - (ah * i) / 5], [ox + aw, oy - (ah * i) / 5]]);
      ctx.restore();
    }
    // 안개 (재지 않은 큰 계산 쪽) — 천천히 흐름
    for (let i = 0; i < 9; i++) {
      const u = 0.45 + 0.5 * rnd(i, 5), x = M.lerp(A[0], B[0], u) + Math.sin(t * 0.3 + i) * 30, y = M.lerp(A[1], B[1], u) + (rnd(i, 9) - 0.5) * 220;
      glow(ctx, x, y, 140 + 60 * rnd(i, 2), '200,205,215', 0.10 * Math.min(1, age / 1.0));
    }
    const fr = seg(age, tr, tr + 0.6);                                                  // 과녁 (GPT-4 자리, 아직 비어 있음)
    if (fr > 0) {
      ctx.save(); ctx.globalAlpha *= fr; ctx.setLineDash([8, 8]); ctx.strokeStyle = 'rgba(239,232,216,0.75)'; ctx.lineWidth = 2.5;
      [56, 34].forEach((r) => { ctx.beginPath(); ctx.arc(B[0], B[1], r, 0, TAU); ctx.stroke(); }); ctx.setLineDash([]);
      ctx.beginPath(); ctx.moveTo(B[0] - 72, B[1]); ctx.lineTo(B[0] - 44, B[1]); ctx.moveTo(B[0] + 44, B[1]); ctx.lineTo(B[0] + 72, B[1]);
      ctx.moveTo(B[0], B[1] - 72); ctx.lineTo(B[0], B[1] - 44); ctx.moveTo(B[0], B[1] + 44); ctx.lineTo(B[0], B[1] + 72); ctx.stroke();
      ctx.restore();
    }
    const nS = it.n || 7;                                                               // 작은 모델 점들 (계산 1/1,000 쪽)
    for (let i = 0; i < nS; i++) {
      const ti = ts + i * 0.12, f = seg(age, ti, ti + 0.25); if (f <= 0) continue;
      const u = (i + 0.5) / nS * cut, x = M.lerp(A[0], B[0], u), y = M.lerp(A[1], B[1], u) + (rnd(i, 4) - 0.5) * 18, fl = Math.exp(-Math.max(0, age - ti) * 4);
      glow(ctx, x, y, 14 + 20 * fl, '127,179,200', 0.4 + 0.5 * fl); ctx.fillStyle = `rgba(214,232,240,${f})`; ctx.beginPath(); ctx.arc(x, y, 5, 0, TAU); ctx.fill();
    }
    const fs = E.inOutSine(seg(age, ts + 0.6, ts + 1.2));                               // 점들로 그은 선 (잰 구간, 실선)
    if (fs > 0) { ctx.save(); ctx.strokeStyle = GOLD; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(255,214,140,0.8)'; seg2(ctx, A, C, fs); ctx.restore(); }
    const fe = E.inOutSine(seg(age, te, te + 1.1));                                     // 안개 속으로 이어 그은 점선 (예측)
    if (fe > 0) {
      ctx.save(); ctx.strokeStyle = 'rgba(232,199,90,0.85)'; ctx.lineWidth = 4; ctx.setLineDash([14, 12]); ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(255,214,140,0.7)';
      seg2(ctx, C, B, fe); ctx.restore();
      if (fe < 1) glow(ctx, M.lerp(C[0], B[0], fe), M.lerp(C[1], B[1], fe), 36, '255,240,205', 0.9);
    }
    const fh = seg(age, th - 0.5, th);                                                  // GPT-4 별: 위에서 떨어져 과녁에 꽂힘
    if (fh > 0) {
      const e = E.inCubic(fh), x = B[0], y = B[1] - (1 - e) * 360, after = age - th, fl = after > 0 ? Math.exp(-after * 2.4) : 0;
      if (after > 0) { glow(ctx, x, y, 170 * (1 + fl), '255,226,160', 0.35 + 0.5 * fl); ctx.strokeStyle = `rgba(255,226,160,${0.8 * fl})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(x, y, 60 + 140 * (1 - fl), 0, TAU); ctx.stroke(); }
      ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.6); ctx.fillStyle = '#fff4d6'; ctx.shadowBlur = 24; ctx.shadowColor = 'rgba(255,220,150,0.95)';
      ctx.beginPath(); for (let q = 0; q < 10; q++) { const r = q % 2 ? 11 : 28, a = (q / 10) * TAU - Math.PI / 2; q ? ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r) : ctx.moveTo(Math.cos(a) * r, Math.sin(a) * r); } ctx.closePath(); ctx.fill();
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxs3_pred = 0.01;

  // ================================================================ 원근 밤 들판 (세로용: 바닥 bot 을 패널 아래까지) — 쇼츠 1 의 nxs1_ground 와 같음
  // it: hy 지평선 y · vx 소실점 x · bot 바닥 y (모두 화면 절대) · speed · a · fin
  D.nxs3_ground = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, a = (it.a == null ? 1 : it.a) * Math.min(1, age / (it.fin || 1.2));
    const ox = it.x || 0, oy = it.y || 0, hy = (it.hy == null ? 1000 : it.hy) - oy, vx = (it.vx == null ? 540 : it.vx) - ox, bot = (it.bot == null ? 1400 : it.bot) - oy;
    const W2 = 1600, col = it.color || '214,205,186';
    ctx.save(); ctx.globalAlpha *= a; ctx.lineWidth = 1.2;
    const g = ctx.createLinearGradient(0, hy - 160, 0, hy + 30);
    g.addColorStop(0, 'rgba(255,214,150,0)'); g.addColorStop(1, 'rgba(255,214,150,0.08)');
    ctx.fillStyle = g; ctx.fillRect(vx - W2, hy - 160, W2 * 2, 190);
    for (let i = -12; i <= 12; i++) {
      const xb = vx + i * 120; ctx.strokeStyle = `rgba(${col},${0.10 + 0.06 * (1 - Math.abs(i) / 12)})`;
      ctx.beginPath(); ctx.moveTo(vx + (xb - vx) * 0.02, hy); ctx.lineTo(xb + (xb - vx) * 1.6, bot); ctx.stroke();
    }
    const sp = it.speed == null ? 0.06 : it.speed;
    for (let j = 0; j < 12; j++) {
      const u = ((j / 12 + t * sp) % 1), d = Math.pow(u, 2.4), y = hy + d * (bot - hy);
      ctx.strokeStyle = `rgba(${col},${0.04 + 0.18 * d})`; ctx.beginPath(); ctx.moveTo(vx - W2, y); ctx.lineTo(vx + W2, y); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.nxs3_ground = 0.01;
})();
