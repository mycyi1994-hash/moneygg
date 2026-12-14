// 오픈AI 편 어두운 판 — 구간 g2 전용 맞춤 그림 조각 (이름은 반드시 nxg2_ 로 시작). 공통 조각은 paper_noir.js (고치지 말고 필요하면 여기로 복사해 새 이름으로).
//   nxg2_million  GPU 한 장이 10배씩 불어나 빛의 밭이 됨 (젠슨 황: 10년 사이 약 100만 배)
//   nxg2_tower    3.4개월마다 두 배로 솟는 빛 기둥 (눈금자가 아래로 눌림 = 카메라가 물러남)
//   nxg2_loupe    기둥 바닥을 확대한 원: 금빛 기둥 ↔ 2년마다 두 배인 회색 기둥 (무어의 법칙)
//   nxg2_feed     약속된 금화 탑이 하나씩 날아가 계산을 먹이다 바닥남 → 붉은 계산 비용 선만 솟음
//   nxg2_dissolve 사진 속 한 사람이 빛 알갱이로 흩어져 떠남 (자리가 어둠으로 비어 감)
//   nxg2_release  금고 안 큰 신경망 · 창살이 내려와 잠김 → 작은 모델부터 하나씩 나오고 마지막에 금고가 열림
//   nxg2_lm       글(낱말 상자)이 신경망으로 흘러 들어가고 다음 낱말 후보가 막대와 함께 나옴
//   nxg2_curve    분필 그래프 + 굴러가는 공: 손실 언덕(-log p) · 거듭제곱 곡선이 10배 눈금에서 곧은 직선으로 펴짐
//   nxg2_scatter  수많은 실험 점이 하나씩 찍혀 띠를 이룸
//   nxg2_dials    청사진 기계: 손잡이 셋(크기 · 글 · 계산)이 돌면 신경망이 커지고, 글이 흘러들고, 전기가 들어감
//   nxg2_weights  신경망 연결마다 숫자(파라미터)가 붙고 학습하며 조금씩 바뀜
//   nxg2_tokens   분필 글이 낱말·낱말 조각으로 잘려 상자에 담기고 모델로 들어감
//   nxg2_sieve    같은 글 비가 작은 신경망·큰 신경망에 내림 → 큰 쪽이 훨씬 많이 붙잡음
//   nxg2_predict  잰 직선을 안개 속으로 이어 그려 과녁을 미리 찍음 · nxg2_gpt4 작은 모델 점들 → GPT-4 가 과녁에 정확히 내려앉음
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b', LIGHT = '#f3efe6', GRAY = '#a7a296';
  const at = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const KO = ['1', '10', '100', '1,000', '1만', '10만', '100만', '1,000만', '1억'];
  const fmtKo = (v) => (v >= 10000 ? Math.floor(v / 10000 + 1e-9).toLocaleString('en-US') + '만' : Math.floor(v + 1e-9).toLocaleString('en-US'));
  const chalk = (ctx, col, w, blur) => {
    ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.shadowBlur = blur == null ? 10 : blur; ctx.shadowColor = 'rgba(240,226,196,0.35)';
  };
  const glowDot = (ctx, x, y, R, rgb, a) => {
    if (a <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, R);
    g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, R, 0, TAU); ctx.fill();
  };
  function netNodes(w, h, L, seed) {
    const r = M.rng(seed || 3);
    return L.map((n, i) => Array.from({ length: n }, (_, j) => [-w / 2 + (w * i) / (L.length - 1), -h / 2 + (h * (j + 0.5)) / n + (r() - 0.5) * 12]));
  }
  // o: a 전체 밝기 · col 선 색(rgb) · ea 선 밝기 · node 점 색(rgb) · nr 점 반지름 · flow 빛 알갱이 · t · pulse · fc 알갱이 색
  function drawNet(ctx, nodes, o) {
    const a = o.a == null ? 1 : o.a; if (a <= 0) return;
    const ga = ctx.globalAlpha;
    ctx.save(); ctx.lineCap = 'round';
    for (let i = 0; i < nodes.length - 1; i++) nodes[i].forEach((p, ai) => nodes[i + 1].forEach((q, bi) => {
      ctx.strokeStyle = `rgba(${o.col || '127,179,200'},${(o.ea || 0.22) * a})`; ctx.lineWidth = o.lw || 1.4;
      ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke();
      if (o.flow && (ai + bi + i) % 2 === 0) {
        const ph = ((o.t * (o.pulse || 0.45) + (ai * 7 + bi * 3 + i * 11) * 0.137) % 1);
        ctx.globalAlpha = ga * a * 0.85 * Math.sin(ph * Math.PI); ctx.fillStyle = o.fc || IVORY;
        ctx.beginPath(); ctx.arc(M.lerp(p[0], q[0], ph), M.lerp(p[1], q[1], ph), o.fr || 2.4, 0, TAU); ctx.fill(); ctx.globalAlpha = ga;
      }
    }));
    nodes.forEach((c) => c.forEach((p) => {
      glowDot(ctx, p[0], p[1], (o.nr || 5) * 4.4, o.node || '239,232,216', 0.45 * a);
      ctx.fillStyle = `rgba(${o.node || '239,232,216'},${a})`; ctx.beginPath(); ctx.arc(p[0], p[1], o.nr || 5, 0, TAU); ctx.fill();
    }));
    ctx.restore();
  }
  function chip(ctx, x, y, s, a, glow) {
    if (a <= 0 || s < 0.8) return;
    const ga = ctx.globalAlpha; ctx.globalAlpha = ga * a;
    if (glow) glowDot(ctx, x, y, s * 1.4, '255,214,140', 0.35);
    ctx.fillStyle = 'rgba(70,56,24,0.92)'; ctx.fillRect(x - s / 2, y - s / 2, s, s);
    ctx.strokeStyle = GOLD; ctx.lineWidth = Math.max(1, s * 0.05); ctx.strokeRect(x - s / 2, y - s / 2, s, s);
    ctx.fillStyle = 'rgba(255,224,150,0.85)'; ctx.fillRect(x - s * 0.2, y - s * 0.2, s * 0.4, s * 0.4);
    if (s > 26) {
      ctx.lineWidth = Math.max(1, s * 0.03); ctx.beginPath();
      for (let i = 0; i < 5; i++) {
        const u = -s * 0.36 + i * s * 0.18;
        ctx.moveTo(x + u, y - s / 2); ctx.lineTo(x + u, y - s * 0.64); ctx.moveTo(x + u, y + s / 2); ctx.lineTo(x + u, y + s * 0.64);
        ctx.moveTo(x - s / 2, y + u); ctx.lineTo(x - s * 0.64, y + u); ctx.moveTo(x + s / 2, y + u); ctx.lineTo(x + s * 0.64, y + u);
      }
      ctx.stroke();
    }
    ctx.globalAlpha = ga;
  }
  function coin(ctx, x, y, cw, ch, a) {
    if (a <= 0) return;
    const ga = ctx.globalAlpha; ctx.globalAlpha = ga * a;
    ctx.fillStyle = 'rgba(70,56,24,0.96)'; ctx.beginPath(); ctx.ellipse(x, y, cw, ch, 0, 0, TAU); ctx.fill();
    ctx.strokeStyle = 'rgba(232,199,90,0.95)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(x, y, cw, ch, 0, Math.PI, TAU); ctx.stroke();
    ctx.globalAlpha = ga;
  }

  // ---------------------------------------------------------------- GPU 한 장 → 10배씩 → 빛의 밭
  const fieldCache = {};
  function fieldCanvas(lv, W, H) {
    const key = `g2f${lv}-${W}-${H}`; if (fieldCache[key]) return fieldCache[key];
    const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
    const n = Math.pow(10, lv), cell = Math.sqrt((W * H) / n), cols = Math.max(1, Math.round(W / cell)), rows = Math.max(1, Math.round(H / cell));
    const cw = W / cols, ch = H / rows, r = M.rng(70 + lv), s = Math.max(1, Math.round(Math.min(cw, ch) * 0.62));
    const id = g.createImageData(W, H), d = id.data;
    const dens = lv >= 6 ? 0.34 : lv >= 5 ? 0.6 : 1;
    for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
      const ux = ((i + 0.5) / cols - 0.5) * 2, uy = ((j + 0.5) / rows - 0.5) * 2, rr = Math.sqrt(ux * ux + uy * uy);
      const mask = 1 - M.ease.inOutSine(M.clamp((rr - 0.5) / 0.5)), rv = r(), warm = r() < 0.82, ra = r();
      if (mask <= 0.01 || rv > dens) continue;
      const aisle = lv <= 4 && j % 7 === 6 ? 0.2 : 1, al = (50 + ra * 190) * mask * aisle;
      const x0 = Math.floor(i * cw + (cw - s) / 2), y0 = Math.floor(j * ch + (ch - s) / 2);
      for (let y = y0; y < y0 + s && y < H; y++) for (let x = x0; x < x0 + s && x < W; x++) {
        const q = (y * W + x) * 4; d[q] = warm ? 238 : 150; d[q + 1] = warm ? 202 : 196; d[q + 2] = warm ? 112 : 214; d[q + 3] = Math.max(d[q + 3], al);
      }
    }
    g.putImageData(id, 0, 0);
    return (fieldCache[key] = c);
  }
  // it: w h 밭 크기 · at 칩이 나타남 · go 늘기 시작 · step 10배마다 초 · n 마지막 자릿수 · cx cy 첫 칩 자리(조각 기준) · s0 첫 칩 크기 · ny 숫자 y · fin 끝 글
  D.nxg2_million = (ctx, it, k, age, info) => {
    const W = it.w || 1640, H = it.h || 600, t0 = at(info, it.at, 0), g0 = at(info, it.go, t0 + 0.6), st = it.step || 0.24, N = it.n || 6;
    if (age < t0) return;
    const t = info ? info.t : age, ap = E.outCubic(seg(age, t0, t0 + 0.5)), lam = Math.min(N, Math.max(0, (age - g0) / st)), c = Math.pow(10, lam);
    const mv = E.inOutCubic(seg(age, g0 - 0.3, g0 + st * 1.2));
    ctx.save(); const ga = ctx.globalAlpha; ctx.globalAlpha = ga * ap;
    const s0 = it.s0 || 220, A = Math.min(W * H, s0 * s0 * c * 1.4), asp = M.lerp(1, W / H, seg(lam, 0, 2));
    const Wf = Math.min(W, Math.sqrt(A * asp)), Hf = Math.min(H, A / Wf), ox = M.lerp(it.cx || 0, 0, mv), oy = M.lerp(it.cy || 0, 0, mv);
    glowDot(ctx, ox, oy, Math.max(Wf, Hf) * 0.75, '255,214,140', 0.10 + 0.10 * seg(lam, 2, 6));
    if (lam < 3) {
      const n = Math.max(1, Math.floor(c)), cols = Math.max(1, Math.round(Math.sqrt((n * Wf) / Hf))), rows = Math.ceil(n / cols), cell = Math.min(Wf / cols, Hf / rows);
      const fa = 1 - seg(lam, 2.6, 3);
      for (let i = 0; i < n; i++) {
        const cx = ox + ((i % cols) - (cols - 1) / 2) * cell, cy = oy + (Math.floor(i / cols) - (rows - 1) / 2) * cell;
        const born = i === 0 ? 1 : seg(lam, Math.log10(i + 1), Math.log10(i + 1) + 0.3);
        chip(ctx, cx, cy, cell * 0.66, born * fa, i === 0 && lam < 0.6);
      }
    }
    if (lam > 2.6) {
      const lo = Math.min(5, Math.max(3, Math.floor(lam))), f = Math.min(1, Math.max(0, lam - lo)), a3 = seg(lam, 2.6, 3);
      [[lo, 1 - f], [lo + 1, f]].forEach(([lv, w]) => {
        if (w <= 0 || lv > 6) return;
        ctx.globalAlpha = ga * ap * w * a3; ctx.drawImage(fieldCanvas(lv, W, H), ox - Wf / 2, oy - Hf / 2, Wf, Hf);
      });
      ctx.globalAlpha = ga * ap;
      if (lam > 4) {
        const r = M.rng(5);
        for (let i = 0; i < 110; i++) {
          const x = ox + (r() - 0.5) * Wf, y = oy + (r() - 0.5) * Hf, ph = r() * TAU, tw = Math.max(0, Math.sin(t * (1 + r() * 2) + ph));
          glowDot(ctx, x, y, 3 + 5 * tw, '255,240,200', 0.8 * tw * seg(lam, 4, 5));
        }
      }
    }
    if (age >= g0 - 0.05) {
      const shown = lam >= N ? (it.fin || '약 100만 배') : fmtKo(c) + ' 배';
      X.text(ctx, shown, 0, it.ny == null ? -H / 2 - 40 : it.ny, { font: 'serif', size: it.size || 110, color: GOLD, weight: 800 });
    }
    ctx.restore();
  };
  X.SELF.nxg2_million = 0.01;

  // ---------------------------------------------------------------- 3.4개월마다 두 배로 솟는 빛 기둥
  // it: (x,y)=기둥 바닥 가운데 · H 보이는 최대 높이 · bw 폭 · b0 첫 벽돌 높이 · at 자라기 시작 · dur · max 마지막 배수 · ruler 눈금자 나타남 · y0 y1 해
  D.nxg2_tower = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, H = it.H || 640, bw = it.bw || 120, b0 = it.b0 || 64, t0 = at(info, it.at, 1), dur = it.dur || 3, mx = it.max || 300000;
    const N = Math.log2(mx), u = seg(age, t0, t0 + dur), n = N * u, h = Math.pow(2, n), ppu = Math.min(b0, H / h), ph = h * ppu;
    const ap = E.outCubic(seg(age, 0, 0.6));
    ctx.save(); const ga = ctx.globalAlpha; ctx.globalAlpha = ga * ap;
    chalk(ctx, 'rgba(239,232,216,0.75)', 3); ctx.beginPath(); ctx.moveTo(-bw * 2.6, 0); ctx.lineTo(bw * 2.6, 0); ctx.stroke(); ctx.shadowBlur = 0;
    const tr = at(info, it.ruler, t0 - 0.6), rul = seg(age, tr, tr + 0.6), rx = it.rx == null ? -bw / 2 - 70 : it.rx;
    if (rul > 0) {
      chalk(ctx, `rgba(239,232,216,${0.6 * rul})`, 2, 0); ctx.beginPath(); ctx.moveTo(rx, 0); ctx.lineTo(rx, -H - 20); ctx.stroke();
      let prevY = 0;
      for (let e = 0; e <= 6; e++) {
        const y = -Math.pow(10, e) * ppu; if (-y > H + 10) break;
        const al = seg(prevY - y, 16, 46) * rul; prevY = y; if (al <= 0) continue;
        ctx.strokeStyle = `rgba(239,232,216,${0.16 * al})`; ctx.lineWidth = 1.5; ctx.setLineDash([6, 8]);
        ctx.beginPath(); ctx.moveTo(rx, y); ctx.lineTo(bw * 1.6, y); ctx.stroke(); ctx.setLineDash([]);
        ctx.strokeStyle = `rgba(239,232,216,${0.8 * al})`; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(rx - 14, y); ctx.lineTo(rx, y); ctx.stroke();
        X.text(ctx, KO[e], rx - 22, y + 12, { font: 'sans', size: 34, color: IVORY, align: 'right', weight: 700, alpha: al });
      }
    }
    if (ppu >= 7) {
      const nb = Math.ceil(h);
      for (let i = 0; i < nb; i++) {
        const f = Math.min(1, h - i); if (f <= 0) break;
        const y = -(i + 1) * ppu;
        ctx.globalAlpha = ga * ap * f;
        ctx.fillStyle = i === 0 ? 'rgba(232,199,90,0.6)' : 'rgba(232,199,90,0.32)'; ctx.fillRect(-bw / 2, y + 2, bw, ppu - 4);
        ctx.strokeStyle = GOLD; ctx.lineWidth = 2; ctx.strokeRect(-bw / 2, y + 2, bw, ppu - 4);
      }
      ctx.globalAlpha = ga * ap;
    } else {
      const g = ctx.createLinearGradient(0, 0, 0, -ph); g.addColorStop(0, 'rgba(232,199,90,0.5)'); g.addColorStop(1, 'rgba(255,236,180,0.9)');
      ctx.fillStyle = g; ctx.fillRect(-bw / 2, -ph, bw, ph);
      ctx.strokeStyle = GOLD; ctx.lineWidth = 2.5; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(255,214,140,0.6)'; ctx.strokeRect(-bw / 2, -ph, bw, ph); ctx.shadowBlur = 0;
      for (let j = Math.floor(n); j >= 0 && j > Math.floor(n) - 14; j--) {
        const y = -Math.pow(2, j) * ppu; if (-y < 4) break;
        ctx.strokeStyle = 'rgba(40,30,10,0.55)'; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(-bw / 2, y); ctx.lineTo(bw / 2, y); ctx.stroke();
      }
    }
    if (u > 0) {
      const fr = n % 1, fl = u < 1 ? Math.exp(-fr * 4) : 0;                      // 두 배가 될 때마다 새로 생긴 위 절반이 번쩍
      if (fl > 0.02) { ctx.fillStyle = `rgba(255,244,214,${0.45 * fl})`; ctx.fillRect(-bw / 2, -ph, bw, ph / 2); }
      glowDot(ctx, 0, -ph, 120, '255,224,160', 0.5);
      const r = M.rng(9);
      for (let i = 0; i < 26; i++) {                                               // 꼭대기에서 오르는 빛 알갱이
        const q = (t * 0.5 + r()) % 1, x = (r() - 0.5) * bw * 0.9, y = -ph - q * 120;
        ctx.fillStyle = `rgba(255,230,170,${0.8 * Math.sin(q * Math.PI)})`; ctx.beginPath(); ctx.arc(x, y, 1.6 + r() * 1.6, 0, TAU); ctx.fill();
      }
      const yr = Math.floor(M.lerp(it.y0 || 2012, it.y1 || 2018, u) + 1e-6);
      X.text(ctx, String(yr), bw / 2 + 26, Math.min(-40, -ph + 16), { font: 'sans', size: 46, color: IVORY, align: 'left', weight: 700 });
    }
    ctx.restore();
  };
  X.SELF.nxg2_tower = 0.01;

  // ---------------------------------------------------------------- 기둥 바닥을 확대한 원 (금빛 기둥 ↔ 회색 기둥)
  // it: (x,y) 원 가운데 · R · b 벽돌 높이 · from [x,y] 기둥 바닥(절대) · grow 회색 기둥이 자람(cue) · gdur · m 회색 칸 수 · hot 금빛 번쩍(cue)
  D.nxg2_loupe = (ctx, it, k, age, info) => {
    const R = it.R || 320, b = it.b || 56, ap = E.outCubic(seg(age, 0, 0.7)), t = info ? info.t : age;
    ctx.save(); const ga = ctx.globalAlpha; ctx.globalAlpha = ga * ap;
    if (it.from) {
      const fx = it.from[0] - (it.x || 0), fy = it.from[1] - (it.y || 0), d = Math.hypot(fx, fy), a0 = Math.atan2(fy, fx), da = Math.asin(Math.min(1, R / d));
      ctx.strokeStyle = 'rgba(239,232,216,0.4)'; ctx.lineWidth = 2; ctx.setLineDash([8, 9]);
      [a0 + da, a0 - da].forEach((aa) => { const tx = Math.cos(aa + (aa > a0 ? Math.PI / 2 : -Math.PI / 2)) * R, ty = Math.sin(aa + (aa > a0 ? Math.PI / 2 : -Math.PI / 2)) * R;
        ctx.beginPath(); ctx.moveTo(fx, fy); ctx.lineTo(tx, ty); ctx.stroke(); });
      ctx.setLineDash([]); ctx.beginPath(); ctx.arc(fx, fy, 30, 0, TAU); ctx.stroke();
    }
    ctx.save(); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.clip();
    ctx.fillStyle = 'rgba(10,12,16,0.94)'; ctx.fillRect(-R, -R, R * 2, R * 2);
    const base = R * 0.72, gx = -R * 0.32, mx = R * 0.3, bw = R * 0.34;
    chalk(ctx, 'rgba(239,232,216,0.7)', 3, 0); ctx.beginPath(); ctx.moveTo(-R, base); ctx.lineTo(R, base); ctx.stroke();
    const hot = seg(age, at(info, it.hot, 99), at(info, it.hot, 99) + 0.5) * (1 - 0.6 * seg(age, at(info, it.hot, 99) + 0.6, at(info, it.hot, 99) + 1.6));
    for (let i = 0; i < Math.ceil((base + R) / b) + 1; i++) {
      const y = base - (i + 1) * b;
      ctx.fillStyle = i === 0 ? 'rgba(232,199,90,0.62)' : `rgba(232,199,90,${0.34 + 0.4 * hot})`; ctx.fillRect(gx - bw / 2, y + 2, bw, b - 4);
      ctx.strokeStyle = GOLD; ctx.lineWidth = 2; ctx.strokeRect(gx - bw / 2, y + 2, bw, b - 4);
    }
    if (hot > 0) glowDot(ctx, gx, -R * 0.2, R * 0.8, '255,230,170', 0.35 * hot);
    const tg = at(info, it.grow, 1), gd = it.gdur || 1.8, gu = seg(age, tg, tg + gd), steps = Math.log2(it.m || 8);
    const gm = Math.pow(2, Math.min(steps, Math.floor(gu * steps * 1.0001) + E.outCubic((gu * steps) % 1) * (gu < 1 ? 1 : 0)));
    const nb = gu <= 0 ? 1 : gm;
    for (let i = 0; i < Math.ceil(nb); i++) {
      const f = Math.min(1, nb - i); if (f <= 0) break;
      const y = base - (i + 1) * b; ctx.globalAlpha = ga * ap * f;
      ctx.fillStyle = 'rgba(167,162,150,0.32)'; ctx.fillRect(mx - bw / 2, y + 2, bw, b - 4);
      ctx.strokeStyle = 'rgba(200,196,186,0.9)'; ctx.lineWidth = 2; ctx.strokeRect(mx - bw / 2, y + 2, bw, b - 4);
    }
    ctx.globalAlpha = ga * ap;
    ctx.restore();
    ctx.strokeStyle = 'rgba(239,232,216,0.9)'; ctx.lineWidth = 5; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(239,232,216,0.4)';
    ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke(); ctx.shadowBlur = 0;
    ctx.strokeStyle = 'rgba(255,255,255,0.18)'; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(0, 0, R - 18, -2.6, -1.9); ctx.stroke();
    ctx.restore();
  };
  X.SELF.nxg2_loupe = 0.01;

  // ---------------------------------------------------------------- 약속된 금화 탑이 계산을 먹이다 바닥남
  // it(절대 좌표, x=y=0): coin [x, 바닥 y] · n 동전 수 · box [x0,y0,x1,y1] · t0 그래프 시작 · feed 동전이 날기 시작 · gone 동전이 다 떨어짐 · tail
  D.nxg2_feed = (ctx, it, k, age, info) => {
    const [cx, cb] = it.coin, N = it.n || 22, [x0, y0, x1, y1] = it.box, t = info ? info.t : age;
    const ts = at(info, it.t0, 0.8), tf = at(info, it.feed, ts + 0.5), to = at(info, it.gone, tf + 3), te = to + (it.tail || 1.3);
    const U = (a) => seg(a, ts, te), uo = U(to), kk = it.k || 4.4, dem = (u) => (Math.exp(kk * u) - 1) / (Math.exp(kk) - 1);
    const sup = (u) => dem(Math.min(u, uo)), px = (u) => M.lerp(x0, x1, u), py = (v) => M.lerp(y1, y0, v);
    ctx.save(); const ga = ctx.globalAlpha;
    const ax = seg(age, ts - 0.5, ts);
    if (ax > 0) {
      ctx.globalAlpha = ga * ax; chalk(ctx, 'rgba(239,232,216,0.85)', 3);
      ctx.beginPath(); ctx.moveTo(x0, y0 - 20); ctx.lineTo(x0, y1); ctx.lineTo(x1 + 20, y1); ctx.stroke(); ctx.shadowBlur = 0; ctx.globalAlpha = ga;
    }
    const uN = U(age);
    if (uN > 0) {
      const uR = U(age + (it.lead || 0.7));                                            // 붉은 계산 비용이 늘 앞서 달림
      chalk(ctx, RED, 6, 14); ctx.shadowColor = 'rgba(208,101,91,0.6)';
      ctx.beginPath(); for (let i = 0; i <= 80; i++) { const u = (uR * i) / 80; i ? ctx.lineTo(px(u), py(dem(u))) : ctx.moveTo(px(u), py(dem(u))); } ctx.stroke();
      chalk(ctx, GOLD, 6, 14); ctx.shadowColor = 'rgba(255,214,140,0.6)';
      ctx.beginPath(); for (let i = 0; i <= 80; i++) { const u = (uN * i) / 80; i ? ctx.lineTo(px(u), py(sup(u))) : ctx.moveTo(px(u), py(sup(u))); } ctx.stroke();
      ctx.shadowBlur = 0;
      if (uN > uo) {                                                                   // 따라가지 못한 틈
        ctx.fillStyle = 'rgba(208,101,91,0.16)'; ctx.beginPath(); ctx.moveTo(px(uo), py(dem(uo)));
        for (let i = 0; i <= 40; i++) { const u = M.lerp(uo, uN, i / 40); ctx.lineTo(px(u), py(dem(u))); }
        ctx.lineTo(px(uN), py(sup(uN))); ctx.closePath(); ctx.fill();
      }
      glowDot(ctx, px(uR), py(dem(uR)), 44, '230,120,100', 0.7);
      glowDot(ctx, px(uN), py(sup(uN)), 34, '255,220,150', uN <= uo ? 0.7 : 0.25);
    }
    const ch = it.ch || 17, cw = it.cw || 62;
    let left = 0;
    for (let i = 0; i < N; i++) {
      const order = N - 1 - i, tl = M.lerp(tf, to, order / Math.max(1, N - 1)), fly = seg(age, tl, tl + 0.55), app = seg(age, i * 0.025, i * 0.025 + 0.25);
      const sx = cx + Math.sin(i * 2.3) * 3, sy = cb - i * ch - ch / 2;
      if (fly <= 0) { coin(ctx, sx, sy, cw, ch * 0.72, app); left++; continue; }
      if (fly >= 1) continue;
      const ua = U(tl + 0.55), tx = px(ua), ty = py(sup(ua)), e = E.inOutCubic(fly);
      const x = M.lerp(sx, tx, e), y = M.lerp(sy, ty, e) - Math.sin(e * Math.PI) * 220, s = M.lerp(1, 0.45, e);
      coin(ctx, x, y, cw * s, ch * 0.72 * s, 1 - seg(fly, 0.85, 1));
    }
    if (age > to) {                                                                    // 비어 버린 자리
      ctx.strokeStyle = `rgba(239,232,216,${0.35 * seg(age, to, to + 0.6)})`; ctx.lineWidth = 2; ctx.setLineDash([8, 8]);
      ctx.strokeRect(cx - cw - 6, cb - N * ch, cw * 2 + 12, N * ch); ctx.setLineDash([]);
    }
    ctx.restore();
  };
  X.SELF.nxg2_feed = 0.01;

  // ---------------------------------------------------------------- 사진 속 한 사람이 빛 알갱이로 흩어져 떠남
  const partCache = {};
  // it: img · w h · zoom · fx fy · reg [u0,v0,u1,v1] 사진 안 비율 · at 흩어지기 시작(cue) · dur · grade · feather · letterbox · step 알갱이 간격
  D.nxg2_dissolve = (ctx, it, k, age, info) => {
    const img = X.imgs[it.img]; if (!img) return;
    const w = it.w, h = it.h, o = { zoom: it.zoom || 1, fx: it.fx, fy: it.fy }, ta = at(info, it.at, 2), du = it.dur || 1.6, t = info ? info.t : age;
    const [sx, sy, sw, sh] = X.imgRect(img, w, h, o), toD = (u, v) => [-w / 2 + ((u * img.width - sx) / sw) * w, -h / 2 + ((v * img.height - sy) / sh) * h];
    const [ax, ay] = toD(it.reg[0], it.reg[1]), [bx, by] = toD(it.reg[2], it.reg[3]), rcx = (ax + bx) / 2, rcy = (ay + by) / 2, rw = (bx - ax) / 2, rh = (by - ay) / 2;
    const a = Math.min(1, age / (it.fin || 0.8)), e = seg(age, ta, ta + du);
    ctx.save(); ctx.globalAlpha *= a; ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    ctx.filter = it.grade || 'saturate(0.65) brightness(0.88) contrast(1.12)'; X.drawImg(ctx, img, w, h, o); ctx.filter = 'none';
    if (e > 0) {
      ctx.save(); ctx.translate(rcx, rcy); ctx.scale(1, rh / rw);
      const ee = E.inOutSine(e), g = ctx.createRadialGradient(0, 0, 0, 0, 0, rw * 1.2);
      g.addColorStop(0, `rgba(12,13,17,${0.93 * ee})`); g.addColorStop(0.72, `rgba(12,13,17,${0.82 * ee})`); g.addColorStop(1, 'rgba(12,13,17,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, rw * 1.2, 0, TAU); ctx.fill(); ctx.restore();
    }
    if (age >= ta && age < ta + du + 2.4) {
      const key = `${it.img}|${w}|${h}|${o.zoom}|${it.fx}|${it.fy}|${it.reg}`; let P = partCache[key];
      if (!P) {
        const c = document.createElement('canvas'); c.width = Math.round(w); c.height = Math.round(h);
        const g = c.getContext('2d', { willReadFrequently: true }); g.translate(w / 2, h / 2); X.drawImg(g, img, w, h, o);
        const d = g.getImageData(0, 0, c.width, c.height).data, r = M.rng(41), step = it.step || 6; P = [];
        for (let y = ay; y < by; y += step) for (let x = ax; x < bx; x += step) {
          const nx = (x - rcx) / rw, ny = (y - rcy) / rh; if (nx * nx + ny * ny > 1) continue;
          const X0 = Math.round(x + w / 2), Y0 = Math.round(y + h / 2); if (X0 < 0 || Y0 < 0 || X0 >= c.width || Y0 >= c.height) continue;
          const q = (Y0 * c.width + X0) * 4; P.push([x, y, d[q], d[q + 1], d[q + 2], r(), r(), r()]);
        }
        partCache[key] = P;
      }
      P.forEach(([x, y, R, G, B, r1, r2, r3]) => {
        const st = ta + ((x - ax) / Math.max(1, bx - ax)) * du * 0.55 + r1 * 0.35, f = seg(age, st, st + 1.5); if (f <= 0 || f >= 1) return;
        const ee = E.outCubic(f), qx = x + ee * (140 + r2 * 320), qy = y - ee * (60 + r3 * 200) + Math.sin(t * 2 + r1 * 9) * 8 * ee, s = 3.4 * (1 - f * 0.6);
        ctx.fillStyle = `rgba(${Math.min(255, R + 70)},${Math.min(255, G + 55)},${Math.min(255, B + 25)},${(1 - f) * 0.95})`; ctx.fillRect(qx, qy, s, s);
      });
    }
    const fe = it.feather == null ? 0.1 : it.feather, bd = '14,15,18';
    [[[-w / 2, 0, -w / 2 + w * fe, 0], [-w / 2, -h / 2, w * fe, h]], [[w / 2, 0, w / 2 - w * fe, 0], [w / 2 - w * fe, -h / 2, w * fe, h]],
     [[0, -h / 2, 0, -h / 2 + h * fe], [-w / 2, -h / 2, w, h * fe]], [[0, h / 2, 0, h / 2 - h * fe], [-w / 2, h / 2 - h * fe, w, h * fe]]].forEach(([g4, rc]) => {
      const g = ctx.createLinearGradient(...g4); g.addColorStop(0, `rgba(${bd},1)`); g.addColorStop(1, `rgba(${bd},0)`); ctx.fillStyle = g; ctx.fillRect(...rc);
    });
    if (it.letterbox) { const bar = (h - w / 2.39) / 2; if (bar > 0) { ctx.fillStyle = '#050506'; ctx.fillRect(-w / 2, -h / 2, w, bar); ctx.fillRect(-w / 2, h / 2 - bar, w, bar); } }
    ctx.restore();
  };
  X.SELF.nxg2_dissolve = 0.01;

  // ---------------------------------------------------------------- 금고 안 큰 신경망 → 작은 모델부터 하나씩 나옴
  // it: (x,y) 금고 가운데 · R · hot 연결이 빛남(cue) · lock 창살이 내려옴(cue) · steps [cue|초…] 작은 모델 · open 금고가 열림 · spots [[x,y,r]…](절대)
  D.nxg2_release = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.R || 230, ap = E.outCubic(seg(age, 0, 0.9));
    const tl = at(info, it.lock, 99), top = at(info, it.open, 99), th = at(info, it.hot, 99), steps = (it.steps || []).map((s) => at(info, s, 99));
    ctx.save(); const ga = ctx.globalAlpha; ctx.globalAlpha = ga * ap;
    const hot = seg(age, th, th + 0.6), up = E.inOutCubic(seg(age, top, top + 0.8));
    glowDot(ctx, 0, 0, R * 1.6, '255,214,140', 0.10 + 0.12 * hot + 0.25 * up);
    const big = netNodes(R * 1.8, R * 1.5, [4, 7, 9, 9, 7, 4], 21);
    drawNet(ctx, big, { a: 1, col: hot > 0 ? '232,199,90' : '127,179,200', ea: 0.14 + 0.22 * hot + 0.2 * up, t, flow: true, nr: 4.5, fc: '#ffe2a0' });
    const down = E.outCubic(seg(age, tl, tl + 0.45)), cover = down * (1 - up), fw = R * 2.1, fh = R * 1.8;
    if (down > 0) {
      ctx.strokeStyle = `rgba(214,226,236,${0.8 * (1 - up * 0.6)})`; ctx.lineWidth = 4; ctx.strokeRect(-fw / 2, -fh / 2, fw, fh);
      if (cover > 0) {
        ctx.save(); ctx.beginPath(); ctx.rect(-fw / 2, -fh / 2, fw, fh * cover); ctx.clip();
        ctx.fillStyle = `rgba(8,10,14,${0.5 * cover})`; ctx.fillRect(-fw / 2, -fh / 2, fw, fh);
        ctx.strokeStyle = 'rgba(214,226,236,0.9)'; ctx.lineWidth = 7; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(200,220,236,0.4)';
        for (let i = 1; i < 10; i++) { const x = -fw / 2 + (fw * i) / 10; ctx.beginPath(); ctx.moveTo(x, -fh / 2); ctx.lineTo(x, fh / 2); ctx.stroke(); }
        ctx.beginPath(); ctx.moveTo(-fw / 2, 0); ctx.lineTo(fw / 2, 0); ctx.stroke(); ctx.shadowBlur = 0;
        ctx.restore();
        if (cover > 0.95) {                                                            // 붉은 자물쇠
          const ly = fh / 2 - 10, la = seg(age, tl + 0.4, tl + 0.7);
          ctx.globalAlpha = ga * ap * la; ctx.fillStyle = 'rgba(30,12,10,0.95)'; ctx.fillRect(-46, ly - 40, 92, 72);
          ctx.strokeStyle = RED; ctx.lineWidth = 6; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(208,101,91,0.8)'; ctx.strokeRect(-46, ly - 40, 92, 72);
          ctx.beginPath(); ctx.arc(0, ly - 40, 30, Math.PI, TAU); ctx.stroke(); ctx.shadowBlur = 0;
          ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(0, ly - 8, 8, 0, TAU); ctx.fill(); ctx.globalAlpha = ga * ap;
        }
      }
    }
    (it.spots || []).forEach(([sx, sy, sr], i) => {
      const f = E.inOutCubic(seg(age, steps[i], steps[i] + 0.6)); if (f <= 0) return;
      const x = M.lerp(0, sx - (it.x || 0), f), y = M.lerp(0, sy - (it.y || 0), f), rr = M.lerp(R * 0.25, sr, f);
      const nodes = netNodes(rr * 1.8, rr * 1.5, [3, 4 + i, 5 + i, 3], 30 + i);
      ctx.save(); ctx.translate(x, y); glowDot(ctx, 0, 0, rr * 1.5, '239,232,216', 0.12 * f); drawNet(ctx, nodes, { a: f, col: '239,232,216', ea: 0.32, t, flow: true, nr: 3.4 }); ctx.restore();
    });
    if (up > 0) glowDot(ctx, 0, 0, R * 1.3, '255,240,200', 0.5 * up * (1 - seg(age, top + 0.8, top + 2.2)));
    ctx.restore();
  };
  X.SELF.nxg2_release = 0.01;

  // ---------------------------------------------------------------- 글이 신경망으로 들어가고 다음 낱말 후보가 나옴 (청사진)
  // it(절대): words [[글, x]…] · wy · bw 상자 폭 · net [cx,cy,w,h] · layers · outs [[글, 확률]…] · ox oy dy · bl 막대 최대 길이 · rd 읽기 · nx 후보 · pk 고름
  D.nxg2_lm = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, [ncx, ncy, nw, nh] = it.net, rd = at(info, it.rd, 1), nx = at(info, it.nx, 3), pk = at(info, it.pk, 4);
    ctx.save(); const ga = ctx.globalAlpha;
    const nodes = netNodes(nw, nh, it.layers || [4, 6, 7, 6, 4], 12).map((c) => c.map(([x, y]) => [x + ncx, y + ncy]));
    const gN = E.outCubic(seg(age, 0, 1.1)), busy = seg(age, rd, rd + 0.6);
    drawNet(ctx, nodes, { a: gN, col: '214,226,236', ea: 0.28 + 0.2 * busy, t, flow: busy > 0, pulse: 0.8, nr: 5, fc: '#ffe2a0' });
    (it.words || []).forEach(([s, x], i) => {
      const ti = rd + i * 0.35, f = E.outCubic(seg(age, ti, ti + 0.35)); if (f <= 0) return;
      const bw = it.bw || 200, y = it.wy;
      ctx.globalAlpha = ga * f; chalk(ctx, 'rgba(214,226,236,0.9)', 3, 8); ctx.strokeRect(x - bw / 2, y - 46, bw, 92); ctx.shadowBlur = 0;
      X.text(ctx, s, x, y + 18, { font: 'sans', size: 50, color: LIGHT, weight: 700 });
      ctx.globalAlpha = ga;
      if (age > ti + 0.25) {
        const tx = ncx - nw / 2, ys = nodes[0].map((p) => p[1]);
        for (let j = 0; j < 12; j++) {
          const u = (t * 0.7 + j / 12 + i * 0.27) % 1, ty = ys[(j + i) % ys.length], sx0 = x + bw / 2;
          const qx = M.lerp(sx0, tx, u), qy = M.lerp(y, ty, E.inOutSine(u));
          ctx.fillStyle = `rgba(255,226,160,${0.9 * Math.sin(u * Math.PI) * f})`; ctx.beginPath(); ctx.arc(qx, qy, 3, 0, TAU); ctx.fill();
        }
      }
    });
    const pkk = seg(age, pk, pk + 0.5);
    (it.outs || []).forEach(([s, p], i) => {
      const ti = nx + i * 0.22, f = E.outCubic(seg(age, ti, ti + 0.4)); if (f <= 0) return;
      const y = it.oy + i * it.dy, picked = i === 0 ? pkk : 0, dim = i === 0 ? 1 : 1 - 0.55 * pkk;
      ctx.globalAlpha = ga * f * dim;
      ctx.strokeStyle = picked > 0 ? `rgba(232,199,90,${0.5 + 0.4 * picked})` : 'rgba(214,226,236,0.45)'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(ncx + nw / 2, ncy); ctx.bezierCurveTo(ncx + nw / 2 + 80, ncy, it.ox - 120, y, it.ox - 24, y); ctx.stroke();
      X.text(ctx, s, it.ox, y + 17, { font: 'sans', size: 48, color: picked > 0.5 ? GOLD : LIGHT, align: 'left', weight: 700 });
      const bl = (it.bl || 300) * p * E.outCubic(seg(age, ti + 0.2, ti + 0.8));
      ctx.fillStyle = picked > 0 ? `rgba(232,199,90,${0.6 + 0.35 * picked})` : 'rgba(214,226,236,0.55)'; ctx.fillRect(it.ox + (it.bx || 250), y - 12, bl, 24);
      if (picked > 0) { ctx.shadowBlur = 0; glowDot(ctx, it.ox + 90, y, 150, '255,214,140', 0.25 * picked); }
      ctx.globalAlpha = ga;
    });
    ctx.restore();
  };
  X.SELF.nxg2_lm = 0.01;

  // ---------------------------------------------------------------- 분필 그래프 + 굴러가는 공
  function cmap(it, m) {
    const [x0, y0, x1, y1] = it.box;
    if (it.f === 'nll') {
      const X0 = it.xr ? it.xr[0] : 0.01, X1 = it.xr ? it.xr[1] : 1, Y1 = it.ymax || 4.9;
      return { f: (p) => -Math.log(p), X: (p) => M.lerp(x0, x1, (p - X0) / (X1 - X0)), Y: (v) => M.lerp(y1, y0, v / Y1), s2x: (s) => M.lerp(X0, X1, s), x2s: (p) => (p - X0) / (X1 - X0) };
    }
    const Dd = it.D || 4, A = it.A || 4, B = it.B || 0.25, xhi = Math.pow(10, Dd), ylo = it.ylo || 0.3, yhi = it.yhi || 5, yml = A * 1.08;
    return {
      f: (x) => A * Math.pow(x, -B),
      X: (x) => M.lerp(x0, x1, M.lerp((x - 1) / (xhi - 1), Math.log10(x) / Dd, m)),
      Y: (v) => M.lerp(y1, y0, M.lerp(v / yml, (Math.log10(v) - Math.log10(ylo)) / (Math.log10(yhi) - Math.log10(ylo)), m)),
      s2x: (s) => Math.pow(10, s * Dd), x2s: (x) => Math.log10(x) / Dd,
    };
  }
  const ballRGB = { red: '208,101,91', gold: '232,199,90', ivory: '239,232,216' };
  // it(절대): box · f 'nll'|'pow' · D A B ylo yhi · m(0 보통 눈금 · 1 10배 눈금) · lg 펴지기 시작(cue) · ldur · draw 곡선 그리기(cue|초) · dd · col · beam
  //   xl yl 축 이름 · xt [[값, 글]…] (보통 눈금) · dec 10배 눈금 글 보이기 · tk 차례로 켜지는 10배 눈금(cue) · tks · x10 '×10' 표시(cue)
  //   ball [[cue|초, 값, 색]…] · bar 손실 막대 · guide 점선+값 · chain [cue, cue] 발목 사슬 · trail 금빛 자국 · noAxes
  D.nxg2_curve = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, [x0, y0, x1, y1] = it.box, lg = at(info, it.lg, null);
    const m = lg == null ? (it.m || 0) : E.inOutCubic(seg(age, lg, lg + (it.ldur || 1.4)));
    const C = cmap(it, m), td = at(info, it.draw, 0), pd = it.dd === 0 ? 1 : E.inOutSine(seg(age, td, td + (it.dd || 1.4)));
    ctx.save(); const ga = ctx.globalAlpha;
    const ax = it.noAxes ? 0 : seg(age, 0, 0.5);
    if (ax > 0) {
      ctx.globalAlpha = ga * ax; chalk(ctx, 'rgba(239,232,216,0.85)', 3);
      ctx.beginPath(); ctx.moveTo(x0, y0 - 30); ctx.lineTo(x0, y1); ctx.lineTo(x1 + 30, y1); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(x0 - 10, y0 - 16); ctx.lineTo(x0, y0 - 32); ctx.lineTo(x0 + 10, y0 - 16); ctx.moveTo(x1 + 14, y1 - 10); ctx.lineTo(x1 + 32, y1); ctx.lineTo(x1 + 14, y1 + 10); ctx.stroke(); ctx.shadowBlur = 0;
      if (it.yl) X.text(ctx, it.yl, x0 + 22, y0 - 6, { font: 'hand', size: 44, color: GRAY, align: 'left' });
      if (it.xl) X.text(ctx, it.xl, x1 + 44, y1 + 14, { font: 'hand', size: 42, color: GRAY, align: 'left' });
      (it.xt || []).forEach(([v, s]) => { const x = C.X(v); ctx.strokeStyle = 'rgba(239,232,216,0.7)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x, y1 + 12); ctx.stroke();
        X.text(ctx, s, x, y1 + 50, { font: 'sans', size: 34, color: IVORY, weight: 700, alpha: 0.85 }); });
      if (it.f !== 'nll') {
        const Dd = it.D || 4, tk = at(info, it.tk, null), tks = it.tks || 0.22;
        for (let e = 0; e <= Dd; e++) {
          const x = C.X(Math.pow(10, e)), la = (it.dec ? 1 : m) * (tk == null ? 1 : seg(age, tk + e * tks, tk + e * tks + 0.3));
          if (la <= 0.02) continue;
          ctx.globalAlpha = ga * ax * la; ctx.strokeStyle = tk != null ? GOLD : 'rgba(239,232,216,0.8)'; ctx.lineWidth = 3;
          ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x, y1 + 14); ctx.stroke();
          X.text(ctx, KO[e], x, y1 + 52, { font: 'sans', size: it.ks || 32, color: tk != null ? GOLD : IVORY, weight: 700 });
        }
        const tx = at(info, it.x10, null);
        if (tx != null) for (let e = 0; e < Dd; e++) {
          const la = seg(age, tx + e * 0.16, tx + e * 0.16 + 0.3); if (la <= 0) continue;
          const xa = C.X(Math.pow(10, e)), xb = C.X(Math.pow(10, e + 1)), yy = y1 + 82;
          ctx.globalAlpha = ga * ax * la; ctx.strokeStyle = GOLD; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.moveTo(xa + 6, yy - 8); ctx.quadraticCurveTo((xa + xb) / 2, yy + 14, xb - 6, yy - 8); ctx.stroke();
          X.text(ctx, '×10', (xa + xb) / 2, yy + 44, { font: 'sans', size: 30, color: GOLD, weight: 700 });
        }
        ctx.globalAlpha = ga;
      }
      ctx.globalAlpha = ga;
    }
    // 곡선
    if (pd > 0) {
      const pts = []; for (let i = 0; i <= 220; i++) { const x = C.s2x(i / 220), X0 = C.X(x); if ((X0 - x0) / (x1 - x0) > pd + 1e-6) break; pts.push([X0, C.Y(C.f(x))]); }
      if (it.hill && pts.length > 1) {                                                  // 곡선 아래를 분필 빗금 언덕으로 (공이 구르는 땅)
        const hp = () => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.lineTo(pts[pts.length - 1][0], y1); ctx.lineTo(pts[0][0], y1); ctx.closePath(); };
        ctx.save(); hp(); const hg = ctx.createLinearGradient(0, y0, 0, y1); hg.addColorStop(0, 'rgba(239,232,216,0.12)'); hg.addColorStop(1, 'rgba(239,232,216,0.03)');
        ctx.fillStyle = hg; ctx.fill(); ctx.clip(); ctx.strokeStyle = 'rgba(239,232,216,0.10)'; ctx.lineWidth = 2;
        for (let x = x0 - (y1 - y0); x < x1; x += 22) { ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x + (y1 - y0), y0); ctx.stroke(); }
        ctx.restore();
      }
      if (it.beam) { ctx.strokeStyle = 'rgba(255,214,140,0.16)'; ctx.lineWidth = 34; ctx.lineCap = 'round'; ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); }
      chalk(ctx, it.col || IVORY, it.cw || 6, 14); ctx.shadowColor = it.col === GOLD ? 'rgba(255,214,140,0.6)' : 'rgba(240,226,196,0.4)';
      ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); ctx.shadowBlur = 0;
      const tr = at(info, it.run, null);                                               // 선을 따라 달리는 빛
      if (tr != null) { const ru = E.inOutSine(seg(age, tr, tr + (it.rdur || 1.6))); if (ru > 0 && ru < 1) { const xv = C.s2x(ru), qx = C.X(xv), qy = C.Y(C.f(xv));
        glowDot(ctx, qx, qy, 90, '255,244,214', 0.8); glowDot(ctx, qx, qy, 22, '255,255,255', 0.95); } }
    }
    // 공
    const kf = (it.ball || []).map(([c, v, col]) => [at(info, c, 0), v, col || 'ivory']);
    if (kf.length && age >= kf[0][0]) {
      let s = C.x2s(kf[0][1]), col = kf[0][2], moving = 0, from = s;
      for (let i = 1; i < kf.length; i++) { const e = E.inOutCubic(seg(age, kf[i][0], kf[i][0] + (it.bdur || 0.9))); if (e <= 0) break;
        from = s; s = M.lerp(s, C.x2s(kf[i][1]), e); if (e < 1) moving = 1; if (e > 0.5) col = kf[i][2]; }
      const bv = C.s2x(s), bx = C.X(bv), by = C.Y(C.f(bv)), ba = seg(age, kf[0][0], kf[0][0] + 0.4), rb = it.rb || 24;
      ctx.globalAlpha = ga * ba;
      if (it.pbar) { ctx.strokeStyle = 'rgba(232,199,90,0.95)'; ctx.lineWidth = 14; ctx.lineCap = 'butt'; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(255,214,140,0.6)';
        ctx.beginPath(); ctx.moveTo(x0, y1 + 20); ctx.lineTo(bx, y1 + 20); ctx.stroke(); ctx.shadowBlur = 0; }   // 정답에 준 확률 = 금빛 가로 막대
      if (it.bar) { ctx.strokeStyle = 'rgba(208,101,91,0.9)'; ctx.lineWidth = 16; ctx.lineCap = 'butt'; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(208,101,91,0.6)';
        ctx.beginPath(); ctx.moveTo(x0 - 26, y1); ctx.lineTo(x0 - 26, by); ctx.stroke(); ctx.shadowBlur = 0; }
      if (it.guide) {
        ctx.strokeStyle = 'rgba(239,232,216,0.55)'; ctx.lineWidth = 2; ctx.setLineDash([8, 9]);
        ctx.beginPath(); ctx.moveTo(bx, by + rb); ctx.lineTo(bx, y1); ctx.moveTo(bx - rb, by); ctx.lineTo(x0 - 26, by); ctx.stroke(); ctx.setLineDash([]);
        const gl = (it.gl || []).find(([v]) => Math.abs(v - bv) < 0.002);
        if (gl && !moving) X.text(ctx, gl[1], bx, y1 + 52, { font: 'sans', size: 40, color: GOLD, weight: 800 });
      }
      if (it.trail) { const r0 = Math.min(from, s), r1 = Math.max(from, s);
        for (let q = 0; q <= 18; q++) { const ss = M.lerp(r0, r1, q / 18), xv = C.s2x(ss); glowDot(ctx, C.X(xv), C.Y(C.f(xv)), 9, '255,214,140', 0.4); } }
      glowDot(ctx, bx, by - rb * 0.2, rb * 3.2, ballRGB[col] || ballRGB.ivory, 0.45);
      ctx.fillStyle = `rgba(${ballRGB[col] || ballRGB.ivory},1)`; ctx.beginPath(); ctx.arc(bx, by - rb * 0.9, rb, 0, TAU); ctx.fill();
      ctx.fillStyle = 'rgba(255,255,255,0.45)'; ctx.beginPath(); ctx.arc(bx - rb * 0.32, by - rb * 1.2, rb * 0.32, 0, TAU); ctx.fill();
      if (it.chain) {
        const c0 = at(info, it.chain[0], 99), c1 = at(info, it.chain[1], 99), on = seg(age, c0, c0 + 0.3), off = seg(age, c1, c1 + 0.6);
        if (on > 0 && off < 1) {
          const axp = bx - 170, ayp = y1, n = 6;
          ctx.globalAlpha = ga * ba * on * (1 - off);
          ctx.strokeStyle = RED; ctx.lineWidth = 5; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(208,101,91,0.7)';
          for (let i = 0; i < n; i++) { const u = (i + 0.5) / n, cxp = M.lerp(bx, axp, u), cyp = M.lerp(by - rb * 0.4, ayp, u) + off * 80 * u;
            ctx.save(); ctx.translate(cxp, cyp); ctx.rotate(Math.atan2(ayp - by, axp - bx) + (i % 2 ? Math.PI / 2 : 0) * 0.0); ctx.beginPath(); ctx.ellipse(0, 0, 18, i % 2 ? 6 : 10, i % 2 ? Math.PI / 2 : 0, 0, TAU); ctx.stroke(); ctx.restore(); }
          ctx.fillStyle = 'rgba(40,14,12,0.95)'; ctx.fillRect(axp - 26, ayp - 18, 52, 30); ctx.strokeRect(axp - 26, ayp - 18, 52, 30); ctx.shadowBlur = 0;
        }
      }
      ctx.globalAlpha = ga;
    }
    ctx.restore();
  };
  X.SELF.nxg2_curve = 0.01;

  // ---------------------------------------------------------------- 수많은 실험 점이 하나씩 찍힘
  // it(절대): box [x0,y0,x1,y1] · n · at 찍기 시작(cue) · dur · seed
  D.nxg2_scatter = (ctx, it, k, age, info) => {
    const [x0, y0, x1, y1] = it.box, ta = at(info, it.at, 0), du = it.dur || 2.4, n = it.n || 160, r = M.rng(it.seed || 13);
    ctx.save(); const ga = ctx.globalAlpha, ax = seg(age, 0, 0.5);
    ctx.globalAlpha = ga * ax; chalk(ctx, 'rgba(239,232,216,0.8)', 3);
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0, y1); ctx.lineTo(x1, y1); ctx.stroke(); ctx.shadowBlur = 0; ctx.globalAlpha = ga;
    const cols = ['232,199,90', '239,232,216', '127,179,200'];
    for (let i = 0; i < n; i++) {
      const u = r(), band = r(), c = Math.floor(r() * 3), st = ta + (i / n) * du, f = seg(age, st, st + 0.25);
      if (f <= 0) continue;
      const x = M.lerp(x0 + 30, x1 - 20, u), yy = M.lerp(y0 + 40, y1 - 40, 0.08 + 0.84 * Math.pow(1 - u, 1.6)) + (band - 0.5) * 70;
      glowDot(ctx, x, yy, 12, cols[c], 0.35 * f); ctx.fillStyle = `rgba(${cols[c]},${0.95 * f})`; ctx.beginPath(); ctx.arc(x, yy, 4.2, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxg2_scatter = 0.01;

  // ---------------------------------------------------------------- 청사진 기계: 손잡이 셋
  // it(절대): dials [[x,y]…] · R · net [cx,cy,w,h] · spin(cue) · d [cue×3] · ins 들어가는 글자
  D.nxg2_dials = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.R || 92, [ncx, ncy, nw, nh] = it.net, sp = at(info, it.spin, 99), ds = (it.d || []).map((c) => at(info, c, 99));
    ctx.save(); const ga = ctx.globalAlpha;
    const turn = ds.map((d) => E.inOutCubic(seg(age, d, d + 1.0)));
    const grow = turn[0] || 0, small = netNodes(nw * 0.5, nh * 0.55, [3, 4, 4, 3], 14).map((c) => c.map(([x, y]) => [x + ncx, y + ncy]));
    const bigN = netNodes(nw * M.lerp(0.6, 1, grow), nh * M.lerp(0.6, 1, grow), [4, 6, 8, 8, 6, 4], 15).map((c) => c.map(([x, y]) => [x + ncx, y + ncy]));
    const a0 = E.outCubic(seg(age, 0, 0.9)), hum = (turn[2] || 0);
    drawNet(ctx, small, { a: a0 * (1 - grow), col: '214,226,236', ea: 0.35, t, flow: true, nr: 5 });
    drawNet(ctx, bigN, { a: a0 * grow, col: hum > 0 ? '232,199,90' : '214,226,236', ea: 0.26 + 0.18 * hum, t, flow: true, pulse: 0.45 + 0.9 * hum, nr: 5, fc: '#ffe2a0' });
    (it.dials || []).forEach(([x, y], i) => {
      const da = E.outCubic(seg(age, 0.15 * i, 0.15 * i + 0.7)); if (da <= 0) return;
      ctx.globalAlpha = ga * da;
      const off = (i - 1) * nw * 0.32, wy = (y - R + ncy + nh / 2) / 2, tx = ncx + off, top = ncy + nh / 2 + 10;
      const on = turn[i] || 0;
      ctx.strokeStyle = on > 0 ? `rgba(232,199,90,${0.5 + 0.4 * on})` : 'rgba(214,226,236,0.6)'; ctx.lineWidth = 3; ctx.setLineDash(on > 0 ? [] : [10, 8]);
      ctx.beginPath(); ctx.moveTo(x, y - R - 6); ctx.lineTo(x, wy); ctx.lineTo(tx, wy); ctx.lineTo(tx, top); ctx.stroke(); ctx.setLineDash([]);
      const pathPt = (u) => { const L1 = Math.abs(wy - (y - R - 6)), L2 = Math.abs(tx - x), L3 = Math.abs(top - wy), L = L1 + L2 + L3, d = u * L;
        if (d < L1) return [x, (y - R - 6) - d]; if (d < L1 + L2) return [x + Math.sign(tx - x) * (d - L1), wy]; return [tx, wy - (d - L1 - L2)]; };
      if (on > 0 && i === 1) {                                                         // 글이 흘러듦
        const gl = it.ins || '가나다라마바사아자차카타파하';
        for (let j = 0; j < 9; j++) { const u = (t * 0.45 + j / 9) % 1, [px, py] = pathPt(u);
          X.text(ctx, gl[(j * 5 + Math.floor(t * 2)) % gl.length], px + 18, py + 10, { font: 'sans', size: 28, color: GOLD, weight: 700, alpha: on * Math.sin(u * Math.PI) }); }
      }
      if (on > 0 && i === 2) {                                                         // 전기가 들어감
        ctx.strokeStyle = `rgba(255,226,140,${0.85 * on})`; ctx.lineWidth = 3; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(255,214,120,0.9)';
        const r = M.rng(Math.floor(t * 14)); ctx.beginPath();
        for (let q = 0; q <= 26; q++) { const [px, py] = pathPt(q / 26); const j = (r() - 0.5) * 18; q ? ctx.lineTo(px + (py === wy ? 0 : j), py + (py === wy ? j : 0)) : ctx.moveTo(px, py); }
        ctx.stroke(); ctx.shadowBlur = 0;
      }
      if (on > 0 && i === 0) for (let j = 0; j < 6; j++) { const u = (t * 0.5 + j / 6) % 1, [px, py] = pathPt(u); glowDot(ctx, px, py, 10, '255,226,160', 0.7 * on * Math.sin(u * Math.PI)); }
      // 손잡이
      glowDot(ctx, x, y, R * 1.6, '255,214,140', 0.22 * on);
      ctx.fillStyle = 'rgba(12,22,36,0.9)'; ctx.beginPath(); ctx.arc(x, y, R, 0, TAU); ctx.fill();
      ctx.strokeStyle = on > 0 ? GOLD : 'rgba(214,226,236,0.9)'; ctx.lineWidth = 4; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(214,226,236,0.4)';
      ctx.beginPath(); ctx.arc(x, y, R, 0, TAU); ctx.stroke(); ctx.shadowBlur = 0;
      for (let q = 0; q <= 10; q++) { const aa = -Math.PI * 1.25 + (q / 10) * Math.PI * 1.5, lit = q / 10 <= on * 0.999 + 0.001;
        ctx.strokeStyle = lit && on > 0 ? GOLD : 'rgba(214,226,236,0.5)'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(x + Math.cos(aa) * (R + 10), y + Math.sin(aa) * (R + 10)); ctx.lineTo(x + Math.cos(aa) * (R + 24), y + Math.sin(aa) * (R + 24)); ctx.stroke(); }
      const wig = seg(age, sp, sp + 0.25) * (1 - seg(age, sp + 0.25, sp + 0.9)) * Math.sin((age - sp) * 30) * 0.18;
      const ang = -Math.PI * 1.25 + on * Math.PI * 1.5 + wig;
      ctx.strokeStyle = on > 0 ? GOLD : LIGHT; ctx.lineWidth = 7; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(ang) * R * 0.78, y + Math.sin(ang) * R * 0.78); ctx.stroke();
      ctx.fillStyle = on > 0 ? GOLD : LIGHT; ctx.beginPath(); ctx.arc(x, y, 9, 0, TAU); ctx.fill();
      ctx.globalAlpha = ga;
    });
    ctx.restore();
  };
  X.SELF.nxg2_dials = 0.01;

  // ---------------------------------------------------------------- 연결마다 붙은 숫자(파라미터)가 학습하며 조금씩 바뀜
  // it(절대): box · layers · num 숫자가 붙음(cue) · adj 바뀌기 시작(cue) · glow 연결이 빛남(cue) · frac 숫자 붙는 비율
  D.nxg2_weights = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, [x0, y0, x1, y1] = it.box, L = it.layers || [4, 6, 6, 4], r = M.rng(it.seed || 8);
    const nodes = L.map((n, i) => Array.from({ length: n }, (_, j) => [M.lerp(x0, x1, i / (L.length - 1)), M.lerp(y0, y1, (j + 0.5) / n) + (r() - 0.5) * 20]));
    const edges = []; for (let i = 0; i < L.length - 1; i++) nodes[i].forEach((p) => nodes[i + 1].forEach((q) => edges.push([p, q, r() * 3 - 1.5, r(), r(), r()])));
    const tn = at(info, it.num, 1), ta = at(info, it.adj, 3), tg = at(info, it.glow, 5), gl = seg(age, tg, tg + 0.8), gr = E.outCubic(seg(age, 0, 1.0));
    ctx.save(); const ga = ctx.globalAlpha;
    edges.forEach(([p, q]) => { ctx.strokeStyle = `rgba(${gl > 0 ? '232,199,90' : '150,190,210'},${(0.3 + 0.25 * gl) * gr})`; ctx.lineWidth = 1.6 + 1.2 * gl;
      ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); });
    if (gl > 0) edges.forEach(([p, q, , r1], i) => { if (i % 2) return; const u = (t * 0.5 + r1) % 1;
      ctx.fillStyle = `rgba(255,236,190,${0.9 * gl * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(M.lerp(p[0], q[0], u), M.lerp(p[1], q[1], u), 3, 0, TAU); ctx.fill(); });
    nodes.forEach((c) => c.forEach(([x, y]) => { glowDot(ctx, x, y, 34, '239,232,216', 0.45 * gr); ctx.fillStyle = `rgba(239,232,216,${gr})`; ctx.beginPath(); ctx.arc(x, y, 8, 0, TAU); ctx.fill(); }));
    const lab = [];                                                                    // 숫자는 출발 점마다 하나씩 (겹치지 않게 엇갈려)
    for (let i = 0; i < L.length - 1; i++) nodes[i].forEach((p, a) => { const b = (a * 2 + i) % L[i + 1], q = nodes[i + 1][b], u = 0.3 + 0.36 * ((a + i) % 2);
      lab.push([M.lerp(p[0], q[0], u), M.lerp(p[1], q[1], u) - 6, r() * 3 - 1.5, r(), r()]); });
    lab.forEach(([x, y, v, r1, r3], n) => {
      const st = tn + n * 0.06, f = seg(age, st, st + 0.3); if (f <= 0) return;
      const ph = (age - ta) * (1.2 + r3 * 2.4) + r1 * 20, dv = age > ta ? 0.01 * Math.round(9 * Math.sin(ph)) : 0, val = (v + dv).toFixed(2);
      const chg = age > ta ? Math.abs(Math.sin(ph * 2)) : 0;
      ctx.globalAlpha = ga * f; ctx.fillStyle = 'rgba(8,10,16,0.82)'; ctx.fillRect(x - 46, y - 26, 92, 36);
      ctx.strokeStyle = `rgba(232,199,90,${0.35 + 0.5 * chg})`; ctx.lineWidth = 1.5; ctx.strokeRect(x - 46, y - 26, 92, 36);
      X.text(ctx, val, x, y + 3, { font: 'sans', size: 28, color: chg > 0.85 ? '#fff4d6' : GOLD, weight: 700 });
      ctx.globalAlpha = ga;
    });
    ctx.restore();
  };
  X.SELF.nxg2_weights = 0.01;

  // ---------------------------------------------------------------- 분필 글이 낱말 · 낱말 조각으로 잘려 모델로 들어감
  // it(절대): parts [[글, 낱말 번호]…] · cx ty size · cut 낱말로 자름(cue) · cut2 조각으로 자름(cue) · feed 모델로 들어감(cue) · to [x,y] 모델 자리
  D.nxg2_tokens = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, size = it.size || 110, parts = it.parts, tc = at(info, it.cut, 1), tc2 = at(info, it.cut2, 2), tf = at(info, it.feed, 3);
    ctx.save(); const ga = ctx.globalAlpha; ctx.font = X.serifF(800, size);
    const ws = parts.map(([s]) => ctx.measureText(s).width), sp = ctx.measureText(' ').width;
    const g1 = E.outCubic(seg(age, tc, tc + 0.5)) * 54, g2 = E.outCubic(seg(age, tc2, tc2 + 0.5)) * 54;
    let tot = 0; parts.forEach(([, wi], i) => { if (i) tot += parts[i - 1][1] !== wi ? sp + g1 : g2; tot += ws[i]; });
    let x = it.cx - tot / 2;
    const xs = parts.map(([, wi], i) => { if (i) x += parts[i - 1][1] !== wi ? sp + g1 : g2; const c = x + ws[i] / 2; x += ws[i]; return c; });
    const [mx, my] = it.to || [1600, 440], nw = it.nw || 360, nh = it.nh || 300, n = parts.length, row = 128;
    const arr = parts.map((_, i) => seg(age, tf + i * 0.38 + 0.55, tf + i * 0.38 + 0.75));
    const pulse = arr.reduce((a, f, i) => a + Math.exp(-Math.max(0, age - (tf + i * 0.38 + 0.6)) * 4) * (f > 0 ? 1 : 0), 0);
    const na = seg(age, tf - 0.6, tf - 0.1);
    if (na > 0) {
      glowDot(ctx, mx, my, nw * 0.7, '255,214,140', (0.08 + 0.2 * Math.min(1, pulse)) * na);
      const nodes = netNodes(nw, nh, [3, 5, 5, 3], 4).map((c) => c.map(([a2, b2]) => [a2 + mx, b2 + my]));
      drawNet(ctx, nodes, { a: na, col: pulse > 0.2 ? '232,199,90' : '239,232,216', ea: 0.3 + 0.3 * Math.min(1, pulse), t, flow: true, nr: 4.5, fc: '#ffe2a0' });
    }
    const groups = []; parts.forEach(([, wi], i) => { const g = groups.find((q) => q.wi === wi); g ? g.ix.push(i) : groups.push({ wi, ix: [i] }); });
    const wb = seg(age, tc + 0.3, tc + 0.8), pb = seg(age, tc2 + 0.25, tc2 + 0.7);
    parts.forEach(([s], i) => {
      const fi = tf + i * 0.38, f = E.inOutCubic(seg(age, fi, fi + 0.6)), app = seg(age, 0.05 * i, 0.05 * i + 0.4);
      const tx = mx - ((n - 1) / 2) * row + i * row, ty = my + nh / 2 + 110;
      const cyp = it.ty - 400, u1 = 1 - f, bx = u1 * u1 * xs[i] + 2 * u1 * f * tx + f * f * tx, by = u1 * u1 * it.ty + 2 * u1 * f * cyp + f * f * ty, sc = M.lerp(1, 0.42, f);   // 위로 솟았다가 신경망을 지나 아래 줄로
      if (app <= 0) return;
      ctx.save(); ctx.translate(bx, by); ctx.scale(sc, sc); ctx.globalAlpha = ga * app;
      if (f > 0) glowDot(ctx, 0, 0, 120, '255,214,140', 0.35 * Math.sin(f * Math.PI));
      X.text(ctx, s, 0, size * 0.36, { font: 'serif', size, color: f > 0.95 ? GOLD : LIGHT, weight: 800 });
      if (pb > 0 || f > 0) { ctx.globalAlpha = ga * app * Math.max(pb, f > 0 ? 1 : 0); chalk(ctx, f > 0.95 ? 'rgba(232,199,90,0.9)' : 'rgba(239,232,216,0.85)', 3 / sc); ctx.strokeRect(-ws[i] / 2 - 18, -size * 0.62, ws[i] + 36, size * 1.24); ctx.shadowBlur = 0; }
      ctx.restore();
      if (arr[i] > 0) { ctx.strokeStyle = `rgba(232,199,90,${0.6 * arr[i]})`; ctx.lineWidth = 2; ctx.setLineDash([6, 7]); ctx.beginPath(); ctx.moveTo(tx, ty - size * 0.3); ctx.lineTo(tx + (mx - tx) * 0.3, my + nh / 2); ctx.stroke(); ctx.setLineDash([]); }
    });
    if (wb > 0 && pb < 1) groups.forEach(({ ix }) => {                                  // 낱말 하나에 상자 하나 (조각으로 자르기 전)
      if (ix.some((i) => seg(age, tf + i * 0.38, tf + i * 0.38 + 0.1) > 0)) return;
      const xa = xs[ix[0]] - ws[ix[0]] / 2 - 18, xb = xs[ix[ix.length - 1]] + ws[ix[ix.length - 1]] / 2 + 18;
      ctx.globalAlpha = ga * wb * (1 - pb); chalk(ctx, 'rgba(239,232,216,0.85)', 3); ctx.strokeRect(xa, it.ty - size * 0.62, xb - xa, size * 1.24); ctx.shadowBlur = 0; ctx.globalAlpha = ga;
    });
    const cf = seg(age, tc2, tc2 + 0.25) * (1 - seg(age, tc2 + 0.6, tc2 + 1.1));      // 낱말 조각을 자르는 붉은 선
    if (cf > 0) { const i = parts.findIndex((p, j) => j > 0 && parts[j - 1][1] === p[1]); if (i > 0) { const xc = (xs[i - 1] + ws[i - 1] / 2 + xs[i] - ws[i] / 2) / 2;
      ctx.globalAlpha = ga * cf; ctx.strokeStyle = RED; ctx.lineWidth = 5; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(208,101,91,0.7)';
      ctx.beginPath(); ctx.moveTo(xc, it.ty - size * 0.9); ctx.lineTo(xc, it.ty + size * 0.9); ctx.stroke(); ctx.shadowBlur = 0; ctx.globalAlpha = ga; } }
    ctx.restore();
  };
  X.SELF.nxg2_tokens = 0.01;

  // ---------------------------------------------------------------- 같은 글 비가 작은 신경망 · 큰 신경망에 내림
  // it(절대): nets [[cx,cy,w,h,[층…],붙잡는 비율]…] · top 비가 시작하는 y · at 비 시작(cue) · gap 글자 간격(초) · n · v 떨어지는 속도
  D.nxg2_sieve = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = at(info, it.at, 0.5), gap = it.gap || 0.07, n = it.n || 70, v = it.v || 620, top = it.top || 150;
    const gl = it.glyphs || '가나다라마바사아자차카타파하글말책쪽줄';
    ctx.save(); const ga = ctx.globalAlpha;
    (it.nets || []).forEach(([cx, cy, w, h, L, p], ni) => {
      const nodes = netNodes(w, h, L, 40 + ni).map((c) => c.map(([a, b]) => [a + cx, b + cy])), flat = [].concat(...nodes);
      const a0 = E.outCubic(seg(age, 0.1 * ni, 0.1 * ni + 0.8));
      let caught = 0; const r = M.rng(77);                                              // 두 신경망에 똑같은 비 (같은 씨앗)
      const drops = [];
      for (let i = 0; i < n; i++) {
        const st = ta + i * gap, x = cx + (r() - 0.5) * Math.min(w, it.rw || 300), stopY = cy + (r() - 0.5) * h * 0.7, keep = r() < p, ch = gl[Math.floor(r() * gl.length)], node = flat[Math.floor(r() * flat.length)];
        const y = top + (age - st) * v; if (age < st) continue;
        if (keep && y >= stopY) { caught++; const f = seg(age, st + (stopY - top) / v, st + (stopY - top) / v + 0.35);
          drops.push([M.lerp(x, node[0], f), M.lerp(stopY, node[1], f), f]); continue; }
        if (y > cy + h / 2 + 140) continue;
        const fa = 1 - seg(y, cy + h / 2 - 20, cy + h / 2 + 140);
        X.text(ctx, ch, x, y, { font: 'serif', size: 30, color: LIGHT, weight: 700, alpha: 0.8 * fa * a0 });
      }
      drawNet(ctx, nodes, { a: a0, col: '239,232,216', ea: 0.24 + Math.min(0.3, caught * 0.01), t, flow: true, nr: 4.5, fc: '#ffe2a0' });
      drops.forEach(([x, y, f]) => { glowDot(ctx, x, y, 22, '255,214,140', 0.55 * f); ctx.fillStyle = `rgba(255,226,150,${f})`; ctx.beginPath(); ctx.arc(x, y, 5, 0, TAU); ctx.fill(); });
      glowDot(ctx, cx, cy, Math.max(w, h) * 0.6, '255,214,140', Math.min(0.32, caught * 0.008));
    });
    ctx.restore();
  };
  X.SELF.nxg2_sieve = 0.01;

  // ---------------------------------------------------------------- 잰 직선을 안개 속으로 이어 그려 과녁을 미리 찍음
  // it(절대): box · D A B ylo yhi · known 잰 끝(10의 몇 제곱) · fogX 안개 시작(10의 몇 제곱) · ext 이어 그리기(cue) · tgt 과녁(cue) · cost 가로 읽기(cue) · gain 세로 읽기(cue)
  D.nxg2_predict = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, [x0, y0, x1, y1] = it.box, C = cmap({ ...it, f: 'pow' }, 1), Dd = it.D || 7, kn = it.known || 4;
    const te = at(info, it.ext, 99), tt2 = at(info, it.tgt, 99), tcst = at(info, it.cost, 99), tgn = at(info, it.gain, 99);
    ctx.save(); const ga = ctx.globalAlpha, ax = seg(age, 0, 0.4);
    ctx.globalAlpha = ga * ax; chalk(ctx, 'rgba(214,226,236,0.85)', 3);
    ctx.beginPath(); ctx.moveTo(x0, y0 - 30); ctx.lineTo(x0, y1); ctx.lineTo(x1 + 30, y1); ctx.stroke(); ctx.shadowBlur = 0;
    for (let e = 0; e <= Dd; e++) { const x = C.X(Math.pow(10, e)); ctx.strokeStyle = 'rgba(214,226,236,0.7)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x, y1 + 12); ctx.stroke(); }
    if (it.yl) X.text(ctx, it.yl, x0 + 22, y0 - 6, { font: 'hand', size: 44, color: GRAY, align: 'left' });
    if (it.xl) X.text(ctx, it.xl, x1 + 20, y1 + 62, { font: 'hand', size: 44, color: GRAY, align: 'right' });
    ctx.globalAlpha = ga;
    const fx = C.X(Math.pow(10, it.fogX == null ? kn + 0.3 : it.fogX));                 // 안개: 아직 아무도 가 보지 않은 쪽
    const fg = ctx.createLinearGradient(fx - 40, 0, fx + 200, 0); fg.addColorStop(0, 'rgba(10,22,36,0)'); fg.addColorStop(1, `rgba(10,22,36,${0.78 - 0.3 * seg(age, tt2, tt2 + 1)})`);
    ctx.fillStyle = fg; ctx.fillRect(fx - 40, y0 - 40, x1 - fx + 120, y1 - y0 + 40);
    const clear = 1 - 0.75 * seg(age, tt2, tt2 + 1);                                   // 안개 빗금 + 물음표 (과녁이 찍히면 걷힘)
    ctx.save(); ctx.beginPath(); ctx.rect(fx, y0 - 40, x1 - fx + 80, y1 - y0 + 40); ctx.clip();
    ctx.strokeStyle = `rgba(214,226,236,${0.12 * clear})`; ctx.lineWidth = 2;
    for (let x = fx - 600; x < x1 + 100; x += 28) { ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x + 480, y0 - 40); ctx.stroke(); }
    ctx.restore();
    const qa = 1 - seg(age, te, te + 0.8);
    if (qa > 0) X.text(ctx, '?', C.X(Math.pow(10, (kn + Dd) / 2 + 0.6)), C.Y(C.f(Math.pow(10, (kn + Dd) / 2 + 0.6))) - 70, { font: 'serif', size: 130, color: GOLD, alpha: 0.55 * qa * ax });
    const pd = E.inOutSine(seg(age, 0.1, 1.2));
    chalk(ctx, GOLD, 7, 14); ctx.shadowColor = 'rgba(255,214,140,0.6)'; ctx.beginPath();
    for (let i = 0; i <= 60; i++) { const s = (i / 60) * kn * pd, x = Math.pow(10, s); i ? ctx.lineTo(C.X(x), C.Y(C.f(x))) : ctx.moveTo(C.X(x), C.Y(C.f(x))); } ctx.stroke(); ctx.shadowBlur = 0;
    const ee = E.inOutSine(seg(age, te, te + 1.3));
    if (ee > 0) {
      const s1 = M.lerp(kn, Dd, ee), xa = C.X(Math.pow(10, kn)), ya = C.Y(C.f(Math.pow(10, kn))), xb = C.X(Math.pow(10, s1)), yb = C.Y(C.f(Math.pow(10, s1)));
      ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.setLineDash([18, 14]); ctx.beginPath(); ctx.moveTo(xa, ya); ctx.lineTo(xb, yb); ctx.stroke(); ctx.setLineDash([]);
      if (ee < 1) glowDot(ctx, xb, yb, 40, '255,236,190', 0.9);
    }
    const tg = E.outCubic(seg(age, tt2, tt2 + 0.6));
    if (tg > 0) {
      const xt = C.X(Math.pow(10, Dd)), yt = C.Y(C.f(Math.pow(10, Dd))), pu = 1 + 0.06 * Math.sin(t * 4);
      ctx.globalAlpha = ga * tg; ctx.strokeStyle = GOLD; ctx.lineWidth = 4; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(255,214,140,0.8)';
      [52, 34].forEach((rr) => { ctx.beginPath(); ctx.arc(xt, yt, rr * pu * M.lerp(1.8, 1, tg), 0, TAU); ctx.stroke(); });
      ctx.beginPath(); [[-70, 0, -40, 0], [70, 0, 40, 0], [0, -70, 0, -40], [0, 70, 0, 40]].forEach(([a, b, c, d]) => { ctx.moveTo(xt + a, yt + b); ctx.lineTo(xt + c, yt + d); }); ctx.stroke(); ctx.shadowBlur = 0;
      const cs = seg(age, tcst, tcst + 0.6), gn = seg(age, tgn, tgn + 0.6);
      ctx.setLineDash([8, 9]); ctx.lineWidth = 2.5;
      if (cs > 0) { ctx.strokeStyle = `rgba(232,199,90,${0.8 * cs})`; ctx.beginPath(); ctx.moveTo(xt, yt + 40); ctx.lineTo(xt, M.lerp(yt + 40, y1, cs)); ctx.stroke();
        ctx.setLineDash([]); coinRow(ctx, xt, y1 + 4, cs); ctx.setLineDash([8, 9]); }
      if (gn > 0) { ctx.strokeStyle = `rgba(232,199,90,${0.8 * gn})`; ctx.beginPath(); ctx.moveTo(xt - 40, yt); ctx.lineTo(M.lerp(xt - 40, x0, gn), yt); ctx.stroke();
        ctx.setLineDash([]); ctx.fillStyle = `rgba(232,199,90,${gn})`; ctx.beginPath(); ctx.moveTo(x0, yt); ctx.lineTo(x0 + 22, yt - 13); ctx.lineTo(x0 + 22, yt + 13); ctx.closePath(); ctx.fill(); }
      ctx.setLineDash([]); ctx.globalAlpha = ga;
    }
    ctx.restore();
  };
  function coinRow(ctx, x, y, a) { for (let i = 0; i < 3; i++) coin(ctx, x, y - 10 - i * 12, 34, 10, a); }
  X.SELF.nxg2_predict = 0.01;

  // it(절대): predict 와 같은 box·D·A·B·ylo·yhi · dots 작은 모델 점(cue) · ks [10의 몇 제곱…] · br ×1,000 괄호(cue) · land GPT-4 가 내려앉음(cue)
  D.nxg2_gpt4 = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, [x0, y0, x1, y1] = it.box, C = cmap({ ...it, f: 'pow' }, 1), Dd = it.D || 7, kn = it.known || 4;
    const td = at(info, it.dots, 99), tb = at(info, it.br, 99), tl = at(info, it.land, 99);
    ctx.save(); const ga = ctx.globalAlpha;
    (it.ks || [1.5, 2.3, 3.0, 3.6, 4.0]).forEach((e, i) => {
      const f = E.outCubic(seg(age, td + i * 0.18, td + i * 0.18 + 0.35)); if (f <= 0) return;
      const x = Math.pow(10, e), px = C.X(x), py = C.Y(C.f(x)), rr = 7 + 4 * i;
      glowDot(ctx, px, py, rr * 3, '239,232,216', 0.4 * f); ctx.fillStyle = `rgba(239,232,216,${f})`; ctx.beginPath(); ctx.arc(px, py, rr * f, 0, TAU); ctx.fill();
    });
    const bf = E.outCubic(seg(age, tb, tb + 0.7));
    if (bf > 0) {
      const xa = C.X(Math.pow(10, kn)), xb = C.X(Math.pow(10, kn + (Dd - kn) * bf)), yy = y1 + 46;
      ctx.strokeStyle = GOLD; ctx.lineWidth = 3.5; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(255,214,140,0.7)';
      ctx.beginPath(); ctx.moveTo(xa, yy - 16); ctx.lineTo(xa, yy); ctx.lineTo(xb, yy); ctx.lineTo(xb, yy - 16); ctx.stroke(); ctx.shadowBlur = 0;
    }
    const lf = seg(age, tl - 0.9, tl);
    if (lf > 0) {
      const xt = C.X(Math.pow(10, Dd)), yt = C.Y(C.f(Math.pow(10, Dd))), e = E.inCubic(lf), y = M.lerp(y0 - 260, yt, e), R = 44;
      glowDot(ctx, xt, y, R * 3, '255,226,160', 0.55); ctx.fillStyle = 'rgba(255,236,190,0.95)'; ctx.beginPath(); ctx.arc(xt, y, R * M.lerp(0.6, 1, e), 0, TAU); ctx.fill();
      const fl = Math.exp(-(age - tl) * 3) * (age >= tl ? 1 : 0);
      if (fl > 0.02) { glowDot(ctx, xt, yt, 260, '255,244,214', 0.8 * fl); ctx.strokeStyle = `rgba(255,236,190,${fl})`; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(xt, yt, 60 + (1 - fl) * 160, 0, TAU); ctx.stroke(); }
    }
    ctx.restore();
  };
  X.SELF.nxg2_gpt4 = 0.01;
  // ---------------------------------------------------------------- 청사진 그릇: 금빛이 차오르다 붉은 상한선 아래에서 멈춤 (이익 상한)
  // it: (x,y) 그릇 바닥 가운데 · w h · cap 상한 높이(0~1) · fill 차오름(cue|초) · fdur · pour 새로 쏟아져 들어옴(cue|초) · draw 그리기 시간
  D.nxg2_vessel = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 360, h = it.h || 300, r = Math.min(70, w * 0.2), cap = it.cap || 0.78;
    const dr = E.inOutSine(seg(age, 0, it.draw || 0.8)), tf = at(info, it.fill, 0.6), tp = at(info, it.pour, 99);
    const lv = E.outCubic(seg(age, tf, tf + (it.fdur || 1.2))) * (cap - 0.05), po = seg(age, tp, tp + 0.5);
    const pts = [[-w / 2, -h], [-w / 2, -r]];
    for (let i = 0; i <= 16; i++) { const a = Math.PI - (i / 16) * Math.PI * 0.5; pts.push([-w / 2 + r + Math.cos(a) * r, -r - Math.sin(a) * r * -1]); }
    pts.push([w / 2 - r, 0]);
    for (let i = 0; i <= 16; i++) { const a = Math.PI * 0.5 - (i / 16) * Math.PI * 0.5; pts.push([w / 2 - r + Math.cos(a) * r, -r + Math.sin(a) * r]); }
    pts.push([w / 2, -h]);
    const body = () => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); };
    ctx.save(); const ga = ctx.globalAlpha;
    if (lv > 0) {
      const top = -h * lv;
      ctx.save(); body(); ctx.closePath(); ctx.clip();
      const g = ctx.createLinearGradient(0, 0, 0, top); g.addColorStop(0, `rgba(232,199,90,${0.5 + 0.2 * po})`); g.addColorStop(1, `rgba(255,226,150,${0.32 + 0.25 * po})`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-w, 10);
      for (let x = -w / 2; x <= w / 2; x += 12) ctx.lineTo(x, top + Math.sin(x * 0.03 + t * 3) * (3 + 6 * po));
      ctx.lineTo(w, 10); ctx.closePath(); ctx.fill();
      if (po > 0) { const rr = M.rng(3); for (let i = 0; i < 24; i++) { const q = (t * 0.6 + rr()) % 1, x = (rr() - 0.5) * (w - 40), y = -q * h * lv;
        ctx.fillStyle = `rgba(255,240,200,${0.7 * po * Math.sin(q * Math.PI)})`; ctx.beginPath(); ctx.arc(x, y, 2 + rr() * 3, 0, TAU); ctx.fill(); } }
      ctx.restore();
    }
    const lens = pts.slice(1).map((q, i) => Math.hypot(q[0] - pts[i][0], q[1] - pts[i][1])), L = lens.reduce((a, b) => a + b, 0);
    let left = L * dr; chalk(ctx, 'rgba(214,226,236,0.95)', 5, 12); ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length && left > 0; i++) { const u = Math.min(1, left / lens[i - 1]); ctx.lineTo(M.lerp(pts[i - 1][0], pts[i][0], u), M.lerp(pts[i - 1][1], pts[i][1], u)); left -= lens[i - 1]; }
    ctx.stroke(); ctx.shadowBlur = 0;
    const cl = E.inOutSine(seg(age, tf - 0.3, tf + 0.4));
    if (cl > 0) { const y = -h * cap; ctx.strokeStyle = RED; ctx.lineWidth = 6; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(208,101,91,0.8)';
      ctx.beginPath(); ctx.moveTo(-w / 2 - 40, y); ctx.lineTo(M.lerp(-w / 2 - 40, w / 2 + 40, cl), y); ctx.stroke(); ctx.shadowBlur = 0; }
    ctx.restore();
  };
  X.SELF.nxg2_vessel = 0.01;
  // ---------------------------------------------------------------- 분필 사람 여럿 (머리 + 어깨), 하나씩 그려지고 몇몇은 색으로 강조
  // it(절대): pts [[x,y]…] 머리 가운데 · sz 크기 · ts [cue|초…] 사람마다 그려지는 때(없으면 at + i*step) · at · step · hl {번호: 'gold'|'red'} · hlT {번호: cue}
  D.nxg2_people = (ctx, it, k, age, info) => {
    const S = it.sz || 140, pts = it.pts || [], hl = it.hl || {}, hlT = it.hlT || {};
    ctx.save(); const ga = ctx.globalAlpha;
    pts.forEach(([x, y], i) => {
      const t0 = it.ts && it.ts[i] != null ? at(info, it.ts[i], 0) : at(info, it.at, 0) + i * (it.step || 0.1), d = E.inOutSine(seg(age, t0, t0 + 0.5)); if (d <= 0) return;
      const th = hlT[i] != null ? seg(age, at(info, hlT[i], 0), at(info, hlT[i], 0) + 0.4) : (hl[i] ? 1 : 0);
      const col = th > 0 && hl[i] === 'gold' ? `rgba(232,199,90,${0.6 + 0.4 * th})` : th > 0 && hl[i] === 'red' ? `rgba(208,101,91,${0.6 + 0.4 * th})` : 'rgba(239,232,216,0.85)';
      if (th > 0) glowDot(ctx, x, y + S * 0.15, S * 0.9, hl[i] === 'red' ? '208,101,91' : '255,214,140', 0.22 * th);
      ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(240,226,196,0.35)';
      const hr = S * 0.2;
      ctx.beginPath(); ctx.arc(x, y, hr, -Math.PI / 2, -Math.PI / 2 + TAU * Math.min(1, d * 1.6)); ctx.stroke();
      const sd = seg(d, 0.45, 1); if (sd > 0) {
        ctx.beginPath(); ctx.moveTo(x - S * 0.42, y + S * 0.62);
        const n = 24; for (let q = 1; q <= Math.ceil(n * sd); q++) { const u = q / n, a = Math.PI + u * Math.PI;
          ctx.lineTo(x + Math.cos(a) * S * 0.42, y + S * 0.62 + Math.sin(a) * S * 0.36); }
        ctx.stroke();
      }
      ctx.shadowBlur = 0;
    });
    ctx.restore();
  };
  X.SELF.nxg2_people = 0.01;
})();
