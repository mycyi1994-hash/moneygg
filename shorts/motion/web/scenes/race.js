// race.js — 국기 막대 순위 레이스 (세계 GDP, 빅맥 가격 등)
'use strict';
M.scenes.race = (() => {
  const PX = 40, PY = 400, PW = 1000, PH = 1140;
  const ROW0 = 628, ROWH = 68, BARH = 50, TOPN = 10;
  const BX = 206, BMAX = 630;
  const SUB = 12;
  let D, th, ents, K, S, val, alp, rank, axis, X, T, evT, fmtV, hl;

  const niceStep = (x) => {
    const p = Math.pow(10, Math.floor(Math.log10(x)));
    const m = x / p;
    return (m < 1.5 ? 1 : m < 3 ? 2 : m < 4 ? 2.5 : m < 7 ? 5 : 10) * p;
  };

  function init(d) {
    D = d; th = d.theme; ents = d.entities; K = d.keys.length; hl = d.highlight;
    S = (K - 1) * SUB + 1;
    fmtV = d.format === 'usd_price' ? (v) => M.fmt.usd(v, 2) : M.fmt.usdBig;
    T = { intro: 2.0, race: 50, outro: 6.5, ...(d.timing || {}) };
    T.end = T.intro + T.race; T.total = T.end + T.outro;
    // 세부 단계별 값/투명도
    val = {}; alp = {};
    for (const e of ents) {
      const v = d.values[e.id];
      val[e.id] = new Float64Array(S); alp[e.id] = new Float64Array(S);
      for (let s = 0; s < S; s++) {
        const k = Math.floor(s / SUB), f = (s % SUB) / SUB;
        const a = v[k], b = v[Math.min(k + 1, K - 1)];
        if (a != null && b != null) { val[e.id][s] = a + (b - a) * f; alp[e.id][s] = 1; }
        else if (a != null) { val[e.id][s] = a; alp[e.id][s] = f === 0 ? 1 : 1 - f; }
        else if (b != null) { val[e.id][s] = b; alp[e.id][s] = f; }
        else { val[e.id][s] = -1; alp[e.id][s] = 0; }
      }
    }
    // 순위 → 부드럽게(이동평균)
    // 순위: 앞 단계 순서를 유지하다가 1.5% 이상 앞설 때만 자리 바꿈 (깜빡임 방지)
    const H = 0.015;
    const raw = {}; ents.forEach((e) => (raw[e.id] = new Float64Array(S)));
    const mx = new Float64Array(S);
    let order = [];
    for (let s = 0; s < S; s++) {
      const live = ents.filter((e) => alp[e.id][s] > 0.001).map((e) => e.id);
      const ord = order.filter((id) => live.includes(id));
      live.filter((id) => !ord.includes(id)).sort((a, b) => val[b][s] - val[a][s]).forEach((id) => {
        let pos = ord.findIndex((o) => val[o][s] < val[id][s]);
        if (pos < 0) pos = ord.length;
        ord.splice(pos, 0, id);
      });
      for (let guard = 0, swapped = true; swapped && guard < 60; guard++) {
        swapped = false;
        for (let i = 0; i < ord.length - 1; i++) {
          const A = ord[i], B = ord[i + 1];
          if (val[B][s] > val[A][s] * (1 + H)) { ord[i] = B; ord[i + 1] = A; swapped = true; }
        }
      }
      order = ord;
      ents.forEach((e) => (raw[e.id][s] = TOPN + 3));
      ord.forEach((id, i) => (raw[id][s] = Math.min(i, TOPN + 3)));
      mx[s] = ord.reduce((m, id) => Math.max(m, val[id][s]), 1);
    }
    const win = Math.round(SUB / 4);
    rank = {};
    for (const e of ents) {
      rank[e.id] = new Float64Array(S);
      for (let s = 0; s < S; s++) {
        let a = 0, n = 0;
        for (let j = Math.max(0, s - win); j <= Math.min(S - 1, s + win); j++) { a += raw[e.id][j]; n++; }
        rank[e.id][s] = a / n;
      }
    }
    axis = new Float64Array(S);
    for (let s = 0; s < S; s++) {
      let a = 0, n = 0;
      for (let j = Math.max(0, s - SUB); j <= Math.min(S - 1, s + SUB); j++) { a += mx[j]; n++; }
      axis[s] = Math.max(a / n, mx[s]);
    }
    // 시간 → 진행(키 단위), 사건 근처 슬로모션
    const w = M.warp(K - 1, (d.events || []).map((e) => ({ at: e.k + 0.3, width: 0.9, k: 1.4 })), { endSlow: 2, startSlow: 1 });
    X = (t) => (t <= T.intro ? 0 : t >= T.end ? K - 1 : w((t - T.intro) / T.race));
    evT = (d.events || []).map((e) => M.timeOf(X, e.k, T.intro, T.end));
    const evFlags = (d.events || []).map((e) => e.flag).filter(Boolean);
    return Promise.all([M.preloadFlags(ents.map((e) => e.flag)), M.preloadFlags(evFlags, '1x1'),
      M.preloadFlags((d.outro || []).map((r) => r.flag).filter(Boolean))]).then(() => ({
      duration: T.total, intro: T.intro, animEnd: T.end, cues: evT, triumphant: d.triumphant !== false,
      intensityAt: (s) => (s < T.intro ? 0 : s >= T.end ? 1 : 0.25 + 0.75 * Math.pow(X(s) / (K - 1), 0.85)),
    }));
  }

  const at = (arr, x) => {
    const s = M.clamp(x * SUB, 0, S - 1);
    const i = Math.floor(s), f = s - i;
    return i >= S - 1 ? arr[S - 1] : arr[i] + (arr[i + 1] - arr[i]) * f;
  };

  function drawBar(ctx, e, y, w, v, a, isHL, t, rankNum) {
    const col = e.color;
    ctx.save();
    ctx.globalAlpha *= a;
    // 순위 숫자 / 메달
    const rx = PX + 46, ry = y + BARH / 2;
    if (rankNum != null) {
      if (rankNum <= 3) {
        const medal = ['#ffd54a', '#d9e2ec', '#e59a5b'][rankNum - 1];
        ctx.beginPath();
        ctx.arc(rx, ry, 23, 0, Math.PI * 2);
        const g = ctx.createLinearGradient(0, ry - 23, 0, ry + 23);
        g.addColorStop(0, '#fff');
        g.addColorStop(0.35, medal);
        g.addColorStop(1, M.mixHex(medal, '#000000', 0.35));
        ctx.fillStyle = g;
        ctx.shadowColor = M.rgba(medal, 0.7);
        ctx.shadowBlur = 16;
        ctx.fill();
        ctx.shadowColor = 'transparent';
        M.text(ctx, rankNum, rx, ry + 1, { size: 26, weight: 900, color: '#1a1a1a', align: 'center', base: 'middle' });
      } else {
        M.text(ctx, rankNum, rx, ry + 1, { size: 28, weight: 800, color: isHL ? '#fff' : '#8f9ab0', align: 'center', base: 'middle', tab: true });
      }
    }
    // 국기
    M.flag(ctx, e.flag, PX + 84, y + 2, 64, 48);
    // 막대
    const bw = Math.max(6, w);
    ctx.shadowColor = M.rgba(col, isHL ? 0.95 : 0.5);
    ctx.shadowBlur = isHL ? 30 + 10 * Math.sin(t * 5) : 18;
    ctx.beginPath();
    ctx.roundRect(BX, y, bw, BARH, 14);
    const g = ctx.createLinearGradient(BX, 0, BX + bw, 0);
    g.addColorStop(0, M.mixHex(col, '#000000', 0.35));
    g.addColorStop(1, M.mixHex(col, '#ffffff', 0.12));
    ctx.fillStyle = g;
    ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.save();
    ctx.clip();
    const gl = ctx.createLinearGradient(0, y, 0, y + BARH);
    gl.addColorStop(0, 'rgba(255,255,255,.30)');
    gl.addColorStop(0.5, 'rgba(255,255,255,.04)');
    gl.addColorStop(1, 'rgba(0,0,0,.15)');
    ctx.fillStyle = gl;
    ctx.fillRect(BX, y, bw, BARH);
    ctx.restore();
    if (isHL) {
      ctx.strokeStyle = `rgba(255,255,255,${0.75 + 0.25 * Math.sin(t * 5)})`;
      ctx.lineWidth = 3;
      ctx.stroke();
    }
    ctx.restore();
    // 이름/값 라벨
    const name = e.name, vs = fmtV(v);
    const nW = M.measure(ctx, name, { size: 29, weight: 800 });
    const vW = M.measure(ctx, vs, { size: 28, weight: 800, tab: true });
    const cy = y + BARH / 2 + 1;
    const sh = { color: 'rgba(0,0,0,.55)', blur: 6, y: 1 };
    const o = { alpha: a };
    if (bw >= nW + vW + 64) {
      M.text(ctx, name, BX + 18, cy, { size: 29, weight: 800, base: 'middle', shadow: sh, ...o });
      M.text(ctx, vs, BX + bw - 16, cy, { size: 28, weight: 800, base: 'middle', align: 'right', tab: true, shadow: sh, ...o });
    } else if (bw >= nW + 36) {
      M.text(ctx, name, BX + 18, cy, { size: 29, weight: 800, base: 'middle', shadow: sh, ...o });
      M.text(ctx, vs, BX + bw + 14, cy, { size: 28, weight: 800, base: 'middle', tab: true, color: th.accentLight, ...o });
    } else {
      M.text(ctx, name, BX + bw + 14, cy, { size: 29, weight: 800, base: 'middle', ...o });
      M.text(ctx, vs, BX + bw + 26 + nW, cy, { size: 26, weight: 700, base: 'middle', tab: true, color: th.accentLight, ...o });
    }
  }

  function frame(ctx, t) {
    const x = X(t);
    const s = x * SUB;
    M.background(ctx, t, th);
    // 활성 사건
    let ev = -1;
    evT.forEach((te, i) => { if (t >= te && t - te < 2.9) ev = i; });
    const evAge = ev >= 0 ? t - evT[ev] : -1;
    const [sx, sy] = ev >= 0 && D.events[ev].shake ? M.shakeOffset(evAge, 9) : [0, 0];
    ctx.save();
    ctx.translate(sx, sy);
    const pa = M.ease.outCubic(M.seg(t, 1.55, 2.15));
    ctx.globalAlpha = pa;
    ctx.translate(0, (1 - pa) * 60);
    M.panel(ctx, PX, PY, PW, PH, th, { t });
    // 패널 상단: 단위·출처 / 한국 순위 / 큰 연도
    M.pill(ctx, D.unitLabel, PX + 34, PY + 52, { size: 24, dot: th.accent, bg: 'rgba(255,255,255,0.06)' });
    M.text(ctx, D.source, PX + 40, PY + 102, { size: 21, weight: 500, color: '#7d879b' });
    let hlRank = null;
    if (D.hlRank) {
      const i = Math.min(K - 1, Math.floor(x)), j = Math.min(K - 1, i + 1);
      hlRank = Math.round(M.lerp(D.hlRank[i], D.hlRank[j], x - i));
    }
    if (hl) {
      const he = ents.find((e) => e.id === hl);
      M.flag(ctx, he.flag, PX + 38, PY + 128, 54, 40);
      M.text(ctx, `${he.name} 현재`, PX + 104, PY + 160, { size: 30, weight: 700, color: '#dfe5f0' });
      const rw = M.measure(ctx, `${he.name} 현재`, { size: 30, weight: 700 });
      M.text(ctx, `${hlRank}위`, PX + 116 + rw, PY + 162, { size: 46, weight: 900, tab: true, grad: ['#ffffff', th.accentLight], shadow: { color: M.rgba(th.accent, 0.6), blur: 18, y: 0 } });
    }
    const keyLabel = D.keys[Math.min(K - 1, Math.floor(x + 1e-6))];
    M.text(ctx, keyLabel, PX + PW - 44, PY + 168, {
      size: D.keySize || 150, weight: 900, align: 'right', tab: true,
      grad: ['#ffffff', th.accentLight], shadow: { color: M.rgba(th.accent, 0.55), blur: 40, y: 0 },
    });
    // 눈금
    const amax = at(axis, x) * 1.04;
    const step = niceStep(amax / 3.2);
    ctx.save();
    for (let v = step; v < amax; v += step) {
      const gx = BX + (BMAX * v) / amax;
      ctx.strokeStyle = 'rgba(255,255,255,0.07)';
      ctx.lineWidth = 2;
      ctx.setLineDash([6, 8]);
      ctx.beginPath();
      ctx.moveTo(gx, ROW0 - 14);
      ctx.lineTo(gx, ROW0 + TOPN * ROWH - 10);
      ctx.stroke();
      M.text(ctx, D.format === 'usd_price' ? `$${v}` : M.fmt.usdAxis(v), gx, ROW0 - 24, { size: 20, weight: 600, color: '#6f7a90', align: 'center' });
    }
    ctx.restore();
    // 막대들 (아래 순위부터 그려서 위 순위가 위에 겹치게)
    const pinY = ROW0 + TOPN * ROWH + 22;
    const rows = ents.map((e) => ({ e, r: at(rank[e.id], x), v: at(val[e.id], x), a: at(alp[e.id], x) }))
      .filter((o) => o.a > 0.01 && (o.e.id === hl || o.r < TOPN - 0.2)).sort((a, b) => b.r - a.r);
    const hlRow = rows.find((o) => o.e.id === hl);
    const pinned = hlRow && hlRow.r > TOPN - 1;
    if (pinned) {         // 10위 밖 → 구분선 + 아래 고정 줄
      ctx.save();
      ctx.globalAlpha *= M.clamp((hlRow.r - (TOPN - 1)) * 2);
      ctx.strokeStyle = 'rgba(255,255,255,0.18)';
      ctx.setLineDash([3, 9]);
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(PX + 40, pinY - 14);
      ctx.lineTo(PX + PW - 40, pinY - 14);
      ctx.stroke();
      ctx.restore();
    }
    ctx.save();
    ctx.beginPath();
    ctx.rect(0, ROW0 - 40, M.W, TOPN * ROWH + 34);
    ctx.clip();
    for (const o of rows) {
      if (o.e.id === hl) continue;
      const fade = M.clamp((TOPN - 0.2 - o.r) / 0.8);
      if (fade <= 0) continue;
      drawBar(ctx, o.e, ROW0 + o.r * ROWH, (BMAX * o.v) / amax, o.v, o.a * fade, false, t, Math.round(o.r) + 1);
    }
    ctx.restore();
    if (hlRow) {          // 한국: 항상 선명하게, 10위 안↔밖 자연스럽게 이동
      const r = hlRow.r;
      const y = r <= TOPN - 1 ? ROW0 + r * ROWH : M.lerp(ROW0 + (TOPN - 1) * ROWH, pinY, M.ease.inOutCubic(M.clamp(r - (TOPN - 1))));
      drawBar(ctx, hlRow.e, y, (BMAX * hlRow.v) / amax, hlRow.v, hlRow.a, true, t, hlRank || Math.round(r) + 1);
    }
    // 하단 진행 막대 (사건 배너가 뜨면 가려짐)
    const by = PY + PH - 124;
    const labs = [[0, D.keys[0]], [0.5, D.keys[Math.floor((K - 1) / 2)]], [1, D.keys[K - 1]]];
    M.progress(ctx, x / (K - 1), PX + 70, by + 50, PW - 140, labs, th, { alpha: ev >= 0 ? 1 - M.seg(evAge, 0, 0.2) + M.seg(evAge, 2.6, 2.9) : 1 });
    if (ev >= 0) M.banner(ctx, D.events[ev], evAge, PX + 24, by, PW - 48, 104, th, 2.9);
    ctx.restore();
    if (ev >= 0) M.flash(ctx, evAge, D.events[ev].shake ? 0.22 : 0.1);
    M.header(ctx, t, D, th);
    M.overlay(ctx, t);
    if (t >= T.end + 0.3) M.outro(ctx, t, T.end + 0.3, D.outro, th, { cta: D.cta });
  }

  return { init, frame };
})();
