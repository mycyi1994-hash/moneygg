// scenes/paper_southsea.js — 종이 콜라주 '1720 남해 거품과 뉴턴' 편에만 쓰는 그림 (M.PAPER.I 에 'southsea_' 아이콘으로 등록)
// 장면은 items 로 짜고(shorts/motion/eps/southsea.py), 여기엔 공통 아이콘에 없는 그림만: 두루마리 법 문서 · 선물 상자 ·
// 가이 병원 · 깃펜 · 청약서
'use strict';
(() => {
  const X = M.PAPER, C = X.C, PI2 = Math.PI * 2;
  const reg = (name, fn) => {
    X.I[name] = (ctx, x = 0, y = 0, s = 1, o = {}) => {
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { color: o.color || C.ink, width: o.width || 5 });
      fn(ctx, o); ctx.restore();
    };
  };
  // 두루마리 법 문서: o.label 제목 · o.sub 아래 글 · 빨간 밀랍 봉인
  reg('southsea_scroll', (c, o) => {
    const w = o.w || 320, h = o.h || 400;
    X.shadowed(c, () => { c.fillStyle = '#f1e4c3'; c.fillRect(-w / 2, -h / 2, w, h); }, { blur: 16 });
    c.strokeRect(-w / 2, -h / 2, w, h);
    const g = c.createLinearGradient(0, -h / 2, 0, h / 2);
    g.addColorStop(0, 'rgba(150,115,50,0.18)'); g.addColorStop(0.5, 'rgba(150,115,50,0)'); g.addColorStop(1, 'rgba(150,115,50,0.18)');
    c.fillStyle = g; c.fillRect(-w / 2, -h / 2, w, h);
    [-h / 2, h / 2].forEach((yy) => {
      c.fillStyle = '#e2cf9f'; c.beginPath(); c.roundRect(-w / 2 - 26, yy - 22, w + 52, 44, 22); c.fill(); c.stroke();
      [-w / 2 - 26, w / 2 + 26].forEach((xx) => { c.beginPath(); c.ellipse(xx, yy, 11, 22, 0, 0, PI2); c.fillStyle = '#cdb781'; c.fill(); c.stroke(); });
    });
    X.text(c, o.label || 'ACT', 0, -h / 2 + 92, { font: 'serif', size: o.size || 52, color: C.ink, maxW: w - 40 });
    c.fillStyle = 'rgba(35,54,94,0.3)';
    for (let i = 0; i < 6; i++) c.fillRect(-w / 2 + 36, -h / 2 + 130 + i * 30, w - 72 - (i === 5 ? 100 : 0), 7);
    if (o.sub) X.text(c, o.sub, -30, h / 2 - 50, { font: 'hand', size: o.ss || 40, color: C.gray, maxW: w - 120 });
    c.fillStyle = C.red; c.beginPath(); c.arc(w / 2 - 58, h / 2 - 66, 34, 0, PI2); c.fill();
    c.strokeStyle = 'rgba(120,20,30,0.6)'; c.lineWidth = 3; c.beginPath(); c.arc(w / 2 - 58, h / 2 - 66, 22, 0, PI2); c.stroke();
  });
  // 선물 상자 (리본)
  reg('southsea_gift', (c, o) => {
    c.fillStyle = o.fill || '#c64b5f';
    c.fillRect(-80, -40, 160, 120); c.strokeRect(-80, -40, 160, 120);
    c.fillRect(-92, -72, 184, 36); c.strokeRect(-92, -72, 184, 36);
    c.fillStyle = o.ribbon || '#f2c94c'; c.fillRect(-14, -72, 28, 152); c.strokeRect(-14, -72, 28, 152);
    c.beginPath(); c.ellipse(-30, -88, 30, 16, -0.4, 0, PI2); c.fill(); c.stroke();
    c.beginPath(); c.ellipse(30, -88, 30, 16, 0.4, 0, PI2); c.fill(); c.stroke();
    if (o.label) X.text(c, o.label, 0, 40, { font: 'hand', size: o.size || 40, color: '#fff', maxW: 140 });
  });
  // 병원 건물 (지붕 박공 + 기둥 + 간판)
  reg('southsea_hospital', (c, o) => {
    c.fillStyle = o.fill || 'rgba(246,241,230,0.97)';
    c.beginPath(); c.moveTo(-170, -60); c.lineTo(0, -130); c.lineTo(170, -60); c.closePath(); c.fill(); c.stroke();
    c.fillRect(-160, -60, 320, 190); c.strokeRect(-160, -60, 320, 190);
    c.fillStyle = 'rgba(35,54,94,0.22)';
    for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) { if (r === 1 && (i === 2 || i === 3)) continue; c.fillRect(-140 + i * 48, -40 + r * 70, 26, 40); }
    c.fillStyle = o.door || '#7a5232'; c.fillRect(-28, 66, 56, 64); c.strokeRect(-28, 66, 56, 64);
    X.text(c, o.label || 'HOSPITAL', 0, -76, { font: 'serif', size: o.size || 30, color: C.ink, maxW: 170 });
  });
  // 깃펜 (펜촉이 0,0)
  reg('southsea_quill', (c, o) => {
    c.save(); c.rotate(o.rot == null ? -0.6 : o.rot);
    c.fillStyle = o.fill || '#f6f1e6';
    c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(10, -60, 6, -180); c.quadraticCurveTo(40, -120, 24, -40); c.closePath(); c.fill(); c.stroke();
    c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(-26, -100, 6, -180); c.quadraticCurveTo(-10, -100, 2, -30); c.closePath(); c.fill(); c.stroke();
    c.lineWidth = 3; c.beginPath(); c.moveTo(0, 0); c.lineTo(8, -190); c.stroke();
    c.fillStyle = C.ink; c.beginPath(); c.moveTo(-3, 0); c.lineTo(3, 0); c.lineTo(2, -16); c.lineTo(-2, -16); c.closePath(); c.fill();
    c.restore();
  });
})();
