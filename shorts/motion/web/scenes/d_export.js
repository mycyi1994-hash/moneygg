// d_export.js — D안 웹툰 액션: 가발 팔던 나라가 반도체로 한 달 603억 달러 (수출 70년)
'use strict';
M.scenes.d_export = (() => {
  const W = 1080;
  let D, hook, T, impacts, sfx;
  const seg = M.seg, E = M.ease;
  const eok = (v) => `${M.fmt.comma(Math.round(v / 1e8))}억`;
  const X = () => M.CMX;

  function arrow(ctx, x, y, t) {
    const b = Math.sin(t * 8) * 10;
    ctx.save(); ctx.translate(x + b, y);
    ctx.beginPath(); ctx.moveTo(-70, -22); ctx.lineTo(20, -22); ctx.lineTo(20, -50); ctx.lineTo(80, 0); ctx.lineTo(20, 50); ctx.lineTo(20, 22); ctx.lineTo(-70, 22); ctx.closePath();
    ctx.fillStyle = '#ff2e3a'; ctx.fill(); ctx.lineWidth = 7; ctx.strokeStyle = '#111'; ctx.stroke();
    ctx.restore();
  }
  function scaleAt(ctx, cx, cy, s) { ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy); }
  const inS = (t, t0) => 1 + 0.12 * (1 - E.outCubic(seg(t, t0, t0 + 0.28)));

  function init(d) {
    D = d;
    const C = M.CMX;
    hook = {
      style: 'comic', fast: true, pre: d.hook.pre, big: d.hook.big, post: d.hook.post, bigSize: 210,
      accent: C.RED, bg: (c, t) => C.bg(c, t, { color: C.YEL }),
      burst: { kind: 'star', colors: ['#ffd600', '#ff2e3a', '#29c6ff', '#fff'], n: 30 },
      art: (c, t, cy) => { C.wig(c, 290, cy - 470, 1.0); arrow(c, 540, cy - 470, t); C.chip(c, 790, cy - 470, 0.85, '반도체'); },
      mascot: { mood: 'proud', x: 200, y: 1470, s: 1.1, t0: 0.3 },
    };
    T = { A: 1.7, A2: 3.8, B: 8.0, C: 13.0, D: 21.8, D2: 26.2, E: 31.4 };
    T.wig1965 = T.A2 + 1.2; T.y1964 = T.A2 + 2.6;
    T.y1977 = T.B + 3.0;
    T.stepT = D.steps.map((_, i) => T.C + 0.6 + i * 1.3);
    T.half = T.D + 2.6; T.vs = T.D2 + 1.4;
    T.end = T.E + 5.0; T.total = T.end + 6.0;
    impacts = [{ t: T.A, amp: 22, zoom: 0.05 }, { t: T.wig1965, amp: 16 }, { t: T.y1964, amp: 30, zoom: 0.07 }, { t: T.y1977, amp: 28, zoom: 0.06 },
      { t: T.half, amp: 26, zoom: 0.05 }, { t: T.vs, amp: 36, zoom: 0.09, dur: 0.7 }, { t: T.E + 3.0, amp: 18 }];
    T.stepT.forEach((s) => impacts.push({ t: s, amp: 12, zoom: 0.025, dur: 0.3 }));
    sfx = M.FX.hookSfx(hook).concat([
      { t: T.A + 0.3, type: 'slot', dur: 0.9, gain: 0.6 }, { t: T.A2, type: 'swoosh', gain: 0.8 },
      { t: T.A2 + 0.3, type: 'pop', gain: 0.7 }, { t: T.wig1965 - 0.6, type: 'slot', dur: 0.6, gain: 0.6 }, { t: T.wig1965, type: 'stamp', gain: 0.9 },
      { t: T.y1964, type: 'hit', gain: 1 }, { t: T.y1964 + 0.1, type: 'applause', dur: 1.5, gain: 0.5 },
      { t: T.B, type: 'swoosh', gain: 0.8 }, { t: T.B + 0.8, type: 'pop', gain: 0.7 }, { t: T.B + 1.7, type: 'pop', gain: 0.7 },
      { t: T.y1977, type: 'stamp', gain: 1 }, { t: T.y1977 + 0.05, type: 'kaching', gain: 0.7 },
      { t: T.C, type: 'swoosh', gain: 0.8 },
      { t: T.D, type: 'drop', gain: 0.8 }, { t: T.D + 0.5, type: 'riser', dur: 2.0, gain: 0.5 }, { t: T.half, type: 'stamp', gain: 1 },
      { t: T.D2, type: 'swoosh', gain: 0.8 }, { t: T.D2 + 0.35, type: 'punch', gain: 0.9 }, { t: T.vs, type: 'hit', gain: 1 }, { t: T.vs + 0.1, type: 'applause', dur: 2, gain: 0.5 },
      { t: T.E, type: 'swoosh', gain: 0.8 }, { t: T.E + 0.4, type: 'slot', dur: 2.4, gain: 0.5 }, { t: T.E + 3.0, type: 'ding', gain: 0.8 },
      { t: T.end, type: 'whoosh', gain: 0.7 },
    ]);
    T.stepT.forEach((s, i) => sfx.push({ t: s, type: i === D.steps.length - 1 ? 'hit' : 'stamp', gain: 0.85 }, { t: s + 0.05, type: 'coin', gain: 0.4 }));
    return M.preloadFlags(['kr'], '1x1').then(() => ({
      duration: T.total, intro: 1.7, animEnd: T.end, cues: [], sfx, triumphant: true,
      intensityAt: (s) => (s < 1.7 ? 0 : s >= T.end ? 1 : 0.35 + 0.65 * Math.min(1, (s - 1.7) / (T.end - 1.7))),
    }));
  }

  // ------------------------------------------------------------ A. 1954 → 1964 가발
  function partA(ctx, t) {
    const C = X();
    if (t < T.A2) {
      C.bg(ctx, t, { color: '#9fd8ff', cy: 860 });
      ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, T.A));
      C.tag(ctx, '1954년', W / 2, 320, { size: 56, align: 'center' });
      C.title(ctx, '전쟁 직후 한국 수출', W / 2, 460, { size: 80 });
      C.panel(ctx, 120, 560, 840, 420, { rot: -0.015 }, (c) => M.FX.speedLines(c, W / 2, 770, t, { n: 40, r0: 220, color: 'rgba(0,0,0,0.15)' }));
      M.FX.slot(ctx, (D.y1954 / 1e4) * E.outCubic(seg(t, T.A + 0.3, T.A + 1.2)), W / 2, 830, { size: 170, fam: 'title', grad: ['#ffffff', '#cfe9ff'], stroke: { color: '#111', width: 18 }, suffix: '만 달러', sufSize: 76 });
      C.caption(ctx, '1년 동안 번 돈 전부', W / 2, 1110, { size: 52, align: 'center', fill: C.YEL, rot: 0.02 });
      ctx.restore();
      M.MASCOT.pop(ctx, 200, 1470, 1.1, 'sad', t, T.A + 0.2);
      return;
    }
    // 1964 가발
    C.bg(ctx, t, { color: C.YEL, cy: 760 });
    M.FX.rain(ctx, t, { t0: T.y1964, t1: T.B, kind: 'bill', bill: 'usd', rate: 8, seed: 3, size: [60, 90], fall: 900 });
    ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, T.A2));
    C.tag(ctx, '1964년', W / 2, 320, { size: 56, align: 'center' });
    C.title(ctx, '가발 수출 시작!', W / 2, 455, { size: 84, grad: ['#ffffff', '#ffe08a'] });
    const bob = Math.sin(t * 5) * 8;
    C.wig(ctx, 260, 650 + bob, 1.15);
    // 1964 → 1965 카운터
    C.panel(ctx, 470, 540, 520, 120, { fill: '#fff', shadow: 8, lw: 6 });
    M.text(ctx, '1964년', 520, 615, { size: 40, weight: 900, color: '#555' });
    M.text(ctx, '1만 4천 달러', 960, 618, { size: 48, weight: 900, color: '#111', align: 'right' });
    const ra = seg(t, T.wig1965 - 0.6, T.wig1965);
    if (ra > 0) {
      ctx.save(); ctx.globalAlpha *= ra;
      C.panel(ctx, 470, 690, 520, 140, { fill: '#fff4b0', shadow: 8, lw: 6 });
      M.text(ctx, '1965년', 520, 775, { size: 40, weight: 900, color: '#555' });
      M.FX.slot(ctx, (D.wig1965 / 1e4) * E.outCubic(ra), 960, 782, { size: 64, fam: 'title', color: '#e8202a', align: 'right', suffix: '만 달러', sufSize: 40 });
      ctx.restore();
    }
    if (t >= T.wig1965) M.FX.stamp(ctx, `1년 만에 ${Math.round(D.wigX)}배`, 730, 900 - 20, t - T.wig1965, { size: 70, rot: -0.08, color: '#e8202a', bg: 'rgba(255,255,255,0.92)' });
    ctx.restore();
    if (t >= T.y1964) {
      const a = t - T.y1964;
      C.boom(ctx, 590, 1200, 270 * E.outBack(seg(a, 0, 0.25)), { fill: C.RED, rot: t * 0.5, spikes: 16 });
      M.text(ctx, '수출 1억 달러!', 590, 1205, { fam: 'title', size: 88, color: '#fff', align: 'center', stroke: { color: '#111', width: 14 }, alpha: seg(a, 0.05, 0.15), maxW: 520 });
      M.text(ctx, '1964.11.30', 590, 1290, { fam: 'title', size: 54, color: '#ffe600', align: 'center', stroke: { color: '#111', width: 10 }, alpha: seg(a, 0.1, 0.2) });
      if (a > 0.5) C.caption(ctx, "이날이 '수출의 날'", 700, 1440, { size: 44, align: 'center', rot: -0.02 });
      M.FX.burst(ctx, t, { t0: T.y1964, x: 590, y: 1200, n: 60, kind: 'confetti', seed: 7, speed: [800, 1700] });
    }
    M.MASCOT.draw(ctx, 200, 1470, 1.1, t >= T.y1964 ? 'happy' : 'think', t);
  }

  // ------------------------------------------------------------ B. 1970년대: 가발 10% · 섬유 1위 · 1977년 100억
  function partB(ctx, t) {
    const C = X();
    C.bg(ctx, t, { color: '#ffb3d1', cy: 700 });
    ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, T.B));
    C.tag(ctx, '1970년대', W / 2, 320, { size: 56, align: 'center' });
    C.title(ctx, '가발이 효자 수출품', W / 2, 455, { size: 84 });
    // 파이 (가발 약 10%)
    const pa = E.outCubic(seg(t, T.B + 0.5, T.B + 1.4));
    const cx = 330, cy = 760, r = 200;
    ctx.save();
    ctx.beginPath(); ctx.arc(cx + 10, cy + 10, r, 0, Math.PI * 2); ctx.fillStyle = '#111'; ctx.fill();
    ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fillStyle = '#fff'; ctx.fill();
    const a0 = -Math.PI / 2, a1 = a0 + Math.PI * 2 * (D.wigShare / 100) * pa;
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, r, a0, a1); ctx.closePath(); ctx.fillStyle = '#5a3418'; ctx.fill();
    ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.lineWidth = 8; ctx.strokeStyle = '#111'; ctx.stroke();
    ctx.restore();
    M.text(ctx, '총수출', cx - 30, cy + 70, { size: 44, weight: 900, color: '#111', align: 'center' });
    if (pa > 0.5) C.tag(ctx, `가발 약 ${D.wigShare}%`, cx + 120, cy - 230, { size: 46, align: 'center', bg: '#5a3418' });
    // 섬유 1위
    const fa = E.outBack(seg(t, T.B + 1.6, T.B + 1.95));
    if (fa > 0) {
      ctx.save(); ctx.translate(790, 760); ctx.scale(fa, fa);
      C.panel(ctx, -200, -170, 400, 340, { fill: '#fff', rot: 0.02 });
      M.text(ctx, '👕', 0, -40, { size: 130, align: 'center', base: 'middle' });
      M.text(ctx, '1970년 수출 1위', 0, 80, { size: 40, weight: 900, color: '#555', align: 'center' });
      M.text(ctx, '섬유', 0, 145, { fam: 'title', size: 64, color: '#e8202a', align: 'center' });
      ctx.restore();
    }
    ctx.restore();
    if (t >= T.y1977) {
      const a = t - T.y1977;
      M.FX.stamp(ctx, '1977년 수출 100억 달러!', W / 2, 1045, a, { size: 76, rot: -0.04, color: '#e8202a', bg: 'rgba(255,255,255,0.94)' });
      if (a > 0.4) C.caption(ctx, '목표보다 4년 빨리', W / 2 + 70, 1185, { size: 48, align: 'center', fill: C.YEL });
      M.FX.burst(ctx, t, { t0: T.y1977, x: W / 2, y: 1045, n: 50, kind: 'confetti', seed: 17, speed: [700, 1500] });
    }
    M.MASCOT.draw(ctx, 200, 1470, 1.1, t >= T.y1977 ? 'happy' : 'idle', t);
  }

  // ------------------------------------------------------------ C. 계단 오르기: 1억 → 8,145억
  function partC(ctx, t) {
    const C = X();
    C.bg(ctx, t, { color: '#a8e6a1', cy: 300, raySpeed: 0.2 });
    ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, T.C));
    const k = D.steps.filter((_, i) => t >= T.stepT[i]).length;
    const cur = k ? D.steps[k - 1] : null;
    C.title(ctx, '수출, 계단처럼 올랐다', W / 2, 330, { size: 74 });
    if (cur) {
      const pa = t - T.stepT[k - 1];
      ctx.save(); scaleAt(ctx, W / 2, 440, M.FX.punch(pa, 0.18));
      M.FX.slot(ctx, cur.v / 1e8, W / 2, 480, { size: 116, fam: 'title', grad: ['#ffffff', '#fff3a0', '#ffd600'], stroke: { color: '#111', width: 14 }, suffix: '억 달러', sufSize: 56 });
      ctx.restore();
    }
    const lmin = Math.log10(1e8), lmax = Math.log10(1e12);
    D.steps.forEach((st, i) => {
      const a = t - T.stepT[i];
      if (a < 0) return;
      const y = 530 + i * 124;
      const frac = (Math.log10(st.v) - lmin) / (lmax - lmin);
      const bw = 330 + 470 * frac * E.outCubic(seg(a, 0, 0.45));
      const ka = E.outBack(seg(a, 0, 0.25));
      ctx.save(); ctx.translate(0, (1 - ka) * 60); ctx.globalAlpha *= seg(a, 0, 0.1);
      M.text(ctx, st.year, 50, y + 70, { fam: 'title', size: 54, color: '#111' });
      C.bar(ctx, 210, y + 14, bw, 66, 1, { fill: i === D.steps.length - 1 ? C.RED : ['#29c6ff', '#1e6bff', '#a259ff', '#ff8a00', '#ff4fa3'][i % 5] });
      M.text(ctx, st.label, 230, y + 61, { size: 38, weight: 900, color: '#fff', stroke: { color: '#111', width: 7 }, maxW: bw - 30 });
      M.text(ctx, st.sub, 230, y + 116, { size: 30, weight: 900, color: '#222', maxW: 800 });
      ctx.restore();
    });
    ctx.restore();
    if (k >= D.steps.length) {
      const a = t - T.stepT[D.steps.length - 1];
      M.FX.stamp(ctx, `1964년의 ${M.fmt.comma(Math.round(D.ytd2609 / D.y1964))}배`, 700, 1380, a - 0.3, { size: 90, rot: -0.1, color: '#e8202a', bg: 'rgba(255,255,255,0.94)' });
      M.FX.burst(ctx, t, { t0: T.stepT[D.steps.length - 1], x: 700, y: 1420, n: 40, kind: 'coin', seed: 21, speed: [700, 1500], size: [40, 66], angle: [Math.PI * 1.1, Math.PI * 1.9] });
    }
    // 마스코트가 계단을 뛰어오름
    const hop = k ? seg(t, T.stepT[k - 1], T.stepT[k - 1] + 0.35) : 0;
    M.MASCOT.draw(ctx, 130, 1480 - Math.sin(hop * Math.PI) * 90, 0.8, k >= D.steps.length ? 'happy' : 'idle', t);
  }

  // ------------------------------------------------------------ D. 2026 반도체 폭발 + 507배
  function partD(ctx, t) {
    const C = X();
    if (t < T.D2) {
      C.bg(ctx, t, { color: '#ffd600', cy: 700, raySpeed: 0.35 });
      M.FX.rain(ctx, t, { t0: T.D + 0.4, t1: T.D2, kind: 'bill', bill: 'usd', rate: 7, seed: 5, size: [56, 84], fall: 1000 });
      ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, T.D));
      C.tag(ctx, '2026년', W / 2, 320, { size: 56, align: 'center' });
      C.title(ctx, '반도체가 미쳤다', W / 2, 455, { size: 90, grad: ['#ffffff', '#ffb3b3'] });
      const bars = [['6월', D.m2606, D.semi2606], ['9월', D.m2609, D.semi2609]];
      const base = 1230, hmax = 560, vmax = 1300e8;
      bars.forEach(([lab, tot, semi], i) => {
        const g = E.outCubic(seg(t, T.D + 0.4 + i * 0.7, T.D + 1.4 + i * 0.7));
        const x = 220 + i * 360, w = 240;
        const ht = (tot / vmax) * hmax * g, hs = (semi / vmax) * hmax * g;
        ctx.fillStyle = '#111'; ctx.fillRect(x + 8, base - ht + 8, w, ht);
        ctx.fillStyle = '#ffffff'; ctx.fillRect(x, base - ht, w, ht);
        ctx.fillStyle = '#e8202a'; ctx.fillRect(x, base - hs, w, hs);
        ctx.lineWidth = 7; ctx.strokeStyle = '#111'; ctx.strokeRect(x, base - ht, w, ht);
        if (g > 0.3) {
          M.text(ctx, `${eok(tot)}`, x + w / 2, base - ht - 24, { fam: 'title', size: 52, color: '#111', align: 'center' });
          M.text(ctx, `반도체 ${eok(semi)}`, x + w / 2, base - hs / 2 + 18, { size: 36, weight: 900, color: '#fff', align: 'center', maxW: w - 16 });
        }
        M.text(ctx, lab, x + w / 2, base + 64, { fam: 'title', size: 54, color: '#111', align: 'center' });
      });
      M.text(ctx, '월간 수출 (달러)', 540, base + 130, { size: 36, weight: 900, color: '#333', align: 'center' });
      ctx.restore();
      if (t >= T.half) M.FX.stamp(ctx, '수출 절반이 반도체!', W / 2, 565, t - T.half, { size: 78, rot: -0.06, color: '#e8202a', bg: 'rgba(255,255,255,0.94)' });
      M.MASCOT.draw(ctx, 200, 1470, 1.05, t >= T.half ? 'shock' : 'idle', t);
      return;
    }
    // 가발 vs 반도체
    C.bg(ctx, t, { color: '#7fd3ff', cy: 760 });
    M.FX.rain(ctx, t, { t0: T.vs, t1: T.E + 0.3, kind: 'bill', bill: 'usd', rate: 12, seed: 6, size: [60, 90], fall: 1100 });
    ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, T.D2));
    const a = t - T.D2, hit = E.outCubic(seg(a, 0, 0.35));
    const lx = M.lerp(-300, 280, hit), rx = M.lerp(W + 300, 800, hit);
    C.wig(ctx, lx, 600, 1.05);
    C.chip(ctx, rx, 600, 0.95, '반도체');
    if (a > 0.3) {
      C.boom(ctx, W / 2, 600, 110 * E.outBack(seg(a, 0.3, 0.5)), { fill: C.RED, rot: t, spikes: 12 });
      M.text(ctx, 'VS', W / 2, 628, { fam: 'title', size: 80, color: '#fff', align: 'center', stroke: { color: '#111', width: 12 } });
    }
    const la = seg(a, 0.5, 0.8);
    ctx.save(); ctx.globalAlpha *= la;
    C.panel(ctx, 60, 790, 450, 230, { fill: '#fff', rot: -0.02 });
    M.text(ctx, '1964년 1년 수출', 285, 860, { size: 40, weight: 900, color: '#555', align: 'center' });
    M.text(ctx, '1억 1,905만', 285, 945, { fam: 'title', size: 62, color: '#111', align: 'center' });
    M.text(ctx, '달러', 285, 995, { size: 36, weight: 900, color: '#555', align: 'center' });
    C.panel(ctx, 570, 790, 450, 230, { fill: '#fff4b0', rot: 0.02 });
    M.text(ctx, '2026년 9월 한 달', 795, 860, { size: 40, weight: 900, color: '#555', align: 'center' });
    M.text(ctx, eok(D.semi2609), 795, 945, { fam: 'title', size: 70, color: '#e8202a', align: 'center' });
    M.text(ctx, '달러 (반도체만)', 795, 995, { size: 36, weight: 900, color: '#555', align: 'center' });
    ctx.restore();
    ctx.restore();
    if (t >= T.vs) {
      const b = t - T.vs;
      C.boom(ctx, W / 2, 1230, 260 * E.outBack(seg(b, 0, 0.25)), { fill: C.RED, rot: t * 0.6, spikes: 18 });
      ctx.save(); scaleAt(ctx, W / 2, 1230, M.lerp(2.2, 1, E.outCubic(seg(b, 0, 0.2))));
      M.text(ctx, `${Math.round(D.ratio)}배`, W / 2, 1275, { fam: 'title', size: 150, align: 'center', grad: ['#fff9c4', '#ffd600', '#ff8a00'], stroke: { color: '#111', width: 18 } });
      ctx.restore();
      M.FX.burst(ctx, t, { t0: T.vs, x: W / 2, y: 1230, n: 70, kind: 'confetti', seed: 31, speed: [900, 1900] });
      M.FX.shock(ctx, W / 2, 1230, b, { r1: 900 });
    }
    M.MASCOT.draw(ctx, 170, 1470, 1.0, t >= T.vs ? 'proud' : 'shock', t);
  }

  // ------------------------------------------------------------ E. 1조 달러 눈앞
  function partE(ctx, t) {
    const C = X();
    C.bg(ctx, t, { color: C.YEL, cy: 760, raySpeed: 0.3 });
    ctx.save(); scaleAt(ctx, W / 2, 860, inS(t, T.E));
    C.tag(ctx, '2026년 1~9월 누적', W / 2, 320, { size: 50, align: 'center' });
    C.title(ctx, '수출 1조 달러 눈앞', W / 2, 460, { size: 88, grad: ['#ffffff', '#ffd600'] });
    const p = E.inOutCubic(seg(t, T.E + 0.5, T.E + 2.8));
    M.FX.slot(ctx, (D.ytd2609 / 1e8) * p, W / 2, 680, { size: 150, fam: 'title', grad: ['#ffffff', '#fff3a0', '#ffd600'], stroke: { color: '#111', width: 18 }, suffix: '억 달러', sufSize: 70 });
    C.bar(ctx, 90, 760, 900, 100, (D.ytd2609 / 1e12) * p, { fill: C.RED });
    M.text(ctx, '1조 달러', 990, 920, { size: 40, weight: 900, color: '#111', align: 'right' });
    M.text(ctx, `${(D.ytd2609 / 1e12 * 100 * p).toFixed(1)}%`, 90, 920, { size: 40, weight: 900, color: '#e8202a' });
    if (t > T.E + 3.0) {
      C.caption(ctx, `남은 3개월에 ${eok(D.toTrillion)} 달러`, W / 2, 1060, { size: 54, align: 'center', fill: '#fff' });
      M.text(ctx, `작년보다 +${D.ytdGrowth}%`, W / 2, 1200, { fam: 'title', size: 70, color: '#e8202a', align: 'center', stroke: { color: '#fff', width: 12 }, alpha: seg(t, T.E + 3.3, T.E + 3.6) });
    }
    ctx.restore();
    M.MASCOT.draw(ctx, 200, 1470, 1.1, t > T.E + 3.0 ? 'happy' : 'think', t);
  }

  function main(ctx, t) {
    ctx.save();
    M.FX.cam(ctx, t, impacts, { drift: 3 });
    if (t < T.B) partA(ctx, t);
    else if (t < T.C) partB(ctx, t);
    else if (t < T.D) partC(ctx, t);
    else if (t < T.E) partD(ctx, t);
    else if (t < T.end) partE(ctx, t);
    else M.FX.askOutro(ctx, t, T.end, {
      style: 'comic', recap: D.recap, question: D.question, a: D.a, b: D.b, source: D.source, mascot: 'point',
      bg: (c, tt) => { X().bg(c, tt, { color: '#7fd3ff', cy: 860, raySpeed: 0.08 }); M.FX.rain(c, tt, { t0: T.end - 1, kind: 'coin', sym: '$', rate: 5, seed: 9, size: [44, 70], fall: 500 }); },
    });
    ctx.restore();
    [T.A2, T.B, T.C, T.D, T.D2, T.E, T.end].forEach((s) => M.FX.flash(ctx, t - s, { a: 0.45, dur: 0.16 }));
    M.FX.flash(ctx, t - T.vs, { a: 0.6, dur: 0.22 });
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
