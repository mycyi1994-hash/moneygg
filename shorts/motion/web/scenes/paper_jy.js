// scenes/paper_jy.js — 경제 롱폼 5편 '정주영' 전용 조각 (2026-12-15). 모두 제 색(X.RAWC).
//   인물(실루엣으로 구분): ju(젊은 정주영 — 짧은 머리·카키 작업복·마른 몸) · juhat(1970년대 — 노란 안전모·회색 점퍼) · ju98(1998 — 흰머리·검은 양복)
//         owner(복흥상회 주인 — 대머리·한복 조끼) · kang(강영락 — 점퍼·짧은 머리) · han(쿠웨이트 근로자 — 흰 안전모·파란 작업복)
//         lee(엔지니어 — 안경·흰 가운) · mk(큰아들 쪽 — 넓은 어깨·가르마) · mh(정몽헌 — 마른 몸·안경)   ※ 살아 있는 인물은 말풍선·생각 구름 없음
//   jy_bg      바탕: 'rice' 1930년대 쌀가게 판자벽·쌀가마 · 'road' 1968 고속도로 공사(산·흙길) · 'sand' 1972 미포만 모래밭·바다 ·
//              'desert' 1976 사막 항만 · 'harbor' 조선소 앞바다 · 'factory' 공장 철골 · 'dmz' 판문점 하늘색 건물 · 'now' 2026 짙은 청록 바탕 + 흰 격자 · 'press' 어두운 회의실
//   jy_grade   시대 색: '30' 바랜 흑갈색 · '60' 바랜 녹황 컬러 · '70' 코닥 주황 · '98' 차가운 비디오 · 'now' 맑은 청록 (과거 갈색과 다르게)
//   jy_counter 기계식 숫자 계기(숫자·쉼표만 돎, 한글 반쪽 없음) {from, to, go, dur, w, label, unit, tail}
//   jy_ship    배 옆모습이 블록 단위로 쌓임 {go, dur, name, w, kind: cargo|tanker|navy, launch(t) 미끄러져 나감}
//   jy_convoy  소를 실은 트럭 행렬이 왼→오로 지나감 {n, speed, y}
//   jy_road    원근 도로가 앞으로 그려짐 + km 말뚝 {go, dur, km}
//   jy_note    거북선을 그린 옛 지폐 그림 {w, go(뒤집기)}
//   jy_crane   골리앗 크레인 실루엣 (블록을 들어 옮김) {w, swing}
//   jy_sacks   쌀가마가 하나씩 쌓임 {n, go, dur}
'use strict';
(() => {
  const X = M.PAPER, D = X.D;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const at = (info, v) => (v == null ? 0 : typeof v === 'number' ? info.at(0) + v : info.at(v));
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const seg = (v, a, b) => clamp((v - a) / (b - a));
  const eo = (k) => 1 - Math.pow(1 - k, 3);
  const OUT = '#2a211c', SANS = '"Pretendard", sans-serif', MONO = '"Courier New", monospace';
  function recText(ctx, x0, y0, x1, y1, t) {
    if (!M.RECA || ctx.globalAlpha <= 0.3) return;
    const m = ctx.getTransform(), q = [[x0, y0], [x1, y1]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
    M.RECA.push({ k: 't', t, plate: 1, b: [Math.min(q[0][0], q[1][0]), Math.min(q[0][1], q[1][1]), Math.max(q[0][0], q[1][0]), Math.max(q[0][1], q[1][1])].map(Math.round) });
  }
  const box = (ctx, x, y, w, h, r, fill, lw = 5, st = OUT) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = st; ctx.stroke(); } };
  const poly = (ctx, pts, fill, lw = 0, st = OUT) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = st; ctx.stroke(); } };

  // ============================================================ 인물
  const P = X.grP || (X.grP = {});
  Object.assign(P, {
    ju: { pants: '#6e6248', skin: '#e9bd94', hair: 'short', hairC: '#1e1a16', beard: null, coat: '#9a8a62', lapel: '#857650', shirt: '#e8e2d2', tie: null, brow: '#1e1a16', smile: 0.6 },
    juhat: { pants: '#4a4e56', skin: '#e2b48a', hair: 'helmet', hairC: '#2a2420', helmC: '#f2c230', beard: null, coat: '#7c8088', lapel: '#6c7078', shirt: '#e8e6e0', tie: null, brow: '#2a2420', smile: 0.5 },
    ju98: { pants: '#262a30', skin: '#e4b996', hair: 'side', hairC: '#e8e6e0', beard: null, coat: '#262a30', lapel: '#1c2026', shirt: '#f4f2ee', tie: 'tie', tieC: '#8a2a2a', brow: '#cfcac0', smile: 0.6, jowls: true },
    owner: { pants: '#4a4036', skin: '#eec39c', hair: 'bald', hairC: '#6a6258', beard: null, coat: '#5a6a5a', lapel: '#4a5a4a', shirt: '#efe8d6', tie: null, vest: '#5a6a5a', brow: '#6a6258', smile: 0.3 },
    kang: { pants: '#3a4030', skin: '#e6b892', hair: 'short', hairC: '#2a2622', beard: null, coat: '#4f5a3a', lapel: '#434c30', shirt: '#e8e4d8', tie: null, brow: '#2a2622', smile: 0.2 },
    han: { pants: '#2f4a6e', skin: '#d9a77c', hair: 'helmet', hairC: '#1e1a16', helmC: '#f4f2ec', beard: 'stubble', coat: '#3f5f8a', lapel: '#36537a', shirt: '#3f5f8a', tie: null, brow: '#1e1a16', smile: 0.1 },
    lee: { pants: '#3a3e48', skin: '#ecc29e', hair: 'part', hairC: '#1e1a16', beard: null, coat: '#f2f2ee', lapel: '#dedcd6', shirt: '#cfd8e2', tie: 'tie', tieC: '#2f4a6e', brow: '#1e1a16', glasses: true, smile: 0.5 },
    mk: { pants: '#2c3038', skin: '#e4b48c', hair: 'part', hairC: '#26221e', beard: null, coat: '#3a3e48', lapel: '#30343c', shirt: '#f2f0ea', tie: 'tie', tieC: '#1f4fb3', brow: '#26221e', jowls: true, smile: 0.2 },
    mh: { pants: '#44484f', skin: '#ecc4a0', hair: 'side', hairC: '#1e1a16', beard: null, coat: '#5a5e66', lapel: '#4c5058', shirt: '#f2f0ea', tie: 'tie', tieC: '#6a6a6a', brow: '#1e1a16', glasses: true, smile: 0.3 },
  });
  X.grHair = X.grHair || {};
  X.grHair.helmet = (ctx, p, front) => {                             // 안전모 (둥근 머리 + 앞 챙 + 가운데 줄)
    if (!front) return;
    ctx.save(); ctx.fillStyle = p.helmC || '#f2c230'; ctx.strokeStyle = OUT; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.moveTo(-126, -60); ctx.bezierCurveTo(-130, -210, 130, -210, 126, -60); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(0, -62, 150, 22, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, -176); ctx.lineTo(0, -78); ctx.lineWidth = 14; ctx.strokeStyle = 'rgba(0,0,0,0.12)'; ctx.stroke();
    ctx.restore();
  };

  // ============================================================ 바탕 (x=960 y=440, 맨 아래)
  RAW('jy_bg', (ctx, it, k, age) => {
    const kind = it.kind || 'rice', W = 2200, H = 1200;
    ctx.save(); ctx.translate(-960, -440);
    const grainy = (col, a, n, seed) => { const r = M.rng(seed); ctx.globalAlpha = a; ctx.fillStyle = col; for (let i = 0; i < n; i++) ctx.fillRect(-140 + r() * W, -120 + r() * H, 2, 2); ctx.globalAlpha = 1; };
    const sky = (a, b, y1) => { const g = ctx.createLinearGradient(0, -120, 0, y1); g.addColorStop(0, a); g.addColorStop(1, b); ctx.fillStyle = g; ctx.fillRect(-140, -120, W, y1 + 120); };
    if (kind === 'rice') {                                            // 판자벽 + 아래 쌀가마 줄 + 됫박
      ctx.fillStyle = '#8a6a44'; ctx.fillRect(-140, -120, W, H);
      for (let x = -140, i = 0; x < 2060; x += 110, i++) { ctx.fillStyle = i % 2 ? 'rgba(60,40,20,0.12)' : 'rgba(255,230,190,0.06)'; ctx.fillRect(x, -120, 110, 760); ctx.fillStyle = 'rgba(40,25,10,0.5)'; ctx.fillRect(x, -120, 4, 760); }
      grainy('#3a2410', 0.15, 2400, 3);
      ctx.fillStyle = '#5a3e22'; ctx.fillRect(-140, 640, W, 600);
      const r = M.rng(9);
      for (let row = 0; row < 2; row++) for (let i = 0; i < 12; i++) {
        const x = -80 + i * 190 + row * 95 + r() * 20, y = 720 - row * 90;
        ctx.save(); ctx.translate(x, y); ctx.fillStyle = row ? '#e6d8b4' : '#d8c8a0'; ctx.strokeStyle = 'rgba(60,40,20,0.7)'; ctx.lineWidth = 4;
        ctx.beginPath(); ctx.ellipse(0, 0, 92, 62, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        ctx.strokeStyle = 'rgba(120,90,50,0.6)'; ctx.lineWidth = 3; for (let j = -2; j <= 2; j++) { ctx.beginPath(); ctx.moveTo(-80, j * 18); ctx.quadraticCurveTo(0, j * 18 + 10, 80, j * 18); ctx.stroke(); }
        ctx.restore();
      }
    } else if (kind === 'road') {                                     // 1968 고속도로 공사: 하늘 · 산 · 흙길 원근
      sky('#cfd6c8', '#efe6cc', 420);
      ctx.fillStyle = '#7c8a6a'; poly(ctx, [[-140, 430], [200, 230], [520, 380], [820, 200], [1200, 360], [1560, 180], [2060, 400], [2060, 520], [-140, 520]], '#7c8a6a');
      poly(ctx, [[-140, 500], [400, 360], [900, 470], [1400, 340], [2060, 480], [2060, 600], [-140, 600]], '#5f6e50');
      ctx.fillStyle = '#b08a5a'; ctx.fillRect(-140, 560, W, 700); grainy('#5a3a1c', 0.2, 2600, 6);
      poly(ctx, [[880, 560], [1040, 560], [1700, 1080], [220, 1080]], '#9a7448');
      ctx.strokeStyle = 'rgba(60,40,20,0.35)'; ctx.lineWidth = 4; for (let i = 0; i < 8; i++) { const y = 580 + Math.pow(i / 8, 1.6) * 500; ctx.beginPath(); ctx.moveTo(960 - (y - 540) * 1.4, y); ctx.lineTo(960 + (y - 540) * 1.4, y); ctx.stroke(); }
    } else if (kind === 'sand') {                                     // 1972 미포만: 바다 수평선 + 넓은 모래 + 갈대
      sky('#b8c6cc', '#e8e2d0', 380);
      ctx.fillStyle = '#5f7f8e'; ctx.fillRect(-140, 380, W, 120);
      ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = 3; for (let i = 0; i < 10; i++) { const y = 395 + i * 11, ph = age * 30 + i * 80; ctx.beginPath(); for (let x = -140; x < 2060; x += 40) ctx.lineTo(x, y + Math.sin((x + ph) / 90) * 3); ctx.stroke(); }
      const g = ctx.createLinearGradient(0, 500, 0, 1080); g.addColorStop(0, '#d9c49a'); g.addColorStop(1, '#b89a68'); ctx.fillStyle = g; ctx.fillRect(-140, 500, W, 700);
      grainy('#7a5a30', 0.22, 3000, 7);
      ctx.strokeStyle = 'rgba(110,90,50,0.6)'; ctx.lineWidth = 3; const r = M.rng(4);
      for (let i = 0; i < 40; i++) { const x = r() * 2000 - 100, y = 980 + r() * 90, sw = Math.sin(age * 1.4 + i) * 6; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + sw, y - 40, x + sw * 2, y - 80 - r() * 30); ctx.stroke(); }
    } else if (kind === 'desert') {                                   // 1976 주베일: 뜨거운 하늘 + 모래 언덕 + 바다 띠
      sky('#f0d6a0', '#f6ead0', 420);
      const sun = ctx.createRadialGradient(1600, 120, 10, 1600, 120, 260); sun.addColorStop(0, 'rgba(255,250,220,0.95)'); sun.addColorStop(1, 'rgba(255,240,200,0)'); ctx.fillStyle = sun; ctx.fillRect(1200, -120, 800, 560);
      ctx.fillStyle = '#6a9aa0'; ctx.fillRect(-140, 420, W, 70);
      poly(ctx, [[-140, 520], [300, 470], [700, 540], [1200, 480], [1700, 530], [2060, 490], [2060, 1080], [-140, 1080]], '#d8b276');
      poly(ctx, [[-140, 700], [500, 640], [1100, 720], [1600, 660], [2060, 720], [2060, 1080], [-140, 1080]], '#c89c5c');
      grainy('#8a6030', 0.2, 2400, 5);
      ctx.globalAlpha = 0.08; ctx.fillStyle = '#fff'; for (let i = 0; i < 5; i++) { const y = 470 + i * 14 + Math.sin(age * 3 + i) * 4; ctx.fillRect(-140, y, W, 3); } ctx.globalAlpha = 1;   // 아지랑이
    } else if (kind === 'factory') {                                  // 공장: 벽돌 벽 + 철골 트러스 + 창
      ctx.fillStyle = '#6a5a50'; ctx.fillRect(-140, -120, W, H);
      ctx.strokeStyle = 'rgba(30,20,15,0.3)'; ctx.lineWidth = 2; for (let y = 200, j = 0; y < 640; y += 28, j++) { ctx.beginPath(); ctx.moveTo(-140, y); ctx.lineTo(2060, y); ctx.stroke(); for (let x = -140 + (j % 2) * 40; x < 2060; x += 80) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 28); ctx.stroke(); } }
      ctx.fillStyle = '#3a342e'; ctx.fillRect(-140, -120, W, 300);
      ctx.strokeStyle = '#2a2420'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(-140, 170); ctx.lineTo(2060, 170); ctx.moveTo(-140, -60); ctx.lineTo(2060, -60); ctx.stroke();
      ctx.lineWidth = 6; for (let x = -140; x < 2060; x += 120) { ctx.beginPath(); ctx.moveTo(x, 170); ctx.lineTo(x + 60, -60); ctx.lineTo(x + 120, 170); ctx.stroke(); }
      for (let i = 0; i < 6; i++) { const x = 60 + i * 330; ctx.fillStyle = 'rgba(240,230,190,0.55)'; ctx.fillRect(x, 260, 180, 200); ctx.strokeStyle = '#2a2420'; ctx.lineWidth = 6; ctx.strokeRect(x, 260, 180, 200); ctx.beginPath(); ctx.moveTo(x + 90, 260); ctx.lineTo(x + 90, 460); ctx.moveTo(x, 360); ctx.lineTo(x + 180, 360); ctx.stroke(); }
      ctx.fillStyle = '#4a4440'; ctx.fillRect(-140, 640, W, 600); grainy('#1a1410', 0.25, 2600, 8);
    } else if (kind === 'dmz') {                                      // 판문점: 하늘색 단층 건물 줄 + 회색 땅 + 가운데 낮은 턱
      sky('#c8d4dc', '#e6eaea', 460);
      for (let i = 0; i < 4; i++) { const x = 220 + i * 420; ctx.fillStyle = '#6fa0c8'; ctx.fillRect(x, 300, 300, 260); ctx.fillStyle = '#5a88b0'; ctx.fillRect(x - 12, 280, 324, 30);
        ctx.fillStyle = 'rgba(30,40,50,0.5)'; for (let w = 0; w < 3; w++) ctx.fillRect(x + 30 + w * 90, 360, 60, 90); }
      ctx.fillStyle = '#9a9a94'; ctx.fillRect(-140, 560, W, 700); grainy('#3a3a36', 0.2, 2600, 2);
      ctx.fillStyle = '#d8d6ce'; ctx.fillRect(-140, 610, W, 18);
    } else if (kind === 'now') {                                      // 2026: 짙은 청록 + 흰 격자 (과거 갈색·황토와 다른 색)
      ctx.fillStyle = '#0f3a40'; ctx.fillRect(-140, -120, W, H);
      ctx.strokeStyle = 'rgba(200,255,240,0.09)'; ctx.lineWidth = 2; for (let x = -140; x < 2060; x += 64) { ctx.beginPath(); ctx.moveTo(x, -120); ctx.lineTo(x, 1080); ctx.stroke(); }
      for (let y = -120; y < 1080; y += 64) { ctx.beginPath(); ctx.moveTo(-140, y); ctx.lineTo(2060, y); ctx.stroke(); }
    } else if (kind === 'harbor') {                                   // 조선소 앞바다: 하늘 · 먼 산과 크레인 실루엣 · 넓은 바다 (배가 물에 뜸)
      sky('#c4d0d6', '#ece6d6', 420);
      poly(ctx, [[-140, 420], [300, 360], [700, 400], [1100, 340], [1500, 390], [2060, 350], [2060, 440], [-140, 440]], '#8a968e');
      ctx.strokeStyle = 'rgba(90,60,50,0.55)'; ctx.lineWidth = 8; [[1380, 250], [1640, 230]].forEach(([x, y]) => { ctx.beginPath(); ctx.moveTo(x - 60, 430); ctx.lineTo(x - 50, y); ctx.lineTo(x + 50, y); ctx.lineTo(x + 60, 430); ctx.moveTo(x - 90, y); ctx.lineTo(x + 90, y); ctx.stroke(); });
      const g = ctx.createLinearGradient(0, 430, 0, 1080); g.addColorStop(0, '#6f8f9c'); g.addColorStop(1, '#3f5f6e'); ctx.fillStyle = g; ctx.fillRect(-140, 430, W, 700);
      ctx.strokeStyle = 'rgba(255,255,255,0.28)'; ctx.lineWidth = 3; for (let i = 0; i < 22; i++) { const y = 450 + Math.pow(i / 22, 1.4) * 620, ph = age * (20 + i * 3) + i * 70, amp = 2 + i * 0.4; ctx.beginPath(); for (let x = -140; x < 2060; x += 40) ctx.lineTo(x, y + Math.sin((x + ph) / (60 + i * 6)) * amp); ctx.stroke(); }
      grainy('#20343c', 0.15, 2000, 11);
    } else if (kind === 'press') {                                    // 어두운 회의실 (갈라짐·특검)
      const g = ctx.createRadialGradient(960, 340, 60, 960, 340, 1200); g.addColorStop(0, '#3a3430'); g.addColorStop(1, '#120f0d'); ctx.fillStyle = g; ctx.fillRect(-140, -120, W, H);
      ctx.fillStyle = 'rgba(0,0,0,0.3)'; for (let x = -140; x < 2060; x += 160) ctx.fillRect(x, -120, 6, H);
    }
    ctx.restore();
  }, 0.01);

  // ============================================================ 시대 색 (맨 위)
  RAW('jy_grade', (ctx, it, k, age) => {
    const W = 2100, H = 1000, era = it.era || '30', r = M.rng(Math.floor(age * 12) + 7);
    ctx.save(); ctx.translate(-960, -440);
    const fill = (op, col) => { ctx.globalCompositeOperation = op; ctx.fillStyle = col; ctx.fillRect(-90, -60, W, H); };
    if (era === '30') {
      fill('soft-light', `rgba(150,110,60,${it.a == null ? 0.42 : it.a})`); fill('multiply', 'rgba(235,220,195,0.5)');
      ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.18; ctx.strokeStyle = '#f2e2c0'; ctx.lineWidth = 1.2;
      for (let i = 0; i < 3; i++) if (r() < 0.5) { const x = r() * W; ctx.beginPath(); ctx.moveTo(x, -60); ctx.lineTo(x + (r() - 0.5) * 10, H); ctx.stroke(); }
    } else if (era === '60') {
      fill('soft-light', `rgba(170,180,90,${it.a == null ? 0.3 : it.a})`); ctx.globalAlpha = 0.04 + 0.02 * r(); fill('source-over', '#fff8e0');
    } else if (era === '70') {
      const g = ctx.createLinearGradient(0, 0, W, H); g.addColorStop(0, `rgba(240,140,60,${it.a == null ? 0.3 : it.a})`); g.addColorStop(1, 'rgba(60,120,140,0.2)');
      ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = g; ctx.fillRect(-90, -60, W, H);
    } else if (era === '98') {
      fill('soft-light', `rgba(90,130,180,${it.a == null ? 0.26 : it.a})`);
      ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.05; ctx.fillStyle = '#000'; for (let y = -60; y < H; y += 6) ctx.fillRect(-90, y, W, 2);   // 비디오 주사선
    } else if (era === 'now') {
      fill('soft-light', `rgba(80,220,200,${it.a == null ? 0.14 : it.a})`);
      ctx.globalCompositeOperation = 'screen'; const x = ((age * 90) % (W + 900)) - 450, g = ctx.createLinearGradient(x - 200, 0, x + 200, 0);
      g.addColorStop(0, 'rgba(180,255,240,0)'); g.addColorStop(0.5, 'rgba(180,255,240,0.06)'); g.addColorStop(1, 'rgba(180,255,240,0)');
      ctx.fillStyle = g; ctx.save(); ctx.transform(1, 0, -0.3, 1, 0, 0); ctx.fillRect(x - 200, -60, 400, H); ctx.restore();
    }
    ctx.restore();
  }, 0.01);

  // ============================================================ jy_counter — 기계식 숫자 계기 (숫자 칸마다 북이 돎)
  RAW('jy_counter', (ctx, it, k, age, info) => {
    const T = it.go == null ? 0.2 : at(info, it.go), dur = it.dur || 1.8, u = eo(seg(age, T, T + dur));
    const a = it.from || 0, b = it.to || 0, v = a + (b - a) * u, dec = it.dec || 0;
    const fmt = (x) => (it.unit || '') + (dec ? x.toFixed(dec) : Math.round(x).toLocaleString('en-US'));
    const fin = fmt(b), cur = fmt(v);                                 // 칸 수 = 마지막 숫자 기준 (돌면서 칸이 늘지 않게)
    const s = age < T ? fin.replace(/[0-9]/g, ' ') : cur.padStart(fin.length, ' ');   // 말하기 전엔 빈 칸 (가짜 숫자 금지, 7절)
    const n = s.length, W = it.w || 900, cw = Math.min(W / n, 150), ch = cw * 1.5, x0 = -cw * n / 2;
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 12;
    box(ctx, x0 - 24, -ch / 2 - 22, cw * n + 48, ch + 44, 16, '#2c2a28', 0); ctx.restore();
    box(ctx, x0 - 24, -ch / 2 - 22, cw * n + 48, ch + 44, 16, '#2c2a28', 6);
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `900 ${ch * 0.74}px ${MONO}`;
    for (let i = 0; i < n; i++) {
      const x = x0 + i * cw, c = s[i];
      const g = ctx.createLinearGradient(0, -ch / 2, 0, ch / 2); g.addColorStop(0, '#1a1918'); g.addColorStop(0.5, '#3a3836'); g.addColorStop(1, '#1a1918');
      box(ctx, x + 4, -ch / 2, cw - 8, ch, 8, g, 3, '#0a0a0a');
      const rolling = u > 0 && u < 1 && /[0-9]/.test(c), off = rolling ? ((age * (30 + i * 7)) % 1) * ch * 0.25 : 0;
      ctx.save(); ctx.beginPath(); ctx.rect(x + 4, -ch / 2, cw - 8, ch); ctx.clip();
      ctx.fillStyle = it.color || '#f4efe2'; ctx.fillText(c, x + cw / 2, off + 4); ctx.restore();
      ctx.fillStyle = 'rgba(255,255,255,0.08)'; ctx.fillRect(x + 6, -ch / 2 + 4, cw - 12, ch * 0.18);
    }
    recText(ctx, x0 - 24, -ch / 2 - 22, x0 + cw * n + 24, ch / 2 + 22, 'jy_counter');
    const lab = (txt, y, size, col) => { ctx.font = `800 ${size}px ${SANS}`; ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, 0, y);
      const lw = ctx.measureText(txt).width; recText(ctx, -lw / 2, y - size * 0.6, lw / 2, y + size * 0.6, 'jy_counter'); };
    if (it.label) lab(it.label, -ch / 2 - 22 - (it.labelSize || 50) * 0.9, it.labelSize || 50, it.labelColor || '#f4efe2');
    if (it.tail && u >= 1) lab(it.tail, ch / 2 + 22 + (it.tailSize || 50) * 0.95, it.tailSize || 50, it.tailColor || '#f2c14e');
  }, 0.01);

  // ============================================================ jy_ship — 배 옆모습 (블록이 아래→위, 뒤→앞 순서로 쌓임)
  RAW('jy_ship', (ctx, it, k, age, info) => {
    const W = it.w || 1300, H = W * 0.32, T = it.go == null ? 0.1 : at(info, it.go), dur = it.dur || 4, u = seg(age, T, T + dur);
    const L = it.launch == null ? -1 : at(info, it.launch), sl = L < 0 ? 0 : eo(seg(age, L, L + 3.5)) * (it.slide || 500);
    ctx.save(); ctx.translate(sl, sl * 0.04);
    const kind = it.kind || 'cargo', flat = kind !== 'cargo';          // tanker = 유조선(낮은 선체·갑판 배관), navy = 회색 군 보급선(가운데 선실)
    const cols = 14, rows = flat ? 2 : 4, bw = W / cols, bh = H * 0.62 / 4 * (flat ? 1.25 : 1), total = cols * rows;
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const idx = r * cols + c, kk = seg(u * total, idx, idx + 1); if (kk <= 0) continue;
      const x = -W / 2 + c * bw, y = H * 0.2 - (r + 1) * bh, taper = r === 0 ? (c === 0 ? 0.55 : c === cols - 1 ? 0.3 : 1) : 1;
      ctx.globalAlpha = kk; ctx.save(); ctx.translate(0, (1 - kk) * -120);
      const col = kind === 'navy' ? (r === 0 ? '#4a5058' : '#6b7480') : kind === 'tanker' ? (r === 0 ? '#9a2a22' : '#2a2e36') : r === 0 ? '#9a2a22' : r === 1 ? '#7a2018' : '#3a3e48';
      if (c === cols - 1 && r <= 1) poly(ctx, [[x, y], [x + bw * 1.5, y - (r === 1 ? 30 : 0)], [x + bw * 0.8, y + bh], [x, y + bh]], col, 4);
      else box(ctx, x + 2, y + (1 - taper) * bh * 0.5, bw - 4, bh * taper, 3, col, 4);
      ctx.restore();
    }
    ctx.globalAlpha = 1;
    if (u >= 0.98) {
      const deck = H * 0.2 - rows * bh;
      if (kind === 'navy') {                                          // 가운데 회색 선실 + 돛대 + 뒤 헬기 갑판
        box(ctx, -W * 0.18, deck - H * 0.36, W * 0.3, H * 0.36, 4, '#8a929c', 4);
        box(ctx, -W * 0.1, deck - H * 0.5, W * 0.14, H * 0.14, 4, '#9aa2ac', 4);
        ctx.strokeStyle = OUT; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-W * 0.03, deck - H * 0.5); ctx.lineTo(-W * 0.03, deck - H * 0.78); ctx.moveTo(-W * 0.07, deck - H * 0.68); ctx.lineTo(W * 0.01, deck - H * 0.68); ctx.stroke();
        for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(W * (0.16 + i * 0.09), deck); ctx.lineTo(W * (0.16 + i * 0.09), deck - H * 0.3); ctx.lineTo(W * (0.2 + i * 0.09), deck - H * 0.3); ctx.stroke(); }   // 보급용 기둥
      } else {
        box(ctx, -W / 2 + bw * 0.6, deck - H * 0.42, bw * 2.4, H * 0.42, 4, '#f2f0ea', 4);          // 뒤 선실 + 굴뚝
        box(ctx, -W / 2 + bw * 1.2, deck - H * 0.62, bw * 0.9, H * 0.22, 4, '#c8302a', 4);
        if (kind === 'tanker') { ctx.strokeStyle = '#c8c2b4'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-W / 2 + bw * 3.2, deck - 10); ctx.lineTo(W / 2 - bw * 1.2, deck - 10); ctx.stroke();   // 갑판 배관 + 작은 기둥
          ctx.lineWidth = 4; for (let x = -W / 2 + bw * 4; x < W / 2 - bw; x += bw * 1.6) { ctx.beginPath(); ctx.moveTo(x, deck); ctx.lineTo(x, deck - 26); ctx.stroke(); } }
      }
      if (it.name) { let fs = H * 0.12; ctx.font = `900 ${fs}px ${MONO}`; const tw = ctx.measureText(it.name).width; if (tw > W * 0.6) { fs *= W * 0.6 / tw; ctx.font = `900 ${fs}px ${MONO}`; }
        ctx.fillStyle = '#f4efe2'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        const y = H * 0.2 - bh * (flat ? 1.0 : 1.5); ctx.fillText(it.name, W * 0.2, y); const lw = ctx.measureText(it.name).width; recText(ctx, W * 0.2 - lw / 2, y - H * 0.08, W * 0.2 + lw / 2, y + H * 0.08, 'jy_ship'); }
    }
    ctx.restore();
    if (M.RECA) { const m = ctx.getTransform(); M.RECA.push({ k: 'm', t: 'jy_ship', b: [m.e - W / 2 * m.a, m.f - H * 0.9 * m.d, m.e + W / 2 * m.a, m.f + H * 0.2 * m.d].map(Math.round) }); }
  }, 0.01);

  // ============================================================ jy_convoy — 소 트럭 행렬 (왼→오, 끝없이)
  RAW('jy_convoy', (ctx, it, k, age) => {
    const n = it.n || 6, gap = it.gap || 420, sp = it.speed || 110, s = it.s || 1;
    ctx.save(); ctx.scale(s, s);
    for (let i = 0; i < n; i++) {
      const x = ((age * sp + i * gap) % (n * gap)) - n * gap / 2, bob = Math.sin(age * 10 + i) * 3;
      ctx.save(); ctx.translate(x, bob);
      box(ctx, -180, -150, 260, 150, 6, '#6a7a5a', 5);                // 짐칸 (나무 울타리)
      ctx.strokeStyle = '#4a3a24'; ctx.lineWidth = 6; for (let j = 0; j < 5; j++) { ctx.beginPath(); ctx.moveTo(-170, -140 + j * 30); ctx.lineTo(70, -140 + j * 30); ctx.stroke(); }
      for (let c = 0; c < 3; c++) {                                   // 소 머리 (누렁소)
        ctx.save(); ctx.translate(-140 + c * 80, -160); ctx.fillStyle = '#b07a3a'; ctx.strokeStyle = OUT; ctx.lineWidth = 4;
        ctx.beginPath(); ctx.ellipse(0, 0, 30, 26, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.ellipse(-30, -8, 12, 7, -0.4, 0, Math.PI * 2); ctx.ellipse(30, -8, 12, 7, 0.4, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        ctx.fillStyle = '#e8d2b0'; ctx.beginPath(); ctx.ellipse(0, 14, 16, 10, 0, 0, Math.PI * 2); ctx.fill(); ctx.restore();
      }
      box(ctx, 80, -130, 110, 130, 10, '#4a6a3a', 5);                 // 운전석
      ctx.fillStyle = 'rgba(200,230,240,0.8)'; ctx.fillRect(110, -115, 60, 44);
      [-120, 20, 140].forEach((wx) => { ctx.fillStyle = '#1e1e1e'; ctx.beginPath(); ctx.arc(wx, 8, 30, 0, Math.PI * 2); ctx.fill(); ctx.fillStyle = '#888'; ctx.beginPath(); ctx.arc(wx, 8, 10, 0, Math.PI * 2); ctx.fill(); });
      ctx.restore();
    }
    ctx.restore();
  }, 0.01);

  // ============================================================ jy_road — 원근 도로가 앞으로 그려짐 + km 말뚝
  RAW('jy_road', (ctx, it, k, age, info) => {
    const T = it.go == null ? 0.2 : at(info, it.go), dur = it.dur || 3, u = eo(seg(age, T, T + dur)), W = it.w || 1400, H = it.h || 520;
    const vy = -H / 2, by = H / 2, f = (y) => (y - vy) / (by - vy);
    const top = by - (by - vy) * u;
    ctx.save();
    poly(ctx, [[-W * 0.04, vy], [W * 0.04, vy], [W / 2, by], [-W / 2, by]], 'rgba(120,90,60,0.35)');
    poly(ctx, [[-W * 0.04 - (W * 0.46) * f(top), top], [W * 0.04 + (W * 0.46) * f(top), top], [W / 2, by], [-W / 2, by]], '#3a3a3a', 4);
    ctx.strokeStyle = '#f2c230'; ctx.lineWidth = 6; ctx.setLineDash([40, 40]); ctx.lineDashOffset = -age * 120;
    ctx.beginPath(); ctx.moveTo(0, top); ctx.lineTo(0, by); ctx.stroke(); ctx.setLineDash([]);
    if (it.km) { const v = it.km * u, km = (Number.isInteger(it.km) ? Math.round(v) : v.toFixed(1)) + ' km'; ctx.font = `900 ${it.size || 60}px ${MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      const bw = Math.max(260, ctx.measureText((Number.isInteger(it.km) ? it.km : it.km.toFixed(1)) + ' km').width + 60), y = by - 60, cx = W * 0.32;
      box(ctx, cx - bw / 2, y - 50, bw, 100, 10, '#1f6a3a', 5, '#f4efe2'); ctx.fillStyle = '#f4efe2'; ctx.fillText(km, cx, y); recText(ctx, cx - bw / 2, y - 50, cx + bw / 2, y + 50, 'jy_road'); }
    ctx.restore();
  }, 0.01);

  // ============================================================ jy_note — 거북선을 그린 옛 지폐 그림 (실물 사진 아님)
  RAW('jy_note', (ctx, it, k, age, info) => {
    const W = it.w || 900, H = W * 0.48;
    ctx.save(); ctx.rotate(it.rot == null ? -0.04 : it.rot);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14; box(ctx, -W / 2, -H / 2, W, H, 10, '#c8d6b0', 0); ctx.restore();
    const g = ctx.createLinearGradient(-W / 2, 0, W / 2, 0); g.addColorStop(0, '#b6c89c'); g.addColorStop(0.5, '#d8e2c0'); g.addColorStop(1, '#a8bc8e');
    box(ctx, -W / 2, -H / 2, W, H, 10, g, 5, '#3a4a2a');
    ctx.strokeStyle = 'rgba(40,70,40,0.5)'; ctx.lineWidth = 2; for (let i = 0; i < 26; i++) { ctx.beginPath(); ctx.ellipse(-W * 0.3, 0, 40 + i * 4, 30 + i * 3, 0, 0, Math.PI * 2); ctx.stroke(); }
    ctx.strokeRect(-W / 2 + 20, -H / 2 + 20, W - 40, H - 40);
    ctx.save(); ctx.translate(W * 0.13, H * 0.06); ctx.scale(W / 900, W / 900);    // 거북선 (선 그림): 물결 · 배 몸통 · 등딱지(육각 무늬 + 위로 솟은 쇠못) · 앞 용머리 · 노
    ctx.strokeStyle = '#2a3a22'; ctx.lineWidth = 4;
    for (let w = 0; w < 3; w++) { ctx.beginPath(); for (let x = -250; x <= 250; x += 25) ctx.lineTo(x, 78 + w * 14 + Math.sin(x / 18 + w) * 4); ctx.stroke(); }
    ctx.fillStyle = 'rgba(60,90,50,0.45)'; ctx.beginPath(); ctx.moveTo(-210, 10); ctx.lineTo(190, 10); ctx.quadraticCurveTo(170, 60, 120, 66); ctx.lineTo(-170, 66); ctx.quadraticCurveTo(-205, 50, -210, 10); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(60,90,50,0.3)'; ctx.beginPath(); ctx.moveTo(-190, 10); ctx.bezierCurveTo(-170, -95, 150, -95, 175, 10); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 2.5; for (let r = 0; r < 2; r++) for (let c = -4; c <= 4; c++) { const cx = c * 34 + (r ? 17 : 0), cy = -20 - r * 30 + Math.abs(c) * 4; if (Math.abs(cx) > 150 - r * 30) continue; ctx.beginPath(); for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3; ctx.lineTo(cx + Math.cos(a) * 14, cy + Math.sin(a) * 11); } ctx.closePath(); ctx.stroke(); }
    ctx.lineWidth = 3; for (let c = -7; c <= 7; c++) { const x = c * 21, y = -70 + Math.pow(c / 7, 2) * 55; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - 16); ctx.stroke(); }
    ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(185, 0); ctx.quadraticCurveTo(215, -10, 222, -48); ctx.quadraticCurveTo(250, -52, 256, -30); ctx.quadraticCurveTo(240, -18, 226, -16); ctx.stroke();   // 용머리
    ctx.beginPath(); ctx.arc(236, -40, 4, 0, Math.PI * 2); ctx.fill(); ctx.beginPath(); ctx.moveTo(250, -32); ctx.lineTo(276, -36); ctx.stroke();                                  // 눈 · 내뿜는 연기
    for (let i = -4; i <= 3; i++) { ctx.beginPath(); ctx.moveTo(i * 38, 50); ctx.lineTo(i * 38 - 24, 96); ctx.stroke(); }
    ctx.restore();
    ctx.font = `900 ${H * 0.26}px ${MONO}`; ctx.fillStyle = '#2a3a22'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('500', -W * 0.3, 0); recText(ctx, -W * 0.3 - H * 0.3, -H * 0.15, -W * 0.3 + H * 0.3, H * 0.15, 'jy_note');
    ctx.restore();
  }, 0.01);

  // ============================================================ jy_crane — 골리앗 크레인 (블록을 매달고 좌우로 오감)
  RAW('jy_crane', (ctx, it, k, age) => {
    const W = it.w || 1400, H = W * 0.5, sw = it.swing == null ? 1 : it.swing;
    ctx.save(); ctx.strokeStyle = it.c || '#c8302a'; ctx.lineWidth = W * 0.012; ctx.lineJoin = 'round';
    const leg = (x) => { ctx.beginPath(); ctx.moveTo(x - W * 0.04, H / 2); ctx.lineTo(x, -H / 2); ctx.lineTo(x + W * 0.04, H / 2); ctx.stroke(); };
    leg(-W * 0.42); leg(W * 0.42);
    ctx.fillStyle = it.c || '#c8302a'; ctx.fillRect(-W / 2, -H / 2 - W * 0.04, W, W * 0.05);
    ctx.strokeStyle = 'rgba(0,0,0,0.3)'; ctx.lineWidth = 3; for (let x = -W / 2; x < W / 2; x += W * 0.04) { ctx.beginPath(); ctx.moveTo(x, -H / 2 - W * 0.04); ctx.lineTo(x + W * 0.02, -H / 2 + W * 0.01); ctx.stroke(); }
    const tx = (it.at == null ? 0 : it.at * W) + Math.sin(age * 0.35) * W * (it.at == null ? 0.3 : 0.05) * sw, ly = -H / 2 + H * (0.45 + 0.1 * Math.sin(age * 0.5));
    box(ctx, tx - W * 0.03, -H / 2 - W * 0.05, W * 0.06, W * 0.04, 4, '#f2c230', 3);
    ctx.strokeStyle = '#2a2420'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(tx - 8, -H / 2); ctx.lineTo(tx - 8, ly); ctx.moveTo(tx + 8, -H / 2); ctx.lineTo(tx + 8, ly); ctx.stroke();
    box(ctx, tx - W * 0.08, ly, W * 0.16, W * 0.07, 3, '#5a6470', 4);
    ctx.strokeStyle = 'rgba(20,24,30,0.55)'; ctx.lineWidth = 3; for (let i = 1; i < 6; i++) { const x = tx - W * 0.08 + i * W * 0.16 / 6; ctx.beginPath(); ctx.moveTo(x, ly + 4); ctx.lineTo(x, ly + W * 0.07 - 4); ctx.stroke(); }
    ctx.fillStyle = 'rgba(200,60,40,0.8)'; ctx.fillRect(tx - W * 0.08, ly + W * 0.07 - 10, W * 0.16, 7);
    ctx.restore();
  }, 0.01);

  // ============================================================ jy_cars — 작은 차 n 대 줄 (hi 대는 색칠, go 부터 하나씩 칠함) {n, hi, go, cols, gap, c, c0}
  RAW('jy_cars', (ctx, it, k, age, info) => {
    const n = it.n || 10, hi = it.hi || 0, cols = it.cols || n, gap = it.gap || 170, T = it.go == null ? 0.3 : at(info, it.go), s = it.s || 1;
    ctx.save(); ctx.scale(s, s);
    for (let i = 0; i < n; i++) {
      const c = i % cols, r = Math.floor(i / cols), x = (c - (cols - 1) / 2) * gap, y = r * 120;
      const lit = i < hi ? eo(seg(age, T + i * 0.25, T + i * 0.25 + 0.3)) : 0, pop = Math.sin(lit * Math.PI) * 0.15;
      ctx.save(); ctx.translate(x, y); ctx.scale(1 + pop, 1 + pop);
      const col = lit > 0.5 ? (it.c || '#f2c14e') : (it.c0 || '#7d8a8c');
      poly(ctx, [[-70, 10], [-70, -14], [-44, -18], [-24, -44], [30, -44], [50, -18], [72, -12], [72, 10]], col, 4);
      ctx.fillStyle = 'rgba(210,235,245,0.85)'; poly(ctx, [[-18, -38], [24, -38], [40, -18], [-34, -18]], 'rgba(210,235,245,0.85)', 3);
      [-40, 42].forEach((wx) => { ctx.fillStyle = '#1e1e1e'; ctx.beginPath(); ctx.arc(wx, 12, 16, 0, Math.PI * 2); ctx.fill(); ctx.fillStyle = '#aaa'; ctx.beginPath(); ctx.arc(wx, 12, 6, 0, Math.PI * 2); ctx.fill(); });
      ctx.restore();
    }
    ctx.restore();
    if (M.RECA) { const m = ctx.getTransform(), w = (Math.min(n, cols) * gap) / 2 * s, h = Math.ceil(n / cols) * 120 * s; M.RECA.push({ k: 'm', t: 'jy_cars', b: [m.e - w, m.f - 60 * s, m.e + w, m.f + h].map(Math.round) }); }
  }, 0.01);

  // ============================================================ jy_sacks — 쌀가마가 하나씩 쌓임 (피라미드)
  RAW('jy_sacks', (ctx, it, k, age, info) => {
    const n = it.n || 10, T = it.go == null ? 0.1 : at(info, it.go), dur = it.dur || 2.4, s = it.s || 1;
    const rows = []; let left = n, w = Math.ceil((Math.sqrt(8 * n + 1) - 1) / 2); while (left > 0) { const c = Math.min(w, left); rows.push(c); left -= c; w--; }
    let idx = 0;
    ctx.save(); ctx.scale(s, s);
    rows.forEach((c, r) => {
      for (let i = 0; i < c; i++, idx++) {
        const kk = eo(seg(age, T + dur * idx / n, T + dur * (idx + 0.8) / n)); if (kk <= 0) continue;
        const x = (i - (c - 1) / 2) * 170, y = -r * 100 - (1 - kk) * 200;
        ctx.save(); ctx.globalAlpha *= kk; ctx.translate(x, y);
        ctx.fillStyle = '#e8dcbc'; ctx.strokeStyle = 'rgba(70,50,25,0.9)'; ctx.lineWidth = 5;
        ctx.beginPath(); ctx.ellipse(0, 0, 86, 56, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        ctx.strokeStyle = 'rgba(130,100,60,0.6)'; ctx.lineWidth = 3; for (let j = -2; j <= 2; j++) { ctx.beginPath(); ctx.moveTo(-76, j * 16); ctx.quadraticCurveTo(0, j * 16 + 10, 76, j * 16); ctx.stroke(); }
        ctx.fillStyle = '#b8261e'; ctx.font = `900 34px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('米', 0, 2);
        ctx.restore();
      }
    });
    ctx.restore();
  }, 0.01);
})();
