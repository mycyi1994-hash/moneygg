// 오픈AI 편 어두운 판 — 구간 g3 전용 맞춤 그림 조각 (이름은 반드시 nxg3_ 로 시작). 공통 조각은 paper_noir.js (고치지 말고 필요하면 여기로 복사해 새 이름으로).
// 주의: 엔진이 it.s · it.sc(숫자) 로 조각 전체를 키우므로 크기 값은 side · scl 같은 다른 이름을 씀.
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b';
  const BLUE = '170,205,235';                                                       // 청사진 선
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
  const chalk = (ctx, a = 1, w = 3, col = '239,232,216') => {
    ctx.strokeStyle = `rgba(${col},${0.92 * a})`; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.shadowBlur = 10; ctx.shadowColor = `rgba(${col},0.35)`;
  };
  const glow = (ctx, x, y, r, rgb, a) => {
    if (a <= 0 || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const poly = (ctx, P) => { ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) ctx.lineTo(P[i][0], P[i][1]); ctx.closePath(); };
  const line = (ctx, P) => { ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) ctx.lineTo(P[i][0], P[i][1]); ctx.stroke(); };
  const sfont = (sz, w = 700) => `${w} ${sz}px "Pretendard", sans-serif`;
  const figure = (ctx, x, y, h, a = 1, col = '239,232,216', arm = 0) => {     // 분필 사람 (발 = x,y · 키 h) · arm: 0 내림 1 위로
    const r = h * 0.11; ctx.save(); chalk(ctx, a, Math.max(2, h / 40), col);
    ctx.beginPath(); ctx.arc(x, y - h + r, r, 0, TAU); ctx.stroke();
    line(ctx, [[x, y - h + 2 * r], [x, y - h * 0.42]]);
    line(ctx, [[x, y - h * 0.42], [x - h * 0.13, y]]); line(ctx, [[x, y - h * 0.42], [x + h * 0.13, y]]);
    const sy = y - h + 2.9 * r;
    line(ctx, [[x, sy], [x - h * 0.18, M.lerp(sy + h * 0.24, sy - h * 0.2, arm)]]);
    line(ctx, [[x, sy], [x + h * 0.18, M.lerp(sy + h * 0.24, sy - h * 0.2, arm)]]);
    ctx.restore();
  };
  const reveal = (ctx, p, x0, y0, w, h) => { ctx.beginPath(); ctx.rect(x0, y0, w * p, h); ctx.clip(); };

  // ================================================================ 73·74 파라미터 상자 (부피 = 개수)
  // (x,y) = 앞면 바닥 가운데. it: side 한 변 · land(cue|초) 떨어져 놓이는 때 · fall 떨어지는 시간 · drop 높이 · n 격자 · color 'gold'|'ivory'
  //       ghost 점선 빈 상자 · side2 + grow(cue|초) 커짐 · dim(cue|초) 흐려짐
  D.nxg3_cube = (ctx, it, k, age, info) => {
    const tl = tt(info, it.land, 0), fall = it.fall || 0.5, f = seg(age, tl, tl + fall);
    if (f <= 0) return;
    const t = info ? info.t : age, ghost = !!it.ghost;
    const gr = it.side2 ? E.outBack(seg(age, tt(info, it.grow, 99), tt(info, it.grow, 99) + 0.8)) : 0;
    const s = it.side2 ? M.lerp(it.side, it.side2, gr) : it.side, dx = s * 0.42, dy = -s * 0.3;
    const drop = ghost ? 0 : (1 - f * f) * (it.drop == null ? 380 : it.drop);
    const dim = it.dim != null ? 1 - 0.62 * seg(age, tt(info, it.dim), tt(info, it.dim) + 0.8) : 1;
    const gold = it.color !== 'ivory', rgb = gold ? '232,199,90' : '239,232,216', lit = gold ? '255,226,150' : '243,239,230';
    ctx.save(); ctx.translate(0, -drop); ctx.globalAlpha *= (ghost ? E.outCubic(f) * 0.8 : Math.min(1, f * 3)) * dim;
    const F = [[-s / 2, 0], [s / 2, 0], [s / 2, -s], [-s / 2, -s]];
    const Tp = [[-s / 2, -s], [s / 2, -s], [s / 2 + dx, -s + dy], [-s / 2 + dx, -s + dy]];
    const R = [[s / 2, 0], [s / 2 + dx, dy], [s / 2 + dx, -s + dy], [s / 2, -s]];
    const la = age - (tl + fall);
    if (!ghost) {
      if (la > 0 && la < 1.4) glow(ctx, dx / 2, -s / 2, s * 1.2 + 80, '255,226,160', 0.32 * (1 - la / 1.4));
      ctx.fillStyle = `rgba(${rgb},0.10)`; poly(ctx, F); ctx.fill();
      ctx.fillStyle = `rgba(${rgb},0.17)`; poly(ctx, Tp); ctx.fill();
      ctx.fillStyle = `rgba(${rgb},0.06)`; poly(ctx, R); ctx.fill();
      const n = it.n || Math.max(2, Math.min(12, Math.round(s / 11))), pulse = 0.72 + 0.28 * Math.sin(t * 2.2 + s * 0.1);
      const dt = Math.max(1.6, Math.min(5, (s / n) * 0.18));
      ctx.fillStyle = `rgba(${lit},${0.9 * pulse})`;
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) ctx.fillRect(-s / 2 + ((i + 0.5) / n) * s - dt / 2, -((j + 0.5) / n) * s - dt / 2, dt, dt);
      ctx.fillStyle = `rgba(${lit},${0.5 * pulse})`;
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
        const u = (i + 0.5) / n, w = (j + 0.5) / n;
        ctx.fillRect(-s / 2 + u * s + w * dx - dt / 2, -s + w * dy - dt / 2, dt, dt);
        ctx.fillRect(s / 2 + w * dx - dt / 2, -u * s + w * dy - dt / 2, dt, dt);
      }
    }
    ctx.save(); chalk(ctx, 1, Math.max(2, Math.min(4.5, s / 36)), gold && !ghost ? '240,214,140' : '239,232,216');
    if (ghost) { ctx.setLineDash([10, 9]); ctx.shadowBlur = 0; }
    poly(ctx, F); ctx.stroke(); poly(ctx, Tp); ctx.stroke(); poly(ctx, R); ctx.stroke();
    ctx.restore(); ctx.restore();
    if (!ghost && la > 0 && la < 0.9) {                                             // 놓일 때 분필 가루
      const r = M.rng(7 + Math.round(s)); ctx.save();
      for (let i = 0; i < 22; i++) {
        const sd = r() < 0.5 ? -1 : 1, sp = 40 + r() * (s * 0.7 + 60), x = sd * (s / 2 + la * sp), y = -r() * 14 - la * 34 * r();
        ctx.fillStyle = `rgba(239,232,216,${0.4 * (1 - la / 0.9)})`; ctx.beginPath(); ctx.arc(x, y, 1.5 + r() * 3, 0, TAU); ctx.fill();
      }
      ctx.restore();
    }
  };
  X.SELF.nxg3_cube = 0.01;

  // ================================================================ 75 100만 배: 알갱이 하나 → 한 줄 100 → 한 면 1만 → 정육면체 100만 (물러나며)
  // it: u 최종 알갱이 간격 · row plane cube flash (cue|초) · rdur pdur cdur · z0 처음 배율 · lx ly 숫자 자리(조각 기준, 화면 고정)
  D.nxg3_mega = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, u = it.u || 4.4;
    const t1 = tt(info, it.row, 1.0), t2 = tt(info, it.plane, 3.0), t3 = tt(info, it.cube, 5.0), tf = tt(info, it.flash, 6.5);
    const pr = E.inOutSine(seg(age, t1, t1 + (it.rdur || 1.8))), pp = E.inOutSine(seg(age, t2, t2 + (it.pdur || 1.6))), pc = E.inOutSine(seg(age, t3, t3 + (it.cdur || 1.4)));
    const cf = 1 + 99 * pr, rf = 1 + 99 * pp, lf = 1 + 99 * pc, cols = Math.round(cf), rows = Math.round(rf), lay = Math.round(lf);
    const ddx = 0.5 * u, ddy = -0.38 * u;
    const wd = (cf - 1) * u + (lf - 1) * ddx, ht = (rf - 1) * u - (lf - 1) * ddy;                // 지금 모양의 크기 → 화면에 맞게 물러남
    const Z = Math.max(1, Math.min(it.z0 || 40, (it.fit || 560) / Math.max(1e-3, wd, ht * 1.3)));
    const fx = wd / 2, fy = (-(rf - 1) * u + (lf - 1) * ddy) / 2, fl = seg(age, tf, tf + 0.45), a = Math.min(1, age / 0.6);
    const P = (i, j, l) => [((i * u + l * ddx) - fx) * Z, ((-j * u + l * ddy) - fy) * Z], step = u * Z;
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, 0, Math.min(620, 120 + Math.max(wd, ht) * Z * 0.75), '232,199,90', 0.10 + 0.3 * fl * (0.85 + 0.15 * Math.sin(t * 3)));
    if (step > 12) {                                                                 // 가까이: 빛나는 알갱이
      const R = Math.min(64, step * 0.26);
      for (let i = 0; i < cols; i++) {
        const [x, y] = P(i, 0, 0); if (x < -1150 || x > 1150) continue;
        glow(ctx, x, y, R * 2.8, '255,226,160', i === 0 ? 0.6 : 0.42);
        ctx.fillStyle = 'rgba(255,244,214,0.95)'; ctx.beginPath(); ctx.arc(x, y, Math.max(2, R * 0.42), 0, TAU); ctx.fill();
      }
    } else {
      const ds = Math.max(1.5, step * 0.58), g = Math.round(232 - 22 * fl), b = Math.round(170 - 60 * fl);
      const face = (alpha, fn) => { ctx.fillStyle = `rgba(255,${g},${b},${alpha})`; fn(); };
      if (lay > 1) {
        face(0.5, () => { for (let l = 1; l < lay; l++) for (let j = 0; j < rows; j++) { const [x, y] = P(cols - 1, j, l); ctx.fillRect(x - ds / 2, y - ds / 2, ds, ds); } });
        face(0.72, () => { for (let l = 1; l < lay; l++) for (let i = 0; i < cols; i++) { const [x, y] = P(i, rows - 1, l); ctx.fillRect(x - ds / 2, y - ds / 2, ds, ds); } });
      }
      face(0.95, () => { for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) { const [x, y] = P(i, j, 0); ctx.fillRect(x - ds / 2, y - ds / 2, ds, ds); } });
      if (lay > 1 || rows > 1) {                                                      // 모서리 금빛 선
        const c = [P(0, 0, 0), P(cols - 1, 0, 0), P(cols - 1, rows - 1, 0), P(0, rows - 1, 0)], d = (q) => [q[0] + (lay - 1) * ddx * Z, q[1] + (lay - 1) * ddy * Z];
        ctx.save(); ctx.strokeStyle = `rgba(240,214,140,${0.75})`; ctx.lineWidth = 2; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(232,199,90,0.8)';
        poly(ctx, c); ctx.stroke(); if (lay > 1) { line(ctx, [c[3], d(c[3]), d(c[2]), d(c[1]), c[1]]); line(ctx, [c[2], d(c[2])]); } ctx.restore();
      }
      const [ox, oy] = P(0, 0, 0); glow(ctx, ox, oy, 26, '255,236,190', 0.8);         // GPT-1 = 첫 알갱이 (늘 조금 더 밝게)
    }
    const n = cols * rows * lay, s = n >= 1e6 ? '100만' : n >= 1e4 ? `${Math.floor(n / 1e4)}만` : n.toLocaleString('en-US');
    ctx.restore();
    if (it.lx != null) X.text(ctx, '×' + s, it.lx, it.ly, { font: 'serif', size: it.ls || 84, color: GOLD, align: 'left' });
  };
  X.SELF.nxg3_mega = 0.01;

  // ================================================================ 76 금화 기둥 (하나씩 떨어져 쌓임)
  // (x,y) = 바닥 가운데. it: cols [[dx, 개수], …] · cw 금화 반폭 · at(cue|초) · each 한 개 간격
  D.nxg3_coins = (ctx, it, k, age, info) => {
    const t0 = tt(info, it.at, 0), each = it.each || 0.045, cw = it.cw || 56, ch = cw * 0.3, gap = it.gap || cw * 0.2, t = info ? info.t : age;
    let idx = 0;
    (it.cols || [[0, 30]]).forEach(([dx, n]) => {
      for (let i = 0; i < n; i++, idx++) {
        const st = t0 + idx * each, f = seg(age, st, st + 0.3); if (f <= 0) continue;
        const y = -i * gap - ch, dy = -(1 - f * f) * 200, x = dx + Math.sin(i * 2.7 + dx) * 3;
        ctx.save(); ctx.translate(x, y + dy); ctx.globalAlpha *= Math.min(1, f * 2.5);
        ctx.fillStyle = 'rgba(92,70,24,0.98)'; ctx.fillRect(-cw, 0, cw * 2, gap + 1);                 // 옆 띠
        ctx.beginPath(); ctx.ellipse(0, gap, cw, ch, 0, 0, Math.PI); ctx.fill();
        const g = ctx.createLinearGradient(-cw, 0, cw, 0); g.addColorStop(0, '#8a6a22'); g.addColorStop(0.45, '#f2d27a'); g.addColorStop(1, '#a07a28');
        ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(0, 0, cw, ch, 0, 0, TAU); ctx.fill();
        ctx.strokeStyle = 'rgba(255,236,170,0.9)'; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.ellipse(0, 0, cw * 0.78, ch * 0.72, 0, 0, TAU); ctx.stroke();
        ctx.restore();
      }
      const top = n - 1, done = seg(age, t0 + idx * each, t0 + idx * each + 0.4);
      if (done > 0) { const gx = dx + 0.6 * cw * Math.sin(t * 1.3), gy = -top * gap - ch; glow(ctx, gx, gy, cw * 0.9, '255,244,214', 0.5 * done * (0.6 + 0.4 * Math.sin(t * 2.4 + dx))); }
    });
  };
  X.SELF.nxg3_coins = 0.01;

  // ================================================================ 77·78·79 분필 책 더미
  // (x,y) = 바닥 가운데. it: n 처음 권수 · n2 + grow(cue|초) 늘어남 · bw 폭 · bh 두께 · col 'r,g,b' · dim(cue|초)
  D.nxg3_books = (ctx, it, k, age, info) => {
    const n0 = it.n || 3, n2 = it.n2 || n0, tg = tt(info, it.grow, 99), bw = it.bw || 150, bh = it.bh || 26, r = M.rng(it.seed || 5);
    const dim = it.dim != null ? 1 - 0.6 * seg(age, tt(info, it.dim), tt(info, it.dim) + 0.8) : 1, a0 = Math.min(1, age / 0.5);
    const col = it.col || '239,232,216';
    for (let i = 0; i < n2; i++) {
      const w = bw * (0.86 + r() * 0.22), off = (r() - 0.5) * bw * 0.14, rot = (r() - 0.5) * 0.04;
      const st = i < n0 ? i * 0.06 : tg + (i - n0) * 0.12, f = seg(age, st, st + 0.32); if (f <= 0) continue;
      const y = -(i + 1) * bh, drop = (1 - f * f) * (i < n0 ? 30 : 150);
      ctx.save(); ctx.globalAlpha *= a0 * dim * Math.min(1, f * 2.5); ctx.translate(off, y - drop); ctx.rotate(rot);
      ctx.fillStyle = 'rgba(16,18,22,0.85)'; ctx.fillRect(-w / 2, 0, w, bh - 3);
      chalk(ctx, 1, 2.6, col); ctx.strokeRect(-w / 2, 0, w, bh - 3);
      ctx.lineWidth = 1.4; line(ctx, [[-w / 2 + 12, 4], [-w / 2 + 12, bh - 7]]); line(ctx, [[w / 2 - 8, 6], [w / 2 - 30, 6]]);
      ctx.restore();
    }
  };
  X.SELF.nxg3_books = 0.01;

  // ================================================================ 78 분필 동물: 친칠라(작음) · 고퍼(큼)
  // (x,y) = 발 가운데. it: kind 'chin'|'goph' · scl 크기 · flip 좌우 · draw 그리는 시간 · win(cue|초) 금빛 · lose(cue|초) 흐려짐
  const CHIN = (c) => {
    c.beginPath(); c.ellipse(0, -72, 72, 70, 0, 0, TAU); c.stroke();                                 // 몸
    c.beginPath(); c.arc(58, -138, 46, 0, TAU); c.stroke();                                          // 머리
    c.beginPath(); c.ellipse(34, -200, 22, 38, -0.35, 0, TAU); c.stroke();                           // 큰 귀 둘
    c.beginPath(); c.ellipse(76, -206, 20, 36, 0.12, 0, TAU); c.stroke();
    c.beginPath(); c.arc(76, -144, 5, 0, TAU); c.fill();                                             // 눈 · 코 · 수염
    c.beginPath(); c.arc(103, -128, 3.5, 0, TAU); c.fill();
    [[-8], [4], [14]].forEach(([d]) => { c.beginPath(); c.moveTo(102, -126); c.lineTo(150, -128 + d * 1.6); c.stroke(); });
    c.beginPath(); c.moveTo(-62, -40); c.bezierCurveTo(-130, -60, -140, -150, -96, -168); c.stroke();  // 꼬리 (복슬)
    for (let i = 0; i < 7; i++) { const u = i / 6, x = M.lerp(-70, -100, u) - Math.sin(u * 3) * 34, y = M.lerp(-48, -164, u); c.beginPath(); c.moveTo(x, y); c.lineTo(x - 22, y - 6); c.stroke(); }
    c.beginPath(); c.ellipse(18, -4, 18, 7, 0, 0, TAU); c.stroke(); c.beginPath(); c.ellipse(60, -4, 18, 7, 0, 0, TAU); c.stroke();
    c.beginPath(); c.moveTo(66, -96); c.quadraticCurveTo(84, -84, 80, -64); c.stroke();             // 앞발
  };
  const GOPH = (c) => {
    c.beginPath(); c.ellipse(0, -68, 125, 66, 0, 0, TAU); c.stroke();                                // 긴 몸
    c.beginPath(); c.ellipse(-120, -96, 56, 48, 0.1, 0, TAU); c.stroke();                            // 머리
    c.beginPath(); c.arc(-98, -142, 11, 0, TAU); c.stroke();                                         // 작은 귀
    c.beginPath(); c.arc(-142, -110, 5, 0, TAU); c.fill();                                           // 눈
    c.beginPath(); c.arc(-174, -92, 4, 0, TAU); c.fill();                                            // 코
    c.strokeRect(-166, -72, 9, 20); c.strokeRect(-156, -72, 9, 20);                                   // 앞니 둘
    c.beginPath(); c.arc(-112, -76, 22, 0.2, Math.PI - 0.2); c.stroke();                             // 볼주머니
    [[-6], [6]].forEach(([d]) => { c.beginPath(); c.moveTo(-172, -88); c.lineTo(-216, -92 + d * 2); c.stroke(); });
    [-92, -40, 40, 92].forEach((x) => { c.beginPath(); c.moveTo(x, -10); c.lineTo(x - 8, 0); c.moveTo(x, -10); c.lineTo(x + 2, 0); c.moveTo(x, -10); c.lineTo(x + 10, -2); c.stroke(); });   // 발톱
    c.beginPath(); c.moveTo(122, -48); c.quadraticCurveTo(160, -40, 172, -24); c.stroke();          // 짧은 꼬리
    for (let i = 0; i < 6; i++) { const x = -60 + i * 26; c.beginPath(); c.moveTo(x, -118); c.lineTo(x + 10, -104); c.stroke(); }   // 털결
  };
  D.nxg3_critter = (ctx, it, k, age, info) => {
    const sc = it.scl || 1, p = E.inOutSine(seg(age, 0, it.draw || 1.2)), t = info ? info.t : age;
    const win = it.win != null ? seg(age, tt(info, it.win), tt(info, it.win) + 0.7) : 0, lose = it.lose != null ? seg(age, tt(info, it.lose), tt(info, it.lose) + 0.8) : 0;
    ctx.save(); ctx.scale((it.flip ? -1 : 1) * sc, sc);
    if (win > 0) {                                                                     // 이긴 쪽: 금빛 후광 + 빛살
      glow(ctx, 20, -120, 230, '255,220,140', 0.38 * win * (0.85 + 0.15 * Math.sin(t * 3)));
      ctx.save(); ctx.strokeStyle = `rgba(255,226,150,${0.5 * win})`; ctx.lineWidth = 3 / sc;
      for (let i = 0; i < 12; i++) { const a = -Math.PI * 0.95 + (i / 11) * Math.PI * 0.9, r0 = 250, r1 = 250 + 40 * win; ctx.beginPath(); ctx.moveTo(20 + Math.cos(a) * r0, -110 + Math.sin(a) * r0); ctx.lineTo(20 + Math.cos(a) * r1, -110 + Math.sin(a) * r1); ctx.stroke(); }
      ctx.restore();
    }
    ctx.save(); reveal(ctx, p, -260, -320, 520, 360);
    const col = win > 0 ? '255,222,140' : '239,232,216';
    ctx.globalAlpha *= 1 - 0.62 * lose; chalk(ctx, 1, 4 / sc, col); ctx.fillStyle = `rgba(${col},0.95)`;
    (it.kind === 'goph' ? GOPH : CHIN)(ctx);
    ctx.restore(); ctx.restore();
  };
  X.SELF.nxg3_critter = 0.01;

  const GLY = ['가', '나', '글', '말', '책', '빛', 'the', 'a', 'of', '文', '字', 'ん', 'A', 'e', 's', '의', '을', 'and', 'is', '和'];   // 79 지층 글자

  // ================================================================ 80 덜 틀린다 —(믿음의 실)→ 똑똑해진다, 그 실에 돈(문)이 매달림
  // 패널 절대 좌표 (x=0,y=0 으로 둠). it: line(cue|초) 직선 · right(cue|초) 건너편 · belief(cue|초) 실 · biz(cue|초) 문이 매달리고 금화가 실을 탐
  D.nxg3_bridge = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, gy = it.gy || 560, L0 = it.l0 || 790, R0 = it.r0 || 1130;
    const pl = E.inOutSine(seg(age, tt(info, it.line, 0.2), tt(info, it.line, 0.2) + 1.2)), pr = E.outCubic(seg(age, tt(info, it.right, 3), tt(info, it.right, 3) + 0.9));
    const tb = tt(info, it.belief, 5), pb = E.inOutSine(seg(age, tb, tb + 1.1)), tz = tt(info, it.biz, 8), pz = seg(age, tz, tz + 1.0);
    const a = Math.min(1, age / 0.6), cliffL = [[100, gy], [L0, gy], [L0 + 24, gy + 60], [L0 - 6, gy + 140], [L0 + 30, gy + 230], [L0 + 6, 880]];
    const cliffR = [[1820, gy], [R0, gy], [R0 - 22, gy + 70], [R0 + 10, gy + 150], [R0 - 26, gy + 240], [R0 - 4, 880]];
    ctx.save(); ctx.globalAlpha *= a;
    const gg = ctx.createLinearGradient(0, gy, 0, 880); gg.addColorStop(0, 'rgba(0,0,0,0.0)'); gg.addColorStop(1, 'rgba(0,0,0,0.65)');   // 골짜기 어둠
    ctx.fillStyle = gg; ctx.fillRect(L0, gy, R0 - L0, 880 - gy);
    ctx.save(); chalk(ctx, 1, 3); line(ctx, cliffL); ctx.lineWidth = 1.4; ctx.globalAlpha *= 0.5;
    for (let i = 0; i < 9; i++) { const y = gy + 30 + i * 30; line(ctx, [[L0 - 40 - (i % 3) * 30, y], [L0 - 4 + (i % 2) * 14, y + 16]]); }
    ctx.restore();
    if (pr > 0) { ctx.save(); ctx.globalAlpha *= pr; chalk(ctx, 1, 3); line(ctx, cliffR); ctx.lineWidth = 1.4; ctx.globalAlpha *= 0.5;
      for (let i = 0; i < 9; i++) { const y = gy + 30 + i * 30; line(ctx, [[R0 + 40 + (i % 3) * 30, y], [R0 + 4 - (i % 2) * 14, y + 16]]); } ctx.restore(); }
    const ax = [190, 200], bx = [L0 - 20, gy - 40];                                      // 직선 (손실이 곧게 줄어듦)
    ctx.save(); chalk(ctx, 0.55, 2); line(ctx, [[160, 170], [160, gy - 20], [L0 - 10, gy - 20]]); ctx.restore();
    if (pl > 0) { ctx.save(); chalk(ctx, 1, 6, '239,232,216'); line(ctx, [ax, [M.lerp(ax[0], bx[0], pl), M.lerp(ax[1], bx[1], pl)]]); ctx.restore(); }
    const sag = 16 + 46 * E.outCubic(pz), mid = (L0 - 20 + R0 + 20) / 2;
    const ty = (u) => gy - 40 + Math.sin(u * Math.PI) * sag + (u * 0);                 // 실 (양 끝 높이 같음)
    if (pb > 0) {
      ctx.save(); ctx.strokeStyle = GOLD; ctx.lineWidth = 3; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(232,199,90,0.9)';
      ctx.beginPath(); for (let i = 0; i <= 40 * pb; i++) { const u = i / 40, x = M.lerp(L0 - 20, R0 + 20, u); i ? ctx.lineTo(x, ty(u)) : ctx.moveTo(x, ty(u)); } ctx.stroke();
      if (pb < 1) glow(ctx, M.lerp(L0 - 20, R0 + 20, pb), ty(pb), 34, '255,240,200', 0.9);
      ctx.restore();
    }
    if (pz > 0) {
      ctx.save(); ctx.translate(mid, ty(0.5)); ctx.globalAlpha *= Math.min(1, pz * 1.5);           // 실 가운데에 매달린 불 켜진 문 (첫 장면의 그 문)
      D.nx_hang(ctx, { len: 110, r: 56, body: 'gate' }, 1, age - tz, { t, at: () => null });
      ctx.restore();
      for (let i = 0; i < 18; i++) {                                                   // 금화가 실을 타고 문으로
        const u = ((t * 0.32 + i / 18) % 1) * 0.5, x = M.lerp(L0 - 20, R0 + 20, u), y = ty(u) - 7;
        ctx.fillStyle = `rgba(255,214,120,${0.9 * Math.sin((u / 0.5) * Math.PI) * Math.min(1, pz * 2)})`; ctx.beginPath(); ctx.ellipse(x, y, 7, 4, 0, 0, TAU); ctx.fill();
      }
    }
    ctx.restore();
  };
  X.SELF.nxg3_bridge = 0.01;

  // ================================================================ 81 칩이 금화로 찍혀 나옴 → 가장 높은 받침대 위, 조명 아래
  // (x,y) = 처음 칩 자리. it: mint(cue|초) · rare(cue|초) 받침대로 오름 · maybe(cue|초) 빛이 흔들림
  D.nxg3_coin = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tm = tt(info, it.mint, 2), tr = tt(info, it.rare, 5), tq = tt(info, it.maybe, 99);
    const pc = E.inOutSine(seg(age, 0.1, 1.2)), pm = seg(age, tm, tm + 0.25), rise = E.inOutCubic(seg(age, tr - 0.3, tr + 0.9)), q = seg(age, tq, tq + 0.4);
    const R = it.r || 132, cy = M.lerp(0, -170, rise);
    if (rise > 0) {                                                                     // 받침대 셋 (가운데가 가장 높음) + 조명
      ctx.save(); ctx.globalAlpha *= rise;
      const cone = ctx.createLinearGradient(0, -440, 0, 120); cone.addColorStop(0, 'rgba(255,236,190,0.0)'); cone.addColorStop(0.3, 'rgba(255,236,190,0.16)'); cone.addColorStop(1, 'rgba(255,236,190,0.04)');
      ctx.fillStyle = cone; poly(ctx, [[-40, -440], [40, -440], [230, 130], [-230, 130]]); ctx.fill();
      chalk(ctx, 1, 3);
      [[0, 30, 230, 'c'], [-420, 210, 170, 'gold'], [420, 210, 170, 'oil']].forEach(([px, top, pw, kind]) => {
        ctx.strokeRect(px - pw / 2, top, pw, 330 - top); line(ctx, [[px - pw / 2 - 18, top], [px + pw / 2 + 18, top]]);
        if (kind === 'gold') { ctx.save(); ctx.globalAlpha *= 0.6; poly(ctx, [[px - 60, top - 6], [px + 60, top - 6], [px + 40, top - 46], [px - 40, top - 46]]); ctx.stroke(); ctx.restore(); }
        if (kind === 'oil') { ctx.save(); ctx.globalAlpha *= 0.6; ctx.beginPath(); ctx.moveTo(px, top - 92); ctx.bezierCurveTo(px + 44, top - 40, px + 34, top - 6, px, top - 6); ctx.bezierCurveTo(px - 34, top - 6, px - 44, top - 40, px, top - 92); ctx.stroke(); ctx.restore(); }
      });
      ctx.restore();
    }
    if (pm < 1) {                                                                       // 분필 칩 (찍히기 전)
      ctx.save(); ctx.globalAlpha *= 1 - pm; reveal(ctx, pc, -200, -200, 400, 400);
      X.I.oa_chip(ctx, 0, 0, 1.9, { color: IVORY, fill: 'rgba(14,16,20,0.9)', width: 4 }); ctx.restore();
    }
    if (pm > 0) {
      const fl = Math.exp(-(age - tm) * 3.2);                                            // 찍히는 순간 번쩍 + 동심원
      glow(ctx, 0, cy, 420, '255,240,200', 0.7 * fl);
      for (let i = 0; i < 3; i++) { const u = seg(age, tm + i * 0.12, tm + i * 0.12 + 0.9); if (u > 0 && u < 1) { ctx.save(); ctx.strokeStyle = `rgba(255,226,150,${0.6 * (1 - u)})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, cy, R + u * 240, 0, TAU); ctx.stroke(); ctx.restore(); } }
      const spin = Math.exp(-(age - tm) * 1.3) * 9, sx = Math.max(0.06, Math.abs(Math.cos(spin))), wob = q > 0 ? Math.sin(t * 9) * 0.04 * q : 0;
      ctx.save(); ctx.translate(0, cy); ctx.rotate(wob); ctx.scale(sx, 1);
      glow(ctx, 0, 0, R * 2.1, '255,214,130', 0.35 * (q > 0 ? 0.6 + 0.4 * Math.abs(Math.sin(t * 7)) : 1));
      const g = ctx.createRadialGradient(-R * 0.3, -R * 0.35, R * 0.1, 0, 0, R);
      g.addColorStop(0, '#fff0b8'); g.addColorStop(0.5, '#e8c75a'); g.addColorStop(1, '#8f6a1e');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
      ctx.strokeStyle = 'rgba(120,86,22,0.9)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, R * 0.86, 0, TAU); ctx.stroke();
      X.I.oa_chip(ctx, 0, 0, R / 150, { color: 'rgba(110,78,18,0.95)', fill: 'rgba(0,0,0,0)', width: 5 });   // 금화에 새겨진 칩
      const sh = ((t * 0.35) % 1.6) - 0.3; if (sh > 0 && sh < 1) { ctx.save(); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.clip(); const x = M.lerp(-R * 1.4, R * 1.4, sh);
        const gs = ctx.createLinearGradient(x - 40, 0, x + 40, 0); gs.addColorStop(0, 'rgba(255,255,255,0)'); gs.addColorStop(0.5, 'rgba(255,255,240,0.5)'); gs.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = gs; ctx.fillRect(-R, -R, 2 * R, 2 * R); ctx.restore(); }
      ctx.restore();
    }
  };
  X.SELF.nxg3_coin = 0.01;

  // ================================================================ 82 땅에 눕힌 그래프(10배 눈금 판) 위의 직선 → 판이 발밑으로 지나가고, 판 밖은 점선이 안개 속으로
  // 패널 절대 좌표. it: vx hy 소실점 · F 초점 · Hc 눈높이 · X 직선의 가로 자리 · zf0 판의 먼 끝(처음) · v 앞으로 가는 빠르기
  D.nxg3_ray = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, vx = it.vx || 1180, hy = it.hy || 400, F = it.F || 700, Hc = it.Hc || 1, Xl = it.X == null ? -1.45 : it.X, v = it.v || 0.85;
    const a = Math.min(1, age / 0.8), go = age * v, pt = (X, z) => [vx + X * F / z, hy + Hc * F / z];
    const zn = Math.max(0.35, 0.6 - go), zf = (it.zf0 || 6) - go, PX0 = Xl - 1.7, PX1 = Xl + 1.1;
    ctx.save(); ctx.globalAlpha *= a; ctx.lineCap = 'round';
    if (zf > 0.4) {                                                                        // 땅에 누운 그래프 판 (청사진 유리)
      const z0 = Math.max(0.4, zn), P = [pt(PX0, z0), pt(PX1, z0), pt(PX1, zf), pt(PX0, zf)];
      ctx.fillStyle = 'rgba(19,35,58,0.55)'; poly(ctx, P); ctx.fill();
      ctx.strokeStyle = 'rgba(170,205,235,0.75)'; ctx.lineWidth = 2.5; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(170,205,235,0.5)'; poly(ctx, P); ctx.stroke();
      ctx.shadowBlur = 0;
      for (let q = 1; q < 8; q++) {                                                         // 10배 눈금 (가로줄 · 세로줄)
        const zq = (it.zf0 || 6) * Math.pow(0.68, q) + 0 - go; if (zq <= z0 || zq >= zf) continue;
        const [x0, y0] = pt(PX0, zq), [x1] = pt(PX1, zq); ctx.strokeStyle = 'rgba(170,205,235,0.3)'; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y0); ctx.stroke();
      }
      for (let q = 1; q < 4; q++) { const X = M.lerp(PX0, PX1, q / 4), A = pt(X, z0), B = pt(X, zf); ctx.strokeStyle = 'rgba(170,205,235,0.22)'; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.stroke(); }
      const A = pt(Xl, z0), B = pt(Xl, zf);                                                 // 판 위 직선 (재어 본 구간, 실선)
      ctx.strokeStyle = '#e8c75a'; ctx.lineWidth = 7; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(232,199,90,0.9)'; ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.stroke();
      ctx.shadowBlur = 0;
      [0.82, 0.55, 0.3].forEach((u, i) => { const zq = M.lerp(z0, zf, u); if (zq < 0.5) return; const [x, y] = pt(Xl, zq); glow(ctx, x, y, 40 / zq + 8, '255,236,190', 0.7); });   // 재어 본 점들
    }
    for (let d = Math.max(zf, 0.5); d < 60; d += 0.22) {                                     // 판 밖: 점선이 안개 속으로
      const z1 = d + 0.22, fog = Math.max(0, 1 - (d - Math.max(zf, 0.5)) / 26) * Math.max(0, 1 - d / 40); if (fog <= 0) break;
      if (Math.floor((d + go) * 2.6) % 2) continue;
      const [x0, y0] = pt(Xl, d), [x1, y1] = pt(Xl, z1);
      ctx.strokeStyle = `rgba(232,199,90,${0.7 * fog})`; ctx.lineWidth = Math.max(1, 7 / d); ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(232,199,90,0.6)';
      ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    }
    ctx.shadowBlur = 0;
    const fg = ctx.createLinearGradient(0, hy - 130, 0, hy + 110);                           // 지평선 안개
    fg.addColorStop(0, 'rgba(150,160,175,0)'); fg.addColorStop(0.55, 'rgba(150,160,175,0.24)'); fg.addColorStop(1, 'rgba(150,160,175,0)');
    ctx.fillStyle = fg; ctx.fillRect(-200, hy - 130, 2400, 240);
    ctx.restore();
  };
  X.SELF.nxg3_ray = 0.01;

  // ================================================================ 83·84 글자 탑 300개 (사람 평생 = 탑 하나)
  // 패널 절대 좌표. it: ox oy 맨 앞 오른쪽 탑(사람 몫) 바닥 · rows cols · cu [dx,dy] 열 방향 · rv [dx,dy] 줄 방향 · tw th 탑 폭·높이
  //     rise(cue|초) 나머지 탑이 솟음 · dim(cue|초) 기계 탑이 식음 · one(cue|초) 사람 탑이 솟음 (없으면 처음부터)
  D.nxg3_field = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.rows || 15, C = it.cols || 20, cu = it.cu || [-58, -5], rv = it.rv || [-18, -26], tw = it.tw || 34, th = it.th || 150;
    const tr = tt(info, it.rise, 99), dm = it.dim != null ? seg(age, tt(info, it.dim), tt(info, it.dim) + 1.0) : 0, t1 = tt(info, it.one, -1);
    const sx = tw * 0.32, sy = -tw * 0.24;
    for (let r = R - 1; r >= 0; r--) for (let c = C - 1; c >= 0; c--) {
      const me = r === 0 && c === 0, st = me ? t1 : tr + (r + c) * 0.028, f0 = seg(age, st, st + (me ? 0.8 : 0.45)), f = me ? E.outCubic(f0) : E.outBack(f0);
      if (f0 <= 0) continue;
      const sc = 1 - r * 0.022, x = it.ox + c * cu[0] + r * rv[0], y = it.oy + c * cu[1] + r * rv[1], w = tw * sc, h = th * sc * f;
      const rgb = me ? '232,199,90' : dm > 0 ? `${Math.round(M.lerp(239, 150, dm))},${Math.round(M.lerp(232, 170, dm))},${Math.round(M.lerp(216, 190, dm))}` : '239,232,216';
      const al = me ? 1 : 1 - 0.45 * dm;
      ctx.save(); ctx.globalAlpha *= al;
      ctx.fillStyle = 'rgba(20,24,32,0.94)'; poly(ctx, [[x + w, y], [x + w + sx * sc, y + sy * sc], [x + w + sx * sc, y - h + sy * sc], [x + w, y - h]]); ctx.fill();
      poly(ctx, [[x, y - h], [x + w, y - h], [x + w + sx * sc, y - h + sy * sc], [x + sx * sc, y - h + sy * sc]]); ctx.fill();
      ctx.fillRect(x, y - h, w, h);
      ctx.strokeStyle = `rgba(${rgb},${me ? 0.95 : 0.78})`; ctx.lineWidth = me ? 2.4 : 1.3; ctx.strokeRect(x, y - h, w, h);
      ctx.strokeStyle = `rgba(${rgb},${me ? 0.8 : 0.55})`; ctx.lineWidth = me ? 1.6 : 1;      // 글줄 무늬
      const rr = M.rng(r * 31 + c * 7 + 3);
      ctx.beginPath(); for (let yy = y - 6; yy > y - h + 4; yy -= Math.max(4, 7 * sc)) { const l = w * (0.35 + rr() * 0.5); ctx.moveTo(x + 4, yy); ctx.lineTo(x + 4 + l, yy); } ctx.stroke();
      if (me) glow(ctx, x + w / 2, y - h / 2, h * 0.8, '255,220,140', 0.22 + 0.08 * Math.sin(t * 2));
      ctx.restore();
    }
  };
  X.SELF.nxg3_field = 0.01;

  // ================================================================ 85 어두운 유리 휴대폰 속 대화 (다음 낱말 맞히기가 대화가 됨)
  // it: w · user(cue|초) 내 말이 쳐짐 · reply(cue|초) 답이 낱말 하나씩 · uq 내 말 줄들 · rq 답 줄들
  D.nxg3_chat = (ctx, it, k, age, info) => {
    const W = it.w || 400, H = W * 1.9, x0 = -W / 2, y0 = -H / 2, a = E.outCubic(seg(age, 0, 0.9)), t = info ? info.t : age;
    const rrp = (x, y, w, h, r) => { const p = new Path2D(); p.roundRect(x, y, w, h, r); return p; };
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(0, (1 - a) * 30);
    const body = rrp(x0, y0, W, H, 36); ctx.fillStyle = 'rgba(10,12,17,0.94)'; ctx.fill(body);
    const g = ctx.createLinearGradient(0, y0, 0, y0 + H * 0.55); g.addColorStop(0, 'rgba(127,179,200,0.16)'); g.addColorStop(1, 'rgba(127,179,200,0)'); ctx.fillStyle = g; ctx.fill(body);
    ctx.shadowBlur = 22; ctx.shadowColor = 'rgba(239,232,216,0.35)'; ctx.strokeStyle = 'rgba(239,232,216,0.75)'; ctx.lineWidth = 3; ctx.stroke(body); ctx.shadowBlur = 0;
    ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 2; line(ctx, [[-34, y0 + 26], [34, y0 + 26]]);
    const fs = it.fs || 30, lh = fs * 1.35, tu = tt(info, it.user, 0.5), tr = tt(info, it.reply, 2.0);
    const uq = it.uq || ['오늘 저녁 메뉴', '추천해 줘'], rq = it.rq || ['오늘은 따뜻한', '김치찌개 어때요?'];
    ctx.font = sfont(fs);
    const uAll = uq.join('\n'), nU = Math.max(0, Math.min(uAll.length, Math.floor((age - tu) / 0.055)));
    if (age > tu) {                                                                      // 내 말풍선 (오른쪽)
      const ls = uAll.slice(0, nU).split('\n'), bw = Math.max(...uq.map((s) => ctx.measureText(s).width)) + 44, bh = uq.length * lh + 26, bx = W / 2 - 24 - bw, by = y0 + 90;
      ctx.fillStyle = 'rgba(239,232,216,0.10)'; ctx.fill(rrp(bx, by, bw, bh, 22)); ctx.strokeStyle = 'rgba(239,232,216,0.6)'; ctx.lineWidth = 2; ctx.stroke(rrp(bx, by, bw, bh, 22));
      ls.forEach((s, i) => X.text(ctx, s, bx + 22, by + 18 + fs * 0.9 + i * lh, { font: 'sans', size: fs, color: '#f3efe6', align: 'left', weight: 700 }));
    }
    if (age > tr) {                                                                      // 기계의 답 (왼쪽): 낱말이 하나씩, 새 낱말은 금빛
      const words = []; rq.forEach((s, li) => s.split(' ').forEach((w) => words.push([w, li])));
      const per = it.per || 0.32, nW = Math.min(words.length, Math.floor((age - tr) / per) + 1);
      const bw = Math.max(...rq.map((s) => ctx.measureText(s).width)) + 44, bh = rq.length * lh + 26, bx = x0 + 24, by = y0 + 90 + uq.length * lh + 60;
      ctx.fillStyle = 'rgba(232,199,90,0.08)'; ctx.fill(rrp(bx, by, bw, bh, 22)); ctx.strokeStyle = 'rgba(232,199,90,0.55)'; ctx.lineWidth = 2; ctx.stroke(rrp(bx, by, bw, bh, 22));
      const cx = [0, 0]; let lastX = bx + 22, lastY = by + 18 + fs * 0.9;
      words.slice(0, nW).forEach(([w, li], i) => {
        const age2 = age - tr - i * per, hot = i === nW - 1 && age2 < 0.45;
        const xx = bx + 22 + cx[li], yy = by + 18 + fs * 0.9 + li * lh;
        if (hot) glow(ctx, xx + ctx.measureText(w).width / 2, yy - fs * 0.35, fs * 1.6, '255,214,130', 0.45 * (1 - age2 / 0.45));
        X.text(ctx, w, xx, yy, { font: 'sans', size: fs, color: hot ? GOLD : '#f3efe6', align: 'left', weight: 700 });
        cx[li] += ctx.measureText(w + ' ').width; lastX = bx + 22 + cx[li]; lastY = yy;
      });
      if (nW < words.length || Math.floor(t * 2) % 2 === 0) { ctx.fillStyle = GOLD; ctx.fillRect(lastX, lastY - fs * 0.8, 4, fs); }
    }
    const ib = rrp(x0 + 22, y0 + H - 110, W - 44, 70, 30); ctx.strokeStyle = 'rgba(239,232,216,0.4)'; ctx.lineWidth = 2; ctx.stroke(ib);   // 입력 칸
    ctx.restore();
  };
  X.SELF.nxg3_chat = 0.01;

  // ================================================================ 86 지구 위에 말풍선 불빛이 번져 나감 + 닷새 점
  // 패널 절대 좌표. it: cx cy R 지구 · t0 t1 (cue|초) 불빛이 늘어나는 구간 · n 최대 · days [x,y,간격] 닷새 점 · dEnd(cue|초) 닷새 점이 다 차는 때
  D.nxg3_sparks = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, cx = it.cx || 960, cy = it.cy || 440, R = it.R || 400, N = it.n || 320;
    const a0 = tt(info, it.t0, 0.3), a1 = tt(info, it.t1, 5), p = seg(age, a0, a1), cnt = Math.floor(N * (Math.exp(3.2 * p) - 1) / (Math.exp(3.2) - 1));
    const r = M.rng(it.seed || 77);
    for (let i = 0; i < N; i++) {
      const ang = r() * TAU, rad = Math.sqrt(r()) * R * 0.92, x = cx + Math.cos(ang) * rad, y = cy + Math.sin(ang) * rad * 0.96, ph = r() * 6, born = a0 + (a1 - a0) * Math.log(1 + (i / N) * (Math.exp(3.2) - 1)) / 3.2;
      if (i >= cnt && age < born) continue;
      const f = E.outBack(seg(age, born, born + 0.35)), tw = 0.65 + 0.35 * Math.sin(t * 2.5 + ph); if (f <= 0) continue;
      ctx.save(); ctx.translate(x, y); ctx.scale(f, f);
      glow(ctx, 0, 0, 22, '255,214,130', 0.35 * tw);
      ctx.fillStyle = `rgba(255,226,150,${0.92 * tw})`; ctx.beginPath(); ctx.roundRect(-9, -7, 18, 12, 4); ctx.fill();
      ctx.beginPath(); ctx.moveTo(-3, 5); ctx.lineTo(-7, 10); ctx.lineTo(2, 5); ctx.fill();
      ctx.restore();
    }
    if (it.days) {                                                                       // 닷새: 다섯 점이 하나씩 참
      const [dx, dy, gap] = it.days, e0 = tt(info, it.dStart, 0.2), e1 = tt(info, it.dEnd, 2.0);
      for (let i = 0; i < 5; i++) {
        const on = seg(age, e0 + (e1 - e0) * i / 4.5, e0 + (e1 - e0) * i / 4.5 + 0.3), x = dx + (i - 2) * gap;
        ctx.save(); ctx.strokeStyle = 'rgba(239,232,216,0.8)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(x, dy, 13, 0, TAU); ctx.stroke();
        if (on > 0) { glow(ctx, x, dy, 30, '255,214,130', 0.5 * on); ctx.fillStyle = `rgba(232,199,90,${on})`; ctx.beginPath(); ctx.arc(x, dy, 10, 0, TAU); ctx.fill(); }
        ctx.restore();
      }
    }
  };
  X.SELF.nxg3_sparks = 0.01;

  // ================================================================ 87 청사진 관: 2019년 가는 관 옆에 굵은 관이 이어 붙고 금빛이 흘러 들어감
  // 패널 절대 좌표. it: ext(cue|초) 굵은 관 · more(cue|초) 흐름 · ten(cue|초) 받는 쪽 차오름 · d1 d2 관 지름(넓이 10배 = 지름 √10배)
  D.nxg3_pipe = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, te = tt(info, it.ext, 1), tm = tt(info, it.more, 2), tn = tt(info, it.ten, 4);
    const L = [330, 470], Rr = [1590, 470], tw = 340, th = 440, d1 = it.d1 || 18, d2 = it.d2 || 57, y1 = 330, y2 = 580, xa = L[0] + tw / 2, xb = Rr[0] - tw / 2;
    const pe = E.inOutSine(seg(age, te, te + 1.3)), pm = seg(age, tm, tm + 0.8), pn = E.inOutSine(seg(age, tn, tn + 1.6)), a = Math.min(1, age / 0.6);
    const bl = (al, w = 2.5) => { ctx.strokeStyle = `rgba(${BLUE},${al})`; ctx.lineWidth = w; ctx.shadowBlur = 8; ctx.shadowColor = `rgba(${BLUE},0.4)`; };
    ctx.save(); ctx.globalAlpha *= a; ctx.lineCap = 'round';
    [L, Rr].forEach(([x, y], i) => {                                                      // 탱크 둘
      bl(0.9, 3); ctx.beginPath(); ctx.roundRect(x - tw / 2, y - th / 2, tw, th, 26); ctx.stroke();
      const lv = i === 0 ? 0.82 : M.lerp(0.08, 0.7, pn), top = y + th / 2 - th * lv;
      ctx.save(); ctx.beginPath(); ctx.roundRect(x - tw / 2 + 6, y - th / 2 + 6, tw - 12, th - 12, 20); ctx.clip();
      const g = ctx.createLinearGradient(0, top, 0, y + th / 2); g.addColorStop(0, 'rgba(232,199,90,0.55)'); g.addColorStop(1, 'rgba(232,199,90,0.18)');
      ctx.fillStyle = g; ctx.fillRect(x - tw / 2, top + Math.sin(t * 2 + i) * 3, tw, y + th / 2 - top);
      ctx.strokeStyle = 'rgba(255,226,150,0.9)'; ctx.lineWidth = 2; ctx.beginPath(); for (let xx = x - tw / 2; xx <= x + tw / 2; xx += 10) { const yy = top + Math.sin(t * 2 + i + xx * 0.04) * 3; xx === x - tw / 2 ? ctx.moveTo(xx, yy) : ctx.lineTo(xx, yy); } ctx.stroke();
      ctx.restore();
      bl(0.35, 1.2); for (let q = 1; q < 6; q++) line(ctx, [[x + tw / 2 - 26, y - th / 2 + q * th / 6], [x + tw / 2 - 8, y - th / 2 + q * th / 6]]);   // 눈금
    });
    const pipe = (y, d, p, al) => {                                                       // 관 (위·아래 선 + 이음매)
      const x1 = M.lerp(xa, xb, p); bl(al, 2.5); line(ctx, [[xa, y - d / 2], [x1, y - d / 2]]); line(ctx, [[xa, y + d / 2], [x1, y + d / 2]]);
      for (let x = xa + 110; x < x1 - 4; x += 150) { bl(al * 0.8, 2); ctx.strokeRect(x - 6, y - d / 2 - 8, 12, d + 16); }
      if (p > 0 && p < 1) glow(ctx, x1, y, d + 30, '190,220,245', 0.5);
    };
    pipe(y1, d1, 1, 0.75);
    for (let i = 0; i < 16; i++) { const u = (t * 0.22 + i / 16) % 1; ctx.fillStyle = `rgba(255,214,120,${0.7 * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(M.lerp(xa, xb, u), y1 + Math.sin(i * 5.1) * d1 * 0.2, 2.6, 0, TAU); ctx.fill(); }
    if (pe > 0) pipe(y2, d2 * M.lerp(0.6, 1, pe), pe, 0.95);
    if (pe > 0.98) {                                                                       // 지름 치수선 (청사진)
      bl(0.6, 1.5); [[xa + 60, y1, d1], [xa + 60, y2, d2]].forEach(([x, y, d]) => { line(ctx, [[x, y - d / 2], [x, y + d / 2]]); line(ctx, [[x - 8, y - d / 2], [x + 8, y - d / 2]]); line(ctx, [[x - 8, y + d / 2], [x + 8, y + d / 2]]); });
    }
    if (pm > 0) for (let i = 0; i < 110; i++) {                                            // 굵은 관의 금빛 흐름
      const u = (t * 0.3 + i / 110) % 1, rr = Math.sin(i * 7.7) * 0.42; ctx.fillStyle = `rgba(255,214,120,${0.85 * pm * Math.sin(u * Math.PI)})`;
      ctx.beginPath(); ctx.arc(M.lerp(xa, xb, u), y2 + rr * d2, 2.4 + (i % 3), 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxg3_pipe = 0.01;

  // ================================================================ 89 목소리 물결 → AI 가 복제한 목소리(계단처럼 각진 붉은 물결)
  // (x,y) = 가운데. it: w 폭 · A 높이 · on(cue|초) 소리가 남 · ai(cue|초) 각진 물결로 바뀜
  D.nxg3_wave = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1300, A = it.A || 70, ton = tt(info, it.on, 0), tai = tt(info, it.ai, 99);
    const on = seg(age, ton, ton + 0.6), q = E.inOutSine(seg(age, tai, tai + 0.7)); if (on <= 0) return;
    const env = (x) => 0.35 + 0.65 * Math.abs(Math.sin(x * 0.006 + t * 1.7) * Math.sin(x * 0.017 - t * 2.3));
    const f = (x) => (Math.sin(x * 0.045 - t * 9) * 0.6 + Math.sin(x * 0.11 - t * 13) * 0.3 + Math.sin(x * 0.023 + t * 5) * 0.4) * env(x) * A * on * Math.sin(Math.PI * (x + w / 2) / w);
    const stp = 22, qf = (x) => { const xs = Math.floor(x / stp) * stp, v = f(xs); return Math.round(v / (A * 0.25)) * A * 0.25; };
    ctx.save(); ctx.lineJoin = 'round';
    const col = q > 0 ? `rgba(${Math.round(M.lerp(232, 208, q))},${Math.round(M.lerp(199, 101, q))},${Math.round(M.lerp(90, 91, q))},0.95)` : 'rgba(232,199,90,0.95)';
    ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.shadowBlur = 16; ctx.shadowColor = q > 0.5 ? 'rgba(208,101,91,0.8)' : 'rgba(232,199,90,0.8)';
    ctx.beginPath(); for (let x = -w / 2; x <= w / 2; x += 4) { const y = M.lerp(f(x), qf(x), q); x === -w / 2 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.stroke();
    if (q > 0.3) {                                                                         // 디지털 조각 (작은 네모가 깜빡임)
      const r = M.rng(Math.floor(t * 8)); ctx.shadowBlur = 0;
      for (let i = 0; i < 14; i++) { const x = (r() - 0.5) * w, y = qf(x) + (r() - 0.5) * 30; ctx.fillStyle = `rgba(208,101,91,${0.7 * q * r()})`; ctx.fillRect(Math.floor(x / stp) * stp, y - 5, stp - 4, 10); }
    }
    ctx.restore();
  };
  X.SELF.nxg3_wave = 0.01;

  // ================================================================ 90·96 저절로 쳐지는 종이 (원고 · 짧은 발표문)
  // (x,y) = 가운데. it: w h · lines 줄 수 · at(cue|초) 쳐지기 시작 · per 한 줄 시간 · rot · hl [줄, cue|초, 색] 한 줄을 형광으로
  D.nxg3_page = (ctx, it, k, age, info) => {
    const w = it.w || 520, h = it.h || 680, n = it.lines || 10, ta = tt(info, it.at, 0.2), per = it.per || 0.24, a = E.outCubic(seg(age, 0, 0.5)), t = info ? info.t : age;
    ctx.save(); ctx.globalAlpha *= a; ctx.rotate(it.rot || 0); ctx.translate(0, (1 - a) * 40);
    ctx.fillStyle = 'rgba(20,22,26,0.88)'; poly(ctx, [[-w / 2, -h / 2], [w / 2 - 50, -h / 2], [w / 2, -h / 2 + 50], [w / 2, h / 2], [-w / 2, h / 2]]); ctx.fill();
    chalk(ctx, 1, 3); ctx.stroke(); ctx.lineWidth = 2; line(ctx, [[w / 2 - 50, -h / 2], [w / 2 - 50, -h / 2 + 50], [w / 2, -h / 2 + 50]]);
    const r = M.rng(it.seed || 11), lh = (h - 120) / Math.max(1, n); let cxy = null;
    for (let i = 0; i < n; i++) {
      const y = -h / 2 + 70 + i * lh, full = (i === n - 1 ? 0.45 : 0.8 + r() * 0.15) * (w - 90), p = seg(age, ta + i * per, ta + (i + 1) * per); if (p <= 0) break;
      const hl = it.hl && it.hl[0] === i ? seg(age, tt(info, it.hl[1]), tt(info, it.hl[1]) + 0.5) : 0;
      if (hl > 0) { ctx.save(); ctx.fillStyle = `rgba(208,101,91,${0.35 * hl})`; ctx.fillRect(-w / 2 + 40, y - 22, (w - 80) * hl, 34); ctx.restore(); }
      if (it.quote && it.quote[0] === i) {                                              // 이 줄만 실제 글 (나머지는 흐린 글줄)
        ctx.save(); reveal(ctx, p, -w / 2 + 40, y - 40, w - 80, 60);
        X.text(ctx, it.quote[1], -w / 2 + 45, y + 8, { font: 'serif', size: it.qs || 30, color: hl > 0.5 ? '#f3efe6' : 'rgba(239,232,216,0.85)', align: 'left', maxW: w - 90 }); ctx.restore();
        cxy = [-w / 2 + 45 + (w - 90) * p, y]; continue;
      }
      let x = -w / 2 + 45; const end = x + full * p; ctx.save(); ctx.strokeStyle = hl > 0 ? 'rgba(243,239,230,0.95)' : 'rgba(239,232,216,0.7)'; ctx.lineWidth = 5; ctx.lineCap = 'round';
      const rr = M.rng(i * 13 + 5); ctx.beginPath(); while (x < end) { const wl = 18 + rr() * 46, x2 = Math.min(end, x + wl); ctx.moveTo(x, y); ctx.lineTo(x2, y); x = x2 + 13; } ctx.stroke(); ctx.restore();
      cxy = [end + 8, y];
    }
    if (cxy && Math.floor(t * 3) % 2 === 0) { ctx.fillStyle = GOLD; ctx.fillRect(cxy[0], cxy[1] - 16, 14, 30); }
    ctx.restore();
  };
  X.SELF.nxg3_page = 0.01;

  // ================================================================ 92 우리 → 이 분야 → 이 산업 → 세상: 물결이 퍼져 지구에 닿고 붉게 번짐
  // 패널 절대 좌표. it: ox oy 물결이 나오는 곳 · rs [[반지름, cue|초], …] · gx gy gr 지구 · world(cue|초) 지구 · harm(cue|초) 붉게 번짐
  D.nxg3_rings = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.ox, oy = it.oy, gx = it.gx || 1460, gy = it.gy || 440, gr = it.gr || 230;
    (it.rs || []).forEach(([rad, cue], i) => {
      const p = E.outCubic(seg(age, tt(info, cue), tt(info, cue) + 0.8)); if (p <= 0) return;
      ctx.save(); chalk(ctx, 0.9 - i * 0.12, 3); ctx.setLineDash([14, 10]); ctx.lineDashOffset = -t * 20;
      ctx.beginPath(); ctx.arc(ox, oy, rad * p, -0.95, 0.95); ctx.stroke(); ctx.restore();
    });
    const pw = E.inOutSine(seg(age, tt(info, it.world, 0), tt(info, it.world, 0) + 1.0)), ph = seg(age, tt(info, it.harm, 99), tt(info, it.harm, 99) + 1.6);
    if (pw > 0) {
      ctx.save(); chalk(ctx, 1, 3.5); ctx.beginPath(); ctx.arc(gx, gy, gr, -Math.PI / 2, -Math.PI / 2 + TAU * pw); ctx.stroke();
      ctx.globalAlpha *= pw * 0.6; ctx.lineWidth = 2;
      for (let i = 0; i < 4; i++) { const ph2 = (t * 0.25 + i / 4) % 1, rx = gr * Math.abs(Math.cos(ph2 * Math.PI)); ctx.beginPath(); ctx.ellipse(gx, gy, rx, gr, 0, 0, TAU); ctx.stroke(); }
      [-0.5, 0, 0.5].forEach((v) => { ctx.beginPath(); ctx.ellipse(gx, gy + v * gr, gr * Math.sqrt(1 - v * v), gr * 0.12, 0, 0, TAU); ctx.stroke(); });
      ctx.restore();
    }
    if (ph > 0) {                                                                         // 붉은 번짐 (닿은 왼쪽부터)
      ctx.save(); ctx.beginPath(); ctx.arc(gx, gy, gr - 2, 0, TAU); ctx.clip(); ctx.globalCompositeOperation = 'screen';
      const r = M.rng(23); for (let i = 0; i < 9; i++) { const bx = gx - gr + r() * gr * 1.6 * ph, by = gy + (r() - 0.5) * gr * 1.6, br = (60 + r() * 120) * ph;
        const g = ctx.createRadialGradient(bx, by, 0, bx, by, br); g.addColorStop(0, `rgba(208,101,91,${0.5 * ph})`); g.addColorStop(1, 'rgba(208,101,91,0)'); ctx.fillStyle = g; ctx.fillRect(bx - br, by - br, br * 2, br * 2); }
      ctx.restore();
      ctx.save(); ctx.strokeStyle = `rgba(208,101,91,${0.8 * ph})`; ctx.lineWidth = 4; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(208,101,91,0.8)'; ctx.beginPath(); ctx.arc(gx, gy, gr, Math.PI * 0.6, Math.PI * (0.6 + 0.8 * ph)); ctx.stroke(); ctx.restore();
    }
  };
  X.SELF.nxg3_rings = 0.01;

  // ================================================================ 93 사건들이 빛나는 계단이 되고, 꼭대기에 선 사람에게 사방의 조명
  // 패널 절대 좌표. it: steps [[x,y], …] 판 앞쪽 왼쪽 아래 · sw 판 폭 · climb(cue|초) 꼭대기 도착 · beams [[x,y,cue|초], …] · top(cue|초) 금빛
  D.nxg3_steps = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, S = it.steps || [], sw = it.sw || 260, dx = 46, dy = -26, sh = 30, tc = tt(info, it.climb, 4), tp = tt(info, it.top, 99);
    const n = S.length, ptop = seg(age, tp, tp + 0.8);
    const peak = [S[n - 1][0] + sw * 0.55 + dx / 2, S[n - 1][1] + dy / 2];
    (it.beams || []).forEach(([bx, by, cue]) => {                                         // 조명 (화면 밖에서 꼭대기로)
      const p = seg(age, tt(info, cue), tt(info, cue) + 0.7); if (p <= 0) return;
      ctx.save(); ctx.globalCompositeOperation = 'screen'; const ang = Math.atan2(peak[1] - 60 - by, peak[0] - bx), L = Math.hypot(peak[0] - bx, peak[1] - 60 - by), spread = 0.07;
      const g = ctx.createLinearGradient(bx, by, peak[0], peak[1] - 60); g.addColorStop(0, `rgba(255,236,190,${0.02 * p})`); g.addColorStop(1, `rgba(255,236,190,${0.2 * p})`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx + Math.cos(ang - spread) * L * 1.05, by + Math.sin(ang - spread) * L * 1.05); ctx.lineTo(bx + Math.cos(ang + spread) * L * 1.05, by + Math.sin(ang + spread) * L * 1.05); ctx.closePath(); ctx.fill();
      ctx.restore();
    });
    S.forEach(([x, y], i) => {                                                            // 판 (아래에서 떠오름)
      const f = E.outCubic(seg(age, 0.1 + i * 0.28, 0.6 + i * 0.28)); if (f <= 0) return;
      const yy = y + (1 - f) * 60, top = i === n - 1 ? ptop : 0;
      ctx.save(); ctx.globalAlpha *= f;
      ctx.fillStyle = `rgba(232,199,90,${0.10 + 0.25 * top})`; poly(ctx, [[x, yy - sh], [x + sw, yy - sh], [x + sw + dx, yy - sh + dy], [x + dx, yy - sh + dy]]); ctx.fill();
      ctx.fillStyle = 'rgba(16,18,24,0.9)'; ctx.fillRect(x, yy - sh, sw, sh);
      ctx.strokeStyle = `rgba(240,214,140,${0.85})`; ctx.lineWidth = 2.5; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(232,199,90,0.7)';
      ctx.strokeRect(x, yy - sh, sw, sh); poly(ctx, [[x, yy - sh], [x + sw, yy - sh], [x + sw + dx, yy - sh + dy], [x + dx, yy - sh + dy]]); ctx.stroke();
      line(ctx, [[x + sw, yy], [x + sw + dx, yy + dy], [x + sw + dx, yy - sh + dy]]);
      ctx.restore();
    });
    const pc = E.inOutSine(seg(age, 0.6, tc)), fpos = pc * (n - 1), i0 = Math.floor(fpos), fr = fpos - i0;   // 사람이 판을 하나씩 오름
    const P = (i) => [S[i][0] + sw * 0.55 + dx / 2, S[i][1] - sh + dy / 2];
    const a = P(Math.min(n - 1, i0)), b = P(Math.min(n - 1, i0 + 1)), hop = Math.sin(fr * Math.PI) * 36;
    const fx = M.lerp(a[0], b[0], fr), fy = M.lerp(a[1], b[1], fr) - hop, fa = seg(age, 0.3, 0.8);
    if (ptop > 0) glow(ctx, fx, fy - 60, 150, '255,226,150', 0.5 * ptop * (0.85 + 0.15 * Math.sin(t * 3)));
    if (fa > 0) figure(ctx, fx, fy, 132, fa, ptop > 0 ? '255,226,150' : '239,232,216', ptop);
  };
  X.SELF.nxg3_steps = 0.01;

  // ================================================================ 94·95 청사진 무대 (데브데이) → 뒤집힘
  // 패널 절대 좌표. it: lit(cue|초) 무대 조명 · crowd(cue|초) 객석 · scr [[글, cue|초, 색, 크기], …] 화면 글 (뒤 것이 앞 것을 덮음)
  //     phones(cue|초) 객석 불빛 · tally(cue|초) 붉은 다섯 줄 · flip(cue|초) 통째로 뒤집혀 어둠 속으로 · pre 이미 다 그려진 상태로 시작
  D.nxg3_stage = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, pre = !!it.pre, at = (v, d) => (pre ? -9 : tt(info, v, d));
    const pd = pre ? 1 : E.inOutSine(seg(age, 0, 1.3)), pl = seg(age, at(it.lit, 2), at(it.lit, 2) + 0.6), pc = seg(age, at(it.crowd, 1.5), at(it.crowd, 1.5) + 1.0);
    const tf = tt(info, it.flip, 99), pf = E.inOutCubic(seg(age, tf, tf + 0.9)), fall = E.inCubic(seg(age, tf + 0.7, tf + 1.5));
    const out = pf > 0 ? 1 - 0.85 * pf : 1;
    ctx.save(); ctx.translate(960, 440 + fall * 700); ctx.rotate(Math.PI * pf); ctx.translate(-960, -440); ctx.globalAlpha *= 1 - fall;
    const bl = (al, w = 2.5) => { ctx.strokeStyle = `rgba(${BLUE},${al})`; ctx.lineWidth = w; ctx.shadowBlur = 8; ctx.shadowColor = `rgba(${BLUE},0.45)`; };
    ctx.save(); reveal(ctx, pd, 0, 0, 1920, 880);
    bl(0.9, 3); poly(ctx, [[520, 520], [1400, 520], [1560, 600], [360, 600]]); ctx.stroke(); line(ctx, [[360, 600], [360, 640], [1560, 640], [1560, 600]]);
    bl(0.35, 1.2); for (let i = 1; i < 8; i++) line(ctx, [[M.lerp(520, 1400, i / 8), 520], [M.lerp(360, 1560, i / 8), 600]]);
    bl(0.9, 3); ctx.strokeRect(640, 150, 640, 330); bl(0.4, 1.2); ctx.strokeRect(652, 162, 616, 306); line(ctx, [[700, 480], [700, 520]]); line(ctx, [[1220, 480], [1220, 520]]);
    ctx.restore();
    const scr = (it.scr || []).filter(([, cue]) => age >= tt(info, cue, 0)), cur = scr[scr.length - 1];  // 화면 글 (가장 최근 것)
    if (cur) { const f = seg(age, tt(info, cur[1], 0), tt(info, cur[1], 0) + 0.4); ctx.save(); ctx.globalAlpha *= f * out;
      glow(ctx, 960, 315, 300, cur[2] === 'red' ? '208,101,91' : '232,199,90', 0.16); X.text(ctx, cur[0], 960, 315 + (cur[3] || 80) * 0.35, { font: 'serif', size: cur[3] || 80, maxW: 580, color: cur[2] === 'red' ? RED : cur[2] === 'light' ? '#f3efe6' : GOLD }); ctx.restore(); }
    const tl = tt(info, it.tally, 99);
    for (let i = 0; i < 5; i++) { const f = seg(age, tl + i * 0.09, tl + i * 0.09 + 0.2); if (f <= 0) continue; ctx.save(); ctx.strokeStyle = `rgba(208,101,91,${f})`; ctx.lineWidth = 7; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(208,101,91,0.8)';
      line(ctx, [[880 + i * 40, 410], [880 + i * 40, 455]]); if (i === 4) line(ctx, [[860, 452], [1050, 412]]); ctx.restore(); }
    if (pl > 0) {                                                                         // 무대 조명 + 가운데 분필 사람
      ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha *= pl * out;
      const g = ctx.createLinearGradient(0, 0, 0, 560); g.addColorStop(0, 'rgba(255,236,190,0.0)'); g.addColorStop(1, 'rgba(255,236,190,0.22)');
      ctx.fillStyle = g; poly(ctx, [[930, -20], [990, -20], [1060, 560], [860, 560]]); ctx.fill(); ctx.restore();
      ctx.save(); ctx.globalAlpha *= pl; ctx.fillStyle = 'rgba(255,236,190,0.18)'; ctx.beginPath(); ctx.ellipse(960, 560, 110, 16, 0, 0, TAU); ctx.fill(); ctx.restore();
      figure(ctx, 960, 556, 120, pl);
    }
    if (pc > 0) {                                                                         // 객석 (뒤통수들) + 불빛
      const r = M.rng(41), tph = tt(info, it.phones, 99), pp = pre ? 1 : seg(age, tph, tph + 0.8);
      for (let row = 0; row < 3; row++) for (let i = 0; i < 16; i++) {
        const x = 150 + i * 110 + (row % 2) * 55 + (r() - 0.5) * 20, y = 712 + row * 50, hr = 26 + row * 3, f = seg(pc, (i + row * 4) / 64, (i + row * 4) / 64 + 0.4);
        if (f <= 0) continue; ctx.save(); ctx.globalAlpha *= f;
        ctx.fillStyle = 'rgba(8,12,20,0.95)'; ctx.beginPath(); ctx.arc(x, y - hr, hr, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(x, y + hr * 0.9, hr * 1.9, hr * 1.1, 0, Math.PI, TAU); ctx.fill();
        bl(0.55, 1.6); ctx.beginPath(); ctx.arc(x, y - hr, hr, Math.PI * 1.05, Math.PI * 1.95); ctx.stroke();
        if (pp > 0 && r() < 0.45) { const on = pp * (0.5 + 0.5 * Math.sin(t * (2 + r() * 3) + i)); ctx.fillStyle = `rgba(255,244,214,${0.9 * on * out})`; ctx.fillRect(x + (r() - 0.5) * 30, y - hr * 2.7, 9, 14); glow(ctx, x, y - hr * 2.6, 26, '255,236,190', 0.3 * on * out); }
        ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxg3_stage = 0.01;

  // ================================================================ 96 분필 시계: 바늘이 돌아 정오에 멈춤
  // (x,y) = 가운데. it: r · noon(cue|초) 정오가 되는 때
  D.nxg3_clock = (ctx, it, k, age, info) => {
    const r = it.r || 140, p = E.inOutSine(seg(age, 0, 0.9)), tn = tt(info, it.noon, 2), q = E.inOutCubic(seg(age, 0.4, tn)), fl = seg(age, tn, tn + 0.3) * Math.exp(-Math.max(0, age - tn) * 1.5);
    ctx.save(); chalk(ctx, 1, 4); ctx.beginPath(); ctx.arc(0, 0, r, -Math.PI / 2, -Math.PI / 2 + TAU * p); ctx.stroke();
    for (let i = 0; i < 12; i++) { if (i / 12 > p) break; const a = -Math.PI / 2 + i * TAU / 12, L = i % 3 === 0 ? 22 : 12; ctx.lineWidth = i % 3 === 0 ? 4 : 2.5; line(ctx, [[Math.cos(a) * (r - 10), Math.sin(a) * (r - 10)], [Math.cos(a) * (r - 10 - L), Math.sin(a) * (r - 10 - L)]]); }
    const hm = M.lerp(-3, 0, q), am = -Math.PI / 2 + hm * TAU, ah = -Math.PI / 2 + (9 + 3 * q) / 12 * TAU;   // 9시 → 12시
    if (fl > 0) glow(ctx, 0, -r + 30, 90, '255,226,150', 0.7 * fl);
    chalk(ctx, 1, 6, q >= 1 ? '255,226,150' : '239,232,216'); line(ctx, [[0, 0], [Math.cos(ah) * r * 0.5, Math.sin(ah) * r * 0.5]]);
    chalk(ctx, 1, 4, q >= 1 ? '255,226,150' : '239,232,216'); line(ctx, [[0, 0], [Math.cos(am) * r * 0.78, Math.sin(am) * r * 0.78]]);
    ctx.fillStyle = IVORY; ctx.beginPath(); ctx.arc(0, 0, 7, 0, TAU); ctx.fill();
    ctx.restore();
  };
  X.SELF.nxg3_clock = 0.01;

  // ================================================================ 97·99 이름표 (청문회 탁자의 그 흰 이름표): 올라오고, 넘어짐
  // (x,y) = 바닥 가운데. it: label 글 · fs 글 크기 · pw 폭 · up(cue|초) 올라옴 · fall(cue|초) 뒤로 넘어지며 사라짐
  D.nxg3_plate = (ctx, it, k, age, info) => {
    const pw = it.pw || 460, ph = (it.fs || 46) * 2.0, tu = tt(info, it.up, 0), pu = E.outBack(seg(age, tu, tu + 0.55));
    const tf = tt(info, it.fall, 99), pf = E.inCubic(seg(age, tf, tf + 0.6)); if (pu <= 0) return;
    ctx.save(); ctx.translate(0, (1 - pu) * 60); ctx.globalAlpha *= Math.min(1, pu * 2) * (1 - seg(age, tf + 0.4, tf + 0.9));
    ctx.transform(1, 0, 0, Math.max(0.02, Math.cos(pf * Math.PI / 2)), 0, 0); ctx.translate(0, pf * 30);   // 뒤로 넘어짐 (세로로 납작해짐)
    ctx.fillStyle = 'rgba(0,0,0,0.45)'; ctx.fillRect(-pw / 2 + 8, -ph + 10, pw, ph);
    const g = ctx.createLinearGradient(0, -ph, 0, 0); g.addColorStop(0, '#f1ece0'); g.addColorStop(1, '#d9d2c2');
    ctx.fillStyle = g; ctx.fillRect(-pw / 2, -ph, pw, ph); ctx.strokeStyle = 'rgba(60,55,45,0.5)'; ctx.lineWidth = 2; ctx.strokeRect(-pw / 2, -ph, pw, ph);
    X.text(ctx, it.label || '', 0, -ph * 0.3, { font: 'serif', size: it.fs || 46, color: '#1d1c1a', maxW: pw - 40 });
    ctx.restore();
  };
  X.SELF.nxg3_plate = 0.01;

  // ================================================================ 97 화면이 어두워짐 (밀려남)
  D.nxg3_dim = (ctx, it, k, age, info) => {
    const p = seg(age, tt(info, it.at, 0), tt(info, it.at, 0) + (it.d || 1.0)) * (it.a || 0.6); if (p <= 0) return;
    ctx.save(); ctx.fillStyle = `rgba(6,7,9,${p})`; ctx.fillRect(it.x0 || 0, it.y0 || 0, it.w || 1920, it.h || 880); ctx.restore();
  };
  X.SELF.nxg3_dim = 0.01;

  // ================================================================ 98 청사진 이사회 자리 배치도: 여섯 자리, 한 자리가 실제 얼굴로
  // 패널 절대 좌표. it: six(cue|초) 자리가 하나씩 · hl(cue|초) 강조 · hi 강조 자리 번호 · img zoom fx fy 얼굴 사진
  D.nxg3_board = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ts = tt(info, it.six, 0.8), th = tt(info, it.hl, 99), hi = it.hi == null ? 2 : it.hi, ph = E.outCubic(seg(age, th, th + 0.7));
    const bl = (al, w = 2.5) => { ctx.strokeStyle = `rgba(${BLUE},${al})`; ctx.lineWidth = w; ctx.shadowBlur = 8; ctx.shadowColor = `rgba(${BLUE},0.45)`; };
    const pt = E.inOutSine(seg(age, 0, 1.0));
    ctx.save(); reveal(ctx, pt, 0, 0, 1920, 880);                                          // 탁자 (위에서 본 긴 타원)
    bl(0.9, 3); ctx.beginPath(); ctx.ellipse(960, 520, 560, 150, 0, 0, TAU); ctx.stroke(); bl(0.35, 1.2); ctx.beginPath(); ctx.ellipse(960, 520, 530, 128, 0, 0, TAU); ctx.stroke();
    bl(0.3, 1); line(ctx, [[960, 330], [960, 710]]); line(ctx, [[360, 520], [1560, 520]]);
    ctx.restore();
    const seats = [[620, 320], [960, 300], [1300, 320], [620, 720], [960, 740], [1300, 720]];
    seats.forEach(([x, y], i) => {
      const f = E.outBack(seg(age, ts + i * 0.16, ts + i * 0.16 + 0.4)); if (f <= 0) return;
      const me = i === hi, dim = me ? 0 : 0.55 * ph, R = 56;
      ctx.save(); ctx.globalAlpha *= (1 - dim); ctx.translate(x, y); ctx.scale(f, f);
      ctx.fillStyle = 'rgba(10,16,28,0.95)'; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
      bl(0.9, 2.5); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke();
      ctx.fillStyle = `rgba(${BLUE},0.55)`; ctx.beginPath(); ctx.arc(0, -14, 17, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(0, 26, 30, 20, 0, Math.PI, TAU); ctx.fill();   // 사람 모양
      ctx.fillStyle = 'rgba(239,232,216,0.7)'; const py = y < 520 ? R + 16 : -R - 26; ctx.fillRect(-26, py, 52, 10);   // 빈 이름표
      ctx.restore();
      if (me && ph > 0) {                                                                  // 그 자리가 실제 얼굴로
        const img = X.imgs[it.img], RR = M.lerp(R, it.R2 || 120, ph);
        ctx.save(); glow(ctx, x, y, RR * 1.9, '255,226,150', 0.35 * ph); ctx.beginPath(); ctx.arc(x, y, RR, 0, TAU); ctx.clip(); ctx.globalAlpha *= ph;
        if (img) { ctx.translate(x, y); ctx.filter = 'saturate(0.7) brightness(0.95) contrast(1.1)'; X.drawImg(ctx, img, RR * 2, RR * 2, { zoom: it.zoom || 6, fx: it.fx, fy: it.fy }); ctx.filter = 'none'; }
        ctx.restore();
        ctx.save(); ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(232,199,90,0.8)'; ctx.beginPath(); ctx.arc(x, y, RR, -Math.PI / 2, -Math.PI / 2 + TAU * ph); ctx.stroke(); ctx.restore();
      }
    });
  };
  X.SELF.nxg3_board = 0.01;
  // ================================================================ 79·84 금빛 책갈피 끈 ('뒤에서 다시'): 위에서 내려와 흔들림
  // (x,y) = 매달린 위 끝. it: at(cue|초) · len 길이 · bw 폭
  D.nxg3_ribbon = (ctx, it, k, age, info) => {
    const ta = tt(info, it.at, 0), p = E.outCubic(seg(age, ta, ta + 0.8)); if (p <= 0) return;
    const t = info ? info.t : age, L = (it.len || 280) * p, bw = it.bw || 34, sw = Math.sin(t * 1.5) * 10 * p;
    ctx.save(); ctx.shadowBlur = 20; ctx.shadowColor = 'rgba(232,199,90,0.9)'; ctx.fillStyle = GOLD;
    ctx.beginPath(); ctx.moveTo(-bw / 2, 0); ctx.lineTo(bw / 2, 0); ctx.quadraticCurveTo(bw / 2 + sw * 0.4, L * 0.5, bw / 2 + sw, L);
    ctx.lineTo(sw, L - bw * 0.7); ctx.lineTo(-bw / 2 + sw, L); ctx.quadraticCurveTo(-bw / 2 + sw * 0.4, L * 0.5, -bw / 2, 0); ctx.closePath(); ctx.fill();
    ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(120,86,22,0.6)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(-bw / 2 + 5, 0); ctx.quadraticCurveTo(-bw / 2 + 5 + sw * 0.4, L * 0.5, -bw / 2 + 5 + sw, L - 4); ctx.stroke();
    ctx.restore();
  };
  X.SELF.nxg3_ribbon = 0.01;
  // ================================================================ 79 땅 밑 '글의 지층': 관을 타고 글자가 올라가 모델 상자로 → 관 끝 둘레의 글자가 줄어듦 (뒤의 '화석 연료' 장면의 복선)
  // 패널 절대 좌표. it: gy 땅 높이 · x0 x1 지층 폭 · bot 바닥 · px 관 자리 · flow(cue|초) 흐르기 시작 · grow(cue|초) 상자가 함께 커짐
  D.nxg3_strata = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, gy = it.gy || 380, x0 = it.x0 || 640, x1 = it.x1 || 1880, bot = it.bot || 800, px = it.px || 1250;
    const tf = tt(info, it.flow, 0.4), tg = tt(info, it.grow, 99), fl = Math.max(0, age - tf), a = Math.min(1, age / 0.6), pd = E.inOutSine(seg(age, 0, 1.0));
    const cav = fl > 0 ? 30 + fl * 26 : 0, cy = bot - 70, gr = E.outBack(seg(age, tg, tg + 0.8)), side = M.lerp(130, 168, gr);
    ctx.save(); ctx.globalAlpha *= a;
    ctx.fillStyle = 'rgba(9,10,13,0.92)'; ctx.fillRect(x0 - 60, gy, x1 - x0 + 120, bot - gy + 40);       // 땅 속
    const r = M.rng(29), L = 5, lh = (bot - gy) / L; ctx.font = sfont(19); ctx.textAlign = 'center';
    for (let l = 0; l < L; l++) {                                                          // 지층마다 글자 (가까운 층은 미색, 깊을수록 금빛)
      const col = l % 2 ? '232,199,90' : '239,232,216';
      for (let y = gy + l * lh + 22; y < gy + (l + 1) * lh - 4; y += 24) for (let x = x0 + 14; x < x1 - 10; x += 27) {
        const jx = x + (r() - 0.5) * 8, g = GLY[Math.floor(r() * GLY.length)], al = 0.28 + 0.3 * r() + l * 0.03;
        if (Math.hypot(jx - px, (y - cy) * 1.4) < cav) continue;                             // 관 끝 둘레는 이미 쓰여 비어 감
        if ((x - x0) / (x1 - x0) > pd) continue;
        ctx.fillStyle = `rgba(${col},${al})`; ctx.fillText(g, jx, y);
      }
      if (l > 0) { ctx.save(); chalk(ctx, 0.35, 1.6); ctx.beginPath(); for (let x = x0 - 40; x <= x0 - 40 + (x1 - x0 + 80) * pd; x += 20) { const y = gy + l * lh + Math.sin(x * 0.012 + l) * 7; x === x0 - 40 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.stroke(); ctx.restore(); }
    }
    if (cav > 0) glow(ctx, px, cy, cav * 1.1, '255,214,130', 0.12);
    ctx.save(); chalk(ctx, 1, 3.5); line(ctx, [[x0 - 60, gy], [x0 - 60 + (x1 - x0 + 120) * pd, gy]]);                // 땅 위 선
    ctx.lineWidth = 3; line(ctx, [[px - 16, gy - 4], [px - 16, cy]]); line(ctx, [[px + 16, gy - 4], [px + 16, cy]]); ctx.restore();   // 관
    if (fl > 0) for (let i = 0; i < 22; i++) {                                              // 관을 타고 오르는 글자
      const u = (t * 0.55 + i / 22) % 1, y = M.lerp(cy, gy - side * 0.5, u), g = GLY[(i * 5) % GLY.length];
      ctx.fillStyle = `rgba(255,226,150,${0.9 * Math.sin(u * Math.PI)})`; ctx.fillText(g, px + Math.sin(i * 2.3 + t * 2) * 5, y);
    }
    const dx = side * 0.42, dy = -side * 0.3, bx = px, by = gy - 4;                         // 땅 위 모델 상자 (분필) — 글을 먹고 '함께' 커짐
    const F = [[bx - side / 2, by], [bx + side / 2, by], [bx + side / 2, by - side], [bx - side / 2, by - side]];
    const Tp = [[bx - side / 2, by - side], [bx + side / 2, by - side], [bx + side / 2 + dx, by - side + dy], [bx - side / 2 + dx, by - side + dy]];
    const Rf = [[bx + side / 2, by], [bx + side / 2 + dx, by + dy], [bx + side / 2 + dx, by - side + dy], [bx + side / 2, by - side]];
    ctx.fillStyle = 'rgba(14,16,20,0.92)'; poly(ctx, F); ctx.fill(); poly(ctx, Tp); ctx.fill(); poly(ctx, Rf); ctx.fill();
    if (fl > 0) glow(ctx, bx, by - side / 2, side, '255,214,130', Math.min(0.3, fl * 0.12));
    ctx.save(); chalk(ctx, 1, 3); poly(ctx, F); ctx.stroke(); poly(ctx, Tp); ctx.stroke(); poly(ctx, Rf); ctx.stroke(); ctx.restore();
    ctx.fillStyle = `rgba(255,226,150,${0.75})`; const n = 6;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) ctx.fillRect(bx - side / 2 + (i + 0.5) / n * side - 2, by - (j + 0.5) / n * side - 2, 4, 4);
    ctx.restore();
  };
  X.SELF.nxg3_strata = 0.01;
})();
