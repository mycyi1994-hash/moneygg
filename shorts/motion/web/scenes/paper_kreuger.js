// scenes/paper_kreuger.js — 실사 다큐 '성냥왕 크뤼게르' 편 전용 조각 (X.D.kr_*)
//   kr_bonds : 위조 이탈리아 국채 더미 — 한 장씩 툭툭 쌓이고(n 장, rate 장/초), 맨 위 장엔 번호·서명 칸이 비어 있다가
//              sign(cue)에 서툰 서명이 그려지고 stamp(cue)에 빨간 '위조' 도장. 다시 짠 화면 (AP 1932.4.18: 서명·번호 없는 양식)
//   kr_match : 성냥 한 개비 — strike(cue)에 머리에 불이 붙어 일렁이고, burn(초) 동안 타들어 감 (빛이 둘레를 밝힘)
//   kr_clock : 벽시계 — h0 'HH:MM' → h1 'HH:MM' 을 a0~a1(초|cue) 동안 바늘이 돌아감, 아래 글(label)
'use strict';
(() => {
  const X = M.PAPER;
  const seg = M.seg, eo = M.ease.outCubic, eb = M.ease.outBack;
  const RED = '#c4161c', INK = '#2a2620', PAPER = '#ece4cf';
  const when = (info, v) => (v == null ? 0 : typeof v === 'number' ? v : info.at(v));
  const rnd = (i) => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

  // 국채 한 장 (가로 w, 세로 h, 가운데 기준)
  function bond(ctx, w, h, o) {
    X.shadowed(ctx, () => { ctx.fillStyle = PAPER; ctx.fillRect(-w / 2, -h / 2, w, h); }, { blur: 18, lift: 6, shadow: 'rgba(0,0,0,0.55)' });
    const g = ctx.createRadialGradient(0, 0, h * 0.1, 0, 0, w * 0.7);
    g.addColorStop(0, 'rgba(255,250,235,0.0)'); g.addColorStop(1, 'rgba(120,96,60,0.22)');
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.strokeStyle = '#6d5a3a'; ctx.lineWidth = 3; ctx.strokeRect(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24);
    ctx.lineWidth = 1.2; ctx.strokeRect(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40);
    ctx.save(); ctx.strokeStyle = 'rgba(109,90,58,0.55)'; ctx.lineWidth = 1;              // 기요셰 무늬 (테두리 띠)
    for (let k = 0; k < 3; k++) {
      ctx.beginPath();
      for (let x = -w / 2 + 24; x <= w / 2 - 24; x += 4) { const yy = -h / 2 + 30 + Math.sin(x * 0.09 + k * 2.1) * 5; x === -w / 2 + 24 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); }
      for (let x = w / 2 - 24; x >= -w / 2 + 24; x -= 4) { const yy = h / 2 - 30 + Math.sin(x * 0.09 + k * 2.1) * 5; ctx.lineTo(x, yy); }
      ctx.stroke();
    }
    ctx.restore();
    ctx.save(); ctx.strokeStyle = 'rgba(109,90,58,0.35)'; ctx.lineWidth = 1;              // 가운데 장미 무늬
    for (let k = 0; k < 18; k++) { ctx.beginPath(); ctx.ellipse(0, 6, h * 0.36, h * 0.12, k * Math.PI / 18, 0, Math.PI * 2); ctx.stroke(); }
    ctx.restore();
    X.text(ctx, 'ITALIAN GOVERNMENT', 0, -h / 2 + 70, { font: 'serif', size: 30, weight: 800, color: INK });
    X.text(ctx, 'TREASURY BOND', 0, -h / 2 + 108, { font: 'serif', size: 24, weight: 700, color: '#4a3f2e' });
    X.text(ctx, '£500,000', 0, 18, { font: 'serif', size: 64, weight: 900, color: '#3a2f20' });
    X.text(ctx, 'No.', -w / 2 + 70, h / 2 - 58, { font: 'serif', size: 24, weight: 700, color: INK, align: 'left' });
    ctx.fillStyle = 'rgba(42,38,32,0.6)'; ctx.fillRect(-w / 2 + 112, h / 2 - 52, 120, 2);
    ctx.fillRect(w / 2 - 270, h / 2 - 52, 200, 2);
    X.text(ctx, 'signed', w / 2 - 170, h / 2 - 34, { font: 'serif', size: 18, weight: 600, color: '#6b604e' });
    if (o.sign > 0) {                                                       // 서툰 서명: 떨리는 펜선이 왼→오로 그려짐
      ctx.save(); ctx.strokeStyle = '#1c2a52'; ctx.lineWidth = 3; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.beginPath(); const x0 = w / 2 - 262, x1 = w / 2 - 74, n = 46, m = Math.max(2, Math.round(n * o.sign));
      for (let i = 0; i < m; i++) {
        const u = i / (n - 1), x = x0 + (x1 - x0) * u;
        const y = h / 2 - 62 + Math.sin(u * 19) * 9 * (0.6 + 0.4 * Math.sin(u * 5)) + (rnd(i) - 0.5) * 5;
        i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
      }
      ctx.stroke(); ctx.restore();
    }
  }

  X.D.kr_bonds = (ctx, it, k, age, info) => {
    const W = it.w || 640, H = it.h || 400, N = it.n || 42, rate = it.rate || 9;
    const shown = Math.min(N, Math.floor(Math.max(0, age) * rate) + 1);
    for (let i = 0; i < shown; i++) {                                       // 아래 장부터 (조금씩 어긋나게)
      const a = age - i / rate, e = eo(seg(a, 0, 0.28));
      const top = i === shown - 1;
      ctx.save();
      const dx = (rnd(i + 3) - 0.5) * 70, dy = (rnd(i + 7) - 0.5) * 50 - i * 1.2, r = (rnd(i + 11) - 0.5) * 0.22;
      ctx.translate(dx * e, dy * e - (1 - e) * 120); ctx.rotate(r * e);
      ctx.globalAlpha *= Math.min(1, e * 1.6);
      bond(ctx, W, H, { sign: top ? eo(seg(age - when(info, it.sign != null ? it.sign : 1e9), 0, 1.1)) : 1 });
      ctx.restore();
    }
    if (it.stamp != null) {                                                 // 빨간 도장 '위조'
      const a = age - when(info, it.stamp);
      if (a > 0) {
        const sc = 1.9 - 0.9 * eb(seg(a, 0, 0.35));
        ctx.save(); ctx.translate(it.sx || 120, it.sy || -20); ctx.rotate(-0.18); ctx.scale(sc, sc); ctx.globalAlpha *= Math.min(1, a * 5);
        ctx.strokeStyle = RED; ctx.lineWidth = 9; ctx.strokeRect(-190, -62, 380, 124);
        X.text(ctx, it.stampText || '위조', 0, 26, { font: 'sans', size: 92, weight: 900, color: RED });
        ctx.restore();
      }
    }
  };
  X.SELF.kr_bonds = 0.6;

  // 불꽃 (성냥 머리 위): 겹친 타원 + 일렁임
  function flame(ctx, x, y, s, t, k) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k);
    ctx.globalCompositeOperation = 'lighter';
    const L = [[80, 'rgba(255,120,30,0.35)'], [58, 'rgba(255,170,60,0.55)'], [36, 'rgba(255,230,150,0.85)']];
    L.forEach(([r, c], j) => {
      const f = 1 + 0.08 * Math.sin(t * 17 + j) + 0.05 * Math.sin(t * 29 + j * 2);
      ctx.fillStyle = c; ctx.beginPath();
      ctx.moveTo(0, -r * 2.1 * f);
      ctx.bezierCurveTo(r * 0.9, -r * 1.2, r * 0.75 * f, r * 0.25, 0, r * 0.42);
      ctx.bezierCurveTo(-r * 0.75 * f, r * 0.25, -r * 0.9, -r * 1.2, 0, -r * 2.1 * f);
      ctx.fill();
    });
    ctx.restore();
  }

  X.D.kr_match = (ctx, it, k, age, info) => {
    const L = it.len || 620, burn = it.burn || 30, st = when(info, it.strike != null ? it.strike : 0.3), a = age - st;
    const used = a > 0 ? Math.min(0.85, a / burn) : 0, len = L * (1 - used);
    ctx.save(); ctx.rotate(it.tilt != null ? it.tilt : -0.5);
    if (a > 0) {                                                            // 둘레를 밝히는 빛
      const gl = Math.min(1, a * 3) * (it.glow != null ? it.glow : 1);
      const g = ctx.createRadialGradient(0, -len / 2, 10, 0, -len / 2, 520);
      g.addColorStop(0, `rgba(255,170,70,${0.32 * gl})`); g.addColorStop(1, 'rgba(255,170,70,0)');
      ctx.fillStyle = g; ctx.fillRect(-560, -len / 2 - 560, 1120, 1120);
    }
    const sw = it.wid || 30;                                                // 나무 막대 (탄 부분은 검게)
    ctx.fillStyle = '#d7b480'; ctx.fillRect(-sw / 2, -len / 2 + 30, sw, len - 30);
    ctx.fillStyle = 'rgba(120,80,30,0.35)'; ctx.fillRect(-sw / 2, -len / 2 + 30, sw * 0.3, len - 30);
    if (a > 0) { ctx.fillStyle = '#2b2118'; ctx.fillRect(-sw / 2, -len / 2 + 30, sw, Math.min(90, 18 + a * 12)); }
    ctx.fillStyle = a > 0 ? '#3a2418' : '#b3121f';                          // 머리
    ctx.beginPath(); ctx.ellipse(0, -len / 2 + 20, sw * 0.95, sw * 1.35, 0, 0, Math.PI * 2); ctx.fill();
    if (a > 0) {
      const k2 = Math.min(1, a * 4) * (a < 0.18 ? 1.6 : 1);                 // 확 붙었다가 가라앉음
      flame(ctx, 0, -len / 2 + 6, (it.fs || 1) * 0.9, age, k2);
      ctx.save(); ctx.globalAlpha *= 0.25; ctx.strokeStyle = '#cfc6b8'; ctx.lineWidth = 3;   // 연기
      for (let j = 0; j < 3; j++) {
        ctx.beginPath(); const ph = age * 0.8 + j * 2;
        for (let i = 0; i < 30; i++) { const yy = -len / 2 - 150 - i * 12, xx = Math.sin(i * 0.25 + ph) * (8 + i * 1.2); i ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); }
        ctx.stroke();
      }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.kr_match = 0.5;

  const hm = (s) => { const [h, m] = String(s).split(':').map(Number); return (h % 12) * 60 + m; };
  X.D.kr_clock = (ctx, it, k, age, info) => {
    const R = it.r || 220, t0 = when(info, it.a0 != null ? it.a0 : 0), t1 = when(info, it.a1 != null ? it.a1 : 2);
    const m0 = hm(it.h0 || '10:00'), m1 = hm(it.h1 || '10:36');
    const u = M.ease.inOutSine(seg(age, t0, t1)), mins = m0 + (m1 - m0) * u;
    const e = eo(seg(age, 0, 0.5));
    ctx.save(); ctx.scale(0.9 + 0.1 * e, 0.9 + 0.1 * e); ctx.globalAlpha *= e;
    X.shadowed(ctx, () => { ctx.fillStyle = '#efe8d8'; ctx.beginPath(); ctx.arc(0, 0, R, 0, Math.PI * 2); ctx.fill(); }, { blur: 40, lift: 12, shadow: 'rgba(0,0,0,0.7)' });
    ctx.strokeStyle = '#3b3328'; ctx.lineWidth = 12; ctx.beginPath(); ctx.arc(0, 0, R - 6, 0, Math.PI * 2); ctx.stroke();
    const RN = ['XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];
    for (let i = 0; i < 60; i++) {
      const an = i / 60 * Math.PI * 2 - Math.PI / 2, big = i % 5 === 0;
      ctx.strokeStyle = '#3b3328'; ctx.lineWidth = big ? 5 : 2; ctx.beginPath();
      ctx.moveTo(Math.cos(an) * (R - 22), Math.sin(an) * (R - 22)); ctx.lineTo(Math.cos(an) * (R - (big ? 46 : 32)), Math.sin(an) * (R - (big ? 46 : 32))); ctx.stroke();
      if (big) X.text(ctx, RN[i / 5], Math.cos(an) * (R - 82), Math.sin(an) * (R - 82) + 12, { font: 'serif', size: R * 0.15, weight: 700, color: '#3b3328' });
    }
    const ha = (mins / 720) * Math.PI * 2 - Math.PI / 2, ma = ((mins % 60) / 60) * Math.PI * 2 - Math.PI / 2;
    ctx.lineCap = 'round';
    ctx.strokeStyle = '#1d1a16'; ctx.lineWidth = 14; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(ha) * R * 0.5, Math.sin(ha) * R * 0.5); ctx.stroke();
    ctx.strokeStyle = it.hot && u >= 1 ? RED : '#1d1a16'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(ma) * R * 0.78, Math.sin(ma) * R * 0.78); ctx.stroke();
    const sa = age * Math.PI * 2 / 6 - Math.PI / 2;                          // 초침 (6초에 한 바퀴 — 시간이 흐르는 느낌)
    ctx.strokeStyle = RED; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-Math.cos(sa) * 30, -Math.sin(sa) * 30); ctx.lineTo(Math.cos(sa) * R * 0.85, Math.sin(sa) * R * 0.85); ctx.stroke();
    ctx.fillStyle = '#1d1a16'; ctx.beginPath(); ctx.arc(0, 0, 14, 0, Math.PI * 2); ctx.fill();
    const hh = Math.floor(mins / 60) || 12, mm = Math.floor(mins % 60);
    if (it.digital !== false) X.text(ctx, `${hh}:${String(mm).padStart(2, '0')}`, 0, R + 92, { font: 'sans', size: 72, weight: 800, color: it.hot && u >= 1 ? '#ff6b6e' : '#ffffff', stroke: 'rgba(0,0,0,0.6)' });
    if (it.label) X.text(ctx, it.label, 0, R + 160, { font: 'sans', size: 40, weight: 600, color: '#c9ccd3' });
    ctx.restore();
  };
  X.SELF.kr_clock = 0.5;
})();
