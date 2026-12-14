// scenes/paper_luna.js — 종이 콜라주 롱폼 '테라·루나' 편 그림
// X.I 아이콘: luna_ust(1달러짜리 코인 UST) · luna_coin(루나 코인, 달 모양) · luna_phone(앱 화면, o.label 큰 숫자 · o.sub) ·
//            luna_gavel(판사 망치) · luna_passport(여권, o.label) · luna_bars(감옥 창살) · luna_btc(비트코인 금고 더미)
// 조각 종류: luna_seesaw (UST ↔ LUNA 바꿔 주기: 1 UST 를 내면 1달러어치 LUNA 를 새로 찍어 줌) ·
//           luna_printer (루나가 미친 듯이 찍혀 나옴, it.rate 점점 빨라짐) · luna_spiral (죽음의 소용돌이: 코인이 빨려 들어감)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, I = X.I, PI2 = Math.PI * 2;
  const def = (name, fn) => {
    I[name] = (ctx, x = 0, y = 0, s = 1, o = {}) => {
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { color: o.color || C.ink, width: o.width || 5 }); fn(ctx, o); ctx.restore();
    };
  };
  const fs = (c) => { c.fill(); c.stroke(); };
  const UST = '#5aa3e0', LUNA = '#f2c94c', T = () => X.S.t || 0;

  // UST: 파란 동전 + '$1' (o.crack = 금 간 정도 0~1, 고정이 깨질 때)
  def('luna_ust', (c, o) => {
    c.fillStyle = o.fill || UST; c.beginPath(); c.arc(0, 0, 100, 0, PI2); fs(c);
    c.fillStyle = 'rgba(255,255,255,0.25)'; c.beginPath(); c.arc(-26, -30, 46, 0, PI2); c.fill();
    c.lineWidth = 4; c.beginPath(); c.arc(0, 0, 78, 0, PI2); c.stroke();
    X.text(c, o.label || '$1', 0, 28, { font: 'serif', size: 76, color: '#ffffff', stroke: 'rgba(35,54,94,0.9)' });
    X.text(c, 'UST', 0, 66, { font: 'sans', size: 26, color: '#ffffff' });
    if (o.crack) {
      const k = o.crack; c.lineWidth = 6; c.strokeStyle = C.ink; c.beginPath();
      const pts = [[-10, -100], [6, -60], [-14, -22], [10, 18], [-6, 56], [8, 100]];
      pts.forEach(([x, y], i) => { if (i / (pts.length - 1) <= k) (i ? c.lineTo(x, y) : c.moveTo(x, y)); }); c.stroke();
    }
  });
  // LUNA: 노란 동전 + 초승달
  def('luna_coin', (c, o) => {
    c.fillStyle = o.fill || LUNA; c.beginPath(); c.arc(0, 0, 100, 0, PI2); fs(c);
    c.fillStyle = 'rgba(255,255,255,0.3)'; c.beginPath(); c.arc(-26, -30, 46, 0, PI2); c.fill();
    c.fillStyle = '#23365e'; c.beginPath(); c.arc(-6, 0, 52, 0, PI2); c.arc(20, -10, 46, 0, PI2, true); c.fill('evenodd');
    if (o.label) X.text(c, o.label, 0, 140, { font: 'serif', size: 48, color: C.ink, stroke: 'rgba(251,248,241,0.9)' });
  });
  // 폰 앱 화면 (o.label 큰 숫자, o.sub 위 작은 글, o.color 숫자 색)
  def('luna_phone', (c, o) => {
    c.fillStyle = '#20232b'; c.beginPath(); c.roundRect(-120, -230, 240, 460, 34); fs(c);
    c.fillStyle = o.screen || '#f5f7fb'; c.beginPath(); c.roundRect(-104, -200, 208, 400, 18); c.fill();
    c.fillStyle = '#20232b'; c.beginPath(); c.roundRect(-34, -222, 68, 12, 6); c.fill();
    if (o.sub) X.text(c, o.sub, 0, -120, { font: 'sans', size: 26, weight: 700, color: '#6b7280', maxW: 190 });
    if (o.label) X.text(c, o.label, 0, -20, { font: 'sans', size: o.size || 74, weight: 900, color: o.lc || '#16a34a', maxW: 196 });
    c.fillStyle = o.btn || '#2563eb'; c.beginPath(); c.roundRect(-80, 110, 160, 50, 25); c.fill();
    X.text(c, o.btnText || '예치하기', 0, 145, { font: 'sans', size: 26, weight: 800, color: '#ffffff' });
  });
  // 판사 망치
  def('luna_gavel', (c, o) => {
    c.save(); c.rotate(-0.5 + (o.hit ? 0.5 * o.hit : 0));
    c.fillStyle = '#8b5a33'; c.beginPath(); c.roundRect(-14, -20, 28, 220, 10); fs(c);
    c.fillStyle = '#6e4325'; c.beginPath(); c.roundRect(-110, -80, 220, 70, 16); fs(c);
    c.fillStyle = '#c69c6d'; [-110, 90].forEach((x) => { c.beginPath(); c.roundRect(x, -84, 20, 78, 6); fs(c); });
    c.restore();
    c.fillStyle = '#6e4325'; c.beginPath(); c.roundRect(-120, 150, 240, 40, 12); fs(c);
  });
  // 여권 (o.label = 나라 이름, o.stamp = 'FAKE' 등)
  def('luna_passport', (c, o) => {
    c.fillStyle = o.fill || '#7a1f2b'; c.beginPath(); c.roundRect(-110, -150, 220, 300, 14); fs(c);
    c.strokeStyle = '#e8c66a'; c.lineWidth = 4; c.beginPath(); c.arc(0, -20, 46, 0, PI2); c.stroke();
    c.beginPath(); c.moveTo(-46, -20); c.lineTo(46, -20); c.moveTo(0, -66); c.lineTo(0, 26); c.stroke();
    X.text(c, 'PASSPORT', 0, -96, { font: 'serif', size: 30, color: '#e8c66a' });
    if (o.label) X.text(c, o.label, 0, 92, { font: 'sans', size: 30, weight: 800, color: '#e8c66a', maxW: 200 });
  });
  // 감옥 창살
  def('luna_bars', (c, o) => {
    c.fillStyle = 'rgba(40,40,46,0.85)'; c.beginPath(); c.rect(-160, -190, 320, 380); c.fill();
    c.strokeStyle = '#9aa1ab'; c.lineWidth = 16; for (let x = -130; x <= 130; x += 52) { c.beginPath(); c.moveTo(x, -190); c.lineTo(x, 190); c.stroke(); }
    c.lineWidth = 14; [-120, 120].forEach((y) => { c.beginPath(); c.moveTo(-160, y); c.lineTo(160, y); c.stroke(); });
    X.ink(c, { width: 6 }); c.strokeRect(-160, -190, 320, 380);
  });
  // 비트코인 더미 (지킴이 금고)
  def('luna_btc', (c, o) => {
    const n = o.n || 7;
    for (let i = 0; i < n; i++) {
      const x = (i % 4 - 1.5) * 70 + (Math.floor(i / 4) % 2) * 35, y = -Math.floor(i / 4) * 52;
      c.fillStyle = '#f39c25'; c.beginPath(); c.arc(x, y, 44, 0, PI2); fs(c);
      X.text(c, '₿', x, y + 18, { font: 'sans', size: 54, weight: 900, color: '#ffffff' });
    }
  });

  // ---------------------------------------------------------------- 조각: UST ↔ LUNA 시소 (바꿔 주는 구조)
  // 왼쪽 UST 1개를 넣으면 → 오른쪽에서 1달러어치 LUNA 가 새로 찍혀 나옴. it.l1 · it.l2 · it.eq(가운데 글)
  X.D.luna_seesaw = (ctx, it, k, age, info) => {
    const w = it.w || 1100, L = -w / 2 + 120, R = w / 2 - 120, e = M.ease.outCubic(k);
    I.luna_ust(ctx, L, 0, 1.1 * e);
    I.luna_coin(ctx, R, 0, 1.1 * e);
    const ph = (age * 0.6) % 1;                                                           // 왼쪽 → 오른쪽으로 돌아가는 화살표 + 작은 동전
    ctx.save(); X.ink(ctx, { width: 7, color: C.red }); ctx.setLineDash([18, 12]); ctx.lineDashOffset = -info.t * 50;
    ctx.beginPath(); ctx.moveTo(L + 130, -40); ctx.quadraticCurveTo(0, -200, R - 130, -40); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(R - 130, 40); ctx.quadraticCurveTo(0, 200, L + 130, 40); ctx.stroke(); ctx.restore();
    if (age > 0.6) {
      const t1 = ph, bx = (1 - t1) * (1 - t1) * (L + 130) + 2 * (1 - t1) * t1 * 0 + t1 * t1 * (R - 130), by = (1 - t1) * (1 - t1) * -40 + 2 * (1 - t1) * t1 * -200 + t1 * t1 * -40;
      I.luna_ust(ctx, bx, by, 0.28);
    }
    if (it.eq) X.text(ctx, it.eq, 0, 26, { font: 'serif', size: it.size || 62, color: C.ink, stroke: 'rgba(251,248,241,0.92)', maxW: w - 520 });
    if (it.l1) X.text(ctx, it.l1, L, 170, { font: 'hand', size: 50, color: C.ink, stroke: 'rgba(251,248,241,0.9)' });
    if (it.l2) X.text(ctx, it.l2, R, 170, { font: 'hand', size: 50, color: C.ink, stroke: 'rgba(251,248,241,0.9)' });
  };
  X.SELF.luna_seesaw = 0.6;

  // 루나 인쇄기: 동전이 위로 튀어나와 쌓임, 점점 빨라짐 (it.rate0 → it.rate1 초당 개수)
  X.D.luna_printer = (ctx, it, k, age) => {
    const r0 = it.rate0 || 2, r1 = it.rate1 || 30, dur = it.ramp || 4;
    ctx.fillStyle = '#5b6573'; X.ink(ctx, { width: 6 }); ctx.beginPath(); ctx.roundRect(-180, -40, 360, 200, 20); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#2a2f36'; ctx.fillRect(-120, -48, 240, 18);
    const lamp = Math.sin(age * 20) > 0; ctx.fillStyle = lamp ? '#e0383c' : '#7a1f1f'; ctx.beginPath(); ctx.arc(130, 40, 16, 0, PI2); ctx.fill(); ctx.stroke();
    X.text(ctx, it.label || 'LUNA', -30, 90, { font: 'sans', size: 44, weight: 900, color: '#f2c94c' });
    // 지금까지 나온 개수 = ∫ rate
    const a = Math.max(0, age), u = Math.min(1, a / dur), n = Math.floor(r0 * a + (r1 - r0) * (u * u * dur / 2 + Math.max(0, a - dur)));
    const rr = M.rng(it.seed || 5), show = Math.min(n, 140);
    for (let i = 0; i < show; i++) {
      const born = n - i, life = (i / Math.max(1, r0 + (r1 - r0) * u)), ang = (rr() - 0.5) * 1.6, sp = 380 + rr() * 300;
      const tt = Math.min(1.4, life), x = Math.sin(ang) * sp * tt, y = -60 - (Math.cos(ang) * sp * tt - 520 * tt * tt);
      if (y > 400) continue;
      I.luna_coin(ctx, x, y, 0.22);
    }
  };
  X.SELF.luna_printer = 1.0;

  // 죽음의 소용돌이: 동전들이 원을 그리며 가운데로 빨려 들어감 (점점 빨라짐). it.r 반지름 · it.n 개수
  X.D.luna_spiral = (ctx, it, k, age, info) => {
    const R = it.r || 360, n = it.n || 26, sp = 0.4 + Math.min(2.5, age * 0.35);
    ctx.save(); ctx.globalAlpha *= 0.35; X.ink(ctx, { width: 4 });
    for (let j = 0; j < 4; j++) { ctx.beginPath(); for (let a = 0; a < PI2 * 3; a += 0.08) { const rr2 = R * (1 - a / (PI2 * 3)); const aa = a + j * PI2 / 4 - info.t * sp; const x = Math.cos(aa) * rr2, y = Math.sin(aa) * rr2 * 0.55; a ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); }
    ctx.restore();
    for (let i = 0; i < n; i++) {
      const ph = ((info.t * sp * 0.12 + i / n) % 1), rr2 = R * (1 - ph), aa = ph * PI2 * 3 + i * 0.7;
      const x = Math.cos(aa) * rr2, y = Math.sin(aa) * rr2 * 0.55, s = 0.12 + 0.2 * (1 - ph);
      ctx.save(); ctx.globalAlpha *= Math.min(1, (1 - ph) * 4); (i % 3 ? I.luna_coin : I.luna_ust)(ctx, x, y, s); ctx.restore();
    }
  };
  X.SELF.luna_spiral = 1.0;

  // 숨은 손: '1달러' 점선 위에 UST 동전이 떠 있고(살짝 출렁), 아래는 종이 가림막('알고리즘?')으로 가려져 있다가
  // it.reveal(cue) 순간 가림막이 찢기듯 떨어지며 동전을 밀어 올리던 손이 드러남. it.w 점선 길이 · it.cs 동전 크기 · it.label 가림막 글
  X.D.luna_hand = (ctx, it, k, age, info) => {
    const w = it.w || 1100, cs = it.cs || 1.25, R = 100 * cs, bob = Math.sin(info.t * 2.2) * 6;
    ctx.save(); ctx.setLineDash([22, 14]); X.ink(ctx, { color: C.red, width: 6 }); ctx.beginPath(); ctx.moveTo(-w / 2, -R - 18); ctx.lineTo(w / 2, -R - 18); ctx.stroke(); ctx.restore();
    X.text(ctx, it.line || '1달러', -w / 2 + 10, -R - 40, { font: 'hand', size: 50, color: C.red, align: 'left', stroke: 'rgba(251,248,241,0.92)' });
    const ra = it.reveal != null ? age - info.at(it.reveal) : -1;          // 가림막이 떨어진 뒤 경과
    const push = ra > 0 ? Math.sin(info.t * 3.1) * 10 : 0;                  // 드러난 뒤엔 손이 애써 받치는 듯 들썩
    ctx.save(); ctx.translate(0, bob - push);
    X.handShape(ctx, { sleeve: it.sleeve || '#3a3f4b', skin: it.skin });
    ctx.restore();
    I.luna_ust(ctx, 0, -R * 0.02 + bob - push - 4, cs, { crack: it.crack || 0 });
    // 가림막 (손 부분을 가림): 크림 종이 + 빗금, 떨어질 땐 기울며 아래로
    const fall = ra > 0 ? M.ease.inCubic(M.seg(ra, 0, 0.55)) : 0;
    if (fall < 1) {
      const cw = it.cw || 460, ch = 520, top = R * 0.55;
      ctx.save(); ctx.translate(0, top + ch / 2 + fall * 900); ctx.rotate(fall * 0.5);
      X.shadowed(ctx, () => { ctx.fillStyle = '#efe6cf'; ctx.beginPath(); ctx.rect(-cw / 2, -ch / 2, cw, ch); ctx.fill(); }, { blur: 16, lift: 8 });
      ctx.save(); ctx.beginPath(); ctx.rect(-cw / 2, -ch / 2, cw, ch); ctx.clip(); ctx.strokeStyle = 'rgba(35,54,94,0.12)'; ctx.lineWidth = 3;
      for (let xx = -cw; xx < cw; xx += 26) { ctx.beginPath(); ctx.moveTo(xx, -ch / 2); ctx.lineTo(xx + ch, ch / 2); ctx.stroke(); } ctx.restore();
      X.ink(ctx, { width: 4 }); ctx.strokeRect(-cw / 2, -ch / 2, cw, ch);
      X.tape(ctx, -cw * 0.3, -ch / 2 + 4, 110, -0.2); X.tape(ctx, cw * 0.3, -ch / 2 + 4, 110, 0.2);
      if (it.label) X.text(ctx, it.label, 0, -ch / 2 + 130, { font: 'hand', size: it.ls || 64, color: C.ink, maxW: cw - 40 });
      ctx.restore();
    }
  };
  X.SELF.luna_hand = 0.6;

  // 트윗 재구성 카드 (흰 카드 · 동그란 프로필 · 이름 · 본문이 타자기처럼 · 아래 시각). it.name · it.handle · it.s 본문 · it.when · it.w
  X.D.luna_tweet = (ctx, it, k, age) => {
    const w = it.w || 980, h = it.h || 400;
    X.shadowed(ctx, () => { ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 28); ctx.fill(); }, { blur: 22, lift: 10 });
    ctx.save(); ctx.strokeStyle = 'rgba(35,54,94,0.35)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 28); ctx.stroke(); ctx.restore();
    const ax = -w / 2 + 90, ay = -h / 2 + 90;
    ctx.fillStyle = '#c9ced8'; ctx.beginPath(); ctx.arc(ax, ay, 48, 0, PI2); ctx.fill();
    ctx.fillStyle = '#8a93a3'; ctx.beginPath(); ctx.arc(ax, ay - 12, 18, 0, PI2); ctx.fill(); ctx.beginPath(); ctx.ellipse(ax, ay + 30, 30, 20, 0, Math.PI, 0); ctx.fill();
    X.text(ctx, it.name || '', ax + 70, ay - 6, { font: 'sans', size: 44, weight: 800, color: '#14171a', align: 'left' });
    X.text(ctx, it.handle || '', ax + 70, ay + 40, { font: 'sans', size: 36, weight: 500, color: '#657786', align: 'left' });
    const full = String(it.s || ''), n = Math.floor(Math.max(0, age - 0.25) * (it.cps || 16));
    const shown = full.slice(0, Math.min(full.length, n));
    X.text(ctx, shown, -w / 2 + 50, 40, { font: 'sans', size: it.size || 58, weight: 700, color: '#14171a', align: 'left', maxW: w - 100 });
    if (n < full.length && Math.floor(age * 3) % 2 === 0) {                 // 깜빡이는 커서
      ctx.font = X.sansF(700, it.size || 58); const cw = ctx.measureText(shown).width;
      ctx.fillStyle = '#14171a'; ctx.fillRect(-w / 2 + 54 + cw, 40 - (it.size || 58) * 0.8, 5, (it.size || 58) * 0.95);
    }
    if (it.when) X.text(ctx, it.when, -w / 2 + 50, h / 2 - 44, { font: 'sans', size: 34, weight: 500, color: '#657786', align: 'left' });
  };
  X.SELF.luna_tweet = 0.5;
})();
