// app_life.js — B안: "한국인 기대수명, 세계 몇 위?" (UN 추정 · 인구 100만 이상 나라)
'use strict';
M.scenes.app_life = (() => {
  const A = () => M.APP;
  const TOAST_IDS = ['USA', 'DEU', 'GBR', 'CAN', 'FRA', 'SWE'];
  let D, T, X, n, hero, toasts, toastT;

  function init(d) {
    D = d; n = d.years.length - 1;
    hero = d.entities.find((e) => e.id === d.hero);
    toasts = d.entities.filter((e) => e.passYear && TOAST_IDS.includes(e.id)).sort((a, b) => a.passYear - b.passYear)
      .map((e) => ({ ...e, k: d.years.indexOf(e.passYear) }));
    T = { intro: 2.0, main: 42, hold: 2.6, outro: 6.8 };
    T.mainEnd = T.intro + T.main; T.end = T.mainEnd + T.hold; T.total = T.end + T.outro;
    const w = M.warp(n, toasts.map((e) => ({ at: e.k - 0.1, width: 0.8, k: 2.5 })), { endSlow: 2, startSlow: 1.2 });
    X = (t) => (t <= T.intro ? 0 : t >= T.mainEnd ? n : w((t - T.intro) / T.main));
    toastT = toasts.map((e) => M.timeOf(X, e.k, T.intro, T.mainEnd));
    return Promise.all([M.preloadFlags(d.flags, '1x1'), M.preloadFlags(d.flags)]).then(() => ({
      duration: T.total, intro: T.intro, animEnd: T.end, cues: toastT, triumphant: true,
      intensityAt: (s) => (s < T.intro ? 0 : s >= T.end ? 1 : 0.25 + 0.7 * (X(s) / n)),
    }));
  }
  const val = (arr, k) => {
    const i = Math.min(Math.floor(k), n), j = Math.min(i + 1, n);
    const a = arr[i], b = arr[j];
    if (a == null) return b; if (b == null) return a;
    return a + (b - a) * (k - i);
  };
  const yearOf = (k) => D.years[Math.min(n, Math.floor(k + 1e-6))];

  function rows(k) {
    const list = D.entities.map((e) => ({ ...e, v: val(e.values, k), r: e.ranks[Math.min(n, Math.round(k))] }))
      .filter((o) => o.v != null).sort((a, b) => b.v - a.v);
    const hi = list.findIndex((o) => o.id === D.hero);
    const keep = new Set([0, 1, 2]);
    for (let i = hi - 3; i <= hi + 2; i++) if (i >= 0 && i < list.length) keep.add(i);
    let i = hi + 3;
    while (keep.size < 9 && i < list.length) keep.add(i++);
    return [...keep].sort((a, b) => a - b).map((j) => list[j]);
  }

  function frame(ctx, t) {
    const { TXT, SUB, BLUE, BLUE_L, RED, RED_L, GREEN, GREEN_L } = A();
    A().bg(ctx);
    const hookA = 1 - M.seg(t, 1.5, 1.9);
    if (hookA > 0) {
      ctx.save(); ctx.globalAlpha = hookA;
      const pop = M.ease.outBack(M.seg(t, 0.05, 0.55));
      A().card(ctx, 70, 430, 940, 960, { r: 56 });
      ctx.save(); ctx.translate(M.W / 2, 620); ctx.scale(pop, pop);
      M.flag(ctx, 'kr', -90, -90, 180, 180, { shape: '1x1', circle: true });
      ctx.restore();
      M.text(ctx, `${D.stats.y0}년 한국인 기대수명`, M.W / 2, 860, { size: 56, weight: 800, color: TXT, align: 'center' });
      M.text(ctx, `겨우 ${D.stats.v0}세`, M.W / 2, 960, { size: 84, weight: 900, color: BLUE, align: 'center' });
      M.text(ctx, `세계 ${D.n}개국 중 ${D.stats.r0}위 · 지금은?`, M.W / 2, 1040, { size: 34, weight: 600, color: SUB, align: 'center' });
      A().button(ctx, `${D.stats.y1 - D.stats.y0}년 리포트 보기  →`, 1150, M.seg(t, 0.6, 0.9), { x: 150, w: 780, h: 120 });
      ctx.restore();
    }
    if (t > 1.5 && t < T.end + 0.6) {
      const a = M.ease.outCubic(M.seg(t, 1.6, 2.1));
      const k = X(t);
      const kv = val(hero.values, k), kr = D.rank[Math.min(n, Math.round(k))];
      ctx.save(); ctx.globalAlpha = a; ctx.translate(0, (1 - a) * 40);
      A().nav(ctx, '건강 리포트');
      A().spans(ctx, [['한국인 기대수명,', TXT]], 60, 262, 62);
      A().spans(ctx, [['세계 ', TXT], [`${kr}위`, BLUE], ['까지 왔어요', TXT]], 60, 346, 62);
      A().card(ctx, 40, 400, 1000, 360);
      M.text(ctx, `한국 기대수명 · ${yearOf(k)}년`, 90, 470, { size: 28, weight: 700, color: SUB });
      M.text(ctx, `${kv.toFixed(1)}세`, 86, 588, { size: 110, weight: 900, color: TXT, tab: true });
      A().chip(ctx, `${D.n}개국 중 ${kr}위`, 90, 650, BLUE_L, BLUE);
      A().chip(ctx, `${D.stats.y0}년보다 +${(kv - D.stats.v0).toFixed(1)}년`, 380, 650, RED_L, RED);
      // 스파크라인
      const sx0 = 90, sx1 = 990, sy0 = 690, sy1 = 740;
      const sY = (v) => sy1 - ((v - 30) / 60) * (sy1 - sy0);
      ctx.save(); ctx.beginPath();
      for (let i = 0; i <= Math.floor(k); i++) (i ? ctx.lineTo : ctx.moveTo).call(ctx, sx0 + ((sx1 - sx0) * i) / n, sY(hero.values[i]));
      ctx.lineTo(sx0 + ((sx1 - sx0) * k) / n, sY(kv));
      ctx.strokeStyle = BLUE; ctx.lineWidth = 5; ctx.lineJoin = 'round'; ctx.stroke(); ctx.restore();
      // 순위 목록
      A().card(ctx, 40, 790, 1000, 620);
      M.text(ctx, '기대수명 순위', 90, 858, { size: 34, weight: 800, color: TXT });
      M.text(ctx, `인구 100만 이상 ${D.n}개국`, 990, 858, { size: 24, weight: 600, color: SUB, align: 'right' });
      let prevR = 0;
      rows(k).forEach((o, i) => {
        const y = 900 + i * 56, me = o.id === D.hero;
        if (o.r - prevR > 1 && i > 0) M.text(ctx, '⋮', 104, y + 8, { size: 22, weight: 800, color: SUB, align: 'center' });
        prevR = o.r;
        if (me) { ctx.beginPath(); ctx.roundRect(60, y - 4, 960, 56, 18); ctx.fillStyle = BLUE_L; ctx.fill(); }
        M.text(ctx, o.r, 104, y + 34, { size: 24, weight: 800, color: me ? BLUE : SUB, align: 'center', tab: true });
        M.flag(ctx, o.flag, 140, y + 5, 40, 40, { shape: '1x1', circle: true });
        M.text(ctx, me ? '한국 (나)' : o.name, 196, y + 36, { size: 28, weight: 800, color: me ? BLUE : TXT, maxW: 380 });
        M.text(ctx, `${o.v.toFixed(1)}세`, 800, y + 36, { size: 27, weight: 800, color: TXT, align: 'right', tab: true });
        if (!me) {
          const passed = o.passYear && yearOf(k) >= o.passYear;
          if (passed) A().chip(ctx, '추월 ✓', 990, y + 26, GREEN_L, GREEN, { size: 21, h: 38, align: 'right' });
          else if (o.v > kv) A().chip(ctx, `+${(o.v - kv).toFixed(1)}년`, 990, y + 26, '#f2f4f6', SUB, { size: 21, h: 38, align: 'right' });
        }
      });
      // 1위까지
      const top = D.entities.map((e) => ({ ...e, v: val(e.values, k) })).filter((o) => o.v != null).sort((a, b) => b.v - a.v)[0];
      A().card(ctx, 40, 1440, 1000, 150);
      M.text(ctx, `1위 ${top.name}까지`, 90, 1500, { size: 28, weight: 700, color: SUB });
      M.text(ctx, top.id === D.hero ? '1위!' : `${(top.v - kv).toFixed(1)}년`, 990, 1506, { size: 44, weight: 900, color: BLUE, align: 'right', tab: true });
      A().progress(ctx, 90, 1532, 900, kv / top.v);
      ctx.restore();
      toasts.forEach((e, i) => A().toast(ctx, t - toastT[i], { flag: e.flag, title: `🎉 ${M.josa(e.name, '을', '를')} 추월했어요!`, sub: `${e.passYear}년 · 기대수명 기준` }, 2.4));
    }
    if (t >= T.end + 0.3) {
      const a = M.ease.outCubic(M.seg(t, T.end + 0.3, T.end + 0.8));
      ctx.save(); ctx.globalAlpha = a;
      A().bg(ctx); A().nav(ctx, '건강 리포트');
      A().card(ctx, 40, 190, 1000, 1220, { r: 48 });
      M.text(ctx, `${D.stats.y1 - D.stats.y0}년 성적표`, 100, 290, { size: 44, weight: 800, color: TXT });
      M.text(ctx, `+${(D.stats.v1 - D.stats.v0).toFixed(1)}년`, 96, 450, { size: 150, weight: 900, color: BLUE, tab: true });
      M.text(ctx, `${D.stats.v0}세 → ${D.stats.v1}세 · ${D.stats.r0}위 → ${D.stats.r1}위`, 100, 516, { size: 34, weight: 700, color: SUB });
      M.text(ctx, '추월한 나라', 100, 610, { size: 32, weight: 800, color: TXT });
      const passed = D.entities.filter((e) => e.passYear).sort((a, b) => a.passYear - b.passYear);
      passed.forEach((e, i) => {
        const col = i % 2, row = Math.floor(i / 2);
        const x = 100 + col * 450, y = 650 + row * 78, ra = M.seg(t, T.end + 0.6 + i * 0.07, T.end + 0.9 + i * 0.07);
        ctx.save(); ctx.globalAlpha *= ra;
        M.flag(ctx, e.flag, x, y, 48, 48, { shape: '1x1', circle: true });
        M.text(ctx, e.name, x + 64, y + 36, { size: 30, weight: 800, color: TXT });
        M.text(ctx, `${e.passYear}`, x + 400, y + 36, { size: 26, weight: 700, color: GREEN, align: 'right' });
        ctx.restore();
      });
      M.text(ctx, `※ ${D.source.replace('자료: ', '')}`, M.W / 2, 1380, { size: 22, weight: 600, color: SUB, align: 'center', alpha: M.seg(t, T.end + 1.6, T.end + 2.0), maxW: 940 });
      A().button(ctx, '구독하고 다음 리포트 받기', 1450, M.seg(t, T.end + 2.0, T.end + 2.4));
      ctx.restore();
    }
  }
  return { init, frame };
})();
