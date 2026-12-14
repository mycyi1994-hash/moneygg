// 시안 B — 핀테크 앱 UI: 밝은 배경 · 둥근 카드 · 큰 숫자 · 알림 토스트
'use strict';
M.scenes.mock_app = (() => {
  const BG = '#f2f4f6', CARD = '#ffffff', TXT = '#191f28', SUB = '#8b95a1', BLUE = '#2f6bff', BLUE_L = '#e9efff',
    RED = '#f04452', GREEN = '#0bb07b';
  let D, C;
  const usd = (v) => `$${M.fmt.comma(Math.round(v))}`;

  function card(ctx, x, y, w, h, o = {}) {
    ctx.save();
    ctx.shadowColor = 'rgba(30,40,60,0.10)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 12;
    ctx.beginPath(); ctx.roundRect(x, y, w, h, o.r || 40);
    ctx.fillStyle = o.fill || CARD; ctx.fill();
    ctx.restore();
  }
  function chip(ctx, s, x, y, bg, col, o = {}) {
    return M.pill(ctx, s, x, y, { size: o.size || 24, bg, color: col, weight: 800, h: o.h || 46, padX: 18, align: o.align });
  }
  function bg(ctx) {
    const img = M.cached('app-bg', M.W, M.H, (c) => {
      c.fillStyle = BG; c.fillRect(0, 0, M.W, M.H);
      const g = c.createRadialGradient(900, 200, 0, 900, 200, 700);
      g.addColorStop(0, 'rgba(47,107,255,0.10)'); g.addColorStop(1, 'rgba(47,107,255,0)');
      c.fillStyle = g; c.fillRect(0, 0, M.W, M.H);
    });
    ctx.drawImage(img, 0, 0);
  }
  function nav(ctx) {
    M.text(ctx, '‹', 52, 128, { size: 64, weight: 400, color: TXT });
    M.text(ctx, '경제 리포트', M.W / 2, 122, { size: 32, weight: 800, color: TXT, align: 'center' });
    M.text(ctx, '⋯', M.W - 60, 122, { size: 40, weight: 800, color: TXT, align: 'center' });
  }
  // 순위 목록용 현재 값
  function rows(k) {
    const list = [{ ...D.hero, me: true, v: C.val(D.hero.values, k) },
      ...D.rivals.map((r) => ({ ...r, v: C.val(r.values, k) }))].filter((o) => o.v != null);
    list.sort((a, b) => b.v - a.v);
    return list;
  }

  function init(d) {
    D = d; C = M.chaseModel(d, d.timing);
    return Promise.all([M.preloadFlags(d.flags), M.preloadFlags(d.flags, '1x1')]).then(() => C.meta(true));
  }

  function frame(ctx, t) {
    const T = C.T, k = C.K(t);
    bg(ctx);
    // ── 훅: 앱 첫 화면
    const hookA = 1 - M.seg(t, 1.5, 1.9);
    if (hookA > 0) {
      ctx.save(); ctx.globalAlpha = hookA;
      const pop = M.ease.outBack(M.seg(t, 0.05, 0.55));
      card(ctx, 70, 470, 940, 900, { r: 56 });
      ctx.save(); ctx.translate(M.W / 2, 640); ctx.scale(pop, pop);
      M.flag(ctx, 'kr', -90, -90, 180, 180, { shape: '1x1', circle: true });
      ctx.restore();
      M.text(ctx, '1960년 한국은', M.W / 2, 860, { size: 64, weight: 800, color: TXT, align: 'center' });
      M.text(ctx, '가나보다 가난했어요', M.W / 2, 950, { size: 64, weight: 900, color: BLUE, align: 'center' });
      M.text(ctx, '1인당 소득 158달러 · 가나 176달러', M.W / 2, 1026, { size: 32, weight: 600, color: SUB, align: 'center' });
      const ba = M.seg(t, 0.6, 0.9);
      ctx.save(); ctx.globalAlpha *= ba;
      ctx.beginPath(); ctx.roundRect(150, 1130, 780, 120, 30); ctx.fillStyle = BLUE; ctx.fill();
      ctx.restore();
      M.text(ctx, '63년 리포트 보기  →', M.W / 2, 1206, { size: 38, weight: 800, color: '#fff', align: 'center', alpha: ba });
      ctx.restore();
    }
    if (t > 1.5 && t < T.end + 0.6) {
      const a = M.ease.outCubic(M.seg(t, 1.6, 2.1));
      ctx.save(); ctx.globalAlpha = a; ctx.translate(0, (1 - a) * 40);
      nav(ctx);
      const kv = C.val(D.hero.values, k);
      const jp = D.rivals.find((r) => r.id === 'JPN');
      const ratio = kv / C.val(jp.values, k);
      M.text(ctx, '한국 1인당 GDP,', 60, 262, { size: 62, weight: 800, color: TXT });
      const pre = '일본의 ';
      const w1 = M.text(ctx, pre, 60, 346, { size: 62, weight: 800, color: TXT });
      const w2 = M.text(ctx, `${Math.round(ratio * 100)}%`, 60 + w1, 346, { size: 62, weight: 900, color: BLUE, tab: true });
      M.text(ctx, '까지 왔어요', 60 + w1 + w2, 346, { size: 62, weight: 800, color: TXT });
      // 히어로 카드
      card(ctx, 40, 400, 1000, 380);
      M.text(ctx, `한국 1인당 GDP · ${C.year(k)}년`, 90, 470, { size: 28, weight: 700, color: SUB });
      M.text(ctx, usd(kv), 86, 588, { size: 110, weight: 900, color: TXT, tab: true });
      chip(ctx, `1960년보다 ×${Math.round(kv / D.hero.values[0])}`, 90, 646, '#ffeef0', RED);
      chip(ctx, '세계은행 기준', 400, 646, '#f2f4f6', SUB);
      // 스파크라인
      const sx0 = 90, sx1 = 990, sy0 = 690, sy1 = 760;
      const lyS = (v) => sy1 - ((Math.log10(v) - 2) / 2.8) * (sy1 - sy0);
      const pts = [];
      for (let i = 0; i <= Math.floor(k); i++) pts.push([sx0 + ((sx1 - sx0) * i) / C.n, lyS(D.hero.values[i])]);
      pts.push([sx0 + ((sx1 - sx0) * k) / C.n, lyS(kv)]);
      ctx.save();
      ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
      ctx.lineTo(pts[pts.length - 1][0], sy1); ctx.lineTo(sx0, sy1); ctx.closePath();
      const g = ctx.createLinearGradient(0, sy0, 0, sy1); g.addColorStop(0, 'rgba(47,107,255,0.25)'); g.addColorStop(1, 'rgba(47,107,255,0)');
      ctx.fillStyle = g; ctx.fill();
      ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
      ctx.strokeStyle = BLUE; ctx.lineWidth = 5; ctx.lineJoin = 'round'; ctx.stroke();
      const [hx, hy] = pts[pts.length - 1];
      ctx.beginPath(); ctx.arc(hx, hy, 10, 0, Math.PI * 2); ctx.fillStyle = '#fff'; ctx.fill(); ctx.lineWidth = 5; ctx.stroke();
      ctx.restore();
      // 순위 카드
      card(ctx, 40, 810, 1000, 640);
      const list = rows(k);
      const passed = C.passes.filter((p) => C.year(k) >= p.passYear).length;
      M.text(ctx, '따라잡은 나라', 90, 878, { size: 34, weight: 800, color: TXT });
      chip(ctx, `${passed} / ${D.rivals.length}`, 330, 866, BLUE_L, BLUE, { size: 24, h: 42 });
      M.text(ctx, '1인당 GDP 순', 990, 878, { size: 24, weight: 600, color: SUB, align: 'right' });
      const meI = list.findIndex((o) => o.me);
      const start = Math.max(0, Math.min(meI - 4, list.length - 9));
      list.slice(start, start + 9).forEach((o, i) => {
        const y = 920 + i * 56;
        if (o.me) { ctx.beginPath(); ctx.roundRect(60, y - 4, 960, 56, 18); ctx.fillStyle = BLUE_L; ctx.fill(); }
        M.text(ctx, start + i + 1, 104, y + 34, { size: 24, weight: 800, color: o.me ? BLUE : SUB, align: 'center', tab: true });
        M.flag(ctx, o.flag, 134, y + 5, 40, 40, { shape: '1x1', circle: true });
        M.text(ctx, o.me ? '한국 (나)' : o.name, 190, y + 36, { size: 28, weight: 800, color: o.me ? BLUE : TXT });
        M.text(ctx, usd(o.v), 760, y + 36, { size: 27, weight: 800, color: TXT, align: 'right', tab: true });
        if (!o.me) {
          const done = o.passYear && C.year(k) >= o.passYear;
          if (done) chip(ctx, '추월 ✓', 990, y + 26, '#e6f8f1', GREEN, { size: 21, h: 38, align: 'right' });
          else chip(ctx, `${Math.round((kv / o.v) * 100)}%`, 990, y + 26, '#f2f4f6', SUB, { size: 21, h: 38, align: 'right' });
        }
      });
      // 일본까지 진행 막대
      card(ctx, 40, 1480, 1000, 150);
      M.text(ctx, '일본까지', 90, 1540, { size: 28, weight: 700, color: SUB });
      M.text(ctx, `${Math.round(ratio * 100)}%`, 990, 1546, { size: 44, weight: 900, color: BLUE, align: 'right', tab: true });
      ctx.beginPath(); ctx.roundRect(90, 1572, 900, 20, 10); ctx.fillStyle = '#e8ebf0'; ctx.fill();
      ctx.beginPath(); ctx.roundRect(90, 1572, 900 * Math.min(1, ratio), 20, 10); ctx.fillStyle = BLUE; ctx.fill();
      ctx.restore();
      // 추월 알림 토스트
      const ev = C.active(t);
      if (ev) {
        const ta = M.ease.outBack(M.seg(ev.age, 0, 0.4)) * (1 - M.ease.inCubic(M.seg(ev.age, 2.1, 2.5)));
        ctx.save(); ctx.translate(0, -200 * (1 - ta)); ctx.globalAlpha = Math.max(0, Math.min(1, ta * 1.2));
        card(ctx, 50, 36, 980, 134, { r: 34 });
        M.flag(ctx, ev.flag, 86, 68, 70, 70, { shape: '1x1', circle: true });
        M.text(ctx, `🎉 ${M.josa(ev.name, '을', '를')} 추월했어요!`, 180, 100, { size: 36, weight: 800, color: TXT });
        M.text(ctx, `${ev.passYear}년 · 1인당 GDP 기준 ${ev.idx + 1}번째 추월`, 180, 144, { size: 25, weight: 600, color: SUB });
        ctx.restore();
      }
    }
    // ── 엔딩: 63년 성적표
    if (t >= T.end + 0.3) {
      const a = M.ease.outCubic(M.seg(t, T.end + 0.3, T.end + 0.8));
      ctx.save(); ctx.globalAlpha = a;
      bg(ctx); nav(ctx);
      card(ctx, 40, 190, 1000, 1240, { r: 48 });
      M.text(ctx, '63년 성적표', 100, 290, { size: 44, weight: 800, color: TXT });
      M.text(ctx, `×${D.stats.mult}`, 96, 450, { size: 150, weight: 900, color: BLUE, tab: true });
      M.text(ctx, `1인당 소득 $${D.stats.first} → $${M.fmt.comma(D.stats.last)}`, 100, 512, { size: 32, weight: 700, color: SUB });
      const items = [...C.passes.map((p) => [true, p.flag, p.name, `${p.passYear}년 추월`]),
        ...D.rivals.filter((r) => !r.passYear).map((r) => [false, r.flag, r.name, `${Math.round(r.ratio * 100)}% 따라옴`])];
      items.forEach(([ok, fl, nm, st], i) => {
        const y = 580 + i * 78, ra = M.seg(t, T.end + 0.6 + i * 0.1, T.end + 0.9 + i * 0.1);
        ctx.save(); ctx.globalAlpha *= ra;
        ctx.beginPath(); ctx.arc(118, y + 22, 22, 0, Math.PI * 2); ctx.fillStyle = ok ? GREEN : '#e8ebf0'; ctx.fill();
        M.text(ctx, ok ? '✓' : '…', 118, y + 31, { size: 26, weight: 900, color: ok ? '#fff' : SUB, align: 'center' });
        M.flag(ctx, fl, 160, y, 44, 44, { shape: '1x1', circle: true });
        M.text(ctx, nm, 222, y + 34, { size: 32, weight: 800, color: TXT });
        M.text(ctx, st, 990, y + 34, { size: 28, weight: 700, color: ok ? SUB : BLUE, align: 'right' });
        ctx.restore();
      });
      const ba = M.seg(t, T.end + 2.0, T.end + 2.4);
      ctx.save(); ctx.globalAlpha *= ba;
      ctx.beginPath(); ctx.roundRect(40, 1470, 1000, 130, 34); ctx.fillStyle = BLUE; ctx.fill();
      ctx.restore();
      M.text(ctx, '구독하고 다음 리포트 받기', M.W / 2, 1550, { size: 40, weight: 800, color: '#fff', align: 'center', alpha: ba * a });
      ctx.restore();
    }
  }
  return { init, frame };
})();
