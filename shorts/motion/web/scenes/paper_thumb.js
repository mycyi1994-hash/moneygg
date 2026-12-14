// scenes/paper_thumb.js — 종이 콜라주 편의 썸네일 (1080×1920 한 장). 파이썬(shorts/motion/paper_thumb.py)이 조각을 줌.
// d = {style, bg, rays, art:[조각], over:[조각], images, geo}
//   art  = 그림체(신문·리소) 색 바꿈을 받는 조각 (배경·사진·아이콘·도장) — paper_kinds 의 조각 그대로 (다 붙은 상태로 그림)
//   over = 색 바꿈 없이 맨 위에 그리는 조각 (큰 글자 thumb_big · 개미 thumb_ant · 스티커) → 폰 피드에서 눈에 확 띄게
// 큰 글자: 흰 테두리 + 검정 바깥 테두리 + 그림자 두 겹 (작게 보여도 또렷), `*…*` 부분은 강조색, strip = 오린 종이 띠 위에
'use strict';
M.scenes.paper_thumb = (() => {
  let D;
  const X = M.PAPER;

  function init(d) {
    D = d;
    X.setStyle(d.style || 'collage');
    const loads = Object.entries(d.images || {}).map(([k, src]) => new Promise((res) => {
      const im = new Image(); im.onload = () => { X.imgs[k] = im; res(); }; im.onerror = () => res(); im.src = src;
    }));
    if (d.geo) loads.push(fetch(d.geo).then((r) => r.json()).then((j) => { X.geo = j; }).catch(() => {}));
    return Promise.all(loads).then(() => ({ duration: 1, intro: 0, animEnd: 1, cues: [], sfx: [] }));
  }

  // 패널을 화면 전체로 넓혀 그림 (배경·그림체 색 바꿈이 1080×1920 전체에)
  function full(fn) {
    const P = X.L.P, o = { ...P };
    Object.assign(P, { x: 0, y: 0, w: M.W, h: M.H });
    try { fn(); } finally { Object.assign(P, o); }
  }

  // 가운데서 뻗는 햇살 무늬 (인쇄물 느낌)
  function rays(ctx, r) {
    const n = r.n || 22, cx = r.x || 540, cy = r.y || 900;
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(r.rot || 0.05);
    ctx.fillStyle = r.color || 'rgba(224,56,60,0.16)';
    for (let i = 0; i < n; i++) {
      const a0 = (i / n) * Math.PI * 2, a1 = a0 + Math.PI / n;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a0) * 1800, Math.sin(a0) * 1800); ctx.lineTo(Math.cos(a1) * 1800, Math.sin(a1) * 1800); ctx.closePath(); ctx.fill();
    }
    ctx.restore();
  }

  // 큰 글자 한 줄. o: size font(black|serif|hand) fill accent stroke outer strip(띠 색) rot maxW
  function bigText(ctx, s, o = {}) {
    const fam = o.font || 'black', size0 = o.size || 160;
    const font = (sz) => (fam === 'serif' ? X.serifF(800, sz) : fam === 'hand' ? X.handF(sz)
      : fam === 'pre' ? `900 ${sz}px "Pretendard", sans-serif`          // 프리텐다드 블랙: ㅇ·6 구멍이 커서 굵은 테두리에도 검은 점이 안 남음
      : `${sz}px "BlackHanSans", "Pretendard", sans-serif`);
    const segs = X.parse(s, o.fill || '#ffffff').map((p) => (p.hl ? { ...p, c: o.accent || '#ff2a2a' } : p));
    let size = size0;
    ctx.save();
    ctx.font = font(size);
    let w = segs.reduce((a, p) => a + ctx.measureText(p.s).width, 0);
    if (o.maxW && w > o.maxW) { size *= o.maxW / w; ctx.font = font(size); w = o.maxW; }
    if (o.rot) ctx.rotate(o.rot);
    ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left'; ctx.lineJoin = 'round';
    const y = size * 0.36;
    if (o.strip) {                                                   // 오린 종이 띠 (들쭉날쭉한 가장자리)
      const r = M.rng(o.seed || 5), pw = w + size * 0.5, ph = size * 1.18;
      X.shadowed(ctx, () => {
        ctx.beginPath(); ctx.moveTo(-pw / 2, -ph / 2);
        for (let x = -pw / 2; x < pw / 2; x += 22) ctx.lineTo(x + 11, -ph / 2 + (r() - 0.5) * 9);
        ctx.lineTo(pw / 2, ph / 2);
        for (let x = pw / 2; x > -pw / 2; x -= 22) ctx.lineTo(x - 11, ph / 2 + (r() - 0.5) * 9);
        ctx.closePath(); ctx.fillStyle = o.strip; ctx.fill();
      }, { blur: 14, lift: 8, shadow: 'rgba(0,0,0,0.45)' });
    }
    let x = -w / 2;
    const outer = o.outer || '#111111';
    const passes = o.strip ? [] : [                                   // [굵기, 색(강조), 색(보통), 어긋남]
      [size * 0.34, 'rgba(0,0,0,0.35)', 'rgba(0,0,0,0.35)', 10, 14],   // 그림자
      [size * (o.outerW || 0.30), outer, outer, 0, 0],                 // 바깥 검정 (o.outerW = 굵기)
      [size * (o.inner || 0.15), o.stroke || '#ffffff', outer, 0, 0],   // 강조 글자만 안쪽 흰 테두리 (흰·노란 글자는 검정 테두리만) · o.inner = 굵기(아주 굵은 글자의 ㅇ 구멍에 검은 점이 남으면 키움)
    ];
    passes.forEach(([lw, ca, cb, dx, dy]) => {
      let xx = x;
      ctx.lineWidth = lw;
      segs.forEach((p) => { ctx.strokeStyle = p.hl ? ca : cb; ctx.strokeText(p.s, xx + dx, y + dy); xx += ctx.measureText(p.s).width; });
    });
    if (o.fillStroke) {                                               // 글자 제 색으로 살짝 둘러 아주 작은 구멍(ㅇ)을 메움 — 검은 점 방지
      let xx = x; ctx.lineWidth = size * o.fillStroke;
      segs.forEach((p) => { ctx.strokeStyle = p.c; ctx.strokeText(p.s, xx, y); xx += ctx.measureText(p.s).width; });
    }
    segs.forEach((p) => { ctx.fillStyle = p.c; ctx.fillText(p.s, x, y); x += ctx.measureText(p.s).width; });
    ctx.restore();
  }
  X.D.thumb_big = (ctx, it) => bigText(ctx, it.s, it);
  X.D.thumb_ant = (ctx, it) => M.MASCOT.draw(ctx, 0, 0, 1, it.mood || 'shock', it.at || 0.31);
  // 외침 말풍선: 꼬리를 먼저 그리고 풍선을 덮어 (꼬리 선이 글자를 지나가지 않게), 글자는 굵은 고딕
  X.D.thumb_say = (ctx, it) => {
    const size = it.size || 62;
    ctx.save(); ctx.font = `${size}px "BlackHanSans", "Pretendard", sans-serif`;
    const w = ctx.measureText(it.s).width + size * 1.3, h = size * 1.9;
    const tx = it.tail[0] - it.x, ty = it.tail[1] - it.y, ta = Math.atan2(ty, tx), n = [-Math.sin(ta), Math.cos(ta)];
    const bx = Math.cos(ta) * w * 0.3, by = Math.sin(ta) * h * 0.3;
    const tail = () => { ctx.beginPath(); ctx.moveTo(bx + n[0] * 26, by + n[1] * 26); ctx.lineTo(tx, ty); ctx.lineTo(bx - n[0] * 26, by - n[1] * 26); ctx.closePath(); };
    const body = () => {
      ctx.beginPath();
      for (let i = 0; i <= 22; i++) { const a = (i / 22) * Math.PI * 2, rr = i % 2 ? 0.88 : 1.1; const px = Math.cos(a) * w * 0.56 * rr, py = Math.sin(a) * h * 0.6 * rr; i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
      ctx.closePath();
    };
    ctx.lineJoin = 'round'; ctx.lineWidth = 10; ctx.strokeStyle = '#111';
    X.shadowed(ctx, () => { ctx.fillStyle = '#fffdf6'; tail(); ctx.fill(); }, { blur: 10, lift: 5 }); tail(); ctx.stroke();
    X.shadowed(ctx, () => { ctx.fillStyle = '#fffdf6'; body(); ctx.fill(); }, { blur: 12, lift: 6 }); body(); ctx.stroke();
    ctx.fillStyle = '#fffdf6'; tail(); ctx.fill();
    body(); ctx.fill();
    ctx.fillStyle = it.color || '#111'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(it.s, 0, size * 0.06);
    ctx.restore();
  };
  X.D.thumb_rays = (ctx, it) => rays(ctx, { ...it, x: 0, y: 0 });

  function frame(ctx) {
    X.S.t = 0.37; X.S.z = 1; X.S.cam = { x: M.W / 2, y: M.H / 2, z: 1 };
    const bj = { t0: -30, t1: 99, gs: -30, vis: { kind: 'items', at: {}, dark: !!D.dark } };
    const draw = (list) => (list || []).map((it, n) => [it.z || 0, n, it]).sort((a, b) => a[0] - b[0] || a[1] - b[1])
      .forEach(([, n, it]) => X.drawItem(ctx, it, bj, 0, n));
    ctx.save();
    full(() => {
      X.background(ctx, D.bg);
      if (D.rays) rays(ctx, D.rays);
      draw(D.art);
      X.post(ctx);
    });
    const r0 = Math.min(M.W, M.H) * 0.48, r1 = Math.max(M.W, M.H) * 0.65;   // 가장자리를 살짝 어둡게 (가운데로 눈이 감). 세로 520·1250
    const v = ctx.createRadialGradient(M.W / 2, M.H / 2 - 40, r0, M.W / 2, M.H / 2, r1);
    v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${D.vignette == null ? 0.3 : D.vignette})`);
    ctx.fillStyle = v; ctx.fillRect(0, 0, M.W, M.H);
    draw(D.over);
    ctx.restore();
  }

  return { init, frame };
})();

// ================================================================ 미주일기식 썸네일 조각 (2026-11-12 사용자 지시 '썸네일도 미주일기처럼')
// 레퍼런스: 왼쪽 절반에 무대 위 인물 실사를 크게(가장자리는 어둠에 녹음) · 오른쪽 짙은 파랑 바탕에 신비로운 개념 그림 하나 + 흰 이름 글씨 ·
// 아래 작은 금빛 세리프 한 줄 · 그 밑 큰 흰 세리프 제목, 핵심 낱말만 짙은 빨강 상자. 테두리·노란 강조·얼굴 원 없음.
(() => {
  const X = M.PAPER;
  // nxthumb_grad: 사각 영역에 그라데이션. {x,y,w,h (가운데 기준), dir:'h'|'v'|'r', stops:[[0,'#..'],[1,'#..']]}
  X.D.nxthumb_grad = (ctx, it) => {
    const w = it.w || M.W, h = it.h || M.H, x0 = -w / 2, y0 = -h / 2;
    const g = it.dir === 'r' ? ctx.createRadialGradient(it.cx || 0, it.cy || 0, 0, it.cx || 0, it.cy || 0, it.r || Math.max(w, h) / 2)
      : it.dir === 'v' ? ctx.createLinearGradient(0, y0, 0, y0 + h) : ctx.createLinearGradient(x0, 0, x0 + w, 0);
    (it.stops || [[0, '#000'], [1, '#000']]).forEach(([p, c]) => g.addColorStop(p, c));
    ctx.save(); if (it.rot) ctx.rotate(it.rot); if (it.blend) ctx.globalCompositeOperation = it.blend;
    if (it.shadow) { ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = it.shadow; ctx.shadowOffsetY = it.shadow * 0.3; }
    ctx.fillStyle = g; ctx.fillRect(x0, y0, w, h); ctx.restore();
  };
  // nxthumb_photo: 사진을 상자에 꽉 채워(가운데 fx·fy, zoom 배) 그리고 가장자리를 부드럽게 녹임.
  //   fade:{l,r,t,b} 녹이는 폭(px) · grade: CSS filter · tint: 덮는 색 · blend: 'screen' 이면 검정 바탕이 사라짐
  X.D.nxthumb_photo = (ctx, it) => {
    const im = X.imgs[it.img]; if (!im) return;
    const w = Math.round(it.w), h = Math.round(it.h), iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height;
    const sc = Math.max(w / iw, h / ih) * (it.zoom || 1), sw = w / sc, sh = h / sc;
    const sx = Math.min(Math.max((it.fx == null ? 0.5 : it.fx) * iw - sw / 2, 0), iw - sw);
    const sy = Math.min(Math.max((it.fy == null ? 0.5 : it.fy) * ih - sh / 2, 0), ih - sh);
    const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d');
    if (it.grade) g.filter = it.grade;
    g.drawImage(im, sx, sy, sw, sh, 0, 0, w, h); g.filter = 'none';
    if (it.tint) { g.fillStyle = it.tint; g.fillRect(0, 0, w, h); }
    const f = it.fade || {};
    g.globalCompositeOperation = 'destination-in';
    const side = (k, x0, y0, x1, y1) => {
      if (!f[k]) return;
      const gr = g.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,1)');
      g.fillStyle = gr; g.fillRect(0, 0, w, h);
      // 녹이는 띠 밖은 그대로 남게: 띠 너머 쪽을 다시 1로 (그라데이션이 끝난 뒤 값은 1로 이어짐)
    };
    side('l', 0, 0, f.l, 0); side('r', w, 0, w - (f.r || 0), 0); side('t', 0, 0, 0, f.t); side('b', 0, h, 0, h - (f.b || 0));
    g.globalCompositeOperation = 'source-over';
    ctx.save(); if (it.rot) ctx.rotate(it.rot); if (it.blend) ctx.globalCompositeOperation = it.blend; if (it.alpha != null) ctx.globalAlpha *= it.alpha;
    if (it.shadow) { ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = it.shadow; ctx.shadowOffsetY = it.shadow * 0.3; }
    ctx.drawImage(c, -w / 2, -h / 2); ctx.restore();
  };
  // nxthumb_text: 테두리 없는 글 한 줄. s 안의 [ … ] 는 상자(box 색) 안 글. {size, font:'serif'|'sans', weight, fill, box, pad, align, shadow, maxW, track}
  X.D.nxthumb_text = (ctx, it) => {
    const fam = it.font || 'serif', wt = it.weight || (fam === 'serif' ? 800 : 600);
    const font = (sz) => (it.family ? `${wt} ${sz}px "${it.family}", "Pretendard", sans-serif`       // 편마다 다른 글꼴 (Hahmlet·PlexKR·Gowun 등)
      : fam === 'serif' ? `${wt} ${sz}px "Myeongjo", "Pretendard", serif` : `${wt} ${sz}px "Pretendard", sans-serif`);
    const parts = []; String(it.s).split(/(\[[^\]]*\])/).forEach((p) => { if (!p) return; parts.push(p[0] === '[' ? { s: p.slice(1, -1), box: true } : { s: p, box: false }); });
    let size = it.size || 120; const pad = (it.pad == null ? 0.32 : it.pad), gap = size * 0.18;
    ctx.save(); if (it.rot) ctx.rotate(it.rot); ctx.font = font(size); if (it.track && 'letterSpacing' in ctx) ctx.letterSpacing = `${it.track}px`;
    const meas = () => parts.reduce((a, p) => a + ctx.measureText(p.s).width + (p.box ? size * pad * 2 + gap : 0), 0);
    let W = meas();
    if (it.maxW && W > it.maxW) { size *= it.maxW / W; ctx.font = font(size); W = meas(); }
    let x = it.align === 'left' ? 0 : it.align === 'right' ? -W : -W / 2;
    ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
    parts.forEach((p) => {
      const tw = ctx.measureText(p.s).width;
      if (p.box) {
        x += gap; const bw = tw + size * pad * 2, bh = size * 1.22;
        ctx.save(); ctx.fillStyle = it.box || '#8a2731'; ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = size * 0.25; ctx.shadowOffsetY = size * 0.05;
        ctx.fillRect(x, -bh / 2 + size * 0.02, bw, bh); ctx.restore();
        ctx.fillStyle = it.boxFill || it.fill || '#ffffff'; ctx.fillText(p.s, x + size * pad, size * 0.04); x += bw;
      } else {
        ctx.save();
        if (it.shadow !== false) { ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = size * 0.28; ctx.shadowOffsetY = size * 0.04; }
        ctx.fillStyle = it.fill || '#ffffff'; ctx.fillText(p.s, x, size * 0.04); ctx.restore(); x += tw;
      }
    });
    ctx.restore();
  };
  ['nxthumb_grad', 'nxthumb_photo', 'nxthumb_text'].forEach((k) => { X.SELF[k] = 0.01; });
})();

// nxthumb_line: 분필빛·금빛 선 하나 (채널 고유 문법 — 영상 속 선 그림과 같은 결). {pts:[[x,y]…](화면 좌표, 가운데 기준 아님), color, width, glow, alpha, dash}
(() => {
  const X = M.PAPER;
  X.D.nxthumb_line = (ctx, it) => {
    const P = it.pts || []; if (P.length < 2) return;
    ctx.save(); ctx.translate(-(it.x || 0), -(it.y || 0));         // pts 는 화면 좌표 그대로
    if (it.alpha != null) ctx.globalAlpha *= it.alpha;
    ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.strokeStyle = it.color || '#e8c75a'; ctx.lineWidth = it.width || 4;
    if (it.dash) ctx.setLineDash(it.dash);
    if (it.glow) { ctx.shadowColor = it.glowColor || 'rgba(232,199,90,0.7)'; ctx.shadowBlur = it.glow; }
    ctx.beginPath(); P.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke();
    if (it.dot) { ctx.setLineDash([]); ctx.fillStyle = it.color || '#e8c75a'; const [x, y] = P[P.length - 1]; ctx.beginPath(); ctx.arc(x, y, it.dot, 0, Math.PI * 2); ctx.fill(); }
    ctx.restore();
  };
  X.SELF.nxthumb_line = 0.01;
})();
