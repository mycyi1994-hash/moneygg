// scenes/paper_noir.js — 어둡고 신비로운 판(look='noir')용 조각 (2026-11-10 사용자: '세 가지를 섞어서')
//   우주·추상(개념·오프닝): nx_space 깊은 우주(별 세 겹·성운) · nx_net 빛나는 신경망(빛 알갱이가 선을 타고 흐름) ·
//                          nx_flow 빛 알갱이 흐름(점 → 점) · nx_orb 빛나는 핵(고리·빛살)
//   실사(핵심 사건): nx_cine 영화처럼 눌러진 색·가장자리가 어둠으로 녹는 사진/영상 + 천천히 다가감 + 빛 번짐
//   선 그림(설명): nx_draw 분필빛 선 그림이 획처럼 그려짐 (아이콘은 왼→오 드러남, pts 는 길이 따라 그려짐)
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8';

  // ---------------------------------------------------------------- 깊은 우주
  const starCache = {};
  function stars(seed, n, w, h) {
    const key = `${seed}:${n}:${w}:${h}`;
    if (starCache[key]) return starCache[key];
    const r = M.rng(seed), out = [];
    for (let i = 0; i < n; i++) out.push({ x: r() * w, y: r() * h, z: r(), s: 0.6 + r() * 1.8, ph: r() * TAU, tw: 0.6 + r() * 2.2, c: r() });
    return (starCache[key] = out);
  }
  function nebula(seed, w, h, tint) {
    return M.cached(`nx-neb-${seed}-${tint}`, w, h, (c) => {
      const r = M.rng(seed), cols = tint === 'warm' ? [[120, 70, 40], [160, 90, 50], [60, 40, 70]] : [[40, 70, 120], [70, 50, 120], [30, 90, 110]];
      for (let i = 0; i < 18; i++) {
        const [cr, cg, cb] = cols[i % cols.length], x = r() * w, y = r() * h, rad = 180 + r() * 520;
        const g = c.createRadialGradient(x, y, 0, x, y, rad);
        g.addColorStop(0, `rgba(${cr},${cg},${cb},${0.10 + r() * 0.10})`); g.addColorStop(1, `rgba(${cr},${cg},${cb},0)`);
        c.fillStyle = g; c.fillRect(0, 0, w, h);
      }
    });
  }
  // it: w h (기본 화면 전체) · n 별 수 · drift 흐름 속도(px/초) · neb 성운 true|'warm' · a 전체 밝기
  D.nx_space = (ctx, it, k, age, info) => {
    const w = it.w || 2200, h = it.h || 1200, t = info ? info.t : age, a = (it.a == null ? 1 : it.a) * Math.min(1, age / (it.fin || 1.2));
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(-w / 2, -h / 2);
    if (it.neb !== false) {
      const nb = nebula(it.seed || 7, w, h, it.neb === 'warm' ? 'warm' : 'cool'), dx = (t * 4) % w;
      ctx.globalAlpha *= 0.9; ctx.drawImage(nb, -dx, 0); ctx.drawImage(nb, w - dx, 0); ctx.globalAlpha /= 0.9;
    }
    stars(it.seed || 7, it.n || 420, w, h).forEach((s) => {
      const par = 0.3 + s.z * 0.7, x = ((s.x - t * (it.drift || 6) * par) % w + w) % w, y = s.y;
      const tw = 0.45 + 0.55 * (0.5 + 0.5 * Math.sin(t * s.tw + s.ph));
      ctx.fillStyle = s.c < 0.15 ? `rgba(200,220,255,${0.75 * tw})` : s.c < 0.25 ? `rgba(255,225,190,${0.7 * tw})` : `rgba(240,240,235,${0.6 * tw * par})`;
      const sz = s.s * (0.5 + par * 0.7);
      ctx.fillRect(x - sz / 2, y - sz / 2, sz, sz);
      if (s.s > 2.1) { ctx.globalAlpha *= 0.25 * tw; ctx.beginPath(); ctx.arc(x, y, sz * 3, 0, TAU); ctx.fill(); ctx.globalAlpha /= 0.25 * tw || 1; }
    });
    ctx.restore();
  };
  X.SELF.nx_space = 0.01;

  // ---------------------------------------------------------------- 빛나는 신경망
  // it: w h · layers [3,5,5,2] · color · grow 자라는 시간(초) · pulse 빛 알갱이 속도 · seed
  D.nx_net = (ctx, it, k, age, info) => {
    const w = it.w || 900, h = it.h || 460, L = it.layers || [3, 5, 6, 5, 2], col = it.color || TEAL, t = info ? info.t : age;
    const grow = seg(age, 0, it.grow || 1.6), r = M.rng(it.seed || 3);
    const nodes = L.map((n, i) => Array.from({ length: n }, (_, j) => [-w / 2 + (w * i) / (L.length - 1), -h / 2 + (h * (j + 0.5)) / n + (r() - 0.5) * 18]));
    ctx.save(); ctx.lineCap = 'round';
    for (let i = 0; i < L.length - 1; i++) {
      const gi = seg(grow, i / (L.length - 1), (i + 1) / (L.length - 1));
      if (gi <= 0) break;
      nodes[i].forEach((p, a) => nodes[i + 1].forEach((q, b) => {
        ctx.strokeStyle = col; ctx.globalAlpha = 0.16 * gi; ctx.lineWidth = 1.4;
        ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(M.lerp(p[0], q[0], gi), M.lerp(p[1], q[1], gi)); ctx.stroke();
        const ph = ((t * (it.pulse || 0.45) + (a * 7 + b * 3 + i * 11) * 0.137) % 1);   // 선을 타고 흐르는 빛 알갱이
        if (gi >= 1 && (a + b + i) % 2 === 0) {
          const x = M.lerp(p[0], q[0], ph), y = M.lerp(p[1], q[1], ph);
          ctx.globalAlpha = 0.85 * Math.sin(ph * Math.PI); ctx.fillStyle = IVORY; ctx.beginPath(); ctx.arc(x, y, 2.6, 0, TAU); ctx.fill();
        }
      }));
    }
    nodes.forEach((col2, i) => col2.forEach((p) => {
      const gi = seg(grow, i / L.length - 0.05, i / L.length + 0.2);
      if (gi <= 0) return;
      const pul = 0.6 + 0.4 * Math.sin(t * 1.3 + p[0] * 0.01 + p[1] * 0.02);
      const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], 22);
      g.addColorStop(0, `rgba(239,232,216,${0.55 * gi * pul})`); g.addColorStop(1, 'rgba(239,232,216,0)');
      ctx.globalAlpha = 1; ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], 22, 0, TAU); ctx.fill();
      ctx.fillStyle = IVORY; ctx.globalAlpha = gi; ctx.beginPath(); ctx.arc(p[0], p[1], 5, 0, TAU); ctx.fill();
    }));
    ctx.restore();
  };
  X.SELF.nx_net = 0.01;

  // ---------------------------------------------------------------- 빛 알갱이 흐름 (from → to, 살짝 휨)
  // it: to [x, y] (좌표는 item x,y 기준 절대 좌표) · n 알갱이 수 · speed · color · bend · w 퍼짐
  D.nx_flow = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, x0 = 0, y0 = 0, x1 = (it.to[0] - (it.x || 0)), y1 = (it.to[1] - (it.y || 0));
    const mx = (x0 + x1) / 2 - (y1 - y0) * (it.bend || 0.2), my = (y0 + y1) / 2 + (x1 - x0) * (it.bend || 0.2);
    const n = it.n || 46, sp = it.speed || 0.35, a = Math.min(1, age / 0.8), r = M.rng(it.seed || 9), spread = it.w || 14;
    ctx.save();
    for (let i = 0; i < n; i++) {
      const off = r(), jit = (r() - 0.5) * spread, sz = 1.2 + r() * 2.4;
      const u = ((t * sp + off) % 1), v = 1 - u;
      const x = v * v * x0 + 2 * v * u * mx + u * u * x1, y = v * v * y0 + 2 * v * u * my + u * u * y1 + jit;
      ctx.globalAlpha = a * Math.sin(u * Math.PI) * 0.9; ctx.fillStyle = it.color || GOLD;
      ctx.beginPath(); ctx.arc(x, y, sz, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nx_flow = 0.01;

  // ---------------------------------------------------------------- 빛나는 핵 (고리·빛살)
  D.nx_orb = (ctx, it, k, age, info) => {
    const R = it.r || 120, t = info ? info.t : age, a = Math.min(1, age / (it.fin || 1.4)), col = it.color || GOLD;
    ctx.save(); ctx.globalAlpha *= a;
    const g = ctx.createRadialGradient(0, 0, 0, 0, 0, R * 2.6);
    g.addColorStop(0, 'rgba(255,236,190,0.55)'); g.addColorStop(0.25, 'rgba(232,199,90,0.18)'); g.addColorStop(1, 'rgba(232,199,90,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, R * 2.6, 0, TAU); ctx.fill();
    for (let i = 0; i < 3; i++) {                                // 천천히 도는 고리 셋
      ctx.save(); ctx.rotate(t * (0.12 + i * 0.07) * (i % 2 ? -1 : 1)); ctx.scale(1, 0.32 + i * 0.12);
      ctx.strokeStyle = col; ctx.globalAlpha = 0.35; ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.arc(0, 0, R * (1.15 + i * 0.28), 0, TAU); ctx.stroke(); ctx.restore();
    }
    ctx.fillStyle = 'rgba(255,244,214,0.9)'; ctx.beginPath(); ctx.arc(0, 0, R * 0.22, 0, TAU); ctx.fill();
    ctx.restore();
  };
  X.SELF.nx_orb = 0.01;

  // ---------------------------------------------------------------- 영화 같은 실사 (사진 img 또는 영상 clip)
  // it: w h · zoom [시작, 끝] · fx fy · feather 가장자리 녹는 폭(0~0.5) · leak 빛 번짐 · grade 색 (기본 눌러진 영화 색)
  D.nx_cine = (ctx, it, k, age, info) => {
    const w = it.w || 1400, h = it.h || 780, kb = M.ease.inOutSine(seg(age, 0, it.kb || 9));
    const zz = it.zoom || [1.0, 1.08], z = M.lerp(zz[0], zz[1], kb), fi = it.fin == null ? 1.0 : it.fin, a = fi <= 0.06 ? 1 : Math.min(1, age / fi);   // fin 0.06 이하 = 앞 장면에서 이어지는 컷: 첫 프레임부터 다 보임 (첫 프레임이 까맣게 튀던 것, 2026-11-11)
    ctx.save(); ctx.globalAlpha *= a;
    ctx.filter = it.grade || 'saturate(0.65) brightness(0.88) contrast(1.12)';
    ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    if (it.clip) D.footage(ctx, { ...it, frame: 'none', w, h, zoom: z, tint: 0, clean: true }, k, age, info);
    else { const img = X.imgs[it.img]; if (img) X.drawImg(ctx, img, w, h, { zoom: z, fx: it.fx, fy: it.fy }); }
    ctx.filter = 'none';
    const fe = it.feather == null ? 0.22 : it.feather, bd = '14,15,18';   // 가장자리가 판의 어둠으로 녹아듦
    [[[-w / 2, 0, -w / 2 + w * fe, 0], [-w / 2, -h / 2, w * fe, h]], [[w / 2, 0, w / 2 - w * fe, 0], [w / 2 - w * fe, -h / 2, w * fe, h]],
     [[0, -h / 2, 0, -h / 2 + h * fe], [-w / 2, -h / 2, w, h * fe]], [[0, h / 2, 0, h / 2 - h * fe], [-w / 2, h / 2 - h * fe, w, h * fe]]].forEach(([g4, rc]) => {
      const g = ctx.createLinearGradient(...g4); g.addColorStop(0, `rgba(${bd},1)`); g.addColorStop(1, `rgba(${bd},0)`);
      ctx.fillStyle = g; ctx.fillRect(...rc);
    });
    if (it.letterbox) { const bar = (h - w / 2.39) / 2; if (bar > 0) { ctx.fillStyle = '#050506'; ctx.fillRect(-w / 2, -h / 2, w, bar); ctx.fillRect(-w / 2, h / 2 - bar, w, bar); } }   // 영화 화면비 띠
    if (it.leak !== false) {                                         // 따뜻한 빛 번짐이 천천히 지나감
      const t = info ? info.t : age, lx = -w / 2 + ((t * 40 + (it.seed || 0) * 300) % (w * 1.6)) - w * 0.3;
      const g = ctx.createRadialGradient(lx, -h * 0.3, 0, lx, -h * 0.3, w * 0.45);
      g.addColorStop(0, 'rgba(255,190,120,0.10)'); g.addColorStop(1, 'rgba(255,190,120,0)');
      ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    }
    ctx.restore();
  };
  X.SELF.nx_cine = 0.01;

  // ---------------------------------------------------------------- 분필빛 선 그림이 그려짐
  // it: icon 이름(+ s) 이면 왼→오로 드러남 · pts [[x,y]…] 또는 paths [[…],[…]] 면 길이 따라 그려짐 · draw 그리는 시간(초) · color · width
  D.nx_draw = (ctx, it, k, age, info) => {
    const p = M.ease.inOutSine(seg(age, 0, it.draw || 1.4)), col = it.color || IVORY;
    if (it.glow != null) {                                          // 그려진 뒤 불이 켜짐 (전구 등): 따뜻한 빛이 번짐
      const tg = typeof it.glow === 'string' && info && info.at ? info.at(it.glow) : it.glow, gl = seg(age, tg, tg + 0.7);
      if (gl > 0) { const t = info ? info.t : age, R = (it.glowR || 120) * (0.94 + 0.06 * Math.sin(t * 3)), gy = it.glowY || 0, gx = it.glowX || 0;
        const g = ctx.createRadialGradient(gx, gy, 0, gx, gy, R); g.addColorStop(0, `rgba(255,236,180,${0.85 * gl})`); g.addColorStop(0.35, `rgba(232,199,90,${0.35 * gl})`); g.addColorStop(1, 'rgba(232,199,90,0)');
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(gx, gy, R, 0, TAU); ctx.fill(); }
    }
    if (it.chalk) { chalkDraw(ctx, it, p, col, info ? info.t : age); return; }   // 손그림 판 (2026-11-13 경제 롱폼): 분필 끝 불빛·손떨림·분필 결
    ctx.save(); ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(240,226,196,0.35)';
    if (it.icon) {
      const S = 240;                                               // 크기는 엔진(drawItem)이 it.s / it.sc 로 한 번만 키움
      ctx.beginPath(); ctx.rect(-S, -S, S * 2 * p, S * 2); ctx.clip();
      X.I[it.icon](ctx, 0, 0, 1, { color: col, fill: 'rgba(0,0,0,0)', width: it.width || 4 });
    } else {
      const paths = it.paths || [it.pts || []];
      const lens = paths.map((ps) => ps.reduce((acc, q, i) => acc + (i ? Math.hypot(q[0] - ps[i - 1][0], q[1] - ps[i - 1][1]) : 0), 0));
      let budget = p * lens.reduce((a, b) => a + b, 0);
      ctx.strokeStyle = col; ctx.lineWidth = it.width || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      paths.forEach((ps) => {
        if (budget <= 0 || ps.length < 2) return;
        ctx.beginPath(); ctx.moveTo(ps[0][0] - (it.x || 0), ps[0][1] - (it.y || 0));
        for (let i = 1; i < ps.length && budget > 0; i++) {
          const [ax, ay] = ps[i - 1], [bx, by] = ps[i], l = Math.hypot(bx - ax, by - ay), u = Math.min(1, budget / l);
          ctx.lineTo(M.lerp(ax, bx, u) - (it.x || 0), M.lerp(ay, by, u) - (it.y || 0)); budget -= l;
        }
        ctx.stroke();
      });
    }
    ctx.restore();
  };
  X.SELF.nx_draw = 0.01;

  // ---------------------------------------------------------------- 손그림 판 (it.chalk): 선이 '손으로 그려지는' 느낌
  // 1) 손떨림: 긴 선을 18px 마디로 나눠 수직으로 아주 살짝 흔듦(결정적) — 자로 그은 듯한 직선을 없앰
  // 2) 분필 결: 굵은 선 위에 가는 점선을 한 번 더(빈틈 사이로 바탕이 비침) + 옅은 번짐
  // 3) 분필 끝: 그리는 동안 선 머리에 따뜻한 불빛 + 떨어지는 분필 가루 몇 알
  // 4) 쌓아 그리기: paths 를 한 획씩 차례로 (stagger 0~1: 0 이면 모든 획이 함께, 1 이면 한 획이 끝나야 다음 획 — 기본 1)
  // it: wob 떨림(px, 기본 1.4) · width · color · tip false 면 끝 불빛 없음 · fill [[r,g,b,a]] 다 그려진 뒤 안쪽을 옅게 칠할 닫힌 획 번호
  const chalkCache = {};
  function wobbly(ps, seed, wob) {
    const key = `${seed}:${wob}:${ps.length}:${ps[0][0]},${ps[0][1]}:${ps[ps.length - 1][0]},${ps[ps.length - 1][1]}`;
    if (chalkCache[key]) return chalkCache[key];
    const r = M.rng(seed), out = [ps[0].slice()];
    let ph = r() * TAU;
    for (let i = 1; i < ps.length; i++) {
      const [ax, ay] = ps[i - 1], [bx, by] = ps[i], l = Math.hypot(bx - ax, by - ay), n = Math.max(1, Math.round(l / 18));
      const nx = l ? -(by - ay) / l : 0, ny = l ? (bx - ax) / l : 0;
      for (let j = 1; j <= n; j++) {
        const u = j / n, end = j === n;
        ph += 0.55 + r() * 0.5;
        const d = end ? 0 : wob * (Math.sin(ph) * 0.7 + (r() - 0.5) * 0.6);
        out.push([M.lerp(ax, bx, u) + nx * d, M.lerp(ay, by, u) + ny * d]);
      }
    }
    return (chalkCache[key] = out);
  }
  function chalkDraw(ctx, it, p, col, t) {
    const pen = !!(X.L && X.L.mint);                              // 지폐 판: 분필 대신 만년필 — 잉크 선(번짐 살짝) · 펜촉 · 닫힌 획 안은 판화 빗금
    const ox = it.x || 0, oy = it.y || 0, wob = it.wob == null ? (pen ? 0.9 : 1.4) : it.wob, W = (it.width || 4.2) * (pen ? 1.15 : 1);   // 지폐 판: 폰에서도 보이게 펜 선을 조금 굵게
    ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    let head = null, dir = 0;
    if (it.icon) {                                                 // 아이콘: 들쭉날쭉한 경계로 왼→오 드러남 + 경계를 오르내리는 분필 끝
      const S = 240, ex = -S + S * 2 * p;
      ctx.save(); ctx.beginPath(); ctx.moveTo(-S, -S);
      for (let y = -S; y <= S; y += 16) ctx.lineTo(ex + Math.sin(y * 0.09 + p * 9) * 10, y);
      ctx.lineTo(-S, S); ctx.closePath(); ctx.clip();
      if (!pen) { ctx.shadowBlur = 9; ctx.shadowColor = 'rgba(240,226,196,0.32)'; }
      X.I[it.icon](ctx, 0, 0, 1, { color: col, fill: 'rgba(0,0,0,0)', width: W });
      ctx.restore();
      if (M.RECA && ctx.globalAlpha > 0.3 && p > 0) { const m = ctx.getTransform(), r = it.ir || 60; M.RECA.push({ k: 'i', b: [m.e - r * m.a, m.f - r * m.d, m.e + r * m.a, m.f + r * m.d].map(Math.round) }); }
      if (p > 0 && p < 1) { head = [ex, Math.sin(t * 9) * (it.th || 80)]; dir = Math.cos(t * 9) > 0 ? 1.2 : -1.2; }
    } else {
      const raw = it.paths || [it.pts || []], seed = (it.seed || 0) + Math.round(raw[0] && raw[0][0] ? raw[0][0][0] * 7 + raw[0][0][1] : 3);
      const paths = raw.filter((ps) => ps.length > 1).map((ps, i) => wobbly(ps, seed + i * 13, wob));
      const lens = paths.map((ps) => ps.reduce((acc, q, i) => acc + (i ? Math.hypot(q[0] - ps[i - 1][0], q[1] - ps[i - 1][1]) : 0), 0));
      const tot = lens.reduce((a, b) => a + b, 0) || 1, stag = it.stagger == null ? 1 : it.stagger;
      let acc = 0;
      const strokes = [];
      paths.forEach((ps, i) => {                                    // 획마다 그려진 비율 (stagger 1 = 차례로, 0 = 함께)
        const a0 = (acc / tot) * stag, a1 = a0 + (lens[i] / tot) * stag + (1 - stag);
        acc += lens[i];
        const q = Math.max(0, Math.min(1, (p - a0) / Math.max(1e-6, a1 - a0)));
        if (q <= 0) return;
        let budget = q * lens[i];
        const pts = [ps[0]];
        for (let j = 1; j < ps.length && budget > 0; j++) {
          const [ax, ay] = ps[j - 1], [bx, by] = ps[j], l = Math.hypot(bx - ax, by - ay) || 1e-6, u = Math.min(1, budget / l);
          pts.push([M.lerp(ax, bx, u), M.lerp(ay, by, u)]); budget -= l;
        }
        strokes.push({ pts, done: q >= 1, i });
        if (q < 1) { head = pts[pts.length - 1]; const pv = pts[Math.max(0, pts.length - 3)]; dir = Math.atan2(head[1] - pv[1], head[0] - pv[0]); }
      });
      if (it.fill && p >= 1) {                                       // 다 그려진 닫힌 획 안을 옅게 (지폐 판: 판화 빗금)
        it.fill.forEach(([i, rgba]) => { const s = strokes.find((z) => z.i === i); if (!s) return;
          ctx.save(); ctx.beginPath(); s.pts.forEach((q, j) => (j ? ctx.lineTo(q[0] - ox, q[1] - oy) : ctx.moveTo(q[0] - ox, q[1] - oy))); ctx.closePath();
          if (pen) { ctx.clip(); const xs = s.pts.map((q) => q[0] - ox), ys = s.pts.map((q) => q[1] - oy), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
            ctx.strokeStyle = rgba; ctx.lineWidth = 1.6; ctx.globalAlpha = 1;
            for (let d = x0 - (y1 - y0); d < x1; d += 9) { ctx.beginPath(); ctx.moveTo(d, y1); ctx.lineTo(d + (y1 - y0), y0); ctx.stroke(); } }
          else { ctx.fillStyle = rgba; ctx.fill(); }
          ctx.restore(); });
      }
      const path = (s) => { ctx.beginPath(); s.pts.forEach((q, j) => (j ? ctx.lineTo(q[0] - ox, q[1] - oy) : ctx.moveTo(q[0] - ox, q[1] - oy))); };
      if (M.RECA && ctx.globalAlpha > 0.3 && !it.xov) {              // 겹침 검사: 그어진 획 (패널 좌표) — xov = 일부러 글자를 긋는 줄(취소선)
        const m = ctx.getTransform();
        strokes.forEach((s) => M.RECA.push({ k: 'p', p: s.pts.map((q) => { const px = q[0] - ox, py = q[1] - oy; return [Math.round(m.a * px + m.c * py + m.e), Math.round(m.b * px + m.d * py + m.f)]; }) }));
      }
      ctx.strokeStyle = col;
      strokes.forEach((s) => {
        if (pen) {                                                   // 만년필: 옅은 잉크 번짐 → 선 → 가운데 진한 심
          ctx.globalAlpha = 0.12; ctx.lineWidth = W * 2.0; path(s); ctx.stroke();
          ctx.globalAlpha = 0.95; ctx.lineWidth = W; path(s); ctx.stroke();
          return;
        }                                                            // 분필: 옅은 번짐 → 굵은 선 → 가는 점선(분필 결)
        ctx.globalAlpha = 0.16; ctx.lineWidth = W * 2.6; path(s); ctx.stroke();
        ctx.globalAlpha = 0.92; ctx.lineWidth = W; path(s); ctx.stroke();
        ctx.globalAlpha = 0.55; ctx.lineWidth = Math.max(1, W * 0.35); ctx.strokeStyle = 'rgba(14,15,18,1)';
        ctx.setLineDash([1.5, 7 + (s.i % 3) * 2]); ctx.lineDashOffset = s.i * 3; path(s); ctx.stroke(); ctx.setLineDash([]); ctx.strokeStyle = col;
      });
      if (head) head = [head[0] - ox, head[1] - oy];
    }
    if (head && it.tip !== false && pen) {                          // 지폐 판: 만년필 펜촉 (선이 가는 쪽을 향해 기울어짐) + 작은 잉크 방울
      const [hx, hy] = head;
      ctx.globalAlpha = 1; ctx.save(); ctx.translate(hx, hy); ctx.rotate(dir + Math.PI * 0.82);
      ctx.fillStyle = '#2a2622'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(9, 16, 7, 38); ctx.lineTo(-7, 38); ctx.quadraticCurveTo(-9, 16, 0, 0); ctx.fill();
      ctx.fillStyle = '#b59a5a'; ctx.beginPath(); ctx.moveTo(0, 2); ctx.quadraticCurveTo(6, 15, 5, 30); ctx.lineTo(-5, 30); ctx.quadraticCurveTo(-6, 15, 0, 2); ctx.fill();
      ctx.strokeStyle = '#2a2622'; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(0, 4); ctx.lineTo(0, 20); ctx.stroke();
      ctx.fillStyle = '#2a2622'; ctx.beginPath(); ctx.arc(0, 21, 2.2, 0, TAU); ctx.fill();
      ctx.fillStyle = '#1f2a26'; ctx.fillRect(-9, 38, 18, 26);
      ctx.restore();
      ctx.restore(); return;
    }
    if (head && it.tip !== false) {                                 // 분필 끝 불빛 + 가루
      const [hx, hy] = head, fl = 0.85 + 0.15 * Math.sin(t * 23);
      const g = ctx.createRadialGradient(hx, hy, 0, hx, hy, 26);
      g.addColorStop(0, `rgba(255,246,222,${0.85 * fl})`); g.addColorStop(0.35, `rgba(255,214,150,${0.32 * fl})`); g.addColorStop(1, 'rgba(255,214,150,0)');
      ctx.globalAlpha = 1; ctx.fillStyle = g; ctx.beginPath(); ctx.arc(hx, hy, 26, 0, TAU); ctx.fill();
      ctx.fillStyle = '#fffaf0'; ctx.beginPath(); ctx.arc(hx, hy, 3.2, 0, TAU); ctx.fill();
      const r = M.rng(Math.floor(t * 12) + 5);
      for (let j = 0; j < 5; j++) {
        const ph = ((t * 2.2 + j / 5) % 1), dx = (r() - 0.5) * 16, dy = ph * 22;
        ctx.globalAlpha = (1 - ph) * 0.55; ctx.fillStyle = col; ctx.fillRect(hx + dx, hy + dy, 1.8, 1.8);
      }
    }
    ctx.restore();
  }
  // ================================================================ 맞춤 은유 그림용 조각 (2026-11-10 2차: 영상미 풍부함)
  // ---------------------------------------------------------------- 원근 밤 들판 (지평선 + 땅 격자가 소실점으로, 앞으로 천천히 다가옴)
  // it: hy 지평선 y(패널 좌표, item y 기준 상대가 아닌 절대) · vx 소실점 x · speed · color · a
  D.nx_ground = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, a = (it.a == null ? 1 : it.a) * Math.min(1, age / (it.fin || 1.2));
    const ox = it.x || 0, oy = it.y || 0, hy = (it.hy == null ? 470 : it.hy) - oy, vx = (it.vx == null ? 960 : it.vx) - ox;
    const W2 = 2400, bot = 980 - oy, col = it.color || '214,205,186';
    ctx.save(); ctx.globalAlpha *= a; ctx.lineWidth = 1.2;
    const g = ctx.createLinearGradient(0, hy - 140, 0, hy + 30);                 // 지평선 너머 옅은 빛
    g.addColorStop(0, 'rgba(255,214,150,0)'); g.addColorStop(1, 'rgba(255,214,150,0.07)');
    ctx.fillStyle = g; ctx.fillRect(vx - W2, hy - 140, W2 * 2, 170);
    ctx.strokeStyle = `rgba(${col},0.35)`; ctx.beginPath(); ctx.moveTo(vx - W2, hy); ctx.lineTo(vx + W2, hy); ctx.stroke();
    for (let i = -14; i <= 14; i++) {                                             // 소실점으로 모이는 선
      const xb = vx + i * 170; ctx.strokeStyle = `rgba(${col},${0.10 + 0.05 * (1 - Math.abs(i) / 14)})`;
      ctx.beginPath(); ctx.moveTo(vx + (xb - vx) * 0.02, hy); ctx.lineTo(xb + (xb - vx) * 1.6, bot); ctx.stroke();
    }
    const sp = it.speed == null ? 0.08 : it.speed;                                // 가로줄이 앞으로 다가옴
    for (let j = 0; j < 14; j++) {
      const u = ((j / 14 + t * sp) % 1), d = Math.pow(u, 2.4), y = hy + d * (bot - hy);
      ctx.strokeStyle = `rgba(${col},${0.04 + 0.16 * d})`; ctx.beginPath(); ctx.moveTo(vx - W2, y); ctx.lineTo(vx + W2, y); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.nx_ground = 0.01;

  // ---------------------------------------------------------------- 하늘에서 빛 알갱이가 쏟아져 한곳에 모임
  // it: (x,y) 모이는 곳 · w 퍼짐 · top 시작 높이(위로 몇 px) · n · speed · color
  D.nx_rain = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 120, r = M.rng(it.seed || 31), top = it.top || 520, W = it.w || 360, a = Math.min(1, age / 0.8);
    ctx.save();
    for (let i = 0; i < n; i++) {
      const x0 = (r() - 0.5) * W * 2.2, x1 = (r() - 0.5) * W * 0.5, off = r(), sp = (it.speed || 0.45) * (0.7 + r() * 0.6), sz = 0.9 + r() * 2.2;
      const u = (t * sp + off) % 1, e = u * u;
      const x = M.lerp(x0, x1, e), y = M.lerp(-top, 0, e);
      ctx.globalAlpha = a * Math.min(1, u * 4) * (1 - Math.pow(u, 6)) * 0.9; ctx.fillStyle = it.color || GOLD;
      ctx.beginPath(); ctx.arc(x, y, sz, 0, TAU); ctx.fill();
    }
    const gl = ctx.createRadialGradient(0, 0, 0, 0, 0, W * 0.7);                  // 모이는 곳의 빛
    gl.addColorStop(0, `rgba(255,225,160,${0.22 * a})`); gl.addColorStop(1, 'rgba(255,225,160,0)');
    ctx.globalAlpha = 1; ctx.fillStyle = gl; ctx.beginPath(); ctx.ellipse(0, 0, W * 0.7, W * 0.22, 0, 0, TAU); ctx.fill();
    ctx.restore();
  };
  X.SELF.nx_rain = 0.01;

  // ---------------------------------------------------------------- 빛나는 문 (아치가 금빛 선으로 그려지고 안쪽이 밝아지며 빛기둥)
  // it: w h (문 크기, item 위치 = 문 바닥 가운데) · draw 그리는 시간 · beam 빛기둥
  D.nx_gate = (ctx, it, k, age, info) => {
    // 추가 옵션: comet(그려지는 끝에 빛 머리 + 들판에서 흘러드는 금빛 강) · racks(문 안쪽에 희미한 서버 선반 불빛)
    //            left/right(cue|초): 왼쪽 기둥·오른쪽 기둥이 따로 서고 둘이 서면 아치가 이어짐 · coins(왼쪽 기둥 안을 오르는 금빛 알갱이)
    const tt = (v) => (typeof v === 'string' && info && info.at ? info.at(v) : (v || 0));
    const t = info ? info.t : age, w = it.w || 300, h = it.h || 420, dr = it.draw || 2.0;
    const split = it.left != null || it.right != null;
    const tl = split ? tt(it.left) : 0, tr = split ? tt(it.right) : 0, ta = Math.max(tl, tr) + 0.5;
    const pL = split ? M.ease.inOutSine(seg(age, tl, tl + 1.1)) : 0, pR = split ? M.ease.inOutSine(seg(age, tr, tr + 1.1)) : 0, pA = split ? M.ease.inOutSine(seg(age, ta, ta + 0.9)) : 0;
    const p = split ? 0 : M.ease.inOutSine(seg(age, 0, dr));
    const inner = it.ghost ? 0 : split ? seg(age, ta + 0.4, ta + 1.6) : seg(age, dr * 0.6, dr + 1.2);   // ghost: 빛 없이 설계선만
    const sl = h - w / 2, L = 2 * sl + Math.PI * w / 2;
    const at = (d) => {                                                              // 테두리 위 거리 d 의 점
      if (d <= sl) return [-w / 2, -d];
      if (d <= sl + Math.PI * w / 2) { const a = Math.PI + (d - sl) / (w / 2); return [Math.cos(a) * w / 2, -h + w / 2 + Math.sin(a) * w / 2]; }
      return [w / 2, -h + w / 2 + (d - sl - Math.PI * w / 2)];
    };
    ctx.save();
    if (it.beam !== false && inner > 0) {                                         // 위로 솟는 빛기둥
      const gb = ctx.createLinearGradient(0, -h - 520, 0, -h * 0.4);
      gb.addColorStop(0, 'rgba(255,220,150,0)'); gb.addColorStop(1, `rgba(255,220,150,${0.16 * inner * (0.85 + 0.15 * Math.sin(t * 1.7))})`);
      ctx.fillStyle = gb; ctx.beginPath(); ctx.moveTo(-w * 0.32, -h * 0.4); ctx.lineTo(w * 0.32, -h * 0.4); ctx.lineTo(w * 0.12, -h - 520); ctx.lineTo(-w * 0.12, -h - 520); ctx.closePath(); ctx.fill();
    }
    const archP = () => { ctx.beginPath(); ctx.moveTo(-w / 2, 0); ctx.lineTo(-w / 2, -h + w / 2); ctx.arc(0, -h + w / 2, w / 2, Math.PI, 0); ctx.lineTo(w / 2, 0); ctx.closePath(); };
    if (inner > 0) {                                                               // 문 안쪽 빛
      const gi = ctx.createRadialGradient(0, -h * 0.45, 0, 0, -h * 0.45, w * 0.8);
      gi.addColorStop(0, `rgba(255,236,190,${0.5 * inner})`); gi.addColorStop(1, 'rgba(255,236,190,0)');
      ctx.fillStyle = gi; archP(); ctx.fill();
    }
    const rk = it.racks ? (split ? seg(age, tr + 0.6, tr + 1.8) : seg(age, dr * 0.8, dr + 1.6)) : 0;
    if (rk > 0) {                                                                  // 문 너머 희미한 서버 선반 (다음 장면 데이터센터의 복선)
      ctx.save(); archP(); ctx.clip();
      const cols = 5, cw = (w * 0.8) / cols, top = -h + w * 0.35, R = M.rng(17);
      for (let c = 0; c < cols; c++) {
        const x = -w * 0.4 + c * cw + cw * 0.12, ww = cw * 0.76;
        ctx.strokeStyle = `rgba(239,232,216,${0.22 * rk})`; ctx.lineWidth = 1.2; ctx.strokeRect(x, top, ww, -top - 8);
        for (let r = 0; r < 14; r++) {
          const y = top + 10 + r * ((-top - 26) / 14), ph = R() * 6.28, on = 0.4 + 0.6 * Math.max(0, Math.sin(t * (1.5 + R() * 2) + ph));
          ctx.fillStyle = `rgba(${R() < 0.75 ? '255,214,140' : '127,179,200'},${0.55 * rk * on})`; ctx.fillRect(x + 4, y, ww * 0.35, 2.2);
          ctx.fillStyle = `rgba(255,214,140,${0.7 * rk * on})`; ctx.fillRect(x + ww - 8, y, 3, 2.2);
        }
      }
      ctx.restore();
    }
    if (split && it.bricks != null) {                                              // 숫자가 오르는 동안 두 기둥이 벽돌처럼 쌓임
      const tb0 = tt(it.bricks), rows = 16, bw = 22, bh = (sl * 0.9) / rows, R = M.rng(53);
      [-1, 1].forEach((sd) => { for (let r = 0; r < rows; r++) for (let c = 0; c < 2; c++) {
        const st = tb0 + (r * 2 + c) * 0.12 + (sd > 0 ? 0.06 : 0), f = seg(age, st, st + 0.35); if (f <= 0) continue;
        const x = sd * w / 2 + (c ? 2 : -bw - 2) + (r % 2 ? 6 : -6) * 0, y = -(r + 1) * bh, drop = (1 - M.ease.outCubic(f)) * 160;
        ctx.fillStyle = `rgba(232,199,90,${0.18 + 0.14 * R()})`; ctx.strokeStyle = 'rgba(232,199,90,0.6)'; ctx.lineWidth = 1.2;
        ctx.globalAlpha *= f; ctx.fillRect(x, y - drop, bw, bh - 3); ctx.strokeRect(x, y - drop, bw, bh - 3); ctx.globalAlpha /= f; } });
    }
    if (it.coins && pL > 0) {                                                      // 왼쪽 기둥을 타고 오르는 금빛 알갱이 (돈)
      const R = M.rng(23);
      for (let i = 0; i < 26; i++) { const u = ((t * 0.32 + R()) % 1), x = -w / 2 + (R() - 0.5) * 16, y = -u * (h - w / 2) * pL;
        ctx.fillStyle = `rgba(255,214,120,${0.85 * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(x, y, 2.6, 0, TAU); ctx.fill(); }
    }
    ctx.strokeStyle = it.color || GOLD; ctx.lineWidth = it.width || 5; ctx.shadowBlur = it.ghost ? 0 : 18; ctx.shadowColor = 'rgba(255,215,140,0.7)';
    if (it.ghost) ctx.setLineDash([10, 9]);
    if (!split) {                                                                  // 아치 테두리가 왼쪽 아래부터 그려짐
      const len = L * p;
      if (it.ghost) {                                                              // 설계선: 점선이 그려지는 길이만큼 (점들을 이어서)
        ctx.beginPath(); for (let d = 0; d <= len; d += 6) { const [px, py] = at(d); d ? ctx.lineTo(px, py) : ctx.moveTo(px, py); } ctx.stroke(); ctx.restore(); return;
      }
      ctx.setLineDash([len, L + 10]); ctx.beginPath(); ctx.moveTo(-w / 2, 0); ctx.lineTo(-w / 2, -h + w / 2); ctx.arc(0, -h + w / 2, w / 2, Math.PI, 0); ctx.lineTo(w / 2, 0); ctx.stroke();
      ctx.setLineDash([]);
      if (it.comet && p > 0 && p < 1) {                                            // 그려지는 끝의 빛 머리 + 들판에서 흘러드는 금빛 강
        const [hx, hy] = at(len), R = M.rng(31), src = [-w * 2.6, 60];
        for (let i = 0; i < 70; i++) {
          const u = ((t * 0.55 + i / 70) % 1), e = M.ease.inCubic(u), bend = Math.sin(u * Math.PI) * (R() - 0.5) * 160;
          const x = M.lerp(src[0] + (R() - 0.5) * 120, hx, e), y = M.lerp(src[1] + (R() - 0.5) * 30, hy, e) - bend * 0.4;
          ctx.fillStyle = `rgba(255,220,140,${0.75 * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(x, y, 1.6 + R() * 1.8, 0, TAU); ctx.fill();
        }
        const gh = ctx.createRadialGradient(hx, hy, 0, hx, hy, 46); gh.addColorStop(0, 'rgba(255,246,220,1)'); gh.addColorStop(0.3, 'rgba(255,220,140,0.6)'); gh.addColorStop(1, 'rgba(255,220,140,0)');
        ctx.fillStyle = gh; ctx.beginPath(); ctx.arc(hx, hy, 46, 0, TAU); ctx.fill();
      }
    } else {                                                                       // 두 기둥이 따로 서고, 아치가 위에서 이어짐
      const cg = it.coinFrom != null ? M.ease.inOutSine(seg(age, tt(it.coinFrom), tl + 1.1)) : pL;   // 동전 기둥은 숫자가 오를 때부터 쌓임
      if (it.pillarL === 'coins' && cg > 0) {                                        // 왼쪽 기둥 = 금화가 쌓인 탑 (돈)
        const n = 26, ch = sl / n, cw = 46; ctx.save(); ctx.shadowBlur = 10;
        for (let i = 0; i < Math.floor(n * cg); i++) { const y = -i * ch - ch / 2, wob = Math.sin(i * 2.3) * 3;
          ctx.fillStyle = 'rgba(70,56,24,0.95)'; ctx.beginPath(); ctx.ellipse(-w / 2 + wob, y, cw, ch * 0.75, 0, 0, TAU); ctx.fill();
          ctx.strokeStyle = 'rgba(232,199,90,0.95)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(-w / 2 + wob, y, cw, ch * 0.75, 0, Math.PI, TAU); ctx.stroke(); }
        const top = Math.floor(n * cg); if (cg < 1 && top > 0) { const f = (n * cg) % 1, y = -top * ch - ch / 2 - (1 - f) * 200; ctx.globalAlpha *= f; ctx.strokeStyle = GOLD; ctx.beginPath(); ctx.ellipse(-w / 2, y, cw, ch * 0.75, 0, 0, TAU); ctx.stroke(); }
        ctx.restore();
      } else if (pL > 0) { ctx.beginPath(); ctx.moveTo(-w / 2, 0); ctx.lineTo(-w / 2, -sl * pL); ctx.stroke(); }
      if (it.pillarR === 'rack' && pR > 0) {                                         // 오른쪽 기둥 = 서버 선반 탑 (운영)
        const rw = 80, hh = sl * pR, R = M.rng(61); ctx.save();
        ctx.fillStyle = 'rgba(12,14,19,0.95)'; ctx.fillRect(w / 2 - rw / 2, -hh, rw, hh);
        ctx.strokeStyle = 'rgba(239,232,216,0.85)'; ctx.lineWidth = 2.5; ctx.strokeRect(w / 2 - rw / 2, -hh, rw, hh);
        for (let y = -12; y > -hh + 6; y -= 13) { const on = 0.4 + 0.6 * Math.max(0, Math.sin(t * (1.3 + R() * 2.5) + R() * 6));
          ctx.strokeStyle = 'rgba(239,232,216,0.18)'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(w / 2 - rw / 2 + 4, y); ctx.lineTo(w / 2 + rw / 2 - 4, y); ctx.stroke();
          ctx.fillStyle = `rgba(${R() < 0.7 ? '255,214,140' : '127,179,200'},${0.85 * on})`; ctx.fillRect(w / 2 + rw / 2 - 16, y - 7, 6, 3); ctx.fillRect(w / 2 - rw / 2 + 8, y - 7, 20 * R() + 8, 2.5); }
        ctx.restore();
      } else if (pR > 0) { ctx.strokeStyle = it.color2 || it.color || GOLD; ctx.beginPath(); ctx.moveTo(w / 2, 0); ctx.lineTo(w / 2, -sl * pR); ctx.stroke(); ctx.strokeStyle = it.color || GOLD; }
      if (pA > 0) { ctx.beginPath(); ctx.arc(0, -h + w / 2, w / 2, Math.PI, Math.PI + Math.PI * pA / 2); ctx.stroke(); ctx.beginPath(); ctx.arc(0, -h + w / 2, w / 2, 0, -Math.PI * pA / 2, true); ctx.stroke(); }
    }
    ctx.restore();
  };
  X.SELF.nx_gate = 0.01;

  // ---------------------------------------------------------------- 실 한 가닥에 매달린 빛 덩어리 (흔들림 · cut 낱말에서 붉은 선이 실을 긋고 떨림)
  // it: (x,y) 매다는 점(위) · len 실 길이 · r 덩어리 반지름 · label 위 작은 글 · cut 낱말(cue 이름)
  D.nx_hang = (ctx, it, k, age, info) => {
    // body: 'orb'(빛 덩어리) | 'gate'(불 켜진 작은 관문 — 스타게이트가 믿음 한 가닥에 매달림). cut 뒤에는 실이 그 자리에서 풀려 가닥이 벌어짐
    const t = info ? info.t : age, len = it.len || 380, R = it.r || 90, a = Math.min(1, age / 1.0);
    const tc = it.cut != null && info && info.at ? info.at(it.cut) : null, since = tc == null ? -1 : age - tc;
    const tremble = since > 0 ? Math.exp(-since / 0.9) * Math.sin(since * 26) * 0.06 : 0;
    const ang = Math.sin(t * 0.6) * 0.035 + tremble, yc = len * 0.42 + 30 - 60 * 0.5;
    ctx.save(); ctx.globalAlpha *= a; ctx.rotate(ang);
    ctx.strokeStyle = it.body === 'gate' ? 'rgba(232,199,90,0.9)' : 'rgba(239,232,216,0.75)'; ctx.lineWidth = it.body === 'gate' ? 2.2 : 1.6; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(240,210,150,0.6)';
    const bodyTop = it.body === 'gate' ? len - R * 1.2 : len - R;
    if (since > 0.3) {                                                             // 그어진 자리에서 실이 풀림: 가닥이 벌어지고 올이 삐져나옴
      const fr = M.ease.outCubic(Math.min(1, (since - 0.3) / 1.6)), gap = 6 + 14 * fr;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, yc - gap); ctx.moveTo(0, yc + gap); ctx.lineTo(0, bodyTop); ctx.stroke();
      ctx.lineWidth = 1; [-1, 1].forEach((sd) => { ctx.beginPath(); ctx.moveTo(0, yc - gap); ctx.quadraticCurveTo(sd * 10 * fr, yc - 2, sd * 3, yc + gap); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(0, yc - gap); ctx.lineTo(sd * (8 + 10 * fr), yc - gap + 6); ctx.stroke(); ctx.beginPath(); ctx.moveTo(0, yc + gap); ctx.lineTo(sd * (6 + 12 * fr), yc + gap - 5); ctx.stroke(); });
    } else { ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, bodyTop); ctx.stroke(); }
    ctx.shadowBlur = 0;
    if (it.body === 'gate') {                                                      // 불 켜진 작은 관문 (안쪽 서버 불빛)
      const gw = R * 1.5, gh = R * 2.1, by = len + R * 0.9, R2 = M.rng(41);
      const gi = ctx.createRadialGradient(0, by - gh * 0.5, 0, 0, by - gh * 0.5, gw * 1.6); gi.addColorStop(0, 'rgba(255,232,180,0.45)'); gi.addColorStop(1, 'rgba(255,232,180,0)');
      ctx.fillStyle = gi; ctx.beginPath(); ctx.arc(0, by - gh * 0.5, gw * 1.6, 0, TAU); ctx.fill();
      const arch = () => { ctx.beginPath(); ctx.moveTo(-gw / 2, by); ctx.lineTo(-gw / 2, by - gh + gw / 2); ctx.arc(0, by - gh + gw / 2, gw / 2, Math.PI, 0); ctx.lineTo(gw / 2, by); ctx.closePath(); };
      ctx.save(); arch(); ctx.fillStyle = 'rgba(255,226,170,0.16)'; ctx.fill(); ctx.clip();
      for (let c = 0; c < 4; c++) for (let r = 0; r < 9; r++) { const on = 0.4 + 0.6 * Math.max(0, Math.sin(t * (1.4 + R2() * 2) + R2() * 6)); ctx.fillStyle = `rgba(255,214,140,${0.75 * on})`; ctx.fillRect(-gw * 0.4 + c * gw * 0.22, by - gh + gw * 0.35 + r * (gh - gw * 0.45) / 9, gw * 0.12, 2.4); }
      ctx.restore();
      arch(); ctx.strokeStyle = GOLD; ctx.lineWidth = 4; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(255,215,140,0.8)'; ctx.stroke(); ctx.shadowBlur = 0;
      ctx.beginPath(); ctx.moveTo(-gw / 2, by - gh + gw / 2); ctx.lineTo(0, len - R * 1.2); ctx.lineTo(gw / 2, by - gh + gw / 2); ctx.strokeStyle = 'rgba(232,199,90,0.6)'; ctx.lineWidth = 1.4; ctx.stroke();
    } else {
      const g = ctx.createRadialGradient(0, len, 0, 0, len, R * 2.4);               // 빛 덩어리
      g.addColorStop(0, 'rgba(255,238,196,0.95)'); g.addColorStop(0.35, 'rgba(232,199,90,0.55)'); g.addColorStop(1, 'rgba(232,199,90,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, len, R * 2.4, 0, TAU); ctx.fill();
    }
    ctx.restore();
    if (since > 0) {                                                               // 붉은 선이 실을 가로질러 그어짐
      const e = M.ease.outCubic(Math.min(1, since / 0.5)), y = len * 0.42;
      ctx.save(); ctx.strokeStyle = '#d0655b'; ctx.lineWidth = 5; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(208,101,91,0.7)';
      ctx.beginPath(); ctx.moveTo(-150, y + 30); ctx.lineTo(-150 + 300 * e, y + 30 - 60 * e); ctx.stroke(); ctx.restore();
    }
  };
  X.SELF.nx_hang = 0.01;

  // ---------------------------------------------------------------- 전 → 후 사진이 빛나는 훑기 선으로 바뀜 (같은 자리, 시간이 흐름)
  // it: img(전) · img2(후) · w h · at 바뀌기 시작(cue 이름 또는 초) · dur · grade
  D.nx_morph = (ctx, it, k, age, info) => {
    const w = it.w || 1100, h = it.h || 700, a = Math.min(1, age / 1.0);
    const ta = typeof it.at === 'string' && info && info.at ? info.at(it.at) : (it.at || 2.0), u = M.ease.inOutSine(seg(age, ta, ta + (it.dur || 2.4)));
    const A = X.imgs[it.img], B = X.imgs[it.img2], z = 1 + 0.06 * M.ease.inOutSine(seg(age, 0, 12));
    ctx.save(); ctx.globalAlpha *= a; ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    ctx.filter = it.grade || 'saturate(0.85) brightness(1.05) contrast(1.08)';
    if (A) X.drawImg(ctx, A, w, h, { zoom: z });
    if (B && u > 0) { ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w * u, h); ctx.clip(); X.drawImg(ctx, B, w, h, { zoom: z }); ctx.restore(); }
    ctx.filter = 'none';
    if (u > 0 && u < 1) {                                                          // 훑기 선
      const x = -w / 2 + w * u, gl = ctx.createLinearGradient(x - 60, 0, x + 6, 0);
      gl.addColorStop(0, 'rgba(255,222,160,0)'); gl.addColorStop(1, 'rgba(255,222,160,0.55)');
      ctx.fillStyle = gl; ctx.fillRect(x - 60, -h / 2, 66, h);
      ctx.fillStyle = 'rgba(255,240,205,0.9)'; ctx.fillRect(x - 1.5, -h / 2, 3, h);
    }
    const fe = it.feather == null ? 0.16 : it.feather, bd = '14,15,18';
    [[[-w / 2, 0, -w / 2 + w * fe, 0], [-w / 2, -h / 2, w * fe, h]], [[w / 2, 0, w / 2 - w * fe, 0], [w / 2 - w * fe, -h / 2, w * fe, h]],
     [[0, -h / 2, 0, -h / 2 + h * fe], [-w / 2, -h / 2, w, h * fe]], [[0, h / 2, 0, h / 2 - h * fe], [-w / 2, h / 2 - h * fe, w, h * fe]]].forEach(([g4, rc]) => {
      const g = ctx.createLinearGradient(...g4); g.addColorStop(0, `rgba(${bd},1)`); g.addColorStop(1, `rgba(${bd},0)`); ctx.fillStyle = g; ctx.fillRect(...rc);
    });
    ctx.restore();
  };
  X.SELF.nx_morph = 0.01;

  // ---------------------------------------------------------------- 별자리: 별이 하나씩 켜지고 선으로 이어져 모양이 됨 (예: 물음표)
  // it: pts [[x,y]…] (item 기준 상대) · draw 이어지는 시간 · color
  D.nx_const = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, pts = it.pts || [], p = seg(age, 0.3, (it.draw || 2.2) + 0.3), n = pts.length;
    ctx.save(); ctx.lineCap = 'round';
    for (let i = 1; i < n; i++) {
      const e = Math.min(1, Math.max(0, p * (n - 1) - (i - 1)));
      if (e <= 0) break;
      const [ax, ay] = pts[i - 1], [bx, by] = pts[i];
      ctx.strokeStyle = 'rgba(232,199,90,0.55)'; ctx.lineWidth = 1.6; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(232,199,90,0.6)';
      ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(M.lerp(ax, bx, e), M.lerp(ay, by, e)); ctx.stroke();
    }
    ctx.shadowBlur = 0;
    pts.forEach(([x, y], i) => {
      const on = seg(age, 0.1 + i * 0.12, 0.4 + i * 0.12); if (on <= 0) return;
      const tw = 0.7 + 0.3 * Math.sin(t * 2 + i);
      const g = ctx.createRadialGradient(x, y, 0, x, y, 16); g.addColorStop(0, `rgba(255,244,214,${0.9 * on * tw})`); g.addColorStop(1, 'rgba(255,244,214,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, 16, 0, TAU); ctx.fill();
    });
    ctx.restore();
  };
  X.SELF.nx_const = 0.01;
  // ================================================================ 3차 (영상미 6.0 → 8 목표, 2026-11-10)
  // ---------------------------------------------------------------- 원근으로 눕힌 사진(땅) + 그 위에 솟는 입체 건물 + 점선 길
  // it: img · w h (눕기 전 크기) · lay 눕기 시작(cue|초) · ldur · hy 지평선 y(상대) · ny 앞쪽 y(상대) · wn 앞쪽 폭 · zf 먼 쪽 깊이
  //     blocks [[u, v, bw, bh, 높이, 솟는 cue|초, 불켜짐, 추정]] (u,v = 사진 안 0~1) · path [[u,v]…] + pathT(cue|초) · marks [[u, v, 글, cue|초]]
  const traceCache = {};
  const gradeCache = {};
  function graded(key, img, grade, cr) {                                 // 색 보정 + 잘라 낸 사진을 한 번만 만들어 둠 (띠마다 filter 를 걸면 느림)
    const id = key + '|' + grade + '|' + cr.join(','); if (gradeCache[id]) return gradeCache[id];
    const sx = cr[0] * img.width, sy = cr[1] * img.height, sw = (cr[2] - cr[0]) * img.width, sh = (cr[3] - cr[1]) * img.height;
    const sc = Math.min(2, 1400 / sw), c = document.createElement('canvas'); c.width = Math.round(sw * sc); c.height = Math.round(sh * sc);
    const g = c.getContext('2d'); g.filter = grade; g.imageSmoothingQuality = 'high'; g.drawImage(img, sx, sy, sw, sh, 0, 0, c.width, c.height);
    return (gradeCache[id] = c);
  }
  D.nx_plane = (ctx, it, k, age, info) => {
    const img0 = X.imgs[it.img]; if (!img0) return;
    const cr = it.crop || [0, 0, 1, 1], img = graded(it.img, img0, it.grade || 'saturate(0.8) brightness(0.95) contrast(1.1)', cr);
    const cu = (u, v) => [(u - cr[0]) / (cr[2] - cr[0]), (v - cr[1]) / (cr[3] - cr[1])];   // 원래 사진 좌표 → 잘라 낸 좌표
    const tt = (v) => (typeof v === 'string' && info && info.at ? info.at(v) : (v || 0));
    const w = it.w || 1100, h = it.h || 760, lay = M.ease.inOutCubic(seg(age, tt(it.lay), tt(it.lay) + (it.ldur || 2.2)));
    const hy = it.hy == null ? -260 : it.hy, ny = it.ny == null ? 380 : it.ny, wn = it.wn || 1900, zf = it.zf || 5;
    const a = Math.min(1, age / 0.8);
    const proj0 = (u, v) => {                                           // 잘라 낸 사진 안 (u,v) → 화면 (x,y,s) : 눕기 전·후 사이를 lay 로
      const z = M.lerp(zf, 1, v), K = (ny - hy) * 1, yP = hy + K / z, sP = 1 / z, xP = (u - 0.5) * wn * sP;
      const xF = (u - 0.5) * w, yF = (v - 0.5) * h;
      return [M.lerp(xF, xP, lay), M.lerp(yF, yP, lay), M.lerp(w / wn, sP, lay)];
    };
    const proj = (u, v) => proj0(...cu(u, v));                          // 블록·길·표시는 원래 사진 좌표로 받음
    ctx.save(); ctx.globalAlpha *= a;
    const N = 72, edge = new Path2D();                                  // 사진 바깥 테두리
    for (let i = 0; i <= N; i++) { const [xl, yl] = proj0(0, i / N); i ? edge.lineTo(xl, yl) : edge.moveTo(xl, yl); }
    for (let i = N; i >= 0; i--) { const [xr, yr] = proj0(1, i / N); edge.lineTo(xr, yr); }
    edge.closePath();
    ctx.save(); ctx.clip(edge); ctx.imageSmoothingQuality = 'high';
    const iw = img.width, ih = img.height;
    for (let i = 0; i < N; i++) {                                      // 띠마다 삼각형 둘로 나눠 비스듬히 펴서 그림 (먼 쪽 = 사진 위쪽) — 계단 없음
      const v0 = i / N, v1 = (i + 1) / N, [xl0, y0] = proj0(0, v0), [xr0] = proj0(1, v0), [xl1, y1] = proj0(0, v1), [xr1] = proj0(1, v1);
      const sy = ih * v0, sh = ih / N, d = (y1 - y0) / sh, f = y0 - d * sy, yb = y1 + 1.2;
      ctx.save(); ctx.beginPath(); ctx.moveTo(xl0 - 1, y0); ctx.lineTo(xr0 + 1, y0); ctx.lineTo(xr1 + 1, yb); ctx.lineTo(xl1 - 1, yb); ctx.closePath(); ctx.clip();
      const a1 = (xr0 - xl0) / iw, c1 = (xl1 - xl0) / sh;
      ctx.transform(a1, 0, c1, d, xl0 - c1 * sy, f); ctx.drawImage(img, 0, sy, iw, sh + 1.5, 0, sy, iw, sh + 1.5); ctx.restore();
      ctx.save(); ctx.beginPath(); ctx.moveTo(xr0 + 1, y0 - 0.5); ctx.lineTo(xr1 + 1, yb); ctx.lineTo(xl1 - 1, yb); ctx.closePath(); ctx.clip();
      const a2 = (xr1 - xl1) / iw, c2 = (xr1 - xr0) / sh;
      ctx.transform(a2, 0, c2, d, xr1 - a2 * iw - c2 * (sy + sh), f); ctx.drawImage(img, 0, sy, iw, sh + 1.5, 0, sy, iw, sh + 1.5); ctx.restore();
    }
    ctx.filter = 'blur(14px)';                                          // 가장자리가 어둠으로 녹음 (안쪽으로 번지는 그늘)
    ctx.strokeStyle = 'rgba(14,15,18,0.85)'; ctx.lineWidth = 46; ctx.stroke(edge);
    ctx.filter = 'none';
    ctx.restore();
    if (lay > 0) {                                                      // 먼 쪽이 어둠으로 녹음
      const [, yTop] = proj0(0.5, 0), [, yMid] = proj0(0.5, 0.45);
      const g = ctx.createLinearGradient(0, yTop - 2, 0, yMid); g.addColorStop(0, `rgba(14,15,18,${lay})`); g.addColorStop(1, 'rgba(14,15,18,0)');
      ctx.fillStyle = g; ctx.fillRect(-1200, yTop - 4, 2400, yMid - yTop + 6);
    }
    if (it.path && it.path.length > 1) {                               // 점선 길이 그려짐
      const pp = it.path.map(([u, v]) => proj(u, v)), p = M.ease.inOutSine(seg(age, tt(it.pathT), tt(it.pathT) + (it.pdur || 2.4)));
      const tot = pp.reduce((acc, q, i) => acc + (i ? Math.hypot(q[0] - pp[i - 1][0], q[1] - pp[i - 1][1]) : 0), 0);
      let bud = tot * p; const pth = new Path2D(); pth.moveTo(pp[0][0], pp[0][1]);
      for (let i = 1; i < pp.length && bud > 0; i++) { const l = Math.hypot(pp[i][0] - pp[i - 1][0], pp[i][1] - pp[i - 1][1]), u = Math.min(1, bud / l); pth.lineTo(M.lerp(pp[i - 1][0], pp[i][0], u), M.lerp(pp[i - 1][1], pp[i][1], u)); bud -= l; }
      ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = 'rgba(10,11,14,0.75)'; ctx.lineWidth = 12; ctx.stroke(pth);          // 밝은 땅 위에서도 보이게 어두운 바탕선
      ctx.strokeStyle = '#e8c75a'; ctx.lineWidth = 5; ctx.setLineDash([16, 12]); ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(232,199,90,0.8)'; ctx.stroke(pth);
      if (p > 0 && p < 1) {                                                         // 길 끝을 따라가는 빛 머리
        let b2 = tot * p, hx = pp[0][0], hy2 = pp[0][1];
        for (let i = 1; i < pp.length && b2 > 0; i++) { const l = Math.hypot(pp[i][0] - pp[i - 1][0], pp[i][1] - pp[i - 1][1]), u = Math.min(1, b2 / l); hx = M.lerp(pp[i - 1][0], pp[i][0], u); hy2 = M.lerp(pp[i - 1][1], pp[i][1], u); b2 -= l; }
        const gh = ctx.createRadialGradient(hx, hy2, 0, hx, hy2, 40); gh.addColorStop(0, 'rgba(255,246,220,1)'); gh.addColorStop(0.3, 'rgba(255,220,140,0.6)'); gh.addColorStop(1, 'rgba(255,220,140,0)');
        ctx.setLineDash([]); ctx.fillStyle = gh; ctx.beginPath(); ctx.arc(hx, hy2, 40, 0, TAU); ctx.fill();
      }
      ctx.restore();
    }
    const bil = (A, B, C, D2, sx, sy) => [M.lerp(M.lerp(A[0], B[0], sx), M.lerp(D2[0], C[0], sx), sy), M.lerp(M.lerp(A[1], B[1], sx), M.lerp(D2[1], C[1], sx), sy)];   // 사각형 안 (sx,sy)
    const quad = (P) => { ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) ctx.lineTo(P[i][0], P[i][1]); ctx.closePath(); };
    (it.blocks || []).map((b, j) => [b, j]).sort((p, q) => p[0][1] - q[0][1]).forEach(([[u, v, bw, bd, H, tr, lit, est], j]) => {   // 입체 건물: 땅과 같은 원근으로 솟음 (먼 것부터)
      const r = M.ease.outCubic(seg(age, tt(tr), tt(tr) + 1.1)); if (r <= 0) return;
      const [cu0, cv0] = cu(u, v), du = bw / 2000, dv = (bd / 1000) * (w / h) / 2;
      const base = [[cu0 - du, cv0 - dv], [cu0 + du, cv0 - dv], [cu0 + du, cv0 + dv], [cu0 - du, cv0 + dv]].map(([uu, vv]) => proj0(uu, vv));   // 먼 왼쪽 · 먼 오른쪽 · 가까운 오른쪽 · 가까운 왼쪽
      const top = base.map(([x, y, sc]) => [x, y - H * sc * wn / 1000 * r]);
      const B2 = base.map((q) => [q[0], q[1]]), cx0 = (B2[0][0] + B2[2][0]) / 2;
      if (!est && r > 0.3) {                                                         // 그림자 (오른쪽 앞으로 길게)
        const sh = (H / 1000) * 0.9 * r, shd = [[cu0 - du, cv0 - dv], [cu0 + du, cv0 - dv], [cu0 + du, cv0 + dv], [cu0 - du, cv0 + dv]].map(([uu, vv]) => proj0(uu + sh, vv + sh * 0.6));
        ctx.save(); ctx.fillStyle = 'rgba(4,5,8,0.42)'; ctx.filter = 'blur(3px)'; quad([B2[0], B2[1], shd[1], shd[2], shd[3], B2[3]]); ctx.fill(); ctx.restore();
      }
      ctx.save(); ctx.lineJoin = 'round'; ctx.lineWidth = est ? 1.6 : 2.2; ctx.strokeStyle = est ? 'rgba(239,232,216,0.6)' : 'rgba(243,239,230,0.95)'; if (est) ctx.setLineDash([6, 6]);
      ctx.shadowBlur = est ? 0 : 8; ctx.shadowColor = 'rgba(240,226,196,0.45)';
      const fill = (a) => (est ? `rgba(20,24,32,${0.3 * a})` : `rgba(26,30,40,${0.88 * a})`);
      const side = cx0 > 0 ? [B2[0], B2[3], top[3], top[0]] : [B2[1], B2[2], top[2], top[1]];   // 소실점 쪽 옆면이 보임
      ctx.fillStyle = fill(0.85); quad(side); ctx.fill(); ctx.stroke();
      const front = [B2[3], B2[2], top[2], top[3]];
      ctx.fillStyle = fill(1); quad(front); ctx.fill(); ctx.stroke();
      ctx.fillStyle = est ? fill(0.6) : 'rgba(40,44,56,0.92)'; quad(top); ctx.fill(); ctx.stroke();
      if (!est && r > 0.85) {                                                       // 분필 세부: 앞면 판 줄 · 옥상 냉각기
        ctx.save(); ctx.shadowBlur = 0; ctx.lineWidth = 1; ctx.strokeStyle = 'rgba(239,232,216,0.28)';
        for (let q = 1; q < 6; q++) { const p1 = bil(B2[3], B2[2], top[2], top[3], q / 6, 0.03), p2 = bil(B2[3], B2[2], top[2], top[3], q / 6, 0.97); ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.stroke(); }
        ctx.strokeStyle = 'rgba(239,232,216,0.75)'; ctx.lineWidth = 1.2;
        for (let q = 0; q < 5; q++) for (let rr2 = 0; rr2 < 2; rr2++) {
          const c0 = bil(top[3], top[2], top[1], top[0], (q + 0.2) / 5, 0.25 + rr2 * 0.4), c1 = bil(top[3], top[2], top[1], top[0], (q + 0.8) / 5, 0.25 + rr2 * 0.4);
          ctx.beginPath(); ctx.moveTo(c0[0], c0[1]); ctx.lineTo(c1[0], c1[1]); ctx.lineTo(c1[0], c1[1] - 4); ctx.lineTo(c0[0], c0[1] - 4); ctx.closePath(); ctx.stroke();
        }
        ctx.restore();
      }
      const tl0 = (typeof lit === 'string' || typeof lit === 'number') ? tt(lit) : tt(tr) + 1.0;   // lit = cue|초 이면 그때 불이 켜짐
      if (lit && (typeof lit === 'boolean' ? r > 0.6 : age > tl0) && !est) {        // 앞면 창문 불빛이 하나씩 켜짐
        const cols = 6, rows = 2;
        for (let a2 = 0; a2 < cols; a2++) for (let b2 = 0; b2 < rows; b2++) {
          const on = seg(age, tl0 + (a2 + b2 * cols) * 0.03 + j * (it.litStep || 0.05), tl0 + 0.25 + (a2 + b2 * cols) * 0.03 + j * (it.litStep || 0.05));
          if (on <= 0) continue;
          const sx0 = (a2 + 0.55) / (cols + 0.5), sx1 = sx0 + 0.45 / (cols + 0.5), sy0 = 0.28 + b2 * 0.36, sy1 = sy0 + 0.14;
          const P = [bil(B2[3], B2[2], top[2], top[3], sx0, sy0), bil(B2[3], B2[2], top[2], top[3], sx1, sy0), bil(B2[3], B2[2], top[2], top[3], sx1, sy1), bil(B2[3], B2[2], top[2], top[3], sx0, sy1)];
          ctx.fillStyle = `rgba(255,214,140,${0.88 * on})`; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(255,200,120,0.8)'; quad(P); ctx.fill();
        }
      }
      ctx.restore();
    });
    (it.marks || []).forEach(([u, v, txt, tm, dy]) => {                // 길 위 표시 (점 + 손글씨) · dy 글 위치 옮김(아래로 +)
      const on = seg(age, tt(tm), tt(tm) + 0.6); if (on <= 0) return;
      const [x, y] = proj(u, v); ctx.save(); ctx.globalAlpha *= on;
      ctx.fillStyle = '#e8c75a'; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(232,199,90,0.9)'; ctx.beginPath(); ctx.arc(x, y, 7, 0, TAU); ctx.fill();
      ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(0,0,0,0.95)'; X.text(ctx, txt, x, y - 30 + (dy || 0), { font: 'hand', size: 44, color: '#f3efe6' }); ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nx_plane = 0.01;

  // ---------------------------------------------------------------- 사진 → 같은 모습의 분필 선 그림으로 바뀜 (가장자리 찾기, 한 번 계산해 둠)
  function traceOf(key, img) {                                       // 흐리게 → 소벨 → 가는 선만 남김(비최대 억제) → 부드러운 분필 선
    if (traceCache[key]) return traceCache[key];
    const W = Math.min(1600, img.width), H = Math.round(img.height * W / img.width), c = document.createElement('canvas'); c.width = W; c.height = H;   // 원본 해상도 가까이에서 계산 (확대해 써도 선이 가늘게)
    const g = c.getContext('2d', { willReadFrequently: true }); g.filter = 'blur(' + (1.2 * W / 480).toFixed(1) + 'px)'; g.drawImage(img, 0, 0, W, H); g.filter = 'none';
    const d = g.getImageData(0, 0, W, H), px = d.data, L = new Float32Array(W * H), Mg = new Float32Array(W * H), Dr = new Uint8Array(W * H);
    for (let i = 0; i < W * H; i++) L[i] = Math.sqrt((px[i * 4] * 0.3 + px[i * 4 + 1] * 0.59 + px[i * 4 + 2] * 0.11) / 255) * 255;   // 감마로 어두운 쪽을 늘려 얼굴 윤곽도 잡힘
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
    const c2 = document.createElement('canvas'); c2.width = W; c2.height = H;                         // 살짝 번진 선 위에 또렷한 선 (분필 느낌)
    const g2 = c2.getContext('2d'); g2.filter = 'blur(1.2px)'; g2.drawImage(c, 0, 0); g2.filter = 'none'; g2.drawImage(c, 0, 0);
    return (traceCache[key] = c2);
  }
  // it: img · w h · zoom fx fy · at 바뀌기 시작(cue|초) · dur — 빛나는 앞선이 왼→오로 지나가며 사진이 선 그림으로 바뀜
  D.nx_trace = (ctx, it, k, age, info) => {
    const img = X.imgs[it.img]; if (!img) return;
    const w = it.w || 900, h = it.h || 700, at = typeof it.at === 'string' && info && info.at ? info.at(it.at) : (it.at || 2), u = M.ease.inOutSine(seg(age, at, at + (it.dur || 1.8)));
    const zz = it.zoom || [1, 1.06], z = M.lerp(zz[0], zz[1], M.ease.inOutSine(seg(age, 0, 9))), a = Math.min(1, age / 0.8), o = { zoom: z, fx: it.fx, fy: it.fy };
    const fx = M.lerp(-w / 2 - 60, w / 2 + 60, u);
    ctx.save(); ctx.globalAlpha *= a; ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    if (u < 1) { ctx.save(); ctx.beginPath(); ctx.rect(fx, -h / 2, w, h); ctx.clip(); ctx.filter = 'saturate(0.6) brightness(0.86) contrast(1.12)'; X.drawImg(ctx, img, w, h, o); ctx.restore(); }
    if (u > 0) {
      ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, fx + w / 2, h); ctx.clip();
      ctx.fillStyle = 'rgba(12,13,17,0.92)'; ctx.fillRect(-w / 2, -h / 2, w, h);
      ctx.shadowBlur = 8; ctx.shadowColor = 'rgba(240,226,196,0.7)'; X.drawImg(ctx, traceOf(it.img, img), w, h, o); ctx.restore();
      if (u < 1) { const gf = ctx.createLinearGradient(fx - 50, 0, fx + 10, 0); gf.addColorStop(0, 'rgba(255,236,190,0)'); gf.addColorStop(0.8, 'rgba(255,236,190,0.35)'); gf.addColorStop(1, 'rgba(255,236,190,0)');
        ctx.fillStyle = gf; ctx.fillRect(fx - 50, -h / 2, 60, h); }
    }
    const fe = 0.16, bd = '14,15,18';
    [[[-w / 2, 0, -w / 2 + w * fe, 0], [-w / 2, -h / 2, w * fe, h]], [[w / 2, 0, w / 2 - w * fe, 0], [w / 2 - w * fe, -h / 2, w * fe, h]],
     [[0, -h / 2, 0, -h / 2 + h * fe], [-w / 2, -h / 2, w, h * fe]], [[0, h / 2, 0, h / 2 - h * fe], [-w / 2, h / 2 - h * fe, w, h * fe]]].forEach(([g4, rc]) => {
      const g = ctx.createLinearGradient(...g4); g.addColorStop(0, `rgba(${bd},1)`); g.addColorStop(1, `rgba(${bd},0)`); ctx.fillStyle = g; ctx.fillRect(...rc);
    });
    ctx.restore();
  };
  X.SELF.nx_trace = 0.01;

  // ---------------------------------------------------------------- 움직이는 선 (앞 장면의 선이 내려와 지평선이 되는 식의 이어 붙이기)
  // it: a [[x,y],[x,y]] 시작 · b [[x,y],[x,y]] 끝 (절대 좌표) · dur · c0 c1 색
  D.nx_mline = (ctx, it, k, age) => {
    const u = M.ease.inOutCubic(seg(age, 0, it.dur || 1.4)), A = it.a, B = it.b;
    const x0 = M.lerp(A[0][0], B[0][0], u) - (it.x || 0), y0 = M.lerp(A[0][1], B[0][1], u) - (it.y || 0), x1 = M.lerp(A[1][0], B[1][0], u) - (it.x || 0), y1 = M.lerp(A[1][1], B[1][1], u) - (it.y || 0);
    ctx.save(); ctx.strokeStyle = u < 0.5 ? (it.c0 || '#d0655b') : (it.c1 || 'rgba(214,205,186,0.6)'); ctx.lineWidth = M.lerp(it.w0 || 5, it.w1 || 1.5, u);
    ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(208,101,91,0.5)'; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); ctx.restore();
  };
  X.SELF.nx_mline = 0.01;

  // ---------------------------------------------------------------- 어두운 유리 휴대폰: 빛나는 테두리, 글이 쳐지고, 추천 낱말이 떠오르고, 고른 낱말이 금빛
  // it: w · text · typeT(cue|초) · chips [[글, cue|초]…] · pick [번호, cue|초]
  D.nx_phone = (ctx, it, k, age, info) => {
    const tt = (v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
    const W = it.w || 420, H = W * 1.9, x0 = -W / 2, y0 = -H / 2, a = M.ease.outCubic(seg(age, 0, 0.9));
    const rrp = (x, y, w, h, r) => { const p = new Path2D(); p.roundRect(x, y, w, h, r); return p; };
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(0, (1 - a) * 30);
    const body = rrp(x0, y0, W, H, 36);
    ctx.fillStyle = 'rgba(10,12,17,0.94)'; ctx.fill(body);
    const g = ctx.createLinearGradient(0, y0, 0, y0 + H * 0.55); g.addColorStop(0, 'rgba(127,179,200,0.16)'); g.addColorStop(1, 'rgba(127,179,200,0)');
    ctx.fillStyle = g; ctx.fill(body);
    ctx.shadowBlur = 22; ctx.shadowColor = 'rgba(239,232,216,0.35)'; ctx.strokeStyle = 'rgba(239,232,216,0.75)'; ctx.lineWidth = 3; ctx.stroke(body); ctx.shadowBlur = 0;
    ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-34, y0 + 26); ctx.lineTo(34, y0 + 26); ctx.stroke();   // 스피커 홈
    const by = y0 + H * 0.34, full = it.text || '', t0 = tt(it.typeT, 0), n = Math.max(0, Math.min(full.length, Math.floor((age - t0) / 0.08)));
    const bar = rrp(x0 + 26, by - 44, W - 52, 88, 20); ctx.strokeStyle = 'rgba(239,232,216,0.55)'; ctx.lineWidth = 2.5; ctx.stroke(bar);
    const shown = full.slice(0, n), fs = it.size || 40;
    X.text(ctx, shown, x0 + 50, by + 14, { font: 'sans', size: fs, color: '#f3efe6', align: 'left' });
    if (Math.floor(age * 2) % 2 === 0) { ctx.font = `${fs}px sans-serif`; const tw = ctx.measureText(shown).width; ctx.fillStyle = GOLD; ctx.fillRect(x0 + 54 + tw, by - 22, 4, 44); }
    const ky = y0 + H * 0.6, chips = it.chips || [], cw = (W - 52 - (chips.length - 1) * 12) / Math.max(1, chips.length);
    const pk = it.pick ? seg(age, tt(it.pick[1], 99), tt(it.pick[1], 99) + 0.5) : 0;
    chips.forEach(([txt, tm], i) => {
      const c = M.ease.outCubic(seg(age, tt(tm, 0.6 + i * 0.25) + i * 0.22, tt(tm, 0.6 + i * 0.25) + i * 0.22 + 0.45)); if (c <= 0) return;
      const cx = x0 + 26 + i * (cw + 12), picked = it.pick && it.pick[0] === i ? pk : 0, dim = it.pick && it.pick[0] !== i ? 1 - 0.55 * pk : 1;
      ctx.save(); ctx.globalAlpha *= c * dim; ctx.translate(0, (1 - c) * 18);
      const chip = rrp(cx, ky - 36, cw, 72, 16);
      if (picked > 0) { ctx.fillStyle = `rgba(232,199,90,${0.18 * picked})`; ctx.fill(chip); ctx.shadowBlur = 26 * picked; ctx.shadowColor = 'rgba(232,199,90,0.9)'; }
      ctx.strokeStyle = picked > 0 ? `rgba(232,199,90,${0.5 + 0.5 * picked})` : 'rgba(239,232,216,0.6)'; ctx.lineWidth = 2.5; ctx.stroke(chip); ctx.shadowBlur = 0;
      ctx.font = X.sansF ? X.sansF(700, 32) : '700 32px sans-serif'; const f2 = Math.max(20, Math.min(32, 32 * (cw - 18) / Math.max(1, ctx.measureText(txt).width)));
      X.text(ctx, txt, cx + cw / 2, ky + Math.round(f2 * 0.36), { font: 'sans', size: f2, color: picked > 0.5 ? GOLD : '#f3efe6', weight: 700 });
      ctx.restore();
    });
    ctx.strokeStyle = 'rgba(239,232,216,0.13)'; ctx.lineWidth = 1.5;                       // 자판 (희미한 선)
    for (let r = 0; r < 4; r++) for (let q = 0; q < 8; q++) { const kw = (W - 48) / 8; ctx.stroke(rrp(x0 + 24 + q * kw + 3, ky + 64 + r * 66, kw - 6, 54, 8)); }
    ctx.restore();
  };
  X.SELF.nx_phone = 0.01;

  // ---------------------------------------------------------------- 분필빛 저울: 왼쪽 접시에 칩이 떨어지면 기울고, 오른쪽에 번개가 내려와 균형, 받침점의 '믿음' 빛이 켜졌다 금이 감
  // it: (x,y) 받침점 · bl 팔 반 길이 · a b c crack (cue|초) · la lb lc 글
  D.nx_scale = (ctx, it, k, age, info) => {
    const tt = (v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
    const t = info ? info.t : age, bl = it.bl || 380, H = it.post || 430, sl = it.str || 170, pr = it.pan || 120;
    const ta = tt(it.a, 1), tb = tt(it.b, 3), tc = tt(it.c, 5), tk = tt(it.crack, 99) + (it.cdt || 0);
    const spring = (x) => (x <= 0 ? 0 : 1 - Math.exp(-x * 3.2) * (Math.cos(x * 8) + 0.4 * Math.sin(x * 8)));
    const ang = -0.075 * (spring(age - (ta + 0.3)) + spring(age - (ta + 0.52)) + spring(age - (ta + 0.74))) + 0.225 * spring(age - (tb + 0.32));   // 칩이 하나 떨어질 때마다 기울고, 번개가 내려오면 균형
    const a0 = M.ease.outCubic(seg(age, 0, 0.9)), ink = 'rgba(239,232,216,0.92)';
    ctx.save(); ctx.globalAlpha *= a0; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.strokeStyle = ink; ctx.lineWidth = 6; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(239,232,216,0.4)';
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, H); ctx.moveTo(-130, H); ctx.lineTo(130, H); ctx.stroke();
    const ends = [-1, 1].map((sd) => [Math.cos(ang) * bl * sd, Math.sin(ang) * bl * sd]);
    ctx.beginPath(); ctx.moveTo(ends[0][0], ends[0][1]); ctx.lineTo(ends[1][0], ends[1][1]); ctx.stroke();
    const panY = [], icon = (name, x, y, sc, col) => { if (X.I[name]) X.I[name](ctx, x, y, sc, { color: col, fill: 'rgba(0,0,0,0)', width: 4 }); };
    ends.forEach(([ex, ey], j) => {                                              // 줄과 접시 (늘 아래로 매달림)
      const py = ey + sl; panY.push([ex, py]);
      ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(ex, ey); ctx.lineTo(ex - pr * 0.8, py); ctx.moveTo(ex, ey); ctx.lineTo(ex + pr * 0.8, py); ctx.stroke();
      ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(ex, py, pr, pr * 0.22, 0, 0, Math.PI); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(ex - pr, py); ctx.lineTo(ex + pr, py); ctx.stroke();
    });
    ctx.shadowBlur = 0;
    for (let i = 0; i < 3; i++) {                                                // 왼쪽: 칩이 하나씩 떨어져 쌓임 (크기)
      const st = ta + i * 0.22 - 0.0, f = seg(age, st, st + 0.3); if (f <= 0) continue;
      const [px, py] = panY[0], tx = px + (i - 1) * 62, ty = py - 30 - (i === 1 ? 40 : 0);
      icon('oa_chip', tx, M.lerp(ty - 420, ty, M.ease.inCubic(f)), 0.42, '#efe8d8');
    }
    { const f = seg(age, tb, tb + 0.32); if (f > 0) {                              // 오른쪽: 번개가 내려옴 (전기)
      const [px, py] = panY[1], ty = py - 46; icon('oa_bolt', px, M.lerp(ty - 460, ty, M.ease.inCubic(f)), 0.62, GOLD);
      if (f >= 1) { const fl = Math.exp(-(age - tb - 0.4) * 4); if (fl > 0.01) { const g = ctx.createRadialGradient(px, py, 0, px, py, 160); g.addColorStop(0, `rgba(255,224,150,${0.5 * fl})`); g.addColorStop(1, 'rgba(255,224,150,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(px, py, 160, 0, TAU); ctx.fill(); } }
    } }
    const gc = seg(age, tc, tc + 0.8), ck = seg(age, tk, tk + 0.6);              // 받침점의 '믿음' 빛 → 금이 감
    const fl = ck > 0 ? 0.75 + 0.25 * Math.sin(t * 23) * (1 - ck * 0.5) : 1, R0 = 26 + 30 * gc;
    if (gc > 0) { const g = ctx.createRadialGradient(0, 0, 0, 0, 0, R0 * 3); g.addColorStop(0, `rgba(255,240,200,${0.95 * gc * fl})`); g.addColorStop(0.3, `rgba(232,199,90,${0.6 * gc * fl})`); g.addColorStop(1, 'rgba(232,199,90,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, R0 * 3, 0, TAU); ctx.fill(); }
    ctx.fillStyle = gc > 0 ? '#fff4d6' : '#d0655b'; ctx.beginPath(); ctx.arc(0, 0, 13, 0, TAU); ctx.fill();
    if (ck > 0) {                                                                // 붉은 금 (지그재그가 자라남)
      ctx.strokeStyle = '#d0655b'; ctx.lineWidth = 3; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(208,101,91,0.8)';
      [[[-4, -2], [-22, -18], [-14, -34], [-34, -58]], [[3, 4], [20, 16], [14, 34], [36, 50]], [[0, 0], [26, -12], [44, -6]]].forEach((pts) => {
        ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); const n = Math.max(1, Math.ceil((pts.length - 1) * ck));
        for (let i = 1; i <= n; i++) ctx.lineTo(pts[i][0], pts[i][1]); ctx.stroke(); });
      ctx.shadowBlur = 0;
    }
    const lab = (s, x, y, on, col, size) => { if (s && on > 0) { ctx.save(); ctx.globalAlpha *= on; X.text(ctx, s, x, y, { font: 'serif', size, color: col, weight: 800 }); ctx.restore(); } };
    lab(it.la, panY[0][0], panY[0][1] + 120, seg(age, ta, ta + 0.4), '#f3efe6', 84);
    lab(it.lb, panY[1][0], panY[1][1] + 120, seg(age, tb, tb + 0.4), '#f3efe6', 84);
    lab(it.lc, 0, -110, gc, GOLD, 84);
    ctx.restore();
  };
  X.SELF.nx_scale = 0.01;

  // ---------------------------------------------------------------- 분필빛 냉각탑: 테두리가 그려지고 꼭대기에서 김이 피어오름 (크기 대비용으로 크게)
  // it: (x,y) 바닥 가운데 · w 바닥 폭 · h 높이 · draw · steam(cue|초)
  D.nx_tower = (ctx, it, k, age, info) => {
    const tt = (v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
    const t = info ? info.t : age, w = it.w || 360, h = it.h || 560, p = M.ease.inOutSine(seg(age, 0, it.draw || 1.6)), st = seg(age, tt(it.steam, 0.8), tt(it.steam, 0.8) + 1.5);
    const side = (sd) => { ctx.moveTo(sd * w / 2, 0); ctx.bezierCurveTo(sd * w * 0.36, -h * 0.35, sd * w * 0.27, -h * 0.62, sd * w * 0.33, -h); };
    ctx.save();
    if (st > 0) {                                                                // 김 (아래 깔고 탑을 위에)
      for (let i = 0; i < 18; i++) {
        const u = (t * 0.07 + i / 18) % 1, x = Math.sin(t * 0.3 + i * 1.7) * 24 + u * w * 0.5, y = -h - u * h * 0.95, r = w * 0.2 + u * w * 0.5;
        const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(226,230,236,${0.16 * st * Math.sin(u * Math.PI)})`); g.addColorStop(1, 'rgba(226,230,236,0)');
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
      }
    }
    ctx.globalAlpha *= Math.min(1, age / 0.4);
    ctx.fillStyle = 'rgba(14,17,22,0.6)'; ctx.beginPath(); ctx.moveTo(-w / 2, 0); ctx.bezierCurveTo(-w * 0.36, -h * 0.35, -w * 0.27, -h * 0.62, -w * 0.33, -h);
    ctx.lineTo(w * 0.33, -h); ctx.bezierCurveTo(w * 0.27, -h * 0.62, w * 0.36, -h * 0.35, w / 2, 0); ctx.closePath(); ctx.fill();   // 한 번에 이어진 테두리로 채움 (쐐기 없음)
    ctx.save(); ctx.beginPath(); ctx.rect(-w, -h * p - 4, w * 2, h * p + 10); ctx.clip();       // 아래에서 위로 그려짐
    ctx.strokeStyle = it.color || 'rgba(214,226,236,0.95)'; ctx.lineWidth = 5; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(200,220,236,0.5)'; ctx.lineCap = 'round';
    ctx.beginPath(); side(-1); ctx.stroke(); ctx.beginPath(); side(1); ctx.stroke();
    ctx.lineWidth = 1.6; ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(214,226,236,0.28)';
    [0.12, 0.3, 0.5, 0.7, 0.88].forEach((v) => { const hw = v < 0.62 ? M.lerp(w / 2, w * 0.27, v / 0.62) : M.lerp(w * 0.27, w * 0.33, (v - 0.62) / 0.38); ctx.beginPath(); ctx.ellipse(0, -h * v, hw, hw * 0.1, 0, 0, Math.PI); ctx.stroke(); });
    ctx.strokeStyle = 'rgba(214,226,236,0.22)';                                   // 오른쪽 그늘 빗금 (몸통 곡선을 따라)
    [0.55, 0.68, 0.8, 0.9].forEach((f) => { ctx.beginPath(); ctx.moveTo(f * w / 2, 0); ctx.bezierCurveTo(f * w * 0.36, -h * 0.35, f * w * 0.27, -h * 0.62, f * w * 0.33, -h); ctx.stroke(); });
    ctx.restore();
    if (p >= 1) { ctx.strokeStyle = 'rgba(214,226,236,0.9)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(0, -h, w * 0.33, w * 0.05, 0, 0, TAU); ctx.stroke(); }
    const gb = ctx.createRadialGradient(0, 0, 0, 0, 0, w * 0.9); gb.addColorStop(0, `rgba(255,210,140,${0.18 * p})`); gb.addColorStop(1, 'rgba(255,210,140,0)');   // 바닥의 따뜻한 불빛
    ctx.fillStyle = gb; ctx.fillRect(-w, -w * 0.4, w * 2, w * 0.6);
    ctx.restore();
  };
  X.SELF.nx_tower = 0.01;
})();
