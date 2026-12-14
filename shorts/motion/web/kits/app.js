// kits/app.js — B안 디자인 키트: 핀테크 앱 (밝은 배경·둥근 카드·큰 숫자·알림)
'use strict';
M.APP = (() => {
  const BG = '#f2f4f6', CARD = '#ffffff', TXT = '#191f28', SUB = '#8b95a1', BLUE = '#2f6bff', BLUE_L = '#e9efff',
    RED = '#f04452', RED_L = '#ffeef0', GREEN = '#0bb07b', GREEN_L = '#e6f8f1', LINE = '#e8ebf0';
  function bg(ctx) {
    const img = M.cached('app-bg', M.W, M.H, (c) => {
      c.fillStyle = BG; c.fillRect(0, 0, M.W, M.H);
      const g = c.createRadialGradient(900, 200, 0, 900, 200, 700);
      g.addColorStop(0, 'rgba(47,107,255,0.10)'); g.addColorStop(1, 'rgba(47,107,255,0)');
      c.fillStyle = g; c.fillRect(0, 0, M.W, M.H);
    });
    ctx.drawImage(img, 0, 0);
  }
  function card(ctx, x, y, w, h, o = {}) {
    ctx.save();
    ctx.shadowColor = 'rgba(30,40,60,0.10)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 12;
    ctx.beginPath(); ctx.roundRect(x, y, w, h, o.r || 40);
    ctx.fillStyle = o.fill || CARD; ctx.fill();
    ctx.restore();
  }
  const chip = (ctx, s, x, y, bg_, col, o = {}) =>
    M.pill(ctx, s, x, y, { size: o.size || 24, bg: bg_, color: col, weight: 800, h: o.h || 46, padX: o.padX || 18, align: o.align, alpha: o.alpha });
  function nav(ctx, title) {
    M.text(ctx, '‹', 52, 128, { size: 64, weight: 400, color: TXT });
    M.text(ctx, title, M.W / 2, 122, { size: 32, weight: 800, color: TXT, align: 'center' });
    M.text(ctx, '⋯', M.W - 60, 122, { size: 40, weight: 800, color: TXT, align: 'center' });
  }
  // 여러 색이 섞인 제목 한 줄: parts = [[문자열, 색], ...]
  function spans(ctx, parts, x, y, size = 62, weight = 800) {
    let cx = x;
    parts.forEach(([s, col]) => { cx += M.text(ctx, s, cx, y, { size, weight: col === BLUE || col === RED ? 900 : weight, color: col || TXT, tab: true }); });
  }
  function toast(ctx, age, o, dur = 2.5) {
    if (age < 0 || age > dur) return;
    const ta = M.ease.outBack(M.seg(age, 0, 0.4)) * (1 - M.ease.inCubic(M.seg(age, dur - 0.4, dur)));
    ctx.save(); ctx.translate(0, -200 * (1 - ta)); ctx.globalAlpha = Math.max(0, Math.min(1, ta * 1.2));
    card(ctx, 50, 36, 980, 134, { r: 34 });
    if (o.flag) M.flag(ctx, o.flag, 86, 68, 70, 70, { shape: '1x1', circle: true });
    else M.text(ctx, o.icon || '🔔', 121, 106, { size: 52, align: 'center', base: 'middle' });
    M.text(ctx, o.title, 180, 100, { size: 36, weight: 800, color: TXT, maxW: 820 });
    M.text(ctx, o.sub || '', 180, 144, { size: 25, weight: 600, color: SUB, maxW: 820 });
    ctx.restore();
  }
  function button(ctx, s, y, a, o = {}) {
    if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.beginPath(); ctx.roundRect(o.x || 40, y, o.w || 1000, o.h || 130, 34); ctx.fillStyle = o.color || BLUE; ctx.fill();
    ctx.restore();
    M.text(ctx, s, (o.x || 40) + (o.w || 1000) / 2, y + (o.h || 130) / 2 + 14, { size: o.size || 40, weight: 800, color: '#fff', align: 'center', alpha: a });
  }
  function progress(ctx, x, y, w, ratio, col = BLUE, h = 20) {
    ctx.beginPath(); ctx.roundRect(x, y, w, h, h / 2); ctx.fillStyle = LINE; ctx.fill();
    ctx.beginPath(); ctx.roundRect(x, y, Math.max(h, w * M.clamp(ratio)), h, h / 2); ctx.fillStyle = col; ctx.fill();
  }
  function ring(ctx, cx, cy, r, ratio, col = BLUE, wdt = 26) {
    ctx.save();
    ctx.lineCap = 'round'; ctx.lineWidth = wdt;
    ctx.strokeStyle = LINE; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
    ctx.strokeStyle = col; ctx.beginPath(); ctx.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * M.clamp(ratio)); ctx.stroke();
    ctx.restore();
  }
  // 숫자 롤링(오도미터): 자리올림이 정확하고(멈추면 또렷), 빠르게 도는 자리는 세로 잔상.
  // value: 현재 값, speed: 초당 변화량(같은 단위), o: {size, weight, fam, color, align, dec, prefix, suffix, sufSize, sufColor, comma}
  function odo(ctx, value, speed, x, y, o = {}) {
    const size = o.size || 100, dec = o.dec || 0, sc = Math.pow(10, dec);
    let iv = Math.max(0, value) * sc;
    if (Math.abs(iv - Math.round(iv)) < 1e-6) iv = Math.round(iv);
    const sp = Math.abs(speed || 0) * sc;
    const ts = { size, weight: o.weight || 900, fam: o.fam || 'sans', color: o.color || TXT, shadow: o.shadow };
    const nInt = Math.max(1, String(Math.floor(iv / sc)).length);
    const total = nInt + dec;
    const dw = M.measure(ctx, '0', ts), cw = M.measure(ctx, ',', ts), pw = M.measure(ctx, '.', ts);
    const sufTs = { ...ts, size: o.sufSize || size, color: o.sufColor || ts.color };
    const pre = o.prefix || '', suf = o.suffix || '';
    const preW = pre ? M.measure(ctx, pre, ts) : 0, sufW = suf ? M.measure(ctx, suf, sufTs) : 0;
    const cells = [];
    for (let p = total - 1; p >= 0; p--) {
      cells.push({ p });
      const ip = p - dec;
      if (o.comma !== false && ip > 0 && ip % 3 === 0) cells.push({ ch: ',' });
      if (dec && p === dec) cells.push({ ch: '.' });
    }
    let wsum = preW + sufW;
    cells.forEach((c) => { wsum += c.ch === ',' ? cw : c.ch === '.' ? pw : dw; });
    let cx = o.align === 'left' ? x : o.align === 'right' ? x - wsum : x - wsum / 2;
    if (pre) { M.text(ctx, pre, cx, y, ts); cx += preW; }
    const rowH = size * 1.15, fr = iv - Math.floor(iv);
    for (const c of cells) {
      if (c.ch) { M.text(ctx, c.ch, cx, y, ts); cx += c.ch === ',' ? cw : pw; continue; }
      const place = Math.pow(10, c.p);
      const d = Math.floor(iv / place) % 10;
      const f = c.p === 0 ? fr : (iv % place) >= place - 1 ? fr : 0;
      const blur = M.clamp((sp / place - 4) / 14);
      ctx.save();
      ctx.beginPath(); ctx.rect(cx - 4, y - size * 0.92, dw + 8, size * 1.12); ctx.clip();
      const yy = y - f * rowH;
      if (blur > 0.02) {
        const j = (Math.sin(sp * 0.0007 + c.p * 1.7 + value * 0.001) * 0.5) * rowH * blur;
        for (const k of [-0.42, -0.21, 0.21, 0.42]) M.text(ctx, String((d + (k > 0 ? 1 : 9)) % 10), cx + dw / 2, yy + k * rowH + j, { ...ts, align: 'center', alpha: 0.22 * blur });
      }
      M.text(ctx, String(d), cx + dw / 2, yy, { ...ts, align: 'center', alpha: 1 - 0.45 * blur });
      if (f > 0.001) M.text(ctx, String((d + 1) % 10), cx + dw / 2, yy + rowH, { ...ts, align: 'center', alpha: 1 - 0.45 * blur });
      ctx.restore();
      cx += dw;
    }
    if (suf) M.text(ctx, suf, cx, y, sufTs);
    return wsum;
  }
  // 큰 글씨 알림 (폰 가독성: 제목 40px · 보조 32px)
  function toastL(ctx, age, o, dur = 2.5) {
    if (age < 0 || age > dur) return;
    const ta = M.ease.outBack(M.seg(age, 0, 0.4)) * (1 - M.ease.inCubic(M.seg(age, dur - 0.4, dur)));
    ctx.save(); ctx.translate(0, -220 * (1 - ta)); ctx.globalAlpha = Math.max(0, Math.min(1, ta * 1.2));
    card(ctx, 40, 30, 1000, 156, { r: 38 });
    if (o.flag) M.flag(ctx, o.flag, 76, 66, 84, 84, { shape: '1x1', circle: true });
    else M.text(ctx, o.icon || '🔔', 118, 110, { size: 58, align: 'center', base: 'middle' });
    M.text(ctx, o.title, 186, 98, { size: 40, weight: 900, color: TXT, maxW: 820 });
    if (o.sub) M.text(ctx, o.sub, 186, 152, { size: 31, weight: 700, color: SUB, maxW: 820 });
    ctx.restore();
  }
  return { BG, CARD, TXT, SUB, BLUE, BLUE_L, RED, RED_L, GREEN, GREEN_L, LINE, bg, card, chip, nav, spans, toast, toastL, button, progress, ring, odo };
})();
