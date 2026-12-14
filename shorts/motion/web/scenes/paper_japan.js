// scenes/paper_japan.js — 종이 콜라주 '일본 버블' 편에만 쓰는 장면 (M.PAPER.V 에 'japan_' 로 시작하는 이름으로 등록)
// japan_half: '34년' 카드가 반으로 찢어지며 '반쪽짜리 진실' → 반전 카드 둘 · japan_top10: 1989년 시가총액 Top 10 장부 ·
// japan_rock: 록펠러 센터(아르데코 빌딩)의 깃발이 성조기 → 일장기로 바뀜 + items 조각 · 아이콘 japan_tree(트리)·japan_needle(바늘)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, V = X.V;
  const seg = M.seg, eo = M.ease.outCubic, eb = M.ease.outBack;
  const A = (v, k, d) => (v.at && v.at[k] != null ? v.at[k] : d);
  const K = (age, t0, d = 0.28) => seg(age, t0, t0 + d);

  // ---------------------------------------------------------------- 아이콘 (X.I 에 추가)
  X.I.japan_tree = (ctx, x = 0, y = 0, s = 1) => {                 // 크리스마스트리
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 5 });
    ctx.fillStyle = '#7a5232'; ctx.fillRect(-16, 80, 32, 44); ctx.strokeRect(-16, 80, 32, 44);
    ctx.fillStyle = '#5f8a4b';
    [[-110, 90, 0, -10], [-90, 30, 0, -70], [-66, -30, 0, -120]].forEach(([w, yb, , yt]) => {
      ctx.beginPath(); ctx.moveTo(w, yb); ctx.lineTo(-w, yb); ctx.lineTo(0, yt); ctx.closePath(); ctx.fill(); ctx.stroke();
    });
    const tw = X.S.t || 0;
    [[-40, 60, '#e0383c'], [36, 40, '#ffd84a'], [-20, 0, '#5b8fd8'], [24, -30, '#e0383c'], [-60, 76, '#ffd84a'], [60, 74, '#5b8fd8']].forEach(([bx, by, c], i) => {
      ctx.fillStyle = c; ctx.globalAlpha = 0.75 + 0.25 * Math.sin(tw * 5 + i); ctx.beginPath(); ctx.arc(bx, by, 10, 0, Math.PI * 2); ctx.fill();
    });
    ctx.globalAlpha = 1; X.sparkle(ctx, 0, -130, 1.3, 1);
    ctx.restore();
  };
  X.I.japan_needle = (ctx, x = 0, y = 0, s = 1) => {               // 거품을 찌르는 바늘 (끝이 왼쪽 아래)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 4 });
    ctx.fillStyle = '#c9ced6';
    ctx.beginPath(); ctx.moveTo(-120, 120); ctx.lineTo(70, -80); ctx.lineTo(84, -66); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(86, -84, 26, 12, -0.78, 0, Math.PI * 2); ctx.stroke();
    ctx.restore();
  };

  // ---------------------------------------------------------------- '34년' 카드 → 반으로 찢어짐 → 반전 카드 둘
  V.japan_half = (ctx, v, gage, t, b) => {
    const age = t - b.t0, h = A(v, 'half', 1.4), two = A(v, 'two', 2.8);
    const rip = seg(age, h, h + 0.6), e = eo(rip);
    X.slap(ctx, 540, 545, K(age, 0.05, 0.25), () => X.text(ctx, v.top, 0, 0, { font: 'hand', size: 54, color: C.gray }), { seed: 3 });
    if (age >= h) {                                                  // 찢어진 뒤 드러나는 말
      X.marker(ctx, 300, 852, 480, seg(age, h + 0.35, h + 0.7), { width: 40 });
      X.slap(ctx, 540, 870, K(age, h + 0.08, 0.3), () => X.text(ctx, v.reveal, 0, 0, { font: 'serif', size: 92, color: C.red }), { seed: 5, from: 1.9 });
      X.dust(ctx, 540, 820, age - h, { seed: 6, power: 1.1 });
    }
    const cw = 640, ch = 380, cx = 540, cy = 830, sc = eb(K(age, 0, 0.3));
    const r = M.rng(17), tear = [];
    for (let y = -ch / 2 - 10; y <= ch / 2 + 10; y += 22) tear.push([(r() - 0.5) * 22, y]);
    if (rip < 1 && sc > 0) {
      [-1, 1].forEach((sd) => {
        ctx.save();
        ctx.translate(cx + sd * e * 360, cy + e * e * 420); ctx.rotate(sd * e * 0.4); ctx.scale(sc, sc);
        ctx.globalAlpha *= 1 - seg(rip, 0.55, 1);
        X.boil(ctx, sd > 0 ? 4 : 5, 0.5);
        ctx.beginPath();                                              // 이 반쪽만 (들쭉날쭉 찢긴 선)
        ctx.moveTo(sd * (cw / 2 + 30), -ch / 2 - 30);
        tear.forEach(([x, y]) => ctx.lineTo(x + sd * e * 4, y));
        ctx.lineTo(sd * (cw / 2 + 30), ch / 2 + 30); ctx.closePath(); ctx.clip();
        X.shadowed(ctx, () => { ctx.fillStyle = C.paper2; ctx.fillRect(-cw / 2, -ch / 2, cw, ch); }, { blur: 18, lift: 8 });
        ctx.strokeStyle = 'rgba(35,54,94,0.25)'; ctx.lineWidth = 3; ctx.strokeRect(-cw / 2 + 14, -ch / 2 + 14, cw - 28, ch - 28);
        X.text(ctx, v.num, 0, 85, { font: 'serif', size: 230, color: C.red });
        if (rip > 0) {                                               // 찢긴 흰 단면
          ctx.strokeStyle = '#fbf8f1'; ctx.lineWidth = 8; ctx.beginPath();
          tear.forEach(([x, y], j) => (j ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke();
        }
        ctx.restore();
      });
      if (rip <= 0) X.tape(ctx, cx, cy - ch / 2 * sc, 140, -0.04);
    }
    [[320, 1150, -0.06, v.c1, 31], [760, 1160, 0.05, v.c2, 32]].forEach(([x, y, rot, s, seed], i) => {
      X.card(ctx, x, y, 330, 170, rot, { k: K(age, two + i * 0.3, 0.3), seed, from: 1.6, inner: () => {
        X.text(ctx, s, -20, 22, { font: 'serif', size: 58, color: C.ink });
        X.text(ctx, '?', 120, 30, { font: 'hand', size: 96, color: C.red });
      } });
    });
  };

  // ---------------------------------------------------------------- 1989년 7월 말 시가총액 Top 10 장부
  function miniFlag(ctx, x, y, kind) {
    ctx.save(); ctx.translate(x, y);
    X.shadowed(ctx, () => { ctx.fillStyle = '#fbf8f1'; ctx.fillRect(-30, -20, 60, 40); }, { blur: 6, lift: 3 });
    if (kind === 'jp') { ctx.fillStyle = '#d8312c'; ctx.beginPath(); ctx.arc(0, 0, 12, 0, Math.PI * 2); ctx.fill(); }
    else if (kind === 'us') {
      for (let i = 0; i < 7; i++) { ctx.fillStyle = i % 2 ? '#fbf8f1' : '#c8343a'; ctx.fillRect(-30, -20 + i * (40 / 7), 60, 40 / 7 + 0.5); }
      ctx.fillStyle = '#2d4a86'; ctx.fillRect(-30, -20, 26, 20);
    } else { [['#c8343a', -20], ['#fbf8f1', -6.7], ['#2d4a86', 6.7]].forEach(([c, yy]) => { ctx.fillStyle = c; ctx.fillRect(-30, yy, 60, 13.4); }); }
    ctx.strokeStyle = 'rgba(35,54,94,0.5)'; ctx.lineWidth = 2; ctx.strokeRect(-30, -20, 60, 40);
    ctx.restore();
  }
  V.japan_top10 = (ctx, v, gage, t, b) => {
    const age = t - b.t0, l0 = A(v, 'list', 0.5), s7 = A(v, 'seven', 3.0);
    const rows = v.rows || [], n = rows.length, y0 = 575, dy = 58, step = Math.max(0.08, Math.min(0.2, (s7 - l0 - 0.2) / n));
    X.card(ctx, 540, 800, 820, 730, -0.012, { k: K(age, 0, 0.3), seed: 21, lines: false, inner: () => {
      X.text(ctx, v.head, 0, -300, { font: 'serif', size: 44, color: C.ink, maxW: 740 });
      ctx.fillStyle = C.ink; ctx.fillRect(-370, -278, 740, 3);
    } });
    const hk = seg(age, s7, s7 + 0.5);
    rows.forEach(([name, jp], i) => {
      const k = K(age, l0 + i * step, 0.18);
      if (k <= 0) return;
      const y = y0 + i * dy;
      ctx.save(); ctx.globalAlpha *= Math.min(1, k * 2) * (jp ? 1 : 1 - 0.55 * hk);
      if (jp && hk > 0) X.marker(ctx, 196, y - 12, 560, seg(age, s7 + i * 0.03, s7 + 0.3 + i * 0.03), { width: 44, alpha: 0.55 });
      X.text(ctx, String(i + 1), 205, y, { font: 'serif', size: 40, color: C.gray, align: 'right' });
      X.text(ctx, name, 236, y, { font: 'serif', size: 44, color: jp && hk > 0 ? C.red : C.ink, align: 'left', weight: 800 });
      miniFlag(ctx, 840, y - 14, jp ? 'jp' : (name.indexOf('셸') >= 0 ? 'nl' : 'us'));
      ctx.restore();
    });
    X.stamp(ctx, v.stamp, 790, 1255, 92, -0.14, seg(age, s7 + 0.45, s7 + 0.67), C.red);
  };

  // ---------------------------------------------------------------- 록펠러 센터 (아르데코 빌딩) + 깃발 바뀜 + items
  function tower(ctx, x, y, k) {                                    // (x, y) = 바닥 가운데. k = 아래에서 위로 그려진 정도
    const H = 540;
    ctx.save(); ctx.beginPath(); ctx.rect(x - 400, y - H * k - 120, 800, H * k + 130); ctx.clip();
    X.ink(ctx, { width: 4 });
    const slab = (w, h, top) => { ctx.fillStyle = '#ece4d2'; ctx.fillRect(x - w / 2, y - h, w, h - top); ctx.strokeRect(x - w / 2, y - h, w, h - top); };
    [[130, 300], [-130, 300]].forEach(([dx, h]) => { ctx.fillStyle = '#ddd3bf'; ctx.fillRect(x + dx - 70, y - h, 140, h); ctx.strokeRect(x + dx - 70, y - h, 140, h); });
    slab(260, H, 0); slab(220, H + 40, H); slab(170, H + 80, H + 40);
    ctx.strokeStyle = 'rgba(35,54,94,0.35)'; ctx.lineWidth = 3;               // 세로줄 (아르데코)
    for (let i = -4; i <= 4; i++) { ctx.beginPath(); ctx.moveTo(x + i * 26, y - H + 10); ctx.lineTo(x + i * 26, y - 20); ctx.stroke(); }
    ctx.fillStyle = 'rgba(35,54,94,0.18)';
    for (let yy = y - H + 40; yy < y - 60; yy += 36) for (let i = -4; i < 4; i++) ctx.fillRect(x + i * 26 + 6, yy, 14, 20);
    ctx.fillStyle = '#c9a54a'; ctx.fillRect(x - 60, y - 70, 120, 70); ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.strokeRect(x - 60, y - 70, 120, 70);  // 입구
    ctx.restore();
    return y - (H + 80);
  }
  function flag(ctx, x, y, jp, flip) {                              // 깃대 끝 (x, y), flip 0→1 이면 깃발이 뒤집히며 바뀜
    ctx.save(); X.ink(ctx, { width: 5 }); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - 130); ctx.stroke();
    const sx = Math.abs(Math.cos(flip * Math.PI)) || 0.02;
    ctx.translate(x, y - 125); ctx.scale(sx, 1);
    const showJp = flip > 0.5 ? jp : !jp, w = 120, h = 80, tw = (X.S.t || 0);
    const wave = (u) => Math.sin(u * 5 - tw * 4) * 5 * u;
    const band = (y0, y1, c) => { ctx.fillStyle = c; ctx.beginPath(); for (let i = 0; i <= 10; i++) ctx.lineTo(i * w / 10, y0 + wave(i / 10)); for (let i = 10; i >= 0; i--) ctx.lineTo(i * w / 10, y1 + wave(i / 10)); ctx.closePath(); ctx.fill(); };
    if (showJp) { band(0, h, '#fbf8f1'); ctx.fillStyle = '#d8312c'; ctx.beginPath(); ctx.arc(w / 2, h / 2 + wave(0.5), 22, 0, Math.PI * 2); ctx.fill(); }
    else { for (let i = 0; i < 7; i++) band(i * h / 7, (i + 1) * h / 7, i % 2 ? '#fbf8f1' : '#c8343a'); ctx.fillStyle = '#2d4a86'; ctx.fillRect(0, 0, 50, h * 4 / 7); }
    ctx.strokeStyle = 'rgba(35,54,94,0.6)'; ctx.lineWidth = 3; ctx.strokeRect(0, 0, w, h);
    ctx.restore();
  }
  V.japan_rock = (ctx, v, gage, t, b) => {
    const age = t - b.t0, rk = A(v, 'rock', 2.0), own = A(v, 'own', 3.0);
    X.text(ctx, '뉴욕 맨해튼', 300, 560, { font: 'hand', size: 50, color: C.gray, alpha: seg(age, 0.1, 0.4) });
    ctx.save(); ctx.globalAlpha *= 0.55; X.ink(ctx, { width: 3 }); ctx.fillStyle = '#d9d2c2';      // 뒤 빌딩들
    [[130, 1250, 120, 300], [300, 1250, 110, 230], [790, 1250, 110, 280], [950, 1250, 120, 340]].forEach(([x, y, w, h]) => { ctx.fillRect(x - w / 2, y - h, w, h); ctx.strokeRect(x - w / 2, y - h, w, h); });
    ctx.restore();
    const top = tower(ctx, 540, 1250, eo(seg(age, 0.05, Math.max(0.6, rk))));
    if (age > Math.max(0.6, rk) - 0.1) flag(ctx, 540, top, true, seg(age, own, own + 0.5));
    X.text(ctx, '록펠러 센터', 540, 1325, { font: 'serif', size: 56, color: C.ink, alpha: seg(age, rk, rk + 0.3) });
    if (age > own) X.dust(ctx, 600, top - 100, age - own - 0.25, { seed: 9, power: 0.6 });
    V.items(ctx, v, gage, t, b);
  };
})();
