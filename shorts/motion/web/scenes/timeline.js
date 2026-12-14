// timeline.js — 사건이 있는 시계열 (환율·유가): 위기 순간 슬로모션 + 경보 연출
'use strict';
M.scenes.timeline = (() => {
  const PX = 40, PY = 400, PW = 1000, PH = 1140;
  const CX0 = 150, CX1 = 940, CY0 = 742, CY1 = 1300;
  const DAY = 86400000;
  let D, th, days, vals, n, span, runMax, T, X, evDay, evT, fx;

  const idxAt = (d) => {           // days 배열에서 d 이하인 마지막 인덱스
    let lo = 0, hi = n - 1;
    if (d >= days[hi]) return hi;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (days[m] <= d) lo = m; else hi = m; }
    return lo;
  };
  const valAt = (d) => {
    const i = idxAt(d);
    if (i >= n - 1) return vals[n - 1];
    const f = M.clamp((d - days[i]) / Math.max(1e-9, days[i + 1] - days[i]));
    return vals[i] + (vals[i + 1] - vals[i]) * f;
  };
  const dateStr = (d, fmt) => {
    const dt = new Date(D.dates[0] + d * DAY);
    const y = dt.getUTCFullYear(), m = String(dt.getUTCMonth() + 1).padStart(2, '0'), dd = String(dt.getUTCDate()).padStart(2, '0');
    return fmt === 'ym' ? `${y}.${m}` : `${y}.${m}.${dd}`;
  };
  const yearOf = (d) => new Date(D.dates[0] + d * DAY).getUTCFullYear();
  const fmtV = (v) => (D.unit === 'won' ? `${M.fmt.comma(Math.round(v))}원` : `$${M.fmt.comma(v, 2)}`);
  const heat = (v) => {
    const [a, b, c] = D.heat;      // 차가움 → 따뜻함 → 뜨거움 기준값
    if (v <= a) return '#38bdf8';
    if (v <= b) return M.mixHex('#38bdf8', '#ffb02e', (v - a) / (b - a));
    if (v <= c) return M.mixHex('#ffb02e', '#ff3b4f', (v - b) / (c - b));
    return '#ff3b4f';
  };

  function init(d) {
    D = d; th = d.theme;
    n = d.dates.length;
    days = Float64Array.from(d.dates, (t) => (t - d.dates[0]) / DAY);
    vals = Float64Array.from(d.values);
    span = days[n - 1];
    runMax = new Float64Array(n);
    for (let i = 0; i < n; i++) runMax[i] = Math.max(i ? runMax[i - 1] : 0, vals[i]);
    if (d.fx) fx = Float64Array.from(d.fx);
    T = { intro: 2.0, main: 50, outro: 7, ...(d.timing || {}) };
    T.end = T.intro + T.main; T.total = T.end + T.outro;
    evDay = d.events.map((e) => (e.date - d.dates[0]) / DAY);
    d.events.forEach((e, i) => (e.chip = dateStr(evDay[i], 'ym')));
    const w = M.warp(span, evDay.map((x) => ({ at: x - 20, width: d.slowWidth || 75, k: d.slowK || 5 })), { endSlow: 3, startSlow: 1 });
    X = (t) => (t <= T.intro ? 0 : t >= T.end ? span : w((t - T.intro) / T.main));
    evT = evDay.map((x) => M.timeOf(X, x, T.intro, T.end));
    return M.preloadFlags(d.flags || []).then(() => ({
      duration: T.total, intro: T.intro, animEnd: T.end, cues: evT, triumphant: d.triumphant !== false,
      intensityAt: (s) => {
        if (s < T.intro) return 0;
        if (s >= T.end) return 1;
        const base = 0.3 + 0.55 * (X(s) / span);
        const near = Math.max(0, ...evT.map((te) => Math.exp(-Math.pow((s - te) / 1.6, 2))));
        return Math.min(1, base + 0.35 * near);
      },
    }));
  }

  function frame(ctx, t) {
    const x = X(t);
    const hi = idxAt(x);
    const v = valAt(x);
    M.background(ctx, t, th);
    // 활성 사건
    let ev = -1;
    evT.forEach((te, i) => { if (t >= te && t - te < 3.0) ev = i; });
    const evAge = ev >= 0 ? t - evT[ev] : -1;
    const crisis = ev >= 0 && D.events[ev].shake;
    const [sx, sy] = crisis ? M.shakeOffset(evAge, 12, 0.5) : [0, 0];
    ctx.save();
    ctx.translate(sx, sy);
    const pa = M.ease.outCubic(M.seg(t, 1.55, 2.15));
    ctx.globalAlpha = pa;
    ctx.translate(0, (1 - pa) * 60);
    M.panel(ctx, PX, PY, PW, PH, th, { t });

    // ── 상단 숫자판
    const hc = heat(v);
    M.text(ctx, dateStr(x), PX + 50, PY + 78, { size: 40, weight: 800, tab: true, color: '#dfe5f0' });
    M.pill(ctx, D.unitLabel, PX + PW - 44, PY + 66, { size: 22, align: 'right', dot: hc, bg: 'rgba(255,255,255,0.06)' });
    M.text(ctx, D.valueLabel, PX + 52, PY + 140, { size: 30, weight: 600, color: '#9aa6bb' });
    const lw = M.measure(ctx, D.valueLabel, { size: 30, weight: 600 });
    M.text(ctx, fmtV(v), PX + 66 + lw, PY + 196, {
      size: 118, weight: 900, tab: true, grad: ['#ffffff', hc],
      shadow: { color: M.rgba(hc, 0.75), blur: 46, y: 0 },
    });
    // 1년 전 대비
    const prev = valAt(Math.max(0, x - 365));
    if (x > 200) {
      const ch = (v / prev - 1) * 100;
      const up = ch >= 0;
      M.pill(ctx, `1년 전보다 ${up ? '▲' : '▼'} ${Math.abs(ch).toFixed(1)}%`, PX + 52, PY + 262, {
        size: 28, bg: M.rgba(up ? '#ff3b4f' : '#38bdf8', 0.18), border: M.rgba(up ? '#ff3b4f' : '#38bdf8', 0.6),
        color: up ? '#ffb3bd' : '#bfe9ff', weight: 800,
      });
    }
    if (D.stat) {
      let s = '';
      if (D.stat === 'fx') s = `100만원 → 달러로 $${M.fmt.comma(Math.round(1e6 / v))}`;
      if (D.stat === 'oil' && fx) {
        const w = v * fx[hi];
        s = `1배럴(159L) = ${w < 1e5 ? M.fmt.comma(Math.round(w / 100) * 100) + '원' : (w / 1e4).toFixed(1) + '만원'}`;
      }
      M.text(ctx, s, PX + PW - 48, PY + 272, { size: 28, weight: 700, color: '#c9d2e3', align: 'right' });
    }

    // ── 차트
    const x1d = Math.min(span, x + Math.max(span * 0.04, 45));
    const xMax = Math.max(x1d, x + 30, 400);
    const yMin = D.yMin || 0;
    const yMax = Math.max(runMax[hi], v) * 1.14 + (D.yPad || 0);
    const px = (d) => CX0 + ((CX1 - CX0) * d) / xMax;
    const py = (val) => CY1 - ((CY1 - CY0) * (val - yMin)) / (yMax - yMin);
    // 가로 눈금
    const rawStep = (yMax - yMin) / 4.5;
    const p10 = Math.pow(10, Math.floor(Math.log10(rawStep)));
    const step = [1, 2, 2.5, 5, 10].map((m) => m * p10).find((s) => s >= rawStep);
    ctx.save();
    for (let gv = Math.ceil(yMin / step) * step; gv <= yMax; gv += step) {
      const gy = py(gv);
      ctx.strokeStyle = 'rgba(255,255,255,0.07)';
      ctx.lineWidth = 2;
      ctx.setLineDash([6, 8]);
      ctx.beginPath(); ctx.moveTo(CX0, gy); ctx.lineTo(CX1 + 40, gy); ctx.stroke();
      M.text(ctx, D.unit === 'won' ? M.fmt.comma(gv) : `$${gv}`, CX0 - 16, gy + 7, { size: 21, weight: 600, color: '#6f7a90', align: 'right' });
    }
    ctx.restore();
    // 기준선 (위기선 등)
    (D.refLines || []).forEach((r) => {
      if (r.v < yMin || r.v > yMax) return;
      const gy = py(r.v);
      ctx.save();
      ctx.strokeStyle = M.rgba(r.color || '#ff3b4f', 0.75);
      ctx.lineWidth = 2.5;
      ctx.setLineDash([12, 10]);
      ctx.beginPath(); ctx.moveTo(CX0, gy); ctx.lineTo(CX1 + 40, gy); ctx.stroke();
      ctx.restore();
      M.text(ctx, r.label, CX0 + 12, gy - 12, { size: 21, weight: 800, color: r.color || '#ff8090' });
    });
    // 연도 눈금
    const y0 = yearOf(0), y1 = yearOf(x);
    const ystep = [1, 2, 5, 10].find((s) => (y1 - y0) / s <= 6) || 10;
    for (let yy = Math.ceil((y0 + 1) / ystep) * ystep; yy <= y1; yy += ystep) {
      const dd = (Date.UTC(yy, 0, 1) - D.dates[0]) / DAY;
      M.text(ctx, `'${String(yy).slice(2)}`, px(dd), CY1 + 40, { size: 22, weight: 600, color: '#7c879c', align: 'center' });
    }
    // 사건 스포트라이트
    if (ev >= 0) {
      const ex = px(evDay[ev]);
      const a = (1 - M.seg(evAge, 2.4, 3.0)) * M.seg(evAge, 0, 0.2);
      const g = ctx.createLinearGradient(ex - 70, 0, ex + 70, 0);
      const col = D.events[ev].color || th.accent;
      g.addColorStop(0, M.rgba(col, 0));
      g.addColorStop(0.5, M.rgba(col, 0.22 * a));
      g.addColorStop(1, M.rgba(col, 0));
      ctx.fillStyle = g;
      ctx.fillRect(ex - 70, CY0 - 20, 140, CY1 - CY0 + 20);
    }
    // 선 (픽셀마다 최소·최대 유지 → 급등락이 뭉개지지 않게)
    const path = new Path2D();
    const area = new Path2D();
    let lastPx = -1, first = true, ymn = 0, ymx = 0, ylast = 0;
    const flush = () => {
      if (lastPx < 0) return;
      if (first) { path.moveTo(lastPx, ylast); area.moveTo(lastPx, CY1); area.lineTo(lastPx, ylast); first = false; }
      path.lineTo(lastPx, ymn); path.lineTo(lastPx, ymx); path.lineTo(lastPx, ylast);
      area.lineTo(lastPx, ymn); area.lineTo(lastPx, ymx); area.lineTo(lastPx, ylast);
    };
    for (let i = 0; i <= hi; i++) {
      const cx = Math.round(px(days[i]));
      const cy = py(vals[i]);
      if (cx !== lastPx) { flush(); lastPx = cx; ymn = ymx = ylast = cy; }
      else { ymn = Math.min(ymn, cy); ymx = Math.max(ymx, cy); ylast = cy; }
    }
    flush();
    const hx = px(x), hy = py(v);
    path.lineTo(hx, hy);
    area.lineTo(hx, hy); area.lineTo(hx, CY1); area.closePath();
    const ag = ctx.createLinearGradient(0, CY0, 0, CY1);
    ag.addColorStop(0, M.rgba(hc, 0.32));
    ag.addColorStop(1, M.rgba(hc, 0));
    ctx.fillStyle = ag;
    ctx.fill(area);
    const lg = ctx.createLinearGradient(0, CY0, 0, CY1);
    lg.addColorStop(0, '#ff3b4f');
    lg.addColorStop(0.45, '#ffb02e');
    lg.addColorStop(1, '#38bdf8');
    ctx.save();
    ctx.lineJoin = 'round';
    ctx.lineCap = 'round';
    ctx.strokeStyle = lg;
    ctx.shadowColor = M.rgba(hc, 0.8);
    ctx.shadowBlur = 22;
    ctx.lineWidth = 5;
    ctx.stroke(path);
    ctx.shadowBlur = 0;
    ctx.lineWidth = 2;
    ctx.strokeStyle = 'rgba(255,255,255,0.55)';
    ctx.stroke(path);
    ctx.restore();
    // 지난 사건 표시 (점 + 꼬리표)
    evDay.forEach((ed, i) => {
      if (ed > x) return;
      const ev0 = D.events[i];
      const pv = valAt(ed);
      const ex = px(ed), ey = py(pv);
      const col = ev0.color || th.accent;
      ctx.save();
      ctx.beginPath(); ctx.arc(ex, ey, 9, 0, Math.PI * 2);
      ctx.fillStyle = '#fff'; ctx.shadowColor = col; ctx.shadowBlur = 16; ctx.fill();
      ctx.lineWidth = 4; ctx.strokeStyle = col; ctx.stroke();
      ctx.restore();
      if (ev0.tag) {
        const above = ey - 24 > CY0 - 10;
        const ty = above ? ey - 26 : ey + 40;
        M.pill(ctx, ev0.tag, Math.min(Math.max(ex, CX0 + 60), CX1 - 20), ty, { size: 19, align: 'center', bg: 'rgba(10,14,26,0.85)', border: M.rgba(col, 0.8), h: 34, padX: 10 });
      }
    });
    // 머리 (맥박)
    const pulse = (t * 1.2) % 1;
    ctx.save();
    ctx.beginPath(); ctx.arc(hx, hy, 12 + 30 * pulse, 0, Math.PI * 2);
    ctx.strokeStyle = M.rgba(hc, 0.6 * (1 - pulse)); ctx.lineWidth = 3; ctx.stroke();
    ctx.beginPath(); ctx.arc(hx, hy, 11, 0, Math.PI * 2);
    ctx.fillStyle = '#fff'; ctx.shadowColor = hc; ctx.shadowBlur = 30; ctx.fill();
    ctx.lineWidth = 5; ctx.strokeStyle = hc; ctx.stroke();
    ctx.restore();

    // 하단 진행 막대 / 사건 배너
    const by = PY + PH - 124;
    const labs = [[0, String(y0)], [0.5, String(yearOf(span / 2))], [1, String(yearOf(span))]];
    M.progress(ctx, x / span, PX + 70, by + 50, PW - 140, labs, th, { alpha: ev >= 0 ? 1 - M.seg(evAge, 0, 0.2) + M.seg(evAge, 2.7, 3.0) : 1 });
    if (ev >= 0) M.banner(ctx, { ...D.events[ev], date: D.events[ev].chip }, evAge, PX + 24, by, PW - 48, 104, th, 3.0);
    ctx.restore();
    // 위기 경보: 붉은 테두리 맥동
    if (crisis) {
      const a = (1 - M.seg(evAge, 1.2, 3.0)) * (0.5 + 0.5 * Math.sin(evAge * 14));
      const g = ctx.createRadialGradient(M.W / 2, M.H / 2, M.H * 0.3, M.W / 2, M.H / 2, M.H * 0.75);
      g.addColorStop(0, 'rgba(255,40,60,0)');
      g.addColorStop(1, `rgba(255,40,60,${0.38 * a})`);
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, M.W, M.H);
      M.flash(ctx, evAge, 0.28, '255,70,80');
    } else if (ev >= 0) M.flash(ctx, evAge, 0.1);
    M.header(ctx, t, D, th);
    M.overlay(ctx, t);
    if (t >= T.end + 0.4) M.outro(ctx, t, T.end + 0.4, D.outro, th, { cta: D.cta });
  }

  return { init, frame };
})();
