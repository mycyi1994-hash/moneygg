// scenes/paper_mc.js — 경제 롱폼 6편 '세계 시가총액 1위 변화의 역사' 전용 조각 (2026-12-16). 모두 제 색(X.RAWC).
//   mc_bg     장소(장마다 하나): 'cert' 옛 증서 책상(오픈·끝) · 'harbor' 1600년대 암스테르담 항구(박공 창고·범선·물결) · 'mill' 1900 제철소(굴뚝 연기·쇳물 빛) ·
//             'plant' 1950년대 공장(톱니 지붕 채광창·움직이는 조립 라인) · 'tokyo' 1987 도쿄 객장(밤, 호박색 시세판·네온 줄) ·
//             'floor' 2000 객장(초록 시세 화면 줄·흐르는 시세 띠) · 'now' 2026 보랏빛 남색 + 흰 격자 (과거 색과 다르게)
//   mc_grade  시대 색 (맨 위): '1600' 유화 호박색 · '1900' 세피아·긁힘 · '1950' 바랜 코닥 · '1987' 자홍·청록 비디오 · '2000' 초록 화면 · 'now' 보라 · 'cert'
//   mc_crown  1위 왕관 (이 편을 꿰는 소품): hop [[t, x, y]…] 패널 좌표로 포물선을 그리며 옮겨 앉음 · fall(t) 떨어짐 · glint 반짝
//   mc_plate  회사 이름표 (시대마다 재질: 나무·놋쇠·법랑·네온·LCD·유리) {s, sub, era, w, h, size, dim(t)}
//   mc_relay  이름표 한 줄 + 왕관이 차례로 옮겨 감 ('1위 이어달리기') {names:[{s, icon}], steps:[[t, i]], era}
//   mc_rank   순위판 {rows:[{n, s, v, bar, icon}], hi:[[t, i]], scroll:[[t, off]], show, title}
//   mc_led    숫자판: 숫자·쉼표만 7획 숫자로 돌고(한글 반쪽 없음, 4.7절) 한글 단위는 그대로 {steps:[{t, v, label}], color, h}
//   mc_shatter 한 덩어리 회사가 n 조각으로 쪼개짐 {s, n, go, hi, hiLabel, hiT, rise}
//   mc_ship · mc_grid · mc_line · mc_note · mc_reasons · mc_crowns · mc_icon · mc_cert
//   인물(실루엣으로 구분): mc_carnegie(작은 키·흰 수염) · mc_morgan(큰 몸·대머리·콧수염·큰 코) · mc_wilson(1950년대 양복·안경·벗어진 머리)
'use strict';
(() => {
  const X = M.PAPER, D = X.D;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const at = (info, v) => (v == null ? 0 : typeof v === 'number' ? info.at(0) + v : info.at(v));
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const seg = (v, a, b) => clamp((v - a) / (b - a));
  const eo = (k) => 1 - Math.pow(1 - k, 3);
  const eio = (k) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
  const TAU = Math.PI * 2;
  const OUT = '#1e1812', SANS = '"Pretendard", sans-serif', SERIF = '"Hahmlet", serif', PEN = '"NanumPen", "Gaegu", cursive';
  function recText(ctx, x0, y0, x1, y1, t, str) {
    if (!M.RECA || ctx.globalAlpha <= 0.3) return;
    const m = ctx.getTransform(), q = [[x0, y0], [x1, y1], [x0, y1], [x1, y0]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
    const xs = q.map((p) => p[0]), ys = q.map((p) => p[1]);
    M.RECA.push({ k: 't', t, s: String(str == null ? t : str).slice(0, 24), plate: 1, b: [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)].map(Math.round) });
  }
  // 글자 (겹침 검사 상자 = 실제 화면 좌표)
  function T(ctx, s, x, y, size, col, o = {}) {
    ctx.save(); ctx.font = `${o.weight || 800} ${size}px ${o.font || SANS}`; ctx.textAlign = o.align || 'center'; ctx.textBaseline = 'middle';
    const w = ctx.measureText(s).width, x0 = o.align === 'left' ? x : o.align === 'right' ? x - w : x - w / 2;
    if (o.glow) { ctx.shadowColor = o.glow; ctx.shadowBlur = o.blur || 18; }
    if (o.stroke) { ctx.lineWidth = o.stroke; ctx.strokeStyle = o.strokeC || 'rgba(0,0,0,0.6)'; ctx.lineJoin = 'round'; ctx.strokeText(s, x, y); }
    ctx.fillStyle = col; ctx.fillText(s, x, y);
    ctx.restore();
    if (o.rec !== false) recText(ctx, x0, y - size * 0.6, x0 + w, y + size * 0.6, o.tag || 'mc_text', s);
    return w;
  }
  const box = (ctx, x, y, w, h, r, fill, lw = 0, st = OUT) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = st; ctx.stroke(); } };
  const poly = (ctx, pts, fill, lw = 0, st = OUT) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = st; ctx.stroke(); } };
  const key = (info, arr, age) => {                                   // [[t, …값]] 키프레임 → [k 진행, i 구간]
    const a = arr.map((e) => [at(info, e[0]), ...e.slice(1)]);
    if (age <= a[0][0]) return { p: a[0], q: a[0], k: 1, i: 0, t0: a[0][0] };
    for (let i = 1; i < a.length; i++) if (age < a[i][0]) return { p: a[i - 1], q: a[i], k: (age - a[i - 1][0]) / (a[i][0] - a[i - 1][0]), i, t0: a[i - 1][0] };
    const l = a[a.length - 1]; return { p: l, q: l, k: 1, i: a.length - 1, t0: l[0] };
  };

  // ============================================================ 인물 (실제 한 말만 말풍선 — 윌슨 청문회 발언)
  const P = X.grP || (X.grP = {});
  Object.assign(P, {
    mc_carnegie: { pants: '#2a2622', skin: '#efc6a2', hair: 'side', hairC: '#f2efe8', beard: 'full', beardC: '#f2efe8', coat: '#2c2a30', lapel: '#232127', shirt: '#f4efe4', tie: 'bow', tieC: '#1b1a20', brow: '#d8d4cc', smile: 0.4 },
    mc_morgan: { pants: '#1c1a1e', skin: '#e9b896', hair: 'mc_mus', hairC: '#8a8278', coat: '#18161a', lapel: '#0f0e12', shirt: '#f4efe4', tie: 'cravat', tieC: '#5a1e22', brow: '#4a3c30', nose: 'big', jowls: true, smile: 0.1 },
    mc_wilson: { pants: '#3a4048', skin: '#eec6a4', hair: 'bald', hairC: '#7a7268', coat: '#4a525e', lapel: '#3c434e', shirt: '#f2f2ee', tie: 'tie', tieC: '#7a2a2a', brow: '#6a625a', glasses: true, smile: 0.3 },
  });
  X.grHair = X.grHair || {};
  X.grHair.mc_mus = (ctx, p, front) => {                               // 모건: 벗어진 정수리 + 옆머리 (뒤) · 짙은 콧수염 (앞)
    ctx.save(); ctx.fillStyle = p.hairC; ctx.strokeStyle = OUT; ctx.lineWidth = 5;
    if (!front) { [-1, 1].forEach((s) => { ctx.beginPath(); ctx.ellipse(s * 112, -20, 26, 56, s * 0.2, 0, TAU); ctx.fill(); ctx.stroke(); }); }
    else { ctx.fillStyle = '#2e2620'; ctx.beginPath(); ctx.moveTo(-62, 74); ctx.quadraticCurveTo(-30, 44, 0, 60); ctx.quadraticCurveTo(30, 44, 62, 74); ctx.quadraticCurveTo(30, 66, 0, 72); ctx.quadraticCurveTo(-30, 66, -62, 74); ctx.closePath(); ctx.fill(); ctx.stroke(); }
    ctx.restore();
  };

  // ============================================================ 바탕 (x=960 y=440, 맨 아래)
  const grainy = (ctx, col, a, n, seed) => { const r = M.rng(seed); ctx.globalAlpha = a; ctx.fillStyle = col; for (let i = 0; i < n; i++) ctx.fillRect(-140 + r() * 2200, -120 + r() * 1200, 2, 2); ctx.globalAlpha = 1; };
  const sky = (ctx, stops, y1) => { const g = ctx.createLinearGradient(0, -120, 0, y1); stops.forEach((c, i) => g.addColorStop(i / (stops.length - 1), c)); ctx.fillStyle = g; ctx.fillRect(-140, -120, 2200, y1 + 120); };
  function rosette(ctx, cx, cy, R, n, rot, col, a) {                  // 증서 무늬 (기요셰)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.strokeStyle = col; ctx.globalAlpha *= a; ctx.lineWidth = 1.4;
    for (let j = 0; j < n; j++) { ctx.beginPath(); for (let i = 0; i <= 240; i++) { const th = i / 240 * TAU, r = R * (0.72 + 0.28 * Math.cos(9 * th + j * 0.35)); ctx.lineTo(Math.cos(th) * r, Math.sin(th) * r); } ctx.stroke(); }
    ctx.restore();
  }
  function gable(ctx, x, w, h, col, win) {                            // 계단식 박공 창고 (암스테르담)
    const y = 470, st = 5, sw = w / (st * 2);
    const pts = [[x, y], [x, y - h]];
    for (let i = 0; i < st; i++) { pts.push([x + sw * i, y - h - i * 26]); pts.push([x + sw * (i + 1), y - h - i * 26]); }
    for (let i = st - 1; i >= 0; i--) { pts.push([x + w - sw * (i + 1), y - h - i * 26]); pts.push([x + w - sw * i, y - h - i * 26]); }
    pts.push([x + w, y - h]); pts.push([x + w, y]);
    poly(ctx, pts, col);
    if (win) { ctx.fillStyle = win; for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) ctx.fillRect(x + w * 0.22 + c * w * 0.36, y - h + 30 + r * (h - 60) / 3, w * 0.18, (h - 60) / 3 * 0.55); }
  }
  function shipShape(ctx, s, sail, hull) {                            // 플루트선 옆모습 (원점 = 물 높이 가운데)
    ctx.save(); ctx.scale(s, s);
    poly(ctx, [[-200, -20], [190, -20], [230, -70], [160, 30], [-170, 30], [-230, -80]], hull, 5);
    ctx.fillStyle = 'rgba(0,0,0,0.25)'; ctx.fillRect(-180, -8, 350, 8);
    [[-90, 260], [20, 320], [120, 230]].forEach(([mx, mh]) => {
      ctx.strokeStyle = OUT; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(mx, -20); ctx.lineTo(mx, -20 - mh); ctx.stroke();
      [0.25, 0.6].forEach((u, j) => { const sy = -20 - mh * (0.95 - u * 0.95), sh = mh * 0.3, sw = 120 - j * 26;
        ctx.beginPath(); ctx.moveTo(mx - sw / 2, sy - sh); ctx.quadraticCurveTo(mx, sy - sh * 0.5 + 18, mx + sw / 2, sy - sh); ctx.lineTo(mx + sw / 2 + 6, sy); ctx.quadraticCurveTo(mx, sy + 16, mx - sw / 2 - 6, sy); ctx.closePath();
        ctx.fillStyle = sail; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = OUT; ctx.stroke(); });
      ctx.fillStyle = '#b8402e'; ctx.beginPath(); ctx.moveTo(mx, -20 - mh); ctx.lineTo(mx + 46, -10 - mh); ctx.lineTo(mx, -mh); ctx.fill();
    });
    ctx.restore();
  }

  RAW('mc_bg', (ctx, it, k, age) => {
    const kind = it.kind || 'cert', W = 2200, H = 1200;
    ctx.save(); ctx.translate(-960, -440);
    if (kind === 'cert') {                                            // 옛 증서 책상: 짙은 녹흑 + 천천히 도는 기요셰 무늬 + 증서 테두리
      const g = ctx.createRadialGradient(960, 420, 80, 960, 420, 1250); g.addColorStop(0, '#1d2b26'); g.addColorStop(1, '#070c0b'); ctx.fillStyle = g; ctx.fillRect(-140, -120, W, H);
      rosette(ctx, 960, 430, 520, 14, age * 0.03, '#c9a24a', 0.22); rosette(ctx, 960, 430, 300, 8, -age * 0.05, '#c9a24a', 0.18);
      ctx.strokeStyle = 'rgba(201,162,74,0.35)'; ctx.lineWidth = 3; ctx.strokeRect(90, 40, 1740, 800); ctx.lineWidth = 1.2; ctx.strokeRect(112, 62, 1696, 756);
      grainy(ctx, '#d8c890', 0.06, 1800, 3);
    } else if (kind === 'harbor') {                                   // 1600년대 암스테르담: 새벽 하늘 · 박공 창고 줄 · 물결 · 먼 배 · 부두 통
      sky(ctx, ['#e9c89a', '#f2dcb4', '#d9c6a2'], 470);
      ctx.fillStyle = 'rgba(255,236,200,0.5)'; ctx.beginPath(); ctx.arc(1500, 250, 90, 0, TAU); ctx.fill();
      const cols = ['#6a4a38', '#7a5640', '#5e4232', '#835c42', '#6e5040'];
      for (let i = 0; i < 14; i++) gable(ctx, -100 + i * 160, 150, 150 + (i * 37 % 70), cols[i % 5], 'rgba(255,220,150,0.35)');
      [[260, 0.32, 0], [1250, 0.26, 2]].forEach(([x, s, ph]) => { ctx.save(); ctx.translate(x + Math.sin(age * 0.3 + ph) * 30, 486 + Math.sin(age * 1.2 + ph) * 3); ctx.rotate(Math.sin(age * 0.9 + ph) * 0.02); shipShape(ctx, s, '#efe2c4', '#4a3428'); ctx.restore(); });
      const g = ctx.createLinearGradient(0, 470, 0, 1080); g.addColorStop(0, '#7f8f8a'); g.addColorStop(1, '#3e4c4c'); ctx.fillStyle = g; ctx.fillRect(-140, 470, W, 700);
      ctx.strokeStyle = 'rgba(255,240,210,0.3)'; ctx.lineWidth = 3;
      for (let i = 0; i < 20; i++) { const y = 490 + Math.pow(i / 20, 1.5) * 420, ph = age * (24 + i * 3) + i * 60, amp = 2 + i * 0.5; ctx.beginPath(); for (let x = -140; x < 2060; x += 36) ctx.lineTo(x, y + Math.sin((x + ph) / (50 + i * 5)) * amp); ctx.stroke(); }
      ctx.fillStyle = '#4a3326'; ctx.fillRect(-140, 900, W, 300); ctx.fillStyle = 'rgba(0,0,0,0.3)'; for (let x = -140; x < 2060; x += 90) ctx.fillRect(x, 900, 4, 300);
      grainy(ctx, '#3a2414', 0.12, 2200, 5);
    } else if (kind === 'mill') {                                     // 1900 제철소: 붉은 밤하늘 · 굴뚝 줄 · 흐르는 연기 · 쇳물 빛
      sky(ctx, ['#2a1410', '#5a2818', '#a04a22'], 620);
      const r = M.rng(17);
      for (let i = 0; i < 11; i++) {
        const x = 40 + i * 180 + r() * 40, top = 140 + r() * 180, w = 40 + r() * 22;
        for (let p = 0; p < 9; p++) { const u = ((age * 0.09 + p / 9 + i * 0.13) % 1), px = x + u * 420 + Math.sin(u * 6 + i) * 30, py = top - u * 260, rad = 30 + u * 120;
          ctx.fillStyle = `rgba(60,46,42,${0.42 * (1 - u)})`; ctx.beginPath(); ctx.arc(px, py, rad, 0, TAU); ctx.fill(); }
        ctx.fillStyle = '#1c120e'; ctx.fillRect(x - w / 2, top, w, 640 - top); ctx.fillStyle = '#2a1a14'; ctx.fillRect(x - w / 2 - 8, top, w + 16, 16);
      }
      poly(ctx, [[-140, 640], [100, 520], [300, 520], [320, 600], [700, 600], [720, 470], [1000, 470], [1020, 560], [1400, 560], [1420, 500], [1800, 500], [2060, 600], [2060, 700], [-140, 700]], '#140c0a');
      const fl = 0.75 + 0.25 * Math.sin(age * 7) * Math.sin(age * 3.1);
      const g = ctx.createRadialGradient(960, 700, 40, 960, 700, 900); g.addColorStop(0, `rgba(255,150,50,${0.55 * fl})`); g.addColorStop(1, 'rgba(255,120,40,0)'); ctx.fillStyle = g; ctx.fillRect(-140, 300, W, 900);
      ctx.fillStyle = '#0e0807'; ctx.fillRect(-140, 700, W, 500);
      for (let i = 0; i < 40; i++) { const u = ((age * 0.5 + i / 40) % 1), x = 860 + Math.sin(i * 7.3) * 260 + u * Math.cos(i) * 200, y = 700 - u * 320; ctx.fillStyle = `rgba(255,${180 + (i % 3) * 25},90,${1 - u})`; ctx.fillRect(x, y, 3, 3); }
      grainy(ctx, '#ffb070', 0.05, 1600, 9);
    } else if (kind === 'plant') {                                    // 1950년대 공장: 톱니 지붕 채광창 + 빛줄기 + 기둥 + 움직이는 조립 라인
      ctx.fillStyle = '#d8d2bc'; ctx.fillRect(-140, -120, W, H);
      for (let x = -140; x < 2060; x += 220) { poly(ctx, [[x, 140], [x + 160, -60], [x + 220, 140]], '#bfb79c', 4, '#5a5448'); poly(ctx, [[x + 160, -60], [x + 220, 140], [x + 220, -60]], '#eef2e6'); }
      ctx.fillStyle = '#6a7a72'; ctx.fillRect(-140, 140, W, 16);
      ctx.save(); ctx.globalCompositeOperation = 'screen';
      for (let x = -140; x < 2060; x += 440) { const g = ctx.createLinearGradient(x, 150, x + 240, 760); g.addColorStop(0, 'rgba(255,250,220,0.32)'); g.addColorStop(1, 'rgba(255,250,220,0)'); ctx.fillStyle = g; poly(ctx, [[x + 170, 150], [x + 230, 150], [x + 420, 780], [x + 260, 780]], g); }
      ctx.restore();
      ctx.fillStyle = '#5f6f68'; for (let x = 60; x < 2000; x += 440) ctx.fillRect(x, 150, 34, 620);
      ctx.fillStyle = '#9aa496'; ctx.fillRect(-140, 640, W, 600);
      ctx.fillStyle = '#3a423e'; ctx.fillRect(-140, 720, W, 34); ctx.fillStyle = '#262c2a'; for (let x = -140 + ((age * 60) % 60); x < 2060; x += 60) ctx.fillRect(x, 728, 26, 18);
      for (let i = 0; i < 7; i++) { const x = ((i * 380 + age * 60) % 2660) - 300; ctx.save(); ctx.translate(x, 720);
        poly(ctx, [[-140, 0], [-130, -60], [-70, -64], [-40, -110], [70, -112], [110, -64], [150, -56], [150, 0]], i % 2 ? '#7a8a9a' : '#a8846a', 4, '#2a2420');
        ctx.fillStyle = 'rgba(220,235,240,0.7)'; ctx.fillRect(-30, -100, 44, 32); ctx.fillRect(22, -100, 40, 32); ctx.restore(); }
      grainy(ctx, '#3a3428', 0.1, 2000, 4);
    } else if (kind === 'tokyo') {                                    // 1987 도쿄 객장 (밤): 호박색 시세판 벽 · 네온 줄 · 사람 머리 실루엣
      ctx.fillStyle = '#0a0a18'; ctx.fillRect(-140, -120, W, H);
      const cw = 52, chh = 66, r0 = M.rng(5);
      for (let row = 0; row < 7; row++) for (let c = 0; c < 38; c++) {
        const x = -100 + c * cw, y = -40 + row * (chh + 14), fl = Math.floor(age * 2 + r0() * 50) % 9;
        ctx.fillStyle = '#16120c'; ctx.fillRect(x, y, cw - 6, chh);
        if ((c * 7 + row * 3 + fl) % 5 !== 0) { ctx.fillStyle = row % 3 === 1 ? 'rgba(255,90,70,0.34)' : 'rgba(255,176,60,0.3)'; ctx.font = `700 46px "Courier New", monospace`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
          ctx.fillText(String((c * 13 + row * 7 + Math.floor(age * 1.5 + c)) % 10), x + cw / 2 - 3, y + chh / 2 + 2); }
      }
      [['#ff3fa4', 600], ['#3fe4ff', 616]].forEach(([c, y]) => { ctx.save(); ctx.shadowColor = c; ctx.shadowBlur = 24; ctx.fillStyle = c; ctx.globalAlpha = 0.6 + 0.3 * Math.sin(age * 3 + y); ctx.fillRect(-140, y, W, 6); ctx.restore(); });
      const g = ctx.createLinearGradient(0, 630, 0, 1080); g.addColorStop(0, '#1a1428'); g.addColorStop(1, '#07060c'); ctx.fillStyle = g; ctx.fillRect(-140, 630, W, 600);
      const r = M.rng(8); for (let i = 0; i < 26; i++) { const x = -80 + i * 82 + r() * 30, y = 860 + r() * 40 + Math.sin(age * 4 + i) * 6; ctx.fillStyle = '#05040a'; ctx.beginPath(); ctx.arc(x, y - 70, 36, 0, TAU); ctx.fill(); ctx.fillRect(x - 58, y - 40, 116, 200); }
    } else if (kind === 'floor') {                                    // 2000 객장: 초록 시세 화면 줄(원근) · 위쪽 시세 띠
      ctx.fillStyle = '#06100c'; ctx.fillRect(-140, -120, W, H);
      ctx.fillStyle = '#0c1e16'; ctx.fillRect(-140, 20, W, 64);
      ctx.save(); ctx.beginPath(); ctx.rect(-140, 20, W, 64); ctx.clip(); ctx.font = '700 40px "Courier New", monospace'; ctx.textBaseline = 'middle';
      const tape = '+2.41  ▲ 118.25  ▼ -0.87  ▲ 54.10  +6.02  ▼ 31.44  ▲ 207.9  -1.15  ▲ 88.62  '.repeat(4);
      ctx.fillStyle = '#5cff9c'; ctx.fillText(tape, -140 - ((age * 140) % 1600), 52); ctx.restore();
      for (let row = 0; row < 4; row++) { const s = 0.55 + row * 0.22, y = 230 + row * 150 * s + row * 40, n = Math.ceil(2200 / (300 * s));
        for (let c = -1; c < n; c++) { const x = -140 + c * 300 * s + (row % 2) * 150 * s, w = 250 * s, h = 170 * s;
          box(ctx, x, y, w, h, 10 * s, '#1a2420', 3, '#000'); box(ctx, x + 12 * s, y + 12 * s, w - 24 * s, h - 34 * s, 6 * s, '#062a18');
          ctx.fillStyle = 'rgba(90,255,150,0.75)'; const rr = M.rng(row * 31 + c + 99);
          for (let l = 0; l < 5; l++) { const lw = (0.3 + rr() * 0.6) * (w - 44 * s), ph = Math.floor(age * 3 + c + l) % 4 === 0 ? 0.4 : 1; ctx.globalAlpha = ph; ctx.fillRect(x + 22 * s, y + 24 * s + l * 22 * s, lw, 8 * s); }
          ctx.globalAlpha = 1; } }
      const g = ctx.createLinearGradient(0, 780, 0, 1080); g.addColorStop(0, 'rgba(6,16,12,0)'); g.addColorStop(1, '#030806'); ctx.fillStyle = g; ctx.fillRect(-140, 780, W, 400);
    } else if (kind === 'now') {                                      // 2026: 보랏빛 남색 + 흰 격자 + 떠도는 빛 덩어리
      const g = ctx.createLinearGradient(0, -120, 0, 1080); g.addColorStop(0, '#231a52'); g.addColorStop(1, '#120d2c'); ctx.fillStyle = g; ctx.fillRect(-140, -120, W, H);
      [[400, 300, 0], [1500, 600, 2], [1100, 150, 4]].forEach(([x, y, ph]) => { const gx = x + Math.sin(age * 0.2 + ph) * 120, gy = y + Math.cos(age * 0.17 + ph) * 60, rg = ctx.createRadialGradient(gx, gy, 10, gx, gy, 520);
        rg.addColorStop(0, 'rgba(150,110,255,0.22)'); rg.addColorStop(1, 'rgba(150,110,255,0)'); ctx.fillStyle = rg; ctx.fillRect(-140, -120, W, H); });
      ctx.strokeStyle = 'rgba(255,255,255,0.08)'; ctx.lineWidth = 2;
      for (let x = -140; x < 2060; x += 80) { ctx.beginPath(); ctx.moveTo(x, -120); ctx.lineTo(x, 1080); ctx.stroke(); }
      for (let y = -120; y < 1080; y += 80) { ctx.beginPath(); ctx.moveTo(-140, y); ctx.lineTo(2060, y); ctx.stroke(); }
      const rs = M.rng(31);                                             // 아래: 유리 빌딩 숲(창마다 불이 켜졌다 꺼짐) — 빈 바닥 대신 지금의 도시
      for (let i = 0; i < 22; i++) {
        const bw = 70 + rs() * 90, bx = -120 + i * 98 + rs() * 20, bh = 160 + rs() * 260, by = 900 - bh;
        ctx.fillStyle = i % 2 ? '#1b1546' : '#221a58'; ctx.fillRect(bx, by, bw, bh + 200);
        ctx.strokeStyle = 'rgba(200,180,255,0.25)'; ctx.lineWidth = 2; ctx.strokeRect(bx, by, bw, bh + 200);
        for (let wy = by + 18; wy < 900; wy += 30) for (let wx = bx + 10; wx < bx + bw - 14; wx += 22) {
          const on = (Math.floor(wx * 7 + wy * 3 + Math.floor(age * 0.8 + i) * 13) % 7) < 3;
          if (on) { ctx.fillStyle = (wx + wy) % 3 < 1 ? 'rgba(255,236,170,0.55)' : 'rgba(190,170,255,0.45)'; ctx.fillRect(wx, wy, 10, 14); }
        }
      }
      const fg = ctx.createLinearGradient(0, 760, 0, 1000); fg.addColorStop(0, 'rgba(18,13,44,0)'); fg.addColorStop(1, 'rgba(18,13,44,0.85)'); ctx.fillStyle = fg; ctx.fillRect(-140, 760, W, 400);
    }
    if (it.dim) { ctx.fillStyle = `rgba(0,0,0,${it.dim})`; ctx.fillRect(-140, -120, W, H); }
    ctx.restore();
  }, 0.01);

  // ============================================================ 시대 색 (맨 위)
  RAW('mc_grade', (ctx, it, k, age) => {
    const W = 2100, H = 1000, era = it.era || 'cert', r = M.rng(Math.floor(age * 12) + 7);
    ctx.save(); ctx.translate(-960, -440);
    const fill = (op, col) => { ctx.globalCompositeOperation = op; ctx.fillStyle = col; ctx.fillRect(-90, -60, W, H); };
    const vig = (a, c = '0,0,0') => { ctx.globalCompositeOperation = 'source-over'; const g = ctx.createRadialGradient(960, 440, 420, 960, 440, 1150); g.addColorStop(0, `rgba(${c},0)`); g.addColorStop(1, `rgba(${c},${a})`); ctx.fillStyle = g; ctx.fillRect(-90, -60, W, H); };
    const a = it.a;
    if (era === '1600') { fill('soft-light', `rgba(200,140,60,${a == null ? 0.4 : a})`); vig(0.45, '40,20,5'); }
    else if (era === '1900') {
      fill('soft-light', `rgba(170,110,60,${a == null ? 0.38 : a})`); vig(0.4);
      ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.03 + 0.03 * r(); ctx.fillStyle = '#fff0d0'; ctx.fillRect(-90, -60, W, H);
      ctx.globalAlpha = 0.16; ctx.strokeStyle = '#f0dcc0'; ctx.lineWidth = 1.3; for (let i = 0; i < 3; i++) if (r() < 0.5) { const x = r() * W; ctx.beginPath(); ctx.moveTo(x, -60); ctx.lineTo(x + (r() - 0.5) * 10, H); ctx.stroke(); }
    } else if (era === '1950') { const g = ctx.createLinearGradient(0, 0, W, H); g.addColorStop(0, `rgba(240,160,90,${a == null ? 0.26 : a})`); g.addColorStop(1, 'rgba(60,150,150,0.24)'); ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = g; ctx.fillRect(-90, -60, W, H); vig(0.3); }
    else if (era === '1987') {
      const g = ctx.createLinearGradient(0, 0, W, 0); g.addColorStop(0, `rgba(255,60,170,${a == null ? 0.26 : a})`); g.addColorStop(1, 'rgba(60,220,255,0.24)'); ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = g; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.05; ctx.fillStyle = '#000'; for (let y = -60; y < H; y += 5) ctx.fillRect(-90, y, W, 2);
      ctx.globalAlpha = 0.06; ctx.fillStyle = '#fff'; const ty = ((age * 160) % (H + 200)) - 100; ctx.fillRect(-90, ty, W, 10); ctx.globalAlpha = 1; vig(0.35);
    } else if (era === '2000') { fill('soft-light', `rgba(60,220,130,${a == null ? 0.2 : a})`); ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.045; ctx.fillStyle = '#000'; for (let y = -60; y < H; y += 4) ctx.fillRect(-90, y, W, 1.6); ctx.globalAlpha = 1; vig(0.4); }
    else if (era === 'now') {
      fill('soft-light', `rgba(150,110,255,${a == null ? 0.18 : a})`);
      ctx.globalCompositeOperation = 'screen'; const x = ((age * 80) % (W + 900)) - 450, g = ctx.createLinearGradient(x - 200, 0, x + 200, 0);
      g.addColorStop(0, 'rgba(220,200,255,0)'); g.addColorStop(0.5, 'rgba(220,200,255,0.06)'); g.addColorStop(1, 'rgba(220,200,255,0)'); ctx.fillStyle = g; ctx.save(); ctx.transform(1, 0, -0.3, 1, 0, 0); ctx.fillRect(x - 200, -60, 400, H); ctx.restore();
    } else { fill('soft-light', `rgba(210,170,90,${a == null ? 0.2 : a})`); vig(0.35); }
    ctx.restore();
  }, 0.01);

  // ============================================================ 왕관
  function crown(ctx, s, glint, a = 1) {
    ctx.save(); ctx.scale(s, s); ctx.globalAlpha *= a;
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12;
    const g = ctx.createLinearGradient(0, -110, 0, 40); g.addColorStop(0, '#ffe58a'); g.addColorStop(0.55, '#e0a82a'); g.addColorStop(1, '#9a6a14');
    poly(ctx, [[-100, 30], [-112, -70], [-58, -22], [0, -100], [58, -22], [112, -70], [100, 30]], g, 6, '#5a3c08'); ctx.restore();
    box(ctx, -104, 14, 208, 36, 8, '#c8901c', 6, '#5a3c08');
    [[-112, -78], [0, -110], [112, -78]].forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 14, 0, TAU); ctx.fillStyle = '#ffe9a0'; ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = '#5a3c08'; ctx.stroke(); });
    [[-60, 32, '#c8283a'], [0, 32, '#2a5ac8'], [60, 32, '#c8283a']].forEach(([x, y, c]) => { ctx.beginPath(); ctx.ellipse(x, y, 13, 10, 0, 0, TAU); ctx.fillStyle = c; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = '#3a2404'; ctx.stroke(); });
    ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.beginPath(); ctx.moveTo(-80, -10); ctx.lineTo(-70, -40); ctx.lineTo(-40, -8); ctx.closePath(); ctx.fill();
    if (glint > 0) {                                                  // 반짝 (별)
      ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.translate(70, -60); const gs = 40 + glint * 50; ctx.globalAlpha *= glint;
      ctx.fillStyle = '#fff8d8'; ctx.beginPath(); for (let i = 0; i < 8; i++) { const rr = i % 2 ? gs * 0.12 : gs, th = i / 8 * TAU; ctx.lineTo(Math.cos(th) * rr, Math.sin(th) * rr); } ctx.closePath(); ctx.fill(); ctx.restore();
    }
    ctx.restore();
  }
  X.mcCrown = crown;
  RAW('mc_crown', (ctx, it, k, age, info) => {
    const s = it.size || 1, x0 = it.x || 0, y0 = it.y || 0;
    let x = 0, y = 0, land = 0, rot = 0, a = 1;
    if (it.hop && it.hop.length) {
      const A = it.hop.map((e) => [at(info, e[0]) + (e[3] || 0), e[1], e[2]]);
      let q = { p: A[0], q: A[0], k: 1, i: 0, t0: A[0][0] };
      if (age > A[0][0]) { q = { p: A[A.length - 1], q: A[A.length - 1], k: 1, i: A.length - 1, t0: A[A.length - 1][0] };
        for (let i = 1; i < A.length; i++) if (age < A[i][0]) { q = { p: A[i - 1], q: A[i], k: (age - A[i - 1][0]) / (A[i][0] - A[i - 1][0]), i, t0: A[i - 1][0] }; break; } }
      const e = eio(clamp(q.k)), d = Math.hypot(q.q[1] - q.p[1], q.q[2] - q.p[2]);
      x = q.p[1] + (q.q[1] - q.p[1]) * e - x0; y = q.p[2] + (q.q[2] - q.p[2]) * e - y0 - Math.sin(Math.PI * e) * (80 + d * 0.3);
      land = q.k >= 1 ? age - q.q[0] : -1;
      rot = q.k < 1 && d > 0 ? Math.sin(Math.PI * e) * 0.25 * Math.sign(q.q[1] - q.p[1]) : 0;
    } else land = age;
    if (it.fall != null) { const F = at(info, it.fall), u = age - F; if (u > 0) { y += 900 * u * u; rot += u * 3; a = clamp(1 - u / 1.1); } }
    const bob = Math.sin(age * 2.2) * 6, sq = land >= 0 && land < 0.3 ? 1 - Math.sin(land / 0.3 * Math.PI) * 0.12 : 1;
    const gl = land >= 0 ? Math.max(0, 1 - Math.abs(land - 0.35) / 0.35) : 0;
    const per = (age % 3.2) / 3.2, gl2 = per > 0.9 ? Math.sin((per - 0.9) / 0.1 * Math.PI) * 0.7 : 0;
    ctx.save(); ctx.translate(x, y + bob); ctx.rotate(rot); ctx.scale(1 / sq, sq);
    if (it.halo !== false) { const g = ctx.createRadialGradient(0, -20, 10, 0, -20, 190 * s); g.addColorStop(0, `rgba(255,220,120,${0.32 * a})`); g.addColorStop(1, 'rgba(255,220,120,0)'); ctx.fillStyle = g; ctx.fillRect(-200 * s, -220 * s, 400 * s, 400 * s); }
    crown(ctx, s, Math.max(gl, gl2), a);
    ctx.restore();
  }, 0.01);

  // ============================================================ 회사 이름표
  const PLATE = {
    '1600': { bg: '#5a3a22', ed: '#2a180c', fg: '#f2d48a', font: SERIF },
    '1900': { bg: '#b8924a', ed: '#5a4018', fg: '#2a1a08', font: SERIF },
    '1950': { bg: '#f2ead2', ed: '#8a2a22', fg: '#8a2a22', font: SANS },
    '1987': { bg: '#140a1e', ed: '#ff3fa4', fg: '#ffe6f6', font: SANS, neon: '#ff3fa4' },
    '2000': { bg: '#071a10', ed: '#3aff8a', fg: '#aaffcc', font: SANS, neon: '#3aff8a' },
    'now': { bg: 'rgba(52,40,112,0.92)', ed: 'rgba(255,255,255,0.7)', fg: '#ffffff', font: SANS },
    'cert': { bg: '#efe4c4', ed: '#7a5a1a', fg: '#2a1e08', font: SERIF },
  };
  function plate(ctx, it, s, sub, w, h, era, dimK, age) {
    const P0 = PLATE[era] || PLATE.cert, size = it.size || Math.min(h * (sub ? 0.42 : 0.5), w / Math.max(2, s.length) * 1.3);
    ctx.save();
    ctx.save(); ctx.shadowColor = P0.neon || 'rgba(0,0,0,0.5)'; ctx.shadowBlur = P0.neon ? 26 + 8 * Math.sin(age * 5) : 22; ctx.shadowOffsetY = P0.neon ? 0 : 10;
    box(ctx, -w / 2, -h / 2, w, h, era === 'now' ? 22 : 10, P0.bg, P0.neon ? 5 : 6, P0.ed); ctx.restore();
    if (!P0.neon && era !== 'now') { box(ctx, -w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 6, null, 2, P0.ed); [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => { ctx.beginPath(); ctx.arc(sx * (w / 2 - 22), sy * (h / 2 - 22), 6, 0, TAU); ctx.fillStyle = P0.ed; ctx.fill(); }); }
    const ty = sub ? -h * 0.14 : 0;
    T(ctx, s, 0, ty, size, P0.fg, { font: P0.font, weight: 800, glow: P0.neon, blur: 14, tag: 'mc_plate' });
    if (sub) T(ctx, sub, 0, h * 0.3, it.subSize || Math.max(36, size * 0.42), P0.fg, { font: SANS, weight: 700, tag: 'mc_plate' });
    if (dimK > 0) { ctx.globalAlpha = dimK * 0.6; box(ctx, -w / 2, -h / 2, w, h, 10, '#000'); }
    ctx.restore();
  }
  RAW('mc_plate', (ctx, it, k, age, info) => {
    const dk = it.dim != null ? seg(age, at(info, it.dim), at(info, it.dim) + 0.4) : 0;
    plate(ctx, it, it.s || '', it.sub, it.w || 620, it.h || 170, it.era || 'cert', dk, age);
  }, 0.01);

  // ============================================================ 이름표 한 줄 + 왕관 이어달리기
  RAW('mc_relay', (ctx, it, k, age, info) => {
    const ns = it.names || [], n = ns.length, W = it.w || 1700, gap = W / n, pw = Math.min(gap - 18, it.pw || 300), ph = it.ph || 120;
    const steps = (it.steps || []).map(([t, i]) => [at(info, t), i]);
    let cur = -1, prev = -1, T0 = -9;
    steps.forEach(([t, i], j) => { if (age >= t) { prev = j ? steps[j - 1][1] : -1; cur = i; T0 = t; } });
    ns.forEach((nm, i) => {
      const x = -W / 2 + gap * (i + 0.5), seen = steps.findIndex((s) => s[1] === i), on = seen < 0 ? 1 : seg(age, steps[seen][0] - 0.25, steps[seen][0] + 0.05);
      if (it.reveal && on <= 0) return;
      ctx.save(); ctx.translate(x, 0); ctx.globalAlpha *= it.reveal ? on : (i === cur ? 1 : 0.55 + 0.45 * (cur < 0));
      if (nm.icon) { ctx.save(); ctx.translate(0, -ph / 2 - 70); icon(ctx, nm.icon, 0.7, age); ctx.restore(); }
      plate(ctx, { size: nm.size || it.size }, nm.s, nm.sub, pw, ph, it.era || 'cert', 0, age);
      ctx.restore();
    });
    if (cur >= 0) {
      const xa = prev < 0 ? -W / 2 - 200 : -W / 2 + gap * (prev + 0.5), xb = -W / 2 + gap * (cur + 0.5), e = eio(seg(age, T0, T0 + 0.55));
      const yb = -ph / 2 - (ns[cur].icon ? 190 : 70);
      const x = xa + (xb - xa) * e, y = yb - Math.sin(Math.PI * e) * 110;
      const land = age - T0 - 0.55, gl = land > 0 ? Math.max(0, 1 - Math.abs(land - 0.3) / 0.3) : 0;
      ctx.save(); ctx.translate(x, y + Math.sin(age * 2.2) * 5); crown(ctx, it.cs || 0.55, gl); ctx.restore();
    }
  }, 0.01);

  // ============================================================ 아이콘 (상표 없는 물건 그림)
  function icon(ctx, kind, s, age) {
    ctx.save(); ctx.scale(s, s); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    const st = (w = 6) => { ctx.lineWidth = w; ctx.strokeStyle = OUT; ctx.stroke(); };
    if (kind === 'ship') { ctx.translate(0, 30); shipShape(ctx, 0.32, '#f2e6c8', '#6a4a34'); }
    else if (kind === 'lamp') { box(ctx, -30, -10, 60, 70, 10, '#c88a3a', 5); ctx.beginPath(); ctx.ellipse(0, -40, 34, 40, 0, 0, TAU); ctx.fillStyle = 'rgba(255,230,160,0.85)'; ctx.fill(); st(5); ctx.beginPath(); ctx.ellipse(0, -36, 8, 16, 0, 0, TAU); ctx.fillStyle = '#ff9a2a'; ctx.fill(); }
    else if (kind === 'steel') { poly(ctx, [[-70, 20], [50, 20], [70, -10], [-50, -10]], '#9aa0a8', 5); poly(ctx, [[-70, 20], [50, 20], [50, 44], [-70, 44]], '#6a7078', 5); poly(ctx, [[50, 20], [70, -10], [70, 14], [50, 44]], '#4a5058', 5); }
    else if (kind === 'tel') { ctx.beginPath(); ctx.moveTo(-60, -30); ctx.quadraticCurveTo(0, -70, 60, -30); st(18); ctx.beginPath(); ctx.moveTo(-60, -30); ctx.quadraticCurveTo(0, -70, 60, -30); ctx.lineWidth = 10; ctx.strokeStyle = '#2a2a2a'; ctx.stroke(); box(ctx, -50, -10, 100, 60, 14, '#2a2a2a', 5); ctx.beginPath(); ctx.arc(0, 20, 18, 0, TAU); ctx.fillStyle = '#e8e0cc'; ctx.fill(); st(4); }
    else if (kind === 'car') { poly(ctx, [[-80, 30], [-76, 0], [-40, -4], [-20, -36], [36, -36], [56, -4], [80, 2], [80, 30]], '#a8342a', 5); [[-46, 32], [46, 32]].forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 16, 0, TAU); ctx.fillStyle = '#222'; ctx.fill(); st(4); }); ctx.fillStyle = '#cfe4ee'; ctx.fillRect(-14, -30, 26, 24); ctx.fillRect(18, -30, 26, 24); }
    else if (kind === 'computer') { box(ctx, -70, -50, 140, 110, 6, '#d8d2c0', 5); for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { ctx.fillStyle = (i + j + Math.floor(age * 2)) % 3 ? '#ff9a3a' : '#5a5040'; ctx.beginPath(); ctx.arc(-40 + i * 26, -26 + j * 24, 7, 0, TAU); ctx.fill(); } ctx.beginPath(); ctx.arc(36, 34, 14, 0, TAU); ctx.fillStyle = '#3a3a3a'; ctx.fill(); }
    else if (kind === 'globe') { ctx.beginPath(); ctx.arc(0, 0, 56, 0, TAU); ctx.fillStyle = '#3a8ac8'; ctx.fill(); st(5); ctx.save(); ctx.beginPath(); ctx.arc(0, 0, 56, 0, TAU); ctx.clip(); ctx.strokeStyle = 'rgba(255,255,255,0.7)'; ctx.lineWidth = 3; for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.ellipse(((age * 20 + i * 28) % 140) - 70, 0, 14, 56, 0, 0, TAU); ctx.stroke(); } ctx.beginPath(); ctx.moveTo(-56, 0); ctx.lineTo(56, 0); ctx.stroke(); ctx.restore(); }
    else if (kind === 'phone') { box(ctx, -40, -70, 80, 140, 16, '#1c1c22', 5); box(ctx, -32, -58, 64, 110, 6, '#6a8ae8'); ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fillRect(-26, -50, 22, 30); ctx.beginPath(); ctx.arc(0, 60, 5, 0, TAU); ctx.fillStyle = '#555'; ctx.fill(); }
    else if (kind === 'chip') { box(ctx, -56, -56, 112, 112, 10, '#2a3a2e', 5); box(ctx, -32, -32, 64, 64, 6, '#b8c4bc', 4); ctx.strokeStyle = '#c8a24a'; ctx.lineWidth = 6; for (let i = -3; i <= 3; i++) { [[i * 14, -56, i * 14, -76], [i * 14, 56, i * 14, 76], [-56, i * 14, -76, i * 14], [56, i * 14, 76, i * 14]].forEach(([a, b, c, d]) => { ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(c, d); ctx.stroke(); }); } }
    else if (kind === 'barrel') { box(ctx, -46, -60, 92, 120, 14, '#2a3a5a', 5); ctx.fillStyle = '#4a5a7a'; ctx.fillRect(-46, -26, 92, 10); ctx.fillRect(-46, 18, 92, 10); ctx.beginPath(); ctx.ellipse(0, -60, 46, 12, 0, 0, TAU); ctx.fillStyle = '#3a4a6a'; ctx.fill(); st(4); }
    else if (kind === 'rocket') { ctx.save(); ctx.rotate(-0.5); poly(ctx, [[0, -80], [22, -40], [22, 40], [-22, 40], [-22, -40]], '#eef0f4', 5); poly(ctx, [[-22, 20], [-42, 50], [-22, 40]], '#c83a3a', 4); poly(ctx, [[22, 20], [42, 50], [22, 40]], '#c83a3a', 4); ctx.beginPath(); ctx.arc(0, -20, 9, 0, TAU); ctx.fillStyle = '#3a6ac8'; ctx.fill(); const fl = 30 + Math.sin(age * 20) * 8; poly(ctx, [[-14, 42], [0, 42 + fl], [14, 42]], '#ffb040'); ctx.restore(); }
    else if (kind === 'gavel') { ctx.save(); ctx.rotate(-0.6 + Math.max(0, Math.sin(age * 3)) * 0.3); box(ctx, -60, -70, 120, 50, 10, '#7a4a26', 5); ctx.fillStyle = '#c8a24a'; ctx.fillRect(-60, -55, 12, 20); ctx.fillRect(48, -55, 12, 20); box(ctx, -9, -20, 18, 110, 6, '#8a5a30', 4); ctx.restore(); box(ctx, -70, 50, 140, 24, 6, '#5a3a20', 4); }
    else if (kind === 'web') { ctx.beginPath(); ctx.arc(0, 0, 56, 0, TAU); ctx.fillStyle = '#1a4a3a'; ctx.fill(); st(5); ctx.strokeStyle = '#5cff9c'; ctx.lineWidth = 4; const pts = [[-30, -20], [20, -36], [34, 10], [-10, 34], [-40, 14]]; pts.forEach((p, i) => pts.forEach((q, j) => { if (j > i) { ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); } })); pts.forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 7, 0, TAU); ctx.fillStyle = '#aaffcc'; ctx.fill(); }); }
    ctx.restore();
  }
  X.mcIcon = icon;
  RAW('mc_icon', (ctx, it, k, age) => { const e = eo(seg(age, 0, 0.4)); ctx.save(); ctx.scale(e, e); ctx.rotate(Math.sin(age * 0.8) * 0.04); icon(ctx, it.kind, it.ps || 1.5, age); ctx.restore();
    if (M.RECA) { const m = ctx.getTransform(), r = 90 * (it.ps || 1.5); M.RECA.push({ k: 'm', t: 'mc_icon', b: [m.e - r, m.f - r, m.e + r, m.f + r].map(Math.round) }); } }, 0.01);

  // ============================================================ 범선 (항구를 지나감)
  RAW('mc_ship', (ctx, it, k, age, info) => {
    const s = it.ps || 1, sp = it.speed == null ? 40 : it.speed;
    let x = (it.dx0 || 0) + age * sp, y = Math.sin(age * 1.3) * 6, rot = Math.sin(age * 1.1) * 0.025, a = 1;
    if (it.sink != null) { const u = age - at(info, it.sink); if (u > 0) { const e = eo(clamp(u / 3)); rot += e * 0.35; y += e * 160; a = 1 - e * 0.85; } }
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha *= a;
    ctx.save(); ctx.beginPath(); ctx.rect(-400 * s, -500 * s, 800 * s, 520 * s); ctx.clip(); shipShape(ctx, s, it.sail || '#f2e6c8', it.hull || '#5a3a26'); ctx.restore();
    ctx.restore();
  }, 0.01);

  // ============================================================ 7획 숫자판
  const SEG7 = { 0: 'abcdef', 1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc', 5: 'afgcd', 6: 'afgedc', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg', '-': 'g', ' ': '' };
  function digit(ctx, ch, h, on, off) {
    const w = h * 0.52, t = h * 0.11, L = (x, y, vert) => { ctx.beginPath(); if (vert) { ctx.moveTo(x, y + t * 0.6); ctx.lineTo(x + t / 2, y + t * 1.1); ctx.lineTo(x + t / 2, y + h / 2 - t * 1.1); ctx.lineTo(x, y + h / 2 - t * 0.6); ctx.lineTo(x - t / 2, y + h / 2 - t * 1.1); ctx.lineTo(x - t / 2, y + t * 1.1); }
      else { ctx.moveTo(x + t * 0.6, y); ctx.lineTo(x + t * 1.1, y - t / 2); ctx.lineTo(x + w - t * 1.1, y - t / 2); ctx.lineTo(x + w - t * 0.6, y); ctx.lineTo(x + w - t * 1.1, y + t / 2); ctx.lineTo(x + t * 1.1, y + t / 2); } ctx.closePath(); ctx.fill(); };
    const segs = { a: [0, 0, 0], g: [0, h / 2, 0], d: [0, h, 0], f: [0, 0, 1], b: [w, 0, 1], e: [0, h / 2, 1], c: [w, h / 2, 1] }, lit = SEG7[ch] || '';
    Object.entries(segs).forEach(([n, [x, y, v]]) => { ctx.fillStyle = lit.includes(n) ? on : off; L(x, y - h / 2, v); });
  }
  RAW('mc_led', (ctx, it, k, age, info) => {
    const h = it.h || 150, on = it.color || '#ffb03a', off = it.off || 'rgba(255,176,58,0.08)', steps = it.steps || [];
    let cur = -1, T0 = 0; steps.forEach((st, i) => { const t = at(info, st.t == null ? 0 : st.t); if (age >= t) { cur = i; T0 = t; } });
    if (cur < 0) return;
    const sv = String(steps[cur].v), roll = it.roll == null ? 0.7 : it.roll, rolling = age - T0 < roll;
    const kfont = `800 ${Math.round(h * 0.62)}px ${SANS}`;
    ctx.save(); ctx.font = kfont;
    const ws = Array.from(sv).map((c) => (/[0-9]/.test(c) ? h * 0.52 + h * 0.2 : c === ',' || c === '.' ? h * 0.22 : c === ' ' ? h * 0.25 : ctx.measureText(c).width + h * 0.06));
    const tw = ws.reduce((a, b) => a + b, 0);
    if (it.panel !== false) { ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 26; box(ctx, -tw / 2 - 40, -h / 2 - 34, tw + 80, h + 68, 14, it.panelC || '#0c0a08', 5, '#2a2620'); ctx.restore(); }
    let x = -tw / 2; const r = M.rng(Math.floor(age * 20) + cur * 7);
    ctx.save(); ctx.shadowColor = on; ctx.shadowBlur = 16;
    Array.from(sv).forEach((c, i) => {
      ctx.save();
      if (/[0-9]/.test(c)) { ctx.translate(x + h * 0.1, 0); digit(ctx, rolling ? String(Math.floor(r() * 10)) : c, h, on, off); }
      else if (c === ',' || c === '.') { ctx.fillStyle = on; ctx.fillRect(x + h * 0.06, h * 0.38, h * 0.1, h * 0.1); if (c === ',') ctx.fillRect(x + h * 0.08, h * 0.48, h * 0.06, h * 0.1); }
      else if (c !== ' ') { ctx.fillStyle = on; ctx.font = kfont; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(c, x + h * 0.03, h * 0.08); }
      ctx.restore();
      x += ws[i];
    });
    ctx.restore();
    ctx.restore();
    recText(ctx, -tw / 2 - 40, -h / 2 - 34, tw / 2 + 40, h / 2 + 34, 'mc_led');
    const lab = steps[cur].label;
    if (lab) T(ctx, lab, 0, -h / 2 - 34 - (it.labelSize || 50) * 0.85, it.labelSize || 50, it.labelColor || '#f4efe2', { tag: 'mc_led' });
    if (steps[cur].tail) T(ctx, steps[cur].tail, 0, h / 2 + 34 + (it.labelSize || 50) * 0.85, it.labelSize || 50, it.tailColor || on, { tag: 'mc_led' });
  }, 0.01);

  // ============================================================ 쪼개짐 (정부의 해체)
  RAW('mc_shatter', (ctx, it, k, age, info) => {
    const n = it.n || 34, W = it.w || 760, H = it.h || 300, G = at(info, it.go == null ? 1 : it.go), u = eo(seg(age, G, G + 1.2));
    const cols = Math.ceil(Math.sqrt(n * W / H)), rows = Math.ceil(n / cols), tw = W / cols, th = H / rows;
    const SW = it.sw || 1500, SH = it.sh || 520, sc = Math.ceil(Math.sqrt(n * SW / SH)), sr = Math.ceil(n / sc), stw = SW / sc, sth = SH / sr;
    const rise = it.rise != null ? seg(age, at(info, it.rise), at(info, it.rise) + 2.5) : 0, hiT = it.hiT != null ? at(info, it.hiT) : 1e9;
    const col = it.color || '#b8924a', r = M.rng(it.seed || 3);
    for (let i = 0; i < n; i++) {
      const ax = -W / 2 + (i % cols + 0.5) * tw, ay = -H / 2 + (Math.floor(i / cols) + 0.5) * th;
      const bx = -SW / 2 + (i % sc + 0.5) * stw, by = -SH / 2 + (Math.floor(i / sc) + 0.5) * sth;
      const jit = (r() - 0.5) * 0.6, x = ax + (bx - ax) * u, y = ay + (by - ay) * u - Math.sin(Math.PI * u) * (60 + r() * 120) - rise * (60 + r() * 90);
      const ww = (tw + (stw * 0.82 - tw) * u) - 4, hh = (th + (sth * 0.78 - th) * u) - 4, isHi = i === it.hi;
      ctx.save(); ctx.translate(x, y); ctx.rotate(jit * Math.sin(Math.PI * u));
      if (isHi && age > hiT) { ctx.shadowColor = '#ffd35a'; ctx.shadowBlur = 30 + 10 * Math.sin(age * 5); }
      box(ctx, -ww / 2, -hh / 2, ww, hh, 4, isHi && age > hiT ? '#f2c14e' : col, 3, '#3a2a10');
      ctx.restore();
    }
    if (u < 0.05 && it.s) T(ctx, it.s, 0, 0, it.size || 84, it.fg || '#2a1a08', { font: SERIF, tag: 'mc_shatter' });
    if (it.hi != null && age > hiT && it.hiLabel) { const i = it.hi, bx = -SW / 2 + (i % sc + 0.5) * stw, by = -SH / 2 + (Math.floor(i / sc) + 0.5) * sth;
      T(ctx, it.hiLabel, bx, by - sth / 2 - 50 - rise * 70, it.hiSize || 56, '#ffe9a0', { stroke: 8, strokeC: 'rgba(20,10,0,0.85)', tag: 'mc_shatter' }); }
  }, 0.01);

  // ============================================================ 순위판
  RAW('mc_rank', (ctx, it, k, age, info) => {
    const rows = it.rows || [], show = it.show || 4, W = it.w || 1300, rh = it.rh || 130, H = rh * show + (it.title ? 110 : 30);
    const sc = it.scroll ? (() => { const q = key(info, it.scroll, age); return q.p[1] + (q.q[1] - q.p[1]) * eio(clamp(q.k)); })() : 0;
    let hi = -1; (it.hi || []).forEach(([t, i]) => { if (age >= at(info, t)) hi = i; });
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 30; box(ctx, -W / 2, -H / 2, W, H, 22, it.bg || 'rgba(14,10,36,0.86)', 4, 'rgba(255,255,255,0.5)'); ctx.restore();
    let y0 = -H / 2 + 20;
    if (it.title) { T(ctx, it.title, 0, y0 + 40, 48, '#d8ccff', { tag: 'mc_rank' }); y0 += 100; }
    ctx.save(); ctx.beginPath(); ctx.rect(-W / 2, y0 - 6, W, rh * show + 6); ctx.clip();
    rows.forEach((rw, i) => {
      const A0 = age + (it.pre || 0), y = y0 + (i - sc) * rh + rh / 2, ap = seg(A0, 0.15 + i * 0.18, 0.45 + i * 0.18);
      if (y < y0 - rh || y > y0 + rh * show + rh || ap <= 0) return;
      const vis = y > y0 + 4 && y < y0 + rh * show - 4;
      ctx.save(); ctx.globalAlpha *= ap * (hi >= 0 && hi !== i ? 0.55 : 1); ctx.translate((1 - ap) * 80, 0);
      if (hi === i) { ctx.save(); ctx.shadowColor = '#b89aff'; ctx.shadowBlur = 30; box(ctx, -W / 2 + 14, y - rh / 2 + 8, W - 28, rh - 16, 14, 'rgba(160,130,255,0.25)', 3, '#cbb8ff'); ctx.restore(); }
      const ro = vis ? {} : { rec: false };
      T(ctx, String(rw.n), -W / 2 + 70, y, 64, rw.n === 1 ? '#ffd35a' : '#ffffff', { font: SERIF, ...ro, tag: 'mc_rank' });
      if (rw.icon) { ctx.save(); ctx.translate(-W / 2 + 175, y); icon(ctx, rw.icon, 0.62, age); ctx.restore(); }
      T(ctx, rw.s, -W / 2 + 250, y, rw.size || 54, '#ffffff', { align: 'left', ...ro, tag: 'mc_rank' });
      if (rw.bar) { const bw = (W * 0.36) * rw.bar * seg(A0, 0.4 + i * 0.18, 1.2 + i * 0.18); box(ctx, W / 2 - 40 - W * 0.36, y - 14, bw, 28, 14, rw.c || '#8a6aff'); }
      if (rw.v) T(ctx, rw.v, W / 2 - 40, y - (rw.bar ? 40 : 0), 46, '#ffd35a', { align: 'right', ...ro, tag: 'mc_rank' });
      if (rw.n === 1 && it.crown !== false) { ctx.save(); ctx.translate(-W / 2 + 70, y - rh * 0.48); crown(ctx, 0.28, 0); ctx.restore(); }
      ctx.restore();
    });
    ctx.restore();
  }, 0.01);

  // ============================================================ 칸 50개 (일본 32)
  RAW('mc_grid', (ctx, it, k, age, info) => {
    const n = it.n || 50, cols = it.cols || 10, hi = it.hi || 32, c = it.cell || 104, gap = 14, G = at(info, it.go == null ? 0.5 : it.go), dur = it.dur || 2.4;
    const rows = Math.ceil(n / cols), W = cols * (c + gap) - gap, H = rows * (c + gap) - gap;
    const lit = Math.floor(seg(age, G, G + dur) * hi + 0.0001);
    for (let i = 0; i < n; i++) { const x = -W / 2 + (i % cols) * (c + gap), y = -H / 2 + Math.floor(i / cols) * (c + gap), on = i < lit, ap = seg(age, i * 0.012, i * 0.012 + 0.3);
      ctx.save(); ctx.globalAlpha *= ap; if (on) { ctx.shadowColor = '#ff4a6a'; ctx.shadowBlur = 20; }
      box(ctx, x, y, c, c, 10, on ? '#e8304e' : 'rgba(255,255,255,0.1)', 3, on ? '#ffb0c0' : 'rgba(255,255,255,0.35)'); ctx.restore(); }
    if (M.RECA) { const m = ctx.getTransform(); M.RECA.push({ k: 'm', t: 'mc_grid', b: [m.e - W / 2, m.f - H / 2, m.e + W / 2, m.f + H / 2].map(Math.round) }); }
  }, 0.01);

  // ============================================================ 주가 선 (초록 화면)
  RAW('mc_line', (ctx, it, k, age, info) => {
    const W = it.w || 1400, H = it.h || 560, pts = it.pts || [[0, 0.1], [1, 0.9]];
    const q = it.rev ? key(info, it.rev, age) : null, fr = q ? q.p[1] + (q.q[1] - q.p[1]) * clamp(q.k) : 1;
    box(ctx, -W / 2 - 30, -H / 2 - 30, W + 60, H + 60, 18, it.panelC || 'rgba(3,18,10,0.9)', 4, it.edge || '#2a6a44');
    ctx.strokeStyle = 'rgba(90,255,150,0.1)'; ctx.lineWidth = 2; for (let i = 1; i < 6; i++) { ctx.beginPath(); ctx.moveTo(-W / 2, -H / 2 + H * i / 6); ctx.lineTo(W / 2, -H / 2 + H * i / 6); ctx.stroke(); } for (let i = 1; i < 10; i++) { ctx.beginPath(); ctx.moveTo(-W / 2 + W * i / 10, -H / 2); ctx.lineTo(-W / 2 + W * i / 10, H / 2); ctx.stroke(); }
    if (it.ref != null) { ctx.setLineDash([14, 10]); ctx.strokeStyle = 'rgba(255,220,120,0.6)'; ctx.lineWidth = 3; const ry = H / 2 - it.ref * H; ctx.beginPath(); ctx.moveTo(-W / 2, ry); ctx.lineTo(W / 2, ry); ctx.stroke(); ctx.setLineDash([]); }
    const P2 = pts.map(([u, v]) => [-W / 2 + u * W, H / 2 - v * H]), L = [0]; for (let i = 1; i < P2.length; i++) L.push(L[i - 1] + Math.hypot(P2[i][0] - P2[i - 1][0], P2[i][1] - P2[i - 1][1]));
    const goal = L[L.length - 1] * fr; let head = P2[0];
    const col = it.color || '#5cff9c';
    ctx.save(); ctx.shadowColor = col; ctx.shadowBlur = 18; ctx.strokeStyle = col; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(P2[0][0], P2[0][1]);
    for (let i = 1; i < P2.length; i++) { if (L[i] <= goal) { ctx.lineTo(P2[i][0], P2[i][1]); head = P2[i]; } else { const kk = (goal - L[i - 1]) / (L[i] - L[i - 1]); head = [P2[i - 1][0] + (P2[i][0] - P2[i - 1][0]) * kk, P2[i - 1][1] + (P2[i][1] - P2[i - 1][1]) * kk]; ctx.lineTo(head[0], head[1]); break; } }
    ctx.stroke(); ctx.restore();
    ctx.beginPath(); ctx.arc(head[0], head[1], 12 + 4 * Math.sin(age * 8), 0, TAU); ctx.fillStyle = '#eaffef'; ctx.fill();
    (it.marks || []).forEach((m) => { if (age < at(info, m.t)) return; const [px, py] = P2[m.i]; T(ctx, m.s, px + (m.dx || 0), py + (m.dy || -60), m.size || 46, m.c || '#eaffef', { stroke: 7, strokeC: 'rgba(0,10,4,0.9)', tag: 'mc_line' }); });
    if (M.RECA) { const m = ctx.getTransform(); M.RECA.push({ k: 'm', t: 'mc_line', b: [m.e - W / 2 - 30, m.f - H / 2 - 30, m.e + W / 2 + 30, m.f + H / 2 + 30].map(Math.round) }); }
  }, 0.01);

  // ============================================================ 쪽지 (카네기가 값을 적어 보냄)
  RAW('mc_note', (ctx, it, k, age, info) => {
    const W = it.w || 560, H = it.h || 340, G = at(info, it.go == null ? 0 : it.go), u = eo(seg(age, G, G + 0.9));
    ctx.save(); ctx.translate((1 - u) * (it.from || 900), (1 - u) * -40); ctx.rotate((it.rot || -0.06) + (1 - u) * 0.4);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 12; box(ctx, -W / 2, -H / 2, W, H, 4, '#f4ecd6'); ctx.restore();
    ctx.strokeStyle = 'rgba(120,140,190,0.4)'; ctx.lineWidth = 2; for (let y = -H / 2 + 70; y < H / 2 - 10; y += 58) { ctx.beginPath(); ctx.moveTo(-W / 2 + 20, y); ctx.lineTo(W / 2 - 20, y); ctx.stroke(); }
    ctx.fillStyle = 'rgba(0,0,0,0.08)'; ctx.fillRect(-W / 2, -4, W, 8);
    (it.lines || []).forEach((ln, i) => { const la = age - at(info, ln.t == null ? 0.6 + i * 0.4 : ln.t); if (la < 0) return; ctx.save(); ctx.globalAlpha *= clamp(la / 0.4);
      T(ctx, ln.s, ln.x || 0, -H / 2 + 60 + i * 76 + (ln.dy || 0), ln.size || 64, ln.c || '#1d2a4a', { font: PEN, weight: 400, tag: 'mc_note' }); ctx.restore(); });
    ctx.restore();
  }, 0.01);

  // ============================================================ 자리를 내준 이유 4칸
  RAW('mc_reasons', (ctx, it, k, age, info) => {
    const its = it.items || [], cw = it.cw || 560, chh = it.ch || 210, gap = 30;
    its.forEach((c, i) => { const a = seg(age, at(info, c.t) - 0.1, at(info, c.t) + 0.3); if (a <= 0) return;
      const x = (i % 2 ? 1 : -1) * (cw / 2 + gap / 2), y = (i < 2 ? -1 : 1) * (chh / 2 + gap / 2);
      ctx.save(); ctx.translate(x, y + (1 - a) * 40); ctx.globalAlpha *= a;
      ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 22; box(ctx, -cw / 2, -chh / 2, cw, chh, 18, '#efe4c4', 5, '#7a5a1a'); ctx.restore();
      ctx.save(); ctx.translate(-cw / 2 + 100, 0); icon(ctx, c.icon, 0.75, age); ctx.restore();
      T(ctx, c.s, 50, 0, c.size || 56, '#2a1e08', { font: SERIF, tag: 'mc_reasons' });
      ctx.restore(); });
  }, 0.01);

  // ============================================================ 왕관 12개 (100년 동안 1위 12곳)
  RAW('mc_crowns', (ctx, it, k, age, info) => {
    const n = it.n || 12, gap = it.gap || 140, G = at(info, it.go == null ? 0.3 : it.go), dur = it.dur || 2.2;
    for (let i = 0; i < n; i++) { const x = -(n - 1) * gap / 2 + i * gap, on = seg(age, G + i * dur / n, G + i * dur / n + 0.25);
      ctx.save(); ctx.translate(x, (1 - eo(on)) * 40); crown(ctx, it.cs || 0.42, on > 0 && on < 1 ? 1 - on : 0, 0.18 + 0.82 * on); ctx.restore(); }
  }, 0.01);

  // ============================================================ 그린 증서 (VOC 주식 사진을 못 받았을 때)
  RAW('mc_cert', (ctx, it, k, age) => {
    const W = it.w || 1100, H = it.h || 720, r = M.rng(5);
    ctx.save(); ctx.rotate(it.rot || -0.02);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18; box(ctx, -W / 2, -H / 2, W, H, 6, '#efe2bf'); ctx.restore();
    ctx.strokeStyle = '#6a4a1a'; ctx.lineWidth = 6; ctx.strokeRect(-W / 2 + 30, -H / 2 + 30, W - 60, H - 60); ctx.lineWidth = 2; ctx.strokeRect(-W / 2 + 46, -H / 2 + 46, W - 92, H - 92);
    rosette(ctx, -W / 2 + 150, H / 2 - 150, 80, 6, age * 0.1, '#6a4a1a', 0.6);
    T(ctx, it.head || 'AANDEEL', -60, -H / 2 + 110, 72, '#3a2408', { font: SERIF, tag: 'mc_cert' });
    ctx.strokeStyle = 'rgba(40,26,8,0.75)'; ctx.lineWidth = 3;
    for (let l = 0; l < 7; l++) { const y = -H / 2 + 220 + l * 56, x1 = W / 2 - 90 - (l === 6 ? 300 : r() * 80); ctx.beginPath(); ctx.moveTo(-W / 2 + 90, y);
      for (let x = -W / 2 + 90; x < x1; x += 14) ctx.lineTo(x, y + Math.sin(x * 0.3 + l) * 6 + (r() - 0.5) * 6); ctx.stroke(); }
    ctx.beginPath(); ctx.arc(W / 2 - 160, H / 2 - 130, 56, 0, TAU); ctx.fillStyle = '#a8282a'; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = '#6a1418'; ctx.stroke();
    if (it.year) T(ctx, it.year, W / 2 - 130, -H / 2 + 110, 56, '#3a2408', { font: SERIF, tag: 'mc_cert' });
    ctx.restore();
    if (M.RECA) { const m = ctx.getTransform(); M.RECA.push({ k: 'm', t: 'mc_cert', b: [m.e - W / 2, m.f - H / 2, m.e + W / 2, m.f + H / 2].map(Math.round) }); }
  }, 0.01);
})();
