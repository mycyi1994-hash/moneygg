// fx.js — 도파민 효과 팩 (모든 새 영상 공통)
//   콜드오픈 훅(결론 먼저) · 전환(되감기/슬래시/스와이프) · 카메라 흔들림·펀치 줌
//   파티클(폭죽·코인·돈다발·금괴·국기·이모지·불꽃) · 슬롯 숫자 · 도장 · 집중선 · 빛줄기
'use strict';
M.FX = (() => {
  const W = M.W, H = M.H;
  const TAU = Math.PI * 2;
  const rr = (r, a, b) => a + (b - a) * r();

  // ------------------------------------------------------------ 카메라 (흔들림 + 펀치 줌)
  // impacts: [{t, amp=18, zoom=0.05, dur=0.5, rot=0.006}]
  function cam(ctx, t, impacts = [], o = {}) {
    let dx = 0, dy = 0, z = 1, rot = 0;
    for (const im of impacts) {
      const age = t - im.t, dur = im.dur || 0.5;
      if (age < 0 || age > dur) continue;
      const k = 1 - age / dur;
      const amp = (im.amp == null ? 18 : im.amp) * k * k;
      dx += Math.sin(age * 83 + im.t * 7) * amp;
      dy += Math.cos(age * 71 + im.t * 3) * amp * 0.7;
      rot += Math.sin(age * 47 + im.t) * (im.rot == null ? 0.006 : im.rot) * k;
      z += (im.zoom == null ? 0.05 : im.zoom) * Math.exp(-age * 8);
    }
    if (o.drift) { dx += Math.sin(t * 0.7) * o.drift; dy += Math.cos(t * 0.55) * o.drift; }
    if (o.breathe) z += o.breathe * (0.5 + 0.5 * Math.sin(t * 1.3));
    z = Math.max(z, 1 + (Math.abs(dx) + Math.abs(dy)) * 2.4 / W);    // 가장자리 안 보이게
    ctx.translate(W / 2 + dx, H / 2 + dy);
    ctx.rotate(rot);
    ctx.scale(z, z);
    ctx.translate(-W / 2, -H / 2);
  }
  // 튀는 스케일 (값이 바뀔 때 펀치): 1 + amp * 감쇠 진동
  const punch = (age, amp = 0.18, f = 26, k = 7) =>
    (age < 0 ? 1 : 1 + amp * Math.exp(-age * k) * Math.cos(age * f));

  // ------------------------------------------------------------ 스프라이트 (캐시)
  function coinSprite(sym = '₩') {
    return M.cached('fx-coin-' + sym, 128, 128, (c) => {
      const g = c.createRadialGradient(46, 40, 6, 64, 64, 64);
      g.addColorStop(0, '#fff6b8'); g.addColorStop(0.35, '#ffd43b'); g.addColorStop(0.8, '#e09a00'); g.addColorStop(1, '#a86b00');
      c.beginPath(); c.arc(64, 64, 60, 0, TAU); c.fillStyle = g; c.fill();
      c.lineWidth = 6; c.strokeStyle = '#8a5600'; c.stroke();
      c.beginPath(); c.arc(64, 64, 46, 0, TAU); c.lineWidth = 4; c.strokeStyle = 'rgba(138,86,0,0.55)'; c.stroke();
      c.font = '900 64px "Pretendard"'; c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillStyle = '#a86b00'; c.fillText(sym, 66, 70);
      c.fillStyle = '#fff1a1'; c.fillText(sym, 63, 66);
    });
  }
  function billSprite(kind = 'won') {
    return M.cached('fx-bill-' + kind, 220, 104, (c) => {
      const col = kind === 'usd' ? ['#d9f2d0', '#7fb069', '#3d6b35'] : ['#ffe8b0', '#f0a83c', '#9a5a12'];
      c.beginPath(); c.roundRect(4, 4, 212, 96, 10); c.fillStyle = col[0]; c.fill();
      c.lineWidth = 5; c.strokeStyle = col[2]; c.stroke();
      c.beginPath(); c.roundRect(16, 16, 188, 72, 6); c.lineWidth = 3; c.strokeStyle = col[1]; c.stroke();
      c.beginPath(); c.ellipse(150, 52, 26, 30, 0, 0, TAU); c.fillStyle = col[1]; c.fill();
      c.font = '900 34px "Pretendard"'; c.textBaseline = 'middle'; c.fillStyle = col[2];
      c.fillText(kind === 'usd' ? '$100' : '50000', 26, 54);
    });
  }
  function goldSprite() {
    return M.cached('fx-gold', 200, 100, (c) => {
      c.beginPath(); c.moveTo(30, 16); c.lineTo(170, 16); c.lineTo(196, 92); c.lineTo(4, 92); c.closePath();
      const g = c.createLinearGradient(0, 16, 0, 92);
      g.addColorStop(0, '#fff3a6'); g.addColorStop(0.3, '#ffcc33'); g.addColorStop(1, '#c98a00');
      c.fillStyle = g; c.fill(); c.lineWidth = 5; c.strokeStyle = '#7a5200'; c.stroke();
      c.beginPath(); c.moveTo(30, 16); c.lineTo(170, 16); c.lineTo(160, 34); c.lineTo(40, 34); c.closePath();
      c.fillStyle = 'rgba(255,255,255,0.45)'; c.fill();
      c.font = '900 26px "Pretendard"'; c.textAlign = 'center'; c.fillStyle = '#7a5200'; c.fillText('999.9', 100, 72);
    });
  }
  const CONFETTI = ['#ff2e63', '#ffd600', '#2de2ff', '#39ff88', '#a259ff', '#ff8a00', '#ffffff'];

  // 파티클 하나 그리기
  function drawP(ctx, kind, x, y, size, rot, alpha, pick, o, age) {
    if (alpha <= 0.01 || x < -200 || x > W + 200 || y < -300 || y > H + 300) return;
    ctx.save();
    ctx.globalAlpha *= alpha;
    ctx.translate(x, y);
    switch (kind) {
      case 'confetti': {
        const cols = o.colors || CONFETTI;
        ctx.rotate(rot);
        ctx.scale(1, Math.cos(rot * 1.7 + pick * 9));
        ctx.fillStyle = cols[Math.floor(pick * cols.length) % cols.length];
        ctx.fillRect(-size * 0.32, -size * 0.16, size * 0.64, size * 0.32);
        break;
      }
      case 'coin': {
        ctx.rotate(rot * 0.2);
        ctx.scale(Math.max(0.12, Math.abs(Math.cos(rot))), 1);
        const s = coinSprite(o.sym || '₩');
        ctx.drawImage(s, -size / 2, -size / 2, size, size);
        break;
      }
      case 'bill': {
        ctx.rotate(rot * 0.35);
        ctx.scale(1, 0.35 + 0.65 * Math.abs(Math.cos(rot * 0.8 + pick * 5)));
        const s = billSprite(o.bill || 'won');
        ctx.drawImage(s, -size, -size * 0.47, size * 2, size * 0.94);
        break;
      }
      case 'gold': {
        ctx.rotate(rot * 0.25);
        const s = goldSprite();
        ctx.drawImage(s, -size, -size / 2, size * 2, size);
        break;
      }
      case 'emoji': {
        const list = o.emojis || ['🔥'];
        ctx.rotate(Math.sin(rot) * 0.4);
        M.text(ctx, list[Math.floor(pick * list.length) % list.length], 0, 0, { size, align: 'center', base: 'middle' });
        break;
      }
      case 'flag': {
        const list = o.flags || ['kr'];
        ctx.rotate(Math.sin(rot) * 0.5);
        M.flag(ctx, list[Math.floor(pick * list.length) % list.length], -size / 2, -size / 2, size, size, { shape: '1x1', circle: true });
        break;
      }
      case 'spark': {
        ctx.globalCompositeOperation = 'lighter';
        const col = (o.colors || ['#fff3a0'])[Math.floor(pick * (o.colors || [1]).length) % (o.colors || [1]).length];
        ctx.rotate(rot);
        const g = ctx.createLinearGradient(-size, 0, size, 0);
        g.addColorStop(0, M.rgba(col, 0)); g.addColorStop(0.5, M.rgba(col, 1)); g.addColorStop(1, M.rgba(col, 0));
        ctx.fillStyle = g; ctx.fillRect(-size, -size * 0.08, size * 2, size * 0.16);
        break;
      }
      case 'star': {
        ctx.rotate(rot);
        starPath(ctx, 0, 0, size / 2, size / 4.6, 5);
        ctx.fillStyle = (o.colors || ['#ffd600'])[Math.floor(pick * (o.colors || [1]).length) % (o.colors || [1]).length];
        ctx.fill(); ctx.lineWidth = Math.max(2, size * 0.08); ctx.strokeStyle = o.ink || '#111'; ctx.stroke();
        break;
      }
      case 'dust': {
        const k = 0.6 + age * 1.6;
        ctx.beginPath(); ctx.arc(0, 0, size * 0.5 * k, 0, TAU);
        ctx.fillStyle = o.color || 'rgba(255,255,255,0.75)'; ctx.fill();
        break;
      }
      case 'shard': {
        ctx.rotate(rot);
        ctx.beginPath(); ctx.moveTo(0, -size * 0.6); ctx.lineTo(size * 0.35, size * 0.4); ctx.lineTo(-size * 0.3, size * 0.25); ctx.closePath();
        ctx.fillStyle = o.color || 'rgba(200,230,255,0.85)'; ctx.fill();
        ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(255,255,255,0.9)'; ctx.stroke();
        break;
      }
      default: break;
    }
    ctx.restore();
  }
  function starPath(ctx, x, y, R, r, n = 5) {
    ctx.beginPath();
    for (let i = 0; i < n * 2; i++) {
      const a = -Math.PI / 2 + (i * Math.PI) / n, rad = i % 2 ? r : R;
      ctx.lineTo(x + Math.cos(a) * rad, y + Math.sin(a) * rad);
    }
    ctx.closePath();
  }

  // 한 번 터지는 파티클. o: {t0,x,y,n,kind,seed,speed[],angle[],g,life[],size[],spin,drag,stagger,...}
  function burst(ctx, t, o) {
    const age = t - o.t0;
    const lifeMax = (o.life || [1.2, 2.2])[1] + (o.stagger || 0);
    if (age < 0 || age > lifeMax) return;
    const r = M.rng(o.seed || 1);
    const k = o.drag == null ? 1.1 : o.drag, g = o.g == null ? 1500 : o.g;
    for (let i = 0; i < (o.n || 30); i++) {
      const ang = rr(r, ...(o.angle || [0, TAU]));
      const sp = rr(r, ...(o.speed || [700, 1500]));
      const life = rr(r, ...(o.life || [1.2, 2.2]));
      const size = rr(r, ...(o.size || [26, 48]));
      const spin = (r() - 0.5) * (o.spin == null ? 14 : o.spin);
      const rot0 = r() * TAU, pick = r(), delay = (o.stagger || 0) * r();
      const a = age - delay;
      if (a < 0 || a > life) continue;
      const dist = k > 0 ? (sp * (1 - Math.exp(-k * a))) / k : sp * a;
      const x = o.x + Math.cos(ang) * dist + (o.spreadX || 0) * (pick - 0.5);
      const y = o.y + Math.sin(ang) * dist + 0.5 * g * a * a;
      const alpha = 1 - M.ease.inQuad(M.seg(a, life * 0.6, life));
      drawP(ctx, o.kind || 'confetti', x, y, size, rot0 + spin * a, alpha, pick, o, a);
    }
  }
  // 위에서 계속 쏟아지는 파티클. o: {t0,t1,rate,kind,fall,size[],seed,sway,x0,x1}
  function rain(ctx, t, o) {
    const rate = o.rate || 18, t0 = o.t0 || 0, t1 = o.t1 == null ? 1e9 : o.t1;
    const fall = o.fall || 950, life = (H + 400) / (fall * 0.7);
    const i0 = Math.max(0, Math.floor((t - life - t0) * rate)), i1 = Math.floor((Math.min(t, t1) - t0) * rate);
    for (let i = i0; i <= i1; i++) {
      const born = t0 + i / rate, a = t - born;
      if (a < 0 || a > life) continue;
      const r = M.rng((o.seed || 7) * 7919 + i * 13);
      const x = rr(r, o.x0 == null ? -40 : o.x0, o.x1 == null ? W + 40 : o.x1);
      const size = rr(r, ...(o.size || [34, 64]));
      const sp = fall * (0.7 + 0.6 * r());
      const y = -160 + sp * a;
      const sway = Math.sin(a * (1.2 + r() * 2) + r() * 6) * (o.sway == null ? 36 : o.sway);
      drawP(ctx, o.kind || 'coin', x + sway, y, size, r() * 6 + a * (r() - 0.5) * 7, o.alpha == null ? 1 : o.alpha, r(), o, a);
    }
  }

  // ------------------------------------------------------------ 슬롯(오도미터) 숫자
  // value: 실수. o: {size, fam, weight, color, grad, stroke, shadow, align, dec, prefix, suffix, comma}
  function slot(ctx, value, x, y, o = {}) {
    const size = o.size || 120, dec = o.dec || 0;
    const sc = Math.pow(10, dec);
    const iv = Math.max(0, value) * sc;
    const intPart = Math.floor(iv / sc + 1e-9);
    const nInt = Math.max(1, String(intPart).length + (o.padInt || 0));
    const total = nInt + dec;
    const ts = { size, fam: o.fam || 'title', weight: o.weight || 900, color: o.color, grad: o.grad, stroke: o.stroke, shadow: o.shadow };
    const dw = M.measure(ctx, '0', ts), cwid = M.measure(ctx, ',', ts), pw = M.measure(ctx, '.', ts);
    const pre = o.prefix || '', suf = o.suffix || '';
    const preW = pre ? M.measure(ctx, pre, ts) : 0, sufW = suf ? M.measure(ctx, suf, { ...ts, size: o.sufSize || size }) : 0;
    // 글자 배치 (높은 자리부터)
    const cells = [];
    for (let p = total - 1; p >= 0; p--) {
      cells.push({ p });
      const intPos = p - dec;               // 정수부 자리(0=일의 자리)
      if (o.comma !== false && intPos > 0 && intPos % 3 === 0) cells.push({ ch: ',' });
      if (dec && p === dec) cells.push({ ch: '.' });
    }
    let wsum = preW + sufW + (o.gap || 0);
    cells.forEach((c) => { wsum += c.ch === ',' ? cwid : c.ch === '.' ? pw : dw; });
    let cx = o.align === 'left' ? x : o.align === 'right' ? x - wsum : x - wsum / 2;
    if (pre) { M.text(ctx, pre, cx, y, ts); cx += preW; }
    const rowH = size * 1.12;
    // 오도미터: 맨 아랫자리는 연속으로 돌고, 윗자리는 바로 아랫자리가 9→0 으로 넘어갈 때만 같이 돈다
    const roll = {};
    for (let p = 0; p < total; p++) {
      const place = Math.pow(10, p);
      const dgt = Math.floor(iv / place + 1e-9) % 10;
      if (p === 0) roll[0] = { d: dgt, f: iv - Math.floor(iv + 1e-9) };
      else roll[p] = { d: dgt, f: roll[p - 1].d === 9 ? roll[p - 1].f : 0 };
    }
    for (const c of cells) {
      if (c.ch) { M.text(ctx, c.ch, cx, y, ts); cx += c.ch === ',' ? cwid : pw; continue; }
      const place = Math.pow(10, c.p);
      const d = roll[c.p].d;
      let f = Math.max(0, roll[c.p].f);
      if (o.static || f < 1e-6) f = 0;
      // 앞자리 0 은 숨김 (정수부 맨 앞)
      const lead = c.p - dec >= 1 && Math.floor(iv / place) === 0 && f === 0;
      if (!lead) {
        ctx.save();
        const sw = ts.stroke ? ts.stroke.width / 2 : 0;
        ctx.beginPath(); ctx.rect(cx - size * 0.3, y - size * 0.86 - sw, dw + size * 0.6, size * 1.0 + sw * 2); ctx.clip();
        const yy = y - f * rowH;
        const moving = f > 0.02 && f < 0.98;
        if (moving && o.blur !== false) {          // 굴러가는 잔상
          for (const k of [-0.18, 0.18]) {
            M.text(ctx, String(d), cx + dw / 2, yy + k * rowH, { ...ts, align: 'center', alpha: 0.25 });
            M.text(ctx, String((d + 1) % 10), cx + dw / 2, yy + rowH + k * rowH, { ...ts, align: 'center', alpha: 0.25 });
          }
        }
        M.text(ctx, String(d), cx + dw / 2, yy, { ...ts, align: 'center' });
        if (f > 0.001) M.text(ctx, String((d + 1) % 10), cx + dw / 2, yy + rowH, { ...ts, align: 'center' });
        ctx.restore();
      }
      cx += dw;
    }
    if (suf) M.text(ctx, suf, cx + (o.gap || 0), y, { ...ts, size: o.sufSize || size });
    return wsum;
  }

  // ------------------------------------------------------------ 도장 (쾅!)
  function stampSprite(s, col, size) {
    const key = `fx-stamp-${s}-${col}-${size}`;
    const tw = Math.ceil(M.measure(M.ctx, s, { size, fam: 'title' }) + size * 0.9), th = Math.ceil(size * 1.45);
    return M.cached(key, tw + 20, th + 20, (c) => {
      c.translate(10, 10);
      c.strokeStyle = col; c.lineWidth = size * 0.09;
      c.beginPath(); c.roundRect(size * 0.05, size * 0.05, tw - size * 0.1, th - size * 0.1, size * 0.16); c.stroke();
      c.lineWidth = size * 0.035;
      c.beginPath(); c.roundRect(size * 0.16, size * 0.16, tw - size * 0.32, th - size * 0.32, size * 0.08); c.stroke();
      c.font = `${size}px "BlackHanSans", "Pretendard"`; c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillStyle = col; c.fillText(s, tw / 2, th / 2 + size * 0.04);
      // 잉크 얼룩 (구멍)
      c.globalCompositeOperation = 'destination-out';
      const r = M.rng(s.length * 97 + size);
      for (let i = 0; i < 260; i++) {
        c.globalAlpha = 0.25 + r() * 0.6;
        c.beginPath(); c.arc(r() * tw, r() * th, 0.6 + r() * size * 0.035, 0, TAU); c.fill();
      }
    });
  }
  // age: 찍힌 뒤 경과초
  function stamp(ctx, s, x, y, age, o = {}) {
    if (age < 0) return;
    const size = o.size || 96, col = o.color || '#e8202a';
    const k = M.ease.outCubic(M.seg(age, 0, 0.14));
    const sc = M.lerp(o.from || 3.0, 1, k) * punch(age - 0.14, 0.07, 30, 9);
    const a = M.seg(age, 0, 0.07) * (o.alpha == null ? 1 : o.alpha);
    const img = stampSprite(s, col, size);
    ctx.save();
    ctx.globalAlpha *= a;
    ctx.translate(x, y); ctx.rotate(o.rot == null ? -0.14 : o.rot); ctx.scale(sc, sc);
    if (o.bg) { ctx.fillStyle = o.bg; ctx.beginPath(); ctx.roundRect(-img.width / 2 + 12, -img.height / 2 + 12, img.width - 24, img.height - 24, size * 0.16); ctx.fill(); }
    ctx.drawImage(img, -img.width / 2, -img.height / 2);
    ctx.restore();
    // 먼지
    if (o.dust !== false) burst(ctx, age + 1000, { t0: 1000 + 0.12, x, y, n: 14, kind: 'dust', seed: s.length + 3, speed: [260, 520], life: [0.35, 0.6], size: [18, 34], g: 0, drag: 6, color: o.dustColor || 'rgba(255,255,255,0.6)' });
  }

  // ------------------------------------------------------------ 집중선 / 빛줄기 / 충격파
  function speedLines(ctx, cx, cy, t, o = {}) {
    const n = o.n || 80, r0 = o.r0 || 300, col = o.color || '#000';
    const f = Math.floor(t * (o.fps || 14));
    const r = M.rng(f * 31 + (o.seed || 1));
    const R = Math.hypot(W, H);
    ctx.save(); ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha; ctx.fillStyle = col;
    for (let i = 0; i < n; i++) {
      const ang = r() * TAU, half = (o.w || 0.012) * (0.4 + r());
      const ri = r0 * (0.75 + r() * 0.7);
      ctx.beginPath();
      ctx.moveTo(cx + Math.cos(ang) * ri, cy + Math.sin(ang) * ri);
      ctx.lineTo(cx + Math.cos(ang + half) * R, cy + Math.sin(ang + half) * R);
      ctx.lineTo(cx + Math.cos(ang - half) * R, cy + Math.sin(ang - half) * R);
      ctx.closePath(); ctx.fill();
    }
    ctx.restore();
  }
  function rays(ctx, cx, cy, t, o = {}) {
    const n = o.n || 18, R = Math.hypot(W, H);
    ctx.save(); ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    ctx.translate(cx, cy); ctx.rotate(t * (o.speed == null ? 0.25 : o.speed));
    ctx.fillStyle = o.color || 'rgba(255,255,255,0.12)';
    for (let i = 0; i < n; i++) {
      const a0 = (i / n) * TAU, a1 = a0 + (TAU / n) * (o.duty || 0.5);
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R, a0, a1); ctx.closePath(); ctx.fill();
    }
    ctx.restore();
  }
  function shock(ctx, x, y, age, o = {}) {
    const dur = o.dur || 0.55;
    if (age < 0 || age > dur) return;
    const p = age / dur, r = M.lerp(o.r0 || 40, o.r1 || 620, M.ease.outCubic(p));
    ctx.save();
    ctx.globalAlpha *= (1 - p) * (o.alpha == null ? 0.9 : o.alpha);
    ctx.lineWidth = (o.lw || 26) * (1 - p) + 2;
    ctx.strokeStyle = o.color || '#fff';
    ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.stroke();
    ctx.restore();
  }
  function flash(ctx, age, o = {}) {
    const dur = o.dur || 0.28, a = (o.a || 0.75) * (1 - M.seg(age, 0, dur));
    if (age < 0 || a <= 0) return;
    ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = o.color || '#fff'; ctx.fillRect(-50, -50, W + 100, H + 100); ctx.restore();
  }

  // ------------------------------------------------------------ 레이어 (전환용 오프스크린)
  const layers = {};
  function layer(name) {
    if (!layers[name]) layers[name] = M.canvas(W, H);
    const c = layers[name].getContext('2d');
    c.setTransform(1, 0, 0, 1, 0, 0);
    c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.filter = 'none';
    c.clearRect(0, 0, W, H);
    return c;
  }
  // 화면 글리치: 가로 띠를 밀어내기 (현재 캔버스 내용 기준)
  function glitch(ctx, t, amount = 1, o = {}) {
    if (amount <= 0.01) return;
    const src = layer('glitch-src');
    src.drawImage(ctx.canvas, 0, 0);
    const f = Math.floor(t * 30), r = M.rng(f * 17 + 5);
    const n = Math.round(6 + 14 * amount);
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    for (let i = 0; i < n; i++) {
      const y = Math.floor(r() * H), h = Math.floor(8 + r() * 90 * amount);
      const dx = (r() - 0.5) * 160 * amount;
      ctx.drawImage(src.canvas, 0, y, W, h, dx, y, W, h);
      if (r() < 0.35) {
        ctx.globalCompositeOperation = 'lighter';
        ctx.globalAlpha = 0.35 * amount;
        ctx.drawImage(src.canvas, 0, y, W, h, dx + 14, y, W, h);
        ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
      }
    }
    if (o.bars !== false) {
      for (let i = 0; i < 3; i++) {
        const y = (r() * H) | 0;
        ctx.fillStyle = `rgba(255,255,255,${0.12 + 0.2 * r() * amount})`;
        ctx.fillRect(0, y, W, 2 + r() * 5);
      }
    }
    ctx.restore();
  }

  // ------------------------------------------------------------ 콜드오픈 훅 (0~1.2초) + 전환 (1.2~1.7초)
  // cfg: {style:'comic'|'app'|'arcade', pre, big, post, bigSize, accent, burst:{kind,...}, bg(ctx,t), trans:'slash'|'vhs'|'swipe', rewindTo:'1997'}
  const HOOK = { pre: 0.04, big: 0.30, post: 0.62, out: 1.2, in: 1.7 };
  const STY = {
    comic: { preC: '#111', bigGrad: ['#fff9c4', '#ffd600', '#ff8a00'], bigStroke: '#111', postBg: '#ff2e3a', postC: '#fff', fam: 'title' },
    app: { preC: '#191f28', bigGrad: null, bigC: '#f04452', bigStroke: null, postBg: '#191f28', postC: '#fff', fam: null },
    arcade: { preC: '#2de2ff', bigGrad: ['#ffffff', '#ffd400'], bigStroke: null, postBg: '#ff2bd6', postC: '#fff', fam: 'pixel' },
  };
  const FAST = { pre: 0, big: 0, post: 0.45 };
  const hk = (cfg) => (cfg && cfg.fast ? FAST : HOOK);
  function hookImpacts(cfg) {
    if (cfg && cfg.fast) return [{ t: 0.0, amp: 26, zoom: 0.06, dur: 0.5 }, { t: FAST.post, amp: 10, zoom: 0.025, dur: 0.3 }];
    return [{ t: HOOK.big, amp: 34, zoom: 0.09, dur: 0.6 }, { t: HOOK.post, amp: 8, zoom: 0.02, dur: 0.3 }];
  }
  function drawHook(ctx, t, cfg) {
    const s = STY[cfg.style] || STY.comic;
    ctx.save();
    cam(ctx, t, hookImpacts(cfg));
    if (cfg.bg) cfg.bg(ctx, t);
    const cy = cfg.cy || 900;
    const TM = hk(cfg);
    // 뒤 효과 (스타일별)
    const bigAge = t - TM.big;
    if (cfg.style === 'comic') {
      if (bigAge >= 0) {
        speedLines(ctx, W / 2, cy, t, { n: 90, r0: 360, color: '#111', alpha: 0.85 * (1 - 0.5 * M.seg(bigAge, 0.2, 0.9)) });
        if (M.CMX) M.CMX.boom(ctx, W / 2, cy - 20, 470 * M.ease.outBack(M.seg(bigAge, 0, 0.22)), { fill: cfg.accent || '#ff2e3a', rot: t * 0.3, spikes: 18 });
      }
    } else if (cfg.style === 'arcade') {
      if (bigAge >= 0) rays(ctx, W / 2, cy, t, { n: 16, color: M.rgba(cfg.accent || '#ff2bd6', 0.16), speed: 0.6 });
    } else {
      if (bigAge >= 0) rays(ctx, W / 2, cy, t, { n: 20, color: M.rgba(cfg.accent || '#2f6bff', 0.07), speed: 0.4 });
    }
    // 주제 그림 (국기·칩·지폐 등) — 숫자 뒤
    if (cfg.art) { ctx.save(); cfg.art(ctx, t, cy); ctx.restore(); }
    // 윗줄
    const pa = cfg.fast ? 1 : M.seg(t, HOOK.pre, HOOK.pre + 0.2);
    if (pa > 0) {
      const sc = cfg.fast ? 0.94 + 0.06 * M.ease.outBack(M.seg(t, 0, 0.2)) : 0.6 + 0.4 * M.ease.outBack(pa);
      ctx.save(); ctx.translate(W / 2, cy - 250 + (1 - M.ease.outCubic(pa)) * -50); ctx.scale(sc, sc);
      if (cfg.style === 'comic' && M.CMX) M.CMX.caption(ctx, cfg.pre, 0, 0, { size: cfg.preSize || 58, align: 'center' });
      else if (cfg.style === 'arcade') M.ARC.glitch(ctx, cfg.pre, 0, 18, cfg.preSize || 62, pa, { color: s.preC });
      else M.text(ctx, cfg.pre, 0, 18, { size: cfg.preSize || 70, weight: 900, color: s.preC, align: 'center', maxW: 980 });
      ctx.restore();
    }
    // 큰 숫자 (쾅)
    if (bigAge >= 0) {
      const k = M.ease.outCubic(M.seg(bigAge, 0, 0.18));
      const sc = M.lerp(cfg.fast ? 1.06 : 2.6, 1, k) * punch(bigAge - 0.18, 0.06, 24, 6) * (1 + 0.025 * Math.sin(t * 9) * M.seg(bigAge, 0.5, 0.8));
      const size = cfg.bigSize || 200;
      const ghost = (1 - M.seg(bigAge, 0, 0.5)) * (cfg.fast ? 12 : 26) + 3;
      ctx.save(); ctx.translate(W / 2, cy); ctx.scale(sc, sc);
      if (cfg.burst !== false) { ctx.restore(); burst(ctx, t, { t0: TM.big + 0.02, x: W / 2, y: cy, n: 46, seed: 3, speed: [900, 1900], life: [1.0, 1.6], ...(cfg.burst || {}) }); ctx.save(); ctx.translate(W / 2, cy); ctx.scale(sc, sc); }
      const base = { fam: s.fam || undefined, weight: 900, size, align: 'center', maxW: cfg.fast ? 900 : 960 };
      if (cfg.style === 'arcade') base.fam = 'title';
      // 색 번짐 잔상
      ctx.save(); ctx.globalCompositeOperation = cfg.style === 'app' ? 'multiply' : 'lighter';
      M.text(ctx, cfg.big, -ghost, size * 0.36, { ...base, color: cfg.style === 'app' ? 'rgba(47,107,255,0.45)' : 'rgba(255,40,90,0.75)' });
      M.text(ctx, cfg.big, ghost, size * 0.36, { ...base, color: cfg.style === 'app' ? 'rgba(240,68,82,0.45)' : 'rgba(40,220,255,0.75)' });
      ctx.restore();
      if (cfg.style === 'comic') {
        M.text(ctx, cfg.big, 10, size * 0.36 + 12, { ...base, color: '#111', stroke: { color: '#111', width: size * 0.2 } });
        M.text(ctx, cfg.big, 0, size * 0.36, { ...base, grad: s.bigGrad, stroke: { color: '#111', width: size * 0.12 } });
      } else if (cfg.style === 'arcade') {
        M.text(ctx, cfg.big, 0, size * 0.36, { ...base, grad: s.bigGrad, shadow: { color: cfg.accent || '#ff2bd6', blur: 50, y: 0 } });
      } else {
        M.text(ctx, cfg.big, 0, size * 0.36, { ...base, color: cfg.bigColor || s.bigC, shadow: { color: 'rgba(240,68,82,0.35)', blur: 40, y: 10 } });
      }
      // 반짝 훑기
      const sw = M.seg(bigAge, 0.45, 0.95);
      if (sw > 0 && sw < 1) M.text(ctx, cfg.big, 0, size * 0.36, { ...base, hgrad: [[sw - 0.15, 'rgba(255,255,255,0)'], [sw, 'rgba(255,255,255,0.9)'], [sw + 0.15, 'rgba(255,255,255,0)']] });
      ctx.restore();
      // fast 훅은 0초 첫 프레임이 깨끗하게 보이도록 충격파를 한 프레임 늦게 시작
      shock(ctx, W / 2, cy, bigAge - (cfg.fast ? 0.04 : 0), { color: cfg.style === 'app' ? M.rgba(cfg.accent || '#2f6bff', 0.6) : '#fff', r1: 760 });
    }
    // 아랫줄
    const qa = M.seg(t, TM.post, TM.post + 0.2);
    if (qa > 0) {
      const sc = 0.5 + 0.5 * M.ease.outBack(qa);
      ctx.save(); ctx.translate(W / 2, cy + 250 + (1 - M.ease.outCubic(qa)) * 60); ctx.rotate(cfg.style === 'comic' ? -0.03 : 0); ctx.scale(sc, sc);
      const size = cfg.postSize || 56;
      const tw = Math.min(960, M.measure(ctx, cfg.post, { size, weight: 900, fam: cfg.style === 'arcade' ? 'pixel' : undefined }) + 70);
      ctx.beginPath(); ctx.roundRect(-tw / 2, -size * 0.95, tw, size * 1.75, cfg.style === 'comic' ? 8 : size);
      ctx.fillStyle = cfg.postBg || s.postBg; ctx.fill();
      if (cfg.style === 'comic') { ctx.lineWidth = 7; ctx.strokeStyle = '#111'; ctx.stroke(); }
      M.text(ctx, cfg.post, 0, size * 0.33, { size, weight: 900, color: s.postC, align: 'center', fam: cfg.style === 'arcade' ? 'pixel' : undefined, maxW: tw - 50 });
      ctx.restore();
    }
    // 마스코트 리액션
    if (cfg.mascot && M.MASCOT) {
      const mc = cfg.mascot;
      M.MASCOT.pop(ctx, mc.x || 200, mc.y || 1470, mc.s || 1.1, mc.mood || 'shock', t, mc.t0 == null ? 0.25 : mc.t0, { flip: mc.flip });
      if (mc.say && t > (mc.t0 == null ? 0.25 : mc.t0) + 0.3) M.MASCOT.say(ctx, mc.say, mc.sayX || 470, mc.sayY || 1250, { size: 40, tx: (mc.x || 190) + 60, ty: (mc.y || 1450) - 300, comic: cfg.style === 'comic' });
    }
    ctx.restore();
    if (cfg.fast) flash(ctx, t - 0.08, { a: cfg.style === 'app' ? 0.3 : 0.45, dur: 0.18 });
    else flash(ctx, bigAge, { a: cfg.style === 'app' ? 0.55 : 0.8, dur: 0.22 });
  }

  // 메인 장면과 합치기. drawMain(ctx, t) 는 1.7초 이후 본편을 그림
  function withHook(ctx, t, cfg, drawMain) {
    if (t >= HOOK.in) { drawMain(ctx, t); return; }
    if (t < HOOK.out) { drawHook(ctx, t, cfg); return; }
    const p = (t - HOOK.out) / (HOOK.in - HOOK.out);
    const kind = cfg.trans || (cfg.style === 'arcade' ? 'vhs' : cfg.style === 'app' ? 'swipe' : 'slash');
    if (kind === 'vhs') {
      // 되감기: 훅 화면이 지지직 → ◀◀ 연도 → 본편으로 컷
      if (p < 0.82) {
        drawHook(ctx, HOOK.out - p * 0.9, cfg);     // 거꾸로 감기는 느낌
        glitch(ctx, t, 0.6 + 0.6 * p);
        ctx.save();
        ctx.fillStyle = `rgba(0,0,0,${0.25 + 0.35 * p})`; ctx.fillRect(0, 0, W, H);
        const r = M.rng(Math.floor(t * 30) + 9);
        for (let i = 0; i < 5; i++) { ctx.fillStyle = `rgba(255,255,255,${0.08 + r() * 0.14})`; ctx.fillRect(0, r() * H, W, 10 + r() * 50); }
        const lab = cfg.rewindTo ? `◀◀ ${Math.round(M.lerp(cfg.rewindFrom || 2026, +cfg.rewindTo, M.ease.inQuad(M.seg(p, 0.05, 0.8))))}` : '◀◀ REWIND';
        M.text(ctx, lab, W / 2, H / 2 + 40, { fam: 'pixel', size: 120, weight: 700, color: '#fff', align: 'center', shadow: { color: '#2de2ff', blur: 30, y: 0 } });
        M.text(ctx, 'PLAY ▶', 120, 200, { fam: 'pixel', size: 44, weight: 700, color: 'rgba(255,255,255,0.0)' });
        ctx.restore();
      } else {
        drawMain(ctx, t);
        glitch(ctx, t, 1 - M.seg(p, 0.82, 1));
        flash(ctx, (p - 0.82) * 0.5, { a: 0.6, dur: 0.12 });
      }
      return;
    }
    if (kind === 'swipe') {
      const mc = layer('main'); drawMain(mc, t);
      const hc = layer('hook'); drawHook(hc, HOOK.out, cfg);
      const e = M.ease.inOutCubic(p);
      ctx.save();
      ctx.drawImage(mc.canvas, 0, H * (1 - e) * 0.9);
      for (let i = 0; i < 4; i++) { ctx.globalAlpha = i === 0 ? 1 : 0.18; ctx.drawImage(hc.canvas, 0, -H * e - i * 40 * Math.sin(Math.PI * p)); }
      ctx.restore();
      return;
    }
    // slash: 대각선 띠가 쓸고 지나가며 본편 등장 (만화 컷 넘김)
    const mc = layer('main'); drawMain(mc, t);
    const hc = layer('hook'); drawHook(hc, HOOK.out + p * 0.3, cfg);
    const e = M.ease.inOutCubic(p);
    const off = M.lerp(-700, W + H * 0.6 + 700, e);
    ctx.drawImage(hc.canvas, 0, 0);
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(off, 0); ctx.lineTo(off - H * 0.6, H); ctx.lineTo(-2000, H); ctx.lineTo(-2000, 0); ctx.closePath();
    ctx.clip();
    ctx.drawImage(mc.canvas, 0, 0);
    ctx.restore();
    // 경계 띠
    ctx.save();
    ctx.beginPath();
    const bw = 110;
    ctx.moveTo(off, 0); ctx.lineTo(off + bw, 0); ctx.lineTo(off + bw - H * 0.6, H); ctx.lineTo(off - H * 0.6, H); ctx.closePath();
    ctx.fillStyle = cfg.accent || '#ff2e3a'; ctx.fill();
    ctx.lineWidth = 10; ctx.strokeStyle = '#111'; ctx.stroke();
    ctx.restore();
  }
  // 훅 효과음 (렌더러가 음악에 섞음)
  function hookSfx(cfg = {}) {
    const kind = cfg.trans || (cfg.style === 'arcade' ? 'vhs' : cfg.style === 'app' ? 'swipe' : 'slash');
    if (cfg.fast) {
      const out = [
        { t: 0.0, type: 'hit', gain: 1.0 },
        { t: FAST.post, type: 'pop', gain: 0.85 },
        { t: HOOK.out, type: kind === 'vhs' ? 'rewind' : 'swoosh', gain: 0.9, dur: HOOK.in - HOOK.out },
        { t: HOOK.in, type: 'drop', gain: 0.9 },
      ];
      if (cfg.mascot) out.push({ t: cfg.mascot.t0 == null ? 0.25 : cfg.mascot.t0, type: 'pop', gain: 0.6 });
      return out;
    }
    return [
      { t: HOOK.pre, type: 'whoosh', gain: 0.7 },
      { t: HOOK.big, type: 'hit', gain: 1.0 },
      { t: HOOK.post, type: 'pop', gain: 0.8 },
      { t: HOOK.out, type: kind === 'vhs' ? 'rewind' : 'swoosh', gain: 0.9, dur: HOOK.in - HOOK.out },
      { t: HOOK.in, type: 'drop', gain: 0.9 },
    ];
  }

  // 단어가 하나씩 톡톡 튀어나오는 한 줄. words: 문자열(공백 구분) 또는 [[단어, 색], ...]
  function kinetic(ctx, words, x, y, t, t0, o = {}) {
    const list = typeof words === 'string' ? words.split(' ').map((w) => [w, o.color]) : words;
    const size = o.size || 60, gap = o.gap == null ? size * 0.28 : o.gap, step = o.step || 0.07;
    const ts = { size, weight: o.weight || 900, fam: o.fam, stroke: o.stroke, shadow: o.shadow };
    const ws = list.map(([w]) => M.measure(ctx, w, ts));
    const total = ws.reduce((a, b) => a + b, 0) + gap * (list.length - 1);
    let cx = o.align === 'left' ? x : o.align === 'right' ? x - total : x - total / 2;
    list.forEach(([w, col], i) => {
      const age = t - t0 - i * step;
      if (age >= 0) {
        const k = M.ease.outBack(M.seg(age, 0, 0.22));
        ctx.save();
        ctx.translate(cx + ws[i] / 2, y - size * 0.3);
        ctx.scale(k, k);
        ctx.rotate((1 - k) * 0.3);
        M.text(ctx, w, 0, size * 0.3, { ...ts, color: col || o.color || '#fff', grad: o.grad, align: 'center', alpha: M.seg(age, 0, 0.08) });
        ctx.restore();
      }
      cx += ws[i] + gap;
    });
    return total;
  }
  // ------------------------------------------------------------ 댓글 질문 엔딩 ("구독하세요" 대신)
  // cfg: {style, recap:[큰 줄, 보조 줄...], question, a, b, source, mascot('point'|...), bg(ctx,t), accent}
  function askOutro(ctx, t, t0, cfg) {
    const age = t - t0;
    if (age < 0) return;
    const st = cfg.style || 'comic';
    const E = M.ease;
    if (cfg.bg) cfg.bg(ctx, t);
    const ink = st === 'arcade' ? '#ffffff' : '#111';
    const sub = st === 'arcade' ? '#c9c2ff' : st === 'app' ? '#4e5968' : '#333';
    const acc = cfg.accent || (st === 'arcade' ? '#ffd400' : st === 'app' ? '#2f6bff' : '#e8202a');
    const card = (x, y, w, h, fill, rot = 0) => {
      if (st === 'comic' && M.CMX) M.CMX.panel(ctx, x, y, w, h, { fill, rot, shadow: 10, lw: 7 });
      else if (st === 'app' && M.APP) M.APP.card(ctx, x, y, w, h, { r: 36, fill });
      else if (M.ARC) M.ARC.hudBox(ctx, x, y, w, h, fill || '#2de2ff');
    };
    // 요약 (위)
    const recap = cfg.recap || [];
    recap.forEach((line, i) => {
      const ra = E.outCubic(M.seg(age, 0.05 + i * 0.12, 0.4 + i * 0.12));
      if (ra <= 0) return;
      const y = 330 + (i === 0 ? 0 : 50 + i * 74);
      ctx.save(); ctx.globalAlpha *= ra; ctx.translate(0, (1 - ra) * 40);
      if (i === 0) {
        if (st === 'comic' && M.CMX) M.CMX.title(ctx, line, W / 2, y, { size: 82, grad: ['#ffffff', '#ffd600'] });
        else if (st === 'arcade') M.text(ctx, line, W / 2, y, { fam: 'title', size: 82, align: 'center', grad: ['#ffffff', '#ffd400'], shadow: { color: '#ff2bd6', blur: 30, y: 0 }, maxW: 980 });
        else M.text(ctx, line, W / 2, y, { size: 74, weight: 900, color: acc, align: 'center', maxW: 980 });
      } else M.text(ctx, line, W / 2, y, { size: 48, weight: 900, color: st === 'comic' ? '#111' : sub, align: 'center', maxW: 980 });
      ctx.restore();
    });
    // 질문
    const qa = E.outBack(M.seg(age, 0.55, 0.85));
    if (qa > 0) {
      ctx.save(); ctx.translate(W / 2, 700); ctx.scale(qa, qa);
      const ql = String(cfg.question || '').split('\n');
      ql.forEach((l, i) => M.text(ctx, l, 0, (i - (ql.length - 1) / 2) * 82 + 24, { size: 70, weight: 900, color: ink, align: 'center', maxW: 980,
        stroke: st === 'comic' ? { color: '#fff', width: 14 } : null, shadow: st === 'arcade' ? { color: acc, blur: 24, y: 0 } : null }));
      ctx.restore();
    }
    // A / B 선택지
    [['A', cfg.a, '#ff2e63'], ['B', cfg.b, '#2f6bff']].forEach(([lab, txt, col], i) => {
      const oa = E.outBack(M.seg(age, 0.9 + i * 0.15, 1.2 + i * 0.15));
      if (oa <= 0 || !txt) return;
      const x = i ? 560 : 70, y = 830, w = 450, h = 210;
      const pulse = 1 + 0.035 * Math.sin((age - i * 0.5) * 6) * M.seg(age, 1.4, 1.6);
      ctx.save(); ctx.translate(x + w / 2, y + h / 2); ctx.scale(oa * pulse, oa * pulse); ctx.translate(-(x + w / 2), -(y + h / 2));
      card(x, y, w, h, st === 'arcade' ? col : '#ffffff', i ? 0.012 : -0.012);
      ctx.beginPath(); ctx.arc(x + 70, y + h / 2, 46, 0, Math.PI * 2); ctx.fillStyle = col; ctx.fill();
      if (st === 'comic') { ctx.lineWidth = 6; ctx.strokeStyle = '#111'; ctx.stroke(); }
      M.text(ctx, lab, x + 70, y + h / 2 + 22, { fam: 'title', size: 62, color: '#fff', align: 'center' });
      const tl = String(txt).split('\n');
      tl.forEach((l, j) => M.text(ctx, l, x + 135, y + h / 2 + 17 + (j - (tl.length - 1) / 2) * 56, { size: 46, weight: 900, color: st === 'arcade' ? '#fff' : '#111', maxW: w - 160 }));
      ctx.restore();
    });
    // 댓글 유도
    const ca = M.seg(age, 1.4, 1.7);
    if (ca > 0) {
      const b = 1 + 0.05 * Math.sin(age * 7);
      ctx.save(); ctx.translate(W / 2 + 120, 1130); ctx.scale(b * ca, b * ca);
      const msg = cfg.cta || '댓글로 A, B 골라줘!';
      const tw = M.measure(ctx, msg, { size: 56, weight: 900 }) + 90;
      ctx.beginPath(); ctx.roundRect(-tw / 2, -50, tw, 100, st === 'comic' ? 10 : 50);
      ctx.fillStyle = st === 'arcade' ? '#ff2bd6' : acc; ctx.fill();
      if (st === 'comic') { ctx.lineWidth = 7; ctx.strokeStyle = '#111'; ctx.stroke(); }
      M.text(ctx, msg, 0, 20, { size: 56, weight: 900, color: '#fff', align: 'center' });
      ctx.restore();
    }
    // 출처 (30px 이상)
    if (cfg.source) {
      const sl = String(cfg.source).split('\n');
      sl.forEach((l, i) => M.text(ctx, l, 680, 1300 + i * 40, { size: 30, weight: 700, color: st === 'arcade' ? '#a99ce0' : '#555', align: 'center', maxW: 700, alpha: M.seg(age, 1.0, 1.3) }));
    }
    // 마스코트
    if (M.MASCOT) M.MASCOT.pop(ctx, 190, 1470, 1.05, cfg.mascot || 'point', t, t0 + 0.35);
  }

  // 값이 변할 때 쓰는 보간 헬퍼
  const count = (t, t0, t1, v0, v1, ease = M.ease.outCubic) => v0 + (v1 - v0) * ease(M.seg(t, t0, t1));

  return {
    kinetic, count, askOutro, FAST,
    HOOK, cam, punch, burst, rain, slot, stamp, speedLines, rays, shock, flash, layer, glitch,
    drawHook, withHook, hookSfx, hookImpacts, starPath, drawP, coinSprite, billSprite, goldSprite, CONFETTI,
  };
})();
