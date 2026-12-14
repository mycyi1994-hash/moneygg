// c_royale.js — C안(게임): 1990년 1억씩, 미국 주식·금·집·달러 현금 배틀로얄 (원화 환산)
'use strict';
M.scenes.c_royale = (() => {
  const A = () => M.ARC;
  const CYAN = '#2de2ff', MAG = '#ff2bd6', YEL = '#ffd400', GREEN = '#39ff88', RED = '#ff3355';
  const ROW0 = 286, RH = 142, BX = 380, BW = 380;
  const GDT = 1 / 30;
  let D, hook, T, X, evT, mileT, ordGrid, leadT, sfx, impacts, N, maxArr;
  const LET = { s: 'stock', g: 'gold', h: 'house', c: 'cash' };

  function init(d) {
    D = d;
    N = d.months.length - 1;
    T = { intro: M.FX.HOOK.in, b0: M.FX.HOOK.in + 1.7 };
    T.b1 = T.b0 + 30; T.hold = T.b1 + 0.5; T.twist = T.hold + 3.4; T.end = T.twist + 3.6; T.total = T.end + 6.0;
    // 사건 근처는 느리게, 출발 직후 1년(모두 1억 근처 혼전)은 빠르게
    const w = M.warp(N, d.events.map((e) => ({ at: e.i - 1, width: 4, k: 3.0 })).concat([{ at: 6, width: 8, k: -0.65 }]), { endSlow: 1.8 });
    X = (t) => (t <= T.b0 ? 0 : t >= T.b1 ? N : w((t - T.b0) / (T.b1 - T.b0)));
    evT = d.events.map((e) => M.timeOf(X, e.i, T.b0, T.b1));
    // 순위: 데이터 쪽에서 정한 월별 순서(4달 넘게 유지된 순위만 반영)를 그대로 사용
    ordGrid = [];
    leadT = [];
    let lead = null, prevS = null;
    const swapT = [];
    for (let tt = T.b0; tt <= T.b1 + 0.6; tt += GDT) {
      const s = d.ord[Math.min(N, Math.floor(X(tt) + 1e-6))];
      const r = {};
      s.split('').forEach((ch, j) => { r[LET[ch]] = j; });
      ordGrid.push(r);
      const top = LET[s[0]];
      if (lead && top !== lead) leadT.push({ t: tt, id: top });
      else if (prevS && s !== prevS) swapT.push(tt);
      lead = top; prevS = s;
    }
    mileT = (d.miles || []).map((x) => M.timeOf(X, x.i, T.b0, T.b1));
    // 막대 눈금 (현재 1위 값, 부드럽게)
    maxArr = [];
    for (let i = 0; i <= N; i++) maxArr.push(Math.max(...d.ids.map((c) => d.values[c][Math.min(N, i + 6)]), ...d.ids.map((c) => d.values[c][i])) * 1.1);
    maxArr = maxArr.map((_, i) => { let s = 0, m = 0; for (let j = -8; j <= 8; j++) { s += maxArr[Math.max(0, Math.min(N, i + j))]; m++; } return s / m; });

    hook = {
      style: 'arcade', fast: true, pre: d.hook.pre, big: d.hook.big, post: d.hook.post, bigSize: 230, preSize: 52,
      accent: GREEN, bg: (c, t) => A().bg(c, t), trans: 'vhs', rewindTo: d.start.slice(0, 4), rewindFrom: +d.end.slice(0, 4),
      burst: { kind: 'bill', bill: 'usd', n: 30, size: [50, 80], speed: [900, 1800] },
      art: (c, t, cy) => {
        M.flag(c, 'us', 540 - 140, cy - 560, 280, 210, {});
        ['📈', '🥇', '🏠', '💵'].forEach((e, i) => {
          const x = [170, 300, 780, 910][i], y = cy - 470 + Math.sin(t * 4 + i) * 10;
          M.text(c, e, x, y, { size: 96, align: 'center', base: 'middle' });
        });
      },
      mascot: { mood: 'shock', x: 190, y: 1470, s: 1.1, t0: 0.3 },
    };
    impacts = [];
    sfx = M.FX.hookSfx(hook);
    d.ids.forEach((_, i) => sfx.push({ t: T.intro + 0.15 + i * 0.16, type: 'stamp', gain: 0.6 }));
    sfx.push({ t: T.b0 - 0.35, type: 'bell3', gain: 0.8 });
    d.events.forEach((e, j) => {
      const tt = evT[j];
      sfx.push({ t: tt, type: e.kind === 'crash' ? 'crash' : e.kind === 'flip' ? 'powerup' : 'hit', gain: 0.9 });
      impacts.push({ t: tt, amp: e.kind === 'crash' ? 30 : 22, zoom: 0.05 });
    });
    leadT.forEach((l) => { if (!evT.some((x) => Math.abs(x - l.t) < 0.4)) sfx.push({ t: l.t, type: 'swoosh', gain: 0.5 }); });
    swapT.forEach((st) => { if (!evT.some((x) => Math.abs(x - st) < 0.5)) sfx.push({ t: st, type: 'swoosh', gain: 0.35 }); });
    mileT.forEach((mt) => { sfx.push({ t: mt, type: 'kaching', gain: 0.6 }); impacts.push({ t: mt, amp: 8, zoom: 0.02 }); });
    sfx.push({ t: T.b1, type: 'ko', gain: 0.9 });
    d.order.forEach((_, i) => sfx.push({ t: T.hold + 0.4 + i * 0.35, type: 'stamp', gain: 0.8 }));
    sfx.push({ t: T.twist, type: 'glitch', gain: 0.6 }, { t: T.twist + 2.0, type: 'buzz', gain: 0.8 }, { t: T.twist + 2.05, type: 'crash', gain: 0.8 });
    impacts.push({ t: T.b1, amp: 30, zoom: 0.07, dur: 0.6 }, { t: T.twist + 2.0, amp: 30, zoom: 0.06 });
    sfx.push({ t: T.end, type: 'whoosh', gain: 0.7 }, { t: T.end + 0.9, type: 'pop', gain: 0.7 }, { t: T.end + 1.05, type: 'pop', gain: 0.7 }, { t: T.end + 1.4, type: 'ding', gain: 0.7 });
    return Promise.all([M.preloadFlags(['us', 'kr'], '4x3'), M.preloadFlags(['us', 'kr'], '1x1')]).then(() => ({
      duration: T.total, intro: M.FX.HOOK.in, animEnd: T.end, cues: [], sfx, triumphant: true,
      intensityAt: (s) => (s < T.b0 ? 0.35 : s >= T.end ? 1 : 0.4 + 0.6 * Math.min(1, (s - T.b0) / (T.b1 - T.b0))),
    }));
  }

  function valAt(id, k) {
    const v = D.values[id], i = Math.max(0, Math.min(N, Math.floor(k))), j = Math.min(N, i + 1);
    return M.lerp(v[i], v[j], k - i);
  }
  const maxAt = (k) => { const i = Math.max(0, Math.min(N, Math.floor(k))); return M.lerp(maxArr[i], maxArr[Math.min(N, i + 1)], k - i); };
  const rankAtT = (t) => ordGrid[Math.max(0, Math.min(ordGrid.length - 1, Math.round((t - T.b0) / GDT)))];
  const eok = (v) => (v >= 1e9 ? `${(v / 1e8).toFixed(1)}억` : `${(v / 1e8).toFixed(2)}억`);
  const fxAt = (k) => (valAt('cash', k) / D.invest) * D.fx0;

  function fighterIcon(ctx, id, x, y, r, o = {}) {
    const col = D.cols[id];
    ctx.save();
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    ctx.shadowColor = col; ctx.shadowBlur = 22;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fillStyle = '#140d33'; ctx.fill();
    ctx.lineWidth = 5; ctx.strokeStyle = col; ctx.stroke();
    ctx.restore();
    M.text(ctx, D.icons[id], x, y + 2, { size: r * 1.15, align: 'center', base: 'middle', alpha: o.alpha });
    if (o.gray) { ctx.save(); ctx.globalCompositeOperation = 'saturation'; ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fillStyle = '#000'; ctx.fill(); ctx.restore(); }
  }
  function mascotMood(t) {
    for (let j = D.events.length - 1; j >= 0; j--) if (t >= evT[j] && t - evT[j] < 2.4) return D.events[j].mood;
    return 'idle';
  }

  // ------------------------------------------------------------ 선수 입장
  function introScreen(ctx, t) {
    const a = t - T.intro;
    ctx.save();
    M.FX.cam(ctx, t, [{ t: T.b0 - 0.35, amp: 26, zoom: 0.07 }], { drift: 2 });
    A().bg(ctx, t);
    M.FX.rays(ctx, 540, 820, t, { n: 16, color: 'rgba(57,255,136,0.07)', speed: 0.4 });
    A().glitch(ctx, 'BATTLE ROYALE', 540, 330, 88, M.seg(a, 0, 0.2), { color: '#fff' });
    M.text(ctx, `${D.start} · 각 1억원씩 출발`, 540, 410, { size: 40, weight: 900, color: CYAN, align: 'center', alpha: M.seg(a, 0.1, 0.3) });
    D.ids.forEach((id, i) => {
      const x = i % 2 ? 556 : 64, y = 470 + Math.floor(i / 2) * 290;
      const k = M.ease.outBack(M.seg(a, 0.15 + i * 0.16, 0.45 + i * 0.16));
      if (k <= 0) return;
      ctx.save(); ctx.translate(x + 230, y + 130); ctx.scale(k, k); ctx.translate(-(x + 230), -(y + 130));
      A().hudBox(ctx, x, y, 460, 260, D.cols[id]);
      fighterIcon(ctx, id, x + 230, y + 90, 62);
      M.text(ctx, D.names[id], x + 230, y + 200, { size: 46, weight: 900, color: '#fff', align: 'center' });
      M.text(ctx, D.subs[id], x + 230, y + 242, { size: 30, weight: 800, color: D.cols[id], align: 'center' });
      ctx.restore();
    });
    const fa = t - (T.b0 - 0.35);
    if (fa >= 0) {
      const k = M.ease.outCubic(M.seg(fa, 0, 0.15));
      ctx.save(); ctx.translate(540, 1150); ctx.scale(M.lerp(2.4, 1, k), M.lerp(2.4, 1, k));
      M.text(ctx, 'FIGHT!', 0, 50, { fam: 'title', size: 170, align: 'center', grad: ['#ffffff', '#ff2bd6'], stroke: { color: '#22002e', width: 16 }, shadow: { color: MAG, blur: 50, y: 0 } });
      ctx.restore();
    }
    M.MASCOT.draw(ctx, 180, 1470, 1.0, fa >= 0 ? 'shock' : 'idle', t);
    ctx.restore();
    M.FX.flash(ctx, fa, { a: 0.55, dur: 0.2 });
  }

  // ------------------------------------------------------------ 배틀
  function battle(ctx, t) {
    const k = X(t), mi = Math.min(N, Math.floor(k + 1e-6));
    ctx.save();
    M.FX.cam(ctx, t, impacts, { drift: 2 });
    A().bg(ctx, t);
    // HUD
    A().hudBox(ctx, 28, 46, 300, 196, CYAN);
    A().px(ctx, 'DATE', 52, 96, { size: 30, color: CYAN });
    A().px(ctx, D.months[mi], 178, 200, { size: 66, color: '#fff', align: 'center', tab: true });
    const rs0 = rankAtT(t);
    const leadId = Object.keys(rs0).find((c) => rs0[c] === 0);
    A().hudBox(ctx, 344, 46, 400, 196, D.cols[leadId]);
    A().px(ctx, '현재 1위', 368, 96, { size: 30, color: D.cols[leadId] });
    const lastLead = leadT.filter((l) => t >= l.t).pop();
    const lp = lastLead ? M.FX.punch(t - lastLead.t, 0.25) : 1;
    ctx.save(); ctx.translate(420, 170); ctx.scale(lp, lp); fighterIcon(ctx, leadId, 0, 0, 40); ctx.restore();
    M.text(ctx, D.names[leadId], 480, 162, { size: 40, weight: 900, color: '#fff', maxW: 250 });
    M.text(ctx, eok(valAt(leadId, k)), 480, 214, { size: 38, weight: 900, color: D.cols[leadId], maxW: 250 });
    A().hudBox(ctx, 760, 46, 292, 196, YEL);
    A().px(ctx, '1달러 =', 784, 96, { size: 30, color: YEL });
    A().px(ctx, `${M.fmt.comma(Math.round(fxAt(k)))}원`, 906, 190, { size: 52, color: '#fff', align: 'center', tab: true });
    // 선수 줄
    const rs = [];
    for (let j = 0; j < 10; j++) rs.push(rankAtT(Math.max(T.b0, t - j * GDT)));
    const wts = rs.map((_, j) => Math.exp(-j / 2.4)), wsum = wts.reduce((a, b) => a + b, 0);
    const rows = D.ids.map((c) => ({ c, now: rs[0][c], pos: rs.reduce((s, r, j) => s + r[c] * wts[j], 0) / wsum }));
    rows.forEach((r) => { r.mv = Math.abs(r.pos - r.now) > 0.02 ? (r.now < r.pos ? 2 : 1) : 0; });
    rows.sort((a, b) => a.mv - b.mv || b.pos - a.pos);
    const mx = maxAt(k);
    rows.forEach(({ c, pos, now, mv }) => {
      const y = ROW0 + pos * RH, v = valAt(c, k), col = D.cols[c];
      ctx.save();
      if (mv === 2) { const sk = Math.min(1, Math.abs(pos - now)); ctx.translate(540, y + 62); ctx.scale(1 + 0.035 * sk, 1 + 0.035 * sk); ctx.translate(-540 + 16 * sk, -(y + 62)); }
      ctx.fillStyle = '#0f0b29'; ctx.fillRect(34, y, 1012, RH - 18);
      ctx.strokeStyle = M.rgba(col, 0.8); ctx.lineWidth = 3; ctx.strokeRect(34, y, 1012, RH - 18);
      const rk = Math.round(pos) + 1;
      A().px(ctx, String(rk), 74, y + 76, { size: 44, color: rk === 1 ? YEL : '#c9c2ff', align: 'center' });
      fighterIcon(ctx, c, 160, y + 62, 46);
      M.text(ctx, D.names[c], 220, y + 58, { size: 40, weight: 900, color: '#fff', maxW: 156 });
      M.text(ctx, D.subs[c], 220, y + 100, { size: 30, weight: 800, color: col, maxW: 156 });
      const bw = Math.max(8, BW * Math.min(1, v / mx));
      ctx.fillStyle = 'rgba(255,255,255,0.07)'; ctx.fillRect(BX, y + 30, BW, 62);
      const g = ctx.createLinearGradient(BX, 0, BX + bw, 0);
      g.addColorStop(0, M.rgba(col, 0.45)); g.addColorStop(1, col);
      ctx.save(); ctx.fillStyle = g; ctx.shadowColor = col; ctx.shadowBlur = 16; ctx.fillRect(BX, y + 30, bw, 62); ctx.restore();
      M.text(ctx, eok(v), 1030, y + 66, { size: 46, weight: 900, color: '#fff', align: 'right', tab: true });
      M.text(ctx, `×${(v / D.invest).toFixed(1)}`, 1030, y + 106, { size: 32, weight: 900, color: col, align: 'right', tab: true });
      ctx.restore();
    });
    const byRank = rows.slice().sort((a, b) => a.now - b.now);
    for (let j = 0; j < 3; j++) {
      const A1 = byRank[j], B1 = byRank[j + 1];
      if (A1.mv || B1.mv) continue;
      const va = valAt(A1.c, k), vb = valAt(B1.c, k), ratio = Math.max(va, vb) / Math.min(va, vb);
      const ca = M.clamp((1.045 - ratio) / 0.015);
      if (ca <= 0) continue;
      const yb = ROW0 + (j + 1) * RH - 9, pz = 1 + 0.06 * Math.sin(t * 14);
      ctx.save(); ctx.globalAlpha *= ca; ctx.translate(BX + 190, yb); ctx.scale(pz, pz);
      ctx.beginPath(); ctx.roundRect(-92, -25, 184, 50, 25); ctx.fillStyle = MAG; ctx.shadowColor = MAG; ctx.shadowBlur = 18; ctx.fill(); ctx.shadowBlur = 0;
      M.text(ctx, '⚔️ 접전!', 0, 11, { size: 30, weight: 900, color: '#fff', align: 'center' });
      ctx.restore();
    }
    (D.miles || []).forEach((ml, j) => {
      const age = t - mileT[j];
      const flipT = evT.find((x, q) => D.events[q].kind === 'flip' && x > mileT[j]);
      if (age < 0 || age > 1.7 || (flipT != null && t > flipT + 0.05)) return;
      const row = rows.find((r) => r.c === ml.id);
      const y = ROW0 + row.pos * RH + 62, x = BX + 190;
      const kind = ml.id === 'gold' ? 'gold' : ml.id === 'cash' ? 'bill' : 'coin';
      M.FX.burst(ctx, t, { t0: mileT[j], x, y, n: 16, kind, sym: '$', bill: 'usd', seed: 70 + j, speed: [450, 1000], life: [0.5, 0.9], size: kind === 'coin' ? [34, 50] : [26, 40] });
      const fo = flipT != null ? M.seg(t, flipT - 0.2, flipT + 0.05) : 0;
      M.FX.stamp(ctx, ml.label, x, y, age, { size: 46, color: D.cols[ml.id], rot: -0.1, bg: 'rgba(15,11,41,0.88)', alpha: (1 - M.seg(age, 1.4, 1.7)) * (1 - fo) });
    });
    // 미니 차트 (로그)
    const cx0 = 80, cx1 = 1040, cy0 = 880, cy1 = 1130;
    ctx.save();
    ctx.fillStyle = 'rgba(8,6,24,0.75)'; ctx.fillRect(cx0 - 50, cy0 - 20, cx1 - cx0 + 60, cy1 - cy0 + 40);
    const lo = Math.log(0.7e8), hi = Math.log(Math.max(...D.ids.map((c) => D.values[c][N])) * 1.25);
    const ys = (v) => cy1 - ((Math.log(v) - lo) / (hi - lo)) * (cy1 - cy0);
    const xs = (i) => cx0 + 60 + (i / N) * (cx1 - cx0 - 60);
    [1e8, 10e8, 40e8].forEach((g) => {
      ctx.strokeStyle = 'rgba(255,255,255,0.12)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(cx0 + 60, ys(g)); ctx.lineTo(cx1, ys(g)); ctx.stroke();
      M.text(ctx, `${g / 1e8}억`, cx0 + 48, ys(g) + 11, { size: 30, weight: 800, color: '#a99ce0', align: 'right' });
    });
    D.ids.forEach((c) => {
      const col = D.cols[c];
      ctx.beginPath();
      for (let i = 0; i <= mi; i += 2) { const xx = xs(i), yy = ys(D.values[c][i]); if (i === 0) ctx.moveTo(xx, yy); else ctx.lineTo(xx, yy); }
      ctx.lineTo(xs(k), ys(valAt(c, k)));
      ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.shadowColor = col; ctx.shadowBlur = 10; ctx.stroke(); ctx.shadowBlur = 0;
      ctx.beginPath(); ctx.arc(xs(k), ys(valAt(c, k)), 9, 0, Math.PI * 2); ctx.fillStyle = '#fff'; ctx.fill();
    });
    ctx.restore();
    // 사건 배너
    D.events.forEach((e, j) => {
      const age = t - evT[j];
      const nextT = j + 1 < D.events.length ? evT[j + 1] : 1e9;
      if (age < 0 || age > 2.5 || t > nextT + 0.15) return;
      const inK = M.ease.outBack(M.seg(age, 0, 0.3));
      const cut = t > nextT ? M.seg(t, nextT, nextT + 0.15) : 0;
      const ba = Math.max(0, Math.min(1, inK)) * (1 - Math.max(cut, M.ease.inCubic(M.seg(age, 2.1, 2.5))));
      const ecol = e.kind === 'crash' ? RED : e.kind === 'flip' ? YEL : CYAN;
      ctx.save(); ctx.globalAlpha = ba; ctx.translate((1 - inK) * 200 - cut * 280, 0);
      A().hudBox(ctx, 350, 1186, 696, 150, ecol);
      M.text(ctx, e.icon, 418, 1262, { size: 74, align: 'center', base: 'middle' });
      A().px(ctx, e.m, 480, 1226, { size: 30, color: ecol });
      M.text(ctx, e.title, 480, 1278, { size: 44, weight: 900, color: '#fff', maxW: 550 });
      M.text(ctx, e.sub, 480, 1318, { size: 30, weight: 800, color: '#d8d0ff', maxW: 550 });
      ctx.restore();
      const wr = e.who ? rows.find((r) => r.c === e.who) : null;
      const py = wr ? ROW0 + wr.pos * RH + 62 : ROW0 + 62;
      if (e.kind === 'crash') M.FX.burst(ctx, t, { t0: evT[j], x: BX + BW - 30, y: py, n: 26, kind: 'shard', seed: 40 + j, speed: [500, 1200], life: [0.6, 1.0], g: 900, color: 'rgba(255,90,110,0.85)' });
      else if (e.kind === 'boom' && e.who === 'cash') M.FX.burst(ctx, t, { t0: evT[j], x: 906, y: 150, n: 30, kind: 'bill', bill: 'usd', seed: 50 + j, angle: [0.35 * Math.PI, 1.05 * Math.PI], speed: [700, 1500], life: [0.6, 1.0], g: 900, size: [40, 60] });
      else if (e.kind === 'boom') M.FX.burst(ctx, t, { t0: evT[j], x: BX + BW - 30, y: py, n: 22, kind: e.who === 'gold' ? 'gold' : 'coin', sym: '$', seed: 50 + j, speed: [600, 1300], life: [0.6, 1.0], g: 900, size: e.who === 'gold' ? [30, 46] : [40, 58] });
      else M.FX.burst(ctx, t, { t0: evT[j], x: BX + 190, y: ROW0 + 62, n: 34, kind: 'spark', seed: 50 + j, colors: [YEL, CYAN, '#fff'], speed: [600, 1400], life: [0.5, 0.9], size: [20, 40] });
      if (e.kind === 'flip' && age < 1.9) M.FX.stamp(ctx, '역전!', BX + 190, ROW0 + 62, age - 0.2, { size: 66, color: YEL, rot: -0.12, bg: 'rgba(15,11,41,0.88)', alpha: 1 - M.seg(age, 1.6, 1.9) });
    });
    // 진행 막대
    const prog = k / N;
    ctx.fillStyle = 'rgba(255,255,255,0.14)'; ctx.fillRect(350, 1380, 696, 12);
    ctx.fillStyle = GREEN; ctx.fillRect(350, 1380, 696 * prog, 12);
    ['1990', '2000', '2010', '2020'].forEach((y) => {
      const i = D.months.findIndex((m) => m.startsWith(y));
      A().px(ctx, y, 350 + 696 * i / N, 1430, { size: 30, color: '#a99ce0', align: 'center' });
    });
    M.MASCOT.draw(ctx, 180, 1470, 1.0, mascotMood(t), t);
    ctx.restore();
    D.events.forEach((e, j) => { if (e.kind === 'crash') M.FX.flash(ctx, t - evT[j], { a: 0.3, color: '#ff2244', dur: 0.25 }); });
  }

  // ------------------------------------------------------------ 결과 → 물가 반영 반전
  function result(ctx, t) {
    const a = t - T.b1;
    const twist = t >= T.twist;
    ctx.save();
    M.FX.cam(ctx, t, impacts, { drift: 2 });
    A().bg(ctx, t);
    ctx.fillStyle = 'rgba(5,3,18,0.55)'; ctx.fillRect(-60, -60, M.W + 120, M.H + 120);
    A().checker(ctx, 110, 0.9);
    if (!twist) {
      A().glitch(ctx, 'FINAL RESULT', 540, 320, 86, M.seg(a, 0, 0.25), { color: '#fff' });
      M.text(ctx, `${D.start} → ${D.end} · 원화 환산`, 540, 392, { size: 36, weight: 900, color: CYAN, align: 'center', alpha: M.seg(a, 0.2, 0.4) });
      D.order.forEach((id, i) => {
        const y = 440 + i * 200, ra = M.ease.outBack(M.seg(t, T.hold + 0.3 + i * 0.35, T.hold + 0.6 + i * 0.35));
        if (ra <= 0) return;
        ctx.save(); ctx.translate(540, y + 85); ctx.scale(ra, ra); ctx.translate(-540, -(y + 85));
        A().hudBox(ctx, 60, y, 960, 172, D.cols[id]);
        A().px(ctx, `${i + 1}`, 112, y + 108, { size: 60, color: i === 0 ? YEL : '#c9c2ff', align: 'center' });
        fighterIcon(ctx, id, 220, y + 86, 52);
        M.text(ctx, D.names[id], 296, y + 78, { size: 46, weight: 900, color: '#fff' });
        M.text(ctx, D.subs[id], 296, y + 126, { size: 30, weight: 800, color: D.cols[id] });
        M.text(ctx, eok(D.final[id]), 990, y + 86, { size: 60, weight: 900, color: '#fff', align: 'right' });
        M.text(ctx, `×${(D.final[id] / D.invest).toFixed(1)}`, 990, y + 136, { size: 36, weight: 900, color: D.cols[id], align: 'right' });
        ctx.restore();
        if (i === 0) M.FX.stamp(ctx, 'WIN', 650, y + 86, t - (T.hold + 0.6), { size: 60, color: YEL, rot: -0.14 });
      });
      M.MASCOT.draw(ctx, 180, 1470, 1.0, 'proud', t);
    } else {
      const b = t - T.twist;
      A().glitch(ctx, '물가 반영하면?', 540, 320, 86, M.seg(b, 0, 0.25), { color: YEL });
      M.text(ctx, `미국 물가 ${D.cpiX}배 오름 · 달러 실질 가치 기준`, 540, 392, { size: 34, weight: 900, color: CYAN, align: 'center', alpha: M.seg(b, 0.2, 0.4), maxW: 1000 });
      D.order.forEach((id, i) => {
        const y = 440 + i * 200, ra = M.seg(b, 0.3 + i * 0.25, 0.55 + i * 0.25);
        if (ra <= 0) return;
        const dead = D.real[id] < 1;
        ctx.save(); ctx.globalAlpha *= ra;
        A().hudBox(ctx, 60, y, 960, 172, dead ? RED : D.cols[id]);
        fighterIcon(ctx, id, 160, y + 86, 52, { gray: dead });
        M.text(ctx, D.names[id], 240, y + 98, { size: 46, weight: 900, color: '#fff' });
        const rv = M.lerp(1, D.real[id], M.ease.outCubic(M.seg(b, 0.4 + i * 0.25, 1.4 + i * 0.25)));
        M.text(ctx, `실질 ×${rv.toFixed(2)}`, 990, y + 104, { size: 58, weight: 900, color: dead ? RED : D.cols[id], align: 'right' });
        ctx.restore();
        if (dead) {
          M.FX.stamp(ctx, 'GAME OVER', 560, y + 262, b - 2.0, { size: 72, color: RED, rot: -0.08 });
          M.FX.burst(ctx, t, { t0: T.twist + 2.0, x: 560, y: y + 86, n: 30, kind: 'shard', seed: 99, speed: [400, 1100], life: [0.6, 1.1], color: 'rgba(255,90,110,0.85)' });
        }
      });
      const cash = D.real.cash;
      if (b > 2.4) M.text(ctx, `달러 현금은 ${Math.round(cash * 100)}%로 녹았다`, 600, 1440, { size: 48, weight: 900, color: RED, align: 'center', alpha: M.seg(b, 2.4, 2.7), maxW: 720 });
      M.MASCOT.draw(ctx, 180, 1470, 1.0, b > 2.0 ? 'shock' : 'think', t);
    }
    ctx.restore();
    M.FX.flash(ctx, a, { a: 0.55, dur: 0.2 });
    if (twist) M.FX.flash(ctx, t - T.twist - 2.0, { a: 0.3, color: '#ff2244', dur: 0.25 });
  }

  function main(ctx, t) {
    if (t < T.b0) introScreen(ctx, t);
    else if (t < T.b1) battle(ctx, t);
    else if (t < T.end) result(ctx, t);
    else {
      M.FX.askOutro(ctx, t, T.end, {
        style: 'arcade', bg: (c, tt) => A().bg(c, tt),
        recap: [`1990년 1억 → 주식 ${eok(D.final.stock)}`, `금 ${eok(D.final.gold)} · 집 ${eok(D.final.house)} · 달러 ${eok(D.final.cash)}`, `물가 반영하면 달러 현금은 ${Math.round(D.real.cash * 100)}%`],
        question: '앞으로 30년, 어디에 넣을래?', a: '미국\n주식', b: '부동산', source: D.source, mascot: 'point',
      });
    }
    [T.b0, T.b1, T.twist, T.end].forEach((x) => { if (t >= x && t < x + 0.3) M.FX.glitch(ctx, t, 1 - M.seg(t, x, x + 0.3)); });
    A().scanlines(ctx);
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
