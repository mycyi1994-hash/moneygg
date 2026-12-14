// scenes/sx.js — S안 '요즘 쇼츠' 범용 장면. 파이썬(new_s.py)이 준 비트를 순서대로 그림.
// d = {title:[윗줄, 아랫줄], beats:[{kind,t0,t1,cap|caps,hook,react,say,...}], outro:{t0,question,a,b,source}, total, sfx}
// 비트 종류: big · vs · bars · rank · line · text · people · calc · gauge
'use strict';
M.scenes.sx = (() => {
  let D, B, O;
  const W = M.W;
  const CL = () => M.CL;
  const col = (c) => (c && M.CL.C[c]) || c;
  const isHl = (b, i) => (Array.isArray(b.hl) ? b.hl.includes(i) : b.hl === i);
  const fmtV = (v, it, b) => (it.prefix ?? b.prefix ?? '') + M.CL.num(v, it.dec ?? b.dec ?? 0) + (it.unit ?? b.unit ?? '');
  const R = {};

  // ---------------------------------------------------------------- big: 큰 숫자 하나
  R.big = (ctx, b, age) => {
    const C = CL(), L = C.L, cx = L.cx;
    const hasIcon = !!b.icon;
    const lab = hasIcon ? 880 : 790;
    if (hasIcon) {
      const k = M.ease.outBack(M.seg(age, 0, 0.3));
      ctx.save(); ctx.translate(cx, 700); ctx.scale(k, k); C.icon(ctx, b.icon, 0, 0, b.iconSize || 160); ctx.restore();
    }
    if (b.label) C.rich(ctx, b.label, cx, lab, { size: 50, weight: 800, color: C.C.sub, maxW: 880 });
    const cd = b.count == null ? 0.9 : b.count;
    const k = cd > 0 ? M.ease.outCubic(M.seg(age, 0.05, 0.05 + cd)) : 1;
    const from = b.from || 0;
    const v = from + (b.value - from) * k;
    const ny = lab + 205;
    const c = b.color ? col(b.color) : '#fff';
    C.bigNum(ctx, v, cx, ny, { dec: b.dec || 0, unit: b.unit, prefix: b.prefix, plain: b.plain, size: b.size || 190, color: c, glow: b.color ? c : null, maxW: 880 });
    if (b.sub) C.rich(ctx, b.sub, cx, ny + 105, { size: 44, weight: 700, color: C.C.sub, maxW: 880, alpha: M.seg(age, cd * 0.7, cd * 0.7 + 0.25) });
    if (b.tag) {
      const ta = M.ease.outBack(M.seg(age, cd + 0.05, cd + 0.35));
      if (ta > 0) { ctx.save(); ctx.translate(cx, ny + 200); ctx.scale(ta, ta); C.pill(ctx, b.tag, 0, 0, { size: 42, fill: col(b.tagColor || 'red'), color: b.tagColor === 'yel' ? '#111' : '#fff' }); ctx.restore(); }
    }
  };

  // ---------------------------------------------------------------- vs: 둘 비교 (가로) / 전후 비교 (세로)
  R.vs = (ctx, b, age) => {
    const C = CL(), L = C.L;
    const cd = b.count == null ? 0.8 : b.count;
    const items = [b.a, b.b];
    if (b.vertical) {
      const ys = [700, 1040];
      items.forEach((it, i) => {
        const d0 = 0.05 + i * 0.45;
        const a = M.seg(age, d0, d0 + 0.15);
        if (a <= 0) return;
        const y = ys[i];
        ctx.save(); ctx.globalAlpha *= a;
        let lx = L.cx;
        if (it.icon) { C.icon(ctx, it.icon, L.cx - 300, y + 30, 110); lx = L.cx + 50; }
        C.rich(ctx, it.label, lx, y - 40, { size: 44, weight: 800, color: C.C.sub, maxW: 600 });
        const k = cd > 0 ? M.ease.outCubic(M.seg(age, d0 + 0.05, d0 + 0.05 + cd)) : 1;
        const v = (it.from || 0) + (it.value - (it.from || 0)) * k;
        const c = it.color ? col(it.color) : i ? C.C.yel : '#fff';
        C.bigNum(ctx, v, lx, y + 90, { dec: it.dec ?? b.dec ?? 0, unit: it.unit ?? b.unit, prefix: it.prefix, plain: it.plain ?? b.plain, size: it.size || (i ? 140 : 120), color: c, maxW: it.icon ? 600 : 860 });
        ctx.restore();
      });
      const aa = M.seg(age, 0.4, 0.6);
      if (aa > 0) M.text(ctx, '↓', L.cx, 905, { size: 70, weight: 900, color: C.C.dim, align: 'center', alpha: aa });
      if (b.result) {
        const ra = M.ease.outBack(M.seg(age, 0.5 + cd, 0.8 + cd));
        if (ra > 0) { ctx.save(); ctx.translate(L.cx, 1235); ctx.scale(ra, ra); C.pill(ctx, b.result, 0, 0, { size: 46, fill: col(b.resultColor || 'red'), color: b.resultColor === 'yel' ? '#111' : '#fff' }); ctx.restore(); }
      }
      return;
    }
    const xs = [L.cx - 225, L.cx + 225];
    items.forEach((it, i) => {
      const d0 = 0.05 + i * 0.25;
      const ap = M.ease.outBack(M.seg(age, d0, d0 + 0.3));
      if (ap <= 0) return;
      const x = xs[i];
      ctx.save(); ctx.translate(x, 710); ctx.scale(ap, ap); C.icon(ctx, it.icon, 0, 0, it.iconSize || 170); ctx.restore();
      const la = M.seg(age, d0 + 0.1, d0 + 0.3);
      C.rich(ctx, it.label, x, 880, { size: 46, weight: 800, color: C.C.sub, maxW: 410, alpha: la });
      const k = cd > 0 ? M.ease.outCubic(M.seg(age, d0 + 0.1, d0 + 0.1 + cd)) : 1;
      const v = (it.from || 0) + (it.value - (it.from || 0)) * k;
      ctx.save(); ctx.globalAlpha *= la;
      C.bigNum(ctx, v, x, 1010, { dec: it.dec ?? b.dec ?? 0, unit: it.unit ?? b.unit, prefix: it.prefix, plain: it.plain ?? b.plain, size: it.size || 104, color: it.color ? col(it.color) : '#fff', maxW: 410 });
      ctx.restore();
      if (it.sub) C.rich(ctx, it.sub, x, 1078, { size: 34, weight: 700, color: C.C.dim, maxW: 410, alpha: la });
    });
    C.rich(ctx, b.mid || 'VS', L.cx, 730, { size: 52, weight: 900, color: C.C.dim, alpha: M.seg(age, 0.3, 0.5) });
    if (b.result) {
      const ra = M.ease.outBack(M.seg(age, 0.6 + cd, 0.9 + cd));
      if (ra > 0) { ctx.save(); ctx.translate(L.cx, 1200); ctx.scale(ra, ra); C.pill(ctx, b.result, 0, 0, { size: 46, fill: col(b.resultColor || 'yel'), color: (b.resultColor || 'yel') === 'yel' ? '#111' : '#fff' }); ctx.restore(); }
    }
  };

  // ---------------------------------------------------------------- bars: 막대 비교 (가로 / 세로)
  R.bars = (ctx, b, age) => {
    const C = CL(), S = C.L.stage, items = b.items, n = items.length;
    const max = b.max || Math.max(...items.map((it) => it.value));
    if (b.vertical) {
      const base = S.y + S.h - 175, maxH = base - S.y - 110;
      const colW = S.w / n, bw = Math.min(150, colW * 0.56);
      items.forEach((it, i) => {
        const cx = S.x + colW * (i + 0.5);
        const d0 = 0.05 + i * (b.stagger ?? 0.15);
        const k = M.ease.outCubic(M.seg(age, d0, d0 + (b.grow || 0.8)));
        const a = M.seg(age, d0, d0 + 0.15);
        if (a <= 0) return;
        const hl = isHl(b, i);
        const h = Math.max(8, maxH * (it.value / max) * k);
        const c = it.color ? col(it.color) : hl ? C.C.yel : '#4a5068';
        ctx.save(); ctx.globalAlpha *= a;
        ctx.beginPath(); ctx.roundRect(cx - bw / 2, base - h, bw, h, [18, 18, 4, 4]); ctx.fillStyle = c; ctx.fill();
        C.rich(ctx, it.vtext || fmtV(it.value * k, it, b), cx, base - h - 22, { size: 44, weight: 900, color: hl ? C.C.yel : '#fff', maxW: colW - 8 });
        if (it.icon) C.icon(ctx, it.icon, cx, base + 58, 72);
        C.rich(ctx, it.label, cx, base + (it.icon ? 145 : 62), { size: 38, weight: 800, color: hl ? C.C.yel : C.C.sub, maxW: colW - 8 });
        ctx.restore();
      });
      return;
    }
    const top = S.y + 10, availH = S.h - 20;
    const rowH = Math.min(136, availH / n);
    const y0 = top + (availH - rowH * n) / 2;
    const hasIcon = items.some((it) => it.icon);
    const labX = S.x + 28 + (hasIcon ? 96 : 0), labW = b.labW || 230;
    const barX = labX + labW + 18;
    const valW = Math.max(...items.map((it) => C.widthOf(ctx, it.vtext || fmtV(it.value, it, b), { size: 42, weight: 900 }))) + 18;
    const barMax = C.L.right - barX - valW;
    items.forEach((it, i) => {
      const d0 = 0.05 + i * (b.stagger ?? 0.08);
      const k = M.ease.outCubic(M.seg(age, d0, d0 + (b.grow || 0.7)));
      const a = M.seg(age, d0, d0 + 0.15);
      if (a <= 0) return;
      const cy = y0 + rowH * (i + 0.5);
      const hl = isHl(b, i);
      ctx.save(); ctx.globalAlpha *= a;
      if (hl) C.card(ctx, S.x, cy - rowH * 0.46, S.w, rowH * 0.92, { fill: 'rgba(255,210,58,0.10)', border: 'rgba(255,210,58,0.6)', r: 22 });
      if (it.icon) C.icon(ctx, it.icon, S.x + 76, cy, Math.min(80, rowH * 0.62));
      const ls = Math.min(44, rowH * 0.36);
      C.rich(ctx, it.label, labX, cy + ls * 0.36 - (it.sub && rowH >= 110 ? 14 : 0), { size: ls, weight: 800, color: hl ? C.C.yel : '#fff', align: 'left', maxW: labW });
      if (it.sub && rowH >= 110) C.rich(ctx, it.sub, labX, cy + 38, { size: 30, weight: 600, color: C.C.dim, align: 'left', maxW: labW });
      const bh = Math.min(46, rowH * 0.38);
      const bw = Math.max(8, barMax * (it.value / max) * k);
      ctx.beginPath(); ctx.roundRect(barX, cy - bh / 2, bw, bh, bh / 2);
      ctx.fillStyle = it.color ? col(it.color) : hl ? C.C.yel : '#4a5068'; ctx.fill();
      C.rich(ctx, it.vtext || fmtV(it.value * k, it, b), barX + bw + 16, cy + 15, { size: 42, weight: 900, color: hl ? C.C.yel : '#fff', align: 'left' });
      ctx.restore();
    });
  };

  // ---------------------------------------------------------------- rank: 순위 카드 (최대 5줄)
  R.rank = (ctx, b, age) => {
    const C = CL(), S = C.L.stage, rows = b.rows, n = rows.length;
    const gap = 16, rowH = Math.min(132, (S.h - gap * (n - 1)) / n);
    const y0 = S.y + (S.h - (rowH * n + gap * (n - 1))) / 2;
    const st = b.stagger ?? 0.28;
    rows.forEach((r, i) => {
      const order = b.reverse ? n - 1 - i : i;
      const d0 = 0.05 + order * st;
      const k = M.ease.outCubic(M.seg(age, d0, d0 + 0.3));
      if (k <= 0) return;
      const y = y0 + i * (rowH + gap), cy = y + rowH / 2;
      const hl = isHl(b, i);
      ctx.save(); ctx.globalAlpha *= M.seg(age, d0, d0 + 0.12);
      ctx.translate((1 - k) * 140, 0);
      C.card(ctx, S.x, y, S.w, rowH, { fill: hl ? '#2b2512' : C.C.card, border: hl ? C.C.yel : 'rgba(255,255,255,0.07)', lw: hl ? 4 : 2, r: 24 });
      const rank = r.rank ?? i + 1;
      M.text(ctx, String(rank), S.x + 62, cy + 19, { size: 54, weight: 900, color: hl || rank === 1 ? C.C.yel : C.C.dim, align: 'center' });
      let lx = S.x + 118;
      if (r.icon) { C.icon(ctx, r.icon, lx + 42, cy, Math.min(84, rowH * 0.62)); lx += 104; }
      C.rich(ctx, r.label, lx, cy + (r.sub ? 2 : 17), { size: 46, weight: 800, color: '#fff', align: 'left', maxW: 400 });
      if (r.sub) C.rich(ctx, r.sub, lx, cy + 44, { size: 30, weight: 600, color: C.C.dim, align: 'left', maxW: 400 });
      C.rich(ctx, r.vtext || fmtV(r.value, r, b), C.L.right - 6, cy + 17, { size: 48, weight: 900, color: hl ? C.C.yel : '#fff', align: 'right', maxW: 300 });
      ctx.restore();
    });
  };

  // ---------------------------------------------------------------- line: 선 그래프 (그려지며 나타남)
  const ease = (b) => (b.ease === 'linear' ? (x) => x : M.ease.inOutCubic);
  function lineGeom(b) {
    const S = CL().L.stage;
    const legend = b.series.length > 1 && b.series.some((s) => s.label);
    const P = { x0: S.x + 70, x1: S.x + S.w - 175, y0: S.y + (b.ctitle ? 130 : 90) + (legend ? 46 : 0), y1: S.y + S.h - 110 };
    const all = b.series.flatMap((s) => s.data);
    const xs0 = b.x0 ?? Math.min(...all.map((p) => p[0])), xs1 = b.x1 ?? Math.max(...all.map((p) => p[0]));
    let ymin = b.ymin ?? Math.min(...all.map((p) => p[1])), ymax = b.ymax ?? Math.max(...all.map((p) => p[1]));
    if (b.ref) { ymin = Math.min(ymin, b.ref.y); ymax = Math.max(ymax, b.ref.y); }
    const lg = !!b.log, fy = (v) => (lg ? Math.log(v) : v);
    let a0 = fy(ymin), a1 = fy(ymax);
    const pad = (a1 - a0) * 0.1;
    if (b.ymin == null) a0 -= pad;
    if (b.ymax == null) a1 += pad;
    if (!lg && b.ymin == null && ymin >= 0 && a0 < 0) a0 = 0;
    const X = (x) => P.x0 + ((x - xs0) / (xs1 - xs0)) * (P.x1 - P.x0);
    const Y = (v) => P.y1 - ((fy(v) - a0) / (a1 - a0)) * (P.y1 - P.y0);
    return { P, xs0, xs1, lg, X, Y };
  }
  function valAt(data, x, lg) {
    let p = data[0];
    for (let i = 1; i < data.length; i++) {
      const q = data[i];
      if (q[0] >= x) {
        const f = (x - p[0]) / (q[0] - p[0] || 1);
        return lg ? Math.exp(M.lerp(Math.log(p[1]), Math.log(q[1]), f)) : M.lerp(p[1], q[1], f);
      }
      p = q;
    }
    return p[1];
  }
  R.line = (ctx, b, age, t) => {
    const C = CL(), S = C.L.stage;
    C.card(ctx, S.x, S.y, S.w, S.h, {});
    if (b.ctitle) C.rich(ctx, b.ctitle, S.x + 40, S.y + 66, { size: 40, weight: 800, color: C.C.sub, align: 'left', maxW: S.w - 80 });
    const G = lineGeom(b), { P, X, Y, xs0, xs1, lg } = G;
    // 범례 (선이 2개 이상): 그래프 제목 아래 한 줄
    if (b.series.length > 1 && b.series.some((s) => s.label)) {
      let lx = S.x + 40;
      const ly = S.y + (b.ctitle ? 116 : 70);
      b.series.forEach((s, si) => {
        if (!s.label) return;
        const c = col(s.color || (si ? 'blue' : 'yel'));
        ctx.beginPath(); ctx.arc(lx + 10, ly - 11, 10, 0, Math.PI * 2); ctx.fillStyle = c; ctx.fill();
        lx += 30 + C.rich(ctx, s.label, lx + 28, ly, { size: 34, weight: 800, color: c, align: 'left' }).w + 34;
      });
    }
    const da = b.drawAt ?? 0.1, dd = b.drawDur ?? Math.max(0.6, b.t1 - b.t0 - 0.8);
    const rp = M.lerp(b.rev0 ?? 0, b.rev1 ?? 1, ease(b)(M.seg(age, da, da + dd)));
    const xc = xs0 + (xs1 - xs0) * rp;
    // 눈금
    const ticks = b.xticks || [xs0, Math.round((xs0 + xs1) / 2), xs1];
    ticks.forEach((xt) => {
      const x = X(xt);
      ctx.fillStyle = 'rgba(255,255,255,0.07)'; ctx.fillRect(x - 1, P.y0, 2, P.y1 - P.y0);
      M.text(ctx, String(xt), x, P.y1 + 56, { size: 34, weight: 700, color: C.C.dim, align: 'center' });
    });
    (b.yticks || []).forEach((yt) => {
      const y = Y(yt);
      ctx.fillStyle = 'rgba(255,255,255,0.07)'; ctx.fillRect(P.x0, y - 1, P.x1 - P.x0, 2);
      C.rich(ctx, (b.prefix || '') + C.num(yt, b.ydec ?? 0) + (b.yunit ?? ''), P.x0 + 8, y - 12, { size: 30, weight: 700, color: C.C.dim, align: 'left' });
    });
    ctx.fillStyle = 'rgba(255,255,255,0.2)'; ctx.fillRect(P.x0, P.y1, P.x1 - P.x0, 2);
    const ra = b.ref ? (b.ref.x == null ? 1 : M.clamp((xc - b.ref.x) / ((xs1 - xs0) * 0.04))) : 0;
    if (ra > 0) {
      const y = Y(b.ref.y), rc = col(b.ref.color || 'red');
      ctx.save(); ctx.globalAlpha *= ra; ctx.setLineDash([14, 12]); ctx.strokeStyle = M.rgba(rc, 0.9); ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(P.x0, y); ctx.lineTo(P.x1 + 60, y); ctx.stroke(); ctx.restore();
      if (b.ref.text) {                                    // side: 'left'(기본) | 'right' — 선이 글자를 지나가면 반대쪽으로
        const right = b.ref.side === 'right';
        C.rich(ctx, b.ref.text, right ? Math.min(P.x1 + 60, C.L.right) : P.x0 + 4, y - 16,
          { size: 34, weight: 800, color: rc, align: right ? 'right' : 'left', alpha: ra, stroke: { color: C.C.card, width: 8 } });
      }
    }
    // 선이 x 에 도착한 시각 (비트 안 시각) — 표시가 '도착 후 0.3초' 동안 튀어나오게
    const reach = (x) => {
      const fr = (x - xs0) / (xs1 - xs0), r0 = b.rev0 ?? 0, r1 = b.rev1 ?? 1;
      if (fr <= r0) return -1;
      const target = (fr - r0) / ((r1 - r0) || 1), f = ease(b);
      let lo = 0, hi = 1;
      for (let k = 0; k < 24; k++) { const mid = (lo + hi) / 2; if (f(mid) < target) lo = mid; else hi = mid; }
      return da + dd * lo;
    };
    const markNear = (x) => (b.marks || []).some((m) => m.x <= xc + 1e-9 && Math.abs(m.x - x) < (xs1 - xs0) * 0.006);
    b.series.forEach((s, si) => {
      const c = col(s.color || (si ? 'blue' : 'yel'));
      const pts = [];
      let end = null;
      for (let i = 0; i < s.data.length; i++) {
        const p = s.data[i];
        if (p[0] <= xc) { pts.push([X(p[0]), Y(p[1])]); end = p; }
        else {
          if (end) { const v = valAt(s.data, xc, lg); pts.push([X(xc), Y(v)]); end = [xc, v]; }
          break;
        }
      }
      if (!end) return;
      ctx.save();
      const g = ctx.createLinearGradient(0, P.y0, 0, P.y1);
      g.addColorStop(0, M.rgba(c, 0.26)); g.addColorStop(1, M.rgba(c, 0));
      ctx.beginPath(); ctx.moveTo(pts[0][0], P.y1); pts.forEach(([x, y]) => ctx.lineTo(x, y));
      ctx.lineTo(pts[pts.length - 1][0], P.y1); ctx.closePath(); ctx.fillStyle = g; ctx.fill();
      ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
      ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.strokeStyle = c; ctx.lineWidth = 7;
      ctx.shadowColor = M.rgba(c, 0.55); ctx.shadowBlur = 14; ctx.stroke();
      ctx.restore();
      const ex = X(end[0]), ey = Y(end[1]);
      ctx.beginPath(); ctx.arc(ex, ey, 12, 0, Math.PI * 2); ctx.fillStyle = c; ctx.fill();
      ctx.beginPath(); ctx.arc(ex, ey, 21 + 4 * Math.sin(t * 6), 0, Math.PI * 2); ctx.strokeStyle = M.rgba(c, 0.45); ctx.lineWidth = 3; ctx.stroke();
      if (s.endLabel !== false && !markNear(end[0])) {
        const txt = fmtV(end[1], s, b);
        const tw = C.widthOf(ctx, txt, { size: 40, weight: 900 });
        const lx = Math.min(ex + 26, C.L.right + 30 - tw);
        const ly = Math.max(P.y0 + 10, ey - 28);
        C.rich(ctx, txt, lx, ly, { size: 40, weight: 900, color: c, align: 'left', stroke: { color: C.C.card, width: 9 } });
      }
    });
    (b.marks || []).forEach((m) => {
      if (m.x > xc + 1e-9) return;
      const s = b.series[m.s || 0];
      const v = m.y ?? valAt(s.data, m.x, lg);
      const mx = X(m.x), my = Y(v);
      const tr = reach(m.x);
      const k = tr < 0 ? 1 : M.ease.outBack(M.seg(age, tr, tr + 0.3));
      const mc = col(m.color || 'red');
      ctx.save();
      ctx.beginPath(); ctx.arc(mx, my, 15 * k, 0, Math.PI * 2); ctx.fillStyle = '#fff'; ctx.fill();
      ctx.beginPath(); ctx.arc(mx, my, 9 * k, 0, Math.PI * 2); ctx.fillStyle = mc; ctx.fill();
      if (m.text) {
        const lines = String(m.text).split('\n');
        const size = 34, lh = 42;
        const tw = Math.max(...lines.map((ln) => C.widthOf(ctx, ln, { size, weight: 800 }))) + 36;
        const th = lines.length * lh + 18;
        const below = m.below ?? my < P.y0 + 170;
        let bx = M.clamp(mx - tw / 2, S.x + 16, S.x + S.w - 16 - tw);
        let by = below ? my + 34 : my - 34 - th;
        if (by + th > P.y1 - 6 || by < S.y + 12) {        // 축 글자·카드 밖으로 나가면 점 옆에 붙임
          by = M.clamp(my - th / 2, S.y + 12, P.y1 - 6 - th);
          bx = mx + 30 + tw <= S.x + S.w - 16 ? mx + 30 : mx - 30 - tw;
        }
        ctx.globalAlpha *= M.clamp(k);
        ctx.translate(mx, my); ctx.scale(k, k); ctx.translate(-mx, -my);
        ctx.beginPath(); ctx.roundRect(bx, by, tw, th, 14); ctx.fillStyle = 'rgba(10,10,14,0.9)'; ctx.fill();
        ctx.lineWidth = 3; ctx.strokeStyle = mc; ctx.stroke();
        lines.forEach((ln, i) => C.rich(ctx, ln, bx + tw / 2, by + 12 + lh * i + size * 0.88, { size, weight: 800, color: '#fff' }));
      }
      ctx.restore();
    });
  };

  // ---------------------------------------------------------------- text: 큰 문장
  R.text = (ctx, b, age) => {
    const C = CL(), L = C.L, lines = b.lines || [];
    const size = b.size || 84, lh = size * 1.28;
    const iconH = b.icon ? (b.iconSize || 170) + 60 : 0;
    const blockH = lines.length * lh + iconH;
    let y = L.stage.y + (L.stage.h - blockH) / 2;
    if (b.icon) {
      const k = M.ease.outBack(M.seg(age, 0, 0.3));
      const ih = b.iconSize || 170;
      ctx.save(); ctx.translate(L.cx, y + ih / 2); ctx.scale(k, k); C.icon(ctx, b.icon, 0, 0, ih); ctx.restore();
      y += iconH;
    }
    lines.forEach((ln, i) => {
      const d0 = 0.05 + i * (b.stagger ?? 0.22);
      const k = M.ease.outBack(M.seg(age, d0, d0 + 0.26));
      if (k <= 0) return;
      const by = y + lh * i + size * 0.9;
      ctx.save(); ctx.globalAlpha *= M.seg(age, d0, d0 + 0.1);
      ctx.translate(L.cx, by - size * 0.35); ctx.scale(k, k); ctx.translate(-L.cx, -(by - size * 0.35));
      C.rich(ctx, ln, L.cx, by, { size, weight: 900, color: '#fff', maxW: L.stage.w - 20 });
      ctx.restore();
    });
  };

  // ---------------------------------------------------------------- people: 사람 아이콘 n개 중 k개 강조
  R.people = (ctx, b, age) => {
    const C = CL(), L = C.L, n = b.n || 10, k = b.k || 1;
    const cols = b.cols || (n <= 5 ? n : n <= 10 ? 5 : n <= 20 ? 5 : 10);
    const rows = Math.ceil(n / cols);
    const cell = Math.min(168, (L.stage.w - 40) / cols, 560 / rows);
    const gw = cols * cell, gh = rows * cell;
    const x0 = L.cx - gw / 2, y0 = L.stage.y + 20 + (600 - gh) / 2;
    for (let i = 0; i < n; i++) {
      const r = Math.floor(i / cols), c = i % cols;
      const x = x0 + cell * (c + 0.5), y = y0 + cell * (r + 0.5);
      const hl = b.hlIdx ? b.hlIdx.includes(i) : i < k;
      const d0 = 0.05 + i * 0.03;
      const a = M.seg(age, d0, d0 + 0.15);
      if (a <= 0) continue;
      const on = hl && age >= 0.45 + (b.hlIdx ? b.hlIdx.indexOf(i) : i) * (b.stagger ?? 0.14);
      ctx.save(); ctx.globalAlpha *= a;
      if (on) {
        const p = M.ease.outBack(M.seg(age, 0.45 + (b.hlIdx ? b.hlIdx.indexOf(i) : i) * (b.stagger ?? 0.14), 0.75 + (b.hlIdx ? b.hlIdx.indexOf(i) : i) * (b.stagger ?? 0.14)));
        ctx.beginPath(); ctx.arc(x, y, cell * 0.46 * p, 0, Math.PI * 2); ctx.fillStyle = M.rgba(col(b.color || 'yel'), 0.22); ctx.fill();
        ctx.lineWidth = 4; ctx.strokeStyle = col(b.color || 'yel'); ctx.stroke();
        C.icon(ctx, b.hlIcon || b.icon || '🧑', x, y, cell * 0.62);
      } else {
        ctx.filter = 'grayscale(1)'; ctx.globalAlpha *= 0.32;
        C.icon(ctx, b.icon || '🧑', x, y, cell * 0.62);
      }
      ctx.restore();
    }
    if (b.label) C.rich(ctx, b.label, L.cx, y0 + gh + 100, { size: 60, weight: 900, color: '#fff', maxW: L.stage.w, alpha: M.seg(age, 0.5, 0.8) });
  };

  // ---------------------------------------------------------------- calc: 계산 과정 → 결과
  R.calc = (ctx, b, age) => {
    const C = CL(), L = C.L, rows = b.rows || [];
    const st = b.stagger ?? 0.5, lh = 104;
    const blockH = rows.length * lh + 210;
    const y0 = L.stage.y + (L.stage.h - blockH) / 2 + 60;
    rows.forEach((r, i) => {
      const d0 = 0.05 + i * st;
      const k = M.ease.outCubic(M.seg(age, d0, d0 + 0.25));
      if (k <= 0) return;
      C.rich(ctx, r, L.cx + (1 - k) * 60, y0 + i * lh, { size: 58, weight: 800, color: '#fff', maxW: L.stage.w - 40, alpha: k });
    });
    const rd = 0.05 + rows.length * st + 0.1;
    const rk = M.ease.outBack(M.seg(age, rd, rd + 0.3));
    if (rk > 0 && b.result) {
      const ry = y0 + rows.length * lh + 90;
      ctx.fillStyle = M.rgba(C.C.yel, 0.5); ctx.fillRect(L.cx - 380 * rk, ry - 140, 760 * rk, 4);
      ctx.save(); ctx.translate(L.cx, ry - 30); ctx.scale(rk, rk); ctx.translate(-L.cx, -(ry - 30));
      C.rich(ctx, b.result, L.cx, ry, { size: b.resultSize || 104, weight: 900, color: C.C.yel, maxW: L.stage.w, shadow: { color: M.rgba(C.C.yel, 0.35), blur: 30, y: 0 } });
      ctx.restore();
    }
  };

  // ---------------------------------------------------------------- gauge: 막대 하나로 비율
  R.gauge = (ctx, b, age) => {
    const C = CL(), L = C.L;
    const cd = b.count == null ? 1.0 : b.count;
    const k = M.ease.outCubic(M.seg(age, 0.1, 0.1 + cd));
    if (b.label) C.rich(ctx, b.label, L.cx, 720, { size: 50, weight: 800, color: C.C.sub, maxW: 880 });
    const c = col(b.color || 'yel');
    C.bigNum(ctx, b.value * k, L.cx, 900, { dec: b.dec || 0, unit: b.unit, plain: b.plain, size: b.size || 150, color: c, maxW: 860 });
    const x0 = L.stage.x + 50, x1 = L.right - 10, y = 990, h = 62;
    ctx.beginPath(); ctx.roundRect(x0, y, x1 - x0, h, h / 2); ctx.fillStyle = '#262631'; ctx.fill();
    const f = M.clamp((b.value / (b.max || 100)) * k);
    ctx.beginPath(); ctx.roundRect(x0, y, Math.max(h, (x1 - x0) * f), h, h / 2); ctx.fillStyle = c; ctx.fill();
    if (b.mark) {
      const mx = x0 + (x1 - x0) * M.clamp(b.mark.v / (b.max || 100));
      ctx.fillStyle = '#fff'; ctx.fillRect(mx - 3, y - 18, 6, h + 36);
      if (b.mark.text) C.rich(ctx, b.mark.text, mx, y - 34, { size: 34, weight: 800, color: '#fff', maxW: 400 });
    }
    if (b.left) C.rich(ctx, b.left, x0, y + h + 56, { size: 34, weight: 700, color: C.C.dim, align: 'left' });
    if (b.right) C.rich(ctx, b.right, x1, y + h + 56, { size: 34, weight: 700, color: C.C.dim, align: 'right' });
    if (b.sub) C.rich(ctx, b.sub, L.cx, 1215, { size: 44, weight: 800, color: '#fff', maxW: 880, alpha: M.seg(age, cd, cd + 0.3) });
  };

  // ---------------------------------------------------------------- 진행
  function init(d) {
    D = d; B = d.beats; O = d.outro;
    // 같은 그래프가 이어지는 비트 묶음의 시작 시각 (확대·등장 애니메이션이 다시 시작되지 않게)
    B.forEach((b, i) => { const p = B[i - 1]; b.cs = p && b.chart && p.chart === b.chart ? p.cs : b.t0; });
    const flags = new Set(d.flags || []);
    const scan = (o) => { if (!o || typeof o !== 'object') return; if (typeof o.icon === 'string' && M.CL.isFlag(o.icon)) flags.add(o.icon); Object.values(o).forEach((v) => { if (v && typeof v === 'object') scan(v); }); };
    B.forEach(scan);
    return M.preloadFlags([...flags], '4x3').then(() => ({
      duration: d.total, intro: 0, animEnd: O.t0, cues: [], sfx: d.sfx || [], triumphant: d.triumphant !== false,
      intensityAt: (s) => {
        if (s >= O.t0) return 0.5;
        const b = beatAt(s);
        return b.hook && s - b.t0 < 2.5 ? 0.95 : b.energy ?? 0.6;
      },
    }));
  }
  function idxAt(t) { let i = 0; for (let j = 0; j < B.length; j++) if (t >= B[j].t0) i = j; return i; }
  const beatAt = (t) => B[idxAt(t)];
  const punch = (age) => (age < 0 ? 0 : Math.exp(-age / 0.16) * Math.min(1, age / 0.03));

  function frame(ctx, t) {
    const C = CL(), L = C.L;
    C.bg(ctx, t);
    const outro = t >= O.t0;
    const i = idxAt(t), b = B[i], prev = B[i - 1];
    const age = t - b.t0, gage = t - b.cs;
    if (!outro) {
      const same = prev && b.cs !== b.t0;
      const ent = i === 0 || same ? 1 : M.ease.outCubic(M.seg(age, 0, 0.22));
      const grpEnd = B.filter((x) => x.cs === b.cs).reduce((a, x) => Math.max(a, x.t1), b.t1);
      const drift = 1 + 0.014 * M.seg(t, b.cs, grpEnd);
      const pk = b.hook && i > 0 ? punch(age) : 0;
      const slam = i === 0 ? 0.06 * (1 - M.ease.outCubic(M.seg(t, 0, 0.28))) : 0;
      const sc = drift * (1 + 0.045 * pk + slam) * (0.965 + 0.035 * ent);
      ctx.save();
      ctx.globalAlpha *= ent;
      ctx.translate(L.cx, 940 + (1 - ent) * 46); ctx.scale(sc, sc); ctx.translate(-L.cx, -940);
      const rage = i === 0 && b.instant !== false ? age + 5 : same && b.kind !== 'line' ? gage : age;
      (R[b.kind] || R.text)(ctx, b, rage, t);
      ctx.restore();
    } else {
      C.ask(ctx, t, O.t0, O);
    }
    C.title(ctx, D.title, t);
    // 자막
    if (!outro) {
      const caps = b.caps || (b.cap ? [[0, b.cap]] : []);
      let cur = null, at = 0;
      caps.forEach(([a, s]) => { if (age >= a) { cur = s; at = a; } });
      if (cur) C.caption(ctx, cur, i === 0 && at === 0 ? age + 1 : age - at, { hook: b.hook && at === 0 && b.capBox !== false });
    } else {
      C.caption(ctx, O.cap || '*댓글로 A, B 골라줘!*', t - O.t0 - 0.9, {});
    }
    // 개미 (작게, 자막 왼쪽) — 장면마다 표정 리액션
    const mood = outro ? 'point' : b.react || (b.hook ? 'shock' : 'idle');
    const pm = outro ? null : prev ? prev.react || (prev.hook ? 'shock' : 'idle') : null;
    const mt0 = outro ? O.t0 : b.t0;
    const hopOn = outro || (mood !== 'idle' && (b.hook || mood !== pm));
    const hop = hopOn ? Math.sin(M.seg(t - mt0, 0, 0.36) * Math.PI) * 24 : 0;
    M.MASCOT.draw(ctx, L.mascot.x, L.mascot.y - hop, L.mascot.s, mood, t);
    if (!outro && b.say && age > 0.15 && age < (b.sayDur || 1.9)) {
      const k = M.ease.outBack(M.seg(age, 0.15, 0.35));
      ctx.save(); ctx.translate(L.mascot.x + 50, L.mascot.y - 175); ctx.scale(k, k);
      M.MASCOT.say(ctx, b.say, 0, 0, { size: 34, comic: false });
      ctx.restore();
    }
    // 훅 순간 살짝 번쩍
    if (!outro && b.hook) {
      const fa = i === 0 ? 0 : 0.11 * (1 - M.seg(age, 0, 0.16));
      if (fa > 0) { ctx.fillStyle = `rgba(255,255,255,${fa})`; ctx.fillRect(0, 0, W, M.H); }
    }
  }
  return { init, frame, R };
})();
