// b_yen.js — B안(핀테크 앱) 도파민: "엔화 18년 만의 바닥" (100엔 환전 앱)
'use strict';
M.scenes.b_yen = (() => {
  const A = () => M.APP;
  const W = M.W;
  const TAU = Math.PI * 2;
  let D, hook, S, impacts, END, TOTAL, K, NP, X0, X1, evIdx, evT, peakIdx, peakT;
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
  const manwon = (x) => `${comma(x / 1e4)}만원`;

  // ---------------------------------------------------------------- 시간표
  function init(d) {
    D = d;
    hook = {
      style: 'app', fast: true, pre: d.hook.pre, big: d.hook.big, post: d.hook.post,
      accent: '#2f6bff', bigColor: '#2f6bff', bigSize: 230, preSize: 72, postSize: 58,
      bg: (c, t) => { M.APP.bg(c); blobs(c, t); },
      art: (c, t, cy) => { yenBill(c, 600, cy - 455, 0.95, t); flagBadge(c, 'jp', 300, cy - 470, 74); },
      burst: { kind: 'coin', sym: '¥', n: 26, size: [46, 72], speed: [900, 1800], life: [1.0, 1.6] },
      mascot: { mood: 'shock', x: 190, y: 1470, s: 1.1, t0: 0.25 },
    };
    const L = [7.8, 11.0, 9.0, 9.5];
    S = []; let t0 = M.FX.HOOK.in;
    L.forEach((len, i) => { S.push({ i, t0, t1: t0 + len }); t0 += len; });
    END = t0; TOTAL = END + 6.5;
    const s = (i, lt) => S[i].t0 + lt;
    // 그래프 진행 (사건 근처에서 슬로)
    NP = d.pts.length - 1;
    X0 = d.pts[0][0]; X1 = d.pts[NP][0];
    const idxOf = (yr) => d.pts.findIndex((p) => p[0] >= yr);
    peakIdx = d.pts.reduce((bi, p, i) => (p[1] > d.pts[bi][1] ? i : bi), 0);
    evIdx = d.events.map((e) => Math.max(0, idxOf(e.t)));
    const wp = M.warp(NP, [{ at: peakIdx, width: 12, k: 3 }, ...evIdx.map((k) => ({ at: k, width: 10, k: 2.2 }))], { endSlow: 2.5 });
    const c0 = s(1, 0.5), c1 = s(1, 8.6);
    K = (t) => (t <= c0 ? 0 : t >= c1 ? NP : wp((t - c0) / (c1 - c0)));
    peakT = M.timeOf(K, peakIdx, c0, c1);
    evT = evIdx.map((k) => M.timeOf(K, k, c0, c1));
    // 카메라 충격
    impacts = [
      { t: s(0, 2.5), amp: 26, zoom: 0.06 }, { t: s(0, 3.0), amp: 10, zoom: 0.02 },
      { t: peakT, amp: 22, zoom: 0.05 }, ...evT.map((x) => ({ t: x, amp: 10, zoom: 0.02 })), { t: s(1, 9.0), amp: 28, zoom: 0.07 },
      { t: s(2, 2.6), amp: 12, zoom: 0.03 }, { t: s(2, 4.2), amp: 24, zoom: 0.06 },
      ...[0, 1, 2, 3].map((k) => ({ t: s(3, 0.9 + k * 1.15), amp: 8 + k * 3, zoom: 0.015 })), { t: s(3, 5.6), amp: 28, zoom: 0.07 },
      { t: END + 0.3, amp: 12, zoom: 0.03 },
    ];
    const sfx = M.FX.hookSfx(hook).concat(
      S.slice(1).map((x) => ({ t: x.t0, type: 'swoosh', gain: 0.55 })),
      [{ t: s(0, 0.6), type: 'slot', dur: 1.8, gain: 0.75 }, { t: s(0, 2.5), type: 'stamp', gain: 1 }, { t: s(0, 2.52), type: 'boom', gain: 0.5 },
        { t: s(0, 3.0), type: 'whoosh', gain: 0.5 }, { t: s(0, 3.6), type: 'ding', gain: 0.6 }, { t: s(0, 5.2), type: 'ding', gain: 0.6 },
        { t: s(0, 5.0), type: 'pop', gain: 0.6 }],
      [{ t: s(1, 0.5), type: 'riser', dur: 1.2, gain: 0.35 }, { t: peakT, type: 'hit', gain: 0.9 }, { t: peakT + 0.05, type: 'stamp', gain: 0.7 }],
      evT.map((x) => ({ t: x, type: 'pop', gain: 0.7 })),
      [{ t: s(1, 9.0), type: 'stamp', gain: 1 }, { t: s(1, 9.02), type: 'boom', gain: 0.6 }],
      [{ t: s(2, 0.6), type: 'slot', dur: 1.2, gain: 0.6 }, { t: s(2, 2.0), type: 'slot', dur: 1.2, gain: 0.6 }, { t: s(2, 2.6), type: 'coin', gain: 0.7 },
        { t: s(2, 4.2), type: 'kaching', gain: 0.9 }],
      [0, 1, 2].map((k) => ({ t: s(2, 5.0 + k * 0.45), type: 'pop', gain: 0.6 })),
      [0, 1, 2, 3].map((k) => ({ t: s(3, 0.9 + k * 1.15), type: 'buzz', gain: 0.35 })),
      [0, 1, 2, 3].map((k) => ({ t: s(3, 0.5 + k * 1.15), type: 'whoosh', gain: 0.4 })),
      [{ t: s(3, 5.6), type: 'stamp', gain: 1 }, { t: s(3, 6.3), type: 'ding', gain: 0.6 }, { t: s(3, 7.2), type: 'pop', gain: 0.6 }],
      [{ t: END + 0.3, type: 'whoosh', gain: 0.6 }, { t: END + 1.0, type: 'pop', gain: 0.6 }, { t: END + 1.15, type: 'pop', gain: 0.6 }, { t: END + 1.5, type: 'ding', gain: 0.6 }],
    );
    return M.preloadFlags(['jp', 'kr'], '1x1').then(() => ({
      duration: TOTAL, intro: M.FX.HOOK.in, animEnd: END, cues: [], sfx, triumphant: false,
      intensityAt: (x) => (x < M.FX.HOOK.in ? 0 : x >= END ? 1 : 0.35 + 0.6 * ((x - M.FX.HOOK.in) / (END - M.FX.HOOK.in))),
    }));
  }

  // ---------------------------------------------------------------- 꾸밈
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
  function flagBadge(ctx, code, x, y, r) {
    ctx.save(); ctx.shadowColor = 'rgba(30,40,60,0.18)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 6;
    ctx.beginPath(); ctx.arc(x, y, r + 6, 0, TAU); ctx.fillStyle = '#fff'; ctx.fill(); ctx.restore();
    M.flag(ctx, code, x - r, y - r, r * 2, r * 2, { shape: '1x1', circle: true });
  }
  // 엔화 지폐 (그림)
  function yenBill(ctx, x, y, s, t) {
    ctx.save(); ctx.translate(x, y + Math.sin(t * 2) * 6); ctx.rotate(-0.07 + Math.sin(t * 1.3) * 0.02); ctx.scale(s, s);
    const w = 460, h = 230;
    ctx.save(); ctx.shadowColor = 'rgba(30,40,60,0.22)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 12;
    ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 20); ctx.fillStyle = '#e4ebf6'; ctx.fill(); ctx.restore();
    ctx.lineWidth = 5; ctx.strokeStyle = '#7d8fae'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 20); ctx.stroke();
    ctx.lineWidth = 2; ctx.strokeStyle = '#a3b3cf'; ctx.beginPath(); ctx.roundRect(-w / 2 + 16, -h / 2 + 16, w - 32, h - 32, 12); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(118, 6, 70, 82, 0, 0, TAU); ctx.fillStyle = '#cfd9ea'; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = '#8fa2c2'; ctx.stroke();
    M.text(ctx, '¥', 118, 40, { size: 110, weight: 900, color: '#3b4f72', align: 'center' });
    M.text(ctx, '1000', -64, 36, { size: 104, weight: 900, color: '#3b4f72', align: 'center' });
    M.text(ctx, 'YEN', -64, -58, { size: 34, weight: 900, color: '#5a6f93', align: 'center', ls: 8 });
    // 반짝
    const sw = ((t * 0.6) % 1.4) / 1.4;
    if (sw < 1) {
      ctx.save(); ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 20); ctx.clip();
      const gx = -w / 2 + (w + 200) * sw - 100;
      const g = ctx.createLinearGradient(gx - 70, 0, gx + 70, 0);
      g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.5, 'rgba(255,255,255,0.55)'); g.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = g; ctx.fillRect(gx - 70, -h / 2, 140, h); ctx.restore();
    }
    ctx.restore();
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
      if (f > 0) { ctx.beginPath(); ctx.roundRect(60 + i * (w + gap), 168, Math.max(8, w * f), 8, 4); ctx.fillStyle = '#2f6bff'; ctx.fill(); }
    });
  }
  // 마스코트 (왼쪽 아래 상주)
  function mascot(ctx, t, mood, o = {}) { M.MASCOT.draw(ctx, 190, 1470, 1.05, mood, t, o); }

  // ---------------------------------------------------------------- 1. 환율 알림 (반값)
  function sec0(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L, BLUE_L } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['엔화가', TXT], ['반값', RED], ['됐다?', TXT]], 540, 300, lt, 0.05, { size: 74 });
    // 환전 카드
    A().card(ctx, 40, 400, 1000, 440);
    flagBadge(ctx, 'jp', 120, 490, 42);
    M.text(ctx, '일본 엔', 186, 504, { size: 40, weight: 900, color: TXT });
    M.text(ctx, '100엔', 984, 510, { size: 60, weight: 900, color: TXT, align: 'right' });
    ctx.fillStyle = LINE; ctx.fillRect(96, 570, 888, 2);
    ctx.beginPath(); ctx.arc(540, 571, 34, 0, TAU); ctx.fillStyle = BLUE_L; ctx.fill();
    M.text(ctx, '⇅', 540, 584, { size: 40, weight: 900, color: BLUE, align: 'center' });
    flagBadge(ctx, 'kr', 120, 660, 42);
    M.text(ctx, '한국 원', 186, 674, { size: 40, weight: 900, color: TXT });
    const pk = M.FX.punch(lt - 2.4, 0.12);
    scaled(ctx, 984, 690, pk, () => odoC(ctx, lt, 0.6, 2.4, D.peak, D.now, 984, 712, { size: 104, color: lt > 2.4 ? RED : TXT, align: 'right', dec: 1, suffix: '원', sufSize: 64 }, E.inOutCubic));
    const ca = seg(lt, 2.4, 2.7);
    if (ca > 0) A().chip(ctx, `▼ ${D.peakDate} 대비 ${D.drop}%`, 984, 790, RED_L, RED, { size: 32, h: 60, align: 'right', alpha: ca });
    M.text(ctx, `${D.nowDate} 기준`, 186, 722, { size: 30, weight: 700, color: SUB, alpha: ca });
    // 같은 100엔 비교 막대
    const ba = E.outCubic(seg(lt, 3.0, 3.8));
    A().card(ctx, 40, 860, 1000, 250);
    M.text(ctx, '같은 100엔인데', 96, 924, { size: 38, weight: 900, color: TXT });
    const bw = 560;
    [[D.peakDate.slice(0, 7), D.peak, '#ff9aa5'], [D.nowDate.slice(0, 7), D.now, BLUE]].forEach(([lab, v, col], i) => {
      const y = 952 + i * 72;
      M.text(ctx, lab, 96, y + 40, { size: 32, weight: 800, color: SUB });
      ctx.beginPath(); ctx.roundRect(250, y + 8, bw, 46, 23); ctx.fillStyle = LINE; ctx.fill();
      ctx.beginPath(); ctx.roundRect(250, y + 8, Math.max(46, bw * (v / D.peak) * ba), 46, 23); ctx.fillStyle = col; ctx.fill();
      M.text(ctx, `${comma(v)}원`, 984, y + 44, { size: 38, weight: 900, color: i ? BLUE : TXT, align: 'right', alpha: ba });
    });
    M.FX.stamp(ctx, `${D.lowYears}년 만의 최저`, 330, 778, lt - 2.5, { size: 60, color: RED, rot: -0.08, bg: 'rgba(255,255,255,0.92)' });
    M.FX.burst(ctx, t, { t0: s.t0 + 2.52, x: 540, y: 1240, n: 22, kind: 'coin', sym: '¥', seed: 11, size: [40, 62], angle: [-2.7, -0.4], speed: [800, 1500], life: [1.0, 1.6] });
    if (lt > 3.6 && lt < 6.0) A().toastL(ctx, lt - 3.6, { flag: 'jp', title: `엔화 환율 알림 · 100엔 ${comma(D.now)}원`, sub: `${D.lowYears}년 만의 최저 (${D.lowDate} 이후)` }, 2.0);
    if (lt > 5.2) A().toastL(ctx, lt - 5.2, { icon: '✈️', title: '일본 여행 경비 반값?', sub: `${D.peakDate.slice(0, 4)}년보다 ${Math.abs(Math.round(D.drop))}% 싸졌어요` }, 2.6);
    mascot(ctx, t, lt < 5.0 ? 'shock' : 'happy');
  }

  // ---------------------------------------------------------------- 2. 26년 그래프
  function sec1(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['100엔', BLUE], ['환율', TXT], [`${Math.floor(X0)}→${D.nowDate.slice(0, 4)}`, TXT]], 540, 300, lt, 0.05, { size: 66 });
    A().card(ctx, 40, 360, 1000, 770);
    const k = K(t), i0 = Math.floor(k), f = k - i0;
    const cur = i0 >= NP ? D.pts[NP] : [M.lerp(D.pts[i0][0], D.pts[i0 + 1][0], f), M.lerp(D.pts[i0][1], D.pts[i0 + 1][1], f)];
    // 현재 값 (위)
    const yr = Math.floor(cur[0]), mo = Math.min(12, Math.floor((cur[0] - yr) * 12) + 1);
    M.text(ctx, `${yr}.${String(mo).padStart(2, '0')}`, 96, 440, { size: 40, weight: 900, color: SUB, tab: true });
    A().odo(ctx, cur[1], 0, 984, 452, { size: 76, color: cur[1] > 1300 ? RED : cur[1] < 900 ? BLUE : TXT, align: 'right', suffix: '원', sufSize: 48 });
    // 축
    const gx0 = 150, gx1 = 1000, gy0 = 500, gy1 = 1040, vlo = 700, vhi = 1700;
    const xs = (yv) => gx0 + ((yv - X0) / (X1 - X0)) * (gx1 - gx0);
    const ys = (v) => gy1 - ((v - vlo) / (vhi - vlo)) * (gy1 - gy0);
    ctx.strokeStyle = LINE; ctx.lineWidth = 2;
    [800, 1200, 1600].forEach((v) => {
      ctx.beginPath(); ctx.moveTo(gx0, ys(v)); ctx.lineTo(gx1, ys(v)); ctx.stroke();
      M.text(ctx, comma(v), gx0 - 12, ys(v) + 11, { size: 30, weight: 800, color: SUB, align: 'right' });
    });
    [2000, 2008, 2016, 2024].forEach((y) => M.text(ctx, String(y), xs(y), gy1 + 48, { size: 30, weight: 800, color: SUB, align: 'center' }));
    // 선 + 영역
    const pts = [];
    for (let i = 0; i <= Math.min(i0, NP); i++) pts.push([xs(D.pts[i][0]), ys(D.pts[i][1])]);
    if (i0 < NP) pts.push([xs(cur[0]), ys(cur[1])]);
    if (pts.length > 1) {
      ctx.save();
      ctx.beginPath(); ctx.moveTo(pts[0][0], gy1); pts.forEach(([x, y]) => ctx.lineTo(x, y)); ctx.lineTo(pts[pts.length - 1][0], gy1); ctx.closePath();
      const g = ctx.createLinearGradient(0, gy0, 0, gy1); g.addColorStop(0, 'rgba(47,107,255,0.22)'); g.addColorStop(1, 'rgba(47,107,255,0.02)');
      ctx.fillStyle = g; ctx.fill();
      ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
      ctx.lineJoin = 'round'; ctx.lineWidth = 7; ctx.strokeStyle = BLUE; ctx.stroke();
      ctx.restore();
      const L = pts[pts.length - 1];
      ctx.beginPath(); ctx.arc(L[0], L[1], 14, 0, TAU); ctx.fillStyle = '#fff'; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = BLUE; ctx.stroke();
    }
    // 최고점
    const pa = t - peakT;
    if (pa >= 0) {
      const px = xs(D.pts[peakIdx][0]), py = ys(D.pts[peakIdx][1]);
      ctx.beginPath(); ctx.arc(px, py, 14, 0, TAU); ctx.fillStyle = RED; ctx.fill();
      scaled(ctx, px + 220, py + 4, pop(pa, 0, 0.35), () => {
        A().chip(ctx, `${D.peakDate.slice(0, 7)} 최고 ${comma(D.peak)}원`, px + 34, py + 4, RED_L, RED, { size: 34, h: 64 });
      });
    }
    // 사건: 그래프엔 점선, 설명은 아래 띠(마스코트 오른쪽)에
    let evShow = null;
    const evList = [{ t: peakT, e: { date: D.peakDate.slice(0, 7), title: '역대급 엔고', sub: '글로벌 금융위기 · 원화 급락' }, red: true }]
      .concat(D.events.filter((e) => e.title !== '글로벌 금융위기').map((e) => ({ t: evT[D.events.indexOf(e)], e })));
    evList.forEach((ev) => {
      const ea = t - ev.t;
      if (ea < 0) return;
      if (!ev.red) {
        const ex = xs(ev.e.t), ey = ys(ev.e.v);
        ctx.save(); ctx.setLineDash([8, 8]); ctx.strokeStyle = 'rgba(25,31,40,0.4)'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(ex, gy1); ctx.lineTo(ex, ey); ctx.stroke(); ctx.restore();
        ctx.beginPath(); ctx.arc(ex, ey, 11, 0, TAU); ctx.fillStyle = TXT; ctx.fill();
      }
      if (ea < 2.6) evShow = { ...ev, age: ea };
    });
    if (evShow) {
      const k = E.outBack(seg(evShow.age, 0, 0.3)) * (1 - E.inCubic(seg(evShow.age, 2.3, 2.6)));
      scaled(ctx, 690, 1220, k, () => {
        ctx.beginPath(); ctx.roundRect(370, 1160, 650, 128, 30); ctx.fillStyle = evShow.red ? RED : TXT; ctx.fill();
        M.text(ctx, `${evShow.e.date} ${evShow.e.title}`, 400, 1214, { size: 38, weight: 900, color: '#fff', maxW: 600 });
        M.text(ctx, evShow.e.sub, 400, 1264, { size: 31, weight: 700, color: evShow.red ? '#ffe1e4' : '#c9d1dc', maxW: 600 });
      });
    }
    // 끝: 18년 만의 최저
    if (lt > 9.0) {
      M.FX.stamp(ctx, `${D.lowYears}년 만의 최저`, 560, 760, lt - 9.0, { size: 74, color: BLUE, rot: -0.07, bg: 'rgba(255,255,255,0.92)' });
      M.FX.burst(ctx, t, { t0: s.t0 + 9.02, x: 900, y: 1000, n: 28, kind: 'coin', sym: '¥', seed: 31, size: [40, 60], speed: [600, 1300] });
    }
    const mood = pa >= 0 && pa < 1.6 ? 'shock' : lt > 9.0 ? 'shock' : 'think';
    mascot(ctx, t, mood);
    if (!evShow && lt < 9.0) A().chip(ctx, '위로 갈수록 엔화가 비싸요', 690, 1220, '#eef3ff', BLUE, { size: 34, h: 66, align: 'center', alpha: seg(lt, 0.6, 1.0) });
  }

  // ---------------------------------------------------------------- 3. 100만원 환전하면
  function sec2(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, GREEN, GREEN_L, BLUE_L } = A();
    const lt = t - s.t0;
    M.FX.rain(ctx, t, { t0: s.t0 + 4.2, t1: s.t1, kind: 'coin', sym: '¥', rate: 7, seed: 41, size: [40, 60], alpha: 0.9 });
    M.FX.kinetic(ctx, [[manwon(D.budget), BLUE], ['환전하면', TXT]], 540, 300, lt, 0.05, { size: 72 });
    // 그때
    A().card(ctx, 40, 350, 1000, 200);
    M.text(ctx, D.peakDate.slice(0, 7), 96, 420, { size: 36, weight: 900, color: SUB });
    M.text(ctx, `100엔 = ${comma(D.peak)}원`, 96, 472, { size: 34, weight: 800, color: SUB });
    odoC(ctx, lt, 0.6, 1.8, 0, D.yenPeak, 984, 486, { size: 80, color: TXT, align: 'right', suffix: '엔', sufSize: 52 });
    // 지금
    const nk = pop(lt, 1.9, 0.4);
    scaled(ctx, 540, 700, 0.85 + 0.15 * nk, () => {
      ctx.save(); ctx.globalAlpha *= seg(lt, 1.9, 2.05);
      A().card(ctx, 40, 570, 1000, 260, { fill: '#f4f8ff' });
      M.text(ctx, '지금 ' + D.nowDate.slice(0, 7), 96, 640, { size: 36, weight: 900, color: BLUE });
      M.text(ctx, `100엔 = ${comma(D.now)}원`, 96, 692, { size: 34, weight: 800, color: SUB });
      const pk = M.FX.punch(lt - 3.2, 0.12);
      scaled(ctx, 984, 760, pk, () => odoC(ctx, lt, 2.0, 3.2, 0, D.yenNow, 984, 790, { size: 100, color: BLUE, align: 'right', suffix: '엔', sufSize: 60 }));
      ctx.restore();
    });
    M.FX.stamp(ctx, `×${D.yenRatio}배`, 280, 790, lt - 4.2, { size: 76, color: GREEN, rot: -0.1, bg: 'rgba(255,255,255,0.9)' });
    M.FX.burst(ctx, t, { t0: s.t0 + 4.22, x: 540, y: 760, n: 40, kind: 'confetti', seed: 42, speed: [700, 1500] });
    // 일본 물가 (예시)
    const ia = seg(lt, 4.8, 5.1);
    if (ia > 0) {
      A().card(ctx, 40, 850, 1000, 270);
      M.text(ctx, '일본에서 쓰면 (예시 가격)', 96, 908, { size: 34, weight: 900, color: TXT, alpha: ia });
      D.items.forEach((it, j) => {
        const ra = pop(lt, 5.0 + j * 0.45, 0.3);
        if (ra <= 0) return;
        const y = 960 + j * 62;
        scaled(ctx, 540, y, ra, () => {
          M.text(ctx, `${it.icon} ${it.name} ${comma(it.yen)}엔`, 96, y + 12, { size: 34, weight: 800, color: TXT, maxW: 470 });
          const ow = M.text(ctx, `${comma(it.then)}원`, 760, y + 12, { size: 30, weight: 700, color: SUB, align: 'right' });
          ctx.fillStyle = SUB; ctx.fillRect(760 - ow, y + 1, ow, 3);
          M.text(ctx, `${comma(it.now)}원`, 984, y + 14, { size: 38, weight: 900, color: BLUE, align: 'right' });
        });
      });
    }
    mascot(ctx, t, 'happy');
    if (lt > 6.2) M.MASCOT.say(ctx, '일본 가자!', 560, 1250, { size: 44, comic: false, border: 'rgba(47,107,255,0.4)' });
  }

  // ---------------------------------------------------------------- 4. 엔테크 성적표
  function sec3(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['그때', TXT], ['엔화', BLUE], ['1,000만원어치', TXT]], 540, 290, lt, 0.05, { size: 60 });
    M.FX.kinetic(ctx, [['샀다면', TXT], ['지금은?', RED]], 540, 372, lt, 0.3, { size: 60 });
    A().card(ctx, 40, 405, 1000, 712);
    D.buys.forEach((b, i) => {
      const t0 = 0.5 + i * 1.15, y = 410 + i * 175;
      const k = pop(lt, t0, 0.35);
      if (k <= 0) return;
      scaled(ctx, 540, y + 100, 0.85 + 0.15 * k, () => {
        ctx.save(); ctx.globalAlpha *= seg(lt, t0, t0 + 0.12);
        M.text(ctx, b.label, 96, y + 70, { size: 38, weight: 900, color: TXT, maxW: 520 });
        M.text(ctx, `${b.date} · 100엔 ${comma(b.rate)}원`, 96, y + 118, { size: 30, weight: 700, color: SUB, maxW: 560 });
        odoC(ctx, lt, t0 + 0.2, t0 + 0.9, 1000, b.value / 1e4, 984, y + 78, { size: 58, color: TXT, align: 'right', suffix: '만원', sufSize: 40 });
        const ca = seg(lt, t0 + 0.9, t0 + 1.0);
        if (ca > 0) A().chip(ctx, `${b.pct}%`, 984, y + 130, RED_L, RED, { size: 32, h: 56, align: 'right', alpha: ca });
        if (i < D.buys.length - 1) { ctx.fillStyle = LINE; ctx.fillRect(96, y + 172, 888, 2); }
        ctx.restore();
      });
    });
    M.FX.stamp(ctx, '전부 손실', 560, 760, lt - 5.6, { size: 92, color: RED, rot: -0.1, bg: 'rgba(255,255,255,0.9)' });
    M.FX.burst(ctx, t, { t0: s.t0 + 5.62, x: 560, y: 760, n: 14, kind: 'emoji', emojis: ['😱', '💸', '📉'], seed: 51, size: [64, 96], speed: [700, 1300] });
    if (lt > 6.3) A().toastL(ctx, lt - 6.3, { icon: '📉', title: '싸다고 샀는데 더 싸졌다', sub: `${D.peakDate.slice(0, 4)}년 이후 엔화는 계속 내려왔어요` }, 2.8);
    const na = pop(lt, 7.2, 0.35);
    scaled(ctx, 680, 1230, na, () => {
      ctx.beginPath(); ctx.roundRect(370, 1166, 650, 128, 30); ctx.fillStyle = RED; ctx.fill();
      M.text(ctx, '환율은 바닥을 몰라요', 400, 1220, { size: 40, weight: 900, color: '#fff' });
      M.text(ctx, '사려면 나눠서 조금씩', 400, 1270, { size: 32, weight: 700, color: '#ffe1e4' });
    });
    mascot(ctx, t, lt < 5.5 ? 'think' : 'sad');
  }

  // ---------------------------------------------------------------- 본편
  const SECS = [sec0, sec1, sec2, sec3];
  function main(ctx, t) {
    A().bg(ctx); blobs(ctx, t);
    ctx.save();
    M.FX.cam(ctx, t, impacts);
    if (t < END) {
      A().nav(ctx, '환율');
      stories(ctx, t);
      S.forEach((s, i) => {
        if (t < s.t0 - 0.05 || t > s.t1 + 0.02) return;
        const dx = slide(t, s);
        ctx.save(); ctx.translate(dx, 0);
        SECS[i](ctx, t, s);
        ctx.restore();
      });
    } else {
      A().bg(ctx); blobs(ctx, t);
      M.FX.rain(ctx, t, { t0: END + 0.2, t1: END + 3.5, kind: 'coin', sym: '¥', rate: 5, seed: 72, size: [36, 54], alpha: 0.85 });
      M.FX.askOutro(ctx, t, END, {
        style: 'app',
        recap: [`100엔 = ${comma(D.now)}원`, `${D.peakDate.slice(0, 4)}년 ${comma(D.peak)}원 → ${D.drop}%`, `${D.lowYears}년 만의 최저 (${D.lowDate} 이후)`],
        question: '지금 엔화, 어떻게 할래?', a: '산다\n(여행·투자)', b: '안 산다\n(더 떨어진다)',
        source: D.src, mascot: 'point',
      });
    }
    ctx.restore();
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
