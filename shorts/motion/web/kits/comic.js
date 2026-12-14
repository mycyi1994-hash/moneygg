// kits/comic.js — D안 디자인 키트: 웹툰 액션 (굵은 먹선·집중선·효과음 글자·말풍선·하프톤)
'use strict';
M.CMX = (() => {
  const INK = '#111111', PAPER = '#fffdf3', YEL = '#ffd600', ORG = '#ff8a00', RED = '#ff2e3a', BLUE = '#1e6bff',
    CYAN = '#29c6ff', PINK = '#ff4fa3', GREEN = '#19c37d', NAVY = '#1b2a6b', GOLD = '#ffc21a';
  const TAU = Math.PI * 2;

  // 하프톤 점 (아래로 갈수록 진하게)
  function halftone() {
    return M.cached('cmx-halftone', M.W, M.H, (c) => {
      c.fillStyle = '#000';
      const s = 24;
      for (let y = 0; y < M.H + s; y += s) {
        for (let x = 0; x < M.W + s; x += s) {
          const ox = (Math.floor(y / s) % 2) * (s / 2);
          const f = Math.pow(y / M.H, 1.6);
          const r = 1.2 + 7.5 * f;
          c.beginPath(); c.arc(x + ox, y, r, 0, TAU); c.fill();
        }
      }
    });
  }
  // 배경: 단색 + 회전 빛줄기 + 하프톤
  function bg(ctx, t, o = {}) {
    const col = o.color || YEL;
    ctx.fillStyle = col; ctx.fillRect(-60, -60, M.W + 120, M.H + 120);
    M.FX.rays(ctx, o.cx == null ? M.W / 2 : o.cx, o.cy == null ? 860 : o.cy, t, {
      n: o.rays || 22, color: o.rayColor || 'rgba(255,255,255,0.28)', speed: o.raySpeed == null ? 0.12 : o.raySpeed, duty: 0.5,
    });
    ctx.save(); ctx.globalAlpha = o.dots == null ? 0.10 : o.dots; ctx.drawImage(halftone(), 0, 0); ctx.restore();
  }
  // 만화 컷: 딱딱한 그림자 + 흰 바탕 + 굵은 테두리. inside(ctx) 는 컷 안을 그림(잘림)
  function panel(ctx, x, y, w, h, o = {}, inside) {
    ctx.save();
    if (o.rot) { ctx.translate(x + w / 2, y + h / 2); ctx.rotate(o.rot); ctx.translate(-(x + w / 2), -(y + h / 2)); }
    const sh = o.shadow == null ? 14 : o.shadow;
    if (sh) { ctx.fillStyle = INK; ctx.fillRect(x + sh, y + sh, w, h); }
    ctx.fillStyle = o.fill || PAPER; ctx.fillRect(x, y, w, h);
    if (inside) { ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); inside(ctx); ctx.restore(); }
    ctx.lineWidth = o.lw || 8; ctx.strokeStyle = INK; ctx.strokeRect(x, y, w, h);
    ctx.restore();
  }
  // 내레이션 박스 (노란 사각형)
  function caption(ctx, s, x, y, o = {}) {
    const size = o.size || 44, lines = String(s).split('\n');
    const tw = Math.max(...lines.map((l) => M.measure(ctx, l, { size, weight: 900 }))) + size * 1.1;
    const lh = size * 1.25, th = lines.length * lh + size * 0.55;
    const x0 = o.align === 'center' ? x - tw / 2 : x, y0 = y - th / 2;
    ctx.save();
    ctx.translate(x0 + tw / 2, y0 + th / 2); ctx.rotate(o.rot || 0); ctx.translate(-(x0 + tw / 2), -(y0 + th / 2));
    ctx.fillStyle = INK; ctx.fillRect(x0 + 9, y0 + 9, tw, th);
    ctx.fillStyle = o.fill || '#fff'; ctx.fillRect(x0, y0, tw, th);
    ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.strokeRect(x0, y0, tw, th);
    lines.forEach((l, i) => M.text(ctx, l, x0 + tw / 2, y0 + size * 0.28 + lh * i + size * 0.95, { size, weight: 900, color: o.color || INK, align: 'center' }));
    ctx.restore();
    return { w: tw, h: th };
  }
  // 말풍선 (꼬리: tx,ty 방향)
  function bubble(ctx, s, x, y, o = {}) {
    const size = o.size || 42, lines = String(s).split('\n');
    const tw = Math.max(...lines.map((l) => M.measure(ctx, l, { size, weight: 900 }))) + size * 1.6;
    const lh = size * 1.22, th = lines.length * lh + size * 0.9;
    const x0 = x - tw / 2, y0 = y - th / 2;
    const tx = o.tx == null ? x - tw * 0.2 : o.tx, ty = o.ty == null ? y0 + th + 70 : o.ty;
    ctx.save();
    const path = () => {
      ctx.beginPath();
      ctx.roundRect(x0, y0, tw, th, Math.min(th / 2, 60));
      const bx = M.clamp(tx, x0 + 50, x0 + tw - 50);
      const by = ty > y ? y0 + th - 4 : y0 + 4;
      ctx.moveTo(bx - 34, by); ctx.lineTo(tx, ty); ctx.lineTo(bx + 30, by);
    };
    ctx.translate(8, 8); path(); ctx.fillStyle = INK; ctx.fill(); ctx.translate(-8, -8);
    path(); ctx.fillStyle = o.fill || '#fff'; ctx.fill();
    ctx.lineWidth = 7; ctx.lineJoin = 'round'; ctx.strokeStyle = INK; ctx.stroke();
    // 꼬리 이음새 지우기
    ctx.beginPath(); ctx.roundRect(x0 + 4, y0 + 4, tw - 8, th - 8, Math.min(th / 2, 56)); ctx.fillStyle = o.fill || '#fff'; ctx.fill();
    lines.forEach((l, i) => M.text(ctx, l, x, y0 + size * 0.45 + lh * i + size * 0.92, { size, weight: 900, color: o.color || INK, align: 'center' }));
    ctx.restore();
  }
  // 폭발 별 (가시 모양)
  function boomPath(ctx, x, y, r, spikes, rot, seed) {
    const rnd = M.rng(seed || 4);
    ctx.beginPath();
    for (let i = 0; i < spikes * 2; i++) {
      const a = rot + (i / (spikes * 2)) * TAU;
      const rad = i % 2 ? r * (0.6 + 0.12 * rnd()) : r * (0.92 + 0.16 * rnd());
      ctx.lineTo(x + Math.cos(a) * rad, y + Math.sin(a) * rad);
    }
    ctx.closePath();
  }
  function boom(ctx, x, y, r, o = {}) {
    if (r <= 2) return;
    const sp = o.spikes || 16, rot = o.rot || 0;
    ctx.save();
    ctx.lineJoin = 'miter';
    ctx.translate(10, 10); boomPath(ctx, x, y, r, sp, rot, o.seed); ctx.fillStyle = INK; ctx.fill(); ctx.translate(-10, -10);
    boomPath(ctx, x, y, r, sp, rot, o.seed); ctx.fillStyle = o.fill || RED; ctx.fill();
    ctx.lineWidth = o.lw || 9; ctx.strokeStyle = INK; ctx.stroke();
    if (o.inner !== false) { boomPath(ctx, x, y, r * 0.72, sp, rot + 0.2, (o.seed || 4) + 1); ctx.fillStyle = o.fill2 || YEL; ctx.fill(); }
    ctx.restore();
  }
  // 효과음 글자 (쾅! 펑!) — 흰 외곽 + 검은 먹선 + 그라데이션
  function sfx(ctx, s, x, y, size, age, o = {}) {
    if (age < 0) return;
    const life = o.life || 1.1;
    if (age > life) return;
    const sc = M.ease.outBack(M.seg(age, 0, 0.16)) * (1 + 0.08 * Math.sin(age * 30) * Math.exp(-age * 6));
    const a = 1 - M.seg(age, life - 0.2, life);
    ctx.save(); ctx.globalAlpha *= a;
    ctx.translate(x, y); ctx.rotate(o.rot == null ? -0.12 : o.rot); ctx.scale(sc, sc);
    const base = { fam: 'title', size, align: 'center' };
    M.text(ctx, s, 0, size * 0.36, { ...base, color: '#fff', stroke: { color: '#fff', width: size * 0.34 } });
    M.text(ctx, s, 0, size * 0.36, { ...base, color: INK, stroke: { color: INK, width: size * 0.18 } });
    M.text(ctx, s, 0, size * 0.36, { ...base, grad: o.grad || ['#fff36b', '#ff8a00', '#ff2e3a'] });
    ctx.restore();
  }
  // 만화 제목 (굵은 먹선 + 딱딱한 그림자)
  function title(ctx, s, x, y, o = {}) {
    const size = o.size || 80;
    const base = { fam: 'title', size, align: o.align || 'center', maxW: o.maxW || 980 };
    M.text(ctx, s, x + size * 0.06, y + size * 0.07, { ...base, color: INK, stroke: { color: INK, width: size * 0.16 } });
    M.text(ctx, s, x, y, { ...base, color: o.color || '#fff', grad: o.grad, stroke: { color: INK, width: size * 0.13 } });
  }
  // 검은 꼬리표
  function tag(ctx, s, x, y, o = {}) {
    const size = o.size || 34;
    const tw = M.measure(ctx, s, { size, weight: 900 }) + size * 1.0, th = size * 1.6;
    const x0 = o.align === 'center' ? x - tw / 2 : o.align === 'right' ? x - tw : x;
    ctx.save();
    ctx.translate(x0 + tw / 2, y); ctx.rotate(o.rot == null ? -0.04 : o.rot); ctx.translate(-(x0 + tw / 2), -y);
    ctx.fillStyle = o.bg || INK; ctx.fillRect(x0, y - th / 2, tw, th);
    if (o.border) { ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.strokeRect(x0, y - th / 2, tw, th); }
    M.text(ctx, s, x0 + tw / 2, y + size * 0.36, { size, weight: 900, color: o.color || '#fff', align: 'center' });
    ctx.restore();
    return tw;
  }
  // 굵은 막대 (비교용)
  function bar(ctx, x, y, w, h, ratio, o = {}) {
    ctx.save();
    ctx.fillStyle = INK; ctx.fillRect(x + 7, y + 7, w, h);
    ctx.fillStyle = o.empty || '#fff'; ctx.fillRect(x, y, w, h);
    const fw = w * M.clamp(ratio);
    if (fw > 0) {
      ctx.fillStyle = o.fill || RED; ctx.fillRect(x, y, fw, h);
      ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fillRect(x, y + 6, fw, h * 0.22);
    }
    ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.strokeRect(x, y, w, h);
    ctx.restore();
  }
  // 원형 국기 배지 (굵은 테두리)
  function flagBadge(ctx, code, x, y, r, o = {}) {
    ctx.save();
    ctx.beginPath(); ctx.arc(x + 6, y + 6, r, 0, TAU); ctx.fillStyle = INK; ctx.fill();
    ctx.restore();
    M.flag(ctx, code, x - r, y - r, r * 2, r * 2, { shape: '1x1', circle: true, alpha: o.alpha });
    ctx.save(); ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.lineWidth = o.lw || 6; ctx.strokeStyle = INK; ctx.stroke(); ctx.restore();
  }
  // 가발 (마네킹 머리 + 곱슬머리)
  function wig(ctx, x, y, s = 1, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.lineWidth = 6; ctx.strokeStyle = INK;
    ctx.beginPath(); ctx.ellipse(0, 18, 62, 76, 0, 0, TAU); ctx.fillStyle = '#f2d6b8'; ctx.fill(); ctx.stroke();
    const col = o.color || '#5a3418';
    ctx.fillStyle = col;
    const pts = [];
    for (let i = 0; i <= 12; i++) { const a = Math.PI * 1.02 + (i / 12) * Math.PI * 0.96; pts.push([Math.cos(a) * 66, Math.sin(a) * 62 - 6]); }
    pts.push([78, 30], [70, 70], [-70, 70], [-78, 30]);
    pts.forEach(([px, py]) => { ctx.beginPath(); ctx.arc(px, py, 30, 0, TAU); ctx.fill(); ctx.stroke(); });
    pts.forEach(([px, py]) => { ctx.beginPath(); ctx.arc(px, py, 26, 0, TAU); ctx.fill(); });
    ctx.beginPath(); ctx.ellipse(0, 30, 44, 46, 0, 0, TAU); ctx.fillStyle = '#f2d6b8'; ctx.fill();
    ctx.restore();
  }
  // 반도체 칩
  function chip(ctx, x, y, s = 1, label = 'CHIP') {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.fillStyle = '#e0a020'; ctx.strokeStyle = INK; ctx.lineWidth = 4;
    for (let i = 0; i < 6; i++) {
      const o = -62 + i * 25;
      [[o, -100, 14, 26], [o, 74, 14, 26], [-100, o, 26, 14], [74, o, 26, 14]].forEach(([a, b, w, h]) => { ctx.fillRect(a, b, w, h); ctx.strokeRect(a, b, w, h); });
    }
    ctx.fillStyle = INK; ctx.fillRect(-86 + 8, -86 + 8, 172, 172);
    ctx.fillStyle = '#2b2f3a'; ctx.fillRect(-86, -86, 172, 172);
    ctx.lineWidth = 7; ctx.strokeRect(-86, -86, 172, 172);
    ctx.strokeStyle = '#4a5468'; ctx.lineWidth = 3; ctx.strokeRect(-60, -60, 120, 120);
    M.text(ctx, label, 0, 14, { fam: 'title', size: 40, color: '#ffffff', align: 'center', maxW: 140 });
    ctx.restore();
  }
  // 회사 배지 (실제 로고 대신 색 원 + 이름)
  function coBadge(ctx, x, y, r, name, color, o = {}) {
    ctx.save();
    ctx.beginPath(); ctx.arc(x + 8, y + 8, r, 0, TAU); ctx.fillStyle = INK; ctx.fill();
    ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fillStyle = color; ctx.fill();
    ctx.lineWidth = o.lw || 7; ctx.strokeStyle = INK; ctx.stroke();
    ctx.globalAlpha *= 0.25; ctx.beginPath(); ctx.ellipse(x - r * 0.3, y - r * 0.4, r * 0.45, r * 0.22, -0.4, 0, TAU); ctx.fillStyle = '#fff'; ctx.fill();
    ctx.restore();
    M.text(ctx, name, x, y + r * 0.13, { fam: 'title', size: o.size || r * 0.42, color: '#fff', align: 'center', maxW: r * 1.7, stroke: { color: INK, width: (o.size || r * 0.42) * 0.14 } });
  }
  return { INK, PAPER, YEL, ORG, RED, BLUE, CYAN, PINK, GREEN, NAVY, GOLD, bg, halftone, panel, caption, bubble, boom, boomPath, sfx, title, tag, bar, flagBadge, wig, chip, coBadge };
})();
