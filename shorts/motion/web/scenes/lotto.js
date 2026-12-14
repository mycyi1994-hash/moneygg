// lotto.js — "로또 1등 확률 눈으로 보기": 814만 5,060개 점 중 단 1개
'use strict';
M.scenes.lotto = (() => {
  const PX = 40, PY = 600, PW = 1000, PH = 940;
  const GW = 2870, GH = 2838;                 // 2,870 × 2,838 = 8,145,060 (45C6) 정확히
  const TOTAL = GW * GH;
  const GX = 1435, GY = 1419;                 // 1등 칸
  const CX = M.W / 2, CY = PY + PH / 2 + 20;
  const C0 = 150, C1 = 0.3;
  let D, th, T, ms, tile, pat;

  const ballColor = (n) => (n <= 10 ? '#fbc400' : n <= 20 ? '#3fa9f5' : n <= 30 ? '#ff6b6b' : n <= 40 ? '#9aa3ad' : '#7ccf3a');

  function init(d) {
    D = d; th = d.theme;
    T = { intro: 2.0, balls: 4.8, zoom: 22, cmp: 4.6, outro: 6.5 };
    T.z0 = T.intro + T.balls; T.z1 = T.z0 + T.zoom;
    T.c = [0, 1, 2].map((i) => T.z1 + 0.4 + i * T.cmp);
    T.end = T.c[2] + T.cmp; T.total = T.end + T.outro;
    // 줌 단계 이정표 (보이는 칸 수가 기준을 넘는 순간)
    ms = d.milestones.map((m) => ({ ...m, t: m.n >= TOTAL ? T.z1 - 0.9 : M.timeOf((t) => visCount(t), m.n, T.z0, T.z1) }));
    // 점 무늬 타일
    tile = M.canvas(64, 64);
    const c = tile.getContext('2d');
    const g = c.createRadialGradient(26, 26, 2, 32, 32, 22);
    g.addColorStop(0, 'rgba(210,225,255,0.95)');
    g.addColorStop(1, 'rgba(110,130,180,0.75)');
    c.fillStyle = g;
    c.beginPath(); c.arc(32, 32, 20, 0, Math.PI * 2); c.fill();
    const cues = [T.intro + 0.3, ...ms.map((m) => m.t), ...T.c];
    return Promise.resolve({
      duration: T.total, intro: T.intro, animEnd: T.end, cues, triumphant: false,
      intensityAt: (s) => (s < T.intro ? 0 : s < T.z0 ? 0.25 : s < T.z1 ? 0.3 + 0.6 * M.seg(s, T.z0, T.z1) : s < T.end ? 0.85 : 1),
    });
  }

  const cellAt = (t) => Math.exp(M.lerp(Math.log(C0), Math.log(C1), M.ease.inOutSine(M.seg(t, T.z0, T.z1))));
  function visCount(t) {
    const c = cellAt(t);
    return Math.min(GW, PW / c) * Math.min(GH, PH / c);
  }

  function ball(ctx, n, x, y, r, a = 1) {
    if (a <= 0 || r <= 0) return;
    const col = ballColor(n);
    ctx.save();
    ctx.globalAlpha *= a;
    ctx.shadowColor = M.rgba(col, 0.7); ctx.shadowBlur = r * 0.6;
    const g = ctx.createRadialGradient(x - r * 0.35, y - r * 0.4, r * 0.1, x, y, r);
    g.addColorStop(0, M.mixHex(col, '#ffffff', 0.65));
    g.addColorStop(0.45, col);
    g.addColorStop(1, M.mixHex(col, '#000000', 0.35));
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
    M.text(ctx, n, x, y + r * 0.04, { size: r * 0.95, weight: 900, align: 'center', base: 'middle', alpha: a, shadow: { color: 'rgba(0,0,0,.45)', blur: 6, y: 2 } });
  }

  function grid(ctx, t) {
    const c = cellAt(t);
    const ox = CX - (GX + 0.5) * c, oy = CY - (GY + 0.5) * c;
    const x0 = Math.max(PX, ox), y0 = Math.max(PY, oy);
    const x1 = Math.min(PX + PW, ox + GW * c), y1 = Math.min(PY + PH, oy + GH * c);
    const flat = M.seg(c, 5, 2.4);
    if (flat < 1) {
      if (!pat) pat = ctx.createPattern(tile, 'repeat');
      pat.setTransform(new DOMMatrix([c / 64, 0, 0, c / 64, ox, oy]));
      ctx.save();
      ctx.globalAlpha *= 1 - flat;
      ctx.fillStyle = pat;
      ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
      ctx.restore();
    }
    if (flat > 0) {
      ctx.save();
      ctx.globalAlpha *= flat;
      const g = ctx.createRadialGradient(CX, CY, 0, CX, CY, Math.max(x1 - x0, y1 - y0) * 0.75);
      g.addColorStop(0, 'rgba(150,170,215,0.42)');
      g.addColorStop(1, 'rgba(120,140,190,0.30)');
      ctx.fillStyle = g;
      ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
      // 모래알 같은 질감
      const r = M.rng(3);
      ctx.fillStyle = 'rgba(220,230,255,0.35)';
      for (let i = 0; i < 2500; i++) ctx.fillRect(x0 + r() * (x1 - x0), y0 + r() * (y1 - y0), 1.2, 1.2);
      ctx.restore();
    }
    // 격자 테두리
    if (x1 - x0 < PW - 4) {
      ctx.save();
      ctx.strokeStyle = M.rgba(th.accent, 0.6);
      ctx.lineWidth = 2;
      ctx.strokeRect(x0, y0, x1 - x0, y1 - y0);
      ctx.restore();
    }
    return c;
  }

  function golden(ctx, t, c, a) {
    if (a <= 0) return;
    const r = Math.max(c * 0.32, 7);
    ctx.save();
    ctx.globalAlpha *= a;
    const pulse = (t * 1.1) % 1;
    ctx.beginPath(); ctx.arc(CX, CY, 26 + 60 * pulse, 0, Math.PI * 2);
    ctx.strokeStyle = `rgba(255,205,70,${0.8 * (1 - pulse)})`; ctx.lineWidth = 4; ctx.stroke();
    ctx.beginPath(); ctx.arc(CX, CY, 34, 0, Math.PI * 2);
    ctx.strokeStyle = 'rgba(255,215,90,0.9)'; ctx.lineWidth = 3; ctx.setLineDash([6, 6]); ctx.stroke();
    ctx.setLineDash([]);
    const g = ctx.createRadialGradient(CX - r * 0.3, CY - r * 0.3, 0, CX, CY, r);
    g.addColorStop(0, '#fff6c8'); g.addColorStop(0.5, '#ffd23f'); g.addColorStop(1, '#d48a00');
    ctx.fillStyle = g; ctx.shadowColor = '#ffcf33'; ctx.shadowBlur = 40;
    ctx.beginPath(); ctx.arc(CX, CY, r, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
    M.pill(ctx, '1등', CX, CY - 78, { size: 26, align: 'center', bg: '#ffcf33', color: '#2a1a00', weight: 900, alpha: a, h: 44 });
  }

  // 비교 카드 연출
  function coins(ctx, age, x, y) {
    const rows = [5, 5, 5, 4, 4];
    let k = 0;
    rows.forEach((n, ri) => {
      for (let i = 0; i < n; i++, k++) {
        const cx = x + (i - (n - 1) / 2) * 112, cy = y + ri * 104;
        const tf = M.seg(age, 0.3 + k * 0.1, 0.55 + k * 0.1);
        const sc = Math.abs(Math.cos(tf * Math.PI * 3)) * (tf < 1 ? 1 : 1);
        const done = tf >= 1;
        ctx.save();
        ctx.translate(cx, cy);
        ctx.scale(done ? 1 : Math.max(0.08, sc), 1);
        const g = ctx.createRadialGradient(-12, -14, 4, 0, 0, 44);
        g.addColorStop(0, '#fff3c4'); g.addColorStop(0.55, done ? '#ffc93c' : '#c9a24a'); g.addColorStop(1, '#a86a00');
        ctx.fillStyle = g; ctx.shadowColor = 'rgba(255,200,60,0.5)'; ctx.shadowBlur = done ? 18 : 6;
        ctx.beginPath(); ctx.arc(0, 0, 44, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = 'rgba(255,240,190,0.8)'; ctx.lineWidth = 3; ctx.stroke();
        ctx.restore();
        if (done) M.text(ctx, '앞', cx, cy + 2, { size: 36, weight: 900, color: '#6b3d00', align: 'center', base: 'middle' });
      }
    });
  }

  function cmpCard(ctx, t) {
    const idx = T.c.findIndex((c0) => t >= c0 && t < c0 + T.cmp);
    if (idx < 0) return;
    const age = t - T.c[idx];
    const c = D.compare[idx];
    const a = M.seg(age, 0, 0.35) * (1 - M.seg(age, T.cmp - 0.3, T.cmp));
    // 어둡게
    ctx.fillStyle = `rgba(4,6,14,${0.72 * a})`;
    ctx.fillRect(PX, PY, PW, PH);
    ctx.save();
    ctx.globalAlpha = a;
    M.banner(ctx, { icon: c.icon, title: c.title, sub: c.sub, date: c.chip, color: c.color || th.accent }, age, PX + 24, PY + 24, PW - 48, 108, th, T.cmp);
    const cy = PY + 470;
    if (c.kind === 'coins') {
      coins(ctx, age, CX, cy - 190);
      M.text(ctx, c.big, CX, cy + 360, { size: 64, weight: 900, align: 'center', tab: true, grad: ['#ffffff', '#ffe08a'], shadow: { color: 'rgba(255,190,60,.6)', blur: 30, y: 0 }, alpha: M.seg(age, 2.6, 3.0) });
    } else {
      const k = M.ease.outExpo(M.seg(age, 0.4, 2.2));
      const val = Math.round(c.value * k);
      const txt = c.kind === 'years' ? `${M.fmt.comma(val)}년` : M.fmt.won(val);
      M.text(ctx, c.emoji || '', CX, cy - 90, { size: 150, align: 'center', base: 'middle' });
      M.text(ctx, txt, CX, cy + 120, { size: 104, fam: 'title', align: 'center', tab: true, grad: ['#ffffff', '#ffe08a'], shadow: { color: 'rgba(255,190,60,.7)', blur: 40, y: 0 }, maxW: 960 });
      M.text(ctx, c.note, CX, cy + 196, { size: 32, weight: 700, color: '#d5dbe8', align: 'center', alpha: M.seg(age, 1.4, 1.9), maxW: 920 });
    }
    ctx.restore();
  }

  function frame(ctx, t) {
    M.background(ctx, t, th);
    // 진행 중인 이정표
    let mi = -1;
    ms.forEach((m, i) => { if (t >= m.t && t - m.t < 2.7) mi = i; });
    const mAge = mi >= 0 ? t - ms[mi].t : -1;
    const sh = mi >= 0 && ms[mi].shake ? M.shakeOffset(mAge, 10, 0.5) : [0, 0];
    ctx.save();
    ctx.translate(sh[0], sh[1]);
    const pa = M.ease.outCubic(M.seg(t, 1.55, 2.15));
    ctx.globalAlpha = pa;
    ctx.translate(0, (1 - pa) * 60);
    // ── 상단 카운터
    const vis = t < T.z0 ? 1 : t >= T.z1 ? TOTAL : Math.round(visCount(t));
    M.pill(ctx, '화면 속 번호 조합 수', M.W / 2, 414, { size: 24, align: 'center', dot: '#ffcf33', bg: 'rgba(255,255,255,0.07)' });
    M.text(ctx, `${M.fmt.comma(vis)}개`, M.W / 2, 516, {
      size: 92, fam: 'title', align: 'center', tab: true, grad: ['#ffffff', th.accentLight],
      shadow: { color: M.rgba(th.accent, 0.7), blur: 40, y: 0 },
    });
    M.text(ctx, '그중 1등은 단 1개', M.W / 2, 570, { size: 30, weight: 700, color: '#ffd76a', align: 'center' });
    // ── 패널
    M.panel(ctx, PX, PY, PW, PH, th, { t });
    ctx.save();
    ctx.beginPath(); ctx.roundRect(PX, PY, PW, PH, 44); ctx.clip();
    if (t < T.z0 + 0.6) {
      const nums = D.balls;
      const merge = M.ease.inOutCubic(M.seg(t, T.z0 - 0.7, T.z0 + 0.1));
      nums.forEach((n, i) => {
        const land = T.intro + 0.35 + i * 0.32;
        const p = M.seg(t, land - 0.45, land);
        const bx = M.lerp(CX + (i - 2.5) * 150, CX, merge);
        const byLand = CY - 40;
        let by = M.lerp(PY - 80, byLand, M.ease.inQuad(p));
        if (p >= 1) by = byLand - Math.abs(Math.sin((t - land) * 9)) * 26 * Math.exp(-(t - land) * 5);
        ball(ctx, n, bx, by, 62 * (1 - merge * 0.85), (p > 0 ? 1 : 0) * (1 - M.seg(merge, 0.75, 1)));
      });
      const qa = M.seg(t, T.intro + 2.4, T.intro + 2.8) * (1 - merge);
      M.text(ctx, '6개 번호를 전부 맞히면 1등', CX, CY + 100, { size: 42, weight: 800, align: 'center', alpha: qa });
      M.text(ctx, '45개 중 6개 · 순서 상관없음', CX, CY + 156, { size: 30, weight: 600, color: '#aab3c5', align: 'center', alpha: qa });
    }
    if (t >= T.z0 - 0.1) {
      const ga = M.seg(t, T.z0 - 0.1, T.z0 + 0.4);
      ctx.save();
      ctx.globalAlpha *= ga;
      const c = grid(ctx, t);
      ctx.restore();
      golden(ctx, t, c, M.seg(t, T.z0 - 0.2, T.z0 + 0.2));
    }
    if (mi >= 0) {
      const m = ms[mi];
      M.banner(ctx, { icon: m.icon, title: m.title, sub: m.sub, color: m.color || th.accent }, mAge, PX + 24, PY + 24, PW - 48, 108, th, 2.7);
    }
    cmpCard(ctx, t);
    ctx.restore();
    M.panel(ctx, PX, PY, PW, PH, th, { frameOnly: true });
    ctx.restore();
    if (mi >= 0) M.flash(ctx, mAge, ms[mi].shake ? 0.25 : 0.08);
    T.c.forEach((c0) => M.flash(ctx, t - c0, 0.12));
    M.header(ctx, t, D, th);
    M.overlay(ctx, t);
    if (t >= T.end + 0.2) M.outro(ctx, t, T.end + 0.2, D.outro, th, { cta: D.cta });
  }

  return { init, frame };
})();
