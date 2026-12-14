// b_loan.js — B안(핀테크 앱) 도파민: "5억 빌려 30년 갚으면 이자만 3.6억" (원리금균등 계산기)
'use strict';
M.scenes.b_loan = (() => {
  const A = () => M.APP;
  const W = M.W;
  let D, hook, S, impacts, END, TOTAL, CROSS;

  // ---------------------------------------------------------------- 시간표
  function init(d) {
    D = d;
    hook = {
      style: 'app', pre: d.hook.pre, big: d.hook.big, post: d.hook.post,
      accent: '#f04452', bigColor: '#f04452', bigSize: 170, preSize: 72, postSize: 54,
      bg: (c, t) => { M.APP.bg(c); blobs(c, t); },
      burst: { kind: 'bill', n: 30, size: [46, 70], speed: [900, 1900], life: [1.1, 1.7], spin: 8 },
    };
    const L = [8.2, 6.8, 9.2, 8.0, 9.4];
    S = []; let t0 = M.FX.HOOK.in;
    L.forEach((len, i) => { S.push({ i, t0, t1: t0 + len }); t0 += len; });
    END = t0; TOTAL = END + 6.2;
    const s = (i, lt) => S[i].t0 + lt;
    { // 상환 그래프 커서가 '원금 > 이자' 시점(연 단위)에 닿는 시각
      const q = (d.cross.month / 12) / d.yearly.length;
      const u = q < 0.5 ? Math.sqrt(q / 2) : 1 - Math.sqrt((1 - q) / 2);
      CROSS = 2.3 + 3.9 * u;
    }
    // 카메라 충격 + 효과음
    impacts = [
      { t: s(0, 3.6), amp: 16, zoom: 0.04 }, { t: s(0, 5.2), amp: 26, zoom: 0.07 },
      { t: s(1, 2.0), amp: 14, zoom: 0.04 }, { t: s(2, 2.1), amp: 22, zoom: 0.06 }, { t: s(2, CROSS), amp: 12 },
      ...[0, 1, 2, 3].map((k) => ({ t: s(3, 0.5 + k * 1.05 + 0.75), amp: 8 + k * 4, zoom: 0.02 })), { t: s(3, 5.0), amp: 30, zoom: 0.08 },
      ...[0, 1, 2].map((k) => ({ t: s(4, 0.6 + k * 2.75 + 0.9), amp: 12, zoom: 0.03 })),
      { t: END + 0.3, amp: 14, zoom: 0.04 },
    ];
    const sfx = M.FX.hookSfx(hook).concat(
      S.slice(1).map((x) => ({ t: x.t0, type: 'swoosh', gain: 0.55 })),
      [0.4, 0.75, 1.1, 1.45].map((lt) => ({ t: s(0, lt), type: 'tick', gain: 0.9 })),
      [{ t: s(0, 2.1), type: 'pop' }, { t: s(0, 2.4), type: 'slot', dur: 1.2, gain: 0.8 }, { t: s(0, 3.6), type: 'ding', gain: 0.6 },
        { t: s(0, 4.3), type: 'whoosh', gain: 0.6 }, { t: s(0, 5.2), type: 'stamp' }, { t: s(0, 5.25), type: 'cash', dur: 0.9, gain: 0.7 }],
      [0.3, 0.9, 1.5].map((lt) => ({ t: s(1, lt), type: 'ding', gain: 0.55 })),
      [{ t: s(1, 2.0), type: 'boom', gain: 0.5 }, { t: s(1, 2.6), type: 'coin', gain: 0.6 }, { t: s(1, 2.9), type: 'coin', gain: 0.5 },
        { t: s(1, 3.2), type: 'coin', gain: 0.5 }, { t: s(1, 3.8), type: 'pop', gain: 0.7 }],
      [{ t: s(2, 0.5), type: 'slot', dur: 1.5, gain: 0.7 }, { t: s(2, 2.1), type: 'stamp' }, { t: s(2, 2.15), type: 'buzz', gain: 0.6 },
        { t: s(2, CROSS), type: 'ding', gain: 0.7 }],
      [0, 1, 2, 3].map((k) => ({ t: s(3, 0.5 + k * 1.05), type: 'whoosh', gain: 0.5 })),
      [{ t: s(3, 5.0), type: 'stamp' }, { t: s(3, 5.0), type: 'boom', gain: 0.7 }, { t: s(3, 6.2), type: 'pop' }],
      [0, 1, 2].map((k) => ({ t: s(4, 0.6 + k * 2.75 + 0.9), type: 'kaching', gain: 0.8 })),
      [0, 1, 2].map((k) => ({ t: s(4, 8.3 + k * 0.18), type: 'pop', gain: 0.6 })),
      [{ t: END + 0.3, type: 'levelup', gain: 0.7 }],
    );
    return Promise.resolve({
      duration: TOTAL, intro: M.FX.HOOK.in, animEnd: END, cues: [], sfx, triumphant: true,
      intensityAt: (x) => (x < M.FX.HOOK.in ? 0 : x >= END ? 1 : 0.35 + 0.6 * ((x - M.FX.HOOK.in) / (END - M.FX.HOOK.in))),
    });
  }

  // ---------------------------------------------------------------- 공통 꾸밈
  function blobs(ctx, t) {
    const cols = ['#2f6bff', '#f04452', '#0bb07b'];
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
  // 슬라이드 인/아웃 (앱 화면 넘김)
  function slide(t, s) {
    const e = M.ease.outBack(M.seg(t, s.t0, s.t0 + 0.42));
    const x = M.ease.inCubic(M.seg(t, s.t1 - 0.3, s.t1));
    return (1 - e) * W * 0.85 - x * W * 0.9;
  }
  function stories(ctx, t) {
    const n = S.length, gap = 10, w = (960 - gap * (n - 1)) / n;
    S.forEach((s, i) => {
      const f = M.seg(t, s.t0, s.t1);
      ctx.beginPath(); ctx.roundRect(60 + i * (w + gap), 168, w, 8, 4); ctx.fillStyle = 'rgba(25,31,40,0.10)'; ctx.fill();
      if (f > 0) { ctx.beginPath(); ctx.roundRect(60 + i * (w + gap), 168, Math.max(8, w * f), 8, 4); ctx.fillStyle = '#2f6bff'; ctx.fill(); }
    });
  }
  const pop = (t, t0, d = 0.35) => M.ease.outBack(M.seg(t, t0, t0 + d));
  function scaled(ctx, x, y, k, fn) {
    if (k <= 0) return;
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, -y); fn(); ctx.restore();
  }
  const won = (x) => M.fmt.won(x);
  // 굴러가는 숫자 (count 구간 + 속도 → 잔상)
  function odoC(ctx, lt, t0, t1, v0, v1, x, y, o, ease = M.ease.outCubic) {
    const v = M.FX.count(lt, t0, t1, v0, v1, ease), v2 = M.FX.count(lt + 1 / 30, t0, t1, v0, v1, ease);
    return A().odo(ctx, v, (v2 - v) * 30, x, y, o);
  }

  // ---------------------------------------------------------------- 1. 계산기
  function sec0(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [[`${M.fmt.comma(D.P / 1e8)}억`, BLUE], ['빌려서', TXT], [`${D.years}년`, BLUE]], 540, 300, lt, 0.05, { size: 64 });
    M.FX.kinetic(ctx, [['매달', TXT], ['얼마씩', TXT], ['갚을까?', TXT]], 540, 384, lt, 0.25, { size: 64 });
    // 입력 카드
    A().card(ctx, 40, 430, 1000, 400);
    const rowsY = [510, 600, 690, 780];
    const labels = ['대출금', '금리 (고정)', '기간', '갚는 방식'];
    rowsY.forEach((y, i) => {
      const t0 = 0.4 + i * 0.35;
      M.text(ctx, labels[i], 96, y, { size: 34, weight: 700, color: SUB });
      if (i < 3) { ctx.fillStyle = LINE; ctx.fillRect(96, y + 30, 888, 2); }
      const k = pop(lt, t0, 0.3);
      if (k <= 0) return;
      scaled(ctx, 980, y - 14, k, () => {
        if (i === 0) odoC(ctx, lt, t0, t0 + 0.3, 0, D.P / 1e8, 980, y, { size: 46, color: TXT, align: 'right', suffix: '억원' });
        else if (i === 1) odoC(ctx, lt, t0, t0 + 0.3, 0, D.rate, 980, y, { size: 46, color: TXT, align: 'right', dec: 1, prefix: '연 ', suffix: '%' });
        else if (i === 2) odoC(ctx, lt, t0, t0 + 0.3, 0, D.years, 980, y, { size: 46, color: TXT, align: 'right', suffix: '년' });
        else M.text(ctx, '원리금균등', 980, y, { size: 46, weight: 900, color: TXT, align: 'right' });
      });
    });
    // 버튼
    const press = lt > 2.1 ? 1 - 0.06 * Math.sin(Math.PI * M.seg(lt, 2.1, 2.3)) : 1;
    scaled(ctx, 540, 920, press * pop(lt, 1.6, 0.3), () => A().button(ctx, '이자 계산하기', 860, 1, { x: 40, w: 1000, h: 120 }));
    if (lt > 2.1 && lt < 2.7) {
      const p = M.seg(lt, 2.1, 2.7);
      ctx.save(); ctx.globalAlpha = 0.35 * (1 - p); ctx.fillStyle = '#fff';
      ctx.beginPath(); ctx.arc(540, 920, 40 + 600 * p, 0, Math.PI * 2); ctx.fill(); ctx.restore();
    }
    // 결과 카드
    const rk = pop(lt, 2.3, 0.4);
    if (rk > 0) {
      scaled(ctx, 540, 1230, 0.85 + 0.15 * rk, () => {
        A().card(ctx, 40, 1020, 1000, 440, { r: 44 });
        M.text(ctx, '매달 갚을 돈', 540, 1094, { size: 36, weight: 700, color: SUB, align: 'center' });
        const pk = M.FX.punch(lt - 3.6, 0.12);
        scaled(ctx, 540, 1170, pk, () => odoC(ctx, lt, 2.4, 3.6, 0, D.pay, 540, 1206, { size: 104, color: TXT, suffix: '원', sufSize: 70 }, M.ease.outQuad));
        // 총액
        const ta = M.seg(lt, 3.9, 4.2);
        M.text(ctx, `${D.years}년 동안 총 ${D.labels.totalPaid}`, 540, 1288, { size: 38, weight: 800, color: TXT, align: 'center', alpha: ta });
        // 원금/이자 막대
        const bf = M.ease.outCubic(M.seg(lt, 4.3, 5.1));
        const x0 = 96, bw = 888, pr = D.P / D.totalPaid;
        ctx.beginPath(); ctx.roundRect(x0, 1322, bw, 50, 25); ctx.fillStyle = LINE; ctx.fill();
        if (bf > 0) {
          ctx.save(); ctx.beginPath(); ctx.roundRect(x0, 1322, bw * bf, 50, 25); ctx.clip();
          ctx.fillStyle = BLUE; ctx.fillRect(x0, 1322, bw * pr, 50);
          ctx.fillStyle = RED; ctx.fillRect(x0 + bw * pr, 1322, bw * (1 - pr), 50);
          ctx.restore();
          M.text(ctx, `원금 ${D.labels.P}`, x0, 1416, { size: 32, weight: 800, color: BLUE, alpha: bf });
          M.text(ctx, `이자 ${D.labels.totalInterest}`, x0 + bw, 1416, { size: 32, weight: 900, color: RED, align: 'right', alpha: M.seg(lt, 4.9, 5.1) });
        }
      });
    }
    // 도장 + 돈 날아감
    M.FX.stamp(ctx, '이자 폭탄', 830, 1068, lt - 5.2, { size: 66, color: RED, rot: -0.12 });
    M.FX.burst(ctx, t, { t0: s.t0 + 5.22, x: 780, y: 1350, n: 22, kind: 'bill', seed: 21, size: [44, 64], angle: [-2.6, -0.6], speed: [900, 1700], life: [1.2, 1.9] });
    M.FX.burst(ctx, t, { t0: s.t0 + 5.3, x: 300, y: 1000, n: 10, kind: 'emoji', emojis: ['😱', '💸', '🔥'], seed: 22, size: [70, 100], angle: [-2.4, -0.7], speed: [600, 1100] });
    const ratio = Math.round((D.totalInterest / D.P) * 100);
    if (lt > 6.0) A().toast(ctx, lt - 6.0, { icon: '😱', title: `이자가 원금의 ${ratio}%`, sub: `빌린 돈 ${D.labels.P} → 갚는 돈 ${D.labels.totalPaid}` }, 2.4);
  }

  // ---------------------------------------------------------------- 2. 첫 달 명세서
  function sec1(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, RED_L, BLUE_L, LINE } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['첫 달', TXT], [won(D.pay), BLUE], ['갚으면', TXT]], 540, 300, lt, 0.1, { size: 64 });
    M.FX.kinetic(ctx, [['그중', TXT], [won(D.first.interest) + '이', RED], ['이자', RED]], 540, 384, lt, 0.35, { size: 64 });
    A().card(ctx, 40, 440, 1000, 760);
    // 도넛: 이자(빨강) vs 원금(파랑)
    const f = M.ease.outCubic(M.seg(lt, 0.5, 2.0));
    const share = D.first.share / 100;
    const cx = 540, cy = 790, r = 230;
    ctx.save(); ctx.lineCap = 'butt'; ctx.lineWidth = 74;
    ctx.strokeStyle = LINE; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
    const a0 = -Math.PI / 2;
    ctx.strokeStyle = RED; ctx.beginPath(); ctx.arc(cx, cy, r, a0, a0 + Math.PI * 2 * share * f); ctx.stroke();
    ctx.strokeStyle = BLUE; ctx.beginPath(); ctx.arc(cx, cy, r, a0 + Math.PI * 2 * share, a0 + Math.PI * 2 * (share + (1 - share) * M.ease.outCubic(M.seg(lt, 1.6, 2.2)))); ctx.stroke();
    ctx.restore();
    const pk = M.FX.punch(lt - 2.0, 0.14);
    scaled(ctx, cx, cy, pk, () => {
      M.text(ctx, '이자', cx, cy - 56, { size: 40, weight: 800, color: SUB, align: 'center' });
      odoC(ctx, lt, 0.5, 2.0, 0, D.first.share, cx, cy + 50, { size: 112, color: RED, dec: 1, suffix: '%', sufSize: 70 });
    });
    // 범례
    const la = M.seg(lt, 2.2, 2.5);
    ctx.save(); ctx.globalAlpha = la;
    ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(120, 1092, 14, 0, Math.PI * 2); ctx.fill();
    M.text(ctx, '이자', 150, 1104, { size: 36, weight: 800, color: TXT });
    M.text(ctx, D.labels.firstInt, 980, 1104, { size: 40, weight: 900, color: RED, align: 'right' });
    ctx.fillStyle = BLUE; ctx.beginPath(); ctx.arc(120, 1158, 14, 0, Math.PI * 2); ctx.fill();
    M.text(ctx, '원금', 150, 1170, { size: 36, weight: 800, color: TXT });
    M.text(ctx, D.labels.firstPr, 980, 1170, { size: 40, weight: 900, color: BLUE, align: 'right' });
    ctx.restore();
    // 은행으로 날아가는 동전
    M.text(ctx, '🏦', 900, 560, { size: 96, align: 'center', base: 'middle', alpha: M.seg(lt, 2.3, 2.6) });
    for (let k = 0; k < 9; k++) M.FX.burst(ctx, t, { t0: s.t0 + 2.6 + k * (k < 3 ? 0.3 : 0.5), x: 540, y: 790, n: k < 3 ? 9 : 4, kind: 'coin', seed: 30 + k, size: [44, 62], angle: [-1.25, -0.75], speed: [1100, 1500], g: 300, drag: 0.8, life: [0.6, 0.9] });
    // 결론 칩
    const ck = pop(lt, 3.8, 0.35);
    scaled(ctx, 540, 1296, ck, () => {
      ctx.beginPath(); ctx.roundRect(110, 1240, 860, 112, 56); ctx.fillStyle = BLUE_L; ctx.fill();
      M.text(ctx, `원금은 고작 ${won(D.first.principal)} 줄어요`, 540, 1312, { size: 46, weight: 900, color: BLUE, align: 'center' });
    });
    // 알림 연속
    [0.3, 0.9, 1.5].forEach((t0, k) => {
      if (lt > t0 && lt < t0 + 1.1) A().toast(ctx, lt - t0, { icon: '🏦', title: `대출 상환 ${M.fmt.comma(D.pay)}원 출금`, sub: `${k + 1}회차 · 이 중 이자 ${M.fmt.comma(D.months[k].interest)}원` }, 1.1);
    });
  }

  // ---------------------------------------------------------------- 3. 10년 뒤 + 상환 그래프
  function sec2(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L, GREEN } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['10년', BLUE], ['동안', TXT], [won(D.ten.paid), BLUE], ['냈는데', TXT]], 540, 300, lt, 0.05, { size: 58 });
    M.FX.kinetic(ctx, [['원금은', TXT], [`${Math.round(D.ten.share)}%만`, RED], ['줄었다', TXT]], 540, 382, lt, 0.3, { size: 64 });
    // 남은 대출금
    A().card(ctx, 40, 430, 1000, 320);
    M.text(ctx, '남은 대출금', 96, 500, { size: 34, weight: 700, color: SUB });
    const bal = M.FX.count(lt, 0.5, 2.0, D.P, D.ten.balance, M.ease.inOutCubic);
    odoC(ctx, lt, 0.5, 2.0, D.P, D.ten.balance, 96, 606, { size: 84, color: TXT, align: 'left', suffix: '원', sufSize: 56 }, M.ease.inOutCubic);
    const rf = bal / D.P;
    ctx.beginPath(); ctx.roundRect(96, 640, 888, 40, 20); ctx.fillStyle = LINE; ctx.fill();
    ctx.beginPath(); ctx.roundRect(96, 640, 888 * rf, 40, 20); ctx.fillStyle = BLUE; ctx.fill();
    M.text(ctx, `갚은 원금 ${D.labels.tenPr} · 낸 이자 ${D.labels.tenInt}`, 96, 722, { size: 30, weight: 700, color: SUB, alpha: M.seg(lt, 1.8, 2.1), maxW: 880 });
    M.FX.stamp(ctx, `겨우 ${Math.round(D.ten.share)}%`, 868, 560, lt - 2.1, { size: 62, color: RED, rot: 0.1 });
    // 연도별 상환 막대 (이자 vs 원금)
    A().card(ctx, 40, 790, 1000, 660);
    M.text(ctx, '해마다 갚는 돈, 이자 vs 원금', 96, 862, { size: 36, weight: 800, color: TXT });
    const n = D.yearly.length, gx = 96, gw = 888, base = 1330, gh = 380;
    const bw = gw / n;
    const cur = M.FX.count(lt, 2.3, 6.2, 0, n, M.ease.inOutQuad);
    const maxY = Math.max(...D.yearly.map(([a, b]) => a + b));
    const crossY = Math.floor((D.cross.month - 1) / 12);
    D.yearly.forEach(([it, pr], i) => {
      const vis = M.clamp(cur - i);
      if (vis <= 0) return;
      const hI = (it / maxY) * gh * vis, hP = (pr / maxY) * gh * vis;
      const x = gx + i * bw + 2;
      ctx.fillStyle = BLUE; ctx.fillRect(x, base - hP, bw - 4, hP);
      ctx.fillStyle = RED; ctx.fillRect(x, base - hP - hI, bw - 4, hI);
    });
    if (cur >= n) {      // 다 그린 뒤엔 빛이 훑고 지나감
      const sw = ((lt - 6.2) % 1.6) / 1.6;
      const sx = gx + gw * sw;
      const g = ctx.createLinearGradient(sx - 90, 0, sx + 90, 0);
      g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.5, 'rgba(255,255,255,0.45)'); g.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = g; ctx.fillRect(sx - 90, base - gh - 10, 180, gh + 10);
    }
    ctx.fillStyle = LINE; ctx.fillRect(gx, base + 2, gw, 3);
    [1, 10, 20, 30].forEach((y) => M.text(ctx, `${y}년`, gx + (y - 0.5) * bw, base + 44, { size: 26, weight: 700, color: SUB, align: 'center' }));
    // 범례
    ctx.fillStyle = RED; ctx.fillRect(560, 840, 26, 26); M.text(ctx, '이자', 596, 864, { size: 28, weight: 800, color: TXT });
    ctx.fillStyle = BLUE; ctx.fillRect(690, 840, 26, 26); M.text(ctx, '원금', 726, 864, { size: 28, weight: 800, color: TXT });
    // 교차점
    const ca = M.seg(lt, CROSS, CROSS + 0.3);
    if (ca > 0) {
      const x = gx + (crossY + 0.5) * bw;
      ctx.save(); ctx.globalAlpha = ca; ctx.setLineDash([10, 8]); ctx.strokeStyle = TXT; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(x, base); ctx.lineTo(x, 930); ctx.stroke(); ctx.restore();
      scaled(ctx, x, 950, pop(lt, CROSS, 0.35), () => {
        ctx.beginPath(); ctx.roundRect(x - 250, 900, 500, 96, 48); ctx.fillStyle = TXT; ctx.fill();
        M.text(ctx, `${D.cross.label} 만에`, x, 942, { size: 30, weight: 700, color: '#c9d1dc', align: 'center' });
        M.text(ctx, '드디어 원금 > 이자', x, 982, { size: 34, weight: 900, color: '#fff', align: 'center' });
      });
      M.FX.burst(ctx, t, { t0: s.t0 + CROSS + 0.02, x, y: 960, n: 36, kind: 'confetti', seed: 41, speed: [600, 1300], life: [0.9, 1.5] });
    }
    // 커서 연도
    if (cur > 0 && cur < n) {
      const x = gx + cur * bw;
      ctx.fillStyle = M.rgba(TXT, 0.5); ctx.fillRect(x - 1, base - gh - 20, 3, gh + 20);
      M.text(ctx, `${Math.min(n, Math.floor(cur) + 1)}년차`, x, base - gh - 32, { size: 26, weight: 900, color: TXT, align: 'center' });
    }
  }

  // ---------------------------------------------------------------- 4. 금리별
  function sec3(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['금리가', TXT], ['1%p', RED], ['오르면?', TXT]], 540, 300, lt, 0.05, { size: 70 });
    M.text(ctx, `${M.fmt.comma(D.P / 1e8)}억 · ${D.years}년 · 원리금균등 총 이자`, 540, 372, { size: 32, weight: 700, color: SUB, align: 'center', alpha: M.seg(lt, 0.3, 0.6) });
    A().card(ctx, 40, 420, 1000, 900);
    const maxI = Math.max(...D.rates.map((r) => r.interest));
    const x0 = 230, bw = 660, lineX = x0 + bw * (D.P / maxI);
    D.rates.forEach((r, i) => {
      const y = 500 + i * 190, t0 = 0.5 + i * 1.05;
      const f = M.ease.outCubic(M.seg(lt, t0, t0 + 0.75));
      const hot = r.rate === Math.round(D.rate);
      const over = r.interest > D.P;
      M.text(ctx, `연 ${r.rate}%`, 84, y + 46, { size: 44, weight: 900, color: hot ? BLUE : over && f > 0.99 ? RED : TXT });
      ctx.beginPath(); ctx.roundRect(x0, y, bw, 64, 18); ctx.fillStyle = LINE; ctx.fill();
      if (f > 0) {
        const pk = over ? M.FX.punch(lt - 5.0, 0.08) : 1;
        scaled(ctx, x0, y + 32, pk, () => {
          ctx.beginPath(); ctx.roundRect(x0, y, Math.max(20, bw * (r.interest / maxI) * f), 64, 18);
          ctx.fillStyle = over ? RED : hot ? BLUE : '#ff8a95'; ctx.fill();
        });
        const v = r.interest * f;
        const vw = M.text(ctx, M.fmt.won(v), x0, y + 122, { size: 40, weight: 900, color: over ? RED : TXT, tab: true });
        if (r.diff) scaled(ctx, x0 + vw + 90, y + 108, pop(lt, t0 + 0.75, 0.3), () => A().chip(ctx, r.diff, x0 + vw + 24, y + 108, RED_L, RED, { size: 28, h: 50 }));
      }
    });
    // 원금 5억 선
    ctx.save(); ctx.globalAlpha = M.seg(lt, 0.4, 0.7); ctx.setLineDash([12, 10]); ctx.strokeStyle = TXT; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(lineX, 470); ctx.lineTo(lineX, 1150); ctx.stroke(); ctx.restore();
    M.text(ctx, `원금 ${D.labels.P}`, lineX, 460, { size: 26, weight: 800, color: TXT, align: 'center', alpha: M.seg(lt, 0.4, 0.7) });
    if (D.over) {
      M.FX.stamp(ctx, '이자 > 원금!', 600, 1266, lt - 5.0, { size: 62, color: RED, rot: -0.06 });
      M.FX.burst(ctx, t, { t0: s.t0 + 5.02, x: 560, y: 1200, n: 12, kind: 'emoji', emojis: ['😱', '🔥', '💸'], seed: 51, size: [64, 96], speed: [700, 1300] });
      M.FX.flash(ctx, lt - 5.0, { a: 0.25, color: RED });
    }
    // 결론 한 줄
    const ka = lt - 6.2;
    if (ka > -0.01) {
      ctx.beginPath(); ctx.roundRect(70, 1350, 940, 110, 55); ctx.fillStyle = TXT; ctx.globalAlpha = M.seg(ka, 0, 0.2); ctx.fill(); ctx.globalAlpha = 1;
      M.FX.kinetic(ctx, [['금리', '#fff'], ['1%p', '#ff8a95'], ['=', '#fff'], ['이자', '#fff'], [`약 ${D.onePP}억`, '#ff8a95']], 540, 1422, lt, 6.25, { size: 50, gap: 14 });
    }
  }

  // ---------------------------------------------------------------- 5. 줄이는 법
  function sec4(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, GREEN, GREEN_L, LINE } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['이자', TXT], ['줄이는 법', GREEN], ['3가지', TXT]], 540, 310, lt, 0.05, { size: 70 });
    D.tips.forEach((tip, i) => {
      const t0 = 0.6 + i * 2.75, y = 400 + i * 340;
      const k = pop(lt, t0, 0.4);
      if (k <= 0) return;
      scaled(ctx, 540, y + 150, 0.8 + 0.2 * k, () => {
        ctx.save(); ctx.globalAlpha *= M.seg(lt, t0, t0 + 0.15);
        A().card(ctx, 40, y, 1000, 300);
        ctx.beginPath(); ctx.arc(140, y + 92, 58, 0, Math.PI * 2); ctx.fillStyle = GREEN_L; ctx.fill();
        M.text(ctx, tip.icon, 140, y + 96, { size: 62, align: 'center', base: 'middle' });
        M.text(ctx, `${i + 1}. ${tip.title}`, 230, y + 84, { size: 44, weight: 900, color: TXT, maxW: 780 });
        M.text(ctx, tip.note, 230, y + 134, { size: 29, weight: 600, color: SUB, maxW: 780 });
        ctx.fillStyle = LINE; ctx.fillRect(96, y + 170, 888, 2);
        M.text(ctx, '아끼는 이자', 96, y + 248, { size: 34, weight: 800, color: SUB });
        const v = M.FX.count(lt, t0 + 0.3, t0 + 0.9, 0, tip.save);
        const pk = M.FX.punch(lt - t0 - 0.9, 0.12) * M.FX.punch(lt - 8.3 - i * 0.18, 0.1);
        scaled(ctx, 900, y + 236, pk, () => M.text(ctx, `−${M.fmt.won(v)}`, 936, y + 256, { size: 62, weight: 900, color: GREEN, align: 'right', tab: true, alpha: M.seg(lt, t0 + 0.3, t0 + 0.4) }));
        ctx.restore();
      });
      M.FX.burst(ctx, t, { t0: s.t0 + t0 + 0.9, x: 760, y: y + 230, n: 16, kind: 'coin', seed: 60 + i, size: [40, 60], speed: [600, 1200], angle: [-2.8, -0.3], life: [0.8, 1.3] });
    });
    M.FX.burst(ctx, t, { t0: s.t0 + 8.3, x: 540, y: 330, n: 40, kind: 'confetti', seed: 66, speed: [700, 1500], life: [1.0, 1.6] });
  }

  // ---------------------------------------------------------------- 엔딩
  function ending(ctx, t) {
    const { TXT, SUB, BLUE, RED, GREEN, LINE } = A();
    const age = t - END;
    const k = M.ease.outCubic(M.seg(age, 0, 0.5));
    ctx.save(); ctx.globalAlpha = k;
    A().bg(ctx); blobs(ctx, t); A().nav(ctx, '나의 대출 리포트');
    scaled(ctx, 540, 820, 0.9 + 0.1 * pop(age, 0, 0.5), () => {
      A().card(ctx, 40, 220, 1000, 1180, { r: 48 });
      A().chip(ctx, `${M.fmt.comma(D.P / 1e8)}억 · 연 ${D.rate.toFixed(1)}% · ${D.years}년`, 540, 300, '#eef3ff', BLUE, { size: 30, h: 58, align: 'center' });
      M.text(ctx, '30년 동안 내는 이자', 540, 400, { size: 40, weight: 800, color: SUB, align: 'center' });
      const pk = M.FX.punch(age - 0.6, 0.1);
      scaled(ctx, 540, 470, pk, () => M.text(ctx, D.labels.totalInterest, 540, 500, { size: 100, weight: 900, color: RED, align: 'center' }));
      ctx.fillStyle = LINE; ctx.fillRect(96, 560, 888, 2);
      M.text(ctx, '이렇게 하면 줄어요', 96, 636, { size: 36, weight: 800, color: TXT, alpha: M.seg(age, 0.6, 0.9) });
      D.tips.forEach((tip, i) => {
        const ra = M.seg(age, 0.8 + i * 0.2, 1.1 + i * 0.2), y = 720 + i * 112;
        ctx.save(); ctx.globalAlpha *= ra;
        M.text(ctx, `${tip.icon} ${tip.title}`, 96, y, { size: 36, weight: 800, color: TXT, maxW: 560 });
        M.text(ctx, `−${M.fmt.won(tip.save)}`, 984, y, { size: 40, weight: 900, color: GREEN, align: 'right' });
        ctx.restore();
      });
      M.text(ctx, D.note, 540, 1080, { size: 23, weight: 600, color: SUB, align: 'center', maxW: 920, alpha: M.seg(age, 1.6, 2.0) });
      M.text(ctx, `금리 1%p = 이자 약 ${D.onePP}억 · 월 상환액 ${M.fmt.comma(D.pay)}원`, 540, 1130, { size: 27, weight: 700, color: TXT, align: 'center', maxW: 920, alpha: M.seg(age, 1.4, 1.8) });
      const pulse = 1 + 0.03 * Math.sin(age * 6);
      scaled(ctx, 540, 1270, pulse, () => A().button(ctx, D.cta, 1210, M.seg(age, 2.0, 2.4), { x: 70, w: 940, h: 120, color: RED }));
    });
    ctx.restore();
    M.FX.burst(ctx, t, { t0: END + 0.3, x: 540, y: 500, n: 50, kind: 'confetti', seed: 71, speed: [800, 1700] });
    M.FX.rain(ctx, t, { t0: END + 0.4, t1: END + 3.0, kind: 'coin', rate: 7, seed: 72, size: [36, 54], alpha: 0.9 });
  }

  // ---------------------------------------------------------------- 본편
  const SECS = [sec0, sec1, sec2, sec3, sec4];
  function main(ctx, t) {
    A().bg(ctx); blobs(ctx, t);
    ctx.save();
    M.FX.cam(ctx, t, impacts);
    if (t < END + 0.5) {
      A().nav(ctx, '대출 계산기');
      stories(ctx, t);
      S.forEach((s, i) => {
        if (t < s.t0 - 0.05 || t > s.t1 + 0.02) return;
        const dx = slide(t, s);
        ctx.save(); ctx.translate(dx, 0);
        SECS[i](ctx, t, s);
        ctx.restore();
      });
    }
    if (t >= END) ending(ctx, t);
    ctx.restore();
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
