// scenes/paper_ponzi.js — 실사 다큐(cine) 시안 '폰지' 전용 조각 (X.D.ponzi_*)
//   ponzi_queue : 1920년 7월 26일 줄 (재구성 지도) — 시청 별관부터 시티 홀 애비뉴·스쿨 스트리트를 지나 나일스 빌딩까지 네 명씩 늘어선 줄이
//                 사무실 문에서부터 뒤로 자라남 (k 0→1). 축척은 무시한 그림
//   ponzi_coupon: 국제 반신 우표권(우편 쿠폰) 그림 — 만국우편연합 문구·무늬 테두리·스페인 30센트·소인 (원본 사진이 아닌 재구성)
//   ponzi_flow  : 돈 흐름도 — 새로 온 사람 → 가운데(은행·폰지) → 먼저 온 사람에게 '이자'. 동전이 화살표를 따라 흐름
'use strict';
(() => {
  const X = M.PAPER, C = X.C;
  const seg = M.seg, eo = M.ease.outCubic;
  const WHITE = '#f1f2f4', DIM = '#9aa1ad', RED = '#e0383c';

  // ---------------------------------------------------------------- 줄 선 사람들 (재구성 지도)
  const ST = [                                                         // 길: [x0, y0, x1, y1, 폭, 이름, 이름 자리]
    [-1000, -200, 1000, -200, 76, '코트 스트리트', [-560, -210]],
    [-1000, 200, 1000, 200, 86, '스쿨 스트리트', [-470, 210]],
    [40, -200, 40, 200, 56, '시티 홀 애비뉴', null],
    [-760, -520, -760, 520, 80, '트레몬트 스트리트', null],
    [760, -520, 760, 520, 80, '워싱턴 스트리트', null],
  ];
  const PATH = [[245, 150], [245, 200], [40, 200], [40, -200], [-430, -200]];    // 사무실 문 → 스쿨 → 애비뉴 → 코트 → 별관 앞
  function pathPts(step) {
    const out = [];
    for (let i = 1; i < PATH.length; i++) {
      const [x0, y0] = PATH[i - 1], [x1, y1] = PATH[i], L = Math.hypot(x1 - x0, y1 - y0), n = Math.floor(L / step);
      for (let j = (i === 1 ? 0 : 1); j <= n; j++) out.push([x0 + (x1 - x0) * j / n, y0 + (y1 - y0) * j / n, (x1 - x0) / L, (y1 - y0) / L]);
    }
    return out;
  }
  let QROWS = null;
  X.D.ponzi_queue = (ctx, it, k, age) => {
    if (!QROWS) QROWS = pathPts(12);
    ctx.save();
    ctx.fillStyle = '#111317'; ctx.fillRect(-1100, -560, 2200, 1120);               // 블록(건물)
    ST.forEach(([x0, y0, x1, y1, w]) => {                                             // 길 (보도 테두리 + 찻길)
      ctx.lineCap = 'butt'; ctx.strokeStyle = '#3a3f49'; ctx.lineWidth = w + 10; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
      ctx.strokeStyle = '#262a31'; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    });
    const bld = (x0, y0, x1, y1, fill, line) => { ctx.fillStyle = fill; ctx.fillRect(x0, y0, x1 - x0, y1 - y0); ctx.strokeStyle = line; ctx.lineWidth = 2; ctx.strokeRect(x0, y0, x1 - x0, y1 - y0); };
    bld(-700, -150, -16, 142, '#1b1e24', '#4a505c');                                  // 옛 시청
    for (let i = 0; i < 6; i++) { ctx.fillStyle = 'rgba(255,255,255,0.035)'; ctx.fillRect(-680 + i * 112, -130, 70, 250); }
    bld(-700, -330, 300, -250, '#1b1e24', '#4a505c');                                 // 시청 별관
    bld(70, -150, 700, 142, '#16191e', '#343943');                                    // 이웃 블록
    const hk = seg(age, 0.3, 0.9);
    bld(120, 20, 420, 142, '#22262e', `rgba(224,56,60,${0.35 + 0.65 * hk})`);         // 나일스 빌딩
    ctx.lineWidth = 4; ctx.strokeStyle = `rgba(224,56,60,${hk})`; ctx.strokeRect(120, 20, 300, 122);
    ctx.restore();
    // 길 이름 (작게, 회색)
    ST.forEach(([x0, y0, x1, y1, w, name, at]) => {
      if (!at) return;
      X.text(ctx, name, at[0], at[1] + 14, { font: 'sans', size: 36, weight: 600, color: '#7d8593' });
    });
    X.text(ctx, '시티 홀 애비뉴', 100, -70, { font: 'sans', size: 36, weight: 600, color: '#7d8593', rot: -Math.PI / 2, alpha: 1 });
    // 줄: 문에서부터 뒤로 자라남, 네 명씩. 위에서 내려다본 1920년 여름 모자들 (밀짚 보터 3할 · 어두운 중절모 7할)
    const n = QROWS.length, shown = Math.floor(n * eo(Math.min(1, k)));
    const jf = Math.floor(age * 6);
    for (let i = 0; i < shown; i++) {
      const [x, y, dx, dy] = QROWS[i], pa = Math.min(1, (n * eo(Math.min(1, k)) - i) / 6);
      const r = M.rng(i * 31 + 7), r2 = M.rng(i * 17 + jf * 131);
      for (let c = 0; c < 4; c++) {
        const off = (c - 1.5) * 11, px = x - dy * off + (r() - 0.5) * 3 + (r2() - 0.5) * 1.4, py = y + dx * off + (r() - 0.5) * 3 + (r2() - 0.5) * 1.4;
        const straw = r() < 0.3, rad = (straw ? 5.6 : 5.0) * (0.55 + 0.45 * pa);
        ctx.globalAlpha = pa;
        ctx.fillStyle = 'rgba(0,0,0,0.45)'; ctx.beginPath(); ctx.arc(px + 1.5, py + 2, rad, 0, Math.PI * 2); ctx.fill();   // 그림자
        ctx.fillStyle = it.reverse && r() < 0.5 ? '#b3121f' : straw ? '#d9c79b' : ['#3b3a38', '#4d4236', '#2f3540', '#5b4c3a'][Math.floor(r() * 4)];
        ctx.beginPath(); ctx.arc(px, py, rad, 0, Math.PI * 2); ctx.fill();                                                   // 챙
        ctx.fillStyle = straw ? '#2b2620' : 'rgba(255,255,255,0.12)'; ctx.beginPath(); ctx.arc(px, py, rad * 0.55, 0, Math.PI * 2); ctx.fill();   // 띠·윗면
        if (straw) { ctx.fillStyle = '#e8d8ad'; ctx.beginPath(); ctx.arc(px, py, rad * 0.4, 0, Math.PI * 2); ctx.fill(); }
      }
    }
    ctx.globalAlpha = 1;
    // 이름표 (먼저 떠 있음: 반쪽 빔 방지) + 사무실 핀
    const la = seg(age, 0.0, 0.5);
    X.text(ctx, '시청 별관', -200, -272, { font: 'serif', size: 50, color: WHITE, alpha: la });
    X.text(ctx, '옛 보스턴 시청', -358, 14, { font: 'serif', size: 50, color: '#c9ccd3', alpha: la });
    X.text(ctx, '나일스 빌딩', 270, 70, { font: 'serif', size: 44, color: WHITE, alpha: la });
    X.text(ctx, it.reverse ? '돈을 돌려받으려는 줄' : '폰지의 사무실', 270, 122, { font: 'sans', size: 36, weight: 700, color: RED, alpha: la });
    const ta = seg(k, 0.85, 1);
    if (ta > 0) {
      X.text(ctx, '줄의 끝', -560, -128, { font: 'sans', size: 42, weight: 700, color: '#ffd84a', alpha: ta });
      ctx.save(); ctx.globalAlpha *= ta; ctx.strokeStyle = '#ffd84a'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-520, -160); ctx.lineTo(-450, -192); ctx.stroke(); ctx.restore();
    }
    X.text(ctx, '재구성 지도 · 축척 무시', 560, 330, { font: 'sans', size: 36, weight: 500, color: '#6c7380', alpha: la });
  };
  X.SELF.ponzi_queue = 5.0;

  // ---------------------------------------------------------------- 국제 반신 우표권 (재구성 그림)
  X.D.ponzi_coupon = (ctx, it) => {
    const w = it.w || 760, h = it.h || 480;
    X.shadowed(ctx, () => { ctx.fillStyle = '#e4dec4'; ctx.fillRect(-w / 2, -h / 2, w, h); }, { blur: 40, lift: 16, shadow: 'rgba(0,0,0,0.7)' });
    const tex = M.cached('pz-coupon-tex', 380, 240, (c) => {
      const r = M.rng(23); c.fillStyle = '#e4dec4'; c.fillRect(0, 0, 380, 240);
      for (let i = 0; i < 6000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(120,100,60,0.08)' : 'rgba(255,255,255,0.12)'; c.fillRect(r() * 380, r() * 240, 1, 1); }
    });
    ctx.drawImage(tex, -w / 2, -h / 2, w, h);
    const ink = '#2f4a63';
    ctx.save(); ctx.strokeStyle = 'rgba(47,74,99,0.55)'; ctx.lineWidth = 1.2;              // 무늬 테두리 (물결 여러 겹)
    for (let q = 0; q < 6; q++) {
      const inset = 18 + q * 4.5;
      ctx.beginPath();
      for (let s = 0; s <= 400; s++) {
        const u = s / 400, per = 2 * (w + h) - 16 * inset;
        let d = u * per, px, py;
        const W2 = w - 2 * inset, H2 = h - 2 * inset;
        if (d < W2) { px = -w / 2 + inset + d; py = -h / 2 + inset; } else if ((d -= W2) < H2) { px = w / 2 - inset; py = -h / 2 + inset + d; }
        else if ((d -= H2) < W2) { px = w / 2 - inset - d; py = h / 2 - inset; } else { d -= W2; px = -w / 2 + inset; py = h / 2 - inset - d; }
        const wv = Math.sin(u * Math.PI * 2 * 60 + q * 0.9) * 3;
        s ? ctx.lineTo(px + wv, py + wv) : ctx.moveTo(px + wv, py + wv);
      }
      ctx.closePath(); ctx.stroke();
    }
    ctx.restore();
    X.text(ctx, 'UNION POSTALE UNIVERSELLE', 0, -h / 2 + 90, { font: 'serif', size: 30, weight: 700, color: ink });
    X.text(ctx, 'COUPON-RÉPONSE', 70, -12, { font: 'serif', size: 56, weight: 800, color: ink, maxW: w - 300 });
    X.text(ctx, 'INTERNATIONAL', 70, 50, { font: 'serif', size: 44, weight: 800, color: ink, maxW: w - 320 });
    ctx.save(); ctx.translate(-w / 2 + 120, 20); ctx.strokeStyle = ink; ctx.lineWidth = 2.4;     // 지구 문양
    ctx.beginPath(); ctx.arc(0, 0, 64, 0, Math.PI * 2); ctx.stroke();
    [-0.6, 0, 0.6].forEach((a) => { ctx.beginPath(); ctx.ellipse(0, 0, 64 * Math.cos(a * 1.3) * 0.55 + 6, 64, 0, 0, Math.PI * 2); ctx.stroke(); });
    [-30, 0, 30].forEach((yy) => { ctx.beginPath(); ctx.moveTo(-Math.sqrt(64 * 64 - yy * yy), yy); ctx.lineTo(Math.sqrt(64 * 64 - yy * yy), yy); ctx.stroke(); });
    ctx.restore();
    ctx.fillStyle = 'rgba(47,74,99,0.32)';                                                    // 작은 글줄 (질감)
    for (let i = 0; i < 3; i++) ctx.fillRect(-w / 2 + 70, h / 2 - 112 + i * 22, w - 330 - (i === 2 ? 120 : 0), 7);
    if (it.price !== false) {                                                                 // 판 나라·값 (스페인 30센트)
      ctx.save(); ctx.translate(w / 2 - 118, h / 2 - 96); ctx.rotate(-0.04);
      ctx.strokeStyle = '#7a3b2e'; ctx.lineWidth = 3; ctx.strokeRect(-78, -50, 156, 100);
      X.text(ctx, it.country || 'ESPAÑA', 0, -10, { font: 'serif', size: 28, weight: 800, color: '#7a3b2e' });
      X.text(ctx, it.price || '30 cts', 0, 30, { font: 'serif', size: 32, weight: 800, color: '#7a3b2e' });
      ctx.restore();
    }
    if (it.postmark !== false) {                                                              // 소인
      ctx.save(); ctx.translate(w / 2 - 92, -h / 2 + 122); ctx.rotate(-0.35); ctx.globalAlpha *= 0.62;
      ctx.strokeStyle = '#5b3a78'; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(0, 0, 62, 0, Math.PI * 2); ctx.stroke();
      ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(0, 0, 46, 0, Math.PI * 2); ctx.stroke();
      X.text(ctx, it.pm || 'MADRID', 0, -6, { font: 'sans', size: 22, weight: 800, color: '#5b3a78' });
      X.text(ctx, it.pmd || '1919', 0, 22, { font: 'sans', size: 22, weight: 800, color: '#5b3a78' });
      ctx.restore();
    }
  };

  // ---------------------------------------------------------------- 판결문 지면 (재구성): 미국 연방대법원 Cunningham v. Brown, 265 U.S. 1 (1924)
  // 원문 문단을 타자처럼 깔고, it.hl = [[문장 번호, 시각(cue|초)], …] 순간 그 문장에 노란 형광펜이 낱말 차례로 칠해짐
  const OPINION = [
    'The litigation grows out of the remarkable criminal financial career of Charles Ponzi.',
    'In December, 1919, with a capital of $150, he began the business of borrowing money on his promissory notes.',
    'Within eight months he took in $9,582,000, for which he issued his notes for $14,374,000.',
    'He paid his agents a commission of 10 per cent.',
    'With the 50 per cent. promised to lenders, every loan paid in full with the profit would cost him 60 per cent.',
    'He was always insolvent, and became daily more so, the more his business succeeded.',
    'He made no investments of any kind, so that all the money he had at any time was solely the result of loans by his dupes.',
  ];
  let OPL = null;
  X.D.ponzi_opinion = (ctx, it, k, age, info) => {
    const w = it.w || 860, h = it.h || 760, fs = it.fs || 29, lh = fs * 1.5, pad = 56;
    X.shadowed(ctx, () => { ctx.fillStyle = '#efeadc'; ctx.fillRect(-w / 2, -h / 2, w, h); }, { blur: 40, lift: 14, shadow: 'rgba(0,0,0,0.7)' });
    const ink = '#2a2a2a';
    X.text(ctx, '265 U.S. 1 · OCTOBER TERM, 1923', 0, -h / 2 + 62, { font: 'serif', size: 24, weight: 700, color: '#555' });
    X.text(ctx, 'CUNNINGHAM v. BROWN.', 0, -h / 2 + 118, { font: 'serif', size: 40, weight: 800, color: ink });
    ctx.fillStyle = '#777'; ctx.fillRect(-w / 2 + pad, -h / 2 + 140, w - pad * 2, 1.5);
    X.text(ctx, 'MR. CHIEF JUSTICE TAFT delivered the opinion of the Court.', 0, -h / 2 + 182, { font: 'serif', size: 22, weight: 600, color: '#444' });
    ctx.save(); ctx.font = X.serifF(500, fs);
    const SENTS = it.sents || OPINION, okey = (it.sents ? it.sents.join('|') : 'base') + fs + w;
    if (!OPL || OPL.key !== okey) {                                   // 낱말 배치 (문단이 바뀔 때만)
      const maxW = w - pad * 2, words = [];
      let x = 0, line = 0;
      SENTS.forEach((sen, si) => sen.split(' ').forEach((wd) => {
        const ww = ctx.measureText(wd).width, sp = ctx.measureText(' ').width;
        if (x > 0 && x + ww > maxW) { x = 0; line++; }
        words.push({ wd, si, x, line, w: ww }); x += ww + sp;
      }));
      OPL = { key: okey, words };
    }
    const y0 = -h / 2 + 238, x0 = -w / 2 + pad;
    (it.hl || []).forEach(([si, at]) => {                             // 형광펜 (문장 낱말 차례로)
      const a = age - info.at(at); if (a <= 0) return;
      const ws = OPL.words.filter((q) => q.si === si), n = ws.length, kk = Math.min(1, a / 1.1) * n;
      ws.forEach((q, i) => {
        const f = Math.max(0, Math.min(1, kk - i)); if (f <= 0) return;
        ctx.fillStyle = 'rgba(255,216,74,0.6)'; ctx.fillRect(x0 + q.x - 3, y0 + q.line * lh - fs * 0.86, (q.w + 8) * f, fs * 1.12);
      });
    });
    ctx.fillStyle = ink; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
    OPL.words.forEach((q) => ctx.fillText(q.wd, x0 + q.x, y0 + q.line * lh));
    ctx.restore();
    X.text(ctx, '판결문 원문을 다시 짠 화면', w / 2 - 170, h / 2 - 26, { font: 'sans', size: 22, weight: 500, color: '#8a8478' });
  };

  // ---------------------------------------------------------------- 은행 도미노: 줄지어 선 은행 건물이 하나씩 쓰러짐 (it.names 이름들, it.t2 = 첫 번째가 넘어지는 시각, it.gap 간격)
  const bank = (ctx, w, h, name, crack) => {
    ctx.fillStyle = '#cfc8b8'; ctx.fillRect(-w / 2, -h, w, h);                                       // 몸통
    ctx.fillStyle = '#bdb5a3'; ctx.beginPath(); ctx.moveTo(-w / 2 - 12, -h); ctx.lineTo(0, -h - h * 0.28); ctx.lineTo(w / 2 + 12, -h); ctx.closePath(); ctx.fill();   // 지붕 삼각
    ctx.fillStyle = '#a69e8c'; ctx.fillRect(-w / 2 - 12, -h - 6, w + 24, 10); ctx.fillRect(-w / 2 - 8, -10, w + 16, 10);
    ctx.fillStyle = '#e6e0d2'; for (let i = 0; i < 4; i++) ctx.fillRect(-w / 2 + 12 + i * (w - 24) / 3.4, -h + 22, 12, h - 40);   // 기둥
    ctx.fillStyle = '#2a2622'; ctx.fillRect(-14, -46, 28, 36);                                         // 문
    if (crack) { ctx.strokeStyle = 'rgba(40,30,20,0.8)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(-w * 0.2, -h); ctx.lineTo(-w * 0.05, -h * 0.6); ctx.lineTo(-w * 0.18, -h * 0.35); ctx.lineTo(w * 0.05, -h * 0.1); ctx.stroke(); }
    X.text(ctx, name, 0, 44, { font: 'sans', size: 30, weight: 700, color: '#e9ecf1', maxW: w + 50 });
  };
  X.D.ponzi_banks = (ctx, it, k, age, info) => {
    const names = it.names || ['은행'], n = names.length, w = it.bw || 170, h = it.bh || 230, gap = it.gap || 0.35, sp = it.sp || 300;
    const t2 = it.t2 == null ? 1e9 : info.at(it.t2);
    ctx.fillStyle = 'rgba(255,255,255,0.15)'; ctx.fillRect(-((n - 1) * sp) / 2 - w, 2, (n - 1) * sp + w * 2, 3);       // 땅
    names.forEach((nm, i) => {
      const x = -((n - 1) * sp) / 2 + i * sp, a = age - t2 - i * gap, f = a > 0 ? Math.min(1, (a / 0.55) ** 2) : 0;
      const ang = f * Math.PI / 2 * (it.dir || 1);
      ctx.save(); ctx.globalAlpha *= seg(age, i * 0.08, i * 0.08 + 0.4);
      ctx.translate(x + (it.dir === -1 ? -w / 2 : w / 2), 0); ctx.rotate(ang); ctx.translate(-(it.dir === -1 ? -w / 2 : w / 2), 0);
      bank(ctx, w, h, nm, a > -0.3);
      ctx.restore();
      if (a > 0.45 && a < 1.6) X.dust(ctx, x + w * 0.8, -10, a - 0.45, { seed: 30 + i, power: 0.9 });
    });
  };
  X.SELF.ponzi_banks = 0.6;

  // ---------------------------------------------------------------- 서류 (다시 짠 화면): 1920년 서식 종이 + 타자 글줄 + 도장
  //   it.head 제목 · it.sub 작은 제목 · it.lines [글…] (k 동안 한 줄씩 타자) · it.stamp {s, at(cue|초), color, rot} · it.w/h
  X.D.ponzi_doc = (ctx, it, k, age, info) => {
    const w = it.w || 760, h = it.h || 900, pad = 60;
    X.shadowed(ctx, () => { ctx.fillStyle = '#ece6d6'; ctx.fillRect(-w / 2, -h / 2, w, h); }, { blur: 40, lift: 14, shadow: 'rgba(0,0,0,0.7)' });
    const tex = M.cached('pz-doc-tex', 380, 450, (c) => {
      const r = M.rng(91); c.fillStyle = '#ece6d6'; c.fillRect(0, 0, 380, 450);
      for (let i = 0; i < 9000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(110,90,60,0.07)' : 'rgba(255,255,255,0.1)'; c.fillRect(r() * 380, r() * 450, 1, 1); }
      const g = c.createRadialGradient(190, 225, 80, 190, 225, 300); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(120,90,40,0.18)'); c.fillStyle = g; c.fillRect(0, 0, 380, 450);
    });
    ctx.drawImage(tex, -w / 2, -h / 2, w, h);
    const ink = '#26231f';
    let y = -h / 2 + 90;
    if (it.head) { X.text(ctx, it.head, 0, y, { font: 'serif', size: it.hs || 42, weight: 800, color: ink, maxW: w - pad * 2 }); y += 26; }
    ctx.fillStyle = ink; ctx.fillRect(-w / 2 + pad, y, w - pad * 2, 3); y += 50;
    if (it.sub) { X.text(ctx, it.sub, 0, y, { font: 'serif', size: 28, weight: 600, color: '#4a453c', maxW: w - pad * 2 }); y += 62; }
    const lines = it.lines || [], nl = lines.length, per = (it.dur || 2.2) / Math.max(1, nl);
    lines.forEach((ln, i) => {
      const kk = Math.max(0, Math.min(1, (age - 0.2 - i * per) / per));
      if (kk <= 0) return;
      const big = ln.startsWith('!'), txt = big ? ln.slice(1) : ln;
      X.typed(ctx, txt, -w / 2 + pad, y, kk, { font: 'serif', size: big ? 46 : 32, weight: big ? 800 : 600, color: big ? '#7a1c16' : ink, align: 'left', maxW: w - pad * 2 });
      y += big ? 70 : 52;
    });
    if (it.stamp) {
      const st = it.stamp, a = age - info.at(st.at == null ? 1.5 : st.at);
      if (a > 0) {
        const e = Math.min(1, a / 0.18), sc = 1.8 - 0.8 * M.ease.outBack(e);
        ctx.save(); ctx.translate(st.x || 0, st.y || h * 0.2); ctx.rotate(st.rot == null ? -0.18 : st.rot); ctx.scale(sc, sc); ctx.globalAlpha *= Math.min(1, e * 2) * 0.88;
        ctx.strokeStyle = st.color || '#b3121f'; ctx.lineWidth = 9; ctx.font = X.sansF(900, st.size || 92);
        const tw = ctx.measureText(st.s).width; ctx.strokeRect(-tw / 2 - 30, -(st.size || 92) * 0.85, tw + 60, (st.size || 92) * 1.25);
        X.text(ctx, st.s, 0, (st.size || 92) * 0.12, { font: 'sans', size: st.size || 92, weight: 900, color: st.color || '#b3121f' });
        ctx.restore();
      }
    }
    X.text(ctx, it.note || '다시 짠 화면', w / 2 - 110, h / 2 - 24, { font: 'sans', size: 22, weight: 500, color: '#8a8478' });
  };
  X.SELF.ponzi_doc = 0.4;

  // ---------------------------------------------------------------- 쏟아지는 지폐 (배경 겹): 초록 지폐가 빙글 돌며 천천히 떨어짐. it.n 장수 · it.a 진하기
  const bill = (ctx, w, h, flip) => {
    ctx.fillStyle = flip ? '#cfd8c4' : '#b9c9a8'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.strokeStyle = '#4f6b45'; ctx.lineWidth = 2; ctx.strokeRect(-w / 2 + 4, -h / 2 + 4, w - 8, h - 8);
    ctx.fillStyle = '#5d7a52'; ctx.beginPath(); ctx.ellipse(0, 0, h * 0.28, h * 0.32, 0, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#4f6b45'; ctx.font = X.serifF(800, h * 0.26); ctx.textAlign = 'center'; ctx.fillText('100', -w * 0.34, -h * 0.16); ctx.fillText('100', w * 0.34, h * 0.32);
  };
  X.D.ponzi_bills = (ctx, it, k, age) => {
    const n = it.n || 26, r = M.rng(it.seed || 5), PW = X.L.P.w, PH = X.L.P.h;
    ctx.save(); ctx.globalAlpha *= (it.a == null ? 0.85 : it.a) * Math.min(1, age / 0.6);
    for (let i = 0; i < n; i++) {
      const x0 = r() * PW, sp = 60 + r() * 90, ph = r() * 10, sz = 0.6 + r() * 0.7, y = ((age * sp + r() * (PH + 300)) % (PH + 300)) - 150;
      const x = x0 + Math.sin(age * 0.9 + ph) * 60, flip = Math.cos(age * (1.5 + r()) + ph);
      ctx.save(); ctx.translate(x - PW / 2, y - PH / 2); ctx.rotate(Math.sin(age * 0.7 + ph) * 0.8); ctx.scale(sz * Math.max(0.15, Math.abs(flip)), sz);
      bill(ctx, 150, 64, flip < 0); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.ponzi_bills = 0.6;

  // ---------------------------------------------------------------- 영업망 나무: 폰지 → 영업사원(10%) → 하위 사원(5%) → 투자자들. 층마다 차례로 펼쳐짐
  X.D.ponzi_tree = (ctx, it, k, age, info) => {
    const lv = it.levels || [['폰지', ''], ['영업사원', '10%'], ['하위 사원', '5%'], ['투자자', '']], gaps = [0, 3, 9, 18];
    const ys = [-300, -110, 70, 250], at = it.at || [0, 0.6, 1.2, 1.8];
    lv.forEach(([name, pct], L) => {
      const a = age - (typeof at[L] === 'number' ? at[L] : info.at(at[L])); if (a <= 0) return;
      const n = L === 0 ? 1 : gaps[L], e = eo(Math.min(1, a / 0.6)), span = Math.min(1500, 200 + n * 80);
      for (let i = 0; i < n; i++) {
        const x = n === 1 ? 0 : -span / 2 + (span * i) / (n - 1), y = ys[L];
        if (L > 0) {                                                    // 위층과 잇는 선
          const pn = L === 1 ? 1 : gaps[L - 1], pi = Math.floor((i * pn) / n), pspan = Math.min(1500, 200 + pn * 80);
          const px = pn === 1 ? 0 : -pspan / 2 + (pspan * pi) / (pn - 1);
          ctx.strokeStyle = `rgba(255,216,74,${0.55 * e})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(px, ys[L - 1] + 34); ctx.lineTo(px + (x - px) * e, ys[L - 1] + 34 + (y - 30 - ys[L - 1] - 34) * e); ctx.stroke();
        }
        ctx.save(); ctx.globalAlpha *= e; ctx.fillStyle = L === 0 ? '#b3121f' : L === 3 ? '#8b919c' : '#e9ecf1';
        const rr = L === 0 ? 30 : L === 3 ? 13 : 20;
        ctx.beginPath(); ctx.arc(x, y - rr * 0.7, rr * 0.62, 0, Math.PI * 2); ctx.fill();
        ctx.beginPath(); ctx.roundRect(x - rr * 0.8, y - rr * 0.1, rr * 1.6, rr * 1.4, rr * 0.5); ctx.fill(); ctx.restore();
      }
      X.text(ctx, name, -840, ys[L] + 16, { font: 'sans', size: 44, weight: 700, color: L === 0 ? '#ff8a8c' : '#e9ecf1', align: 'left', alpha: e });
      if (pct) X.text(ctx, pct, 820, ys[L] + 22, { font: 'serif', size: 72, weight: 800, color: '#ffd84a', alpha: e });
    });
  };
  X.SELF.ponzi_tree = 0.6;

  // ---------------------------------------------------------------- 돈 흐름도: 새로 온 사람 → 가운데 → 먼저 온 사람 (이자)
  const node = (ctx, x, y, w, h, title, sub, hot) => {
    X.shadowed(ctx, () => { ctx.fillStyle = hot ? '#2a1517' : '#1b1f27'; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 14); ctx.fill(); }, { blur: 30, lift: 8, shadow: 'rgba(0,0,0,0.6)' });
    ctx.strokeStyle = hot ? RED : '#4a515e'; ctx.lineWidth = hot ? 4 : 2.5; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 14); ctx.stroke();
    X.text(ctx, title, x, y + (sub ? -6 : 18), { font: 'serif', size: 54, color: WHITE, maxW: w - 40 });
    if (sub) X.text(ctx, sub, x, y + 52, { font: 'sans', size: 36, weight: 600, color: hot ? '#ff8a8c' : DIM, maxW: w - 40 });
  };
  const crowd = (ctx, x, y, n, col, a) => {
    ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = col;
    for (let i = 0; i < n; i++) {
      const cx = x + (i - (n - 1) / 2) * 46, cy = y + (i % 2) * 10;
      ctx.beginPath(); ctx.arc(cx, cy - 34, 15, 0, Math.PI * 2); ctx.fill();
      ctx.beginPath(); ctx.roundRect(cx - 19, cy - 14, 38, 46, 14); ctx.fill();
    }
    ctx.restore();
  };
  X.D.ponzi_flow = (ctx, it, k, age, info) => {
    const sp = it.sp || 620, a1 = it.only2 ? 1 : seg(age, 0, 0.5), a2 = it.t2 == null ? 0 : seg(age - (info.at(it.t2) || 0), 0, 0.5);
    const L = [-sp, 40], Cn = [0, 40], R = [sp, 40];
    if (!it.only2) {                                                  // only2: 앞 비트의 흐름도 위에 두 번째 화살표만 (같은 group)
      ctx.save(); ctx.globalAlpha *= a1;
      crowd(ctx, L[0], L[1] - 150, 4, '#cfd3da', 0.9);
      node(ctx, L[0], L[1] + 40, 460, 180, it.a || '새로 온 사람', it.as || '새 돈');
      node(ctx, Cn[0], Cn[1] + 40, 460, 200, it.b || '은행', it.bs || '', true);
      crowd(ctx, R[0], R[1] - 150, 4, '#cfd3da', 0.55);
      node(ctx, R[0], R[1] + 40, 460, 180, it.c || '먼저 온 사람', it.cs || '이자');
      ctx.restore();
    }
    // 화살표 + 흐르는 동전 (두 번째 화살표는 it.t2 부터)
    const arrow = (x0, x1, y, kk, lab) => {
      if (kk <= 0) return;
      const xe = x0 + (x1 - x0) * eo(kk);
      ctx.save(); ctx.strokeStyle = '#ffd84a'; ctx.lineWidth = 6; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(xe, y); ctx.stroke();
      if (kk > 0.9) { ctx.fillStyle = '#ffd84a'; ctx.beginPath(); ctx.moveTo(x1 + 4, y); ctx.lineTo(x1 - 22, y - 16); ctx.lineTo(x1 - 22, y + 16); ctx.closePath(); ctx.fill(); }
      if (kk >= 1) {
        for (let i = 0; i < 4; i++) {
          const u = ((age * 0.55 + i / 4) % 1), cx = x0 + (x1 - 30 - x0) * u;
          ctx.fillStyle = '#ffd84a'; ctx.globalAlpha = Math.sin(u * Math.PI);
          ctx.beginPath(); ctx.arc(cx, y, 13, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = '#7a5a00'; X.text(ctx, '$', cx, y + 8, { font: 'sans', size: 22, weight: 800, color: '#6b4f00' });
        }
        ctx.globalAlpha = 1;
      }
      if (lab) X.text(ctx, lab, (x0 + x1) / 2, y - 34, { font: 'sans', size: 38, weight: 700, color: '#ffd84a', alpha: seg(kk, 0.5, 1) });
      ctx.restore();
    };
    if (!it.only2) arrow(L[0] + 230, Cn[0] - 230, L[1] + 40, seg(age, 0.3, 1.1), it.la || '');
    const k2 = it.only2 ? seg(age, 0, 0.8) : a2 > 0 ? seg(age - (info.at(it.t2) || 0), 0, 0.8) : 0;
    arrow(Cn[0] + 230, R[0] - 230, R[1] + 40, k2, it.lb || '');
  };
  X.SELF.ponzi_flow = 1.0;
})();
