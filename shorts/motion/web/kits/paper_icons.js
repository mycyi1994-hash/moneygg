// kits/paper_icons.js — 종이 콜라주용 선 그림 아이콘 모음 (M.PAPER.I)
// I.이름(ctx, x, y, s, o) : (x, y) 가운데, 크기 s=1 이면 대략 200px 상자. o.color(선) · o.fill(채움) + 아이콘별 옵션.
// building·tower 는 (x, y) 가 바닥 가운데. 움직이는 것(연기·불꽃·시계·불똥)은 X.S.t 로 저절로 움직임.
'use strict';
(() => {
  const X = M.PAPER, C = X.C, PI2 = Math.PI * 2;
  const I = {};
  const def = (name, fn) => {
    I[name] = (ctx, x = 0, y = 0, s = 1, o = {}) => {
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
      X.ink(ctx, { color: o.color || C.ink, width: o.width || 5 });
      fn(ctx, o); ctx.restore();
    };
  };
  const circ = (c, x, y, r) => { c.beginPath(); c.arc(x, y, r, 0, PI2); };
  const poly = (c, pts) => { c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); };
  const fs = (c) => { c.fill(); c.stroke(); };
  const T = () => X.S.t || 0;

  // ---------------------------------------------------------------- 사람·건물
  def('person', (c, o) => {
    c.fillStyle = o.fill || 'rgba(35,54,94,0.14)';
    circ(c, 0, -62, 36); fs(c);
    c.beginPath(); c.moveTo(-66, 96); c.quadraticCurveTo(-64, -12, 0, -12); c.quadraticCurveTo(64, -12, 66, 96); c.closePath(); fs(c);
    if (o.tie) { c.fillStyle = C.red; poly(c, [[-9, -10], [9, -10], [6, 40], [0, 52], [-6, 40]]); c.fill(); }
    if (o.hat) { c.fillStyle = C.ink; c.fillRect(-30, -134, 60, 46); c.fillRect(-50, -92, 100, 10); }
    if (o.sad) { c.lineWidth = 3; c.beginPath(); c.arc(0, -46, 12, -2.6, -0.5); c.stroke(); }
  });
  def('house', (c, o) => {
    c.fillStyle = o.fill || 'rgba(246,241,230,0.95)';
    poly(c, [[-70, 90], [-70, -10], [0, -80], [70, -10], [70, 90]]); fs(c);
    c.strokeRect(-46, 6, 32, 30); c.strokeRect(14, 6, 32, 30);
    c.fillStyle = o.door || C.pink; c.fillRect(-14, 44, 28, 46); c.strokeRect(-14, 44, 28, 46);
  });
  def('bank', (c, o) => {
    c.fillStyle = o.fill || 'rgba(246,241,230,0.95)';
    poly(c, [[-124, -40], [0, -112], [124, -40]]); fs(c);
    c.fillRect(-124, -40, 248, 18); c.strokeRect(-124, -40, 248, 18);
    for (let i = 0; i < 4; i++) { const x = -96 + i * 64; c.fillRect(x - 13, -22, 26, 104); c.strokeRect(x - 13, -22, 26, 104); }
    c.fillRect(-132, 82, 264, 16); c.strokeRect(-132, 82, 264, 16); c.fillRect(-142, 98, 284, 16); c.strokeRect(-142, 98, 284, 16);
    if (o.label) X.text(c, o.label, 0, -54, { font: 'serif', size: o.size || 30, color: o.color || C.ink, maxW: 150 });
  });
  def('factory', (c, o) => {
    c.fillStyle = o.fill || 'rgba(246,241,230,0.95)';
    poly(c, [[-130, 90], [-130, -10], [-80, -50], [-80, -10], [-30, -50], [-30, -10], [20, -50], [20, -10], [80, -10], [80, -112], [110, -112], [110, 90]]); fs(c);
    for (let i = 0; i < 4; i++) c.strokeRect(-117 + i * 50, 22, 30, 30);
    if (o.dead) {                                                     // 문 닫은 공장: 판자 X
      c.strokeStyle = C.red; c.lineWidth = 6; c.beginPath(); c.moveTo(-110, 10); c.lineTo(60, 80); c.moveTo(60, 10); c.lineTo(-110, 80); c.stroke();
    } else {
      c.fillStyle = 'rgba(120,115,105,0.35)';
      for (let i = 0; i < 4; i++) { const u = (T() * 0.45 + i / 4) % 1; circ(c, 95 + u * 60, -132 - u * 120, 14 + u * 26); c.fill(); }
    }
  });
  def('building', (c, o) => {                                         // 빌딩 (바닥 가운데 기준)
    const w = o.w || 120, h = o.h || 300;
    c.fillStyle = o.fill || 'rgba(246,241,230,0.95)'; c.fillRect(-w / 2, -h, w, h); c.strokeRect(-w / 2, -h, w, h);
    c.fillStyle = o.win || 'rgba(35,54,94,0.22)';
    for (let y = -h + 18; y < -26; y += 34) for (let x = -w / 2 + 14; x < w / 2 - 22; x += 30) c.fillRect(x, y, 18, 20);
    if (o.top) { c.beginPath(); c.moveTo(0, -h); c.lineTo(0, -h - 50); c.stroke(); }
  });
  def('tower', (c, o) => {                                            // 철탑 (바닥 가운데 기준, 높이 360)
    c.fillStyle = o.fill || 'rgba(224,56,60,0.25)';
    poly(c, [[-80, 0], [-12, -330], [12, -330], [80, 0]]); fs(c);
    c.lineWidth = 3;
    for (let i = 1; i < 8; i++) { const y = -i * 40, hw = 80 - i * 8.5; c.beginPath(); c.moveTo(-hw, y); c.lineTo(hw, y - 40); c.moveTo(hw, y); c.lineTo(-hw, y - 40); c.stroke(); }
    c.fillStyle = o.deck || '#f6f1e6'; c.lineWidth = 5; c.fillRect(-42, -150, 84, 20); c.strokeRect(-42, -150, 84, 20); c.fillRect(-24, -260, 48, 16); c.strokeRect(-24, -260, 48, 16);
    c.beginPath(); c.moveTo(0, -330); c.lineTo(0, -380); c.stroke();
  });
  def('ship', (c, o) => {                                             // 돛배
    const t = T();
    c.translate(0, Math.sin(t * 2) * 4);
    c.fillStyle = o.fill || 'rgba(205,180,140,0.55)';
    c.beginPath(); c.moveTo(-150, 20); c.lineTo(150, 20); c.quadraticCurveTo(120, 80, 90, 84); c.lineTo(-100, 84); c.quadraticCurveTo(-130, 70, -150, 20); c.closePath(); fs(c);
    [[-60, -170], [30, -200], [110, -120]].forEach(([mx, top]) => { c.beginPath(); c.moveTo(mx, 20); c.lineTo(mx, top); c.stroke(); });
    c.fillStyle = 'rgba(246,241,230,0.95)';
    [[-60, -160, 70, 120], [30, -190, 84, 150], [110, -110, 56, 90]].forEach(([mx, top, w, h]) => {
      c.beginPath(); c.moveTo(mx - w / 2, top); c.quadraticCurveTo(mx, top + h * 0.5, mx - w / 2, top + h); c.lineTo(mx + w / 2, top + h);
      c.quadraticCurveTo(mx + w * 0.8, top + h * 0.5, mx + w / 2, top); c.closePath(); fs(c);
    });
    if (o.flag) { c.fillStyle = o.flag; c.fillRect(30, -200, 44, 26); }
    c.lineWidth = 3;
    for (let k = 0; k < 2; k++) {
      c.beginPath();
      for (let i = -200; i <= 200; i += 10) { const yy = 104 + k * 22 + Math.sin(i / 22 + t * 3 + k) * 6; i === -200 ? c.moveTo(i, yy) : c.lineTo(i, yy); }
      c.stroke();
    }
  });

  // ---------------------------------------------------------------- 돈
  def('coin', (c, o) => {
    c.fillStyle = o.fill || '#e9c46a'; circ(c, 0, 0, 60); fs(c);
    c.lineWidth = 3; circ(c, 0, 0, 46); c.stroke();
    X.text(c, o.sym || '$', 0, 22, { font: 'serif', size: o.size || 62, color: o.color || C.ink, maxW: 80 });
  });
  def('coins', (c, o) => {
    const n = o.n || 5;
    for (let i = 0; i < n; i++) { c.fillStyle = o.fill || '#e9c46a'; c.beginPath(); c.ellipse(0, 40 - i * 18, 60, 18, 0, 0, PI2); fs(c); }
  });
  def('note', (c, o) => {                                             // 지폐 (o.label 금액 · o.sub 아래 작은 글 · o.fill 색)
    const w = o.w || 280, h = o.h || 130;
    c.fillStyle = o.fill || '#c9d8b4'; c.fillRect(-w / 2, -h / 2, w, h); c.strokeRect(-w / 2, -h / 2, w, h);
    c.lineWidth = 2.5; c.strokeRect(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24);
    c.fillStyle = 'rgba(35,54,94,0.12)'; c.beginPath(); c.ellipse(0, 0, h * 0.3, h * 0.34, 0, 0, PI2); c.fill(); c.stroke();
    circ(c, 0, -h * 0.08, h * 0.11); c.stroke();
    c.beginPath(); c.moveTo(-h * 0.19, h * 0.27); c.quadraticCurveTo(0, 0, h * 0.19, h * 0.27); c.stroke();
    const lab = o.label == null ? '100' : String(o.label), sz = o.size || h * 0.27;
    X.text(c, lab, -w / 2 + 22, -h / 2 + 18 + sz, { font: 'serif', size: sz, color: o.color || C.ink, align: 'left', maxW: w * 0.3 });
    X.text(c, lab, w / 2 - 22, h / 2 - 22, { font: 'serif', size: sz, color: o.color || C.ink, align: 'right', maxW: w * 0.3 });
    if (o.sub) X.text(c, o.sub, -w / 2 + 22, h / 2 - 22, { font: 'serif', size: sz * 0.62, color: o.color || C.ink, align: 'left', maxW: w * 0.28 });
  });
  def('bundle', (c, o) => {                                           // 지폐 다발 (띠지)
    const n = o.n || 6, w = o.w || 260, h = o.h || 120;
    for (let i = n - 1; i >= 0; i--) {
      c.save(); c.translate(-i * 2, i * 9);
      if (i) { c.fillStyle = o.fill || '#c9d8b4'; c.fillRect(-w / 2, -h / 2, w, h); c.strokeRect(-w / 2, -h / 2, w, h); }
      else I.note(c, 0, 0, 1, { ...o, w, h, color: o.color });
      c.restore();
    }
    c.fillStyle = o.band || '#f3e6c4'; c.fillRect(-24, -h / 2 - 4, 48, h + (n - 1) * 9 + 8); c.strokeRect(-24, -h / 2 - 4, 48, h + (n - 1) * 9 + 8);
  });
  def('wheelbarrow', (c, o) => {                                      // 지폐를 실은 손수레
    const load = o.load == null ? 5 : o.load;
    for (let i = 0; i < load; i++) {
      const col = i % 3, row = Math.floor(i / 3);
      I.bundle(c, -100 + col * 78 + (row % 2) * 30, -56 - row * 42, 0.36, { n: 4, label: o.label || '', fill: o.noteFill });
    }
    c.fillStyle = o.fill || '#8fa3b8';
    poly(c, [[-170, -36], [96, -36], [64, 42], [-120, 42]]); fs(c);
    c.lineWidth = 6; c.beginPath(); c.moveTo(60, 20); c.lineTo(200, 58); c.moveTo(40, 40); c.lineTo(52, 108); c.stroke();
    c.lineWidth = 5; c.fillStyle = '#4b4b4b'; circ(c, -128, 76, 38); fs(c);
    c.fillStyle = '#9a9a9a'; circ(c, -128, 76, 12); c.fill();
  });
  def('moneybag', (c, o) => {
    c.fillStyle = o.fill || '#d8c28e';
    c.beginPath(); c.moveTo(-30, -70); c.quadraticCurveTo(-100, 0, -86, 60); c.quadraticCurveTo(-70, 104, 0, 104); c.quadraticCurveTo(70, 104, 86, 60);
    c.quadraticCurveTo(100, 0, 30, -70); c.closePath(); fs(c);
    poly(c, [[-30, -70], [-48, -110], [0, -94], [48, -110], [30, -70]]); fs(c);
    c.strokeStyle = C.red; c.lineWidth = 7; c.beginPath(); c.moveTo(-34, -72); c.lineTo(34, -72); c.stroke();
    X.text(c, o.sym || '$', 0, 52, { font: 'serif', size: 86, color: o.color || C.ink });
  });
  def('cert', (c, o) => {                                             // 주식 증서 (장식 테두리 + 봉인)
    const w = o.w || 300, h = o.h || 200;
    c.fillStyle = o.fill || '#f3ead2'; c.fillRect(-w / 2, -h / 2, w, h); c.strokeRect(-w / 2, -h / 2, w, h);
    c.strokeStyle = o.trim || '#3d6b55'; c.lineWidth = 6; c.strokeRect(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28);
    c.lineWidth = 2; c.strokeRect(-w / 2 + 24, -h / 2 + 24, w - 48, h - 48);
    X.text(c, o.label || 'SHARE', 0, -h / 2 + 70, { font: 'serif', size: o.size || 34, color: o.trim || '#3d6b55', maxW: w - 70 });
    c.fillStyle = 'rgba(35,54,94,0.25)'; for (let i = 0; i < 3; i++) c.fillRect(-w / 2 + 50, -h / 2 + 96 + i * 20, w - 100 - i * 40, 7);
    c.fillStyle = C.red; circ(c, w / 2 - 54, h / 2 - 50, 26); c.fill();
  });

  // ---------------------------------------------------------------- 물건
  def('bread', (c, o) => {
    c.fillStyle = o.fill || '#d9a65f';
    c.beginPath(); c.moveTo(-112, 44); c.quadraticCurveTo(-124, -50, -40, -62); c.quadraticCurveTo(0, -70, 40, -62); c.quadraticCurveTo(124, -50, 112, 44); c.closePath(); fs(c);
    c.lineWidth = 4; [-52, -6, 40].forEach((x) => { c.beginPath(); c.moveTo(x - 18, -40); c.quadraticCurveTo(x, -22, x + 16, -4); c.stroke(); });
    c.fillStyle = 'rgba(255,255,255,0.25)'; c.beginPath(); c.ellipse(-30, -42, 40, 9, -0.1, 0, PI2); c.fill();
  });
  def('egg', (c, o) => {
    c.fillStyle = o.fill || '#f7efe0';
    c.beginPath(); c.moveTo(0, -70); c.bezierCurveTo(44, -70, 56, 10, 52, 30); c.bezierCurveTo(46, 66, 20, 76, 0, 76); c.bezierCurveTo(-20, 76, -46, 66, -52, 30); c.bezierCurveTo(-56, 10, -44, -70, 0, -70); fs(c);
    c.fillStyle = 'rgba(255,255,255,0.6)'; c.beginPath(); c.ellipse(-18, -24, 9, 18, 0.3, 0, PI2); c.fill();
  });
  def('pizza', (c, o) => {
    const R = 100;
    c.fillStyle = o.crust || '#e0ad62'; circ(c, 0, 0, R); fs(c);
    c.fillStyle = o.fill || '#f2cf6e'; circ(c, 0, 0, R - 16); c.fill();
    c.fillStyle = '#c94f4f';
    [[-40, -36], [24, -52], [52, 4], [10, 42], [-46, 30], [-8, -6], [44, 52], [-60, -2]].forEach(([x, y]) => { circ(c, x, y, 13); c.fill(); });
    c.lineWidth = 3; for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * (R - 14), Math.sin(a) * (R - 14)); c.stroke(); }
    c.lineWidth = 5; circ(c, 0, 0, R); c.stroke();
  });
  def('bitcoin', (c, o) => {
    c.fillStyle = o.fill || '#f4a23c'; circ(c, 0, 0, 70); fs(c);
    c.lineWidth = 3; circ(c, 0, 0, 56); c.stroke();
    c.rotate(0.24);
    X.text(c, 'B', 3, 30, { font: 'sans', weight: 900, size: 84, color: '#ffffff' });
    c.strokeStyle = '#ffffff'; c.lineWidth = 7; c.lineCap = 'butt';
    [-9, 9].forEach((dx) => { c.beginPath(); c.moveTo(dx, -46); c.lineTo(dx, -29); c.moveTo(dx, 31); c.lineTo(dx, 46); c.stroke(); });
  });
  def('computer', (c, o) => {                                         // 옛날 브라운관 컴퓨터
    c.fillStyle = o.fill || '#e8e1cf'; c.beginPath(); c.roundRect(-110, -112, 220, 172, 18); fs(c);
    c.fillStyle = o.screen || '#2d4a3e'; c.beginPath(); c.roundRect(-88, -92, 176, 126, 10); fs(c);
    if (o.text) X.text(c, o.text, 0, -18, { font: 'sans', size: o.size || 30, color: '#9ff5b8', maxW: 160 });
    c.fillStyle = o.fill || '#e8e1cf'; c.fillRect(-30, 60, 60, 24); c.strokeRect(-30, 60, 60, 24);
    poly(c, [[-132, 132], [132, 132], [112, 92], [-112, 92]]); fs(c);
    c.lineWidth = 2; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(-100 + i * 25, 100); c.lineTo(-104 + i * 25, 124); c.stroke(); }
  });
  def('newspaper', (c, o) => {
    c.fillStyle = o.fill || '#efe9da'; c.fillRect(-112, -142, 224, 284); c.strokeRect(-112, -142, 224, 284);
    X.text(c, o.mast || 'DAILY NEWS', 0, -100, { font: 'serif', size: 34, color: C.ink, maxW: 196 });
    c.lineWidth = 2; c.beginPath(); c.moveTo(-98, -86); c.lineTo(98, -86); c.moveTo(-98, -80); c.lineTo(98, -80); c.stroke();
    if (o.head) X.text(c, o.head, 0, -42, { font: 'serif', size: o.size || 34, color: o.hc || C.ink, maxW: 200 });
    c.fillStyle = 'rgba(35,54,94,0.18)'; c.fillRect(-98, -22, 96, 76);
    c.fillStyle = 'rgba(35,54,94,0.28)';
    for (let i = 0; i < 6; i++) c.fillRect(8, -20 + i * 13, 90 - (i === 5 ? 30 : 0), 6);
    for (let i = 0; i < 4; i++) { c.fillRect(-98, 66 + i * 13, 196 - (i === 3 ? 60 : 0), 6); }
  });
  def('chart', (c, o) => {                                            // 작은 그래프 액자 (o.down = 내림)
    c.fillStyle = o.fill || '#fbf8f1'; c.fillRect(-100, -80, 200, 160); c.strokeRect(-100, -80, 200, 160);
    const pts = o.down ? [[-80, -50], [-42, -24], [-12, -36], [28, 14], [78, 52]] : [[-80, 50], [-42, 22], [-12, 34], [28, -12], [78, -52]];
    c.strokeStyle = o.down ? C.red : C.green; c.lineWidth = 8; c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.stroke();
    const [ax, ay] = pts[4], [bx, by] = pts[3], a = Math.atan2(ay - by, ax - bx);
    c.beginPath(); c.moveTo(ax - 26 * Math.cos(a - 0.5), ay - 26 * Math.sin(a - 0.5)); c.lineTo(ax, ay); c.lineTo(ax - 26 * Math.cos(a + 0.5), ay - 26 * Math.sin(a + 0.5)); c.stroke();
  });
  def('clock', (c, o) => {
    c.fillStyle = o.fill || '#fbf8f1'; circ(c, 0, 0, 80); fs(c);
    c.lineWidth = 4; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; c.beginPath(); c.moveTo(Math.cos(a) * 64, Math.sin(a) * 64); c.lineTo(Math.cos(a) * 72, Math.sin(a) * 72); c.stroke(); }
    const tt = o.t == null ? T() * (o.speed || 1) : o.t, h = tt / 12 * PI2 / 60, m = tt * PI2 / 60;
    c.lineWidth = 7; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.sin(h) * 38, -Math.cos(h) * 38); c.stroke();
    c.lineWidth = 5; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.sin(m) * 58, -Math.cos(m) * 58); c.stroke();
    c.fillStyle = C.red; circ(c, 0, 0, 6); c.fill();
  });
  def('calendar', (c, o) => {
    c.fillStyle = '#fbf8f1'; c.fillRect(-80, -72, 160, 152); c.strokeRect(-80, -72, 160, 152);
    c.fillStyle = o.head || C.red; c.fillRect(-80, -72, 160, 42); c.strokeRect(-80, -72, 160, 42);
    c.lineWidth = 6; [-40, 40].forEach((x) => { c.beginPath(); c.moveTo(x, -86); c.lineTo(x, -60); c.stroke(); });
    if (o.top) X.text(c, o.top, 0, -40, { font: 'sans', weight: 800, size: 26, color: '#fff', maxW: 140 });
    if (o.label) X.text(c, o.label, 0, 50, { font: 'serif', size: o.size || 60, color: o.lc || C.ink, maxW: 140 });
  });
  def('hourglass', (c, o) => {
    const k = o.k == null ? (T() * 0.3) % 1 : o.k;
    c.fillStyle = '#8a5a35'; c.fillRect(-70, -112, 140, 18); c.strokeRect(-70, -112, 140, 18); c.fillRect(-70, 94, 140, 18); c.strokeRect(-70, 94, 140, 18);
    c.fillStyle = 'rgba(200,225,235,0.35)';
    c.beginPath(); c.moveTo(-54, -94); c.quadraticCurveTo(-54, -20, -8, 0); c.quadraticCurveTo(-54, 20, -54, 94); c.lineTo(54, 94); c.quadraticCurveTo(54, 20, 8, 0); c.quadraticCurveTo(54, -20, 54, -94); c.closePath(); fs(c);
    c.fillStyle = '#e2b062';
    const top = (1 - k) * 70, bot = k * 70;
    if (top > 2) { c.beginPath(); c.moveTo(-40 * top / 70 - 8, -top * 0.9); c.lineTo(40 * top / 70 + 8, -top * 0.9); c.lineTo(6, -6); c.lineTo(-6, -6); c.closePath(); c.fill(); }
    if (bot > 2) { c.beginPath(); c.moveTo(-50, 92); c.lineTo(50, 92); c.lineTo(0, 92 - bot); c.closePath(); c.fill(); }
    if (k < 1 && k > 0) c.fillRect(-2, 0, 4, 90 - bot);
  });
  def('medal', (c, o) => {
    c.fillStyle = o.ribbon || '#2f5d9b';
    poly(c, [[-50, -130], [-14, -130], [12, -40], [-22, -40]]); fs(c);
    poly(c, [[50, -130], [14, -130], [-12, -40], [22, -40]]); fs(c);
    c.fillStyle = o.fill || '#e3b44a'; circ(c, 0, 20, 70); fs(c);
    c.lineWidth = 3; circ(c, 0, 20, 54); c.stroke();
    c.lineWidth = 3; for (let i = 0; i < 6; i++) { const a = 2.3 + i * 0.22; c.beginPath(); c.ellipse(Math.cos(a) * 40, 20 + Math.sin(a) * 40, 9, 4, a + 1.2, 0, PI2); c.stroke(); c.beginPath(); c.ellipse(-Math.cos(a) * 40, 20 + Math.sin(a) * 40, 9, 4, -a - 1.2, 0, PI2); c.stroke(); }
    if (o.label) X.text(c, o.label, 0, 34, { font: 'serif', size: o.size || 30, color: o.color || C.ink, maxW: 90 });
  });
  def('tophat', (c, o) => {
    c.fillStyle = o.fill || '#2a2a2e'; c.fillRect(-56, -110, 112, 110); c.strokeRect(-56, -110, 112, 110);
    c.beginPath(); c.ellipse(0, 4, 100, 20, 0, 0, PI2); fs(c);
    c.fillStyle = o.band || C.red; c.fillRect(-56, -26, 112, 18);
  });
  def('briefcase', (c, o) => {
    c.fillStyle = o.fill || '#7a5232'; c.beginPath(); c.roundRect(-120, -60, 240, 150, 14); fs(c);
    c.beginPath(); c.roundRect(-40, -96, 80, 40, 10); c.stroke();
    c.lineWidth = 3; c.beginPath(); c.moveTo(-120, -10); c.lineTo(120, -10); c.stroke();
    c.fillStyle = '#e3b44a'; c.fillRect(-14, -20, 28, 22); c.strokeRect(-14, -20, 28, 22);
  });
  def('phone', (c, o) => {                                            // 1920년대 촛대 전화기
    c.fillStyle = o.fill || '#2a2a2e';
    c.beginPath(); c.ellipse(0, 100, 56, 16, 0, 0, PI2); fs(c);
    c.fillRect(-10, -60, 20, 160); c.strokeRect(-10, -60, 20, 160);
    poly(c, [[-30, -100], [30, -100], [12, -60], [-12, -60]]); fs(c);
    c.lineWidth = 6; c.beginPath(); c.moveTo(10, -30); c.lineTo(60, -30); c.stroke();
    c.lineWidth = 5; c.beginPath(); c.roundRect(52, -60, 24, 80, 10); fs(c);
    c.lineWidth = 3; c.beginPath(); c.moveTo(64, 20); c.bezierCurveTo(90, 60, 40, 80, 50, 110); c.stroke();
  });
  def('ticker', (c, o) => {                                           // 주식 시세 테이프 기계 (유리 덮개 + 종이 테이프)
    c.fillStyle = 'rgba(200,225,235,0.35)';
    c.beginPath(); c.moveTo(-70, 20); c.lineTo(-70, -60); c.quadraticCurveTo(-70, -132, 0, -132); c.quadraticCurveTo(70, -132, 70, -60); c.lineTo(70, 20); c.closePath(); fs(c);
    c.lineWidth = 3; circ(c, -20, -44, 22); c.stroke(); circ(c, 24, -30, 14); c.stroke();
    const sp = T() * 4; for (let i = 0; i < 8; i++) { const a = sp + i * Math.PI / 4; c.beginPath(); c.moveTo(-20 + Math.cos(a) * 22, -44 + Math.sin(a) * 22); c.lineTo(-20 + Math.cos(a) * 29, -44 + Math.sin(a) * 29); c.stroke(); }
    c.lineWidth = 5; c.fillStyle = '#5b4a3a'; c.fillRect(-92, 20, 184, 40); c.strokeRect(-92, 20, 184, 40);
    c.beginPath(); c.moveTo(-60, 60); c.lineTo(-74, 128); c.moveTo(60, 60); c.lineTo(74, 128); c.stroke();
    c.fillStyle = '#f6f1e6'; c.lineWidth = 3;
    c.beginPath(); c.moveTo(70, -14); c.bezierCurveTo(160, -24, 200, 40, 170, 90); c.bezierCurveTo(150, 120, 190, 150, 230, 140);
    c.lineTo(232, 156); c.bezierCurveTo(180, 168, 136, 130, 158, 90); c.bezierCurveTo(182, 50, 150, -4, 70, 2); c.closePath(); fs(c);
  });
  def('stove', (c, o) => {                                            // 무쇠 난로 (불타는 창)
    c.fillStyle = o.fill || '#3d3d42';
    c.fillRect(-20, -200, 40, 110); c.strokeRect(-20, -200, 40, 110);
    c.beginPath(); c.roundRect(-90, -100, 180, 190, 24); fs(c);
    c.fillStyle = '#1d1d20'; c.beginPath(); c.roundRect(-56, -60, 112, 90, 10); fs(c);
    if (o.fire !== false) { c.save(); c.beginPath(); c.roundRect(-56, -60, 112, 90, 10); c.clip(); I.fire(c, 0, 20, 0.5, {}); c.restore(); }
    c.lineWidth = 4; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(-40 + i * 27, -56); c.lineTo(-40 + i * 27, 26); c.stroke(); }
    c.lineWidth = 6; c.beginPath(); c.moveTo(-70, 90); c.lineTo(-80, 130); c.moveTo(70, 90); c.lineTo(80, 130); c.stroke();
  });
  def('fire', (c, o) => {
    const t = T(), fl = (k) => Math.sin(t * 13 + k) * 6 + Math.sin(t * 7.3 + k * 2) * 4;
    [[o.fill || '#f08a2c', 1], ['#ffd54a', 0.62]].forEach(([col, s]) => {
      c.save(); c.scale(s, s); c.fillStyle = col;
      c.beginPath(); c.moveTo(0, 100);
      c.bezierCurveTo(-80, 100, -90, 30, -50 + fl(1), -30); c.bezierCurveTo(-40, 0, -20, 10, -20, 20);
      c.bezierCurveTo(-30, -40, 0, -70, 10 + fl(2), -130); c.bezierCurveTo(20, -60, 60, -50, 50 + fl(3), -10);
      c.bezierCurveTo(90, 30, 80, 100, 0, 100); c.closePath(); c.fill();
      c.restore();
    });
  });
  def('bomb', (c, o) => {
    c.fillStyle = o.fill || '#2a2a2e'; circ(c, 0, 20, 80); fs(c);
    c.fillRect(-22, -72, 44, 26); c.strokeRect(-22, -72, 44, 26);
    c.lineWidth = 5; c.beginPath(); c.moveTo(0, -72); c.bezierCurveTo(10, -110, 50, -100, 60, -130); c.stroke();
    c.fillStyle = 'rgba(255,255,255,0.3)'; c.beginPath(); c.ellipse(-30, -10, 16, 26, 0.6, 0, PI2); c.fill();
    if (o.lit !== false) { const f = 0.7 + 0.3 * Math.sin(T() * 40); c.fillStyle = '#ffd54a'; X.sparkle(c, 62, -134, f * 1.2, 1); c.fillStyle = '#f08a2c'; circ(c, 62, -134, 8 * f); c.fill(); }
  });
  def('rocket', (c, o) => {
    c.save(); c.rotate(o.tilt == null ? 0.6 : o.tilt);
    const f = 0.8 + 0.2 * Math.sin(T() * 30);
    c.fillStyle = '#f08a2c'; c.beginPath(); c.moveTo(-22, 70); c.quadraticCurveTo(0, 70 + 90 * f, 22, 70); c.closePath(); c.fill();
    c.fillStyle = o.fill || '#f6f1e6';
    c.beginPath(); c.moveTo(0, -120); c.bezierCurveTo(50, -80, 44, 20, 34, 76); c.lineTo(-34, 76); c.bezierCurveTo(-44, 20, -50, -80, 0, -120); c.closePath(); fs(c);
    c.fillStyle = C.red; poly(c, [[-34, 20], [-70, 80], [-30, 70]]); fs(c); poly(c, [[34, 20], [70, 80], [30, 70]]); fs(c);
    c.fillStyle = '#7fb4d8'; circ(c, 0, -34, 20); fs(c);
    c.restore();
  });
  def('bubble', (c, o) => {                                           // 비눗방울 (거품) — o.r 반지름 · o.label
    const R = o.r || 100;
    const g = c.createRadialGradient(-R * 0.3, -R * 0.35, R * 0.1, 0, 0, R);
    g.addColorStop(0, 'rgba(255,255,255,0.6)'); g.addColorStop(0.6, 'rgba(190,220,240,0.2)'); g.addColorStop(0.9, 'rgba(198,75,95,0.22)'); g.addColorStop(1, 'rgba(120,170,220,0.5)');
    c.fillStyle = g; circ(c, 0, 0, R); c.fill();
    c.lineWidth = 3; c.strokeStyle = 'rgba(35,54,94,0.6)'; c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = R * 0.07; c.lineCap = 'round'; c.beginPath(); c.arc(0, 0, R * 0.74, -2.7, -1.95); c.stroke();
    c.fillStyle = 'rgba(255,255,255,0.95)'; circ(c, R * 0.42, -R * 0.52, R * 0.06); c.fill();
    if (o.label) X.text(c, o.label, 0, R * 0.12, { font: 'serif', size: o.size || R * 0.34, color: o.lc || C.ink, maxW: R * 1.6 });
  });
  def('apple', (c, o) => {
    c.fillStyle = o.fill || '#d9453f';
    c.beginPath(); c.moveTo(0, -50); c.bezierCurveTo(40, -86, 96, -50, 84, 10); c.bezierCurveTo(74, 70, 30, 96, 0, 76);
    c.bezierCurveTo(-30, 96, -74, 70, -84, 10); c.bezierCurveTo(-96, -50, -40, -86, 0, -50); c.closePath(); fs(c);
    c.lineWidth = 6; c.beginPath(); c.moveTo(0, -50); c.quadraticCurveTo(4, -80, 14, -96); c.stroke();
    c.fillStyle = C.green; c.lineWidth = 4; c.beginPath(); c.moveTo(10, -80); c.quadraticCurveTo(40, -110, 70, -94); c.quadraticCurveTo(40, -70, 10, -80); fs(c);
    c.fillStyle = 'rgba(255,255,255,0.35)'; c.beginPath(); c.ellipse(-44, -20, 12, 24, 0.4, 0, PI2); c.fill();
  });
  def('globe', (c, o) => {
    c.fillStyle = o.fill || '#cfe0ea'; circ(c, 0, 0, 90); fs(c);
    c.lineWidth = 3; c.beginPath(); c.ellipse(0, 0, 40, 90, 0, 0, PI2); c.stroke();
    c.beginPath(); c.moveTo(-90, 0); c.lineTo(90, 0); c.moveTo(-78, -45); c.lineTo(78, -45); c.moveTo(-78, 45); c.lineTo(78, 45); c.stroke();
    c.fillStyle = 'rgba(95,138,75,0.6)';
    c.beginPath(); c.moveTo(-60, -40); c.quadraticCurveTo(-20, -70, 10, -40); c.quadraticCurveTo(0, -10, -30, 0); c.quadraticCurveTo(-40, 30, -60, 20); c.closePath(); c.fill();
    c.beginPath(); c.moveTo(20, 10); c.quadraticCurveTo(60, 0, 60, 30); c.quadraticCurveTo(40, 60, 24, 50); c.closePath(); c.fill();
  });
  def('golf', (c, o) => {
    c.lineWidth = 7; c.beginPath(); c.moveTo(-70, -120); c.lineTo(30, 70); c.stroke();
    c.fillStyle = o.fill || '#9aa3ad'; poly(c, [[22, 62], [70, 80], [66, 98], [16, 84]]); fs(c);
    c.lineWidth = 5; c.fillStyle = '#ffffff'; circ(c, 92, 96, 16); fs(c);
    c.fillStyle = C.red; c.beginPath(); c.moveTo(-60, -150); c.lineTo(-60, -60); c.stroke(); poly(c, [[-60, -150], [-10, -132], [-60, -114]]); fs(c);
  });
  def('sockdog', (c, o) => {                                          // 양말 인형 강아지 (손에 낀 양말)
    c.fillStyle = o.fill || '#f1ece2';
    c.beginPath(); c.moveTo(-62, 170); c.lineTo(-62, 10); c.quadraticCurveTo(-62, -84, 22, -84); c.quadraticCurveTo(116, -84, 116, -22);
    c.quadraticCurveTo(116, 22, 62, 24); c.lineTo(42, 24); c.quadraticCurveTo(42, 70, 42, 170); c.closePath(); fs(c);
    c.fillStyle = '#c9b49a'; c.beginPath(); c.moveTo(-34, -70); c.quadraticCurveTo(-70, -40, -56, 30); c.quadraticCurveTo(-30, -10, -16, -60); c.closePath(); fs(c);
    c.beginPath(); c.moveTo(116, -8); c.quadraticCurveTo(74, 8, 32, -4); c.stroke();
    c.fillStyle = C.ink; [[14, -48], [58, -52]].forEach(([x, y]) => { circ(c, x, y, 9); c.fill(); });
    c.fillStyle = '#2a2a2e'; circ(c, 112, -30, 9); c.fill();
    c.fillStyle = o.collar || '#6a6f78'; c.fillRect(-64, 44, 108, 18); c.strokeRect(-64, 44, 108, 18);
    c.fillStyle = C.red; c.fillRect(-62, 128, 104, 12); c.fillRect(-62, 150, 104, 12);
  });
  def('lightbulb', (c, o) => {
    if (o.on) { c.strokeStyle = '#f2c94c'; c.lineWidth = 6; for (let i = 0; i < 7; i++) { const a = -Math.PI * 0.95 + i * 0.32; c.beginPath(); c.moveTo(Math.cos(a) * 92, -20 + Math.sin(a) * 92); c.lineTo(Math.cos(a) * 118, -20 + Math.sin(a) * 118); c.stroke(); } X.ink(c, { color: o.color || C.ink }); }
    c.fillStyle = o.on ? '#ffe680' : (o.fill || 'rgba(255,255,255,0.6)');
    c.beginPath(); c.arc(0, -20, 66, Math.PI * 0.8, Math.PI * 0.2); c.lineTo(26, 60); c.lineTo(-26, 60); c.closePath(); fs(c);
    c.fillStyle = '#9aa3ad'; c.fillRect(-28, 60, 56, 40); c.strokeRect(-28, 60, 56, 40);
    c.lineWidth = 3; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(-28, 70 + i * 10); c.lineTo(28, 74 + i * 10); c.stroke(); }
  });
  def('envelope', (c, o) => {
    c.fillStyle = o.fill || C.paper2; c.fillRect(-110, -70, 220, 140); c.strokeRect(-110, -70, 220, 140);
    c.lineWidth = 3; c.beginPath(); c.moveTo(-110, -70); c.lineTo(0, 10); c.lineTo(110, -70); c.moveTo(-110, 70); c.lineTo(-24, 0); c.moveTo(110, 70); c.lineTo(24, 0); c.stroke();
  });
  def('warn', (c, o) => {
    c.fillStyle = o.fill || '#f6d04d'; c.lineWidth = 7; poly(c, [[0, -100], [100, 80], [-100, 80]]); fs(c);
    X.text(c, '!', 0, 62, { font: 'sans', weight: 900, size: 120, color: o.color || C.ink });
  });
  def('flag', (c, o) => {                                             // 깃발: o.cols 줄무늬 색들 · o.dir 'h'(가로줄)|'v' · o.disc 가운데 원 색
    const t = T(), cols = o.cols || ['#c64b5f', '#f6f1e6'], w = 200, h = 130;
    c.lineWidth = 6; c.beginPath(); c.moveTo(-100, -80); c.lineTo(-100, 140); c.stroke();
    c.save(); c.translate(-100, -80);
    const wave = (x) => Math.sin(x / 40 - t * 4) * 6 * (x / w);
    const band = (y0, y1, col, x0 = 0, x1 = w) => {
      c.fillStyle = col; c.beginPath(); c.moveTo(x0, y0 + wave(x0));
      for (let x = x0; x <= x1; x += 10) c.lineTo(x, y0 + wave(x));
      for (let x = x1; x >= x0; x -= 10) c.lineTo(x, y1 + wave(x));
      c.closePath(); c.fill();
    };
    if (o.dir === 'v') cols.forEach((col, i) => band(0, h, col, i * w / cols.length, (i + 1) * w / cols.length));
    else cols.forEach((col, i) => band(i * h / cols.length, (i + 1) * h / cols.length, col));
    if (o.disc) { c.fillStyle = o.disc; circ(c, w / 2, h / 2 + wave(w / 2), h * 0.3); c.fill(); }
    X.ink(c, { width: 3, color: 'rgba(35,54,94,0.6)' }); c.beginPath(); c.moveTo(0, wave(0)); for (let x = 0; x <= w; x += 10) c.lineTo(x, wave(x)); for (let x = w; x >= 0; x -= 10) c.lineTo(x, h + wave(x)); c.closePath(); c.stroke();
    c.restore();
  });
  def('piggy', (c, o) => {
    c.fillStyle = o.fill || '#f2b8c0';
    c.beginPath(); c.ellipse(0, 0, 110, 80, 0, 0, PI2); fs(c);
    c.beginPath(); c.ellipse(108, -6, 22, 28, 0, 0, PI2); fs(c);
    c.fillStyle = C.ink; circ(c, 102, -12, 4); c.fill(); circ(c, 114, -12, 4); c.fill(); circ(c, 70, -34, 7); c.fill();
    c.fillStyle = o.fill || '#f2b8c0'; poly(c, [[40, -70], [70, -110], [80, -60]]); fs(c);
    [[-70, 70], [-30, 76], [30, 76], [70, 70]].forEach(([x, y]) => { c.fillRect(x - 12, y - 20, 24, 40); c.strokeRect(x - 12, y - 20, 24, 40); });
    c.fillStyle = '#2a2a2e'; c.fillRect(-30, -82, 60, 10);
    c.lineWidth = 4; c.beginPath(); c.moveTo(-110, -10); c.bezierCurveTo(-140, -30, -150, 10, -126, 10); c.stroke();
  });
  def('scale', (c, o) => {                                            // 저울 (o.tilt 기울기, 양수면 오른쪽이 내려감)
    const a = o.tilt || 0;
    c.lineWidth = 7; c.beginPath(); c.moveTo(0, -100); c.lineTo(0, 110); c.moveTo(-60, 110); c.lineTo(60, 110); c.stroke();
    c.save(); c.translate(0, -100); c.rotate(a);
    c.beginPath(); c.moveTo(-150, 0); c.lineTo(150, 0); c.stroke();
    [-150, 150].forEach((x) => {
      c.save(); c.translate(x, 0); c.rotate(-a);
      c.lineWidth = 3; c.beginPath(); c.moveTo(0, 0); c.lineTo(-50, 90); c.moveTo(0, 0); c.lineTo(50, 90); c.stroke();
      c.lineWidth = 5; c.fillStyle = o.fill || '#d8c28e'; c.beginPath(); c.ellipse(0, 92, 62, 14, 0, 0, PI2); fs(c);
      c.restore();
    });
    c.restore();
    c.fillStyle = C.red; circ(c, 0, -100, 10); c.fill();
  });
  def('handcuff', (c, o) => {                                         // 수갑 (사기·감옥)
    c.lineWidth = 12; c.strokeStyle = o.color || '#6a6f78';
    circ(c, -60, 20, 48); c.stroke(); circ(c, 60, 20, 48); c.stroke();
    c.lineWidth = 6; c.beginPath(); c.moveTo(-14, -20); c.lineTo(14, -20); c.stroke();
  });
  def('arrowDown', (c, o) => {                                        // 굵은 내림 화살표
    c.fillStyle = o.fill || C.red; poly(c, [[-40, -120], [40, -120], [40, 20], [90, 20], [0, 120], [-90, 20], [-40, 20]]); fs(c);
  });
  def('arrowUp', (c, o) => {
    c.fillStyle = o.fill || C.green; poly(c, [[-40, 120], [40, 120], [40, -20], [90, -20], [0, -120], [-90, -20], [-40, -20]]); fs(c);
  });

  X.I = I;
})();
