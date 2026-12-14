// compound.js — "월 50만원, 30년 넣으면?" 현금·예금·주식 복리 비교
'use strict';
M.scenes.compound = (() => {
  const PX = 40, PY = 600, PW = 1000, PH = 940;
  const BASE = PY + PH - 150;                 // 막대 바닥
  const COLTOP = PY + 520;                    // 막대 최대 높이 위치
  const CH0 = PY + 170, CH1 = PY + 420;       // 작은 선그래프 영역
  const CHX0 = PX + 110, CHX1 = PX + PW - 60;
  let D, th, T, X, N, evT;

  function init(d) {
    D = d; th = d.theme; N = d.principal.length - 1;
    T = { intro: 2.0, grow: 40, outro: 7.5, ...(d.timing || {}) };
    T.end = T.intro + T.grow; T.total = T.end + T.outro;
    const w = M.warp(N, d.events.map((e) => ({ at: e.m - 4, width: 10, k: 3.2 })), { endSlow: 2, startSlow: 1.2 });
    X = (t) => (t <= T.intro ? 0 : t >= T.end ? N : w((t - T.intro) / T.grow));
    evT = d.events.map((e) => M.timeOf(X, e.m, T.intro, T.end));
    return Promise.resolve({
      duration: T.total, intro: T.intro, animEnd: T.end, cues: evT, triumphant: true,
      intensityAt: (s) => (s < T.intro ? 0 : s >= T.end ? 1 : 0.25 + 0.75 * Math.pow(X(s) / N, 1.3)),
    });
  }
  const at = (arr, x) => {
    const i = Math.min(Math.floor(x), arr.length - 1), j = Math.min(i + 1, arr.length - 1);
    return arr[i] + (arr[j] - arr[i]) * (x - i);
  };

  function column(ctx, sc, cx, w, val, prin, scale, t, idx) {
    const hT = (val / scale) * (BASE - COLTOP), hP = (prin / scale) * (BASE - COLTOP);
    const x0 = cx - w / 2;
    // 이자 부분
    ctx.save();
    ctx.beginPath();
    ctx.roundRect(x0, BASE - hT, w, hT, [18, 18, 6, 6]);
    ctx.clip();
    const g = ctx.createLinearGradient(0, BASE - hT, 0, BASE);
    g.addColorStop(0, M.mixHex(sc.color, '#ffffff', 0.25));
    g.addColorStop(1, M.mixHex(sc.color, '#000000', 0.25));
    ctx.fillStyle = g;
    ctx.fillRect(x0, BASE - hT, w, hT);
    // 반짝이 입자 (이자 부분 안에서 위로)
    if (hT - hP > 20) {
      const r = M.rng(idx * 17 + 3);
      for (let i = 0; i < 26; i++) {
        const px = x0 + r() * w, sp = 30 + r() * 60, ph = r();
        const yy = BASE - hP - ((t * sp + ph * 500) % Math.max(1, hT - hP));
        ctx.fillStyle = `rgba(255,255,255,${0.25 + 0.4 * r()})`;
        ctx.beginPath(); ctx.arc(px, yy, 1.5 + r() * 2.5, 0, Math.PI * 2); ctx.fill();
      }
    }
    // 원금 부분 (빗금)
    ctx.fillStyle = 'rgba(235,240,250,0.9)';
    ctx.fillRect(x0, BASE - hP, w, hP);
    ctx.strokeStyle = 'rgba(150,160,185,0.35)';
    ctx.lineWidth = 6;
    for (let k = -hP; k < w; k += 22) {
      ctx.beginPath(); ctx.moveTo(x0 + k, BASE); ctx.lineTo(x0 + k + hP, BASE - hP); ctx.stroke();
    }
    // 광택
    const gl = ctx.createLinearGradient(x0, 0, x0 + w, 0);
    gl.addColorStop(0, 'rgba(255,255,255,0.18)'); gl.addColorStop(0.4, 'rgba(255,255,255,0)'); gl.addColorStop(1, 'rgba(0,0,0,0.15)');
    ctx.fillStyle = gl;
    ctx.fillRect(x0, BASE - hT, w, hT);
    ctx.restore();
    // 테두리 빛
    ctx.save();
    ctx.shadowColor = M.rgba(sc.color, 0.8); ctx.shadowBlur = 26;
    ctx.strokeStyle = M.rgba(sc.color, 0.9); ctx.lineWidth = 3;
    ctx.beginPath(); ctx.roundRect(x0, BASE - hT, w, hT, [18, 18, 6, 6]); ctx.stroke();
    ctx.restore();
    // 위쪽 값
    M.text(ctx, M.fmt.won(val), cx, BASE - hT - 62, { size: 34, weight: 900, align: 'center', tab: true, color: '#ffffff', shadow: { color: M.rgba(sc.color, 0.8), blur: 18, y: 0 }, maxW: w + 90 });
    if (prin > 0) M.pill(ctx, `×${(val / prin).toFixed(2)}`, cx, BASE - hT - 24, { size: 22, align: 'center', bg: M.rgba(sc.color, 0.25), border: M.rgba(sc.color, 0.8), h: 36, padX: 12 });
    // 아래 라벨
    M.text(ctx, `${sc.icon} ${sc.name}`, cx, BASE + 54, { size: 34, weight: 800, align: 'center' });
    M.text(ctx, sc.rateLabel, cx, BASE + 96, { size: 26, weight: 700, color: M.mixHex(sc.color, '#ffffff', 0.3), align: 'center' });
  }

  function frame(ctx, t) {
    const x = X(t);
    M.background(ctx, t, th);
    let ev = -1;
    evT.forEach((te, i) => { if (t >= te && t - te < 3.0) ev = i; });
    const evAge = ev >= 0 ? t - evT[ev] : -1;
    ctx.save();
    const pa = M.ease.outCubic(M.seg(t, 1.55, 2.15));
    ctx.globalAlpha = pa;
    ctx.translate(0, (1 - pa) * 60);
    // ── 상단: 경과 시간 + 원금
    const months = Math.round(x);
    const yy = Math.floor(months / 12), mm = months % 12;
    M.pill(ctx, `매달 ${M.fmt.won(D.monthly)}씩`, M.W / 2, 414, { size: 24, align: 'center', dot: th.accent, bg: 'rgba(255,255,255,0.07)' });
    M.text(ctx, `${yy}년 ${mm}개월째`, M.W / 2, 516, { size: 88, fam: 'title', align: 'center', tab: true, grad: ['#ffffff', th.accentLight], shadow: { color: M.rgba(th.accent, 0.7), blur: 40, y: 0 } });
    M.text(ctx, `지금까지 넣은 돈 ${M.fmt.won(at(D.principal, x))}`, M.W / 2, 570, { size: 30, weight: 700, color: '#d8deea', align: 'center', tab: true });

    M.panel(ctx, PX, PY, PW, PH, th, { t });
    // 범례
    M.text(ctx, '■', PX + 50, PY + 62, { size: 24, color: '#e9eef8' });
    M.text(ctx, '넣은 돈(원금)', PX + 80, PY + 62, { size: 24, weight: 700, color: '#c9d2e3' });
    M.text(ctx, '■', PX + 270, PY + 62, { size: 24, color: th.accent });
    M.text(ctx, '불어난 돈(이자)', PX + 300, PY + 62, { size: 24, weight: 700, color: '#c9d2e3' });
    M.text(ctx, D.assume, PX + PW - 46, PY + 62, { size: 20, weight: 500, color: '#7d879b', align: 'right' });
    // ── 작은 선그래프 (끝 값 기준 고정 축 → 복리 곡선이 휘는 모습)
    const fin = Math.max(...D.scenarios.map((s) => s.values[N]));
    const gx = (m) => CHX0 + ((CHX1 - CHX0) * m) / N;
    const gy = (v) => CH1 - ((CH1 - CH0) * v) / fin;
    ctx.save();
    ctx.strokeStyle = 'rgba(255,255,255,0.08)'; ctx.lineWidth = 2; ctx.setLineDash([6, 8]);
    [0.25, 0.5, 0.75, 1].forEach((f) => {
      ctx.beginPath(); ctx.moveTo(CHX0, gy(fin * f)); ctx.lineTo(CHX1, gy(fin * f)); ctx.stroke();
      M.text(ctx, `${+(fin * f / 1e8).toFixed(1)}억`, CHX0 - 12, gy(fin * f) + 7, { size: 19, weight: 600, color: '#6f7a90', align: 'right' });
    });
    ctx.restore();
    [0, 10, 20, 30].forEach((y) => M.text(ctx, `${y}년`, gx(y * 12), CH1 + 34, { size: 20, weight: 600, color: '#7c879c', align: 'center' }));
    const drawLine = (arr, col, wdt, dash) => {
      ctx.save();
      ctx.beginPath();
      for (let m = 0; m <= Math.floor(x); m++) (m ? ctx.lineTo : ctx.moveTo).call(ctx, gx(m), gy(arr[m]));
      ctx.lineTo(gx(x), gy(at(arr, x)));
      ctx.strokeStyle = col; ctx.lineWidth = wdt; ctx.lineJoin = 'round';
      if (dash) ctx.setLineDash(dash); else { ctx.shadowColor = col; ctx.shadowBlur = 14; }
      ctx.stroke();
      ctx.restore();
      if (!dash) {
        ctx.beginPath(); ctx.arc(gx(x), gy(at(arr, x)), 7, 0, Math.PI * 2);
        ctx.fillStyle = '#fff'; ctx.fill();
      }
    };
    D.scenarios.forEach((sc) => drawLine(sc.values, sc.color, 4.5));
    drawLine(D.principal, 'rgba(235,240,250,0.6)', 2.5, [8, 7]);
    // ── 막대
    const scale = Math.max(D.monthly * 2, ...D.scenarios.map((s) => at(s.values, x))) * 1.12;
    const xs = [PX + 190, PX + PW / 2, PX + PW - 190];
    const prin = at(D.principal, x);
    D.scenarios.forEach((sc, i) => column(ctx, sc, xs[i], 190, at(sc.values, x), prin, scale, t, i));
    ctx.save();
    ctx.strokeStyle = 'rgba(255,255,255,0.25)'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(PX + 50, BASE); ctx.lineTo(PX + PW - 50, BASE); ctx.stroke();
    ctx.restore();
    if (ev >= 0) M.banner(ctx, D.events[ev], evAge, PX + 24, PY + 90, PW - 48, 108, th, 3.0);
    ctx.restore();
    if (ev >= 0) M.flash(ctx, evAge, D.events[ev].shake ? 0.2 : 0.08);
    M.header(ctx, t, D, th);
    M.overlay(ctx, t);
    if (t >= T.end + 0.4) M.outro(ctx, t, T.end + 0.4, D.outro, th, { cta: D.cta });
  }

  return { init, frame };
})();
