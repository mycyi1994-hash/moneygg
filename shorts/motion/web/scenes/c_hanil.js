// c_hanil.js — C안: 한일전 5라운드 (격투게임: HUD·체력바·ROUND/FIGHT·콤보·K.O.)
'use strict';
M.scenes.c_hanil = (() => {
  const A = () => M.ARC;
  const P1 = '#2de2ff', P2 = '#ff3355';             // 한국 / 일본 색
  let D, hook, T, R0;
  const RL = 7.4;                                    // 라운드 길이(초)
  const SIDES = [
    { id: 'KOR', flag: 'kr', name: '대한민국', en: 'KOREA', col: P1, cx: 285 },
    { id: 'JPN', flag: 'jp', name: '일본', en: 'JAPAN', col: P2, cx: 795 },
  ];

  function init(d) {
    D = d;
    T = { vs: M.FX.HOOK.in, r0: M.FX.HOOK.in + 2.6 };
    R0 = D.rounds.map((_, i) => T.r0 + i * RL);
    T.fin = R0[R0.length - 1] + RL;
    T.total = T.fin + 8.2;
    hook = {
      style: 'arcade', pre: d.hook.pre, big: d.hook.big, post: d.hook.post, bigSize: 230,
      accent: A().MAG, bg: (c, t) => { A().bg(c, t); },
      burst: { kind: 'spark', colors: [P1, P2, '#ffd400', '#ffffff'], n: 60 },
    };
    const sfx = M.FX.hookSfx(hook).concat([
      { t: T.vs + 0.05, type: 'whoosh', gain: 0.8 }, { t: T.vs + 0.2, type: 'whoosh', gain: 0.8 },
      { t: T.vs + 0.75, type: 'boom', gain: 1.0 }, { t: T.vs + 1.7, type: 'powerup', gain: 0.7 },
    ]);
    D.rounds.forEach((r, i) => {
      const s = R0[i];
      sfx.push({ t: s + 0.05, type: 'bell3', gain: 0.8 });
      sfx.push({ t: s + 0.95, type: 'hit', gain: 0.9 });
      sfx.push({ t: s + 1.15, type: 'slot', gain: 0.55, dur: 1.9 });
      [3.45, 3.58, 3.71].forEach((k) => sfx.push({ t: s + k, type: 'punch', gain: 0.95 }));
      sfx.push({ t: s + 3.9, type: r.ko ? 'ko' : 'stamp', gain: 1.0 });
      sfx.push({ t: s + 5.0, type: 'coin', gain: 0.7 });
      if (i < D.rounds.length - 1) sfx.push({ t: s + RL - 0.32, type: 'glitch', gain: 0.6 });
    });
    sfx.push({ t: T.fin + 0.15, type: 'levelup', gain: 0.9 }, { t: T.fin + 0.5, type: 'applause', gain: 0.9, dur: 3.2 },
      { t: T.fin + 0.9, type: 'kaching', gain: 0.6 });
    return M.preloadFlags(['kr', 'jp'], '1x1').then(() => M.preloadFlags(['kr', 'jp'], '4x3')).then(() => ({
      duration: T.total, intro: M.FX.HOOK.in, animEnd: T.fin, cues: [], sfx, triumphant: D.final.KOR > D.final.JPN,
      intensityAt: (s) => (s < T.r0 ? 0.25 : s >= T.fin ? 1 : 0.4 + 0.6 * ((s - T.r0) / (T.fin - T.r0))),
    }));
  }

  // ------------------------------------------------------------ 공용 그리기
  function flagCircle(ctx, code, x, y, r, col, o = {}) {
    ctx.save();
    ctx.shadowColor = col; ctx.shadowBlur = o.glow == null ? 40 : o.glow;
    ctx.beginPath(); ctx.arc(x, y, r + 10, 0, Math.PI * 2); ctx.fillStyle = M.rgba(col, 0.9); ctx.fill();
    ctx.restore();
    M.flag(ctx, code, x - r, y - r, r * 2, r * 2, { shape: '1x1', circle: true, alpha: o.alpha });
    ctx.save(); ctx.beginPath(); ctx.arc(x, y, r + 5, 0, Math.PI * 2); ctx.lineWidth = 6; ctx.strokeStyle = '#fff'; ctx.stroke(); ctx.restore();
  }
  function scoreAt(t) {
    const s = { KOR: 0, JPN: 0 };
    D.rounds.forEach((r, i) => { if (t >= R0[i] + 5.0) s[r.winner] += 1; });
    return s;
  }
  function fmtVal(r) {
    if (r.key === 'gdp') return { pre: '', dec: 2, suf: '조', unit: '달러 · GDP' };
    if (r.key === 'pc') return { pre: '$', dec: 0, suf: '', unit: '1인당 GDP' };
    if (r.key === 'life') return { pre: '', dec: 1, suf: '세', unit: '기대수명' };
    if (r.key === 'height') return { pre: '', dec: 1, suf: 'cm', unit: '1996년생 남성 평균' };
    return { pre: '', dec: 0, suf: '원', unit: '최저시급' };
  }
  const roundTo = (v, d) => Math.round(v * Math.pow(10, d)) / Math.pow(10, d);

  // 상단 HUD: 체력바 · 이름 · 라운드 별 · 타이머
  function hud(ctx, t, hp, round, timer) {
    const sc = scoreAt(t);
    // 체력바
    [[0, 40, 470], [1, 610, 1040]].forEach(([k, x0, x1]) => {
      const w = x1 - x0, h = 54, y = 96, side = SIDES[k];
      ctx.save();
      ctx.fillStyle = 'rgba(8,6,24,0.9)'; ctx.fillRect(x0 - 6, y - 6, w + 12, h + 12);
      ctx.strokeStyle = '#fff'; ctx.lineWidth = 4; ctx.strokeRect(x0 - 6, y - 6, w + 12, h + 12);
      ctx.fillStyle = '#5a0012'; ctx.fillRect(x0, y, w, h);
      const f = M.clamp(hp[k]);
      const fw = w * f;
      const g = ctx.createLinearGradient(0, y, 0, y + h);
      g.addColorStop(0, f > 0.3 ? '#fff36b' : '#ff8a8a'); g.addColorStop(1, f > 0.3 ? '#ffb400' : '#ff2244');
      ctx.fillStyle = g;
      if (k === 0) ctx.fillRect(x1 - fw, y, fw, h); else ctx.fillRect(x0, y, fw, h);
      ctx.fillStyle = 'rgba(255,255,255,0.35)';
      if (k === 0) ctx.fillRect(x1 - fw, y + 6, fw, 10); else ctx.fillRect(x0, y + 6, fw, 10);
      ctx.restore();
      // 국기 + 이름
      const fx = k === 0 ? x0 + 2 : x1 - 62;
      M.flag(ctx, side.flag, fx, 176, 60, 45, { r: 6 });
      A().px(ctx, side.en, k === 0 ? fx + 76 : fx - 14, 214, { size: 34, color: side.col, align: k === 0 ? 'left' : 'right' });
      // 라운드 승리 별
      const wins = sc[side.id];
      for (let j = 0; j < 3; j++) {
        const sx = k === 0 ? 470 - j * 44 - 20 : 610 + j * 44 + 20;
        M.FX.starPath(ctx, sx, 208, 17, 8, 5);
        ctx.fillStyle = j < wins ? '#ffd400' : 'rgba(255,255,255,0.15)'; ctx.fill();
        ctx.lineWidth = 2; ctx.strokeStyle = j < wins ? '#fff' : 'rgba(255,255,255,0.3)'; ctx.stroke();
      }
    });
    // 가운데 타이머
    ctx.save();
    ctx.fillStyle = 'rgba(8,6,24,0.95)'; ctx.fillRect(482, 70, 116, 120);
    ctx.strokeStyle = '#ffd400'; ctx.lineWidth = 4; ctx.strokeRect(482, 70, 116, 120);
    ctx.restore();
    A().px(ctx, round ? `R${round}` : 'VS', 540, 108, { size: 28, color: '#ffd400', align: 'center' });
    A().px(ctx, String(Math.max(0, Math.floor(timer))).padStart(2, '0'), 540, 176, { size: 62, color: '#fff', align: 'center', tab: true });
    // 점수
    const s = `${sc.KOR} : ${sc.JPN}`;
    A().px(ctx, s, 540, 250, { size: 40, color: '#fff', align: 'center', shadow: { color: A().MAG, blur: 18, y: 0 } });
  }

  // ------------------------------------------------------------ VS 화면
  function vsScreen(ctx, t) {
    const a = t - T.vs;
    const impacts = [{ t: T.vs + 0.75, amp: 30, zoom: 0.08, dur: 0.6 }];
    ctx.save();
    M.FX.cam(ctx, t, impacts);
    A().bg(ctx, t);
    M.FX.rays(ctx, 540, 860, t, { n: 18, color: 'rgba(255,43,214,0.10)', speed: 0.5 });
    if (a > 0.7) M.FX.speedLines(ctx, 540, 860, t, { n: 70, r0: 330, color: '#fff', alpha: 0.18 });
    // 국기 슬라이드
    const l = M.ease.outBack(M.seg(a, 0.0, 0.45)), r = M.ease.outBack(M.seg(a, 0.15, 0.6));
    const bob = (k) => Math.sin(t * 4 + k) * 8;
    flagCircle(ctx, 'kr', M.lerp(-260, 280, l), 860 + bob(0), 170, P1);
    flagCircle(ctx, 'jp', M.lerp(1340, 800, r), 860 + bob(2), 170, P2);
    A().glitch(ctx, 'KOREA', M.lerp(-260, 280, l), 1120, 62, l, { color: '#fff' });
    A().glitch(ctx, 'JAPAN', M.lerp(1340, 800, r), 1120, 62, r, { color: '#fff' });
    A().px(ctx, '대한민국', M.lerp(-260, 280, l), 1185, { size: 40, color: P1, align: 'center' });
    A().px(ctx, '일본', M.lerp(1340, 800, r), 1185, { size: 40, color: P2, align: 'center' });
    // VS 쾅
    const va = a - 0.75;
    if (va >= 0) {
      const k = M.ease.outCubic(M.seg(va, 0, 0.16));
      const sc = M.lerp(3, 1, k) * M.FX.punch(va - 0.16, 0.08, 22, 6);
      ctx.save(); ctx.translate(540, 880); ctx.scale(sc, sc); ctx.rotate(-0.08);
      M.text(ctx, 'VS', -8, 70, { fam: 'title', size: 230, color: P2, align: 'center', alpha: 0.8 });
      M.text(ctx, 'VS', 8, 70, { fam: 'title', size: 230, color: P1, align: 'center', alpha: 0.8 });
      M.text(ctx, 'VS', 0, 70, { fam: 'title', size: 230, grad: ['#ffffff', '#ffd400'], align: 'center', shadow: { color: A().MAG, blur: 40, y: 0 } });
      ctx.restore();
      M.FX.shock(ctx, 540, 860, va, { color: '#fff', r1: 700 });
      M.FX.burst(ctx, t, { t0: T.vs + 0.77, x: 540, y: 860, n: 50, kind: 'spark', seed: 21, colors: [P1, P2, '#ffd400'], speed: [900, 1800], life: [0.6, 1.1], g: 0 });
    }
    M.FX.kinetic(ctx, [['데이터로', '#fff'], ['붙는', '#fff'], [`${D.rounds.length}판`, '#ffd400'], ['승부', '#fff']], 540, 470, t, T.vs + 1.05, { size: 64, fam: 'pixel', weight: 700 });
    A().px(ctx, '한 판 이길 때마다 별 하나 ★', 540, 560, { size: 34, color: '#d8d0ff', align: 'center', alpha: M.seg(a, 1.5, 1.8) });
    ctx.restore();
    M.FX.flash(ctx, va, { a: 0.7, dur: 0.2 });
    hud(ctx, t, [M.seg(a, 1.0, 1.8), M.seg(a, 1.0, 1.8)], 0, 99);
  }

  // ------------------------------------------------------------ 라운드
  function roundScene(ctx, t, i) {
    const r = D.rounds[i], a = t - R0[i];
    const win = r.winner === 'KOR' ? 0 : 1, lose = 1 - win;
    const impacts = [{ t: R0[i] + 0.95, amp: 16, zoom: 0.05 },
      { t: R0[i] + 3.45, amp: 22, zoom: 0.06, dur: 0.35 }, { t: R0[i] + 3.58, amp: 22, zoom: 0.06, dur: 0.35 },
      { t: R0[i] + 3.71, amp: 34, zoom: 0.09, dur: 0.6 }];
    ctx.save();
    M.FX.cam(ctx, t, impacts, { drift: 3 });
    A().bg(ctx, t);
    M.FX.rays(ctx, 540, 760, t, { n: 16, color: M.rgba(SIDES[win].col, a > 3.8 ? 0.12 : 0.05), speed: 0.35 });
    // 라운드 주제
    M.FX.kinetic(ctx, [[`ROUND ${i + 1}`, '#ffd400'], ['·', '#fff'], [r.title, '#fff']], 540, 352, t, R0[i] + 1.0, { size: 52, fam: 'pixel', weight: 700, step: 0.08 });
    A().px(ctx, r.sub, 540, 410, { size: 28, color: '#b9b0ff', align: 'center', alpha: M.seg(a, 1.2, 1.5) });

    // 파이터 카드
    const prog = M.ease.outCubic(M.seg(a, 1.15, 3.1));
    SIDES.forEach((s, k) => {
      const val = (k === 0 ? r.kor : r.jpn);
      const isWin = k === win, after = a >= 3.8;
      // 돌진 (3.25~3.75초) — 가운데로 붙었다 떨어짐
      const dash = Math.sin(Math.PI * M.seg(a, 3.25, 3.85)) * 70 * (k === 0 ? 1 : -1);
      const knock = after && !isWin ? (r.ko ? 1 : 0.5) * M.ease.outCubic(M.seg(a, 3.8, 4.2)) : 0;
      const x0 = (k === 0 ? 46 : 554) + dash + knock * (k === 0 ? -40 : 40);
      ctx.save();
      if (knock) { ctx.translate(x0 + 240, 800); ctx.rotate((k === 0 ? -1 : 1) * 0.06 * knock); ctx.translate(-(x0 + 240), -800); }
      const boxCol = after ? (isWin ? '#ffd400' : 'rgba(255,255,255,0.35)') : s.col;
      A().hudBox(ctx, x0, 460, 480, 690, boxCol, 1);
      if (after && isWin) {
        ctx.save(); ctx.globalCompositeOperation = 'lighter';
        const g = ctx.createRadialGradient(x0 + 240, 640, 10, x0 + 240, 640, 360);
        g.addColorStop(0, M.rgba('#ffd400', 0.28 * M.seg(a, 3.8, 4.2))); g.addColorStop(1, 'rgba(255,212,0,0)');
        ctx.fillStyle = g; ctx.fillRect(x0, 460, 480, 690); ctx.restore();
      }
      flagCircle(ctx, s.flag, x0 + 240, 640, 118, s.col, { glow: after && isWin ? 70 : 30 });
      A().px(ctx, s.name, x0 + 240, 840, { size: 50, color: '#fff', align: 'center' });
      // 숫자 (슬롯)
      const f = fmtVal(r);
      M.FX.slot(ctx, roundTo(val, f.dec) * prog, x0 + 240, 975, {
        size: r.key === 'gdp' || r.key === 'wage' ? 82 : 88, fam: 'pixel', weight: 700, dec: f.dec, prefix: f.pre, suffix: f.suf, sufSize: 50,
        color: after ? (isWin ? '#ffd400' : '#8f87b8') : '#ffffff', static: a > 3.2,
      });
      A().px(ctx, f.unit, x0 + 240, 1040, { size: 30, color: '#b9b0ff', align: 'center' });
      if (r.key === 'wage' && k === 1) A().px(ctx, `(${M.fmt.comma(r.extra.yen)}엔)`, x0 + 240, 1096, { size: 32, color: '#ffb3c0', align: 'center', alpha: M.seg(a, 2.6, 3.0) });
      if (r.key === 'pc') A().px(ctx, `1970년 $${M.fmt.comma(k === 0 ? r.extra.kor0 : r.extra.jpn0)}`, x0 + 240, 1096, { size: 30, color: '#cfc8ff', align: 'center', alpha: M.seg(a, 2.6, 3.0) });
      // 패배 표시
      if (after && !isWin) {
        ctx.save(); ctx.globalAlpha = 0.35 * M.seg(a, 3.8, 4.1); ctx.fillStyle = '#000'; ctx.fillRect(x0, 460, 480, 690); ctx.restore();
      }
      ctx.restore();
    });
    // 가운데 VS 번개
    if (a < 3.3) {
      M.text(ctx, '⚡', 540, 650, { size: 70, align: 'center', base: 'middle', alpha: 0.6 + 0.4 * Math.abs(Math.sin(t * 9)) });
    }
    // 충돌 스파크 + 콤보
    if (a >= 3.4 && a < 4.6) {
      [3.45, 3.58, 3.71].forEach((k, j) => {
        M.FX.burst(ctx, t, { t0: R0[i] + k, x: 540, y: 700 + j * 30, n: 26, kind: 'spark', seed: 40 + i * 7 + j, colors: ['#fff', '#ffd400', SIDES[win].col], speed: [700, 1500], life: [0.3, 0.6], g: 0, size: [30, 70] });
        M.FX.shock(ctx, 540, 700 + j * 30, t - R0[i] - k, { color: '#fff', r1: 300 + j * 120, dur: 0.35 });
      });
      M.FX.speedLines(ctx, 540, 720, t, { n: 60, r0: 220, color: '#fff', alpha: 0.25 * (1 - M.seg(a, 3.9, 4.6)) });
      const combo = a < 3.58 ? 1 : a < 3.71 ? 2 : 3;
      const ca = M.seg(a, 3.45, 3.55) * (1 - M.seg(a, 4.3, 4.6));
      ctx.save(); ctx.globalAlpha = ca;
      ctx.translate(SIDES[win].cx, 548); ctx.rotate(win ? 0.07 : -0.07);
      const cp = M.FX.punch(a - [3.45, 3.58, 3.71][combo - 1], 0.3, 30, 9);
      ctx.scale(cp, cp);
      M.text(ctx, `${combo} HIT COMBO!`, 0, 0, { fam: 'title', size: 62, grad: ['#ffffff', '#ffd400'], align: 'center', stroke: { color: '#1a0830', width: 10 }, shadow: { color: '#ff2bd6', blur: 24, y: 0 } });
      ctx.restore();
    }
    // K.O. / WIN
    const ka = a - 3.9;
    if (ka >= 0 && ka < 2.6) {
      const k = M.ease.outCubic(M.seg(ka, 0, 0.14));
      const sc = M.lerp(2.6, 1, k) * M.FX.punch(ka - 0.14, 0.07, 26, 7);
      const fade = 1 - M.seg(ka, 2.2, 2.6);
      ctx.save(); ctx.globalAlpha = fade; ctx.translate(540, 760); ctx.scale(sc, sc); ctx.rotate(-0.06);
      const word = r.ko ? 'K.O.!' : 'WIN';
      M.text(ctx, word, -10, 70, { fam: 'title', size: r.ko ? 250 : 210, color: 'rgba(255,40,90,0.8)', align: 'center' });
      M.text(ctx, word, 10, 70, { fam: 'title', size: r.ko ? 250 : 210, color: 'rgba(40,220,255,0.8)', align: 'center' });
      M.text(ctx, word, 0, 70, { fam: 'title', size: r.ko ? 250 : 210, grad: ['#ffffff', '#ffd400', '#ff8a00'], align: 'center', stroke: { color: '#1a0830', width: 16 }, shadow: { color: '#ff2bd6', blur: 50, y: 0 } });
      ctx.restore();
      M.FX.stamp(ctx, r.ko ? 'K.O. 승' : '판정승', SIDES[win].cx, 580, ka - 0.35, { size: 64, color: '#ffd400', rot: win ? 0.12 : -0.12, alpha: 1 - M.seg(ka, 2.2, 2.6) * 0 });
      if (r.ko) M.FX.burst(ctx, t, { t0: R0[i] + 3.92, x: 540, y: 760, n: 70, kind: 'star', seed: 60 + i, colors: ['#ffd400', '#2de2ff', '#ff2bd6', '#fff'], speed: [800, 1700], life: [0.9, 1.5], ink: '#1a0830' });
    }
    // 파워 게이지 (줄다리기)
    {
      const ga = M.seg(a, 1.0, 1.4);
      if (ga > 0) {
        const kv = r.kor, jv = r.jpn;
        const share = kv / (kv + jv);
        const live = M.lerp(0.5, share, prog);
        const push = a >= 3.45 ? (win === 0 ? 1 : -1) * 0.06 * Math.sin(Math.PI * M.seg(a, 3.45, 4.2)) : 0;
        const sx = 90 + 900 * M.clamp(live + push, 0.04, 0.96);
        ctx.save(); ctx.globalAlpha = ga;
        ctx.fillStyle = 'rgba(8,6,24,0.85)'; ctx.fillRect(80, 1418, 920, 64);
        ctx.fillStyle = P1; ctx.shadowColor = P1; ctx.shadowBlur = 16; ctx.fillRect(90, 1428, sx - 90, 44);
        ctx.fillStyle = P2; ctx.shadowColor = P2; ctx.fillRect(sx, 1428, 990 - sx, 44);
        ctx.shadowBlur = 0; ctx.fillStyle = '#fff'; ctx.fillRect(sx - 4, 1414, 8, 72);
        ctx.restore();
        A().px(ctx, 'POWER', 540, 1404, { size: 26, color: '#ffd400', align: 'center', alpha: ga });
        A().px(ctx, `${Math.round(share * 100)}%`, 110, 1462, { size: 30, color: '#04121a', alpha: ga * M.seg(a, 3.0, 3.3) });
        A().px(ctx, `${100 - Math.round(share * 100)}%`, 970, 1462, { size: 30, color: '#2a0008', align: 'right', alpha: ga * M.seg(a, 3.0, 3.3) });
      }
    }
    // 결과 설명 (아래)
    if (a >= 4.4) {
      const winSide = SIDES[win];
      ctx.save();
      const ba = M.ease.outBack(M.seg(a, 4.4, 4.75));
      ctx.translate(540, 1270); ctx.scale(ba, ba);
      A().hudBox(ctx, -480, -66, 960, 132, winSide.col, 1);
      ctx.restore();
      M.FX.kinetic(ctx, [[`${winSide.name} 승!`, winSide.col]], 540, 1252, t, R0[i] + 4.5, { size: 50, fam: 'pixel', weight: 700 });
      A().px(ctx, r.note, 540, 1312, { size: 34, color: '#fff', align: 'center', alpha: M.seg(a, 4.8, 5.1), maxW: 900 });
    }
    // ROUND N → FIGHT! 오프닝
    if (a < 1.5) {
      const oa = 1 - M.seg(a, 1.25, 1.5);
      ctx.save(); ctx.globalAlpha = oa * 0.72; ctx.fillStyle = '#05030f'; ctx.fillRect(-60, -60, M.W + 120, M.H + 120); ctx.restore();
      if (a < 0.95) {
        const k = M.ease.outBack(M.seg(a, 0, 0.3));
        ctx.save(); ctx.translate(540, 820); ctx.scale(k, k);
        A().glitch(ctx, `ROUND ${i + 1}`, 0, 0, 140, 1, { color: '#ffffff' });
        ctx.restore();
        A().px(ctx, r.title, 540, 940, { size: 64, color: '#ffd400', align: 'center', alpha: M.seg(a, 0.2, 0.4) });
        if (i === D.rounds.length - 1) A().px(ctx, 'FINAL ROUND', 540, 680, { size: 48, color: A().MAG, align: 'center', alpha: Math.abs(Math.sin(t * 10)) });
      } else {
        const k = M.ease.outCubic(M.seg(a, 0.95, 1.1));
        const sc = M.lerp(2.4, 1, k);
        ctx.save(); ctx.globalAlpha = oa; ctx.translate(540, 840); ctx.scale(sc, sc); ctx.rotate(-0.05);
        M.text(ctx, 'FIGHT!', 0, 60, { fam: 'title', size: 200, grad: ['#fff36b', '#ff8a00', '#ff2244'], align: 'center', stroke: { color: '#1a0830', width: 14 }, shadow: { color: '#ff2244', blur: 50, y: 0 } });
        ctx.restore();
      }
    }
    ctx.restore();
    M.FX.flash(ctx, a - 0.95, { a: 0.55, dur: 0.18 });
    M.FX.flash(ctx, a - 3.71, { a: 0.5, dur: 0.2 });
    // HUD (체력)
    const drain = M.ease.inOutCubic(M.seg(a, 3.8, 4.5));
    const hp = [1, 1];
    hp[lose] = 1 - drain * (r.ko ? 1 : 0.55);
    hp[win] = 1 - 0.12 * M.seg(a, 3.45, 3.75);
    const rin = M.seg(a, 0, 0.6);
    hud(ctx, t, [hp[0] * rin + (1 - rin), hp[1] * rin + (1 - rin)], i + 1, 99 - Math.max(0, a - 1.0) * 9);
    // 라운드 끝 글리치 전환
    if (i < D.rounds.length - 1 && a > RL - 0.32) M.FX.glitch(ctx, t, M.seg(a, RL - 0.32, RL) * 1.2);
  }

  // ------------------------------------------------------------ 최종 결과
  function finale(ctx, t) {
    const a = t - T.fin;
    const kor = D.final.KOR, jpn = D.final.JPN, korWin = kor > jpn;
    ctx.save();
    M.FX.cam(ctx, t, [{ t: T.fin + 0.15, amp: 26, zoom: 0.07, dur: 0.6 }], { drift: 2 });
    A().bg(ctx, t);
    M.FX.rays(ctx, 540, 620, t, { n: 22, color: 'rgba(255,212,0,0.10)', speed: 0.4 });
    A().checker(ctx, 120, 0.9);
    M.FX.rain(ctx, t, { t0: T.fin + 0.3, t1: T.total, kind: 'confetti', rate: 34, seed: 77, fall: 700, size: [26, 44] });
    M.FX.rain(ctx, t, { t0: T.fin + 0.4, t1: T.total, kind: 'flag', flags: [korWin ? 'kr' : 'jp'], rate: 2.5, seed: 78, fall: 600, size: [46, 66] });
    A().glitch(ctx, 'FINAL RESULT', 540, 330, 92, M.seg(a, 0, 0.3), { color: '#fff' });
    // 국기 + 점수
    const pop = M.ease.outBack(M.seg(a, 0.1, 0.5));
    flagCircle(ctx, 'kr', 230, 560, 105 * pop, P1, { glow: korWin ? 70 : 20 });
    flagCircle(ctx, 'jp', 850, 560, 105 * pop, P2, { glow: korWin ? 20 : 70 });
    ctx.save(); ctx.translate(540, 600); const ss = M.lerp(2.4, 1, M.ease.outCubic(M.seg(a, 0.15, 0.35))); ctx.scale(ss, ss);
    M.text(ctx, `${kor} : ${jpn}`, 0, 0, { fam: 'title', size: 160, grad: ['#ffffff', '#ffd400'], align: 'center', alpha: M.seg(a, 0.15, 0.25), shadow: { color: A().MAG, blur: 40, y: 0 } });
    ctx.restore();
    const wName = korWin ? '대한민국' : '일본';
    M.FX.kinetic(ctx, [['WINNER', '#ffd400'], [wName, '#ffffff'], ['!', '#ffffff']], 540, 790, t, T.fin + 0.6, { size: 74, fam: 'title' });
    // 라운드 목록
    D.rounds.forEach((r, i) => {
      const y = 880 + i * 82, ra = M.seg(a, 1.0 + i * 0.12, 1.25 + i * 0.12);
      if (ra <= 0) return;
      ctx.save(); ctx.globalAlpha = ra; ctx.translate((1 - M.ease.outCubic(ra)) * 60, 0);
      ctx.fillStyle = 'rgba(8,6,24,0.8)'; ctx.fillRect(70, y, 860, 68);
      ctx.strokeStyle = r.winner === 'KOR' ? P1 : P2; ctx.lineWidth = 3; ctx.strokeRect(70, y, 860, 68);
      A().px(ctx, `R${i + 1}`, 96, y + 46, { size: 30, color: '#ffd400' });
      A().px(ctx, r.title, 170, y + 46, { size: 34, color: '#fff' });
      M.flag(ctx, r.winner === 'KOR' ? 'kr' : 'jp', 690, y + 14, 54, 40, { r: 5 });
      A().px(ctx, `${r.winner === 'KOR' ? '한국' : '일본'} 승`, 905, y + 46, { size: 32, color: r.winner === 'KOR' ? P1 : P2, align: 'right' });
      ctx.restore();
    });
    A().px(ctx, `자료: ${D.sources}`, 540, 1320, { size: 22, weight: 400, color: '#a9a2d8', align: 'center', alpha: M.seg(a, 2.0, 2.4), maxW: 960 });
    // CTA
    const ca = M.seg(a, 2.6, 3.0);
    if (ca > 0) {
      ctx.save(); ctx.globalAlpha = ca; const pz = 1 + 0.04 * Math.sin(a * 6);
      ctx.translate(540, 1410); ctx.scale(pz, pz);
      ctx.fillStyle = A().MAG; ctx.shadowColor = A().MAG; ctx.shadowBlur = 30; ctx.fillRect(-330, -50, 660, 100);
      ctx.restore();
      A().px(ctx, D.cta, 540, 1426, { size: 40, color: '#fff', align: 'center', alpha: ca });
    }
    ctx.restore();
    // 축하 효과
    M.FX.burst(ctx, t, { t0: T.fin + 0.18, x: 540, y: 600, n: 80, kind: 'star', seed: 79, colors: ['#ffd400', '#2de2ff', '#ff2bd6', '#fff'], speed: [900, 1900], life: [1.0, 1.8], ink: '#1a0830' });
    M.FX.flash(ctx, a - 0.15, { a: 0.6, dur: 0.25 });
  }

  function main(ctx, t) {
    if (t < T.r0) vsScreen(ctx, t);
    else if (t < T.fin) {
      const i = Math.min(D.rounds.length - 1, Math.floor((t - T.r0) / RL));
      roundScene(ctx, t, i);
    } else finale(ctx, t);
    A().scanlines(ctx);
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
