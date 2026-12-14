// app_hold.js — B안: "미국 주식, 몇 년 들고 있어야 안 잃을까?" (보유기간별 플러스 확률)
'use strict';
M.scenes.app_hold = (() => {
  const A = () => M.APP;
  let D, T, seg;
  const pct = (v) => `${v > 0 ? '+' : ''}${v}%`;

  function init(d) {
    D = d;
    T = { intro: 2.0, first: 10.5, step: 5.4, hold: 2.0, outro: 7.0 };
    seg = [{ t0: T.intro, t1: T.intro + T.first, i: 0 }];
    for (let i = 1; i < d.periods.length; i++) {
      const t0 = seg[seg.length - 1].t1;
      seg.push({ t0, t1: t0 + T.step, i });
    }
    T.mainEnd = seg[seg.length - 1].t1; T.end = T.mainEnd + T.hold; T.total = T.end + T.outro;
    const cues = seg.map((s) => s.t0 + 0.2);
    return Promise.resolve({
      duration: T.total, intro: T.intro, animEnd: T.end, cues, triumphant: true,
      intensityAt: (s) => (s < T.intro ? 0 : s >= T.end ? 1 : 0.3 + 0.6 * ((s - T.intro) / (T.mainEnd - T.intro))),
    });
  }
  const current = (t) => seg.find((s) => t >= s.t0 && t < s.t1) || seg[seg.length - 1];

  function frame(ctx, t) {
    const { TXT, SUB, BLUE, BLUE_L, RED, RED_L, LINE } = A();
    A().bg(ctx);
    // ── 훅
    const hookA = 1 - M.seg(t, 1.5, 1.9);
    if (hookA > 0) {
      ctx.save(); ctx.globalAlpha = hookA;
      const pop = M.ease.outBack(M.seg(t, 0.05, 0.55));
      A().card(ctx, 70, 430, 940, 960, { r: 56 });
      ctx.save(); ctx.translate(M.W / 2, 610); ctx.scale(pop, pop);
      M.text(ctx, '📈', 0, 10, { size: 170, align: 'center', base: 'middle' });
      ctx.restore();
      M.text(ctx, '미국 주식,', M.W / 2, 860, { size: 66, weight: 800, color: TXT, align: 'center' });
      M.text(ctx, '몇 년 들고 있어야', M.W / 2, 950, { size: 66, weight: 900, color: BLUE, align: 'center' });
      M.text(ctx, '안 잃을까?', M.W / 2, 1040, { size: 66, weight: 800, color: TXT, align: 'center' });
      M.text(ctx, `${D.y0}년부터 ${D.nYears}년 데이터로 확인`, M.W / 2, 1110, { size: 32, weight: 600, color: SUB, align: 'center' });
      A().button(ctx, '확률 보기  →', 1200, M.seg(t, 0.6, 0.9), { x: 150, w: 780, h: 120 });
      ctx.restore();
    }
    if (t > 1.5 && t < T.end + 0.6) {
      const a = M.ease.outCubic(M.seg(t, 1.6, 2.1));
      ctx.save(); ctx.globalAlpha = a; ctx.translate(0, (1 - a) * 40);
      A().nav(ctx, '투자 리포트');
      const sg = current(t), p = D.periods[sg.i];
      const sw = M.ease.inOutCubic(M.seg(t, sg.t0, sg.t0 + 0.6));
      const prev = D.periods[Math.max(0, sg.i - 1)];
      const win = M.lerp(sg.i ? prev.win : 0, p.win, sg.i ? sw : M.ease.outCubic(M.seg(t, T.intro + 0.5, T.intro + 6.5)));
      A().spans(ctx, [['미국 주식, ', TXT], [`${p.years}년`, BLUE], [' 들고 있으면', TXT]], 60, 262, 60);
      A().spans(ctx, [['플러스였던 확률은?', TXT]], 60, 344, 60);
      // 기간 선택 탭
      A().card(ctx, 40, 392, 1000, 104, { r: 52 });
      const tabW = 960 / D.periods.length;
      const selX = M.lerp(60 + (sg.i ? sg.i - 1 : 0) * tabW, 60 + sg.i * tabW, sg.i ? sw : 1);
      ctx.beginPath(); ctx.roundRect(selX + 4, 404, tabW - 8, 80, 40); ctx.fillStyle = BLUE; ctx.fill();
      D.periods.forEach((q, i) => M.text(ctx, `${q.years}년`, 60 + tabW * i + tabW / 2, 456, { size: 30, weight: 800, color: i === sg.i ? '#fff' : SUB, align: 'center' }));
      // 확률 카드 (도넛)
      A().card(ctx, 40, 526, 1000, 420);
      A().ring(ctx, 250, 736, 150, win / 100, RED, 34);
      M.text(ctx, `${win.toFixed(1)}%`, 250, 752, { size: 66, weight: 900, color: TXT, align: 'center', tab: true });
      M.text(ctx, '플러스 확률', 250, 800, { size: 26, weight: 700, color: SUB, align: 'center' });
      M.text(ctx, `${p.years}년 보유했다면`, 450, 640, { size: 34, weight: 800, color: TXT });
      M.text(ctx, `${M.fmt.comma(p.n)}번 중 ${M.fmt.comma(Math.round((p.n * p.win) / 100))}번 수익`, 450, 692, { size: 30, weight: 600, color: SUB });
      A().chip(ctx, `최악 ${pct(p.worst)} (${p.worstFrom}부터)`, 450, 766, '#eef3ff', BLUE, { size: 24, h: 46 });
      A().chip(ctx, `중간값 ${pct(p.median)}`, 450, 830, RED_L, RED, { size: 24, h: 46 });
      A().chip(ctx, `최고 ${pct(p.best)}`, 700, 830, RED_L, RED, { size: 24, h: 46 });
      // 아래 카드: 1단계는 연도별 수익률 점 분포, 이후엔 기간별 확률 막대
      A().card(ctx, 40, 976, 1000, 540);
      const showDots = 1 - M.seg(t, seg[1].t0 - 0.3, seg[1].t0 + 0.3);
      if (showDots > 0) {
        ctx.save(); ctx.globalAlpha *= showDots;
        M.text(ctx, `1년 수익률 분포 · ${D.nYears}년`, 90, 1040, { size: 32, weight: 800, color: TXT });
        M.text(ctx, `상승 ${D.upYears}년 · 하락 ${D.nYears - D.upYears}년`, 990, 1040, { size: 26, weight: 700, color: SUB, align: 'right' });
        const bins = [-50, -40, -30, -20, -10, 0, 10, 20, 30, 40, 50];
        const bw = 880 / (bins.length - 1), base = 1440, dot = 13;
        const counts = new Array(bins.length - 1).fill(0);
        const shown = Math.floor(D.annual.length * M.ease.outCubic(M.seg(t, T.intro + 0.4, T.intro + 5.5)));
        D.annual.slice(0, shown).forEach((o) => {
          const b = Math.max(0, Math.min(bins.length - 2, Math.floor((o.r + 50) / 10)));
          const cx = 100 + b * bw + bw / 2 + ((counts[b] % 5) - 2) * dot;
          const cy = base - Math.floor(counts[b] / 5) * dot - dot / 2;
          counts[b]++;
          ctx.beginPath(); ctx.arc(cx, cy, dot / 2 - 1, 0, Math.PI * 2);
          ctx.fillStyle = o.r >= 0 ? RED : BLUE; ctx.fill();
        });
        ctx.fillStyle = LINE; ctx.fillRect(100, base + 4, 880, 3);
        bins.forEach((b, i) => { if (i % 2 === 0) M.text(ctx, `${b}%`, 100 + i * bw, base + 44, { size: 22, weight: 700, color: SUB, align: 'center' }); });
        ctx.restore();
      }
      if (showDots < 1) {
        ctx.save(); ctx.globalAlpha *= 1 - showDots;
        M.text(ctx, '보유 기간별 플러스 확률', 90, 1040, { size: 32, weight: 800, color: TXT });
        const bw = 140, x0 = 110, base = 1430, hMax = 300;
        D.periods.forEach((q, i) => {
          const vis = i <= sg.i ? (i === sg.i ? sw : 1) : 0;
          const hh = (hMax * q.win) / 100 * vis;
          const x = x0 + i * (bw + 10);
          ctx.beginPath(); ctx.roundRect(x, base - hMax, bw - 30, hMax, 16); ctx.fillStyle = '#f2f4f6'; ctx.fill();
          if (hh > 0) { ctx.beginPath(); ctx.roundRect(x, base - hh, bw - 30, hh, 16); ctx.fillStyle = i === sg.i ? RED : '#ffb4bd'; ctx.fill(); }
          if (vis > 0) M.text(ctx, `${q.win.toFixed(1)}%`, x + (bw - 30) / 2, base - hh - 14, { size: 26, weight: 900, color: i === sg.i ? RED : SUB, align: 'center', alpha: vis });
          M.text(ctx, `${q.years}년`, x + (bw - 30) / 2, base + 42, { size: 26, weight: 800, color: i === sg.i ? TXT : SUB, align: 'center' });
        });
        ctx.restore();
      }
      ctx.restore();
      // 기간이 바뀔 때 알림
      const tsg = seg.find((s) => t >= s.t0 && t < s.t0 + 2.6 && s.i > 0);
      if (tsg) {
        const q = D.periods[tsg.i];
        A().toast(ctx, t - tsg.t0, { icon: '📈', title: `${q.years}년 들고 있었다면 ${q.win.toFixed(1)}%가 플러스`, sub: `최악의 경우 ${pct(q.worst)} · 중간값 ${pct(q.median)}` }, 2.6);
      }
    }
    // ── 엔딩
    if (t >= T.end + 0.3) {
      const a = M.ease.outCubic(M.seg(t, T.end + 0.3, T.end + 0.8));
      ctx.save(); ctx.globalAlpha = a;
      A().bg(ctx); A().nav(ctx, '투자 리포트');
      A().card(ctx, 40, 190, 1000, 1220, { r: 48 });
      M.text(ctx, '보유 기간별 성적표', 100, 290, { size: 44, weight: 800, color: TXT });
      M.text(ctx, '오래 들고 있을수록', 100, 380, { size: 52, weight: 800, color: TXT });
      A().spans(ctx, [['안 잃을 확률이 ', TXT], ['올라갔어요', RED]], 100, 456, 52);
      D.periods.forEach((q, i) => {
        const y = 540 + i * 118, ra = M.seg(t, T.end + 0.6 + i * 0.12, T.end + 0.9 + i * 0.12);
        ctx.save(); ctx.globalAlpha *= ra;
        M.text(ctx, `${q.years}년 보유`, 100, y + 40, { size: 34, weight: 800, color: TXT });
        M.text(ctx, `${q.win.toFixed(1)}%`, 980, y + 40, { size: 40, weight: 900, color: i === D.periods.length - 1 ? RED : TXT, align: 'right', tab: true });
        A().progress(ctx, 100, y + 64, 880, (q.win / 100) * ra, i === D.periods.length - 1 ? RED : '#ff9aa5', 18);
        ctx.restore();
      });
      M.text(ctx, '※ 미국 S&P500 월평균 지수, 배당 제외 · 과거 결과가 미래를 보장하지 않아요', M.W / 2, 1380, { size: 22, weight: 600, color: SUB, align: 'center', alpha: M.seg(t, T.end + 1.6, T.end + 2.0), maxW: 940 });
      A().button(ctx, '구독하고 다음 리포트 받기', 1450, M.seg(t, T.end + 2.0, T.end + 2.4));
      ctx.restore();
    }
  }
  return { init, frame };
})();
