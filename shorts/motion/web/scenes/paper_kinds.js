// scenes/paper_kinds.js — 데이터로 짜는 범용 종이 콜라주 장면 (M.PAPER.V.items)
// vis = {kind: 'items', items: [{type, t, in, out, x, y, rot, s, depth, z, …}]}
//   t / t2 / out = cue 이름(그 낱말을 말하는 순간) 또는 초(비트 시작 기준), dt = 거기서 더 늦춤(초). out: 'end' = 비트 끝
//   s = 크기(숫자) — 글자 조각(text·card·stamp·sticker·speech·note)에선 s 가 내용이라 크기는 sc
//   in  = 등장: slap(툭, 기본) · place(손이 들고 와 내려놓음) · drop(위에서 떨어져 튕김) · pop · fade · wipe(왼→오) ·
//         type(타자기) · big(0초부터 크게 떠 있다가 쾅) · slam(크게 날아와 쾅 + 먼지) · none
//   out = 사라짐: fade(기본) · fly(it.fly 방향으로 날아감) · poof(펑)
//   같은 group 의 앞 비트 items 도 계속 그려짐 (out 이 없으면) → 한 장면 위에 조각이 쌓임
// 종류: photo · card · note · clip(신문 오린 것) · text · num(촤라락 숫자) · stamp · sticker · circle · underline · marker ·
//       arrow · line · span(기간 괄호) · icon(X.I) · pin · yarn(빨간 실) · tag · speech(말풍선) · bar · people · bubble(거품) ·
//       dust · chart(데이터 선 그래프) · map(세계 지도) · img(오린 그림) · flagimg
// 실사 다큐(cine): still(화면 가득 사진 + 켄 번즈, 비율이 안 맞으면 흐린 뒤판) · lower(하단 이름표) · shade(글 얹을 쪽 어둡게) ·
//       spot(한 곳만 밝게) · rect(빨간 네모가 그려지며 둘러쌈). cine 그림체에선 글자 기본색이 흰색(dark)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, V = X.V;
  const seg = M.seg, eo = M.ease.outCubic, eb = M.ease.outBack;
  const bounce = (x) => {
    const n = 7.5625, d = 2.75;
    if (x < 1 / d) return n * x * x;
    if (x < 2 / d) return n * (x -= 1.5 / d) * x + 0.75;
    if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + 0.9375;
    return n * (x -= 2.625 / d) * x + 0.984375;
  };
  const when = (bj, v) => (typeof v === 'number' ? v : v == null ? 0 : (bj.vis.at && bj.vis.at[v] != null ? bj.vis.at[v] : 0));
  // 스스로 움직이는 종류: 등장 방식 없이 k(0→1, dur 초)를 받아 직접 그림
  const SELF = { stamp: 0.22, sticker: 0.3, pin: 0.3, tag: 0.4, speech: 0.3, bar: 0.8, people: 1.0, bubble: 1.0, chart: 3.0,
    map: 0.6, dust: 0.9, circle: 0.45, underline: 0.4, marker: 0.35, arrow: 0.45, line: 1.0, yarn: 0.6, span: 0.5,
    kin: 0.25, gleam: 1.0, sweep: 0.9, timeline: 0.8, lower: 0.7, shade: 0.6, spot: 0.6, rect: 0.5, rule: 0.7 };
  const FIXED = { lower: 1, shade: 1 };                               // 카메라가 움직여도 화면에 고정 (depth 0)
  const DUR = { slap: 0.28, place: 1.0, drop: 0.6, pop: 0.3, fade: 0.35, wipe: 0.5, big: 0.36, slam: 0.24, none: 0.01 };
  const korean = (v, dec = 0) => {                                   // 1조 1,120억 · 556억 · 3,500만
    const a = Math.abs(v), sg = v < 0 ? '-' : '';
    if (a >= 1e16) { const gy = Math.floor(a / 1e16), jo = Math.round((a - gy * 1e16) / 1e12); return sg + `${X.num(gy)}경` + (jo ? ` ${X.num(jo)}조` : ''); }   // 1경 5,146조
    if (a >= 1e12) { const jo = Math.floor(a / 1e12), eok = Math.round((a - jo * 1e12) / 1e8); return sg + `${X.num(jo)}조` + (eok ? ` ${X.num(eok)}억` : ''); }
    if (a >= 1e8) {
      if (!dec) return sg + `${X.num(Math.round(a / 1e8))}억`;                      // 5,558.85억 → 5,559억 (반올림)
      const eok = Math.floor(a / 1e8), man = Math.round((a - eok * 1e8) / 1e4); return sg + `${X.num(eok)}억` + (man ? ` ${X.num(man)}만` : '');
    }
    if (a >= 1e4) return sg + `${X.num(a / 1e4, dec)}만`;
    return sg + X.num(a, dec);
  };
  // 실사 다큐: 사진 위 글자가 묻히지 않게 짙은 그림자를 깔고 그림 (테두리 stroke 를 준 글자는 그대로)
  const cineSh = (ctx, it, fn) => (X.ST.name === 'cine' && !it.stroke && it.shade !== false ? X.shadowed(ctx, fn, { shadow: 'rgba(0,0,0,0.85)', blur: 26, lift: 2 }) : fn());
  const fmt = (v, it) => (it.pre || '') + (it.fmt === 'kr' ? korean(v, it.dec || 0) : it.fmt === 'plain' ? String(Math.round(v)) : X.num(v, it.dec || 0)) + (it.suf || '');

  // ---------------------------------------------------------------- 그리기 (모두 (0,0) 기준, 등장 효과는 바깥에서)
  // 부품 장부 (2026-12-19 부품 정리): 이름마다 등록한 파일을 적어 둠 → 다른 파일이 같은 이름을 모르고 덮어쓰면 오류(그리기 전에 멈춤).
  // 일부러 덮어쓸 때(지폐 판·어두운 판이 기본 부품을 바꿔 그림)는 그 파일에서 먼저 X.override('이름', …). 장부 = window.__kindReg() (python -m shorts.motion.kinds)
  const KREG = {}, OVER = {};
  const fileOf = () => { const s = document.currentScript; return s ? s.getAttribute('src') : 'runtime'; };
  const D = new Proxy({}, { set(o, k, v) {
    const f = fileOf(), prev = KREG[k] || [];
    if (prev.length && !prev.includes(f) && !(OVER[k] || []).includes(f)) console.error(`부품 이름 겹침: '${String(k)}' — ${prev.join(', ')} 에 이미 있는데 ${f} 가 덮어씀 (일부러면 그 파일에서 먼저 X.override('${String(k)}'))`);
    KREG[k] = prev.concat([f]); o[k] = v; return true; } });
  X.override = (...names) => { const f = fileOf(); names.forEach((n) => { OVER[n] = (OVER[n] || []).concat([f]); }); };
  window.__kindReg = () => ({ reg: KREG, over: OVER });
  D.photo = (ctx, it, k, age) => {
    const kb = M.ease.inOutSine(seg(age, 0, it.kb || 7));
    const zz = it.zoom || (it.kbz === false ? null : [1, 1.07]);            // 줌을 안 주면 7초 동안 7% 천천히 다가감 (켄 번즈)
    const z = zz ? M.lerp(zz[0], zz[1], kb) : 1;
    const fx = it.pan ? M.lerp(it.pan[0][0], it.pan[1][0], kb) : it.fx, fy = it.pan ? M.lerp(it.pan[0][1], it.pan[1][1], kb) : it.fy;
    const w = it.w || 420, h = it.h || 320, img = X.imgs[it.img];
    if (it.frame === 'none') {
      const tl = it.tilt == null ? 0 : Array.isArray(it.tilt) ? M.lerp(it.tilt[0], it.tilt[1], kb) : it.tilt;
      if (tl && img) {                                               // 원근 기울기 (y축으로 돌아간 종이, 그림자는 띠로 그린 뒤 아래에)
        ctx.save(); if (it.blur) ctx.filter = `blur(${it.blur}px)`;
        X.tiltDraw(ctx, img, w, h, tl, { zoom: z, fx, fy });
        ctx.restore(); return;
      }
      ctx.save(); if (it.blur) ctx.filter = `blur(${it.blur}px)`;
      X.shadowed(ctx, () => { ctx.fillStyle = '#ddd'; ctx.fillRect(-w / 2, -h / 2, w, h); }, { blur: 16 });
      if (img) X.drawImg(ctx, img, w, h, { zoom: z, fx, fy });
      ctx.restore();
      return;
    }
    X.polaroid(ctx, img, 0, 0, w, h, 0, { k: 1, caption: it.caption, print: it.print, zoom: z, fx, fy, tape: it.tape, seed: it.seed || 3, amp: 0.5 });
  };
  D.img = (ctx, it, k, age) => {                                     // 오린 그림 (테두리 없이, it.round = 동그랗게)
    const w = it.w || 300, h = it.h || 300, img = X.imgs[it.img];
    if (!img) return;
    X.shadowed(ctx, () => {
      ctx.save(); ctx.beginPath(); if (it.round) ctx.ellipse(0, 0, w / 2, h / 2, 0, 0, Math.PI * 2); else ctx.rect(-w / 2, -h / 2, w, h);
      ctx.fillStyle = '#fbf8f1'; ctx.fill(); ctx.clip(); X.drawImg(ctx, img, w, h, { zoom: it.zoom ? it.zoom[0] : 1, fx: it.fx, fy: it.fy }); ctx.restore();
    }, { blur: 14 });
    if (it.round) { ctx.lineWidth = 8; ctx.strokeStyle = '#fbf8f1'; ctx.beginPath(); ctx.ellipse(0, 0, w / 2, h / 2, 0, 0, Math.PI * 2); ctx.stroke(); }
  };
  const lines = (ctx, it, dark) => {                                 // 카드 속 글줄: it.s (한 줄) 또는 it.text [{s, y, size, font, color, x, align}]
    const rows = it.text || (it.s != null ? [{ s: it.s }] : []);
    const n = rows.length, size0 = it.size || 46, lh = it.lh || size0 * 1.25;
    rows.forEach((r, i) => {
      const y = r.y != null ? r.y : (i - (n - 1) / 2) * lh + size0 * 0.33;
      X.text(ctx, r.s, r.x || 0, y, { font: r.font || it.font || 'hand', size: r.size || size0, color: r.color || it.color || (dark ? C.chalk : C.ink),
        maxW: r.maxW || (it.w || 360) - 40, align: r.align, weight: r.weight });
    });
  };
  D.card = (ctx, it) => X.card(ctx, 0, 0, it.w || 360, it.h || 220, 0, { k: 1, lines: it.lines, fill: it.fill, tape: it.tape, seed: it.seed || 3, inner: () => lines(ctx, it) });
  D.note = (ctx, it) => {                                            // 노란 포스트잇
    const w = it.w || 300, h = it.h || 260;
    X.shadowed(ctx, () => {
      ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.lineTo(w / 2, -h / 2); ctx.lineTo(w / 2, h / 2 - 18); ctx.quadraticCurveTo(w / 2 - 4, h / 2, w / 2 - 30, h / 2 + 4);
      ctx.lineTo(-w / 2, h / 2); ctx.closePath(); ctx.fillStyle = it.fill || '#f6e27c'; ctx.fill();
    }, { blur: 12, lift: 7 });
    ctx.fillStyle = 'rgba(0,0,0,0.06)'; ctx.fillRect(-w / 2, -h / 2, w, 34);
    lines(ctx, { ...it, w });
  };
  D.clip = (ctx, it) => {                                            // 신문에서 오린 기사 (찢긴 가장자리 · 제호 · 큰 제목 · 사진 · 글줄)
    const w = it.w || 560, h = it.h || 420, r = M.rng(it.seed || 5), st = 18, pts = [];
    for (let x = -w / 2; x < w / 2; x += st) pts.push([x, -h / 2 + (r() - 0.5) * 8]);
    for (let y = -h / 2; y < h / 2; y += st) pts.push([w / 2 + (r() - 0.5) * 8, y]);
    for (let x = w / 2; x > -w / 2; x -= st) pts.push([x, h / 2 + (r() - 0.5) * 8]);
    for (let y = h / 2; y > -h / 2; y -= st) pts.push([-w / 2 + (r() - 0.5) * 8, y]);
    const path = () => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); };
    X.shadowed(ctx, () => { path(); ctx.fillStyle = it.fill || '#efe7d1'; ctx.fill(); }, { blur: 16, lift: 8 });
    ctx.save(); path(); ctx.clip();
    const g = ctx.createRadialGradient(0, 0, h * 0.2, 0, 0, w * 0.75); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(150,115,50,0.22)');
    ctx.fillStyle = g; ctx.fillRect(-w / 2 - 10, -h / 2 - 10, w + 20, h + 20);
    let y = -h / 2 + 22;
    if (it.mast) {
      X.text(ctx, it.mast, 0, y + 30, { font: 'serif', size: it.ms || 34, color: C.ink, maxW: w - 50 }); y += 44;
      ctx.fillStyle = C.ink; ctx.fillRect(-w / 2 + 22, y, w - 44, 3); ctx.fillRect(-w / 2 + 22, y + 7, w - 44, 1.5); y += 16;
    }
    if (it.date) { X.text(ctx, it.date, 0, y + 26, { font: 'serif', size: 26, color: C.gray, maxW: w - 50 }); y += 36; }
    const hs = it.hs || 62;
    String(it.head || '').split('\n').forEach((ln) => { if (!ln) return; X.text(ctx, ln, 0, y + hs * 0.92, { font: 'serif', size: hs, weight: 800, color: it.hc || C.ink, maxW: w - 44 }); y += hs * 1.12; });
    if (it.sub) { X.text(ctx, it.sub, 0, y + 34, { font: 'serif', size: 32, weight: 700, color: C.gray, maxW: w - 50 }); y += 46; }
    y += 8;
    const bot = h / 2 - 20;
    if (it.img && X.imgs[it.img]) {
      const pw = (w - 64) * (it.iw || 0.5), ph = Math.min(bot - y, it.ih || (bot - y));
      ctx.save(); ctx.translate(-w / 2 + 22 + pw / 2, y + ph / 2); X.drawImg(ctx, X.imgs[it.img], pw, ph, { fx: it.fx, fy: it.fy }); ctx.restore();
      ctx.fillStyle = 'rgba(40,35,25,0.32)';
      for (let yy = y + 4; yy < bot; yy += 17) ctx.fillRect(-w / 2 + 40 + pw, yy, w - 62 - pw - (r() < 0.15 ? 60 : 0), 6);
    } else {
      ctx.fillStyle = 'rgba(40,35,25,0.32)';
      const cw = (w - 64) / 2;
      for (let col = 0; col < 2; col++) for (let yy = y + 4; yy < bot; yy += 17) ctx.fillRect(-w / 2 + 22 + col * (cw + 20), yy, cw - (r() < 0.15 ? 50 : 0), 6);
    }
    ctx.restore();
  };
  D.text = (ctx, it, k, age, info) => {
    const o = { font: it.font || 'serif', size: it.size || 60, color: it.color || (info.dark ? C.chalk : C.ink), align: it.align, maxW: it.maxW,
      box: it.box, boxColor: it.boxColor, stroke: it.stroke, weight: it.weight, alpha: it.ta, plate: it.plate, rawText: !!it.raw, soft: it.soft, sw: it.sw };
    if (info.kind === 'type') { cineSh(ctx, it, () => X.typed(ctx, it.s, 0, 0, k, { ...o, seed: it.seed })); return; }
    const ls = String(it.s).split('\n'), lh = it.lh || o.size * 1.2;
    cineSh(ctx, it, () => ls.forEach((ln, i) => X.text(ctx, ln, 0, (i - (ls.length - 1) / 2) * lh, o)));
  };
  D.num = (ctx, it, k, age, info) => {
    const v = it.v0 != null ? X.roll(it.v0, it.v, seg(age - (it.rollAt || 0), 0, it.roll || 0.8)) : it.v;
    const size = it.size || 120;
    cineSh(ctx, it, () => X.text(ctx, fmt(v, it), 0, 0, { font: it.font || 'serif', size, color: it.color || (info.dark ? C.chalk : C.ink), maxW: it.maxW || 900, stroke: it.stroke, weight: it.weight }));
    if (it.unit) X.text(ctx, it.unit, 0, it.uy || size * 0.72, { font: it.ufont || 'serif', size: it.us || size * 0.4, color: it.uc || it.color || (info.dark ? C.chalk : C.ink), maxW: it.maxW || 900 });
  };
  D.stamp = (ctx, it, k) => X.stamp(ctx, it.s, 0, 0, it.r || 90, 0, k, it.color || C.red);
  D.sticker = (ctx, it, k) => X.sticker(ctx, it.s, 0, 0, k, { size: it.size, color: it.color, rot: 0, seed: it.seed });
  D.circle = (ctx, it, k) => X.circle(ctx, 0, 0, it.rx || 120, it.ry || 70, k, { color: it.color, width: it.width, seed: it.seed || 5 });
  D.underline = (ctx, it, k) => X.underline(ctx, -(it.w || 300) / 2, 0, it.w || 300, k, { color: it.color, width: it.width });
  D.marker = (ctx, it, k) => X.marker(ctx, -(it.w || 300) / 2, 0, it.w || 300, k, { color: it.color, width: it.width || 30, alpha: it.ma });
  D.arrow = (ctx, it, k) => X.arrow(ctx, 0, 0, it.to[0] - (it.x || 0), it.to[1] - (it.y || 0), { k, bend: it.bend, color: it.color, width: it.width });
  D.line = (ctx, it, k) => {                                         // 손으로 긋는 선 (it.pts 패널 좌표)
    const p = it.pts; if (!p || p.length < 2) return;
    const seglen = p.slice(1).map((q, i) => Math.hypot(q[0] - p[i][0], q[1] - p[i][1])), tot = seglen.reduce((a, b) => a + b, 0);
    let left = tot * k;
    ctx.save(); X.ink(ctx, { color: it.color || C.ink, width: it.width || 6 }); if (it.dash) ctx.setLineDash(it.dash);
    ctx.beginPath(); ctx.moveTo(p[0][0] - (it.x || 0), p[0][1] - (it.y || 0));
    for (let i = 1; i < p.length && left > 0; i++) {
      const f = Math.min(1, left / seglen[i - 1]);
      ctx.lineTo(M.lerp(p[i - 1][0], p[i][0], f) - (it.x || 0), M.lerp(p[i - 1][1], p[i][1], f) - (it.y || 0)); left -= seglen[i - 1];
    }
    ctx.stroke(); ctx.restore();
  };
  D.span = (ctx, it, k, age, info) => {                              // 기간 괄호 ├──── 25년 ────┤
    const w = it.w || 400, e = eo(k), col = it.color || C.red;
    ctx.save(); X.ink(ctx, { color: col, width: it.width || 6 });
    ctx.beginPath(); ctx.moveTo(-w / 2, -18); ctx.lineTo(-w / 2, 18); ctx.moveTo(-w / 2, 0); ctx.lineTo(-w / 2 + w * e, 0); ctx.stroke();
    if (k >= 1) { ctx.beginPath(); ctx.moveTo(w / 2, -18); ctx.lineTo(w / 2, 18); ctx.stroke(); }
    ctx.restore();
    if (it.label) X.slap(ctx, 0, -28, seg(age - (info.dur || 0.5), 0, 0.25), () => X.text(ctx, it.label, 0, 0, { font: it.font || 'hand', size: it.size || 64, color: col, stroke: info.dark ? null : '#fbf8f1' }), { seed: 7, from: 1.8 });
  };
  D.icon = (ctx, it) => { const f = X.I && X.I[it.name]; if (f) f(ctx, 0, 0, 1, it.o || {}); };
  D.pin = (ctx, it, k) => X.pushpin(ctx, 0, 0, k, it.color);
  D.yarn = (ctx, it, k, age, info) => {
    const dx = it.to[0] - (it.x || 0), dy = it.to[1] - (it.y || 0);
    X.yarn(ctx, 0, 0, dx, dy, k, { sag: it.sag, color: it.color, age: age - (info.dur || 0.6) });
    if (it.pins !== false) { X.pushpin(ctx, 0, 0, seg(age, 0, 0.2)); if (k >= 1) X.pushpin(ctx, dx, dy, seg(age - (info.dur || 0.6), 0, 0.2)); }
  };
  D.tag = (ctx, it, k) => X.tag(ctx, 0, 0, it.label, { k, w: it.w, h: it.h, size: it.size, seed: it.seed || 1 });
  D.speech = (ctx, it, k) => X.speech(ctx, 0, 0, it.s, k, { tail: it.tail ? [it.tail[0] - (it.x || 0), it.tail[1] - (it.y || 0)] : null, size: it.size, shout: it.shout, fill: it.fill, color: it.color });
  D.bar = (ctx, it, k, age, info) => {                               // 아래(0,0)에서 자라는 막대. it.h 최대 높이 · it.val 위 글 · it.label 아래 글
    const w = it.w || 120, hh = (it.h || 300) * eo(k), col = it.color || C.pink, cine = X.ST.name === 'cine';   // cine: 테두리 없이 · 고딕 이름
    ctx.save(); if (!cine) X.ink(ctx, { width: 4 }); ctx.fillStyle = col; ctx.fillRect(-w / 2, -hh, w, hh); if (!cine) ctx.strokeRect(-w / 2, -hh, w, hh); ctx.restore();
    const dark = info.dark;
    if (it.label) X.text(ctx, it.label, 0, 52, { font: cine ? 'sans' : 'hand', weight: cine ? 700 : undefined, size: it.ls || 44, color: dark ? C.chalk : C.ink, maxW: it.lw || w + 120 });
    if (it.val != null) {
      const s = typeof it.val === 'number' ? fmt(it.val * eo(k), it) : it.val;
      X.text(ctx, s, 0, -hh - 18, { font: 'serif', size: it.vs || 48, color: it.vc || (dark ? C.chalk : C.ink), alpha: seg(k, 0.2, 0.5), maxW: it.lw || w + 140 });
    }
  };
  D.people = (ctx, it, k, age, info) => {                            // n 명이 하나씩 퐁 → hl 순간 k 명만 빨갛게 (나머지 흐려짐)
    const n = it.n || 10, cols = it.cols || Math.min(n, 5), gap = it.gap || 120, ps = it.ps || 0.5;
    const rows = Math.ceil(n / cols), step = it.step || Math.min(0.06, 0.9 / n);
    const hl = it.hl != null ? info.at(it.hl) : 1e9, hk = seg(age - hl, 0, 0.3);
    for (let i = 0; i < n; i++) {
      const col = i % cols, row = Math.floor(i / cols);
      const x = (col - (cols - 1) / 2) * gap, y = (row - (rows - 1) / 2) * gap * 1.25;
      const kk = seg(age - i * step, 0, 0.22);
      if (kk <= 0) continue;
      const on = i < (it.k || 0);
      ctx.save(); ctx.globalAlpha *= on ? 1 : 1 - 0.6 * hk;
      X.slap(ctx, x, y, kk, () => X.I.person(ctx, 0, 0, ps, { fill: on && hk > 0 ? `rgba(224,56,60,${0.2 + 0.7 * hk})` : (it.fill || 'rgba(35,54,94,0.14)'), tie: it.tie }), { from: 1.6, seed: 30 + i, amp: 0.4 });
      ctx.restore();
    }
  };
  D.bubble = (ctx, it, k, age, info) => {                            // 부풀다가 pop 순간 펑 (방울·고리·부스러기)
    const pa = it.pop != null ? age - info.at(it.pop) : -1;
    const r = M.lerp(it.r0 || 40, it.r1 || 200, eo(seg(age, 0, it.grow || 1.5))) * (1 + 0.025 * Math.sin(info.t * 5));
    if (pa < 0) { X.I.bubble(ctx, 0, 0, 1, { r, label: it.label, size: it.size }); return; }
    if (pa > 0.9) return;
    const e = eo(seg(pa, 0, 0.35));
    ctx.save(); ctx.globalAlpha *= 1 - seg(pa, 0, 0.35); ctx.strokeStyle = 'rgba(120,170,220,0.9)'; ctx.lineWidth = 6 * (1 - e) + 1;
    ctx.beginPath(); ctx.arc(0, 0, r * (1 + 0.4 * e), 0, Math.PI * 2); ctx.stroke(); ctx.restore();
    const rr = M.rng(it.seed || 3);
    ctx.save(); ctx.fillStyle = 'rgba(150,195,235,0.8)';
    for (let i = 0; i < 18; i++) { const a = rr() * Math.PI * 2, d = r * (0.8 + 0.9 * e * (0.6 + rr())); ctx.globalAlpha = 1 - seg(pa, 0.2, 0.9); ctx.beginPath(); ctx.arc(Math.cos(a) * d, Math.sin(a) * d + 120 * pa * pa, 4 + rr() * 6, 0, Math.PI * 2); ctx.fill(); }
    ctx.restore();
    X.dust(ctx, 0, 0, pa, { seed: 4, power: r / 160 });
  };
  D.dust = (ctx, it, k, age) => X.dust(ctx, 0, 0, age, { power: it.power || 1, seed: it.seed || 7, n: it.n });
  // 옛 기록 영상 (퍼블릭 도메인 영화 구간). it.clip 이름 · it.w/h · it.frame = tv(옛 TV) | film(필름 띠) | photo(사진 틀) | none ·
  // it.rate 재생 속도 · it.loop 반복(기본: 끝 장면에서 멈춤) · it.tint 세피아(기본 0.35) · it.label TV 아래/사진 아래 손글씨
  // it.seq = [[클립, 초], …] 이면 몽타주: 차례로 바뀌며(바뀔 때 0.1초 번쩍) 끝나면 처음부터 (it.loop === false 면 마지막에서 멈춤)
  const clipAt = (it, age) => {
    if (!it.seq || !it.seq.length) return [it.clip, age, 1e9];
    const tot = it.seq.reduce((a, q) => a + q[1], 0);
    let a = Math.max(0, age);
    if (it.loop !== false) a %= tot; else a = Math.min(a, tot - 1e-3);
    for (const [c, d] of it.seq) { if (a < d) return [c, a, a]; a -= d; }
    const last = it.seq[it.seq.length - 1]; return [last[0], last[1], 1e9];
  };
  const filmPic = (ctx, it, age, info, w, h) => {
    const [cname, cage, since] = clipAt(it, age);
    const F = (X.clips || {})[cname];
    ctx.save(); ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, it.frame === 'tv' ? 26 : 2); ctx.clip();
    ctx.fillStyle = '#151412'; ctx.fillRect(-w / 2, -h / 2, w, h);
    age = cage;
    if (F && (F.n || F.frames.length)) {
      const n = F.n || F.frames.length, raw = Math.floor(Math.max(0, age) * F.fps * (it.rate || 1)), fi = it.loop ? raw % n : Math.min(n - 1, raw);
      const img = F.get ? F.get(fi) : F.frames[fi];
      if (img && img.width) {
        const ir = img.width / img.height, r = w / h, z = (it.zoom || 1) * (1 + 0.05 * M.ease.inOutSine(M.seg(age, 0, 8)));   // 살짝 다가감 (it.zoom = 확대)
        let sw = img.width, sh = img.height; if (ir > r) sw = img.height * r; else sh = img.width / r;
        sw /= z; sh /= z;
        const fx = it.fx == null ? 0.5 : it.fx, fy = it.fy == null ? 0.5 : it.fy;                  // 보일 곳 (0 = 왼쪽·위)
        ctx.drawImage(img, (img.width - sw) * fx, (img.height - sh) * fy, sw, sh, -w / 2, -h / 2, w, h);
      }
    }
    const fr = Math.floor(info.t * 12), rr = M.rng(900 + fr);
    if (since < 0.12 && it.seq && !it.clean && !(X.L && X.L.noir)) { ctx.fillStyle = `rgba(255,250,235,${0.5 * (1 - since / 0.12)})`; ctx.fillRect(-w / 2, -h / 2, w, h); }   // 컷 번쩍
    ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(255,226,178,${it.tint == null ? 0.35 : it.tint})`; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.globalCompositeOperation = 'source-over';
    if (!it.clean) {                                    // it.clean = 현대 영상(청문회·위성): 옛 필름 깜빡임·긁힘·먼지 없이 (2026-11 only-AI)
      ctx.fillStyle = `rgba(255,250,235,${0.02 + rr() * 0.06})`; ctx.fillRect(-w / 2, -h / 2, w, h);            // 깜빡임
      for (let i = 0; i < 2; i++) if (rr() < 0.5) {                                                        // 세로 긁힘
        const sx = -w / 2 + rr() * w; ctx.strokeStyle = `rgba(255,248,230,${0.25 + rr() * 0.3})`; ctx.lineWidth = 1 + rr();
        ctx.beginPath(); ctx.moveTo(sx, -h / 2); ctx.lineTo(sx + (rr() - 0.5) * 8, h / 2); ctx.stroke();
      }
      for (let i = 0; i < 4; i++) { ctx.fillStyle = `rgba(20,14,8,${0.25 + rr() * 0.4})`; ctx.beginPath(); ctx.arc(-w / 2 + rr() * w, -h / 2 + rr() * h, 1 + rr() * 2.5, 0, Math.PI * 2); ctx.fill(); }
    }
    const v = ctx.createRadialGradient(0, 0, Math.min(w, h) * 0.3, 0, 0, Math.max(w, h) * 0.65);
    v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(10,6,2,0.55)'); ctx.fillStyle = v; ctx.fillRect(-w / 2, -h / 2, w, h);
    if (it.frame === 'tv') {                                                                             // 브라운관 반사광
      const g = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2);
      g.addColorStop(0, 'rgba(255,255,255,0.16)'); g.addColorStop(0.35, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
      ctx.fillStyle = 'rgba(0,0,0,0.10)'; for (let y = -h / 2; y < h / 2; y += 4) ctx.fillRect(-w / 2, y, w, 1.5);   // 주사선
    }
    ctx.restore();
  };
  D.footage = (ctx, it, k, age, info) => {
    const w = it.w || 560, h = it.h || 420, fr = it.frame || 'tv';
    if (fr === 'tv') {                                                                                    // 1950년대 나무 TV
      const bw = w + 70, bh = h + 70, kx = w / 2 + 35;
      X.shadowed(ctx, () => { ctx.fillStyle = '#6e4a2c'; ctx.beginPath(); ctx.roundRect(-bw / 2, -bh / 2, bw + 110, bh, 28); ctx.fill(); }, { blur: 22, lift: 10 });
      X.ink(ctx, { width: 5 }); ctx.beginPath(); ctx.roundRect(-bw / 2, -bh / 2, bw + 110, bh, 28); ctx.stroke();
      ctx.strokeStyle = 'rgba(255,220,170,0.18)'; ctx.lineWidth = 3;
      for (let y = -bh / 2 + 18; y < bh / 2; y += 22) { ctx.beginPath(); ctx.moveTo(-bw / 2 + 10, y); ctx.lineTo(bw / 2 + 100, y + 4); ctx.stroke(); }   // 나뭇결
      X.ink(ctx, { width: 5 });
      [[-60, 0.6], [40, 1.6]].forEach(([dy, a]) => { ctx.fillStyle = '#e8dcc2'; ctx.beginPath(); ctx.arc(kx + 55, dy, 22, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(kx + 55, dy); ctx.lineTo(kx + 55 + Math.cos(a) * 18, dy + Math.sin(a) * 18); ctx.stroke(); });
      ctx.fillStyle = 'rgba(0,0,0,0.35)'; for (let i = 0; i < 5; i++) ctx.fillRect(kx + 35, 90 + i * 12, 40, 5);   // 스피커 구멍
      ctx.beginPath(); ctx.moveTo(-30, -bh / 2); ctx.lineTo(-110, -bh / 2 - 120); ctx.moveTo(30, -bh / 2); ctx.lineTo(120, -bh / 2 - 110); ctx.stroke();   // 안테나
      ctx.fillStyle = '#2a2a2e'; ctx.beginPath(); ctx.ellipse(0, -bh / 2, 46, 14, 0, Math.PI, 0); ctx.fill();
      filmPic(ctx, it, age, info, w, h);
      X.ink(ctx, { width: 6 }); ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 26); ctx.stroke();
      if (it.label) X.text(ctx, it.label, 55, bh / 2 + 48, { font: 'hand', size: it.ls || 40, color: C.ink, stroke: 'rgba(251,248,241,0.9)' });
      return;
    }
    if (fr === 'film') {                                                                                  // 필름 띠 (구멍)
      const ph = 34;
      X.shadowed(ctx, () => { ctx.fillStyle = '#1d1b19'; ctx.fillRect(-w / 2 - 16, -h / 2 - ph, w + 32, h + ph * 2); }, { blur: 16, lift: 8 });
      ctx.fillStyle = '#f1ead9'; const step = 30, off = (info.t * 90) % step;
      for (let x = -w / 2 - 10 - off; x < w / 2 + 10; x += step) { [-h / 2 - ph + 9, h / 2 + 9].forEach((y) => { ctx.beginPath(); ctx.roundRect(x, y, 16, 16, 3); ctx.fill(); }); }
      filmPic(ctx, it, age, info, w, h);
      if (it.label) X.text(ctx, it.label, 0, h / 2 + ph + 46, { font: 'hand', size: it.ls || 40, color: C.ink, stroke: 'rgba(251,248,241,0.9)' });
      return;
    }
    if (fr === 'photo') {                                                                                 // 사진 틀 + 테이프
      X.shadowed(ctx, () => { ctx.fillStyle = '#fbf8f1'; ctx.fillRect(-w / 2 - 16, -h / 2 - 16, w + 32, h + (it.label ? 86 : 32)); }, { blur: 18, lift: 8 });
      filmPic(ctx, it, age, info, w, h);
      if (it.label) X.text(ctx, it.label, 0, h / 2 + 52, { font: 'hand', size: it.ls || 38, color: C.ink, maxW: w });
      if (it.tape !== false && !X.L.mijoo) X.tape(ctx, 0, -h / 2 - 14, Math.min(150, w * 0.4), 0.05);
      return;
    }
    filmPic(ctx, it, age, info, w, h);
  };
  // 옛 신문에서 오린 조각 (실제 지면 그림 it.img): 찢긴 가장자리 · 누렇게 바램 · 테이프. it.w (높이는 그림 비율)
  D.newsclip = (ctx, it) => {
    const img = X.imgs[it.img]; if (!img) return;
    const w = it.w || 520, h = it.h || w * img.height / img.width, r = M.rng(it.seed || 12), st = 16, pts = [];
    for (let x = -w / 2; x < w / 2; x += st) pts.push([x, -h / 2 + (r() - 0.5) * 10]);
    for (let y = -h / 2; y < h / 2; y += st) pts.push([w / 2 + (r() - 0.5) * 10, y]);
    for (let x = w / 2; x > -w / 2; x -= st) pts.push([x, h / 2 + (r() - 0.5) * 10]);
    for (let y = h / 2; y > -h / 2; y -= st) pts.push([-w / 2 + (r() - 0.5) * 10, y]);
    const path = () => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); };
    X.shadowed(ctx, () => { path(); ctx.fillStyle = '#efe6cf'; ctx.fill(); }, { blur: 16, lift: 8 });
    ctx.save(); path(); ctx.clip();
    ctx.drawImage(img, -w / 2, -h / 2, w, h);
    ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(240,222,180,0.55)'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.globalCompositeOperation = 'source-over';
    const g = ctx.createRadialGradient(0, 0, Math.min(w, h) * 0.3, 0, 0, Math.max(w, h) * 0.7);
    g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(140,100,40,0.25)'); ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.restore();
    if (it.tape !== false) { X.tape(ctx, -w * 0.32, -h / 2 + 4, 120, -0.25); X.tape(ctx, w * 0.32, -h / 2 + 4, 120, 0.22); }
  };
  D.flagimg = (ctx, it) => { const w = it.w || 240, h = it.h || 160; M.flag(ctx, it.code, -w / 2, -h / 2, w, h, { r: 6 }); };

  // ---------------------------------------------------------------- 실사 다큐(cine) 조각
  // still: 사진 한 장을 화면 가득 + 켄 번즈 (기본 9초 동안 8% 다가감). 세로 사진처럼 비율이 안 맞으면(fit 'contain')
  //   같은 사진을 흐리고 어둡게 뒤에 깔고 가운데에 온전히. it.img · it.w/h(기본 패널보다 3% 크게) · it.fit auto|cover|contain ·
  //   it.zoom [시작, 끝] · it.pan [[fx, fy], [fx, fy]] · it.fx/fy · it.kb 초 · it.cx 앞 사진 가로 위치(contain)
  // 사진 입체(2.5D): it.fg = {ell: [cx, cy, rx, ry]} 또는 {poly: [[x, y]…]} (그림 비율 0~1) · feather 가장자리 흐림(0.14) · depth 더 다가오는 정도(0.06)
  // → 인물만 오려 배경보다 조금 더 커지게 겹쳐 그림 (배경은 켄 번즈로 천천히, 인물은 한 겹 앞에서 더 다가옴 + 그림자)
  function fgCut(it, img) {
    const fg = it.fg, sc = Math.min(1, 1400 / Math.max(img.width, img.height)), W = Math.round(img.width * sc), H = Math.round(img.height * sc);
    return M.cached('fg-' + it.img + JSON.stringify(fg), W, H, (c) => {
      c.drawImage(img, 0, 0, W, H);
      c.globalCompositeOperation = 'destination-in';
      const f = fg.feather == null ? 0.14 : fg.feather;
      if (fg.poly) {
        c.filter = `blur(${Math.max(2, Math.round(f * Math.min(W, H) * 0.2))}px)`;
        c.beginPath(); fg.poly.forEach(([x, y], i) => (i ? c.lineTo(x * W, y * H) : c.moveTo(x * W, y * H))); c.closePath();
        c.fillStyle = '#000'; c.fill(); c.filter = 'none';
      } else {
        const [ex, ey, rx, ry] = fg.ell || [0.5, 0.45, 0.32, 0.45];
        c.save(); c.translate(ex * W, ey * H); c.scale(1, (ry * H) / (rx * W));
        const R = rx * W, g = c.createRadialGradient(0, 0, R * (1 - f), 0, 0, R);
        g.addColorStop(0, 'rgba(0,0,0,1)'); g.addColorStop(1, 'rgba(0,0,0,0)');
        c.fillStyle = g; c.beginPath(); c.arc(0, 0, R, 0, Math.PI * 2); c.fill(); c.restore();
      }
      c.globalCompositeOperation = 'source-over';
    });
  }
  function fgDraw(ctx, it, img, rect, w, h, kb) {
    const fg = it.fg, cut = fgCut(it, img), q = cut.width / img.width, d = fg.depth == null ? 0.06 : fg.depth;
    const c0 = fg.ell ? fg.ell : fg.poly.reduce((a, p) => [a[0] + p[0] / fg.poly.length, a[1] + p[1] / fg.poly.length], [0, 0]);
    const [sx, sy, sw, sh] = rect;
    const Xc = -w / 2 + (c0[0] * img.width - sx) * (w / sw), Yc = -h / 2 + (c0[1] * img.height - sy) * (h / sh), s2 = 1 + d * kb;
    ctx.save(); ctx.translate(Xc, Yc); ctx.scale(s2, s2); ctx.translate(-Xc, -Yc);
    ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 8;
    ctx.drawImage(cut, sx * q, sy * q, sw * q, sh * q, -w / 2, -h / 2, w, h);
    ctx.restore();
  }
  D.still = (ctx, it, k, age) => {
    const img = X.imgs[it.img], P = X.L.P, w = it.w || P.w * 1.03, h = it.h || P.h * 1.03;
    if (!img || !img.width) { ctx.fillStyle = '#1a1b1f'; ctx.fillRect(-w / 2, -h / 2, w, h); return; }
    const kb = M.ease.inOutSine(seg(age, 0, it.kb || 9)), zz = it.zoom || [1, 1.08], z = M.lerp(zz[0], zz[1], kb);
    const fx = it.pan ? M.lerp(it.pan[0][0], it.pan[1][0], kb) : it.fx, fy = it.pan ? M.lerp(it.pan[0][1], it.pan[1][1], kb) : it.fy;
    const ir = img.width / img.height, fit = it.fit || (ir < (w / h) * 0.72 ? 'contain' : 'cover');
    if (fit === 'cover') {
      X.drawImg(ctx, img, w, h, { zoom: z, fx, fy });
      if (it.fg) fgDraw(ctx, it, img, X.imgRect(img, w, h, { zoom: z, fx, fy }), w, h, kb);
      return;
    }
    const bl = M.cached('still-blur-' + it.img, 192, 88, (c) => {           // 작게 흐려 둔 뒤판을 늘려 그림 (값싼 흐림)
      c.filter = 'blur(3px)'; c.save(); c.translate(96, 44); X.drawImg(c, img, 212, 100, {}); c.restore();
      c.filter = 'none'; c.fillStyle = 'rgba(0,0,0,0.55)'; c.fillRect(0, 0, 192, 88);
    });
    ctx.save(); ctx.imageSmoothingEnabled = true; ctx.drawImage(bl, -w / 2, -h / 2, w, h); ctx.restore();
    const ch = h * (it.ch || 0.94) * (1 + (z - 1) * 0.5), cw = ch * ir, cx = it.cx || 0;
    X.shadowed(ctx, () => { ctx.fillStyle = '#111'; ctx.fillRect(cx - cw / 2, -ch / 2, cw, ch); }, { blur: 34, lift: 10, shadow: 'rgba(0,0,0,0.65)' });
    ctx.drawImage(img, cx - cw / 2, -ch / 2, cw, ch);
    if (it.fg) { ctx.save(); ctx.translate(cx, 0); fgDraw(ctx, it, img, [0, 0, img.width, img.height], cw, ch, kb); ctx.restore(); }
  };
  // lower: 하단 이름표 — 빨간 막대가 서고, 어두운 띠가 펼쳐지고, 흰 명조 이름 + 회색 설명이 미끄러져 들어옴. (x, y) = 왼쪽 아래
  //   it.s 이름 · it.sub 설명 · it.size(58) · it.ss(36). 화면에 고정
  D.lower = (ctx, it, k, age) => {
    const e = eo(seg(age, 0, 0.45)), e2 = eo(seg(age, 0.15, 0.7)), size = it.size || 58, ss = it.ss || 36;
    ctx.save(); ctx.font = X.serifF(800, size); const w1 = ctx.measureText(String(it.s)).width;
    ctx.font = X.sansF(600, ss); const w2 = it.sub ? ctx.measureText(String(it.sub)).width : 0; ctx.restore();
    const w = Math.max(w1, w2) + 80, h = size * 1.3 + (it.sub ? ss * 1.55 : 0) + 22;
    const g = ctx.createLinearGradient(0, 0, w + 180, 0);
    g.addColorStop(0, 'rgba(8,9,12,0.8)'); g.addColorStop(0.72, 'rgba(8,9,12,0.6)'); g.addColorStop(1, 'rgba(8,9,12,0)');
    ctx.save(); ctx.beginPath(); ctx.rect(0, -h, (w + 180) * e, h); ctx.clip(); ctx.fillStyle = g; ctx.fillRect(0, -h, w + 180, h); ctx.restore();
    ctx.fillStyle = X.STYLES[X.ST.name].box; ctx.fillRect(0, -h * e, 10, h * e);
    ctx.save(); ctx.beginPath(); ctx.rect(14, -h - 6, (w + 60) * e2, h + 12); ctx.clip();
    const tx = 38 - (1 - e2) * 34;
    X.text(ctx, it.s, tx, -h + 10 + size * 0.98, { font: 'serif', size, color: '#ffffff', align: 'left' });
    if (it.sub) X.text(ctx, it.sub, tx, -16, { font: 'sans', size: ss, weight: 600, color: '#c9ccd3', align: 'left' });
    ctx.restore();
  };
  // shade: 글을 얹을 쪽을 어둡게 (it.side left|right|bottom|top|all · it.a 진하기 0.65 · it.span 덮는 비율 0.6). 화면에 고정
  D.shade = (ctx, it, k) => {
    const P = X.L.P, a = (it.a == null ? 0.65 : it.a) * M.ease.inOutSine(Math.min(1, k)), sp = it.span || 0.6, sd = it.side || 'left';
    const x0 = P.x - P.w * 0.1, y0 = P.y - P.h * 0.1, W = P.w * 1.2, H = P.h * 1.2;
    if (sd === 'all') { ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.fillRect(x0, y0, W, H); return; }
    const g = sd === 'left' ? ctx.createLinearGradient(P.x, 0, P.x + P.w * sp, 0)
      : sd === 'right' ? ctx.createLinearGradient(P.x + P.w, 0, P.x + P.w * (1 - sp), 0)
        : sd === 'bottom' ? ctx.createLinearGradient(0, P.y + P.h, 0, P.y + P.h * (1 - sp)) : ctx.createLinearGradient(0, P.y, 0, P.y + P.h * sp);
    g.addColorStop(0, `rgba(0,0,0,${a})`); g.addColorStop(0.55, `rgba(0,0,0,${a * 0.72})`); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.fillRect(x0, y0, W, H);
  };
  // spot: 사진의 한 곳만 밝게, 나머지는 어둡게 (x, y 가운데 · it.rx/ry · it.a 0.6). 카메라와 함께 움직임
  D.spot = (ctx, it, k) => {
    const a = (it.a == null ? 0.6 : it.a) * M.ease.inOutSine(Math.min(1, k)), rx = it.rx || 260, ry = it.ry || rx;
    ctx.save(); ctx.scale(1, ry / rx);
    const g = ctx.createRadialGradient(0, 0, rx * 0.72, 0, 0, rx * 1.4);
    g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`);
    ctx.fillStyle = g; ctx.fillRect(-5000, -5000 * rx / ry, 10000, 10000 * rx / ry);
    ctx.restore();
  };
  // rule: 가운데에서 양옆으로 자라는 가는 선 (장 표지). it.w · it.width · it.color
  D.rule = (ctx, it, k) => { const w = (it.w || 600) * M.ease.inOutCubic(Math.min(1, k)), lw = it.width || 4; ctx.fillStyle = it.color || C.red; ctx.fillRect(-w / 2, -lw / 2, w, lw); };
  // rect: 빨간 네모가 왼쪽 위부터 시계 방향으로 그려지며 둘러쌈 (신문 제목·사진 속 사람). it.w·it.h · it.color · it.width
  D.rect = (ctx, it, k) => {
    const w = it.w || 400, h = it.h || 120, d = 2 * (w + h) * M.ease.inOutCubic(Math.min(1, k));
    if (d <= 0) return;
    const pts = [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2], [-w / 2, -h / 2]];
    ctx.save(); ctx.strokeStyle = it.color || C.red; ctx.lineWidth = it.width || 7; ctx.lineJoin = 'miter'; ctx.lineCap = 'square';
    ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 10;
    ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
    let left = d;
    for (let i = 1; i < pts.length && left > 0; i++) {
      const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], sl = Math.hypot(x1 - x0, y1 - y0), f = Math.min(1, left / sl);
      ctx.lineTo(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f); left -= sl;
    }
    ctx.stroke(); ctx.restore();
  };

  // ---------------------------------------------------------------- 키네틱 글자: 낱말이 말하는 순간 하나씩 쾅 (화면을 크게 채움)
  // it.words [[글, 시각(cue|초), {hl: 'box'|'red'|'mark'|'circle', color}]] ('\n' = 줄바꿈) · it.size(기본 150) · it.font serif|sans|hand ·
  // it.color · it.stroke(테두리색, 사진 위) · it.maxW · it.lh · it.align · it.shadow(종이 오린 그림자, 기본 켬)
  D.kin = (ctx, it, k, age, info) => {
    const size = it.size || 150, fam = it.font || 'serif', weight = it.weight || 800;
    const font = fam === 'hand' ? X.handF(size) : fam === 'sans' ? X.sansF(weight, size) : X.serifF(weight, size);
    ctx.save(); ctx.font = font;
    const gap = size * (it.gap == null ? 0.26 : it.gap), maxW = it.maxW || X.L.P.w - 260, lh = size * (it.lh || 1.2);
    const rows = [[]]; let lw = 0;
    (it.words || []).forEach((wd, i) => {
      if (wd[0] === '\n') { rows.push([]); lw = 0; return; }
      const w = ctx.measureText(wd[0]).width;
      if (rows[rows.length - 1].length && lw + gap + w > maxW) { rows.push([]); lw = 0; }
      rows[rows.length - 1].push({ s: wd[0], w, a: age - info.at(wd[1]) - (wd[3] || 0), o: wd[2] || {}, i });
      lw += (rows[rows.length - 1].length > 1 ? gap : 0) + w;
    });
    ctx.restore();
    const fitK = Math.min(1, maxW / Math.max(1, ...rows.map((r) => r.reduce((a, q) => a + q.w, 0) + gap * (r.length - 1))));
    // 종이 띠: 책상·코르크 위(어두운 바탕)에선 글자 뒤에 크림색 오린 종이 띠를 깔아 또렷하게 (it.plate 로 켜고 끔)
    const plate = it.plate != null ? it.plate : (info.bg === 'desk' || info.bg === 'cork');
    ctx.save(); if (fitK < 1) ctx.scale(fitK, fitK);
    rows.forEach((r, ri) => {
      const rw = r.reduce((a, q) => a + q.w, 0) + gap * (r.length - 1);
      let x = it.align === 'left' ? 0 : -rw / 2;
      const y = (ri - (rows.length - 1) / 2) * lh + size * 0.34;
      const pa = r.length ? r[0].a : -1;
      if (plate && pa > 0) {
        const pk = eo(seg(pa, 0, 0.2)), rr = M.rng(ri * 13 + 5), pw = (rw + size * 0.6) * pk, ph = size * 1.18;
        ctx.save(); ctx.translate(x - size * 0.3, y - size * 0.34); ctx.rotate((rr() - 0.5) * 0.03);
        X.shadowed(ctx, () => {
          ctx.beginPath(); ctx.moveTo(0, -ph / 2);
          for (let xx = 0; xx <= pw; xx += 22) ctx.lineTo(xx, -ph / 2 + (rr() - 0.5) * 7);
          for (let xx = pw; xx >= 0; xx -= 22) ctx.lineTo(xx, ph / 2 + (rr() - 0.5) * 7);
          ctx.closePath(); ctx.fillStyle = it.plateColor || '#f4eddc'; ctx.fill();
        }, { blur: 14, lift: 6 });
        ctx.restore();
      }
      r.forEach((q) => {
        const kk = seg(q.a, 0, 0.24);
        if (kk > 0) {
          const e = eb(kk), sc = 1.7 - 0.7 * e, rot = (M.rng(q.i * 7 + 3)() - 0.5) * 0.06;
          ctx.save(); ctx.translate(x + q.w / 2, y - size * 0.34); ctx.rotate(rot * (1 - e * 0.5)); ctx.scale(sc, sc); ctx.globalAlpha *= Math.min(1, kk * 3);
          if (kk >= 1) X.boil(ctx, q.i + 5, 0.5);
          const hl = q.o.hl, col = q.o.color || (hl === 'red' ? C.red : it.color || (info.dark ? C.chalk : C.ink));
          if (hl === 'box') {
            X.shadowed(ctx, () => { ctx.fillStyle = q.o.box || (X.ST.name === 'cine' ? X.STYLES.cine.box : C.pink); ctx.fillRect(-q.w / 2 - size * 0.14, -size * 0.62, q.w + size * 0.28, size * 1.14); }, { blur: 12, lift: 6 });
          }
          if (hl === 'mark') X.marker(ctx, -q.w / 2, size * 0.22, q.w, seg(q.a, 0.15, 0.45), { width: size * 0.42, alpha: 0.75 });
          const draw = () => X.text(ctx, q.s, 0, size * 0.34, { font: fam, size, weight, color: hl === 'box' ? '#ffffff' : col, stroke: hl === 'box' ? null : it.stroke });
          if (it.shadow === false || hl === 'box') draw();
          else if (X.ST.name === 'cine') X.shadowed(ctx, draw, { blur: 26, lift: 3, shadow: 'rgba(0,0,0,0.85)' });
          else X.shadowed(ctx, draw, { blur: 10, lift: 5, shadow: 'rgba(40,30,15,0.22)' });
          if (hl === 'circle') X.circle(ctx, 0, 0, q.w / 2 + size * 0.3, size * 0.7, seg(q.a, 0.25, 0.7), { color: C.red, width: 9, seed: q.i + 2 });
          ctx.restore();
        }
        x += q.w + gap;
      });
    });
    ctx.restore();
  };

  // 연표 띠: 종이 띠가 왼→오로 펼쳐지고(k), 사건 점·글이 그 시각에 톡, 빨간 '지금' 화살표가 가장 최근 사건으로 미끄러짐
  // it.range [시작 연도, 끝 연도] · it.w(기본 1600) · it.ev [[연도, 글, 시각(cue|초), 위(1)/아래(-1), 연도 대신 보일 글]] · it.step 눈금 간격(년, 기본 10) · it.size 글 크기
  D.timeline = (ctx, it, k, age, info) => {
    const w = it.w || 1600, [ya, yb] = it.range || [1850, 2030], px = (yr) => -w / 2 + (yr - ya) / (yb - ya) * w, e = eo(k);
    X.shadowed(ctx, () => { ctx.fillStyle = it.fill || '#f4eddc'; ctx.fillRect(-w / 2 - 30, -26, (w + 60) * e, 52); }, { blur: 12, lift: 5 });
    ctx.save(); X.ink(ctx, { width: 3 }); ctx.beginPath(); ctx.rect(-w / 2 - 30, -26, (w + 60) * e, 52); ctx.stroke(); ctx.restore();
    const st = it.step || 10;
    ctx.save(); X.ink(ctx, { width: 3, color: 'rgba(35,54,94,0.55)' });
    for (let yr = Math.ceil(ya / st) * st; yr <= yb; yr += st) {
      const x = px(yr); if (x > -w / 2 - 30 + (w + 60) * e) break;
      ctx.beginPath(); ctx.moveTo(x, -26); ctx.lineTo(x, yr % (st * 5) === 0 ? 6 : -10); ctx.stroke();
      if (yr % (st * 5) === 0) X.text(ctx, String(yr), x, 18, { font: 'hand', size: 30, color: C.gray });
    }
    ctx.restore();
    let now = null;
    (it.ev || []).forEach((ev, j) => {
      const [yr, label, tm, side, yl] = ev, a = age - info.at(tm), kk = seg(a, 0, 0.25);   // yl: 연도 대신 보일 글 (2022.4 등)
      if (kk <= 0) return;
      now = yr;
      const x = px(yr), sd = side || (j % 2 ? 1 : -1), ly = sd * (it.gap || 120);
      ctx.save(); X.ink(ctx, { width: 3, color: C.red }); ctx.beginPath(); ctx.moveTo(x, sd * 26); ctx.lineTo(x, ly - sd * 40 * 0.6); ctx.stroke(); ctx.restore();
      ctx.save(); X.ink(ctx, { width: 4, color: '#fbf8f1' }); ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(x, 0, 13 * eb(kk), 0, Math.PI * 2); ctx.fill(); ctx.stroke(); ctx.restore();
      X.slap(ctx, x, ly, kk, () => {                                    // 아래쪽(sd>0): 연도 → 글 / 위쪽: 글 → 연도 (띠에서 멀어지는 쪽으로 쌓임)
        const S = (it.size || 44) * 1.15, rows = String(label || '').split('\n'), y0 = sd > 0 ? 34 : -6;
        X.text(ctx, yl != null ? String(yl) : String(yr), 0, y0, { font: 'serif', size: (it.size || 44) * 1.05, color: C.red, stroke: 'rgba(251,248,241,0.9)' });
        rows.forEach((ln, q) => X.text(ctx, ln, 0, sd > 0 ? y0 + (q + 1) * S : y0 - (rows.length - q) * S,
          { font: 'hand', size: it.size || 44, color: C.ink, stroke: 'rgba(251,248,241,0.9)', maxW: it.lw || 360 }));
      }, { seed: 90 + j, from: 1.5, amp: 0.4 });
    });
    if (now != null && it.pointer !== false) {
      const x = px(now);
      ctx.save(); ctx.translate(x, -46 + Math.sin(info.t * 4) * 4); X.ink(ctx, { width: 3 }); ctx.fillStyle = C.red;
      ctx.beginPath(); ctx.moveTo(-16, -20); ctx.lineTo(16, -20); ctx.lineTo(0, 4); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
    }
  };

  // 반짝: 별 모양이 it.r 반경 안 여기저기서 번갈아 반짝 (다이아몬드·금·돈). it.n · it.size · it.color · it.period
  const star = (ctx, x, y, s, a, col) => {
    if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = col;
    ctx.shadowColor = col; ctx.shadowBlur = 18;
    ctx.beginPath(); ctx.moveTo(0, -26); ctx.quadraticCurveTo(2.5, -2.5, 26, 0); ctx.quadraticCurveTo(2.5, 2.5, 0, 26); ctx.quadraticCurveTo(-2.5, 2.5, -26, 0); ctx.quadraticCurveTo(-2.5, -2.5, 0, -26); ctx.fill();
    ctx.globalAlpha *= 0.6; ctx.rotate(Math.PI / 4); ctx.scale(0.5, 0.5);
    ctx.beginPath(); ctx.moveTo(0, -26); ctx.quadraticCurveTo(2.5, -2.5, 26, 0); ctx.quadraticCurveTo(2.5, 2.5, 0, 26); ctx.quadraticCurveTo(-2.5, 2.5, -26, 0); ctx.quadraticCurveTo(-2.5, -2.5, 0, -26); ctx.fill();
    ctx.restore();
  };
  D.gleam = (ctx, it, k, age) => {
    const n = it.n || 6, R = it.r || 140, r = M.rng(it.seed || 9), col = it.color || '#ffffff', per = it.period || 1.6;
    for (let i = 0; i < n; i++) {
      const a = r() * Math.PI * 2, d = R * Math.sqrt(r()), ph = r() * per, sz = (it.size || 1) * (0.5 + 0.7 * r());
      const q = (age + ph) % per / per, tw = Math.max(0, Math.sin(Math.PI * Math.min(1, q * 2.4)));
      if (age < ph * 0.3) continue;
      star(ctx, Math.cos(a) * d, Math.sin(a) * d * (it.squash || 0.75), sz * (0.6 + 0.4 * tw), tw, col);
    }
  };
  // 빛 쓸기: w×h 안을 비스듬한 빛 띠가 한 번 지나감 (공개 순간 반짝). 겹칠 조각 바로 뒤에 둘 것
  D.sweep = (ctx, it, k) => {
    if (k <= 0 || k >= 1) return;
    const w = it.w || 400, h = it.h || 300, e = M.ease.inOutSine(k), bw = it.band || Math.max(90, w * 0.18);
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    ctx.globalCompositeOperation = 'screen';
    const x = -w / 2 - bw * 2 + (w + bw * 4) * e;
    ctx.transform(1, 0, -0.45, 1, 0, 0);
    const g = ctx.createLinearGradient(x - bw, 0, x + bw, 0);
    g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.5, `rgba(255,252,235,${it.a || 0.7})`); g.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = g; ctx.fillRect(x - bw, -h, bw * 2, h * 2);
    ctx.restore();
  };

  // ---------------------------------------------------------------- 데이터 선 그래프
  // it.box [왼, 위, 오른, 아래] (패널 좌표) · it.data [[x(연도), y]…] · it.xr/yr 범위 · it.log · t→t2 동안 연필이 그림
  // it.ref {y, label, t, color} 기준선(원금선) · it.marks [{x, label, t, color, dy, dx, size}] 점 · it.under 기준선 아래 물속 칠
  // it.tip {pre, suf, dec, fmt} 연필 끝 값 · it.xt [[x, 글]] · it.yt [[y, 글]] · it.fill 선 아래 옅은 칠
  // it.drawFrom / drawTo (x) — 이 구간만 t→t2 동안 그림 (앞은 이미 그려져 있음) → 한 그래프를 여러 비트에 나눠 이어 그림
  D.chart = (ctx, it, k, age, info) => {
    const [x0, y0, x1, y1] = it.box || [140, 560, 980, 1250];
    const [xa, xb] = it.xr || [it.data[0][0], it.data[it.data.length - 1][0]];
    const f = it.log ? Math.log10 : (v) => v, [ya, yb] = it.yr;
    const px = (x) => x0 + (x - xa) / (xb - xa) * (x1 - x0), py = (y) => y1 - (f(y) - f(ya)) / (f(yb) - f(ya)) * (y1 - y0);
    const dark = info.dark, inkc = it.axis || (dark ? C.chalk : C.ink), soft = dark ? 'rgba(241,238,228,0.14)' : 'rgba(35,54,94,0.10)';
    const e = it.ease === 'linear' ? k : M.ease.inOutSine(k);
    const x00 = it.data[0][0], xs = it.drawFrom != null ? it.drawFrom : x00;          // drawFrom: 여기까지는 처음부터 그려져 있음 (앞 비트 그래프를 이어 그릴 때)
    const xEnd = it.drawTo != null ? it.drawTo : it.data[it.data.length - 1][0], xc = xs + (xEnd - xs) * e;
    const valAt = (x) => {
      const d = it.data; if (x <= d[0][0]) return d[0][1];
      for (let i = 1; i < d.length; i++) if (d[i][0] >= x) { const u = (x - d[i - 1][0]) / (d[i][0] - d[i - 1][0] || 1); return d[i - 1][1] + (d[i][1] - d[i - 1][1]) * u; }
      return d[d.length - 1][1];
    };
    // 눈금·축
    ctx.save(); ctx.strokeStyle = soft; ctx.lineWidth = 2;
    (it.yt || []).forEach(([yv]) => { ctx.beginPath(); ctx.moveTo(x0, py(yv)); ctx.lineTo(x1, py(yv)); ctx.stroke(); });
    ctx.restore();
    ctx.save(); X.ink(ctx, { color: inkc, width: 4 }); ctx.beginPath(); ctx.moveTo(x0, y0 - 20); ctx.lineTo(x0, y1); ctx.lineTo(x1 + 20, y1); ctx.stroke(); ctx.restore();
    (it.xt || []).forEach(([xv, s]) => { X.text(ctx, s, px(xv), y1 + 46, { font: 'hand', size: it.ts || 36, color: dark ? C.chalk : C.gray }); ctx.save(); X.ink(ctx, { color: inkc, width: 3 }); ctx.beginPath(); ctx.moveTo(px(xv), y1); ctx.lineTo(px(xv), y1 + 10); ctx.stroke(); ctx.restore(); });
    (it.yt || []).forEach(([yv, s]) => X.text(ctx, s, x0 - 14, py(yv) + 12, { font: 'hand', size: it.ts || 34, color: dark ? C.chalk : C.gray, align: 'right' }));
    if (it.label) X.text(ctx, it.label, x0 + 16, y0 - 30, { font: 'hand', size: 38, color: dark ? C.chalk : C.gray, align: 'left' });
    // 기준선 (원금선) — 왼→오로 그어짐
    const ref = it.ref, ra = ref ? (ref.t != null ? age - info.at(ref.t) : age) : -1;
    if (ref && ra >= 0) {
      const ry = py(ref.y), rk = eo(seg(ra, 0, 0.5)), col = ref.color || C.red;
      ctx.save(); ctx.setLineDash([16, 10]); X.ink(ctx, { color: col, width: 4 }); ctx.beginPath(); ctx.moveTo(x0, ry); ctx.lineTo(x0 + (x1 - x0) * rk, ry); ctx.stroke(); ctx.restore();
      if (ref.label) X.text(ctx, ref.label, ref.lx != null ? ref.lx : x1 - 6, ry - 16, { font: 'hand', size: ref.size || 40, color: col, align: ref.lx != null ? 'center' : 'right', alpha: seg(ra, 0.3, 0.6), stroke: dark ? null : 'rgba(251,248,241,0.9)' });
    }
    // 선 + 아래 칠
    const pts = [];
    for (const [x, y] of it.data) { if (x > xc) break; pts.push([px(x), py(y)]); }
    if (xc > x00) pts.push([px(xc), py(valAt(xc))]);
    if (pts.length > 1) {
      if (it.fill) {
        ctx.save(); ctx.beginPath(); ctx.moveTo(pts[0][0], y1); pts.forEach(([x, y]) => ctx.lineTo(x, y)); ctx.lineTo(pts[pts.length - 1][0], y1); ctx.closePath();
        ctx.fillStyle = it.fill; ctx.fill(); ctx.restore();
      }
      if (it.under && ref && ra >= 0) {                              // 기준선 아래로 내려간 구간 = 물속 (빨간 빗금, 기준선이 그어진 뒤)
        const ry = py(ref.y);
        ctx.save(); ctx.globalAlpha *= seg(ra, 0.3, 0.8); ctx.beginPath(); ctx.rect(x0, ry, x1 - x0, y1 - ry); ctx.clip();
        ctx.beginPath(); ctx.moveTo(pts[0][0], ry); pts.forEach(([x, y]) => ctx.lineTo(x, y)); ctx.lineTo(pts[pts.length - 1][0], ry); ctx.closePath();
        ctx.fillStyle = it.underColor || 'rgba(224,56,60,0.16)'; ctx.fill();
        ctx.clip(); ctx.strokeStyle = 'rgba(224,56,60,0.25)'; ctx.lineWidth = 3;
        for (let xx = x0 - (y1 - y0); xx < x1; xx += 22) { ctx.beginPath(); ctx.moveTo(xx, y1); ctx.lineTo(xx + (y1 - y0), y0); ctx.stroke(); }
        ctx.restore();
      }
      ctx.save(); X.ink(ctx, { color: it.color || (dark ? '#ffd84a' : C.ink), width: it.width || 7 });
      ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); ctx.restore();
      const [tx, ty] = pts[pts.length - 1];
      if (k > 0 && k < 1 && X.ST.name === 'cine') {                // 실사 다큐: 연필 대신 빛나는 점
        ctx.save(); const gl = ctx.createRadialGradient(tx, ty, 0, tx, ty, 34); gl.addColorStop(0, 'rgba(255,230,140,0.9)'); gl.addColorStop(1, 'rgba(255,200,80,0)');
        ctx.fillStyle = gl; ctx.beginPath(); ctx.arc(tx, ty, 34, 0, Math.PI * 2); ctx.fill(); ctx.fillStyle = '#fff6d8'; ctx.beginPath(); ctx.arc(tx, ty, 7, 0, Math.PI * 2); ctx.fill(); ctx.restore();
      } else if (k > 0 && k < 1 && it.pencil !== false) {           // 연필
        ctx.save(); ctx.translate(tx, ty); ctx.rotate(-0.9); X.ink(ctx, { width: 3 });
        ctx.fillStyle = '#f2c94c'; ctx.fillRect(10, -9, 120, 18); ctx.strokeRect(10, -9, 120, 18);
        ctx.fillStyle = '#e8c9a0'; ctx.beginPath(); ctx.moveTo(10, -9); ctx.lineTo(-14, 0); ctx.lineTo(10, 9); ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.fillStyle = C.ink; ctx.beginPath(); ctx.moveTo(-6, -3); ctx.lineTo(-14, 0); ctx.lineTo(-6, 3); ctx.fill();
        ctx.fillStyle = C.pink; ctx.fillRect(130, -9, 18, 18); ctx.restore();
      }
      if (it.tip && k > 0 && (k < 1 || it.tip.keep)) {              // 연필 끝 값 (촤라락)
        const s = fmt(valAt(xc), it.tip), lx = Math.min(x1 - 60, Math.max(x0 + 80, tx + (it.tip.dx || 0))), ly = Math.max(y0 + 10, ty - 34 + (it.tip.dy || 0));
        X.text(ctx, s, lx, ly, { font: 'serif', size: it.tip.size || 48, color: it.tip.color || (dark ? C.chalk : C.ink), stroke: dark ? null : 'rgba(251,248,241,0.92)' });
      }
    }
    // 점 표시 (그 해에 연필이 닿거나 cue 가 오면 톡)
    (it.marks || []).forEach((m, j) => {
      const ma = m.t != null ? age - info.at(m.t) : (xc >= m.x ? age - (it.t2 ? 0 : 0) : -1);
      const reached = m.t != null ? ma >= 0 : xc >= m.x - 1e-9;
      if (!reached) return;
      const a2 = m.t != null ? ma : 0.4 + (xc - m.x) * 0;
      const mx = px(m.x), my = py(m.y != null ? m.y : valAt(m.x)), col = m.color || C.red, kk = m.t != null ? seg(a2, 0, 0.25) : 1;
      ctx.save(); ctx.fillStyle = col; X.ink(ctx, { color: '#fbf8f1', width: 4 });
      ctx.beginPath(); ctx.arc(mx, my, 11 * eb(Math.min(1, kk)), 0, Math.PI * 2); ctx.fill(); ctx.stroke(); ctx.restore();
      if (m.label) {
        const lx = mx + (m.dx || 0), ly = my + (m.dy != null ? m.dy : -50);
        if (m.lead !== false && Math.abs(ly - my) > 40) { ctx.save(); X.ink(ctx, { color: col, width: 3 }); ctx.beginPath(); ctx.moveTo(mx, my + Math.sign(ly - my) * 14); ctx.lineTo(lx, ly + (ly < my ? 12 : -46)); ctx.stroke(); ctx.restore(); }
        X.slap(ctx, lx, ly, m.t != null ? seg(a2, 0.05, 0.3) : 1, () => String(m.label).split('\n').forEach((ln, q) => X.text(ctx, ln, 0, q * (m.size || 40) * 1.1, { font: m.font || 'hand', size: m.size || 40, color: col, stroke: dark ? null : 'rgba(251,248,241,0.92)' })), { seed: 50 + j, from: 1.5, amp: 0.4 });
      }
    });
  };

  // ---------------------------------------------------------------- 세계 지도 (Natural Earth, 메르카토르)
  // it.proj {lon0, lat0, kx} · it.hi [{iso, color, t}] 칠할 나라 · it.labels [{s, lon, lat, size, color, t, font}] · it.pins [{lon, lat, t, label}] ·
  // it.routes [{pts: [[lon, lat]…], t, dur, color, icon}] · 지도 굵기는 카메라 확대와 상관없이 일정 (X.S.z)
  const projOf = (p) => {
    const m = (d) => Math.log(Math.tan(Math.PI / 4 + d * Math.PI / 360)), R = p.kx * 180 / Math.PI;
    return (lon, lat) => [X.L.cx + (lon - p.lon0) * p.kx, X.L.cy - (m(lat) - m(p.lat0)) * R];        // 패널 가운데 = (lon0, lat0)
  };
  D.map = (ctx, it, k, age, info) => {
    const P = projOf(it.proj), z = X.S.z || 1, G = X.geo, dark = info.dark, cine = X.ST.name === 'cine';   // cine: 밤바다 같은 어두운 지도
    const landC = it.land || (cine ? '#2b2f37' : '#ece0c3'), lineC = it.line || (cine ? 'rgba(205,215,232,0.5)' : 'rgba(35,54,94,0.7)');
    ctx.save(); ctx.globalAlpha *= seg(k, 0, 1);
    const PP = X.L.P;
    ctx.fillStyle = it.sea || (cine ? '#0b1017' : 'rgba(110,140,170,0.16)'); ctx.fillRect(PP.x - PP.w * 0.4, PP.y - PP.h * 0.45, PP.w * 1.8, PP.h * 1.9);
    if (it.grid !== false) {
      ctx.save(); X.ink(ctx, { color: cine ? 'rgba(190,205,228,0.08)' : 'rgba(35,54,94,0.09)', width: 1.5 / z });
      for (let lon = -180; lon <= 180; lon += 10) { const a = P(lon, -70), c = P(lon, 80); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(c[0], c[1]); ctx.stroke(); }
      for (let lat = -60; lat <= 80; lat += 10) { const a = P(-180, lat), c = P(180, lat); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(c[0], c[1]); ctx.stroke(); }
      ctx.restore();
    }
    if (G && G.c) {
      const hi = {};
      (it.hi || []).forEach((h) => { const ha = h.t != null ? age - info.at(h.t) : age; if (ha >= 0) hi[h.iso] = [h.color || C.pink, seg(ha, 0, 0.5)]; });
      ctx.lineJoin = 'round';
      G.c.forEach((cn) => {
        const hh = hi[cn.iso];
        ctx.fillStyle = hh ? hh[0] : landC; ctx.globalAlpha = hh ? 0.25 + 0.7 * hh[1] : 1;
        ctx.strokeStyle = lineC; ctx.lineWidth = (hh ? 2.2 + 2 * hh[1] : 1.8) / z;
        ctx.beginPath();
        cn.r.forEach((ring) => ring.forEach(([lo, la], i) => { const [x, y] = P(lo, la); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }));
        if (hh) { ctx.save(); ctx.globalAlpha = 1; ctx.fillStyle = landC; ctx.fill('evenodd'); ctx.restore(); }
        ctx.fill('evenodd'); ctx.globalAlpha = 1; ctx.stroke();
      });
    }
    ctx.restore();
    (it.routes || []).forEach((rt) => {
      const ra = rt.t != null ? age - info.at(rt.t) : age; if (ra < 0) return;
      const kk = seg(ra, 0, rt.dur || 2), ll = rt.pts.map(([lo, la]) => P(lo, la));
      const lens = ll.slice(1).map((q, i) => Math.hypot(q[0] - ll[i][0], q[1] - ll[i][1])), tot = lens.reduce((a, b) => a + b, 0);
      let left = tot * eo(kk), hx = ll[0][0], hy = ll[0][1];
      ctx.save(); ctx.setLineDash([12 / z, 10 / z]); X.ink(ctx, { color: rt.color || (cine ? C.red : C.pink), width: (cine ? 5 : 4) / z }); ctx.beginPath(); ctx.moveTo(hx, hy);
      for (let i = 1; i < ll.length && left > 0; i++) { const f = Math.min(1, left / lens[i - 1]); hx = M.lerp(ll[i - 1][0], ll[i][0], f); hy = M.lerp(ll[i - 1][1], ll[i][1], f); ctx.lineTo(hx, hy); left -= lens[i - 1]; }
      ctx.stroke(); ctx.restore();
      if (rt.icon && X.I[rt.icon]) X.I[rt.icon](ctx, hx, hy - 12 / z, (rt.is || 0.2) / z, {});
    });
    (it.pins || []).forEach((pn, j) => {
      const pa = pn.t != null ? age - info.at(pn.t) : age; if (pa < 0) return;
      const [x, y] = P(pn.lon, pn.lat);
      ctx.save(); ctx.translate(x, y); ctx.scale(1 / z, 1 / z);
      X.pushpin(ctx, 0, 0, seg(pa, 0, 0.3), pn.color || C.red);
      if (pn.label) X.slap(ctx, pn.dx || 0, pn.dy || -46, seg(pa, 0.1, 0.35), () => X.text(ctx, pn.label, 0, 0, { font: pn.font || (cine ? 'sans' : 'hand'), size: pn.size || 44, color: pn.lc || (cine ? '#ffffff' : C.ink), stroke: cine ? 'rgba(0,0,0,0.75)' : 'rgba(246,241,230,0.9)', weight: cine ? 700 : undefined }), { seed: 60 + j, from: 1.4, boil: !cine });
      ctx.restore();
    });
    (it.labels || []).forEach((lb) => {
      const la = lb.t != null ? age - info.at(lb.t) : age; if (la < 0) return;
      const [x, y] = P(lb.lon, lb.lat);
      X.text(ctx, lb.s, x, y, { font: lb.font || 'serif', size: (lb.size || 44) / z, color: lb.color || (cine ? '#e9ecf1' : C.ink), alpha: seg(la, 0, 0.3), rot: lb.rot, stroke: cine ? 'rgba(0,0,0,0.7)' : 'rgba(246,241,230,0.85)' });
    });
  };

  // ---------------------------------------------------------------- 한 조각 그리기 (등장·사라짐·깊이)
  const MJ_SKIP = new Set(['sticker', 'stamp', 'gleam', 'sweep', 'dust', 'sparkle']);   // 미주일기 문법: 스티커·도장·반짝임 없음
  // 어두운 판(noir): 판 위에 바로 그리는 글·선은 미색으로 바꾸고, 제 바탕이 밝은 물건(인화 사진·카드·휴대폰 등)은 낮 잉크 그대로
  const NOIR_LIGHT = new Set(['photo', 'card', 'note', 'tag', 'lower', 'newsclip', 'still', 'oa_phone', 'oa_s_tower', 'speech', 'bubble']);
  function drawItem(ctx, it, bj, t, n) {
    if (X.L.mint) return (X.RAWC && (X.RAWC.has(it.type) || it.raw)) ? drawItem0(ctx, it, bj, t, n) : X.mintCtx(ctx, () => drawItem0(ctx, it, bj, t, n));   // 지폐 판: 모든 조각의 색을 잉크 3색으로 (판화 사진·'장면 종류' 물건은 제 색)
    if (!X.L.noir || /^nx[a-z0-9]*_/.test(String(it.type))) return drawItem0(ctx, it, bj, t, n);   // nx_·nxg1_… 조각은 제 빛·색을 그대로
    if (!NOIR_LIGHT.has(it.type)) { const it2 = X.noirItem(it); return X.noirCtx(ctx, () => drawItem0(ctx, it2, bj, t, n)); }
    X.dayInk(true);
    try { return drawItem0(ctx, it, bj, t, n); } finally { X.dayInk(false); }
  }
  const REC_MEDIA = { nx_cine: 1, nxh1_doc: 1, photo: 1, still: 1, footage: 1, bf_tank: 1 };
  function drawItem0(ctx, it, bj, t, n) {
    if (X.L.mijoo && MJ_SKIP.has(it.type)) return;
    const T0 = bj.t0 + when(bj, it.t) + (it.dt || 0) - (it.cont === true ? 30 : 0);   // cont = 앞 비트에서 이어지는 같은 그림: 나타나는 효과 없이 (age·cue 시각은 함께 밀려 그대로)
    const self = SELF[it.type] != null && !it.in;
    const kind = self ? 'self' : (it.in || 'slap');
    let dur = it.t2 != null ? Math.max(0.1, bj.t0 + when(bj, it.t2) + (it.dt2 || 0) - T0) : it.dur;
    if (dur == null) dur = self ? SELF[it.type] : kind === 'type' ? Array.from(String(it.s)).length / (it.cps || 14) : DUR[kind] || 0.3;
    const lead = kind === 'place' ? dur * 0.5 : 0;
    const age = t - T0;
    if (age < -lead && kind !== 'big') return;
    let ok = 0, oa = 0;
    if (it.out != null) {
      const CUT = it.cut === true || it.xcut === true;      // 엔진 표시만 (조각마다 'cut' 을 자기 cue 이름으로도 씀 — 2026-11-12 오픈AI 16:29 한 프레임에 사라짐)
      const T1 = it.out === 'end' ? bj.t1 - (CUT ? 0.0 : 0.32) : bj.t0 + when(bj, it.out) + (it.odt || 0);   // cut = 다음 비트가 같은 그림을 이어 그림: 끝까지 두었다가 바로 넘김
      oa = t - T1; ok = seg(oa, 0, CUT ? 0.001 : (it.odur || 0.3));
      if (ok >= 1) return;
    }
    const x = it.x || 0, y = it.y || 0, rot = it.rot || 0, s = typeof it.s === 'number' ? it.s : (it.sc || 1);   // it.s: 숫자면 크기, 글자면 내용(text·card·stamp…)
    // 글자 기본색: 칠판(vis.dark)이면 분필색, 아니면 잉크색 (책상·코르크 위 글자는 보통 카드 위라 잉크색이 맞음)
    const dark = bj.vis.dark != null ? !!bj.vis.dark : X.ST.name === 'cine' && bj.vis.bg !== 'desk' && bj.vis.bg !== 'cork';   // 실사 다큐는 어두운 무대
    const info = { age, t, dark, bg: bj.vis.bg, kind, dur, at: (name) => bj.t0 + when(bj, name) - T0 };
    const body = (kd) => {
      ctx.save(); if (s !== 1) ctx.scale(s, s);
      const r0 = M.RECA ? M.RECA.length : 0;                         // 검사기: 이 부품이 남긴 겹침 상자에 부품 번호(_i)를 붙임
      if ((M.RECA || X.L.mint) && ctx.globalAlpha > 0.3 && REC_MEDIA[it.type]) {     // 겹침 검사·지폐 판 글자 띠: 사진·영상·서류 상자
        let w = it.w || 0, h = it.h || 0;
        if (it.type === 'nxh1_doc') { const im = X.imgs && X.imgs[it.img]; h = im && im.width ? w * im.height / im.width : w * 0.4; }
        const m = ctx.getTransform(), q = [[-w / 2, -h / 2], [w / 2, h / 2]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
        if (w && h && M.RECA) M.RECA.push({ k: 'm', t: it.type, b: [q[0][0], q[0][1], q[1][0], q[1][1]].map(Math.round) });
        if (w && h && X.L.mint && it.type !== 'bf_tank') X.MR.push([q[0][0], q[0][1], q[1][0], q[1][1]]);
      }
      const fn = D[it.type];
      if (!fn) {                                                     // 없는 부품 종류: 예전엔 아무것도 안 그리고 넘어감 → 화면이 빈 채 완성본까지 감 (2026-12-19 검사기)
        if (!X.MISS.has(it.type)) { X.MISS.add(it.type); console.error('없는 부품 종류: ' + it.type); }
      } else if (M.DRAWN) {                                          // 검사기: 지금 그리는 부품 (글자 기록에 부품 번호를 붙임)
        const pc = M.CUR; M.CUR = { id: it._i, type: it.type };
        M.DRAWN.push({ id: it._i, ty: it.type, a: Math.round(ctx.globalAlpha * 100) / 100 });
        try { fn(ctx, it, kd, age, info); } finally { M.CUR = pc; }
      } else fn(ctx, it, kd, age, info);
      if (M.RECA && it._i != null) for (let j = r0; j < M.RECA.length; j++) if (M.RECA[j].id == null) M.RECA[j].id = it._i;
      ctx.restore();
    };
    ctx.save();
    if (it.alpha != null) ctx.globalAlpha *= it.alpha;
    if (ok > 0) {                                                      // 사라짐
      const oe = M.ease.inCubic(ok);
      if (it.outIn === 'fly' || it.fly) { const [fx, fy] = { left: [-1, 0], right: [1, 0], up: [0, -1], down: [0, 1] }[it.fly || 'left']; const fd = X.L.P.w + 300; ctx.translate(fx * fd * oe, fy * fd * oe); ctx.translate(x, y); ctx.rotate(oe * 0.4 * (fx || 1)); ctx.translate(-x, -y); }
      else if (it.outIn === 'fade') ctx.globalAlpha *= 1 - ok;                  // 겹쳐 바꾸기: 크기 그대로 옅어짐
      else { ctx.globalAlpha *= 1 - ok; ctx.translate(x, y); ctx.scale(1 + (it.outIn === 'poof' ? 0.25 : -0.12) * oe, 1 + (it.outIn === 'poof' ? 0.25 : -0.12) * oe); ctx.translate(-x, -y); }
    }
    const go = () => {
      if (kind === 'self' || kind === 'type') { ctx.translate(x, y); ctx.rotate(rot); body(seg(age, 0, dur)); return; }
      if (kind === 'none') { ctx.translate(x, y); ctx.rotate(rot); body(1); return; }
      if (kind === 'fade') { ctx.globalAlpha *= seg(age, 0, dur); ctx.translate(x, y); ctx.rotate(rot); body(1); return; }
      if (kind === 'pop') { const e = eb(seg(age, 0, dur)); if (e <= 0) return; ctx.translate(x, y); ctx.rotate(rot); ctx.scale(e, e); body(1); return; }
      if (kind === 'drop') { const kk = seg(age, 0, dur); if (kk <= 0) return; ctx.translate(x, y - 760 * (1 - bounce(kk))); ctx.rotate(rot + (1 - kk) * 0.25); body(1); return; }
      if (kind === 'big') {                                            // 0초부터 크게 떠 있다가 dur 에 쾅
        const sc = (it.from || 1.5) - ((it.from || 1.5) - 1) * eb(seg(age, 0.05, dur)); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc); X.boil(ctx, n + 2, 0.6); body(1); return;
      }
      if (kind === 'place') { X.reach(ctx, x, y, seg(age + lead, 0, dur), () => body(1), { from: it.hand || 'bottom', w: (it.w || 300) * s, h: (it.h || 300) * s, rot, seed: n + 3, sleeve: it.sleeve, skin: it.skin }); return; }
      if (kind === 'wipe') { ctx.translate(x, y); ctx.rotate(rot); const w = (it.w || 900) * s, h = (it.h || it.size * 1.6 || 200) * s; X.wipe(ctx, -w / 2, -h * 0.8, w, h * 1.6, seg(age, 0, dur), () => body(1)); return; }
      X.slap(ctx, x, y, seg(age, 0, dur), () => body(1), { rot, from: it.from || (kind === 'slam' ? 2.4 : null), spin: kind === 'slam' ? 0.04 : it.spin, seed: it.seed || n + 1, drop: it.dropIn, amp: it.amp, boil: it.boil });
    };
    const depth = it.depth != null ? it.depth : FIXED[it.type] ? 0 : 1;
    X.CUR = M.REC && ok <= 0 && (kind === 'self' || kind === 'none' || kind === 'type' || age >= dur) ? it : null;   // 화면 검사: 다 들어온 뒤의 글자만
    if (depth !== 1) X.layer(ctx, depth, go); else go();             // depth 0 = 화면에 고정 (카메라가 움직여도)
    X.CUR = null;
    ctx.restore();
    if (kind === 'slam' || it.burst) X.dust(ctx, x, y, age - dur * 0.85, { seed: n + 9, power: it.power || 1 });
    if (ok > 0 && it.outIn === 'poof') X.dust(ctx, x, y, oa, { seed: n + 19, power: 0.8 });
  }

  V.items = (ctx, v, gage, t, b) => {
    const BB = X.S.B || [b], list = [], last = {};
    BB.forEach((bj) => {
      if (bj.gs !== b.gs || bj.t0 > b.t0) return;
      (bj.vis.items || []).forEach((it, n) => {
        list.push([it.z || 0, list.length, it, bj, n]);
        if (it.slot && (!last[it.slot] || last[it.slot].t0 < bj.t0)) last[it.slot] = bj;
      });
    });
    list.sort((a, c) => a[0] - c[0] || a[1] - c[1]).forEach(([, , it, bj, n]) => {
      const lb = it.slot && last[it.slot];
      if (lb && lb !== bj) {                     // 같은 자리(it.slot, 예: 출처 글)에 뒤 비트의 조각이 오면 앞 것은 0.3초에 걸쳐 사라짐
        const a = it.slotCut ? 0 : 1 - seg(t - lb.t0, 0, 0.3);   // slotCut = 다음 비트가 같은 그림을 이어 그림 → 바로 넘김 (겹쳐 두 번 그리지 않음)
        if (a <= 0) return;
        ctx.save(); ctx.globalAlpha *= a; drawItem(ctx, it, bj, t, n); ctx.restore(); return;
      }
      drawItem(ctx, it, bj, t, n);
    });
  };
  X.drawItem = drawItem;
  X.korean = korean;
  X.D = D;                 // 에피소드 파일이 조각 종류를 더할 때: X.D.<키>_<이름> = (ctx, it, k, age, info) => {…}
  X.MISS = new Set();      // 그리려다 못 찾은 부품 종류 (console.error 로 한 번씩 알림 → 검사기가 멈춤)
  window.__kinds = () => Object.keys(D);   // 검사기: 그리기 전에 대본의 부품 종류가 모두 있는지 (qa.missing_kinds)
  X.SELF = SELF;           // 스스로 움직이는(등장 효과 없이 k 를 받는) 종류면 X.SELF.<이름> = 기본 길이(초)
})();
