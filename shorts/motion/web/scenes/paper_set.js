// 사람 없는 세트 + 세트 속 화면 (2026-12-19 진짜 자료 도구)
// 인물 캐릭터를 뺀 뒤(사용자 "인물은 아예 빼버려야지") 장면의 무대 = 그린 장소, 주인공 = 그 속 화면에 나오는 진짜 사진·옛 영상.
// 화면 상자는 X.screen 으로 남겨 두어 다음 장면을 trans 'portal' 로 주면 그 화면 속으로 들어가 화면 가득이 됨('unportal' = 반대).
//
//   gr_set    {room: 'living'|'office'|'kitchen'|'bank', era: '1970'|'2026'|'1930', dim: 0~1(밤), clock: 시(9.5 = 9시 30분),
//              screen: {kind, img|clip, fx, fy, zoom:[a,b], grade, at:[u, v, wu](방 안 자리·너비, 0~1), on}, screens: [...]}
//              — 반드시 x=960, y=440 (화면 전체를 덮는 조각). 움직임: 시계 초침·블라인드 빛·커튼·흔들리는 전등·스탠드 빛.
//   gr_screen {kind: 'tv70'|'tv'|'window'|'frame'|'phone'|'monitor', w, img|clip, fx, fy, zoom, grade, sepia} — 세트 밖에 따로 세울 때
(() => {
  const X = M.PAPER, D = X.D;
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const OUT = '#20150c';
  const PAL = {
    1970: { wall: '#c98a3e', wall2: '#b5762f', pat: 'rgba(92,52,18,0.2)', floor: '#6b4426', floor2: '#59371d', wood: '#7a4a26', dark: '#2a1a10',
      fab: '#8c5a2b', fab2: '#6f8a3a', metal: '#bdb5a3', light: '255,196,120', tile: '#e8dcc0', tile2: '#d0a24a', marble: '#d8cdb8', brass: '#b8913a' },
    2026: { wall: '#d7dde2', wall2: '#c2cad1', pat: 'rgba(40,62,84,0.08)', floor: '#8c9298', floor2: '#7a8086', wood: '#a59f96', dark: '#1c2329',
      fab: '#3f566c', fab2: '#2e6e72', metal: '#e3e7ea', light: '205,232,255', tile: '#eef1f3', tile2: '#b9c6cf', marble: '#e6e8ea', brass: '#9aa6ae' },
    1930: { wall: '#b9a27c', wall2: '#a38a62', pat: 'rgba(62,40,18,0.16)', floor: '#5d4630', floor2: '#4c3826', wood: '#6a4a2c', dark: '#24180e',
      fab: '#6d5a44', fab2: '#5b4b3b', metal: '#9d9585', light: '255,214,150', tile: '#d9ccb0', tile2: '#a48a5a', marble: '#cfc4ae', brass: '#a8833a' },
  };
  const HZ = 0.7;                                                     // 벽과 바닥이 만나는 높이 (0~1)
  // 방마다 화면 자리 [u, v, 너비 u] 와 기본 화면 종류
  const SLOT = { living: { at: [0.7, 0.37, 0.3], kind: (e) => (e === '2026' ? 'tv' : 'tv70') }, office: { at: [0.27, 0.33, 0.3], kind: () => 'window' },
    kitchen: { at: [0.5, 0.29, 0.25], kind: () => 'window' }, bank: { at: [0.5, 0.27, 0.27], kind: () => 'frame' } };

  function rec(ctx, x0, y0, x1, y1, t) {                              // 겹침 검사(사진 상자) + 지폐 판 글자 띠 + portal 화면 상자
    const m = ctx.getTransform(), q = [[x0, y0], [x1, y1]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
    const b = [Math.min(q[0][0], q[1][0]), Math.min(q[0][1], q[1][1]), Math.max(q[0][0], q[1][0]), Math.max(q[0][1], q[1][1])].map(Math.round);
    if (M.RECA && ctx.globalAlpha > 0.3) M.RECA.push({ k: 'm', t: t || 'nx_cine', b });
    if (X.L.mint && X.MR) X.MR.push(b);
    X.screen(ctx, x0, y0, x1, y1);
  }
  function shape(ctx, fn, fill, lw) { ctx.beginPath(); fn(); ctx.fillStyle = fill; ctx.fill(); if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = OUT; ctx.stroke(); } }

  // ---------------------------------------------------------------- 움직이지 않는 방 (한 번 그려 두고 다시 씀)
  const CACHE = {};
  function wall(g, W, H, p, pat, seed) {
    g.fillStyle = pat === 'marble' ? p.marble : p.wall; g.fillRect(0, 0, W, H * HZ);
    const r = M.rng(seed);
    if (pat === 'stripe') { g.fillStyle = p.pat; for (let x = 0; x < W; x += 64) g.fillRect(x, 0, 22, H * HZ); }
    else if (pat === 'damask') { g.fillStyle = p.pat; for (let y = 30; y < H * HZ; y += 90) for (let x = (y / 90 % 2) * 60; x < W; x += 120) { g.beginPath(); g.moveTo(x, y - 26); g.lineTo(x + 16, y); g.lineTo(x, y + 26); g.lineTo(x - 16, y); g.closePath(); g.fill(); } }
    else if (pat === 'panel') { g.fillStyle = p.wall2; g.fillRect(0, H * 0.42, W, H * (HZ - 0.42)); g.strokeStyle = p.pat; g.lineWidth = 4; for (let x = 40; x < W; x += 230) g.strokeRect(x, H * 0.46, 190, H * (HZ - 0.5)); g.fillStyle = OUT; g.globalAlpha = 0.5; g.fillRect(0, H * 0.42 - 4, W, 8); g.globalAlpha = 1; }
    else if (pat === 'marble') { g.strokeStyle = 'rgba(90,80,70,0.18)'; for (let i = 0; i < 26; i++) { let x = r() * W, y = r() * H * HZ; g.lineWidth = 1 + r() * 2.5; g.beginPath(); g.moveTo(x, y); for (let j = 0; j < 8; j++) { x += 30 + r() * 70; y += (r() - 0.5) * 60; g.lineTo(x, y); } g.stroke(); } }
    for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(0,0,0,${0.03 * r()})`; g.fillRect(r() * W, r() * H * HZ, 2 + r() * 5, 2 + r() * 5); }   // 벽 결
  }
  function floor(g, W, H, p, kind) {
    const y0 = H * HZ; g.fillStyle = p.floor; g.fillRect(0, y0, W, H - y0);
    g.strokeStyle = p.floor2; g.lineWidth = 3;
    if (kind === 'tile') { for (let i = -12; i <= 12; i++) { g.beginPath(); g.moveTo(W / 2 + i * 90, y0); g.lineTo(W / 2 + i * 330, H); g.stroke(); } for (let k = 1; k < 6; k++) { const y = y0 + (H - y0) * Math.pow(k / 6, 1.6); g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); } }
    else for (let i = -14; i <= 14; i++) { g.beginPath(); g.moveTo(W / 2 + i * 70, y0); g.lineTo(W / 2 + i * 260, H); g.stroke(); }   // 마루 널 (가운데로 모임)
    g.fillStyle = p.dark; g.globalAlpha = 0.75; g.fillRect(0, y0 - 14, W, 16); g.globalAlpha = 1;            // 걸레받이
    const sh = g.createLinearGradient(0, y0, 0, y0 + 90); sh.addColorStop(0, 'rgba(0,0,0,0.28)'); sh.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = sh; g.fillRect(0, y0, W, 90);
  }
  function windowFrame(g, x, y, w, h, p) {                           // 빈 창(밖은 하늘) — 화면을 넣지 않을 때
    const sky = g.createLinearGradient(0, y, 0, y + h); sky.addColorStop(0, '#9cc0d8'); sky.addColorStop(1, '#e6dcc4'); g.fillStyle = sky; g.fillRect(x, y, w, h);
    g.fillStyle = p.wood; g.fillRect(x - 16, y - 16, w + 32, 16); g.fillRect(x - 16, y + h, w + 32, 22); g.fillRect(x - 16, y, 16, h); g.fillRect(x + w, y, 16, h);
    g.fillRect(x + w / 2 - 6, y, 12, h); g.fillRect(x, y + h / 2 - 6, w, 12); g.strokeStyle = OUT; g.lineWidth = 3; g.strokeRect(x - 16, y - 16, w + 32, h + 38);
  }
  function slotRect(name, W, H) { const [su, sv, sw] = SLOT[name].at, w = sw * W, h = w * 0.78; return [su * W - w / 2, sv * H - h / 2, w, h]; }   // 방 좌표(0~W)
  function slotWindow(g, name, W, H, p) { const [x, y, w, h] = slotRect(name, W, H); windowFrame(g, x, y, w, h, p); }
  function room(name, era, W, H) {
    const key = `${name}|${era}|${W}x${H}`; if (CACHE[key]) return CACHE[key];
    const S = 1.4, c = document.createElement('canvas'); c.width = Math.round(W * S); c.height = Math.round(H * S);
    const g = c.getContext('2d'); g.scale(S, S); const p = PAL[era] || PAL[1970], u = (v) => v * W, v = (q) => q * H;
    if (name === 'living') {
      wall(g, W, H, p, era === '2026' ? 'plain' : 'stripe', 3); floor(g, W, H, p, 'wood');
      shape(g, () => g.ellipse(u(0.46), v(0.9), u(0.3), v(0.07), 0, 0, Math.PI * 2), era === '2026' ? '#b7a98f' : '#9a4a2a', 0);   // 깔개
      windowFrame(g, u(0.07), v(0.12), u(0.2), v(0.36), p);
      shape(g, () => g.rect(u(0.56), v(0.6), u(0.28), v(0.13)), p.wood, 3);                                   // TV 받침장
      shape(g, () => g.rect(u(0.58), v(0.64), u(0.11), v(0.05)), p.dark, 0); shape(g, () => g.rect(u(0.71), v(0.64), u(0.11), v(0.05)), p.dark, 0);
      shape(g, () => { g.roundRect(u(-0.04), v(0.62), u(0.42), v(0.3), 30); }, p.fab, 4);                    // 소파 (앞, 왼쪽 아래가 화면 끝에 걸림)
      shape(g, () => { g.roundRect(u(-0.04), v(0.78), u(0.44), v(0.26), 24); }, p.fab2, 4);
      shape(g, () => { g.roundRect(u(0.33), v(0.7), u(0.07), v(0.32), 20); }, p.fab, 4);
      [0.06, 0.2].forEach((q) => shape(g, () => g.roundRect(u(q), v(0.66), u(0.12), v(0.14), 18), p.fab2, 3));
      shape(g, () => g.rect(u(0.455), v(0.2), 8, v(0.5)), p.dark, 0); shape(g, () => g.ellipse(u(0.458), v(0.7), 40, 10, 0, 0, Math.PI * 2), p.dark, 0);   // 스탠드 기둥
    } else if (name === 'office') {
      wall(g, W, H, p, 'panel', 5); floor(g, W, H, p, 'wood');
      slotWindow(g, 'office', W, H, p);
      shape(g, () => g.rect(u(0.5), v(0.25), u(0.22), v(0.46)), p.wood, 4);                                    // 책장 (책등 색은 고정 난수)
      { const r = M.rng(19); [0.27, 0.42, 0.57].forEach((y) => { let x = u(0.51); g.fillStyle = p.dark; g.fillRect(u(0.5), v(y + 0.13), u(0.22), 8);
        while (x < u(0.71) - 24) { const bw = 16 + r() * 22, bh = v(0.1) + r() * v(0.03); g.fillStyle = ['#7a2a1e', '#2f4a3a', '#c9a24a', '#3a4a6a', '#e3d9c2', '#5a3a2a'][Math.floor(r() * 6)];
          g.fillRect(x, v(y + 0.13) - bh, bw - 3, bh); g.strokeStyle = OUT; g.lineWidth = 1.5; g.strokeRect(x, v(y + 0.13) - bh, bw - 3, bh); x += bw; } }); }
      shape(g, () => g.rect(u(0.86), v(0.3), u(0.12), v(0.42)), p.metal, 4);                                  // 서류함
      [0.38, 0.52].forEach((q) => { shape(g, () => g.rect(u(0.875), v(q), u(0.09), v(0.12)), p.metal, 2); shape(g, () => g.rect(u(0.905), v(q + 0.04), u(0.03), 10), p.dark, 0); });
      shape(g, () => { g.moveTo(u(0.3), v(0.76)); g.lineTo(u(1.04), v(0.76)); g.lineTo(u(1.04), v(1.04)); g.lineTo(u(0.24), v(1.04)); g.closePath(); }, p.wood, 4);   // 책상 (앞)
      shape(g, () => g.rect(u(0.27), v(0.84), u(0.77), v(0.2)), p.dark, 0);
      g.save(); g.translate(u(0.5), v(0.8)); g.rotate(-0.06); shape(g, () => g.rect(-90, -26, 180, 46), '#f3efe4', 2); g.restore();          // 서류
      g.save(); g.translate(u(0.56), v(0.81)); g.rotate(0.1); shape(g, () => g.rect(-80, -22, 160, 40), '#ebe5d6', 2); g.restore();
      shape(g, () => g.ellipse(u(0.82), v(0.8), 46, 14, 0, 0, Math.PI * 2), p.dark, 2);                       // 스탠드 받침
      shape(g, () => g.rect(u(0.82) - 5, v(0.58), 10, v(0.22)), p.dark, 0);
    } else if (name === 'kitchen') {
      wall(g, W, H, p, era === '2026' ? 'plain' : 'damask', 7);
      g.fillStyle = p.tile; g.fillRect(0, v(0.44), W, v(HZ - 0.44));
      g.strokeStyle = p.tile2; g.lineWidth = 2; for (let x = 0; x < W; x += 44) { g.beginPath(); g.moveTo(x, v(0.44)); g.lineTo(x, v(HZ)); g.stroke(); } for (let y = v(0.44); y < v(HZ); y += 44) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
      floor(g, W, H, p, 'tile'); slotWindow(g, 'kitchen', W, H, p);
      shape(g, () => g.rect(u(-0.02), v(0.52), u(0.32), v(0.2)), p.wood, 4); shape(g, () => g.rect(u(0.68), v(0.52), u(0.18), v(0.2)), p.wood, 4);   // 조리대
      shape(g, () => g.rect(u(-0.02), v(0.5), u(0.32), 16), p.metal, 2); shape(g, () => g.rect(u(0.68), v(0.5), u(0.18), 16), p.metal, 2);
      shape(g, () => g.roundRect(u(0.87), v(0.16), u(0.14), v(0.56), 18), era === '2026' ? '#e9ecee' : '#d9c79a', 4);   // 냉장고
      shape(g, () => g.rect(u(0.885), v(0.3), 10, v(0.1)), p.metal, 0);
      shape(g, () => { g.moveTo(u(0.14), v(0.78)); g.lineTo(u(0.86), v(0.78)); g.lineTo(u(0.96), v(1.04)); g.lineTo(u(0.04), v(1.04)); g.closePath(); }, '#f2ede0', 4);   // 식탁보 (앞)
      g.save(); g.beginPath(); g.moveTo(u(0.14), v(0.78)); g.lineTo(u(0.86), v(0.78)); g.lineTo(u(0.96), v(1.04)); g.lineTo(u(0.04), v(1.04)); g.closePath(); g.clip();
      g.fillStyle = era === '2026' ? 'rgba(60,110,130,0.25)' : 'rgba(170,40,30,0.3)'; for (let x = 0; x < W; x += 60) g.fillRect(x, v(0.78), 30, v(0.3)); for (let y = v(0.78); y < H; y += 50) g.fillRect(0, y, W, 25); g.restore();
      [[0.34, -0.08], [0.39, 0.05], [0.37, 0.14]].forEach(([q, rt]) => { g.save(); g.translate(u(q), v(0.86)); g.rotate(rt); shape(g, () => g.rect(-80, -40, 160, 80), '#f7f3ea', 2);   // 청구서 봉투 더미
        g.strokeStyle = 'rgba(60,40,20,0.4)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-80, -40); g.lineTo(0, 6); g.lineTo(80, -40); g.stroke(); g.restore(); });
      shape(g, () => g.roundRect(u(0.66), v(0.8), 70, 80, 10), era === '2026' ? '#e8e6e0' : '#c96a3a', 3);      // 머그
      g.lineWidth = 8; g.strokeStyle = OUT; g.beginPath(); g.arc(u(0.66) + 78, v(0.8) + 40, 22, -1.2, 1.2); g.stroke();
    } else {                                                          // bank
      wall(g, W, H, p, 'marble', 11);
      floor(g, W, H, p, 'tile');
      [0.04, 0.96].forEach((q) => { shape(g, () => g.rect(u(q) - 60, v(-0.02), 120, v(HZ + 0.04)), p.marble, 4); [0.04, 0.66].forEach((y) => shape(g, () => g.rect(u(q) - 74, v(y), 148, 34), p.marble, 3)); });   // 기둥
      shape(g, () => g.rect(u(-0.02), v(0.58), u(1.04), v(0.46)), p.wood, 4);                                   // 창구 계산대
      shape(g, () => g.rect(u(-0.02), v(0.56), u(1.04), 22), p.marble, 3);
      [0.2, 0.8].forEach((q) => {                                     // 놋쇠 창살 창구 두 개 (가운데는 화면 자리)
        g.strokeStyle = p.brass; g.lineWidth = 7; for (let k = -4; k <= 4; k++) { g.beginPath(); g.moveTo(u(q) + k * 22, v(0.3)); g.lineTo(u(q) + k * 22, v(0.56)); g.stroke(); }
        g.beginPath(); g.arc(u(q), v(0.3), 92, Math.PI, 0); g.stroke(); g.lineWidth = 3; g.strokeStyle = OUT; g.strokeRect(u(q) - 96, v(0.3), 192, v(0.26)); });
      [0.25, 0.5, 0.75].forEach((q) => shape(g, () => g.rect(u(q) - 140, v(0.7), 280, v(0.24)), p.dark, 0));
      g.globalAlpha = 0.25; [0.25, 0.5, 0.75].forEach((q) => shape(g, () => g.rect(u(q) - 120, v(0.73), 240, v(0.18)), p.wood, 0)); g.globalAlpha = 1;
    }
    grain(g, W, H, era);                                              // 인쇄물 결: 칠한 벽·바닥이 평평한 빈 칸으로 보이지 않게 (4.1 빈 칸)
    CACHE[key] = c; return c;
  }
  let GRAIN = null;
  function grain(g, W, H, era) {                                      // 얼룩 무늬 두 겹(작은 결 4~8px + 큰 얼룩 15~30px)을 덮어 칠함 — 고정 난수라 매번 같음
    if (!GRAIN) {
      const mk = (n, seed) => { const c = document.createElement('canvas'); c.width = c.height = n; const x = c.getContext('2d'), im = x.createImageData(n, n), r = M.rng(seed);
        for (let i = 0; i < n * n; i++) { const v = 128 + (r() - 0.5) * 200; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; } x.putImageData(im, 0, 0); return c; };
      GRAIN = [mk(96, 31), mk(48, 37)];
    }
    g.save(); g.globalCompositeOperation = 'overlay'; g.imageSmoothingEnabled = true;
    [[GRAIN[0], 5, era === '2026' ? 0.16 : 0.22], [GRAIN[1], 22, era === '2026' ? 0.12 : 0.16]].forEach(([t, sc, a]) => {
      g.globalAlpha = a; const n = t.width * sc; for (let y = 0; y < H; y += n) for (let x = 0; x < W; x += n) g.drawImage(t, x, y, n, n); });
    g.restore();
  }

  // ---------------------------------------------------------------- 움직이는 소품
  function clock(ctx, x, y, r, hours, age, p) {
    shape(ctx, () => ctx.arc(x, y, r + 10, 0, Math.PI * 2), p.dark, 0); shape(ctx, () => ctx.arc(x, y, r, 0, Math.PI * 2), '#f4efe2', 3);
    ctx.strokeStyle = OUT; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; ctx.lineWidth = i % 3 ? 3 : 6; ctx.beginPath(); ctx.moveTo(x + Math.sin(a) * r * 0.78, y - Math.cos(a) * r * 0.78); ctx.lineTo(x + Math.sin(a) * r * 0.92, y - Math.cos(a) * r * 0.92); ctx.stroke(); }
    const h = hours + age / 3600, hand = (a, l, w, col) => { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.sin(a) * l, y - Math.cos(a) * l); ctx.stroke(); };
    hand(h / 12 * Math.PI * 2, r * 0.5, 9, OUT); hand((h % 1) * Math.PI * 2, r * 0.75, 6, OUT);
    hand(Math.floor(age * 1 + (hours * 3600) % 60) / 60 * Math.PI * 2, r * 0.82, 2.5, '#b2232f');              // 초침: 1초마다 똑딱
    shape(ctx, () => ctx.arc(x, y, 7, 0, Math.PI * 2), OUT, 0); ctx.lineCap = 'butt';
  }
  function pendant(ctx, x, top, len, age, p, on) {                    // 천장에 매달려 살짝 흔들리는 전등 + 아래로 퍼지는 빛
    const a = Math.sin(age * 1.1) * 0.035; ctx.save(); ctx.translate(x, top); ctx.rotate(a);
    ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, len); ctx.stroke();
    if (on) { ctx.save(); ctx.globalCompositeOperation = 'screen'; const g = ctx.createRadialGradient(0, len + 20, 10, 0, len + 260, 520);
      g.addColorStop(0, `rgba(${p.light},0.55)`); g.addColorStop(1, `rgba(${p.light},0)`); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-60, len + 30); ctx.lineTo(60, len + 30); ctx.lineTo(420, len + 900); ctx.lineTo(-420, len + 900); ctx.closePath(); ctx.fill(); ctx.restore(); }
    shape(ctx, () => { ctx.moveTo(-26, len); ctx.lineTo(26, len); ctx.lineTo(80, len + 62); ctx.lineTo(-80, len + 62); ctx.closePath(); }, p.dark === '#1c2329' ? '#2e3a44' : '#3f5a3a', 3);
    shape(ctx, () => ctx.ellipse(0, len + 64, 34, 12, 0, 0, Math.PI * 2), `rgb(${p.light})`, 0); ctx.restore();
  }
  function lampGlow(ctx, x, y, r, age, p, a) {
    ctx.save(); ctx.globalCompositeOperation = 'screen'; const k = a * (0.9 + 0.1 * Math.sin(age * 2.3) * Math.sin(age * 0.7));
    const g = ctx.createRadialGradient(x, y, 10, x, y, r); g.addColorStop(0, `rgba(${p.light},${0.6 * k})`); g.addColorStop(1, `rgba(${p.light},0)`);
    ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2); ctx.restore();
  }
  function blindsLight(ctx, W, H, x0, age, p) {                       // 블라인드 사이로 든 햇빛 줄무늬가 바닥·벽에 비스듬히 (해가 천천히 움직임)
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; const k = 0.75 + 0.25 * Math.sin(age * 0.37);
    ctx.fillStyle = `rgba(${p.light},${0.5 * k})`; const sh = age * 3;
    for (let i = 0; i < 9; i++) { const y = H * 0.55 + i * 34; ctx.beginPath(); ctx.moveTo(x0 + sh, y); ctx.lineTo(x0 + 560 + sh, y + 200); ctx.lineTo(x0 + 560 + sh, y + 214); ctx.lineTo(x0 + sh, y + 14); ctx.closePath(); ctx.fill(); }
    ctx.restore();
  }
  function curtains(ctx, x, y, w, h, age, col) {
    [-1, 1].forEach((sd) => { const cx = sd < 0 ? x - 30 : x + w + 30, sw = Math.sin(age * 0.8 + sd) * 10;
      shape(ctx, () => { ctx.moveTo(cx - 50, y - 40); ctx.lineTo(cx + 50, y - 40); for (let k = 0; k <= 8; k++) ctx.lineTo(cx + 50 + Math.sin(k * 1.3 + age) * 6 + sw * k / 8, y - 40 + (h + 90) * k / 8);
        for (let k = 8; k >= 0; k--) ctx.lineTo(cx - 50 + Math.sin(k * 1.3 + age + 1) * 6 + sw * k / 8, y - 40 + (h + 90) * k / 8); ctx.closePath(); }, col, 3);
      ctx.strokeStyle = 'rgba(0,0,0,0.18)'; ctx.lineWidth = 4; for (let j = -1; j <= 1; j++) { ctx.beginPath(); ctx.moveTo(cx + j * 22, y - 30); ctx.lineTo(cx + j * 22 + sw, y + h + 40); ctx.stroke(); } });
  }

  // ---------------------------------------------------------------- 화면 (사진·옛 영상이 들어가는 칸)
  function content(ctx, s, x, y, w, h, age, info) {
    const im = X.srcOf(s, age); ctx.fillStyle = '#0b0d0c'; ctx.fillRect(x, y, w, h);
    if (!im || !im.width) return;
    const z = M.lerp(...(s.zoom || [1.03, 1.12]), M.ease.inOutSine(clamp(age / 10)));   // 화면 속도 천천히 다가감 (멈춤 없음)
    const [a, b, c, d] = X.cropOf(im, w, h, z, s.fx, s.fy);
    ctx.save(); ctx.filter = s.grade || (s.sepia ? 'sepia(0.55) contrast(1.05)' : 'none'); ctx.drawImage(im, a, b, c, d, x, y, w, h); ctx.restore();
  }
  function glare(ctx, x, y, w, h, a) {
    const g = ctx.createLinearGradient(x, y, x + w * 0.7, y + h); g.addColorStop(0, `rgba(255,255,255,${a})`); g.addColorStop(0.45, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  }
  function screenAt(ctx, s, w, age, info, p) {                        // (0,0) 가운데에 너비 w 의 화면 하나
    const kind = s.kind || 'frame';
    if (kind === 'tv70') { D.vk_tv(ctx, { ...s, w, stand: s.stand !== false }, 0, age, info); return; }
    if (kind === 'window') {
      const h = w * 0.78, x = -w / 2, y = -h / 2; content(ctx, s, x, y, w, h, age, info);
      ctx.fillStyle = 'rgba(170,200,220,0.08)'; ctx.fillRect(x, y, w, h); glare(ctx, x, y, w, h, 0.16);
      rec(ctx, x, y, x + w, y + h);
      ctx.fillStyle = p.wood; ctx.fillRect(x - 20, y - 20, w + 40, 20); ctx.fillRect(x - 20, y + h, w + 40, 28); ctx.fillRect(x - 20, y, 20, h); ctx.fillRect(x + w, y, 20, h);
      ctx.fillRect(-6, y, 12, h); ctx.fillRect(x, -6, w, 12); ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.strokeRect(x - 20, y - 20, w + 40, h + 48);
      if (s.curtains !== false) curtains(ctx, x, y, w, h, age, s.curtain || (p === PAL[2026] ? '#c9d2d8' : '#b5562e'));
      return;
    }
    if (kind === 'frame') {
      const h = w * (s.tall ? 1.25 : 0.72), m = w * 0.07, x = -w / 2, y = -h / 2;
      ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12;
      const gd = ctx.createLinearGradient(x, y, x + w, y + h); gd.addColorStop(0, '#e0c070'); gd.addColorStop(0.5, '#8a6a24'); gd.addColorStop(1, '#d6b25a');
      ctx.fillStyle = s.black ? '#1a1612' : gd; ctx.fillRect(x - 22, y - 22, w + 44, h + 44); ctx.restore();
      ctx.fillStyle = '#efe8d6'; ctx.fillRect(x, y, w, h);
      content(ctx, { sepia: true, ...s }, x + m, y + m, w - 2 * m, h - 2 * m, age, info); glare(ctx, x, y, w, h, 0.12);
      rec(ctx, x + m, y + m, x + w - m, y + h - m); ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.strokeRect(x - 22, y - 22, w + 44, h + 44);
      return;
    }
    if (kind === 'phone') {
      const h = w * 2.05, x = -w / 2, y = -h / 2, b = w * 0.05;
      ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 16; shape(ctx, () => ctx.roundRect(x, y, w, h, w * 0.14), '#121416', 0); ctx.restore();
      ctx.save(); ctx.beginPath(); ctx.roundRect(x + b, y + b, w - 2 * b, h - 2 * b, w * 0.1); ctx.clip(); content(ctx, s, x + b, y + b, w - 2 * b, h - 2 * b, age, info); glare(ctx, x, y, w, h, 0.1); ctx.restore();
      rec(ctx, x + b, y + b, x + w - b, y + h - b); shape(ctx, () => ctx.roundRect(-w * 0.14, y + b + 10, w * 0.28, w * 0.07, w * 0.035), '#050607', 0);
      return;
    }
    // tv (요즘 납작한 TV) · monitor (컴퓨터 화면)
    const h = w * 0.5625, x = -w / 2, y = -h / 2, b = kind === 'monitor' ? w * 0.03 : w * 0.015;
    ctx.save(); ctx.globalCompositeOperation = 'screen'; const sp = ctx.createRadialGradient(0, 0, w * 0.2, 0, 0, w * 0.9); sp.addColorStop(0, 'rgba(140,190,255,0.16)'); sp.addColorStop(1, 'rgba(140,190,255,0)');
    ctx.fillStyle = sp; ctx.fillRect(-w, -w, w * 2, w * 2); ctx.restore();                       // 화면 빛이 벽에 번짐
    if (kind === 'monitor') { shape(ctx, () => ctx.rect(-w * 0.04, h / 2, w * 0.08, h * 0.32), '#2a2f34', 2); shape(ctx, () => ctx.roundRect(-w * 0.2, h / 2 + h * 0.3, w * 0.4, h * 0.07, 8), '#2a2f34', 2); }
    else if (s.stand) { shape(ctx, () => ctx.rect(-w * 0.03, h / 2, w * 0.06, h * 0.12), '#111', 0); shape(ctx, () => ctx.rect(-w * 0.18, h / 2 + h * 0.11, w * 0.36, h * 0.03), '#111', 0); }
    shape(ctx, () => ctx.roundRect(x - b, y - b, w + 2 * b, h + 2 * b, 8), kind === 'monitor' ? '#2a2f34' : '#0d0f11', 3);
    content(ctx, s, x, y, w, h, age, info); glare(ctx, x, y, w, h, 0.08); rec(ctx, x, y, x + w, y + h);
  }

  RAW('gr_screen', (ctx, it, k, age, info) => { screenAt(ctx, it, it.w || 600, age, info, PAL[it.era] || PAL[1970]); }, 0.01);

  RAW('gr_set', (ctx, it, k, age, info) => {
    const P = X.L.P, W = it.w || P.w + 140, H = it.h || P.h + 100, era = String(it.era || '1970'), p = PAL[era] || PAL[1970], name = it.room || 'living';
    const u = (q) => -W / 2 + q * W, v = (q) => -H / 2 + q * H;
    ctx.drawImage(room(name, era, W, H), -W / 2, -H / 2, W, H);
    const on = it.light !== false;
    if (name === 'living') { lampGlow(ctx, u(0.458), v(0.22), 460, age, p, on ? 1 : 0);
      shape(ctx, () => { ctx.moveTo(u(0.458) - 46, v(0.14)); ctx.lineTo(u(0.458) + 46, v(0.14)); ctx.lineTo(u(0.458) + 74, v(0.24)); ctx.lineTo(u(0.458) - 74, v(0.24)); ctx.closePath(); }, era === '2026' ? '#eef0f0' : '#f1d9a2', 3);
      curtains(ctx, u(0.07), v(0.12), W * 0.2, H * 0.36, age, era === '2026' ? '#c9d2d8' : '#a84d28'); clock(ctx, u(0.36), v(0.16), 44, it.clock || 8.2, age, p); }
    if (name === 'office') { blindsLight(ctx, W, H, u(0.18), age, p); clock(ctx, u(0.6), v(0.13), 46, it.clock || 10.4, age, p);
      lampGlow(ctx, u(0.8), v(0.6), 300, age, p, on ? 0.8 : 0);
      shape(ctx, () => { ctx.moveTo(u(0.82) - 5, v(0.58)); ctx.lineTo(u(0.79), v(0.55)); ctx.lineTo(u(0.75), v(0.6)); ctx.lineTo(u(0.79), v(0.63)); ctx.closePath(); }, '#3f5a3a', 3); }
    if (name === 'kitchen') { pendant(ctx, u(0.5), -H / 2 - 10, H * 0.14, age, p, on); clock(ctx, u(0.76), v(0.2), 46, it.clock || 7.3, age, p); }
    if (name === 'bank') { clock(ctx, u(0.8), v(0.14), 48, it.clock || 14.0, age, p); [0.12, 0.89].forEach((q, i) => pendant(ctx, u(q), -H / 2 - 10, H * 0.06, age + i * 1.7, p, on)); }
    if (it.dim) {                                                     // 밤: 방이 어두워지고 등불·화면만 빛남
      ctx.fillStyle = `rgba(8,10,16,${0.62 * it.dim})`; ctx.fillRect(-W / 2, -H / 2, W, H);
      if (on && name === 'living') lampGlow(ctx, u(0.458), v(0.22), 520, age, p, it.dim);
    }
    const scr = it.screens || (it.screen ? [it.screen] : []), sl = SLOT[name];
    scr.forEach((s) => {
      if (s.empty) return;
      const [su, sv, sw] = s.at || sl.at; ctx.save(); ctx.translate(u(su), v(sv));
      screenAt(ctx, { kind: sl.kind(era), stand: false, ...s }, sw * W, age, info, p); ctx.restore();
    });
    if (!scr.length && (name === 'office' || name === 'kitchen')) {   // 화면이 없으면 창밖은 하늘 (정지 화면이 아니게 구름이 흐름)
      const [x0, y0, w, h] = slotRect(name, W, H), x = x0 - W / 2, y = y0 - H / 2;
      ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); ctx.fillStyle = 'rgba(255,255,255,0.55)';
      for (let i = 0; i < 3; i++) { const cx = x + ((age * 12 + i * 220) % (w + 300)) - 150, cy = y + h * (0.2 + i * 0.12); ctx.beginPath(); ctx.ellipse(cx, cy, 90, 22, 0, 0, Math.PI * 2); ctx.fill(); }
      ctx.restore();
    }
  }, 0.01);
})();
