// scenes/paper_mint_sets.js — 지폐 판(look='mint') '장면 종류 13가지' (2026-11-14 사용자: "여전히 단순하다 → 더 다채롭게, 애니메이션 말고")
//   장면마다 다른 '돈과 기록에 관한 물건' 위에서 이야기가 펼쳐짐: 비트 vis.set 으로 바탕을 고름 (없으면 지금의 크림 증권 종이)
//     vault 어두운 금고(녹흑 증권 종이 + 금색) · poster 짙은 지폐 녹색 포스터 · desk 나무 책상(램프 빛) · felt 녹색 펠트 · map 옛 지도 바다 ·
//     board 어두운 거래소(전광판) · ledger 나무 책상(장부) · lighttable 사진 확인용 불빛 판 · backlit 빛에 비춘 종이 · photo 사진 화면 가득(검정) · loupe 종이 초근접
//   모든 바탕에 지폐 테두리 두 줄 + 미세 글자(채널의 얼굴)를 얹음. 바탕마다 잉크 테마(kits/paper.js THEMES)가 정해짐 → 글자·리본·자막 띠 색이 저절로 맞음.
//   조각(제 색을 그대로 씀 = 지폐 잉크로 바꾸지 않음, X.RAWC):
//     mint_raw 원래 사진·옛 영상(흑백·컬러, 판화 아님) · mint_print 흰 테 인화 사진 · mint_page 편지 한 장 · mint_card 줄 친 메모 카드 · mint_note 메모 쪽지 ·
//     mint_mtag 마닐라 꼬리표 · mint_pen 만년필 · mint_blotter 녹색 가죽 깔판 · mint_clipm 클립 · mint_map 옛 지도 · mint_ticket 차표 · mint_board 전광판 ·
//     mint_tape 시세 테이프 · mint_ledger 장부 · mint_cert 증서 · mint_contact 밀착 인화지 · mint_scrawl 빨간 유성 연필 · mint_lens 돋보기 ·
//     mint_loupe 문서 초근접(얕은 초점) · mint_rstamp 빨간 고무 도장 · mint_watermark 비침 무늬 · mint_grad 그늘 띠
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2;
  const ease = M.ease;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const PEN = '"NanumPen", "Gaegu", cursive', PIX = '"Galmuri", monospace', MONO = '"Coding", monospace', HAHM = '"Hahmlet", serif', SANS = '"Pretendard", sans-serif';
  const txt = (ctx, s, x, y, o) => X.text(ctx, s, x, y, { paper: true, ...o });   // 물건(카드·쪽지·증서·전광판) 위 글자: 겹침 검사(RECA)에 들어가고, 사진 띠는 안 붙음
  const rng = (s) => M.rng(s);

  // ---------------------------------------------------------------- 공용
  function noiseTex(key, w, h, a, seed, cols) {
    return M.cached('mset-noise-' + key, w, h, (c) => {
      const r = rng(seed);
      for (let i = 0; i < w * h / 9; i++) { c.fillStyle = cols[i % cols.length].replace('A', String(a * (0.4 + r() * 0.6))); c.fillRect(r() * w, r() * h, 1.4, 1.4); }
    });
  }
  function cropOf(img, W, H, z, fx, fy) {
    const iw = img.videoWidth || img.naturalWidth || img.width, ih = img.videoHeight || img.naturalHeight || img.height;
    const ir = iw / ih, r = W / H;
    let sw = iw, sh = ih;
    if (ir > r) sw = ih * r; else sh = iw / r;
    sw /= z; sh /= z;
    return [(iw - sw) * (fx == null ? 0.5 : fx), (ih - sh) * (fy == null ? 0.5 : fy), sw, sh];
  }
  function srcOf(it, age) {                                       // 그림 또는 옛 영상의 지금 프레임
    if (it.clip) {
      const cl = X.clips && X.clips[it.clip]; if (!cl) return null;
      const fi = it.frame != null ? it.frame : Math.min(cl.n - 1, Math.floor(Math.max(0, age) * cl.fps * (it.rate || 1)) % (it.loop ? cl.n : 1e9));
      return cl.get(Math.min(cl.n - 1, fi));
    }
    return X.imgs[it.img] || null;
  }
  function rec(ctx, w, h, kind) {                                  // 겹침 검사: 사진·서류 상자
    if (!M.RECA || ctx.globalAlpha <= 0.3) return;
    const m = ctx.getTransform(), q = [[-w / 2, -h / 2], [w / 2, h / 2]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
    M.RECA.push({ k: 'm', t: kind || 'mint_print', b: [Math.min(q[0][0], q[1][0]), Math.min(q[0][1], q[1][1]), Math.max(q[0][0], q[1][0]), Math.max(q[0][1], q[1][1])].map(Math.round) });
  }
  function shadowBox(ctx, x, y, w, h, o = {}) {                   // 책상 위 물건 그림자 (램프가 왼쪽 위)
    ctx.save(); ctx.shadowColor = `rgba(0,0,0,${o.a || 0.45})`; ctx.shadowBlur = o.blur || 34; ctx.shadowOffsetX = o.dx == null ? 8 : o.dx; ctx.shadowOffsetY = o.dy == null ? 16 : o.dy;
    ctx.fillStyle = o.fill || '#000'; ctx.fillRect(x, y, w, h); ctx.restore();
  }
  const MT = 'VALUE · TIME · RISK · INTEREST · CAPITAL · '.repeat(40);
  function frameOverlay(ctx, col, a = 1) {                         // 채널의 얼굴: 지폐 테두리 두 줄 + 미세 글자 (화면 좌표)
    const P = X.L.P;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.strokeStyle = `rgba(${col},0.34)`; ctx.lineWidth = 1.6; ctx.strokeRect(54, 54, P.w - 108, P.h - 108);
    ctx.strokeStyle = `rgba(${col},0.2)`; ctx.lineWidth = 0.9; ctx.strokeRect(62, 62, P.w - 124, P.h - 124);
    ctx.font = '600 11px "Hahmlet", serif'; ctx.fillStyle = `rgba(${col},0.42)`; ctx.textBaseline = 'middle';
    ctx.fillText(MT, 70, 47); ctx.fillText(MT, 70, P.h - 47);
    ctx.restore();
  }
  function lamp(ctx, x, y, a, warm = '255,205,140') {
    const P = X.L.P, g = ctx.createRadialGradient(P.w * x, P.h * y, 0, P.w * x, P.h * y, P.w * 0.62);
    g.addColorStop(0, `rgba(${warm},${a})`); g.addColorStop(1, `rgba(${warm},0)`);
    ctx.fillStyle = g; ctx.fillRect(0, 0, P.w, P.h);
  }
  function vig(ctx, a, r0 = 0.5) {                                   // 가장자리 그늘 (세로 화면도 맞게: 긴 변 기준 — 가로는 예전과 같음)
    const P = X.L.P, R = Math.max(P.w, P.h), g = ctx.createRadialGradient(P.w / 2, P.h * 0.48, R * 0.5625 * r0, P.w / 2, P.h / 2, R * 0.68);
    g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`);
    ctx.fillStyle = g; ctx.fillRect(0, 0, P.w, P.h);
  }

  // ---------------------------------------------------------------- 바탕 (화면 좌표, 카메라 밖)
  function woodTex() {
    const P = X.L.P;
    return M.cached('mset-wood', P.w, P.h, (c) => {
      const g = c.createLinearGradient(0, 0, 0, P.h); g.addColorStop(0, '#5e3c26'); g.addColorStop(1, '#3b2417');
      c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      const r = rng(17);
      for (let i = 0; i < 520; i++) {                               // 나뭇결: 가로로 길게 흐르는 물결선
        const y0 = r() * P.h, amp = 2 + r() * 7, fr = 0.002 + r() * 0.004, ph = r() * 6;
        c.strokeStyle = r() < 0.6 ? `rgba(30,16,8,${0.05 + r() * 0.12})` : `rgba(255,214,170,${0.025 + r() * 0.05})`;
        c.lineWidth = 0.6 + r() * 2.4; c.beginPath();
        for (let x = -10; x <= P.w + 10; x += 12) { const y = y0 + Math.sin(x * fr + ph) * amp + Math.sin(x * fr * 3.1 + ph) * amp * 0.3; x < 0 ? c.moveTo(x, y) : c.lineTo(x, y); }
        c.stroke();
      }
      for (let k = 0; k < 4; k++) {                                 // 옹이
        const x = r() * P.w, y = r() * P.h;
        for (let q = 0; q < 7; q++) { c.strokeStyle = `rgba(30,16,8,${0.12 - q * 0.012})`; c.lineWidth = 1.2; c.beginPath(); c.ellipse(x, y, 10 + q * 9, 4 + q * 3.5, 0, 0, TAU); c.stroke(); }
      }
      c.drawImage(noiseTex('wood', P.w, P.h, 0.08, 3, ['rgba(0,0,0,A)', 'rgba(255,230,200,A)']), 0, 0);
    });
  }
  function feltTex() {
    const P = X.L.P;
    return M.cached('mset-felt', P.w, P.h, (c) => {
      c.fillStyle = '#1f3d30'; c.fillRect(0, 0, P.w, P.h);
      const r = rng(23);
      for (let i = 0; i < 9000; i++) { const x = r() * P.w, y = r() * P.h, a = r() * TAU, l = 2 + r() * 5; c.strokeStyle = r() < 0.5 ? 'rgba(10,22,16,0.35)' : 'rgba(120,170,140,0.10)'; c.lineWidth = 0.7; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); c.stroke(); }
    });
  }
  function seaTex() {
    const P = X.L.P;
    return M.cached('mset-sea', P.w, P.h, (c) => {
      const g = c.createRadialGradient(P.w * 0.6, P.h * 0.4, 0, P.w * 0.6, P.h * 0.4, P.w * 0.75);
      g.addColorStop(0, '#bccec7'); g.addColorStop(1, '#91aaa4'); c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      c.strokeStyle = 'rgba(40,70,80,0.10)'; c.lineWidth = 1;
      for (let y = 0; y < P.h; y += 14) { c.beginPath(); c.moveTo(0, y); c.lineTo(P.w, y); c.stroke(); }
      c.drawImage(noiseTex('sea', P.w, P.h, 0.07, 5, ['rgba(40,60,60,A)', 'rgba(255,255,240,A)']), 0, 0);
    });
  }
  function posterTex(o) {
    const P = X.L.P, cx = (o && o.x) || 1360, cy = (o && o.y) || 560, R = (o && o.R) || 470;
    return M.cached(`mset-poster-${cx}-${cy}-${R}`, P.w, P.h, (c) => {
      const g = c.createRadialGradient(P.w * 0.7, P.h * 0.5, 0, P.w * 0.6, P.h * 0.5, P.w * 0.75);
      g.addColorStop(0, '#1d4a37'); g.addColorStop(1, '#0c271c'); c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      c.lineWidth = 1.1;
      for (let q = 0; q < 5; q++) { c.strokeStyle = 'rgba(60,122,92,0.55)'; X.rosette(c, cx, cy, R - q * 14, R / 34, 50 + q * 6, 3200, q * 0.03); }
      for (let q = 0; q < 3; q++) { c.strokeStyle = 'rgba(201,162,74,0.42)'; X.rosette(c, cx, cy, R * 0.53 - q * 10, R * 0.53 / 18, 30 + q * 4, 2200, q * 0.05); }
      c.drawImage(noiseTex('poster', P.w, P.h, 0.06, 7, ['rgba(0,0,0,A)', 'rgba(220,240,220,A)']), 0, 0);
    });
  }
  function lightTex() {
    const P = X.L.P;
    return M.cached('mset-lt', P.w, P.h, (c) => {
      const g = c.createRadialGradient(P.w / 2, P.h * 0.45, 0, P.w / 2, P.h * 0.45, P.w * 0.62);
      g.addColorStop(0, '#ffffff'); g.addColorStop(0.7, '#d6e2ea'); g.addColorStop(1, '#b6c6d0'); c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
    });
  }
  function backlitTex() {
    const P = X.L.P;
    return M.cached('mset-backlit', P.w, P.h, (c) => {
      const g = c.createRadialGradient(P.w * 0.5, P.h * 0.44, 0, P.w * 0.5, P.h * 0.44, P.w * 0.62);
      g.addColorStop(0, '#fffbf1'); g.addColorStop(0.55, '#f0e3c6'); g.addColorStop(1, '#cdb78c'); c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      const r = rng(31);
      for (let i = 0; i < 2200; i++) {                              // 빛에 비친 섬유 (뒤에서 비추면 진하게 보임)
        const x = r() * P.w, y = r() * P.h, a = r() * TAU, l = 8 + r() * 34;
        c.strokeStyle = `rgba(140,110,70,${0.06 + r() * 0.12})`; c.lineWidth = 0.8; c.beginPath(); c.moveTo(x, y);
        c.quadraticCurveTo(x + Math.cos(a + 1) * l * 0.5, y + Math.sin(a + 1) * l * 0.5, x + Math.cos(a) * l, y + Math.sin(a) * l); c.stroke();
      }
    });
  }
  function loupeTex() {
    const P = X.L.P;
    return M.cached('mset-loupe', P.w, P.h, (c) => {
      c.fillStyle = '#ece3cc'; c.fillRect(0, 0, P.w, P.h);
      c.drawImage(noiseTex('loupe', P.w, P.h, 0.10, 9, ['rgba(110,90,50,A)', 'rgba(255,255,250,A)']), 0, 0);
    });
  }
  function motes(ctx, t, col, n = 46, seed = 7, a0 = 0.16) {         // 바탕 위를 아주 천천히 떠도는 빛 먼지 (멈춰 보이지 않게, 2026-11-14)
    const P = X.L.P, r = rng(seed);
    ctx.save();
    for (let i = 0; i < n; i++) {
      const x0 = r() * P.w, y0 = r() * P.h, sp = 7 + r() * 16, ph = r() * 6.28, sz = 1.2 + r() * 2.8;
      const x = (x0 + Math.sin(t * 0.23 + ph) * 34 + t * 4) % P.w, y = ((y0 - t * sp) % P.h + P.h) % P.h;
      const a = a0 * (0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * 0.8 + ph)));
      ctx.fillStyle = `rgba(${col},${a})`; ctx.beginPath(); ctx.arc(x, y, sz, 0, TAU); ctx.fill();
    }
    ctx.restore();
  }
  X.mintMotes = motes;
  const SETS = {
    vault: { theme: 'vault', frame: false, bg(ctx, t) { X.background(ctx); X.mintLive(ctx, t); }, over(ctx, t) { motes(ctx, t, '232,200,120', 54, 11, 0.2); vig(ctx, 0.62, 0.42); } },
    poster: { theme: 'poster', col: '201,162,74', bg(ctx, t, b) { ctx.drawImage(posterTex(b.vis.poster), 0, 0); }, over(ctx, t) { motes(ctx, t, '232,210,150', 46, 13, 0.18); vig(ctx, 0.45); } },
    desk: { theme: 'desk', col: '232,211,168', bg(ctx) { ctx.drawImage(woodTex(), 0, 0); }, over(ctx, t) { lamp(ctx, 0.27, 0.16, 0.30 + 0.03 * Math.sin(t * 0.9)); motes(ctx, t, '255,226,180', 30, 17, 0.16); vig(ctx, 0.6, 0.4); } },
    ledger: { theme: 'desk', col: '232,211,168', bg(ctx) { ctx.drawImage(woodTex(), 0, 0); }, over(ctx, t) { lamp(ctx, 0.3, 0.12, 0.22 + 0.03 * Math.sin(t * 0.9)); motes(ctx, t, '255,226,180', 30, 19, 0.14); vig(ctx, 0.55, 0.42); } },
    felt: { theme: 'felt', col: '201,162,74', bg(ctx) { ctx.drawImage(feltTex(), 0, 0); }, over(ctx, t) { lamp(ctx, 0.38, 0.26, 0.28 + 0.03 * Math.sin(t * 0.9)); motes(ctx, t, '240,215,160', 40, 23, 0.16); vig(ctx, 0.62, 0.36); } },
    map: { theme: 'map', col: '42,58,64', bg(ctx) { ctx.drawImage(seaTex(), 0, 0); }, over(ctx) { vig(ctx, 0.28, 0.5); } },
    board: { theme: 'board', col: '201,162,74', bg(ctx) { ctx.fillStyle = '#0c0b0a'; ctx.fillRect(0, 0, X.L.P.w, X.L.P.h); }, over(ctx, t) { motes(ctx, t, '255,190,110', 30, 29, 0.12); vig(ctx, 0.5, 0.45); } },
    lighttable: { theme: 'lt', col: '51,66,74', bg(ctx) { ctx.drawImage(lightTex(), 0, 0); }, over() {} },
    backlit: { theme: 'backlit', col: '154,94,16', bg(ctx) { ctx.drawImage(backlitTex(), 0, 0); }, over(ctx) { vig(ctx, 0.18, 0.5); } },
    photo: { theme: 'archive', col: '236,228,207', bg(ctx) { ctx.fillStyle = '#0b0b0b'; ctx.fillRect(0, 0, X.L.P.w, X.L.P.h); }, over(ctx) { vig(ctx, 0.38, 0.42); } },
    color: { theme: 'archive', col: '236,228,207', bg(ctx) { ctx.fillStyle = '#0b0b0b'; ctx.fillRect(0, 0, X.L.P.w, X.L.P.h); }, over(ctx) { vig(ctx, 0.3, 0.45); } },
    loupe: { theme: 'green', col: '31,58,50', bg(ctx) { ctx.drawImage(loupeTex(), 0, 0); }, over(ctx) { vig(ctx, 0.3, 0.45); } },
  };
  X.MINTSET = SETS;
  X.setOf = (b) => (X.L.mint && b && b.vis && b.vis.set && SETS[b.vis.set]) || null;
  X.themeOf = (b) => (b.vis.theme || (X.setOf(b) && X.setOf(b).theme) || 'green');
  X.setBg = (ctx, t, b) => { const s = X.setOf(b); s.bg(ctx, t, b); };
  X.setOver = (ctx, t, b) => { const s = X.setOf(b); s.over(ctx, t, b); if (s.frame !== false) frameOverlay(ctx, s.col || '31,58,50', b.vis.frameA == null ? 1 : b.vis.frameA); };

  // ---------------------------------------------------------------- 진짜 사진·옛 영상 (판화 아님)
  RAW('mint_raw', (ctx, it, k, age) => {
    const im = srcOf(it, age); if (!im || !im.width) return;
    const w = it.w || 1980, h = it.h || 1120, kb = ease.inOutSine(seg(age, 0, it.kb || 9)), zz = it.zoom || [1.0, 1.06], z = M.lerp(zz[0], zz[1], kb);
    const [sx, sy, sw, sh] = cropOf(im, w, h, z, it.fx, it.fy);
    ctx.save(); if (it.fin) ctx.globalAlpha *= seg(age, 0, it.fin);
    ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    ctx.filter = it.grade || 'grayscale(1) contrast(1.06) brightness(0.96)';
    ctx.drawImage(im, sx, sy, sw, sh, -w / 2, -h / 2, w, h); ctx.filter = 'none';
    if (it.grain !== false) {                                         // 필름 결 (프레임마다 조금씩 어긋남)
      const nt = noiseTex('grain', 512, 512, 0.5, 13, ['rgba(0,0,0,A)', 'rgba(255,255,255,A)']), r = rng(Math.floor(age * 12) + 7);
      ctx.globalAlpha *= it.grainA || 0.16; const ox = -r() * 512, oy = -r() * 512;
      for (let x = -w / 2 + ox; x < w / 2; x += 512) for (let y = -h / 2 + oy; y < h / 2; y += 512) ctx.drawImage(nt, x, y);
      ctx.globalAlpha /= it.grainA || 0.16;
    }
    if (it.vig !== false) { const g = ctx.createRadialGradient(0, 0, Math.min(w, h) * 0.38, 0, 0, Math.max(w, h) * 0.66); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${it.vig || 0.5})`); ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h); }
    ctx.restore();
    if (it.media !== false) {
      rec(ctx, w, h, 'nx_cine');
      const m = ctx.getTransform(), q = [[-w / 2, -h / 2], [w / 2, h / 2]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
      X.MR.push([q[0][0], q[0][1], q[1][0], q[1][1]]);              // 사진 위에 얹는 글은 저절로 띠 (원본 기록 판 = 어두운 띠)
    }
  }, 0.01);

  // 흰 테 인화 사진 (책상·지도 위)
  RAW('mint_print', (ctx, it, k, age) => {
    const w = it.w || 500, h = it.h || 330, b = it.border == null ? 16 : it.border, bot = it.cap ? (it.bot || 56) : b;
    const W = w + b * 2, H = h + b + bot;
    shadowBox(ctx, -W / 2, -H / 2, W, H, { a: 0.5, blur: 30 });
    ctx.fillStyle = it.paper || '#f6f1e6'; ctx.fillRect(-W / 2, -H / 2, W, H);
    const im = srcOf(it, age);
    ctx.save(); ctx.beginPath(); ctx.rect(-W / 2 + b, -H / 2 + b, w, h); ctx.clip();
    if (im && im.width) {
      const kb = ease.inOutSine(seg(age, 0, 9)), z = M.lerp(1, it.kz || 1.04, kb), [sx, sy, sw, sh] = cropOf(im, w, h, z, it.fx, it.fy);
      ctx.filter = it.grade || 'none'; ctx.drawImage(im, sx, sy, sw, sh, -W / 2 + b, -H / 2 + b, w, h); ctx.filter = 'none';
    } else { ctx.fillStyle = '#888'; ctx.fillRect(-W / 2 + b, -H / 2 + b, w, h); }
    ctx.restore();
    ctx.save(); ctx.translate(0, -H / 2 + b + h / 2); rec(ctx, w, h); ctx.restore();
    if (it.cap) txt(ctx, it.cap, -W / 2 + b + 6, H / 2 - bot * 0.32, { css: PEN, weight: 400, size: it.capSize || 38, color: '#2b2b2b', align: 'left' });
  }, 0.01);

  // 편지 한 장 (다시 조판한 문서 그림을 종이 위에)
  RAW('mint_page', (ctx, it) => {
    const w = it.w || 700, h = it.h || 650, pad = it.pad || 36;
    shadowBox(ctx, -w / 2, -h / 2, w, h, { a: 0.42 });
    ctx.fillStyle = it.paper || '#f3ecdb'; ctx.fillRect(-w / 2, -h / 2, w, h);
    const im = it.img && X.imgs[it.img];
    let y = -h / 2 + pad;
    if (im && im.width) {
      const iw = w - pad * 2, ih = iw * im.height / im.width;
      ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.drawImage(im, -w / 2 + pad, y, iw, ih); ctx.restore();
      ctx.save(); ctx.translate(0, y + ih / 2); rec(ctx, iw, ih, 'nxh1_doc'); ctx.restore();
      y += ih + 34;
    }
    ctx.strokeStyle = 'rgba(60,60,55,0.32)'; ctx.setLineDash([3, 7]); ctx.lineWidth = 2;
    for (let i = 0; i < (it.lines == null ? 3 : it.lines); i++) { ctx.beginPath(); ctx.moveTo(-w / 2 + pad, y + i * 44); ctx.lineTo(-w / 2 + pad + (w - pad * 2) * (i === 2 ? 0.55 : 0.8), y + i * 44); ctx.stroke(); }
    ctx.setLineDash([]);
    if (it.pageno) { ctx.font = `600 22px ${MONO}`; ctx.fillStyle = '#7a7a72'; ctx.textAlign = 'right'; ctx.fillText(it.pageno, w / 2 - 28, h / 2 - 22); ctx.textAlign = 'left'; }
  }, 0.01);

  // 줄 친 메모 카드 (손글씨 줄 + ✗ ✓)
  RAW('mint_card', (ctx, it, k, age, info) => {
    const w = it.w || 520, h = it.h || 300, lh = it.lh || 54, sz = it.size || 46;
    shadowBox(ctx, -w / 2, -h / 2, w, h, { a: 0.4 });
    ctx.fillStyle = '#fbfaf3'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.strokeStyle = '#d97070'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2 + 46); ctx.lineTo(w / 2, -h / 2 + 46); ctx.stroke();
    ctx.strokeStyle = 'rgba(120,150,200,0.55)'; ctx.lineWidth = 1.4;
    for (let y = -h / 2 + 46 + lh; y < h / 2 - 4; y += lh) { ctx.beginPath(); ctx.moveTo(-w / 2, y); ctx.lineTo(w / 2, y); ctx.stroke(); }
    (it.lines || []).forEach((ln, i) => {
      const la = ln.t != null ? age - info.at(ln.t) : 1; if (la < 0) return;     // 줄마다 그 낱말에 맞춰 써짐
      const y = -h / 2 + 46 + lh * (i + 1) - 10;
      ctx.save(); ctx.globalAlpha *= Math.min(1, la / 0.25);
      const ls = ln.size || sz, hb = ln.font === 'hahm';            // 2026-12-08: 줄마다 크기(size)·굵은 명조(font:'hahm') — 전엔 카드 크기만 써서 핵심 줄도 작았음
      txt(ctx, ln.s, -w / 2 + 28, y, { css: hb ? HAHM : PEN, weight: hb ? 800 : 400, size: ls, color: ln.color || '#1d2a4a', align: 'left' });
      if (ln.mark) txt(ctx, ln.mark === 'x' ? '✗' : '✓', w / 2 - 40, y, { css: PEN, weight: 400, size: sz, color: ln.mark === 'x' ? '#c0392b' : '#2a7a3a' });
      ctx.restore();
    });
  }, 0.01);

  // 메모 쪽지 (미색 + 녹색 테)
  RAW('mint_note', (ctx, it, k, age, info) => {
    const w = it.w || 600, h = it.h || 250, pad = it.pad || 36;
    shadowBox(ctx, -w / 2, -h / 2, w, h, { a: 0.4, blur: 22, dy: 12 });
    ctx.fillStyle = it.paper || '#f6f0e2'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.strokeStyle = it.edge || '#1f3a32'; ctx.lineWidth = 2.5; ctx.strokeRect(-w / 2 + 1, -h / 2 + 1, w - 2, h - 2);
    let y = -h / 2 + pad;
    (it.lines || []).forEach((ln) => {
      const sz = ln.size || 40; y += sz * 1.05;
      const la = ln.t != null ? age - info.at(ln.t) : 1; if (la < 0) { y += sz * (ln.gap == null ? 0.42 : ln.gap); return; }
      txt(ctx, ln.s, -w / 2 + pad, y, { css: ln.font === 'mono' ? MONO : ln.font === 'pen' ? PEN : HAHM, weight: ln.weight || 700, size: sz, color: ln.color || '#1f3a32', align: 'left' });
      if (ln.strike) { ctx.font = `${ln.weight || 700} ${sz}px ${HAHM}`; const tw = ctx.measureText(ln.s.replace(/[*~_]/g, '')).width; ctx.strokeStyle = '#b0362a'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-w / 2 + pad - 6, y - sz * 0.3); ctx.lineTo(-w / 2 + pad + tw + 8, y - sz * 0.36); ctx.stroke(); }
      y += sz * (ln.gap == null ? 0.42 : ln.gap);
    });
  }, 0.01);

  // 마닐라 꼬리표 (구멍 + 끈)
  RAW('mint_mtag', (ctx, it) => {
    const w = it.w || 300, h = it.h || 170;
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 24; ctx.shadowOffsetX = 6; ctx.shadowOffsetY = 12;
    ctx.beginPath(); ctx.moveTo(-w / 2 + w * 0.14, -h / 2); ctx.lineTo(w / 2, -h / 2); ctx.lineTo(w / 2, h / 2); ctx.lineTo(-w / 2 + w * 0.14, h / 2); ctx.lineTo(-w / 2, 0); ctx.closePath();
    ctx.fillStyle = '#d8b87a'; ctx.fill(); ctx.restore();
    ctx.fillStyle = '#3e2618'; ctx.beginPath(); ctx.arc(-w / 2 + 30, 0, 11, 0, TAU); ctx.fill();
    ctx.strokeStyle = '#b89a60'; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(-w / 2 + 30, 0, 13, 0, TAU); ctx.stroke();
    if (it.string !== false) { ctx.strokeStyle = '#e8dcc0'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-w / 2 + 30, 0); ctx.bezierCurveTo(-w / 2 - 30, -20, -w / 2 - 60, -60, -w / 2 - 70, -110); ctx.stroke(); }
    txt(ctx, it.s, -w / 2 + 70, -2, { css: HAHM, weight: 800, size: it.size || 56, color: '#1f3a32', align: 'left' });
    if (it.sub) txt(ctx, it.sub, -w / 2 + 72, h * 0.32, { css: HAHM, weight: 700, size: it.subSize || 28, color: '#1f3a32', align: 'left' });
  }, 0.01);

  RAW('mint_pen', (ctx, it) => {                                    // 만년필
    const L = it.len || 560, r = 15;
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 18; ctx.shadowOffsetX = 6; ctx.shadowOffsetY = 14;
    const g = ctx.createLinearGradient(0, -r, 0, r); g.addColorStop(0, '#4a4a4a'); g.addColorStop(0.45, '#121212'); g.addColorStop(1, '#000');
    ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-L / 2, -r, L * 0.82, r * 2, r); ctx.fill(); ctx.restore();
    ctx.fillStyle = '#c9a24a'; ctx.fillRect(-L / 2 + L * 0.56, -r, 24, r * 2);
    ctx.fillStyle = '#c9a24a'; ctx.beginPath(); ctx.moveTo(L / 2 - L * 0.18, -r * 0.8); ctx.lineTo(L / 2, 0); ctx.lineTo(L / 2 - L * 0.18, r * 0.8); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#6a5020'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(L / 2 - L * 0.16, 0); ctx.lineTo(L / 2 - 4, 0); ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,0.22)'; ctx.beginPath(); ctx.roundRect(-L / 2 + 20, -r + 4, L * 0.4, 4, 2); ctx.fill();
  }, 0.01);

  RAW('mint_blotter', (ctx, it) => {                                // 녹색 가죽 깔판
    const w = it.w || 1230, h = it.h || 760, e = 24;
    shadowBox(ctx, -w / 2, -h / 2, w, h, { a: 0.5, blur: 40, dy: 20 });
    ctx.fillStyle = '#5c3520'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.fillStyle = '#2c4738'; ctx.fillRect(-w / 2 + e, -h / 2 + e, w - e * 2, h - e * 2);
    ctx.drawImage(noiseTex('blot', 600, 400, 0.18, 19, ['rgba(0,0,0,A)', 'rgba(200,230,200,A)']), -w / 2 + e, -h / 2 + e, w - e * 2, h - e * 2);
    ctx.strokeStyle = 'rgba(230,200,150,0.35)'; ctx.setLineDash([9, 7]); ctx.lineWidth = 2; ctx.strokeRect(-w / 2 + e + 12, -h / 2 + e + 12, w - e * 2 - 24, h - e * 2 - 24); ctx.setLineDash([]);
  }, 0.01);

  RAW('mint_clipm', (ctx) => {                                      // 클립
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 6; ctx.shadowOffsetX = 2; ctx.shadowOffsetY = 4;
    ctx.strokeStyle = '#b9bcc0'; ctx.lineWidth = 5; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(-10, -50); ctx.lineTo(-10, 30); ctx.arc(2, 30, 12, Math.PI, 0, true); ctx.lineTo(14, -40); ctx.arc(6, -40, 8, 0, Math.PI, true); ctx.lineTo(-2, 22); ctx.stroke(); ctx.restore();
  }, 0.01);

  // ---------------------------------------------------------------- 옛 지도 (해안선 = X.geo, 바다는 바탕 'map')
  RAW('mint_map', (ctx, it, k, age, info) => {
    const geo = X.geo && X.geo.c; if (!geo) return;
    const [L0, L1, B0, B1] = it.bounds, w = it.w || 1800, h = it.h || 900, cl = Math.cos((B0 + B1) / 2 * Math.PI / 180);
    const kx = w / ((L1 - L0) * cl), ky = kx;
    const P = (lon, lat) => [-w / 2 + (lon - L0) * cl * kx, -h / 2 + (B1 - lat) * ky];
    const key = `mset-map-${it.bounds.join()}-${w}-${h}`;
    const land = M.cached(key, w + 200, h + 200, (c) => {
      c.translate(w / 2 + 100, h / 2 + 100);
      const path = new Path2D();
      geo.forEach((co) => co.r.forEach((ring) => {
        if (!ring.some(([x, y]) => x > L0 - 4 && x < L1 + 4 && y > B0 - 4 && y < B1 + 4)) return;
        ring.forEach(([x, y], i) => { const [px, py] = P(x, y); i ? path.lineTo(px, py) : path.moveTo(px, py); }); path.closePath();
      }));
      for (let i = 4; i >= 0; i--) { c.strokeStyle = `rgba(40,70,85,${0.16 - i * 0.03})`; c.lineWidth = 10 + i * 14; c.stroke(path); }   // 바다 쪽 물결 선 (옛 지도 해안 표시)
      c.fillStyle = '#eadfbf'; c.fill(path);
      c.save(); c.clip(path); const r = rng(29);
      for (let i = 0; i < 26000; i++) { c.fillStyle = `rgba(90,70,40,${0.08 + r() * 0.16})`; c.fillRect(-w / 2 - 100 + r() * (w + 200), -h / 2 - 100 + r() * (h + 200), 1.6, 1.6); }
      c.restore();
      c.strokeStyle = '#3a3326'; c.lineWidth = 2.2; c.stroke(path);
    });
    ctx.drawImage(land, -w / 2 - 100, -h / 2 - 100);
    if (it.route) {                                                    // 기찻길: 굵은 침목 점선 + 빨간 선 (그려 나감)
      const pts = it.route.map(([lo, la]) => P(lo, la));
      const kk = it.rt ? ease.inOutSine(seg(age - info.at(it.rt[0]), 0, it.rt[1] || 1.6)) : 1;
      let tot = 0; for (let i = 1; i < pts.length; i++) tot += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
      const draw = (wd, col, dash) => {
        ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.lineCap = 'butt'; if (dash) ctx.setLineDash(dash);
        let left = tot * kk; ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
        for (let i = 1; i < pts.length && left > 0; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]), u = Math.min(1, left / d); ctx.lineTo(M.lerp(pts[i - 1][0], pts[i][0], u), M.lerp(pts[i - 1][1], pts[i][1], u)); left -= d; }
        ctx.stroke(); ctx.restore();
      };
      draw(14, '#3a3326', [2, 9]); draw(5, '#b0362a');
    }
    (it.cities || []).forEach((cy) => {
      const [x, y] = P(cy.lon, cy.lat);
      ctx.fillStyle = cy.big ? '#b0362a' : '#3a3326'; ctx.strokeStyle = '#f3ead2'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(x, y, cy.big ? 13 : 7, 0, TAU); ctx.fill(); ctx.stroke();
      if (cy.name) txt(ctx, cy.name, x + (cy.dx == null ? 22 : cy.dx), y + (cy.dy == null ? 12 : cy.dy), { css: HAHM, weight: cy.big ? 800 : 600, size: cy.size || (cy.big ? 44 : 28), color: cy.big ? '#1f2a26' : '#4a4a40', align: cy.align || 'left' });
      if (cy.sub) txt(ctx, cy.sub, x + (cy.sdx == null ? 22 : cy.sdx), y + (cy.sdy == null ? 50 : cy.sdy), { css: SANS, weight: 600, size: 26, color: '#4a4a40', align: cy.align || 'left' });
    });
    if (it.compass) {                                                  // 나침반 = 기요셰 장미
      const [x, y, R] = it.compass;
      ctx.save(); ctx.lineWidth = 1.3; for (let q = 0; q < 3; q++) { ctx.strokeStyle = 'rgba(44,62,70,0.7)'; X.rosette(ctx, x, y, R - q * 6, R / 20, 14 + q * 3, 1400, q * 0.05); } ctx.restore();
      txt(ctx, 'N', x, y - R - 18, { css: HAHM, weight: 700, size: 34, color: '#2c3e46' });
    }
  }, 0.01);

  RAW('mint_ticket', (ctx, it) => {                                 // 옛 차표 (연어색 판지 + 구멍 두 개)
    const w = it.w || 470, h = it.h || 210;
    shadowBox(ctx, -w / 2, -h / 2, w, h, { a: 0.4, blur: 20, dy: 12, fill: it.color || '#e9a985' });
    ctx.fillStyle = it.color || '#e9a985'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.strokeStyle = '#8a4a30'; ctx.setLineDash([6, 6]); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-w / 2 + 1, -h / 2); ctx.lineTo(-w / 2 + 1, h / 2); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = it.hole || '#a5bcb6'; [[w / 2 - 40, -h / 2 + 38], [w / 2 - 40, -h / 2 + 82]].forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 15, 0, TAU); ctx.fill(); });
    txt(ctx, it.top || '', -w / 2 + 30, -h / 2 + 46, { css: MONO, weight: 700, size: 22, color: '#6a2e1a', align: 'left' });
    txt(ctx, it.s || '', -w / 2 + 30, -h / 2 + 112, { css: HAHM, weight: 800, size: it.size || 46, color: '#3a1a10', align: 'left' });
    if (it.sub) txt(ctx, it.sub, -w / 2 + 30, -h / 2 + 172, { css: SANS, weight: 600, size: 26, color: '#6a2e1a', align: 'left' });
  }, 0.01);

  // ---------------------------------------------------------------- 전광판 · 시세 테이프
  RAW('mint_board', (ctx, it, k, age, info) => {
    const w = it.w || 1460, h = it.h || 640, f = 20;
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.7)'; ctx.shadowBlur = 60; ctx.shadowOffsetY = 30; ctx.fillStyle = '#2b2a27'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.restore();
    ctx.fillStyle = '#0b0b0a'; ctx.fillRect(-w / 2 + f, -h / 2 + f, w - f * 2, h - f * 2);
    const dots = M.cached('mset-led', 900, 600, (c) => { c.fillStyle = 'rgba(255,180,60,0.07)'; for (let x = 4; x < 900; x += 9) for (let y = 4; y < 600; y += 9) { c.beginPath(); c.arc(x, y, 1.3, 0, TAU); c.fill(); } });
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 + f, -h / 2 + f, w - f * 2, h - f * 2); ctx.clip();
    for (let x = -w / 2 + f; x < w / 2; x += 900) for (let y = -h / 2 + f; y < h / 2; y += 600) ctx.drawImage(dots, x, y);
    ctx.restore();
    (it.rows || []).forEach((rw, j) => {
      const ra = rw.t != null ? age - info.at(rw.t) : age; if (ra < 0) return;
      const on = ra > 0.24 ? 1 : (Math.floor(ra * 30) % 2 ? 0.25 : 0.9);  // 켜질 때 깜빡
      ctx.save(); ctx.globalAlpha *= on; ctx.shadowColor = rw.glow || 'rgba(255,160,40,0.75)'; ctx.shadowBlur = 14;
      txt(ctx, rw.s, rw.x, rw.y, { css: PIX, weight: 700, size: rw.size || 64, color: rw.color || '#ffd9a0', align: rw.align || 'left' });
      ctx.restore();
    });
    if (it.rule) { ctx.fillStyle = 'rgba(255,179,65,0.4)'; ctx.fillRect(it.rule[0], it.rule[1], it.rule[2], 3); }
    if (it.spark) {                                                    // 점 그래프 (모양만, 숫자 없음)
      const s = it.spark, sa = s.t != null ? age - info.at(s.t) : age; if (sa >= 0) {
        const n = s.pts.length, show = Math.floor(n * Math.min(1, sa / (s.draw || 1.4)));
        ctx.save(); ctx.shadowColor = s.glow || 'rgba(255,80,60,0.8)'; ctx.shadowBlur = 10; ctx.fillStyle = s.color || '#ff4d3d';
        for (let i = 0; i < show; i++) { const [u, v] = s.pts[i]; ctx.beginPath(); ctx.arc(s.x + u * s.w, s.y + v * s.h, s.r || 7, 0, TAU); ctx.fill(); }
        ctx.restore();
      }
    }
  }, 0.01);

  RAW('mint_tape', (ctx, it, k, age) => {
    const w = it.w || 2100, h = it.h || 70, s = (it.s || '') + '   ';
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 10;
    const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, '#f3ecd9'); g.addColorStop(1, '#ddd1b4'); ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    ctx.font = `700 ${it.size || 36}px ${MONO}`; ctx.fillStyle = it.color || '#4b2a6a'; ctx.textBaseline = 'middle';
    const tw = ctx.measureText(s).width, off = -((age * (it.speed || 60)) % tw);
    for (let x = -w / 2 + off; x < w / 2; x += tw) ctx.fillText(s, x, 2);
    ctx.restore();
  }, 0.01);

  // ---------------------------------------------------------------- 장부 (펼친 두 쪽)
  RAW('mint_ledger', (ctx, it, k, age, info) => {
    const w = it.w || 1660, h = it.h || 860, pw = (w - 40) / 2, top = 104, lh = it.lh || 54, sz = it.size || 46;
    shadowBox(ctx, -w / 2, -h / 2, w, h, { a: 0.55, blur: 40, dy: 20, fill: '#5a2a1c' });
    ctx.fillStyle = '#5a2a1c'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 10); ctx.fill();
    const rows = it.rows || [], split = it.split || Math.ceil(rows.length / 2);
    [0, 1].forEach((p) => {
      const x0 = -w / 2 + 20 + p * pw, y0 = -h / 2 + 14, ph = h - 28;
      ctx.fillStyle = '#eef0de'; ctx.fillRect(x0, y0, pw, ph);
      ctx.strokeStyle = 'rgba(60,130,90,0.45)'; ctx.lineWidth = 2;
      for (let y = y0 + top + 24; y < y0 + ph - 6; y += lh) { ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x0 + pw, y); ctx.stroke(); }
      ctx.strokeStyle = '#d07070'; ctx.lineWidth = 2; [110, 118].forEach((dx) => { ctx.beginPath(); ctx.moveTo(x0 + dx, y0); ctx.lineTo(x0 + dx, y0 + ph); ctx.stroke(); });
      const head = p === 0 ? it.title : it.title2;
      if (head) txt(ctx, head, x0 + 40, y0 + 66, { css: HAHM, weight: p === 0 ? 800 : 700, size: p === 0 ? 40 : 32, color: '#1f3a32', align: 'left' });
      rows.slice(p === 0 ? 0 : split, p === 0 ? split : rows.length).forEach((r, j) => {
        const y = y0 + top + 24 + lh * (j + 1) - 10, red = !!r[3], ra = r[4] != null ? age - info.at(r[4]) : 1; if (ra < 0) return;
        txt(ctx, String(r[0]), x0 + 26, y, { css: PEN, weight: 400, size: sz, color: '#1d2a4a', align: 'left' });
        txt(ctx, r[1], x0 + 150, y, { css: PEN, weight: 400, size: sz, color: red ? '#c0392b' : '#1d2a4a', align: 'left' });
        if (r[2]) txt(ctx, r[2] === 'x' ? '✗' : '✓', x0 + pw - 70, y, { css: PEN, weight: 400, size: sz, color: r[2] === 'x' ? '#c0392b' : '#2a7a3a' });
      });
    });
    const gx = -w / 2 + 20 + pw, g = ctx.createLinearGradient(gx - 60, 0, gx + 60, 0);   // 가운데 접힌 그늘
    g.addColorStop(0, 'rgba(60,40,20,0)'); g.addColorStop(0.45, 'rgba(60,40,20,0.3)'); g.addColorStop(0.5, 'rgba(60,40,20,0.4)'); g.addColorStop(0.55, 'rgba(60,40,20,0.3)'); g.addColorStop(1, 'rgba(60,40,20,0)');
    ctx.fillStyle = g; ctx.fillRect(gx - 60, -h / 2 + 14, 120, h - 28);
    if (it.ring) { const [x, y, r] = it.ring; ctx.strokeStyle = 'rgba(110,70,30,0.16)'; ctx.lineWidth = 12; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.stroke(); }
  }, 0.01);

  RAW('mint_rstamp', (ctx, it, k, age) => {                         // 빨간 고무 도장 (쾅 = 조각 enter slam)
    const sz = it.size || 46, col = it.color || '#c0392b';
    ctx.font = `800 ${sz}px ${HAHM}`; const tw = ctx.measureText(it.s || '').width, w = tw + sz * 0.9, h = sz * 1.5;
    ctx.save(); ctx.globalAlpha *= it.a || 0.9;
    ctx.fillStyle = it.back || 'rgba(238,240,222,0.55)'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 8); ctx.fill();
    ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 8); ctx.stroke();
    txt(ctx, it.s || '', 0, sz * 0.36, { css: HAHM, weight: 800, size: sz, color: col });
    ctx.restore();
  }, 0.01);

  // ---------------------------------------------------------------- 증서 (기요셰 테두리 + 큰 숫자)
  RAW('mint_cert', (ctx, it) => {
    const w = it.w || 500, h = it.h || 330, col = it.color || '#b5642a';
    shadowBox(ctx, -w / 2, -h / 2, w, h, { a: 0.5 });
    ctx.fillStyle = it.paper || '#f4ead6'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.strokeRect(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20);
    ctx.lineWidth = 1.5; ctx.strokeRect(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40);
    ctx.save(); ctx.globalAlpha *= 0.45; ctx.lineWidth = 0.9; ctx.strokeStyle = col;
    for (let q = 0; q < 3; q++) X.rosette(ctx, -w / 2 + h * 0.36, 0, h * 0.34 - q * 7, h * 0.34 / 16, 18 + q * 4, 1300, q * 0.06);
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => X.rosette(ctx, sx * (w / 2 - 30), sy * (h / 2 - 30), 18, 6, 10, 240, 0));
    ctx.restore();
    if (it.top) txt(ctx, it.top, -w / 2 + 44, -h / 2 + 62, { css: MONO, weight: 700, size: 24, color: col, align: 'left' });
    if (it.s) txt(ctx, it.s, -w / 2 + 40, (it.top ? 34 : 20), { css: HAHM, weight: 800, size: it.size || 110, color: it.ink || col, align: 'left', maxW: w - 80 });
    if (it.sub) txt(ctx, it.sub, -w / 2 + 44, h / 2 - 44, { css: SANS, weight: 600, size: 28, color: it.ink || col, align: 'left' });
  }, 0.01);

  // ---------------------------------------------------------------- 밀착 인화지 (필름 칸 + 구멍 + 가장자리 글자)
  RAW('mint_contact', (ctx, it, k, age) => {
    const cols = it.cols || 3, cw = it.cw || 430, chh = it.ch || 290, gx = it.gx || 30, gy = it.gy || 70;
    const fr = it.frames || [], rows = Math.ceil(fr.length / cols);
    const w = cols * cw + (cols + 1) * gx, h = rows * chh + (rows + 1) * gy;
    shadowBox(ctx, -w / 2, -h / 2, w, h, { a: 0.4, blur: 30, fill: '#0d0d0d' });
    ctx.fillStyle = '#0d0d0d'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.fillStyle = 'rgba(230,238,243,0.85)';
    for (let r = 0; r <= rows; r++) { const y = -h / 2 + r * (chh + gy) + gy * 0.32; for (let x = -w / 2 + 20; x < w / 2 - 20; x += 34) { ctx.beginPath(); ctx.roundRect(x, y, 18, 12, 3); ctx.fill(); } }
    fr.forEach((f, i) => {
      const x = -w / 2 + gx + (i % cols) * (cw + gx), y = -h / 2 + gy + Math.floor(i / cols) * (chh + gy);
      const im = srcOf(f, age);
      ctx.save(); ctx.beginPath(); ctx.rect(x, y, cw, chh); ctx.clip(); ctx.fillStyle = '#222'; ctx.fillRect(x, y, cw, chh);
      if (im && im.width) { const [sx, sy, sw, sh] = cropOf(im, cw, chh, f.z || 1.0, f.fx, f.fy); ctx.filter = 'grayscale(1) contrast(1.05)'; ctx.drawImage(im, sx, sy, sw, sh, x, y, cw, chh); ctx.filter = 'none'; }
      ctx.restore();
      ctx.save(); ctx.translate(x + cw / 2, y + chh / 2); rec(ctx, cw, chh); ctx.restore();
      ctx.font = `700 15px ${MONO}`; ctx.fillStyle = '#d98a3a'; ctx.fillText(`SAFETY FILM ▸ ${(it.n0 || 12) + i}A`, x, y + chh + 20);
    });
  }, 0.01);

  // 빨간 유성 연필 (타원을 그려 나감 · 손글씨)
  RAW('mint_scrawl', (ctx, it, k, age) => {
    const col = it.color || '#d8281a', kk = ease.outCubic(seg(age, 0, it.draw || 0.7));
    if (it.mode === 'text') { ctx.save(); ctx.globalAlpha *= Math.min(1, kk * 1.6); txt(ctx, it.s, 0, 0, { css: PEN, weight: 400, size: it.size || 50, color: col, align: it.align || 'left' }); ctx.restore(); return; }
    const rx = it.rx || 240, ry = it.ry || 170, r = rng(it.seed || 3);
    ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = it.width || 9; ctx.lineCap = 'round'; ctx.globalAlpha *= 0.92;
    ctx.beginPath(); const n = 80, a0 = -1.9, span = TAU * 1.07 * kk;
    for (let i = 0; i <= n; i++) { const a = a0 + span * i / n, j = 1 + (r() - 0.5) * 0.02; const x = Math.cos(a) * rx * j, y = Math.sin(a) * ry * j; i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
    ctx.stroke(); ctx.restore();
  }, 0.7);

  // 돋보기: 그림의 한 곳을 둥글게 크게 (img|clip, u·v = 그림 안 비율, span = 렌즈 지름에 보일 그림 폭 비율)
  RAW('mint_lens', (ctx, it, k, age) => {
    const R = it.r || 150, im = srcOf(it, age);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 40; ctx.shadowOffsetX = 10; ctx.shadowOffsetY = 26;
    ctx.fillStyle = '#111'; ctx.beginPath(); ctx.arc(0, 0, R + 24, 0, TAU); ctx.fill(); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.clip(); ctx.fillStyle = it.paper || '#ece3cc'; ctx.fillRect(-R, -R, R * 2, R * 2);
    if (im && im.width) {
      const iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height, sw = iw * (it.span || 0.25), sh = sw;
      ctx.filter = it.grade || 'none'; ctx.drawImage(im, iw * it.u - sw / 2, ih * it.v - sh / 2, sw, sh, -R, -R, R * 2, R * 2); ctx.filter = 'none';
    }
    const g = ctx.createRadialGradient(0, 0, R * 0.7, 0, 0, R); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.25)'); ctx.fillStyle = g; ctx.fillRect(-R, -R, R * 2, R * 2);
    ctx.restore();
    const ring = it.ring || 'brass';
    if (ring === 'brass') {
      ctx.strokeStyle = '#60421a'; ctx.lineWidth = 26; ctx.beginPath(); ctx.arc(0, 0, R + 13, 0, TAU); ctx.stroke();
      ctx.strokeStyle = '#cca658'; ctx.lineWidth = 8; ctx.beginPath(); ctx.arc(0, 0, R + 7, 0, TAU); ctx.stroke();
    } else { ctx.strokeStyle = '#1b1b1b'; ctx.lineWidth = 22; ctx.beginPath(); ctx.arc(0, 0, R + 11, 0, TAU); ctx.stroke(); ctx.strokeStyle = '#3a3a3a'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, R + 24, 0, TAU); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(255,255,255,0.4)'; ctx.lineWidth = 9; ctx.beginPath(); ctx.arc(0, 0, R - 26, 3.6, 4.3); ctx.stroke();
    ctx.save(); ctx.translate(0, 0); rec(ctx, R * 1.6, R * 1.6, 'mint_lens'); ctx.restore();
  }, 0.01);

  // 문서 초근접 (확대경 장면): 한 줄만 또렷, 위아래 흐림, 카메라가 글줄을 따라 옆으로
  let LT = null;
  RAW('mint_loupe', (ctx, it, k, age, info) => {
    const im = X.imgs[it.img]; if (!im || !im.width) return;
    const sc = it.scale || 2.2, iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height, W = Math.round(iw * sc), H = Math.round(ih * sc);
    const sharp = M.cached(`mset-lp-${it.img}-${sc}`, W, H, (c) => { c.drawImage(im, 0, 0, W, H); });
    const blur = M.cached(`mset-lpb-${it.img}-${sc}`, W, H, (c) => { c.filter = `blur(${it.blur || 10}px)`; c.drawImage(im, 0, 0, W, H); c.filter = 'none'; });
    const crawl = (it.crawl || 0) * ease.inOutSine(seg(age, 0, it.kb || 8));
    const ox = -W * it.u - crawl, oy = -H * it.v;                     // (u, v) 가 조각 중심에 옴
    const PW = it.w || 2000, PH = it.h || 1140, band = it.band || 90;
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.drawImage(sharp, ox, oy); ctx.restore();
    if (!LT) LT = document.createElement('canvas');
    if (LT.width !== PW || LT.height !== PH) { LT.width = PW; LT.height = PH; }
    const t2 = LT.getContext('2d'); t2.setTransform(1, 0, 0, 1, 0, 0); t2.clearRect(0, 0, PW, PH);
    t2.fillStyle = '#ece3cc'; t2.fillRect(0, 0, PW, PH); t2.globalCompositeOperation = 'multiply'; t2.drawImage(blur, ox + PW / 2, oy + PH / 2); t2.globalCompositeOperation = 'destination-in';
    const fy = PH / 2 + (it.fy || 0), g = t2.createLinearGradient(0, 0, 0, PH);
    const st = (y) => Math.min(1, Math.max(0, y / PH));
    g.addColorStop(0, 'rgba(0,0,0,1)'); g.addColorStop(st(fy - band - 240), 'rgba(0,0,0,1)'); g.addColorStop(st(fy - band), 'rgba(0,0,0,0)');
    g.addColorStop(st(fy + band), 'rgba(0,0,0,0)'); g.addColorStop(st(fy + band + 240), 'rgba(0,0,0,1)'); g.addColorStop(1, 'rgba(0,0,0,1)');
    t2.fillStyle = g; t2.fillRect(0, 0, PW, PH); t2.globalCompositeOperation = 'source-over';
    ctx.drawImage(LT, -PW / 2, -PH / 2);
    if (it.hl) {                                                       // 형광펜 (그림 비율 [u0, v0, u1, v1])
      const ha = it.hlt ? seg(age - info.at(it.hlt), 0, 0.5) : 1;
      if (ha > 0) { const [a, b, c2, d] = it.hl; ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(232,180,70,0.55)'; ctx.fillRect(ox + W * a - 8, oy + H * b - 6, (W * (c2 - a) + 14) * ha, H * (d - b) + 10); ctx.restore(); }
    }
    ctx.save(); ctx.translate(0, it.fy || 0); rec(ctx, PW * 0.9, band * 2, 'nxh1_doc'); ctx.restore();
  }, 0.01);

  // 비침 무늬 (빛에 비춘 종이에서 드러나는 워터마크)
  RAW('mint_watermark', (ctx, it, k, age) => {
    const im = X.imgs[it.img]; if (!im || !im.width) return;
    const w = it.w || 620, h = it.h || w * im.height / im.width, a = (it.a || 0.42) * ease.inOutSine(seg(age, 0, it.fin || 1.6));
    ctx.save(); ctx.globalAlpha *= a; ctx.globalCompositeOperation = 'multiply'; ctx.filter = 'grayscale(1) sepia(0.4) blur(1.6px) contrast(0.9)';
    ctx.drawImage(im, -w / 2, -h / 2, w, h); ctx.filter = 'none'; ctx.restore();
    ctx.save(); ctx.globalAlpha *= a * 0.6; ctx.globalCompositeOperation = 'screen'; ctx.filter = 'grayscale(1) invert(1) blur(5px)'; ctx.drawImage(im, -w / 2 + 3, -h / 2 + 3, w, h); ctx.filter = 'none'; ctx.restore();
  }, 1.6);

  // 그늘 띠 (컬러 사진 한쪽을 어둡게 — 글을 얹을 자리)
  RAW('mint_grad', (ctx, it) => {
    const w = it.w || 2000, h = it.h || 1140, dir = it.dir || 'right';
    const g = dir === 'right' ? ctx.createLinearGradient(-w / 2, 0, w / 2, 0) : dir === 'left' ? ctx.createLinearGradient(w / 2, 0, -w / 2, 0) : ctx.createLinearGradient(0, -h / 2, 0, h / 2);
    (it.stops || [[0.3, 'rgba(12,16,14,0)'], [0.52, 'rgba(12,16,14,0.78)'], [1, 'rgba(12,16,14,0.92)']]).forEach(([p, c]) => g.addColorStop(p, c));
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
  }, 0.01);
})();
