// ed_gold.js — A안: "금도 고점에 사면 26년 물린다" 금값 190년 (에디토리얼)
'use strict';
M.scenes.ed_gold = (() => {
  const E = () => M.ED;
  const X0 = 170, X1 = 900, Y0 = 690, Y1 = 1300;
  const DAY = 86400000;
  let D, T, X, n, evIdx, evT, runMax;
  const usd = (v) => `$${M.fmt.comma(Math.round(v))}`;

  function init(d) {
    D = d; n = d.dates.length - 1;
    evIdx = d.events.map((e) => d.dates.findIndex((t) => t >= e.date - 15 * DAY));
    runMax = new Float64Array(n + 1);
    for (let i = 0; i <= n; i++) runMax[i] = Math.max(i ? runMax[i - 1] : 0, d.values[i]);
    T = { intro: 2.0, main: 42, hold: 2.6, outro: 7.0 };
    T.mainEnd = T.intro + T.main; T.end = T.mainEnd + T.hold; T.total = T.end + T.outro;
    const i71 = evIdx[1];
    const slow = evIdx.map((i) => ({ at: i - 6, width: 26, k: 7 }));
    slow.push({ at: (i71 + n) / 2, width: (n - i71) * 0.45, k: 2.2 });   // 1971 이후를 더 천천히
    const w = M.warp(n, slow, { endSlow: 2, startSlow: 0.5 });
    X = (t) => (t <= T.intro ? 0 : t >= T.mainEnd ? n : w((t - T.intro) / T.main));
    evT = evIdx.map((i) => M.timeOf(X, i, T.intro, T.mainEnd));
    return Promise.resolve({
      duration: T.total, intro: T.intro, animEnd: T.end, cues: evT, triumphant: true,
      intensityAt: (s) => (s < T.intro ? 0 : s >= T.end ? 1 : 0.2 + 0.7 * (X(s) / n)),
    });
  }
  const val = (k) => { const i = Math.min(Math.floor(k), n), j = Math.min(i + 1, n); return D.values[i] + (D.values[j] - D.values[i]) * (k - i); };
  const yearOf = (k) => new Date(D.dates[Math.min(n, Math.floor(k))]).getUTCFullYear();

  function chart(ctx, k) {
    const { INK, RED, GRAY, PAPER } = E();
    const v = val(k), hi = Math.min(n, Math.floor(k));
    const ymax = Math.max(60, runMax[hi] * 1.18, v * 1.18);
    const lx = (i) => X0 + ((X1 - X0) * i) / n;
    const ly = (p) => Y1 - ((Y1 - Y0) * p) / ymax;
    // 눈금
    const raw = ymax / 4.5, p10 = Math.pow(10, Math.floor(Math.log10(raw)));
    const step = [1, 2, 2.5, 5, 10].map((m) => m * p10).find((s) => s >= raw);
    ctx.save();
    for (let g = step; g < ymax; g += step) {
      ctx.strokeStyle = 'rgba(80,60,30,0.18)'; ctx.setLineDash([2, 6]); ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(X0, ly(g)); ctx.lineTo(X1 + 40, ly(g)); ctx.stroke();
      M.text(ctx, usd(g), X0 - 14, ly(g) + 8, { fam: 'serif', weight: 700, size: 22, color: GRAY, align: 'right' });
    }
    ctx.setLineDash([]);
    [1850, 1900, 1950, 2000].forEach((yy) => {
      const i = D.dates.findIndex((t) => new Date(t).getUTCFullYear() >= yy);
      ctx.fillStyle = INK; ctx.fillRect(lx(i) - 1, Y1, 2, 10);
      M.text(ctx, yy, lx(i), Y1 + 40, { fam: 'serif', weight: 700, size: 24, color: INK, align: 'center' });
    });
    ctx.fillStyle = INK; ctx.fillRect(X0, Y1, X1 - X0 + 40, 2);
    // 고정 시대 음영
    const i71 = evIdx[1];
    const fx1 = lx(Math.min(hi, i71));
    ctx.fillStyle = 'rgba(139,132,120,0.10)'; ctx.fillRect(X0, Y0, fx1 - X0, Y1 - Y0);
    ctx.strokeStyle = 'rgba(139,132,120,0.25)'; ctx.lineWidth = 1;
    for (let x = X0; x < fx1; x += 14) { ctx.beginPath(); ctx.moveTo(x, Y1); ctx.lineTo(Math.min(x + 60, fx1), Y1 - 60); ctx.stroke(); }
    if (hi > 400) M.text(ctx, '금본위제 · 사실상 고정 가격', X0 + 20, Y1 - 90, { fam: 'serif', weight: 700, size: 26, color: GRAY, alpha: M.clamp((hi - 400) / 200) });
    ctx.restore();
    // 선
    ctx.save();
    ctx.beginPath();
    for (let i = 0; i <= hi; i++) (i ? ctx.lineTo : ctx.moveTo).call(ctx, lx(i), ly(D.values[i]));
    ctx.lineTo(lx(k), ly(v));
    ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.lineJoin = 'round'; ctx.stroke();
    ctx.restore();
    // 지난 사건 번호
    evIdx.forEach((i, j) => {
      if (i > hi) return;
      const x = lx(i), y = ly(D.values[i]);
      ctx.beginPath(); ctx.arc(x, y, 12, 0, Math.PI * 2);
      ctx.fillStyle = PAPER; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = RED; ctx.stroke();
      M.text(ctx, j + 1, x, y + 1, { size: 15, weight: 900, color: RED, align: 'center', base: 'middle' });
    });
    // 현재 점 + 가격표
    const cx = lx(k), cy = ly(v);
    ctx.beginPath(); ctx.arc(cx, cy, 11, 0, Math.PI * 2); ctx.fillStyle = RED; ctx.fill();
    const tx = Math.min(cx + 18, X1 - 120), ty = Math.max(Y0 + 40, cy - 18);
    ctx.save(); ctx.fillStyle = 'rgba(243,237,225,0.92)'; ctx.fillRect(tx - 6, ty - 36, 200, 48); ctx.restore();
    M.text(ctx, usd(v), tx, ty, { fam: 'serif', weight: 800, size: 38, color: RED, tab: true });
    M.text(ctx, yearOf(k), X1 + 30, Y0 - 24, { fam: 'serif', weight: 800, size: 46, color: INK, align: 'right' });
    return v;
  }

  function frame(ctx, t) {
    const { INK, RED, GRAY, SUBINK, L, R } = E();
    E().paper(ctx);
    const s = D.stats;
    const hookA = 1 - M.seg(t, 1.5, 1.9);
    if (hookA > 0) {
      E().masthead(ctx, 9, M.seg(t, 0, 0.3));
      ctx.save(); ctx.globalAlpha = hookA * M.seg(t, 0.05, 0.4);
      M.text(ctx, '■ 금값 190년 기획', L, 420, { size: 30, weight: 800, color: RED, ls: 1 });
      M.text(ctx, `${s.p80 ? '1980' : ''}년에 금을 산 사람은`, L, 560, { fam: 'serif', weight: 800, size: 92, color: INK });
      const hl = M.ease.outCubic(M.seg(t, 0.35, 0.9));
      ctx.fillStyle = 'rgba(200,16,46,0.16)'; ctx.fillRect(L - 6, 618, 560 * hl, 64);
      M.text(ctx, `${s.wait80}년을`, L, 690, { fam: 'serif', weight: 800, size: 120, color: RED });
      M.text(ctx, '기다렸다', L, 830, { fam: 'serif', weight: 800, size: 120, color: INK });
      E().rule(ctx, 900, 2);
      M.text(ctx, '안전자산이라던 금도, 고점에 사면 얘기가 달랐다.', L, 960, { size: 30, weight: 500, color: SUBINK });
      M.text(ctx, `${s.y0}년부터 ${s.y1}년까지, 금값 190년을 따라가 본다.`, L, 1006, { size: 30, weight: 500, color: SUBINK });
      M.text(ctx, usd(s.p80), R + 10, 1420, { fam: 'serif', weight: 800, size: 260, align: 'right', color: 'rgba(200,16,46,0)', stroke: { color: 'rgba(200,16,46,0.35)', width: 3 } });
      M.text(ctx, '1980년 1월 금 1온스 (월평균)', R, 1480, { size: 24, weight: 700, color: GRAY, align: 'right' });
      ctx.restore();
      E().stamp(ctx, `${s.wait80}년 물림`, '1980 → 2006', 290, 1180, -0.12, M.seg(t, 0.7, 1.0) * hookA);
    }
    if (t > 1.5 && t < T.end + 0.6) {
      const a = M.seg(t, 1.6, 2.1), k = X(t);
      ctx.save(); ctx.globalAlpha = a;
      E().masthead(ctx, 9);
      E().kicker(ctx, '금값 190년 기획', 222);
      E().headline(ctx, [['금도 고점에 사면', false], [`${s.wait80}년 물린다`, true]], 318, 74);
      M.text(ctx, `금 1온스 가격(달러, 월평균) · ${s.y0} → ${s.y1}`, L, 476, { size: 28, weight: 500, color: SUBINK });
      M.text(ctx, `글·그래픽 경제 타임랩스  |  ${D.source.replace('자료: ', '자료 ')}`, L, 520, { size: 20, weight: 600, color: GRAY, maxW: R - L });
      E().rule(ctx, 548, 1.5);
      const v = chart(ctx, k);
      E().numCols(ctx, [['1971년 닉슨 쇼크', usd(s.p71)], [`${yearOf(k)}년`, usd(v), true], ['1971년 대비', `×${Math.max(1, Math.round(v / s.p71))}`]], 1370);
      E().footer(ctx, 9);
      ctx.restore();
      // 사건: 도장 + 설명 띠
      let ev = -1;
      evT.forEach((te, i) => { if (t >= te && t - te < 2.8) ev = i; });
      if (ev >= 0) {
        const e = D.events[ev], age = t - evT[ev];
        const ea = M.seg(age, 0, 0.3) * (1 - M.seg(age, 2.4, 2.8));
        const left = X0 + ((X1 - X0) * evIdx[ev]) / n > 560;
        if (e.shake) E().stamp(ctx, e.short, `${e.chip} · ${usd(e.price)}`, left ? 400 : 720, 860, left ? -0.1 : 0.08, ea, null, 400);
        ctx.save(); ctx.globalAlpha = ea;
        ctx.fillStyle = INK; ctx.fillRect(L, 556, R - L, 64);
        M.text(ctx, `${ev + 1}`, L + 36, 599, { fam: 'serif', weight: 800, size: 34, color: '#f3ede1', align: 'center' });
        M.text(ctx, `${e.chip}  ${e.title}`, L + 76, 599, { fam: 'serif', weight: 800, size: 30, color: '#f3ede1', maxW: 560 });
        M.text(ctx, e.sub, R - 20, 599, { size: 22, weight: 600, color: '#d9cfbd', align: 'right', maxW: 300 });
        ctx.restore();
      }
    }
    if (t >= T.end + 0.3) {
      const a = M.seg(t, T.end + 0.3, T.end + 0.8);
      ctx.save(); ctx.globalAlpha = a;
      E().paper(ctx); E().masthead(ctx, 9);
      E().kicker(ctx, '정리', 230);
      M.text(ctx, '금값 연대표', L, 330, { fam: 'serif', weight: 800, size: 96, color: INK });
      M.text(ctx, `${s.y0}–${s.y1} · 금 1온스 (달러, 월평균)`, L, 386, { size: 26, weight: 600, color: GRAY });
      E().rule(ctx, 420, 3);
      const rows = D.events.map((e) => [e.chip.slice(0, 4), e.short, usd(e.price), e.shake]);
      rows.push(['지금', `${s.nowDate} · 고점 대비 ${Math.round((s.now / s.ath - 1) * 100)}%`, usd(s.now), true]);
      E().table(ctx, rows, 490, t, T.end + 0.6, { rh: 82, size: 34, csize: 32, col2: 140, bw: 470, dotFrom: 640, dotTo: 200 });
      ctx.restore();
      M.text(ctx, `${s.wait80}년`, L, 1450, { fam: 'serif', weight: 800, size: 120, color: RED, alpha: M.seg(t, T.end + 1.8, T.end + 2.2) });
      M.text(ctx, '1980년 고점에 산 사람이 본전까지 기다린 시간', L, 1500, { size: 24, weight: 700, color: GRAY, alpha: M.seg(t, T.end + 1.8, T.end + 2.2) });
      E().stamp(ctx, '구독', '다음 호도 받아보기', 800, 1400, -0.08, M.seg(t, T.end + 2.2, T.end + 2.6), null, 330);
    }
  }
  return { init, frame };
})();
