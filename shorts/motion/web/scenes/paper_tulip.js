// scenes/paper_tulip.js — '튤립 버블의 숨은 비밀' 종이 콜라주 그림들 (M.PAPER.V 에 등록)
// price · secrets · map · specimen · scale · wind · wagon · auction · empty · crash · monkeys · chapter · virus · bulbs · irony ·
// book · goods · onion · archive · contract · golden · spread · ab
// v.at = 파이썬이 준 '그 낱말을 말하는 시각' → 말과 그림이 같이 움직임. 패널은 y 430~1390 (가운데 910).
'use strict';
(() => {
  const X = M.PAPER, C = X.C, V = X.V;
  const seg = M.seg, eo = M.ease.outCubic, eb = M.ease.outBack;
  const bounce = (x) => {                                          // 툭 떨어져 두세 번 튕김
    const n = 7.5625, d = 2.75;
    if (x < 1 / d) return n * x * x;
    if (x < 2 / d) return n * (x -= 1.5 / d) * x + 0.75;
    if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + 0.9375;
    return n * (x -= 2.625 / d) * x + 0.984375;
  };

  // ---------------------------------------------------------------- 선 그림 아이콘 (잉크)
  function tulipIcon(ctx, x, y, s, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { color: o.color || C.ink, width: 5 / s * s });
    ctx.lineWidth = 5;
    ctx.beginPath(); ctx.moveTo(0, 30); ctx.quadraticCurveTo(-8, 110, 0, 170); ctx.stroke();                 // 줄기
    ctx.beginPath(); ctx.moveTo(0, 150); ctx.quadraticCurveTo(-50, 110, -46, 70); ctx.quadraticCurveTo(-20, 100, 0, 140); ctx.stroke();   // 잎
    ctx.fillStyle = o.fill || 'rgba(198,75,95,0.18)';
    ctx.beginPath();                                                                                           // 꽃잎 컵
    ctx.moveTo(-44, -40); ctx.quadraticCurveTo(-50, 20, 0, 34); ctx.quadraticCurveTo(50, 20, 44, -40);
    ctx.lineTo(24, -10); ctx.lineTo(0, -52); ctx.lineTo(-24, -10); ctx.closePath(); ctx.fill(); ctx.stroke();
    if (o.striped) {                                                                                           // 불꽃 줄무늬
      ctx.strokeStyle = C.pink; ctx.lineWidth = 4;
      [[-30, -20, -14, 24], [-8, -36, 0, 26], [14, -24, 16, 24], [32, -26, 26, 14]].forEach(([a, b2, c2, d]) => {
        ctx.beginPath(); ctx.moveTo(a, b2); ctx.quadraticCurveTo((a + c2) / 2 + 8, (b2 + d) / 2, c2, d); ctx.stroke();
      });
    }
    ctx.restore();
  }
  function bulbIcon(ctx, x, y, s, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { color: o.color || C.ink }); ctx.lineWidth = 5;
    ctx.fillStyle = o.fill || 'rgba(205,180,140,0.55)';
    ctx.beginPath(); ctx.moveTo(0, -60); ctx.quadraticCurveTo(10, -30, 40, -10); ctx.quadraticCurveTo(62, 22, 30, 46);
    ctx.lineTo(-30, 46); ctx.quadraticCurveTo(-62, 22, -40, -10); ctx.quadraticCurveTo(-10, -30, 0, -60); ctx.closePath();
    ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, -56); ctx.quadraticCurveTo(-6, 0, -18, 44); ctx.moveTo(0, -56); ctx.quadraticCurveTo(8, 0, 16, 44); ctx.stroke();
    ctx.lineWidth = 3;
    [-20, -8, 4, 16].forEach((rx) => { ctx.beginPath(); ctx.moveTo(rx, 46); ctx.quadraticCurveTo(rx + 4, 62, rx - 2, 76); ctx.stroke(); });
    ctx.restore();
  }
  function house(ctx, x, y, s) {                                     // 계단식 박공의 운하 집
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx); ctx.lineWidth = 4;
    ctx.fillStyle = 'rgba(246,241,230,0.9)';
    ctx.beginPath(); ctx.moveTo(-40, 80); ctx.lineTo(-40, -20); ctx.lineTo(-28, -20); ctx.lineTo(-28, -40); ctx.lineTo(-16, -40); ctx.lineTo(-16, -60);
    ctx.lineTo(16, -60); ctx.lineTo(16, -40); ctx.lineTo(28, -40); ctx.lineTo(28, -20); ctx.lineTo(40, -20); ctx.lineTo(40, 80); ctx.closePath();
    ctx.fill(); ctx.stroke();
    [[-24, 0], [8, 0], [-24, 34], [8, 34]].forEach(([wx, wy]) => ctx.strokeRect(wx, wy, 16, 22));
    ctx.strokeRect(-8, 56, 16, 24);
    ctx.restore();
  }
  function ship(ctx, x, y, s, t) {
    ctx.save(); ctx.translate(x, y + Math.sin(t * 2) * 4); ctx.scale(s, s); X.ink(ctx); ctx.lineWidth = 5;
    ctx.fillStyle = 'rgba(205,180,140,0.45)';
    ctx.beginPath(); ctx.moveTo(-150, 20); ctx.lineTo(150, 20); ctx.quadraticCurveTo(120, 80, 90, 84); ctx.lineTo(-100, 84); ctx.quadraticCurveTo(-130, 70, -150, 20); ctx.closePath(); ctx.fill(); ctx.stroke();
    [[-60, 20, -60, -170], [30, 20, 30, -200], [110, 20, 110, -120]].forEach(([a, b, c, d]) => { ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(c, d); ctx.stroke(); });
    ctx.fillStyle = 'rgba(246,241,230,0.95)';
    [[-60, -160, 70, 120], [30, -190, 84, 150], [110, -110, 56, 90]].forEach(([mx, top, w, h]) => {
      ctx.beginPath(); ctx.moveTo(mx - w / 2, top); ctx.quadraticCurveTo(mx, top + h * 0.5, mx - w / 2, top + h); ctx.lineTo(mx + w / 2, top + h);
      ctx.quadraticCurveTo(mx + w * 0.8, top + h * 0.5, mx + w / 2, top); ctx.closePath(); ctx.fill(); ctx.stroke();
    });
    ctx.lineWidth = 3;
    for (let k = 0; k < 2; k++) {
      ctx.beginPath();
      for (let i = -200; i <= 200; i += 10) { const yy = 104 + k * 22 + Math.sin(i / 22 + t * 3 + k) * 6; i === -200 ? ctx.moveTo(i, yy) : ctx.lineTo(i, yy); }
      ctx.stroke();
    }
    ctx.restore();
  }
  function coins(ctx, x, y, n, k) {
    const m = Math.round(n * k);
    for (let i = 0; i < m; i++) {
      ctx.save(); X.ink(ctx, { width: 4 }); ctx.fillStyle = '#e9d9a8';
      ctx.beginPath(); ctx.ellipse(x, y - i * 16, 46, 14, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); ctx.restore();
    }
  }
  function person(ctx, x, y, s, a) {
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 5 });
    ctx.fillStyle = 'rgba(35,54,94,0.12)';
    ctx.beginPath(); ctx.arc(0, -70, 26, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-46, 40); ctx.quadraticCurveTo(-44, -36, 0, -36); ctx.quadraticCurveTo(44, -36, 46, 40); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  function aphid(ctx, x, y, s) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 4 }); ctx.fillStyle = 'rgba(120,150,80,0.35)';
    ctx.beginPath(); ctx.ellipse(0, 0, 70, 46, -0.2, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.arc(-70, -14, 22, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    [[-30, 40, -50, 80], [0, 46, -6, 88], [30, 40, 44, 82], [-24, -40, -40, -70], [10, -44, 14, -76]].forEach(([a, b, c, d]) => {
      ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(c, d); ctx.stroke();
    });
    ctx.beginPath(); ctx.moveTo(-84, -30); ctx.quadraticCurveTo(-120, -80, -150, -70); ctx.moveTo(-76, -34); ctx.quadraticCurveTo(-96, -90, -120, -100); ctx.stroke();
    ctx.restore();
  }
  function virus(ctx, x, y, r, rot) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); X.ink(ctx, { color: C.pink, width: 4 }); ctx.fillStyle = 'rgba(198,75,95,0.18)';
    ctx.beginPath(); ctx.arc(0, 0, r, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    for (let i = 0; i < 10; i++) {
      const a = (i / 10) * Math.PI * 2;
      ctx.beginPath(); ctx.moveTo(Math.cos(a) * r, Math.sin(a) * r); ctx.lineTo(Math.cos(a) * r * 1.45, Math.sin(a) * r * 1.45); ctx.stroke();
      ctx.beginPath(); ctx.arc(Math.cos(a) * r * 1.55, Math.sin(a) * r * 1.55, 4, 0, Math.PI * 2); ctx.fill();
    }
    ctx.restore();
  }
  function book(ctx, x, y, w, h, rot, lines) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
    X.shadowed(ctx, () => { ctx.fillStyle = '#6b2f2a'; ctx.fillRect(-w / 2, -h / 2, w, h); });
    ctx.fillStyle = '#4e211d'; ctx.fillRect(-w / 2, -h / 2, 26, h);
    ctx.strokeStyle = '#d8b46a'; ctx.lineWidth = 3; ctx.strokeRect(-w / 2 + 40, -h / 2 + 24, w - 64, h - 48);
    lines.forEach((ln, i) => X.serif(ctx, ln, 12, -h / 2 + 96 + i * 54, { size: i === lines.length - 1 ? 44 : 36, color: '#ead6a4', weight: 700 }));
    ctx.restore();
  }
  function magnifier(ctx, x, y, r) {
    ctx.save(); X.ink(ctx, { width: 8 }); ctx.fillStyle = 'rgba(255,255,255,0.25)';
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(x + r * 0.72, y + r * 0.72); ctx.lineTo(x + r * 1.5, y + r * 1.5); ctx.stroke();
    ctx.restore();
  }
  function envelope(ctx, cx, cy, w, h, rot, label, k) {
    if (k <= 0) return;
    ctx.save(); ctx.translate(cx, cy + (1 - k) * 50); ctx.rotate(rot); ctx.globalAlpha *= Math.min(1, k * 1.6);
    X.shadowed(ctx, () => { ctx.fillStyle = C.paper2; ctx.fillRect(-w / 2, -h / 2, w, h); });
    X.ink(ctx, { color: 'rgba(35,54,94,0.45)', width: 3 });
    ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.lineTo(0, 10); ctx.lineTo(w / 2, -h / 2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-w / 2, h / 2); ctx.lineTo(-w * 0.12, -4); ctx.moveTo(w / 2, h / 2); ctx.lineTo(w * 0.12, -4); ctx.stroke();
    ctx.fillStyle = C.pink; ctx.beginPath(); ctx.arc(0, 10, 44, 0, Math.PI * 2); ctx.fill();           // 밀랍 봉인
    ctx.strokeStyle = 'rgba(120,30,45,0.6)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, 10, 32, 0, Math.PI * 2); ctx.stroke();
    X.serif(ctx, label, 0, 30, { size: 56, color: '#fff3f0' });
    ctx.restore();
  }
  function gavel(ctx, x, y, s, ang) {                                // 경매 망치: 오른쪽 손잡이 끝을 축으로 머리가 받침을 '탕'
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 5 });
    ctx.fillStyle = '#b07d4f';
    ctx.beginPath(); ctx.ellipse(0, 86, 92, 18, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();            // 받침
    ctx.fillRect(-70, 60, 140, 26); ctx.strokeRect(-70, 60, 140, 26);
    ctx.translate(190, 0); ctx.rotate(ang); ctx.translate(-190, 0);
    ctx.fillStyle = '#8a5a35'; ctx.fillRect(10, -10, 190, 20); ctx.strokeRect(10, -10, 190, 20);         // 손잡이
    ctx.fillStyle = '#b07d4f'; ctx.fillRect(-32, -60, 64, 120); ctx.strokeRect(-32, -60, 64, 120);       // 머리
    ctx.fillStyle = '#8a5a35'; ctx.fillRect(-36, -64, 72, 16); ctx.fillRect(-36, 48, 72, 16);
    ctx.restore();
  }
  function mug(ctx, x, y, s) {                                      // 술집 맥주잔
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 5 });
    ctx.fillStyle = 'rgba(214,170,80,0.45)'; ctx.fillRect(-50, -40, 100, 120); ctx.strokeRect(-50, -40, 100, 120);
    ctx.fillStyle = '#fbf8f1';
    ctx.beginPath(); ctx.arc(-32, -44, 24, 0, Math.PI * 2); ctx.arc(0, -52, 28, 0, Math.PI * 2); ctx.arc(32, -44, 24, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.arc(-32, -44, 24, Math.PI * 0.9, Math.PI * 1.9); ctx.stroke();
    ctx.beginPath(); ctx.arc(0, -52, 28, Math.PI * 1.05, Math.PI * 1.95); ctx.stroke();
    ctx.beginPath(); ctx.arc(32, -44, 24, Math.PI * 1.1, Math.PI * 0.1); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(50, -14); ctx.quadraticCurveTo(96, -10, 92, 30); ctx.quadraticCurveTo(88, 60, 50, 56); ctx.stroke();
    ctx.lineWidth = 3; [-20, 6, 30].forEach((lx) => { ctx.beginPath(); ctx.moveTo(lx, -20); ctx.lineTo(lx, 64); ctx.stroke(); });
    ctx.restore();
  }
  function flake(ctx, x, y, r) {                                    // 연필로 그린 눈송이
    ctx.beginPath();
    for (let i = 0; i < 3; i++) { const a = (i / 3) * Math.PI; ctx.moveTo(x - Math.cos(a) * r, y - Math.sin(a) * r); ctx.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); }
    ctx.stroke();
  }
  function bars(ctx, x0, y0, w, h, k) {                             // 감옥 창살 (위에서 내려옴)
    if (k <= 0) return;
    ctx.save(); ctx.beginPath(); ctx.rect(x0 - 10, y0 - 10, w + 20, h + 20); ctx.clip();
    ctx.translate(0, -(1 - k) * (h + 30));
    X.ink(ctx, { width: 9, color: '#3a3f4a' });
    ctx.strokeRect(x0, y0, w, h);
    for (let i = 1; i < 5; i++) { const bx = x0 + (w * i) / 5; ctx.beginPath(); ctx.moveTo(bx, y0); ctx.lineTo(bx, y0 + h); ctx.stroke(); }
    ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(x0, y0 + h * 0.5); ctx.lineTo(x0 + w, y0 + h * 0.5); ctx.stroke();
    ctx.restore();
  }
  function sailor(ctx, x, y, s) {                                   // 선원 (사람 + 흰 모자)
    person(ctx, x, y, s, 1);
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 4 });
    ctx.fillStyle = '#fbf8f1';
    ctx.beginPath(); ctx.ellipse(0, -96, 34, 12, 0, Math.PI, 0); ctx.lineTo(30, -88); ctx.lineTo(-30, -88); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.ink; ctx.fillRect(-30, -92, 60, 8);
    ctx.restore();
  }
  // ---------------------------------------------------------------- 새 아이콘 (2판)
  function soap(ctx, x, y, r, t) {                                  // 비눗방울 (무지갯빛 테두리 + 하이라이트)
    ctx.save(); ctx.translate(x, y); ctx.scale(1 + Math.sin(t * 5) * 0.025, 1 - Math.sin(t * 5) * 0.025);
    const g = ctx.createRadialGradient(-r * 0.2, -r * 0.25, r * 0.2, 0, 0, r);
    g.addColorStop(0, 'rgba(255,255,255,0.05)'); g.addColorStop(0.78, 'rgba(180,210,235,0.12)'); g.addColorStop(0.93, 'rgba(198,75,95,0.22)'); g.addColorStop(1, 'rgba(90,140,200,0.35)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, r, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = 'rgba(35,54,94,0.45)'; ctx.lineWidth = 3; ctx.stroke();
    ctx.strokeStyle = 'rgba(255,255,255,0.9)'; ctx.lineWidth = 7; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.arc(0, 0, r * 0.78, Math.PI * 1.15, Math.PI * 1.45); ctx.stroke();
    ctx.restore();
  }
  function calendar(ctx, x, y, s) {                                 // 1년 = 달력 한 장
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.fillStyle = '#fbf8f1'; ctx.fillRect(-15, -15, 30, 30); ctx.fillStyle = C.pink; ctx.fillRect(-15, -15, 30, 9);
    ctx.strokeStyle = 'rgba(35,54,94,0.55)'; ctx.lineWidth = 1.5; ctx.strokeRect(-15, -15, 30, 30);
    ctx.restore();
  }
  function ox(ctx, x, y, s) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 4 }); ctx.fillStyle = '#c9a27a';
    ctx.beginPath(); ctx.ellipse(0, 0, 70, 38, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();                  // 몸
    [-46, -22, 22, 46].forEach((lx) => { ctx.beginPath(); ctx.moveTo(lx, 26); ctx.lineTo(lx, 62); ctx.stroke(); });
    ctx.beginPath(); ctx.ellipse(-78, -18, 26, 22, -0.3, 0, Math.PI * 2); ctx.fill(); ctx.stroke();              // 머리
    ctx.beginPath(); ctx.moveTo(-92, -34); ctx.quadraticCurveTo(-108, -54, -96, -64); ctx.moveTo(-66, -36); ctx.quadraticCurveTo(-56, -58, -70, -66); ctx.stroke();
    ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(-84, -20, 3.5, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.moveTo(70, -6); ctx.quadraticCurveTo(92, 6, 86, 30); ctx.stroke();
    ctx.restore();
  }
  function pig(ctx, x, y, s) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 4 }); ctx.fillStyle = '#f2b9b3';
    ctx.beginPath(); ctx.ellipse(0, 0, 54, 36, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    [-30, -12, 14, 32].forEach((lx) => { ctx.beginPath(); ctx.moveTo(lx, 28); ctx.lineTo(lx, 50); ctx.stroke(); });
    ctx.beginPath(); ctx.ellipse(-56, -2, 14, 12, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();               // 코
    ctx.fillStyle = C.ink; [-60, -52].forEach((nx) => { ctx.beginPath(); ctx.arc(nx, -2, 2.5, 0, Math.PI * 2); ctx.fill(); });
    ctx.beginPath(); ctx.arc(-36, -14, 3, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.moveTo(-30, -32); ctx.lineTo(-22, -48); ctx.lineTo(-14, -30); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(54, -6); ctx.bezierCurveTo(74, -20, 76, 6, 62, 2); ctx.stroke();                 // 꼬불 꼬리
    ctx.restore();
  }
  function sheep(ctx, x, y, s) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 3.5 });
    ctx.fillStyle = '#fbf8f1';
    [[-26, -6], [0, -14], [26, -6], [-14, 10], [14, 10], [0, 0]].forEach(([cx, cy]) => { ctx.beginPath(); ctx.arc(cx, cy, 22, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); });
    ctx.fillStyle = '#3a3f4a'; ctx.beginPath(); ctx.ellipse(-46, -4, 14, 18, 0.3, 0, Math.PI * 2); ctx.fill();
    [-20, 18].forEach((lx) => { ctx.beginPath(); ctx.moveTo(lx, 26); ctx.lineTo(lx, 46); ctx.stroke(); });
    ctx.restore();
  }
  function cheese(ctx, x, y, s) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 4 }); ctx.fillStyle = '#f2c94c';
    ctx.beginPath(); ctx.ellipse(0, 18, 80, 26, 0, 0, Math.PI); ctx.lineTo(-80, -10); ctx.ellipse(0, -10, 80, 26, 0, Math.PI, 0, true); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#f7da7a'; ctx.beginPath(); ctx.ellipse(0, -10, 80, 26, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(160,110,20,0.45)'; [[-30, -12, 8], [16, -6, 6], [40, -16, 5], [-50, 14, 6], [30, 20, 7]].forEach(([hx, hy, hr]) => { ctx.beginPath(); ctx.arc(hx, hy, hr, 0, Math.PI * 2); ctx.fill(); });
    ctx.restore();
  }
  function bed(ctx, x, y, s) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 5 });
    ctx.fillStyle = '#9b6a43'; ctx.fillRect(-120, -70, 22, 120); ctx.strokeRect(-120, -70, 22, 120);          // 머리판
    ctx.fillStyle = '#c64b5f'; ctx.fillRect(-98, -10, 210, 40); ctx.strokeRect(-98, -10, 210, 40);            // 이불
    ctx.fillStyle = '#fbf8f1'; ctx.beginPath(); ctx.ellipse(-70, -18, 30, 16, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#9b6a43'; ctx.fillRect(-120, 30, 240, 16); ctx.strokeRect(-120, 30, 240, 16);
    [-112, 108].forEach((lx) => { ctx.fillRect(lx, 46, 12, 22); ctx.strokeRect(lx, 46, 12, 22); });
    ctx.restore();
  }
  function pencil(ctx, x, y, s, rot) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); X.ink(ctx, { width: 3 });
    ctx.fillStyle = '#f2c94c'; ctx.fillRect(10, -9, 120, 18); ctx.strokeRect(10, -9, 120, 18);
    ctx.fillStyle = '#e8c9a0'; ctx.beginPath(); ctx.moveTo(10, -9); ctx.lineTo(-14, 0); ctx.lineTo(10, 9); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.ink; ctx.beginPath(); ctx.moveTo(-6, -3); ctx.lineTo(-14, 0); ctx.lineTo(-6, 3); ctx.fill();
    ctx.fillStyle = C.pink; ctx.fillRect(130, -9, 18, 18);
    ctx.restore();
  }
  function weed(ctx, x, y, r, rot) {                                // 굴러가는 회전초 (텅 빈 장터)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); X.ink(ctx, { color: '#8a6d45', width: 3 });
    for (let i = 0; i < 9; i++) { const a = i * 0.7; ctx.beginPath(); ctx.ellipse(0, 0, r, r * 0.55, a, 0, Math.PI * 2); ctx.stroke(); }
    ctx.restore();
  }
  function puff(ctx, x, y, age) {                                   // 펑! 사라지는 연기
    if (age < 0 || age > 0.7) return;
    const e = eo(age / 0.7);
    ctx.save(); ctx.globalAlpha = 0.6 * (1 - e); ctx.fillStyle = '#e8e0cf'; X.ink(ctx, { color: 'rgba(35,54,94,0.35)', width: 2 });
    for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2; ctx.beginPath(); ctx.arc(x + Math.cos(a) * 34 * e, y + Math.sin(a) * 24 * e - 20 * e, 22 + 12 * e, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); }
    ctx.restore();
  }
  function paddle(ctx, x, y, s, n) {                                // 경매 번호판 든 손
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 4 });
    ctx.beginPath(); ctx.moveTo(0, 70); ctx.lineTo(0, 0); ctx.stroke();
    ctx.fillStyle = '#fbf8f1'; ctx.beginPath(); ctx.arc(0, -26, 30, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    X.text(ctx, String(n), 0, -14, { font: 'serif', size: 34, color: C.ink });
    ctx.fillStyle = '#e8c9a0'; ctx.beginPath(); ctx.ellipse(0, 72, 14, 18, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  function pin(ctx, x, y, s) {                                      // 지도 핀 (튤립 머리)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 4 });
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -60); ctx.stroke();
    tulipIcon(ctx, 0, -100, 0.42, { striped: true, fill: 'rgba(198,75,95,0.6)' });
    ctx.restore();
  }
  const A = (v, k, d) => (v.at && v.at[k] != null ? v.at[k] : d);   // 그 낱말을 말하는 시각 (없으면 기본값)
  const K = (age, t0, d = 0.28) => seg(age, t0, t0 + d);          // 등장 진행도 (0→1)

  // ---------------------------------------------------------------- 장면들 (패널 y 430~1390, 가운데 910)
  V.price = (ctx, v, gage, t, b) => {                               // 0초: 튤립 하나 = 숙련공 연봉 33년 치
    const age = t - b.t0, e0 = A(v, 'eq', 2.0), e1 = A(v, 'yrs', 2.6);
    X.blob(ctx, 300, 900, 270, 'rgba(198,75,95,0.10)', 4);
    X.polaroid(ctx, X.imgs.tulip, 290, 870, 330, 480, -0.07, { caption: 'Semper Augustus', zoom: 1 + 0.05 * age / 4, fx: 0.5, fy: 0.4 });
    X.hand(ctx, v.year, 760, 545, { size: 56, color: C.ink, rot: -0.03 });
    const sc = 1.5 - 0.5 * eb(seg(age, 0.05, 0.36));                 // 0초부터 크게 떠 있다가 0.3초에 '쾅'
    ctx.save(); ctx.translate(745, 740); ctx.scale(sc, sc); X.boil(ctx, 2, 0.6);
    X.serif(ctx, X.num(Math.round(v.price)), 0, 0, { size: 158, color: C.ink, maxW: 440 });
    ctx.restore();
    X.dust(ctx, 760, 700, age - 0.3, { seed: 3, power: 1.1 });
    X.serif(ctx, v.unit, 760, 830, { size: 64, color: C.ink, weight: 700 });
    X.slap(ctx, 760, 930, K(age, e0 - 0.05), () => X.serif(ctx, v.eq1, 0, 0, { size: 54, color: C.pink, maxW: 420 }), { seed: 4 });
    X.marker(ctx, 610, 1050, 300, seg(age, e1, e1 + 0.35), { width: 34 });
    X.slap(ctx, 760, 1075, K(age, e1 - 0.03, 0.22), () => X.serif(ctx, v.eq2, 0, 0, { size: 118, color: C.pink, maxW: 440 }), { from: 2.2, seed: 5 });
    X.dust(ctx, 760, 1040, age - e1 - 0.15, { seed: 9 });
    for (let i = 0; i < v.n; i++) {                                 // 33년 = 달력 33장
      const k = K(age, e1 + 0.2 + i * 0.022, 0.16);
      if (k > 0) X.slap(ctx, 590 + (i % 11) * 34, 1150 + Math.floor(i / 11) * 36, k, () => calendar(ctx, 0, 0, 1), { from: 1.8, seed: 20 + i, amp: 0.4 });
    }
    X.hand(ctx, v.note, 760, 1300, { size: 40, color: C.gray, maxW: 420, alpha: seg(age, e1 + 1.0, e1 + 1.3) });
  };

  V.secrets = (ctx, v, gage, t, b) => {                             // 거품(비눗방울) → 펑 → 비밀 봉투 2개
    const age = t - b.t0, e0 = A(v, 'bub', 1.0), e1 = A(v, 'env', 2.4);
    X.slap(ctx, 540, 560, K(age, 0, 0.25), () => X.serif(ctx, v.head, 0, 0, { size: 92, color: C.ink }), { seed: 6 });
    X.hand(ctx, v.sub, 540, 640, { size: 50, color: C.gray, alpha: seg(age, 0.15, 0.4) });
    const pop = age >= e1;
    if (!pop && age > e0 - 0.1) {
      const k = eb(seg(age, e0 - 0.1, e0 + 0.35)), y = 930 - 40 * seg(age, e0, e1);
      ctx.save(); ctx.translate(540, y); ctx.scale(k, k); soap(ctx, 0, 0, 190, t);
      ctx.save(); ctx.translate(0, 20 + Math.sin(t * 2.5) * 10); ctx.rotate(Math.sin(t * 1.7) * 0.12); tulipIcon(ctx, 0, -40, 0.9, { striped: true }); ctx.restore();
      ctx.restore();
    }
    if (pop) {                                                      // 펑: 물방울이 사방으로
      const a = age - e1;
      if (a < 0.5) {
        ctx.save(); ctx.fillStyle = 'rgba(120,160,200,0.6)';
        for (let i = 0; i < 16; i++) { const an = (i / 16) * Math.PI * 2, d = 190 + 260 * eo(a / 0.5); ctx.globalAlpha = 1 - a / 0.5; ctx.beginPath(); ctx.arc(540 + Math.cos(an) * d, 890 + Math.sin(an) * d * 0.8, 9, 0, Math.PI * 2); ctx.fill(); }
        ctx.restore();
      }
      envelope(ctx, 320, 930, 340, 230, -0.08, '1', eb(seg(age, e1 + 0.08, e1 + 0.4)));
      envelope(ctx, 760, 960, 340, 230, 0.07, '2', eb(seg(age, e1 + 0.38, e1 + 0.7)));
      X.hand(ctx, '?', 480, 820, { size: 120, color: C.red, alpha: seg(age, e1 + 0.45, e1 + 0.6) });
      X.hand(ctx, '?', 930, 850, { size: 120, color: C.red, alpha: seg(age, e1 + 0.75, e1 + 0.9) });
      X.marker(ctx, 345, 1222, 390, seg(age, e1 + 0.5, e1 + 1.0), { width: 30 });
      X.slap(ctx, 540, 1240, K(age, e1 + 0.5), () => X.hand(ctx, v.foot, 0, 0, { size: 66, color: C.pink }), { seed: 7 });
    }
  };

  // 지도: 메르카토르 투영 (파이썬 PROJ 와 같은 값) — 글자·선 굵기는 카메라 배율(X.S.z)로 나눠 화면에서 일정하게
  function proj(v) {
    const p = v.proj, R = p.kx * 180 / Math.PI, m = (d) => Math.log(Math.tan(Math.PI / 4 + (d * Math.PI / 180) / 2));
    return (lon, lat) => [540 + (lon - p.lon0) * p.kx, 910 - (m(lat) - m(p.lat0)) * R];
  }
  const ROUTES = [                                                  // 암스테르담에서 나가는 뱃길 (경도, 위도)
    [[4.9, 52.37], [4.2, 53.2], [3.0, 55.0], [0.5, 57.8], [-3.5, 59.6], [-8, 60.5]],
    [[4.9, 52.37], [6.5, 54.0], [8.6, 56.2], [10.6, 57.6], [12.0, 56.2], [15.0, 55.2], [19.0, 56.8]],
    [[4.9, 52.37], [3.4, 51.8], [1.3, 51.1], [-2.0, 50.1], [-5.6, 48.6], [-9.6, 44.0], [-10.4, 39.0]],
  ];
  function along(pts, u) {
    const seglen = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]));
    const tot = seglen.reduce((a, b2) => a + b2, 0);
    let d = u * tot;
    for (let i = 0; i < seglen.length; i++) {
      if (d <= seglen[i]) { const r = d / seglen[i]; return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * r, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * r, Math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0])]; }
      d -= seglen[i];
    }
    const n = pts.length - 1; return [pts[n][0], pts[n][1], 0];
  }
  V.map = (ctx, v, gage, t, b) => {                                 // 조니 해리스식 지도: 유럽 → 네덜란드 확대 → 뱃길 → 튤립 핀
    const age = t - b.t0, z = X.S.z || 1, P = proj(v), G = X.geo;
    const e1 = A(v, 'nl', 0.8), e2 = A(v, 'ships', 1.6), e3 = A(v, 'lux', 3.0);
    ctx.save(); ctx.fillStyle = 'rgba(110,140,170,0.13)'; ctx.fillRect(-200, 200, 1480, 1500); ctx.restore();   // 바다 물빛
    ctx.save(); X.ink(ctx, { color: 'rgba(35,54,94,0.10)', width: 1.5 / z });                                       // 경위선
    for (let lon = -20; lon <= 40; lon += 5) { const a = P(lon, 30), c = P(lon, 70); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(c[0], c[1]); ctx.stroke(); }
    for (let lat = 35; lat <= 70; lat += 5) { const a = P(-25, lat), c = P(45, lat); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(c[0], c[1]); ctx.stroke(); }
    ctx.restore();
    const ring = (r) => { ctx.beginPath(); r.forEach(([lo, la], i) => { const [x, y] = P(lo, la); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }); ctx.closePath(); };
    if (G) {
      ctx.save(); ctx.fillStyle = '#ece0c3'; ctx.strokeStyle = 'rgba(35,54,94,0.75)'; ctx.lineWidth = 2.2 / z; ctx.lineJoin = 'round';
      G.land.forEach((r) => { ring(r); ctx.fill(); ctx.stroke(); });
      const nk = seg(age, e1, e1 + 0.6);
      ctx.fillStyle = `rgba(198,75,95,${0.15 + 0.7 * nk})`; ctx.lineWidth = (2.2 + 2 * nk) / z;
      G.nl.forEach((r) => { ring(r); ctx.fill(); ctx.stroke(); });
      ctx.restore();
    }
    const lab = (s, lon, lat, size, col, a = 1, o = {}) => { const [x, y] = P(lon, lat); X.text(ctx, s, x, y, { font: o.font || 'hand', size: size / z, color: col, alpha: a, ...o }); };
    lab(v.sea, 2.6, 56.0, 44, 'rgba(35,54,94,0.55)', 1, { rot: -0.1 });
    // 뱃길 + 배
    ROUTES.forEach((rt, ri) => {
      const k = seg(age, e2 + ri * 0.15, e2 + 2.6 + ri * 0.15);
      if (k <= 0) return;
      const ll = rt.map(([lo, la]) => P(lo, la));
      ctx.save(); ctx.setLineDash([10 / z, 9 / z]); X.ink(ctx, { color: C.pink, width: 3.5 / z }); ctx.beginPath();
      const n = 40;
      for (let i = 0; i <= n * k; i++) { const [x, y] = along(ll, i / n); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
      ctx.stroke(); ctx.restore();
      const [sx, sy] = along(ll, eo(k));
      ship(ctx, sx, sy - 10 / z, 0.2 / z, t + ri);
    });
    const [ax, ay] = P(4.9, 52.37);
    ctx.save(); ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(ax, ay, 6 / z, 0, Math.PI * 2); ctx.fill(); ctx.restore();
    X.text(ctx, v.ams, ax - 14 / z, ay + 30 / z, { font: 'hand', size: 30 / z, color: C.ink, align: 'right', alpha: seg(age, e1 + 0.3, e1 + 0.6) });
    X.text(ctx, v.nl, ax + 58 / z, ay - 34 / z, { font: 'serif', size: 46 / z, color: C.pink, alpha: seg(age, e1 + 0.2, e1 + 0.5), stroke: 'rgba(246,241,230,0.85)' });
    // 튤립 핀 + 사치품 카드
    const pk = K(age, e3, 0.3);
    if (pk > 0) {
      ctx.save(); ctx.translate(ax, ay); ctx.scale(1 / z, 1 / z);
      X.slap(ctx, 0, 0, pk, () => pin(ctx, 0, 0, 1.2), { drop: -160, from: 1.0, spin: 0, seed: 8 });
      X.card(ctx, 250, -140, 300, 120, 0.04, { k: K(age, e3 + 0.25), seed: 12, inner: () => X.hand(ctx, v.lux, 0, 14, { size: 44, color: C.pink, maxW: 270 }) });
      coins(ctx, 200, 40, 6, eo(seg(age, e3 + 0.35, e3 + 0.9)));
      ctx.restore();
    }
  };

  V.specimen = (ctx, v, gage, t, b) => {                            // 셈페르 아우구스투스 (켄 번즈 + 빨간 동그라미)
    const age = t - b.t0, e0 = A(v, 'flame', 1.0), e1 = A(v, 'name', 1.8);
    X.blob(ctx, 470, 900, 320, 'rgba(198,75,95,0.12)', 9);
    X.polaroid(ctx, X.imgs.tulip, 470, 880, 400, 580, 0.04, { caption: v.caption, k: K(age, 0.1, 0.35), zoom: 1 + 0.25 * eo(seg(age, 0.3, e0 + 0.8)), fx: 0.5, fy: 0.33 });
    X.circle(ctx, 470, 760, 170, 150, seg(age, e0, e0 + 0.45), { seed: 3 });
    X.arrow(ctx, 900, 600, 670, 680, { k: seg(age, e0 + 0.2, e0 + 0.5), bend: -0.3, color: C.red });
    X.slap(ctx, 850, 560, K(age, e0 + 0.3), () => X.hand(ctx, v.note, 0, 0, { size: 62, color: C.red, rot: 0.04 }), { seed: 10 });
    X.tag(ctx, 720, 600, v.note2, { k: K(age, e1, 0.35), w: 320, h: 110, size: 40, seed: 2, rot: -0.05 });
  };

  V.scale = (ctx, v, gage, t, b) => {                               // 구근 1개 > 집 5채 (집이 하나씩 떨어져도 구근 쪽이 무거움)
    const age = t - b.t0, e0 = A(v, 'houses', 1.0), e1 = A(v, 'five', 1.6);
    let jig = 0;
    for (let i = 0; i < 5; i++) { const a = age - (e0 + i * 0.16 + 0.12); if (a > 0) jig += Math.exp(-a / 0.25) * Math.sin(a * 22) * 0.05; }
    const tilt = -0.22 + jig;
    const px = 540, py = 640, arm = 320;
    X.ink(ctx, { width: 7 });
    ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, 1080); ctx.moveTo(px - 110, 1080); ctx.lineTo(px + 110, 1080); ctx.stroke();
    const lx = px - Math.cos(tilt) * arm, ly = py - Math.sin(tilt) * arm, rx = px + Math.cos(tilt) * arm, ry = py + Math.sin(tilt) * arm;
    ctx.beginPath(); ctx.moveTo(lx, ly); ctx.lineTo(rx, ry); ctx.stroke();
    ctx.beginPath(); ctx.arc(px, py, 12, 0, Math.PI * 2); ctx.fill();
    [[lx, ly], [rx, ry]].forEach(([x, y]) => {
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 80, y + 130); ctx.moveTo(x, y); ctx.lineTo(x + 80, y + 130); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(x - 100, y + 130); ctx.quadraticCurveTo(x, y + 175, x + 100, y + 130); ctx.stroke();
    });
    ctx.save(); ctx.translate(lx, ly + 82); X.boil(ctx, 3, 0.8); bulbIcon(ctx, 0, 0, 0.85); ctx.restore();
    X.hand(ctx, v.bulb, lx, ly + 220, { size: 40, color: C.pink });
    for (let i = 0; i < 5; i++) {                                   // 위에서 툭 툭 떨어지는 집
      const k = seg(age, e0 + i * 0.16, e0 + i * 0.16 + 0.22);
      if (k <= 0) continue;
      const hx = rx - 66 + (i % 3) * 66, hy = ry + 72 - Math.floor(i / 3) * 72;
      ctx.save(); ctx.translate(0, -(1 - bounce(k)) * 420); house(ctx, hx, hy, 0.5); ctx.restore();
    }
    X.slap(ctx, 540, 1215, K(age, e1 + 0.1), () => X.serif(ctx, v.head, 0, 0, { size: 70, color: C.ink }), { seed: 11, from: 1.6 });
    X.hand(ctx, v.note, 540, 1290, { size: 40, color: C.gray, alpha: seg(age, e1 + 0.4, e1 + 0.7) });
  };

  V.wind = (ctx, v, gage, t, b) => {                                // 구근은 땅속(겨울잠) → 술집에선 종이 계약서
    const age = t - b.t0, ph = v.phase || 0;
    const g0 = ph ? -9 : A(v, 'ground', 1.5), b0 = ph ? A(v, 'bar', 0.2) : 99, p0 = ph ? A(v, 'paper', 0.9) : 99;
    const ga = ph ? 99 : age;
    X.slap(ctx, 430, 545, ph ? 1 : K(age, 0, 0.25), () => X.serif(ctx, v.head, 0, 0, { size: 66, color: C.ink }), { seed: 14 });
    ctx.save(); X.ink(ctx, { color: 'rgba(35,54,94,0.32)', width: 2.5 });                                        // 눈
    const r = M.rng(19);
    for (let i = 0; i < 30; i++) { const sx = r() * 1080, sy = r() * 520, sp = 30 + r() * 30; flake(ctx, (sx + t * 14) % 1100, 600 + ((sy + t * sp) % 520), 7 + r() * 6); }
    ctx.restore();
    X.hand(ctx, v.when || '1636~37년 겨울', 860, 552, { size: 40, color: C.gray, rot: 0.04, alpha: ph ? 1 : seg(age, 0.2, 0.5) });
    const gk = 1;                                                   // 땅 단면 (눈 덮인 흙 속 잠든 구근) — 처음부터, 구근은 'ground' 에 퐁
    if (gk > 0) {
      ctx.save();
      const top = 1100;
      ctx.fillStyle = 'rgba(150,115,80,0.34)';
      ctx.beginPath(); ctx.moveTo(-200, top);
      for (let x = -200; x <= 1280; x += 40) ctx.lineTo(x, top + Math.sin(x / 70) * 8);
      ctx.lineTo(1280, 1600); ctx.lineTo(-200, 1600); ctx.closePath(); ctx.fill();
      X.ink(ctx, { width: 4 }); ctx.beginPath();
      for (let x = -200; x <= 1280; x += 40) (x > -200 ? ctx.lineTo(x, top + Math.sin(x / 70) * 8) : ctx.moveTo(x, top));
      ctx.stroke();
      ctx.fillStyle = '#fbf8f1';
      for (let x = -180; x < 1280; x += 70) { ctx.beginPath(); ctx.ellipse(x, top - 6 + Math.sin(x / 70) * 8, 44, 13, 0, Math.PI, 0); ctx.fill(); }
      [[400, 1230, 0.6], [640, 1255, 0.55], [880, 1230, 0.6]].forEach(([x, y, s2], i) => {
        const bk = ph ? 1 : eb(seg(ga, g0 + i * 0.12, g0 + 0.3 + i * 0.12));
        if (bk <= 0) return;
        ctx.save(); ctx.translate(x, y); ctx.scale(bk * (1 + Math.sin(t * 2 + i) * 0.03), bk * (1 - Math.sin(t * 2 + i) * 0.03)); bulbIcon(ctx, 0, 0, s2); ctx.restore();
        X.hand(ctx, 'z', x + 50, y - 56 - ((t * 0.8 + i * 0.3) % 1) * 24, { size: 40, color: C.gray, alpha: 0.85 * Math.min(1, bk) });
      });
      X.hand(ctx, v.ground, 640, 1350, { size: 42, color: C.gray, alpha: ph ? 1 : seg(ga, g0 + 0.4, g0 + 0.7) });
      ctx.restore();
    }
    if (ph) {                                                       // 술집 그림 + 계약서들
      X.polaroid(ctx, X.imgs.tavern, 300, 805, 330, 420, -0.05, { k: K(age, b0, 0.35), print: true, zoom: 1.15, fx: 0.55, fy: 0.45, seed: 15 });
      X.hand(ctx, v.bar, 300, 1058, { size: 46, color: C.ink, alpha: seg(age, b0 + 0.2, b0 + 0.4) });
      [[640, 760, -0.08], [800, 730, 0.06], [940, 780, -0.03]].forEach(([x, y, rot], i) => {
        X.card(ctx, x, y, 150, 190, rot, { k: K(age, p0 + i * 0.12, 0.25), lines: true, tape: false, seed: 50 + i, from: 1.6,
          inner: () => X.serif(ctx, v.paper, 0, -40, { size: 34, color: C.ink }) });
      });
    }
  };

  V.wagon = (ctx, v, gage, t, b) => {                               // 〈플로라의 바보 마차〉: 바람에 밀려가는 마차 → '바람 장사' 쾅
    const age = t - b.t0, e0 = A(v, 'big', 1.0);
    X.polaroid(ctx, X.imgs.wagon, 540, 785, 840, 540, -0.02, { print: true, k: K(age, 0, 0.3), zoom: 1.08 + 0.12 * age / 3, fx: 0.42 + 0.1 * age / 3, fy: 0.5, seed: 16, amp: 0.3 });
    X.hand(ctx, v.credit, 540, 482, { size: 32, color: C.gray, alpha: seg(age, 0.3, 0.6) });
    ctx.save(); X.ink(ctx, { color: 'rgba(255,255,255,0.75)', width: 5 });                                        // 바람 줄기
    for (let i = 0; i < 5; i++) {
      const u = (age * 0.8 + i * 0.23) % 1.3, y = 640 + i * 95, x0 = -260 + u * 1400;
      ctx.beginPath(); ctx.moveTo(x0, y); ctx.bezierCurveTo(x0 + 120, y - 22, x0 + 200, y + 22, x0 + 270, y);
      ctx.arc(x0 + 270, y - 24, 24, Math.PI / 2, -Math.PI * 0.6, true); ctx.stroke();
    }
    ctx.restore();
    for (let i = 0; i < 4; i++) {                                   // 날아가는 계약서
      const u = ((age * 0.45 + i * 0.27) % 1.15), x = -120 + u * 1300, y = 620 + i * 140 + Math.sin(u * 9 + i) * 40;
      X.card(ctx, x, y, 110, 140, u * 9 + i, { lines: true, tape: false, seed: 60 + i, boil: false, inner: () => X.serif(ctx, '계약서', 0, -26, { size: 24, color: C.ink }) });
    }
    if (age > e0 - 0.1) {
      X.marker(ctx, 370, 1215, 480, seg(age, e0, e0 + 0.3), { width: 46 });
      X.slap(ctx, 610, 1235, K(age, e0 - 0.05, 0.22), () => X.serif(ctx, v.big, 0, 0, { size: 124, color: C.pink, stroke: '#fbf8f1' }), { from: 2.4, seed: 17 });
      X.dust(ctx, 610, 1195, age - e0 - 0.1, { seed: 4 });
      X.hand(ctx, v.sub, 610, 1315, { size: 40, color: C.gray, alpha: seg(age, e0 + 0.3, e0 + 0.5) });
    }
  };

  V.auction = (ctx, v, gage, t, b) => {                             // 알크마르 경매: 번호판이 오르고 → 탕! → 숫자 촤라락 → 낙찰
    const age = t - b.t0, hit = A(v, 'hit', 1.6), st = A(v, 'stamp', 2.6);
    [[290, 1120, 7], [420, 1140, 12], [760, 1135, 3], [890, 1115, 21]].forEach(([x, y, n], i) => {             // 손든 사람들
      const up = Math.max(0, Math.sin((age * 2.2 + i * 0.9) * Math.PI)) * (age < hit ? 1 : Math.exp(-(age - hit) * 3));
      ctx.save(); ctx.globalAlpha = 0.85; paddle(ctx, x, y - 50 * up, 0.9, n); ctx.restore();
    });
    const ang = age < hit ? 0.75 * (1 - M.ease.inCubic(seg(age, hit - 0.35, hit))) : 0.12 * Math.sin(seg(age, hit, hit + 0.3) * Math.PI);
    gavel(ctx, 210, 860, 1.0, ang);
    X.dust(ctx, 210, 930, age - hit, { seed: 6, power: 0.7 });
    X.card(ctx, 650, 830, 500, 430, 0.04, { lines: true, k: K(age, 0.05, 0.3), seed: 21, inner: () => {
      X.hand(ctx, v.date, 0, -130, { size: 44, color: C.ink });
      const val = age < hit ? 0 : Math.round(X.roll(0, v.amount, seg(age, hit, hit + 0.65)) / 100) * 100;
      const p = 1 + 0.3 * (1 - eo(seg(age, hit + 0.55, hit + 0.8)));
      ctx.save(); ctx.translate(0, 40); ctx.scale(p, p);
      X.serif(ctx, age < hit ? '?' : X.num(val), 0, 0, { size: 118, color: C.pink, maxW: 440 }); ctx.restore();
      X.serif(ctx, v.unit, 0, 120, { size: 52, color: C.ink, weight: 700 });
    } });
    X.stamp(ctx, v.stamp, 860, 1010, 80, -0.25, seg(age, st, st + 0.22));
    X.slap(ctx, 600, 1300, K(age, st + 0.25), () => X.hand(ctx, v.foot, 0, 0, { size: 52, color: C.pink }), { seed: 22 });
  };

  V.empty = (ctx, v, gage, t, b) => {                               // 사겠다는 사람이 펑펑 사라지고 회전초만 굴러감
    const age = t - b.t0, e0 = A(v, 'gone', 1.0);
    X.hand(ctx, v.head, 540, 600, { size: 68, color: C.ink });
    for (let i = 0; i < 5; i++) {
      const x = 180 + i * 180, tg = e0 + i * 0.14;
      if (age < tg) person(ctx, x, 960 + Math.sin(t * 3 + i) * 4, 1.15, 1);
      else {
        ctx.save(); ctx.globalAlpha *= 0.6; ctx.setLineDash([10, 10]); X.ink(ctx, { color: C.soft, width: 3 });
        ctx.beginPath(); ctx.arc(x, 880, 30, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
      }
      puff(ctx, x, 900, age - tg);
    }
    const wu = seg(age, e0 + 0.9, e0 + 2.6);                        // 회전초
    if (wu > 0 && wu < 1) { const wx = 1180 - wu * 1400; weed(ctx, wx, 1120 - Math.abs(Math.sin(wu * 12)) * 40, 46, -wu * 18); }
    X.slap(ctx, 540, 1250, K(age, e0 + 0.8), () => X.hand(ctx, '?', 0, 0, { size: 150, color: C.red }), { seed: 23 });
  };

  V.crash = (ctx, v, gage, t, b) => {                               // 연필이 그리던 그래프가 곤두박질 → '붕괴' 도장
    const age = t - b.t0, f0 = A(v, 'fall', 0.7), st = A(v, 'stamp', 1.8);
    const x0 = 150, x1 = 930, y0 = 1230, y1 = 590;
    X.ink(ctx, { width: 4 });
    ctx.beginPath(); ctx.moveTo(x0, y1 - 30); ctx.lineTo(x0, y0); ctx.lineTo(x1 + 30, y0); ctx.stroke();
    X.hand(ctx, v.tag, x0 + 14, y1 - 40, { size: 40, color: C.gray, align: 'left' });
    const k = age < f0 ? 0.78 * eo(seg(age, 0.0, f0)) : 0.78 + 0.22 * M.ease.inCubic(seg(age, f0, f0 + 0.32));
    const f = (u) => (u < 0.78 ? Math.pow(u / 0.78, 3) : 1 - Math.pow((u - 0.78) / 0.22, 0.6) * 0.92);
    const pt = (u) => [x0 + (x1 - x0) * u, y0 - (y0 - y1 - 50) * f(u)];
    ctx.save(); X.ink(ctx, { color: C.ink, width: 8 }); ctx.beginPath();
    for (let i = 0; i <= 120 * k; i++) { const [x, y] = pt(i / 120); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
    ctx.stroke(); ctx.restore();
    const [tx, ty] = pt(k);
    if (age < f0 + 0.4) pencil(ctx, tx, ty, 1, -0.9);
    const [px, py] = pt(0.78);
    const fallA = seg(age, f0 + 0.05, f0 + 0.6);                    // 꼭대기 튤립이 떨어져 튕김
    const ty2 = fallA <= 0 ? py - 70 : M.lerp(py - 70, y0 - 60, bounce(fallA));
    ctx.save(); ctx.translate(px + 60 * fallA, ty2); ctx.rotate(fallA * 2.4); tulipIcon(ctx, 0, 0, 0.45, { striped: true }); ctx.restore();
    if (k > 0.7) X.hand(ctx, v.peak, px, py - 140, { size: 46, color: C.red, alpha: seg(k, 0.7, 0.78) });
    X.dust(ctx, 760, y0 - 20, age - f0 - 0.3, { seed: 12, power: 0.9 });
    X.stamp(ctx, v.stamp, 690, 920, 110, -0.2, seg(age, st, st + 0.22), C.red);
  };

  V.monkeys = (ctx, v, gage, t, b) => {                             // 브뤼헐 2세: 투기꾼 = 원숭이 (그림 속으로 확대)
    const age = t - b.t0, e0 = A(v, 'paint', 0.6), e1 = A(v, 'monkey', 2.4);
    const zk = M.ease.inOutCubic(seg(age, e1 - 0.6, e1 + 0.4));
    X.polaroid(ctx, X.imgs.monkeys, 540, 800, 900, 600, -0.015, { print: true, k: 1, zoom: 1 + 1.25 * zk, fx: 0.5 + 0.12 * zk, fy: 0.5 + 0.3 * zk, seed: 18, amp: 0.25 });
    X.hand(ctx, v.credit, 540, 1150, { size: 32, color: C.gray, alpha: seg(age, e0, e0 + 0.3) });
    X.circle(ctx, 540, 820, 330, 230, seg(age, e1 + 0.3, e1 + 0.8), { seed: 8, width: 10 });
    X.marker(ctx, 330, 1240, 420, seg(age, e1 + 0.4, e1 + 0.8), { width: 34 });
    X.slap(ctx, 540, 1255, K(age, e1 + 0.35), () => X.hand(ctx, v.label, 0, 0, { size: 70, color: C.pink }), { seed: 19, from: 1.8 });
  };

  // 칠판 장 제목: 분필로 써지고, 핵심 낱말에 빨간 분필 동그라미 / 비밀 2는 '파산!' 풍선이 부풀어 오름
  V.chapter = (ctx, v, gage, t, b) => {
    const age = t - b.t0, e0 = A(v, 'reveal', 1.2), e1 = A(v, 'sick', e0 + 0.6);
    X.slap(ctx, 540, 560, K(age, 0.15, 0.25), () => X.hand(ctx, v.kicker, 0, 0, { size: 74, color: C.chalk }), { seed: 24 });
    X.wipe(ctx, 60, 640, 960, 120, seg(age, 0.2, 0.7), () => X.serif(ctx, v.head, 540, 730, { size: 86, color: C.chalk, maxW: 940 }));
    const fontPx = 96;
    X.wipe(ctx, 40, 780, 1000, 140, seg(age, e0, e0 + 0.55), () => X.serif(ctx, v.head2, 540, 880, { size: fontPx, color: '#ffffff', maxW: 960 }));
    X.marker(ctx, 120, 912, 840, seg(age, e0 + 0.4, e0 + 0.9), { alpha: 0.9, color: C.pink, width: 9 });
    if (v.word) {                                                  // 핵심 낱말 위치를 재서 동그라미
      ctx.save(); ctx.font = X.serifF(800, fontPx);
      const full = ctx.measureText(v.head2).width, sc = Math.min(1, 960 / full);
      const pre = ctx.measureText(v.head2.slice(0, v.head2.indexOf(v.word))).width * sc, ww = ctx.measureText(v.word).width * sc;
      ctx.restore();
      const cx = 540 - full * sc / 2 + pre + ww / 2;
      X.circle(ctx, cx, 852, ww * 0.75, 70, seg(age, e1, e1 + 0.4), { color: '#ff6b6b', seed: 4, width: 9 });
    }
    if (v.balloon) {                                               // 부풀어 오르는 '파산!' 풍선
      const g = 0.4 + 0.75 * eo(seg(age, e0, e0 + 1.0)) + Math.sin(t * 6) * 0.02;
      ctx.save(); ctx.translate(540, 1265); X.ink(ctx, { color: C.chalk, width: 4 });
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(14, 60, 0, 120); ctx.stroke();
      ctx.scale(g, g); ctx.fillStyle = 'rgba(198,75,95,0.35)';
      ctx.beginPath(); ctx.ellipse(0, -110, 100, 116, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      X.hand(ctx, v.balloon, 0, -90, { size: 64, color: C.chalk });
      ctx.restore();
    } else { ctx.save(); ctx.globalAlpha *= 0.85; tulipIcon(ctx, 540, 1150, 0.6, { color: C.chalk, fill: 'rgba(255,255,255,0.08)', striped: !!v.striped }); ctx.restore(); }
    ctx.save(); ctx.globalAlpha = 0.5; ctx.fillStyle = C.chalk;                                                     // 분필 가루
    const r = M.rng(9);
    for (let i = 0; i < 26; i++) { const a = age - e0 - r() * 0.5; if (a > 0 && a < 1) { ctx.globalAlpha = 0.45 * (1 - a); ctx.fillRect(160 + r() * 760, 900 + a * 120 + r() * 30, 3, 3); } }
    ctx.restore();
  };

  V.virus = (ctx, v, gage, t, b) => {                               // 진딧물이 걸어와 → 바이러스 → 줄무늬가 그려짐 → 1928
    const age = t - b.t0, e1 = A(v, 'virus', 0.8), e2 = A(v, 'petal', 1.6), e3 = A(v, 'year', 3.4);
    const wk = eo(seg(age, 0, 0.9)), wx = M.lerp(-120, 220, wk);
    ctx.save(); ctx.translate(wx, 770 + Math.sin(age * 18) * (wk < 1 ? 4 : 0)); aphid(ctx, 0, 0, 1.0); ctx.restore();
    X.hand(ctx, v.l1, 210, 920, { size: 48, color: C.ink, alpha: seg(age, 0.6, 0.8) });
    X.arrow(ctx, 360, 760, 455, 760, { k: seg(age, e1 - 0.3, e1), bend: 0.2 });
    [[530, 720, 42], [610, 800, 32], [505, 835, 28], [600, 690, 24]].forEach(([x, y, r], i) => {
      const a = eb(seg(age, e1 + i * 0.1, e1 + 0.3 + i * 0.1));
      if (a > 0) { ctx.save(); ctx.translate(x + Math.sin(t * 3 + i) * 6, y + Math.cos(t * 2.6 + i) * 6); ctx.scale(a, a); virus(ctx, 0, 0, r, t * 0.8 + i); ctx.restore(); }
    });
    X.hand(ctx, v.l2, 560, 940, { size: 48, color: C.pink, alpha: seg(age, e1 + 0.2, e1 + 0.4) });
    X.arrow(ctx, 660, 760, 740, 760, { k: seg(age, e2 - 0.3, e2), bend: 0.2 });
    const tk = eo(seg(age, e2 - 0.1, e2 + 0.3));
    tulipIcon(ctx, 860, 760, 1.15 * tk + 0.001);
    ctx.save(); ctx.beginPath(); ctx.rect(760, 1000 - 400 * seg(age, e2 + 0.1, e2 + 0.8), 200, 400); ctx.clip();   // 줄무늬가 아래에서 위로 칠해짐
    tulipIcon(ctx, 860, 760, 1.15 * tk + 0.001, { striped: true }); ctx.restore();
    X.hand(ctx, v.l3, 860, 1000, { size: 48, color: C.red, alpha: seg(age, e2 + 0.6, e2 + 0.8) });
    X.card(ctx, 540, 1200, 640, 190, -0.02, { k: K(age, e3, 0.3), seed: 25, from: 1.5, inner: () => {
      X.serif(ctx, v.foot, 0, -10, { size: 56, color: C.ink, maxW: 600 });
      X.hand(ctx, v.foot2, 0, 56, { size: 36, color: C.gray, maxW: 600 });
    } });
  };

  V.bulbs = (ctx, v, gage, t, b) => {                               // 건강한 구근은 새끼가 퐁퐁, 병든 구근은 하나뿐 → 귀하다 → 비싸다
    const age = t - b.t0, e1 = A(v, 'sick', 0.5), e2 = A(v, 'baby', 1.2), e3 = A(v, 'rare', 2.4);
    ctx.save(); ctx.translate(300, 820); X.boil(ctx, 5, 0.7); bulbIcon(ctx, 0, 0, 1.2); ctx.restore();
    [[-130, 80], [130, 80], [-95, 165], [105, 175]].forEach(([dx, dy], i) => {
      const a = eb(seg(age, 0.25 + i * 0.12, 0.5 + i * 0.12));
      if (a > 0) { ctx.save(); ctx.translate(300 + dx, 820 + dy); ctx.scale(a, a); bulbIcon(ctx, 0, 0, 0.4); ctx.restore(); }
    });
    X.hand(ctx, v.l1, 300, 1090, { size: 50, color: C.ink });
    X.slap(ctx, 780, 820, K(age, e1 - 0.05, 0.3), () => bulbIcon(ctx, 0, 0, 1.2, { fill: 'rgba(198,75,95,0.28)', color: C.pink }), { seed: 26 });
    const a = eb(seg(age, e2 + 0.3, e2 + 0.55));
    if (a > 0) { ctx.save(); ctx.translate(880, 960); ctx.scale(a, a); bulbIcon(ctx, 0, 0, 0.3, { color: C.pink }); ctx.restore(); }
    X.hand(ctx, v.l2, 780, 1090, { size: 50, color: C.pink, alpha: seg(age, e1, e1 + 0.3) });
    const xs = [290, 560, 830];
    v.chain.forEach((s, i) => {
      X.slap(ctx, xs[i], 1235, K(age, e3 + i * 0.25), () => X.hand(ctx, s, 0, 0, { size: 62, color: i === 2 ? C.red : C.ink }), { seed: 27 + i, from: 1.6 });
      if (i) X.arrow(ctx, xs[i - 1] + 110, 1215, xs[i] - 110, 1215, { k: seg(age, e3 + i * 0.25 - 0.1, e3 + i * 0.25 + 0.1), bend: -0.15, width: 5 });
    });
  };

  V.irony = (ctx, v, gage, t, b) => {                               // 집값을 주고 산 건 '병이 그린 무늬'
    const age = t - b.t0, e0 = A(v, 'house', 0.4), e1 = A(v, 'virus', 1.6);
    X.blob(ctx, 330, 880, 270, 'rgba(198,75,95,0.12)', 15);
    X.polaroid(ctx, X.imgs.tulip, 320, 860, 320, 450, -0.05, { k: K(age, 0, 0.3), zoom: 1.1, fx: 0.5, fy: 0.36, seed: 28 });
    X.tag(ctx, 535, 630, v.tag, { k: K(age, e0, 0.35), w: 170, h: 92, size: 46, seed: 1, rot: 0.12 });
    X.slap(ctx, 600, 900, K(age, e0 + 0.2), () => X.serif(ctx, '=', 0, 0, { size: 130, color: C.ink }), { seed: 29 });
    X.slap(ctx, 820, 860, K(age, e0 + 0.35), () => house(ctx, 0, 0, 1.4), { seed: 30 });
    [[230, 720, 36], [400, 770, 30], [300, 900, 32], [420, 950, 24]].forEach(([x, y, r], i) => {
      const a = eb(seg(age, e1 + i * 0.08, e1 + 0.3 + i * 0.08));
      if (a > 0) { ctx.save(); ctx.translate(x, y); ctx.scale(a, a); virus(ctx, 0, 0, r, t * 0.8 + i); ctx.restore(); }
    });
    X.circle(ctx, 320, 800, 190, 210, seg(age, e1 + 0.3, e1 + 0.7), { seed: 13 });
    X.marker(ctx, 470, 1222, 480, seg(age, e1 + 0.5, e1 + 0.9), { width: 34 });
    X.slap(ctx, 710, 1240, K(age, e1 + 0.45), () => X.hand(ctx, v.l1, 0, 0, { size: 70, color: C.red }), { seed: 31, from: 1.7 });
  };

  V.book = (ctx, v, gage, t, b) => {                                // 1841년 매케이의 책 (사건 200년 뒤)
    const age = t - b.t0, e0 = A(v, 'late', 0.8), e1 = A(v, 'year', 1.8);
    X.blob(ctx, 320, 880, 250, 'rgba(120,128,140,0.18)', 12);
    ctx.save(); ctx.translate(320, 880); X.boil(ctx, 6, 0.6); book(ctx, 0, 0, 340, 470, -0.05, v.lines); ctx.restore();
    const lx0 = 580, lx1 = 960, ly = 760, mk = eo(seg(age, e0, e0 + 0.8));
    X.ink(ctx, { width: 5 }); ctx.beginPath(); ctx.moveTo(lx0, ly); ctx.lineTo(lx1, ly); ctx.stroke();
    [[lx0, v.y0], [lx1, v.y1]].forEach(([x, s], i) => {
      ctx.beginPath(); ctx.moveTo(x, ly - 16); ctx.lineTo(x, ly + 16); ctx.stroke();
      X.serif(ctx, s, x, ly + 66, { size: 46, color: i ? C.pink : C.ink, alpha: i ? seg(age, e1 - 0.1, e1 + 0.2) : 1 });
    });
    ctx.save(); ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(M.lerp(lx0, lx1, mk), ly, 13, 0, Math.PI * 2); ctx.fill(); ctx.restore();
    X.arrow(ctx, lx0 + 10, ly - 40, lx0 + (lx1 - lx0) * mk, ly - 40, { k: mk > 0.05 ? 1 : 0, bend: -0.2, color: C.red, width: 5 });
    X.slap(ctx, 770, 660, K(age, e0 + 0.1), () => X.hand(ctx, v.l2, 0, 0, { size: 66, color: C.red }), { seed: 32, from: 1.7 });
    X.hand(ctx, v.l1, 770, 1000, { size: 52, color: C.ink, alpha: seg(age, 0.4, 0.6) });
  };

  V.goods = (ctx, v, gage, t, b) => {                               // 구근 하나 ⇄ 소·돼지·양·치즈·침대 더미 → (2단계) 2,500길더 '예시' 도장
    const age = t - b.t0, ph = v.phase || 0, AT = (k, d) => (ph ? -9 : A(v, k, d));
    const eb0 = AT('bulb', 0.4), eox = AT('ox', 1.2), epig = AT('pig', 2.0), esh = AT('sheep', 2.8), ech = AT('cheese', 3.6), ebed = AT('bed', 4.4);
    // 왼쪽: 벨벳 쿠션 위 구근 하나
    X.slap(ctx, 180, 860, ph ? 1 : K(age, eb0 - 0.1), () => {
      ctx.fillStyle = '#7a2e3b'; ctx.beginPath(); ctx.ellipse(0, 70, 120, 36, 0, 0, Math.PI * 2); ctx.fill();
      ctx.save(); X.boil(ctx, 7, 0.6); bulbIcon(ctx, 0, 0, 1.0); ctx.restore();
      X.hand(ctx, v.bulb, 0, 160, { size: 46, color: C.pink });
    }, { seed: 33 });
    X.serif(ctx, '⇄', 340, 880, { size: 90, color: C.ink, alpha: ph ? 1 : seg(age, eox - 0.2, eox) });
    // 오른쪽 더미 (아래에서 위로 쌓임)
    const grp = (te, n, fn, cols, x0, y0, dx, dy, s, lab, lx, ly) => {
      for (let i = 0; i < n; i++) {
        const k = ph ? 1 : K(age, te + i * 0.04, 0.22);
        if (k > 0) X.slap(ctx, x0 + (i % cols) * dx, y0 - Math.floor(i / cols) * dy, k, () => fn(ctx, 0, 0, s), { drop: -260, from: 1.0, spin: 0.3, seed: 40 + i, amp: 0.5 });
      }
      if (lab) X.slap(ctx, lx, ly, ph ? 1 : K(age, te + 0.15, 0.25), () => X.hand(ctx, lab, 0, 0, { size: 60, color: C.red, stroke: '#fbf8f1' }), { seed: 50, from: 1.8 });
    };
    grp(eox, v.ox, ox, 4, 485, 1300, 126, 0, 0.62, `×${v.ox}`, 395, 1300);
    grp(epig, v.pig, pig, 4, 495, 1190, 112, 66, 0.55, `×${v.pig}`, 400, 1170);
    grp(esh, v.sheep, sheep, 6, 478, 1040, 78, 62, 0.58, `×${v.sheep}`, 390, 1025);
    grp(ech, 1, cheese, 1, 580, 895, 0, 0, 0.72, v.cheese, 830, 900);
    const bk = ph ? 1 : K(age, ebed - 0.08, 0.25);                   // 침대가 위에서 쿵!
    if (bk > 0) X.slap(ctx, 690, 780, bk, () => bed(ctx, 0, 0, 1.05), { drop: -520, from: 1.0, spin: 0.25, seed: 55 });
    X.dust(ctx, 690, 840, age - ebed - 0.1, { seed: 14, power: 1.2 });
    if (ph) {                                                       // 2단계: 2,500길더 꼬리표 + '예시' 도장
      const e1 = A(v, 'price', 1.6), e2 = A(v, 'ex', 3.0);
      X.tag(ctx, 690, 520, v.total, { k: K(age, e1 - 0.05, 0.35), w: 330, h: 110, size: 52, seed: 3 });
      X.stamp(ctx, v.stamp, 690, 1010, 150, -0.22, seg(age, e2, e2 + 0.22), C.red);
    }
  };

  V.onion = (ctx, v, gage, t, b) => {                               // 양파인 줄 알고 먹은 선원 (매케이 책 일화)
    const age = t - b.t0, e1 = A(v, 'onion', 0.5), e2 = A(v, 'eat', 1.2), e3 = A(v, 'jail', 1.9), e4 = A(v, 'stamp', 2.8);
    X.blob(ctx, 580, 900, 230, 'rgba(205,180,140,0.22)', 21);
    const wk = eo(seg(age, 0, 0.7)), sx = M.lerp(-100, 240, wk);
    sailor(ctx, sx, 990 + (wk < 1 ? Math.abs(Math.sin(age * 12)) * -10 : 0), 1.3);
    const bob = Math.sin(t * 3) * 4;
    const bites = [[618, 790], [632, 822], [624, 856]].filter((_, i) => age > e2 + i * 0.09);
    ctx.save();
    if (bites.length) {
      ctx.beginPath(); ctx.rect(-200, 0, 1500, 2000);
      bites.forEach(([x, y]) => { ctx.moveTo(x + 22, y + bob); ctx.arc(x, y + bob, 22, 0, Math.PI * 2); });
      ctx.clip('evenodd');
    }
    bulbIcon(ctx, 580, 850 + bob, 1.1);
    ctx.restore();
    if (bites.length) {
      ctx.save(); X.ink(ctx, { width: 4 });
      bites.forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y + bob, 22, Math.PI * 0.6, Math.PI * 1.4); ctx.stroke(); });
      ctx.restore();
      X.slap(ctx, 740, 760, K(age, e2), () => X.hand(ctx, '와삭!', 0, 0, { size: 60, color: C.red, rot: 0.1 }), { seed: 34, from: 1.8 });
    }
    X.slap(ctx, 580, 670, K(age, e1 - 0.05), () => X.hand(ctx, v.q, 0, 0, { size: 60, color: C.ink }), { seed: 35 });
    bars(ctx, 110, 770, 260, 360, eo(seg(age, e3 - 0.15, e3 + 0.1)));
    X.dust(ctx, 240, 1130, age - e3, { seed: 15, power: 0.8 });
    X.hand(ctx, v.jail, 240, 745, { size: 50, color: C.red, alpha: seg(age, e3 + 0.1, e3 + 0.3) });
    X.stamp(ctx, v.stamp, 820, 1040, 104, -0.18, seg(age, e4, e4 + 0.22), C.red);
  };

  V.archive = (ctx, v, gage, t, b) => {                             // 기록 더미를 넘기고 넘겨서 → '6명 미만' 쾅
    const age = t - b.t0, e0 = A(v, 'dig', 1.2), e1 = A(v, 'big', 3.6);
    for (let i = 0; i < 6; i++) X.card(ctx, 330 + i * 8, 900 - i * 14, 400, 320, -0.12 + i * 0.05, { lines: true, seed: 20 + i, tape: false, k: K(age, i * 0.05, 0.25) });
    for (let i = 0; i < 7; i++) {                                   // 넘겨지는 종이들 (휙휙)
      const u = seg(age, e0 + i * 0.3, e0 + i * 0.3 + 0.55);
      if (u <= 0 || u >= 1 || age > e1 + 0.2) continue;
      const x = 340 + eo(u) * 420 * (i % 2 ? 1 : -0.6), y = 860 - Math.sin(u * Math.PI) * 220;
      X.card(ctx, x, y, 300, 240, u * (i % 2 ? 2.4 : -2.4), { lines: true, tape: false, seed: 70 + i, boil: false });
    }
    const mx = M.lerp(250, 480, 0.5 + 0.5 * Math.sin(age * 3.2));
    magnifier(ctx, mx, 860 + Math.cos(age * 2.5) * 30, 86);
    X.hand(ctx, v.l1, 790, 600, { size: 46, color: C.ink, alpha: seg(age, 0.4, 0.6), maxW: 380 });
    if (age < e1) X.serif(ctx, '?', 790, 860, { size: 170, color: C.soft, alpha: seg(age, 0.6, 0.9) * (0.6 + 0.4 * Math.sin(age * 8)) });
    X.slap(ctx, 790, 870, K(age, e1 - 0.03, 0.22), () => X.serif(ctx, String(v.big), 0, 0, { size: 230, color: C.red }), { from: 2.6, seed: 36 });
    X.dust(ctx, 790, 820, age - e1 - 0.1, { seed: 16, power: 1.2 });
    X.circle(ctx, 790, 800, 120, 140, seg(age, e1 + 0.35, e1 + 0.7), { seed: 6 });
    X.serif(ctx, v.unit, 790, 1010, { size: 58, color: C.ink, alpha: seg(age, e1 + 0.2, e1 + 0.4) });
    X.hand(ctx, v.foot, 560, 1290, { size: 40, color: C.gray, alpha: seg(age, 0.4, 0.6), maxW: 780 });
  };

  V.contract = (ctx, v, gage, t, b) => {                            // 계약서가 북 찢어짐 → 100% 막대가 3.5% 로 쪼그라듦
    const age = t - b.t0, e1 = A(v, 'tear', 0.5), e2 = A(v, 'fee', 2.6);
    const tk = eo(seg(age, e1, e1 + 0.4)), sp = 80 * tk;
    [-1, 1].forEach((sd) => {
      ctx.save(); ctx.translate(sd * sp, sd * 14 * tk); ctx.rotate(sd * 0.09 * tk);
      ctx.beginPath();
      const zig = (y) => 340 + Math.sin(y / 18) * 10;
      if (sd < 0) { ctx.moveTo(100, 600); for (let y = 600; y <= 1110; y += 10) ctx.lineTo(zig(y), y); ctx.lineTo(100, 1110); }
      else { ctx.moveTo(600, 600); for (let y = 600; y <= 1110; y += 10) ctx.lineTo(zig(y), y); ctx.lineTo(600, 1110); }
      ctx.closePath(); ctx.clip();
      X.card(ctx, 340, 850, 380, 460, 0, { lines: true, tape: false, seed: 31, boil: false });
      X.serif(ctx, v.doc, 340, 710, { size: 56, color: C.ink });
      X.hand(ctx, v.docsub, 340, 1020, { size: 42, color: C.gray });
      ctx.restore();
    });
    X.dust(ctx, 340, 850, age - e1, { seed: 17, n: 26, power: 0.8 });
    X.slap(ctx, 390, 1215, K(age, e1 + 0.3), () => X.hand(ctx, v.l1, 0, 0, { size: 56, color: C.red }), { seed: 37 });
    const base = 1120, H = 420, fk = seg(age, e2 - 0.7, e2 - 0.3);
    ctx.save(); ctx.globalAlpha = fk; X.ink(ctx, { width: 4 });
    ctx.beginPath(); ctx.moveTo(620, base); ctx.lineTo(950, base); ctx.stroke();
    ctx.fillStyle = 'rgba(35,54,94,0.12)'; ctx.fillRect(650, base - H, 120, H); ctx.strokeRect(650, base - H, 120, H);
    ctx.restore();
    X.hand(ctx, v.full, 710, base - H - 24, { size: 40, color: C.ink, alpha: fk });
    const shrink = seg(age, e2, e2 + 0.7), hh = H * (1 - (1 - 0.035) * M.ease.inOutCubic(shrink));
    if (age > e2 - 0.3) {
      ctx.save(); ctx.globalAlpha = Math.min(1, fk); ctx.fillStyle = C.red; ctx.fillRect(800, base - hh, 120, hh); ctx.restore();
      const val = X.roll(100, 3.5, shrink);
      X.serif(ctx, (shrink >= 1 ? v.fee : `${val.toFixed(shrink > 0.9 ? 1 : 0)}%`), 860, base - hh - 26, { size: 70, color: C.red, alpha: fk });
    }
    X.hand(ctx, v.where, 770, 1210, { size: 40, color: C.gray, alpha: seg(age, e2 + 0.6, e2 + 0.9), maxW: 300 });
  };

  V.golden = (ctx, v, gage, t, b) => {                              // 배는 떠나고 금화가 쏟아지고 그래프는 쭉
    const age = t - b.t0, e0 = A(v, 'gold', 1.4);
    X.blob(ctx, 330, 900, 250, 'rgba(214,170,80,0.22)', 25);
    ship(ctx, M.lerp(220, 380, seg(age, 0, 3.6)), 920, 0.95, t);
    const x0 = 610, x1 = 950, y0 = 1100;
    X.ink(ctx, { width: 4 }); ctx.beginPath(); ctx.moveTo(x0, 690); ctx.lineTo(x0, y0); ctx.lineTo(x1, y0); ctx.stroke();
    const k = seg(age, 0.1, e0 + 0.8);
    const yf = (u) => 1050 - 330 * Math.pow(u, 1.25) + Math.sin(u * 14) * 8;
    ctx.save(); X.ink(ctx, { color: C.ink, width: 8 }); ctx.beginPath();
    for (let i = 0; i <= 50 * k; i++) { const u = i / 50, x = x0 + 10 + (x1 - x0 - 20) * u; i ? ctx.lineTo(x, yf(u)) : ctx.moveTo(x, yf(u)); }
    ctx.stroke(); ctx.restore();
    if (k > 0.2) {
      const dx = x0 + 10 + (x1 - x0 - 20) * 0.2;
      ctx.save(); ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(dx, yf(0.2), 11, 0, Math.PI * 2); ctx.fill(); ctx.restore();
      X.hand(ctx, v.tag, dx + 70, yf(0.2) + 66, { size: 34, color: C.gray, alpha: seg(k, 0.2, 0.35) });
    }
    const r = M.rng(5);
    for (let i = 0; i < 22; i++) {                                  // 금화 비
      const t0 = e0 + r() * 0.8, a = age - t0, x = 120 + r() * 840;
      if (a < 0) { r(); continue; }
      const y = 450 + a * a * 1600, rot = a * 9 + i;
      if (y > 1500) { r(); continue; }
      ctx.save(); ctx.translate(x, y); ctx.scale(Math.cos(rot), 1); X.ink(ctx, { width: 3 }); ctx.fillStyle = '#e9c35a';
      ctx.beginPath(); ctx.arc(0, 0, 20, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); ctx.restore();
      r();
    }
    for (let i = 0; i < 6; i++) X.sparkle(ctx, 630 + (i * 61) % 320, 620 + (i * 97) % 300, 1 + 0.4 * Math.sin(t * 6 + i), seg(age, e0 + 0.2 + i * 0.1, e0 + 0.4 + i * 0.1) * (0.6 + 0.4 * Math.sin(t * 7 + i)));
    X.marker(ctx, 590, 598, 350, seg(age, e0, e0 + 0.4), { color: '#f2c94c', width: 40 });
    X.slap(ctx, 765, 610, K(age, e0 - 0.05), () => X.serif(ctx, v.head, 0, 0, { size: 74, color: C.pink }), { seed: 38, from: 1.8 });
    X.hand(ctx, v.note, 540, 1290, { size: 42, color: C.gray, alpha: seg(age, e0 + 0.4, e0 + 0.7), maxW: 760 });
  };

  V.spread = (ctx, v, gage, t, b) => {                              // 무서운 이야기가 퍼져 나감 (1 → 6 → 12 → 18)
    const age = t - b.t0, cx = 540, cy = 860, e0 = A(v, 'why', 2.0);
    const rings = [[0, 1, 0], [215, 6, e0], [335, 12, e0 + 0.35], [430, 18, e0 + 0.7]];
    rings.forEach(([rad, n, d0], ri) => {
      for (let i = 0; i < n; i++) {
        const a = (i / n) * Math.PI * 2 + ri * 0.3, x = cx + Math.cos(a) * rad * 1.05, y = cy + Math.sin(a) * rad * 0.72;
        const k = eb(seg(age, d0 + i * 0.03, d0 + 0.25 + i * 0.03));
        if (k <= 0) continue;
        if (ri) { ctx.save(); ctx.globalAlpha *= 0.4 * k; X.ink(ctx, { color: C.soft, width: 2 }); ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(x, y); ctx.stroke(); ctx.restore(); }
        ctx.save(); ctx.translate(x, y + Math.sin(t * 3 + i) * 4); ctx.scale(k, k);
        const w = ri ? (ri === 3 ? 120 : 146) : 300, h = ri ? (ri === 3 ? 62 : 76) : 124;
        X.shadowed(ctx, () => { ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 26); ctx.fillStyle = ri ? C.paper2 : C.red; ctx.fill(); }, { blur: 10 });
        ctx.beginPath(); ctx.moveTo(-10, h / 2 - 2); ctx.lineTo(-24, h / 2 + 18); ctx.lineTo(8, h / 2 - 2); ctx.fillStyle = ri ? C.paper2 : C.red; ctx.fill();
        X.hand(ctx, ri ? v.words[(i + ri) % v.words.length] : v.center, 0, ri ? 12 : 20, { size: ri ? (ri === 3 ? 32 : 38) : 60, color: ri ? C.ink : '#fff', maxW: w - 18 });
        ctx.restore();
      }
    });
    X.slap(ctx, 540, 1300, K(age, e0 + 1.1), () => X.serif(ctx, v.foot, 0, 0, { size: 52, color: C.ink, maxW: 820 }), { seed: 39 });
  };

  V.ab = (ctx, v, gage, t, b) => {                                  // 댓글 A/B 질문
    const age = t - b.t0;
    X.slap(ctx, 540, 580, K(age, 0.2, 0.25), () => X.serif(ctx, v.q, 0, 0, { size: 78, color: C.ink }), { seed: 41 });
    [[300, -0.05, 'A', v.a, C.pink, A(v, 'a', 1.0)], [770, 0.05, 'B', v.b, C.ink, A(v, 'b', 1.8)]].forEach(([x, rot, lab, txt, col, d0]) => {
      X.card(ctx, x, 900, 360, 400, rot, { k: K(age, d0 - 0.05, 0.3), seed: lab === 'A' ? 41 : 42, from: 1.5, inner: () => {
        ctx.fillStyle = col; ctx.beginPath(); ctx.arc(0, -100, 58, 0, Math.PI * 2); ctx.fill();
        X.serif(ctx, lab, 0, -76, { size: 70, color: '#fff' });
        String(txt).split('\n').forEach((ln, i) => X.serif(ctx, ln, 0, 50 + i * 68, { size: 60, color: col, maxW: 320 }));
      } });
    });
    X.serif(ctx, 'VS', 540, 930, { size: 64, color: C.red, alpha: seg(age, A(v, 'b', 1.8), A(v, 'b', 1.8) + 0.2) });
    const f0 = A(v, 'foot', 3.0);
    X.marker(ctx, 230, 1232, 620, seg(age, f0, f0 + 0.4), { width: 34 });
    X.slap(ctx, 540, 1250, K(age, f0 - 0.05), () => X.hand(ctx, v.foot, 0, 0, { size: 66, color: C.red }), { seed: 43, from: 1.6 });
  };
})();
