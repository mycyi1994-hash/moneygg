// kits/lab.js — 영어 'Mystery Lab' 1-Minute Mystery 스타일 키트 (M.LAB)
// 레퍼런스: EN11 생일 역설(EP.05). 검은 배경 · 상단 제목 2줄 · 가운데 남색 패널(형광 하늘색 수학 그림)
// · 패널 오른쪽 위 진행 링 · 왼쪽 아래 부엉이 로고 · 하단 자막 2줄.
// 글자 표시: *노랑* ^하늘^ ~분홍~     수식: M.LAB.math(ctx, 't = 0.1\\,\\text{mm} \\times 2^{n}', x, y, {size})
'use strict';
M.LAB = (() => {
  const W = M.W;
  const C = {
    p0: '#15264a', p1: '#070c19', cyan: '#4fdcff', cyan2: '#2b9fd0', yel: '#ffd23a', pink: '#ff4f8b',
    text: '#ffffff', sub: '#a9bad3', dim: '#6b7d99', green: '#3ee08f', orange: '#ff9a3c',
  };
  // 가운데 패널. 핵심 글자는 y 250~1450 안 (그 아래는 유튜브 제목·채널명·버튼이 덮는 자리)
  const P = { x: 0, y: 440, w: 1080, h: 860 };
  const L = { titleY: [300, 390], P, cx: 540, cy: P.y + P.h / 2, capY: 1368, capW: 990, capLH: 74,
    timer: { x: 994, y: 524, r: 42 }, logo: { x: 66, y: 1250, r: 36 } };
  const MK = { '*': C.yel, '^': C.cyan, '~': C.pink };
  const V = {};                                                       // 그림 종류 (scenes/lab_*.js 가 등록)
  const sans = (w, s) => `${w} ${s}px "Pretendard", sans-serif`;
  const num = (v, d = 0) => Number(v).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });

  // ---------------------------------------------------------------- 글자 (색 표시)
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
  function rich(ctx, s, x, y, o = {}) {
    const segs = parse(s, o.color || C.text);
    let size = o.size || 60;
    const font = () => { ctx.font = o.serif ? `${o.italic ? 'italic ' : ''}400 ${size}px "KaTeX_Main", serif` : sans(o.weight || 800, size); };
    ctx.save();
    ctx.letterSpacing = `${o.ls || 0}px`;
    font();
    let w = segs.reduce((a, p) => a + ctx.measureText(p.s).width, 0);
    if (o.maxW && w > o.maxW) { size *= o.maxW / w; font(); w = o.maxW; }
    const x0 = o.align === 'left' ? x : o.align === 'right' ? x - w : x - w / 2;
    ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    if (o.glow) { ctx.shadowColor = o.glow; ctx.shadowBlur = o.blur || 22; }
    let cx = x0;
    segs.forEach((p) => { ctx.fillStyle = p.c; ctx.fillText(p.s, cx, y); cx += ctx.measureText(p.s).width; });
    ctx.restore();
    return w;
  }
  // 세리프(수식 글꼴) 한 줄 — 'people', 'folds' 같은 라벨
  const serif = (ctx, s, x, y, o = {}) => rich(ctx, s, x, y, { ...o, serif: true, size: o.size || 40 });

  // ---------------------------------------------------------------- 수식 (KaTeX 글꼴로 직접 조판)
  // 지원: 글자(기울임) · 숫자 · ^{위첨자} · \frac{a}{b} · \text{mm} · \times \approx \ge \le \pi \to \cdot \, · \yel{..} \cyan{..} \pink{..}
  const SYM = { times: '×', cdot: '·', approx: '≈', ge: '≥', le: '≤', pi: 'π', to: '→', infty: '∞', ldots: '…', pm: '±', neq: '≠' };
  const OPS = new Set(['=', '+', '−', '×', '≈', '≥', '≤', '→', '±', '≠', '<', '>']);
  const COLS = { yel: C.yel, cyan: C.cyan, pink: C.pink, dim: C.dim, sub: C.sub, green: C.green };
  function mparse(s) {
    let i = 0;
    const cmd = () => {
      let j = i + 1;
      while (j < s.length && /[a-zA-Z]/.test(s[j])) j++;
      const name = j > i + 1 ? s.slice(i + 1, j) : s[i + 1];
      i = j > i + 1 ? j : i + 2;
      return name;
    };
    const raw = () => {
      while (s[i] === ' ') i++;
      if (s[i] !== '{') return '';
      let d = 0, j = i;
      for (; j < s.length; j++) { if (s[j] === '{') d++; else if (s[j] === '}' && --d === 0) break; }
      const r = s.slice(i + 1, j); i = j + 1;
      return r;
    };
    const chr = (ch) => (ch === '-' ? { t: 'sym', s: '−' } : /[a-zA-Z]/.test(ch) ? { t: 'var', s: ch }
      : OPS.has(ch) ? { t: 'sym', s: ch } : { t: 'num', s: ch });
    function command(name) {
      if (name === 'frac') { const a = one(), b = one(); return { t: 'frac', a, b }; }
      if (name === 'text') return { t: 'txt', s: raw() };
      if (COLS[name]) return { t: 'col', col: COLS[name], c: one() };
      if (name === ',') return { t: 'sp', w: 0.18 };
      if (name === ' ') return { t: 'sp', w: 0.3 };
      return { t: 'sym', s: SYM[name] || name };
    }
    function one() {
      while (s[i] === ' ') i++;
      if (s[i] === '{') { i++; return list(true); }
      if (s[i] === '\\') return [command(cmd())];
      return [chr(s[i++])];
    }
    function list(inGroup) {
      const out = [];
      while (i < s.length) {
        const ch = s[i];
        if (ch === '}') { i++; if (inGroup) return out; continue; }
        if (ch === ' ') { i++; continue; }
        if (ch === '{') { i++; out.push({ t: 'grp', c: list(true) }); continue; }
        if (ch === '^') { i++; const base = out.pop() || { t: 'num', s: '' }; out.push({ t: 'sup', base, a: one() }); continue; }
        if (ch === '\\') { out.push(command(cmd())); continue; }
        out.push(chr(ch)); i++;
      }
      return out;
    }
    return list(false);
  }
  // 상자: {w, a(기준선 위), d(아래), draw(ctx, x, y)}
  function box(ctx, nodes, size) {
    const items = [];
    let x = 0, a = size * 0.72, d = size * 0.22;
    nodes.forEach((n, k) => {
      if (n.t === 'sp') { x += n.w * size; return; }
      let b;
      if (n.t === 'grp') b = box(ctx, n.c, size);
      else if (n.t === 'col') {
        const inner = box(ctx, n.c, size);
        b = { ...inner, draw: (c, X, Y) => { const f = c.fillStyle; c.fillStyle = n.col; inner.draw(c, X, Y); c.fillStyle = f; } };
      } else if (n.t === 'sup') {
        const bb = box(ctx, [n.base], size), sb = box(ctx, n.a, size * 0.68), rise = size * 0.44, gap = size * 0.04;
        b = { w: bb.w + gap + sb.w, a: Math.max(bb.a, rise + sb.a), d: bb.d,
          draw: (c, X, Y) => { bb.draw(c, X, Y); sb.draw(c, X + bb.w + gap, Y - rise); } };
      } else if (n.t === 'frac') {
        const nb = box(ctx, n.a, size * 0.82), db = box(ctx, n.b, size * 0.82);
        const w = Math.max(nb.w, db.w) + size * 0.24, axis = size * 0.27, gap = size * 0.16;
        b = { w, a: axis + gap + nb.d + nb.a, d: gap + db.a + db.d - axis,
          draw: (c, X, Y) => {
            nb.draw(c, X + (w - nb.w) / 2, Y - axis - gap - nb.d);
            db.draw(c, X + (w - db.w) / 2, Y - axis + gap + db.a);
            c.fillRect(X + size * 0.05, Y - axis - size * 0.025, w - size * 0.1, Math.max(2, size * 0.05));
          } };
      } else {
        const f = n.t === 'var' ? `italic 400 ${size}px "KaTeX_Math", serif` : `400 ${size}px "KaTeX_Main", serif`;
        ctx.save(); ctx.font = f; const tw = ctx.measureText(n.s).width; ctx.restore();
        const pad = n.t === 'sym' && OPS.has(n.s) && k > 0 ? size * 0.24 : 0;   // 이항 연산자 양옆 여백
        const ic = n.t === 'var' ? size * 0.05 : 0;
        b = { w: tw + 2 * pad + ic, a: size * 0.72, d: size * 0.22, draw: (c, X, Y) => { c.font = f; c.fillText(n.s, X + pad, Y); } };
      }
      items.push([x, b]); x += b.w; a = Math.max(a, b.a); d = Math.max(d, b.d);
    });
    return { w: x, a, d, draw: (c, X, Y) => items.forEach(([dx, b]) => b.draw(c, X + dx, Y)) };
  }
  const mcache = new Map();
  function math(ctx, s, x, y, o = {}) {
    const size = o.size || 60;
    if (!mcache.has(s)) mcache.set(s, mparse(s));
    const b = box(ctx, mcache.get(s), size);
    const sc = o.maxW && b.w > o.maxW ? o.maxW / b.w : 1;
    ctx.save();
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    ctx.letterSpacing = '0px';
    ctx.translate(x, y); ctx.scale(sc, sc);
    const x0 = o.align === 'left' ? 0 : o.align === 'right' ? -b.w : -b.w / 2;
    ctx.fillStyle = o.color || '#fff'; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
    if (o.glow) { ctx.shadowColor = o.glow; ctx.shadowBlur = o.blur || 24; }
    b.draw(ctx, x0, 0);
    ctx.restore();
    return b.w * sc;
  }

  // ---------------------------------------------------------------- 형광 선·점
  function glowLine(ctx, x1, y1, x2, y2, o = {}) {
    ctx.save();
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    ctx.strokeStyle = o.color || C.cyan; ctx.lineWidth = o.w || 4; ctx.lineCap = 'round';
    ctx.shadowColor = o.glow || o.color || C.cyan; ctx.shadowBlur = o.blur == null ? 16 : o.blur;
    if (o.dash) ctx.setLineDash(o.dash);
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    ctx.restore();
  }
  function glowDot(ctx, x, y, r, o = {}) {
    ctx.save();
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    ctx.shadowColor = o.glow || o.color || C.cyan; ctx.shadowBlur = o.blur == null ? r * 2.2 : o.blur;
    ctx.fillStyle = o.color || C.cyan;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }

  // ---------------------------------------------------------------- 화면 틀
  // 별 (위치·크기·반짝임 고정 — 프레임마다 같은 결과)
  const STARS = (() => {
    const r = M.rng(4242), out = [];
    for (let i = 0; i < 260; i++) out.push({ x: r() * P.w, y: r() * P.h, s: 0.5 + Math.pow(r(), 3) * 2.2, ph: r() * 6.28, f: 0.6 + r() * 1.8, v: 2 + r() * 6 });
    return out;
  })();
  function panel(ctx, t) {
    const base = M.cached('lab-panel', P.w, P.h, (c) => {
      const g = c.createRadialGradient(P.w / 2, P.h * 0.45, 40, P.w / 2, P.h * 0.5, P.w * 0.78);
      g.addColorStop(0, C.p0); g.addColorStop(1, C.p1);
      c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
    });
    ctx.drawImage(base, P.x, P.y);
    ctx.save();
    ctx.beginPath(); ctx.rect(P.x, P.y, P.w, P.h); ctx.clip();
    // 성운 (보라·청록 빛이 천천히 흐름)
    [['#6a4bff', 0.13, 0.25, 0.3, 520, 0.11], ['#00b7ff', 0.09, 0.78, 0.62, 560, 0.08], ['#ff3d9a', 0.05, 0.45, 0.9, 480, 0.13]]
      .forEach(([c, a, fx, fy, r, sp], i) => {
        const x = P.x + P.w * (fx + 0.12 * Math.sin(t * sp + i * 2)), y = P.y + P.h * (fy + 0.08 * Math.cos(t * sp * 0.8 + i));
        const g = ctx.createRadialGradient(x, y, 0, x, y, r);
        g.addColorStop(0, M.rgba(c, a)); g.addColorStop(1, M.rgba(c, 0));
        ctx.fillStyle = g; ctx.fillRect(P.x, P.y, P.w, P.h);
      });
    // 별 (반짝이며 아주 천천히 위로 흐름)
    ctx.fillStyle = '#ffffff';
    STARS.forEach((st) => {
      const y = P.y + ((st.y - t * st.v) % P.h + P.h) % P.h;
      ctx.globalAlpha = 0.25 + 0.6 * (0.5 + 0.5 * Math.sin(t * st.f + st.ph));
      ctx.beginPath(); ctx.arc(P.x + st.x, y, st.s, 0, Math.PI * 2); ctx.fill();
    });
    ctx.globalAlpha = 1;
    // 가장자리 어둡게 (비네트)
    const v = ctx.createRadialGradient(W / 2, L.cy, P.h * 0.32, W / 2, L.cy, P.h * 0.82);
    v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.55)');
    ctx.fillStyle = v; ctx.fillRect(P.x, P.y, P.w, P.h);
    ctx.restore();
  }
  // 시리즈 표시 (패널 왼쪽 위, 늘 보임)
  function badge(ctx, s, t) {
    if (!s) return;
    ctx.save();
    ctx.font = sans(800, 30); ctx.letterSpacing = '1px'; ctx.textBaseline = 'middle';
    const w = ctx.measureText(s).width;
    ctx.beginPath(); ctx.roundRect(28, P.y + 26, w + 58, 50, 25); ctx.fillStyle = 'rgba(0,0,0,0.45)'; ctx.fill();
    glowDot(ctx, 54, P.y + 51, 7, { color: C.pink, alpha: 0.6 + 0.4 * Math.sin(t * 5) });
    ctx.fillStyle = C.cyan; ctx.fillText(s, 72, P.y + 52);
    ctx.restore();
  }
  function title(ctx, lines, t) {
    lines.forEach((ln, i) => rich(ctx, ln, W / 2, L.titleY[i], { size: 66, weight: 800, maxW: 990, ls: -0.5 }));
  }
  // 진행 링 (경과 시간 m:ss)
  function timer(ctx, t, total) {
    const T = L.timer, f = M.clamp(t / total);
    ctx.save();
    ctx.beginPath(); ctx.arc(T.x, T.y, T.r, 0, Math.PI * 2); ctx.fillStyle = 'rgba(16,17,24,0.92)'; ctx.fill();
    ctx.lineWidth = 6;
    ctx.beginPath(); ctx.arc(T.x, T.y, T.r - 5, 0, Math.PI * 2); ctx.strokeStyle = 'rgba(255,255,255,0.16)'; ctx.stroke();
    ctx.beginPath(); ctx.arc(T.x, T.y, T.r - 5, -Math.PI / 2, -Math.PI / 2 + f * Math.PI * 2);
    ctx.strokeStyle = C.yel; ctx.lineCap = 'round'; ctx.stroke();
    const s = Math.floor(t);
    ctx.font = sans(800, 27); ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(`${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`, T.x, T.y + 1);
    ctx.restore();
  }
  // 부엉이 마스코트 (로고 동그라미 안)
  function owl(ctx, x, y, r, t = 0) {
    ctx.save();
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.clip();
    ctx.fillStyle = '#f7c948'; ctx.fillRect(x - r, y - r, 2 * r, 2 * r);
    const bx = x, by = y + r * 0.22;
    ctx.fillStyle = '#8f7cf2';                                          // 몸통 + 귀깃
    ctx.beginPath(); ctx.ellipse(bx, by, r * 0.62, r * 0.66, 0, 0, Math.PI * 2); ctx.fill();
    [-1, 1].forEach((s) => {
      ctx.beginPath(); ctx.moveTo(bx + s * r * 0.5, by - r * 0.32); ctx.lineTo(bx + s * r * 0.62, by - r * 0.78);
      ctx.lineTo(bx + s * r * 0.18, by - r * 0.52); ctx.closePath(); ctx.fill();
    });
    ctx.fillStyle = '#d9d0ff';                                          // 배
    ctx.beginPath(); ctx.ellipse(bx, by + r * 0.3, r * 0.36, r * 0.32, 0, 0, Math.PI * 2); ctx.fill();
    const blink = (t % 4.2) > 4.05 ? 0.15 : 1;
    [-1, 1].forEach((s) => {                                            // 눈
      const ex = bx + s * r * 0.25, ey = by - r * 0.16;
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.ellipse(ex, ey, r * 0.21, r * 0.21 * blink, 0, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#1d1846'; ctx.beginPath(); ctx.ellipse(ex + r * 0.02, ey + r * 0.02, r * 0.11, r * 0.11 * blink, 0, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(ex + r * 0.06, ey - r * 0.04, r * 0.035, 0, Math.PI * 2); ctx.fill();
    });
    ctx.fillStyle = '#ff9a3c';                                          // 부리
    ctx.beginPath(); ctx.moveTo(bx - r * 0.08, by + r * 0.02); ctx.lineTo(bx + r * 0.08, by + r * 0.02); ctx.lineTo(bx, by + r * 0.16); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#232a4f';                                          // 학사모
    ctx.beginPath(); ctx.moveTo(bx - r * 0.5, by - r * 0.62); ctx.lineTo(bx, by - r * 0.84); ctx.lineTo(bx + r * 0.5, by - r * 0.62);
    ctx.lineTo(bx, by - r * 0.42); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#f7c948'; ctx.lineWidth = Math.max(1.5, r * 0.05);
    ctx.beginPath(); ctx.moveTo(bx, by - r * 0.63); ctx.lineTo(bx + r * 0.38, by - r * 0.55); ctx.lineTo(bx + r * 0.4, by - r * 0.3); ctx.stroke();
    ctx.restore();
    ctx.save(); ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(255,255,255,0.9)';
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
  }
  function logo(ctx, t, name = 'Mystery Lab') {
    const G = L.logo;
    ctx.save();
    ctx.font = sans(800, 32);
    const tw = ctx.measureText(name).width;
    ctx.beginPath(); ctx.roundRect(G.x - G.r + 4, G.y - 31, G.r * 2 + tw + 38, 62, 31);
    ctx.fillStyle = 'rgba(0,0,0,0.55)'; ctx.fill();
    ctx.fillStyle = '#fff'; ctx.textBaseline = 'middle';
    ctx.fillText(name, G.x + G.r + 14, G.y + 1);
    ctx.restore();
    owl(ctx, G.x, G.y, G.r, t);
  }

  // ---------------------------------------------------------------- 자막 (위 맞춤, 길면 두 줄로 균형 있게 자름)
  // 낱말 조각 + 낱말 번호 k (띄어쓰기 없이 붙은 조각은 같은 낱말: 'Moon' + '?' → 같은 k)
  function words(s) {
    const out = [];
    let k = -1, gap = true;
    parse(s, C.text).forEach((p) => p.s.split(/(\s+)/).forEach((w) => {
      if (!w) return;
      const sp = /^\s+$/.test(w);
      if (!sp && gap) k++;
      gap = sp;
      out.push({ s: w, c: p.c, k: sp ? -1 : k, nl: sp && w.includes('\n'), keep: sp && p.c !== C.text });   // 강조 구간 안에서는 줄을 안 끊음
    }));
    return out;
  }
  function wrap(ctx, s, size, maxW) {
    if (String(s).includes('\n')) {
      const lines = [[]];
      words(s).forEach((w) => (w.nl ? lines.push([]) : lines[lines.length - 1].push(w)));
      return lines;
    }
    const ws = words(s);
    ctx.save(); ctx.font = sans(800, size);
    const wd = ws.map((w) => ctx.measureText(w.s).width);
    ctx.restore();
    const total = wd.reduce((a, b) => a + b, 0);
    if (total <= maxW) return [ws];
    let best = null;
    for (let k = 1; k < ws.length; k++) {
      if (/^\s+$/.test(ws[k].s) || !/^\s+$/.test(ws[k - 1].s) || ws[k - 1].keep) continue;   // 띄어쓰기 자리에서만 줄을 바꿈
      const a = wd.slice(0, k).reduce((x, y) => x + y, 0), b = total - a;
      const m = Math.max(a, b);
      if (!best || m < best.m) best = { m, k };
    }
    if (!best) return [ws];
    return [ws.slice(0, best.k), ws.slice(best.k)];
  }
  function caption(ctx, s, age, o = {}) {
    if (!s || age < 0) return;
    const size = o.size || 60;
    const tm = o.times && o.times.length ? o.times : null;
    const k = tm ? 1 : M.ease.outCubic(M.seg(age, 0, 0.22));
    const capW = o.w || L.capW, capY = o.y || L.capY, capLH = o.lh || L.capLH;   // 종이 콜라주는 더 크게·더 아래로
    if (o.box) {                                                   // 미주일기 자막: 반투명 상자 + 흰 글자 한 줄, 튀는 효과 없음
      const txt = plain(s).replace(/\s+/g, ' ').trim();
      ctx.save(); ctx.font = o.font === 'serif' ? `600 ${size}px "Hahmlet", "Myeongjo", serif` : sans(o.weight || 600, size); ctx.textBaseline = 'middle'; ctx.textAlign = 'center';
      let w = ctx.measureText(txt).width; const sc = w > capW ? capW / w : 1; w *= sc;
      const padX = size * 0.45, h = size * 1.45, y = o.mid != null ? o.mid : capY;
      ctx.fillStyle = o.boxColor || `rgba(20,20,19,${o.box})`;
      ctx.beginPath(); ctx.roundRect(W / 2 - w / 2 - padX, y - h / 2, w + padX * 2, h, o.boxColor ? 2 : 6); ctx.fill();
      if (o.boxColor) { ctx.strokeStyle = 'rgba(241,233,212,0.35)'; ctx.lineWidth = 1; ctx.strokeRect(W / 2 - w / 2 - padX + 4, y - h / 2 + 4, w + padX * 2 - 8, h - 8); }   // 지폐 판: 띠 안쪽 가는 선
      ctx.translate(W / 2, y); ctx.scale(sc, sc); ctx.fillStyle = o.color || '#ffffff'; ctx.fillText(txt, 0, 1);
      ctx.restore();
      return;
    }
    const lines = wrap(ctx, s, size, capW);
    const y0 = o.mid != null ? o.mid - (lines.length - 1) * capLH / 2 + size * 0.35 : capY;   // mid: 줄 수와 상관없이 가운데 맞춤 (가로 롱폼 자막 띠)
    ctx.save();
    ctx.globalAlpha *= k;
    ctx.translate(0, (1 - k) * 14);
    ctx.font = sans(800, size); ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = '0px';
    lines.forEach((ln, i) => {
      while (ln.length && /^\s+$/.test(ln[0].s)) ln = ln.slice(1);
      while (ln.length && /^\s+$/.test(ln[ln.length - 1].s)) ln = ln.slice(0, -1);
      let w = ln.reduce((a, p) => a + ctx.measureText(p.s).width, 0);
      const sc = w > capW ? capW / w : 1;
      ctx.save();
      ctx.translate(W / 2, y0 + i * capLH); ctx.scale(sc, sc);
      let x = -w / 2;
      ln.forEach((p) => {
        const pw = ctx.measureText(p.s).width;
        if (tm && p.k >= 0) {                              // 말하는 순간 톡 튀어나옴
          const wt = tm[Math.min(p.k, tm.length - 1)];
          const a = M.seg(age, wt - 0.04, wt + 0.06);
          if (a > 0) {
            const pop = 1 + 0.08 * (1 - M.ease.outCubic(M.seg(age, wt - 0.04, wt + 0.16)));   // 0.22 → 0.08: 커질 때 옆 낱말과 붙어 보이지 않게 (2026-11 검수)
            ctx.save(); ctx.globalAlpha *= a;
            ctx.translate(x + pw / 2, -size * 0.35); ctx.scale(pop, pop);
            ctx.fillStyle = p.c; ctx.fillText(p.s, -pw / 2, size * 0.35);
            ctx.restore();
          }
        } else if (!tm || p.k < 0) { ctx.fillStyle = p.c; ctx.fillText(p.s, x, 0); }
        x += pw;
      });
      ctx.restore();
    });
    ctx.restore();
  }

  // ---------------------------------------------------------------- 길이 표기 (영어)
  function len(m) {
    if (m < 0.01) return `${num(m * 1000, 1)} mm`;
    if (m < 1) return `${num(m * 100, 1)} cm`;
    if (m < 1000) return `${num(m, m < 10 ? 1 : 0)} m`;
    const km = m / 1000;
    if (km < 1e6) return `${num(km, km < 100 ? 1 : 0)} km`;
    if (km < 1e9) return `${num(km / 1e6, 1)} million km`;
    return `${num(km / 1e9, 1)} billion km`;
  }

  return { C, L, V, num, parse, plain, rich, serif, math, glowLine, glowDot, panel, badge, title, timer, owl, logo, caption, len };
})();
