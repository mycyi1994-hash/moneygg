// scale.js — "1조원을 5만원권으로 쌓으면?" 실제 비율 줌아웃 (지상 → 우주)
'use strict';
M.scenes.scale = (() => {
  const PX = 40, PY = 600, PW = 1000, PH = 940;
  const GROUND = PY + PH - 92;
  const TOP = PY + 150;
  const VIEW = GROUND - TOP;
  const SX = 400;
  const BILL = 0.0001;           // 지폐 1장 두께(m) — 0.1mm 가정
  const EARTH_R = 6371000;
  let D, th, st, segs, T;

  const hOf = (amount) => (amount / 50000) * BILL;
  const fmtH = (m) => (m < 1 ? `${M.fmt.comma(m * 100)}cm` : m < 1000 ? `${M.fmt.comma(m)}m`
    : m < 1e6 ? `${M.fmt.comma(m)}m` : `${M.fmt.comma(m / 1000)}km`);
  const fmtHshort = (m) => (m < 1 ? `${+(m * 100).toFixed(1)}cm` : m < 1000 ? `${+m.toFixed(m < 10 ? 1 : 0)}m` : `${M.fmt.comma(+(m / 1000).toFixed(m < 1e4 ? 1 : 0))}km`);
  const sheets = (amount) => {
    const n = amount / 50000;
    if (n >= 1e8) return `${M.fmt.comma(n / 1e8)}억 장`;
    if (n >= 1e4) return `${M.fmt.comma(n / 1e4)}만 장`;
    return `${M.fmt.comma(n)}장`;
  };

  function init(d) {
    D = d; th = d.theme;
    st = d.stages.map((s) => ({ ...s, h: hOf(s.amount) }));
    st.forEach((s) => (s.V = s.h * 1.42));
    T = { intro: 2.0, build: 4.6, zoom: 2.1, hold: 3.3, outro: 6.5 };
    segs = [];
    let t = T.intro;
    segs.push({ type: 'build', i: 0, t0: t, t1: t + T.build }); t += T.build;
    for (let i = 1; i < st.length; i++) {
      segs.push({ type: 'zoom', i, t0: t, t1: t + T.zoom }); t += T.zoom;
      segs.push({ type: 'hold', i, t0: t, t1: t + T.hold }); t += T.hold;
    }
    T.end = t; T.total = t + T.outro;
    const cues = [T.intro + T.build - 1.2, ...segs.filter((s) => s.type === 'hold').map((s) => s.t0)];
    return Promise.resolve({
      duration: T.total, intro: T.intro, animEnd: T.end, cues, triumphant: true,
      intensityAt: (s) => (s < T.intro ? 0 : s >= T.end ? 1 : 0.25 + 0.75 * (stagePos(s) / (st.length - 1))),
    });
  }

  // 시각 → {V(화면 높이 m), h(쌓인 높이 m), amount, pos(연속 단계), hold(i)}
  function state(t) {
    if (t < T.intro + 0.0) return { V: st[0].V, h: 0, amount: 0, pos: 0, seg: null };
    const sg = segs.find((s) => t >= s.t0 && t < s.t1) || segs[segs.length - 1];
    if (t >= T.end) return { V: st[st.length - 1].V, h: st[st.length - 1].h, amount: st[st.length - 1].amount, pos: st.length - 1, seg: sg, done: true };
    if (sg.type === 'build') {
      const k = (t - sg.t0 - 0.35) / 0.13;            // 묶음(100장=1cm) 낙하 진행
      const landed = M.clamp(Math.floor(k), 0, 20);
      return { V: st[0].V, h: st[0].h * (landed / 20), amount: st[0].amount * (landed / 20), pos: 0, seg: sg, k };
    }
    const a = st[sg.i - 1], b = st[sg.i];
    if (sg.type === 'zoom') {
      const p = (t - sg.t0) / (sg.t1 - sg.t0);
      const e = M.ease.inOutCubic(p);
      const eh = M.ease.inOutSine(M.clamp(p * 1.12));
      const lh = M.lerp(Math.log10(a.h), Math.log10(b.h), eh);
      return {
        V: Math.pow(10, M.lerp(Math.log10(a.V), Math.log10(b.V), e)), h: Math.pow(10, lh),
        amount: Math.pow(10, M.lerp(Math.log10(a.amount), Math.log10(b.amount), eh)), pos: sg.i - 1 + e, seg: sg,
      };
    }
    return { V: b.V, h: b.h, amount: b.amount, pos: sg.i, seg: sg };
  }
  const stagePos = (t) => state(t).pos;

  // ---------------------------------------------------------- 하늘 · 지구
  const SKY = [            // log10(V) 기준 색
    [-1, ['#1b2c66', '#6d4a8e', '#ff9f6e']],
    [2.5, ['#13285c', '#5a4a92', '#ff9a73']],
    [4.0, ['#0a1838', '#2b3f86', '#d98a72']],
    [5.0, ['#02040e', '#0b1a44', '#4a6fb0']],
    [6.5, ['#000004', '#03081c', '#163a7a']],
  ];
  function skyColors(lv) {
    let i = 0;
    while (i < SKY.length - 2 && lv > SKY[i + 1][0]) i++;
    const [a0, ca] = SKY[i], [a1, cb] = SKY[i + 1];
    const f = M.clamp((lv - a0) / (a1 - a0));
    return ca.map((c, k) => M.mixHex(c, cb[k], f));
  }
  const groundY = (x, s) => {             // 지구 곡률
    const dx = (x - SX) / s;
    return GROUND + (dx * dx) / (2 * EARTH_R) * s;
  };

  function drawSky(ctx, V, s, t) {
    const lv = Math.log10(V);
    const [c0, c1, c2] = skyColors(lv);
    const g = ctx.createLinearGradient(0, PY, 0, GROUND);
    g.addColorStop(0, c0); g.addColorStop(0.62, c1); g.addColorStop(1, c2);
    ctx.fillStyle = g;
    ctx.fillRect(PX, PY, PW, PH);
    // 별
    const sa = M.seg(lv, 4.2, 5.3);
    if (sa > 0) {
      const r = M.rng(77);
      for (let i = 0; i < 160; i++) {
        const x = PX + r() * PW, y = PY + r() * (PH - 120), sz = 0.6 + r() * 1.8;
        ctx.fillStyle = `rgba(255,255,255,${sa * (0.35 + 0.5 * (0.5 + 0.5 * Math.sin(t * 2 + i)))})`;
        ctx.beginPath(); ctx.arc(x, y, sz, 0, Math.PI * 2); ctx.fill();
      }
    }
    // 해 (지평선 근처 빛)
    const sunA = 1 - M.seg(lv, 4.6, 6.0) * 0.6;
    const sx = PX + PW * 0.82, sy = GROUND - 40;
    const sg = ctx.createRadialGradient(sx, sy, 0, sx, sy, 420);
    sg.addColorStop(0, `rgba(255,214,150,${0.55 * sunA})`);
    sg.addColorStop(0.25, `rgba(255,160,100,${0.22 * sunA})`);
    sg.addColorStop(1, 'rgba(255,140,90,0)');
    ctx.fillStyle = sg;
    ctx.fillRect(PX, PY, PW, PH);
  }

  function drawGround(ctx, V, s) {
    const lv = Math.log10(V);
    ctx.beginPath();
    ctx.moveTo(PX - 10, PY + PH + 10);
    for (let x = PX - 10; x <= PX + PW + 10; x += 10) ctx.lineTo(x, Math.min(PY + PH + 10, groundY(x, s)));
    ctx.lineTo(PX + PW + 10, PY + PH + 10);
    ctx.closePath();
    const space = M.seg(lv, 4.6, 6.2);
    const g = ctx.createLinearGradient(0, GROUND, 0, PY + PH);
    g.addColorStop(0, M.mixHex('#2a2530', '#1d5fae', space));
    g.addColorStop(1, M.mixHex('#0d0b12', '#0a2a5c', space));
    ctx.fillStyle = g;
    ctx.fill();
    // 대기권 띠 (높이 올라갈수록)
    if (space > 0) {
      ctx.save();
      ctx.beginPath();
      for (let x = PX - 10; x <= PX + PW + 10; x += 10) {
        const y = groundY(x, s);
        x === PX - 10 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
      }
      ctx.strokeStyle = `rgba(110,180,255,${0.85 * space})`;
      ctx.lineWidth = 3 + 30 * space;
      ctx.shadowColor = '#7cc4ff';
      ctx.shadowBlur = 40;
      ctx.globalAlpha = 0.6;
      ctx.stroke();
      ctx.restore();
    }
    // 지면 하이라이트 선
    ctx.save();
    ctx.beginPath();
    for (let x = PX - 10; x <= PX + PW + 10; x += 10) {
      const y = groundY(x, s);
      x === PX - 10 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
    }
    ctx.strokeStyle = 'rgba(255,220,180,0.35)';
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.restore();
  }

  // ---------------------------------------------------------- 비교 대상들 (실제 크기)
  const label = (ctx, txt, x, y, a, col = '#ffe2b8') => {
    if (a <= 0.02) return;
    M.pill(ctx, txt, x, y, { size: 22, align: 'center', bg: 'rgba(8,10,20,0.78)', border: M.rgba(col, 0.75), alpha: a, h: 38, padX: 14 });
  };
  const visA = (hpx, pos, from) => M.seg(pos, from - 0.75, from - 0.15) * M.seg(hpx, 4, 18);

  function bottle(ctx, x, s, a) {
    const h = 0.2 * s, w = 0.066 * s, y = GROUND;
    if (a <= 0) return;
    ctx.save();
    ctx.globalAlpha = a;
    ctx.beginPath();
    ctx.moveTo(x - w / 2, y);
    ctx.lineTo(x - w / 2, y - h * 0.68);
    ctx.quadraticCurveTo(x - w / 2, y - h * 0.8, x - w * 0.2, y - h * 0.86);
    ctx.lineTo(x - w * 0.2, y - h * 0.96);
    ctx.lineTo(x + w * 0.2, y - h * 0.96);
    ctx.lineTo(x + w * 0.2, y - h * 0.86);
    ctx.quadraticCurveTo(x + w / 2, y - h * 0.8, x + w / 2, y - h * 0.68);
    ctx.lineTo(x + w / 2, y);
    ctx.closePath();
    const g = ctx.createLinearGradient(x - w / 2, 0, x + w / 2, 0);
    g.addColorStop(0, 'rgba(120,200,255,0.35)'); g.addColorStop(0.35, 'rgba(220,245,255,0.75)'); g.addColorStop(1, 'rgba(90,170,240,0.35)');
    ctx.fillStyle = g; ctx.fill();
    ctx.strokeStyle = 'rgba(220,245,255,0.8)'; ctx.lineWidth = 2; ctx.stroke();
    ctx.fillStyle = '#2f7bff';
    ctx.fillRect(x - w * 0.22, y - h, w * 0.44, h * 0.06);
    ctx.fillStyle = 'rgba(47,123,255,0.55)';
    ctx.fillRect(x - w / 2, y - h * 0.5, w, h * 0.14);
    ctx.restore();
    label(ctx, '생수병 20cm', x, y - h - 30, a * M.seg(h, 30, 70));
  }
  function person(ctx, x, s, a) {
    const h = 1.72 * s, y = GROUND;
    if (a <= 0) return;
    const u = h / 1.72;
    ctx.save();
    ctx.globalAlpha = a;
    ctx.fillStyle = '#f4f1ea';
    ctx.shadowColor = 'rgba(255,220,180,0.6)'; ctx.shadowBlur = 18;
    ctx.beginPath(); ctx.arc(x, y - h + 0.12 * u, 0.12 * u, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.roundRect(x - 0.2 * u, y - h + 0.27 * u, 0.4 * u, 0.62 * u, 0.1 * u); ctx.fill();
    ctx.beginPath(); ctx.roundRect(x - 0.17 * u, y - h + 0.86 * u, 0.15 * u, 0.86 * u, 0.06 * u); ctx.fill();
    ctx.beginPath(); ctx.roundRect(x + 0.02 * u, y - h + 0.86 * u, 0.15 * u, 0.86 * u, 0.06 * u); ctx.fill();
    ctx.beginPath(); ctx.roundRect(x - 0.3 * u, y - h + 0.3 * u, 0.09 * u, 0.6 * u, 0.04 * u); ctx.fill();
    ctx.beginPath(); ctx.roundRect(x + 0.21 * u, y - h + 0.3 * u, 0.09 * u, 0.6 * u, 0.04 * u); ctx.fill();
    ctx.restore();
    label(ctx, '사람 172cm', x, y - h - 30, a * M.seg(h, 30, 70));
  }
  function apartment(ctx, x, s, a) {
    const h = 20 * s, w = 16 * s, y = GROUND;
    if (a <= 0) return;
    ctx.save();
    ctx.globalAlpha = a;
    const g = ctx.createLinearGradient(x - w / 2, 0, x + w / 2, 0);
    g.addColorStop(0, '#3a4560'); g.addColorStop(1, '#232a3d');
    ctx.fillStyle = g;
    ctx.fillRect(x - w / 2, y - h, w, h);
    const fl = 7, cols = 5, r = M.rng(9);
    for (let f = 0; f < fl; f++) for (let c = 0; c < cols; c++) {
      const wx = x - w / 2 + w * (0.08 + c * 0.18), wy = y - h + h * (0.05 + f * 0.135);
      ctx.fillStyle = r() > 0.35 ? 'rgba(255,214,140,0.9)' : 'rgba(80,100,140,0.8)';
      ctx.fillRect(wx, wy, w * 0.12, h * 0.08);
    }
    ctx.fillStyle = '#4c5875';
    ctx.fillRect(x - w / 2 - w * 0.03, y - h - h * 0.02, w * 1.06, h * 0.03);
    ctx.restore();
    label(ctx, '아파트 7층 · 20m', x, y - h - 30, a * M.seg(h, 30, 70));
  }
  function tower63(ctx, x, s, a) {
    const h = 249 * s, w = 46 * s, y = GROUND;
    if (a <= 0) return;
    ctx.save();
    ctx.globalAlpha = a;
    ctx.beginPath();
    ctx.moveTo(x - w / 2, y); ctx.lineTo(x - w * 0.42, y - h); ctx.lineTo(x + w * 0.42, y - h * 0.97); ctx.lineTo(x + w / 2, y);
    ctx.closePath();
    const g = ctx.createLinearGradient(x - w / 2, 0, x + w / 2, 0);
    g.addColorStop(0, '#8a5a12'); g.addColorStop(0.4, '#f5c851'); g.addColorStop(0.6, '#ffe7a0'); g.addColorStop(1, '#a8701c');
    ctx.fillStyle = g; ctx.shadowColor = 'rgba(255,200,90,0.5)'; ctx.shadowBlur = 20; ctx.fill();
    ctx.restore();
    label(ctx, '63빌딩 249m', x, y - h - 30, a * M.seg(h, 30, 70));
  }
  function lotte(ctx, x, s, a) {
    const h = 555 * s, w = 86 * s, y = GROUND;
    if (a <= 0) return;
    ctx.save();
    ctx.globalAlpha = a;
    ctx.beginPath();
    ctx.moveTo(x - w / 2, y);
    ctx.quadraticCurveTo(x - w * 0.42, y - h * 0.65, x - w * 0.06, y - h);
    ctx.lineTo(x + w * 0.06, y - h);
    ctx.quadraticCurveTo(x + w * 0.42, y - h * 0.65, x + w / 2, y);
    ctx.closePath();
    const g = ctx.createLinearGradient(x - w / 2, 0, x + w / 2, 0);
    g.addColorStop(0, '#5d6f8f'); g.addColorStop(0.45, '#dfe8f5'); g.addColorStop(1, '#4d5d7c');
    ctx.fillStyle = g; ctx.shadowColor = 'rgba(180,210,255,0.5)'; ctx.shadowBlur = 20; ctx.fill();
    ctx.restore();
    label(ctx, '롯데월드타워 555m', x, y - h - 30, a * M.seg(h, 30, 70), '#cfe2ff');
  }
  function mountain(ctx, x, s, a, H, half, pts, cols, name, snow) {
    if (a <= 0) return;
    ctx.save();
    ctx.globalAlpha = a;
    ctx.beginPath();
    ctx.moveTo(x - half * s, GROUND);
    pts.forEach(([fx, fy]) => ctx.lineTo(x + fx * half * s, GROUND - fy * H * s));
    ctx.lineTo(x + half * s, GROUND);
    ctx.closePath();
    const g = ctx.createLinearGradient(0, GROUND - H * s, 0, GROUND);
    g.addColorStop(0, cols[0]); g.addColorStop(1, cols[1]);
    ctx.fillStyle = g;
    ctx.fill();
    if (snow) {
      ctx.save();
      ctx.clip();
      const sg = ctx.createLinearGradient(0, GROUND - H * s, 0, GROUND - H * s * (1 - snow));
      sg.addColorStop(0, 'rgba(255,255,255,0.95)'); sg.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = sg;
      ctx.fillRect(x - half * s, GROUND - H * s - 2, half * s * 2, H * s * snow);
      ctx.restore();
    }
    ctx.restore();
    label(ctx, name, x, GROUND - H * s - 30, a * M.seg(H * s, 30, 70), '#d7f5d0');
  }
  const HALLA = [[-0.75, 0.3], [-0.45, 0.62], [-0.2, 0.88], [-0.08, 0.99], [-0.03, 0.95], [0.03, 0.95], [0.08, 1.0], [0.2, 0.88], [0.45, 0.6], [0.75, 0.28]];
  const EVEREST = [[-0.8, 0.22], [-0.6, 0.4], [-0.45, 0.38], [-0.3, 0.62], [-0.18, 0.58], [-0.06, 0.86], [0, 1.0], [0.07, 0.9], [0.16, 0.76], [0.3, 0.8], [0.42, 0.55], [0.6, 0.46], [0.8, 0.2]];

  function clouds(ctx, s, V, t) {
    const lv = Math.log10(V);
    const a = M.seg(lv, 2.7, 3.2) * (1 - M.seg(lv, 4.3, 4.9));
    if (a <= 0) return;
    const r = M.rng(31);
    for (let i = 0; i < 9; i++) {
      const wx = (r() - 0.5) * 30000 + t * 40, alt = 1300 + r() * 2600, w = 1800 + r() * 3200;
      const cx = SX + wx * s, cy = GROUND - alt * s, cw = w * s;
      if (cx + cw < PX || cx - cw > PX + PW) continue;
      for (let k = 0; k < 4; k++) {
        const ox = (k - 1.5) * cw * 0.28, oy = Math.sin(k * 2.1) * cw * 0.05, rr = cw * (0.32 + 0.06 * Math.cos(k));
        const g = ctx.createRadialGradient(cx + ox, cy + oy, 0, cx + ox, cy + oy, rr);
        g.addColorStop(0, `rgba(255,240,235,${0.35 * a})`);
        g.addColorStop(1, 'rgba(255,240,235,0)');
        ctx.fillStyle = g;
        ctx.fillRect(cx + ox - rr, cy + oy - rr, rr * 2, rr * 2);
      }
    }
  }

  function altLine(ctx, alt, s, a, txt, icon, col, iconX) {
    if (a <= 0) return;
    const y = GROUND - alt * s;
    if (y < PY + 20 || y > GROUND) return;
    ctx.save();
    ctx.globalAlpha = a;
    ctx.strokeStyle = M.rgba(col, 0.85);
    ctx.lineWidth = 2.5;
    ctx.setLineDash([10, 9]);
    ctx.shadowColor = col; ctx.shadowBlur = 14;
    ctx.beginPath(); ctx.moveTo(PX + 20, y); ctx.lineTo(PX + PW - 20, y); ctx.stroke();
    ctx.restore();
    if (icon) M.text(ctx, icon, iconX, y + 4, { size: 54, align: 'center', base: 'middle', alpha: a });
    label(ctx, txt, Math.min(iconX + 150, PX + PW - 170), y - 34, a * M.seg(alt * s, 70, 130), col);
  }

  // ---------------------------------------------------------- 돈 탑
  function stack(ctx, h, s, t, st0) {
    if (h <= 0) return;
    const hp = h * s;
    const w = Math.max(0.154 * s, 34);
    const x0 = SX - w / 2, y1 = GROUND - hp;
    ctx.save();
    ctx.shadowColor = 'rgba(255,190,80,0.6)';
    ctx.shadowBlur = 30;
    const g = ctx.createLinearGradient(x0, 0, x0 + w, 0);
    g.addColorStop(0, '#b9802a'); g.addColorStop(0.3, '#f3cf7c'); g.addColorStop(0.55, '#ffe9b0'); g.addColorStop(1, '#c28a33');
    ctx.fillStyle = g;
    ctx.fillRect(x0, y1, w, hp);
    ctx.restore();
    // 묶음(100장=1cm) 무늬
    const bp = 0.01 * s;
    if (bp > 3) {
      ctx.save();
      ctx.beginPath(); ctx.rect(x0, y1, w, hp); ctx.clip();
      const n = Math.ceil(hp / bp);
      for (let i = 0; i < n; i++) {
        const y = GROUND - i * bp;
        ctx.fillStyle = `rgba(110,70,20,${Math.min(0.45, bp / 40)})`;
        ctx.fillRect(x0, y - 1.2, w, 1.2);
        if (bp > 9) {   // 지폐 결
          ctx.fillStyle = 'rgba(120,80,30,0.12)';
          for (let k = 1; k < 5; k++) ctx.fillRect(x0, y - (bp * k) / 5, w, 0.8);
        }
      }
      // 띠지
      if (w > 60) {
        const bw = Math.max(6, 0.028 * s);
        const bx = SX - bw / 2;
        const bg = ctx.createLinearGradient(bx, 0, bx + bw, 0);
        bg.addColorStop(0, '#e8e2d2'); bg.addColorStop(0.5, '#fbf8ef'); bg.addColorStop(1, '#ddd5c2');
        ctx.fillStyle = bg;
        ctx.fillRect(bx, y1, bw, hp);
        for (let i = 0; i < n && bp > 14; i++) {
          M.text(ctx, '5만원', SX, GROUND - i * bp - bp * 0.32, { size: Math.min(15, bp * 0.45), weight: 800, color: '#9a6a20', align: 'center' });
        }
      }
      ctx.restore();
    }
    // 꼭대기 빛
    const tg = ctx.createRadialGradient(SX, y1, 0, SX, y1, 90);
    tg.addColorStop(0, 'rgba(255,230,160,0.5)');
    tg.addColorStop(1, 'rgba(255,230,160,0)');
    ctx.save();
    ctx.globalCompositeOperation = 'lighter';
    ctx.fillStyle = tg;
    ctx.fillRect(SX - 90, y1 - 90, 180, 180);
    ctx.restore();
  }

  function ruler(ctx, V, s) {
    const raw = V / 5;
    const p = Math.pow(10, Math.floor(Math.log10(raw)));
    const step = [1, 2, 5, 10].map((m) => m * p).find((q) => q >= raw);
    ctx.save();
    const x = PX + 54;
    ctx.strokeStyle = 'rgba(255,255,255,0.35)';
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x, GROUND); ctx.lineTo(x, PY + 40); ctx.stroke();
    for (let v = step; v * s < GROUND - PY - 50; v += step) {
      const y = GROUND - v * s;
      ctx.beginPath(); ctx.moveTo(x - 10, y); ctx.lineTo(x + 10, y); ctx.stroke();
      M.text(ctx, fmtHshort(v), x + 18, y + 7, { size: 20, weight: 700, color: 'rgba(255,255,255,0.75)' });
    }
    ctx.restore();
  }

  // ---------------------------------------------------------- 프레임
  function frame(ctx, t) {
    const S = state(t);
    const s = VIEW / S.V;
    M.background(ctx, t, th);
    const hold = S.seg && S.seg.type === 'hold' ? S.seg : null;
    const holdAge = hold ? t - hold.t0 : -1;
    const shake = hold && st[hold.i].cmp.shake ? M.shakeOffset(holdAge, 10, 0.5) : [0, 0];
    ctx.save();
    ctx.translate(shake[0], shake[1]);
    const pa = M.ease.outCubic(M.seg(t, 1.55, 2.15));
    ctx.globalAlpha = pa;
    ctx.translate(0, (1 - pa) * 60);

    // ── 상단 카운터
    const amt = S.amount;
    const cy = 452;
    M.pill(ctx, '5만원권으로 쌓으면', M.W / 2, cy - 38, { size: 24, align: 'center', dot: th.accent, bg: 'rgba(255,255,255,0.07)' });
    M.text(ctx, amt > 0 ? M.fmt.won(amt) : '0원', M.W / 2, cy + 64, {
      size: 92, fam: 'title', align: 'center', grad: ['#ffffff', th.accentLight],
      shadow: { color: M.rgba(th.accent, 0.7), blur: 40, y: 0 }, maxW: 980,
    });
    M.text(ctx, `${sheets(amt)}  ·  높이 ${fmtHshort(S.h)}`, M.W / 2, cy + 118, { size: 30, weight: 700, color: '#d8deea', align: 'center', tab: true });

    // ── 세계 창 (패널 안을 잘라서 그림)
    M.panel(ctx, PX, PY, PW, PH, th);
    ctx.save();
    ctx.beginPath(); ctx.roundRect(PX, PY, PW, PH, 44); ctx.clip();
    drawSky(ctx, S.V, s, t);
    clouds(ctx, s, S.V, t);
    const pos = S.pos;
    mountain(ctx, 720, s, visA(8849 * s, pos, 5), 8849, 13000, EVEREST, ['#7d8db0', '#2e3650'], '에베레스트 8,849m', 0.32);
    mountain(ctx, 820, s, visA(1947 * s, pos, 4), 1947, 7000, HALLA, ['#5f8a68', '#1d3325'], '한라산 1,947m', 0.08);
    drawGround(ctx, S.V, s);
    lotte(ctx, 640, s, visA(555 * s, pos, 4));
    tower63(ctx, 760, s, visA(249 * s, pos, 3));
    apartment(ctx, 820, s, visA(20 * s, pos, 2));
    person(ctx, 760, s, visA(1.72 * s, pos, 1));
    bottle(ctx, 850, s, M.seg(t, 2.1, 2.5) * M.seg(0.2 * s, 4, 18));
    altLine(ctx, 11000, s, visA(11000 * s, pos, 5) * (1 - M.seg(11000 * s, 10, 4)), '여객기 약 11km', '✈️', '#9fd3ff', 600);
    altLine(ctx, 100000, s, visA(100000 * s, pos, 6), '우주 경계 100km', '', '#c4a8ff', 600);
    altLine(ctx, 400000, s, visA(400000 * s, pos, 7), '국제우주정거장 약 400km', '🛰️', '#7ee0ff', 700);
    // 낙하 중인 묶음 (처음 단계)
    stack(ctx, S.h, s, t);
    if (S.seg && S.seg.type === 'build' && S.k != null) {
      const k = S.k, i = Math.floor(k) + 1;
      if (i >= 1 && i <= 20) {
        const f = k - (i - 1);
        const bp = 0.01 * s, w = 0.154 * s;
        const yLand = GROUND - i * bp;
        const y = M.lerp(PY - 40, yLand, M.ease.inCubic(M.clamp(f)));
        const g = ctx.createLinearGradient(SX - w / 2, 0, SX + w / 2, 0);
        g.addColorStop(0, '#b9802a'); g.addColorStop(0.5, '#ffe9b0'); g.addColorStop(1, '#c28a33');
        ctx.fillStyle = g;
        ctx.fillRect(SX - w / 2, y, w, bp);
        ctx.fillStyle = '#f5efe1';
        ctx.fillRect(SX - 0.014 * s, y, 0.028 * s, bp);
      }
    }
    // 꼭대기 표시
    if (S.h > 0) {
      const ty = GROUND - S.h * s;
      ctx.save();
      ctx.strokeStyle = 'rgba(255,230,160,0.8)';
      ctx.setLineDash([6, 6]);
      ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(SX + 30, ty); ctx.lineTo(SX + 110, ty); ctx.stroke();
      ctx.restore();
      M.pill(ctx, fmtHshort(S.h), SX + 116, ty, { size: 26, bg: 'rgba(255,190,80,0.92)', color: '#2a1600', weight: 900, h: 44 });
    }
    ruler(ctx, S.V, s);
    // 단계 설명 배너
    if (hold || (S.seg && S.seg.type === 'build' && t > S.seg.t1 - 1.4)) {
      const i = hold ? hold.i : 0;
      const age = hold ? holdAge : t - (S.seg.t1 - 1.4);
      const c = st[i].cmp;
      M.banner(ctx, { icon: c.icon, title: c.title, sub: c.sub, date: st[i].label, color: c.color || th.accent }, age, PX + 24, PY + 24, PW - 48, 108, th, hold ? T.hold : 1.4);
    }
    ctx.restore();
    // 패널 테두리 (창틀)
    M.panel(ctx, PX, PY, PW, PH, th, { t, frameOnly: true });
    ctx.restore();
    if (hold) M.flash(ctx, holdAge, st[hold.i].cmp.shake ? 0.25 : 0.08);
    M.header(ctx, t, D, th);
    M.overlay(ctx, t);
    if (t >= T.end + 0.3) M.outro(ctx, t, T.end + 0.3, D.outro, th, { cta: D.cta });
  }

  return { init, frame };
})();
