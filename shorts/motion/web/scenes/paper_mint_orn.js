// scenes/paper_mint_orn.js — 지폐 장식 조각 (2026-11-14 사용자: 글자 둘레 네모 상자 이름표가 "너무 허접")
//   mint_plate : 지폐 틀 이름표 — 오목한 모서리 · 두 줄 테두리 사이 물결 무늬 · 모서리 꽃 장식 · 이름(크게) + 구분 장식 + 직함(작게, 자간 넓게)
//     it: s 이름 · sub 직함 · size 이름 글자 크기(기본 50) · sub_t 직함이 나오는 cue · accent 'ochre'|'red' · minW 최소 너비
//   mint_ribbon : 양 끝이 접힌 리본 띠 위 글자 (it.s, size)
//   테두리가 그려지며(0~0.5초) 안이 채워지고, 글자가 왼쪽부터 찍혀 나옴. 색은 지금 테마의 잉크(X.MINT).
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg;
  const F = (w, s) => `${w} ${s}px "Hahmlet", "Myeongjo", serif`;

  function plateShape(ctx, W, H, cr) {                             // 오목한 네 모서리 (지폐 틀)
    const x0 = -W / 2, y0 = -H / 2, x1 = W / 2, y1 = H / 2;
    ctx.beginPath();
    ctx.moveTo(x0 + cr, y0); ctx.lineTo(x1 - cr, y0); ctx.arc(x1, y0, cr, Math.PI, Math.PI / 2, true);
    ctx.lineTo(x1, y1 - cr); ctx.arc(x1, y1, cr, -Math.PI / 2, Math.PI, true);
    ctx.lineTo(x0 + cr, y1); ctx.arc(x0, y1, cr, 0, -Math.PI / 2, true);
    ctx.lineTo(x0, y0 + cr); ctx.arc(x0, y0, cr, Math.PI / 2, 0, true);
    ctx.closePath();
  }
  function waveBand(ctx, x0, x1, y, amp, ph) {                      // 테두리 사이 물결 두 가닥 (기요셰 띠)
    [0, Math.PI].forEach((o) => {
      ctx.beginPath();
      for (let x = x0; x <= x1; x += 3) { const yy = y + Math.sin((x - x0) * 0.09 + ph + o) * amp; x === x0 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); }
      ctx.stroke();
    });
  }
  function flower(ctx, x, y, r) {                                  // 모서리 꽃 장식 (작은 네 잎)
    ctx.beginPath();
    for (let a = 0; a <= 360; a += 6) { const th = a * Math.PI / 180, rr = r * (0.55 + 0.45 * Math.abs(Math.cos(th * 2))); const px = x + Math.cos(th) * rr, py = y + Math.sin(th) * rr; a ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
    ctx.closePath(); ctx.stroke();
    ctx.beginPath(); ctx.arc(x, y, r * 0.18, 0, Math.PI * 2); ctx.fill();
  }  X.MINTSHAPE = { plateShape, waveBand, flower };


  D.mint_plate = (ctx, it, k, age, info) => {
    const size = it.size || 50, sub = it.sub || '', MI = X.MINT;
    ctx.save();
    ctx.font = F(700, size); const nw = ctx.measureText(it.s || '').width;
    const ss = Math.round(size * 0.62); ctx.font = F(700, ss); ctx.letterSpacing = `${Math.round(ss * 0.12)}px`;
    const sw = ctx.measureText(sub).width; ctx.letterSpacing = '0px';
    const pad = size * 0.85, W = Math.max(it.minW || 0, nw, sw) + pad * 2, H = size * 1.3 + (sub ? ss * 1.9 : 0) + size * 0.35, cr = size * 0.32;
    const kb = seg(age, 0, 0.55), kf = seg(age, 0.12, 0.5);
    // 채움: 종이색 + 옅은 가로 물결(바탕 인쇄)
    if (kf > 0) {
      ctx.save(); ctx.globalAlpha *= kf; plateShape(ctx, W, H, cr); ctx.fillStyle = MI.pa; ctx.shadowColor = X.IK(0.25); ctx.shadowBlur = 14; ctx.shadowOffsetY = 4; ctx.fill(); ctx.restore();
      ctx.save(); ctx.globalAlpha *= kf; plateShape(ctx, W, H, cr); ctx.clip(); ctx.strokeStyle = X.I2(0.10); ctx.lineWidth = 0.8;
      for (let y = -H / 2 + 6; y < H / 2; y += 7) { ctx.beginPath(); for (let x = -W / 2; x <= W / 2; x += 6) { const yy = y + Math.sin(x * 0.03 + y * 0.2) * 2; x === -W / 2 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); } ctx.stroke(); }
      ctx.restore();
    }
    // 테두리: 바깥 굵은 선이 한 바퀴 그려지고, 안쪽 가는 선 + 사이 물결 + 모서리 꽃
    const per = 2 * (W + H);
    ctx.save(); plateShape(ctx, W, H, cr); ctx.setLineDash([per * kb, per]); ctx.strokeStyle = MI.ink; ctx.lineWidth = 2.6; ctx.stroke(); ctx.restore();
    if (kb > 0.5) {
      const a2 = seg(kb, 0.5, 1);
      ctx.save(); ctx.globalAlpha *= a2;
      ctx.save(); ctx.scale((W - 18) / W, (H - 18) / H); plateShape(ctx, W, H, cr); ctx.restore(); ctx.strokeStyle = X.IK(0.7); ctx.lineWidth = 1; ctx.stroke();
      ctx.strokeStyle = X.OC(0.55); ctx.lineWidth = 0.9;
      waveBand(ctx, -W / 2 + cr + 6, W / 2 - cr - 6, -H / 2 + 4.5, 1.6, age * 0.6);
      waveBand(ctx, -W / 2 + cr + 6, W / 2 - cr - 6, H / 2 - 4.5, 1.6, age * 0.6 + 1);
      ctx.strokeStyle = MI.ochre; ctx.fillStyle = MI.ochre; ctx.lineWidth = 1.2;
      [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => flower(ctx, sx * (W / 2 - cr * 0.35), sy * (H / 2 - cr * 0.35), cr * 0.42));
      ctx.restore();
    }
    // 글자: 왼쪽부터 찍혀 나옴 (조각칼 빛)
    const kt = seg(age, 0.3, 0.75);
    if (kt > 0) {
      const ny = -H / 2 + size * 0.35 + size * 0.95;
      ctx.save(); ctx.beginPath(); ctx.rect(-W / 2, -H / 2, W * kt, H); ctx.clip();
      ctx.font = F(700, size); ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic'; ctx.fillStyle = MI.ink; ctx.fillText(it.s || '', 0, ny);
      ctx.restore();
      if (sub) {
        const st = it.sub_t != null && info ? info.at(it.sub_t) : 0.45, ks = seg(age, st, st + 0.4);
        if (ks > 0) {
          const sy = ny + ss * 1.75, col = it.accent === 'red' ? MI.verm : MI.ochre;
          ctx.save(); ctx.globalAlpha *= ks;
          ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = 1.2;      // 구분 장식: 가는 선 둘 + 가운데 마름모
          const lw = Math.min(W * 0.32, sw * 0.5 + 30);
          ctx.beginPath(); ctx.moveTo(-lw, ny + ss * 0.55); ctx.lineTo(-10, ny + ss * 0.55); ctx.moveTo(10, ny + ss * 0.55); ctx.lineTo(lw, ny + ss * 0.55); ctx.stroke();
          ctx.beginPath(); ctx.moveTo(0, ny + ss * 0.55 - 5); ctx.lineTo(6, ny + ss * 0.55); ctx.lineTo(0, ny + ss * 0.55 + 5); ctx.lineTo(-6, ny + ss * 0.55); ctx.closePath(); ctx.fill();
          ctx.font = F(700, ss); ctx.letterSpacing = `${Math.round(ss * 0.12)}px`; ctx.textAlign = 'center'; ctx.fillText(sub, 0, sy);
          ctx.letterSpacing = '0px';
          ctx.restore();
        }
      }
    }
    if (M.RECA && ctx.globalAlpha > 0.3) {                        // 겹침 검사: 이름표 전체를 글자 상자로
      const m = ctx.getTransform(), q = [[-W / 2, -H / 2], [W / 2, H / 2]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
      M.RECA.push({ k: 't', s: String(it.s).slice(0, 24), plate: true, b: [q[0][0], q[0][1], q[1][0], q[1][1]].map(Math.round) });
    }
    ctx.restore();
  };
  X.SELF.mint_plate = 0.01;

  D.mint_ribbon = (ctx, it, k, age) => {                          // 양 끝이 접힌 리본 띠
    const size = it.size || 40, MI = X.MINT;
    ctx.save(); ctx.font = F(700, size);
    const tw = ctx.measureText(it.s || '').width, W = tw + size * 1.6, H = size * 1.5, tail = size * 0.9, e = M.ease.outBack(seg(age, 0, 0.45));
    if (e <= 0) { ctx.restore(); return; }
    ctx.scale(e, 1);
    const ribbon = (sx) => { ctx.beginPath(); const x0 = sx * W / 2 - sx * 6, x1 = sx * (W / 2 + tail);
      ctx.moveTo(x0, -H / 2 + 10); ctx.lineTo(x1, -H / 2 + 10); ctx.lineTo(x1 - sx * tail * 0.35, H * 0.1 + 5); ctx.lineTo(x1, H / 2 + 10); ctx.lineTo(x0, H / 2 + 10); ctx.closePath(); };
    [-1, 1].forEach((sx) => { ribbon(sx); ctx.fillStyle = X.OC(0.55); ctx.fill(); ctx.strokeStyle = MI.ink; ctx.lineWidth = 1.8; ctx.stroke(); });
    ctx.beginPath(); ctx.rect(-W / 2, -H / 2, W, H); ctx.fillStyle = MI.pa; ctx.fill(); ctx.strokeStyle = MI.ink; ctx.lineWidth = 2.2; ctx.stroke();
    ctx.strokeStyle = X.OC(0.6); ctx.lineWidth = 0.9; ctx.strokeRect(-W / 2 + 5, -H / 2 + 5, W - 10, H - 10);
    ctx.fillStyle = it.accent === 'red' || it.tone === 'red' ? MI.verm : it.tone === 'ink' ? MI.ink : MI.ochre; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(it.s || '', 0, 2);
    if (M.RECA && ctx.globalAlpha > 0.3) { const m = ctx.getTransform(), q = [[-W / 2 - tail, -H / 2], [W / 2 + tail, H / 2 + 10]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
      M.RECA.push({ k: 't', s: String(it.s).slice(0, 24), plate: true, b: [q[0][0], q[0][1], q[1][0], q[1][1]].map(Math.round) }); }
    ctx.restore();
  };
  X.SELF.mint_ribbon = 0.01;
})();

// ---------------------------------------------------------------- mint_etch : 옛 판화 그림(퍼블릭 도메인 스캔)을 지금 테마 잉크로 바꿔 종이 위에 새김
//   it: img(X.imgs 키) · w · h(없으면 그림 비율) · crop [x, y, w, h](0~1) · ink 'ink'|'sepia'|'ochre' · lo/hi 밝기 범위(0~1, 자동이면 생략)
//       feather 가장자리 번짐(0~0.3) · zoom [시작, 끝] 천천히 다가감 · reveal 'sweep'(위→아래 새김, 기본)|'fade' · fin 새기는 시간
//   깊이감은 조각의 depth(0.6 = 배경처럼 덜 움직임, 1.1 = 앞으로 더 움직임)로 — 여러 장을 겹쳐 2.5D.
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg;
  const cache = new Map();
  function inked(img, crop, ink, lo, hi, feather, W, H) {
    const key = [img.src, crop, ink, lo, hi, feather, W, H, X.MINT.name].join('|');
    if (cache.has(key)) return cache.get(key);
    const iw = img.naturalWidth || img.width, ih = img.naturalHeight || img.height;
    const [cx, cy, cw, ch] = crop || [0, 0, 1, 1];
    const c = document.createElement('canvas'); c.width = Math.ceil(W); c.height = Math.ceil(H);
    const g = c.getContext('2d', { willReadFrequently: true });
    g.drawImage(img, cx * iw, cy * ih, cw * iw, ch * ih, 0, 0, c.width, c.height);
    const d = g.getImageData(0, 0, c.width, c.height), p = d.data, n = p.length / 4;
    const L = new Float32Array(n);
    for (let i = 0; i < n; i++) L[i] = (0.299 * p[i * 4] + 0.587 * p[i * 4 + 1] + 0.114 * p[i * 4 + 2]) / 255;
    let a = lo, b = hi;
    if (a == null || b == null) { const s = Array.from(L.filter((_, i) => i % 7 === 0)).sort((u, v) => u - v); a = a == null ? s[Math.floor(s.length * 0.03)] : a; b = b == null ? s[Math.floor(s.length * 0.9)] : b; }
    const rgb = ink === 'sepia' ? [75, 50, 32] : ink === 'ochre' ? X.MINT.ochreRGB.split(',').map(Number) : X.MINT.inkRGB.split(',').map(Number);
    const fe = feather == null ? 0.06 : feather, ss = (e0, e1, v) => { const u = Math.min(1, Math.max(0, (v - e0) / (e1 - e0))); return u * u * (3 - 2 * u); };
    for (let y = 0, i = 0; y < c.height; y++) for (let x = 0; x < c.width; x++, i++) {
      const v = Math.min(1, Math.max(0, (L[i] - a) / Math.max(0.05, b - a)));     // 종이(밝음)=0 · 선(어두움)=1
      const f = fe <= 0 ? 1 : ss(0, fe * c.width, Math.min(x, c.width - x)) * ss(0, fe * c.height, Math.min(y, c.height - y));
      p[i * 4] = rgb[0]; p[i * 4 + 1] = rgb[1]; p[i * 4 + 2] = rgb[2]; p[i * 4 + 3] = Math.round(255 * Math.pow(1 - v, 1.15) * f);
    }
    g.putImageData(d, 0, 0);
    cache.set(key, c); return c;
  }
  D.mint_etch = (ctx, it, k, age) => {
    const img = X.imgs[it.img]; if (!img || !(img.naturalWidth || img.width)) return;
    const iw = img.naturalWidth || img.width, ih = img.naturalHeight || img.height, cr = it.crop || [0, 0, 1, 1];
    const w = it.w || 800, h = it.h || w * (ih * cr[3]) / (iw * cr[2]);
    const cv = inked(img, cr, it.ink || 'ink', it.lo, it.hi, it.feather, Math.min(1600, w * 1.25), Math.min(1600, w * 1.25) * h / w);
    const zz = it.zoom || [1.0, 1.06], z = M.lerp(zz[0], zz[1], M.ease.inOutSine(seg(age, 0, it.kb || 9)));
    const fin = it.fin == null ? 1.1 : it.fin, rv = fin <= 0.05 ? 1 : M.ease.inOutSine(seg(age, 0, fin));
    ctx.save(); ctx.scale(z, z); if (it.alpha != null) ctx.globalAlpha *= it.alpha;   // alpha: 옅은 배경 판화
    if (it.reveal === 'fade') { ctx.globalAlpha *= rv; ctx.drawImage(cv, -w / 2, -h / 2, w, h); }
    else {
      ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h * rv); ctx.clip(); ctx.drawImage(cv, -w / 2, -h / 2, w, h); ctx.restore();
      if (rv < 1) { const y = -h / 2 + h * rv, gq = ctx.createLinearGradient(-w / 2, 0, w / 2, 0);     // 조각칼 빛 (새기는 줄)
        gq.addColorStop(0, X.OC(0)); gq.addColorStop(0.5, X.OC(0.55)); gq.addColorStop(1, X.OC(0)); ctx.fillStyle = gq; ctx.fillRect(-w / 2, y - 1.5, w, 3); }
    }
    if ((M.RECA || X.L.mint) && ctx.globalAlpha > 0.3 && it.media !== false) {   // 사진처럼: 위에 얹힌 글자는 저절로 띠 · 겹침 검사 상자
      const m = ctx.getTransform(), q = [[-w / 2, -h / 2], [w / 2, h / 2]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
      const bb = [q[0][0], q[0][1], q[1][0], q[1][1]];
      if (M.RECA) M.RECA.push({ k: 'm', t: 'mint_etch', b: bb.map(Math.round) });
      X.MR.push(bb);
    }
    ctx.restore();
  };
  X.SELF.mint_etch = 0.01;
})();


// ---------------------------------------------------------------- 글자 받침 (2026-11-14 사용자: "글자만 덩그러니 → 뒤에 뭔가 덧대서 풍성하게")
//   mint_panel   : 지폐 판 — 오목 모서리 두 줄 테 · 테 사이 물결 · 테두리 미세 글자 · 안쪽 옅은 기요셰 결 · 모서리 꽃 (글 여러 줄을 한 판에)
//   mint_slip    : 타자기로 친 쪽지 — 크림 종이 · 옅은 줄 · 위 두 귀퉁이 테이프 · 살짝 기울어 툭 놓임 (질문·인용)
//   mint_telegram: 전보 양식 — 짙은 머리 띠 'TELEGRAM · 전보' · 칸 이름 · 줄 (옛 대화·통보)
//   mint_tag     : 증서 꼬리표 — 한쪽이 잘린 표 + 구멍 + 끈, 글자는 안에 (짧은 이름표·설명)
//   mint_postmark: 날짜 도장 — 두 줄 테 둥근 네모, 잉크가 덜 묻은 얼룩, 살짝 기울어 찍힘 (날짜·장소 머리말)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, E = M.ease, TAU = Math.PI * 2;
  const MS = () => X.MINTSHAPE;
  const F = (w, s) => `${w} ${s}px "Hahmlet", "Myeongjo", serif`;
  const rec = (ctx, w, h, s, kind) => {                             // 겹침 검사: 띠 있는 글자 상자로 기록 (안의 글자는 따로 기록됨)
    if (!M.RECA || ctx.globalAlpha < 0.3) return;
    const m = ctx.getTransform(), q = [[-w / 2, -h / 2], [w / 2, h / 2]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
    const b = [Math.min(q[0][0], q[1][0]), Math.min(q[0][1], q[1][1]), Math.max(q[0][0], q[1][0]), Math.max(q[0][1], q[1][1])].map(Math.round);
    if (kind === 't') M.RECA.push({ k: 't', s: String(s || '').slice(0, 24), plate: true, b, pb: b });
  };
  D.mint_panel = (ctx, it, k, age) => {
    const w = it.w || 700, h = it.h || 500, cr = it.cr || 26, fin = it.fin || 0.55, a = E.outCubic(seg(age, 0, fin * 0.6));
    const { plateShape, waveBand, flower } = MS(), MI = X.MINT;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.save(); plateShape(ctx, w, h, cr); ctx.fillStyle = MI.pa; ctx.shadowColor = X.IK(0.22); ctx.shadowBlur = 22; ctx.shadowOffsetY = 6; ctx.globalAlpha *= 0.95; ctx.fill(); ctx.restore();
    ctx.save(); plateShape(ctx, w - 28, h - 28, cr * 0.7); ctx.clip();                                         // 안쪽 기요셰 결 (옅게, 천천히 흐름)
    ctx.strokeStyle = X.I2(0.075); ctx.lineWidth = 0.9;
    for (let y = -h / 2 + 18; y < h / 2 - 10; y += 13) { ctx.beginPath(); for (let x = -w / 2; x <= w / 2; x += 6) { const yy = y + Math.sin(x * 0.035 + y * 0.05 + age * 0.4) * 4; x === -w / 2 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); } ctx.stroke(); }
    if (it.medal !== false) { const R = Math.min(w, h) * 0.42; ctx.strokeStyle = X.OC(0.10); ctx.lineWidth = 0.8;     // 가운데 큰 로제트 (아주 옅게)
      for (let q = 0; q < 3; q++) { ctx.beginPath(); for (let tt = 0; tt <= TAU + 0.01; tt += 0.02) { const r = R * (0.82 + 0.12 * Math.sin(tt * 18 + q * 2 + age * 0.3)); const px = Math.cos(tt) * r, py = Math.sin(tt) * r; tt ? ctx.lineTo(px, py) : ctx.moveTo(px, py); } ctx.stroke(); } }
    ctx.restore();
    const per = 2 * (w + h), kb = E.inOutSine(seg(age, 0.05, fin));
    ctx.save(); plateShape(ctx, w, h, cr); ctx.setLineDash([per * kb, per]); ctx.strokeStyle = MI.ink; ctx.lineWidth = 2.6; ctx.stroke(); ctx.restore();
    const a2 = seg(age, fin * 0.6, fin + 0.25);
    if (a2 > 0) {
      ctx.save(); ctx.globalAlpha *= a2;
      ctx.save(); ctx.scale((w - 22) / w, (h - 22) / h); plateShape(ctx, w, h, cr); ctx.restore(); ctx.strokeStyle = X.IK(0.6); ctx.lineWidth = 1; ctx.stroke();
      ctx.strokeStyle = X.OC(0.55); ctx.lineWidth = 1; waveBand(ctx, -w / 2 + cr + 6, w / 2 - cr - 6, -h / 2 + 6, 2.2, age * 0.8); waveBand(ctx, -w / 2 + cr + 6, w / 2 - cr - 6, h / 2 - 6, 2.2, -age * 0.8);
      if (it.micro !== false) {                                       // 테두리 미세 글자
        ctx.font = '600 11px "Pretendard", sans-serif'; ctx.fillStyle = X.IK(0.42); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        const word = it.micro_s || 'VALUE · TIME · RISK · FLOAT · CAPITAL · ', run = word.repeat(Math.ceil((w - 2 * cr) / (word.length * 6.2)) + 1);
        ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 + cr + 4, -h / 2, w - 2 * cr - 8, h); ctx.clip();
        ctx.fillText(run, 0, -h / 2 + 17); ctx.fillText(run, 0, h / 2 - 17); ctx.restore();
      }
      ctx.strokeStyle = MI.ochre; ctx.lineWidth = 1.4; [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => flower(ctx, sx * (w / 2 - cr * 0.62), sy * (h / 2 - cr * 0.62), cr * 0.36));
      ctx.restore();
    }
    ctx.restore();
  };
  D.mint_slip = (ctx, it, k, age) => {
    const w = it.w || 640, h = it.h || 300, fin = it.fin || 0.45, e = E.outCubic(seg(age, 0, fin)), rot = (it.rot == null ? -0.018 : it.rot) + (1 - e) * 0.05;
    ctx.save(); ctx.globalAlpha *= Math.min(1, age / (fin * 0.5)); ctx.translate(0, (1 - e) * -26); ctx.rotate(rot);
    ctx.save(); ctx.shadowColor = 'rgba(40,30,15,0.28)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 8;
    const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, '#f8f2e0'); g.addColorStop(1, '#efe5c9'); ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.restore();
    ctx.strokeStyle = 'rgba(70,90,110,0.13)'; ctx.lineWidth = 1;                                                       // 옅은 줄
    for (let y = -h / 2 + 48; y < h / 2 - 12; y += it.rule || 46) { ctx.beginPath(); ctx.moveTo(-w / 2 + 18, y); ctx.lineTo(w / 2 - 18, y); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(176,54,42,0.32)'; ctx.beginPath(); ctx.moveTo(-w / 2 + 46, -h / 2 + 6); ctx.lineTo(-w / 2 + 46, h / 2 - 6); ctx.stroke();   // 왼쪽 여백 붉은 줄
    if (it.head) { ctx.font = '700 15px "Pretendard", sans-serif'; ctx.fillStyle = X.IK(0.5); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.letterSpacing = '3px'; ctx.fillText(it.head, -w / 2 + 62, -h / 2 + 24); ctx.letterSpacing = '0px'; }
    if (it.tape !== false) [[-1, -0.3], [1, 0.25]].forEach(([sx, rr]) => {                                             // 위 귀퉁이 테이프
      ctx.save(); ctx.translate(sx * (w / 2 - 34), -h / 2 + 2); ctx.rotate(rr); ctx.fillStyle = 'rgba(232,222,188,0.78)'; ctx.fillRect(-46, -14, 92, 28);
      ctx.strokeStyle = 'rgba(160,140,90,0.25)'; ctx.strokeRect(-46, -14, 92, 28); ctx.restore(); });
    ctx.restore();
  };
  D.mint_telegram = (ctx, it, k, age) => {
    const w = it.w || 680, h = it.h || 360, fin = it.fin || 0.45, e = E.outCubic(seg(age, 0, fin));
    ctx.save(); ctx.globalAlpha *= Math.min(1, age / (fin * 0.5)); ctx.translate((1 - e) * 30, 0); ctx.rotate(it.rot || 0.012);
    ctx.save(); ctx.shadowColor = 'rgba(40,30,15,0.28)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 8; ctx.fillStyle = '#efe6c6'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.restore();
    const hb = 58; ctx.fillStyle = X.MINT.ink; ctx.fillRect(-w / 2, -h / 2, w, hb);
    ctx.font = '800 26px "Hahmlet", serif'; ctx.fillStyle = '#f3ead2'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.letterSpacing = '10px';
    ctx.fillText(it.title || 'TELEGRAM · 전보', 0, -h / 2 + hb / 2 + 1); ctx.letterSpacing = '0px';
    ctx.font = '600 14px "Pretendard", sans-serif'; ctx.fillStyle = X.IK(0.55); ctx.textAlign = 'left';
    const fy = -h / 2 + hb + 22; ctx.fillText('NO. ' + (it.no || '1986'), -w / 2 + 22, fy); ctx.textAlign = 'right'; ctx.fillText(it.date || 'DATE', w / 2 - 22, fy);
    ctx.strokeStyle = X.IK(0.25); ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(-w / 2 + 16, fy + 14); ctx.lineTo(w / 2 - 16, fy + 14); ctx.stroke();
    ctx.strokeStyle = X.IK(0.1); for (let y = fy + 60; y < h / 2 - 14; y += 52) { ctx.beginPath(); ctx.moveTo(-w / 2 + 24, y); ctx.lineTo(w / 2 - 24, y); ctx.stroke(); }
    ctx.strokeStyle = X.IK(0.5); ctx.lineWidth = 1.4; ctx.strokeRect(-w / 2 + 6, -h / 2 + 6, w - 12, h - 12);
    ctx.restore();
  };
  D.mint_tag = (ctx, it, k, age) => {
    const size = it.size || 40, fin = it.fin || 0.4, e = E.outBack ? E.outBack(seg(age, 0, fin)) : E.outCubic(seg(age, 0, fin));
    ctx.save(); ctx.font = F(700, size); const tw = ctx.measureText(it.s || '').width, w = tw + size * 1.6 + 30, h = size * 1.55;
    ctx.globalAlpha *= Math.min(1, age / 0.15); ctx.rotate((it.rot || -0.02) + (1 - Math.min(1, e)) * -0.15);
    const x0 = -w / 2, nx = 26;
    ctx.save(); ctx.shadowColor = 'rgba(40,30,15,0.25)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 4;
    ctx.beginPath(); ctx.moveTo(x0 + nx, -h / 2); ctx.lineTo(w / 2, -h / 2); ctx.lineTo(w / 2, h / 2); ctx.lineTo(x0 + nx, h / 2); ctx.lineTo(x0, 0); ctx.closePath();
    ctx.fillStyle = it.accent === 'red' ? '#f3dfd2' : X.MINT.pa; ctx.fill(); ctx.restore();
    ctx.strokeStyle = it.accent === 'red' ? X.MINT.verm : X.MINT.ink; ctx.lineWidth = 2; ctx.stroke();
    ctx.setLineDash([4, 4]); ctx.strokeStyle = X.IK(0.35); ctx.beginPath(); ctx.moveTo(x0 + nx + 8, -h / 2 + 7); ctx.lineTo(w / 2 - 7, -h / 2 + 7); ctx.lineTo(w / 2 - 7, h / 2 - 7); ctx.lineTo(x0 + nx + 8, h / 2 - 7); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = X.MINT.pa; ctx.strokeStyle = X.MINT.ochre; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.arc(x0 + nx, 0, 7, 0, TAU); ctx.fill(); ctx.stroke();   // 구멍 + 쇠고리
    ctx.strokeStyle = X.IK(0.6); ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(x0 + nx - 4, 0); ctx.bezierCurveTo(x0 - 10, -10, x0 - 26, -26, x0 - 34, -h * 0.55); ctx.stroke();   // 끈
    ctx.fillStyle = it.accent === 'red' ? X.MINT.verm : it.tone === 'ochre' ? X.MINT.ochre : X.MINT.ink; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = F(700, size);
    ctx.fillText(it.s || '', (x0 + nx + w / 2) / 2 + 4, size * 0.05);
    rec(ctx, w + 40, h, it.s, 't');
    ctx.restore();
  };
  D.mint_postmark = (ctx, it, k, age) => {
    const size = it.size || 40, fin = it.fin || 0.3, p = seg(age, 0, fin), sc = 1 + 0.35 * (1 - E.outCubic(p));
    ctx.save(); ctx.font = F(800, size); const tw = ctx.measureText(it.s || '').width, w = tw + size * 1.4, h = size * 1.7;
    ctx.globalAlpha *= Math.min(1, p * 2) * 0.92; ctx.rotate(it.rot == null ? -0.035 : it.rot); ctx.scale(sc, sc);
    const col = it.accent === 'red' ? X.MINT.verm : X.MINT.ink;
    ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 14); ctx.stroke();
    ctx.lineWidth = 1.2; ctx.beginPath(); ctx.roundRect(-w / 2 + 7, -h / 2 + 7, w - 14, h - 14, 9); ctx.stroke();
    ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(it.s || '', 0, size * 0.04);
    const r = M.rng(it.seed || 41); ctx.globalCompositeOperation = 'destination-out';                                   // 잉크가 덜 묻은 얼룩
    for (let i = 0; i < 90; i++) { ctx.globalAlpha = 0.25 + r() * 0.5; ctx.beginPath(); ctx.arc((r() - 0.5) * w, (r() - 0.5) * h, 1 + r() * 3.2, 0, TAU); ctx.fill(); }
    ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
    rec(ctx, w, h, it.s, 't');
    ctx.restore();
  };
  ['mint_panel', 'mint_slip', 'mint_telegram', 'mint_tag', 'mint_postmark'].forEach((n) => { X.SELF[n] = 0.01; });
})();
