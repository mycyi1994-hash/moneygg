// scenes/paper_whitney.js — 실사 다큐 '리처드 휘트니' 편 전용 조각 (X.D.whitney_*)
//   whitney_cuffs  : 이름표 세 장이 쇠사슬 수갑으로 이어짐 (그랜드 센트럴, 1938.4.12) — it.cards [{s, sub, t, hot}] · it.chain(cue|초)
//   whitney_loans  : 다섯 달 동안 빌린 111번 — 빌린 쪽지가 달마다 칸에 하나씩 쌓이고 숫자가 올라감 · it.n(111) · it.dur(쌓이는 시간)
//                    it.months [이름…] · it.total(글) · it.tt(합계 뜨는 시각)
//   whitney_number : 죄수 번호판 — 스텐실 숫자가 하나씩 찍힘 · it.s('94835') · it.top · it.step
//   whitney_grid   : n칸 가운데 k칸이 차오름 (주식 소유 비율) · it.n · it.k · it.cols · it.hot(cue) · it.la · it.lb
//   whitney_years  : 어두운 연표 — 해마다 점이 켜지며 글이 뜸 · it.ev [[해, 글, cue|초, 빨강?]…] · it.range [시작, 끝] · it.w
'use strict';
(() => {
  const X = M.PAPER;
  const seg = M.seg, eo = M.ease.outCubic, eb = M.ease.outBack;
  const WHITE = '#f1f2f4', DIM = '#9aa1ad', RED = '#e0383c', YEL = '#ffd84a';
  const when = (info, v) => (v == null ? 0 : typeof v === 'number' ? v : info.at(v));

  function card(ctx, x, y, w, h, s, sub, hot, a) {
    ctx.save(); ctx.globalAlpha *= a;
    X.shadowed(ctx, () => { ctx.fillStyle = hot ? '#2a1517' : '#1b1f27'; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 14); ctx.fill(); },
      { blur: 30, lift: 8, shadow: 'rgba(0,0,0,0.65)' });
    ctx.strokeStyle = hot ? RED : '#4a515e'; ctx.lineWidth = hot ? 5 : 2.5; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 14); ctx.stroke();
    X.text(ctx, s, x, y - 6, { font: 'serif', size: 50, color: WHITE, maxW: w - 40 });
    if (sub) X.text(ctx, sub, x, y + 50, { font: 'sans', size: 34, weight: 600, color: hot ? '#ff8a8c' : DIM, maxW: w - 40 });
    ctx.restore();
  }

  // 쇠고리 하나 (기울어진 타원 고리, 금속 광택)
  function ring(ctx, x, y, rx, ry, rot, a) {
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate(rot);
    const g = ctx.createLinearGradient(-rx, -ry, rx, ry); g.addColorStop(0, '#e9edf2'); g.addColorStop(0.45, '#7c838e'); g.addColorStop(1, '#cfd5dc');
    ctx.strokeStyle = g; ctx.lineWidth = Math.max(5, ry * 0.32); ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, 0, Math.PI * 2); ctx.stroke();
    ctx.restore();
  }

  X.D.whitney_cuffs = (ctx, it, k, age, info) => {
    const cards = it.cards || [], gap = it.gap || 560, w = it.cw || 470, h = it.ch || 190, n = cards.length;
    const xs = cards.map((_, i) => (i - (n - 1) / 2) * gap);
    const ca = age - when(info, it.chain), sway = Math.sin(age * 1.6) * 3;
    if (ca > 0) {                                                             // 이름표 사이 쇠사슬 (고리가 하나씩 이어짐)
      for (let i = 0; i < n - 1; i++) {
        const x0 = xs[i] + w / 2 - 6, x1 = xs[i + 1] - w / 2 + 6, L = x1 - x0, links = Math.max(3, Math.round(L / 34));
        for (let j = 0; j < links; j++) {
          const u = (j + 0.5) / links, show = seg(ca, j * 0.05 + i * 0.25, j * 0.05 + i * 0.25 + 0.2);
          if (show <= 0) continue;
          const yy = Math.sin(u * Math.PI) * 26 + sway;
          ring(ctx, x0 + L * u, yy, 22, 12, j % 2 ? Math.PI / 2 : 0, eo(show));
        }
        ring(ctx, x0 - 4, sway * 0.4, 34, 34, 0, eo(seg(ca, i * 0.25, i * 0.25 + 0.3)));          // 수갑 고리
        ring(ctx, x1 + 4, sway * 0.4, 34, 34, 0, eo(seg(ca, i * 0.25 + 0.2, i * 0.25 + 0.5)));
      }
    }
    cards.forEach((c, i) => {
      const a = age - when(info, c.t);
      if (a <= 0) return;
      const e = eo(seg(a, 0, 0.45)), hot = c.hot != null && age >= when(info, c.hot);
      ctx.save(); ctx.translate(xs[i], (1 - e) * 40); card(ctx, 0, 0, w, h, c.s, c.sub, hot, e); ctx.restore();
    });
  };
  X.SELF.whitney_cuffs = 0.5;

  // 111번의 빚: 달마다 한 칸(세로 줄), 쪽지가 위로 쌓임. 쌓이는 속도는 일정 → 화면이 계속 움직임
  X.D.whitney_loans = (ctx, it, k, age, info) => {
    const n = it.n || 111, months = it.months || ['1937 가을', '', '', '', '1938.3'], cols = months.length;
    const W = it.w || 1440, H = it.h || 560, dur = it.dur || 4.5, t0 = when(info, it.t0);
    const per = Math.ceil(n / cols), cw = W / cols, sw = Math.min(150, cw * 0.7), sh = Math.min(16, (H - 120) / per);
    const shown = Math.max(0, Math.min(n, Math.floor(n * seg(age - t0, 0, dur))));
    ctx.save();
    ctx.strokeStyle = 'rgba(255,255,255,0.18)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-W / 2, H / 2 - 70); ctx.lineTo(W / 2, H / 2 - 70); ctx.stroke();
    for (let c = 0; c < cols; c++) {
      const cx = -W / 2 + cw * (c + 0.5);
      if (months[c]) X.text(ctx, months[c], cx, H / 2 - 20, { font: 'sans', size: 36, weight: 600, color: DIM });
    }
    for (let i = 0; i < shown; i++) {                                       // 쪽지 (아래부터 위로, 열 순서대로)
      const c = Math.min(cols - 1, Math.floor(i / per)), r = i % per;
      const cx = -W / 2 + cw * (c + 0.5), y = H / 2 - 82 - r * sh;
      const fresh = (i === shown - 1 && shown < n) ? 1 : 0, wob = Math.sin(i * 12.9898) * 6;
      ctx.save(); ctx.translate(cx + wob, y); ctx.rotate(Math.sin(i * 78.233) * 0.03);
      ctx.fillStyle = fresh ? '#fff3c4' : (i % 9 === 4 ? '#e9d9b0' : '#ece6d6'); ctx.fillRect(-sw / 2, -sh * 0.42, sw, sh * 0.84);
      ctx.fillStyle = 'rgba(179,18,31,0.85)'; ctx.fillRect(-sw / 2 + 8, -sh * 0.12, sw * 0.32, sh * 0.24);
      ctx.restore();
    }
    const cnt = shown;                                                      // 숫자 (위 가운데)
    X.text(ctx, `${cnt}번`, 0, -H / 2 + 60, { font: 'serif', size: 120, color: cnt >= n ? '#ff5a5f' : WHITE });
    if (it.total) {
      const ta = age - when(info, it.tt);
      if (ta > 0) X.text(ctx, it.total, 0, -H / 2 + 150, { font: 'sans', size: 52, weight: 800, color: YEL, alpha: eo(seg(ta, 0, 0.4)) });
    }
    ctx.restore();
  };
  X.SELF.whitney_loans = 0.8;

  // 죄수 번호판: 짙은 철판 + 스텐실 숫자가 하나씩 쾅
  X.D.whitney_number = (ctx, it, k, age, info) => {
    const s = String(it.s || '94835'), W = it.w || 980, H = it.h || 420, step = it.step || 0.32, t0 = when(info, it.t0);
    X.shadowed(ctx, () => {
      const g = ctx.createLinearGradient(-W / 2, -H / 2, W / 2, H / 2); g.addColorStop(0, '#2b2f36'); g.addColorStop(0.5, '#1d2026'); g.addColorStop(1, '#30343c');
      ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 18); ctx.fill();
    }, { blur: 40, lift: 12, shadow: 'rgba(0,0,0,0.7)' });
    ctx.strokeStyle = 'rgba(255,255,255,0.12)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-W / 2 + 14, -H / 2 + 14, W - 28, H - 28, 12); ctx.stroke();
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => {               // 나사
      ctx.fillStyle = '#7c838e'; ctx.beginPath(); ctx.arc(a * (W / 2 - 38), b * (H / 2 - 38), 10, 0, Math.PI * 2); ctx.fill();
    });
    if (it.top) X.text(ctx, it.top, 0, -H / 2 + 74, { font: 'sans', size: 40, weight: 700, color: DIM });
    const fs = it.size || 210, cw = fs * 0.62, x0 = -cw * (s.length - 1) / 2;
    for (let i = 0; i < s.length; i++) {
      const a = age - t0 - i * step;
      if (a <= 0) continue;
      const e = seg(a, 0, 0.18), sc = 1 + 0.6 * (1 - eb(e));
      ctx.save(); ctx.translate(x0 + i * cw, 40); ctx.scale(sc, sc);
      X.text(ctx, s[i], 0, fs * 0.35, { font: 'sans', size: fs, weight: 900, color: '#e8e2d2', alpha: Math.min(1, e * 1.4) });
      ctx.restore();
    }
    const sw = (age * 0.35) % 2.4 - 0.7;                                     // 빛 쓸기
    ctx.save(); ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 18); ctx.clip();
    const gx = sw * W, g2 = ctx.createLinearGradient(gx - 160, 0, gx + 160, 0);
    g2.addColorStop(0, 'rgba(255,255,255,0)'); g2.addColorStop(0.5, 'rgba(255,255,255,0.07)'); g2.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = g2; ctx.fillRect(-W / 2, -H / 2, W, H); ctx.restore();
  };
  X.SELF.whitney_number = 0.5;

  // n칸 격자: k칸이 차례로 차오름 (빨강) · 나머지는 빈 칸
  X.D.whitney_grid = (ctx, it, k, age, info) => {
    const n = it.n || 100, kk = it.k || 0, cols = it.cols || 20, rows = Math.ceil(n / cols), cell = it.cell || 54, gap = it.gapx || 10;
    const W = cols * cell + (cols - 1) * gap, H = rows * cell + (rows - 1) * gap, t0 = when(info, it.t0), hot = when(info, it.hot);
    for (let i = 0; i < n; i++) {
      const c = i % cols, r = Math.floor(i / cols), x = -W / 2 + c * (cell + gap), y = -H / 2 + r * (cell + gap);
      const a = seg(age - t0 - i * 0.012, 0, 0.25);
      if (a <= 0) continue;
      const filled = i < kk && age >= hot + (i / Math.max(1, kk)) * 1.2;
      ctx.save(); ctx.globalAlpha *= a;
      ctx.fillStyle = filled ? '#b3121f' : 'rgba(255,255,255,0.06)'; ctx.fillRect(x, y, cell, cell);
      ctx.strokeStyle = filled ? '#ff5a5f' : 'rgba(255,255,255,0.28)'; ctx.lineWidth = 2; ctx.strokeRect(x + 1, y + 1, cell - 2, cell - 2);
      ctx.restore();
    }
    if (it.la) X.text(ctx, it.la, -W / 2, -H / 2 - 36, { font: 'sans', size: 44, weight: 700, color: WHITE, align: 'left' });
    if (it.lb) X.text(ctx, it.lb, W / 2, H / 2 + 64, { font: 'sans', size: 44, weight: 700, color: YEL, align: 'right', alpha: seg(age - hot, 0.6, 1.2) });
  };
  X.SELF.whitney_grid = 0.6;

  // 어두운 연표: 가는 선 위로 빛 점이 지나가며 해마다 사건이 켜짐
  X.D.whitney_years = (ctx, it, k, age, info) => {
    const W = it.w || 1500, [ya, yb] = it.range || [1925, 1942], px = (yr) => -W / 2 + (yr - ya) / (yb - ya) * W;
    const e = eo(seg(age, 0, 0.8));
    ctx.save(); ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-W / 2, 0); ctx.lineTo(-W / 2 + W * e, 0); ctx.stroke(); ctx.restore();
    (it.ev || []).forEach(([yr, s, t, red], i) => {
      const a = age - when(info, t);
      if (a <= 0) return;
      const x = px(yr), up = i % 2 === 0, ea = eo(seg(a, 0, 0.4)), col = red ? RED : YEL;
      ctx.save(); ctx.globalAlpha *= ea;
      const gl = ctx.createRadialGradient(x, 0, 0, x, 0, 34); gl.addColorStop(0, red ? 'rgba(255,90,95,0.9)' : 'rgba(255,230,140,0.9)'); gl.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = gl; ctx.beginPath(); ctx.arc(x, 0, 34, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, 0, 10, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x, up ? -16 : 16); ctx.lineTo(x, up ? -70 : 70); ctx.stroke();
      X.text(ctx, String(yr), x, up ? -96 : 118, { font: 'sans', size: 40, weight: 800, color: col });
      X.text(ctx, s, x, up ? -150 : 172, { font: 'serif', size: 44, color: WHITE, maxW: 360 });
      ctx.restore();
    });
  };
  X.SELF.whitney_years = 0.4;
})();
