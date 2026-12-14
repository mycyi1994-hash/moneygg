// scenes/paper_diamond.js — 종이 콜라주 롱폼 '다이아몬드가 비싼 진짜 이유' 편 그림
// X.I 아이콘: dia_gem(브릴리언트 컷 다이아몬드) · dia_rough(원석) · dia_ring(약혼반지) · dia_box(반지 상자) · dia_cart(광산 수레) ·
//            dia_pick(곡괭이) · dia_vault(금고, o.open) · dia_lab(실험실 성장 장치, 플라스마가 일렁임) · dia_tag(가격표, o.label) · dia_loupe(돋보기 루페)
// 조각 종류: dia_valve (광산 → 금고 → 시장: 밸브가 조금만 열려 시장으로는 몇 알만 흘러감) · dia_pile (금고 속 쌓이는 다이아몬드)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, I = X.I, PI2 = Math.PI * 2;
  const def = (name, fn) => {
    I[name] = (ctx, x = 0, y = 0, s = 1, o = {}) => {
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { color: o.color || C.ink, width: o.width || 5 }); fn(ctx, o); ctx.restore();
    };
  };
  const fs = (c) => { c.fill(); c.stroke(); };
  const ICE = '#cfe7f4', ICE2 = '#9fcbe3', ICE3 = '#e9f6fc', GOLD = '#e2b04a', GOLD2 = '#b8862c';
  const T = () => X.S.t || 0;

  // 브릴리언트 컷 (옆에서): 위 크라운(사다리꼴) + 아래 파빌리온(삼각형), 면 선과 하이라이트. 폭 ≈ 240
  function gem(c, o = {}) {
    const w = 120, top = -70, gir = -24, bot = 110, tw = 64;
    c.fillStyle = o.fill || ICE;
    c.beginPath(); c.moveTo(-tw, top); c.lineTo(tw, top); c.lineTo(w, gir); c.lineTo(0, bot); c.lineTo(-w, gir); c.closePath(); c.fill();
    c.fillStyle = o.fill2 || ICE2;                                                     // 그늘진 면들
    [[[-tw, top], [-28, top], [-60, gir]], [[28, top], [tw, top], [60, gir]], [[-w, gir], [-60, gir], [0, bot]], [[20, gir], [60, gir], [0, bot]]]
      .forEach((p) => { c.beginPath(); p.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); c.fill(); });
    c.fillStyle = ICE3;
    [[[-28, top], [28, top], [0, gir]], [[-60, gir], [-20, gir], [0, bot]]].forEach((p) => { c.beginPath(); p.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); c.fill(); });
    c.beginPath(); c.moveTo(-tw, top); c.lineTo(tw, top); c.lineTo(w, gir); c.lineTo(0, bot); c.lineTo(-w, gir); c.closePath(); c.stroke();
    c.lineWidth = 3; c.beginPath();
    c.moveTo(-w, gir); c.lineTo(w, gir);
    [[-tw, top, -60, gir], [-28, top, -60, gir], [-28, top, 0, gir], [28, top, 0, gir], [28, top, 60, gir], [tw, top, 60, gir],
      [-60, gir, 0, bot], [-20, gir, 0, bot], [20, gir, 0, bot], [60, gir, 0, bot]].forEach(([a, b, d, e]) => { c.moveTo(a, b); c.lineTo(d, e); });
    c.stroke();
    if (o.shine !== false) {                                                           // 반짝이는 하이라이트 (천천히 숨쉼)
      const a = 0.55 + 0.35 * Math.sin(T() * 2.3 + (o.seed || 0));
      c.save(); c.globalAlpha *= a; c.fillStyle = '#ffffff';
      c.beginPath(); c.moveTo(-50, top + 10); c.lineTo(-30, top + 10); c.lineTo(-48, gir - 6); c.lineTo(-62, gir - 6); c.closePath(); c.fill();
      c.restore();
    }
  }
  def('dia_gem', (c, o) => gem(c, o));
  // 원석 (울퉁불퉁한 반투명 돌)
  def('dia_rough', (c, o) => {
    const r = M.rng(o.seed || 5), pts = [];
    for (let i = 0; i < 9; i++) { const a = i / 9 * PI2, d = 80 + r() * 30; pts.push([Math.cos(a) * d, Math.sin(a) * d * 0.85]); }
    c.fillStyle = o.fill || 'rgba(220,226,214,0.95)'; c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); fs(c);
    c.fillStyle = 'rgba(255,255,255,0.55)'; c.beginPath(); c.moveTo(pts[6][0] * 0.6, pts[6][1] * 0.6); c.lineTo(pts[7][0] * 0.7, pts[7][1] * 0.7); c.lineTo(0, -10); c.closePath(); c.fill();
    c.lineWidth = 2.5; c.beginPath(); c.moveTo(pts[2][0] * 0.7, pts[2][1] * 0.7); c.lineTo(0, 0); c.lineTo(pts[5][0] * 0.6, pts[5][1] * 0.6); c.stroke();
  });
  // 약혼반지 (비스듬히 본 금반지 + 물림쇠 + 작은 다이아몬드). 폭 ≈ 240
  def('dia_ring', (c, o) => {
    c.lineWidth = 5;
    c.fillStyle = o.band || GOLD; c.beginPath(); c.ellipse(0, 40, 110, 70, 0, 0, PI2); c.ellipse(0, 46, 86, 50, 0, 0, PI2, true); fs(c);
    c.fillStyle = 'rgba(255,255,255,0.35)'; c.beginPath(); c.ellipse(-60, 10, 26, 8, -0.5, 0, PI2); c.fill();
    c.fillStyle = GOLD2; [-26, 0, 26].forEach((x) => { c.beginPath(); c.moveTo(x * 0.6, -26); c.lineTo(x, -70); c.lineTo(x + 6, -70); c.lineTo(x * 0.6 + 6, -26); c.closePath(); fs(c); });
    c.save(); c.translate(0, -92); c.scale(0.42, 0.42); gem(c, o); c.restore();
  });
  // 반지 상자 (열린 벨벳 상자)
  def('dia_box', (c, o) => {
    c.fillStyle = o.fill || '#2e3f6e';
    c.beginPath(); c.roundRect(-120, -10, 240, 110, 14); fs(c);                                // 몸통
    c.beginPath(); c.moveTo(-120, -10); c.lineTo(-104, -130); c.lineTo(104, -130); c.lineTo(120, -10); c.closePath(); fs(c);  // 열린 뚜껑
    c.fillStyle = '#f3ecdc'; c.beginPath(); c.moveTo(-100, -22); c.lineTo(-90, -116); c.lineTo(90, -116); c.lineTo(100, -22); c.closePath(); c.fill();
    c.fillStyle = '#1d2a4d'; c.beginPath(); c.roundRect(-100, 6, 200, 40, 18); c.fill();     // 쿠션 홈
    c.save(); c.translate(0, -6); c.scale(0.55, 0.55); I.dia_ring(c, 0, 0, 1, o); c.restore();
  });
  // 광산 수레 (돌 + 반짝이는 원석)
  def('dia_cart', (c, o) => {
    c.fillStyle = '#7d8a96'; c.beginPath(); c.moveTo(-150, -70); c.lineTo(150, -70); c.lineTo(120, 40); c.lineTo(-120, 40); c.closePath(); fs(c);
    c.lineWidth = 3; [-80, 0, 80].forEach((x) => { c.beginPath(); c.moveTo(x, -70); c.lineTo(x * 0.8, 40); c.stroke(); }); c.lineWidth = 5;
    const r = M.rng(3); c.fillStyle = '#a4977f';
    for (let i = 0; i < 9; i++) { c.beginPath(); c.ellipse(-120 + i * 30, -78 - r() * 26, 26, 18, r(), 0, PI2); fs(c); }
    c.save(); c.translate(36, -104); c.scale(0.22, 0.22); I.dia_rough(c, 0, 0, 1, { seed: 2, fill: ICE }); c.restore();
    c.fillStyle = '#3a3a3e'; [-80, 80].forEach((x) => { c.beginPath(); c.arc(x, 56, 26, 0, PI2); fs(c); c.fillStyle = '#9a9aa2'; c.beginPath(); c.arc(x, 56, 8, 0, PI2); c.fill(); c.fillStyle = '#3a3a3e'; });
    c.beginPath(); c.moveTo(-200, 84); c.lineTo(200, 84); c.stroke();
  });
  // 곡괭이
  def('dia_pick', (c, o) => {
    c.save(); c.rotate(-0.6);
    c.fillStyle = '#b07a46'; c.beginPath(); c.roundRect(-12, -40, 24, 230, 8); fs(c);
    c.fillStyle = '#8f99a3'; c.beginPath(); c.moveTo(-150, -20); c.quadraticCurveTo(0, -110, 150, -20); c.lineTo(140, -6); c.quadraticCurveTo(0, -78, -140, -6); c.closePath(); fs(c);
    c.restore();
  });
  // 금고 (o.open = 0~1 문이 열린 정도, 안에 다이아몬드 더미)
  def('dia_vault', (c, o) => {
    const k = o.open || 0;
    c.fillStyle = '#5d6b7a'; c.beginPath(); c.roundRect(-170, -170, 340, 340, 18); fs(c);
    c.fillStyle = '#1f2630'; c.beginPath(); c.roundRect(-140, -140, 280, 280, 10); fs(c);
    if (k > 0) {                                                                         // 안: 다이아몬드 더미
      const r = M.rng(8);
      for (let i = 0; i < 26; i++) { c.save(); c.translate(-110 + r() * 220, 120 - r() * 120 * (0.4 + 0.6 * r())); c.scale(0.16, 0.16); gem(c, { seed: i, shine: i % 3 === 0 }); c.restore(); }
    }
    c.save(); c.translate(-140, 0); c.scale(Math.max(0.08, 1 - k * 0.92), 1);           // 문 (왼쪽 경첩)
    c.fillStyle = '#7f8fa0'; c.beginPath(); c.roundRect(0, -140, 280, 280, 10); fs(c);
    c.fillStyle = '#c9d2db'; c.beginPath(); c.arc(140, 0, 62, 0, PI2); fs(c);
    c.lineWidth = 8; for (let i = 0; i < 3; i++) { const a = i / 3 * PI2 + T() * 0.2 * (1 - k); c.beginPath(); c.moveTo(140, 0); c.lineTo(140 + Math.cos(a) * 54, Math.sin(a) * 54); c.stroke(); }
    c.restore();
  });
  // 실험실 성장 장치 (종 모양 유리 통 + 분홍 플라스마 + 자라는 판)
  def('dia_lab', (c, o) => {
    const t = T();
    c.fillStyle = '#d7dde3'; c.beginPath(); c.roundRect(-170, 70, 340, 70, 10); fs(c);          // 받침
    c.fillStyle = 'rgba(200,225,240,0.55)'; c.beginPath(); c.moveTo(-120, 70); c.lineTo(-120, -80); c.quadraticCurveTo(0, -190, 120, -80); c.lineTo(120, 70); c.closePath(); fs(c);
    const g = c.createRadialGradient(0, 0, 4, 0, 0, 90 + 6 * Math.sin(t * 9));                 // 플라스마
    g.addColorStop(0, 'rgba(255,180,230,0.95)'); g.addColorStop(0.5, 'rgba(200,90,200,0.55)'); g.addColorStop(1, 'rgba(160,60,200,0)');
    c.fillStyle = g; c.beginPath(); c.ellipse(0, 0, 100, 70, 0, 0, PI2); c.fill();
    c.fillStyle = ICE; c.beginPath(); c.rect(-60, 40, 120, 18); fs(c);                            // 자라는 다이아몬드 판
    c.fillStyle = '#9aa6b2'; [-150, 150].forEach((x) => { c.beginPath(); c.rect(x - 10, -40, 20, 110); fs(c); });   // 관
    c.fillStyle = '#e0383c'; c.beginPath(); c.arc(130, 105, 9, 0, PI2); c.fill();
  });
  // 가격표 (o.label, o.size)
  def('dia_tag', (c, o) => {
    c.fillStyle = o.fill || '#f6efdc';
    c.beginPath(); c.moveTo(-150, -60); c.lineTo(110, -60); c.lineTo(160, 0); c.lineTo(110, 60); c.lineTo(-150, 60); c.closePath(); fs(c);
    c.fillStyle = '#fff'; c.beginPath(); c.arc(118, 0, 10, 0, PI2); fs(c);
    c.beginPath(); c.moveTo(128, 0); c.quadraticCurveTo(190, -50, 230, -10); c.stroke();
    if (o.label) X.text(c, o.label, -20, 18, { font: 'serif', size: o.size || 54, color: o.lc || C.red, maxW: 240 });
  });
  // 보석 가게 (차양 + 진열창 + 다이아몬드 간판). (0,0) 가운데, 폭 ≈ 300
  def('dia_shop', (c, o) => {
    c.fillStyle = '#f3ead6'; c.beginPath(); c.rect(-150, -120, 300, 240); fs(c);
    const n = 6; for (let i = 0; i < n; i++) { c.fillStyle = i % 2 ? '#ffffff' : (o.awning || '#c64b5f'); c.beginPath(); c.moveTo(-160 + i * 320 / n, -120); c.lineTo(-160 + (i + 1) * 320 / n, -120); c.lineTo(-160 + (i + 1) * 320 / n, -80); c.quadraticCurveTo(-160 + (i + 0.5) * 320 / n, -60, -160 + i * 320 / n, -80); c.closePath(); fs(c); }
    c.fillStyle = 'rgba(190,220,240,0.7)'; c.beginPath(); c.rect(-128, -40, 150, 110); fs(c);   // 진열창
    c.fillStyle = '#7a5a3a'; c.beginPath(); c.rect(48, -40, 76, 160); fs(c);                     // 문
    c.save(); c.translate(-53, 30); c.scale(0.18, 0.18); gem(c, {}); c.restore();
    c.fillStyle = '#23365e'; c.beginPath(); c.roundRect(-110, -178, 220, 50, 8); fs(c);
    X.text(c, o.label || 'JEWELRY', 0, -142, { font: 'serif', size: 30, color: '#ffd84a', maxW: 200 });
  });
  // 루페 (보석상 돋보기)
  def('dia_loupe', (c, o) => {
    c.fillStyle = '#2c2c30'; c.beginPath(); c.moveTo(-60, -40); c.lineTo(60, -40); c.lineTo(48, 50); c.lineTo(-48, 50); c.closePath(); fs(c);
    c.fillStyle = 'rgba(190,225,245,0.75)'; c.beginPath(); c.ellipse(0, -40, 60, 18, 0, 0, PI2); fs(c);
    c.fillStyle = 'rgba(255,255,255,0.7)'; c.beginPath(); c.ellipse(-20, -44, 16, 5, 0, 0, PI2); c.fill();
  });

  // ---------------------------------------------------------------- 조각: 공급 밸브 (광산 → 금고 → 시장)
  // it.w(기본 1500) · 왼쪽 광산 수레에서 다이아몬드가 쏟아져 금고로, 금고에서 시장(가게)으로는 밸브가 조금만 열려 몇 알만.
  // it.open (0~1, 시장 쪽 밸브) · 라벨 it.l1 광산 / it.l2 금고 / it.l3 시장
  X.D.dia_valve = (ctx, it, k, age) => {
    const w = it.w || 1500, L = -w / 2, R = w / 2, y = 0;
    const flow = M.ease.outCubic(M.seg(age, 0, 0.8));
    I.dia_cart(ctx, L + 160, y + 40, 1.0);
    I.dia_vault(ctx, 0, y, 0.95, { open: M.seg(age, 0.6, 1.6) });
    I.dia_shop(ctx, R - 170, y + 30, 1.0, { label: it.shop || '보석 가게' });
    ctx.save(); X.ink(ctx, { width: 10, color: '#7b8794' });                                   // 관
    ctx.beginPath(); ctx.moveTo(L + 330, y - 60); ctx.lineTo(-170, y - 60); ctx.moveTo(170, y - 60); ctx.lineTo(R - 330, y - 60); ctx.stroke(); ctx.restore();
    const vx = 260;                                                                           // 밸브 (빨간 손잡이)
    ctx.save(); ctx.translate(vx, y - 60); X.ink(ctx, { width: 5 }); ctx.fillStyle = '#e0383c';
    ctx.beginPath(); ctx.arc(0, 0, 26, 0, PI2); ctx.fill(); ctx.stroke();
    ctx.rotate(-0.9 * (it.open == null ? 0.15 : it.open)); ctx.beginPath(); ctx.roundRect(-8, -80, 16, 80, 6); ctx.fill(); ctx.stroke(); ctx.restore();
    const r = M.rng(4);                                                                       // 흐르는 다이아몬드: 광산→금고 많이, 금고→시장 조금
    for (let i = 0; i < 18; i++) {
      const ph = (age * 0.55 + r()) % 1, x = M.lerp(L + 330, -170, ph);
      if (flow > ph || age > 1) { ctx.save(); ctx.translate(x, y - 60 + Math.sin(ph * 30 + i) * 4); ctx.scale(0.11, 0.11); I.dia_gem(ctx, 0, 0, 1, { shine: false }); ctx.restore(); }
    }
    for (let i = 0; i < 3; i++) {
      const ph = (age * 0.35 + i / 3) % 1, x = M.lerp(170, R - 330, ph);
      if (age > 1.2) { ctx.save(); ctx.translate(x, y - 60); ctx.scale(0.11, 0.11); I.dia_gem(ctx, 0, 0, 1, { shine: false }); ctx.restore(); }
    }
    const lab = (s, x) => X.text(ctx, s, x, y + 230, { font: 'hand', size: it.ls || 54, color: C.ink, stroke: 'rgba(251,248,241,0.9)' });
    if (it.l1) lab(it.l1, L + 160); if (it.l2) lab(it.l2, 0); if (it.l3) lab(it.l3, R - 170);
  };
  X.SELF.dia_valve = 1.0;

  // 금고 속에 쌓이는 다이아몬드 (it.n 개가 차례로 떨어져 쌓임, it.w·it.h 상자)
  X.D.dia_pile = (ctx, it, k, age) => {
    const n = it.n || 40, w = it.w || 600, h = it.h || 300, r = M.rng(it.seed || 6);
    for (let i = 0; i < n; i++) {
      const t0 = i * (it.step || 0.05), a = age - t0; if (a < 0) break;
      const tx = (r() - 0.5) * w * 0.9, ty = h / 2 - 30 - Math.floor(i / 10) * 34 - r() * 20, fall = Math.min(1, a / 0.35);
      ctx.save(); ctx.translate(tx, M.lerp(-h, ty, M.ease.outBounce ? M.ease.outBounce(fall) : fall)); ctx.rotate((r() - 0.5) * 0.6); ctx.scale(0.18, 0.18);
      I.dia_gem(ctx, 0, 0, 1, { seed: i, shine: i % 4 === 0 }); ctx.restore();
    }
  };
  X.SELF.dia_pile = 2.0;
})();
