// kits/arcade.js — C안 디자인 키트: 레이싱/아케이드 (네온·픽셀 HUD·글리치)
'use strict';
M.ARC = (() => {
  const CYAN = '#2de2ff', MAG = '#ff2bd6', YEL = '#ffd400', RED = '#ff3355', GREEN = '#39ff88', BG0 = '#0b0820', BG1 = '#1b0f3a';
  function bg(ctx, t) {
    const g = ctx.createLinearGradient(0, 0, 0, M.H);
    g.addColorStop(0, BG0); g.addColorStop(1, BG1);
    ctx.fillStyle = g; ctx.fillRect(0, 0, M.W, M.H);
    // 원근 네온 격자 (바닥)
    ctx.save();
    ctx.strokeStyle = M.rgba(MAG, 0.35); ctx.lineWidth = 2;
    const hy = 1150;
    for (let i = -12; i <= 12; i++) { ctx.beginPath(); ctx.moveTo(M.W / 2 + i * 20, hy); ctx.lineTo(M.W / 2 + i * 260, M.H); ctx.stroke(); }
    const off = (t * 0.6) % 1;
    for (let j = 0; j < 14; j++) {
      const f = (j + off) / 14, y = hy + (M.H - hy) * f * f;
      ctx.globalAlpha = f; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(M.W, y); ctx.stroke();
    }
    ctx.restore();
    // 지평선 태양
    const sg = ctx.createLinearGradient(0, hy - 260, 0, hy);
    sg.addColorStop(0, '#ffd400'); sg.addColorStop(1, '#ff2bd6');
    ctx.save(); ctx.globalAlpha = 0.5; ctx.fillStyle = sg;
    ctx.beginPath(); ctx.arc(M.W / 2, hy, 260, Math.PI, 0); ctx.fill();
    ctx.globalAlpha = 1; ctx.fillStyle = BG1;
    for (let k = 0; k < 7; k++) ctx.fillRect(M.W / 2 - 262, hy - 30 - k * 34, 524, 6 + k);
    ctx.restore();
  }
  function scanlines(ctx) {
    const img = M.cached('arc-scan', M.W, M.H, (c) => {
      c.fillStyle = 'rgba(0,0,0,0.18)';
      for (let y = 0; y < M.H; y += 4) c.fillRect(0, y, M.W, 2);
    });
    ctx.drawImage(img, 0, 0);
  }
  function hudBox(ctx, x, y, w, h, col, a = 1) {
    ctx.save(); ctx.globalAlpha *= a;
    ctx.fillStyle = 'rgba(8,6,24,0.84)'; ctx.fillRect(x, y, w, h);
    ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.shadowColor = col; ctx.shadowBlur = 14;
    ctx.strokeRect(x + 2, y + 2, w - 4, h - 4);
    ctx.restore();
  }
  const px = (ctx, s, x, y, o = {}) => M.text(ctx, s, x, y, { fam: 'pixel', weight: 700, ...o });
  function glitch(ctx, s, x, y, size, a = 1, o = {}) {
    px(ctx, s, x - 5, y, { size, color: MAG, align: o.align || 'center', alpha: a * 0.9 });
    px(ctx, s, x + 5, y, { size, color: CYAN, align: o.align || 'center', alpha: a * 0.9 });
    px(ctx, s, x, y, { size, color: o.color || '#ffffff', align: o.align || 'center', alpha: a });
  }
  function segBar(ctx, x, y, w, h, ratio, col, n = 24) {
    const sw = w / n;
    for (let i = 0; i < n; i++) {
      const on = i / n < ratio;
      ctx.fillStyle = on ? col : 'rgba(255,255,255,0.12)';
      if (on) { ctx.shadowColor = col; ctx.shadowBlur = 10; } else ctx.shadowBlur = 0;
      ctx.fillRect(x + i * sw + 2, y, sw - 4, h);
    }
    ctx.shadowBlur = 0;
  }
  function burst(ctx, x, y, r, col, a, n = 14) {
    if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y);
    ctx.fillStyle = col;
    for (let i = 0; i < n; i++) {
      ctx.rotate((Math.PI * 2) / n);
      ctx.fillRect(r * 0.55, -4, r * 0.45, 8);
    }
    ctx.restore();
  }
  function checker(ctx, y, a = 1) {
    ctx.save(); ctx.globalAlpha *= a;
    for (let i = 0; i < 27; i++) for (let j = 0; j < 2; j++) { ctx.fillStyle = (i + j) % 2 ? '#000' : '#fff'; ctx.fillRect(i * 40, y + j * 40, 40, 40); }
    ctx.restore();
  }
  return { CYAN, MAG, YEL, RED, GREEN, BG0, BG1, bg, scanlines, hudBox, px, glitch, segBar, burst, checker };
})();
