// d_gold.js — D안 웹툰 액션: IMF 금 모으기 227톤, 지금 시세로는?
'use strict';
M.scenes.d_gold = (() => {
  const W = 1080;
  let D, hook, T, impacts, sfx, K, items;
  const seg = M.seg, E = M.ease;
  const jo = (x) => `${(x / 1e12).toFixed(1)}조원`;
  const eokToJo = (v) => v / 1e4;      // 억 → 조

  function init(d) {
    D = d;
    const X = M.CMX;
    hook = {
      style: 'comic', pre: d.hook.pre, big: d.hook.big, post: d.hook.post, bigSize: 230, preSize: 54,
      accent: X.RED, bg: (c, t) => X.bg(c, t, { color: '#ffc21a' }),
      burst: { kind: 'gold', n: 26, size: [40, 70], speed: [900, 1800] },
      trans: 'vhs', rewindTo: '1997', rewindFrom: 2026,
    };
    T = { A: 1.7, B: 7.4, C: 14.4, D: 20.4 };
    T.chart0 = T.D + 1.3; T.chart1 = T.chart0 + 13.2; T.E = T.chart1 + 1.8; T.end = T.E + 3.8; T.total = T.end + 6.6;
    T.fxDraw = [T.A + 0.5, T.A + 3.2];
    T.fxPeak = T.fxDraw[0] + (T.fxDraw[1] - T.fxDraw[0]) * (d.fx97.indexOf(Math.max(...d.fx97)) / (d.fx97.length - 1));
    T.imf = T.A + 3.9;
    // 날아드는 금붙이
    const r = M.rng(77);
    const icons = ['💍', '🥇', '🔑', '🏆', '⌚', '💍', '🪙', '📿'];
    items = Array.from({ length: 44 }, (_, i) => {
      const side = r() < 0.5 ? -1 : 1;
      return { t0: T.B + 0.5 + i * 0.105, icon: icons[i % icons.length], x0: side < 0 ? -80 : W + 80, y0: 500 + r() * 900, rot: (r() - 0.5) * 8, dx: (r() - 0.5) * 300 };
    });
    T.pileDone = items[items.length - 1].t0 + 0.6;
    // 차트 진행 (이정표에서 슬로)
    const n = d.vals.length - 1;
    const wp = M.warp(n, [...d.marks.map((m) => ({ at: m.k, width: 4, k: 2.2 })), { at: d.ath.k, width: 3, k: 3 }], { endSlow: 2.0 });
    K = (t) => (t <= T.chart0 ? 0 : t >= T.chart1 ? n : wp((t - T.chart0) / (T.chart1 - T.chart0)));
    T.markT = d.marks.map((m) => M.timeOf(K, m.k, T.chart0, T.chart1));
    T.athT = M.timeOf(K, d.ath.k, T.chart0, T.chart1);
    T.evT = d.events.map((e) => M.timeOf(K, e.k, T.chart0, T.chart1));
    // 효과음·카메라
    impacts = [{ t: T.fxPeak, amp: 26, zoom: 0.05 }, { t: T.imf, amp: 30, zoom: 0.07 }];
    sfx = M.FX.hookSfx(hook).concat([
      { t: T.A + 0.4, type: 'riser', dur: T.fxPeak - T.A - 0.4, gain: 0.6 },
      { t: T.fxPeak, type: 'hit', gain: 0.9 }, { t: T.imf, type: 'stamp', gain: 1 }, { t: T.imf + 0.05, type: 'buzz', gain: 0.5 },
      { t: T.B, type: 'swoosh', gain: 0.8 },
    ]);
    items.forEach((it, i) => { if (i % 2 === 0) sfx.push({ t: it.t0 + 0.55, type: 'coin', gain: 0.45 }); });
    sfx.push({ t: T.pileDone, type: 'hit', gain: 1 }, { t: T.pileDone + 0.1, type: 'kaching', gain: 0.9 }, { t: T.pileDone + 0.35, type: 'stamp', gain: 0.8 });
    impacts.push({ t: T.pileDone, amp: 32, zoom: 0.08, dur: 0.6 });
    sfx.push({ t: T.C, type: 'swoosh', gain: 0.8 }, { t: T.C + 0.4, type: 'slot', dur: 1.6, gain: 0.6 }, { t: T.C + 2.05, type: 'kaching', gain: 0.8 });
    sfx.push({ t: T.C + 2.8, type: 'cash', dur: 1.0, gain: 0.7 }, { t: T.C + 3.0, type: 'stamp', gain: 0.9 });
    sfx.push({ t: T.C + 4.4, type: 'stamp', gain: 1 }, { t: T.C + 4.5, type: 'applause', dur: 1.6, gain: 0.5 });
    impacts.push({ t: T.C + 2.05, amp: 18 }, { t: T.C + 3.0, amp: 18 }, { t: T.C + 4.4, amp: 24, zoom: 0.05 });
    sfx.push({ t: T.D, type: 'swoosh', gain: 0.8 }, { t: T.D + 0.3, type: 'pop', gain: 0.8 });
    T.markT.forEach((s) => { sfx.push({ t: s, type: 'stamp', gain: 0.9 }, { t: s, type: 'coin', gain: 0.5 }); impacts.push({ t: s, amp: 16, zoom: 0.03 }); });
    T.evT.forEach((s) => sfx.push({ t: s, type: 'pop', gain: 0.6 }));
    sfx.push({ t: T.athT, type: 'hit', gain: 1 }, { t: T.athT + 0.1, type: 'kaching', gain: 0.8 });
    impacts.push({ t: T.athT, amp: 30, zoom: 0.06 });
    sfx.push({ t: T.chart1 + 0.1, type: 'stamp', gain: 0.9 });
    sfx.push({ t: T.E, type: 'drop', gain: 1 }, { t: T.E + 0.25, type: 'kaching', gain: 0.9 }, { t: T.E + 0.3, type: 'applause', dur: 2.5, gain: 0.55 });
    impacts.push({ t: T.E, amp: 36, zoom: 0.1, dur: 0.7 });
    sfx.push({ t: T.end + 0.2, type: 'whoosh', gain: 0.7 });
    return M.preloadFlags(['kr', 'us'], '1x1').then(() => ({
      duration: T.total, intro: 1.7, animEnd: T.end, cues: [], sfx, triumphant: true,
      intensityAt: (s) => (s < 1.7 ? 0 : s >= T.end ? 1 : 0.35 + 0.65 * Math.min(1, (s - 1.7) / (T.end - 1.7))),
    }));
  }

  function scaleAt(ctx, cx, cy, s) { ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy); }
  function sectionIn(t, t0) { const k = E.outCubic(seg(t, t0, t0 + 0.28)); return 1 + 0.12 * (1 - k); }
  function line(ctx, pts, col, w) {
    ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
    ctx.strokeStyle = '#111'; ctx.lineWidth = w + 10; ctx.stroke();
    ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke();
    ctx.restore();
  }

  // ------------------------------------------------------------ A. 1997 환율 폭등
  function partA(ctx, t) {
    const X = M.CMX;
    X.bg(ctx, t, { color: '#ff6a5c', cy: 700 });
    ctx.save(); scaleAt(ctx, W / 2, 860, sectionIn(t, T.A));
    X.tag(ctx, '1997년 겨울', W / 2, 300, { size: 44, align: 'center' });
    X.title(ctx, '나라 곳간이 텅 비었다', W / 2, 420, { size: 84, grad: ['#ffffff', '#fff3a0'] });
    const px = 90, py = 520, pw = 900, ph = 620;
    X.panel(ctx, px, py, pw, ph, { rot: -0.01 }, (c) => {
      const lo = 700, hi = 2100;
      const xs = (i) => px + 60 + (i / (D.fx97.length - 1)) * (pw - 140);
      const ys = (v) => py + ph - 70 - ((v - lo) / (hi - lo)) * (ph - 140);
      c.strokeStyle = 'rgba(0,0,0,0.12)'; c.lineWidth = 2;
      [1000, 1500, 2000].forEach((v) => { c.beginPath(); c.moveTo(px + 40, ys(v)); c.lineTo(px + pw - 40, ys(v)); c.stroke(); M.text(c, `${M.fmt.comma(v)}원`, px + 50, ys(v) - 10, { size: 24, weight: 800, color: '#999' }); });
      M.text(c, D.fx97Dates[0], px + 60, py + ph - 24, { size: 26, weight: 800, color: '#666' });
      M.text(c, D.fx97Dates[D.fx97Dates.length - 1], px + pw - 80, py + ph - 24, { size: 26, weight: 800, color: '#666', align: 'right' });
      const p = E.inOutQuad(seg(t, T.fxDraw[0], T.fxDraw[1]));
      const nn = Math.max(1, Math.floor(p * (D.fx97.length - 1)));
      const pts = D.fx97.slice(0, nn + 1).map((v, i) => [xs(i), ys(v)]);
      if (pts.length > 1) line(c, pts, '#e8202a', 12);
      const last = pts[pts.length - 1];
      c.beginPath(); c.arc(last[0], last[1], 16, 0, Math.PI * 2); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 6; c.strokeStyle = '#111'; c.stroke();
      M.text(c, '1달러 =', px + 60, py + 70, { size: 36, weight: 900, color: '#111' });
      const cur = D.fx97[Math.min(nn, D.fx97.length - 1)];
      M.FX.slot(c, t < T.fxPeak ? cur : D.fxPeak, px + 200, py + 76, { size: 64, fam: 'title', color: '#e8202a', align: 'left', suffix: '원', sufSize: 40 });
    });
    const pa = t - T.fxPeak;
    if (pa >= 0) {
      X.sfx(ctx, '폭등!', 820, 640, 130, pa, { life: 10, rot: 0.1 });
      M.text(ctx, `최고 ${M.fmt.comma(D.fxPeak)}원 (${D.fxPeakDate})`, 360, 700, { size: 32, weight: 900, color: '#111', align: 'center', alpha: seg(pa, 0.2, 0.4) });
    }
    if (t >= T.imf) {
      M.FX.stamp(ctx, 'IMF 구제금융', W / 2, 1250, t - T.imf, { size: 96, rot: -0.1, color: '#e8202a', bg: 'rgba(255,255,255,0.9)' });
      X.bubble(ctx, '달러가 바닥났다!', 330, 1430, { size: 44, tx: 420, ty: 1320 });
    }
    ctx.restore();
  }

  // ------------------------------------------------------------ B. 장롱 속 금이 쏟아진다
  function pile(ctx, frac, cx, by) {
    const rowsN = [8, 7, 6, 5, 4, 3, 2, 1];
    const total = rowsN.reduce((a, b) => a + b, 0);
    let left = Math.round(frac * total);
    const bw = 116, bh = 58, spr = M.FX.goldSprite();
    rowsN.forEach((n, r) => {
      for (let j = 0; j < n && left > 0; j++, left--) {
        const x = cx - (n * bw) / 2 + j * bw, y = by - (r + 1) * (bh - 8);
        ctx.drawImage(spr, x, y, bw, bh);
      }
    });
  }
  function partB(ctx, t) {
    const X = M.CMX;
    X.bg(ctx, t, { color: X.YEL, cy: 1100 });
    ctx.save(); scaleAt(ctx, W / 2, 860, sectionIn(t, T.B));
    X.tag(ctx, '1998년 1월 ~ 4월', W / 2, 290, { size: 40, align: 'center' });
    X.title(ctx, '장롱 속 금을 꺼냈다', W / 2, 405, { size: 86, grad: ['#ffffff', '#ffe08a'] });
    const landed = items.filter((it) => t >= it.t0 + 0.55).length / items.length;
    const fr = E.outCubic(M.clamp(landed));
    // 카운터 2개
    X.panel(ctx, 70, 470, 440, 190, { rot: -0.02, fill: '#fff' });
    X.panel(ctx, 570, 470, 440, 190, { rot: 0.02, fill: '#fff' });
    M.text(ctx, '참여한 국민', 290, 530, { size: 34, weight: 900, color: '#666', align: 'center' });
    M.text(ctx, '모인 금', 790, 530, { size: 34, weight: 900, color: '#666', align: 'center' });
    M.FX.slot(ctx, D.people * fr, 290, 625, { size: 84, fam: 'title', color: '#111', suffix: '만 명', sufSize: 44 });
    M.FX.slot(ctx, D.tons * fr, 790, 625, { size: 84, fam: 'title', color: '#d98200', stroke: { color: '#111', width: 8 }, suffix: '톤', sufSize: 48 });
    // 금 더미
    M.FX.speedLines(ctx, W / 2, 1150, t, { n: 40, r0: 380, color: 'rgba(0,0,0,0.25)' });
    pile(ctx, fr, W / 2, 1330);
    // 날아드는 금붙이
    items.forEach((it) => {
      const a = t - it.t0;
      if (a < 0 || a > 0.75) return;
      const p = M.clamp(a / 0.55);
      const tx = W / 2 + it.dx, ty = 1330 - 8 * 50 * fr - 40;
      const x = M.lerp(it.x0, tx, p), y = M.lerp(it.y0, ty, p) - Math.sin(p * Math.PI) * 260;
      ctx.save(); ctx.globalAlpha *= 1 - seg(a, 0.55, 0.75);
      ctx.translate(x, y); ctx.rotate(it.rot * p);
      M.text(ctx, it.icon, 0, 0, { size: 96, align: 'center', base: 'middle' });
      ctx.restore();
      if (a > 0.55) M.FX.burst(ctx, t, { t0: it.t0 + 0.55, x: tx, y: ty, n: 6, kind: 'spark', seed: Math.round(it.t0 * 100), speed: [300, 700], life: [0.25, 0.4], size: [20, 34], g: 0, colors: ['#fff3a0', '#ffd43b'] });
    });
    if (t > T.B + 3.4) X.bubble(ctx, '아기 돌반지까지!', 300, 900, { size: 46, tx: 380, ty: 1020 });
    const pa = t - T.pileDone;
    if (pa >= 0) {
      X.boom(ctx, W / 2, 1010, 250 * E.outBack(seg(pa, 0, 0.25)), { fill: X.RED, rot: t * 0.6, spikes: 16 });
      M.text(ctx, `${D.tons}톤!`, W / 2, 1050, { fam: 'title', size: 120, color: '#fff', align: 'center', stroke: { color: '#111', width: 16 }, alpha: seg(pa, 0.05, 0.15) });
      M.FX.burst(ctx, t, { t0: T.pileDone, x: W / 2, y: 1010, n: 30, kind: 'coin', seed: 8, speed: [700, 1500], size: [44, 70] });
    }
    ctx.restore();
  }

  // ------------------------------------------------------------ C. 227톤 = 금괴 22만 7천 개 → 수출 → IMF 졸업
  function partC(ctx, t) {
    const X = M.CMX;
    X.bg(ctx, t, { color: '#7fd3ff', cy: 860 });
    const a = t - T.C;
    ctx.save(); scaleAt(ctx, W / 2, 860, sectionIn(t, T.C));
    X.title(ctx, `1kg 금괴로 치면`, W / 2, 330, { size: 70 });
    // 금괴 벽
    const cols = 24, rows = 22, bw = 38, bh = 19;
    const fillP = E.inOutCubic(seg(a, 0.3, 2.0));
    const nShow = Math.floor(fillP * cols * rows);
    X.panel(ctx, 60, 400, 960, 520, { fill: '#2a2140' }, (c) => {
      const spr = M.FX.goldSprite();
      for (let k = 0; k < nShow; k++) {
        const i = k % cols, j = Math.floor(k / cols);
        c.drawImage(spr, 78 + i * bw + (j % 2) * (bw / 2) - 8, 900 - (j + 1) * (bh + 2), bw, bh);
      }
    });
    ctx.save(); scaleAt(ctx, W / 2, 1040, M.FX.punch(a - 2.05, 0.15));
    M.FX.slot(ctx, D.bars * fillP, W / 2, 1060, { size: 130, fam: 'title', grad: ['#fff9c4', '#ffd600', '#ff8a00'], stroke: { color: '#111', width: 16 }, suffix: '개', sufSize: 70 });
    ctx.restore();
    if (a > 2.7 && a < 4.5) {
      const ka = a - 2.7;
      ctx.save(); ctx.globalAlpha *= 1 - seg(a, 4.2, 4.5);
      X.caption(ctx, `그때 시세로 약 ${(D.thenUsd / 1e8).toFixed(1)}억 달러`, W / 2, 1190, { size: 50, align: 'center', fill: X.YEL, rot: -0.02 });
      M.text(ctx, `(약 ${(D.thenKrw / 1e12).toFixed(1)}조원 · 금 1온스 $${D.gold98}, 1달러 ${M.fmt.comma(D.fx98)}원)`, W / 2, 1290, { size: 30, weight: 800, color: '#111', align: 'center', alpha: seg(ka, 0.2, 0.4) });
      ctx.restore();
    }
    M.FX.rain(ctx, t, { t0: T.C + 2.8, t1: T.C + 4.3, kind: 'bill', bill: 'usd', rate: 14, seed: 4, size: [60, 90], fall: 1300 });
    if (a > 4.3) {
      const ga = E.outBack(seg(a, 4.3, 4.55));
      ctx.save(); scaleAt(ctx, W / 2, 1280, ga);
      X.panel(ctx, 90, 1150, 900, 270, { rot: -0.015, fill: '#fff' });
      M.text(ctx, '2001.8.23', 300, 1235, { fam: 'title', size: 58, color: '#111', align: 'center' });
      M.text(ctx, 'IMF 빚 195억 달러', 300, 1310, { size: 40, weight: 900, color: '#111', align: 'center' });
      M.text(ctx, '예정보다 약 3년 빨리 다 갚음', 300, 1370, { size: 30, weight: 800, color: '#444', align: 'center' });
      ctx.restore();
      M.FX.stamp(ctx, 'IMF 졸업!', 770, 1285, a - 4.4, { size: 92, rot: -0.12, color: '#e8202a', bg: 'rgba(255,255,255,0.92)' });
      M.FX.burst(ctx, t, { t0: T.C + 4.4, x: 770, y: 1285, n: 50, kind: 'confetti', seed: 19, speed: [700, 1500] });
    }
    ctx.restore();
  }

  // ------------------------------------------------------------ D. 안 팔았다면? (1998 → 지금)
  function partD(ctx, t) {
    const X = M.CMX;
    X.bg(ctx, t, { color: '#ffc21a', cy: 380, raySpeed: 0.2 });
    const k = K(t), n = D.vals.length - 1;
    const i0 = Math.floor(k), f = k - i0;
    const v = i0 >= n ? D.vals[n] : M.lerp(D.vals[i0], D.vals[i0 + 1], f);
    // 금 비 (가치가 커질수록 많이)
    M.FX.rain(ctx, t, { t0: T.chart0, t1: T.E, kind: 'gold', rate: 2 + 10 * (v / D.ath.val), seed: 23, size: [40, 64], fall: 1100 });
    ctx.save(); scaleAt(ctx, W / 2, 860, sectionIn(t, T.D));
    if (t < T.chart0 + 0.2) {
      const a = t - T.D;
      X.bubble(ctx, '그 금, 안 팔고\n지금까지 갖고 있었다면?', W / 2, 820, { size: 64, tx: 420, ty: 1040 });
      X.sfx(ctx, '?!', 880, 600, 160, a - 0.3, { life: 2 });
    } else {
      // 숫자
      const ym = D.months[Math.min(n, Math.round(k))];
      X.tag(ctx, ym, W / 2, 285, { size: 42, align: 'center' });
      const lastMark = T.markT.filter((s) => t >= s).length;
      const pa = lastMark ? t - T.markT[lastMark - 1] : 9;
      ctx.save(); scaleAt(ctx, W / 2, 420, M.FX.punch(pa, 0.14));
      M.FX.slot(ctx, eokToJo(v), W / 2, 460, { size: 150, fam: 'title', dec: 1, grad: ['#ffffff', '#fff3a0', '#ffd600'], stroke: { color: '#111', width: 18 }, suffix: '조원', sufSize: 80 });
      ctx.restore();
      M.text(ctx, `금 1온스 $${M.fmt.comma(D.golds[Math.min(n, Math.round(k))])}`, W / 2, 540, { size: 34, weight: 900, color: '#111', align: 'center' });
      // 차트
      const px = 50, py = 590, pw = 980, ph = 840;
      X.panel(ctx, px, py, pw, ph, { rot: 0 }, (c) => {
        const top = Math.ceil(eokToJo(D.ath.val) / 10) * 10;
        const xs = (i) => px + 90 + (i / n) * (pw - 140);
        const ys = (val) => py + ph - 80 - (eokToJo(val) / top) * (ph - 150);
        c.strokeStyle = 'rgba(0,0,0,0.12)'; c.lineWidth = 2;
        for (let g = 10; g <= top; g += 10) {
          c.beginPath(); c.moveTo(px + 80, ys(g * 1e4)); c.lineTo(px + pw - 30, ys(g * 1e4)); c.stroke();
          M.text(c, `${g}조`, px + 70, ys(g * 1e4) + 9, { size: 26, weight: 900, color: '#888', align: 'right' });
        }
        [1998, 2005, 2010, 2015, 2020, 2026].forEach((y) => {
          const idx = D.months.findIndex((m) => m.startsWith(String(y)));
          if (idx >= 0) M.text(c, `${y}`, xs(idx), py + ph - 34, { size: 26, weight: 900, color: '#666', align: 'center' });
        });
        // 사건 표시
        D.events.forEach((e, j) => {
          if (t < T.evT[j]) return;
          const xa = xs(e.k);
          c.save(); c.setLineDash([8, 8]); c.strokeStyle = 'rgba(0,0,0,0.35)'; c.lineWidth = 3;
          c.beginPath(); c.moveTo(xa, py + 60); c.lineTo(xa, py + ph - 80); c.stroke(); c.restore();
          const ea = E.outBack(seg(t, T.evT[j], T.evT[j] + 0.25));
          c.save(); c.translate(xa, py + 90 + j * 62); c.scale(ea, ea);
          M.CMX.tag(c, `${e.when} ${e.label}`, 0, 0, { size: 26, align: 'center', bg: '#333' });
          c.restore();
        });
        const pts = [];
        for (let i = 0; i <= Math.min(n, i0); i++) pts.push([xs(i), ys(D.vals[i])]);
        if (i0 < n) pts.push([xs(k), ys(v)]);
        if (pts.length > 1) {
          c.save(); c.beginPath(); c.moveTo(pts[0][0], py + ph - 80);
          pts.forEach(([x, y]) => c.lineTo(x, y)); c.lineTo(pts[pts.length - 1][0], py + ph - 80); c.closePath();
          c.fillStyle = 'rgba(255,194,26,0.35)'; c.fill(); c.restore();
          line(c, pts, '#ffb300', 11);
        }
        const L = pts[pts.length - 1];
        c.beginPath(); c.arc(L[0], L[1], 17, 0, Math.PI * 2); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 6; c.strokeStyle = '#111'; c.stroke();
        // 최고점
        if (t >= T.athT) {
          const ax = xs(D.ath.k), ay = ys(D.ath.val);
          c.beginPath(); c.arc(ax, ay, 14, 0, Math.PI * 2); c.fillStyle = '#e8202a'; c.fill();
          M.CMX.tag(c, `최고 ${eokToJo(D.ath.val).toFixed(1)}조 (${D.ath.when})`, ax - 34, py + 44, { size: 30, align: 'right', bg: '#e8202a' });
        }
      });
      // 이정표 도장
      T.markT.forEach((s, j) => {
        const a = t - s;
        if (a < 0 || a > 1.6) return;
        M.FX.stamp(ctx, D.marks[j].label, 560, 860, a, { size: 74, rot: -0.12, color: '#e8202a', bg: 'rgba(255,255,255,0.92)', alpha: 1 - seg(a, 1.3, 1.6) });
      });
      if (t >= T.athT && t < T.athT + 1.6) X.sfx(ctx, '사상 최고!', 520, 1030, 110, t - T.athT, { life: 1.6, rot: -0.08 });
      if (t >= T.chart1) M.FX.stamp(ctx, `지금 ${jo(D.nowKrw)}`, 600, 1080, t - T.chart1 - 0.1, { size: 76, rot: -0.08, color: '#e8202a', bg: 'rgba(255,255,255,0.95)' });
    }
    ctx.restore();
  }

  // ------------------------------------------------------------ E. 마지막 한 방
  function partE(ctx, t) {
    const X = M.CMX;
    const a = t - T.E;
    X.bg(ctx, t, { color: X.YEL, cy: 760, raySpeed: 0.5 });
    M.FX.rain(ctx, t, { t0: T.E - 0.5, t1: T.end + 4, kind: 'gold', rate: 14, seed: 31, size: [44, 70], fall: 1200 });
    M.FX.rain(ctx, t, { t0: T.E, t1: T.end + 4, kind: 'coin', rate: 10, seed: 32, size: [40, 64], fall: 1000 });
    M.FX.speedLines(ctx, W / 2, 760, t, { n: 70, r0: 380, color: '#111', alpha: 0.6 });
    X.boom(ctx, W / 2, 760, 430 * E.outBack(seg(a, 0, 0.25)), { fill: X.RED, rot: t * 0.4, spikes: 20 });
    ctx.save(); scaleAt(ctx, W / 2, 760, M.lerp(2.4, 1, E.outCubic(seg(a, 0, 0.2))) * M.FX.punch(a - 0.2, 0.06));
    X.tag(ctx, `금 ${D.tons}톤`, W / 2, 560, { size: 46, align: 'center' });
    M.text(ctx, jo(D.nowKrw), W / 2, 830, { fam: 'title', size: 190, align: 'center', grad: ['#fff9c4', '#ffd600', '#ff8a00'], stroke: { color: '#111', width: 24 }, maxW: 980 });
    ctx.restore();
    M.FX.stamp(ctx, `그때의 ${D.ratio.toFixed(0)}배`, W / 2, 1090, a - 0.3, { size: 104, rot: -0.07, color: '#e8202a', bg: 'rgba(255,255,255,0.92)' });
    if (a > 0.9) X.caption(ctx, `국민 1인당 약 ${Math.round(D.perCapita / 1e4)}만원어치`, W / 2, 1300, { size: 52, align: 'center', rot: 0.02 });
    M.FX.burst(ctx, t, { t0: T.E, x: W / 2, y: 760, n: 80, kind: 'confetti', seed: 41, speed: [900, 2000] });
    M.FX.shock(ctx, W / 2, 760, a, { r1: 1000 });
  }

  // ------------------------------------------------------------ 엔딩
  function outro(ctx, t) {
    const X = M.CMX;
    const a = t - T.end;
    X.bg(ctx, t, { color: '#7fd3ff', cy: 860, raySpeed: 0.08 });
    M.FX.rain(ctx, t, { t0: T.end - 1.5, kind: 'coin', rate: 6, seed: 9, size: [40, 64], fall: 520 });
    const k = E.outBack(seg(a, 0.1, 0.5));
    ctx.save(); scaleAt(ctx, W / 2, 860, 0.8 + 0.2 * k);
    ctx.globalAlpha *= seg(a, 0.1, 0.3);
    X.panel(ctx, 70, 330, 940, 980, { rot: -0.01 });
    X.flagBadge(ctx, 'kr', W / 2, 460, 70);
    X.title(ctx, 'IMF 금 모으기', W / 2, 640, { size: 86, grad: ['#ffffff', '#ffd600'] });
    const rows = [
      [`약 ${D.people}만 명 · 금 ${D.tons}톤`, 46, '#111'],
      [`그때 약 ${(D.thenUsd / 1e8).toFixed(1)}억 달러 (${(D.thenKrw / 1e12).toFixed(1)}조원)`, 40, '#333'],
      [`지금 ${jo(D.nowKrw)} (${D.ratio.toFixed(0)}배)`, 54, '#e8202a'],
      [`최고점 ${eokToJo(D.ath.val).toFixed(1)}조원 (${D.ath.when})`, 36, '#333'],
    ];
    rows.forEach(([s, size, col], i) => {
      const ra = seg(a, 0.4 + i * 0.18, 0.7 + i * 0.18);
      M.text(ctx, s, W / 2, 760 + i * 105 + (1 - ra) * 30, { size, weight: 900, color: col, align: 'center', alpha: ra, maxW: 860 });
    });
    M.lines(ctx, D.source.replace(' · 금값', '\n금값'), W / 2, 1210, { size: 22, weight: 700, color: '#666', align: 'center', maxW: 880, alpha: seg(a, 1.2, 1.5), lh: 30 });
    ctx.restore();
    const ca = seg(a, 1.5, 1.9);
    if (ca > 0) {
      const pulse = 1 + 0.04 * Math.sin(a * 6);
      ctx.save(); ctx.translate(W / 2, 1420); ctx.scale(pulse * ca, pulse * ca);
      ctx.fillStyle = '#111'; ctx.fillRect(-330 + 8, -56 + 8, 660, 112);
      ctx.fillStyle = '#ff0033'; ctx.fillRect(-330, -56, 660, 112); ctx.lineWidth = 7; ctx.strokeStyle = '#111'; ctx.strokeRect(-330, -56, 660, 112);
      M.text(ctx, D.cta, 0, 16, { size: 44, weight: 900, color: '#fff', align: 'center' });
      ctx.restore();
    }
  }

  function main(ctx, t) {
    ctx.save();
    M.FX.cam(ctx, t, impacts, { drift: 3 });
    if (t < T.B) partA(ctx, t);
    else if (t < T.C) partB(ctx, t);
    else if (t < T.D) partC(ctx, t);
    else if (t < T.E) partD(ctx, t);
    else if (t < T.end) partE(ctx, t);
    else outro(ctx, t);
    ctx.restore();
    [T.B, T.C, T.D, T.E].forEach((s) => M.FX.flash(ctx, t - s, { a: 0.45, dur: 0.16 }));
    M.FX.flash(ctx, t - T.imf, { a: 0.5, dur: 0.2, color: '#ff2e3a' });
    M.FX.flash(ctx, t - T.pileDone, { a: 0.6, dur: 0.22 });
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
