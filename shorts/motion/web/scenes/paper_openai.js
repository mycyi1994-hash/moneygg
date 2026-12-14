// scenes/paper_openai.js — only-AI 1편 '오픈AI · 스타게이트' 그림
// X.I 아이콘: oa_chip(칩) · oa_gpu(그래픽카드) · oa_bolt(번개) · oa_dc(데이터센터 건물) · oa_pylon(송전탑) · oa_turbine(가스 발전기)
//            oa_fridge(냉장고) · oa_bike(자전거) · oa_robot(에이전트 로봇) · oa_head(사람 머리) · oa_books(책 더미) · oa_knob(손잡이 하나)
// 조각 종류: oa_phone(휴대폰 자판 '다음 낱말 추천') · oa_knobs(손잡이 세 개) · oa_stairs(10배 계단) · oa_bldg(건물 8동이 차오름) ·
//           oa_cycle(돈이 도는 원) · oa_board(이사회 자리) · oa_era(시대 띠: 연구 → 규모 → 다시 연구)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, I = X.I, PI2 = Math.PI * 2;
  const def = (name, fn) => {
    I[name] = (ctx, x = 0, y = 0, s = 1, o = {}) => {
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { color: o.color || C.ink, width: o.width || 5 }); fn(ctx, o); ctx.restore();
    };
  };
  const fs = (c) => { c.fill(); c.stroke(); };
  const RED = '#8a373a', NAVY = '#284161', YEL = '#e1c870', PAPER = '#fbf8f1', GRAY = '#7b7466';
  const rr = (c, x, y, w, h, r) => { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r);
    c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); };
  const at = (info, v, d = 0) => (v == null ? d : info.at(v));

  // ---------------------------------------------------------------- 아이콘
  def('oa_chip', (c, o) => {
    c.fillStyle = o.fill || '#3b4a5e'; rr(c, -60, -60, 120, 120, 10); fs(c);
    c.fillStyle = '#c9b27c'; rr(c, -30, -30, 60, 60, 6); fs(c);
    for (let i = -45; i <= 45; i += 18) {
      [[i, -60, i, -80], [i, 60, i, 80], [-60, i, -80, i], [60, i, 80, i]].forEach(([a, b, d, e]) => { c.beginPath(); c.moveTo(a, b); c.lineTo(d, e); c.stroke(); });
    }
  });
  def('oa_gpu', (c, o) => {
    c.fillStyle = o.fill || '#2f3640'; rr(c, -130, -45, 260, 90, 8); fs(c);
    c.fillStyle = '#56606e'; [[-62, 0], [42, 0]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 34, 0, PI2); fs(c); });
    c.fillStyle = '#8b96a5'; [[-62, 0], [42, 0]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 9, 0, PI2); c.fill(); });
    c.fillStyle = '#c9b27c'; c.fillRect(-110, 45, 150, 14); c.strokeRect(-110, 45, 150, 14);
  });
  def('oa_bolt', (c, o) => {
    c.fillStyle = o.fill || YEL; c.beginPath(); c.moveTo(18, -90); c.lineTo(-42, 10); c.lineTo(-4, 10); c.lineTo(-20, 90);
    c.lineTo(44, -14); c.lineTo(6, -14); c.closePath(); fs(c);
  });
  def('oa_dc', (c, o) => {
    c.fillStyle = o.fill || '#d8d3c7'; c.fillRect(-120, -50, 240, 100); c.strokeRect(-120, -50, 240, 100);
    c.fillStyle = '#9aa4b1'; for (let i = 0; i < 6; i++) { c.fillRect(-104 + i * 36, -36, 24, 16); c.strokeRect(-104 + i * 36, -36, 24, 16); }
    c.fillStyle = '#6d7785'; for (let i = 0; i < 5; i++) { c.beginPath(); c.arc(-80 + i * 40, 20, 12, 0, PI2); fs(c); }
  });
  def('oa_pylon', (c) => {
    c.beginPath(); c.moveTo(-50, 100); c.lineTo(-12, -90); c.lineTo(12, -90); c.lineTo(50, 100);
    c.moveTo(-36, 30); c.lineTo(36, 30); c.moveTo(-26, -20); c.lineTo(26, -20); c.moveTo(-70, -60); c.lineTo(70, -60);
    c.moveTo(-36, 30); c.lineTo(26, -20); c.moveTo(36, 30); c.lineTo(-26, -20); c.stroke();
    [[-70, -60], [70, -60]].forEach(([x, y]) => { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 18); c.stroke(); });
  });
  def('oa_turbine', (c, o) => {
    c.fillStyle = o.fill || '#c4ccd4'; rr(c, -110, -40, 220, 80, 30); fs(c);
    c.fillStyle = '#9aa4b1'; c.fillRect(-20, -80, 40, 40); c.strokeRect(-20, -80, 40, 40);
    c.beginPath(); c.moveTo(-90, 0); c.lineTo(90, 0); c.stroke();
    c.save(); c.globalAlpha = 0.5; c.beginPath(); c.arc(0, -100, 14, 0, PI2); c.arc(20, -118, 18, 0, PI2); c.stroke(); c.restore();
  });
  def('oa_fridge', (c, o) => {
    c.fillStyle = o.fill || '#eef1f3'; rr(c, -60, -100, 120, 200, 10); fs(c);
    c.beginPath(); c.moveTo(-60, -30); c.lineTo(60, -30); c.stroke();
    c.lineWidth = 8; c.beginPath(); c.moveTo(44, -80); c.lineTo(44, -50); c.moveTo(44, -10); c.lineTo(44, 30); c.stroke();
  });
  def('oa_bike', (c) => {
    [[-60, 30], [60, 30]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 38, 0, PI2); c.stroke(); });
    c.beginPath(); c.moveTo(-60, 30); c.lineTo(-10, -20); c.lineTo(40, -20); c.lineTo(60, 30); c.moveTo(-10, -20); c.lineTo(0, 30); c.lineTo(40, -20);
    c.moveTo(-20, -40); c.lineTo(0, -40); c.moveTo(40, -20); c.lineTo(34, -44); c.lineTo(52, -48); c.stroke();
  });
  def('oa_robot', (c, o) => {
    c.fillStyle = o.fill || '#dfe4ea'; rr(c, -50, -60, 100, 80, 14); fs(c);
    c.fillStyle = NAVY; [[-20, -24], [20, -24]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 8, 0, PI2); c.fill(); });
    c.beginPath(); c.moveTo(-16, 2); c.lineTo(16, 2); c.stroke();
    c.beginPath(); c.moveTo(0, -60); c.lineTo(0, -80); c.stroke(); c.beginPath(); c.arc(0, -86, 6, 0, PI2); c.stroke();
    c.fillStyle = o.fill || '#dfe4ea'; rr(c, -40, 26, 80, 64, 10); fs(c);
  });
  def('oa_head', (c, o) => {
    c.fillStyle = o.fill || '#efe7d6';
    c.beginPath(); c.moveTo(-40, 100); c.lineTo(-40, 40); c.bezierCurveTo(-90, 10, -80, -90, 0, -96); c.bezierCurveTo(70, -98, 92, -30, 66, 0);
    c.lineTo(84, 26); c.lineTo(62, 34); c.lineTo(62, 60); c.lineTo(30, 66); c.lineTo(30, 100); fs(c);
  });
  def('oa_books', (c, o) => {
    const cols = ['#8a373a', '#284161', '#c9a45c', '#5f7a5a'];
    for (let i = 0; i < (o.n || 4); i++) { c.fillStyle = cols[i % 4]; c.fillRect(-90 + (i % 2) * 8, 40 - i * 28, 180, 26); c.strokeRect(-90 + (i % 2) * 8, 40 - i * 28, 180, 26); }
  });
  def('oa_knob', (c, o) => {
    c.fillStyle = o.fill || '#e9e3d6'; c.beginPath(); c.arc(0, 0, 64, 0, PI2); fs(c);
    c.save(); c.rotate(o.a || 0); c.lineWidth = 9; c.strokeStyle = RED; c.beginPath(); c.moveTo(0, -10); c.lineTo(0, -54); c.stroke(); c.restore();
  });

  // ---------------------------------------------------------------- 휴대폰 자판 '다음 낱말 추천'
  // it.text 입력된 글 · it.typeT 타자 시작(cue|초) · it.chips [[글, 시각]…] · it.pick 고른 칩 번호와 시각 [i, t] · it.w 화면 폭(기본 520)
  X.D.oa_phone = (ctx, it, k, age, info) => {
    const W = it.w || 520, H = W * 1.9, x0 = -W / 2, y0 = -H / 2;
    X.shadowed(ctx, () => { ctx.fillStyle = '#1d2128'; rr(ctx, x0 - 18, y0 - 18, W + 36, H + 36, 46); ctx.fill(); }, { blur: 18, lift: 8 });
    ctx.fillStyle = '#f4f1ea'; rr(ctx, x0, y0, W, H, 30); ctx.fill();
    const t0 = at(info, it.typeT, 0), full = it.text || '', n = Math.max(0, Math.min(full.length, Math.floor((age - t0) / 0.07)));
    const by = y0 + H * 0.36;
    ctx.fillStyle = '#ffffff'; rr(ctx, x0 + 30, by - 50, W - 60, 100, 22); ctx.fill(); ctx.strokeStyle = '#c9c2b2'; ctx.lineWidth = 3; ctx.stroke();
    const shown = full.slice(0, n);
    X.text(ctx, shown, x0 + 56, by + 14, { font: 'sans', size: it.size || 44, color: C.ink, align: 'left' });
    if (Math.floor(age * 2) % 2 === 0) {
      ctx.save(); ctx.font = `${it.size || 44}px sans-serif`; const tw = X.textWidth ? X.textWidth(ctx, shown, it.size || 44) : ctx.measureText(shown).width * 1.0; ctx.restore();
      ctx.fillStyle = NAVY; ctx.fillRect(x0 + 60 + tw, by - 26, 5, 52);
    }
    const ky = y0 + H * 0.62, chips = it.chips || [], cw = (W - 60 - (chips.length - 1) * 14) / Math.max(1, chips.length);
    ctx.fillStyle = '#e4ded1'; ctx.fillRect(x0, ky - 70, W, H - (ky - 70 - y0) - 0);
    chips.forEach(([s, tm], i) => {
      const a = age - at(info, tm, 0.6 + i * 0.25); if (a < 0) return;
      const cx = x0 + 30 + i * (cw + 14) + cw / 2, picked = it.pick && it.pick[0] === i && age >= at(info, it.pick[1], 99);
      X.slap(ctx, cx, ky, M.clamp(a / 0.3), () => {
        ctx.fillStyle = picked ? YEL : '#ffffff'; rr(ctx, -cw / 2, -40, cw, 80, 16); ctx.fill(); ctx.strokeStyle = '#b9b2a2'; ctx.lineWidth = 3; ctx.stroke();
        ctx.font = X.sansF(700, 36); const fs = Math.max(22, Math.min(36, 36 * (cw - 20) / Math.max(1, ctx.measureText(s).width)));   // 칩 폭에 맞춰 글자 줄임
        X.text(ctx, s, 0, Math.round(fs * 0.39), { font: 'sans', size: fs, color: C.ink });
      }, { seed: 70 + i, rot: 0 });
    });
    ctx.fillStyle = '#d3ccbd';
    for (let r = 0; r < 3; r++) for (let q = 0; q < 8; q++) { rr(ctx, x0 + 24 + q * ((W - 48) / 8), ky + 70 + r * 78, (W - 48) / 8 - 10, 64, 10); ctx.fill(); }
  };
  X.SELF.oa_phone = 0.4;

  // ---------------------------------------------------------------- 손잡이 세 개 (크기 · 글의 양 · 계산)
  // it.labels [3] · it.icons [3](X.I 이름) · it.spin 돌기 시작(cue|초) · it.stop 멈춘 손잡이 번호(빨간 '한계') · it.stopT · it.gap
  X.D.oa_knobs = (ctx, it, k, age, info) => {
    const labs = it.labels || ['크기', '글의 양', '계산'], icons = it.icons || ['oa_head', 'oa_books', 'clock'], gap = it.gap || 420;
    const sp = it.spin == null ? -1 : info.at(it.spin);
    labs.forEach((lab, i) => {
      const a = age - i * 0.25; if (a < 0) return;
      const x = (i - 1) * gap, stopped = it.stop === i && age >= at(info, it.stopT, 0);
      let ang = -0.9;
      if (sp >= 0 && age > sp) ang += Math.min(stopped ? 1.2 : 99, (age - sp) * 0.9);
      X.slap(ctx, x, 0, M.clamp(a / 0.3), () => {
        I.oa_knob(ctx, 0, -40, 1.3, { a: ang, fill: stopped ? '#f1d9d6' : undefined });
        X.text(ctx, lab, 0, 90, { font: 'serif', size: 56, color: stopped ? RED : C.ink });
        if (I[icons[i]]) I[icons[i]](ctx, 0, 190, 0.6, {});
        if (stopped) X.text(ctx, '한계', 0, -150, { font: 'hand', size: 54, color: RED });
      }, { seed: 80 + i, rot: (i - 1) * 0.02 });
    });
  };
  X.SELF.oa_knobs = 0.8;

  // ---------------------------------------------------------------- 10배 계단: 한 칸 오를 때마다 옆 상자가 10배
  // it.steps [[칸 글, 상자 글, 시각]…] · it.sw 칸 폭 · it.sh 칸 높이
  X.D.oa_stairs = (ctx, it, k, age, info) => {
    const steps = it.steps || [], sw = it.sw || 260, sh = it.sh || 110;
    const W = steps.length * sw;
    steps.forEach(([lab, box, tm], i) => {
      const a = age - at(info, tm, i * 0.6); if (a < 0) return;
      const e = M.clamp(a / 0.45), x = -W / 2 + i * sw, y = 160 - (i + 1) * sh;
      ctx.fillStyle = '#e9e3d6'; ctx.fillRect(x, y + sh * (1 - e), sw, (160 - y) - sh * (1 - e)); ctx.strokeStyle = C.ink; ctx.lineWidth = 5;
      ctx.strokeRect(x, y + sh * (1 - e), sw, (160 - y) - sh * (1 - e));
      if (e >= 1) {
        X.text(ctx, lab, x + sw / 2, y + 50, { font: 'serif', size: 44, color: C.ink });
        const bs = 34 * Math.pow(1.8, i);
        ctx.fillStyle = 'rgba(138,55,58,0.18)'; ctx.fillRect(x + sw / 2 - bs / 2, y - 18 - bs, bs, bs);
        ctx.strokeStyle = RED; ctx.lineWidth = 4; ctx.strokeRect(x + sw / 2 - bs / 2, y - 18 - bs, bs, bs);
        X.text(ctx, box, x + sw / 2, y - 30 - bs, { font: 'hand', size: 46, color: RED });
      }
    });
  };
  X.SELF.oa_stairs = 0.8;

  // ---------------------------------------------------------------- 건물 8동이 차오름 (애빌린)
  // it.n 건물 수 · it.fill [[몇 동까지, 시각, 점선(추정)?]…] · it.cw · it.ch · it.label 아래 글
  X.D.oa_bldg = (ctx, it, k, age, info) => {
    const n = it.n || 8, cw = it.cw || 150, ch = it.ch || 210, gap = 22, W = n * (cw + gap) - gap;
    let full = 0, sure = 0;                                         // full = 칠할 동 수, sure = 확인된 동 수 (그 뒤는 점선 '추정')
    (it.fill || []).forEach(([m, tm, est]) => {
      if (age < at(info, tm, 0)) return;
      full = Math.max(full, m);
      if (!est) sure = Math.max(sure, m);
    });
    const dashFrom = sure;
    for (let i = 0; i < n; i++) {
      const x = -W / 2 + i * (cw + gap);
      ctx.save(); ctx.strokeStyle = C.ink; ctx.lineWidth = 4;
      if (i < full) {
        const est = i >= dashFrom;
        ctx.fillStyle = est ? 'rgba(40,65,97,0.25)' : NAVY; ctx.fillRect(x, -ch / 2, cw, ch);
        if (est) ctx.setLineDash([12, 10]);
        ctx.strokeRect(x, -ch / 2, cw, ch);
      } else { ctx.setLineDash([8, 10]); ctx.strokeStyle = '#b9b2a2'; ctx.strokeRect(x, -ch / 2, cw, ch); }
      ctx.restore();
      X.text(ctx, `${i + 1}동`, x + cw / 2, ch / 2 + 50, { font: 'hand', size: 40, color: GRAY });
    }
    if (it.label) X.text(ctx, it.label, 0, -ch / 2 - 40, { font: 'serif', size: 54, color: C.ink });
  };
  X.SELF.oa_bldg = 0.5;

  // ---------------------------------------------------------------- 돈이 도는 원 (순환)
  // it.nodes [[글, 각도(도)]…] · it.edges [[글]…] (i → i+1) · it.r 반지름 · it.t0
  X.D.oa_cycle = (ctx, it, k, age, info) => {
    const nodes = it.nodes || [], r = it.r || 260, n = nodes.length;
    nodes.forEach(([lab, deg], i) => {
      const a = age - i * 0.4; if (a < 0) return;
      const th = (deg - 90) * Math.PI / 180, x = Math.cos(th) * r, y = Math.sin(th) * r;
      X.slap(ctx, x, y, M.clamp(a / 0.3), () => {
        ctx.fillStyle = PAPER; rr(ctx, -150, -54, 300, 108, 16); ctx.fill(); ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.stroke();
        X.text(ctx, lab, 0, 16, { font: 'serif', size: 48, color: C.ink });
      }, { seed: 90 + i });
    });
    (it.edges || []).forEach(([lab], i) => {
      const a = age - 0.6 - i * 0.5; if (a < 0) return;
      const th0 = (nodes[i][1] - 90 + 26) * Math.PI / 180, th1 = (nodes[(i + 1) % n][1] - 90 - 26) * Math.PI / 180;
      let d = th1 - th0; while (d < 0) d += PI2;
      const e = M.clamp(a / 0.6);
      ctx.save(); ctx.strokeStyle = RED; ctx.lineWidth = 8; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.arc(0, 0, r, th0, th0 + d * e); ctx.stroke();
      if (e >= 1) {
        const tx = Math.cos(th0 + d), ty = Math.sin(th0 + d), hx = Math.cos(th0 + d) * r, hy = Math.sin(th0 + d) * r;
        ctx.translate(hx, hy); ctx.rotate(Math.atan2(ty, tx) + Math.PI / 2); ctx.beginPath(); ctx.moveTo(-16, -18); ctx.lineTo(0, 4); ctx.lineTo(16, -18); ctx.stroke();
      }
      ctx.restore();
      if (e >= 1) { const m = th0 + d / 2; X.text(ctx, lab, Math.cos(m) * (r + 90), Math.sin(m) * (r + 90) + 14, { font: 'hand', size: 44, color: RED }); }
    });
    if (it.center) X.text(ctx, it.center, 0, 18, { font: 'hand', size: 60, color: GRAY });
  };
  X.SELF.oa_cycle = 0.6;

  // ---------------------------------------------------------------- 이사회 자리 (원탁 둘레 의자)
  // it.seats [[이름|'', 시각, 강조?]…] · it.r
  X.D.oa_board = (ctx, it, k, age, info) => {
    const seats = it.seats || [], r = it.r || 230, n = seats.length;
    ctx.fillStyle = '#d9cbb0'; ctx.beginPath(); ctx.ellipse(0, 0, r * 0.62, r * 0.38, 0, 0, PI2); ctx.fill(); ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.stroke();
    seats.forEach(([name, tm, hot], i) => {
      const a = age - at(info, tm, i * 0.15); if (a < 0) return;
      const th = -Math.PI / 2 + (i / n) * PI2, x = Math.cos(th) * r * 1.05, y = Math.sin(th) * r * 0.72;
      X.slap(ctx, x, y, M.clamp(a / 0.25), () => {
        ctx.fillStyle = hot ? '#f1d9d6' : PAPER; ctx.beginPath(); ctx.arc(0, 0, 46, 0, PI2); ctx.fill(); ctx.strokeStyle = hot ? RED : C.ink; ctx.lineWidth = 5; ctx.stroke();
        if (name) X.text(ctx, name, 0, 86, { font: 'sans', size: 36, color: hot ? RED : C.ink });
      }, { seed: 100 + i });
    });
    if (it.center) X.text(ctx, it.center, 0, 16, { font: 'serif', size: 50, color: C.ink });
  };
  X.SELF.oa_board = 0.6;

  // ---------------------------------------------------------------- 시대 띠 (2012 연구 → 2020 규모 → 2025 다시 연구)
  // it.cells [[글, 시작 해, 끝 해, 색, 시각]…] · it.x0 · it.x1 해 범위 [a, b] · it.w
  X.D.oa_era = (ctx, it, k, age, info) => {
    const cells = it.cells || [], [ya, yb] = it.years || [2012, 2027], W = it.w || 1400, X0 = -W / 2;
    const px = (y) => X0 + (y - ya) / (yb - ya) * W;
    ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(X0, 60); ctx.lineTo(X0 + W, 60); ctx.stroke();
    (it.ticks || [2012, 2020, 2025]).forEach((y) => { ctx.beginPath(); ctx.moveTo(px(y), 46); ctx.lineTo(px(y), 74); ctx.stroke(); X.text(ctx, String(y), px(y), 120, { font: 'sans', size: 40, color: GRAY }); });
    cells.forEach(([lab, a0, a1, col, tm], i) => {
      const a = age - at(info, tm, i * 0.6); if (a < 0) return;
      const e = M.clamp(a / 0.5), x = px(a0), w = (px(a1) - px(a0)) * e;
      ctx.fillStyle = col || NAVY; ctx.globalAlpha = 0.85; ctx.fillRect(x + 6, -70, w - 12, 110); ctx.globalAlpha = 1;
      if (e >= 1) X.text(ctx, lab, x + (px(a1) - px(a0)) / 2, 2, { font: 'serif', size: it.size || 50, color: '#ffffff' });
    });
  };
  X.SELF.oa_era = 0.6;
})();
