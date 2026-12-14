// d_passport.js — D안 웹툰 액션: "비자 없이 163개국" 한국 여권 파워
'use strict';
M.scenes.d_passport = (() => {
  const C = () => M.CMX;
  let D, hook, T, paths, landT, impacts, sfx;
  const W = 1080;
  const MAPX = 40, MAPY = 640;

  function init(d) {
    D = d;
    const X = M.CMX;
    hook = {
      style: 'comic', pre: d.hook.pre, big: d.hook.big, post: d.hook.post, bigSize: 230,
      accent: X.RED, bg: (c, t) => X.bg(c, t, { color: X.YEL }),
      burst: { kind: 'flag', flags: ['jp', 'us', 'fr', 'gb', 'cn', 'vn', 'it', 'de', 'br', 'au'], size: [54, 84], n: 22, speed: [900, 1800] },
    };
    // 구간 시각
    T = { A: 1.7, B: 5.3, C: 13.2 };
    T.D = T.C + 6.0; T.E = T.D + 12.6; T.F = T.E + 4.2; T.end = T.F + 3.6;
    T.vs = [T.D, T.D + 4.6, T.D + 7.0, T.D + 9.4];
    T.total = T.end + 6.6;
    // 지도 경로
    paths = {};
    Object.entries(d.shapes).forEach(([iso, rings]) => {
      const p = new Path2D();
      rings.forEach((r) => { p.moveTo(r[0], r[1]); for (let i = 2; i < r.length; i += 2) p.lineTo(r[i], r[i + 1]); p.closePath(); });
      paths[iso] = p;
    });
    // 나라별 도장 착지 시각: 처음엔 천천히 → 점점 빨라짐
    const n = d.total, t0 = T.B + 0.5, dur = 6.6;
    landT = (k) => t0 + dur * Math.pow(k / Math.max(1, n - 1), 1 / 1.7);
    // 이벤트 → 카메라·효과음
    impacts = [{ t: T.A + 0.05, amp: 30, zoom: 0.08 }];
    sfx = M.FX.hookSfx(hook).concat([{ t: T.A + 0.05, type: 'hit', gain: 0.9 }, { t: T.A + 0.75, type: 'swoosh', gain: 0.7 }]);
    const st = d.firsts.map((_, i) => T.A + 1.0 + i * 0.36);
    st.forEach((s) => { impacts.push({ t: s, amp: 12, zoom: 0.02, dur: 0.3 }); sfx.push({ t: s, type: 'stamp', gain: 0.85 }); });
    sfx.push({ t: T.B, type: 'whoosh', gain: 0.8 });
    let lastTick = -1;
    for (let k = 0; k < n; k++) {
      const s = landT(k);
      if (s - lastTick > 0.085) { sfx.push({ t: s, type: 'tick', gain: 0.55 }); lastTick = s; }
    }
    d.regions.forEach((r) => { const s = landT(r.last) + 0.05; sfx.push({ t: s, type: 'pop', gain: 0.9 }); impacts.push({ t: s, amp: 8, zoom: 0.015, dur: 0.25 }); });
    T.boom = landT(n - 1) + 0.25;
    sfx.push({ t: T.boom, type: 'hit', gain: 1.0 }, { t: T.boom + 0.1, type: 'applause', dur: 2.2, gain: 0.55 }, { t: T.boom + 0.45, type: 'stamp', gain: 0.9 });
    impacts.push({ t: T.boom, amp: 34, zoom: 0.08, dur: 0.6 }, { t: T.boom + 0.45, amp: 14, zoom: 0.03 });
    // 순위표: 6위→1위, 마지막에 한국
    T.rows = rankOrder().map((r, i) => ({ ...r, at: T.C + 0.4 + i * 0.45 + (r.iso === D.hero.iso ? 0.45 : 0) }));
    T.rows.forEach((r) => {
      const ko = r.iso === D.hero.iso;
      sfx.push({ t: r.at, type: ko ? 'hit' : 'whoosh', gain: ko ? 1 : 0.6 });
      impacts.push({ t: r.at, amp: ko ? 30 : 8, zoom: ko ? 0.07 : 0.01, dur: ko ? 0.55 : 0.25 });
      if (ko) sfx.push({ t: r.at + 0.4, type: 'stamp', gain: 0.9 }, { t: r.at + 0.2, type: 'applause', dur: 1.6, gain: 0.45 });
    });
    sfx.push({ t: T.C, type: 'swoosh', gain: 0.8 });
    // VS 라운드
    T.vs.forEach((s, i) => {
      sfx.push({ t: s, type: 'swoosh', gain: 0.7 }, { t: s + 0.35, type: 'punch', gain: 1.0 }, { t: s + 1.15, type: 'stamp', gain: 0.9 });
      impacts.push({ t: s + 0.35, amp: 26, zoom: 0.05 }, { t: s + 1.15, amp: 16, zoom: 0.03 });
      if (i === 0) D.usaOnly.forEach((_, j) => sfx.push({ t: s + 2.0 + j * 0.22, type: 'pop', gain: 0.7 }));
      if (i === 3) { sfx.push({ t: s + 1.9, type: 'slot', dur: 0.6, gain: 0.7 }, { t: s + 2.55, type: 'hit', gain: 0.9 }); impacts.push({ t: s + 2.55, amp: 24, zoom: 0.05 }); }
    });
    sfx.push({ t: T.E, type: 'swoosh', gain: 0.8 }, { t: T.E + 0.6, type: 'buzz', gain: 0.5 });
    sfx.push({ t: T.F, type: 'drop', gain: 1 }, { t: T.F + 0.25, type: 'stamp', gain: 0.9 }, { t: T.F + 0.3, type: 'applause', dur: 2.6, gain: 0.6 });
    impacts.push({ t: T.F, amp: 36, zoom: 0.1, dur: 0.7 }, { t: T.F + 0.25, amp: 16 });
    sfx.push({ t: T.end + 0.2, type: 'whoosh', gain: 0.7 });
    const flags = ['kr', ...d.firsts.map((f) => f.flag), ...d.top.map((t) => t.flag).filter(Boolean),
      ...d.vs.map((v) => v.flag), ...d.usaOnly.map((u) => u.flag), ...d.jpnDiff.map((u) => u.flag), ...d.need.map((u) => u.flag),
      ...(d.top.find((t) => t.flags) || { flags: [] }).flags, ...hook.burst.flags];
    return Promise.all([M.preloadFlags(d.flags.concat(flags), '1x1')]).then(() => ({
      duration: T.total, intro: 1.7, animEnd: T.end, cues: [], sfx, triumphant: true,
      intensityAt: (s) => (s < 1.7 ? 0 : s >= T.end ? 1 : 0.35 + 0.65 * Math.min(1, (s - 1.7) / (T.end - 1.7))),
    }));
  }
  function rankOrder() {
    const rows = D.top.map((r, i) => ({ ...r, pos: i }));
    const ko = rows.find((r) => r.iso === D.hero.iso);
    const rest = rows.filter((r) => r !== ko).reverse();
    return ko ? [...rest, ko] : rest;
  }

  // ------------------------------------------------------------ 그리기 도우미
  const seg = M.seg, E = M.ease;
  function sectionIn(t, t0) {          // 새 컷 등장: 살짝 큰 데서 쾅
    const k = E.outCubic(seg(t, t0, t0 + 0.28));
    return { s: 1 + 0.12 * (1 - k), a: seg(t, t0, t0 + 0.12) };
  }
  function scaleAt(ctx, cx, cy, s) { ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy); }
  function bigCount(ctx, v, y, o = {}) {
    M.FX.slot(ctx, v, W / 2, y, {
      size: o.size || 170, fam: 'title', grad: o.grad || ['#ffffff', '#fff3a0', '#ffd600'], stroke: { color: '#111', width: (o.size || 170) * 0.13 },
      suffix: o.suffix == null ? '개국' : o.suffix, sufSize: (o.size || 170) * 0.5, static: o.static,
    });
  }

  // ------------------------------------------------------------ A. 여권 + 첫 도장들
  function partA(ctx, t) {
    const X = C();
    X.bg(ctx, t, { color: X.YEL, cy: 860 });
    const age = t - T.A;
    const slam = E.outCubic(seg(age, 0, 0.2));
    const open = E.inOutCubic(seg(age, 0.55, 0.95));
    M.FX.speedLines(ctx, W / 2, 860, t, { n: 70, r0: 420, color: '#111', alpha: 0.5 * (1 - seg(age, 0.4, 1.2)) });
    X.caption(ctx, '대한민국 여권 하나로', W / 2, 380, { size: 52, align: 'center', rot: -0.02 });
    ctx.save();
    scaleAt(ctx, W / 2, 860, M.lerp(2.2, 1, slam) * M.FX.punch(age - 0.2, 0.05));
    ctx.rotate(M.lerp(-0.25, 0, slam) * (1 - open));
    if (open < 0.5) {
      // 표지 (짙은 남색 + 금박)
      const sx = 1 - open * 2;
      ctx.save(); ctx.translate(W / 2, 860); ctx.scale(Math.max(0.02, sx), 1);
      ctx.fillStyle = '#111'; ctx.beginPath(); ctx.roundRect(-250 + 14, -350 + 14, 500, 700, 26); ctx.fill();
      const g = ctx.createLinearGradient(0, -350, 0, 350); g.addColorStop(0, '#22336e'); g.addColorStop(1, '#15204a');
      ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-250, -350, 500, 700, 26); ctx.fill();
      ctx.lineWidth = 8; ctx.strokeStyle = '#111'; ctx.stroke();
      const gold = ['#fff2b0', '#e8b84a'];
      M.text(ctx, '대한민국', 0, -190, { size: 64, weight: 900, grad: gold, align: 'center' });
      M.text(ctx, 'REPUBLIC OF KOREA', 0, -130, { size: 30, weight: 800, grad: gold, align: 'center', ls: 3 });
      ctx.beginPath(); ctx.arc(0, 30, 92, 0, Math.PI * 2); ctx.lineWidth = 8; ctx.strokeStyle = '#e8b84a'; ctx.stroke();
      M.flag(ctx, 'kr', -62, -32, 124, 124, { shape: '1x1', circle: true, alpha: 0.95 });
      M.text(ctx, '여권', 0, 230, { size: 60, weight: 900, grad: gold, align: 'center' });
      M.text(ctx, 'PASSPORT', 0, 280, { size: 30, weight: 800, grad: gold, align: 'center', ls: 6 });
      ctx.restore();
    } else {
      // 펼친 면 + 도장
      const sx = (open - 0.5) * 2;
      ctx.save(); ctx.translate(W / 2, 860); ctx.scale(Math.max(0.02, sx), 1);
      ctx.fillStyle = '#111'; ctx.beginPath(); ctx.roundRect(-480 + 14, -340 + 14, 960, 680, 22); ctx.fill();
      ctx.fillStyle = '#f6f1df'; ctx.beginPath(); ctx.roundRect(-480, -340, 960, 680, 22); ctx.fill();
      ctx.lineWidth = 8; ctx.strokeStyle = '#111'; ctx.stroke();
      ctx.strokeStyle = 'rgba(30,60,120,0.12)'; ctx.lineWidth = 2;
      for (let y = -300; y < 330; y += 36) { ctx.beginPath(); ctx.moveTo(-460, y); ctx.lineTo(460, y); ctx.stroke(); }
      ctx.fillStyle = 'rgba(0,0,0,0.12)'; ctx.fillRect(-4, -340, 8, 680);
      ctx.restore();
      const cols = ['#d6202a', '#1e4fd6', '#0e8a4a', '#7b2cbf', '#d6202a', '#1e4fd6'];
      D.firsts.forEach((f, i) => {
        const at = T.A + 1.0 + i * 0.36;
        const a = t - at;
        if (a < 0) return;
        const cx = W / 2 + (i % 2 ? 230 : -230) + (i % 3 - 1) * 14, cy = 860 - 220 + Math.floor(i / 2) * 220;
        const k = E.outCubic(seg(a, 0, 0.13));
        ctx.save(); ctx.translate(cx, cy); ctx.rotate([-0.18, 0.12, 0.08, -0.1, -0.05, 0.16][i]); ctx.scale(M.lerp(2.6, 1, k), M.lerp(2.6, 1, k));
        ctx.globalAlpha *= seg(a, 0, 0.06) * 0.92;
        ctx.strokeStyle = cols[i]; ctx.lineWidth = 7;
        ctx.beginPath(); ctx.roundRect(-190, -82, 380, 164, 18); ctx.stroke();
        ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-176, -68, 352, 136, 12); ctx.stroke();
        M.flag(ctx, f.flag, -160, -48, 96, 96, { shape: '1x1', circle: true });
        M.text(ctx, f.name, 40, -8, { size: 50, weight: 900, color: cols[i], align: 'center', maxW: 200 });
        M.text(ctx, f.label, 40, 46, { size: 32, weight: 800, color: cols[i], align: 'center', maxW: 210 });
        ctx.restore();
      });
    }
    ctx.restore();
    const shown = D.firsts.filter((_, i) => t >= T.A + 1.0 + i * 0.36).length;
    if (shown > 0) {
      const pa = M.FX.punch(t - (T.A + 1.0 + (shown - 1) * 0.36), 0.16);
      ctx.save(); scaleAt(ctx, W / 2, 1330, pa);
      bigCount(ctx, shown, 1360, { size: 150, static: true });
      ctx.restore();
    }
  }

  // ------------------------------------------------------------ 지도
  function drawMap(ctx, t, mode) {
    ctx.save();
    ctx.translate(MAPX, MAPY);
    const now = mode === 'need' ? 1e9 : t;
    const X = C();
    D.countries.forEach((c) => {
      const p = paths[c.iso];
      let fill = '#e9e4d4';
      let pop = 0;
      if (c.st === 'self') fill = X.RED;
      else if (c.st === 'ok' && c.o >= 0) {
        const lt = landT(c.o);
        if (now >= lt) { fill = mode === 'need' ? '#9cc0ff' : ['#1e6bff', '#19c37d', '#ff8a00', '#a259ff', '#ff4fa3'][c.r] || '#1e6bff'; pop = 1 - seg(now, lt, lt + 0.3); }
      } else if (mode === 'need') fill = c.st === 'evisa' ? '#ffb02e' : X.RED;
      if (p) {
        ctx.fillStyle = pop > 0 ? M.mixHex(fill, '#ffffff', pop) : fill;
        ctx.fill(p);
      } else {
        ctx.beginPath(); ctx.arc(c.x, c.y, 6 + pop * 6, 0, Math.PI * 2);
        ctx.fillStyle = pop > 0 ? M.mixHex(fill, '#ffffff', pop) : fill; ctx.fill();
        ctx.lineWidth = 2; ctx.strokeStyle = '#111'; ctx.stroke();
      }
    });
    ctx.lineWidth = 1.6; ctx.strokeStyle = '#111'; ctx.lineJoin = 'round';
    Object.values(paths).forEach((p) => ctx.stroke(p));
    // 방금 열린 나라 위로 작은 국기가 튀어오름
    if (mode !== 'need') {
      D.countries.forEach((c) => {
        if (c.st !== 'ok' || c.o < 0 || c.o % 2) return;
        const a = t - landT(c.o);
        if (a < 0 || a > 0.7) return;
        const k = E.outBack(seg(a, 0, 0.2));
        const al = 1 - seg(a, 0.45, 0.7);
        const code = D.isoFlag[c.iso];
        if (!code) return;
        ctx.save(); ctx.globalAlpha *= al;
        ctx.translate(c.x, c.y - 30 * k - 40 * a); ctx.scale(k, k);
        ctx.beginPath(); ctx.arc(0, 0, 21, 0, Math.PI * 2); ctx.fillStyle = '#111'; ctx.fill();
        M.flag(ctx, code, -18, -18, 36, 36, { shape: '1x1', circle: true });
        ctx.restore();
      });
    }
    ctx.restore();
  }
  // ------------------------------------------------------------ B. 세계 지도에 도장 쾅쾅
  function partB(ctx, t) {
    const X = C();
    X.bg(ctx, t, { color: X.CYAN, cy: 420 });
    const si = sectionIn(t, T.B);
    ctx.save(); scaleAt(ctx, W / 2, 860, si.s);
    const nOpen = Math.max(0, Math.min(D.total, countOpen(t)));
    // 숫자
    const boomAge = t - T.boom;
    if (boomAge >= -0.1) {
      X.boom(ctx, W / 2, 420, 330 * E.outBack(seg(boomAge, 0, 0.25)), { fill: X.RED, rot: t * 0.5, spikes: 18 });
    }
    M.FX.speedLines(ctx, W / 2, 420, t, { n: 50, r0: 300, color: 'rgba(17,17,17,0.55)', alpha: boomAge > 0 ? 1 : 0.5 });
    if (boomAge >= 0) {
      M.FX.burst(ctx, t, { t0: T.boom, x: W / 2, y: 420, n: 70, kind: 'confetti', seed: 11, speed: [900, 1900] });
      M.FX.burst(ctx, t, { t0: T.boom, x: W / 2, y: 420, n: 22, kind: 'flag', flags: ['jp', 'us', 'fr', 'gb', 'de', 'it', 'au', 'ca', 'br', 'es'], seed: 12, size: [60, 90] });
    }
    ctx.save(); scaleAt(ctx, W / 2, 420, boomAge >= 0 ? M.FX.punch(boomAge, 0.22) : 1);
    bigCount(ctx, nOpen, 470, { size: 190 });
    ctx.restore();
    X.tag(ctx, '비자 없이 OK', W / 2, 270, { size: 38, align: 'center', bg: '#111' });
    // 지도 컷
    X.panel(ctx, 20, 600, 1040, 520, { rot: -0.008 }, (c) => drawMap(c, t, 'open'));
    // 대륙 칩
    D.regions.forEach((r, i) => {
      const at = landT(r.last);
      const a = t - at;
      const x = 120 + (i % 3) * 300 + (i >= 3 ? 150 : 0), y = 1215 + Math.floor(i / 3) * 110;
      const k = a >= 0 ? E.outBack(seg(a, 0, 0.25)) : 0;
      const live = countRegion(t, i);
      ctx.save(); ctx.translate(x + 120, y); ctx.scale(0.85 + 0.15 * k, 0.85 + 0.15 * k);
      ctx.globalAlpha *= live > 0 ? 1 : 0.35;
      ctx.fillStyle = '#111'; ctx.fillRect(-120 + 7, -42 + 7, 250, 84);
      ctx.fillStyle = a >= 0 ? ['#1e6bff', '#19c37d', '#ff8a00', '#a259ff', '#ff4fa3'][i] : '#fff';
      ctx.fillRect(-120, -42, 250, 84); ctx.lineWidth = 6; ctx.strokeStyle = '#111'; ctx.strokeRect(-120, -42, 250, 84);
      M.text(ctx, `${r.name} ${live}`, 5, 14, { size: 38, weight: 900, color: a >= 0 ? '#fff' : '#111', align: 'center', maxW: 230 });
      ctx.restore();
    });
    ctx.restore();
    // 163 달성 순간
    if (boomAge >= 0) {
      M.FX.stamp(ctx, `세계 ${D.hero.rank}위`, 830, 640, boomAge - 0.45, { size: 84, rot: 0.12, color: '#e8202a', bg: 'rgba(255,255,255,0.85)' });
      M.FX.shock(ctx, W / 2, 420, boomAge, { r1: 900 });
    }
  }
  const countOpen = (t) => {
    if (t < landT(0)) return 0;
    let lo = 0, hi = D.total - 1;
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (landT(mid) <= t) lo = mid; else hi = mid - 1; }
    return lo + 1;
  };
  const countRegion = (t, i) => D.countries.filter((c) => c.st === 'ok' && c.r === i && c.o >= 0 && landT(c.o) <= t).length;

  // ------------------------------------------------------------ C. 순위표
  function partC(ctx, t) {
    const X = C();
    X.bg(ctx, t, { color: X.PINK, cy: 300 });
    const si = sectionIn(t, T.C);
    ctx.save(); scaleAt(ctx, W / 2, 860, si.s);
    X.title(ctx, '여권 파워 세계 순위', W / 2, 330, { size: 86, grad: ['#ffffff', '#fff3a0'] });
    X.tag(ctx, `Passport Index ${D.asof}`, W / 2, 410, { size: 30, align: 'center', bg: '#111' });
    const top = D.top;
    const y0 = 470, rh = 128;
    T.rows.forEach((r) => {
      const a = t - r.at;
      if (a < 0) return;
      const ko = r.iso === D.hero.iso;
      const k = E.outCubic(seg(a, 0, ko ? 0.18 : 0.22));
      const y = y0 + r.pos * rh;
      ctx.save();
      ctx.translate((1 - k) * (ko ? 0 : 900), 0);
      if (ko) { scaleAt(ctx, W / 2, y + 60, M.lerp(2.0, 1, k) * M.FX.punch(a - 0.18, 0.06)); }
      X.panel(ctx, 60, y, 960, 118, { fill: ko ? X.YEL : '#fff', shadow: 10, lw: 7, rot: ko ? -0.012 : 0 });
      // 순위 원
      ctx.beginPath(); ctx.arc(130, y + 59, 44, 0, Math.PI * 2); ctx.fillStyle = r.rank === 1 ? '#ffc21a' : ko ? X.RED : '#111'; ctx.fill();
      M.text(ctx, `${r.rank}`, 130, y + 77, { fam: 'title', size: 54, color: '#fff', align: 'center' });
      if (r.flags) r.flags.forEach((f, j) => X.flagBadge(ctx, f, 232 + j * 40, y + 59, 30, { lw: 4 }));
      else X.flagBadge(ctx, r.flag, 240, y + 59, 40, { lw: 5 });
      M.text(ctx, r.name, r.flags ? 430 : 300, y + 76, { size: ko ? 56 : 50, weight: 900, color: '#111', maxW: 380 });
      const pv = r.score * (ko ? E.outCubic(seg(a, 0, 0.5)) : 1);
      M.FX.slot(ctx, pv, 990, y + 80, { size: 64, fam: 'title', color: ko ? X.RED : '#111', align: 'right', suffix: '개국', sufSize: 30, static: !ko });
      ctx.restore();
      if (ko) {
        M.FX.burst(ctx, t, { t0: r.at, x: W / 2, y: y + 60, n: 60, kind: 'confetti', seed: 21, speed: [800, 1700] });
        X.sfx(ctx, `싱가포르와 공동 ${r.rank}위!`, 400, 1350, 72, a - 0.6, { life: 3, rot: -0.06 });
        M.FX.stamp(ctx, `세계 ${r.rank}위`, 870, 1330, a - 0.4, { size: 70, rot: 0.12, color: '#e8202a', bg: 'rgba(255,255,255,0.92)' });
      }
    });
    ctx.restore();
  }

  // ------------------------------------------------------------ D. VS 라운드
  function partD(ctx, t) {
    const X = C();
    const i = T.vs.filter((s) => t >= s).length - 1;
    const s0 = T.vs[i], v = D.vs[i], a = t - s0;
    X.bg(ctx, t, { color: ['#5ec8ff', '#ff6b6b', '#9b8cff', '#ffd600'][i], cy: 700 });
    const si = sectionIn(t, s0);
    ctx.save(); scaleAt(ctx, W / 2, 860, si.s);
    X.tag(ctx, `VS ${v.name}`, W / 2, 300, { size: 50, align: 'center', bg: '#111' });
    // 양쪽 국기가 날아와 충돌
    const hit = E.outCubic(seg(a, 0, 0.35));
    const lx = M.lerp(-300, 270, hit), rx = M.lerp(W + 300, 810, hit);
    const rec = a > 0.35 ? M.FX.punch(a - 0.35, 0.08) : 1;
    X.flagBadge(ctx, D.hero.flag, lx, 640, 150 * rec);
    X.flagBadge(ctx, v.flag, rx, 640, 150 * rec);
    if (a > 0.3) {
      X.boom(ctx, W / 2, 640, 120 * E.outBack(seg(a, 0.3, 0.5)), { fill: X.RED, rot: t, spikes: 12 });
      M.text(ctx, 'VS', W / 2, 668, { fam: 'title', size: 84, color: '#fff', align: 'center', stroke: { color: '#111', width: 12 }, alpha: seg(a, 0.35, 0.45) });
      M.FX.burst(ctx, t, { t0: s0 + 0.35, x: W / 2, y: 640, n: 26, kind: 'star', seed: 30 + i, speed: [700, 1400], size: [30, 56], colors: ['#ffd600', '#fff', '#ff2e3a'] });
    }
    // 이름 + 점수
    M.text(ctx, D.hero.name, 270, 860, { size: 54, weight: 900, color: '#111', align: 'center' });
    M.text(ctx, v.name, 810, 860, { size: 54, weight: 900, color: '#111', align: 'center' });
    const cnt = (x) => x * E.outCubic(seg(a, 0.3, 1.0));
    M.FX.slot(ctx, cnt(D.hero.score), 270, 1000, { size: 120, fam: 'title', grad: ['#fff', '#ffd600'], stroke: { color: '#111', width: 14 } });
    M.FX.slot(ctx, cnt(v.score), 810, 1000, { size: 120, fam: 'title', color: '#fff', stroke: { color: '#111', width: 14 } });
    M.text(ctx, `${D.hero.rank}위`, 270, 1060, { size: 34, weight: 900, color: '#111', align: 'center', alpha: seg(a, 1.0, 1.2) });
    M.text(ctx, `${v.rank}위`, 810, 1060, { size: 34, weight: 900, color: '#111', align: 'center', alpha: seg(a, 1.0, 1.2) });
    // 결과 한 줄
    const diff = D.hero.score - v.score, ratio = D.hero.score / v.score;
    let res = diff <= 3 ? `딱 ${diff}개 차이!` : ratio >= 2 ? `${ratio.toFixed(1)}배!` : `+${diff}개국!`;
    if (i === 2) res = `같은 한반도, ${ratio.toFixed(1)}배`;
    if (a > 1.15) X.sfx(ctx, res, W / 2, 1190, i === 2 ? 92 : 120, a - 1.15, { life: 10, rot: -0.06 });
    if (i === 0 && a > 1.9) {               // 미국인은 비자 필요, 한국인은 OK
      X.caption(ctx, '미국인은 비자 필요 · 한국인은 OK', W / 2, 1320, { size: 42, align: 'center', fill: X.YEL });
      D.usaOnly.forEach((u, j) => {
        const ua = a - 2.0 - j * 0.22;
        if (ua < 0) return;
        const k = E.outBack(seg(ua, 0, 0.25));
        const x = W / 2 + (j - (D.usaOnly.length - 1) / 2) * 160;
        ctx.save(); ctx.translate(x, 1450); ctx.scale(k, k);
        X.flagBadge(ctx, u.flag, 0, 0, 56, { lw: 5 });
        M.text(ctx, u.name, 0, 98, { size: 32, weight: 900, color: '#111', align: 'center', maxW: 156 });
        ctx.restore();
      });
    }
    if (i === 3 && a > 1.9) {              // 일본과 1개 차이의 정체
      const ra = a - 1.9;
      X.bubble(ctx, '그 1개는?', 300, 1360, { size: 46, tx: 240, ty: 1250 });
      if (ra > 0.65) {
        const k = E.outBack(seg(ra, 0.65, 0.9));
        ctx.save(); ctx.translate(760, 1380); ctx.scale(k, k);
        X.flagBadge(ctx, D.jpnDiff[0] ? D.jpnDiff[0].flag : 'ru', -110, 0, 62);
        M.text(ctx, D.jpnDiff.map((j) => j.name).join('·') || '러시아', 40, 22, { size: 60, weight: 900, color: '#111' });
        ctx.restore();
      }
    }
    ctx.restore();
  }

  // ------------------------------------------------------------ E. 그래도 비자 필요한 곳
  function partE(ctx, t) {
    const X = C();
    X.bg(ctx, t, { color: '#ffb02e', cy: 400 });
    const si = sectionIn(t, T.E);
    ctx.save(); scaleAt(ctx, W / 2, 860, si.s);
    X.title(ctx, `그래도 비자 필요한 ${D.need.length}곳`, W / 2, 360, { size: 78 });
    X.panel(ctx, 20, 470, 1040, 520, { rot: 0.006 }, (c) => { c.translate(0, -170); drawMap(c, t, 'need'); });
    const ve = D.kinds.visa, ee = D.kinds.evisa;
    X.tag(ctx, `비자 필요 ${ve}`, 280, 1070, { size: 40, align: 'center', bg: X.RED });
    X.tag(ctx, `전자비자 ${ee}`, 800, 1070, { size: 40, align: 'center', bg: '#d98200' });
    const show = D.need.filter((n) => ['PRK', 'CUB', 'PAK', 'NGA', 'IRQ', 'AFG', 'GHA', 'TKM'].includes(n.iso));
    show.forEach((n, j) => {
      const a = t - T.E - 0.8 - j * 0.12;
      if (a < 0) return;
      const k = E.outBack(seg(a, 0, 0.25));
      const x = 150 + (j % 4) * 260, y = 1210 + Math.floor(j / 4) * 150;
      ctx.save(); ctx.translate(x, y); ctx.scale(k, k);
      X.flagBadge(ctx, n.flag, 0, 0, 44, { lw: 5 });
      M.text(ctx, n.name, 0, 80, { size: 30, weight: 900, color: '#111', align: 'center', maxW: 240 });
      ctx.restore();
    });
    ctx.restore();
  }

  // ------------------------------------------------------------ F. 마지막 한 방
  function partF(ctx, t) {
    const X = C();
    X.bg(ctx, t, { color: X.YEL, cy: 760, raySpeed: 0.5 });
    const a = t - T.F;
    M.FX.rain(ctx, t, { t0: T.F, t1: T.end + 3, kind: 'flag', flags: D.flags.slice(0, 160), rate: 22, seed: 5, size: [50, 86], fall: 900 });
    M.FX.speedLines(ctx, W / 2, 760, t, { n: 70, r0: 380, color: '#111', alpha: 0.6 });
    X.boom(ctx, W / 2, 760, 420 * E.outBack(seg(a, 0, 0.25)), { fill: X.RED, rot: t * 0.4, spikes: 20 });
    ctx.save(); scaleAt(ctx, W / 2, 760, M.lerp(2.4, 1, E.outCubic(seg(a, 0, 0.2))) * M.FX.punch(a - 0.2, 0.06));
    X.flagBadge(ctx, 'kr', W / 2, 520, 90);
    bigCount(ctx, D.total, 850, { size: 220, static: true });
    ctx.restore();
    M.FX.stamp(ctx, `세계 ${D.hero.rank}위`, W / 2, 1120, a - 0.25, { size: 110, rot: -0.08, color: '#e8202a', bg: 'rgba(255,255,255,0.92)' });
    X.caption(ctx, '여권 하나로 지구 한 바퀴', W / 2, 1330, { size: 50, align: 'center', rot: 0.02 });
    M.FX.burst(ctx, t, { t0: T.F, x: W / 2, y: 760, n: 90, kind: 'confetti', seed: 41, speed: [900, 2000] });
    M.FX.shock(ctx, W / 2, 760, a, { r1: 1000 });
  }

  // ------------------------------------------------------------ 엔딩
  function outro(ctx, t) {
    const X = C();
    const a = t - T.end;
    X.bg(ctx, t, { color: X.CYAN, cy: 860, raySpeed: 0.08 });
    M.FX.rain(ctx, t, { t0: T.end - 1.5, kind: 'flag', flags: D.flags.slice(0, 150), rate: 9, seed: 9, size: [44, 72], fall: 520 });
    const k = E.outBack(seg(a, 0.1, 0.5));
    ctx.save(); scaleAt(ctx, W / 2, 860, 0.8 + 0.2 * k);
    ctx.globalAlpha *= seg(a, 0.1, 0.3);
    X.panel(ctx, 70, 330, 940, 980, { rot: -0.01 }, (c) => {
      M.FX.speedLines(c, W / 2, 500, t, { n: 40, r0: 200, color: 'rgba(0,0,0,0.08)' });
    });
    X.flagBadge(ctx, 'kr', W / 2, 470, 80);
    X.title(ctx, `비자 없이 ${D.total}개국`, W / 2, 660, { size: 84, grad: ['#ffffff', '#ffd600'] });
    M.text(ctx, `🌏 세계 ${D.hero.rank}위 (공동)`, W / 2, 780, { size: 52, weight: 900, color: '#111', align: 'center', alpha: seg(a, 0.4, 0.7) });
    M.text(ctx, `무비자 ${D.kinds.free} · 도착비자 ${D.kinds.voa} · 전자허가 ${D.kinds.eta}`, W / 2, 860, { size: 36, weight: 800, color: '#333', align: 'center', alpha: seg(a, 0.55, 0.85), maxW: 860 });
    [D.vs[3], D.vs[0], D.vs[1], D.vs[2]].forEach((v, i) => {
      const ra = seg(a, 0.75 + i * 0.15, 1.05 + i * 0.15);
      const x = 150 + (i % 2) * 430, y = 960 + Math.floor(i / 2) * 120;
      ctx.save(); ctx.globalAlpha *= ra; ctx.translate(0, (1 - ra) * 30);
      X.flagBadge(ctx, v.flag, x + 40, y + 40, 40, { lw: 5 });
      M.text(ctx, `${v.name} ${v.score}`, x + 100, y + 56, { size: 44, weight: 900, color: '#111', maxW: 250 });
      M.text(ctx, `${v.rank}위`, x + 100, y + 96, { size: 26, weight: 800, color: '#666' });
      ctx.restore();
    });
    M.text(ctx, D.source, W / 2, 1260, { size: 24, weight: 700, color: '#666', align: 'center', maxW: 880, alpha: seg(a, 1.2, 1.5) });
    ctx.restore();
    const ca = seg(a, 1.5, 1.9);
    if (ca > 0) {
      const pulse = 1 + 0.04 * Math.sin(a * 6);
      ctx.save(); ctx.translate(W / 2, 1420); ctx.scale(pulse * ca, pulse * ca);
      ctx.fillStyle = '#111'; ctx.fillRect(-330 + 8, -56 + 8, 660, 112);
      ctx.fillStyle = '#ff0033'; ctx.fillRect(-330, -56, 660, 112); ctx.lineWidth = 7; ctx.strokeStyle = '#111'; ctx.strokeRect(-330, -56, 660, 112);
      M.text(ctx, D.cta, 0, 16, { size: 44, weight: 900, color: '#fff', align: 'center' });
      ctx.restore();
    }
  }

  function main(ctx, t) {
    ctx.save();
    M.FX.cam(ctx, t, impacts, { drift: 3 });
    if (t < T.B) partA(ctx, t);
    else if (t < T.C) partB(ctx, t);
    else if (t < T.D) partC(ctx, t);
    else if (t < T.E) partD(ctx, t);
    else if (t < T.F) partE(ctx, t);
    else if (t < T.end) partF(ctx, t);
    else outro(ctx, t);
    ctx.restore();
    // 컷 바뀔 때 번쩍
    [T.B, T.C, ...T.vs, T.E, T.F].forEach((s) => M.FX.flash(ctx, t - s, { a: 0.45, dur: 0.16 }));
    M.FX.flash(ctx, t - T.boom, { a: 0.7, dur: 0.25 });
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
