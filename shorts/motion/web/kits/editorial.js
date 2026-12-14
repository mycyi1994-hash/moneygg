// kits/editorial.js — A안 디자인 키트: 신문·매거진 (종이·명조·빨간 도장)
'use strict';
M.ED = (() => {
  const INK = '#171512', RED = '#c8102e', GRAY = '#8b8478', RULE = '#cbbda6', PAPER = '#f3ede1', SUBINK = '#3d3830';
  const L = 70, R = 1010;
  function paper(ctx) {
    const img = M.cached('ed-paper', M.W, M.H, (c) => {
      c.fillStyle = PAPER; c.fillRect(0, 0, M.W, M.H);
      const g = c.createRadialGradient(M.W / 2, M.H * 0.45, 200, M.W / 2, M.H / 2, M.H * 0.8);
      g.addColorStop(0, 'rgba(255,252,244,0.7)'); g.addColorStop(1, 'rgba(160,135,100,0.28)');
      c.fillStyle = g; c.fillRect(0, 0, M.W, M.H);
      const im = c.getImageData(0, 0, M.W, M.H), r = M.rng(21);
      for (let i = 0; i < im.data.length; i += 4) {
        const n = (r() - 0.5) * 16;
        im.data[i] += n; im.data[i + 1] += n; im.data[i + 2] += n * 0.9;
      }
      c.putImageData(im, 0, 0);
      c.strokeStyle = 'rgba(120,100,70,0.06)'; c.lineWidth = 1;
      for (let i = 0; i < 260; i++) {
        const x = r() * M.W, y = r() * M.H, a = r() * Math.PI;
        c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * 30, y + Math.sin(a) * 30); c.stroke();
      }
      c.fillStyle = 'rgba(120,100,70,0.05)'; c.fillRect(M.W / 2 - 1, 0, 2, M.H);
    });
    ctx.drawImage(img, 0, 0);
  }
  const rule = (ctx, y, w = 2, col = INK) => { ctx.fillStyle = col; ctx.fillRect(L, y, R - L, w); };
  function masthead(ctx, no = 8, a = 1) {
    ctx.save(); ctx.globalAlpha *= a;
    rule(ctx, 92, 4); rule(ctx, 101, 1.5);
    M.text(ctx, '경제 타임랩스 · INFOGRAPHIC', L, 138, { size: 22, weight: 700, color: INK, ls: 3 });
    M.text(ctx, `제 ${no} 호 · 2026년 10월`, R, 138, { size: 22, weight: 600, color: GRAY, align: 'right', ls: 1 });
    rule(ctx, 156, 1.5);
    ctx.restore();
  }
  const kicker = (ctx, s, y, a = 1) => M.text(ctx, `■ ${s}`, L, y, { size: 26, weight: 800, color: RED, ls: 1, alpha: a });
  function headline(ctx, lines, y, size = 74, a = 1) {
    lines.forEach(([t, red], i) => M.text(ctx, t, L, y + i * size * 1.24, { fam: 'serif', weight: 800, size, color: red ? RED : INK, alpha: a, maxW: R - L }));
  }
  function stamp(ctx, text, sub, x, y, rot, a, flag, w = 380) {
    if (a <= 0) return;
    ctx.save();
    ctx.translate(x, y); ctx.rotate(rot);
    const sc = 1 + 0.6 * (1 - M.ease.outBack(Math.min(1, a * 1.4)));
    ctx.scale(sc, sc);
    ctx.globalAlpha *= Math.min(1, a * 1.5) * 0.92;
    const hw = w / 2;
    ctx.strokeStyle = RED; ctx.lineWidth = 7;
    ctx.beginPath(); ctx.roundRect(-hw, -78, w, 156, 14); ctx.stroke();
    ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.roundRect(-hw + 12, -66, w - 24, 132, 10); ctx.stroke();
    if (flag) M.flag(ctx, flag, -hw + 30, -36, 72, 54, { r: 4 });
    const tx = flag ? 30 : 0;
    M.text(ctx, text, tx, 6, { fam: 'serif', weight: 800, size: 60, color: RED, align: 'center', maxW: w - (flag ? 150 : 50) });
    M.text(ctx, sub, tx, 50, { size: 23, weight: 700, color: RED, align: 'center', ls: 1, maxW: w - (flag ? 150 : 50) });
    ctx.globalCompositeOperation = 'destination-out';
    const r = M.rng(7);
    for (let i = 0; i < 90; i++) { ctx.fillStyle = `rgba(0,0,0,${0.25 + r() * 0.5})`; ctx.fillRect(-hw + r() * w, -78 + r() * 156, 2 + r() * 7, 1 + r() * 3); }
    ctx.restore();
  }
  function numCols(ctx, cols, y, a = 1) {
    ctx.save(); ctx.globalAlpha *= a;
    rule(ctx, y, 1.5);
    cols.forEach(([lab, val, red], i) => {
      const x = L + i * ((R - L) / cols.length);
      if (i) { ctx.fillStyle = RULE; ctx.fillRect(x - 12, y + 22, 1.5, 130); }
      M.text(ctx, lab, x + 6, y + 50, { size: 22, weight: 700, color: GRAY });
      M.text(ctx, val, x + 6, y + 124, { fam: 'serif', weight: 800, size: 54, color: red ? RED : INK, tab: true, maxW: (R - L) / cols.length - 30 });
    });
    rule(ctx, y + 178, 1.5);
    ctx.restore();
  }
  const footer = (ctx, page, a = 1) => M.text(ctx, `— ${page} —`, M.W / 2, 1590, { fam: 'serif', weight: 700, size: 22, color: GRAY, align: 'center', alpha: a });
  // 표(연대표 등): rows = [[왼쪽, 가운데, 오른쪽, 빨강?]]
  function table(ctx, rows, y0, t, t0, o = {}) {
    const rh = o.rh || 84;
    rows.forEach(([a, b, c, red, flag], i) => {
      const yy = y0 + i * rh, ra = M.seg(t, t0 + i * 0.12, t0 + 0.3 + i * 0.12);
      ctx.save(); ctx.globalAlpha *= ra;
      M.text(ctx, a, L, yy, { fam: 'serif', weight: 800, size: o.size || 38, color: red ? RED : INK, tab: true });
      let bx = L + (o.col2 || 170);
      if (flag) { M.flag(ctx, flag, bx, yy - 32, 52, 39, { r: 4 }); bx += 70; }
      M.text(ctx, b, bx, yy, { fam: 'serif', weight: 700, size: o.size || 38, color: INK, maxW: (o.bw || 420) });
      ctx.strokeStyle = 'rgba(80,60,30,0.35)'; ctx.setLineDash([2, 7]); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(L + (o.dotFrom || 560), yy - 10); ctx.lineTo(R - (o.dotTo || 220), yy - 10); ctx.stroke(); ctx.setLineDash([]);
      M.text(ctx, c, R, yy, { size: o.csize || 30, weight: 800, color: red ? RED : INK, align: 'right' });
      rule(ctx, yy + 26, 1, RULE);
      ctx.restore();
    });
  }
  return { INK, RED, GRAY, RULE, PAPER, SUBINK, L, R, paper, rule, masthead, kicker, headline, stamp, numCols, footer, table };
})();
