// c_patent.js — C안(게임): 인구 100만 명당 특허 출원 레이스 (1985→2015) + WIPO 2023
'use strict';
M.scenes.c_patent = (() => {
  const A = () => M.ARC;
  const CYAN = '#2de2ff', MAG = '#ff2bd6', YEL = '#ffd400', GREEN = '#39ff88', RED = '#ff3355';
  const ROW0 = 300, RH = 112, BX = 372, BW = 470;
  const GDT = 1 / 30;
  const PAL = ['#a78bfa', '#f472b6', '#60a5fa', '#34d399', '#fbbf24', '#fb7185', '#c084fc', '#38bdf8', '#4ade80', '#f97316'];
  let D, hook, T, Y, evT, mileT, climbT, ordGrid, byId, colOf, impacts, sfx, scaleArr;
  const EV = {
    enter: { col: CYAN, stamp: 'TOP 7', sfx: 'levelup' }, two: { col: GREEN, stamp: '2위!', sfx: 'powerup' },
    boom: { col: YEL, sfx: 'kaching' }, crash: { col: RED, sfx: 'crash' }, rebound: { col: GREEN, sfx: 'powerup' },
    chase: { col: MAG, sfx: 'hit' }, pass: { col: YEL, sfx: 'hit' }, rival: { col: RED, sfx: 'hit' },
  };

  function init(d) {
    D = d;
    byId = {}; colOf = {};
    d.countries.forEach((c, i) => { byId[c.id] = c; colOf[c.id] = c.id === 'KOR' ? CYAN : c.id === 'JPN' ? RED : PAL[i % PAL.length]; });
    const n = d.years.length - 1;
    T = { r0: M.FX.HOOK.in, r1: M.FX.HOOK.in + 31.0 };
    T.win = T.r1 + 2.6; T.end = T.win + 5.0; T.total = T.end + 6.0;
    const evK = d.events.map((e) => e.year - d.years[0]);
    const w = M.warp(n, d.events.map((e, j) => (e.kind === 'pass' ? { at: evK[j] - 0.1, width: 0.7, k: 3.2 } : { at: evK[j] - 0.1, width: 0.55, k: 1.8 })), { endSlow: 1.6 });
    Y = (t) => (t <= T.r0 ? 0 : t >= T.r1 ? n : w((t - T.r0) / (T.r1 - T.r0)));
    evT = evK.map((k) => M.timeOf(Y, k, T.r0, T.r1));
    mileT = (d.miles || []).map((m) => M.timeOf(Y, m.k, T.r0, T.r1));
    climbT = (d.climbs || []).map((c) => M.timeOf(Y, c.year - d.years[0], T.r0, T.r1));
    // 순위: 데이터 쪽에서 정한 해마다의 순서 (2년 연속 앞설 때만 자리 바꿈) — 1/30초 간격으로 펼침
    ordGrid = [];
    for (let tt = T.r0; tt <= T.r1 + 0.6; tt += GDT) {
      const k = Y(tt), yi = Math.min(n, Math.floor(k + 1e-6));
      const r = {};
      d.ords[yi].filter((c) => valAt(c, k) != null).forEach((c, j) => { r[c] = j; });
      ordGrid.push(r);
    }
    // 막대 눈금: 그때그때 1위 값 (부드럽게)
    const raw = [];
    for (let i = 0; i <= n * 10; i++) {
      const k = i / 10;
      let mx = 0;
      d.countries.forEach((c) => { const v = valAt(c.id, Math.min(n, k + 0.6)); if (v != null) mx = Math.max(mx, v); const v2 = valAt(c.id, k); if (v2 != null) mx = Math.max(mx, v2); });
      raw.push(mx * 1.08);
    }
    scaleArr = raw.map((_, i) => { let s = 0, m = 0; for (let j = -6; j <= 6; j++) { s += raw[Math.max(0, Math.min(raw.length - 1, i + j))]; m++; } return s / m; });

    hook = {
      style: 'arcade', fast: true, pre: d.hook.pre, big: d.hook.big, post: d.hook.post, bigSize: 210, preSize: 56,
      accent: MAG, bg: (c, t) => A().bg(c, t), trans: 'vhs', rewindTo: String(d.years[0]), rewindFrom: d.years[d.years.length - 1],
      burst: { kind: 'flag', flags: ['kr', 'jp', 'us', 'de', 'ch', 'cn'], n: 26, size: [50, 80], speed: [900, 1800] },
      art: (c, t, cy) => {
        M.flag(c, 'kr', 540 - 150, cy - 560, 300, 225, {});
        M.text(c, '💡', 540 + 205, cy - 420, { size: 120, align: 'center', base: 'middle' });
        M.text(c, '📜', 540 - 210, cy - 420, { size: 110, align: 'center', base: 'middle' });
      },
      mascot: { mood: 'proud', x: 190, y: 1470, s: 1.1, t0: 0.3 },
    };
    impacts = [];
    sfx = M.FX.hookSfx(hook);
    sfx.push({ t: T.r0 + 0.05, type: 'bell3', gain: 0.6 });
    d.events.forEach((e, j) => {
      const tt = evT[j];
      if (e.kind === 'pass') {
        sfx.push({ t: tt - 1.0, type: 'riser', dur: 1.0, gain: 0.5 }, { t: tt, type: 'hit', gain: 1 }, { t: tt + 0.15, type: 'applause', dur: 2.2, gain: 0.6 }, { t: tt + 0.4, type: 'stamp', gain: 0.9 });
        impacts.push({ t: tt, amp: 34, zoom: 0.08, dur: 0.7 });
      } else {
        sfx.push({ t: tt, type: EV[e.kind].sfx, gain: 0.9 }, { t: tt + 0.3, type: 'stamp', gain: 0.8 });
        impacts.push({ t: tt, amp: e.kind === 'crash' ? 30 : 18, zoom: e.kind === 'crash' ? 0.06 : 0.04 });
      }
    });
    mileT.forEach((mt) => { sfx.push({ t: mt, type: 'kaching', gain: 0.6 }); impacts.push({ t: mt, amp: 8, zoom: 0.02 }); });
    climbT.forEach((ct) => { sfx.push({ t: ct, type: 'coin', gain: 0.6 }); });
    sfx.push({ t: T.r1, type: 'ko', gain: 0.9 }, { t: T.r1 + 0.6, type: 'applause', dur: 1.8, gain: 0.5 });
    sfx.push({ t: T.win, type: 'glitch', gain: 0.6 }, { t: T.win + 0.9, type: 'slot', dur: 1.0, gain: 0.6 }, { t: T.win + 2.1, type: 'stamp', gain: 0.9 });
    sfx.push({ t: T.end, type: 'whoosh', gain: 0.7 }, { t: T.end + 0.9, type: 'pop', gain: 0.7 }, { t: T.end + 1.05, type: 'pop', gain: 0.7 }, { t: T.end + 1.4, type: 'ding', gain: 0.7 });
    const flags = d.flags.concat(['kr', 'jp', 'us', 'de', 'ch', 'cn'], d.events.filter((e) => e.flag).map((e) => e.flag));
    return Promise.all([M.preloadFlags(flags, '1x1'), M.preloadFlags(['kr', 'jp'], '4x3')]).then(() => ({
      duration: T.total, intro: M.FX.HOOK.in, animEnd: T.end, cues: [], sfx, triumphant: true,
      intensityAt: (s) => (s < T.r0 ? 0.3 : s >= T.end ? 1 : 0.35 + 0.65 * Math.min(1, (s - T.r0) / (T.r1 - T.r0))),
    }));
  }

  // 값 (연도 실수 k) — 양쪽 다 있을 때만 보간, 없으면 null
  function valAt(id, k) {
    const v = byId[id].values, n = v.length - 1;
    const i = Math.max(0, Math.min(n, Math.floor(k))), j = Math.min(n, i + 1), f = k - i;
    if (v[i] == null) return null;
    if (v[j] == null) return f < 0.001 ? v[i] : null;
    return M.lerp(v[i], v[j], f);
  }
  const scaleAt = (k) => { const x = Math.max(0, Math.min(scaleArr.length - 1, k * 10)); const a = Math.floor(x); return M.lerp(scaleArr[a], scaleArr[Math.min(scaleArr.length - 1, a + 1)], x - a); };
  const rankAtT = (t) => ordGrid[Math.max(0, Math.min(ordGrid.length - 1, Math.round((t - T.r0) / GDT)))];
  const korRank = (k) => D.korRanks[Math.max(0, Math.min(D.korRanks.length - 1, Math.floor(k + 1e-6)))];

  function flagBall(ctx, code, x, y, r, col) {
    ctx.save(); ctx.shadowColor = col; ctx.shadowBlur = 18;
    ctx.beginPath(); ctx.arc(x, y, r + 3, 0, Math.PI * 2); ctx.fillStyle = col; ctx.fill();
    ctx.restore();
    M.flag(ctx, code, x - r, y - r, r * 2, r * 2, { shape: '1x1', circle: true });
  }
  function mascotMood(t) {
    if (t >= T.r1) return 'proud';
    const done = evT.filter((x) => t >= x).length;
    const last = done ? D.events[done - 1] : null;
    if (last && t - evT[done - 1] < 2.4) return last.mood || 'happy';
    if (climbT.some((x) => t >= x && t - x < 0.8)) return 'happy';
    return evT.some((x, j) => D.events[j].kind === 'pass' && t >= x) ? 'proud' : done >= 1 ? 'happy' : 'think';
  }

  // ------------------------------------------------------------ 레이스
  function race(ctx, t) {
    const k = Y(t), year = D.years[0] + Math.min(D.years.length - 1, Math.floor(k + 1e-6));
    ctx.save();
    M.FX.cam(ctx, t, impacts, { drift: 2 });
    A().bg(ctx, t);
    M.FX.rays(ctx, 540, 700, t, { n: 14, color: 'rgba(45,226,255,0.05)', speed: 0.2 });
    // HUD
    A().hudBox(ctx, 28, 46, 300, 200, CYAN);
    A().px(ctx, 'YEAR', 52, 96, { size: 30, color: CYAN });
    A().px(ctx, String(year), 178, 208, { size: 96, color: '#fff', align: 'center', tab: true });
    A().hudBox(ctx, 344, 46, 400, 200, MAG);
    A().px(ctx, 'PATENT RACE', 544, 104, { size: 40, color: MAG, align: 'center' });
    M.text(ctx, '인구 100만 명당', 544, 160, { size: 34, weight: 800, color: '#fff', align: 'center' });
    M.text(ctx, '특허 출원 건수', 544, 210, { size: 36, weight: 900, color: '#fff', align: 'center' });
    A().hudBox(ctx, 760, 46, 292, 200, YEL);
    flagBall(ctx, 'kr', 818, 120, 36, CYAN);
    A().px(ctx, '한국', 870, 132, { size: 36, color: '#fff' });
    const kr = korRank(k);
    const hits = evT.concat(climbT).filter((x) => t >= x);
    ctx.save(); ctx.translate(906, 210); const pk = hits.length ? M.FX.punch(t - Math.max(...hits), 0.25) : 1; ctx.scale(pk, pk);
    A().px(ctx, `${kr}위`, 0, 0, { size: 64, color: kr === 1 ? YEL : kr <= 3 ? GREEN : '#fff', align: 'center' });
    ctx.restore();
    // 줄 (자리 바꾸는 줄은 위에)
    const rs = [];
    for (let j = 0; j < 10; j++) rs.push(rankAtT(Math.max(T.r0, t - j * GDT)));
    const wts = rs.map((_, j) => Math.exp(-j / 2.4)), wsum = wts.reduce((a, b) => a + b, 0);
    const ids = Object.keys(rs[0]);
    const rows = ids.map((c) => ({ c, now: rs[0][c], pos: rs.reduce((s, r, j) => s + (r[c] == null ? rs[0][c] : r[c]) * wts[j], 0) / wsum }));
    const scale = scaleAt(k);
    const korRow = rows.find((r) => r.c === 'KOR');
    const korOut = korRow && korRow.now >= D.topN;
    rows.forEach((r) => { r.mv = Math.abs(r.pos - r.now) > 0.02 ? (r.now < r.pos ? 2 : 1) : 0; });
    rows.sort((a, b) => a.mv - b.mv || b.pos - a.pos);
    rows.forEach(({ c, pos, now, mv }) => {
      let y = ROW0 + pos * RH;
      const isK = c === 'KOR';
      if (pos > D.topN - 0.5 && !(isK && korOut)) return;            // 화면 밖
      if (isK && korOut) y = ROW0 + D.topN * RH + 26;                   // 순위 밖이면 아래에 고정
      const v = valAt(c, k);
      if (v == null) return;
      const col = colOf[c], cc = byId[c];
      ctx.save();
      if (mv === 2 && !(isK && korOut)) { const sk = Math.min(1, Math.abs(pos - now)); ctx.translate(540, y + 46); ctx.scale(1 + 0.035 * sk, 1 + 0.035 * sk); ctx.translate(-540 + 16 * sk, -(y + 46)); }
      ctx.fillStyle = isK ? '#0d1a33' : '#0f0b29'; ctx.fillRect(34, y, 1012, RH - 16);
      ctx.strokeStyle = M.rgba(col, isK ? 0.95 : 0.5); ctx.lineWidth = isK ? 4 : 2; ctx.strokeRect(34, y, 1012, RH - 16);
      if (isK) { ctx.save(); ctx.shadowColor = CYAN; ctx.shadowBlur = 24; ctx.strokeRect(34, y, 1012, RH - 16); ctx.restore(); }
      const rk = isK && korOut ? kr : Math.round(pos) + 1;
      A().px(ctx, String(rk), 76, y + 62, { size: 40, color: rk === 1 ? YEL : '#c9c2ff', align: 'center' });
      flagBall(ctx, cc.flag, 150, y + 48, 34, col);
      M.text(ctx, cc.name, 198, y + 62, { size: 38, weight: 900, color: '#fff', maxW: 166 });
      const bw = Math.max(8, BW * Math.min(1, v / scale));
      ctx.fillStyle = 'rgba(255,255,255,0.07)'; ctx.fillRect(BX, y + 22, BW, 52);
      const g = ctx.createLinearGradient(BX, 0, BX + bw, 0);
      g.addColorStop(0, M.rgba(col, 0.45)); g.addColorStop(1, col);
      ctx.save(); ctx.fillStyle = g; ctx.shadowColor = col; ctx.shadowBlur = 16; ctx.fillRect(BX, y + 22, bw, 52); ctx.restore();
      M.FX.slot(ctx, v, 1030, y + 64, { size: 40, fam: 'pixel', weight: 700, color: isK ? CYAN : '#fff', align: 'right', suffix: '건', sufSize: 30 });
      ctx.restore();
    });
    if (korOut) A().px(ctx, '· · ·', 540, ROW0 + D.topN * RH + 12, { size: 30, color: '#8f87b8', align: 'center' });
    // 사건 배너 + 도장
    // 한국 'N건 돌파' 도장 (한국 줄 위)
    (D.miles || []).forEach((ml, j) => {
      const age = t - mileT[j];
      if (age < 0 || age > 1.6 || !korRow) return;
      const y = (korOut ? ROW0 + D.topN * RH + 26 : ROW0 + korRow.pos * RH) + 48;
      M.FX.burst(ctx, t, { t0: mileT[j], x: BX + 210, y, n: 16, kind: 'spark', seed: 90 + j, colors: [CYAN, YEL, '#fff'], speed: [450, 1000], life: [0.4, 0.8], g: 300 });
      M.FX.stamp(ctx, ml.label, BX + 210, y, age, { size: 44, color: YEL, rot: -0.1, bg: 'rgba(15,11,41,0.88)', alpha: 1 - M.seg(age, 1.3, 1.6) });
    });
    // 출발 직후 순위 상승 (▲N) — 아래 고정 줄 위
    (D.climbs || []).forEach((c, j) => {
      const age = t - climbT[j];
      if (age < 0 || age > 1.0 || !korOut || (j + 1 < climbT.length && t >= climbT[j + 1])) return;
      M.FX.stamp(ctx, `▲${c.up} → ${c.rank}위`, BX + 230, ROW0 + D.topN * RH + 74, age, { size: 40, color: GREEN, rot: -0.08, bg: 'rgba(13,26,51,0.9)', alpha: 1 - M.seg(age, 0.75, 1.0), dust: false });
    });
    D.events.forEach((e, j) => {
      const age = t - evT[j];
      const nextT = j + 1 < D.events.length ? evT[j + 1] : 1e9;
      if (age < 0 || age > 2.6 || t > nextT + 0.15) return;
      const inK = M.ease.outBack(M.seg(age, 0, 0.3));
      const cut = t > nextT ? M.seg(t, nextT, nextT + 0.15) : 0;
      const ba = Math.max(0, Math.min(1, inK)) * (1 - Math.max(cut, M.ease.inCubic(M.seg(age, 2.2, 2.6))));
      const ecol = EV[e.kind].col;
      ctx.save(); ctx.globalAlpha = ba; ctx.translate((1 - inK) * 200 - cut * 280, 0);
      A().hudBox(ctx, 350, 1186, 696, 150, ecol);
      flagBall(ctx, e.flag || 'kr', 420, 1261, 42, ecol);
      M.text(ctx, e.title, 486, 1250, { size: 48, weight: 900, color: '#fff', maxW: 540 });
      M.text(ctx, e.sub, 486, 1304, { size: 32, weight: 800, color: '#d8d0ff', maxW: 540 });
      ctx.restore();
      if (e.kind === 'pass') {
        const ka = M.ease.outCubic(M.seg(age, 0, 0.2));
        ctx.save(); ctx.translate(540, 1000); ctx.scale(M.lerp(2.4, 1, ka) * M.FX.punch(age - 0.2, 0.08), M.lerp(2.4, 1, ka) * M.FX.punch(age - 0.2, 0.08)); ctx.rotate(-0.06);
        M.text(ctx, '세계 1위!', 0, 0, { fam: 'title', size: 150, align: 'center', grad: ['#ffffff', '#ffd400'], stroke: { color: '#2a0040', width: 18 }, shadow: { color: MAG, blur: 50, y: 0 }, alpha: 1 - M.seg(age, 2.0, 2.5) });
        ctx.restore();
        M.FX.burst(ctx, t, { t0: evT[j], x: 540, y: 900, n: 80, kind: 'confetti', seed: 70, speed: [900, 2000] });
        M.FX.burst(ctx, t, { t0: evT[j], x: 540, y: 900, n: 18, kind: 'flag', flags: ['kr'], seed: 71, size: [60, 96], speed: [800, 1600] });
      } else if (t <= nextT) {
        M.FX.stamp(ctx, e.stamp || EV[e.kind].stamp, 900, 1100, age - 0.3, { size: 70, color: EV[e.kind].col, rot: -0.12, dust: false, bg: 'rgba(15,11,41,0.88)', alpha: 1 - M.seg(age, 2.0, 2.4) });
        if (e.kind === 'crash') M.FX.burst(ctx, t, { t0: evT[j], x: 700, y: 1100, n: 28, kind: 'shard', seed: 60 + j, speed: [500, 1200], life: [0.6, 1.0], g: 900, color: 'rgba(255,90,110,0.85)' });
        else if (e.kind === 'boom') M.FX.burst(ctx, t, { t0: evT[j], x: 700, y: 1100, n: 22, kind: 'emoji', emojis: ['🚀', '💡', '📜'], seed: 60 + j, speed: [700, 1400], life: [0.6, 1.1], size: [50, 80] });
        else if (e.kind === 'rival') M.FX.burst(ctx, t, { t0: evT[j], x: 700, y: 1100, n: 16, kind: 'flag', flags: ['cn'], seed: 60 + j, speed: [600, 1200], life: [0.6, 1.0], size: [50, 70] });
        else M.FX.burst(ctx, t, { t0: evT[j], x: 700, y: 1260, n: 30, kind: 'spark', seed: 60 + j, colors: [CYAN, YEL, '#fff'], speed: [500, 1200], life: [0.5, 1.0], g: 300 });
      }
    });
    // 진행 막대
    const prog = k / (D.years.length - 1);
    ctx.fillStyle = 'rgba(255,255,255,0.14)'; ctx.fillRect(350, 1380, 696, 12);
    ctx.fillStyle = CYAN; ctx.fillRect(350, 1380, 696 * prog, 12);
    [D.years[0], 1995, 2005, D.years[D.years.length - 1]].forEach((y) => {
      const xx = 350 + 696 * (y - D.years[0]) / (D.years.length - 1);
      A().px(ctx, String(y), xx, 1430, { size: 30, color: '#a99ce0', align: 'center' });
    });
    M.MASCOT.draw(ctx, 180, 1470, 1.0, mascotMood(t), t);
    ctx.restore();
    D.events.forEach((e, j) => {
      if (e.kind === 'pass') M.FX.flash(ctx, t - evT[j], { a: 0.55, dur: 0.25 });
      else if (e.kind === 'crash') M.FX.flash(ctx, t - evT[j], { a: 0.3, color: '#ff2244', dur: 0.25 });
    });
  }

  // ------------------------------------------------------------ 우승
  function winner(ctx, t) {
    const a = t - T.r1;
    ctx.save();
    M.FX.cam(ctx, t, [{ t: T.r1, amp: 30, zoom: 0.08, dur: 0.7 }], { drift: 2 });
    A().bg(ctx, t);
    M.FX.rays(ctx, 540, 640, t, { n: 18, color: 'rgba(255,212,0,0.12)', speed: 0.5 });
    A().checker(ctx, 120, 0.85);
    A().glitch(ctx, 'WINNER', 540, 320, 110, M.seg(a, 0, 0.2), { color: YEL });
    const k = M.ease.outBack(M.seg(a, 0.1, 0.45));
    ctx.save(); ctx.translate(540, 600); ctx.scale(k, k);
    M.text(ctx, '👑', 0, -170, { size: 120, align: 'center', base: 'middle' });
    flagBall(ctx, 'kr', 0, 0, 120, CYAN);
    ctx.restore();
    M.text(ctx, '대한민국', 540, 830, { fam: 'title', size: 96, align: 'center', grad: ['#ffffff', '#2de2ff'], shadow: { color: CYAN, blur: 30, y: 0 }, alpha: M.seg(a, 0.3, 0.5) });
    const ra = M.seg(a, 0.6, 0.9);
    if (ra > 0) {
      ctx.save(); ctx.globalAlpha = ra;
      A().hudBox(ctx, 70, 900, 450, 190, CYAN); A().hudBox(ctx, 560, 900, 450, 190, RED);
      flagBall(ctx, 'kr', 140, 995, 40, CYAN); flagBall(ctx, 'jp', 630, 995, 40, RED);
      M.FX.slot(ctx, D.kor1 * M.ease.outCubic(M.seg(a, 0.6, 1.4)), 490, 1022, { size: 66, fam: 'pixel', weight: 700, color: CYAN, align: 'right', suffix: '건', sufSize: 32 });
      M.FX.slot(ctx, D.jpn1 * M.ease.outCubic(M.seg(a, 0.6, 1.4)), 980, 1022, { size: 66, fam: 'pixel', weight: 700, color: RED, align: 'right', suffix: '건', sufSize: 32 });
      ctx.restore();
      M.text(ctx, `${D.years[D.years.length - 1]}년 · 인구 100만 명당`, 540, 1146, { size: 34, weight: 800, color: '#d8d0ff', align: 'center', alpha: ra });
    }
    const ga = M.seg(a, 1.3, 1.6);
    if (ga > 0) {
      M.text(ctx, `${D.years[0]}년 ${D.kor0}건 (${D.rank0}위) → ${Math.round(D.growth)}배`, 540, 1240, { size: 44, weight: 900, color: YEL, align: 'center', alpha: ga, maxW: 980 });
    }
    M.FX.stamp(ctx, 'WIN', 860, 640, a - 0.5, { size: 86, color: YEL, rot: -0.14 });
    M.FX.burst(ctx, t, { t0: T.r1 + 0.1, x: 540, y: 600, n: 70, kind: 'confetti', seed: 80, speed: [900, 2000] });
    M.MASCOT.draw(ctx, 180, 1470, 1.0, 'proud', t);
    ctx.restore();
    M.FX.flash(ctx, a, { a: 0.6, dur: 0.22 });
  }

  // ------------------------------------------------------------ 지금은? (WIPO 2023)
  function epilogue(ctx, t) {
    const a = t - T.win;
    ctx.save();
    M.FX.cam(ctx, t, [{ t: T.win + 2.1, amp: 22, zoom: 0.05 }], { drift: 2 });
    A().bg(ctx, t);
    A().glitch(ctx, '그럼 지금은?', 540, 330, 92, M.seg(a, 0, 0.25), { color: '#fff' });
    M.text(ctx, '2023년 · GDP 1,000억 달러당 특허 출원', 540, 420, { size: 38, weight: 900, color: CYAN, align: 'center', alpha: M.seg(a, 0.2, 0.4), maxW: 1000 });
    const mx = Math.max(D.wipo.KOR, D.wipo.JPN);
    [['KOR', 'kr', '한국', CYAN], ['JPN', 'jp', '일본', RED]].forEach(([id, fl, nm, col], i) => {
      const y = 540 + i * 230, ra = M.seg(a, 0.4 + i * 0.25, 0.7 + i * 0.25);
      if (ra <= 0) return;
      ctx.save(); ctx.globalAlpha = ra;
      A().hudBox(ctx, 60, y, 960, 190, col);
      flagBall(ctx, fl, 140, y + 95, 46, col);
      M.text(ctx, nm, 210, y + 80, { size: 44, weight: 900, color: '#fff' });
      const p = M.ease.outCubic(M.seg(a, 0.6 + i * 0.25, 1.8 + i * 0.25));
      A().segBar(ctx, 210, y + 110, 560, 46, (D.wipo[id] / mx) * p, col, 28);
      M.FX.slot(ctx, D.wipo[id] * p, 990, y + 152, { size: 62, fam: 'pixel', weight: 700, color: col, align: 'right', suffix: '건', sufSize: 30 });
      ctx.restore();
    });
    const sa = M.seg(a, 2.0, 2.3);
    if (sa > 0) M.text(ctx, `일본의 ${(D.wipo.KOR / D.wipo.JPN).toFixed(1)}배 · 여전히 세계 1위`, 540, 1080, { size: 50, weight: 900, color: YEL, align: 'center', alpha: sa, maxW: 1000 });
    M.FX.stamp(ctx, 'STILL #1', 760, 1210, a - 2.1, { size: 74, color: YEL, rot: -0.1 });
    M.text(ctx, '자료: WIPO IP Facts and Figures 2024', 640, 1360, { size: 30, weight: 700, color: '#a99ce0', align: 'center', alpha: M.seg(a, 1.0, 1.3) });
    M.MASCOT.draw(ctx, 180, 1470, 1.0, a > 2.1 ? 'happy' : 'think', t);
    ctx.restore();
    M.FX.flash(ctx, a, { a: 0.4, dur: 0.16 });
  }

  function main(ctx, t) {
    if (t < T.r1) race(ctx, t);
    else if (t < T.win) winner(ctx, t);
    else if (t < T.end) epilogue(ctx, t);
    else {
      M.FX.askOutro(ctx, t, T.end, {
        style: 'arcade', bg: (c, tt) => A().bg(c, tt),
        recap: ['인구 대비 특허 출원 세계 1위', `${D.years[0]}년 ${D.kor0}건(${D.rank0}위) → ${D.years[D.years.length - 1]}년 ${M.fmt.comma(D.kor1)}건(1위)`, '2023년 GDP 대비로도 1위 (WIPO)'],
        question: '한국이 특허 1위인 비결은?', a: '대기업\nR&D', b: '교육열·\n근성', source: D.source, mascot: 'point',
      });
    }
    if (t >= T.r1 && t < T.r1 + 0.3) M.FX.glitch(ctx, t, 1 - M.seg(t, T.r1, T.r1 + 0.3));
    if (t >= T.end && t < T.end + 0.3) M.FX.glitch(ctx, t, 1 - M.seg(t, T.end, T.end + 0.3));
    A().scanlines(ctx);
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
