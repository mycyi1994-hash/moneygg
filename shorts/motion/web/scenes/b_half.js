// b_half.js — B안(핀테크 앱) 도파민: "주식이 반토막 나면 +100% 올라야 겨우 본전" (손실의 비대칭 + 실제 폭락 4번)
'use strict';
M.scenes.b_half = (() => {
  const A = () => M.APP;
  const W = M.W;
  let D, hook, S, impacts, END, TOTAL, STEP_T;
  const SHARD = 'rgba(47,107,255,0.85)';

  function init(d) {
    D = d;
    hook = {
      style: 'app', pre: d.hook.pre, big: d.hook.big, post: d.hook.post,
      accent: '#f04452', bigColor: '#f04452', bigSize: 230, preSize: 74, postSize: 56,
      bg: (c, t) => { M.APP.bg(c); blobs(c, t); },
      burst: { kind: 'emoji', emojis: ['📉', '😱', '💸'], n: 18, size: [70, 110], speed: [900, 1700], life: [1.0, 1.6] },
    };
    const L = [10.5, 5.8, 5.6, 5.6, 6.6, 6.8];
    S = []; let t0 = M.FX.HOOK.in;
    L.forEach((len, i) => { S.push({ i, t0, t1: t0 + len }); t0 += len; });
    END = t0; TOTAL = END + 6.0;
    STEP_T = [0.6, 2.0, 3.4, 4.9, 6.9, 8.4];
    const s = (i, lt) => S[i].t0 + lt;
    impacts = [];
    let sfx = M.FX.hookSfx(hook).concat(S.slice(1).map((x) => ({ t: x.t0, type: 'swoosh', gain: 0.5 })));
    d.steps.forEach((st, k) => {
      const big = st.loss >= 50;
      impacts.push({ t: s(0, STEP_T[k] + 0.3), amp: big ? 26 : 12, zoom: big ? 0.06 : 0.025 });
      impacts.push({ t: s(0, STEP_T[k] + 0.95), amp: 6 + k * 2, zoom: 0.02 });
      sfx.push({ t: s(0, STEP_T[k]), type: k === 5 ? 'crash' : big ? 'boom' : 'buzz', gain: big ? 0.8 : 0.5 });
      sfx.push({ t: s(0, STEP_T[k] + 0.45), type: 'whoosh', gain: 0.6 });
      sfx.push({ t: s(0, STEP_T[k] + 0.95), type: k === 3 ? 'hit' : 'pop', gain: k === 3 ? 0.8 : 0.6 });
    });
    sfx.push({ t: s(0, STEP_T[3] + 0.32), type: 'stamp' });
    sfx.push({ t: s(0, STEP_T[5] + 0.5), type: 'riser', dur: 0.45, gain: 0.6 });
    // 사례 4개: 폭락(쾅) → 본전 회복(짠)
    d.cases.forEach((c, k) => {
      const sec = S[k + 1], P = phases(sec);
      impacts.push({ t: sec.t0 + P.b1, amp: 26, zoom: 0.06 }, { t: sec.t0 + P.c1, amp: 10, zoom: 0.03 });
      sfx.push({ t: sec.t0 + P.b0 + 0.1, type: 'whoosh', gain: 0.4 }, { t: sec.t0 + P.b1, type: 'crash', gain: 0.85 },
        { t: sec.t0 + P.b1 + 0.15, type: 'buzz', gain: 0.4 }, { t: sec.t0 + P.c0, type: 'riser', dur: P.c1 - P.c0, gain: 0.35 },
        { t: sec.t0 + P.c1, type: 'kaching', gain: 0.8 });
      if (c.years >= 10) sfx.push({ t: sec.t0 + P.c1 + 0.3, type: 'stamp' }, { t: sec.t0 + P.c1 + 0.32, type: 'boom', gain: 0.6 });
    });
    [1.9, 2.4, 2.9, 3.4].forEach((lt) => sfx.push({ t: s(5, lt), type: 'pop', gain: 0.6 }));
    sfx.push({ t: s(5, 4.2), type: 'hit', gain: 0.6 }, { t: END + 0.3, type: 'levelup', gain: 0.6 });
    impacts.push({ t: s(5, 4.2), amp: 14, zoom: 0.04 });
    return Promise.resolve({
      duration: TOTAL, intro: M.FX.HOOK.in, animEnd: END, cues: [], sfx, triumphant: true,
      intensityAt: (x) => (x < M.FX.HOOK.in ? 0 : x >= END ? 1 : 0.35 + 0.6 * ((x - M.FX.HOOK.in) / (END - M.FX.HOOK.in))),
    });
  }
  // 사례 장면 안의 단계 시각 (오르막 a → 폭락 b → 회복 c → 나머지 d)
  function phases(sec) {
    const len = sec.t1 - sec.t0;
    const long = len > 6;
    return { a0: 0.3, a1: 1.2, b0: 1.2, b1: 2.0, c0: 2.25, c1: long ? 4.9 : 4.0, d1: long ? 5.4 : 4.5 };
  }

  // ---------------------------------------------------------------- 공통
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
  const pct = (v) => (Math.abs(v) < 100 && Math.round(v * 10) % 10 ? v.toFixed(1) : M.fmt.comma(Math.round(v)));

  // ---------------------------------------------------------------- 1. 손실 계산기
  function sec0(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, BLUE_L, RED_L } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['손실', BLUE], ['나면', TXT], ['얼마나', TXT], ['올라야', RED], ['본전?', TXT]], 540, 300, lt, 0.05, { size: 60 });
    // 지금 단계
    let k = -1;
    STEP_T.forEach((st, i) => { if (lt >= st) k = i; });
    const step = k >= 0 ? D.steps[k] : null, prev = k > 0 ? D.steps[k - 1] : null;
    const tk = k >= 0 ? STEP_T[k] : 0;
    const lossNow = step ? M.lerp(prev ? prev.loss : 0, step.loss, M.ease.inCubic(M.seg(lt, tk, tk + 0.3))) : 0;
    const needNow = step ? M.lerp(prev ? prev.need : 0, step.need, M.ease.outCubic(M.seg(lt, tk + 0.45, tk + 0.95))) : 0;
    // 세로 배율: 필요 상승 막대가 카드에 들어가게 (넘치면 줌아웃)
    const cap = 330;
    const scaleOf = (kk) => Math.min(3.3, cap / Math.max(1, kk >= 0 ? D.steps[kk].need : 1));
    const scK = k >= 0 ? M.lerp(k > 0 ? scaleOf(k - 1) : 3.3, scaleOf(k), M.ease.inOutCubic(M.seg(lt, tk + 0.95, tk + 1.35))) : 3.3;
    // 카드
    A().card(ctx, 40, 380, 1000, 760);
    M.text(ctx, '내 주식', 96, 452, { size: 34, weight: 700, color: SUB });
    const val = 100 * (1 - lossNow / 100);
    const sp = step ? (100 * (1 - M.lerp(prev ? prev.loss : 0, step.loss, M.ease.inCubic(M.seg(lt + 1 / 30, tk, tk + 0.3))) / 100) - val) * 30 : 0;
    A().odo(ctx, val, sp, 96, 530, { size: 64, color: k >= 0 ? BLUE : TXT, align: 'left', suffix: '만원', sufSize: 44 });
    const base = 800;
    ctx.fillStyle = TXT; ctx.fillRect(96, base - 2, 888, 4);
    // 손실 막대 (아래로)
    const lx = 190, rx = 600, bw = 260;
    const lh = lossNow * scK;
    if (lh > 0) {
      ctx.beginPath(); ctx.roundRect(lx, base + 2, bw, lh, [0, 0, 22, 22]); ctx.fillStyle = BLUE; ctx.fill();
    }
    // 필요 상승 막대 (위로)
    const full = needNow * scK, room = base - 2 - 396;
    const nh = Math.min(full, room), over = full > room + 1;
    if (nh > 0) {
      ctx.beginPath();
      if (over) {        // 카드 밖으로 뚫고 나가는 모양 (톱니)
        ctx.moveTo(rx, base - 2); ctx.lineTo(rx, base - 2 - nh);
        for (let q = 1; q <= 6; q++) ctx.lineTo(rx + (bw * q) / 6, base - 2 - nh + (q % 2 ? 26 : 0));
        ctx.lineTo(rx + bw, base - 2); ctx.closePath();
      } else ctx.roundRect(rx, base - 2 - nh, bw, nh, [22, 22, 0, 0]);
      ctx.fillStyle = RED; ctx.fill();
      // 빛 반사
      const g = ctx.createLinearGradient(rx, 0, rx + bw, 0);
      g.addColorStop(0, 'rgba(255,255,255,0.25)'); g.addColorStop(0.4, 'rgba(255,255,255,0)');
      ctx.fillStyle = g; ctx.fillRect(rx, base - 2 - nh + (over ? 26 : 0), bw, nh - (over ? 26 : 0));
      if (over) {
        const rk = (lt * 3) % 1;
        M.text(ctx, '🚀', rx + bw / 2 + Math.sin(lt * 20) * 6, base - nh - 40 - rk * 160, { size: 72, align: 'center', base: 'middle', alpha: 1 - rk });
        M.text(ctx, '차트 밖으로!', 96, 660, { size: 44, weight: 900, color: RED });
      }
    }
    // 라벨
    if (step) {
      const pl = M.FX.punch(lt - tk - 0.3, 0.14);
      scaled(ctx, lx + bw / 2, base + lh + 60, pl, () => M.text(ctx, `−${pct(lossNow)}%`, lx + bw / 2, base + lh + 74, { size: 58, weight: 900, color: BLUE, align: 'center', tab: true }));
      const pn = M.FX.punch(lt - tk - 0.95, 0.16);
      if (lt > tk + 0.45 || k > 0) scaled(ctx, rx + bw / 2, Math.max(456, base - nh - 40), pn, () => M.text(ctx, `+${pct(needNow)}%`, rx + bw / 2, Math.max(470, base - nh - 26), { size: 64, weight: 900, color: base - nh - 26 < 470 ? '#fff' : RED, align: 'center', tab: true, shadow: base - nh - 26 < 470 ? { color: 'rgba(0,0,0,0.25)', blur: 10, y: 3 } : null }));
      M.text(ctx, '손실 ↓', lx + bw / 2, base - 22, { size: 32, weight: 800, color: SUB, align: 'center' });
      M.text(ctx, '본전까지 필요한 상승 ↑', rx + bw / 2, base + 48, { size: 30, weight: 800, color: SUB, align: 'center' });
      // 깨지는 조각
      M.FX.burst(ctx, t, { t0: s.t0 + tk + 0.3, x: lx + bw / 2, y: base + lh, n: 10 + k * 3, kind: 'shard', color: SHARD, seed: 80 + k, speed: [400, 1100], life: [0.7, 1.2], size: [20, 40] });

    }
    // 반토막 도장, 마지막 단계 이모지
    M.FX.stamp(ctx, '반토막', rx + bw / 2, base + 170, lt - STEP_T[3] - 0.32, { size: 64, color: BLUE, rot: -0.12, alpha: 1 - M.seg(lt, STEP_T[4] - 0.2, STEP_T[4]) });
    M.FX.burst(ctx, t, { t0: s.t0 + STEP_T[5] + 0.3, x: 540, y: 820, n: 14, kind: 'emoji', emojis: ['😱', '📉', '🫠'], seed: 88, size: [70, 100], speed: [700, 1300] });
    M.FX.burst(ctx, t, { t0: s.t0 + STEP_T[5] + 0.95, x: rx + bw / 2, y: base - nh, n: 24, kind: 'spark', colors: ['#f04452', '#ffb4bd', '#ffd43b'], seed: 89, speed: [600, 1300], size: [30, 60], g: 400 });
    M.FX.flash(ctx, lt - STEP_T[3] - 0.3, { a: 0.25, color: BLUE });
    M.FX.flash(ctx, lt - STEP_T[5] - 0.3, { a: 0.3, color: BLUE });
    // 표 (누적)
    A().card(ctx, 40, 1170, 1000, 290);
    D.steps.forEach((st, i) => {
      const a = M.seg(lt, STEP_T[i] + 0.95, STEP_T[i] + 1.15);
      if (a <= 0) return;
      const col = i % 2, row = Math.floor(i / 2);
      const x = 96 + col * 470, y = 1240 + row * 82;
      ctx.save(); ctx.globalAlpha *= a;
      M.text(ctx, `−${st.loss}%`, x, y, { size: 40, weight: 900, color: BLUE });
      M.text(ctx, '→', x + 150, y, { size: 36, weight: 700, color: SUB });
      M.text(ctx, st.needLabel, x + 214, y, { size: 40, weight: 900, color: RED });
      ctx.restore();
    });
  }

  // ---------------------------------------------------------------- 2~5. 실제 폭락 사례
  function caseSec(ctx, t, s, c) {
    const { TXT, SUB, BLUE, RED, LINE, BLUE_L, RED_L, GREEN, GREEN_L } = A();
    const lt = t - s.t0, P = phases(s);
    M.FX.kinetic(ctx, [[c.icon, TXT], [c.name, TXT]], 540, 296, lt, 0.05, { size: 66 });
    M.text(ctx, `${c.sub} · ${c.peak.date} 고점에 샀다면`, 540, 362, { size: 32, weight: 700, color: SUB, align: 'center', alpha: M.seg(lt, 0.2, 0.5) });
    // 차트 카드
    const cx0 = 40, cy0 = 400, cw = 1000, ch = 640;
    A().card(ctx, cx0, cy0, cw, ch);
    const gx = 100, gw = 860, gy = 470, gh = 470;
    const ser = c.series, ts = c.t, n = ser.length - 1;
    const vmax = Math.max(...ser) * 1.08;
    const Y = (v) => gy + gh - (v / vmax) * gh;
    const Ti = (u) => { const i = Math.min(n, Math.floor(u)), j = Math.min(n, i + 1); return M.lerp(ts[i], ts[j], u - i); };
    const Vi = (u) => { const i = Math.min(n, Math.floor(u)), j = Math.min(n, i + 1); return M.lerp(ser[i], ser[j], u - i); };
    const Xi = (u) => gx + gw * (Ti(u) - ts[0]) / (ts[n] - ts[0]);
    const iPk = c.peak.i, iTr = c.trough.i, iRc = c.rec.i;
    let upto;
    if (lt < P.a1) upto = M.lerp(0, iPk, M.ease.inOutQuad(M.seg(lt, P.a0, P.a1)));
    else if (lt < P.b1) upto = M.lerp(iPk, iTr, M.ease.inCubic(M.seg(lt, P.b0, P.b1)));
    else if (lt < P.c0) upto = iTr;
    else if (lt < P.c1) upto = M.lerp(iTr, iRc, M.ease.inOutQuad(M.seg(lt, P.c0, P.c1)));
    else upto = M.lerp(iRc, n, M.seg(lt, P.c1, P.d1));
    // 바닥 눈금 + 연도
    ctx.fillStyle = LINE; ctx.fillRect(gx, gy + gh, gw, 3);
    M.text(ctx, `${c.y0}`, gx, gy + gh + 40, { size: 26, weight: 700, color: SUB });
    M.text(ctx, `${c.y1}`, gx + gw, gy + gh + 40, { size: 26, weight: 700, color: SUB, align: 'right' });
    // 본전선 (고점 높이)
    const pa = M.seg(lt, P.b1, P.b1 + 0.3);
    if (pa > 0) {
      ctx.save(); ctx.globalAlpha = pa; ctx.setLineDash([12, 10]); ctx.strokeStyle = TXT; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(gx, Y(c.peak.v)); ctx.lineTo(gx + gw, Y(c.peak.v)); ctx.stroke(); ctx.restore();
      A().chip(ctx, '본전', gx + gw, Y(c.peak.v) - 30, TXT, '#fff', { size: 24, h: 40, align: 'right', alpha: pa });
    }
    // 선 그리기 (구간별 색)
    const seg = (i0, i1, col, fill) => {
      if (i1 <= i0) return;
      const pts = [[Xi(i0), Y(Vi(i0))]];
      for (let i = Math.floor(i0) + 1; i <= Math.floor(i1); i++) pts.push([Xi(i), Y(ser[i])]);
      if (i1 > Math.floor(i1)) pts.push([Xi(i1), Y(Vi(i1))]);
      ctx.save();
      ctx.beginPath(); ctx.moveTo(pts[0][0], gy + gh); pts.forEach(([x, y]) => ctx.lineTo(x, y)); ctx.lineTo(pts[pts.length - 1][0], gy + gh); ctx.closePath();
      ctx.fillStyle = fill; ctx.fill();
      ctx.beginPath(); pts.forEach(([x, y], q) => (q ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
      ctx.lineWidth = 7; ctx.lineJoin = 'round'; ctx.strokeStyle = col; ctx.stroke();
      ctx.restore();
      return pts[pts.length - 1];
    };
    seg(0, Math.min(upto, iPk), RED, 'rgba(240,68,82,0.10)');
    seg(iPk, Math.min(upto, iTr), BLUE, 'rgba(47,107,255,0.12)');
    seg(iTr, Math.min(upto, iRc), RED, 'rgba(240,68,82,0.10)');
    seg(iRc, upto, RED, 'rgba(240,68,82,0.10)');
    // 끝점 점
    const ui = Math.min(n, upto);
    const tx = Xi(ui), ty = Y(Vi(ui));
    ctx.beginPath(); ctx.arc(tx, ty, 13, 0, Math.PI * 2); ctx.fillStyle = lt > P.b0 && lt < P.c0 ? BLUE : RED; ctx.fill();
    ctx.beginPath(); ctx.arc(tx, ty, 13 + 10 * (0.5 + 0.5 * Math.sin(lt * 10)), 0, Math.PI * 2); ctx.strokeStyle = M.rgba(lt > P.b0 && lt < P.c0 ? BLUE : RED, 0.35); ctx.lineWidth = 4; ctx.stroke();
    // 고점 라벨
    if (lt > P.a1) {
      const px = Xi(iPk), py = Y(c.peak.v);
      ctx.beginPath(); ctx.arc(px, py, 10, 0, Math.PI * 2); ctx.fillStyle = RED; ctx.fill();
      M.text(ctx, `고점 ${c.peak.date}`, Math.max(gx + 90, Math.min(gx + gw - 90, px)), py - 62, { size: 26, weight: 800, color: RED, align: 'center', alpha: M.seg(lt, P.a1, P.a1 + 0.2) });
    }
    // 폭락: 조각 + 낙폭 숫자
    const trx = Xi(iTr), trY = Y(c.trough.v);
    M.FX.burst(ctx, t, { t0: s.t0 + P.b1, x: trx, y: trY, n: 22, kind: 'shard', color: SHARD, seed: 90 + s.i, speed: [500, 1300], life: [0.8, 1.4], size: [22, 46] });
    M.FX.shock(ctx, trx, trY, lt - P.b1, { color: M.rgba(BLUE, 0.6), r1: 300, lw: 16 });
    if (lt > P.b1) {
      const pk = M.FX.punch(lt - P.b1, 0.16);
      const lx = M.clamp(trx, gx + 170, gx + gw - 170);
      const lyy = Math.min(gy + gh - 40, trY + 110);
      scaled(ctx, lx, lyy - 30, pk, () => {
        ctx.beginPath(); ctx.roundRect(lx - 160, lyy - 86, 320, 96, 48); ctx.fillStyle = BLUE; ctx.fill();
        M.text(ctx, `${c.dd}%`, lx, lyy - 20, { size: 60, weight: 900, color: '#fff', align: 'center', tab: true });
      });
      if (c.dd <= -50) M.FX.stamp(ctx, '반토막', Math.min(gx + gw - 140, trx + 230), Math.max(gy + 80, trY - 120), lt - P.b1 - 0.15, { size: 54, color: BLUE, rot: 0.12 });
    }
    // 회복 중: 경과 년수
    if (lt > P.c0 && lt < P.c1 + 0.05) {
      const yrs = Ti(ui) - ts[iPk];
      A().chip(ctx, `${Math.max(0, yrs).toFixed(1)}년째…`, Math.min(gx + gw - 10, tx + 20), Math.max(gy + 40, ty - 50), TXT, '#fff', { size: 28, h: 50, align: tx > gx + gw - 200 ? 'right' : 'left' });
    }
    // 회복!
    if (lt > P.c1) {
      const rxp = Xi(iRc), ryp = Y(c.rec.v);
      M.FX.burst(ctx, t, { t0: s.t0 + P.c1, x: rxp, y: ryp, n: 40, kind: 'confetti', seed: 95 + s.i, speed: [600, 1400], life: [0.9, 1.5] });
      const k2 = pop(lt, P.c1, 0.35);
      scaled(ctx, Math.min(rxp, gx + gw - 200), ryp - 100, k2, () => {
        const bx = Math.min(rxp, gx + gw - 200);
        ctx.beginPath(); ctx.roundRect(bx - 190, ryp - 150, 380, 96, 48); ctx.fillStyle = GREEN; ctx.fill();
        M.text(ctx, `본전 회복 ${c.rec.date}`, bx, ryp - 88, { size: 34, weight: 900, color: '#fff', align: 'center' });
      });
    }
    // 통계 3칸
    const stats = [
      { lab: '최대 낙폭', val: `${c.dd}%`, col: BLUE, bg: BLUE_L, t0: P.b1 + 0.2 },
      { lab: '필요했던 상승', val: `+${M.fmt.comma(c.need)}%`, col: RED, bg: RED_L, t0: P.c0 },
      { lab: '본전까지', val: `${c.years}년`, col: c.years >= 10 ? RED : TXT, bg: '#f2f4f6', t0: P.c1 + 0.1 },
    ];
    stats.forEach((st, i) => {
      const k3 = pop(lt, st.t0, 0.35);
      const x = 60 + i * 320, y = 1080, w = 290, h = 200;
      scaled(ctx, x + w / 2, y + h / 2, k3, () => {
        ctx.beginPath(); ctx.roundRect(x, y, w, h, 36); ctx.fillStyle = '#fff'; ctx.fill();
        ctx.beginPath(); ctx.roundRect(x + 10, y + 10, w - 20, h - 20, 28); ctx.fillStyle = st.bg; ctx.fill();
        M.text(ctx, st.lab, x + w / 2, y + 70, { size: 30, weight: 800, color: SUB, align: 'center' });
        M.text(ctx, st.val, x + w / 2, y + 150, { size: 60, weight: 900, color: st.col, align: 'center', tab: true, maxW: w - 30 });
      });
    });
    if (c.years >= 10) {
      M.FX.stamp(ctx, `본전까지 ${Math.round(c.years)}년`, 540, 1350, lt - P.c1 - 0.3, { size: 66, color: RED, rot: -0.05 });
      M.FX.burst(ctx, t, { t0: s.t0 + P.c1 + 0.32, x: 540, y: 1420, n: 12, kind: 'emoji', emojis: ['😱', '😵', '⏳'], seed: 99, size: [60, 90], speed: [500, 1000], angle: [0.4, 2.7] });
    } else {
      M.text(ctx, `바닥에서 본전까지 +${M.fmt.comma(c.need)}% 올라야 했어요`, 540, 1350, { size: 36, weight: 800, color: TXT, align: 'center', alpha: M.seg(lt, P.c1 + 0.3, P.c1 + 0.6), maxW: 900 });
    }
    // 폭락 알림
    if (lt > P.b1 && lt < P.b1 + 1.6) A().toast(ctx, lt - P.b1, { icon: '📉', title: `${c.sub} ${c.dd}%`, sub: `${c.peak.date} 고점 → ${c.trough.date} 바닥` }, 1.6);
  }

  // ---------------------------------------------------------------- 6. 곡선 + 교훈
  function curveSec(ctx, t, s) {
    const { TXT, SUB, BLUE, RED, LINE, RED_L } = A();
    const lt = t - s.t0;
    M.FX.kinetic(ctx, [['손실이', TXT], ['커질수록', BLUE]], 540, 296, lt, 0.05, { size: 66 });
    M.FX.kinetic(ctx, [['회복은', TXT], ['기하급수', RED]], 540, 380, lt, 0.25, { size: 66 });
    A().card(ctx, 40, 420, 1000, 720);
    const gx = 150, gw = 800, gy = 480, gh = 540;
    const X = (l) => gx + (l / 90) * gw, Y = (v) => gy + gh - (Math.min(v, 900) / 900) * gh;
    ctx.fillStyle = LINE; ctx.fillRect(gx, gy + gh, gw, 3); ctx.fillRect(gx - 3, gy, 3, gh);
    [0, 30, 50, 70, 90].forEach((l) => M.text(ctx, `−${l}%`, X(l), gy + gh + 42, { size: 26, weight: 700, color: SUB, align: 'center' }));
    [0, 300, 600, 900].forEach((v) => M.text(ctx, `+${v}%`, gx - 14, Y(v) + 9, { size: 24, weight: 700, color: SUB, align: 'right' }));
    M.text(ctx, '손실 →', gx + gw, gy + gh + 84, { size: 26, weight: 800, color: BLUE, align: 'right' });
    M.text(ctx, '↑ 본전까지 필요한 상승', gx + 10, gy - 16, { size: 26, weight: 800, color: RED });
    const f = M.ease.inOutQuad(M.seg(lt, 0.4, 1.8));
    const pts = D.curve.filter(([l]) => l <= 90 * f);
    if (pts.length > 1) {
      ctx.save();
      ctx.beginPath(); pts.forEach(([l, v], i) => (i ? ctx.lineTo(X(l), Y(v)) : ctx.moveTo(X(l), Y(v))));
      ctx.lineWidth = 9; ctx.lineJoin = 'round'; ctx.strokeStyle = RED; ctx.shadowColor = 'rgba(240,68,82,0.5)'; ctx.shadowBlur = 18; ctx.stroke();
      ctx.restore();
      const [ll, vv] = pts[pts.length - 1];
      ctx.beginPath(); ctx.arc(X(ll), Y(vv), 14, 0, Math.PI * 2); ctx.fillStyle = RED; ctx.fill();
    }
    // 사례 점
    D.cases.forEach((c, i) => {
      const t0 = 1.9 + i * 0.5, k = pop(lt, t0, 0.3);
      if (k <= 0) return;
      const x = X(-c.dd), y = Y(c.need);
      scaled(ctx, x, y, k, () => {
        ctx.beginPath(); ctx.arc(x, y, 16, 0, Math.PI * 2); ctx.fillStyle = TXT; ctx.fill();
        ctx.beginPath(); ctx.arc(x, y, 9, 0, Math.PI * 2); ctx.fillStyle = '#fff'; ctx.fill();
        const lab = `${c.name.split(' ')[0]} ${c.dd}%`;
        const right = x < gx + gw * 0.6 && c.dd < -45;
        A().chip(ctx, lab, right ? x + 26 : x - 26, y - 4, '#191f28', '#fff', { size: 24, h: 44, align: right ? 'left' : 'right' });
      });
    });
    // 교훈
    const ka = M.seg(lt, 4.2, 4.4);
    if (ka > 0) {
      const pk = M.FX.punch(lt - 4.2, 0.1);
      scaled(ctx, 540, 1250, pk, () => {
        ctx.beginPath(); ctx.roundRect(60, 1170, 960, 170, 44); ctx.fillStyle = TXT; ctx.globalAlpha = ka; ctx.fill(); ctx.globalAlpha = 1;
        M.FX.kinetic(ctx, [['잃지', '#fff'], ['않는 게', '#fff'], ['버는 것보다', '#ff8a95'], ['먼저', '#fff']], 540, 1250, lt, 4.25, { size: 52 });
        M.text(ctx, '“규칙 1: 돈을 잃지 마라” — 워런 버핏', 540, 1312, { size: 30, weight: 700, color: '#c9d1dc', align: 'center', alpha: M.seg(lt, 4.8, 5.1) });
      });
    }
  }

  // ---------------------------------------------------------------- 엔딩
  function ending(ctx, t) {
    const { TXT, SUB, BLUE, RED, LINE } = A();
    const age = t - END;
    const k = M.ease.outCubic(M.seg(age, 0, 0.5));
    ctx.save(); ctx.globalAlpha = k;
    A().bg(ctx); blobs(ctx, t); A().nav(ctx, '반토막의 수학');
    scaled(ctx, 540, 820, 0.9 + 0.1 * pop(age, 0, 0.5), () => {
      A().card(ctx, 40, 220, 1000, 1180, { r: 48 });
      M.text(ctx, '잃은 만큼이 아니라', 540, 320, { size: 46, weight: 800, color: TXT, align: 'center' });
      M.text(ctx, '훨씬 더 올라야 본전', 540, 392, { size: 54, weight: 900, color: RED, align: 'center' });
      ctx.fillStyle = LINE; ctx.fillRect(96, 440, 888, 2);
      D.steps.forEach((st, i) => {
        const ra = M.seg(age, 0.5 + i * 0.15, 0.8 + i * 0.15), y = 530 + i * 92;
        const hot = st.loss === 50;
        ctx.save(); ctx.globalAlpha *= ra;
        if (hot) { ctx.beginPath(); ctx.roundRect(80, y - 60, 920, 84, 24); ctx.fillStyle = '#fff1f2'; ctx.fill(); }
        M.text(ctx, `−${st.loss}% 손실`, 120, y, { size: 42, weight: 900, color: BLUE });
        M.text(ctx, '→', 540, y, { size: 40, weight: 700, color: SUB, align: 'center' });
        M.text(ctx, `${st.needLabel} 상승`, 940, y, { size: 42, weight: 900, color: RED, align: 'right' });
        ctx.restore();
      });
      M.text(ctx, D.src, 540, 1110, { size: 22, weight: 600, color: SUB, align: 'center', maxW: 920, alpha: M.seg(age, 1.5, 1.9) });
      M.text(ctx, D.note, 540, 1148, { size: 22, weight: 600, color: SUB, align: 'center', maxW: 920, alpha: M.seg(age, 1.5, 1.9) });
      const pulse = 1 + 0.03 * Math.sin(age * 6);
      scaled(ctx, 540, 1270, pulse, () => A().button(ctx, D.cta, 1210, M.seg(age, 2.0, 2.4), { x: 70, w: 940, h: 120, color: RED }));
    });
    ctx.restore();
    M.FX.burst(ctx, t, { t0: END + 0.3, x: 540, y: 420, n: 50, kind: 'confetti', seed: 171, speed: [800, 1700] });
  }

  // ---------------------------------------------------------------- 본편
  function main(ctx, t) {
    A().bg(ctx); blobs(ctx, t);
    ctx.save();
    M.FX.cam(ctx, t, impacts);
    if (t < END + 0.5) {
      A().nav(ctx, '투자 시뮬레이터');
      stories(ctx, t);
      S.forEach((s, i) => {
        if (t < s.t0 - 0.05 || t > s.t1 + 0.02) return;
        ctx.save(); ctx.translate(slide(t, s), 0);
        if (i === 0) sec0(ctx, t, s);
        else if (i <= D.cases.length) caseSec(ctx, t, s, D.cases[i - 1]);
        else curveSec(ctx, t, s);
        ctx.restore();
      });
    }
    if (t >= END) ending(ctx, t);
    ctx.restore();
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
