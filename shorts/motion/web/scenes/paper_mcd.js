// scenes/paper_mcd.js — 종이 콜라주 롱폼 '맥도날드는 햄버거 회사가 아니다' 편 그림
// X.I 아이콘: mcd_burger · mcd_fries · mcd_mixer(멀티믹서) · mcd_arch(황금 아치 간판) · mcd_stand(1950년대 매장) · mcd_lot(땅) ·
//            mcd_deed(땅 문서) · mcd_rent(월세 청구서) · mcd_key(열쇠) · mcd_check(수표) · mcd_shake(악수)
// 조각 종류: mcd_pie (원그래프, 스스로 그려짐) · mcd_flow (돈이 흐르는 점선 화살표)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, I = X.I, PI2 = Math.PI * 2;
  const def = (name, fn) => {
    I[name] = (ctx, x = 0, y = 0, s = 1, o = {}) => {
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { color: o.color || C.ink, width: o.width || 5 }); fn(ctx, o); ctx.restore();
    };
  };
  const fs = (c) => { c.fill(); c.stroke(); };
  const RED = '#d6322f', YEL = '#f2b632', BUN = '#e2a35a', BUN2 = '#c8843f';

  // 햄버거 (가운데 기준, 폭 ≈ 260). o.bite = 한입 베어 문 자국
  def('mcd_burger', (c, o) => {
    c.save();
    if (o.bite) { c.beginPath(); c.rect(-200, -160, 400, 320); [[118, -40, 34], [128, 6, 30], [116, 46, 30]].forEach(([x, y, r]) => { c.moveTo(x + r, y); c.arc(x, y, r, 0, PI2, true); }); c.clip('evenodd'); }
    c.fillStyle = BUN2; c.beginPath(); c.roundRect(-128, 52, 256, 46, [8, 8, 26, 26]); fs(c);                // 아래 빵
    c.fillStyle = '#6b3b20'; c.beginPath(); c.roundRect(-136, 14, 272, 44, 20); fs(c);                       // 고기
    c.fillStyle = 'rgba(255,255,255,0.18)'; c.fillRect(-110, 22, 200, 6);
    c.fillStyle = '#f7c531'; c.beginPath(); c.moveTo(-140, 12); c.lineTo(140, 12); c.lineTo(118, 22); c.lineTo(96, 46); c.lineTo(76, 22);     // 치즈 (녹아 흘러내림)
    c.lineTo(-40, 22); c.lineTo(-62, 50); c.lineTo(-84, 22); c.lineTo(-140, 22); c.closePath(); fs(c);
    c.fillStyle = '#6fae4a'; c.beginPath(); c.moveTo(-146, 6);                                                  // 상추 (물결)
    for (let x = -146; x <= 146; x += 24) c.quadraticCurveTo(x + 12, 22, x + 24, 4);
    c.lineTo(146, -6); c.lineTo(-146, -6); c.closePath(); fs(c);
    c.fillStyle = BUN; c.beginPath(); c.moveTo(-138, -2); c.quadraticCurveTo(-140, -118, 0, -122); c.quadraticCurveTo(140, -118, 138, -2); c.closePath(); fs(c);   // 위 빵
    c.fillStyle = 'rgba(255,255,255,0.22)'; c.beginPath(); c.ellipse(-50, -78, 48, 18, -0.3, 0, PI2); c.fill();
    c.fillStyle = '#fbf3dc'; c.lineWidth = 2;                                                                   // 참깨
    [[-80, -60], [-30, -92], [20, -70], [70, -88], [96, -44], [-6, -40], [-96, -24], [44, -30]].forEach(([x, y], i) => { c.beginPath(); c.ellipse(x, y, 9, 5, i * 0.7, 0, PI2); fs(c); });
    c.restore();
  });
  // 감자튀김 (빨간 갑)
  def('mcd_fries', (c, o) => {
    const r = M.rng(4);
    for (let i = 0; i < 11; i++) {
      const x = -70 + i * 14 + (r() - 0.5) * 6, h = 120 + r() * 60, a = (r() - 0.5) * 0.25;
      c.save(); c.translate(x, 0); c.rotate(a); c.fillStyle = '#f6c84c'; c.fillRect(-9, -h, 18, h); c.strokeRect(-9, -h, 18, h); c.restore();
    }
    c.fillStyle = o.fill || RED; c.beginPath(); c.moveTo(-96, -40); c.quadraticCurveTo(0, -10, 96, -40); c.lineTo(76, 120); c.lineTo(-76, 120); c.closePath(); fs(c);
    if (o.label) X.text(c, o.label, 0, 60, { font: 'serif', size: 40, color: '#ffe08a', maxW: 140 });
  });
  // 멀티믹서 (밀크셰이크 기계, 축 5개) — 레이 크록이 팔던 물건
  def('mcd_mixer', (c, o) => {
    const n = o.n || 5, w = 64 * n + 40;
    c.fillStyle = o.fill || '#9fd3c7';
    c.beginPath(); c.roundRect(-w / 2, -150, w, 70, 26); fs(c);                                                 // 머리 (모터 덮개)
    c.fillStyle = 'rgba(255,255,255,0.35)'; c.fillRect(-w / 2 + 20, -140, w - 40, 12);
    c.fillStyle = o.fill || '#9fd3c7'; c.beginPath(); c.roundRect(-30, -90, 60, 210, 10); fs(c);              // 기둥
    c.fillStyle = '#8b9aa8'; c.beginPath(); c.roundRect(-w / 2 - 10, 112, w + 20, 34, 10); fs(c);             // 받침
    for (let i = 0; i < n; i++) {
      const x = -w / 2 + 52 + i * 64;
      c.lineWidth = 4; c.beginPath(); c.moveTo(x, -80); c.lineTo(x, 34); c.stroke();                         // 축
      c.lineWidth = 5; c.fillStyle = '#d7dde3'; c.beginPath(); c.moveTo(x - 24, 0); c.lineTo(x + 24, 0); c.lineTo(x + 18, 104); c.lineTo(x - 18, 104); c.closePath(); fs(c);   // 컵
      c.fillStyle = 'rgba(255,255,255,0.6)'; c.fillRect(x - 14, 10, 6, 84);
    }
    if (o.label) X.text(c, o.label, 0, -104, { font: 'serif', size: 30, color: C.ink, maxW: w - 40 });
  });
  // 황금 아치 간판 (기둥 위 두 아치 + 빨간 판). o.top 판 글 · o.price 가격 딱지
  def('mcd_arch', (c, o) => {
    c.lineCap = 'butt';
    const arc = (k) => { c.beginPath(); c.moveTo(k * 140 - 70, 150); c.bezierCurveTo(k * 140 - 70, -190, k * 140 + 70, -190, k * 140 + 70, 150); };
    [[36, C.ink], [27, YEL]].forEach(([lw, col]) => { c.lineWidth = lw; c.strokeStyle = col; [-1, 1].forEach((k) => { arc(k); c.stroke(); }); });   // 테두리 → 노랑
    c.lineWidth = 6; c.strokeStyle = 'rgba(255,255,255,0.35)'; [-1, 1].forEach((k) => { c.beginPath(); c.moveTo(k * 140 - 76, 140); c.bezierCurveTo(k * 140 - 76, -170, k * 140 + 20, -186, k * 140 + 40, -80); c.stroke(); });
    c.lineWidth = 5; c.strokeStyle = C.ink;
    c.fillStyle = o.board || RED; c.beginPath(); c.roundRect(-190, 10, 380, 96, 10); fs(c);
    X.text(c, o.top || 'HAMBURGERS', 0, 74, { font: 'serif', size: 50, color: '#ffffff', maxW: 340 });
    if (o.price) {
      c.save(); c.translate(150, -40); c.rotate(0.12); c.fillStyle = '#fffdf6'; c.beginPath(); c.roundRect(-58, -40, 116, 80, 8); fs(c);
      X.text(c, o.price, 0, 18, { font: 'serif', size: 46, color: RED, maxW: 100 }); c.restore();
    }
  });
  // 1950년대 매장 (빨강·흰 줄무늬 벽 + 지붕을 뚫은 두 아치). (x, y) = 바닥 가운데
  def('mcd_stand', (c, o) => {
    c.fillStyle = '#f6f1e6'; c.fillRect(-220, -150, 440, 150); c.strokeRect(-220, -150, 440, 150);
    for (let i = 0; i < 11; i++) { c.fillStyle = i % 2 ? '#ffffff' : RED; c.fillRect(-220 + i * 40, -60, 40, 60); }
    c.strokeRect(-220, -60, 440, 60);
    c.fillStyle = 'rgba(120,170,220,0.4)'; c.fillRect(-190, -140, 380, 70); c.strokeRect(-190, -140, 380, 70);
    c.lineWidth = 3; for (let x = -190; x < 190; x += 76) { c.beginPath(); c.moveTo(x, -140); c.lineTo(x, -70); c.stroke(); }
    c.lineWidth = 5; c.fillStyle = '#d9d2c2'; c.beginPath(); c.moveTo(-250, -150); c.lineTo(250, -150); c.lineTo(230, -184); c.lineTo(-210, -196); c.closePath(); fs(c);   // 기울어진 지붕
    [[26, C.ink], [18, YEL]].forEach(([lw, col]) => {
      c.lineWidth = lw; c.strokeStyle = col;
      [-150, 150].forEach((x) => { c.beginPath(); c.moveTo(x - 46, -150); c.bezierCurveTo(x - 46, -330, x + 46, -330, x + 46, -150); c.stroke(); });
    });
    c.lineWidth = 5; c.strokeStyle = C.ink;
    if (o.sign) { c.fillStyle = RED; c.beginPath(); c.roundRect(-120, -250, 240, 56, 8); fs(c); X.text(c, o.sign, 0, -210, { font: 'serif', size: 34, color: '#ffffff', maxW: 220 }); }
  });
  // 땅 (잔디 판 + 말뚝·줄 + 깃발). o.label 깃발 글 · o.fill 잔디색
  def('mcd_lot', (c, o) => {
    const w = o.w || 300, d = o.d || 120;
    c.fillStyle = o.fill || '#a9c77e'; c.beginPath(); c.moveTo(-w / 2, 20); c.lineTo(-w / 2 + d * 0.6, -d * 0.6); c.lineTo(w / 2 + d * 0.6, -d * 0.6); c.lineTo(w / 2, 20); c.closePath(); fs(c);
    c.fillStyle = '#8a6a44'; c.beginPath(); c.moveTo(-w / 2, 20); c.lineTo(w / 2, 20); c.lineTo(w / 2, 46); c.lineTo(-w / 2, 46); c.closePath(); fs(c);
    c.strokeStyle = 'rgba(70,110,40,0.55)'; c.lineWidth = 3; const r = M.rng(8);
    for (let i = 0; i < 26; i++) { const x = -w / 2 + 30 + r() * (w - 20), y = -r() * d * 0.5; c.beginPath(); c.moveTo(x, y); c.lineTo(x - 4, y - 12); c.moveTo(x, y); c.lineTo(x + 5, y - 11); c.stroke(); }
    c.strokeStyle = C.ink; c.lineWidth = 5;
    const posts = [[-w / 2 + 14, 10], [-w / 2 + d * 0.6, -d * 0.6 + 8], [w / 2 + d * 0.6 - 14, -d * 0.6 + 8], [w / 2 - 12, 10]];
    posts.forEach(([x, y]) => { c.fillStyle = '#c9a26b'; c.fillRect(x - 6, y - 50, 12, 52); c.strokeRect(x - 6, y - 50, 12, 52); });
    c.strokeStyle = RED; c.lineWidth = 3; c.beginPath(); posts.concat([posts[0]]).forEach(([x, y], i) => (i ? c.lineTo(x, y - 40) : c.moveTo(x, y - 40))); c.stroke();
    if (o.label) {
      const fx = w / 2 - 40, fy = -40;
      c.strokeStyle = C.ink; c.lineWidth = 5; c.beginPath(); c.moveTo(fx, fy); c.lineTo(fx, fy - 150); c.stroke();
      c.fillStyle = o.flag || RED; c.beginPath(); c.moveTo(fx, fy - 150); c.lineTo(fx + 130, fy - 128); c.lineTo(fx, fy - 98); c.closePath(); fs(c);
      X.text(c, o.label, fx + 50, fy - 116, { font: 'hand', size: 30, color: '#ffffff', maxW: 90 });
    }
  });
  // 땅 문서 (o.title · o.sub). 빨간 인장
  def('mcd_deed', (c, o) => {
    const w = o.w || 260, h = o.h || 330;
    c.fillStyle = '#f3ead2'; c.fillRect(-w / 2, -h / 2, w, h); c.strokeRect(-w / 2, -h / 2, w, h);
    c.lineWidth = 3; c.strokeRect(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24);
    X.text(c, o.title || '토지 소유권', 0, -h / 2 + 64, { font: 'serif', size: 38, color: C.ink, maxW: w - 50 });
    if (o.sub) X.text(c, o.sub, 0, -h / 2 + 106, { font: 'hand', size: 30, color: C.gray, maxW: w - 50 });
    c.fillStyle = 'rgba(35,54,94,0.25)'; for (let i = 0; i < 5; i++) c.fillRect(-w / 2 + 34, -h / 2 + 136 + i * 26, w - 68 - (i % 2) * 40, 8);
    c.fillStyle = RED; c.beginPath(); c.arc(w / 2 - 56, h / 2 - 56, 30, 0, PI2); c.fill();
    c.strokeStyle = '#fbe0d0'; c.lineWidth = 3; c.beginPath(); c.arc(w / 2 - 56, h / 2 - 56, 20, 0, PI2); c.stroke();
  });
  // 월세 청구서 (o.title · o.amount 큰 글 · o.sub 아래 작은 글)
  def('mcd_rent', (c, o) => {
    const w = o.w || 300, h = o.h || 360, r = M.rng(6);
    c.fillStyle = '#fffdf6'; c.beginPath(); c.moveTo(-w / 2, -h / 2);
    for (let x = -w / 2; x < w / 2; x += 20) c.lineTo(x + 10, -h / 2 + (r() < 0.5 ? 6 : -2));
    c.lineTo(w / 2, -h / 2); c.lineTo(w / 2, h / 2); for (let x = w / 2; x > -w / 2; x -= 20) c.lineTo(x - 10, h / 2 + 8 * (Math.floor(x / 20) % 2 ? 1 : -1));
    c.lineTo(-w / 2, h / 2); c.closePath(); fs(c);
    X.text(c, o.title || '월세 청구서', 0, -h / 2 + 62, { font: 'serif', size: 40, color: C.ink, maxW: w - 40 });
    c.setLineDash([8, 8]); c.lineWidth = 3; c.beginPath(); c.moveTo(-w / 2 + 24, -h / 2 + 90); c.lineTo(w / 2 - 24, -h / 2 + 90); c.stroke(); c.setLineDash([]);
    c.fillStyle = 'rgba(35,54,94,0.22)'; for (let i = 0; i < 3; i++) c.fillRect(-w / 2 + 30, -h / 2 + 118 + i * 28, w - 60 - i * 50, 8);
    if (o.amount) X.text(c, o.amount, 0, h / 2 - 90, { font: 'serif', size: o.size || 56, color: RED, maxW: w - 40 });
    if (o.sub) X.text(c, o.sub, 0, h / 2 - 40, { font: 'hand', size: 30, color: C.gray, maxW: w - 40 });
  });
  // 큰 열쇠 (건물주)
  def('mcd_key', (c, o) => {
    c.fillStyle = o.fill || '#d9a53f';
    c.beginPath(); c.arc(-110, 0, 58, 0, PI2); c.moveTo(-82, 0); c.arc(-110, 0, 26, 0, PI2, true); c.fill('evenodd'); c.stroke();
    c.beginPath(); c.arc(-110, 0, 26, 0, PI2); c.stroke();
    c.beginPath(); c.roundRect(-56, -14, 200, 28, 6); fs(c);
    c.beginPath(); c.moveTo(100, 14); c.lineTo(100, 52); c.lineTo(122, 52); c.lineTo(122, 34); c.lineTo(140, 34); c.lineTo(140, 14); c.closePath(); fs(c);
    c.fillStyle = 'rgba(255,255,255,0.35)'; c.fillRect(-50, -8, 180, 6);
  });
  // 수표 (o.to 받는 사람 · o.amount 금액 · o.memo)
  def('mcd_check', (c, o) => {
    const w = o.w || 520, h = o.h || 230;
    c.fillStyle = '#e4efe0'; c.fillRect(-w / 2, -h / 2, w, h); c.strokeRect(-w / 2, -h / 2, w, h);
    c.strokeStyle = 'rgba(60,110,80,0.25)'; c.lineWidth = 2; for (let y = -h / 2 + 10; y < h / 2; y += 12) { c.beginPath(); c.moveTo(-w / 2 + 6, y); c.lineTo(w / 2 - 6, y); c.stroke(); }
    c.strokeStyle = C.ink; c.lineWidth = 3;
    X.text(c, 'PAY TO', -w / 2 + 30, -h / 2 + 64, { font: 'serif', size: 24, color: C.gray, align: 'left' });
    X.text(c, o.to || '', -w / 2 + 140, -h / 2 + 66, { font: 'hand', size: 38, color: C.ink, align: 'left', maxW: w - 340 });
    c.beginPath(); c.moveTo(-w / 2 + 130, -h / 2 + 76); c.lineTo(w / 2 - 190, -h / 2 + 76); c.stroke();
    c.fillStyle = '#fffdf6'; c.fillRect(w / 2 - 176, -h / 2 + 26, 150, 58); c.strokeRect(w / 2 - 176, -h / 2 + 26, 150, 58);
    X.text(c, o.amount || '', w / 2 - 101, -h / 2 + 68, { font: 'serif', size: 34, color: RED, maxW: 140 });
    if (o.memo) X.text(c, o.memo, -w / 2 + 30, h / 2 - 34, { font: 'hand', size: 32, color: C.ink, align: 'left', maxW: w * 0.5 });
    c.beginPath(); c.moveTo(w / 2 - 230, h / 2 - 40); c.lineTo(w / 2 - 30, h / 2 - 40); c.stroke();
    X.text(c, o.sign || 'R. Kroc', w / 2 - 130, h / 2 - 50, { font: 'hand', size: 36, color: '#2f4f8f', maxW: 190 });
  });
  // 악수 (말로 한 약속)
  def('mcd_shake', (c, o) => {
    [[-1, o.left || '#34466f'], [1, o.right || '#7a4a2e']].forEach(([k, sleeve]) => {
      c.save(); c.scale(k, 1);
      c.fillStyle = sleeve; c.beginPath(); c.moveTo(-230, -40); c.lineTo(-110, -46); c.lineTo(-100, 40); c.lineTo(-230, 50); c.closePath(); fs(c);
      c.fillStyle = '#f6f1e6'; c.fillRect(-116, -50, 26, 96); c.strokeRect(-116, -50, 26, 96);
      c.restore();
    });
    c.fillStyle = '#f0c6a0';
    c.beginPath(); c.moveTo(-92, -36); c.quadraticCurveTo(-30, -70, 30, -40); c.quadraticCurveTo(70, -26, 92, -30); c.lineTo(92, 34); c.quadraticCurveTo(30, 56, -20, 44); c.quadraticCurveTo(-60, 40, -92, 36); c.closePath(); fs(c);
    c.lineWidth = 3; [-30, 0, 30].forEach((x) => { c.beginPath(); c.moveTo(x, -38); c.quadraticCurveTo(x + 12, 0, x + 4, 40); c.stroke(); });
    c.lineWidth = 5; c.beginPath(); c.moveTo(-60, -50); c.quadraticCurveTo(-20, -60, 20, -48); c.stroke();
  });

  // 작은 프로펠러 비행기 (오른쪽을 봄)
  def('mcd_plane', (c, o) => {
    c.fillStyle = o.fill || '#e9e2d3';
    c.beginPath(); c.moveTo(-150, -6); c.quadraticCurveTo(-60, -34, 110, -22); c.quadraticCurveTo(150, -14, 150, 0); c.quadraticCurveTo(150, 14, 110, 18); c.lineTo(-150, 10); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = o.wing || '#d6322f'; c.beginPath(); c.moveTo(-10, 0); c.lineTo(40, 0); c.lineTo(-30, 96); c.lineTo(-70, 96); c.closePath(); c.fill(); c.stroke();
    c.beginPath(); c.moveTo(-10, -8); c.lineTo(30, -8); c.lineTo(-20, -86); c.lineTo(-54, -86); c.closePath(); c.fill(); c.stroke();
    c.beginPath(); c.moveTo(-150, -6); c.lineTo(-176, -60); c.lineTo(-136, -60); c.lineTo(-112, -10); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = 'rgba(120,170,220,0.6)'; c.beginPath(); c.ellipse(80, -14, 22, 9, 0, 0, PI2); c.fill(); c.stroke();
    const a = (X.S.t || 0) * 40;                                                        // 프로펠러 회전
    c.save(); c.translate(152, 0); c.scale(1, Math.cos(a)); c.lineWidth = 6; c.beginPath(); c.moveTo(0, -46); c.lineTo(0, 46); c.stroke(); c.restore();
  });
  // 교회 (첨탑·십자가). (x, y) = 바닥 가운데
  def('mcd_church', (c, o) => {
    c.fillStyle = o.fill || '#f6f1e6';
    c.beginPath(); c.moveTo(-90, 0); c.lineTo(-90, -110); c.lineTo(0, -170); c.lineTo(90, -110); c.lineTo(90, 0); c.closePath(); fs(c);
    c.beginPath(); c.rect(-34, -250, 68, 110); fs(c);
    c.fillStyle = o.roof || '#5f6f8f'; c.beginPath(); c.moveTo(-44, -250); c.lineTo(0, -350); c.lineTo(44, -250); c.closePath(); fs(c);
    c.lineWidth = 6; c.beginPath(); c.moveTo(0, -350); c.lineTo(0, -400); c.moveTo(-16, -384); c.lineTo(16, -384); c.stroke();
    c.lineWidth = 5; c.fillStyle = '#c9b49a'; c.beginPath(); c.moveTo(-24, 0); c.lineTo(-24, -60); c.quadraticCurveTo(0, -84, 24, -60); c.lineTo(24, 0); c.closePath(); fs(c);
    c.fillStyle = 'rgba(120,170,220,0.5)'; c.beginPath(); c.arc(0, -212, 16, 0, PI2); fs(c);
  });
  // 학교 (깃발·시계). (x, y) = 바닥 가운데
  def('mcd_school', (c, o) => {
    c.fillStyle = o.fill || '#e8c9a0'; c.fillRect(-150, -130, 300, 130); c.strokeRect(-150, -130, 300, 130);
    c.fillStyle = '#c96b4b'; c.beginPath(); c.moveTo(-170, -130); c.lineTo(0, -200); c.lineTo(170, -130); c.closePath(); fs(c);
    c.fillStyle = '#fbf8f1'; c.beginPath(); c.arc(0, -150, 22, 0, PI2); fs(c);
    c.lineWidth = 3; c.beginPath(); c.moveTo(0, -150); c.lineTo(0, -164); c.moveTo(0, -150); c.lineTo(10, -146); c.stroke(); c.lineWidth = 5;
    c.fillStyle = 'rgba(120,170,220,0.45)'; [-110, -60, 60, 110].forEach((x) => { c.fillRect(x - 18, -104, 36, 40); c.strokeRect(x - 18, -104, 36, 40); });
    c.fillStyle = '#8b5a3c'; c.fillRect(-22, -64, 44, 64); c.strokeRect(-22, -64, 44, 64);
    c.beginPath(); c.moveTo(120, -130); c.lineTo(120, -250); c.stroke();
    c.fillStyle = o.flag || '#d6322f'; c.beginPath(); c.moveTo(120, -250); c.lineTo(190, -232); c.lineTo(120, -214); c.closePath(); fs(c);
  });

  // ---------------------------------------------------------------- 조각 종류: 원그래프 (it.parts [{v, color, label}], it.r 반지름, it.hole 도넛)
  // 조각이 차례로 그려짐(k) · 라벨은 바깥에 손글씨 · it.hl = 강조할 조각 번호 (튀어나옴)
  X.D.mcd_pie = (ctx, it, k, age, info) => {
    const parts = it.parts || [], tot = parts.reduce((a, p) => a + p.v, 0) || 1, R = it.r || 200;
    let a0 = it.start != null ? it.start : -Math.PI / 2;                                  // 첫 조각이 시작하는 각도 (기본 12시)
    const hl = it.hlAt != null ? M.seg(age - info.at(it.hlAt), 0, 0.35) : (it.hl != null ? 1 : 0);
    parts.forEach((p, i) => {
      const span = (p.v / tot) * PI2, kk = M.clamp(k * parts.length - i), a1 = a0 + span * M.ease.outCubic(kk);
      if (kk > 0) {
        const pop = i === it.hl ? 26 * M.ease.outBack(hl) : 0, mid = a0 + span / 2;
        ctx.save(); ctx.translate(Math.cos(mid) * pop, Math.sin(mid) * pop);
        X.shadowed(ctx, () => { ctx.fillStyle = p.color || C.pink; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R, a0, a1); ctx.closePath(); ctx.fill(); }, { blur: 10, lift: 5 });
        X.ink(ctx, { width: 4 }); ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R, a0, a1); ctx.closePath(); ctx.stroke();
        if (kk >= 1 && p.label) {
          const lr = R + (p.out || 70), lx = Math.cos(mid) * lr, ly = Math.sin(mid) * lr;
          X.slap(ctx, lx, ly, M.seg(age - (i + 1) / parts.length * (info.dur || 1.2), 0, 0.25), () => {
            String(p.label).split('\n').forEach((ln, q) => X.text(ctx, ln, 0, q * (p.size || 44) * 1.12, { font: q ? 'hand' : 'serif', size: (p.size || 44) * (q ? 0.8 : 1), color: p.lc || C.ink, stroke: 'rgba(251,248,241,0.9)' }));
          }, { seed: 70 + i, from: 1.5, amp: 0.4 });
        }
        ctx.restore();
      }
      a0 += span;
    });
    if (it.hole) { ctx.fillStyle = it.holeFill || '#efe7d6'; ctx.beginPath(); ctx.arc(0, 0, R * it.hole, 0, PI2); ctx.fill(); X.ink(ctx, { width: 4 }); ctx.stroke();
      if (it.center) X.text(ctx, it.center, 0, (it.cs || 50) * 0.35, { font: 'serif', size: it.cs || 50, color: it.cc || C.ink, maxW: R * it.hole * 1.8 }); }
  };
  X.SELF.mcd_pie = 1.2;
  // 돈이 흐르는 화살표: 점선이 흘러가고 그 위로 지폐 아이콘이 반복해서 이동. it.to [x, y] · it.label · it.n 지폐 수
  X.D.mcd_flow = (ctx, it, k, age, info) => {
    const dx = it.to[0] - (it.x || 0), dy = it.to[1] - (it.y || 0), L0 = Math.hypot(dx, dy), ux = dx / L0, uy = dy / L0;
    const e = M.ease.outCubic(k), col = it.color || '#3d7a4f';
    ctx.save(); ctx.setLineDash([18, 14]); ctx.lineDashOffset = -info.t * 60; X.ink(ctx, { color: col, width: it.width || 7 });
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(dx * e, dy * e); ctx.stroke(); ctx.setLineDash([]);
    if (k >= 1) {
      const a = Math.atan2(dy, dx); ctx.beginPath(); ctx.moveTo(dx - 34 * Math.cos(a - 0.5), dy - 34 * Math.sin(a - 0.5)); ctx.lineTo(dx, dy);
      ctx.lineTo(dx - 34 * Math.cos(a + 0.5), dy - 34 * Math.sin(a + 0.5)); ctx.stroke();
      const n = it.n || 3;
      for (let i = 0; i < n; i++) {
        const u = ((info.t * (it.speed || 0.45) + i / n) % 1), px = dx * u, py = dy * u;
        ctx.save(); ctx.globalAlpha *= Math.min(1, u * 6, (1 - u) * 6); ctx.translate(px, py); ctx.rotate(Math.sin(info.t * 3 + i) * 0.08);
        I.note(ctx, 0, 0, it.ns || 0.3, { label: it.sym || '$', fill: '#c9d8b4' }); ctx.restore();
      }
    }
    ctx.restore();
    if (it.label) X.text(ctx, it.label, dx / 2 + (it.lx || 0), dy / 2 + (it.ly != null ? it.ly : -40), { font: 'hand', size: it.size || 44, color: col, stroke: 'rgba(251,248,241,0.9)', alpha: M.seg(k, 0.5, 1) });
  };
  X.SELF.mcd_flow = 0.7;
  // 땅 조각 격자: n 칸이 하나씩 퐁 → hl 순간 k 칸에 빨간 깃발(맥도날드 땅), 나머지는 흐려짐. it.cols · it.gap · it.label(깃발 글)
  X.D.mcd_lots = (ctx, it, k, age, info) => {
    const n = it.n || 20, cols = it.cols || 5, gap = it.gap || 150, rows = Math.ceil(n / cols), step = it.step || Math.min(0.05, 0.8 / n);
    const hl = it.hl != null ? info.at(it.hl) : 1e9, hk = M.seg(age - hl, 0, 0.3);
    for (let i = 0; i < n; i++) {
      const col = i % cols, row = Math.floor(i / cols), kk = M.seg(age - i * step, 0, 0.22);
      if (kk <= 0) continue;
      const x = (col - (cols - 1) / 2) * gap, y = (row - (rows - 1) / 2) * gap * 0.62, on = i < (it.k || 0);
      ctx.save(); ctx.globalAlpha *= on ? 1 : 1 - 0.45 * hk;
      X.slap(ctx, x, y, kk, () => {
        ctx.fillStyle = on && hk > 0 ? `rgba(169,199,126,${0.6 + 0.4 * hk})` : 'rgba(190,180,150,0.55)';
        ctx.beginPath(); ctx.moveTo(-58, 20); ctx.lineTo(-30, -18); ctx.lineTo(58, -18); ctx.lineTo(30, 20); ctx.closePath(); ctx.fill();
        X.ink(ctx, { width: 3 }); ctx.stroke();
        if (on && hk > 0) {
          const fy = -18 - 60 * M.ease.outBack(hk);
          ctx.beginPath(); ctx.moveTo(8, -6); ctx.lineTo(8, fy); ctx.stroke();
          ctx.fillStyle = '#d6322f'; ctx.beginPath(); ctx.moveTo(8, fy); ctx.lineTo(48, fy + 10); ctx.lineTo(8, fy + 22); ctx.closePath(); ctx.fill(); ctx.stroke();
        }
      }, { from: 1.6, seed: 80 + i, amp: 0.4 });
      ctx.restore();
    }
  };
  X.SELF.mcd_lots = 1.0;
  // 움직이는 저울: k(0→1) 동안 기울어짐. it.tilt(최종, 음수면 왼쪽이 내려감) · it.left/right = {label, sub, icon, n, color}
  X.D.mcd_balance = (ctx, it, k, age, info) => {
    const kt = it.tiltAt != null ? M.seg(age - info.at(it.tiltAt), 0, 0.7) : k;                 // tiltAt = 이 낱말에 기울어짐
    const a = (it.tilt || -0.14) * M.ease.outBack(kt) + Math.sin(info.t * 2.2) * 0.008, arm = it.arm || 330;
    X.ink(ctx, { width: 8 });
    ctx.fillStyle = '#c9b49a'; ctx.beginPath(); ctx.moveTo(-90, 250); ctx.lineTo(90, 250); ctx.lineTo(50, 220); ctx.lineTo(-50, 220); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, 220); ctx.lineTo(0, -120); ctx.stroke();
    ctx.save(); ctx.translate(0, -120); ctx.rotate(a);
    ctx.beginPath(); ctx.moveTo(-arm, 0); ctx.lineTo(arm, 0); ctx.stroke();
    [[-1, it.left || {}], [1, it.right || {}]].forEach(([sd, side]) => {
      ctx.save(); ctx.translate(sd * arm, 0); ctx.rotate(-a);
      X.ink(ctx, { width: 3 }); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-90, 150); ctx.moveTo(0, 0); ctx.lineTo(90, 150); ctx.stroke();
      X.ink(ctx, { width: 6 }); ctx.fillStyle = '#d8c28e'; ctx.beginPath(); ctx.ellipse(0, 152, 120, 22, 0, 0, PI2); ctx.fill(); ctx.stroke();
      const n = side.n || 1, ic = side.icon && I[side.icon];
      for (let i = 0; i < n; i++) { if (ic) ic(ctx, (i - (n - 1) / 2) * 70, 112 - (i % 2) * 16, side.is || 0.34, side.o || {}); }
      if (side.label) X.text(ctx, side.label, 0, 236, { font: 'serif', size: side.size || 52, color: side.color || C.ink, stroke: 'rgba(251,248,241,0.9)' });
      if (side.sub) X.text(ctx, side.sub, 0, 290, { font: 'hand', size: 40, color: C.gray, stroke: 'rgba(251,248,241,0.9)' });
      ctx.restore();
    });
    ctx.restore();
    ctx.fillStyle = '#d6322f'; ctx.beginPath(); ctx.arc(0, -120, 14, 0, PI2); ctx.fill();
  };
  X.SELF.mcd_balance = 1.2;
  // 아이콘이 from → to 로 날아감 (살짝 물결). x·y 는 0 으로 두고 패널 좌표를 그대로 씀. it.icon · it.is · it.from · it.to · it.wave
  X.D.mcd_fly = (ctx, it, k, age, info) => {
    const f = it.from || [0, 0], to = it.to || [0, 0], e = M.ease.inOutSine(k), ic = I[it.icon];
    if (!ic) return;
    const x = M.lerp(f[0], to[0], e), y = M.lerp(f[1], to[1], e) + Math.sin(info.t * 2.6) * (it.wave == null ? 10 : it.wave);
    ctx.save(); ctx.translate(x, y); ctx.rotate(Math.sin(info.t * 2.6 + 1) * 0.04);
    if (it.trail) { ctx.save(); ctx.setLineDash([14, 12]); X.ink(ctx, { color: 'rgba(35,54,94,0.45)', width: 4 }); ctx.beginPath(); ctx.moveTo(-(x - f[0]) - 150 * (it.is || 0.5), 0); ctx.lineTo(-160 * (it.is || 0.5), 0); ctx.stroke(); ctx.restore(); }
    ic(ctx, 0, 0, it.is || 0.5, it.o || {}); ctx.restore();
  };
  X.SELF.mcd_fly = 3.0;
  // 위에서 내려다본 동네 지도 (크라프트지 · 길 · 블록 · 집 · 나무 · 강). it.w/h · it.seed. k 동안 길이 그려지듯 나타남
  X.D.mcd_town = (ctx, it, k, age, info) => {
    const w = it.w || 1700, h = it.h || 760, r = M.rng(it.seed || 21), e = M.ease.outCubic(k);
    X.shadowed(ctx, () => { ctx.fillStyle = '#d9c39a'; ctx.fillRect(-w / 2, -h / 2, w, h); }, { blur: 18, lift: 8 });
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    ctx.fillStyle = 'rgba(120,90,50,0.08)'; for (let i = 0; i < 1400; i++) ctx.fillRect(-w / 2 + r() * w, -h / 2 + r() * h, 2, 2);   // 크라프트 결
    ctx.strokeStyle = 'rgba(95,140,180,0.55)'; ctx.lineWidth = 46; ctx.lineCap = 'round';                                        // 강
    ctx.beginPath(); ctx.moveTo(-w / 2 - 20, h * 0.36); ctx.bezierCurveTo(-w * 0.2, h * 0.2, w * 0.05, h * 0.5, w / 2 + 20, h * 0.3); ctx.stroke();
    const gx = it.gx || 150, gy = it.gy || 130, rows = Math.ceil(h / gy) + 1, cols = Math.ceil(w / gx) + 1;
    for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {                                                                 // 블록: 집·나무
      const x0 = -w / 2 + i * gx + 14, y0 = -h / 2 + j * gy + 14, bw = gx - 28, bh = gy - 28;
      if (y0 > h * 0.18 && y0 < h * 0.42 && Math.abs(x0) < w * 0.45 && r() < 0.6) continue;                                      // 강 근처 비움
      ctx.fillStyle = 'rgba(236,224,195,0.85)'; ctx.fillRect(x0, y0, bw, bh);
      const n = 2 + Math.floor(r() * 4);
      for (let q = 0; q < n; q++) {
        if (r() < 0.35) { ctx.fillStyle = 'rgba(95,138,75,0.75)'; ctx.beginPath(); ctx.arc(x0 + 12 + r() * (bw - 24), y0 + 12 + r() * (bh - 24), 8 + r() * 6, 0, Math.PI * 2); ctx.fill(); }
        else { ctx.fillStyle = r() < 0.5 ? 'rgba(198,75,95,0.55)' : 'rgba(35,54,94,0.35)'; ctx.fillRect(x0 + 8 + r() * (bw - 34), y0 + 8 + r() * (bh - 30), 18 + r() * 8, 14 + r() * 8); }
      }
    }
    ctx.strokeStyle = '#f6f1e6'; ctx.lineCap = 'butt';                                                                            // 길 (그려지듯)
    for (let i = 0; i <= cols; i++) { const x = -w / 2 + i * gx; ctx.lineWidth = i % 3 ? 10 : 18; ctx.beginPath(); ctx.moveTo(x, -h / 2); ctx.lineTo(x, -h / 2 + h * e); ctx.stroke(); }
    for (let j = 0; j <= rows; j++) { const y = -h / 2 + j * gy; ctx.lineWidth = j % 3 ? 10 : 18; ctx.beginPath(); ctx.moveTo(-w / 2, y); ctx.lineTo(-w / 2 + w * e, y); ctx.stroke(); }
    ctx.lineWidth = 22; ctx.strokeStyle = '#f2e7c9'; ctx.beginPath(); ctx.moveTo(-w / 2, h / 2); ctx.lineTo(-w / 2 + w * e, h / 2 - h * e); ctx.stroke();   // 큰길(대각선)
    ctx.restore();
    X.ink(ctx, { width: 4 }); ctx.strokeRect(-w / 2, -h / 2, w, h);
    if (it.title) X.text(ctx, it.title, -w / 2 + 30, -h / 2 + 50, { font: 'hand', size: 40, color: C.ink, align: 'left', stroke: 'rgba(246,241,230,0.9)' });
  };
  X.SELF.mcd_town = 1.2;
})();
