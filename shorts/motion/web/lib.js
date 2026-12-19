// lib.js — 모든 장면이 함께 쓰는 디자인 시스템 (배경·유리 카드·타이틀·배너·국기·숫자 표기)
'use strict';
const M = (window.M = { W: 1080, H: 1920, scenes: {}, imgs: {} });
// 화면 크기: 기본 세로 1080×1920. frame.html?w=1920&h=1080 이면 가로(롱폼) — 키트들이 불러올 때 M.W/M.H 를 읽으므로 맨 먼저 정함
(() => {
  const q = new URLSearchParams(location.search), w = +q.get('w'), h = +q.get('h');
  if (w > 0 && h > 0) { M.W = w; M.H = h; }
  M.wide = M.W > M.H;
  const c = document.getElementById('c');
  if (c) { c.width = M.W; c.height = M.H; }
})();

// ------------------------------------------------------------------ 기본 수학/이징
M.clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
M.lerp = (a, b, t) => a + (b - a) * t;
M.seg = (t, a, b) => M.clamp((t - a) / (b - a));
M.ease = {
  linear: (t) => t,
  inQuad: (t) => t * t,
  outQuad: (t) => 1 - (1 - t) * (1 - t),
  inOutQuad: (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2),
  outCubic: (t) => 1 - Math.pow(1 - t, 3),
  inCubic: (t) => t * t * t,
  inOutCubic: (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  outExpo: (t) => (t >= 1 ? 1 : 1 - Math.pow(2, -10 * t)),
  inOutSine: (t) => -(Math.cos(Math.PI * t) - 1) / 2,
  outBack: (t) => {
    const c1 = 1.70158, c3 = c1 + 1;
    return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2);
  },
  outElastic: (t) => (t <= 0 ? 0 : t >= 1 ? 1 :
    Math.pow(2, -10 * t) * Math.sin((t * 10 - 0.75) * (2 * Math.PI) / 3) + 1),
};
M.rng = (seed) => () => {           // mulberry32 — 프레임마다 같은 결과(결정적)
  seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
M.hexToRgb = (hex) => {
  const h = hex.replace('#', '');
  const n = parseInt(h.length === 3 ? h.split('').map((c) => c + c).join('') : h, 16);
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
};
M.rgba = (hex, a) => { const [r, g, b] = M.hexToRgb(hex); return `rgba(${r},${g},${b},${a})`; };
M.mixHex = (a, b, t) => {
  const A = M.hexToRgb(a), B = M.hexToRgb(b);
  const c = A.map((v, i) => Math.round(M.lerp(v, B[i], t)));
  return '#' + c.map((v) => v.toString(16).padStart(2, '0')).join('');
};

// ------------------------------------------------------------------ 숫자 표기
M.fmt = {
  comma: (x, d = 0) => Number(x).toLocaleString('ko-KR', { minimumFractionDigits: d, maximumFractionDigits: d }),
  // 원화: 1억 2,345만원 / 3,456만원 / 1,234원
  won(x) {
    x = Number(x);
    if (x >= 1e12) {
      const jo = Math.floor(x / 1e12), eok = Math.round((x % 1e12) / 1e8);
      return eok ? `${M.fmt.comma(jo)}조 ${M.fmt.comma(eok)}억원` : `${M.fmt.comma(jo)}조원`;
    }
    if (x >= 1e8) {
      let eok = Math.floor(x / 1e8), man = Math.round((x % 1e8) / 1e4);
      if (man >= 10000) { eok += 1; man = 0; }
      return man ? `${M.fmt.comma(eok)}억 ${M.fmt.comma(man)}만원` : `${M.fmt.comma(eok)}억원`;
    }
    if (x >= 1e4) return `${M.fmt.comma(Math.round(x / 1e4))}만원`;
    return `${M.fmt.comma(Math.round(x))}원`;
  },
  // 달러 큰 수: 27.4조 달러 / 8,452억 달러
  usdBig(x) {
    if (x >= 1e13) return `${(x / 1e12).toFixed(1)}조 달러`;
    if (x >= 1e12) return `${(x / 1e12).toFixed(2)}조 달러`;
    if (x >= 1e8) return `${M.fmt.comma(Math.round(x / 1e8))}억 달러`;
    return `${M.fmt.comma(Math.round(x / 1e4))}만 달러`;
  },
  usdAxis(x) {
    if (x >= 1e12) return `${+(x / 1e12).toFixed(1)}조$`;
    if (x >= 1e8) return `${M.fmt.comma(Math.round(x / 1e8))}억$`;
    return `${M.fmt.comma(x)}$`;
  },
  usd: (x, d = 2) => `$${M.fmt.comma(x, d)}`,
};

// ------------------------------------------------------------------ 폰트/텍스트
const EMOJI = '"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji"';
M.font = (w, s, fam) =>
  fam === 'title' ? `${s}px "BlackHanSans", "Pretendard", ${EMOJI}, sans-serif`
    : fam === 'serif' ? `${w} ${s}px "Myeongjo", "Pretendard", ${EMOJI}, serif`
      : fam === 'mono' ? `${w} ${s}px "Coding", "Pretendard", ${EMOJI}, monospace`
      : fam === 'pixel' ? `${w} ${s}px "Galmuri", "Pretendard", ${EMOJI}, monospace`
        : `${w} ${s}px "Pretendard", ${EMOJI}, sans-serif`;

M.measure = (ctx, s, o = {}) => {
  ctx.save();
  ctx.font = M.font(o.weight || 700, o.size || 40, o.fam);
  ctx.letterSpacing = `${o.ls || 0}px`;
  let w;
  if (o.tab) {
    const dw = ctx.measureText('0').width;
    w = [...String(s)].reduce((a, ch) => a + (/[0-9]/.test(ch) ? dw : ctx.measureText(ch).width), 0);
  } else w = ctx.measureText(s).width;
  ctx.restore();
  return w;
};

// 텍스트 그리기. o: size weight fam color grad[] align base alpha shadow{} stroke{} ls tab maxW
M.text = (ctx, s, x, y, o = {}) => {
  s = String(s);
  let size = o.size || 40;
  if (o.maxW) {
    const w0 = M.measure(ctx, s, { ...o, size });
    if (w0 > o.maxW) size = Math.max(10, size * (o.maxW / w0));
  }
  ctx.save();
  ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
  ctx.font = M.font(o.weight || 700, size, o.fam);
  ctx.letterSpacing = `${o.ls || 0}px`;
  ctx.textBaseline = o.base || 'alphabetic';
  const w = M.measure(ctx, s, { ...o, size });
  let x0 = x;
  if (o.align === 'center') x0 = x - w / 2;
  else if (o.align === 'right') x0 = x - w;
  ctx.textAlign = 'left';
  let fill = o.color || '#fff';
  if (o.grad) {
    const top = o.base === 'middle' ? y - size * 0.5 : o.base === 'top' ? y : y - size * 0.82;
    const g = ctx.createLinearGradient(0, top, 0, top + size);
    o.grad.forEach((c, i) => g.addColorStop(i / (o.grad.length - 1), c));
    fill = g;
  }
  if (o.hgrad) {           // 가로 그라데이션(빛 반사 효과 등)
    const g = ctx.createLinearGradient(x0, 0, x0 + w, 0);
    o.hgrad.forEach(([p, c]) => g.addColorStop(M.clamp(p), c));
    fill = g;
  }
  const draw = (fn) => {
    if (!o.tab) { fn(s, x0, y); return; }
    const dw = ctx.measureText('0').width;
    let cx = x0;
    for (const ch of s) {
      const cw = /[0-9]/.test(ch) ? dw : ctx.measureText(ch).width;
      fn(ch, cx + (/[0-9]/.test(ch) ? (dw - ctx.measureText(ch).width) / 2 : 0), y);
      cx += cw;
    }
  };
  if (o.shadow) {
    ctx.shadowColor = o.shadow.color || 'rgba(0,0,0,.6)';
    ctx.shadowBlur = o.shadow.blur || 20;
    ctx.shadowOffsetX = o.shadow.x || 0;
    ctx.shadowOffsetY = o.shadow.y == null ? 4 : o.shadow.y;
  }
  if (o.stroke) {
    ctx.lineJoin = 'round';
    ctx.strokeStyle = o.stroke.color;
    ctx.lineWidth = o.stroke.width;
    draw((c, a, b) => ctx.strokeText(c, a, b));
    ctx.shadowColor = 'transparent';
  }
  ctx.fillStyle = fill;
  draw((c, a, b) => ctx.fillText(c, a, b));
  ctx.restore();
  return w;
};

// 여러 줄 (줄바꿈 \n)
M.lines = (ctx, s, x, y, o = {}) => {
  const lh = o.lh || (o.size || 40) * 1.18;
  String(s).split('\n').forEach((ln, i) => M.text(ctx, ln, x, y + i * lh, o));
};

// ------------------------------------------------------------------ 이미지/국기
M.loadImg = (src) => new Promise((res) => {
  if (M.imgs[src]) return res(M.imgs[src]);
  const im = new Image();
  im.onload = () => { M.imgs[src] = im; res(im); };
  im.onerror = () => res(null);
  im.src = src;
});
M.preloadFlags = async (codes, shape = '4x3') => {
  await Promise.all([...new Set(codes)].filter(Boolean).map((c) => M.loadImg(`assets/flags/${shape}/${c.toLowerCase()}.svg`)));
};
// 국기 (둥근 모서리 + 테두리 + 그림자)
M.flag = (ctx, code, x, y, w, h, o = {}) => {
  const im = M.imgs[`assets/flags/${o.shape || '4x3'}/${(code || '').toLowerCase()}.svg`];
  const r = o.r == null ? Math.min(w, h) * 0.16 : o.r;
  ctx.save();
  ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
  ctx.shadowColor = 'rgba(0,0,0,.55)';
  ctx.shadowBlur = 14;
  ctx.shadowOffsetY = 4;
  ctx.beginPath();
  if (o.circle) ctx.arc(x + w / 2, y + h / 2, w / 2, 0, Math.PI * 2);
  else ctx.roundRect(x, y, w, h, r);
  ctx.fillStyle = '#334';
  ctx.fill();
  ctx.shadowColor = 'transparent';
  ctx.clip();
  if (im) ctx.drawImage(im, x, y, w, h);
  // 살짝 광택
  const g = ctx.createLinearGradient(0, y, 0, y + h);
  g.addColorStop(0, 'rgba(255,255,255,.22)');
  g.addColorStop(0.5, 'rgba(255,255,255,0)');
  g.addColorStop(1, 'rgba(0,0,0,.18)');
  ctx.fillStyle = g;
  ctx.fillRect(x, y, w, h);
  ctx.restore();
  ctx.save();
  ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
  ctx.beginPath();
  if (o.circle) ctx.arc(x + w / 2, y + h / 2, w / 2, 0, Math.PI * 2);
  else ctx.roundRect(x + 0.5, y + 0.5, w - 1, h - 1, r);
  ctx.strokeStyle = 'rgba(255,255,255,.35)';
  ctx.lineWidth = 1.5;
  ctx.stroke();
  ctx.restore();
};

// ------------------------------------------------------------------ 오프스크린 캐시
M.canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
M._cache = {};
M.cached = (key, w, h, fn) => {
  if (!M._cache[key]) { const c = M.canvas(w, h); fn(c.getContext('2d'), c); M._cache[key] = c; }
  return M._cache[key];
};

// ------------------------------------------------------------------ 배경
// theme: {bg:[top,bottom], blobs:[색...], accent, accent2, grid:true}
M.background = (ctx, t, th) => {
  const { W, H } = M;
  const base = M.cached('bg-base-' + th.bg.join(), W, H, (c) => {
    const g = c.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, th.bg[0]);
    g.addColorStop(1, th.bg[1]);
    c.fillStyle = g;
    c.fillRect(0, 0, W, H);
  });
  ctx.drawImage(base, 0, 0);
  // 오로라 빛 덩어리 (천천히 움직임)
  ctx.save();
  ctx.globalCompositeOperation = 'lighter';
  (th.blobs || []).forEach((col, i) => {
    const ph = i * 2.1;
    const x = W * (0.5 + 0.38 * Math.sin(t * 0.13 + ph));
    const y = H * (0.18 + 0.62 * ((i * 0.37 + 0.15 + 0.08 * Math.sin(t * 0.09 + ph * 1.7)) % 1));
    const r = 620 + 120 * Math.sin(t * 0.21 + ph);
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, M.rgba(col, 0.20));
    g.addColorStop(0.45, M.rgba(col, 0.07));
    g.addColorStop(1, M.rgba(col, 0));
    ctx.fillStyle = g;
    ctx.fillRect(x - r, y - r, r * 2, r * 2);
  });
  ctx.restore();
  // 격자 (가장자리로 갈수록 흐려짐)
  if (th.grid !== false) {
    const grid = M.cached('bg-grid', W, H, (c) => {
      c.strokeStyle = 'rgba(255,255,255,1)';
      c.lineWidth = 1;
      for (let x = 0; x <= W; x += 60) { c.beginPath(); c.moveTo(x + 0.5, 0); c.lineTo(x + 0.5, H); c.stroke(); }
      for (let y = 0; y <= H; y += 60) { c.beginPath(); c.moveTo(0, y + 0.5); c.lineTo(W, y + 0.5); c.stroke(); }
      c.globalCompositeOperation = 'destination-in';
      const g = c.createRadialGradient(W / 2, H * 0.45, 100, W / 2, H * 0.45, H * 0.62);
      g.addColorStop(0, 'rgba(0,0,0,1)');
      g.addColorStop(1, 'rgba(0,0,0,0)');
      c.fillStyle = g;
      c.fillRect(0, 0, W, H);
    });
    ctx.save();
    ctx.globalAlpha = 0.045;
    ctx.drawImage(grid, 0, (t * 6) % 60 - 60);
    ctx.restore();
  }
  // 떠다니는 먼지 입자
  if (!M._parts) {
    const r = M.rng(11);
    M._parts = Array.from({ length: 70 }, () => ({ x: r() * W, y: r() * H, s: 0.6 + r() * 2.2, v: 8 + r() * 26, p: r() * 6.28 }));
  }
  ctx.save();
  for (const p of M._parts) {
    const y = (((p.y - t * p.v) % H) + H) % H;
    const a = 0.15 + 0.25 * (0.5 + 0.5 * Math.sin(t * 1.3 + p.p));
    ctx.fillStyle = `rgba(255,255,255,${a})`;
    ctx.beginPath();
    ctx.arc(p.x + 14 * Math.sin(t * 0.4 + p.p), y, p.s, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.restore();
};

// 화면 맨 위에 덮는 필름 그레인 + 비네팅
M.overlay = (ctx, t) => {
  const { W, H } = M;
  const vig = M.cached('vignette', W, H, (c) => {
    const g = c.createRadialGradient(W / 2, H / 2, H * 0.28, W / 2, H / 2, H * 0.78);
    g.addColorStop(0, 'rgba(0,0,0,0)');
    g.addColorStop(1, 'rgba(0,0,0,0.55)');
    c.fillStyle = g;
    c.fillRect(0, 0, W, H);
  });
  ctx.drawImage(vig, 0, 0);
  const grain = M.cached('grain', 256, 256, (c) => {
    const im = c.createImageData(256, 256);
    const r = M.rng(5);
    for (let i = 0; i < im.data.length; i += 4) {
      const v = 255 * r();
      im.data[i] = im.data[i + 1] = im.data[i + 2] = v;
      im.data[i + 3] = 255;
    }
    c.putImageData(im, 0, 0);
  });
  if (!M._grainPat) M._grainPat = ctx.createPattern(grain, 'repeat');
  const f = Math.floor(t * 30);
  const r = M.rng(f + 1);
  ctx.save();
  ctx.globalAlpha = 0.035;
  ctx.globalCompositeOperation = 'overlay';
  ctx.translate(-r() * 256, -r() * 256);
  ctx.fillStyle = M._grainPat;
  ctx.fillRect(0, 0, W + 256, H + 256);
  ctx.restore();
};

// ------------------------------------------------------------------ 유리 패널 (프레임)
M.panel = (ctx, x, y, w, h, th, o = {}) => {
  const key = `panel-${x}-${y}-${w}-${h}-${th.accent}-${th.accent2}-${o.frameOnly ? 'f' : 'p'}`;
  const pad = 80;
  const img = M.cached(key, w + pad * 2, h + pad * 2, (c) => {
    const X = pad, Y = pad, R = o.r || 44;
    if (o.frameOnly) { drawBorder(c, X, Y, R); return; }
    c.save();
    c.shadowColor = 'rgba(0,0,0,.6)';
    c.shadowBlur = 60;
    c.shadowOffsetY = 24;
    c.beginPath();
    c.roundRect(X, Y, w, h, R);
    c.fillStyle = 'rgba(13,17,30,0.78)';
    c.fill();
    c.restore();
    // 안쪽 위쪽 하이라이트
    c.save();
    c.beginPath();
    c.roundRect(X, Y, w, h, R);
    c.clip();
    const g = c.createLinearGradient(0, Y, 0, Y + h);
    g.addColorStop(0, 'rgba(255,255,255,0.075)');
    g.addColorStop(0.18, 'rgba(255,255,255,0.02)');
    g.addColorStop(1, 'rgba(255,255,255,0.0)');
    c.fillStyle = g;
    c.fillRect(X, Y, w, h);
    const g2 = c.createRadialGradient(X + w * 0.15, Y, 0, X + w * 0.15, Y, w * 0.9);
    g2.addColorStop(0, M.rgba(th.accent, 0.10));
    g2.addColorStop(1, M.rgba(th.accent, 0));
    c.fillStyle = g2;
    c.fillRect(X, Y, w, h);
    c.restore();
    drawBorder(c, X, Y, R);
  });
  function drawBorder(c, X, Y, R) {
    // 그라데이션 테두리
    const b = c.createLinearGradient(X, Y, X + w, Y + h);
    b.addColorStop(0, M.rgba(th.accent, 0.95));
    b.addColorStop(0.35, 'rgba(255,255,255,0.10)');
    b.addColorStop(0.7, 'rgba(255,255,255,0.06)');
    b.addColorStop(1, M.rgba(th.accent2 || th.accent, 0.8));
    c.beginPath();
    c.roundRect(X + 1, Y + 1, w - 2, h - 2, R);
    c.strokeStyle = b;
    c.lineWidth = 2.5;
    c.stroke();
    // HUD 모서리 장식
    c.strokeStyle = M.rgba(th.accent, 0.9);
    c.lineWidth = 4;
    c.lineCap = 'round';
    const L = 46, off = 18;
    [[X + off, Y + off, 1, 1], [X + w - off, Y + off, -1, 1], [X + off, Y + h - off, 1, -1], [X + w - off, Y + h - off, -1, -1]]
      .forEach(([cx, cy, sx, sy]) => {
        c.beginPath();
        c.moveTo(cx, cy + sy * L);
        c.lineTo(cx, cy);
        c.lineTo(cx + sx * L, cy);
        c.stroke();
      });
  }
  ctx.drawImage(img, x - pad, y - pad);
  // 테두리를 따라 도는 빛
  if (o.t != null) {
    const per = 2 * (w + h);
    const d = ((o.t * 260) % per + per) % per;
    let px, py;
    if (d < w) { px = x + d; py = y; } else if (d < w + h) { px = x + w; py = y + d - w; }
    else if (d < 2 * w + h) { px = x + w - (d - w - h); py = y + h; } else { px = x; py = y + h - (d - 2 * w - h); }
    const g = ctx.createRadialGradient(px, py, 0, px, py, 90);
    g.addColorStop(0, M.rgba(th.accent, 0.55));
    g.addColorStop(1, M.rgba(th.accent, 0));
    ctx.save();
    ctx.globalCompositeOperation = 'lighter';
    ctx.fillStyle = g;
    ctx.fillRect(px - 90, py - 90, 180, 180);
    ctx.restore();
  }
};

// 작은 알약 모양 라벨
M.pill = (ctx, s, x, y, o = {}) => {
  const size = o.size || 26;
  const padX = o.padX || size * 0.75, h = o.h || size * 1.75;
  const w = M.measure(ctx, s, { size, weight: o.weight || 700 }) + padX * 2 + (o.dot ? size * 0.9 : 0);
  const x0 = o.align === 'center' ? x - w / 2 : o.align === 'right' ? x - w : x;
  ctx.save();
  ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
  ctx.beginPath();
  ctx.roundRect(x0, y - h / 2, w, h, h / 2);
  ctx.fillStyle = o.bg || 'rgba(255,255,255,0.08)';
  ctx.fill();
  if (o.border) { ctx.strokeStyle = o.border; ctx.lineWidth = 2; ctx.stroke(); }
  let tx = x0 + padX;
  if (o.dot) {
    ctx.fillStyle = o.dot;
    ctx.shadowColor = o.dot;
    ctx.shadowBlur = 12;
    ctx.beginPath();
    ctx.arc(tx + size * 0.3, y, size * 0.26, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowColor = 'transparent';
    tx += size * 0.9;
  }
  ctx.restore();
  M.text(ctx, s, tx, y + 1, { size, weight: o.weight || 700, color: o.color || '#fff', base: 'middle', alpha: o.alpha });
  return w;
};

// ------------------------------------------------------------------ 헤더 (훅 → 제목)
// cfg: {badge, title(줄바꿈 가능), sub, hook(첫 화면 큰 글씨, 기본=title)}
M.header = (ctx, t, cfg, th) => {
  const { W } = M;
  const hook = cfg.hook || cfg.title;
  const tl = cfg.title.split('\n');
  const tsize = cfg.titleSize || (tl.length > 1 ? 70 : 80);
  // 0~1.25초: 화면 가운데 큰 훅 문구 → 1.25~1.75초: 위로 날아가 제목 자리로
  const mv = M.ease.inOutCubic(M.seg(t, 1.25, 1.75));
  const hookA = 1 - M.seg(t, 1.6, 1.8);
  if (hookA > 0) {
    const pop = M.ease.outBack(M.seg(t, 0.0, 0.5));
    const zoom = 1.12 - 0.12 * M.ease.outCubic(M.seg(t, 0, 1.25));
    const sc = M.lerp((0.7 + 0.3 * pop) * zoom, tsize / 150, mv);
    const cy = M.lerp(880, 212 + (tl.length - 1) * tsize * 0.5, mv);
    // 훅 뒤 빛줄기
    const ra = (1 - mv) * M.seg(t, 0, 0.3);
    if (ra > 0) {
      ctx.save();
      ctx.globalCompositeOperation = 'lighter';
      ctx.translate(W / 2, cy);
      ctx.rotate(t * 0.25);
      for (let i = 0; i < 14; i++) {
        ctx.rotate((Math.PI * 2) / 14);
        const g = ctx.createLinearGradient(0, 0, 900, 0);
        g.addColorStop(0, M.rgba(th.accent, 0.16 * ra));
        g.addColorStop(1, M.rgba(th.accent, 0));
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.lineTo(900, -70);
        ctx.lineTo(900, 70);
        ctx.closePath();
        ctx.fill();
      }
      ctx.restore();
    }
    ctx.save();
    ctx.translate(W / 2, cy);
    ctx.scale(sc, sc);
    const lines = hook.split('\n');
    lines.forEach((ln, i) => {
      M.text(ctx, ln, 0, (i - (lines.length - 1) / 2) * 172 + 55, {
        fam: 'title', size: 150, align: 'center', alpha: M.seg(t, 0, 0.18) * hookA,
        grad: ['#ffffff', th.accentLight || '#ffe7a8'],
        shadow: { color: M.rgba(th.accent, 0.85), blur: 60, y: 0 },
        stroke: { color: 'rgba(0,0,0,.45)', width: 12 }, maxW: 1020,
      });
    });
    ctx.restore();
    const fl = 1 - M.seg(t, 0, 0.35);
    if (fl > 0) { ctx.fillStyle = `rgba(255,255,255,${0.4 * fl})`; ctx.fillRect(0, 0, W, M.H); }
  }
  const ha = M.seg(t, 1.6, 1.95);
  if (ha <= 0) return;
  ctx.save();
  ctx.globalAlpha = ha;
  if (cfg.badge) M.pill(ctx, cfg.badge, W / 2, 112 + (1 - ha) * 20, { size: 26, align: 'center', dot: th.accent, bg: 'rgba(255,255,255,0.07)', border: M.rgba(th.accent, 0.45) });
  // 반짝이는 제목 (빛이 6초마다 훑고 지나감)
  const sweep = ((t - 2.0) % 6) / 1.6;
  tl.forEach((ln, i) => {
    const y = 212 + i * tsize * 1.12;
    M.text(ctx, ln, W / 2, y, {
      fam: 'title', size: tsize, align: 'center', maxW: 990,
      grad: ['#ffffff', th.accentLight || '#ffe7a8'],
      shadow: { color: M.rgba(th.accent, 0.55), blur: 34, y: 0 },
    });
    if (t > 2.0 && sweep > 0 && sweep < 1) {
      M.text(ctx, ln, W / 2, y, {
        fam: 'title', size: tsize, align: 'center', maxW: 990,
        hgrad: [[sweep - 0.12, 'rgba(255,255,255,0)'], [sweep, 'rgba(255,255,255,0.95)'], [sweep + 0.12, 'rgba(255,255,255,0)']],
      });
    }
  });
  if (cfg.sub) {
    const y = 212 + (tl.length - 1) * tsize * 1.12 + 62;
    M.text(ctx, cfg.sub, W / 2, y, { size: 27, weight: 500, color: '#aab3c5', align: 'center', maxW: 980, alpha: M.seg(t, 1.8, 2.2) });
  }
  ctx.restore();
};

// ------------------------------------------------------------------ 사건 배너
// ev: {icon, date, title, sub, color}, age: 등장 후 경과 초, dur: 표시 시간
M.banner = (ctx, ev, age, x, y, w, h, th, dur = 2.8) => {
  if (age < 0 || age > dur) return;
  const inn = M.ease.outBack(M.seg(age, 0, 0.42));
  const out = M.ease.inCubic(M.seg(age, dur - 0.35, dur));
  const col = ev.color || th.accent;
  ctx.save();
  ctx.globalAlpha = (1 - out);
  ctx.translate((1 - inn) * -w * 0.9 + out * 60, 0);
  // 카드
  ctx.shadowColor = M.rgba(col, 0.55);
  ctx.shadowBlur = 40;
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, 26);
  const g = ctx.createLinearGradient(x, y, x + w, y);
  g.addColorStop(0, M.mixHex('#0e1322', col, 0.30));
  g.addColorStop(0.55, 'rgba(14,19,34,0.96)');
  g.addColorStop(1, 'rgba(14,19,34,0.92)');
  ctx.fillStyle = g;
  ctx.fill();
  ctx.shadowColor = 'transparent';
  ctx.strokeStyle = M.rgba(col, 0.9);
  ctx.lineWidth = 2.5;
  ctx.stroke();
  // 왼쪽 색 띠
  ctx.save();
  ctx.clip();
  ctx.fillStyle = col;
  ctx.fillRect(x, y, 10, h);
  // 지나가는 빛
  const sw = M.seg(age, 0.15, 1.0);
  if (sw > 0 && sw < 1) {
    const sx = x + w * sw;
    const lg = ctx.createLinearGradient(sx - 120, 0, sx + 120, 0);
    lg.addColorStop(0, 'rgba(255,255,255,0)');
    lg.addColorStop(0.5, 'rgba(255,255,255,0.16)');
    lg.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = lg;
    ctx.fillRect(sx - 120, y, 240, h);
  }
  ctx.restore();
  // 아이콘 원
  const cx = x + 30 + h * 0.42, cy = y + h / 2, cr = h * 0.36;
  ctx.beginPath();
  ctx.arc(cx, cy, cr, 0, Math.PI * 2);
  ctx.fillStyle = M.rgba(col, 0.22);
  ctx.fill();
  ctx.strokeStyle = M.rgba(col, 0.8);
  ctx.lineWidth = 2;
  ctx.stroke();
  ctx.restore();
  ctx.save();
  ctx.globalAlpha = 1 - out;
  ctx.translate((1 - inn) * -w * 0.9 + out * 60, 0);
  if (ev.flag) M.flag(ctx, ev.flag, cx - cr + 6, cy - cr + 6, cr * 2 - 12, cr * 2 - 12, { shape: '1x1', circle: true });
  else M.text(ctx, ev.icon || '⚡', cx, cy + 2, { size: h * 0.36, align: 'center', base: 'middle' });
  const tx = cx + cr + 26;
  let chipW = 0;
  if (ev.date) chipW = M.pill(ctx, ev.date, tx, y + h * 0.33, { size: 22, bg: M.rgba(col, 0.25), color: '#fff', h: 36, padX: 12 }) + 14;
  M.text(ctx, ev.title, tx + chipW, y + h * 0.33 + 1, { size: 34, weight: 800, base: 'middle', maxW: x + w - (tx + chipW) - 24 });
  if (ev.sub) M.text(ctx, ev.sub, tx, y + h * 0.72, { size: 25, weight: 500, color: '#b9c2d3', base: 'middle', maxW: x + w - tx - 24 });
  ctx.restore();
};

// 화면 번쩍 + 흔들림
M.flash = (ctx, age, strength = 0.22, col = '255,255,255') => {
  const a = strength * (1 - M.seg(age, 0, 0.3));
  if (age >= 0 && a > 0) { ctx.fillStyle = `rgba(${col},${a})`; ctx.fillRect(0, 0, M.W, M.H); }
};
M.shakeOffset = (age, amp = 10, dur = 0.45) => {
  if (age < 0 || age > dur) return [0, 0];
  const k = (1 - age / dur) * amp;
  return [Math.sin(age * 90) * k, Math.cos(age * 77) * k * 0.6];
};

// ------------------------------------------------------------------ 진행 막대
M.progress = (ctx, frac, x, y, w, labels, th, o = {}) => {
  ctx.save();
  ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
  ctx.beginPath();
  ctx.roundRect(x, y - 4, w, 8, 4);
  ctx.fillStyle = 'rgba(255,255,255,0.10)';
  ctx.fill();
  const fw = Math.max(8, w * M.clamp(frac));
  const g = ctx.createLinearGradient(x, 0, x + fw, 0);
  g.addColorStop(0, M.rgba(th.accent2 || th.accent, 0.9));
  g.addColorStop(1, th.accent);
  ctx.beginPath();
  ctx.roundRect(x, y - 4, fw, 8, 4);
  ctx.fillStyle = g;
  ctx.shadowColor = th.accent;
  ctx.shadowBlur = 16;
  ctx.fill();
  ctx.beginPath();
  ctx.arc(x + fw, y, 11, 0, Math.PI * 2);
  ctx.fillStyle = '#fff';
  ctx.fill();
  ctx.restore();
  (labels || []).forEach(([f, s]) => {
    M.text(ctx, s, x + w * f, y + 38, { size: 21, weight: 600, color: f <= frac ? '#dfe5f0' : '#6c768a', align: 'center', alpha: o.alpha });
  });
};

// ------------------------------------------------------------------ 엔딩 카드
// rows: [{t:문구, size, color, weight, fam, grad, gap}] ; start: 엔딩 시작 시각
M.outro = (ctx, t, start, rows, th, o = {}) => {
  const age = t - start;
  if (age < 0) return;
  const { W, H } = M;
  const k = M.ease.outCubic(M.seg(age, 0, 0.6));
  // 뒤 화면 흐리게
  if (!M._blurCanvas) M._blurCanvas = M.canvas(W, H);
  const bc = M._blurCanvas.getContext('2d');
  bc.clearRect(0, 0, W, H);
  bc.drawImage(ctx.canvas, 0, 0);
  ctx.save();
  ctx.filter = `blur(${Math.round(16 * k)}px)`;
  ctx.drawImage(M._blurCanvas, 0, 0);
  ctx.filter = 'none';
  ctx.fillStyle = `rgba(5,7,14,${0.6 * k})`;
  ctx.fillRect(0, 0, W, H);
  ctx.restore();
  // 카드
  const heights = rows.map((r) => (r.size || 40) * (r.lh || 1.45) + (r.gap || 0));
  const ch = heights.reduce((a, b) => a + b, 0) + 120;
  const cw = 940, cx = (W - cw) / 2, cy = (o.cy || 880) - ch / 2;
  const pop = M.ease.outBack(M.seg(age, 0.15, 0.7));
  ctx.save();
  ctx.translate(W / 2, cy + ch / 2);
  ctx.scale(0.85 + 0.15 * pop, 0.85 + 0.15 * pop);
  ctx.translate(-W / 2, -(cy + ch / 2));
  ctx.globalAlpha = M.seg(age, 0.15, 0.45);
  ctx.shadowColor = M.rgba(th.accent, 0.5);
  ctx.shadowBlur = 70;
  ctx.beginPath();
  ctx.roundRect(cx, cy, cw, ch, 40);
  const g = ctx.createLinearGradient(0, cy, 0, cy + ch);
  g.addColorStop(0, 'rgba(24,30,50,0.97)');
  g.addColorStop(1, 'rgba(12,15,28,0.97)');
  ctx.fillStyle = g;
  ctx.fill();
  ctx.shadowColor = 'transparent';
  const b = ctx.createLinearGradient(cx, cy, cx + cw, cy + ch);
  b.addColorStop(0, th.accent);
  b.addColorStop(0.5, 'rgba(255,255,255,0.15)');
  b.addColorStop(1, th.accent2 || th.accent);
  ctx.strokeStyle = b;
  ctx.lineWidth = 3;
  ctx.stroke();
  ctx.restore();
  let y = cy + 60;
  rows.forEach((r, i) => {
    const ra = M.seg(age, 0.35 + i * 0.22, 0.65 + i * 0.22);
    const size = r.size || 40;
    y += (r.gap || 0);
    const yy = y + size * 0.95 + (1 - M.ease.outCubic(ra)) * 30;
    const to = {
      size, weight: r.weight || 800, fam: r.fam, color: r.color || '#fff', grad: r.grad, alpha: ra,
      tab: r.tab, shadow: r.glow ? { color: M.rgba(r.glow, 0.7), blur: 30, y: 0 } : null,
    };
    if (r.flag) {          // 국기 + 글자를 한 덩어리로 가운데 정렬
      const fw = size * 1.2, fh = fw * 0.75, gap = size * 0.35;
      const tw = Math.min(M.measure(ctx, r.t, to), cw - 80 - fw - gap);
      const x0 = W / 2 - (fw + gap + tw) / 2;
      M.flag(ctx, r.flag, x0, yy - size * 0.36 - fh / 2, fw, fh, { alpha: ra });
      M.text(ctx, r.t, x0 + fw + gap, yy, { ...to, maxW: tw });
    } else {
      M.text(ctx, r.t, W / 2, yy, { ...to, align: 'center', maxW: cw - 70 });
    }
    y += size * (r.lh || 1.45);
  });
  if (o.cta) {
    const ca = M.seg(age, 1.6, 2.1);
    const pulse = 1 + 0.04 * Math.sin(age * 6);
    ctx.save();
    ctx.translate(W / 2, cy + ch + 90);
    ctx.scale(pulse, pulse);
    M.pill(ctx, o.cta, 0, 0, { size: 30, align: 'center', bg: '#ff0033', color: '#fff', alpha: ca, h: 66, padX: 30 });
    ctx.restore();
  }
};

// ------------------------------------------------------------------ 시간 왜곡 (사건 근처 슬로모션)
// n: 진행 단위 수, slow: [{at, width, k}] → 진행도 f(u) (u:0~1 → 0~n)
M.warp = (n, slow = [], o = {}) => {
  const S = 4000;
  const dens = new Float64Array(S + 1);
  for (let i = 0; i <= S; i++) {
    const x = (i / S) * n;
    let d = 1;
    for (const s of slow) d += (s.k || 2.5) * Math.exp(-Math.pow((x - s.at) / (s.width || n * 0.01), 2));
    if (o.endSlow) d += o.endSlow * Math.exp(-Math.pow((x - n) / (n * 0.04), 2));
    if (o.startSlow) d += o.startSlow * Math.exp(-Math.pow(x / (n * 0.03), 2));
    dens[i] = d;
  }
  const cum = new Float64Array(S + 1);
  for (let i = 1; i <= S; i++) cum[i] = cum[i - 1] + (dens[i] + dens[i - 1]) / 2;
  const tot = cum[S];
  // u(0~1) → x
  return (u) => {
    const target = M.clamp(u) * tot;
    let lo = 0, hi = S;
    while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (cum[mid] < target) lo = mid; else hi = mid; }
    const f = (target - cum[lo]) / Math.max(1e-9, cum[hi] - cum[lo]);
    return ((lo + f) / S) * n;
  };
};

// x 진행값이 특정 지점에 도달하는 시각 찾기 (이벤트 타이밍 → 음악 악센트)
M.timeOf = (fn, x, t0, t1) => {
  let lo = t0, hi = t1;
  for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (fn(m) < x) lo = m; else hi = m; }
  return (lo + hi) / 2;
};

// ------------------------------------------------------------------ 진입점
window.__init = async (d) => {
  const fams = ['900', '800', '700', '600', '500', '400'].map((w) => document.fonts.load(`${w} 40px "Pretendard"`, '가A1'));
  fams.push(document.fonts.load('40px "BlackHanSans"', '가A1'));
  ['800', '700', '400'].forEach((w) => fams.push(document.fonts.load(`${w} 40px "Myeongjo"`, '가A1')));
  ['700', '400'].forEach((w) => fams.push(document.fonts.load(`${w} 40px "Galmuri"`, '가A1')));
  ['700', '400'].forEach((w) => fams.push(document.fonts.load(`${w} 40px "Coding"`, '가A1')));
  ['900', '800', '700', '600', '500', '400', '300', '200'].forEach((w) => fams.push(document.fonts.load(`${w} 40px "Hahmlet"`, '가A1')));   // 썸네일 편마다 다른 글꼴 (2026-11-12, 가변 굵기 모두)
  fams.push(document.fonts.load('700 40px "PlexKR"', '가A1'), document.fonts.load('700 40px "Gowun"', '가A1'));
  fams.push(document.fonts.load('40px "NanumPen"', '가A1'));
  fams.push(document.fonts.load('700 40px "Gaegu"', '가A1'));
  ['400 40px "KaTeX_Main"', 'italic 400 40px "KaTeX_Main"', '700 40px "KaTeX_Main"', 'italic 400 40px "KaTeX_Math"']
    .forEach((f) => fams.push(document.fonts.load(f, 'A1')));
  await Promise.all(fams);
  await document.fonts.ready;
  M.canvasEl = document.getElementById('c');
  M.ctx = M.canvasEl.getContext('2d');
  M.scene = M.scenes[d.scene];
  if (!M.scene) throw new Error('unknown scene ' + d.scene);
  const meta = await M.scene.init(d);
  // 음악 강도 샘플 (0.1초 간격)
  const step = 0.1, samples = [];
  for (let s = 0; s < meta.duration; s += step) samples.push(meta.intensityAt ? meta.intensityAt(s) : 0.5);
  return { ...meta, intensityAt: undefined, intensity: samples, intensityStep: step };
};
window.__frame = (t, fmt) => {
  const ctx = M.ctx;
  ctx.save();
  M.scene.frame(ctx, t);
  ctx.restore();
  return M.canvasEl.toDataURL(fmt === 'png' ? 'image/png' : 'image/jpeg', 0.95);
};

// 화면 검사(shorts/motion/qa.py): t 초를 그리고 (x,y,w,h) 구역을 W×H 흑백으로 줄여 base64 로 돌려줌.
// M.PROBE = 필름 결·스톱모션 떨림처럼 늘 바뀌는 장식은 빼고 그림 → '진짜 움직임'만 잴 수 있음
// 글자 자동 기록 (검사기 2026-12-19): 부품이 무엇이든 장면 버퍼(M.GLYC)에 찍히는 글자를 모두 상자·실제 크기(px)로 남김
// → 부품마다 RECA 를 달지 않아도 작은 글자·글자끼리 겹침·화면 밖·빈 상자를 잼. 렌더할 땐 M.GLY 가 비어 있어 그대로 그림만 그림.
// 2026-12-19 검사기: 조각 좌표 사각형 → 실제 화면 상자 (돌림·뒤집기까지 네 모서리로) 를 겹침 기록(RECA)에 남김
M.recLocal = (ctx, x0, y0, x1, y1, extra) => {
  if (!M.RECA || ctx.globalAlpha <= 0.3) return;
  const m = ctx.getTransform(), q = [[x0, y0], [x1, y0], [x0, y1], [x1, y1]].map(([x, y]) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f]);
  const xs = q.map(v => v[0]), ys = q.map(v => v[1]);
  M.RECA.push({ k: 'm', ...(extra || {}), b: [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)].map(Math.round) });
};
(() => {
  const P = CanvasRenderingContext2D.prototype, F = P.fillText, S = P.strokeText;
  const fpx = (font) => { const m = /(\d+(?:\.\d+)?)px/.exec(font || ''); return m ? +m[1] : 10; };
  const rec = (ctx, s, x, y, mw) => {
    if (!M.GLY || ctx.canvas !== M.GLYC || ctx.globalAlpha < 0.25) return;
    const str = String(s); if (!str.trim()) return;
    const m = ctx.measureText(str), T = ctx.getTransform();
    let L = -m.actualBoundingBoxLeft, R = m.actualBoundingBoxRight;
    if (mw != null && m.width > mw && m.width > 0) { const k = mw / m.width; L *= k; R *= k; }   // maxWidth 로 눌린 글자
    const A = m.actualBoundingBoxAscent, D = m.actualBoundingBoxDescent;
    const q = [[x + L, y - A], [x + R, y - A], [x + L, y + D], [x + R, y + D]].map(([px, py]) => [T.a * px + T.c * py + T.e, T.b * px + T.d * py + T.f]);
    const xs = q.map((p) => p[0]), ys = q.map((p) => p[1]), c = M.CUR || {};
    M.GLY.push({ s: str.slice(0, 40), b: [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)].map(Math.round),
      px: Math.round(fpx(ctx.font) * Math.hypot(T.c, T.d) * 10) / 10, a: Math.round(ctx.globalAlpha * 100) / 100,
      f: String(ctx.font).replace(/^.*?\d+(?:\.\d+)?px\s*/, '').slice(0, 24), id: c.id, ty: c.type });
  };
  P.fillText = function (s, x, y, mw) { rec(this, s, x, y, mw); return mw === undefined ? F.call(this, s, x, y) : F.call(this, s, x, y, mw); };
  P.strokeText = function (s, x, y, mw) { rec(this, s, x, y, mw); return mw === undefined ? S.call(this, s, x, y) : S.call(this, s, x, y, mw); };
})();

window.__probe = (t, x, y, w, h, W, H) => {
  M.PROBE = true;
  const ctx = M.ctx;
  M.REC = [];                                                       // 화면 끝에 닿는 글자 상자 (kits/paper.js text) → window.__tb
  M.RECA = window.__all ? [] : null;                                // 겹침 검사: 글자·획·숫자·사진 상자 전부 → window.__ra
  M.GLY = window.__gly ? [] : null; M.DRAWN = window.__gly ? [] : null;   // 모든 글자 · 이 순간 그린 부품 (window.__gl · __dr)
  ctx.save(); M.scene.frame(ctx, t); ctx.restore();
  window.__tb = M.REC; M.REC = null; window.__ra = M.RECA; M.RECA = null;
  window.__gl = M.GLY; window.__dr = M.DRAWN; M.GLY = null; M.DRAWN = null;
  if (!window.__pc) window.__pc = document.createElement('canvas');
  const pc = window.__pc; if (pc.width !== W || pc.height !== H) { pc.width = W; pc.height = H; }
  const g = pc.getContext('2d', { willReadFrequently: true });
  g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high';
  g.clearRect(0, 0, W, H); g.drawImage(M.canvasEl, x, y, w, h, 0, 0, W, H);
  const d = g.getImageData(0, 0, W, H).data, out = new Uint8Array(W * H);
  for (let i = 0, j = 0; j < out.length; i += 4, j++) out[j] = (d[i] * 77 + d[i + 1] * 150 + d[i + 2] * 29) >> 8;
  let s = ''; for (let i = 0; i < out.length; i += 8192) s += String.fromCharCode.apply(null, out.subarray(i, i + 8192));
  return btoa(s);
};

// ------------------------------------------------------------------ 추월 이야기 공통 모델 (시안 A/B/C)
// d: {years, hero:{values}, rivals:[{values, passYear}]}
M.chaseModel = (d, timing) => {
  const T = { intro: 2.0, main: 44, hold: 2.8, outro: 6.5, ...(timing || {}) };
  T.mainEnd = T.intro + T.main; T.end = T.mainEnd + T.hold; T.total = T.end + T.outro;
  const ys = d.years, n = ys.length - 1;
  const passes = d.rivals.filter((r) => r.passYear).map((r) => ({ ...r, k: ys.indexOf(r.passYear) }));
  const w = M.warp(n, passes.map((p) => ({ at: p.k - 0.15, width: 0.9, k: 3 })), { endSlow: 2.5, startSlow: 1.5 });
  const K = (t) => (t <= T.intro ? 0 : t >= T.mainEnd ? n : w((t - T.intro) / T.main));
  const val = (arr, k) => {            // 로그 보간 (null 허용)
    const i = Math.min(Math.floor(k), n), j = Math.min(i + 1, n), f = k - i;
    const a = arr[i], b = arr[j];
    if (a == null && b == null) return null;
    if (a == null) return b;
    if (b == null) return a;
    return Math.exp(M.lerp(Math.log(a), Math.log(b), f));
  };
  const passT = passes.map((p) => M.timeOf(K, p.k, T.intro, T.mainEnd));
  const active = (t, dur = 2.6) => {    // 지금 보여줄 추월 이벤트
    let i = -1;
    passT.forEach((pt, j) => { if (t >= pt && t - pt < dur) i = j; });
    return i < 0 ? null : { ...passes[i], age: t - passT[i], idx: i };
  };
  const meta = (triumphant = true) => ({
    duration: T.total, intro: T.intro, animEnd: T.end, cues: passT, triumphant,
    intensityAt: (s) => (s < T.intro ? 0 : s >= T.end ? 1 : 0.25 + 0.75 * (K(s) / n)),
  });
  return { T, K, val, passes, passT, active, meta, year: (k) => ys[0] + Math.floor(k + 1e-6), n };
};

// 조사: 받침 있으면 a, 없으면 b  (예: M.josa('스페인', '을', '를') → '스페인을')
M.josa = (word, a, b) => {
  const c = word.charCodeAt(word.length - 1);
  const has = c >= 0xac00 && c <= 0xd7a3 && (c - 0xac00) % 28 > 0;
  return word + (has ? a : b);
};
