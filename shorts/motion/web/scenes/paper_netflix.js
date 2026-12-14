// scenes/paper_netflix.js — 종이 콜라주 '블록버스터와 넷플릭스' 편 그림 (X.I 아이콘: netflix_store · netflix_vhs · netflix_disc · netflix_mailer)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, I = X.I;
  const def = (name, fn) => {
    I[name] = (ctx, x = 0, y = 0, s = 1, o = {}) => {
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { color: o.color || C.ink, width: 5 }); fn(ctx, o); ctx.restore();
    };
  };
  // 비디오 대여점 (o.sign 간판 글, o.closed 판자로 막힘)
  def('netflix_store', (c, o) => {
    c.fillStyle = '#f6f1e6'; c.fillRect(-170, -60, 340, 190); c.strokeRect(-170, -60, 340, 190);
    c.fillStyle = o.signFill || '#2f4f8f'; c.fillRect(-185, -130, 370, 70); c.strokeRect(-185, -130, 370, 70);
    X.text(c, o.sign || 'VIDEO', 0, -80, { font: 'serif', size: 46, color: '#ffd84a', maxW: 340 });
    for (let i = 0; i < 6; i++) { c.fillStyle = i % 2 ? '#e0383c' : '#ffd84a'; c.beginPath(); c.moveTo(-170 + i * 57, -60); c.lineTo(-113 + i * 57, -60); c.lineTo(-141 + i * 57, -30); c.closePath(); c.fill(); }
    c.fillStyle = 'rgba(120,170,220,0.35)'; c.fillRect(-150, -20, 170, 120); c.strokeRect(-150, -20, 170, 120);
    c.lineWidth = 3; for (let r = 0; r < 3; r++) for (let k = 0; k < 7; k++) { c.fillStyle = ['#e0383c', '#2f4f8f', '#5f8a4b', '#d9a53f'][(r + k) % 4]; c.fillRect(-142 + k * 23, -10 + r * 36, 16, 28); }
    c.lineWidth = 5; c.fillStyle = '#c9b49a'; c.fillRect(50, 0, 90, 130); c.strokeRect(50, 0, 90, 130);
    if (o.closed) {
      c.fillStyle = '#b08a5a'; c.strokeStyle = C.ink;
      [[-160, 10, 0.18], [-160, 60, -0.15], [40, 30, 0.2], [40, 80, -0.2]].forEach(([x, y, a]) => { c.save(); c.translate(x + 90, y); c.rotate(a); c.fillRect(-100, -14, 200, 28); c.strokeRect(-100, -14, 200, 28); c.restore(); });
    }
  });
  def('netflix_vhs', (c, o) => {
    c.fillStyle = '#2a2a2e'; c.fillRect(-110, -62, 220, 124); c.strokeRect(-110, -62, 220, 124);
    c.fillStyle = '#f6f1e6'; c.fillRect(-90, -50, 180, 44); c.strokeRect(-90, -50, 180, 44);
    if (o.label) X.text(c, o.label, 0, -18, { font: 'hand', size: 34, color: C.ink, maxW: 170 });
    c.fillStyle = '#55555c'; [[-50, 26], [50, 26]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 22, 0, Math.PI * 2); c.fill(); c.stroke(); });
    c.fillStyle = '#1d1d20'; c.fillRect(-26, 12, 52, 30);
  });
  def('netflix_disc', (c, o) => {
    const g = c.createLinearGradient(-80, -80, 80, 80);
    g.addColorStop(0, '#e9eef5'); g.addColorStop(0.5, '#c9d6ea'); g.addColorStop(1, '#f3e1f0');
    c.fillStyle = g; c.beginPath(); c.arc(0, 0, 80, 0, Math.PI * 2); c.fill(); c.stroke();
    c.fillStyle = '#f6f1e6'; c.beginPath(); c.arc(0, 0, 18, 0, Math.PI * 2); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.8)'; c.lineWidth = 6; c.beginPath(); c.arc(0, 0, 55, -2.4, -1.6); c.stroke();
  });
  // 빨간 우편 봉투 (DVD 가 살짝 보임)
  def('netflix_mailer', (c, o) => {
    I.netflix_disc(c, 60, -60, 0.8, {});
    c.fillStyle = o.fill || '#c8303a'; c.fillRect(-150, -60, 300, 150); c.strokeRect(-150, -60, 300, 150);
    c.lineWidth = 3; c.strokeStyle = 'rgba(255,255,255,0.6)'; c.beginPath(); c.moveTo(-150, -60); c.lineTo(0, 20); c.lineTo(150, -60); c.stroke();
    if (o.label) X.text(c, o.label, 0, 70, { font: 'serif', size: 40, color: '#ffffff', maxW: 270 });
  });
})();
