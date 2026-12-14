// scenes/rc.js — '영수증' 경제 채널 장면. 파이썬(shorts/motion/receipt.py)이 준 비트를 순서대로 그림.
// 화면: 진한 초록 계산대 배경 · 상단 제목 2줄 · 가운데 영수증 프린터에서 영수증이 출력됨 · 하단 자막
// d = {title:[윗줄, 아랫줄], total, end, beats:[{t0, t1, cap|caps, hook, keep, papers:[{x, w, lines:[...]}], stamp}], sfx}
// 줄 종류 (lines[i].t): head meta dash row total big bar gap q check text — 각 줄의 at = 비트 안에서 인쇄되는 시각(초)
// 글자 표시: *노랑* ~빨강~ ^파랑^ (자막·제목). 영수증 안에서는 c: 'red' | 'blue' | 'green' 로 색 지정
'use strict';
M.scenes.rc = (() => {
  const W = M.W;
  const C = {
    paper: '#f6f3ea', ink: '#26241f', faint: '#8d877a', red: '#e0352b', blue: '#2a63d4', green: '#1f9d5a',
    yel: '#ffd23a', hl: 'rgba(255,214,0,0.55)',
  };
  const SLOT_Y = 590, MAX_BOTTOM = 1440, CAP_Y = 1580;
  let D, B;
  const idx = (t) => { let i = 0; for (let j = 0; j < B.length; j++) if (t >= B[j].t0) i = j; return i; };
  const col = (c) => (c && C[c]) || c || C.ink;

  // ---------------------------------------------------------------- 금액 표기
  function money(v, mode) {
    const n = Math.round(v);
    if (mode === 'won') return M.fmt.comma(n) + '원';
    if (mode === 'neg') return '-' + M.fmt.comma(Math.abs(n));
    if (mode === 'num') return M.fmt.comma(n);
    // 만원 단위: 1억 1,731만원 / 2,150만원 / 654만원
    const man = Math.round(n / 1e4), eok = Math.floor(man / 1e4), rest = man % 1e4;
    if (eok && rest) return `${eok}억 ${M.fmt.comma(rest)}만원`;
    if (eok) return `${eok}억원`;
    return `${M.fmt.comma(man)}만원`;
  }
  function valueAt(ln, age) {               // 숫자 굴러가기 (from → v)
    if (ln.v == null) return ln.s;
    if (typeof ln.v === 'string') return ln.v;
    const k = ln.count ? M.ease.outCubic(M.seg(age - ln.at, 0, ln.count)) : 1;
    const v = M.lerp(ln.from || 0, ln.v, k);
    const s = ln.dec != null ? M.fmt.comma(v, ln.dec) + (ln.unit || '') : money(v, ln.mode);
    return (ln.pre || '') + s;
  }

  // ---------------------------------------------------------------- 줄 높이
  function lh(ln) {
    switch (ln.t) {
      case 'head': return (ln.size || 62) * 1.45;
      case 'meta': return (ln.size || 38) * 1.45;
      case 'dash': return 34;
      case 'row': return (ln.size || 52) * 1.6;
      case 'total': return (ln.size || 76) * 1.7;
      case 'big': return (ln.size || 170) * 1.22 + (ln.l ? 70 : 0) + (ln.sub ? 66 : 0) + 20;
      case 'bar': return 130;
      case 'gap': return ln.h || 20;
      case 'q': return (ln.size || 66) * 1.35 * String(ln.s).split('\n').length + 16;
      case 'check': return 118;
      case 'text': return (ln.size || 54) * 1.4 * String(ln.s).split('\n').length;
      default: return 40;
    }
  }

  // ---------------------------------------------------------------- 줄 그리기 (x0 = 종이 왼쪽 안쪽, w = 안쪽 폭, y = 줄 위)
  function drawLine(ctx, ln, x0, w, y, age, beat) {
    const cx = x0 + w / 2, h = lh(ln);
    const mono = (s, x, yy, o = {}) => M.text(ctx, s, x, yy, { fam: 'mono', weight: 700, color: C.ink, ...o });
    const sans = (s, x, yy, o = {}) => M.text(ctx, s, x, yy, { weight: 800, color: C.ink, ...o });
    // 형광펜 (줄 전체)
    if (ln.hl != null) {
      const k = M.ease.outCubic(M.seg(age, ln.hl, ln.hl + 0.3));
      if (k > 0) { ctx.fillStyle = C.hl; ctx.fillRect(x0 - 12, y + 6, (w + 24) * k, h - 12); }
    }
    switch (ln.t) {
      case 'head': sans(ln.s, cx, y + h * 0.7, { size: ln.size || 62, weight: 900, align: 'center', maxW: w, ls: 2 }); break;
      case 'meta': mono(ln.s, cx, y + h * 0.72, { size: ln.size || 38, weight: 400, color: C.faint, align: 'center', maxW: w }); break;
      case 'dash': {
        ctx.save(); ctx.strokeStyle = C.faint; ctx.lineWidth = 3; ctx.setLineDash([12, 9]);
        ctx.beginPath(); ctx.moveTo(x0, y + h / 2); ctx.lineTo(x0 + w, y + h / 2); ctx.stroke(); ctx.restore();
        break;
      }
      case 'row': {
        const s = ln.size || 52, by = y + h * 0.68;
        sans(ln.l, x0, by, { size: s, weight: 700, maxW: w * (ln.r ? 0.42 : 0.55) });
        const rv = ln.r ? 130 : 0;
        mono(valueAt(ln, age), x0 + w - rv, by, { size: s * 1.02, align: 'right', color: col(ln.c), maxW: w * 0.5 });
        if (ln.r) mono(ln.r, x0 + w, by, { size: s * 0.85, align: 'right', color: col(ln.rc || 'red') });
        if (ln.circle != null) circle(ctx, x0 + w - rv - (ln.cw || 210) / 2 + 6, by - s * 0.34, (ln.cw || 210) / 2 + 22, s * 0.95, age - ln.circle);
        break;
      }
      case 'total': {
        const s = ln.size || 76, by = y + h * 0.66;
        sans(ln.l, x0, by, { size: 48, weight: 900, maxW: w * 0.4 });
        mono(valueAt(ln, age), x0 + w, by, { size: s, align: 'right', color: col(ln.c), maxW: w * 0.66 });
        break;
      }
      case 'big': {
        const s = ln.size || 170;
        let yy = y + 10;
        if (ln.l) { sans(ln.l, cx, yy + 52, { size: ln.ls || 48, weight: 800, color: C.faint, align: 'center', maxW: w }); yy += 70; }
        const pk = beat.hook && ln.at <= 0.05 ? Math.exp(-Math.max(0, age - Math.max(0, ln.at)) / 0.14) : 0;
        ctx.save();
        ctx.translate(cx, yy + s * 0.6); ctx.scale(1 + 0.22 * pk, 1 + 0.22 * pk); ctx.translate(-cx, -(yy + s * 0.6));
        sans(valueAt(ln, age), cx, yy + s * 0.98, { size: s, weight: 900, align: 'center', color: col(ln.c), maxW: w, ls: -3 });
        ctx.restore();
        yy += s * 1.25;
        if (ln.sub) M.CL.rich(ctx, ln.sub, cx, yy + 46, { size: ln.ss || 46, weight: 800, color: C.ink, maxW: w });
        break;
      }
      case 'bar': {
        const r = M.rng(ln.seed || 3);
        let x = x0 + 30;
        ctx.fillStyle = C.ink;
        while (x < x0 + w - 30) { const bw = 3 + Math.floor(r() * 4) * 3; if (r() > 0.35) ctx.fillRect(x, y + 14, bw, 70); x += bw + 4; }
        mono(ln.s || '', cx, y + 112, { size: 26, weight: 400, color: C.faint, align: 'center' });
        break;
      }
      case 'q': String(ln.s).split('\n').forEach((s, i) => M.CL.rich(ctx, s, cx, y + (ln.size || 66) * (1.05 + i * 1.35),
        { size: ln.size || 66, weight: 900, color: C.ink, maxW: w })); break;
      case 'check': {
        const bx = x0 + 10, by = y + 22, sz = 74;
        ctx.save(); ctx.lineWidth = 6; ctx.strokeStyle = col(ln.c); ctx.strokeRect(bx, by, sz, sz); ctx.restore();
        M.text(ctx, ln.k, bx + sz / 2, by + sz * 0.78, { size: 54, weight: 900, color: col(ln.c), align: 'center' });
        M.CL.rich(ctx, ln.s, bx + sz + 28, by + sz * 0.76, { size: ln.size || 58, weight: 900, color: C.ink, align: 'left', maxW: w - sz - 40 });
        break;
      }
      case 'text': String(ln.s).split('\n').forEach((s, i) => M.CL.rich(ctx, s, cx, y + (ln.size || 54) * (1.0 + i * 1.4),
        { size: ln.size || 54, weight: 800, color: C.ink, maxW: w })); break;
      default: break;
    }
  }
  // 빨간 펜 동그라미 (손으로 그린 느낌)
  function circle(ctx, x, y, rx, ry, age) {
    const k = M.ease.outCubic(M.seg(age, 0, 0.45));
    if (k <= 0) return;
    ctx.save(); ctx.strokeStyle = C.red; ctx.lineWidth = 6; ctx.lineCap = 'round';
    ctx.beginPath();
    const a0 = -2.6, a1 = a0 + Math.PI * 2.15 * k;
    for (let a = a0; a <= a1; a += 0.05) {
      const wob = 1 + 0.05 * Math.sin(a * 3);
      const px = x + Math.cos(a) * rx * wob, py = y + Math.sin(a) * ry * wob;
      if (a === a0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke(); ctx.restore();
  }

  // ---------------------------------------------------------------- 종이 한 장
  // 인쇄된 정도: 줄마다 at 부터 0.14초 동안 높이가 늘어남. 바닥이 MAX_BOTTOM 을 넘으면 위로 밀려 올라감(프린터 안으로)
  function paperLen(p, age) {
    let hsum = 0;
    p.lines.forEach((ln) => { hsum += lh(ln) * M.seg(age, ln.at, ln.at + 0.14); });
    return hsum;
  }
  function drawPaper(ctx, p, age, beat, o = {}) {
    const pad = 34, w = p.w, x = p.x - w / 2;
    const len = paperLen(p, age) + pad * 2;
    const maxB = p.maxB || MAX_BOTTOM;
    const top = Math.min(SLOT_Y, maxB - len);
    const bottom = top + len;
    if (bottom <= SLOT_Y + 2) return;
    ctx.save();
    ctx.beginPath(); ctx.rect(0, SLOT_Y, W, 2000); ctx.clip();
    // 그림자 + 종이 + 지그재그 아래끝
    const zig = (c) => {
      c.beginPath(); c.moveTo(x, top); c.lineTo(x + w, top); c.lineTo(x + w, bottom);
      const n = Math.round(w / 26);
      for (let i = 0; i <= n; i++) c.lineTo(x + w - (w / n) * i, bottom + (i % 2 ? 12 : 0));
      c.closePath();
    };
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14;
    zig(ctx); ctx.fillStyle = C.paper; ctx.fill(); ctx.restore();
    const g = ctx.createLinearGradient(x, 0, x + w, 0);
    g.addColorStop(0, 'rgba(0,0,0,0.05)'); g.addColorStop(0.5, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.06)');
    zig(ctx); ctx.fillStyle = g; ctx.fill();
    zig(ctx); ctx.clip();
    let y = top + pad;
    p.lines.forEach((ln) => {
      const r = M.seg(age, ln.at, ln.at + 0.14);
      if (r <= 0) return;
      drawLine(ctx, ln, x + 40, w - 80, y, age, beat);
      y += lh(ln) * r;
    });
    ctx.restore();
  }
  // 영수증 프린터 (투입구). 인쇄 중엔 초록 불이 깜빡임
  function printer(ctx, t, busy) {
    const x = 100, w = 880, y = SLOT_Y - 64, h = 80;
    ctx.save();
    ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 8;
    ctx.beginPath(); ctx.roundRect(x, y, w, h, 26);
    const g = ctx.createLinearGradient(0, y, 0, y + h);
    g.addColorStop(0, '#3a3f45'); g.addColorStop(1, '#1d2024');
    ctx.fillStyle = g; ctx.fill();
    ctx.restore();
    ctx.fillStyle = '#0a0b0c'; ctx.beginPath(); ctx.roundRect(x + 50, SLOT_Y - 10, w - 100, 14, 7); ctx.fill();
    const on = busy ? (Math.sin(t * 30) > 0 ? 1 : 0.35) : 0.6;
    ctx.fillStyle = `rgba(80,255,150,${on})`; ctx.beginPath(); ctx.arc(x + w - 46, y + 30, 9, 0, Math.PI * 2); ctx.fill();
  }
  // 도장 (훅 순간만)
  function stamp(ctx, st, age) {
    const k = M.seg(age, st.at, st.at + 0.16);
    if (k <= 0) return;
    const sc = 1.7 - 0.7 * M.ease.outCubic(k);
    ctx.save();
    ctx.translate(st.x, st.y); ctx.rotate((st.rot || -10) * Math.PI / 180); ctx.scale(sc, sc);
    ctx.globalAlpha *= 0.88 * k;
    const s = st.size || 64, tw = M.measure(ctx, st.s, { size: s, weight: 900 }) + 60, th = s * 1.55;
    ctx.strokeStyle = col(st.c || 'red'); ctx.lineWidth = 8;
    ctx.beginPath(); ctx.roundRect(-tw / 2, -th / 2, tw, th, 14); ctx.stroke();
    ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-tw / 2 + 10, -th / 2 + 10, tw - 20, th - 20, 8); ctx.stroke();
    M.text(ctx, st.s, 0, s * 0.36, { size: s, weight: 900, color: col(st.c || 'red'), align: 'center' });
    ctx.restore();
  }

  // ---------------------------------------------------------------- 배경·제목·자막
  function bg(ctx, t) {
    const base = M.cached('rc-bg', W, M.H, (c) => {
      const g = c.createLinearGradient(0, 0, 0, M.H);
      g.addColorStop(0, '#173f37'); g.addColorStop(0.5, '#0f2e28'); g.addColorStop(1, '#0a1f1b');
      c.fillStyle = g; c.fillRect(0, 0, W, M.H);
      const r = M.rng(11);                              // 펠트 질감
      for (let i = 0; i < 9000; i++) { c.fillStyle = `rgba(255,255,255,${0.012 + r() * 0.02})`; c.fillRect(r() * W, r() * M.H, 2, 2); }
    });
    ctx.drawImage(base, 0, 0);
    const x = W * (0.5 + 0.25 * Math.sin(t * 0.21)), y = 900 + 140 * Math.sin(t * 0.15 + 1);
    const g = ctx.createRadialGradient(x, y, 0, x, y, 760);
    g.addColorStop(0, 'rgba(255,240,200,0.10)'); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, M.H);
  }
  function title(ctx, lines) {
    M.CL.rich(ctx, lines[0], W / 2, 300, { size: 66, weight: 900, color: '#fff', maxW: 960, ls: -1, shadow: { blur: 14, y: 3 } });
    if (lines[1]) M.CL.rich(ctx, lines[1], W / 2, 414, { size: 90, weight: 900, color: C.yel, maxW: 980, ls: -3, shadow: { blur: 18, y: 4 } });
  }
  function caption(ctx, s, age) {
    if (!s || age < 0) return;
    const k = M.ease.outBack(M.seg(age, 0, 0.18));
    const lines = String(s).split('\n'), size = 60, lhh = size * 1.25;
    ctx.save();
    ctx.globalAlpha *= M.seg(age, 0, 0.06);
    ctx.translate(W / 2, CAP_Y); ctx.scale(0.9 + 0.1 * k, 0.9 + 0.1 * k); ctx.translate(-W / 2, -CAP_Y);
    const y0 = CAP_Y - ((lines.length - 1) * lhh) / 2 + size * 0.36;
    lines.forEach((ln, i) => M.CL.rich(ctx, ln, W / 2, y0 + i * lhh,
      { size, weight: 800, color: '#fff', maxW: 820, minSize: 40, stroke: { color: '#06140f', width: 12 }, shadow: { blur: 10, y: 3 } }));
    ctx.restore();
  }

  // ---------------------------------------------------------------- 장면
  function init(d) {
    D = d; B = d.beats;
    return Promise.resolve({
      duration: d.total, intro: 0, animEnd: d.end, cues: [], sfx: d.sfx || [], triumphant: true,
      intensityAt: (s) => { const b = B[idx(s)]; return b.hook && s - b.t0 < 2 ? 0.85 : 0.55; },
    });
  }
  function frame(ctx, t) {
    bg(ctx, t);
    const i = idx(t), b = B[i], p = B[i - 1];
    const age = t - b.t0;
    // 새 영수증이면 이전 영수증은 찢어서 옆으로 치움
    if (p && !b.keep && age < 0.45) {
      const k = M.ease.inCubic(M.seg(age, 0, 0.4)), pa = t - p.t0;
      p.papers.forEach((pp, j) => {
        ctx.save();
        const dir = j % 2 ? 1 : -1;
        ctx.translate(dir * k * 900, k * 260); ctx.rotate(dir * k * 0.35);
        ctx.globalAlpha *= 1 - k * 0.6;
        drawPaper(ctx, pp, pa, p);
        ctx.restore();
      });
    }
    const shake = b.hook && i > 0 ? M.shakeOffset(age, 7, 0.3) : [0, 0];
    ctx.save();
    if (Array.isArray(shake)) ctx.translate(shake[0], shake[1]); else if (shake) ctx.translate(shake.x || 0, shake.y || 0);
    b.papers.forEach((pp) => drawPaper(ctx, pp, i === 0 && age < 0 ? 99 : age, b));
    if (b.stamp) stamp(ctx, b.stamp, age);
    ctx.restore();
    const busy = b.papers.some((pp) => pp.lines.some((ln) => age >= ln.at && age < ln.at + 0.3));
    printer(ctx, t, busy);
    title(ctx, D.title);
    const caps = b.caps || (b.cap ? [[0, b.cap]] : []);
    let cur = null, at = 0;
    caps.forEach(([a, s]) => { if (age >= a) { cur = s; at = a; } });
    if (cur) caption(ctx, cur, i === 0 && at === 0 ? 1 : age - at);
  }
  return { init, frame, money };
})();
