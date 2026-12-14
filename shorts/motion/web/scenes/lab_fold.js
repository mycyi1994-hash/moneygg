// scenes/lab_fold.js — Mystery Lab EP.06 '종이 42번 접으면 달까지' 그림들 (M.LAB.V 에 등록)
// tower: 접은 두께 기둥 + 카메라 줌아웃(부르즈 할리파·에베레스트·우주 경계·달·태양) · fold: 옆에서 본 종이 접기
// formula · curve(2^n 그래프) · halves(마지막 한 번 = 절반) · record(기네스 12번) · unroll(휴지 1.2km) · paperlen · cta
'use strict';
(() => {
  const X = M.LAB, C = X.C, V = X.V, P = X.L.P;
  const H0 = 1e-4;                                   // 종이 한 장 0.1mm (m)
  const LY = 9.4607e15;                              // 1광년 (m)
  const lenLy = (m) => (m >= 1e9 * LY ? `${X.num(m / LY / 1e9, 0)} billion light-years`
    : m >= 1e6 * LY ? `${X.num(m / LY / 1e6, 1)} million light-years`
      : m >= 0.1 * LY ? `${X.num(m / LY, m < 10 * LY ? 1 : 0)} light-years` : X.len(m));
  const hOf = (n) => H0 * Math.pow(2, n);
  const GY = 1180, TOP = 620, TX = 560;              // 땅 높이 · 기둥 꼭대기까지 px · 기둥 x
  // 비트 안에서 n 이 n0→n1 로 변함 (ramp = 비트 안 시각 [시작, 끝], 파이썬이 효과음 시각 계산에 같은 식 사용)
  function nAt(v, t, b) {
    const n = Array.isArray(v.n) ? v.n : [v.n, v.n];
    const dur = b.t1 - b.t0;
    const r = v.ramp || [0.15, Math.max(0.55, dur - 0.45)];
    return n[0] + (n[1] - n[0]) * M.ease.inOutCubic(M.seg(t - b.t0, r[0], r[1]));
  }
  function readout(ctx, n, x, y, o = {}) {
    const k = Math.floor(n + 1e-6);                  // 숫자와 두께가 늘 같은 접은 횟수를 가리키게
    X.serif(ctx, o.label || 'folds', x, y, { size: 38, italic: true, color: C.dim });
    X.math(ctx, String(k), x, y + 122, { size: 128, glow: 'rgba(140,220,255,0.55)', blur: 26 });
    if (o.value !== false) X.serif(ctx, lenLy(hOf(k)), x, y + 192, { size: 50, color: C.yel, glow: 'rgba(255,210,58,0.35)', maxW: 440 });
  }
  // n 이 nStar 를 지나는 시각 (비트 안 이징을 거꾸로 풂) — 랜드마크를 넘는 순간 번쩍이게
  function tAtN(v, b, nStar) {
    const n = Array.isArray(v.n) ? v.n : [v.n, v.n];
    if (n[0] === n[1] || nStar <= Math.min(n[0], n[1]) || nStar > Math.max(n[0], n[1])) return null;
    const dur = b.t1 - b.t0, r = v.ramp || [0.15, Math.max(0.55, dur - 0.45)];
    const f = (nStar - n[0]) / (n[1] - n[0]);
    let lo = 0, hi = 1;
    for (let i = 0; i < 30; i++) { const mid = (lo + hi) / 2; if (M.ease.inOutCubic(mid) < f) lo = mid; else hi = mid; }
    return b.t0 + r[0] + (r[1] - r[0]) * lo;
  }
  function ring(ctx, x, y, age, o = {}) {                // 넘는 순간 퍼지는 고리
    if (age == null || age < 0 || age > 0.7) return;
    const k = M.ease.outCubic(age / 0.7);
    ctx.save(); ctx.globalAlpha *= 1 - k;
    ctx.strokeStyle = o.color || C.yel; ctx.lineWidth = 6 * (1 - k) + 1.5; ctx.shadowColor = o.color || C.yel; ctx.shadowBlur = 20;
    ctx.beginPath(); ctx.arc(x, y, (o.r0 || 20) + 150 * k, 0, Math.PI * 2); ctx.stroke();
    ctx.restore();
  }
  const fadeSize = (hpx, lo = 8, hi = 30, top = 820, gone = 1000) => M.seg(hpx, lo, hi) * (1 - M.seg(hpx, top, gone));

  // ---------------------------------------------------------------- 랜드마크
  function burj(ctx, x, h, a) {                      // 부르즈 할리파 실루엣 (계단식으로 가늘어지는 탑)
    const w = Math.max(6, h * 0.16);
    ctx.save(); ctx.globalAlpha *= a;
    ctx.beginPath();
    const steps = [[1, 0], [0.82, 0.22], [0.62, 0.44], [0.42, 0.64], [0.24, 0.8], [0.08, 0.9], [0.02, 1]];
    ctx.moveTo(x - w / 2, GY);
    steps.forEach(([k, f]) => { ctx.lineTo(x - (w / 2) * k, GY - h * f); });
    steps.slice().reverse().forEach(([k, f]) => { ctx.lineTo(x + (w / 2) * k, GY - h * f); });
    ctx.lineTo(x + w / 2, GY); ctx.closePath();
    ctx.fillStyle = 'rgba(79,220,255,0.10)'; ctx.fill();
    ctx.strokeStyle = M.rgba(C.cyan, 0.75); ctx.lineWidth = 3; ctx.shadowColor = C.cyan; ctx.shadowBlur = 10; ctx.stroke();
    ctx.restore();
  }
  function everest(ctx, x, h, a) {                   // 에베레스트 (울퉁불퉁한 능선 삼각형)
    const hw = Math.min(200, h * 1.25);
    const pts = [[-1, 0], [-0.62, 0.38], [-0.48, 0.33], [-0.2, 0.78], [0, 1], [0.16, 0.84], [0.3, 0.9], [0.62, 0.42], [0.72, 0.47], [1, 0]];
    ctx.save(); ctx.globalAlpha *= a;
    ctx.beginPath();
    pts.forEach(([u, f], i) => (i ? ctx.lineTo : ctx.moveTo).call(ctx, x + u * hw, GY - h * f));
    ctx.closePath();
    ctx.fillStyle = 'rgba(79,220,255,0.10)'; ctx.fill();
    ctx.strokeStyle = M.rgba(C.cyan, 0.75); ctx.lineWidth = 3; ctx.shadowColor = C.cyan; ctx.shadowBlur = 10; ctx.stroke();
    ctx.restore();
  }
  function label2(ctx, name, val, x, y, a, col = C.sub, align = 'center') {
    X.serif(ctx, name, x, y - 40, { size: 34, italic: true, color: col, alpha: a, align });
    X.serif(ctx, val, x, y, { size: 32, color: C.text, alpha: a, align });
  }
  const MARKS = [
    { key: 'burj', h: 828, x: 800, name: 'Burj Khalifa', val: '828 m', draw: burj },
    { key: 'everest', h: 8849, x: 820, name: 'Mount Everest', val: '8,849 m', draw: everest },
    { key: 'space', h: 1e5, name: 'edge of space', val: '100 km', line: true },
    { key: 'moon', h: 384400e3, name: 'Moon', val: '384,400 km', body: { r: 1737.4e3, min: 36, color: '#e8eef8', glow: 'rgba(220,235,255,0.7)' } },
    { key: 'sun', h: 149.6e9, name: 'Sun', val: '149.6 million km', body: { r: 696e6, min: 56, color: '#ffd23a', glow: 'rgba(255,190,40,0.9)' } },
    { key: 'star', h: 4.24 * LY, name: 'nearest star', val: '4.24 light-years', body: { r: 1e8, min: 16, color: '#fff3c4', glow: 'rgba(255,230,150,0.95)', star: true } },
    { key: 'universe', h: 93e9 * LY, name: 'observable universe', val: '93 billion light-years across', ring: true },
  ];

  // ---------------------------------------------------------------- tower: 접을수록 두꺼워지는 기둥 + 줌아웃
  // grow: 카메라는 n1(달이 보이는 거리)에 고정하고 기둥만 땅에서 쭉 솟음 — 첫 화면부터 지구·달이 다 보이게
  const growAt = (v, t, b) => (v.grow === 'start' ? 0 : M.ease.inOutCubic(M.seg(t - b.t0, v.ramp[0], v.ramp[1])));
  V.tower = (ctx, v, gage, t, b) => {
    const gr = v.grow ? growAt(v, t, b) : null;
    const n = gr != null ? v.n[1] : nAt(v, t, b), ncam = gr != null ? v.n[1] : nAt(v, t - 0.12, b);
    const s = Math.min(TOP / hOf(ncam), (GY - P.y - 70) / hOf(n));   // 1m 당 px (꼭대기는 늘 패널 안)
    const hpx = hOf(n) * s * (gr == null ? 1 : gr);
    // 지구 (가까우면 평평한 땅, 멀어지면 둥근 행성)
    const R = 6.371e6 * s;
    if (R > 6000) {
      const g = ctx.createLinearGradient(0, GY, 0, P.y + P.h);
      g.addColorStop(0, 'rgba(43,159,208,0.22)'); g.addColorStop(1, 'rgba(43,159,208,0)');
      ctx.fillStyle = g; ctx.fillRect(P.x, GY, P.w, P.y + P.h - GY);
      X.glowLine(ctx, P.x, GY, P.x + P.w, GY, { color: C.cyan2, w: 3, blur: 10 });
    } else {
      const r = Math.max(R, 30);
      ctx.save();
      const g = ctx.createRadialGradient(TX - r * 0.3, GY + r * 0.6, r * 0.1, TX, GY + r, r);
      g.addColorStop(0, '#2f7fd6'); g.addColorStop(1, '#0d2a55');
      ctx.fillStyle = g; ctx.shadowColor = 'rgba(79,170,255,0.8)'; ctx.shadowBlur = 24;
      ctx.beginPath(); ctx.arc(TX, GY + r, r, 0, Math.PI * 2); ctx.fill();
      ctx.restore();
      if (r < 400) X.serif(ctx, 'Earth', TX + r + 18, GY + r + 12, { size: 34, italic: true, color: C.sub, align: 'left', alpha: M.seg(400 - r, 0, 200) });
    }
    // 랜드마크
    MARKS.forEach((m) => {
      const hl = m.h * s;
      let tc = gr == null ? tAtN(v, b, Math.log2(m.h / H0)) : null;
      if (gr != null && v.grow !== 'start' && m.h < hOf(n)) {             // 솟는 기둥 끝이 랜드마크에 닿는 순간
        let lo = 0, hi = 1;
        for (let i = 0; i < 30; i++) { const mid = (lo + hi) / 2; if (M.ease.inOutCubic(mid) < m.h / hOf(n)) lo = mid; else hi = mid; }
        tc = b.t0 + v.ramp[0] + (v.ramp[1] - v.ramp[0]) * lo;
      }
      const pa = tc == null ? null : t - tc;
      if (m.draw) {
        const a = fadeSize(hl);
        if (a <= 0) return;
        m.draw(ctx, m.x, hl, a);
        ring(ctx, m.x, GY - hl, pa);
        label2(ctx, m.name, m.val, m.x, GY - hl - 22, a * M.seg(hl, 60, 130));   // 작아지면 이름표부터 사라짐
      } else if (m.ring) {                            // 관측 가능한 우주: 지름 = h, 기둥 옆에 크기 비교
        const R = hl / 2, a = M.seg(R, 30, 80) * (1 - M.seg(R, 400, 470));
        if (a <= 0) return;
        const cy = GY - R;
        ctx.save(); ctx.globalAlpha *= a; ctx.globalCompositeOperation = 'lighter';
        const r = M.rng(9);
        for (let i = 0; i < 420; i++) {
          const ang = r() * Math.PI * 2, d = Math.sqrt(r()) * R * 0.97;
          const cl = Math.sin(ang * 5 + d * 0.05) > 0.2 ? 1 : 0.35;     // 실처럼 뭉친 은하단
          ctx.fillStyle = r() < 0.5 ? 'rgba(170,140,255,0.55)' : 'rgba(110,210,255,0.5)';
          ctx.globalAlpha = a * cl;
          ctx.beginPath(); ctx.arc(TX + Math.cos(ang) * d, cy + Math.sin(ang) * d, 1.2 + r() * 1.6, 0, Math.PI * 2); ctx.fill();
        }
        ctx.restore();
        ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = C.pink; ctx.lineWidth = 4; ctx.shadowColor = C.pink; ctx.shadowBlur = 24;
        ctx.beginPath(); ctx.arc(TX, cy, R, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
        ring(ctx, TX, cy - R, pa, { color: C.pink });
        label2(ctx, m.name, m.val, P.w - 40, Math.max(P.y + 215, cy - R + 10), a, C.pink, 'right');
      } else if (m.line) {
        const y = GY - hl, a = fadeSize(hl, 10, 40, 760, 840);
        if (a <= 0) return;
        X.glowLine(ctx, 380, y, P.w - 20, y, { color: C.pink, w: 3, dash: [16, 12], blur: 8, alpha: a });
        ring(ctx, TX, y, pa, { color: C.pink });
        const ly = y < P.y + 210 ? y + 82 : y - 14;     // 위쪽이면 선 아래에 (진행 링과 안 겹치게)
        X.serif(ctx, m.name, P.w - 40, ly - 38, { size: 34, italic: true, color: C.pink, align: 'right', alpha: a });
        X.serif(ctx, m.val, P.w - 40, ly, { size: 32, color: C.text, align: 'right', alpha: a });
      } else {
        const y = GY - hl, a = fadeSize(hl, 30, 90, 800, 870);
        if (a <= 0) return;
        const r = Math.max(m.body.r * s, m.body.min);
        ctx.save(); ctx.globalAlpha *= a;
        ctx.shadowColor = m.body.glow; ctx.shadowBlur = r * 1.2;
        ctx.fillStyle = m.body.color; ctx.beginPath(); ctx.arc(TX, y, r, 0, Math.PI * 2); ctx.fill();
        if (m.body.star) {                              // 별빛 십자
          ctx.strokeStyle = m.body.color; ctx.lineWidth = 2;
          [[1, 0], [0, 1]].forEach(([dx, dy]) => { ctx.beginPath(); ctx.moveTo(TX - dx * 70, y - dy * 70); ctx.lineTo(TX + dx * 70, y + dy * 70); ctx.stroke(); });
        }
        ctx.restore();
        ring(ctx, TX, y, pa, { r0: r, color: m.key === 'sun' ? C.yel : '#ffffff' });
        label2(ctx, m.name, m.val, TX + r + 24, y + 16, a, m.key === 'sun' ? C.yel : C.sub, 'left');
      }
    });
    // 오른쪽 자 (선택)
    if (v.ruler) {
      const ideal = hOf(ncam) / 3, e = Math.pow(10, Math.floor(Math.log10(ideal)));
      const step = [1, 2, 5, 10].map((k) => k * e).filter((x) => x <= ideal).pop();
      for (let k = 1; k < 8; k++) {
        const y = GY - k * step * s;
        if (y < P.y + 110) break;
        X.glowLine(ctx, P.w - 60, y, P.w - 30, y, { color: C.dim, w: 3, blur: 0 });
        X.serif(ctx, X.len(k * step), P.w - 74, y + 11, { size: 30, color: C.dim, align: 'right' });
      }
    }
    // 기둥 (접은 종이 두께)
    ctx.save();
    const g = ctx.createLinearGradient(0, GY, 0, GY - hpx);
    g.addColorStop(0, M.rgba(C.cyan, 0.95)); g.addColorStop(1, M.rgba(C.cyan, 0.75));
    ctx.fillStyle = g; ctx.shadowColor = C.cyan; ctx.shadowBlur = 26;
    ctx.fillRect(TX - 9, GY - hpx, 18, hpx);
    ctx.restore();
    // 빠르게 솟을 때 속도선
    const spd = gr != null ? (gr - growAt(v, t - 0.04, b)) / 0.04 * 12 : (nAt(v, t, b) - nAt(v, t - 0.04, b)) / 0.04;
    if (spd > 2) {
      const a = M.clamp((spd - 2) / 10) * 0.8, r = M.rng(Math.floor(t * 30));
      for (let i = 0; i < 9; i++) {
        const x = TX + (r() - 0.5) * 300, y0 = P.y + r() * (GY - P.y), len = 80 + r() * 260;
        X.glowLine(ctx, x, y0, x, y0 + len, { color: C.cyan, w: 2, blur: 8, alpha: a * (0.4 + 0.6 * r()) });
      }
    }
    X.glowDot(ctx, TX, GY - hpx, 10, { color: C.yel, blur: 26 });
    readout(ctx, v.fixed == null ? n : v.fixed, 250, 600);
    if (v.q) {                                          // 수수께끼 물음표
      const qa = M.ease.outBack(M.seg(t - b.t0, 0.1, 0.45));
      ctx.save(); ctx.translate(800, 860); ctx.scale(qa, qa); ctx.rotate(0.08 * Math.sin(t * 3));
      X.serif(ctx, '?', 0, 70, { size: 260, color: C.pink, glow: 'rgba(255,79,139,0.8)', blur: 40 });
      ctx.restore();
    }
  };

  // ---------------------------------------------------------------- fold: 옆에서 본 종이 접기 (오른쪽 절반이 넘어와 겹침)
  V.fold = (ctx, v, gage, t, b) => {
    const f = nAt(v, t, b);
    const k = Math.floor(f + 1e-6), p = f - k > 1e-4 ? f - k : 0;
    const rot = M.ease.inOutCubic(M.seg(p, 0, 0.72)), zoom = M.ease.inOutCubic(M.seg(p, 0.72, 1));
    const L0 = 2 ** k, Wd = 600, sp = 14, cx = 520, yb = 1090;
    const grow = v.instant ? 1 : M.ease.outCubic(M.seg(gage, 0, 0.5));
    const o = { color: C.cyan, w: 5, blur: 14 };
    let layers, top, right;
    if (p > 0 && rot < 1) {
      for (let i = 0; i < L0; i++) X.glowLine(ctx, cx - Wd / 2, yb - i * sp, cx, yb - i * sp, o);
      const yp = yb - (L0 - 1) * sp - sp / 2, phi = -Math.PI * rot, co = Math.cos(phi), si = Math.sin(phi);
      const r = (x, y) => [cx + (x - cx) * co - (y - yp) * si, yp + (x - cx) * si + (y - yp) * co];
      for (let i = 0; i < L0; i++) {
        const y = yb - i * sp, [x1, y1] = r(cx, y), [x2, y2] = r(cx + Wd / 2, y);
        X.glowLine(ctx, x1, y1, x2, y2, { ...o, color: M.mixHex(C.cyan, C.yel, Math.sin(rot * Math.PI) * 0.6) });
      }
      layers = L0; top = yb - (L0 - 1) * sp; right = cx;
    } else {
      layers = p > 0 ? 2 * L0 : L0;
      const z = p > 0 ? zoom : 1;
      const w = (p > 0 ? Wd * (0.5 + 0.5 * z) : Wd) * grow;
      const ccx = p > 0 ? (cx - Wd / 4) * (1 - z) + cx * z : cx;
      for (let i = 0; i < layers; i++) X.glowLine(ctx, ccx - w / 2, yb - i * sp, ccx + w / 2, yb - i * sp, o);
      top = yb - (layers - 1) * sp; right = ccx + w / 2;
    }
    const cnt = k + (p >= 0.72 ? 1 : 0);
    // 두께 표시 (오른쪽 괄호)
    if (grow > 0.95 && !(p > 0 && rot < 1)) {
      const bx = right + 34, y0 = top - 10, y1 = yb + 10;
      ctx.save(); ctx.strokeStyle = C.yel; ctx.lineWidth = 3; ctx.shadowColor = C.yel; ctx.shadowBlur = 8;
      ctx.beginPath(); ctx.moveTo(bx - 12, y0); ctx.lineTo(bx, y0); ctx.lineTo(bx, y1); ctx.lineTo(bx - 12, y1); ctx.stroke();
      ctx.restore();
      X.serif(ctx, X.len(hOf(cnt)), bx + 22, (y0 + y1) / 2 + 16, { size: 46, color: C.yel, align: 'left', maxW: P.w - bx - 34 });
    }
    if (v.readout !== false) readout(ctx, cnt, 540, 590, { value: false });
    if (v.layers) X.serif(ctx, `${layers} layer${layers > 1 ? 's' : ''}`, 540, 1170, { size: 36, italic: true, color: C.sub, alpha: grow });
  };

  // ---------------------------------------------------------------- formula: 수식 + 줄줄이 예시
  V.formula = (ctx, v, gage) => {
    const a = v.instant ? 1 : M.ease.outCubic(M.seg(gage, 0, 0.4));
    X.math(ctx, v.main, 540, 660, { size: 92, glow: 'rgba(120,220,255,0.55)', alpha: a, maxW: 960 });
    (v.rows || []).forEach((r, i) => {
      const d0 = 0.35 + i * 0.3, ra = M.seg(gage, d0, d0 + 0.25);
      X.math(ctx, r, 470, 810 + i * 100, { size: 60, alpha: ra, color: i === v.hl ? C.yel : '#fff' });
      if (i > 0) X.math(ctx, '\\times 2', 820, 760 + i * 100, { size: 44, alpha: ra, color: C.pink });
    });
  };

  // ---------------------------------------------------------------- curve: 접은 횟수 → 두께 (선형 눈금이라 끝에서 폭발)
  V.curve = (ctx, v, gage, t, b) => {
    const x0 = 170, x1 = 960, y0 = 1130, y1 = 620, N = v.nmax || 42, Y = v.ymax || 4.5e8;
    const px = (n) => x0 + (x1 - x0) * (n / N), py = (h) => y0 - (y0 - y1) * (h / Y);
    const a = v.instant ? 1 : M.seg(gage, 0, 0.3);
    ctx.save(); ctx.globalAlpha *= a;
    ctx.strokeStyle = M.rgba(C.sub, 0.5); ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x0, y1 - 30); ctx.lineTo(x0, y0); ctx.lineTo(x1 + 20, y0); ctx.stroke();
    [0, 10, 20, 30, 40].forEach((n) => X.serif(ctx, String(n), px(n), y0 + 44, { size: 30, color: C.dim }));
    X.serif(ctx, 'folds', (x0 + x1) / 2, y0 + 92, { size: 32, italic: true, color: C.dim });
    [[2e8, '200,000 km'], [4e8, '400,000 km']].forEach(([h, s]) => {
      X.glowLine(ctx, x0, py(h), x1, py(h), { color: 'rgba(160,190,230,0.12)', w: 2, blur: 0 });
      X.serif(ctx, s, x0 + 12, py(h) - 12, { size: 30, color: C.dim, align: 'left' });
    });
    X.glowLine(ctx, x0, py(384400e3), x1, py(384400e3), { color: C.pink, w: 2, dash: [12, 10], blur: 0, alpha: 0.8 });
    X.serif(ctx, 'Moon', x0 + 12, py(384400e3) + 40, { size: 30, italic: true, color: C.pink, align: 'left' });
    ctx.restore();
    const ne = nAt({ n: [0, N], ramp: v.ramp }, t, b);
    ctx.save();
    ctx.strokeStyle = C.cyan; ctx.lineWidth = 6; ctx.lineJoin = 'round'; ctx.shadowColor = C.cyan; ctx.shadowBlur = 16;
    ctx.beginPath();
    for (let n = 0; n <= ne + 1e-9; n += 0.1) (n ? ctx.lineTo : ctx.moveTo).call(ctx, px(n), py(hOf(n)));
    ctx.lineTo(px(ne), py(hOf(ne)));
    ctx.stroke(); ctx.restore();
    (v.marks || []).forEach((m) => {
      const ma = M.seg(ne, m.n, m.n + 1.5);
      if (ma <= 0) return;
      X.glowDot(ctx, px(m.n), py(hOf(m.n)), 9, { color: C.cyan, alpha: ma });
      X.serif(ctx, m.text, px(m.n), py(hOf(m.n)) - 40, { size: 32, color: C.sub, alpha: ma });
    });
    X.glowDot(ctx, px(ne), py(hOf(ne)), 11, { color: C.yel, blur: 24 });
    const la = M.seg(ne, N - 1, N);
    if (la > 0) {
      X.math(ctx, `n = ${N}`, px(N) - 30, py(hOf(N)) + 52, { size: 40, color: C.yel, align: 'right', alpha: la });
      X.serif(ctx, X.len(hOf(N)), px(N) - 30, py(hOf(N)) + 98, { size: 40, color: C.yel, align: 'right', alpha: la });
    }
  };

  // ---------------------------------------------------------------- halves: 마지막 한 번 = 전체의 절반
  V.halves = (ctx, v, gage) => {
    const bx = 470, bw = 110, yb = 1180, yt = 600, mid = (yb + yt) / 2;
    const k1 = M.ease.outCubic(M.seg(gage, 0.05, 0.75)), k2 = M.ease.outCubic(M.seg(gage, 0.95, 1.7));
    ctx.save();
    ctx.shadowColor = C.cyan; ctx.shadowBlur = 22; ctx.fillStyle = M.rgba(C.cyan, 0.9);
    ctx.fillRect(bx - bw / 2, yb - (yb - mid) * k1, bw, (yb - mid) * k1);
    ctx.shadowColor = C.yel; ctx.fillStyle = M.rgba(C.yel, 0.92);
    ctx.fillRect(bx - bw / 2, mid - (mid - yt) * k2, bw, (mid - yt) * k2);
    ctx.restore();
    X.glowLine(ctx, P.x, yb, P.w, yb, { color: C.cyan2, w: 3, blur: 10 });
    const h41 = X.len(hOf(v.n - 1));
    X.serif(ctx, `first ${v.n - 1} folds`, bx + 100, (yb + mid) / 2 - 8, { size: 38, italic: true, color: C.sub, align: 'left', alpha: M.seg(gage, 0.4, 0.7) });
    X.serif(ctx, h41, bx + 100, (yb + mid) / 2 + 42, { size: 42, color: C.cyan, align: 'left', alpha: M.seg(gage, 0.4, 0.7) });
    X.serif(ctx, `fold ${v.n} alone`, bx + 100, (mid + yt) / 2 - 8, { size: 38, italic: true, color: C.yel, align: 'left', alpha: M.seg(gage, 1.3, 1.6) });
    X.serif(ctx, `+ ${h41}`, bx + 100, (mid + yt) / 2 + 42, { size: 42, color: C.yel, align: 'left', alpha: M.seg(gage, 1.3, 1.6) });
    X.math(ctx, `2^{${v.n - 1}} + 2^{${v.n - 1}} = 2^{${v.n}}`, 90, 565, { size: 58, align: 'left', alpha: M.seg(gage, 1.6, 1.9), glow: 'rgba(120,220,255,0.45)' });
  };

  // ---------------------------------------------------------------- record: 기네스 12번 (점 12개 원)
  V.record = (ctx, v, gage) => {
    const cx = 540, cy = 870, R = 250, n = v.n || 12;
    for (let i = 0; i < n; i++) {
      const a = -Math.PI / 2 + (i / n) * Math.PI * 2, d0 = 0.1 + i * 0.09;
      const k = M.ease.outBack(M.seg(gage, d0, d0 + 0.25));
      if (k <= 0) continue;
      X.glowDot(ctx, cx + R * Math.cos(a), cy + R * Math.sin(a), 15 * k, { color: C.cyan, blur: 26 });
    }
    const na = M.seg(gage, 0.1, 0.4);
    X.math(ctx, String(Math.round(n * M.ease.outCubic(M.seg(gage, 0.1, 0.1 + n * 0.09)))), cx, cy + 40, { size: 190, alpha: na, glow: 'rgba(140,220,255,0.5)', blur: 30 });
    X.serif(ctx, 'folds', cx, cy + 112, { size: 42, italic: true, color: C.dim, alpha: na });
    X.serif(ctx, v.label || 'Guinness world record', cx, P.y + 118, { size: 40, italic: true, color: C.yel, alpha: M.seg(gage, 0.3, 0.6) });
  };

  // ---------------------------------------------------------------- unroll: 휴지가 지그재그로 화면을 채우며 길이 카운트
  V.unroll = (ctx, v, gage, t, b) => {
    const rows = 7, x0 = 120, x1 = 960, ytop = 680, gap = 70, rowL = x1 - x0;
    const turn = (gap * Math.PI) / 2, total = rows * rowL + (rows - 1) * turn;
    const dur = b.t1 - b.t0;
    const k = M.ease.inOutSine(M.seg(gage, 0.15, Math.max(0.6, dur - 0.5)));
    let left = total * k;
    ctx.save();
    ctx.strokeStyle = C.cyan; ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.shadowColor = C.cyan; ctx.shadowBlur = 16;
    ctx.beginPath();
    let x = x0, y = ytop;
    ctx.moveTo(x, y);
    for (let r = 0; r < rows && left > 0; r++) {
      const dir = r % 2 ? -1 : 1, seg = Math.min(left, rowL);
      x += dir * seg; ctx.lineTo(x, y); left -= seg;
      if (left <= 0 || r === rows - 1) break;
      const a = Math.min(1, left / turn), cxp = x, cyp = y + gap / 2;
      const a0 = -Math.PI / 2, a1 = a0 + dir * Math.PI * a;
      ctx.arc(cxp, cyp, gap / 2, a0, a1, dir < 0);
      left -= turn * a;
      x = cxp + (gap / 2) * Math.cos(a1); y = cyp + (gap / 2) * Math.sin(a1);
    }
    ctx.stroke(); ctx.restore();
    X.glowDot(ctx, x, y, 12, { color: C.yel, blur: 22 });
    X.math(ctx, `${X.num(Math.round(v.meters * k))}\\,\\text{m}`, 540, 610, { size: 84, color: C.yel, glow: 'rgba(255,210,58,0.4)' });
    X.serif(ctx, v.label || 'of tissue paper', 540, 1200, { size: 38, italic: true, color: C.sub });
  };

  // ---------------------------------------------------------------- paperlen: 접을수록 필요한 종이 길이 (약 4배씩)
  V.paperlen = (ctx, v, gage) => {
    X.math(ctx, v.formula, 540, 600, { size: 66, glow: 'rgba(120,220,255,0.45)', alpha: M.seg(gage, 0, 0.3), maxW: 960 });
    const rows = v.rows, max = Math.max(...rows.map((r) => r.m)), bx = 250, bw = 700;
    rows.forEach((r, i) => {
      const y = 720 + i * 110, d0 = 0.3 + i * 0.32;
      const k = M.ease.outCubic(M.seg(gage, d0, d0 + 0.45));
      const a = M.seg(gage, d0, d0 + 0.12);
      if (a <= 0) return;
      X.math(ctx, `n = ${r.n}`, bx - 30, y + 18, { size: 44, align: 'right', alpha: a, color: i === rows.length - 1 ? C.yel : '#fff' });
      const w = Math.max(6, (bw * r.m) / max) * k;
      ctx.save(); ctx.globalAlpha *= a;
      ctx.shadowColor = C.cyan; ctx.shadowBlur = 14; ctx.fillStyle = i === rows.length - 1 ? C.yel : C.cyan;
      ctx.beginPath(); ctx.roundRect(bx, y - 22, w, 44, 10); ctx.fill();
      ctx.restore();
      const lab = r.m < 100 ? `${X.num(r.m, 1)} m` : `${X.num(r.m)} m`;
      const lx = w > 360 ? bx + w - 16 : bx + w + 18;
      X.serif(ctx, lab, lx, y + 14, { size: 38, align: w > 360 ? 'right' : 'left', color: w > 360 ? '#0b1020' : '#fff', alpha: M.seg(gage, d0 + 0.3, d0 + 0.5) });
      if (i > 0) X.math(ctx, '\\times 4', bx - 30, y - 42, { size: 34, align: 'right', color: C.pink, alpha: M.seg(gage, d0 + 0.3, d0 + 0.5) });
    });
    X.serif(ctx, v.note || '', 540, 1180, { size: 32, italic: true, color: C.dim, alpha: M.seg(gage, 1.2, 1.5) });
  };

  // ---------------------------------------------------------------- galaxy: 필요한 종이 길이 → 은하보다 길다
  const gallivan = (n) => (Math.PI * H0 / 6) * (Math.pow(2, n) + 4) * (Math.pow(2, n) - 1);
  const GAL = (() => {                               // 나선팔 2개 + 흩뿌린 별 (고정 난수)
    const r = M.rng(77), pts = [];
    for (let i = 0; i < 2200; i++) {
      const arm = i % 2, d = Math.pow(r(), 0.65);
      const spread = (r() - 0.5) * (0.65 - 0.35 * d);
      pts.push({ a: arm * Math.PI + d * 4.6 + spread, r: Math.max(0.02, d + (r() - 0.5) * 0.06), s: 0.7 + r() * 1.9, c: r() });
    }
    return pts;
  })();
  function galaxy(ctx, cx, cy, R, t, a) {
    ctx.save(); ctx.globalAlpha *= a; ctx.globalCompositeOperation = 'lighter';
    const core = ctx.createRadialGradient(cx, cy, 0, cx, cy, R * 0.5);
    core.addColorStop(0, 'rgba(255,240,210,0.95)'); core.addColorStop(0.25, 'rgba(255,190,120,0.35)'); core.addColorStop(1, 'rgba(120,90,255,0)');
    ctx.fillStyle = core; ctx.beginPath(); ctx.ellipse(cx, cy, R * 0.5, R * 0.5 * 0.5, 0, 0, Math.PI * 2); ctx.fill();
    const rot = t * 0.06;
    GAL.forEach((p) => {
      const ang = p.a + rot, x = cx + Math.cos(ang) * p.r * R, y = cy + Math.sin(ang) * p.r * R * 0.5;
      ctx.fillStyle = p.c < 0.5 ? 'rgba(110,210,255,0.75)' : p.c < 0.8 ? 'rgba(170,140,255,0.7)' : 'rgba(255,170,220,0.7)';
      ctx.beginPath(); ctx.arc(x, y, p.s, 0, Math.PI * 2); ctx.fill();
    });
    ctx.restore();
  }
  V.galaxy = (ctx, v, gage, t, b) => {
    const cx = 540, cy = 900, age = t - b.t0;
    if (v.stage === 'teaser') {                      // 맛보기: 은하를 가로지르는 종이 띠 + 물음표
      const g = M.ease.outCubic(M.seg(gage, 0, 0.5));
      galaxy(ctx, cx, cy, 300 * (0.6 + 0.4 * g), t, g);
      const sk = M.ease.inOutCubic(M.seg(age, 0.1, 0.7)), half = 300 * (v.stripLy / v.galaxyLy);
      if (sk > 0) X.glowLine(ctx, cx - half * sk, cy, cx + half * sk, cy, { color: C.yel, w: 7, blur: 22 });
      X.serif(ctx, 'your paper?', cx, cy - 190, { size: 46, italic: true, color: C.yel, alpha: M.seg(age, 0.4, 0.7) });
      const qa = M.ease.outBack(M.seg(age, 0.5, 0.85));
      ctx.save(); ctx.translate(880, cy + 150); ctx.scale(qa, qa);
      X.serif(ctx, '?', 0, 60, { size: 200, color: C.pink, glow: 'rgba(255,79,139,0.8)', blur: 36 });
      ctx.restore();
      return;
    }
    if (v.stage === 'warp') {                        // 빛줄기 사이로 날아가며 길이 카운트
      const n = nAt({ n: v.n, ramp: v.ramp }, t, b), k = Math.floor(n + 1e-6);
      const spd = 0.4 + 2.6 * M.ease.inCubic(M.seg(age, 0, b.t1 - b.t0));
      const r = M.rng(5);
      for (let i = 0; i < 140; i++) {
        const ang = r() * Math.PI * 2, z0 = r(), z = (z0 + t * spd * 0.35) % 1;
        const d1 = 40 + Math.pow(z, 2.2) * 900, d2 = d1 * (1 + 0.12 * spd);
        X.glowLine(ctx, cx + Math.cos(ang) * d1, cy + Math.sin(ang) * d1 * 0.9, cx + Math.cos(ang) * d2, cy + Math.sin(ang) * d2 * 0.9,
          { color: i % 5 ? '#bfe9ff' : C.pink, w: 1 + 2 * z, blur: 6, alpha: 0.25 + 0.6 * z });
      }
      X.serif(ctx, 'paper needed', cx, 620, { size: 40, italic: true, color: C.sub });
      X.math(ctx, `n = ${k}`, cx, 730, { size: 96, glow: 'rgba(140,220,255,0.55)', blur: 26 });
      X.serif(ctx, lenLy(gallivan(k)), cx, 1140, { size: 66, color: C.yel, glow: 'rgba(255,210,58,0.45)', maxW: 980 });
      return;
    }
    // reveal: 은하 + 그보다 긴 종이 띠
    const g = M.ease.outCubic(M.seg(gage, 0, 0.9));
    const R = 320 * (0.35 + 0.65 * g);
    galaxy(ctx, cx, cy, R, t, M.seg(gage, 0, 0.4));
    const half = 320 * (v.stripLy / v.galaxyLy);
    const sk = M.ease.inOutCubic(M.seg(age, 0.15, 0.85));
    if (sk > 0) {
      X.glowLine(ctx, cx - half * sk, cy, cx + half * sk, cy, { color: C.yel, w: 7, blur: 22 });
      [-1, 1].forEach((sd) => X.glowLine(ctx, cx + sd * half * sk, cy - 22, cx + sd * half * sk, cy + 22, { color: C.yel, w: 5, blur: 12 }));
    }
    const la = M.seg(gage, 0.5, 0.8);
    X.math(ctx, `${X.num(v.stripLy)}`, cx, 625, { size: 120, color: C.yel, glow: 'rgba(255,210,58,0.6)', blur: 30, alpha: M.seg(age, 0.2, 0.4) });
    X.serif(ctx, 'light-years of paper', cx, 695, { size: 44, italic: true, color: C.yel, alpha: M.seg(age, 0.25, 0.5) });
    if (v.compare) {
      const ca = M.seg(age, 0.1, 0.4);
      X.glowLine(ctx, cx - 320, cy + 200, cx + 320, cy + 200, { color: C.sub, w: 3, blur: 0, alpha: ca });
      [-1, 1].forEach((sd) => X.glowLine(ctx, cx + sd * 320, cy + 184, cx + sd * 320, cy + 216, { color: C.sub, w: 3, blur: 0, alpha: ca }));
      X.serif(ctx, `Milky Way ≈ ${X.num(v.galaxyLy)} light-years`, cx, cy + 258, { size: 40, italic: true, color: C.sub, alpha: ca });
    } else {
      X.serif(ctx, 'Milky Way', cx + 250, cy - 150, { size: 36, italic: true, color: C.sub, alpha: la });
    }
    if (v.ask) {                                       // 공개 순간 댓글 질문 (따로 엔딩 장면 없이)
      const k = M.ease.outBack(M.seg(age, 0.3, 0.6));
      if (k > 0) {
        ctx.save(); ctx.translate(600, 1240); ctx.scale(k, k);
        ctx.font = '800 34px "Pretendard", sans-serif';
        const w = X.plain ? ctx.measureText(X.plain(v.ask)).width : 500;
        ctx.beginPath(); ctx.roundRect(-w / 2 - 28, -30, w + 56, 60, 30); ctx.fillStyle = C.pink; ctx.fill();
        X.rich(ctx, v.ask, 0, 12, { size: 34, weight: 800, color: '#ffffff' });
        ctx.restore();
      }
    }
  };

  // ---------------------------------------------------------------- press: 유압 프레스가 7번째에서 종이를 '펑'
  V.press = (ctx, v, gage, t, b) => {
    const cx = 540, base = 1130, age = t - b.t0, hit = v.hit || 1.0;
    const bw = 300, bh = 96, k = M.ease.inCubic(M.seg(age, 0.12, hit));
    const plate = M.lerp(P.y + 150, base - bh, k);              // 누르는 판의 아랫면
    const shake = age > hit ? Math.exp(-(age - hit) / 0.12) * 10 * Math.sin((age - hit) * 90) : 0;
    ctx.save(); ctx.translate(shake, 0);
    // 프레스 틀
    ctx.fillStyle = '#1b2440'; ctx.strokeStyle = M.rgba(C.cyan, 0.5); ctx.lineWidth = 3;
    [[cx - 300, P.y + 110, 46, base - P.y - 110], [cx + 254, P.y + 110, 46, base - P.y - 110], [cx - 300, P.y + 110, 600, 40]]
      .forEach(([x, y, w, h]) => { ctx.fillRect(x, y, w, h); ctx.strokeRect(x, y, w, h); });
    ctx.fillStyle = '#26345c'; ctx.fillRect(cx - 16, P.y + 150, 32, plate - 40 - P.y - 150);   // 피스톤
    ctx.fillStyle = '#33467a'; ctx.fillRect(cx - 220, plate - 40, 440, 40); ctx.strokeRect(cx - 220, plate - 40, 440, 40);
    X.glowLine(ctx, P.x, base, P.w, base, { color: C.cyan2, w: 3, blur: 10 });
    // 종이 뭉치 (64겹) — 터지기 전까지
    if (age < hit) {
      const sq = 1 - 0.15 * M.seg(age, hit - 0.15, hit);
      for (let i = 0; i < 16; i++) {
        const y = base - (i + 0.5) * (bh * sq / 16);
        X.glowLine(ctx, cx - bw / 2, y, cx + bw / 2, y, { color: '#e9f6ff', w: 3, blur: 6 });
      }
    } else {                                                    // 펑: 조각이 사방으로
      const tau = age - hit, r = M.rng(31);
      for (let i = 0; i < 110; i++) {
        const ang = -Math.PI * (0.05 + 0.9 * r()), sp = 300 + r() * 900, rot = r() * 6;
        const x = cx + (r() - 0.5) * bw + Math.cos(ang) * sp * tau * (r() < 0.5 ? 1 : -1);
        const y = base - bh / 2 + Math.sin(ang) * sp * tau + 900 * tau * tau;
        const a = 1 - M.seg(tau, 0.5, 1.3);
        if (a <= 0 || y > base + 20) continue;
        ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate(rot + tau * 8);
        ctx.fillStyle = r() < 0.7 ? '#eef7ff' : C.cyan; ctx.fillRect(-7, -3, 14, 6); ctx.restore();
      }
      const fa = 1 - M.seg(tau, 0, 0.25);
      if (fa > 0) { ctx.fillStyle = `rgba(255,255,255,${0.35 * fa})`; ctx.fillRect(P.x, P.y, P.w, P.h); }
    }
    ctx.restore();
    readout(ctx, 7, 540, P.y + 190, { label: 'fold', value: false });
    if (age > hit) X.serif(ctx, 'BOOM', 540, base - 200, { size: 64, color: C.pink, glow: 'rgba(255,79,139,0.8)', alpha: 1 - M.seg(age - hit, 0.6, 1.0) });
  };

  // ---------------------------------------------------------------- inverse: 달까지 닿는 띠로 접으면? 21번 = 210m < 에펠탑
  function eiffel(ctx, x, base, h, a) {
    const w = h * (125 / 330);
    ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = M.rgba(C.cyan, 0.85); ctx.lineWidth = 3; ctx.shadowColor = C.cyan; ctx.shadowBlur = 10;
    ctx.fillStyle = 'rgba(79,220,255,0.08)';
    ctx.beginPath();
    ctx.moveTo(x - w / 2, base);
    ctx.quadraticCurveTo(x - w * 0.18, base - h * 0.35, x - w * 0.06, base - h * 0.84);
    ctx.lineTo(x, base - h);
    ctx.lineTo(x + w * 0.06, base - h * 0.84);
    ctx.quadraticCurveTo(x + w * 0.18, base - h * 0.35, x + w / 2, base);
    ctx.lineTo(x + w * 0.22, base);
    ctx.quadraticCurveTo(x, base - h * 0.2, x - w * 0.22, base);       // 아치
    ctx.closePath(); ctx.fill(); ctx.stroke();
    [[0.17, 0.37], [0.35, 0.21], [0.84, 0.07]].forEach(([f, hw]) => {   // 전망대 세 층
      ctx.beginPath(); ctx.moveTo(x - w * hw, base - h * f); ctx.lineTo(x + w * hw, base - h * f); ctx.stroke();
    });
    ctx.restore();
  }
  V.inverse = (ctx, v, gage, t, b) => {
    const age = t - b.t0;
    if (v.stage === 'strip') {                      // 지구~달 띠가 접히며 짧아짐
      const ex = 130, mx = 950, y = 820;
      X.glowDot(ctx, ex, y, 34, { color: '#2f7fd6', blur: 30 });
      X.glowDot(ctx, mx, y, 24, { color: '#e8eef8', blur: 30 });
      X.serif(ctx, 'Earth', ex, y + 80, { size: 34, italic: true, color: C.sub });
      X.serif(ctx, 'Moon', mx, y + 80, { size: 34, italic: true, color: C.sub });
      const draw = M.ease.outCubic(M.seg(age, 0, 0.5)), fold = M.ease.inOutCubic(M.seg(age, 0.8, Math.max(1.2, b.t1 - b.t0 - 0.2)));
      const len = (mx - ex - 40) * draw * (1 - fold * 0.97);
      X.glowLine(ctx, ex + 36, y, ex + 36 + len, y, { color: C.yel, w: 6, blur: 18 });
      const sh = 70 * fold;                          // 접히며 생기는 작은 뭉치
      if (sh > 1) { ctx.save(); ctx.shadowColor = C.yel; ctx.shadowBlur = 16; ctx.fillStyle = C.yel; ctx.fillRect(ex + 30, y - 40 - sh, 14, sh); ctx.restore(); }
      X.serif(ctx, 'a strip of paper 384,400 km long', 540, y - 110, { size: 38, italic: true, color: C.yel, alpha: M.seg(age, 0.2, 0.5) * (1 - fold) });
      const k = Math.round(v.n * fold);
      if (fold > 0) readout(ctx, k, 540, P.y + 170, { value: false });
      return;
    }
    // 'eiffel': 210m 뭉치 vs 330m 에펠탑
    const base = 1150, px = 560 / 330;               // 330m → 560px
    const g = M.ease.outCubic(M.seg(age, 0.05, 0.6));
    eiffel(ctx, 760, base, 330 * px, M.seg(age, 0, 0.3));
    const sh = v.meters * px * g;
    ctx.save(); ctx.shadowColor = C.yel; ctx.shadowBlur = 22; ctx.fillStyle = C.yel;
    ctx.fillRect(330 - 45, base - sh, 90, sh); ctx.restore();
    X.glowLine(ctx, P.x, base, P.w, base, { color: C.cyan2, w: 3, blur: 10 });
    X.math(ctx, `${Math.round(v.meters * g)}\\,\\text{m}`, 330, base - sh - 30, { size: 64, color: C.yel, glow: 'rgba(255,210,58,0.5)' });
    X.serif(ctx, `${v.n} folds`, 330, base + 42, { size: 34, italic: true, color: C.yel });
    X.serif(ctx, 'Eiffel Tower', 760, base - 330 * px - 60, { size: 36, italic: true, color: C.sub, alpha: M.seg(age, 0.1, 0.4) });
    X.serif(ctx, '330 m', 760, base - 330 * px - 22, { size: 34, color: C.text, alpha: M.seg(age, 0.1, 0.4) });
    if (v.ask) {
      const k = M.ease.outBack(M.seg(age, 0.6, 0.9));
      if (k > 0) {
        ctx.save(); ctx.translate(670, 1252); ctx.scale(k, k);    // 로고(왼쪽 아래)와 안 겹치게 오른쪽으로
        ctx.font = '800 32px "Pretendard", sans-serif';
        const w = ctx.measureText(v.ask).width;
        ctx.beginPath(); ctx.roundRect(-w / 2 - 26, -29, w + 52, 58, 29); ctx.fillStyle = C.pink; ctx.fill();
        X.rich(ctx, v.ask, 0, 11, { size: 32, weight: 800, color: '#ffffff' });
        ctx.restore();
      }
    }
  };

  // ---------------------------------------------------------------- cta: 점선 원 + 'n = ?'
  V.cta = (ctx, v, gage, t) => {
    const cx = 540, cy = 870, R = 230;
    const a = v.instant ? 1 : M.ease.outCubic(M.seg(gage, 0, 0.4));
    ctx.save(); ctx.globalAlpha *= a;
    ctx.strokeStyle = C.cyan; ctx.lineWidth = 8; ctx.setLineDash([34, 22]); ctx.lineDashOffset = -t * 40;
    ctx.shadowColor = C.cyan; ctx.shadowBlur = 18;
    ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
    ctx.restore();
    X.math(ctx, 'n = \\,?', cx, cy + 30, { size: 120, alpha: a, glow: 'rgba(140,220,255,0.5)' });
    X.glowDot(ctx, cx, cy + 110, 12, { color: C.yel, blur: 22, alpha: a });
    X.serif(ctx, v.label || 'you', cx, cy + 168, { size: 40, italic: true, color: C.yel, alpha: a });
  };
})();
