// kits/clean.js — S안 '요즘 쇼츠' 스타일 키트 (M.CL)
// 검은 배경 · 상단 고정 제목 2줄 · 가운데 그래프/숫자 · 하단 자막. 화려한 효과 대신 깔끔한 글자와 숫자 카운트.
// 글자 표시: *노랑* ~빨강~ ^파랑^ (자막·제목·라벨 어디서나)
'use strict';
M.CL = (() => {
  const W = M.W, H = M.H;
  const C = {
    bg: '#0b0b0e', card: '#16161c', card2: '#1d1d25', line: 'rgba(255,255,255,0.09)',
    text: '#ffffff', sub: '#b9b9c6', dim: '#7c7c8a',
    yel: '#ffd23a', red: '#ff4141', blue: '#58a0ff', green: '#35d686', orange: '#ff9a2e', purple: '#a77bff', pink: '#ff6aa8',
  };
  // 화면 배치 (쇼츠 버튼·제목 영역 피하기: 오른쪽 아래 x>950, 아래 y>1520)
  const L = {
    titleY: [330, 452], stage: { x: 90, y: 560, w: 900, h: 760 }, cx: 540, right: 930,
    capY: 1440, capW: 700, mascot: { x: 122, y: 1506, s: 0.7 },
  };
  const MK = { '*': C.yel, '~': C.red, '^': C.blue };

  // ---------------------------------------------------------------- 글자
  function parse(s, base) {
    const out = [];
    String(s == null ? '' : s).split(/(\*[^*]+\*|~[^~]+~|\^[^^]+\^)/).forEach((p) => {
      if (!p) return;
      const k = p[0];
      if (MK[k] && p.length > 2 && p[p.length - 1] === k) out.push({ s: p.slice(1, -1), c: MK[k] });
      else out.push({ s: p, c: base });
    });
    return out;
  }
  const plain = (s) => parse(s, '#fff').map((p) => p.s).join('');
  function setFont(ctx, o, size) {
    ctx.font = M.font(o.weight || 800, size, o.fam);
    ctx.letterSpacing = `${o.ls || 0}px`;
  }
  function widthOf(ctx, s, o = {}) {
    ctx.save(); setFont(ctx, o, o.size || 54);
    const w = parse(s, '#fff').reduce((a, p) => a + ctx.measureText(p.s).width, 0);
    ctx.restore();
    return w;
  }
  // 여러 색이 섞인 한 줄. o: size weight fam color align base maxW minSize stroke{color,width} shadow{} alpha ls
  function rich(ctx, s, x, y, o = {}) {
    const segs = parse(s, o.color || C.text);
    let size = o.size || 54;
    ctx.save();
    setFont(ctx, o, size);
    let w = segs.reduce((a, p) => a + ctx.measureText(p.s).width, 0);
    if (o.maxW && w > o.maxW) {
      size = Math.max(o.minSize || 10, size * (o.maxW / w));
      setFont(ctx, o, size);
      w = segs.reduce((a, p) => a + ctx.measureText(p.s).width, 0);
    }
    const x0 = o.align === 'left' ? x : o.align === 'right' ? x - w : x - w / 2;
    ctx.textBaseline = o.base || 'alphabetic';
    ctx.textAlign = 'left';
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    if (o.stroke) {
      ctx.lineJoin = 'round';
      ctx.strokeStyle = o.stroke.color || '#000';
      ctx.lineWidth = o.stroke.width || 10;
      let cx = x0;
      segs.forEach((p) => { ctx.strokeText(p.s, cx, y); cx += ctx.measureText(p.s).width; });
    }
    if (o.shadow) {
      ctx.shadowColor = o.shadow.color || 'rgba(0,0,0,0.55)';
      ctx.shadowBlur = o.shadow.blur || 18;
      ctx.shadowOffsetY = o.shadow.y == null ? 4 : o.shadow.y;
    }
    let cx = x0;
    segs.forEach((p) => { ctx.fillStyle = p.c; ctx.fillText(p.s, cx, y); cx += ctx.measureText(p.s).width; });
    ctx.restore();
    return { w, size, x0 };
  }

  // ---------------------------------------------------------------- 숫자
  const num = (v, dec = 0) => M.fmt.comma(v, dec);
  // 큰 숫자 + 단위 (가운데 정렬). 자릿수 폭 고정이라 카운트 중 흔들리지 않음
  function bigNum(ctx, v, x, y, o = {}) {
    const dec = o.dec || 0;
    const s = (o.prefix || '') + (o.plain ? Number(v).toFixed(dec) : num(v, dec));   // plain: 연도처럼 쉼표 없이
    const size = o.size || 180, us = o.unitSize || Math.round(size * 0.42);
    const nw = M.measure(ctx, s, { size, weight: 900, tab: true, ls: o.ls == null ? -4 : o.ls });
    const uw = o.unit ? M.measure(ctx, o.unit, { size: us, weight: 900 }) + size * 0.06 : 0;
    let sc = 1;
    const maxW = o.maxW || 860;
    if (nw + uw > maxW) sc = maxW / (nw + uw);
    ctx.save();
    ctx.translate(x, y); ctx.scale(sc, sc);
    const x0 = o.align === 'left' ? 0 : -(nw + uw) / 2;
    M.text(ctx, s, x0, 0, { size, weight: 900, tab: true, ls: o.ls == null ? -4 : o.ls, color: o.color || '#fff',
      shadow: o.glow ? { color: M.rgba(o.glow, 0.45), blur: 40, y: 0 } : undefined });
    if (o.unit) M.text(ctx, o.unit, x0 + nw + size * 0.06, 0, { size: us, weight: 900, color: o.unitColor || o.color || '#fff' });
    ctx.restore();
    return (nw + uw) * sc;
  }

  // ---------------------------------------------------------------- 배경·제목·자막
  function bg(ctx, t) {
    const base = M.cached('cl-bg', W, H, (c) => {
      const g = c.createLinearGradient(0, 0, 0, H);
      g.addColorStop(0, '#111116'); g.addColorStop(0.45, '#0b0b0e'); g.addColorStop(1, '#070709');
      c.fillStyle = g; c.fillRect(0, 0, W, H);
    });
    ctx.drawImage(base, 0, 0);
    // 은은하게 움직이는 빛 (화면이 멈춰 보이지 않게)
    const x = W * (0.5 + 0.32 * Math.sin(t * 0.23)), y = 940 + 160 * Math.sin(t * 0.17 + 1);
    const g = ctx.createRadialGradient(x, y, 0, x, y, 720);
    g.addColorStop(0, 'rgba(70,70,110,0.20)'); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  }
  // 상단 고정 제목. lines = ['윗줄', '아랫줄(기본 노랑)']. 0초 첫 프레임부터 보임
  function title(ctx, lines, t) {
    const k = M.ease.outCubic(M.seg(t, 0, 0.3));
    const sc = 1.035 - 0.035 * k;
    ctx.save();
    ctx.translate(W / 2, 390); ctx.scale(sc, sc); ctx.translate(-W / 2, -390);
    rich(ctx, lines[0], W / 2, L.titleY[0], { size: 70, weight: 900, color: '#fff', maxW: 960, ls: -1, shadow: { blur: 14, y: 3 } });
    if (lines[1]) rich(ctx, lines[1], W / 2, L.titleY[1], { size: 96, weight: 900, color: C.yel, maxW: 980, ls: -3, shadow: { blur: 18, y: 4 } });
    ctx.restore();
  }
  // 하단 자막. age = 뜬 뒤 지난 시간. o.hook = 빨간 상자 강조
  function caption(ctx, s, age, o = {}) {
    if (!s || age < 0) return;
    const k = M.ease.outBack(M.seg(age, 0, 0.18));
    const a = M.seg(age, 0, 0.06);
    const lines = String(s).split('\n');
    const size = o.size || 56, lh = size * 1.24;
    const cy = L.capY;                                   // 자막 덩어리 가운데 (기준선 보정 포함)
    const firstBase = cy - ((lines.length - 1) * lh) / 2 + size * 0.36;
    ctx.save();
    ctx.globalAlpha *= a;
    ctx.translate(L.cx, cy); ctx.scale(0.88 + 0.12 * k, 0.88 + 0.12 * k); ctx.translate(-L.cx, -cy);
    if (o.hook) {
      const ws = lines.map((ln) => Math.min(L.capW + 60, widthOf(ctx, ln, { size, weight: 900 })));
      const bw = Math.max(...ws) + 70, bh = lines.length * lh + 34;
      ctx.beginPath(); ctx.roundRect(L.cx - bw / 2, cy - bh / 2, bw, bh, 24);
      ctx.fillStyle = C.red; ctx.fill();
      lines.forEach((ln, i) => rich(ctx, ln.replace(/[*~^]/g, (m) => (m === '*' ? '*' : '')), L.cx, firstBase + i * lh,
        { size, weight: 900, color: '#fff', maxW: L.capW + 60 }));
    } else {
      lines.forEach((ln, i) => rich(ctx, ln, L.cx, firstBase + i * lh,
        { size, weight: 800, color: '#fff', maxW: L.capW, minSize: 40, stroke: { color: '#000', width: 13 }, shadow: { blur: 10, y: 3 } }));
    }
    ctx.restore();
  }

  // ---------------------------------------------------------------- 카드·라벨·아이콘
  function card(ctx, x, y, w, h, o = {}) {
    ctx.save();
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    ctx.beginPath(); ctx.roundRect(x, y, w, h, o.r || 34);
    ctx.fillStyle = o.fill || C.card; ctx.fill();
    ctx.lineWidth = o.lw || 2; ctx.strokeStyle = o.border || 'rgba(255,255,255,0.07)'; ctx.stroke();
    ctx.restore();
  }
  // 알약 라벨 (가운데 x, 세로 가운데 y)
  function pill(ctx, s, x, y, o = {}) {
    const size = o.size || 40;
    const w = widthOf(ctx, s, { size, weight: 900 }) + size * 1.1, h = size * 1.6;
    ctx.save();
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, h / 2);
    ctx.fillStyle = o.fill || C.yel; ctx.fill();
    rich(ctx, s, x, y + size * 0.36, { size, weight: 900, color: o.color || '#111' });
    ctx.restore();
    return w;
  }
  // 아이콘: 국기 코드('kr', 'us' …) 또는 이모지/글자
  const isFlag = (ic) => typeof ic === 'string' && /^[a-z]{2}(-[a-z]{2,3})?$/.test(ic);
  function icon(ctx, ic, x, y, size, o = {}) {
    if (!ic) return;
    if (isFlag(ic)) {
      const h = size * 0.75;
      M.flag(ctx, ic, x - size / 2, y - h / 2, size, h, { r: size * 0.12 });
    } else {
      M.text(ctx, ic, x, y + size * 0.35, { size: size * 0.86, align: 'center', color: o.color || '#fff', weight: 900 });
    }
  }

  // ---------------------------------------------------------------- 엔딩: 댓글 A/B 질문
  function ask(ctx, t, t0, o) {
    const age = t - t0;
    if (age < 0) return;
    const S = L.stage;
    const qa = M.ease.outBack(M.seg(age, 0, 0.3));
    ctx.save();
    ctx.globalAlpha *= M.seg(age, 0, 0.12);
    ctx.translate(L.cx, 700); ctx.scale(0.85 + 0.15 * qa, 0.85 + 0.15 * qa); ctx.translate(-L.cx, -700);
    const ql = String(o.question).split('\n');
    ql.forEach((ln, i) => rich(ctx, ln, L.cx, 690 + (i - (ql.length - 1) / 2) * 88, { size: 72, weight: 900, color: '#fff', maxW: S.w }));
    ctx.restore();
    const cards = [['A', o.a, C.red, -1], ['B', o.b, C.blue, 1]];
    cards.forEach(([lab, txt, col, side], i) => {
      const k = M.ease.outCubic(M.seg(age, 0.3 + i * 0.15, 0.65 + i * 0.15));
      if (k <= 0) return;
      const w = 410, h = 230, x = L.cx + side * 225 - w / 2, y = 820;
      ctx.save();
      ctx.globalAlpha *= k;
      ctx.translate(side * (1 - k) * 80, 0);
      card(ctx, x, y, w, h, { fill: C.card2, border: M.rgba(col, 0.9), lw: 4, r: 30 });
      ctx.beginPath(); ctx.arc(x + 52, y + 52, 32, 0, Math.PI * 2); ctx.fillStyle = col; ctx.fill();
      M.text(ctx, lab, x + 52, y + 66, { size: 40, weight: 900, color: '#fff', align: 'center' });
      const tl = String(txt).split('\n');
      tl.forEach((ln, j) => rich(ctx, ln, x + w / 2, y + 140 + (j - (tl.length - 1) / 2) * 60 + 18, { size: 50, weight: 900, color: '#fff', maxW: w - 40 }));
      ctx.restore();
    });
    const sa = M.seg(age, 1.0, 1.4);
    if (sa > 0 && o.source) {
      String(o.source).split('\n').forEach((ln, i) => rich(ctx, ln, L.cx, 1145 + i * 44, { size: 32, weight: 600, color: C.dim, maxW: S.w, alpha: sa }));
    }
  }

  return { C, L, parse, plain, rich, widthOf, num, bigNum, bg, title, caption, card, pill, icon, isFlag, ask };
})();
