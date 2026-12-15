// scenes/paper_wt.js — 경제 롱폼 4편 '월튼 가문'(가게를 뺏기고 한국에서도 진 집안) 전용 조각 (2026-12-14). 모두 제 색(X.RAWC).
//   인물: sam(젊은 샘 — 마른 몸·야구모자) · sam53(1953 가게 주인 — 모자 없이 가르마·안경) · holmes(집주인 — 넓은 중절모·조끼·두툼)
//         bob(트럭 기사 — 빨간 모자·멜빵·콧수염) · mom(1998 서울 주부 — 파마·카디건) · kid(아이)
//   wt_bg       바탕: 'kraft' 1945~53 갈색 포장지 · 'kitchen' 1953 부엌 체크 벽·식탁 · 'mart' 1998 한국 매장 형광등 타일 ·
//               'press' 2006 기자회견 남색 휘장 · 'now' 2026 흰 바탕 연두 격자 (과거와 다른 색) · 'garage' 1972 트럭 차고
//   wt_register 금전등록기 — 숫자 창이 숫자만 돌아 멈춤(한글 반쪽 없음), 서랍 '칭', 위에 가격 깃발
//   wt_lease    임대 계약서 지면 — 줄이 차례로 타자, hl 줄 형광펜, empty 칸에 빨간 동그라미
//   wt_cert     주식 증서 — 무늬 테두리, 주식 수가 from → to 로 넘어감 (숫자판처럼)
//   wt_receipt  영수증 여러 장이 차례로 겹쳐 떨어짐 (가게 이름·금액)
//   wt_sign     가게 간판 — 같은 자리에서 글이 뒤집혀 바뀜 (매치 컷)
//   wt_shelf    높은 진열대 + 사다리 (한국 월마트 매장)
//   wt_grade    시대 색: '45' 바랜 황토 · '70' 코닥 주황·청록 · 'kr' 1998~2006 형광등 녹회색 · 'now' 2026 차갑고 깨끗한 흰빛
'use strict';
(() => {
  const X = M.PAPER, D = X.D;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const at = (info, v) => (v == null ? 0 : typeof v === 'number' ? info.at(0) + v : info.at(v));
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const seg = (v, a, b) => clamp((v - a) / (b - a));
  const eo = (k) => 1 - Math.pow(1 - k, 3);
  const OUT = '#2a211c', SANS = '"Pretendard", sans-serif', HAHM = '"Hahmlet", serif', MONO = '"Courier New", monospace';
  function recText(ctx, x0, y0, x1, y1, t) {
    if (!M.RECA || ctx.globalAlpha <= 0.3) return;
    const m = ctx.getTransform(), q = [[x0, y0], [x1, y1]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
    M.RECA.push({ k: 't', t, plate: 1, b: [Math.min(q[0][0], q[1][0]), Math.min(q[0][1], q[1][1]), Math.max(q[0][0], q[1][0]), Math.max(q[0][1], q[1][1])].map(Math.round) });
  }
  const box = (ctx, x, y, w, h, r, fill, lw = 5, st = OUT) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = st; ctx.stroke(); } };

  // ============================================================ 인물 (실루엣만으로 구분: 모자 모양·몸 소품)
  const P = X.grP || (X.grP = {});
  Object.assign(P, {
    sam: { skin: '#f0c7a2', hair: 'cap', hairC: '#4a3426', capC: '#2f5d8a', beard: null, coat: '#c9b58c', lapel: '#b6a275', shirt: '#f2efe6', tie: 'tie', tieC: '#7a2a2a', brow: '#4a3426', smile: 0.7 },
    sam53: { skin: '#f0c7a2', hair: 'part', hairC: '#5a4030', beard: null, coat: '#6a6458', lapel: '#5a554a', shirt: '#f2efe6', tie: 'tie', tieC: '#2f4a6e', brow: '#4a3426', glasses: true, smile: 0.5 },
    holmes: { skin: '#efc19a', hair: 'hat', hairC: '#8a8478', hatC: '#3b3530', beard: null, coat: '#4a3f36', lapel: '#3c332b', shirt: '#eee8da', tie: 'tie', tieC: '#6b5a2a', brow: '#6a6458', jowls: true, nose: 'big', smile: 0.1, vest: '#7a6a4a' },
    bob: { skin: '#e7b68e', hair: 'cap', hairC: '#3a2a1e', capC: '#b8322a', beard: 'stubble', coat: '#4d6a8a', lapel: '#425c78', shirt: '#4d6a8a', tie: null, braces: '#2a2a2a', brow: '#3a2a1e', smile: 0.5 },
    mom: { skin: '#f2cfae', hair: 'perm', hairC: '#2a1e18', beard: null, coat: '#8a6a9a', lapel: '#7a5a8a', shirt: '#f3ece0', tie: null, sweater: true, brow: '#2a1e18', smile: 0.2 },
    kid: { skin: '#f4d2b0', hair: 'side', hairC: '#6a4a2a', beard: null, coat: '#d9a23a', lapel: '#c48f2a', shirt: '#f3efe6', tie: null, brow: '#6a4a2a', smile: 0.8 },
  });
  X.grHair = X.grHair || {};
  X.grHair.cap = (ctx, p, front) => {                                // 야구모자 (챙이 앞으로)
    if (!front) return;
    ctx.save(); ctx.fillStyle = p.capC || '#2f5d8a'; ctx.strokeStyle = OUT; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.moveTo(-118, -70); ctx.bezierCurveTo(-120, -190, 120, -190, 118, -70); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-20, -74); ctx.quadraticCurveTo(120, -96, 196, -62); ctx.quadraticCurveTo(110, -52, -20, -60); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,0.85)'; ctx.beginPath(); ctx.arc(0, -150, 10, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  };
  X.grHair.perm = (ctx, p, front) => {                              // 90년대 짧은 파마 (동글동글)
    ctx.save(); ctx.fillStyle = p.hairC; ctx.strokeStyle = OUT; ctx.lineWidth = 4;
    const r = M.rng(5), n = front ? 9 : 14;
    for (let i = 0; i < n; i++) {
      const a = front ? -Math.PI * (0.1 + 0.8 * i / (n - 1)) : -Math.PI * (-0.15 + 1.3 * i / (n - 1));
      const R = front ? 108 : 124; ctx.beginPath(); ctx.arc(Math.cos(a) * R, -40 + Math.sin(a) * R * 0.95, 40 + r() * 10, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    }
    ctx.restore();
  };
  X.grBeard = X.grBeard || {};

  // ============================================================ 바탕 (화면 전체, x=960 y=440, 맨 아래)
  RAW('wt_bg', (ctx, it, k, age) => {
    const kind = it.kind || 'kraft', W = 2200, H = 1200;
    ctx.save(); if (it.cover) ctx.scale(it.cover, it.cover); ctx.translate(-960, -440);   // cover: 세로 쇼츠에서 가로 판을 키워 덮음
    const grainy = (col, a, n, seed) => { const r = M.rng(seed); ctx.globalAlpha = a; ctx.fillStyle = col; for (let i = 0; i < n; i++) ctx.fillRect(-140 + r() * W, -120 + r() * H, 2, 2); ctx.globalAlpha = 1; };
    if (kind === 'kraft') {
      ctx.fillStyle = '#c7a47a'; ctx.fillRect(-140, -120, W, H); grainy('#5a3a1c', 0.12, 2400, 4);
      ctx.strokeStyle = 'rgba(90,58,28,0.12)'; ctx.lineWidth = 3; for (let x = -140; x < 2060; x += 46) { ctx.beginPath(); ctx.moveTo(x, -120); ctx.lineTo(x + 30, 1080); ctx.stroke(); }
    } else if (kind === 'kitchen') {                                 // 체크 벽 + 식탁 상판
      ctx.fillStyle = '#efe4c8'; ctx.fillRect(-140, -120, W, H);
      ctx.fillStyle = 'rgba(190,70,60,0.16)'; for (let x = -140; x < 2060; x += 120) ctx.fillRect(x, -120, 60, 760); for (let y = -120; y < 640; y += 120) ctx.fillRect(-140, y, W, 60);
      const g = ctx.createLinearGradient(0, 600, 0, 1080); g.addColorStop(0, '#8a5a32'); g.addColorStop(1, '#5a3618'); ctx.fillStyle = g; ctx.fillRect(-140, 600, W, 600);
      ctx.strokeStyle = 'rgba(30,15,5,0.25)'; ctx.lineWidth = 2; for (let i = 0; i < 14; i++) { const y = 620 + i * 34; ctx.beginPath(); ctx.moveTo(-140, y); ctx.bezierCurveTo(500, y + 8, 1300, y - 8, 2060, y + 4); ctx.stroke(); }
      ctx.fillStyle = 'rgba(0,0,0,0.25)'; ctx.fillRect(-140, 596, W, 8);
    } else if (kind === 'mart') {                                    // 형광등 줄 + 흰 타일 바닥
      const g = ctx.createLinearGradient(0, -120, 0, 1080); g.addColorStop(0, '#dfe6df'); g.addColorStop(0.55, '#c9d2c9'); g.addColorStop(1, '#aeb8ae'); ctx.fillStyle = g; ctx.fillRect(-140, -120, W, H);
      for (let i = 0; i < 6; i++) { const y = -60 + i * 46, w = 260 - i * 26; for (let x = 100; x < 1920; x += 420) { ctx.fillStyle = `rgba(255,255,250,${0.85 - i * 0.1})`; ctx.fillRect(x + i * 20, y, w, 10); } }
      ctx.strokeStyle = 'rgba(80,95,85,0.25)'; ctx.lineWidth = 2; for (let x = -400; x < 2400; x += 140) { ctx.beginPath(); ctx.moveTo(960 + (x - 960) * 0.25, 620); ctx.lineTo(x, 1080); ctx.stroke(); }
      for (let y = 640, d = 18; y < 1080; y += d, d *= 1.25) { ctx.beginPath(); ctx.moveTo(-140, y); ctx.lineTo(2060, y); ctx.stroke(); }
    } else if (kind === 'press') {                                   // 남색 휘장 + 플래시 점
      const g = ctx.createRadialGradient(960, 360, 60, 960, 360, 1200); g.addColorStop(0, '#2a4270'); g.addColorStop(1, '#0c1428'); ctx.fillStyle = g; ctx.fillRect(-140, -120, W, H);
      ctx.strokeStyle = 'rgba(0,0,0,0.25)'; ctx.lineWidth = 10; for (let x = -140; x < 2060; x += 70) { ctx.beginPath(); ctx.moveTo(x, -120); ctx.quadraticCurveTo(x + 18, 400, x, 1080); ctx.stroke(); }
    } else if (kind === 'now') {                                     // 2026: 흰 바탕 + 연두 격자 (과거의 갈색·남색과 다르게)
      ctx.fillStyle = '#f4f6f1'; ctx.fillRect(-140, -120, W, H);
      ctx.strokeStyle = 'rgba(60,150,90,0.14)'; ctx.lineWidth = 2; for (let x = -140; x < 2060; x += 64) { ctx.beginPath(); ctx.moveTo(x, -120); ctx.lineTo(x, 1080); ctx.stroke(); }
      for (let y = -120; y < 1080; y += 64) { ctx.beginPath(); ctx.moveTo(-140, y); ctx.lineTo(2060, y); ctx.stroke(); }
    } else if (kind === 'garage') {                                  // 1972 트럭 차고: 콘크리트 + 셔터 + 기름 얼룩
      ctx.fillStyle = '#7d7a72'; ctx.fillRect(-140, -120, W, H); grainy('#2a2620', 0.18, 3000, 8);
      ctx.fillStyle = '#5c5950'; ctx.fillRect(-140, -120, W, 640); ctx.strokeStyle = 'rgba(20,18,14,0.4)'; ctx.lineWidth = 4; for (let y = -100; y < 520; y += 34) { ctx.beginPath(); ctx.moveTo(-140, y); ctx.lineTo(2060, y); ctx.stroke(); }
      ctx.fillStyle = 'rgba(20,18,14,0.3)'; [[420, 860, 220], [1300, 920, 300], [1750, 820, 160]].forEach(([x, y, r]) => { ctx.beginPath(); ctx.ellipse(x, y, r, r * 0.22, 0, 0, Math.PI * 2); ctx.fill(); });
    }
    ctx.restore();
  }, 0.01);

  // ============================================================ 시대 색 (패널 전체 위, depth 0)
  // wt_band — 세로 쇼츠: 어두운 바탕·사진 위 제목 자리에 까는 종이 띠 {w, h, c}
  RAW('wt_band', (ctx, it) => {
    const w = it.w || 1200, h = it.h || 230;
    ctx.save(); ctx.globalAlpha = it.a == null ? 0.95 : it.a; ctx.fillStyle = it.c || '#efe6cf'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.globalAlpha = 1; ctx.strokeStyle = 'rgba(42,33,28,0.55)'; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.moveTo(-w / 2, h / 2); ctx.lineTo(w / 2, h / 2); ctx.stroke(); ctx.restore();
  });
  RAW('wt_grade', (ctx, it, k, age) => {
    const W = 2100, H = 1000, era = it.era || '45', r = M.rng(Math.floor(age * 12) + 5);
    ctx.save(); if (it.cover) ctx.scale(it.cover, it.cover); ctx.translate(-960, -440);   // cover: 세로 쇼츠에서 가로 판을 키워 덮음
    if (era === '45') {
      ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(200,150,80,${it.a == null ? 0.36 : it.a})`; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.03 + 0.03 * r(); ctx.fillStyle = '#fff0d0'; ctx.fillRect(-90, -60, W, H);
      ctx.globalAlpha = 0.16; ctx.strokeStyle = '#f2e2c0'; ctx.lineWidth = 1.2; for (let i = 0; i < 2; i++) if (r() < 0.5) { const x = r() * W; ctx.beginPath(); ctx.moveTo(x, -60); ctx.lineTo(x + (r() - 0.5) * 10, H); ctx.stroke(); }
    } else if (era === '70') {
      ctx.globalCompositeOperation = 'soft-light'; const g = ctx.createLinearGradient(0, 0, W, H); g.addColorStop(0, `rgba(240,140,60,${it.a == null ? 0.3 : it.a})`); g.addColorStop(1, 'rgba(40,140,150,0.22)');
      ctx.fillStyle = g; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'screen'; const lx = ((age * 0.04) % 1) * 500, gl = ctx.createRadialGradient(1900 - lx, 80, 20, 1900 - lx, 80, 560);
      gl.addColorStop(0, 'rgba(255,150,60,0.16)'); gl.addColorStop(1, 'rgba(255,150,60,0)'); ctx.fillStyle = gl; ctx.fillRect(-90, -60, W, H);
    } else if (era === 'kr') {
      ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(110,160,120,${it.a == null ? 0.28 : it.a})`; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.02 + 0.015 * Math.sin(age * 50); ctx.fillStyle = '#f4fff4'; ctx.fillRect(-90, -60, W, H);   // 형광등 떨림
    } else if (era === 'now') {
      ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(120,200,160,${it.a == null ? 0.16 : it.a})`; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'screen'; const x = ((age * 90) % (W + 900)) - 450, g = ctx.createLinearGradient(x - 200, 0, x + 200, 0);
      g.addColorStop(0, 'rgba(200,255,230,0)'); g.addColorStop(0.5, 'rgba(200,255,230,0.06)'); g.addColorStop(1, 'rgba(200,255,230,0)');
      ctx.fillStyle = g; ctx.save(); ctx.transform(1, 0, -0.3, 1, 0, 0); ctx.fillRect(x - 200, -60, 400, H); ctx.restore();
    }
    ctx.restore();
  }, 0.01);

  // ============================================================ wt_register — 금전등록기 {from, to, go, dur, w, label, unit:'$'}
  // 숫자 창: 숫자·쉼표·$ 만 돌아감 (4.7: 한글이 넘김 중 반쪽으로 스치던 문제를 처음부터 피함)
  RAW('wt_register', (ctx, it, k, age, info) => {
    const W = it.w || 640, H = W * 0.9, T = it.go == null ? 0.2 : at(info, it.go), dur = it.dur || 1.6;
    const u = eo(seg(age, T, T + dur)), a = it.from || 0, b = it.to || 0, v = Math.round(a + (b - a) * u);
    const s = (it.unit == null ? '$' : it.unit) + v.toLocaleString('en-US');
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 16;
    box(ctx, -W / 2, -H * 0.1, W, H * 0.6, 18, '#8a6a3a', 0); ctx.restore();
    // 몸통 (놋쇠 무늬)
    const g = ctx.createLinearGradient(-W / 2, 0, W / 2, 0); g.addColorStop(0, '#9a7432'); g.addColorStop(0.5, '#e0bd6a'); g.addColorStop(1, '#8a6428');
    box(ctx, -W / 2, -H * 0.1, W, H * 0.6, 18, g, 6);
    ctx.strokeStyle = 'rgba(90,60,20,0.5)'; ctx.lineWidth = 3; for (let i = 0; i < 7; i++) { ctx.beginPath(); ctx.arc(-W * 0.36 + i * W * 0.12, H * 0.2, 20, 0, Math.PI * 2); ctx.stroke(); }
    // 서랍 (cue 에 '칭' 튀어나옴)
    const dk = it.drawer == null ? -1 : at(info, it.drawer), dro = dk < 0 ? 0 : Math.sin(clamp((age - dk) / 0.3) * Math.PI / 2) * 60;
    box(ctx, -W * 0.46, H * 0.5 + dro * 0.2, W * 0.92, H * 0.14 + dro, 8, '#6e5226', 5);
    ctx.fillStyle = '#2a1a0a'; ctx.beginPath(); ctx.arc(0, H * 0.57 + dro * 0.6, 10, 0, Math.PI * 2); ctx.fill();
    // 자판
    const KEYS = ['$1', '$2', '$5', '10', '25', '50', '1¢', '5¢', '10¢', '25¢', '50¢', 'NS', '7', '8', '9', '0', '00', 'T'];   // 자판 글자 (빈 알약 = 미완성으로 보였음, 2026-12-14)
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    for (let r = 0; r < 3; r++) for (let c = 0; c < 6; c++) { const kx = -W * 0.36 + c * W * 0.13, ky = H * 0.02 + r * 34; box(ctx, kx, ky, 42, 26, 13, '#f2ead8', 3);
      ctx.fillStyle = '#5a3a1a'; ctx.font = `800 13px ${MONO}`; ctx.fillText(KEYS[r * 6 + c], kx + 21, ky + 14); }
    // 숫자 창 (위)
    const sw = W * 0.82, sh = H * 0.3;
    box(ctx, -sw / 2, -H * 0.46, sw, sh, 12, '#2a1e12', 6);
    ctx.save(); ctx.beginPath(); ctx.rect(-sw / 2 + 10, -H * 0.46 + 10, sw - 20, sh - 20); ctx.clip();
    ctx.fillStyle = '#f6ecd0'; ctx.fillRect(-sw / 2, -H * 0.46, sw, sh);
    let fs = sh * 0.62; ctx.font = `900 ${fs}px ${MONO}`; const tw = ctx.measureText(s).width; if (tw > sw - 40) { fs *= (sw - 40) / tw; ctx.font = `900 ${fs}px ${MONO}`; }
    ctx.fillStyle = '#b8261e'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const rolling = u > 0 && u < 1, jit = rolling ? Math.sin(age * 60) * fs * 0.08 : 0;
    ctx.fillText(s, 0, -H * 0.46 + sh / 2 + 4 + jit);
    ctx.restore();
    recText(ctx, -sw / 2, -H * 0.46, sw / 2, -H * 0.46 + sh, 'wt_register');
    if (it.label) {
      ctx.font = `800 ${it.labelSize || 44}px ${SANS}`; ctx.fillStyle = it.labelColor || OUT; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
      ctx.fillText(it.label, 0, -H * 0.46 - 24); const lw = ctx.measureText(it.label).width; recText(ctx, -lw / 2, -H * 0.46 - 24 - (it.labelSize || 44), lw / 2, -H * 0.46 - 14, 'wt_register');
    }
  }, 0.01);

  // ============================================================ wt_lease — 임대 계약서 {w, head, lines:[{s, t, hl, empty}], circle(t)}
  RAW('wt_lease', (ctx, it, k, age, info) => {
    const W = it.w || 900, ls = it.lines || [], size = it.size || 40, lh = size * 1.7, H = it.h || (ls.length * lh + (it.head ? lh : 0) + size * 2.4);   // 줄 수에 맞춤 (아래 빈 줄 = 빈 칸으로 보였음)
    ctx.save(); ctx.rotate(it.rot == null ? -0.015 : it.rot);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.4)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 14; ctx.fillStyle = '#f4ecd6'; ctx.fillRect(-W / 2, -H / 2, W, H); ctx.restore();
    ctx.fillStyle = 'rgba(150,120,70,0.08)'; for (let i = 0; i < 6; i++) ctx.fillRect(-W / 2, -H / 2 + i * H / 6, W, 2);
    ctx.strokeStyle = '#8a7650'; ctx.lineWidth = 3; ctx.strokeRect(-W / 2 + 18, -H / 2 + 18, W - 36, H - 36);
    let y = -H / 2 + size * 1.7;
    if (it.head) { ctx.font = `700 ${size * 1.05}px ${MONO}`; ctx.fillStyle = OUT; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(it.head, 0, y);
      const hw = ctx.measureText(it.head).width; recText(ctx, -hw / 2, y - size * 0.6, hw / 2, y + size * 0.6, 'wt_lease'); y += size * 1.7; }
    ctx.textAlign = 'left'; ctx.font = `500 ${size}px ${MONO}`;
    ls.forEach((ln, i) => {
      const T = ln.t == null ? 0.1 + i * 0.25 : at(info, ln.t), kk = seg(age, T, T + 0.5), x0 = -W / 2 + 60;
      if (kk <= 0) { y += lh; return; }
      if (ln.empty) {                                                // 비어 있는 칸 (갱신 조항이 없음)
        ctx.setLineDash([12, 10]); ctx.strokeStyle = '#8a7650'; ctx.lineWidth = 3; ctx.strokeRect(x0, y - size * 0.7, W - 120, size * 1.4); ctx.setLineDash([]);
        ctx.fillStyle = '#9a8a6a'; ctx.font = `italic 500 ${size * 0.9}px ${MONO}`; ctx.fillText(ln.s || '', x0 + 20, y + 2); ctx.font = `500 ${size}px ${MONO}`;
        if (it.circle != null) { const C = at(info, it.circle), ck = eo(seg(age, C, C + 0.6)); if (ck > 0) {
          ctx.save(); ctx.strokeStyle = '#c8302a'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath();
          ctx.ellipse(0, y, W * 0.48, size * 1.25, -0.03, -Math.PI * 0.6, -Math.PI * 0.6 + Math.PI * 2.15 * ck); ctx.stroke(); ctx.restore(); } }
        recText(ctx, x0, y - size * 0.7, x0 + W - 120, y + size * 0.7, 'wt_lease');
        y += lh; return;
      }
      const txt = ln.s.slice(0, Math.ceil(ln.s.length * kk));
      if (ln.hl != null && age >= at(info, ln.hl)) { const hk = eo(seg(age, at(info, ln.hl), at(info, ln.hl) + 0.6)), tw = ctx.measureText(ln.s).width;
        ctx.fillStyle = 'rgba(255,214,60,0.7)'; ctx.fillRect(x0 - 8, y - size * 0.62, (tw + 16) * hk, size * 1.24); }
      ctx.fillStyle = OUT; ctx.textBaseline = 'middle'; ctx.fillText(txt, x0, y + 2);
      const tw = ctx.measureText(ln.s).width; recText(ctx, x0, y - size * 0.6, x0 + tw, y + size * 0.6, 'wt_lease');
      y += lh;
    });
    ctx.restore();
  }, 0.01);

  // ============================================================ wt_cert — 주식 증서 {w, from, to, go, dur, head, sub, unit}
  RAW('wt_cert', (ctx, it, k, age, info) => {
    const W = it.w || 1000, H = W * 0.62, T = it.go == null ? -1 : at(info, it.go), dur = it.dur || 2.0;
    const u = T < 0 ? 0 : eo(seg(age, T, T + dur)), a = it.from == null ? 100 : it.from, b = it.to == null ? a : it.to;
    const v = Math.round(a + (b - a) * u);
    ctx.save(); ctx.rotate(it.rot == null ? 0.012 : it.rot);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 16; ctx.fillStyle = '#f3f0de'; ctx.fillRect(-W / 2, -H / 2, W, H); ctx.restore();
    // 무늬 테두리 (기요셰)
    ctx.strokeStyle = '#2f6a4a'; ctx.lineWidth = 2;
    for (let j = 0; j < 3; j++) { ctx.beginPath(); for (let i = 0; i <= 360; i++) { const tt = i / 360 * Math.PI * 2, rx = W / 2 - 30 - j * 7, ry = H / 2 - 30 - j * 7, w = Math.sin(tt * 90 + j) * 5;
      const px = Math.cos(tt) * (rx + w), py = Math.sin(tt) * (ry + w); const sx = Math.sign(px) * Math.min(Math.abs(px) * 1.25, rx + w), sy = Math.sign(py) * Math.min(Math.abs(py) * 1.6, ry + w);
      i ? ctx.lineTo(sx, sy) : ctx.moveTo(sx, sy); } ctx.closePath(); ctx.stroke(); }
    ctx.lineWidth = 8; ctx.strokeRect(-W / 2 + 14, -H / 2 + 14, W - 28, H - 28);
    ctx.fillStyle = '#2f6a4a'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.font = `800 ${W * 0.05}px ${HAHM}`; ctx.fillText(it.head || 'STOCK CERTIFICATE', 0, -H * 0.3);
    if (it.sub) { ctx.font = `600 ${W * 0.034}px ${HAHM}`; ctx.fillText(it.sub, 0, -H * 0.18); }
    // 주식 수 (가운데 큰 숫자)
    const s = v.toLocaleString('en-US') + (it.unit == null ? ' SHARES' : it.unit);
    let fs = W * 0.11; ctx.font = `900 ${fs}px ${HAHM}`; let tw = ctx.measureText(s).width; if (tw > W * 0.82) { fs *= W * 0.82 / tw; ctx.font = `900 ${fs}px ${HAHM}`; tw = W * 0.82; }
    ctx.fillStyle = u > 0 && u < 1 ? '#b8261e' : '#1f3a2a'; ctx.fillText(s, 0, H * 0.05);
    recText(ctx, -tw / 2, H * 0.05 - fs * 0.6, tw / 2, H * 0.05 + fs * 0.6, 'wt_cert');
    // 도장 (둥근 인장)
    ctx.save(); ctx.translate(W * 0.34, H * 0.28); ctx.rotate(-0.2); ctx.strokeStyle = 'rgba(184,38,30,0.8)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, W * 0.07, 0, Math.PI * 2); ctx.stroke();
    ctx.beginPath(); ctx.arc(0, 0, W * 0.05, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
    ctx.restore();
  }, 0.01);

  // ============================================================ wt_receipt — 영수증 {items:[{shop, amt, t}], w}
  RAW('wt_receipt', (ctx, it, k, age, info) => {
    const W = it.w || 380, items = it.items || [];
    items.forEach((rc, i) => {
      const T = rc.t == null ? i * 0.35 : at(info, rc.t), kk = eo(seg(age, T, T + 0.45)); if (kk <= 0) return;
      const H = W * 1.5, x = (i - (items.length - 1) / 2) * W * 0.78, y = -(1 - kk) * 500, rot = (i % 2 ? 0.08 : -0.07) + (1 - kk) * 0.3;
      ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha *= clamp(kk * 2);
      ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.3)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 10; ctx.fillStyle = '#fbfbf7';
      ctx.beginPath(); ctx.moveTo(-W / 2, -H / 2); ctx.lineTo(W / 2, -H / 2); for (let z = 0; z <= 12; z++) ctx.lineTo(W / 2 - z * W / 12, H / 2 + (z % 2 ? -12 : 0)); ctx.closePath(); ctx.fill(); ctx.restore();
      ctx.fillStyle = OUT; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.font = `800 ${W * 0.12}px ${SANS}`; ctx.fillText(rc.shop, 0, -H * 0.36);
      ctx.fillStyle = '#9a968a'; for (let j = 0; j < 6; j++) ctx.fillRect(-W * 0.38, -H * 0.2 + j * H * 0.07, W * (0.5 + (j * 37 % 30) / 100), 6);
      ctx.fillStyle = OUT; ctx.font = `900 ${W * 0.13}px ${SANS}`; ctx.fillText(rc.amt, 0, H * 0.34);
      recText(ctx, -W / 2, -H / 2, W / 2, H / 2, 'wt_receipt');
      ctx.restore();
    });
  }, 0.01);

  // ============================================================ wt_sign — 가게 간판 (같은 자리에서 뒤집혀 바뀜) {s, to, flip(t), w, h, bg, fg, bg2, fg2}
  RAW('wt_sign', (ctx, it, k, age, info) => {
    const W = it.w || 1100, H = it.h || 220, F = it.flip == null ? -1 : at(info, it.flip);
    const u = F < 0 ? 0 : seg(age, F, F + 0.5), back = u >= 0.5, sc = Math.abs(Math.cos(u * Math.PI));
    const s = back ? it.to : it.s, bg = back ? (it.bg2 || '#f2c14e') : (it.bg || '#b8261e'), fg = back ? (it.fg2 || '#1f2a44') : (it.fg || '#f6ecd0');
    ctx.save(); ctx.scale(1, Math.max(0.02, sc));
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12; box(ctx, -W / 2, -H / 2, W, H, 10, bg, 8); ctx.restore();
    let fs = H * 0.6; ctx.font = `900 ${fs}px ${it.font === 'sans' ? SANS : HAHM}`; let tw = ctx.measureText(s).width; if (tw > W * 0.88) { fs *= W * 0.88 / tw; ctx.font = `900 ${fs}px ${it.font === 'sans' ? SANS : HAHM}`; tw = W * 0.88; }
    ctx.fillStyle = fg; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(s, 0, 6);
    ctx.restore();
    if (s) recText(ctx, -W / 2, -H / 2, W / 2, H / 2, 'wt_sign');   // 글 없는 판(글 받침)은 겹침 대상 아님
  }, 0.01);

  // ============================================================ wt_shelf — 높은 진열대 + 사다리 (올려다본 구도) {w, h}
  RAW('wt_shelf', (ctx, it, k, age, info) => {
    const W = it.w || 1500, H = it.h || 900, r = M.rng(23);
    ctx.save();
    for (let s = 0; s < 6; s++) {                                     // 칸 (위로 갈수록 좁아짐 = 올려다봄)
      const y = H / 2 - s * H / 6, w = W * (1 - s * 0.045);
      ctx.fillStyle = '#d8dcd4'; ctx.fillRect(-w / 2, y - 14, w, 14); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.strokeRect(-w / 2, y - 14, w, 14);
      for (let b = 0; b < 12; b++) { const bw = w / 12, bx = -w / 2 + b * bw + 6, bh = H / 6 * (0.55 + r() * 0.3);
        ctx.fillStyle = ['#c8302a', '#2f5d8a', '#e3a53a', '#3a8a5a', '#f2efe6'][Math.floor(r() * 5)]; ctx.fillRect(bx, y - 14 - bh, bw - 12, bh); ctx.lineWidth = 3; ctx.strokeRect(bx, y - 14 - bh, bw - 12, bh); }
    }
    ctx.strokeStyle = '#7a7d76'; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(-W / 2, H / 2); ctx.lineTo(-W * 0.36, -H / 2); ctx.moveTo(W / 2, H / 2); ctx.lineTo(W * 0.36, -H / 2); ctx.stroke();
    if (it.ladder !== false) {                                        // 사다리 (오른쪽, 살짝 흔들림)
      ctx.save(); ctx.translate(W * 0.28, H * 0.5); ctx.rotate(-0.12 + Math.sin(age * 1.3) * 0.01);
      ctx.strokeStyle = '#b8862a'; ctx.lineWidth = 14; ctx.beginPath(); ctx.moveTo(-60, 0); ctx.lineTo(-30, -H * 0.8); ctx.moveTo(60, 0); ctx.lineTo(30, -H * 0.8); ctx.stroke();
      ctx.lineWidth = 10; for (let i = 1; i < 8; i++) { const yy = -i * H * 0.1, k2 = i / 8; ctx.beginPath(); ctx.moveTo(-60 + 30 * k2, yy); ctx.lineTo(60 - 30 * k2, yy); ctx.stroke(); }
      ctx.restore();
    }
    ctx.restore();
  }, 0.01);
  // ============================================================ wt_radius — 창고 하나 + 트럭 하루 거리 원 + 그 안에만 늘어나는 매장 점 {r, go, dots, t1}
  RAW('wt_radius', (ctx, it, k, age, info) => {
    const R = it.r || 360, T = it.go == null ? 0.3 : at(info, it.go), kk = eo(seg(age, T, T + 1.6)), r = M.rng(17), n = it.dots || 22;
    ctx.save();
    ctx.fillStyle = 'rgba(31,106,58,0.10)'; ctx.beginPath(); ctx.arc(0, 0, R * kk, 0, Math.PI * 2); ctx.fill();
    ctx.setLineDash([18, 12]); ctx.lineWidth = 6; ctx.strokeStyle = '#1f6a3a'; ctx.beginPath(); ctx.arc(0, 0, R * kk, 0, Math.PI * 2); ctx.stroke(); ctx.setLineDash([]);
    const D = at(info, it.t1 == null ? 1.2 : it.t1);
    for (let i = 0; i < n; i++) {                                     // 매장 점: 원 안에서 차례로
      const a = r() * Math.PI * 2, d = (0.25 + 0.7 * Math.sqrt(r())) * R, x = Math.cos(a) * d, y = Math.sin(a) * d * 0.8;
      const s = eo(seg(age, D + i * 0.18, D + i * 0.18 + 0.4)); if (s <= 0) continue;
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); box(ctx, -18, -18, 36, 36, 6, '#1f4fb3', 4); ctx.restore();
    }
    // 트럭 (원 둘레를 돎)
    const ta = age * 0.9, tx = Math.cos(ta) * R * 0.62 * kk, ty = Math.sin(ta) * R * 0.5 * kk;
    ctx.save(); ctx.translate(tx, ty); ctx.rotate(ta + Math.PI / 2); box(ctx, -34, -16, 50, 32, 4, '#f3efe6', 4); box(ctx, 16, -14, 22, 28, 4, '#c8302a', 4); ctx.restore();
    // 창고 (가운데)
    box(ctx, -70, -46, 140, 92, 8, '#e3a53a', 6); ctx.fillStyle = OUT; ctx.beginPath(); ctx.moveTo(-80, -46); ctx.lineTo(0, -96); ctx.lineTo(80, -46); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#7a5a1a'; ctx.fillRect(-26, 0, 52, 46);
    if (it.label) { ctx.font = `800 ${it.labelSize || 48}px ${SANS}`; ctx.fillStyle = '#1f6a3a'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      const yy = -R - 50, lw = ctx.measureText(it.label).width;                // 원 바깥 위 + 바탕 (원 선이 글자를 긋지 않게)
      ctx.fillStyle = 'rgba(246,236,208,0.92)'; ctx.fillRect(-lw / 2 - 18, yy - 36, lw + 36, 72);
      ctx.fillStyle = '#1f6a3a'; ctx.fillText(it.label, 0, yy); recText(ctx, -lw / 2, yy - 30, lw / 2, yy + 30, 'wt_radius'); }
    ctx.restore();
  }, 0.01);

  // ============================================================ wt_sat — 위성 한 대 + 접시 + 매장에서 올라가는 빛 신호 {go, n}
  RAW('wt_sat', (ctx, it, k, age, info) => {
    const T = it.go == null ? 0.3 : at(info, it.go), n = it.n || 7, W = it.w || 1500, r = M.rng(9);
    ctx.save();
    const sx = Math.sin(age * 0.3) * 30, sy = -330;
    for (let i = 0; i < n; i++) {                                     // 매장(아래) → 위성 → 본사(오른쪽 아래)
      const x = -W / 2 + (i + 0.5) * W / n, y = 300 + (i % 2) * 30;
      box(ctx, x - 40, y - 30, 80, 60, 6, '#1f4fb3', 4);
      ctx.save(); ctx.translate(x, y - 46); ctx.rotate(-0.5); ctx.fillStyle = '#d8dcd4'; ctx.beginPath(); ctx.ellipse(0, 0, 26, 12, 0, 0, Math.PI * 2); ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = OUT; ctx.stroke(); ctx.restore();
      const ph = ((age - T) * 0.8 + r()) % 1; if (age > T) { const px = x + (sx - x) * ph, py = (y - 46) + (sy - (y - 46)) * ph;
        ctx.fillStyle = `rgba(120,220,255,${0.9 - ph * 0.5})`; ctx.beginPath(); ctx.arc(px, py, 9, 0, Math.PI * 2); ctx.fill(); }
      ctx.strokeStyle = 'rgba(120,220,255,0.25)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x, y - 46); ctx.lineTo(sx, sy); ctx.stroke();
    }
    ctx.save(); ctx.translate(sx, sy); ctx.rotate(Math.sin(age * 0.5) * 0.08);     // 위성
    box(ctx, -40, -30, 80, 60, 6, '#e3a53a', 5);
    [-1, 1].forEach((s) => { box(ctx, s * 60 - (s > 0 ? 0 : 140), -24, 140, 48, 4, '#2f5d8a', 4); ctx.strokeStyle = 'rgba(255,255,255,0.4)'; ctx.lineWidth = 2;
      for (let j = 1; j < 5; j++) { const xx = s * 60 - (s > 0 ? 0 : 140) + j * 28; ctx.beginPath(); ctx.moveTo(xx, -24); ctx.lineTo(xx, 24); ctx.stroke(); } });
    ctx.restore();
    ctx.restore();
  }, 0.01);
})();
