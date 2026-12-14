// scenes/paper_iceland.js — 종이 콜라주 롱폼 '아이슬란드' 편 그림
// X.I 아이콘: isl_cod(대구) · isl_pot(냄비) · isl_pan(프라이팬) · isl_ladle(국자) · isl_snow(눈송이)
// 조각 종류: isl_squares (나라 경제 1년치 = 파란 칸 1장 vs 은행 자산 = 빨간 칸 N장, 해마다 차오름) ·
//           isl_week (붕괴의 일주일 달력 — 날짜 종이가 차례로 붙음, 도장은 따로 stamp 조각) ·
//           isl_frost (얼어붙는 '동결' — 상자 가장자리부터 성에가 번짐) · isl_pots (냄비·프라이팬을 국자로 두드리는 시위)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, I = X.I, PI2 = Math.PI * 2;
  const def = (name, fn) => {
    I[name] = (ctx, x = 0, y = 0, s = 1, o = {}) => {
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { color: o.color || C.ink, width: o.width || 5 }); fn(ctx, o); ctx.restore();
    };
  };
  const fs = (c) => { c.fill(); c.stroke(); };
  const T = () => X.S.t || 0;
  const RED = '#e0383c', BLUE = '#23365e';

  // 대구: 옆에서 본 물고기 (o.fill 몸 색)
  def('isl_cod', (c, o) => {
    c.fillStyle = o.fill || '#cdbf97';
    c.beginPath(); c.moveTo(-96, 0);
    c.quadraticCurveTo(-62, -50, 18, -42); c.quadraticCurveTo(58, -34, 70, -8);
    c.lineTo(100, -42); c.lineTo(92, 0); c.lineTo(100, 42); c.lineTo(70, 8);
    c.quadraticCurveTo(58, 34, 18, 40); c.quadraticCurveTo(-62, 46, -96, 0); c.closePath(); fs(c);
    c.beginPath(); c.moveTo(-30, -44); c.lineTo(-16, -62); c.lineTo(2, -43); c.moveTo(8, -42); c.lineTo(24, -58); c.lineTo(40, -38); c.stroke();
    c.beginPath(); c.moveTo(-50, -28); c.quadraticCurveTo(-38, 0, -50, 26); c.stroke();
    c.beginPath(); c.moveTo(-86, 14); c.lineTo(-90, 30); c.stroke();
    c.fillStyle = BLUE; c.beginPath(); c.arc(-70, -9, 6, 0, PI2); c.fill();
    c.fillStyle = 'rgba(35,54,94,0.22)';
    [[-20, -14], [0, -6], [20, -18], [36, 4], [-6, 16], [16, 14], [44, -12]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 4.5, 0, PI2); c.fill(); });
  });
  // 냄비 (양손잡이)
  def('isl_pot', (c, o) => {
    c.fillStyle = o.fill || '#b9c3cd';
    c.beginPath(); c.moveTo(-82, -40); c.lineTo(82, -40); c.lineTo(72, 58); c.quadraticCurveTo(0, 82, -72, 58); c.closePath(); fs(c);
    c.fillStyle = '#dde3e8'; c.beginPath(); c.ellipse(0, -40, 82, 16, 0, 0, PI2); fs(c);
    c.beginPath(); c.moveTo(-82, -26); c.quadraticCurveTo(-116, -22, -106, -2); c.lineTo(-77, -4); c.stroke();
    c.beginPath(); c.moveTo(82, -26); c.quadraticCurveTo(116, -22, 106, -2); c.lineTo(77, -4); c.stroke();
    c.fillStyle = 'rgba(255,255,255,0.4)'; c.fillRect(-58, -22, 14, 66);
  });
  // 프라이팬 (위에서 비스듬히)
  def('isl_pan', (c, o) => {
    c.save(); c.lineWidth = 16; c.strokeStyle = '#3c2f25'; c.beginPath(); c.moveTo(60, 14); c.lineTo(160, 40); c.stroke(); c.restore();
    c.fillStyle = o.fill || '#59626e'; c.beginPath(); c.ellipse(0, 0, 80, 64, 0, 0, PI2); fs(c);
    c.fillStyle = '#7c8693'; c.beginPath(); c.ellipse(0, -4, 60, 46, 0, 0, PI2); c.fill();
    c.fillStyle = 'rgba(255,255,255,0.25)'; c.beginPath(); c.ellipse(-20, -18, 22, 10, -0.4, 0, PI2); c.fill();
  });
  // 국자: (0,0) = 손잡이 끝, +x 쪽으로 뻗어 끝에 오목한 머리
  def('isl_ladle', (c, o) => {
    c.save(); c.lineWidth = 10; c.strokeStyle = o.handle || '#8a6a45'; c.beginPath(); c.moveTo(0, 0); c.lineTo(120, 0); c.stroke(); c.restore();
    c.fillStyle = o.fill || '#c9d1d8'; c.beginPath(); c.ellipse(142, 0, 26, 20, 0, 0, PI2); fs(c);
  });
  // 눈송이 (동결)
  def('isl_snow', (c, o) => {
    c.save(); c.strokeStyle = o.color || '#6fa8dc'; c.lineWidth = o.width || 9; c.lineCap = 'round';
    for (let i = 0; i < 6; i++) {
      c.save(); c.rotate(i * Math.PI / 3); c.beginPath();
      c.moveTo(0, 0); c.lineTo(0, -92); c.moveTo(0, -50); c.lineTo(-24, -72); c.moveTo(0, -50); c.lineTo(24, -72);
      c.moveTo(0, -76); c.lineTo(-14, -92); c.moveTo(0, -76); c.lineTo(14, -92); c.stroke(); c.restore();
    }
    c.restore();
  });

  // ---------------------------------------------------------------- 나라 경제 1년치 vs 은행 자산 (칸 세기)
  // it.steps [[위에 쓸 글(연도), 배수, 시각(cue|초)]…] — 그 시각마다 빨간 칸이 배수만큼 차오름 (마지막 칸은 일부만, 물결)
  // it.sq 칸 크기 · it.cols 한 줄 칸 수 · it.label 오른쪽 위 글 · it.base 파란 칸 아래 글 · it.inner 파란 칸 안 글 · it.dec 배수 소수 자리 · it.from0 첫 단계가 몇 배에서 세기 시작하나
  X.D.isl_squares = (ctx, it, k, age, info) => {
    const sq = it.sq || 170, gap = 14, cols = it.cols || 5, steps = it.steps || [];
    const maxV = Math.max(1, Math.ceil(Math.max(...steps.map((s) => s[1]))));
    const rows = Math.ceil(maxV / cols), GW = cols * (sq + gap) - gap, GH = rows * (sq + gap) - gap;
    const TW = sq + 150 + GW, x0 = -TW / 2, gx = x0 + sq + 150, gy = -GH / 2;
    let v = 0, lab = '';
    steps.forEach(([l, val, tm], i) => {
      const a = age - info.at(tm);
      if (a >= 0) { const p = i ? steps[i - 1][1] : (it.from0 || 0); v = p + (val - p) * M.ease.outCubic(M.clamp(a / 0.8)); lab = l; }
    });
    // 파란 칸 = 나라 경제(GDP) 1년치
    X.slap(ctx, x0 + sq / 2, gy + sq / 2, M.clamp(age / 0.35), () => {
      X.shadowed(ctx, () => { ctx.fillStyle = BLUE; ctx.fillRect(-sq / 2, -sq / 2, sq, sq); }, { blur: 12, lift: 6 });
      X.text(ctx, it.inner || 'GDP', 0, sq * 0.11, { font: 'serif', size: sq * (it.innerSize || 0.3), color: '#ffffff', maxW: sq * 0.9 });
    }, { seed: 61 });
    X.text(ctx, it.base || '나라 경제 1년치', x0 + sq / 2, gy + sq + 56, { font: 'hand', size: 44, color: C.ink });
    X.text(ctx, '×', x0 + sq + 75, 22, { font: 'serif', size: 90, color: '#7b7466' });
    // 빈 칸 틀 + 빨간 칸 (아래부터 차오름)
    ctx.save(); X.ink(ctx, { color: 'rgba(35,54,94,0.85)', width: 6 }); ctx.strokeRect(gx - 12, gy - 12, GW + 24, GH + 24); ctx.restore();
    for (let i = 0; i < rows * cols; i++) {
      const x = gx + (i % cols) * (sq + gap), y = gy + Math.floor(i / cols) * (sq + gap);
      ctx.save(); ctx.setLineDash([10, 8]); X.ink(ctx, { color: 'rgba(35,54,94,0.35)', width: 3 }); ctx.strokeRect(x, y, sq, sq); ctx.restore();
      const f = M.clamp(v - i);
      if (f <= 0 || i >= maxV) continue;
      const top = y + sq * (1 - f), wave = f < 1 ? 7 : 0;
      ctx.save(); ctx.beginPath(); ctx.rect(x, y, sq, sq); ctx.clip();
      ctx.fillStyle = 'rgba(224,56,60,0.88)'; ctx.beginPath(); ctx.moveTo(x, y + sq);
      for (let s = 0; s <= 12; s++) ctx.lineTo(x + (sq * s) / 12, top + Math.sin(T() * 5 + s * 0.9 + i) * wave);
      ctx.lineTo(x + sq, y + sq); ctx.closePath(); ctx.fill(); ctx.restore();
      if (f >= 1) { X.ink(ctx, { color: '#9e1f22', width: 4 }); ctx.strokeRect(x, y, sq, sq); }
    }
    if (it.label) X.text(ctx, it.label, gx, gy - 46, { font: 'hand', size: 48, color: C.ink, align: 'left' });
    if (lab) {
      X.text(ctx, `${v.toFixed(it.dec == null ? 1 : it.dec)}배`, gx + GW + 12, gy - 40, { font: 'serif', size: 104, color: RED, align: 'right', stroke: 'rgba(251,248,241,0.9)' });
      X.text(ctx, lab, gx + GW - 300, gy - 46, { font: 'hand', size: 50, color: '#7b7466', align: 'right' });
    }
  };
  X.SELF.isl_squares = 0.5;

  // ---------------------------------------------------------------- 붕괴의 일주일 달력
  // it.days [[위 띠 글(달), 날짜, 요일, 시각(cue|초|null=차례로), 빨강?]…] · it.cw/ch 종이 크기 · it.gap
  X.D.isl_week = (ctx, it, k, age, info) => {
    const days = it.days || [], cw = it.cw || 250, ch = it.ch || 230, gap = it.gap == null ? 34 : it.gap;
    const W = days.length * (cw + gap) - gap;
    days.forEach(([mon, d, wd, tm, hot], i) => {
      const a = age - (tm == null ? i * 0.18 : info.at(tm));
      if (a < 0) return;
      const x = -W / 2 + i * (cw + gap) + cw / 2;
      X.slap(ctx, x, 0, M.clamp(a / 0.35), () => {
        X.shadowed(ctx, () => { ctx.fillStyle = '#fbf8f1'; ctx.fillRect(-cw / 2, -ch / 2, cw, ch); }, { blur: 14, lift: 6 });
        ctx.fillStyle = hot ? RED : BLUE; ctx.fillRect(-cw / 2, -ch / 2, cw, 54);
        ctx.fillStyle = '#c9c2b2'; [-cw / 4, cw / 4].forEach((rx) => { ctx.beginPath(); ctx.arc(rx, -ch / 2, 10, 0, PI2); ctx.fill(); });
        X.text(ctx, mon, 0, -ch / 2 + 40, { font: 'sans', size: 32, color: '#ffffff' });
        X.text(ctx, String(d), 0, 46, { font: 'serif', size: 108, color: hot ? RED : C.ink });
        X.text(ctx, wd, 0, ch / 2 - 18, { font: 'hand', size: 40, color: '#7b7466' });
      }, { seed: 50 + i, rot: i % 2 ? 0.025 : -0.02 });
    });
  };
  X.SELF.isl_week = 1.0;

  // ---------------------------------------------------------------- 얼어붙는 '동결'
  // it.w×it.h 상자 (가운데 0,0) 위로 가장자리부터 성에가 번짐. it.at = 시작(cue|초) · it.dur 다 얼기까지 · it.n 성에 줄기 수
  const branch = (ctx, x, y, a, L, depth, r) => {
    const x1 = x + Math.cos(a) * L, y1 = y + Math.sin(a) * L;
    if (L > 1.5) { ctx.lineWidth = 1.2 + depth * 1.3; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x1, y1); ctx.stroke(); }
    if (depth <= 0) return;
    for (let j = 1; j <= 3; j++) {                                   // 난수는 늘 같은 순서로 (길이와 무관) → 매 프레임 같은 모양
      const f = j / 4, s = (j % 2 ? 1 : -1) * (0.75 + r() * 0.35);
      branch(ctx, x + (x1 - x) * f, y + (y1 - y) * f, a + s, L * 0.4, depth - 1, r);
    }
  };
  X.D.isl_frost = (ctx, it, k, age, info) => {
    const w = it.w || 900, h = it.h || 560, st = it.at == null ? 0 : info.at(it.at), p = M.clamp((age - st) / (it.dur || 2.2));
    if (p <= 0) return;
    const e = M.ease.outCubic(p);
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    const g = ctx.createRadialGradient(0, 0, Math.min(w, h) * 0.12, 0, 0, Math.max(w, h) * 0.72);
    g.addColorStop(0, `rgba(205,230,250,${0.12 * e})`); g.addColorStop(1, `rgba(160,205,242,${0.62 * e})`);
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    const r = M.rng(it.seed || 7), N = it.n || 28;
    ctx.strokeStyle = 'rgba(255,255,255,0.92)'; ctx.lineCap = 'round';
    for (let i = 0; i < N; i++) {
      const side = i % 4, tp = r(), jit = (r() - 0.5) * 0.9, len = 0.22 + r() * 0.34;
      const [x0, y0, a0] = [[-w / 2 + tp * w, -h / 2, Math.PI / 2], [w / 2, -h / 2 + tp * h, Math.PI], [-w / 2 + tp * w, h / 2, -Math.PI / 2], [-w / 2, -h / 2 + tp * h, 0]][side];
      branch(ctx, x0, y0, a0 + jit, len * Math.min(w, h) * e, 3, r);
    }
    ctx.restore();
    ctx.save(); ctx.globalAlpha *= e; X.ink(ctx, { color: 'rgba(111,168,220,0.9)', width: 8 }); ctx.strokeRect(-w / 2, -h / 2, w, h); ctx.restore();
  };
  X.SELF.isl_frost = 0.3;

  // ---------------------------------------------------------------- 냄비 시위 (부사할다비틀링긴 = 주방용품 혁명)
  // it.n 냄비 수 · it.sp 간격 · it.bpm 두드리는 빠르기 · it.ps 냄비 크기(it.sc 는 조각 전체 크기라 쓰지 않음) · it.pan0 첫째를 프라이팬으로 — 국자가 올라갔다 내리치면 '쾅' 선이 튐
  X.D.isl_pots = (ctx, it, k, age) => {
    const n = it.n || 5, sp = it.sp || 300, beat = 60 / (it.bpm || 126), sc = it.ps || 1.1, words = it.words || ['쾅!', '탕!', '땡!'];
    for (let i = 0; i < n; i++) {
      const x = (i - (n - 1) / 2) * sp, y = (i % 2) * 46, ph = ((age + 10) / beat + i * 0.41) % 1;
      const hit = ph < 0.16, lift = hit ? 0 : Math.sin(((ph - 0.16) / 0.84) * Math.PI);
      const pan = i % 2 === (it.pan0 ? 0 : 1);                      // it.pan0 = 첫째가 프라이팬
      ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); X.boil(ctx, 70 + i, 0.8);
      if (hit) ctx.translate(0, 4);
      (pan ? I.isl_pan : I.isl_pot)(ctx, 0, 0, 1, {});
      const tx = pan ? -6 : 8, ty = pan ? -40 : -52;                 // 국자가 내리치는 곳
      ctx.save(); ctx.translate(tx + 110, ty - 90); ctx.rotate(Math.atan2(90, -110) + 1.0 * lift);   // 손 = 회전 축, 들면 왼쪽 위로
      I.isl_ladle(ctx, 0, 0, 1, {}); ctx.restore();
      if (hit) {
        const a = 1 - ph / 0.16;
        ctx.save(); ctx.globalAlpha *= a; X.ink(ctx, { color: RED, width: 6 });
        for (let j = 0; j < 7; j++) {
          const an = -Math.PI + (j / 6) * Math.PI, r0 = 70, r1 = 70 + 46 * (1 - a * 0.4);
          ctx.beginPath(); ctx.moveTo(tx + Math.cos(an) * r0, ty + Math.sin(an) * r0 * 0.7); ctx.lineTo(tx + Math.cos(an) * r1, ty + Math.sin(an) * r1 * 0.7); ctx.stroke();
        }
        X.text(ctx, words[i % words.length], tx - 40, ty - 128, { font: 'hand', size: 56, color: RED, stroke: 'rgba(251,248,241,0.9)' });
        ctx.restore();
      }
      ctx.restore();
    }
  };
  X.SELF.isl_pots = 0.4;
})();
