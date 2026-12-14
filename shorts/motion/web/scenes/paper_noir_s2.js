// 오픈AI 편 쇼츠 2 전용 맞춤 그림 조각 (이름은 반드시 nxs2_ 로 시작) — 세로 1080×1920, 화면 절대 좌표 (조각 위치는 보통 0, 0)
//   nxs2_ground  세로 패널용 원근 밤 들판 (지평선 hy → 바닥 bot 까지, 앞으로 천천히 다가옴) — nx_ground 를 세로에 맞게 복사
//   nxs2_board   이사회 자리: 세로로 긴 탁자(청사진 또는 분필) 둘레의 자리가 하나씩 생기고, hl 에 한 자리가 실제 얼굴이 되어 to 로 옮겨 가며 커짐
//   nxs2_days    닷새 칸 (분필 네모 다섯): 그려지고, on 의 칸이 금빛(또는 붉게) 켜짐
//   nxs2_lens    분필 돋보기가 길을 따라 훑고 지나간 뒤, seal 에 금빛 봉인(원 + 체크)이 찍힘 (외부 조사)
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
  const glow = (ctx, x, y, r, rgb, a) => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };

  // ---------------------------------------------------------------- 세로 패널 원근 밤 들판
  // it: hy 지평선 · bot 바닥 · vx 소실점 x (모두 화면 절대, 조각 위치 0,0) · speed · a · color
  D.nxs2_ground = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, a = (it.a == null ? 1 : it.a) * Math.min(1, age / (it.fin || 1.0));
    const ox = it.x || 0, oy = it.y || 0, hy = (it.hy == null ? 1150 : it.hy) - oy, bot = (it.bot == null ? 1390 : it.bot) - oy, vx = (it.vx == null ? 540 : it.vx) - ox;
    const W2 = 1600, col = it.color || '214,205,186';
    ctx.save(); ctx.globalAlpha *= a; ctx.lineWidth = 1.2;
    const g = ctx.createLinearGradient(0, hy - 160, 0, hy + 20);
    g.addColorStop(0, 'rgba(255,214,150,0)'); g.addColorStop(1, 'rgba(255,214,150,0.08)');
    ctx.fillStyle = g; ctx.fillRect(vx - W2, hy - 160, W2 * 2, 180);
    const gd = ctx.createLinearGradient(0, hy, 0, bot);                            // 땅은 판보다 조금 더 어둡게
    gd.addColorStop(0, 'rgba(6,7,9,0.35)'); gd.addColorStop(1, 'rgba(6,7,9,0.0)');
    ctx.fillStyle = gd; ctx.fillRect(vx - W2, hy, W2 * 2, bot - hy);
    ctx.strokeStyle = `rgba(${col},0.4)`; ctx.beginPath(); ctx.moveTo(vx - W2, hy); ctx.lineTo(vx + W2, hy); ctx.stroke();
    const depth = bot - hy;
    for (let i = -12; i <= 12; i++) {
      const xb = vx + i * 110; ctx.strokeStyle = `rgba(${col},${0.10 + 0.06 * (1 - Math.abs(i) / 12)})`;
      ctx.beginPath(); ctx.moveTo(vx + (xb - vx) * 0.03, hy); ctx.lineTo(xb + (xb - vx) * 1.4 * depth / 290, bot); ctx.stroke();
    }
    const sp = it.speed == null ? 0.06 : it.speed;
    for (let j = 0; j < 12; j++) {
      const u = ((j / 12 + t * sp) % 1), d = Math.pow(u, 2.2), y = hy + d * depth;
      ctx.strokeStyle = `rgba(${col},${0.04 + 0.18 * d})`; ctx.beginPath(); ctx.moveTo(vx - W2, y); ctx.lineTo(vx + W2, y); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.nxs2_ground = 0.01;

  // ---------------------------------------------------------------- 이사회 자리 (세로)
  // it (화면 절대, 조각 위치 0,0): table [cx, cy, rx, ry] 또는 없음 · seats [[x, y], …] · R 자리 반지름 · six(cue|초) 자리가 하나씩 · step
  //     tone 'blue'(청사진) | 'chalk' · gold [번호…] 금빛 테 자리 · hi 강조 자리 · hl(cue|초) 그 자리가 실제 얼굴로 · to [x, y] 얼굴이 옮겨 갈 곳 · R2 얼굴 반지름
  //     img zoom fx fy 얼굴 사진 · dimTo 나머지 자리 흐려지는 정도 · pre 이미 다 그려진 상태 · tdraw 탁자 그리는 시간
  D.nxs2_board = (ctx, it, k, age, info) => {
    const pre = !!it.pre, ts = pre ? -9 : tt(info, it.six, 0.6), th = tt(info, it.hl, 99), hi = it.hi == null ? -1 : it.hi, ph = E.inOutCubic(seg(age, th, th + 0.9));
    const col = it.tone === 'chalk' ? '239,232,216' : '170,205,235', R = it.R || 58, step = it.step || 0.14;
    const ln = (al, w = 2.5) => { ctx.strokeStyle = `rgba(${col},${al})`; ctx.lineWidth = w; ctx.shadowBlur = 8; ctx.shadowColor = `rgba(${col},0.45)`; };
    ctx.save();
    if (it.table) {                                                                       // 위에서 본 긴 탁자 (세로)
      const [cx, cy, rx, ry] = it.table, pt = pre ? 1 : E.inOutSine(seg(age, 0, it.tdraw || 1.0));
      ln(0.9, 3); ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, -Math.PI / 2, -Math.PI / 2 + TAU * pt); ctx.stroke();
      if (pt > 0.5) { ln(0.35 * (pt - 0.5) * 2, 1.2); ctx.beginPath(); ctx.ellipse(cx, cy, rx - 24, ry - 26, 0, 0, TAU); ctx.stroke();
        ln(0.25 * (pt - 0.5) * 2, 1); ctx.beginPath(); ctx.moveTo(cx, cy - ry - 40); ctx.lineTo(cx, cy + ry + 40); ctx.stroke(); }
    }
    ctx.shadowBlur = 0;
    const seats = it.seats || [], gold = new Set(it.gold || []);
    seats.forEach(([x, y], i) => {
      const f = pre ? 1 : E.outBack(seg(age, ts + i * step, ts + i * step + 0.4)); if (f <= 0) return;
      const me = i === hi, dim = me ? 0 : (it.dimTo == null ? 0.6 : it.dimTo) * ph;
      ctx.save(); ctx.globalAlpha *= (1 - dim); ctx.translate(x, y); ctx.scale(f, f);
      ctx.fillStyle = it.tone === 'chalk' ? 'rgba(14,15,18,0.92)' : 'rgba(10,16,28,0.95)'; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
      if (gold.has(i)) { ctx.strokeStyle = GOLD; ctx.lineWidth = 4; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(232,199,90,0.8)'; }
      else ln(0.9, 2.5);
      ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke(); ctx.shadowBlur = 0;
      ctx.fillStyle = gold.has(i) ? 'rgba(232,199,90,0.6)' : `rgba(${col},0.55)`;            // 사람 모양 (머리 + 어깨)
      ctx.beginPath(); ctx.arc(0, -R * 0.25, R * 0.3, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(0, R * 0.46, R * 0.54, R * 0.36, 0, Math.PI, TAU); ctx.fill();
      ctx.restore();
    });
    if (hi >= 0 && seats[hi] && ph > 0) {                                                 // 그 자리가 실제 얼굴이 되어 옮겨 가며 커짐
      const [x0, y0] = seats[hi], [x1, y1] = it.to || seats[hi], x = M.lerp(x0, x1, ph), y = M.lerp(y0, y1, ph) - Math.sin(ph * Math.PI) * 40, RR = M.lerp(R, it.R2 || 150, ph);
      const img = X.imgs[it.img];
      glow(ctx, x, y, RR * 1.8, '255,226,150', 0.3 * ph);
      ctx.save(); ctx.beginPath(); ctx.arc(x, y, RR, 0, TAU); ctx.clip(); ctx.fillStyle = '#101114'; ctx.fill();
      if (img) { ctx.globalAlpha *= Math.min(1, ph * 1.6); ctx.translate(x, y); ctx.filter = 'saturate(0.7) brightness(0.95) contrast(1.1)'; X.drawImg(ctx, img, RR * 2, RR * 2, { zoom: it.zoom || 6, fx: it.fx, fy: it.fy }); ctx.filter = 'none'; }
      ctx.restore();
      ctx.save(); ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(232,199,90,0.8)';
      ctx.beginPath(); ctx.arc(x, y, RR, -Math.PI / 2, -Math.PI / 2 + TAU * Math.min(1, ph * 1.2)); ctx.stroke(); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxs2_board = 0.01;

  // ---------------------------------------------------------------- 닷새 칸 (분필)
  // it: x y = 가운데 칸 가운데 · days [[숫자, 요일, 색], …] · bw bh gap · draw 그려지는 시간 · pre 이미 그려짐 · on [[칸, cue|초, 'gold'|'red']…] · ns 숫자 크기 · ws 요일 크기
  D.nxs2_days = (ctx, it, k, age, info) => {
    const days = it.days || [], n = days.length, bw = it.bw || 170, bh = it.bh || 130, gap = it.gap || 20, pre = !!it.pre;
    const x0 = -((n - 1) * (bw + gap)) / 2, on = it.on || [];
    days.forEach(([num, wd, c], i) => {
      const cx = x0 + i * (bw + gap), p = pre ? 1 : E.inOutSine(seg(age, (it.t0 || 0.1) + i * 0.12, (it.t0 || 0.1) + i * 0.12 + (it.draw || 0.6)));
      if (p <= 0) return;
      let hot = 0, hc = '232,199,90';
      on.forEach(([j, cue, kind]) => { if (j !== i) return; const tc = tt(info, cue, 99), f = seg(age, tc, tc + 0.45); if (f > hot) { hot = f; hc = kind === 'red' ? '208,101,91' : '232,199,90'; } });
      ctx.save();
      if (hot > 0) { glow(ctx, cx, 0, bw * 0.95, hc, 0.28 * hot); ctx.fillStyle = `rgba(${hc},${0.12 * hot})`; ctx.fillRect(cx - bw / 2, -bh / 2, bw, bh); }
      const L = 2 * (bw + bh), d = L * p;                                                   // 네모가 한 획으로 그려짐
      ctx.strokeStyle = hot > 0.5 ? `rgba(${hc},0.95)` : 'rgba(239,232,216,0.85)'; ctx.lineWidth = hot > 0.5 ? 5 : 3; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.shadowBlur = hot > 0.5 ? 14 : 8; ctx.shadowColor = hot > 0.5 ? `rgba(${hc},0.7)` : 'rgba(240,226,196,0.35)';
      const P = [[cx - bw / 2, -bh / 2], [cx + bw / 2, -bh / 2], [cx + bw / 2, bh / 2], [cx - bw / 2, bh / 2], [cx - bw / 2, -bh / 2]];
      let b = d; ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]);
      for (let q = 1; q < P.length && b > 0; q++) { const l = Math.hypot(P[q][0] - P[q - 1][0], P[q][1] - P[q - 1][1]), u = Math.min(1, b / l); ctx.lineTo(M.lerp(P[q - 1][0], P[q][0], u), M.lerp(P[q - 1][1], P[q][1], u)); b -= l; }
      ctx.stroke(); ctx.shadowBlur = 0;
      const ta = seg(p, 0.6, 1);
      if (ta > 0) {
        ctx.globalAlpha *= ta;
        X.text(ctx, String(num), cx, -bh * 0.12 + (it.ns || 64) * 0.35, { font: 'serif', size: it.ns || 64, color: hot > 0.5 ? (hc === '232,199,90' ? GOLD : '#d0655b') : (c || '#f3efe6') });
        X.text(ctx, wd, cx, bh / 2 - 14, { font: 'hand', size: it.ws || 34, color: '#bdb6a6' });
      }
      ctx.restore();
    });
  };
  X.SELF.nxs2_days = 0.01;
  // ---------------------------------------------------------------- 분필 돋보기 (외부 조사) + 금빛 봉인
  // it (화면 절대, 조각 위치 0,0): path [[x, y]…] 돋보기가 지나는 길 · at(cue|초) 훑기 시작 · dur · R 렌즈 반지름 · seal(cue|초) · sx sy 봉인 자리 · sr 봉인 반지름
  D.nxs2_lens = (ctx, it, k, age, info) => {
    const P = it.path || [], ta = tt(info, it.at, 0), du = it.dur || 1.4, R = it.R || 56, t = info ? info.t : age;
    const u = seg(age, ta, ta + du), ap = seg(age, ta - 0.3, ta) * (1 - seg(age, ta + du, ta + du + 0.4));
    if (ap > 0 && P.length > 1) {
      const L = []; let tot = 0; for (let i = 1; i < P.length; i++) { const l = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); L.push(l); tot += l; }
      let d = E.inOutSine(u) * tot, x = P[0][0], y = P[0][1];
      for (let i = 1; i < P.length; i++) { if (d <= L[i - 1]) { x = M.lerp(P[i - 1][0], P[i][0], d / L[i - 1]); y = M.lerp(P[i - 1][1], P[i][1], d / L[i - 1]); break; } d -= L[i - 1]; x = P[i][0]; y = P[i][1]; }
      ctx.save(); ctx.globalAlpha *= ap;
      glow(ctx, x, y, R * 1.6, '255,236,190', 0.22);
      ctx.fillStyle = 'rgba(200,215,230,0.10)'; ctx.beginPath(); ctx.arc(x, y, R, 0, TAU); ctx.fill();
      ctx.strokeStyle = 'rgba(239,232,216,0.95)'; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(240,226,196,0.5)';
      ctx.beginPath(); ctx.arc(x, y, R, 0, TAU); ctx.stroke();
      ctx.lineWidth = 11; ctx.beginPath(); ctx.moveTo(x + R * 0.72, y + R * 0.72); ctx.lineTo(x + R * 1.65, y + R * 1.65); ctx.stroke();
      ctx.lineWidth = 2.5; ctx.strokeStyle = 'rgba(255,255,255,0.5)'; ctx.beginPath(); ctx.arc(x, y, R * 0.7, Math.PI * 1.1, Math.PI * 1.45); ctx.stroke();
      ctx.restore();
    }
    if (it.seal != null) {
      const ts = tt(info, it.seal, 99), sp = E.outBack(seg(age, ts, ts + 0.5)); if (sp <= 0) return;
      const sx = it.sx || 0, sy = it.sy || 0, sr = it.sr || 56;
      glow(ctx, sx, sy, sr * 2.4, '255,226,150', 0.4 * Math.min(1, sp));
      ctx.save(); ctx.translate(sx, sy); ctx.scale(sp, sp); ctx.strokeStyle = GOLD; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(232,199,90,0.85)'; ctx.fillStyle = 'rgba(30,26,14,0.85)';
      ctx.beginPath(); ctx.arc(0, 0, sr, 0, TAU); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-sr * 0.42, 0); ctx.lineTo(-sr * 0.1, sr * 0.34); ctx.lineTo(sr * 0.5, -sr * 0.36); ctx.stroke(); ctx.restore();
    }
  };
  X.SELF.nxs2_lens = 0.01;
})();
