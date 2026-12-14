// d_mcap.js — D안 웹툰 액션: 엔비디아 회사 하나가 일본 경제보다 크다 (시가총액 vs 나라 GDP)
'use strict';
M.scenes.d_mcap = (() => {
  const W = 1080;
  let D, hook, T, impacts, sfx;
  const seg = M.seg, E = M.ease;
  const NV = '#5aa000';
  const COS = [['nvda', '엔비디아', '#5aa000'], ['aapl', '애플', '#8b95a1'], ['googl', '알파벳', '#3b7ded'], ['msft', '마이크로소프트', '#f25022']];
  const X = () => M.CMX;
  const jo = (v) => `${v.toFixed(1)}조 달러`;
  function scaleAt(ctx, cx, cy, s) { ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy); }
  const inS = (t, t0) => 1 + 0.12 * (1 - E.outCubic(seg(t, t0, t0 + 0.28)));

  function init(d) {
    D = d;
    const C = M.CMX;
    hook = {
      style: 'comic', fast: true, pre: d.hook.pre, big: d.hook.big, post: d.hook.post, bigSize: 230,
      accent: C.RED, bg: (c, t) => C.bg(c, t, { color: C.YEL }),
      burst: { kind: 'bill', bill: 'usd', n: 22, size: [50, 80], speed: [900, 1800] },
      art: (c, t, cy) => {
        C.coBadge(c, 330, cy - 470, 112, '엔비디아', NV, { size: 44 });
        M.text(c, '>', 540, cy - 440, { fam: 'title', size: 120, color: '#e8202a', align: 'center', stroke: { color: '#111', width: 12 } });
        C.flagBadge(c, 'jp', 760, cy - 470, 108);
      },
      mascot: { mood: 'shock', x: 200, y: 1470, s: 1.1, t0: 0.3 },
    };
    T = { A: 1.7, A2: 3.9, B: 6.3 };
    T.rounds = D.rounds.map((_, i) => T.B + i * 3.0);
    T.C = T.B + D.rounds.length * 3.0 + 0.2;
    T.merge = T.C + 1.6; T.cmp = T.C + 3.0;
    T.D = T.C + 6.8; T.ss = T.D + 0.8; T.hy = T.D + 2.0;
    T.end = T.D + 5.6; T.total = T.end + 6.0;
    impacts = [{ t: T.A, amp: 18 }, { t: T.A2, amp: 14 }, { t: T.merge, amp: 34, zoom: 0.08, dur: 0.6 }, { t: T.ss, amp: 24, zoom: 0.05 }, { t: T.hy, amp: 24, zoom: 0.05 }];
    sfx = M.FX.hookSfx(hook).concat([{ t: T.A, type: 'pop', gain: 0.7 }, { t: T.A2, type: 'pop', gain: 0.7 }]);
    T.rounds.forEach((s, i) => {
      const win = D.rounds[i].win;
      sfx.push({ t: s, type: 'swoosh', gain: 0.7 }, { t: s + 0.35, type: 'punch', gain: 1 }, { t: s + 0.4, type: 'slot', dur: 0.7, gain: 0.45 },
        { t: s + 1.25, type: win ? 'stamp' : 'buzz', gain: win ? 0.9 : 0.6 });
      impacts.push({ t: s + 0.35, amp: 24, zoom: 0.05 }, { t: s + 1.25, amp: win ? 14 : 26, zoom: 0.03 });
    });
    sfx.push({ t: T.C, type: 'swoosh', gain: 0.8 }, { t: T.C + 0.5, type: 'riser', dur: 1.1, gain: 0.6 }, { t: T.merge, type: 'hit', gain: 1 },
      { t: T.merge + 0.2, type: 'slot', dur: 0.8, gain: 0.5 }, { t: T.cmp, type: 'pop', gain: 0.7 }, { t: T.cmp + 0.8, type: 'pop', gain: 0.7 },
      { t: T.D, type: 'swoosh', gain: 0.8 }, { t: T.ss, type: 'stamp', gain: 1 }, { t: T.ss + 0.05, type: 'kaching', gain: 0.7 },
      { t: T.hy, type: 'stamp', gain: 1 }, { t: T.hy + 0.1, type: 'applause', dur: 2, gain: 0.5 }, { t: T.end, type: 'whoosh', gain: 0.7 });
    return M.preloadFlags(D.flags, '1x1').then(() => ({
      duration: T.total, intro: 1.7, animEnd: T.end, cues: [], sfx, triumphant: true,
      intensityAt: (s) => (s < 1.7 ? 0 : s >= T.end ? 1 : 0.35 + 0.65 * Math.min(1, (s - 1.7) / (T.end - 1.7))),
    }));
  }

  // ------------------------------------------------------------ A. 시가총액 vs GDP 뜻
  function partA(ctx, t) {
    const C = X();
    C.bg(ctx, t, { color: '#9fd8ff', cy: 860 });
    ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, T.A));
    C.title(ctx, '잠깐, 이게 무슨 비교?', W / 2, 340, { size: 78 });
    const p1 = E.outBack(seg(t, T.A, T.A + 0.3));
    ctx.save(); ctx.translate(W / 2, 640); ctx.scale(p1, p1); ctx.translate(-W / 2, -640);
    C.panel(ctx, 90, 450, 900, 380, { rot: -0.015, fill: '#fff' });
    M.text(ctx, '💰', 220, 650, { size: 130, align: 'center', base: 'middle' });
    M.text(ctx, '시가총액', 340, 590, { fam: 'title', size: 70, color: NV, stroke: { color: '#111', width: 8 } });
    M.text(ctx, '= 회사 몸값', 340, 680, { size: 56, weight: 900, color: '#111' });
    M.text(ctx, '주가 × 주식 수', 340, 760, { size: 40, weight: 800, color: '#555' });
    ctx.restore();
    const p2 = E.outBack(seg(t, T.A2, T.A2 + 0.3));
    if (p2 > 0) {
      ctx.save(); ctx.translate(W / 2, 1060); ctx.scale(p2, p2); ctx.translate(-W / 2, -1060);
      C.panel(ctx, 90, 880, 900, 380, { rot: 0.015, fill: '#fff4b0' });
      M.text(ctx, '🏭', 220, 1080, { size: 130, align: 'center', base: 'middle' });
      M.text(ctx, 'GDP', 340, 1020, { fam: 'title', size: 70, color: '#1e6bff', stroke: { color: '#111', width: 8 } });
      M.text(ctx, '= 나라가 1년에 버는 돈', 340, 1110, { size: 52, weight: 900, color: '#111', maxW: 620 });
      M.text(ctx, '모든 생산을 더한 값', 340, 1190, { size: 40, weight: 800, color: '#555' });
      ctx.restore();
    }
    ctx.restore();
    M.MASCOT.draw(ctx, 170, 1490, 0.9, 'think', t);
  }

  // ------------------------------------------------------------ B. 라운드: 엔비디아 vs 나라
  function partB(ctx, t) {
    const C = X();
    const i = Math.min(D.rounds.length - 1, T.rounds.filter((s) => t >= s).length - 1);
    const r = D.rounds[i], s0 = T.rounds[i], a = t - s0;
    C.bg(ctx, t, { color: ['#ffb3d1', '#a8e6a1', '#9fd8ff', '#ffd600', '#ff9c9c'][i % 5], cy: 640 });
    ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, s0));
    C.tag(ctx, `ROUND ${i + 1}`, W / 2, 300, { size: 50, align: 'center' });
    C.title(ctx, `엔비디아 vs ${r.name}`, W / 2, 420, { size: 80 });
    const hit = E.outCubic(seg(a, 0, 0.35));
    const rec = a > 0.35 ? M.FX.punch(a - 0.35, 0.08) : 1;
    C.coBadge(ctx, M.lerp(-250, 270, hit), 620, 130 * rec, '엔비디아', NV, { size: 46 });
    C.flagBadge(ctx, r.flag, M.lerp(W + 250, 810, hit), 620, 130 * rec);
    if (a > 0.3) {
      C.boom(ctx, W / 2, 620, 100 * E.outBack(seg(a, 0.3, 0.5)), { fill: C.RED, rot: t, spikes: 12 });
      M.text(ctx, 'VS', W / 2, 646, { fam: 'title', size: 72, color: '#fff', align: 'center', stroke: { color: '#111', width: 12 } });
    }
    M.text(ctx, '시가총액', 270, 815, { size: 38, weight: 900, color: '#333', align: 'center' });
    M.text(ctx, `${r.name} GDP`, 810, 815, { size: 38, weight: 900, color: '#333', align: 'center' });
    const cnt = E.outCubic(seg(a, 0.4, 1.1));
    M.FX.slot(ctx, D.nvda * cnt, 270, 925, { size: 96, fam: 'title', dec: 1, grad: ['#ffffff', '#d9ffb0'], stroke: { color: '#111', width: 12 }, suffix: '조 달러', sufSize: 44 });
    M.FX.slot(ctx, r.gdp * cnt, 810, 925, { size: 96, fam: 'title', dec: 2, color: '#fff', stroke: { color: '#111', width: 12 }, suffix: '조 달러', sufSize: 44 });
    // 막대
    const mx = 5.6;
    C.bar(ctx, 90, 990, 900 * (D.nvda / mx), 66, cnt, { fill: NV });
    C.bar(ctx, 90, 1080, 900 * (r.gdp / mx), 66, cnt, { fill: '#1e6bff' });
    ctx.restore();
    if (a > 1.25) {
      const b = a - 1.25;
      if (r.win) {
        M.FX.stamp(ctx, '엔비디아 승!', W / 2, 1270, b, { size: 92, rot: -0.07, color: '#e8202a', bg: 'rgba(255,255,255,0.94)' });
        M.FX.burst(ctx, t, { t0: s0 + 1.25, x: W / 2, y: 1270, n: 40, kind: 'star', seed: 40 + i, speed: [600, 1300], size: [30, 52], colors: ['#ffd600', '#fff', '#5aa000'] });
      } else {
        X().sfx(ctx, `${r.name}에 아깝게 졌다!`, W / 2, 1260, 84, b, { life: 10, rot: -0.05, grad: ['#bfe3ff', '#4fa3ff', '#1e3fa0'] });
        M.text(ctx, `차이 ${(r.gdp - D.nvda).toFixed(2)}조 달러`, W / 2, 1370, { size: 46, weight: 900, color: '#111', align: 'center', alpha: seg(b, 0.3, 0.5) });
      }
    }
    M.MASCOT.draw(ctx, 150, 1490, 0.85, a > 1.25 ? (r.win ? 'happy' : 'sad') : 'idle', t);
  }

  // ------------------------------------------------------------ C. 빅테크 4개 합체
  function partC(ctx, t) {
    const C = X();
    C.bg(ctx, t, { color: '#ffd600', cy: 640, raySpeed: 0.4 });
    ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, T.C));
    C.title(ctx, '빅테크 4개 합치면?', W / 2, 330, { size: 84 });
    const m = E.inOutCubic(seg(t, T.C + 0.4, T.merge));
    const pos = [[250, 560], [830, 560], [250, 860], [830, 860]];
    if (t < T.merge + 0.05) {
      COS.forEach(([k, name, col], j) => {
        const [x0, y0] = pos[j];
        const x = M.lerp(x0, W / 2, m), y = M.lerp(y0, 710, m);
        C.coBadge(ctx, x, y, 115 * (1 - 0.35 * m), name, col, { size: name.length > 4 ? 26 : 38 });
        if (m < 0.2) M.text(ctx, jo(D[k]), x0, y0 + 160, { size: 40, weight: 900, color: '#111', align: 'center' });
      });
    } else {
      const b = t - T.merge;
      C.boom(ctx, W / 2, 710, 250 * E.outBack(seg(b, 0, 0.25)), { fill: C.RED, rot: t * 0.5, spikes: 16 });
      M.FX.slot(ctx, D.big4 * E.outCubic(seg(b, 0.1, 0.9)), W / 2, 760, { size: 120, fam: 'title', dec: 1, grad: ['#ffffff', '#fff3a0'], stroke: { color: '#111', width: 14 }, suffix: '조 달러', sufSize: 60 });
      M.FX.shock(ctx, W / 2, 710, b, { r1: 800 });
    }
    // 중국·미국과 비교
    [['cn', '중국 GDP', D.chn, D.big4Chn], ['us', '미국 GDP', D.usa, D.big4Usa]].forEach(([f, lab, g, ratio], j) => {
      const ca = E.outCubic(seg(t, T.cmp + j * 0.8, T.cmp + j * 0.8 + 0.4));
      if (ca <= 0) return;
      const y = 965 + j * 180;
      ctx.save(); ctx.globalAlpha *= ca; ctx.translate((1 - ca) * 200, 0);
      C.flagBadge(ctx, f, 140, y + 50, 52, { lw: 5 });
      M.text(ctx, `${lab} ${g.toFixed(1)}조`, 215, y + 30, { size: 40, weight: 900, color: '#111' });
      C.bar(ctx, 215, y + 55, 700, 52, ratio * ca, { fill: j ? '#1e6bff' : '#e8202a' });
      M.text(ctx, `${Math.round(ratio * 100)}%`, 930, y + 98, { fam: 'title', size: 54, color: '#111', align: 'right', stroke: { color: '#fff', width: 8 } });
      ctx.restore();
    });
    ctx.restore();
    M.MASCOT.draw(ctx, 150, 1515, 0.78, t > T.merge ? 'shock' : 'idle', t);
  }

  // ------------------------------------------------------------ D. 한국 첫 '1조 달러 클럽'
  function partD(ctx, t) {
    const C = X();
    C.bg(ctx, t, { color: '#9fd8ff', cy: 700 });
    M.FX.rain(ctx, t, { t0: T.hy, t1: T.end + 1, kind: 'flag', flags: ['kr'], rate: 10, seed: 7, size: [50, 80], fall: 900 });
    ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, T.D));
    C.flagBadge(ctx, 'kr', W / 2, 340, 70);
    C.title(ctx, "한국 첫 '1조 달러 클럽'", W / 2, 520, { size: 80, grad: ['#ffffff', '#ffd600'] });
    [['삼성전자', '#1f3fae', '2026.5.6', T.ss], ['SK하이닉스', '#e23a3a', '2026.5.27', T.hy]].forEach(([name, col, date, at], j) => {
      const a = t - at;
      if (a < -0.25) return;
      const k = E.outBack(seg(a, -0.25, 0.1));
      const x = j ? 790 : 290, y = 790;
      ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, -y);
      C.coBadge(ctx, x, y, 140, name, col, { size: name.length > 4 ? 40 : 46 });
      ctx.restore();
      M.text(ctx, `${date} 돌파`, x, 1000, { size: 40, weight: 900, color: '#111', align: 'center', alpha: seg(a, 0, 0.2) });
      if (a >= 0) M.FX.stamp(ctx, '1조 달러!', x, 1100, a, { size: 70, rot: j ? 0.08 : -0.08, color: '#e8202a', bg: 'rgba(255,255,255,0.94)' });
    });
    if (t > T.hy + 1.0) C.caption(ctx, `삼성전자 시가총액 약 ${D.samsung.toFixed(1)}조 달러`, W / 2, 1270, { size: 46, align: 'center', fill: '#fff' });
    ctx.restore();
    M.MASCOT.draw(ctx, 170, 1490, 0.9, t > T.ss ? 'proud' : 'idle', t);
  }

  function main(ctx, t) {
    ctx.save();
    M.FX.cam(ctx, t, impacts, { drift: 3 });
    if (t < T.B) partA(ctx, t);
    else if (t < T.C) partB(ctx, t);
    else if (t < T.D) partC(ctx, t);
    else if (t < T.end) partD(ctx, t);
    else M.FX.askOutro(ctx, t, T.end, {
      style: 'comic', recap: D.recap, question: D.question, a: D.a, b: D.b, source: D.source, mascot: 'point',
      bg: (c, tt) => { X().bg(c, tt, { color: C2, cy: 860, raySpeed: 0.08 }); M.FX.rain(c, tt, { t0: T.end - 1, kind: 'bill', bill: 'usd', rate: 5, seed: 9, size: [50, 76], fall: 500 }); },
    });
    ctx.restore();
    [T.B, ...T.rounds.slice(1), T.C, T.D, T.end].forEach((s) => M.FX.flash(ctx, t - s, { a: 0.45, dur: 0.16 }));
    M.FX.flash(ctx, t - T.merge, { a: 0.6, dur: 0.22 });
  }
  const C2 = '#ffd600';
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
