// b_revol.js — B안(핀테크 앱) 도파민: "카드 리볼빙의 함정" (10%만 내면 1년 뒤 빚 646만원)
'use strict';
M.scenes.b_revol = (() => {
  const A = () => M.APP;
  const W = M.W;
  const TAU = Math.PI * 2;
  let D, hook, S, impacts, END, TOTAL;
  const seg = M.seg, E = M.ease;
  const pop = (t, t0, d = 0.35) => E.outBack(seg(t, t0, t0 + d));
  function scaled(ctx, x, y, k, fn) {
    if (k <= 0) return;
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, -y); fn(); ctx.restore();
  }
  function odoC(ctx, lt, t0, t1, v0, v1, x, y, o, ease = E.outCubic) {
    const v = M.FX.count(lt, t0, t1, v0, v1, ease), v2 = M.FX.count(lt + 1 / 30, t0, t1, v0, v1, ease);
    return A().odo(ctx, v, (v2 - v) * 30, x, y, o);
  }
  const comma = (x) => M.fmt.comma(Math.round(x));
  const won = (x) => M.fmt.won(x);
  const M1 = 0.62;        // 눈덩이 막대: 한 달당 초
  const invQ = (v) => (v < 0.5 ? Math.sqrt(v / 2) : 1 - Math.sqrt((1 - v) * 2) / 2);   // inOutQuad 역함수

  // ---------------------------------------------------------------- 시간표
  function init(d) {
    D = d;
    hook = {
      style: 'app', fast: true, pre: d.hook.pre, big: d.hook.big, post: d.hook.post,
      accent: '#f04452', bigColor: '#f04452', bigSize: 200, preSize: 62, postSize: 58,
      bg: (c, t) => { M.APP.bg(c); blobs(c, t); },
      art: (c, t, cy) => card(c, 540, cy - 470, 0.9, t, true),
      burst: { kind: 'bill', n: 26, size: [46, 70], speed: [900, 1800], life: [1.0, 1.6], spin: 8 },
      mascot: { mood: 'shock', x: 190, y: 1470, s: 1.1, t0: 0.25 },
    };
    const L = [7.6, 10.5, 8.5, 7.5, 7.5];
    S = []; let t0 = M.FX.HOOK.in;
    L.forEach((len, i) => { S.push({ i, t0, t1: t0 + len }); t0 += len; });
    END = t0; TOTAL = END + 6.5;
    const s = (i, lt) => S[i].t0 + lt;
    const n = d.rows.length;
    const barT = (m) => s(1, 0.7 + m * M1);        // m 번째 달(0부터) 막대가 서는 시각
    impacts = [
      { t: s(0, 2.6), amp: 14, zoom: 0.03 }, { t: s(0, 3.9), amp: 22, zoom: 0.05 },
      ...d.rows.map((_, m) => ({ t: barT(m), amp: 4 + m * 1.2, zoom: 0.004 * m })), { t: barT(n - 1) + 0.6, amp: 30, zoom: 0.08 },
      { t: s(2, 1.6), amp: 16, zoom: 0.04 }, { t: s(2, 6.0), amp: 26, zoom: 0.06 },
      { t: s(3, 5.4), amp: 22, zoom: 0.05 },
      ...[0, 1, 2].map((k) => ({ t: s(4, 0.6 + k * 2.0 + 0.6), amp: 10, zoom: 0.025 })),
      { t: END + 0.3, amp: 12, zoom: 0.03 },
    ];
    const sfx = M.FX.hookSfx(hook).concat(
      S.slice(1).map((x) => ({ t: x.t0, type: 'swoosh', gain: 0.55 })),
      [{ t: s(0, 0.6), type: 'slot', dur: 1.0, gain: 0.6 }, { t: s(0, 2.1), type: 'pop', gain: 0.7 }, { t: s(0, 2.6), type: 'ding', gain: 0.6 },
        { t: s(0, 3.2), type: 'whoosh', gain: 0.5 }, { t: s(0, 3.9), type: 'stamp', gain: 1 }, { t: s(0, 4.6), type: 'ding', gain: 0.55 }],
      d.rows.map((_, m) => ({ t: barT(m), type: m < n - 1 ? 'tick' : 'pop', gain: 0.5 + m * 0.03 })),
      [{ t: barT(n - 1) + 0.6, type: 'stamp', gain: 1 }, { t: barT(n - 1) + 0.62, type: 'buzz', gain: 0.6 }, { t: barT(n - 1) + 0.62, type: 'boom', gain: 0.5 }],
      [{ t: s(2, 0.5), type: 'slot', dur: 1.1, gain: 0.6 }, { t: s(2, 1.6), type: 'buzz', gain: 0.5 }, { t: s(2, 3.0), type: 'ding', gain: 0.6 },
        { t: s(2, 3.5), type: 'slot', dur: 2.3, gain: 0.6 }, { t: s(2, 6.0), type: 'stamp', gain: 1 }, { t: s(2, 6.05), type: 'boom', gain: 0.6 }],
      [{ t: s(3, 0.8), type: 'riser', dur: 4.4, gain: 0.3 }, { t: s(3, 5.4), type: 'stamp', gain: 1 }, { t: s(3, 5.45), type: 'buzz', gain: 0.5 }],
      // 한 달 지날 때마다 '똑' (inOutQuad 역함수로 점이 켜지는 시각 계산)
      Array.from({ length: d.single.months - 1 }, (_, k) => ({ t: s(3, 0.8 + 4.4 * invQ((k + 1) / d.single.months)), type: 'tick', gain: 0.35 })),
      [0, 1, 2].map((k) => ({ t: s(4, 0.6 + k * 2.0 + 0.6), type: 'kaching', gain: 0.7 })),
      [{ t: END + 0.3, type: 'whoosh', gain: 0.6 }, { t: END + 1.0, type: 'pop', gain: 0.6 }, { t: END + 1.15, type: 'pop', gain: 0.6 }, { t: END + 1.5, type: 'ding', gain: 0.6 }],
    );
    return Promise.resolve({
      duration: TOTAL, intro: M.FX.HOOK.in, animEnd: END, cues: [], sfx, triumphant: false,
      intensityAt: (x) => (x < M.FX.HOOK.in ? 0 : x >= END ? 1 : 0.35 + 0.6 * ((x - M.FX.HOOK.in) / (END - M.FX.HOOK.in))),
    });
  }

  // ---------------------------------------------------------------- 꾸밈
  function blobs(ctx, t) {
    const cols = ['#2f6bff', '#f04452', '#7c4dff'];
    ctx.save();
    for (let i = 0; i < 5; i++) {
      const x = W * (0.5 + 0.42 * Math.sin(t * 0.35 + i * 1.7)), y = 1920 * (0.15 + 0.17 * i + 0.04 * Math.sin(t * 0.5 + i));
      const r = 260 + 60 * Math.sin(t * 0.7 + i);
      const g = ctx.createRadialGradient(x, y, 0, x, y, r);
      g.addColorStop(0, M.rgba(cols[i % 3], 0.07)); g.addColorStop(1, M.rgba(cols[i % 3], 0));
      ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2);
    }
    ctx.restore();
  }
  // 신용카드 그림
  function card(ctx, x, y, s, t, badge) {
    ctx.save(); ctx.translate(x, y + Math.sin(t * 2.2) * 6); ctx.rotate(-0.08 + Math.sin(t * 1.4) * 0.025); ctx.scale(s, s);
    const w = 480, h = 300;
    ctx.save(); ctx.shadowColor = 'rgba(30,40,80,0.3)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 14;
    const g = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.addColorStop(0, '#2f6bff'); g.addColorStop(1, '#7c4dff');
    ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 28); ctx.fillStyle = g; ctx.fill(); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 28); ctx.clip();
    ctx.globalAlpha = 0.18; ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(w / 2 - 40, -h / 2 + 10, 190, 0, TAU); ctx.fill();
    const sw = ((t * 0.55) % 1.5) / 1.5;
    ctx.globalAlpha = 0.35; const gx = -w / 2 + (w + 240) * sw - 120;
    const lg = ctx.createLinearGradient(gx - 60, 0, gx + 60, 0); lg.addColorStop(0, 'rgba(255,255,255,0)'); lg.addColorStop(0.5, '#fff'); lg.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = lg; ctx.fillRect(gx - 60, -h / 2, 120, h);
    ctx.restore();
    const cg = ctx.createLinearGradient(-w / 2 + 40, 0, -w / 2 + 130, 0); cg.addColorStop(0, '#f5d27a'); cg.addColorStop(1, '#c9a043');
    ctx.beginPath(); ctx.roundRect(-w / 2 + 44, -40, 90, 68, 12); ctx.fillStyle = cg; ctx.fill();
    ctx.strokeStyle = 'rgba(120,90,20,0.5)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-w / 2 + 44, -6); ctx.lineTo(-w / 2 + 134, -6); ctx.stroke();
    ctx.strokeStyle = 'rgba(255,255,255,0.85)'; ctx.lineWidth = 5; ctx.lineCap = 'round';
    [18, 32, 46].forEach((r) => { ctx.beginPath(); ctx.arc(-w / 2 + 170, -6, r, -0.7, 0.7); ctx.stroke(); });
    M.text(ctx, '**** **** **** 1234', -w / 2 + 44, 90, { size: 34, weight: 800, color: '#fff', ls: 2 });
    M.text(ctx, 'CREDIT', -w / 2 + 44, -h / 2 + 70, { size: 34, weight: 900, color: '#fff', ls: 4 });
    ctx.restore();
    if (badge) {
      const b = 1 + 0.06 * Math.sin(t * 6);
      ctx.save(); ctx.translate(x + 210 * s, y - 110 * s); ctx.rotate(0.18); ctx.scale(b, b);
      ctx.beginPath(); ctx.arc(0, 0, 70, 0, TAU); ctx.fillStyle = '#f04452'; ctx.fill();
      ctx.lineWidth = 6; ctx.strokeStyle = '#fff'; ctx.stroke();
      M.text(ctx, `${D.ratio}%`, 0, 18, { size: 54, weight: 900, color: '#fff', align: 'center' });
      ctx.restore();
    }
  }
  function slide(t, s) {
    const e = E.outBack(seg(t, s.t0, s.t0 + 0.42));
    const x = E.inCubic(seg(t, s.t1 - 0.3, s.t1));
    return (1 - e) * W * 0.85 - x * W * 0.9;
  }
  function stories(ctx, t) {
    const n = S.length, gap = 10, w = (960 - gap * (n - 1)) / n;
    S.forEach((s, i) => {
      const f = seg(t, s.t0, s.t1);
      ctx.beginPath(); ctx.roundRect(60 + i * (w + gap), 168, w, 8, 4); ctx.fillStyle = 'rgba(25,31,40,0.10)'; ctx.fill();
      if (f > 0) { ctx.beginPath(); ctx.roundRect(60 + i * (w + gap), 168, Math.max(8, w * f), 8, 4); ctx.fillStyle = '#f04452'; ctx.fill(); }
    });
  }
  function mascot(ctx, t, mood) { M.MASCOT.draw(ctx, 190, 1470, 1.05, mood, t); }
  // 아래 띠(마스코트 오른쪽) 알림판
  function band(ctx, k, title, sub, col) {
    if (k <= 0) return;
    scaled(ctx, 690, 1225, k, () => {
      ctx.beginPath(); ctx.roundRect(370, 1162, 650, 128, 30); ctx.fillStyle = col; ctx.fill();
      M.text(ctx, title, 400, 1216, { size: 38, weight: 900, color: '#fff', maxW: 600 });
      if (sub) M.text(ctx, sub, 400, 1266, { size: 31, weight: 700, color: 'rgba(255,255,255,0.82)', maxW: 600 });
    });
  }

  // ---------------------------------------------------------------- 1. 리볼빙이 뭐야
  function sec0(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L, BLUE_L } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['카드값', TXT], [`${comma(D.spend / 1e4)}만원`, BLUE], ['인데', TXT]], 540, 290, lt, 0.05, { size: 66 });
    M.FX.kinetic(ctx, [[`${D.ratio}%만`, RED], ['내도', TXT], ['된대요', TXT]], 540, 372, lt, 0.3, { size: 66 });
    A().card(ctx, 40, 420, 1000, 700);
    M.text(ctx, '이번 달 결제 예정', 96, 492, { size: 36, weight: 800, color: SUB });
    odoC(ctx, lt, 0.6, 1.6, 0, D.spend, 984, 500, { size: 64, color: TXT, align: 'right', suffix: '원', sufSize: 44 });
    ctx.fillStyle = LINE; ctx.fillRect(96, 540, 888, 2);
    // 결제비율 스위치
    M.text(ctx, '결제비율', 96, 616, { size: 40, weight: 900, color: TXT });
    const on = E.inOutCubic(seg(lt, 2.0, 2.3));
    const pct = Math.round(M.lerp(100, D.ratio, on));
    ctx.beginPath(); ctx.roundRect(640, 572, 344, 70, 35); ctx.fillStyle = LINE; ctx.fill();
    ctx.beginPath(); ctx.roundRect(640 + 4 + (1 - on) * 166, 576, 170, 62, 31); ctx.fillStyle = on > 0.5 ? RED : BLUE; ctx.fill();
    M.text(ctx, `${pct}%`, 640 + 89 + (1 - on) * 166, 620, { size: 38, weight: 900, color: '#fff', align: 'center' });
    M.text(ctx, '100%', 640 + 89 + on * 166, 620, { size: 34, weight: 800, color: SUB, align: 'center', alpha: on > 0.1 ? 1 : 0 });
    if (lt > 2.0 && lt < 2.5) { const p = seg(lt, 2.0, 2.5); ctx.save(); ctx.globalAlpha = 0.35 * (1 - p); ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(725, 607, 30 + 160 * p, 0, TAU); ctx.fill(); ctx.restore(); }
    // 결과
    const ra = pop(lt, 2.6, 0.4);
    scaled(ctx, 540, 820, 0.85 + 0.15 * ra, () => {
      ctx.save(); ctx.globalAlpha *= seg(lt, 2.6, 2.75);
      ctx.beginPath(); ctx.roundRect(80, 680, 920, 150, 28); ctx.fillStyle = BLUE_L; ctx.fill();
      M.text(ctx, '이번 달 내는 돈', 120, 744, { size: 36, weight: 800, color: BLUE });
      M.text(ctx, `${comma(D.first.pay)}원`, 960, 790, { size: 70, weight: 900, color: BLUE, align: 'right' });
      const ca = seg(lt, 3.2, 3.5);
      ctx.globalAlpha *= 1;
      ctx.beginPath(); ctx.roundRect(80, 850, 920, 170, 28); ctx.fillStyle = RED_L; ctx.globalAlpha = ca; ctx.fill(); ctx.globalAlpha = 1;
      M.text(ctx, '다음 달로 넘어가는 돈', 120, 914, { size: 36, weight: 800, color: RED, alpha: ca });
      M.text(ctx, `${comma(D.first.carry)}원`, 960, 960, { size: 70, weight: 900, color: RED, align: 'right', alpha: ca });
      M.text(ctx, `+ 수수료 연 ${D.rate.toFixed(0)}%`, 120, 990, { size: 34, weight: 900, color: RED, alpha: ca });
      ctx.restore();
    });
    M.FX.stamp(ctx, '이게 리볼빙', 760, 1070, lt - 3.9, { size: 64, color: RED, rot: -0.08, bg: 'rgba(255,255,255,0.92)' });
    if (lt > 4.6) A().toastL(ctx, lt - 4.6, { icon: '💳', title: `리볼빙 이월 ${comma(D.first.carry)}원`, sub: `다음 달 수수료 ${comma(D.first.fee)}원 (연 ${D.rate.toFixed(0)}%)` }, 2.6);
    band(ctx, pop(lt, 5.4, 0.35), D.rateRange, '법정 최고금리(연 20%)에 거의 붙어 있어요', '#191f28');
    mascot(ctx, t, lt < 3.6 ? 'think' : 'shock');
  }

  // ---------------------------------------------------------------- 2. 눈덩이 (12개월)
  function sec1(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L } = A();
    const lt = t - s.t0;
    const n = D.rows.length;
    M.FX.kinetic(ctx, [['매달', TXT], [`${comma(D.spend / 1e4)}만원`, BLUE], ['쓰고', TXT], [`${D.ratio}%만`, RED], ['내면', TXT]], 540, 290, lt, 0.05, { size: 60 });
    A().card(ctx, 40, 340, 1000, 780);
    const mf = M.clamp((lt - 0.7) / M1 + 1, 0, n);          // 몇 달째까지 섰나 (실수)
    const m = Math.max(1, Math.min(n, Math.ceil(mf)));
    const row = D.rows[m - 1];
    M.text(ctx, `${m}개월째`, 96, 430, { size: 44, weight: 900, color: SUB, alpha: seg(lt, 0.6, 0.8) });
    M.text(ctx, '빚 (이월잔액)', 96, 476, { size: 30, weight: 800, color: SUB, alpha: seg(lt, 0.6, 0.8) });
    const vCur = mf <= 0 ? 0 : D.rows[Math.max(0, Math.min(n - 1, Math.floor(mf - 1e-6)))].carry;
    const vPrev = mf <= 1 ? 0 : D.rows[Math.max(0, Math.floor(mf - 1e-6) - 1)].carry;
    const vv = M.lerp(vPrev, vCur, E.outCubic(M.clamp((mf % 1) * 3 || 1)));
    A().odo(ctx, lt < 0.7 ? 0 : vv, 0, 984, 466, { size: 84, color: RED, align: 'right', suffix: '원', sufSize: 52 });
    // 막대
    const gx0 = 110, gx1 = 1000, gy0 = 560, gy1 = 1040;
    const bw = (gx1 - gx0) / n;
    const top = D.steady;
    [0.25, 0.5, 0.75].forEach((f) => {
      const y = gy1 - (gy1 - gy0) * f;
      ctx.fillStyle = LINE; ctx.fillRect(gx0, y, gx1 - gx0, 2);
    });
    D.rows.forEach((r, i) => {
      const vis = M.clamp(mf - i);
      if (vis <= 0) return;
      const h = ((gy1 - gy0) * r.carry / top) * E.outBack(M.clamp(vis * 1.4));
      const x = gx0 + i * bw + 6;
      ctx.beginPath(); ctx.roundRect(x, gy1 - h, bw - 12, h, 10); ctx.fillStyle = i === m - 1 ? RED : '#ff9aa5'; ctx.fill();
    });
    ctx.fillStyle = TXT; ctx.fillRect(gx0, gy1, gx1 - gx0, 3);
    [1, 3, 6, 9, 12].forEach((k) => M.text(ctx, `${k}`, gx0 + (k - 0.5) * bw, gy1 + 44, { size: 30, weight: 800, color: SUB, align: 'center' }));
    M.text(ctx, '개월', gx1, gy1 + 44, { size: 30, weight: 800, color: SUB, align: 'right', alpha: 0 });
    // 계속하면 수렴하는 선
    const sy = gy1 - (gy1 - gy0);
    ctx.save(); ctx.setLineDash([10, 10]); ctx.strokeStyle = 'rgba(240,68,82,0.6)'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(gx0, sy); ctx.lineTo(gx1, sy); ctx.stroke(); ctx.restore();
    M.text(ctx, `계속하면 ${won(D.steady)}까지`, gx1, sy - 14, { size: 30, weight: 800, color: RED, align: 'right', alpha: seg(lt, 1.0, 1.4) });
    // 아래 띠: 이번 달 결제·수수료
    if (lt > 0.7 && mf < n + 0.5) band(ctx, 1, `${m}개월째 결제 ${comma(row.pay)}원`, `그중 수수료 ${comma(row.fee)}원`, '#191f28');
    const endT = 0.7 + (n - 1) * M1 + 0.6;
    // 이모지는 도장 '뒤'에서 위로 터지게 (도장 글자를 가리지 않음)
    M.FX.burst(ctx, t, { t0: s.t0 + endT, x: 330, y: 760, n: 12, kind: 'emoji', emojis: ['😱', '💸', '🔥'], seed: 61, size: [64, 96], speed: [600, 1100], angle: [-3.0, -0.15] });
    if (lt > endT) {
      M.FX.stamp(ctx, `${D.x12}배`, 330, 760, lt - endT, { size: 110, color: RED, rot: -0.1, bg: 'rgba(255,255,255,0.92)' });
      band(ctx, pop(lt, endT + 0.4, 0.35), `1년 만에 빚 ${won(D.carry12)}`, `매달 ${comma(D.spend / 1e4)}만원씩, ${D.ratio}%만 냈을 뿐인데`, RED);
    }
    mascot(ctx, t, mf < 6 ? 'think' : lt > endT ? 'sad' : 'shock');
  }

  // ---------------------------------------------------------------- 3. 수수료
  function sec2(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['그럼', TXT], ['이자(수수료)는', RED], ['얼마?', TXT]], 540, 290, lt, 0.05, { size: 62 });
    A().card(ctx, 40, 340, 1000, 360);
    M.text(ctx, '1년 동안 낸 수수료', 96, 420, { size: 38, weight: 800, color: SUB });
    const pk = M.FX.punch(lt - 1.6, 0.12);
    scaled(ctx, 540, 540, pk, () => odoC(ctx, lt, 0.5, 1.6, 0, D.fee12, 540, 576, { size: 120, color: RED, suffix: '원', sufSize: 70 }));
    M.text(ctx, `12개월째엔 매달 ${comma(D.feeMonth12)}원`, 540, 662, { size: 38, weight: 900, color: TXT, align: 'center', alpha: seg(lt, 2.0, 2.3) });
    const ck = pop(lt, 3.0, 0.4);
    scaled(ctx, 540, 900, 0.85 + 0.15 * ck, () => {
      ctx.save(); ctx.globalAlpha *= seg(lt, 3.0, 3.15);
      A().card(ctx, 40, 730, 1000, 390, { fill: '#fff6f7' });
      M.text(ctx, '이대로 계속 쓰면', 96, 808, { size: 40, weight: 900, color: TXT });
      M.text(ctx, `빚은 ${won(D.steady)}에서 멈추지만`, 96, 868, { size: 36, weight: 800, color: SUB });
      M.text(ctx, '수수료만 1년에', 96, 1000, { size: 40, weight: 900, color: TXT });
      odoC(ctx, lt, 3.05, 5.8, 0, D.steadyFeeYear, 984, 1046, { size: 96, color: RED, align: 'right', suffix: '원', sufSize: 56 });
      M.text(ctx, `(매달 ${comma(D.steadyFee)}원)`, 96, 1066, { size: 32, weight: 800, color: RED, alpha: seg(lt, 5.8, 6.0) });
      ctx.restore();
    });
    M.FX.stamp(ctx, '이자 폭탄', 760, 760, lt - 6.0, { size: 74, color: RED, rot: -0.1, bg: 'rgba(255,255,255,0.92)' });
    // 카드 아래로 돈이 쏟아져 나옴 (숫자를 가리지 않게 아래쪽으로)
    M.FX.burst(ctx, t, { t0: s.t0 + 6.02, x: 700, y: 1128, n: 22, kind: 'bill', seed: 71, size: [44, 64], angle: [0.2, 2.94], speed: [400, 1000], life: [1.1, 1.7] });
    if (lt > 1.6 && lt < 4.2) A().toastL(ctx, lt - 1.6, { icon: '💳', title: `리볼빙 수수료 ${comma(D.feeMonth12)}원 출금`, sub: '12개월째 · 이번 달 청구분' }, 2.6);
    mascot(ctx, t, lt < 2.0 ? 'shock' : 'sad');
  }

  // ---------------------------------------------------------------- 4. 한 번만 써도
  function sec3(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L } = A();
    const lt = t - s.t0;
    const sg = D.single, N = sg.months;
    M.FX.kinetic(ctx, [[`${comma(D.spend / 1e4)}만원`, BLUE], ['한 번만', TXT], ['리볼빙해도', TXT]], 540, 290, lt, 0.05, { size: 60 });
    A().card(ctx, 40, 340, 1000, 780);
    M.text(ctx, '새로 안 쓰고 최소 금액만 갚으면', 96, 420, { size: 36, weight: 800, color: SUB, maxW: 880 });
    const started = lt >= 0.8;
    const month = started ? Math.max(1, Math.ceil(E.inOutQuad(seg(lt, 0.8, 5.2)) * N)) : 0;
    const bal = started ? sg.path[month - 1] : D.spend;        // 그 달 갚고 남은 돈 (파이썬 계산)
    M.text(ctx, '갚는 데 걸린 시간', 96, 520, { size: 36, weight: 800, color: TXT });
    A().odo(ctx, month, 0, 984, 540, { size: 90, color: RED, align: 'right', suffix: '개월', sufSize: 52 });
    // 남은 돈 막대
    M.text(ctx, '남은 돈', 96, 660, { size: 34, weight: 800, color: SUB });
    M.text(ctx, `${comma(bal)}원`, 984, 662, { size: 46, weight: 900, color: TXT, align: 'right' });
    ctx.beginPath(); ctx.roundRect(96, 690, 888, 54, 27); ctx.fillStyle = LINE; ctx.fill();
    const fr = bal / D.spend;
    if (fr > 0) { ctx.beginPath(); ctx.roundRect(96, 690, Math.max(54, 888 * fr), 54, 27); ctx.fillStyle = RED; ctx.fill(); }
    // 달력 점 (한 달 = 점 하나, 두 줄 가운데 정렬)
    const cols = Math.ceil(N / 2), gapX = Math.min(96, 860 / cols);
    for (let i = 0; i < N; i++) {
      const r = Math.floor(i / cols), cnt = r === 0 ? cols : N - cols, c = i - r * cols;
      const x = 540 + (c - (cnt - 1) / 2) * gapX, y = 842 + r * 84;
      const on = i < month;
      const tOn = 0.8 + 4.4 * invQ(i / N);
      const pk = on && i === month - 1 ? 1 + 0.25 * (1 - seg(lt, tOn, tOn + 0.25)) : 1;
      ctx.beginPath(); ctx.arc(x, y, 28 * pk, 0, TAU); ctx.fillStyle = on ? (i === month - 1 ? RED : '#ffb4bd') : '#f2f4f6'; ctx.fill();
    }
    M.text(ctx, `※ 매달 ${D.ratio}%씩, 단 최소 ${comma(sg.minPay / 1e4)}만원 (신한카드 약관 기준)`, 540, 1080, { size: 30, weight: 700, color: SUB, align: 'center', maxW: 920 });
    if (lt > 5.4) {
      M.FX.stamp(ctx, sg.label, 540, 884, lt - 5.4, { size: 96, color: RED, rot: -0.08, bg: 'rgba(255,255,255,0.92)' });
      band(ctx, pop(lt, 5.8, 0.35), `${comma(D.spend / 1e4)}만원 갚는 데 ${sg.label}`, `수수료만 ${comma(sg.fee)}원`, RED);
    }
    mascot(ctx, t, lt < 5.4 ? 'think' : 'shock');
  }

  // ---------------------------------------------------------------- 5. 탈출법
  function sec4(ctx, t, s) {
    const { TXT, SUB, GREEN, GREEN_L } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['리볼빙', TXT], ['탈출법', GREEN], ['3가지', TXT]], 540, 300, lt, 0.05, { size: 70 });
    D.tips.forEach((tip, i) => {
      const t0 = 0.6 + i * 2.0, y = 360 + i * 252;
      const k = pop(lt, t0, 0.4);
      if (k <= 0) return;
      scaled(ctx, 540, y + 110, 0.8 + 0.2 * k, () => {
        ctx.save(); ctx.globalAlpha *= seg(lt, t0, t0 + 0.15);
        A().card(ctx, 40, y, 1000, 226);
        ctx.beginPath(); ctx.arc(150, y + 113, 66, 0, TAU); ctx.fillStyle = GREEN_L; ctx.fill();
        M.text(ctx, tip.icon, 150, y + 117, { size: 70, align: 'center', base: 'middle' });
        M.text(ctx, `${i + 1}. ${tip.title}`, 250, y + 100, { size: 46, weight: 900, color: TXT, maxW: 640 });
        M.text(ctx, tip.note, 250, y + 158, { size: 32, weight: 700, color: SUB, maxW: 640 });
        // 체크 표시 (앱 완료 애니메이션)
        const ck = pop(lt, t0 + 0.6, 0.35);
        if (ck > 0) scaled(ctx, 962, y + 113, ck, () => {
          ctx.beginPath(); ctx.arc(962, y + 113, 42, 0, TAU); ctx.fillStyle = GREEN; ctx.fill();
          ctx.strokeStyle = '#fff'; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
          ctx.beginPath(); ctx.moveTo(942, y + 115); ctx.lineTo(956, y + 130); ctx.lineTo(983, y + 99); ctx.stroke();
        });
        ctx.restore();
      });
      // 마스코트가 동전을 던짐 (위 카드 글자를 가리지 않게 아래쪽에서)
      M.FX.burst(ctx, t, { t0: s.t0 + t0 + 0.6, x: 300, y: 1240, n: 12, kind: 'coin', seed: 80 + i, size: [40, 60], speed: [450, 800], angle: [-1.3, -0.3], life: [0.9, 1.3] });
    });
    mascot(ctx, t, 'happy');
  }

  // ---------------------------------------------------------------- 본편
  const SECS = [sec0, sec1, sec2, sec3, sec4];
  function main(ctx, t) {
    A().bg(ctx); blobs(ctx, t);
    ctx.save();
    M.FX.cam(ctx, t, impacts);
    if (t < END) {
      A().nav(ctx, '카드');
      stories(ctx, t);
      S.forEach((s, i) => {
        if (t < s.t0 - 0.05 || t > s.t1 + 0.02) return;
        const dx = slide(t, s);
        ctx.save(); ctx.translate(dx, 0);
        SECS[i](ctx, t, s);
        ctx.restore();
      });
    } else {
      M.FX.rain(ctx, t, { t0: END + 0.2, t1: END + 3.5, kind: 'bill', rate: 4, seed: 92, size: [40, 60], alpha: 0.8 });
      M.FX.askOutro(ctx, t, END, {
        style: 'app', accent: '#f04452',
        recap: [`1년 뒤 빚 ${won(D.carry12)}`, `${D.ratio}%만 냈을 뿐인데 · 수수료 ${won(D.fee12)}`, `리볼빙 수수료 ${D.rateRange}`],
        question: '리볼빙, 써본 적 있어?', a: '써본 적\n있다', b: '한 번도\n없다',
        source: `${D.src}\n${D.note}`, mascot: 'point',
      });
    }
    ctx.restore();
  }
  function frame(ctx, t) {
    if (t >= END) { A().bg(ctx); blobs(ctx, t); }
    M.FX.withHook(ctx, t, hook, main);
  }
  return { init, frame };
})();
