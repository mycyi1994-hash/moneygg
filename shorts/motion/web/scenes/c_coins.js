// c_coins.js — C안: 코인 서바이벌 (비트코인 신고가 날 TOP10 코인에 100만원씩 → 지금)
'use strict';
M.scenes.c_coins = (() => {
  const A = () => M.ARC;
  const GREEN = '#39ff88', YEL = '#ffd400', ORG = '#ff9a3d', RED = '#ff3355', CYAN = '#2de2ff', MAG = '#ff2bd6';
  const DAY = 86400000;
  const BX = 336, BW = 420;                     // 막대 영역 (x, 너비)
  const ROW0 = 318, RH = 94;                     // 순위표 첫 줄 y, 줄 높이
  let D, hook, T, dnum, NDAY, X, evT, scaleArr, ids, overT, ordGrid;
  const GDT = 1 / 30;
  const EV_SFX = { '⛏️': 'powerup', '📉': 'crash', '🇺🇸': 'levelup', '💯': 'kaching', '🧨': 'crash', '🏔️': 'levelup', '💥': 'crash', '🚀': 'kaching' };

  function init(d) {
    D = d;
    ids = d.players.map((p) => p.id);
    const t0 = Date.parse(d.dates[0]);
    dnum = d.dates.map((s) => (Date.parse(s) - t0) / DAY);
    NDAY = dnum[dnum.length - 1];
    T = { sel: M.FX.HOOK.in, m0: M.FX.HOOK.in + 3.6 };
    T.m1 = T.m0 + 35; T.end = T.m1 + 1.2; T.total = T.end + 8.4;
    const evDay = d.events.map((e) => dnum[e.i]);
    const w = M.warp(NDAY, evDay.map((x) => ({ at: x - 4, width: 16, k: 3.2 })), { endSlow: 1.5 });
    X = (t) => (t <= T.m0 ? 0 : t >= T.m1 ? NDAY : w((t - T.m0) / (T.m1 - T.m0)));
    evT = evDay.map((x) => M.timeOf(X, x, T.m0, T.m1));
    // 막대 눈금(최대값) — 앞으로 20일까지 내다보고 부드럽게
    const raw = [];
    for (let day = 0; day <= NDAY; day++) {
      let mx = 0;
      ids.forEach((c) => { mx = Math.max(mx, valAt(c, day), valAt(c, Math.min(NDAY, day + 20))); });
      raw.push(Math.max(1.7e6, mx * 1.12));
    }
    scaleArr = raw.map((_, i) => {
      let s = 0, n = 0;
      for (let k = -18; k <= 18; k++) { const j = Math.min(raw.length - 1, Math.max(0, i + k)); s += raw[j]; n++; }
      return s / n;
    });
    // 20만원(−80%) 밑으로 처음 떨어진 순간 → 경고
    overT = {};
    D.players.forEach((p) => {
      if (p.status !== 'over') return;
      const vals = D.values[p.id];
      const k = vals.findIndex((v) => v < 0.2 * D.invest);
      if (k >= 0) overT[p.id] = M.timeOf(X, dnum[k], T.m0, T.m1);
    });
    hook = {
      style: 'arcade', pre: d.hook.pre, big: d.hook.big, post: d.hook.post, bigSize: 210, preSize: 52,
      accent: MAG, bg: (c, t) => A().bg(c, t), rewindTo: d.start.slice(0, 4), rewindFrom: +d.end.slice(0, 4),
      burst: { kind: 'coin', sym: '₿', n: 40, size: [40, 70] },
    };
    const sfx = M.FX.hookSfx(hook);
    D.players.forEach((_, i) => sfx.push({ t: T.sel + 0.35 + i * 0.13, type: 'coin', gain: 0.45 }));
    sfx.push({ t: T.sel + 2.9, type: 'levelup', gain: 0.9 }, { t: T.m0 - 0.05, type: 'hit', gain: 0.7 });
    D.events.forEach((e, j) => sfx.push({ t: evT[j], type: EV_SFX[e.icon] || 'powerup', gain: 0.85 }));
    Object.values(overT).forEach((ot) => sfx.push({ t: ot, type: 'buzz', gain: 0.8 }));
    const R = T.end + 0.2;
    sfx.push({ t: R, type: 'glitch', gain: 0.7 }, { t: R + 0.9, type: 'stamp', gain: 0.9 }, { t: R + 1.05, type: 'stamp', gain: 0.9 },
      { t: R + 1.2, type: 'stamp', gain: 0.9 }, { t: R + 2.6, type: 'ko', gain: 0.9 }, { t: R + 3.6, type: 'slot', gain: 0.6, dur: 1.2 });
    // 순위: 2.5% 이상 차이 날 때만 자리 바꿈 (깜빡임 방지), 1/30초 간격으로 미리 계산
    ordGrid = [];
    let order = ids.slice().sort((p, q) => valAt(q, 6) - valAt(p, 6));
    for (let tt = T.m0; tt <= T.end + 0.5; tt += GDT) {
      const day = X(tt), H = tt >= T.m1 ? 0 : 0.04;
      const v = {};
      ids.forEach((c) => { v[c] = valAt(c, day); });
      for (let pass = 0; pass < ids.length; pass++) {
        let sw = false;
        for (let k = 0; k < order.length - 1; k++) {
          if (v[order[k + 1]] > v[order[k]] * (1 + H)) { const tmp = order[k]; order[k] = order[k + 1]; order[k + 1] = tmp; sw = true; }
        }
        if (!sw) break;
      }
      const r = {};
      order.forEach((c, k) => { r[c] = k; });
      ordGrid.push(r);
    }
    const icons = (d.icons || []).map((c) => M.loadImg(`assets/coins/${c}.svg`));
    return Promise.all(icons).then(() => ({
      duration: T.total, intro: M.FX.HOOK.in, animEnd: T.end, cues: [], sfx, triumphant: D.result.pct >= 0,
      intensityAt: (s) => (s < T.m0 ? 0.3 : s >= T.end ? 1 : 0.4 + 0.6 * ((s - T.m0) / (T.m1 - T.m0))),
    }));
  }

  // 값(원) at 날짜(일) — 스냅샷 사이 선형 보간
  function idxAt(day) {
    let lo = 0, hi = dnum.length - 1;
    if (day <= 0) return [0, 0, 0];
    if (day >= dnum[hi]) return [hi, hi, 0];
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (dnum[m] <= day) lo = m; else hi = m; }
    return [lo, hi, (day - dnum[lo]) / Math.max(1e-9, dnum[hi] - dnum[lo])];
  }
  function valAt(c, day) { const [i, j, f] = idxAt(day); const v = D.values[c]; return M.lerp(v[i], v[j], f); }
  function totAt(day) { const [i, j, f] = idxAt(day); return M.lerp(D.total[i], D.total[j], f); }
  function dateStr(day) {
    const dd = new Date(Date.parse(D.dates[0]) + day * DAY);
    return `${dd.getUTCFullYear()}.${String(dd.getUTCMonth() + 1).padStart(2, '0')}.${String(dd.getUTCDate()).padStart(2, '0')}`;
  }
  function scaleAt(day) { const i = Math.max(0, Math.min(scaleArr.length - 1, day)); const a = Math.floor(i), b = Math.min(scaleArr.length - 1, a + 1); return M.lerp(scaleArr[a], scaleArr[b], i - a); }
  const player = (c) => D.players.find((p) => p.id === c);
  const stCol = (v) => (v >= D.invest ? GREEN : v >= 0.5 * D.invest ? YEL : v >= 0.3 * D.invest ? ORG : RED);

  function coinIcon(ctx, c, x, y, r, o = {}) {
    const p = player(c), im = M.imgs[`assets/coins/${c}.svg`];
    ctx.save();
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    ctx.shadowColor = p.color; ctx.shadowBlur = o.glow == null ? 18 : o.glow;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fillStyle = im ? '#ffffff' : p.color; ctx.fill();
    ctx.shadowBlur = 0;
    if (im) ctx.drawImage(im, x - r, y - r, r * 2, r * 2);
    else M.text(ctx, p.sym, x, y + 1, { size: r * 0.62, weight: 900, color: '#fff', align: 'center', base: 'middle', stroke: { color: 'rgba(0,0,0,0.35)', width: 4 } });
    if (o.gray) { ctx.globalCompositeOperation = 'saturation'; ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fillStyle = '#000'; ctx.fill(); }
    ctx.restore();
  }

  // ------------------------------------------------------------ 상단 HUD
  function topHud(ctx, t, day) {
    A().hudBox(ctx, 28, 46, 330, 196, CYAN);
    A().px(ctx, 'DATE', 52, 92, { size: 26, color: CYAN });
    const ds = dateStr(day);
    A().px(ctx, ds.slice(0, 7), 50, 176, { size: 66, color: '#fff', tab: true });
    A().px(ctx, ds.slice(8) + '일', 52, 222, { size: 26, color: '#b9b0ff' });
    A().hudBox(ctx, 376, 46, 380, 196, YEL);
    A().px(ctx, 'TOTAL (10개 합계)', 400, 92, { size: 26, color: YEL });
    const tot = totAt(day);
    M.FX.slot(ctx, tot / 1e4, 566, 182, { size: 66, fam: 'pixel', weight: 700, dec: 0, suffix: '만원', sufSize: 34, color: tot >= 1e7 ? GREEN : RED });
    const pct = (tot / 1e7 - 1) * 100;
    A().px(ctx, `${pct >= 0 ? '+' : ''}${pct.toFixed(1)}%`, 566, 226, { size: 28, color: pct >= 0 ? GREEN : RED, align: 'center', tab: true });
    A().hudBox(ctx, 774, 46, 278, 196, ORG);
    A().px(ctx, 'BTC', 798, 92, { size: 26, color: ORG });
    const [bi, bj, bf] = idxAt(day);
    const btc = M.lerp(D.btcUsd[bi], D.btcUsd[bj], bf);
    A().px(ctx, `$${M.fmt.comma(Math.round(btc / 100) * 100)}`, 798, 170, { size: 46, color: '#fff', tab: true, maxW: 236 });
    A().px(ctx, '비트코인 가격', 798, 222, { size: 24, color: '#b9b0ff' });
  }

  // ------------------------------------------------------------ 플레이어 선택
  function selectScreen(ctx, t) {
    const a = t - T.sel;
    ctx.save();
    M.FX.cam(ctx, t, [{ t: T.sel + 2.9, amp: 24, zoom: 0.07 }], { drift: 2 });
    A().bg(ctx, t);
    M.FX.rays(ctx, 540, 900, t, { n: 16, color: 'rgba(45,226,255,0.06)', speed: 0.3 });
    A().glitch(ctx, 'PLAYER SELECT', 540, 330, 88, M.seg(a, 0, 0.25), { color: '#fff' });
    A().px(ctx, `${D.start.replace(/-/g, '.')} · 비트코인 당시 사상 최고가`, 540, 398, { size: 32, color: CYAN, align: 'center', alpha: M.seg(a, 0.15, 0.4) });
    A().px(ctx, `BTC $${M.fmt.comma(D.btc0)}`, 540, 448, { size: 40, color: YEL, align: 'center', alpha: M.seg(a, 0.25, 0.5) });
    D.players.forEach((p, i) => {
      const col = i % 2, row = Math.floor(i / 2);
      const x = col ? 548 : 52, y = 490 + row * 168;
      const pa = M.seg(a, 0.35 + i * 0.13, 0.6 + i * 0.13);
      if (pa <= 0) return;
      const k = M.ease.outBack(pa);
      ctx.save(); ctx.translate(x + 240, y + 70); ctx.scale(k, k); ctx.translate(-(x + 240), -(y + 70));
      A().hudBox(ctx, x, y, 480, 140, p.color);
      coinIcon(ctx, p.id, x + 76, y + 70, 46);
      A().px(ctx, p.sym, x + 140, y + 62, { size: 42, color: '#fff' });
      A().px(ctx, p.name, x + 140, y + 108, { size: 28, color: '#cfc8ff' });
      A().px(ctx, '100만원', x + 458, y + 86, { size: 34, color: YEL, align: 'right' });
      ctx.restore();
    });
    if (a >= 2.9) {
      const k = M.ease.outCubic(M.seg(a, 2.9, 3.05));
      ctx.save(); ctx.translate(540, 1380); ctx.scale(M.lerp(2.4, 1, k), M.lerp(2.4, 1, k));
      M.text(ctx, 'START!', 0, 60, { fam: 'title', size: 170, grad: ['#ffffff', '#39ff88'], align: 'center', stroke: { color: '#05220f', width: 14 }, shadow: { color: GREEN, blur: 50, y: 0 } });
      ctx.restore();
    } else {
      A().px(ctx, '각각 100만원씩 · 총 1,000만원', 540, 1400, { size: 40, color: '#fff', align: 'center', alpha: M.seg(a, 1.8, 2.1) });
    }
    ctx.restore();
    M.FX.flash(ctx, a - 2.9, { a: 0.6, dur: 0.2 });
  }

  // ------------------------------------------------------------ 본편: 생존 순위표
  function rankAtT(t) {
    const k = Math.max(0, Math.min(ordGrid.length - 1, Math.round((t - T.m0) / GDT)));
    return ordGrid[k];
  }
  function mainRace(ctx, t) {
    const day = X(t);
    // 지금 보여줄 사건
    let ev = -1;
    evT.forEach((te, j) => { if (t >= te && t - te < 2.4 && day - dnum[D.events[j].i] < 24) ev = j; });
    const evAge = ev >= 0 ? t - evT[ev] : -1;
    const bad = ev >= 0 && EV_SFX[D.events[ev].icon] === 'crash';
    const impacts = evT.map((te, j) => ({ t: te, amp: EV_SFX[D.events[j].icon] === 'crash' ? 30 : 14, zoom: 0.05 }))
      .concat(Object.values(overT).map((ot) => ({ t: ot, amp: 20, zoom: 0.03 })));
    ctx.save();
    M.FX.cam(ctx, t, impacts, { drift: 2 });
    A().bg(ctx, t);
    if (bad && evAge < 1.2) M.FX.speedLines(ctx, 540, 780, t, { n: 60, r0: 260, color: '#ff3355', alpha: 0.25 * (1 - evAge / 1.2) });
    topHud(ctx, t, day);
    // 순위 (부드럽게): 최근 0.33초 동안의 순위 평균
    const rs = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map((k) => rankAtT(Math.max(T.m0, t - k * GDT)));
    const scale = scaleAt(day);
    const x100 = BX + BW * (D.invest / scale);
    // 100만원 기준선
    ctx.save(); ctx.setLineDash([10, 10]); ctx.strokeStyle = 'rgba(255,255,255,0.55)'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(x100, ROW0 - 26); ctx.lineTo(x100, ROW0 + RH * 10 - 20); ctx.stroke(); ctx.restore();
    A().px(ctx, '원금 100만원', x100, ROW0 - 34, { size: 22, color: '#fff', align: 'center' });
    const wts = rs.map((_, k) => Math.exp(-k / 2.2)), wsum = wts.reduce((x, y) => x + y, 0);
    const rows = ids.map((c) => ({ c, now: rs[0][c], pos: rs.reduce((s, r, k) => s + r[c] * wts[k], 0) / wsum }));
    // 자리 바꾸는 줄은 나중에(위에) 그림 — 올라가는 줄이 맨 위라 서로 겹쳐도 글자가 섞이지 않음
    rows.forEach((r) => { r.mv = Math.abs(r.pos - r.now) > 0.02 ? (r.now < r.pos ? 2 : 1) : 0; });
    rows.sort((a, b) => a.mv - b.mv || b.pos - a.pos);
    rows.forEach(({ c, pos, now, mv }) => {
      const p = player(c), v = valAt(c, day), y = ROW0 + pos * RH;
      const col = stCol(v);
      const danger = v < 0.3 * D.invest;
      const blink = danger ? 0.55 + 0.45 * Math.abs(Math.sin(t * 8)) : 1;
      ctx.save();
      if (mv === 2) {                             // 추월하는 줄: 살짝 커지며 오른쪽으로 비켜 지나감
        const sk = Math.min(1, Math.abs(pos - now));
        ctx.translate(494, y + 41); ctx.scale(1 + 0.035 * sk, 1 + 0.035 * sk); ctx.translate(-494 + 18 * sk, -(y + 41));
      }
      ctx.save();
      ctx.fillStyle = '#0d0a26'; ctx.fillRect(34, y, 920, RH - 12);     // 불투명 바탕
      if (danger) { ctx.fillStyle = `rgba(255,30,60,${0.16 * blink})`; ctx.fillRect(34, y, 920, RH - 12); }
      ctx.strokeStyle = M.rgba(col, 0.55); ctx.lineWidth = 2; ctx.strokeRect(34, y, 920, RH - 12);
      ctx.restore();
      A().px(ctx, String(Math.round(pos) + 1), 70, y + 56, { size: 34, color: Math.round(pos) < 3 ? YEL : '#8f87b8', align: 'center' });
      coinIcon(ctx, c, 132, y + 41, 31);
      A().px(ctx, p.sym, 176, y + 40, { size: 32, color: '#fff' });
      A().px(ctx, p.name, 176, y + 72, { size: 22, color: '#b9b0ff' });
      // 막대
      const bw = Math.max(6, BW * Math.min(1.06, v / scale));
      ctx.save();
      ctx.fillStyle = 'rgba(255,255,255,0.07)'; ctx.fillRect(BX, y + 18, BW, 46);
      const g = ctx.createLinearGradient(BX, 0, BX + bw, 0);
      g.addColorStop(0, M.rgba(col, 0.55)); g.addColorStop(1, col);
      ctx.fillStyle = g; ctx.shadowColor = col; ctx.shadowBlur = 14; ctx.globalAlpha = blink;
      ctx.fillRect(BX, y + 18, bw, 46);
      ctx.restore();
      // 값
      M.FX.slot(ctx, Math.round(v / 1e3) / 10, BX + BW + 18, y + 50, { size: 34, fam: 'pixel', weight: 700, dec: 1, suffix: '만', sufSize: 24, color: danger ? (Math.sin(t * 8) > 0 ? RED : '#ffd0d8') : '#fff', align: 'left' });
      const pc = (v / D.invest - 1) * 100;
      A().px(ctx, `${pc >= 0 ? '+' : ''}${Math.round(pc)}%`, BX + BW + 20, y + 78, { size: 22, color: col, tab: true });
      ctx.restore();
    });
    // 20만원 아래로 처음 → 경고 배너
    Object.entries(overT).forEach(([c, ot]) => {
      const age = t - ot;
      if (age < 0 || age > 1.6) return;
      const p = player(c);
      const k = M.ease.outBack(M.seg(age, 0, 0.2)) * (1 - M.seg(age, 1.3, 1.6));
      ctx.save(); ctx.translate(540, 900); ctx.scale(k, k); ctx.rotate(-0.05);
      M.text(ctx, `${p.sym} HP 20% 이하!`, 0, 0, { fam: 'title', size: 92, color: '#fff', align: 'center', stroke: { color: '#3a0010', width: 16 }, shadow: { color: RED, blur: 40, y: 0 } });
      ctx.restore();
    });
    // 사건 배너
    if (ev >= 0) {
      const e = D.events[ev];
      const ba = M.ease.outBack(M.seg(evAge, 0, 0.3)) * (1 - M.ease.inCubic(M.seg(evAge, 2.05, 2.4)));
      const ecol = bad ? RED : e.mvp ? YEL : CYAN;
      ctx.save(); ctx.globalAlpha = Math.max(0, Math.min(1, ba)); ctx.translate(0, (1 - ba) * 120);
      A().hudBox(ctx, 40, 1290, 920, 160, ecol);
      M.text(ctx, e.icon, 120, 1372, { size: 82, align: 'center', base: 'middle' });
      A().px(ctx, e.date.replace(/-/g, '.'), 196, 1334, { size: 26, color: ecol });
      A().px(ctx, e.title, 196, 1392, { size: 50, color: '#fff', maxW: 740 });
      A().px(ctx, e.sub, 196, 1434, { size: 28, color: '#d8d0ff', maxW: 740 });
      ctx.restore();
      if (e.mvp) {
        const r = rs[0][e.mvp];
        const yy = ROW0 + r * RH + 40;
        M.FX.burst(ctx, t, { t0: evT[ev], x: BX + BW, y: yy, n: 40, kind: 'coin', sym: '₩', seed: 90, speed: [500, 1300], life: [0.8, 1.4], size: [34, 56] });
        M.FX.stamp(ctx, 'MVP', BX + 170, yy - 2, evAge - 0.2, { size: 46, color: YEL, rot: -0.15 });
      } else if (!bad) {
        M.FX.burst(ctx, t, { t0: evT[ev], x: 540, y: 1300, n: 36, kind: 'spark', seed: 91 + ev, colors: [CYAN, YEL, '#fff'], speed: [600, 1300], life: [0.5, 1.0], g: 400 });
      } else {
        M.FX.burst(ctx, t, { t0: evT[ev], x: 540, y: 760, n: 30, kind: 'shard', seed: 95 + ev, speed: [500, 1300], life: [0.6, 1.1], color: 'rgba(255,90,110,0.85)' });
      }
    }
    // 진행 막대
    const prog = day / NDAY;
    ctx.fillStyle = 'rgba(255,255,255,0.14)'; ctx.fillRect(70, 1494, 860, 10);
    ctx.fillStyle = CYAN; ctx.fillRect(70, 1494, 860 * prog, 10);
    ['2024', '2025', '2026'].forEach((y) => {
      const dd = (Date.parse(`${y}-01-01`) - Date.parse(D.dates[0])) / DAY;
      const xx = 70 + 860 * Math.max(0, dd) / NDAY;
      A().px(ctx, y, xx, 1540, { size: 24, color: '#9f97d8', align: 'center' });
    });
    ctx.restore();
    if (ev >= 0 && bad) M.FX.flash(ctx, evAge, { a: 0.35, color: '#ff2244', dur: 0.3 });
    Object.values(overT).forEach((ot) => M.FX.flash(ctx, t - ot, { a: 0.3, color: '#ff2244', dur: 0.25 }));
  }

  // ------------------------------------------------------------ 결과
  function result(ctx, t) {
    const a = t - (T.end + 0.2);
    const R = D.result;
    ctx.save();
    M.FX.cam(ctx, t, [{ t: T.end + 1.1, amp: 12 }, { t: T.end + 2.8, amp: 26, zoom: 0.06 }], { drift: 2 });
    A().bg(ctx, t);
    ctx.fillStyle = 'rgba(5,3,18,0.6)'; ctx.fillRect(-60, -60, M.W + 120, M.H + 120);
    A().checker(ctx, 110, 0.9);
    A().glitch(ctx, 'GAME RESULT', 540, 318, 86, M.seg(a, 0, 0.25), { color: '#fff' });
    A().px(ctx, `${D.start.replace(/-/g, '.')} → ${D.end.replace(/-/g, '.')} · 100만원씩 10개`, 540, 372, { size: 28, color: CYAN, align: 'center', alpha: M.seg(a, 0.2, 0.4) });
    const byId = {};
    D.players.forEach((p) => { byId[p.id] = p; });
    const wins = D.players.filter((p) => p.status === 'win').sort((x, y) => y.final - x.final);
    const hurt = D.players.filter((p) => p.status === 'hurt').sort((x, y) => y.final - x.final);
    const over = D.players.filter((p) => p.status === 'over').sort((x, y) => y.final - x.final);
    // 생존
    A().px(ctx, `🏆 생존 ${wins.length} (원금 이상)`, 60, 438, { size: 34, color: GREEN, alpha: M.seg(a, 0.5, 0.7) });
    wins.forEach((p, i) => {
      const y = 460 + i * 100, ra = M.seg(a, 0.6 + i * 0.15, 0.85 + i * 0.15);
      if (ra <= 0) return;
      ctx.save(); ctx.globalAlpha = ra; ctx.translate((1 - M.ease.outCubic(ra)) * -80, 0);
      ctx.fillStyle = 'rgba(57,255,136,0.10)'; ctx.fillRect(50, y, 880, 86); ctx.strokeStyle = GREEN; ctx.lineWidth = 3; ctx.strokeRect(50, y, 880, 86);
      coinIcon(ctx, p.id, 104, y + 43, 32);
      A().px(ctx, `${p.sym} ${p.name}`, 152, y + 56, { size: 36, color: '#fff' });
      A().px(ctx, `${(p.final / 1e4).toFixed(1)}만원`, 640, y + 58, { size: 40, color: GREEN, align: 'right', tab: true });
      A().px(ctx, `+${Math.round((p.final / D.invest - 1) * 100)}%`, 770, y + 56, { size: 30, color: GREEN, align: 'right' });
      ctx.restore();
      M.FX.stamp(ctx, 'WIN', 862, y + 42, a - (0.7 + i * 0.15), { size: 38, color: YEL, rot: -0.12 });
    });
    // 부상
    const hy = 460 + wins.length * 100 + 34;
    A().px(ctx, `🩹 손실 ${hurt.length}`, 60, hy, { size: 30, color: YEL, alpha: M.seg(a, 1.4, 1.6) });
    hurt.forEach((p, i) => {
      const col = i % 2, row = Math.floor(i / 2);
      const x = 50 + col * 445, y = hy + 18 + row * 76;
      const ra = M.seg(a, 1.5 + i * 0.1, 1.7 + i * 0.1);
      if (ra <= 0) return;
      ctx.save(); ctx.globalAlpha = ra;
      ctx.fillStyle = 'rgba(255,212,0,0.07)'; ctx.fillRect(x, y, 430, 64); ctx.strokeStyle = M.rgba(YEL, 0.6); ctx.lineWidth = 2; ctx.strokeRect(x, y, 430, 64);
      coinIcon(ctx, p.id, x + 38, y + 32, 24);
      A().px(ctx, p.sym, x + 74, y + 44, { size: 30, color: '#fff' });
      A().px(ctx, `${(p.final / 1e4).toFixed(1)}만`, x + 300, y + 44, { size: 30, color: '#fff', align: 'right', tab: true });
      A().px(ctx, `${Math.round((p.final / D.invest - 1) * 100)}%`, x + 416, y + 44, { size: 26, color: ORG, align: 'right' });
      ctx.restore();
    });
    // GAME OVER
    const oy = hy + 18 + Math.ceil(hurt.length / 2) * 76 + 40;
    A().px(ctx, `💀 GAME OVER ${over.length} (-80% 이하)`, 60, oy, { size: 30, color: RED, alpha: M.seg(a, 2.4, 2.6) });
    over.forEach((p, i) => {
      const x = 50 + i * 297, y = oy + 18;
      const ra = M.seg(a, 2.5 + i * 0.1, 2.7 + i * 0.1);
      if (ra <= 0) return;
      ctx.save(); ctx.globalAlpha = ra;
      ctx.fillStyle = 'rgba(255,51,85,0.12)'; ctx.fillRect(x, y, 282, 104); ctx.strokeStyle = RED; ctx.lineWidth = 3; ctx.strokeRect(x, y, 282, 104);
      coinIcon(ctx, p.id, x + 44, y + 52, 28, { gray: true, glow: 0 });
      A().px(ctx, p.sym, x + 86, y + 44, { size: 30, color: '#fff' });
      A().px(ctx, `${(p.final / 1e4).toFixed(1)}만`, x + 86, y + 84, { size: 30, color: RED, tab: true });
      ctx.restore();
    });
    if (a >= 2.6) M.FX.burst(ctx, t, { t0: T.end + 2.8, x: 540, y: oy + 70, n: 30, kind: 'shard', seed: 120, speed: [400, 1100], life: [0.6, 1.1], color: 'rgba(255,90,110,0.85)' });
    // 합계
    const ty = oy + 170;
    const ta = M.seg(a, 3.5, 3.8);
    if (ta > 0) {
      ctx.save(); ctx.globalAlpha = ta;
      A().hudBox(ctx, 50, ty, 880, 170, R.pct >= 0 ? GREEN : RED);
      ctx.restore();
      A().px(ctx, '합계  1,000만원 →', 90, ty + 66, { size: 34, color: '#fff', alpha: ta });
      const fv = Math.round(R.total / 1e3) / 10;
      M.FX.slot(ctx, M.lerp(1000, fv, M.ease.outCubic(M.seg(a, 3.6, 4.8))), 900, ty + 76, { size: 62, fam: 'pixel', weight: 700, dec: 1, suffix: '만원', sufSize: 34, color: R.pct >= 0 ? GREEN : RED, align: 'right' });
      A().px(ctx, `${R.pct >= 0 ? '+' : ''}${R.pct}%  ·  최고점엔 ${M.fmt.comma(Math.round(R.max / 1e4))}만원 (${R.maxDate.replace(/-/g, '.')})`, 490, ty + 136, { size: 28, color: '#d8d0ff', align: 'center', alpha: M.seg(a, 4.6, 5.0) });
    }
    A().px(ctx, '※ 과거 결과일 뿐, 미래 수익을 보장하지 않아요', 540, ty + 214, { size: 24, weight: 400, color: '#cfc8ff', align: 'center', alpha: M.seg(a, 5.0, 5.4) });
    A().px(ctx, D.note, 540, ty + 250, { size: 19, weight: 400, color: '#9f97d8', align: 'center', alpha: M.seg(a, 5.0, 5.4), maxW: 1000 });
    const ca = M.seg(a, 5.6, 6.0);
    if (ca > 0) {
      ctx.save(); ctx.globalAlpha = ca; const pz = 1 + 0.04 * Math.sin(a * 6);
      ctx.translate(540, ty + 322); ctx.scale(pz, pz);
      ctx.fillStyle = MAG; ctx.shadowColor = MAG; ctx.shadowBlur = 30; ctx.fillRect(-330, -48, 660, 96);
      ctx.restore();
      A().px(ctx, D.cta, 540, ty + 337, { size: 38, color: '#fff', align: 'center', alpha: ca });
    }
    ctx.restore();
    M.FX.flash(ctx, a, { a: 0.5, dur: 0.2 });
  }

  function main(ctx, t) {
    if (t < T.m0) selectScreen(ctx, t);
    else if (t < T.end + 0.2) mainRace(ctx, t);
    else result(ctx, t);
    if (t >= T.end + 0.2 && t < T.end + 0.5) M.FX.glitch(ctx, t, 1 - M.seg(t, T.end + 0.2, T.end + 0.5));
    A().scanlines(ctx);
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
