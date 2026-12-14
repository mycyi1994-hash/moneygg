// arc_vix.js — C안: "공포에 사라" 공포지수(VIX) 40 돌파 10번, 그때 샀다면? (아케이드 스테이지)
'use strict';
M.scenes.arc_vix = (() => {
  const { CYAN, MAG, YEL, RED, GREEN } = M.ARC;
  const CX0 = 110, CX1 = 970, CY0 = 330, CY1 = 1010, VMAX = 90;
  const ICONS = ['📉', '⚠️', '📉', '🏦', '⚡', '📉', '🌏', '🦠', '🦠', '📦'];
  let D, T, X, W, evIdx, evT;
  const DAY = 86400000;

  function init(d) {
    D = d;
    W = d.dates.length - 1;
    T = { intro: 2.0, main: 46, hold: 1.5, outro: 7.5 };
    T.mainEnd = T.intro + T.main; T.end = T.mainEnd + T.hold; T.total = T.end + T.outro;
    evIdx = d.episodes.map((e) => {   // 주(週) 인덱스: 정점 달의 가장 높은 주
      let best = 0, bv = -1;
      d.dates.forEach((t, i) => { if (Math.abs(t - e.date) < 40 * DAY && d.vix[i] > bv) { bv = d.vix[i]; best = i; } });
      return best;
    });
    const w = M.warp(W, evIdx.map((i) => ({ at: i - 2, width: 9, k: 9 })), { endSlow: 2, startSlow: 1 });
    X = (t) => (t <= T.intro ? 0 : t >= T.mainEnd ? W : w((t - T.intro) / T.main));
    evT = evIdx.map((i) => M.timeOf(X, i, T.intro, T.mainEnd));
    return Promise.resolve({
      duration: T.total, intro: T.intro, animEnd: T.end, cues: evT.map((x) => x + 1.3), triumphant: true,
      intensityAt: (s) => (s < T.intro ? 0 : s >= T.end ? 1 : 0.3 + 0.6 * (X(s) / W)),
    });
  }
  const px = (x) => CX0 + ((CX1 - CX0) * x) / W;
  const py = (v) => CY1 - ((CY1 - CY0) * Math.min(v, VMAX)) / VMAX;
  const yearOf = (i) => new Date(D.dates[Math.min(W, Math.max(0, Math.round(i)))]).getUTCFullYear();

  function score(t) {
    let w = 0, l = 0, sum = 0;
    D.episodes.forEach((e, i) => { if (t >= evT[i] + 1.3 && e.ret != null) { if (e.ret > 0) w++; else l++; sum += e.ret; } });
    return { w, l, avg: w + l ? sum / (w + l) : 0 };
  }

  function frame(ctx, t) {
    const x = X(t), hi = Math.min(W, Math.floor(x));
    const v = D.vix[hi];
    M.ARC.bg(ctx, t);
    let ev = -1;
    evT.forEach((te, i) => { if (t >= te && t - te < 3.1) ev = i; });
    const age = ev >= 0 ? t - evT[ev] : -1;
    const [sx, sy] = ev >= 0 ? M.shakeOffset(age, 12, 0.45) : [0, 0];
    ctx.save(); ctx.translate(sx, sy);
    const ha = M.seg(t, 1.6, 2.0);
    ctx.globalAlpha = ha;
    // HUD 상단: 공포지수 / 연도 / 점수
    const sc = score(t);
    const fearCol = v >= 40 ? RED : v >= 25 ? YEL : GREEN;
    M.ARC.hudBox(ctx, 30, 40, 400, 230, fearCol);
    M.ARC.px(ctx, 'FEAR (VIX)', 58, 92, { size: 28, color: fearCol });
    M.ARC.px(ctx, v.toFixed(1), 56, 190, { size: 92, color: '#fff', tab: true });
    M.ARC.segBar(ctx, 58, 218, 344, 24, Math.min(1, v / VMAX), fearCol, 18);
    M.ARC.hudBox(ctx, 450, 40, 270, 230, CYAN);
    M.ARC.px(ctx, 'YEAR', 478, 92, { size: 28, color: CYAN });
    M.ARC.px(ctx, yearOf(x), 474, 196, { size: 86, color: '#fff', tab: true });
    M.ARC.hudBox(ctx, 740, 40, 310, 230, YEL);
    M.ARC.px(ctx, 'SCORE', 768, 92, { size: 28, color: YEL });
    M.ARC.px(ctx, `${sc.w}승 ${sc.l}패`, 766, 172, { size: 58, color: '#fff' });
    M.ARC.px(ctx, `평균 ${sc.avg >= 0 ? '+' : ''}${sc.avg.toFixed(1)}%`, 768, 232, { size: 30, color: sc.avg >= 0 ? GREEN : RED });
    // 차트 패널
    ctx.fillStyle = 'rgba(8,6,24,0.78)'; ctx.fillRect(CX0 - 70, CY0 - 40, CX1 - CX0 + 110, CY1 - CY0 + 110);
    ctx.strokeStyle = 'rgba(45,226,255,0.5)'; ctx.lineWidth = 3; ctx.strokeRect(CX0 - 70, CY0 - 40, CX1 - CX0 + 110, CY1 - CY0 + 110);
    [20, 40, 60, 80].forEach((g) => {
      ctx.strokeStyle = g === 40 ? 'rgba(255,51,85,0.9)' : 'rgba(255,255,255,0.10)';
      ctx.lineWidth = g === 40 ? 3 : 2; ctx.setLineDash(g === 40 ? [14, 10] : [4, 8]);
      ctx.beginPath(); ctx.moveTo(CX0, py(g)); ctx.lineTo(CX1, py(g)); ctx.stroke(); ctx.setLineDash([]);
      M.ARC.px(ctx, g, CX0 - 16, py(g) + 9, { size: 24, color: g === 40 ? RED : '#9f97d8', align: 'right' });
    });
    M.ARC.px(ctx, '공포 경보선 40', CX0 + 12, py(40) - 14, { size: 26, color: RED });
    for (let yy = 1990; yy <= 2025; yy += 5) {
      const i = D.dates.findIndex((d) => new Date(d).getUTCFullYear() === yy);
      if (i >= 0) M.ARC.px(ctx, `'${String(yy).slice(2)}`, px(i), CY1 + 42, { size: 24, color: '#9f97d8', align: 'center' });
    }
    // 선
    ctx.save();
    ctx.beginPath();
    for (let i = 0; i <= hi; i++) (i ? ctx.lineTo : ctx.moveTo).call(ctx, px(i), py(D.vix[i]));
    ctx.strokeStyle = CYAN; ctx.lineWidth = 3; ctx.shadowColor = CYAN; ctx.shadowBlur = 12; ctx.stroke();
    ctx.restore();
    // 40 넘은 곳은 빨간 막대
    ctx.save();
    for (let i = 0; i <= hi; i++) if (D.vix[i] >= 40) { ctx.fillStyle = 'rgba(255,51,85,0.35)'; ctx.fillRect(px(i) - 1.5, py(D.vix[i]), 3, py(40) - py(D.vix[i])); }
    ctx.restore();
    // 지난 스테이지 표시
    D.episodes.forEach((e, i) => {
      if (t < evT[i]) return;
      const ex = px(evIdx[i]), ey = py(D.vix[evIdx[i]]);
      const win = e.ret > 0, done = t >= evT[i] + 1.3;
      ctx.beginPath(); ctx.arc(ex, ey, 12, 0, Math.PI * 2);
      ctx.fillStyle = !done ? YEL : win ? GREEN : RED; ctx.fill();
      if (done) M.ARC.px(ctx, win ? 'W' : 'L', ex, ey - 20, { size: 24, color: win ? GREEN : RED, align: 'center' });
    });
    // 머리 점
    ctx.beginPath(); ctx.arc(px(x), py(v), 10, 0, Math.PI * 2); ctx.fillStyle = '#fff'; ctx.fill();
    // 진행 막대
    ctx.fillStyle = 'rgba(255,255,255,0.15)'; ctx.fillRect(110, 1100, 860, 10);
    ctx.fillStyle = CYAN; ctx.fillRect(110, 1100, 860 * (x / W), 10);
    ctx.restore();

    // 스테이지(공포 경보) 연출
    if (ev >= 0) {
      const e = D.episodes[ev];
      const a = M.seg(age, 0, 0.15) * (1 - M.seg(age, 2.8, 3.1));
      ctx.save(); ctx.globalAlpha = a;
      M.ARC.hudBox(ctx, 60, 1160, 960, 420, RED);
      M.ARC.px(ctx, `STAGE ${ev + 1}`, 100, 1218, { size: 32, color: YEL });
      if (age < 1.3) M.ARC.glitch(ctx, 'FEAR ALERT!', 700, 1222, 56, 0.6 + 0.4 * Math.abs(Math.sin(age * 12)), { color: '#ffd0d8' });
      else M.ARC.glitch(ctx, e.ret > 0 ? 'CLEAR!' : 'FAIL...', 760, 1226, 60, M.seg(age, 1.4, 1.6), { color: e.ret > 0 ? GREEN : RED });
      M.text(ctx, ICONS[ev] || '📉', 160, 1340, { size: 96, align: 'center', base: 'middle' });
      M.ARC.px(ctx, e.name, 250, 1316, { size: 44, color: '#fff', maxW: 740 });
      M.ARC.px(ctx, `${e.month}  ·  공포지수 ${e.vix}`, 250, 1372, { size: 32, color: '#ffc2c9' });
      M.ARC.segBar(ctx, 250, 1396, 700, 26, Math.min(1, e.vix / VMAX), RED, 22);
      if (age >= 0.9) {
        const ba = M.ease.outBack(M.seg(age, 0.9, 1.2));
        ctx.save(); ctx.translate(250 + 150, 1500); ctx.scale(ba, ba);
        ctx.fillStyle = MAG; ctx.shadowColor = MAG; ctx.shadowBlur = 24; ctx.fillRect(-150, -46, 300, 92);
        ctx.restore();
        M.ARC.px(ctx, '매수!', 400, 1516, { size: 48, color: '#fff', align: 'center', alpha: ba });
      }
      if (age >= 1.3) {
        const ra = M.ease.outBack(M.seg(age, 1.3, 1.6));
        const win = e.ret > 0;
        ctx.save(); ctx.translate(780, 1500); ctx.scale(ra, ra);
        M.ARC.px(ctx, '1년 뒤', 0, -46, { size: 30, color: '#e6e1ff', align: 'center' });
        M.ARC.glitch(ctx, `${win ? '+' : ''}${e.ret}%`, 0, 34, 76, 1, { color: win ? GREEN : RED });
        ctx.restore();
        M.ARC.burst(ctx, 780, 1480, 220 * M.seg(age, 1.3, 1.8), win ? GREEN : RED, 1 - M.seg(age, 1.5, 2.2));
      }
      ctx.restore();
      if (age < 0.3) {
        ctx.fillStyle = `rgba(255,30,60,${0.3 * (1 - age / 0.3)})`; ctx.fillRect(0, 0, M.W, M.H);
      }
    }
    // 훅
    const hookA = 1 - M.seg(t, 1.5, 1.9);
    if (hookA > 0) {
      ctx.save(); ctx.globalAlpha = hookA;
      ctx.fillStyle = 'rgba(5,3,18,0.6)'; ctx.fillRect(0, 0, M.W, M.H);
      M.ARC.glitch(ctx, 'FEAR', M.W / 2, 470, 190, 0.7 + 0.3 * Math.abs(Math.sin(t * 7)), { color: '#ffd0d8' });
      M.ARC.px(ctx, '공포지수가 40을 넘었을 때', M.W / 2, 620, { size: 54, color: CYAN, align: 'center' });
      M.ARC.px(ctx, '주식을 샀다면?', M.W / 2, 710, { size: 74, color: YEL, align: 'center' });
      M.ARC.px(ctx, `${D.episodes.length}번의 공포, 1년 뒤 결과는`, M.W / 2, 800, { size: 40, weight: 400, color: '#e6e1ff', align: 'center' });
      M.ARC.px(ctx, 'PRESS START', M.W / 2, 1000, { size: 44, color: '#fff', align: 'center', alpha: Math.abs(Math.sin(t * 5)) });
      ctx.restore();
    }
    // 엔딩: 결과표
    if (t >= T.end + 0.3) {
      const a = M.seg(t, T.end + 0.3, T.end + 0.8);
      ctx.save(); ctx.globalAlpha = a;
      ctx.fillStyle = 'rgba(5,3,18,0.9)'; ctx.fillRect(0, 0, M.W, M.H);
      M.ARC.checker(ctx, 100);
      M.ARC.glitch(ctx, 'RESULT', M.W / 2, 300, 110, a);
      M.ARC.px(ctx, '공포지수 40 돌파 → 그때 샀다면 1년 뒤', M.W / 2, 370, { size: 32, color: CYAN, align: 'center' });
      D.episodes.forEach((e, i) => {
        const y = 430 + i * 74, ra = M.seg(t, T.end + 0.5 + i * 0.08, T.end + 0.7 + i * 0.08);
        const win = e.ret > 0;
        ctx.save(); ctx.globalAlpha *= ra;
        ctx.fillStyle = 'rgba(255,255,255,0.05)'; ctx.fillRect(80, y - 6, 920, 62);
        M.ARC.px(ctx, e.month, 100, y + 38, { size: 32, color: '#c9c3ff', tab: true });
        M.ARC.px(ctx, e.name, 300, y + 38, { size: 32, color: '#fff', maxW: 470 });
        M.ARC.px(ctx, `${win ? '+' : ''}${e.ret}%`, 980, y + 38, { size: 38, color: win ? GREEN : RED, align: 'right', tab: true });
        ctx.restore();
      });
      const s = D.stats;
      M.ARC.hudBox(ctx, 80, 1190, 920, 150, YEL, M.seg(t, T.end + 1.5, T.end + 1.9));
      M.ARC.px(ctx, `${s.wins}승 ${s.n - s.wins}패 · 평균 +${s.avg}%`, M.W / 2, 1270, { size: 60, color: YEL, align: 'center', alpha: M.seg(t, T.end + 1.5, T.end + 1.9) });
      M.ARC.px(ctx, `지금 공포지수 ${s.now} (${s.nowDate}) → 평온`, M.W / 2, 1320, { size: 30, color: '#e6e1ff', align: 'center', alpha: M.seg(t, T.end + 1.8, T.end + 2.2) });
      const ca = M.seg(t, T.end + 2.4, T.end + 2.8);
      ctx.save(); ctx.globalAlpha = ca;
      ctx.fillStyle = MAG; ctx.shadowColor = MAG; ctx.shadowBlur = 30; ctx.fillRect(250, 1400, 580, 96);
      ctx.restore();
      M.ARC.px(ctx, '구독 = 다음 스테이지 🔥', M.W / 2, 1464, { size: 42, color: '#fff', align: 'center', alpha: ca });
      M.ARC.px(ctx, '※ 과거 결과일 뿐, 미래 수익을 보장하지 않아요 · S&P500 월평균, 배당 제외', M.W / 2, 1560, { size: 22, weight: 400, color: '#9f97d8', align: 'center', alpha: ca, maxW: 1000 });
      ctx.restore();
    }
    M.ARC.scanlines(ctx);
  }
  return { init, frame };
})();
