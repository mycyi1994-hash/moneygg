// ed_cash.js — A안: "1990년 1억, 금고에 넣어뒀다면" 현금이 녹는 속도 (에디토리얼)
'use strict';
M.scenes.ed_cash = (() => {
  const E = () => M.ED;
  const X0 = 170, X1 = 920, Y0 = 700, Y1 = 1120;     // 가치 선그래프
  const BY0 = 1170, BY1 = 1320;                       // 물가상승률 막대
  let D, T, X, n, evK, evT;
  const man = (v) => `${M.fmt.comma(Math.round(v / 1e4))}만원`;

  function init(d) {
    D = d; n = d.years.length - 1;
    evK = d.events.map((e) => d.years.indexOf(e.year));
    T = { intro: 2.0, main: 38, hold: 2.6, outro: 7.0 };
    T.mainEnd = T.intro + T.main; T.end = T.mainEnd + T.hold; T.total = T.end + T.outro;
    const w = M.warp(n, evK.map((k) => ({ at: k - 0.1, width: 0.8, k: 3 })), { endSlow: 2, startSlow: 1.2 });
    X = (t) => (t <= T.intro ? 0 : t >= T.mainEnd ? n : w((t - T.intro) / T.main));
    evT = evK.map((k) => M.timeOf(X, k, T.intro, T.mainEnd));
    return Promise.resolve({
      duration: T.total, intro: T.intro, animEnd: T.end, cues: evT, triumphant: false,
      intensityAt: (s) => (s < T.intro ? 0 : s >= T.end ? 1 : 0.2 + 0.7 * (X(s) / n)),
    });
  }
  const val = (k) => { const i = Math.min(Math.floor(k), n), j = Math.min(i + 1, n); return D.values[i] * Math.pow(D.values[j] / D.values[i], k - i); };
  const yearOf = (k) => D.years[Math.min(n, Math.floor(k + 1e-6))];
  const lx = (k) => X0 + ((X1 - X0) * k) / n;
  const ly = (v) => Y1 - ((Y1 - Y0) * v) / D.stats.amount;

  function frame(ctx, t) {
    const { INK, RED, GRAY, SUBINK, PAPER, L, R } = E();
    const s = D.stats;
    E().paper(ctx);
    const hookA = 1 - M.seg(t, 1.5, 1.9);
    if (hookA > 0) {
      E().masthead(ctx, 10, M.seg(t, 0, 0.3));
      ctx.save(); ctx.globalAlpha = hookA * M.seg(t, 0.05, 0.4);
      M.text(ctx, '■ 현금의 가치', L, 420, { size: 30, weight: 800, color: RED, ls: 1 });
      M.text(ctx, `${s.base}년, 금고에 넣은`, L, 560, { fam: 'serif', weight: 800, size: 92, color: INK });
      const hl = M.ease.outCubic(M.seg(t, 0.35, 0.9));
      ctx.fillStyle = 'rgba(200,16,46,0.16)'; ctx.fillRect(L - 6, 618, 330 * hl, 64);
      M.text(ctx, '1억원', L, 690, { fam: 'serif', weight: 800, size: 120, color: RED });
      M.text(ctx, '지금 얼마?', L, 830, { fam: 'serif', weight: 800, size: 120, color: INK });
      E().rule(ctx, 900, 2);
      M.text(ctx, '숫자는 그대로 1억. 그런데 살 수 있는 물건은?', L, 960, { size: 30, weight: 500, color: SUBINK });
      M.text(ctx, `${s.last - s.base}년 동안 물가가 오른 만큼, 현금은 조용히 녹았다.`, L, 1006, { size: 30, weight: 500, color: SUBINK });
      M.text(ctx, '1억', R + 10, 1430, { fam: 'serif', weight: 800, size: 300, align: 'right', color: 'rgba(200,16,46,0)', stroke: { color: 'rgba(200,16,46,0.35)', width: 3 } });
      ctx.restore();
      E().stamp(ctx, '현금 주의', `${s.base} → ${s.last}`, 290, 1190, -0.12, M.seg(t, 0.7, 1.0) * hookA, null, 360);
    }
    if (t > 1.5 && t < T.end + 0.6) {
      const a = M.seg(t, 1.6, 2.1), k = X(t), v = val(k), hi = Math.min(n, Math.floor(k));
      ctx.save(); ctx.globalAlpha = a;
      E().masthead(ctx, 10);
      E().kicker(ctx, '현금의 가치', 222);
      E().headline(ctx, [[`${s.base}년 1억, 금고에 넣었다면`, false], [`지금은 ${man(s.final)}`, true]], 318, 66);
      M.text(ctx, `한국 소비자물가로 따진 실제 가치 · ${s.base} → ${s.last}`, L, 466, { size: 28, weight: 500, color: SUBINK });
      M.text(ctx, `글·그래픽 경제 타임랩스  |  ${D.source.replace('자료: ', '자료 ')}`, L, 510, { size: 20, weight: 600, color: GRAY, maxW: R - L });
      E().rule(ctx, 540, 1.5);
      M.text(ctx, '1억원의 실제 가치 (그해 물가 기준)', L, 600, { size: 22, weight: 700, color: GRAY });
      // 축
      ctx.save();
      [0.25, 0.5, 0.75, 1].forEach((f) => {
        const y = ly(s.amount * f);
        ctx.strokeStyle = 'rgba(80,60,30,0.18)'; ctx.setLineDash([2, 6]); ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.moveTo(X0, y); ctx.lineTo(X1 + 30, y); ctx.stroke();
        M.text(ctx, f === 1 ? '1억' : `${M.fmt.comma(f * 1e4)}만`, X0 - 14, y + 8, { fam: 'serif', weight: 700, size: 22, color: GRAY, align: 'right' });
      });
      ctx.setLineDash([]);
      ctx.fillStyle = INK; ctx.fillRect(X0, Y1, X1 - X0 + 30, 2);
      [1990, 2000, 2010, 2020].forEach((yy) => { const i = D.years.indexOf(yy); if (i >= 0) M.text(ctx, yy, lx(i), Y1 + 38, { fam: 'serif', weight: 700, size: 24, color: INK, align: 'center' }); });
      // 잃어버린 가치 (빗금)
      ctx.beginPath(); ctx.moveTo(lx(0), ly(s.amount));
      for (let i = 0; i <= hi; i++) ctx.lineTo(lx(i), ly(D.values[i]));
      ctx.lineTo(lx(k), ly(v)); ctx.lineTo(lx(k), ly(s.amount)); ctx.closePath();
      ctx.fillStyle = 'rgba(200,16,46,0.12)'; ctx.fill();
      ctx.restore();
      ctx.save();
      ctx.strokeStyle = 'rgba(23,21,18,0.4)'; ctx.setLineDash([8, 6]); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(X0, ly(s.amount)); ctx.lineTo(X1 + 30, ly(s.amount)); ctx.stroke();
      ctx.restore();
      M.text(ctx, '통장 숫자는 계속 1억', X1 + 30, ly(s.amount) - 12, { size: 22, weight: 700, color: GRAY, align: 'right' });
      ctx.save(); ctx.beginPath();
      for (let i = 0; i <= hi; i++) (i ? ctx.lineTo : ctx.moveTo).call(ctx, lx(i), ly(D.values[i]));
      ctx.lineTo(lx(k), ly(v));
      ctx.strokeStyle = RED; ctx.lineWidth = 6; ctx.lineJoin = 'round'; ctx.stroke(); ctx.restore();
      ctx.beginPath(); ctx.arc(lx(k), ly(v), 11, 0, Math.PI * 2); ctx.fillStyle = RED; ctx.fill();
      const lost = 1 - v / s.amount;
      if (lost > 0.08) M.text(ctx, `-${Math.round(lost * 100)}%`, lx(k) - 16, (ly(v) + ly(s.amount)) / 2 + 12, { fam: 'serif', weight: 800, size: 44, color: RED, align: 'right' });
      const tx = Math.min(lx(k) + 18, X1 - 170);
      ctx.save(); ctx.fillStyle = 'rgba(243,237,225,0.92)'; ctx.fillRect(tx - 6, ly(v) + 14, 230, 48); ctx.restore();
      M.text(ctx, man(v), tx, ly(v) + 50, { fam: 'serif', weight: 800, size: 36, color: RED, tab: true });
      // 물가상승률 막대
      M.text(ctx, '그해 물가 상승률', L, BY0 - 6, { size: 22, weight: 700, color: GRAY });
      const bw = (X1 - X0) / (n + 1);
      for (let i = 1; i <= hi; i++) {
        const r = D.rates[i], h = (Math.max(0, r) / 10) * (BY1 - BY0);
        const ev = evK.includes(i);
        ctx.fillStyle = ev ? RED : 'rgba(23,21,18,0.55)';
        ctx.fillRect(lx(i) - bw * 0.35, BY1 - h, bw * 0.7, h);
        if (ev) M.text(ctx, `${r.toFixed(1)}%`, lx(i), BY1 - h - 8, { size: 18, weight: 800, color: RED, align: 'center' });
      }
      ctx.fillStyle = INK; ctx.fillRect(X0, BY1, X1 - X0 + 30, 1.5);
      E().numCols(ctx, [[`${s.base}년`, '1억원'], [`${yearOf(k)}년 가치`, man(v), true], ['누적 물가', `×${(s.amount / v).toFixed(2)}`]], 1370);
      E().footer(ctx, 10);
      ctx.restore();
      let ev = -1;
      evT.forEach((te, i) => { if (t >= te && t - te < 2.8) ev = i; });
      if (ev >= 0) {
        const e = D.events[ev], age = t - evT[ev];
        const ea = M.seg(age, 0, 0.3) * (1 - M.seg(age, 2.4, 2.8));
        const left = lx(evK[ev]) > 560;
        E().stamp(ctx, e.title.split(' · ')[0], `${e.year} · ${e.title.split(' · ')[1] || ''}`, 400, 1010, -0.08, ea, null, 420);
        ctx.save(); ctx.globalAlpha = ea;
        ctx.fillStyle = INK; ctx.fillRect(L, 560, R - L, 66);
        M.text(ctx, `${e.year}  ${e.title}`, L + 24, 604, { fam: 'serif', weight: 800, size: 30, color: PAPER, maxW: 600 });
        M.text(ctx, e.sub, R - 20, 604, { size: 22, weight: 600, color: '#d9cfbd', align: 'right', maxW: 300 });
        ctx.restore();
      }
    }
    if (t >= T.end + 0.3) {
      const a = M.seg(t, T.end + 0.3, T.end + 0.8);
      ctx.save(); ctx.globalAlpha = a;
      E().paper(ctx); E().masthead(ctx, 10);
      E().kicker(ctx, '정리', 230);
      M.text(ctx, '현금이 녹는 속도', L, 330, { fam: 'serif', weight: 800, size: 88, color: INK });
      M.text(ctx, `한국 소비자물가 · ${s.base}–${s.last}`, L, 386, { size: 26, weight: 600, color: GRAY });
      E().rule(ctx, 420, 3);
      const rows = [
        [`${s.base}`, '금고에 넣은 돈', '1억원', false],
        [`${s.last}`, '실제 가치', man(s.final), true],
        ['물가', `${s.last - s.base}년간 누적 상승`, `×${s.mult}`, false],
        ['매년', '평균적으로 녹은 속도', `${s.cagr}%`, true],
        ['달러', `${s.usStart}년 $100 → 지금 가치`, `$${(100 / s.usMult).toFixed(1)}`, false],
      ];
      E().table(ctx, rows, 500, t, T.end + 0.6, { rh: 96, size: 38, csize: 36, col2: 140, bw: 470, dotFrom: 620, dotTo: 230 });
      ctx.restore();
      M.text(ctx, `-${Math.round((1 - s.final / s.amount) * 100)}%`, L, 1450, { fam: 'serif', weight: 800, size: 130, color: RED, alpha: M.seg(t, T.end + 1.8, T.end + 2.2) });
      M.text(ctx, '숫자는 그대로인데, 구매력은 이만큼 줄었다', L, 1500, { size: 24, weight: 700, color: GRAY, alpha: M.seg(t, T.end + 1.8, T.end + 2.2) });
      E().stamp(ctx, '구독', '다음 호도 받아보기', 800, 1400, -0.08, M.seg(t, T.end + 2.2, T.end + 2.6), null, 330);
    }
  }
  return { init, frame };
})();
