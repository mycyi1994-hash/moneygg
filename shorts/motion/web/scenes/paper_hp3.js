// 집값 편(housing) 전용 조각: hp_stack(집값 막대) · hp_book(통장) · hp_memo(부엌 메모) · hp_kitchen(밤 부엌). 설계 = docs/편/housing/06_샷표.md 3절.
// 부르는 쪽은 shorts/motion/eps/_hp_parts3.py 의 함수를 쓸 것 (cue 낱말·셈·자리·이어지는 상태가 거기에 있음).
// 약속: 1억 = 막대 한 층(32px) = 집 한 층 = 돈다발 한 단 → 칸 높이가 언제나 억에 비례함.
//       파라미터의 '때' 자리는 모두 cue 이름 · 초(그 그림이 시작한 때부터) · [cue 또는 초, 더 늦춤] 셋 다 됨 (info.at 이 바꿔 줌).
//       이어지는 비트(hold·resume)에서는 같은 slot 을 주고, 새 조각의 처음 상태 = 앞 조각의 끝 상태 → 튀지 않음. 가만히 있을 때의 움직임은 info.t(전체 시각)로 → 이어받아도 끊기지 않음.
'use strict';
(() => {
  const X = M.PAPER, D = X.D, E = M.ease, seg = M.seg, lerp = M.lerp, clamp = M.clamp, TAU = Math.PI * 2;
  const RAW = (name, fn) => { D[name] = fn; X.RAWC.add(name); X.SELF[name] = 0.01; };
  const PAPER = '#f4ecd8', INK = '#1d1712', YEL = '#ffe066', GOLD = '#ffc93c', RED = '#d8453a';
  const PEN = '"NanumPen", "Gaegu", "Pretendard", cursive', PRN = '"Coding", "Pretendard", monospace';
  const at = (info, v) => (Array.isArray(v) ? info.at(v[0]) + v[1] : info.at(v));      // 때 → 조각 나이(초)

  // ------------------------------------------------------------------ 결·그늘 (한 번 그려 두고 다시 씀)
  function tile(n, seed, lo, hi) {                                    // 잿빛 알갱이 무늬
    return M.cached(`hp3-n${n}-${seed}-${lo}-${hi}`, n, n, (g) => {
      const im = g.createImageData(n, n), r = M.rng(seed);
      for (let i = 0; i < n * n; i++) { const v = lo + (hi - lo) * r(); im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
      g.putImageData(im, 0, 0);
    });
  }
  function grain(g, x, y, w, h, a = 0.2, big = 0.12) {                // 잔 알갱이 + 큰 얼룩 (겹쳐 칠함)
    g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.globalCompositeOperation = 'overlay'; g.imageSmoothingEnabled = true;
    [[tile(128, 5, 40, 216), 1.3, a], [tile(64, 9, 50, 206), 26, big]].forEach(([t, s, al]) => {
      g.globalAlpha = al; const n = t.width * s; for (let yy = y; yy < y + h; yy += n) for (let xx = x; xx < x + w; xx += n) g.drawImage(t, xx, yy, n, n); });
    g.restore();
  }
  const quiet = (f) => { const q = [M.RECA, M.GLYC, M.REC]; M.RECA = M.GLYC = M.REC = null; try { f(); } finally { [M.RECA, M.GLYC, M.REC] = q; } };   // 미리 구워 둘 때 겹침 기록이 새지 않게
  const SH = () => M.cached('hp3-shadow', 192, 192, (g) => { g.filter = 'blur(20px)'; g.fillStyle = '#000'; g.fillRect(64, 64, 64, 64); g.filter = 'none'; });
  function soft(ctx, x, y, w, h, blur, a) {                           // 부드러운 네모 그림자 (9조각 늘이기 — shadowBlur 보다 훨씬 가벼움)
    const k = Math.min(blur / 24, w / 66, h / 66), im = SH(), A = 96 * k, X0 = x - 64 * k, Y0 = y - 64 * k, X2 = x + w - 32 * k, Y2 = y + h - 32 * k;
    ctx.save(); ctx.globalAlpha *= a;
    const xs = [[0, 96, X0, A], [95, 2, X0 + A, X2 - X0 - A], [96, 96, X2, A]], ys = [[0, 96, Y0, A], [95, 2, Y0 + A, Y2 - Y0 - A], [96, 96, Y2, A]];
    xs.forEach(([sx, sw, dx, dw]) => ys.forEach(([sy, sh, dy, dh]) => { if (dw > 0 && dh > 0) ctx.drawImage(im, sx, sy, sw, sh, dx, dy, dw, dh); }));
    ctx.restore();
  }
  const poly = (ctx, p) => { ctx.beginPath(); p.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); };
  const lg = (g, x0, y0, x1, y1, st) => { const q = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([o, c]) => q.addColorStop(o, c)); return q; };
  const rg = (g, x, y, r0, r1, st) => { const q = g.createRadialGradient(x, y, r0, x, y, r1); st.forEach(([o, c]) => q.addColorStop(o, c)); return q; };
  const sans = (ctx, s, x, y, size, o = {}) => X.text(ctx, s, x, y, { font: 'sans', size, weight: 800, color: '#fff', paper: true, ...o });
  function width(ctx, s, size, css, weight) { ctx.save(); ctx.font = `${weight || 800} ${size}px ${css || '"Pretendard", sans-serif'}`; ctx.letterSpacing = '0px'; const w = ctx.measureText(s).width; ctx.restore(); return w; }

  function paperFill(ctx, x, y, w, h, seed = 3, base = PAPER) {       // 종이 한 장 (결 + 가장자리 그늘)
    const im = M.cached(`hp3-paper-${Math.round(w)}x${Math.round(h)}-${seed}-${base}`, Math.ceil(w * 1.3), Math.ceil(h * 1.3), (g) => {
      const W = w * 1.3, H = h * 1.3, r = M.rng(seed); g.fillStyle = base; g.fillRect(0, 0, W, H);
      for (let i = 0; i < 12; i++) { const px = r() * W, py = r() * H, R = 60 + r() * 240; g.fillStyle = rg(g, px, py, 0, R, [[0, r() < 0.5 ? 'rgba(255,255,255,0.10)' : 'rgba(110,86,50,0.06)'], [1, 'rgba(0,0,0,0)']]); g.fillRect(0, 0, W, H); }
      grain(g, 0, 0, W, H, 0.16, 0.1);
      g.fillStyle = lg(g, 0, 0, 0, H, [[0, 'rgba(255,255,255,0.16)'], [0.3, 'rgba(255,255,255,0)'], [1, 'rgba(80,58,30,0.14)']]); g.fillRect(0, 0, W, H);
    });
    ctx.drawImage(im, x, y, w, h);
  }
  function tape(ctx, x, y, w, h, rot, a = 0.85) {                     // 종이 테이프 (반투명, 끝이 톱니)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha *= a;
    const im = M.cached(`hp3-tape-${w}x${h}`, w * 2, h * 2, (g) => {
      g.scale(2, 2); g.beginPath(); g.moveTo(0, 0); for (let i = 0; i <= 6; i++) g.lineTo(i % 2 ? 4 : 0, h * i / 6); g.lineTo(0, h); g.lineTo(w, h); for (let i = 6; i >= 0; i--) g.lineTo(w - (i % 2 ? 4 : 0), h * i / 6); g.closePath();
      g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#e9dcb6'], [0.5, '#dccb9c'], [1, '#c9b684']]); g.fill(); g.save(); g.clip(); grain(g, 0, 0, w, h, 0.25, 0.2); g.restore(); });
    ctx.drawImage(im, -w / 2, -h / 2, w, h); ctx.restore();
  }
  function sign(ctx, s, cx, cy, size, o = {}) {                       // 테이프로 붙인 종이 이름표 (글은 종이와 함께 움직임)
    const w = o.w || width(ctx, s, size) + size * 0.95, h = o.h || size * 1.5;
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(o.rot || 0); const k = o.k == null ? 1 : o.k; if (k < 1) { const q = 1 + 0.5 * (1 - E.outCubic(k)); ctx.scale(q, q); ctx.globalAlpha *= seg(k, 0, 0.4); }
    soft(ctx, -w / 2 + 3, -h / 2 + 6, w, h, 12, 0.55); paperFill(ctx, -w / 2, -h / 2, w, h, 21);
    tape(ctx, -w / 2 + 6, -h / 2 + 8, 78, 26, -0.55); tape(ctx, w / 2 - 6, -h / 2 + 8, 78, 26, 0.5);
    sans(ctx, s, 0, size * 0.35, size, { color: INK, weight: 900 }); ctx.restore();
  }

  // ------------------------------------------------------------------ hp_stack : 세운 막대 = 집값
  const U = 32, DX = 48, DY = -30, BASE = 778, BW = 520, SS = 1.8;     // 한 층(1억) 높이 · 옆면 너비 · 윗면 높이 · 창턱 · 막대 너비
  const KIND = { loan: 1, home: 1, gold: 1 };                          // 속이 찬 칸
  function bundle(g, x, y, w, h, r) {                                 // 돈다발 하나를 앞에서 본 모습
    const d = (r() - 0.5) * 10; g.save(); g.translate(x + w / 2, y + h / 2); g.rotate((r() - 0.5) * 0.012); g.translate(-w / 2, -h / 2);
    g.fillStyle = 'rgba(0,0,0,0.55)'; g.beginPath(); g.roundRect(1.5, 3, w, h, 6); g.fill();
    g.fillStyle = '#efe2b8'; g.beginPath(); g.roundRect(0, 0, w, h, 6); g.fill();                                 // 위쪽에 보이는 종이 옆결
    for (let q = 2; q < 12; q += 2.1) { g.fillStyle = 'rgba(120,88,30,0.42)'; g.fillRect(3, q, w - 6, 0.8); }
    g.save(); g.beginPath(); g.roundRect(0, 12, w, h - 12, [2, 2, 6, 6]); g.clip(); g.fillStyle = lg(g, 0, 12, w * 0.3, h, [[0, `rgb(${255},${222 + d},${104 + d})`], [1, `rgb(${240 + d * 0.5},${184 + d},${52 + d})`]]); g.fillRect(0, 12, w, h);
    g.lineWidth = 1.1; for (let k = 0; k < 9; k++) { g.strokeStyle = k % 2 ? 'rgba(150,92,10,0.34)' : 'rgba(255,248,206,0.55)'; g.beginPath(); for (let q = 0; q <= w; q += 4) { const v = 12 + (h - 12) * (k + 0.5) / 9 + 5 * Math.sin(q / 13 + k * 1.3) + 2.4 * Math.sin(q / 5.5 - k); q ? g.lineTo(q, v) : g.moveTo(q, v); } g.stroke(); }
    const ros = (cx, cy, R) => { g.fillStyle = 'rgba(255,240,176,0.75)'; g.beginPath(); g.arc(cx, cy, R, 0, TAU); g.fill(); g.strokeStyle = 'rgba(146,84,8,0.72)'; g.lineWidth = 1.2; for (let m = 0; m < 3; m++) { g.beginPath(); for (let a = 0; a <= 72; a++) { const th = a / 72 * TAU, rr = R * (0.94 - m * 0.25) * (1 + 0.09 * Math.sin(th * 10 + m * 1.4)); a ? g.lineTo(cx + Math.cos(th) * rr, cy + Math.sin(th) * rr) : g.moveTo(cx + rr, cy); } g.stroke(); } };
    ros(w * 0.80, 12 + (h - 12) / 2, h * 0.27); ros(w * 0.20, 12 + (h - 12) / 2, h * 0.17);
    g.strokeStyle = 'rgba(146,84,8,0.62)'; g.lineWidth = 1.6; g.strokeRect(6, 18, w - 12, h - 25); g.restore();
    const bx = w * 0.40, bz = w * 0.20; g.fillStyle = 'rgba(70,40,4,0.32)'; g.fillRect(bx - 3, 1, bz + 7, h - 1);         // 흰 띠지
    g.fillStyle = lg(g, bx, 0, bx + bz, 0, [[0, '#d9d5c9'], [0.14, '#ffffff'], [0.8, '#f6f3ea'], [1, '#cfcabb']]); g.fillRect(bx, 0, bz, h); g.fillStyle = 'rgba(90,80,60,0.28)'; g.fillRect(bx, 12, bz, 1.2);
    g.strokeStyle = 'rgba(204,66,54,0.85)'; g.lineWidth = 2; g.beginPath(); g.arc(bx + bz / 2, 12 + (h - 12) / 2, 8, 0, TAU); g.stroke();
    g.fillStyle = lg(g, 0, h - 14, 0, h, [[0, 'rgba(60,34,4,0)'], [1, 'rgba(60,34,4,0.30)']]); g.fillRect(0, h - 14, w, 14); g.restore();
  }
  function texture(kind, w) {                                         // 앞면 (위에서부터 한 층 = U)
    const N = 17, H = N * U;
    return M.cached(`hp3-tx-${kind}-${w}`, Math.ceil(w * SS), Math.ceil(H * SS), (g) => {
      g.scale(SS, SS); const r = M.rng(kind === 'loan' ? 101 : kind === 'home' ? 211 : 307);
      if (kind === 'loan') {                                          // 무거운 푸른 회색 판이 층층이
        for (let i = 0; i < N; i++) {
          const y = i * U, d = (r() - 0.5) * 12; g.fillStyle = `rgb(${84 + d},${101 + d},${125 + d})`; g.fillRect(0, y, w, U);
          g.fillStyle = lg(g, 0, y, 0, y + U, [[0, 'rgba(255,255,255,0.16)'], [0.14, 'rgba(255,255,255,0.03)'], [0.82, 'rgba(0,0,0,0.05)'], [1, 'rgba(0,0,0,0.34)']]); g.fillRect(0, y, w, U);
          for (let j = 0; j < 5; j++) { g.strokeStyle = `rgba(${r() < 0.5 ? '255,255,255' : '10,16,26'},${0.05 + r() * 0.06})`; g.lineWidth = 0.8 + r(); const x = r() * w; g.beginPath(); g.moveTo(x, y + r() * U); g.lineTo(x + 30 + r() * 130, y + r() * U); g.stroke(); }
        }
        grain(g, 0, 0, w, H, 0.13, 0.3);
      } else if (kind === 'gold') {                                   // 돈다발: 세 억 높이 × 세 묶음 = 다발 하나가 1억 (노란 무늬 바탕 · 흰 띠지 하나 · 사이 굵은 틈). 진짜 지폐 도안·인물·숫자 없음
        g.fillStyle = '#1d150a'; g.fillRect(0, 0, w, H); const n = 3, bw = w / n, bh = U * 3;
        for (let i = 0; i < Math.ceil(N / 3); i++) for (let j = 0; j < n; j++) bundle(g, j * bw + 5, i * bh + 5, bw - 10, bh - 10, r);
      } else {                                                        // 아파트 한 동: 한 층 = 1억
        g.fillStyle = '#59606c'; g.fillRect(0, 0, w, H);
        g.fillStyle = lg(g, 0, 0, w, 0, [[0, 'rgba(255,255,255,0.10)'], [0.6, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.25)']]); g.fillRect(0, 0, w, H);
        const n = 4, bw = (w - 28) / n;
        for (let i = 0; i < N; i++) for (let j = 0; j < n; j++) {
          const x = 14 + j * bw, y = i * U, big = bw * 0.5, sm = bw * 0.2;
          [[x + bw * 0.08, big], [x + bw * 0.68, sm]].forEach(([wx, ww], q) => {
            const lit = r() < (q ? 0.3 : 0.5), wy = y + 7, wh = 17; g.fillStyle = '#141b27'; g.fillRect(wx - 1.5, wy - 1.5, ww + 3, wh + 3);
            if (lit) { const c = ['#ffd08a', '#ffb35c', '#ffdca6', '#ffc478'][Math.floor(r() * 4)]; g.save(); g.shadowColor = 'rgba(255,186,100,0.75)'; g.shadowBlur = 9; g.fillStyle = c; g.fillRect(wx, wy, ww, wh); g.restore();
              g.fillStyle = lg(g, wx, 0, wx + ww, 0, [[0, 'rgba(120,62,16,0.35)'], [0.35, 'rgba(255,255,255,0.18)'], [1, 'rgba(120,62,16,0.25)']]); g.fillRect(wx, wy, ww, wh);
              if (r() < 0.55) { g.fillStyle = 'rgba(96,54,20,0.4)'; g.fillRect(wx, wy, ww * (0.2 + r() * 0.25), wh); } }
            else { g.fillStyle = lg(g, wx, wy, wx + ww, wy + wh, [[0, '#2f3d52'], [0.5, '#1d2736'], [1, '#253246']]); g.fillRect(wx, wy, ww, wh); }
            g.fillStyle = 'rgba(16,20,28,0.8)'; g.fillRect(wx + ww / 2 - 0.8, wy, 1.6, wh);
          });
          g.fillStyle = 'rgba(200,210,224,0.30)'; g.fillRect(x + bw * 0.05, y + 25, bw * 0.56, 1.6);           // 난간
        }
        for (let i = 0; i < N; i++) { g.fillStyle = 'rgba(214,220,230,0.18)'; g.fillRect(0, i * U, w, 2); g.fillStyle = 'rgba(0,0,0,0.30)'; g.fillRect(0, i * U + U - 2.2, w, 2.2); }
        grain(g, 0, 0, w, H, 0.2, 0.2);
      }
      if (kind !== 'home') { g.fillStyle = lg(g, 0, 0, w, 0, [[0, 'rgba(255,255,255,0.13)'], [0.03, 'rgba(255,255,255,0.05)'], [0.55, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.26)']]); g.fillRect(0, 0, w, H); }
    });
  }
  function sideTex(kind) {
    const N = 17, H = N * U, base = { loan: [47, 58, 75], gold: [138, 101, 34], home: [44, 50, 61] }[kind];
    return M.cached(`hp3-side-${kind}`, DX * 2, H, (g) => {
      const r = M.rng(77); for (let i = 0; i < N; i++) { if (kind === 'gold') { if (i % 3 === 0) { g.fillStyle = '#1a1309'; g.fillRect(0, i * U, DX * 2, U * 3); for (let m = 0; m < 2; m++) { const mx = m * DX + 3, mw = DX - 6; g.fillStyle = m ? '#a98c4c' : '#c9ab64'; g.fillRect(mx, i * U + 5, mw, U * 3 - 10); for (let q = 1; q < mw; q += 3) { g.fillStyle = `rgba(${r() < 0.5 ? '84,58,16' : '250,232,178'},0.4)`; g.fillRect(mx + q, i * U + 5, 1.2, U * 3 - 10); } } } continue; }
        const d = (r() - 0.5) * 8; g.fillStyle = `rgb(${base.map((c) => c + d).join(',')})`; g.fillRect(0, i * U, DX * 2, U); g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(0, i * U + U - 2.4, DX * 2, 2.4); g.fillStyle = 'rgba(255,255,255,0.07)'; g.fillRect(0, i * U, DX * 2, 1.6);
        if (kind === 'home') { g.fillStyle = r() < 0.4 ? '#d99a50' : '#18202c'; g.fillRect(34, i * U + 8, 28, 15); }}
      grain(g, 0, 0, DX * 2, H, 0.25, 0.2); g.fillStyle = lg(g, 0, 0, DX * 2, 0, [[0, 'rgba(0,0,0,0.05)'], [1, 'rgba(0,0,0,0.35)']]); g.fillRect(0, 0, DX * 2, H);
    });
  }
  const TOP = { loan: ['#8798b0', '#667890'], gold: ['#efe0ae', '#cdb276'], home: ['#6f7683', '#555c69'] };
  function block(ctx, kind, x0, yt, w, h, cut) {                      // 두께 있는 덩이 (x0 = 왼쪽, yt = 윗면 앞 모서리). cut = 무늬를 위에서 얼마나 잘라 시작할지
    if (h < 1) return;
    const t = texture(kind, w), s = sideTex(kind), c = cut || 0;
    ctx.save(); ctx.transform(1, DY / DX, 0, 1, x0 + w, yt); ctx.drawImage(s, 0, c, DX * 2, Math.min(h, s.height - c), 0, 0, DX, h); ctx.restore();
    const [a, b] = TOP[kind]; poly(ctx, [[x0, yt], [x0 + w, yt], [x0 + w + DX, yt + DY], [x0 + DX, yt + DY]]); ctx.fillStyle = lg(ctx, x0, yt, x0 + w, yt + DY, [[0, a], [1, b]]); ctx.fill();
    if (kind === 'home') { ctx.save(); ctx.strokeStyle = 'rgba(20,24,32,0.35)'; ctx.lineWidth = 3; poly(ctx, [[x0 + 14, yt - 4], [x0 + w - 4, yt - 4], [x0 + w + DX - 12, yt + DY + 4], [x0 + DX + 4, yt + DY + 4]]); ctx.stroke(); ctx.restore(); }
    if (kind === 'gold') { ctx.save(); ctx.strokeStyle = 'rgba(40,24,4,0.75)'; ctx.lineWidth = 6; [1 / 3, 2 / 3].forEach((u) => { ctx.beginPath(); ctx.moveTo(x0 + w * u, yt); ctx.lineTo(x0 + w * u + DX, yt + DY); ctx.stroke(); }); ctx.lineWidth = 1; ctx.strokeStyle = 'rgba(120,88,30,0.35)'; for (let q = 0.14; q < 1; q += 0.14) { ctx.beginPath(); ctx.moveTo(x0 + DX * q, yt + DY * q); ctx.lineTo(x0 + w + DX * q, yt + DY * q); ctx.stroke(); } ctx.restore(); }
    ctx.drawImage(t, 0, c * SS, w * SS, Math.min(h, 17 * U - c) * SS, x0, yt, w, h);
    ctx.fillStyle = 'rgba(255,255,255,0.32)'; ctx.fillRect(x0, yt, w, 2); ctx.fillStyle = 'rgba(255,255,255,0.10)'; ctx.fillRect(x0, yt, 2.4, h);
    ctx.fillStyle = lg(ctx, 0, yt + h - 60, 0, yt + h, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.26)']]); ctx.fillRect(x0, Math.max(yt, yt + h - 60), w, Math.min(60, h));
  }
  function wire(ctx, x0, yt, w, h, o) {                               // 빈칸: 뒤 모서리(옅게) → 앞 모서리. dash 가 천천히 흐름
    const L = [[x0, yt], [x0 + w, yt], [x0 + w, yt + h], [x0, yt + h]], B = L.map(([x, y]) => [x + DX, y + DY]);
    const ln = (p, a, lw) => { ctx.globalAlpha = o.a * a; ctx.lineWidth = lw; ctx.beginPath(); p.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); };
    ctx.save(); const ga = ctx.globalAlpha; o = { ...o, a: ga * (o.a == null ? 1 : o.a) }; ctx.strokeStyle = o.c; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    if (o.dash) { ctx.setLineDash(o.dash); ctx.lineDashOffset = -(o.t || 0) * 9; }
    ln([L[3], B[3], B[2]], 0.28, o.lw * 0.6); ln([B[3], B[0]], 0.28, o.lw * 0.6);
    ln([L[0], B[0], B[1], B[2], L[2]], 0.62, o.lw * 0.75); ln([L[1], B[1]], 0.62, o.lw * 0.75);
    if (o.glow) { ctx.setLineDash([]); const F = o.open ? [L[3], L[0], L[1], L[2]] : [...L, L[0]]; ln(F, 0.10 * o.glow, o.lw * 5); ln(F, 0.12 * o.glow, o.lw * 2.8); if (o.dash) ctx.setLineDash(o.dash); }
    ln(o.open ? [L[3], L[0], L[1], L[2]] : [...L, L[0]], 1, o.lw); ctx.restore();
  }
  const steel = (len = BW + 60, th = 24) => M.cached(`hp3-steel-${len}`, len, th, (g) => { g.fillStyle = lg(g, 0, 0, 0, th, [[0, '#eef2f6'], [0.12, '#b7c0cb'], [0.5, '#8f9aa8'], [0.86, '#6c7785'], [1, '#434c58']]); g.fillRect(0, 0, len, th);
      const r = M.rng(55); for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(${r() < 0.5 ? '255,255,255' : '20,26,34'},${r() * 0.13})`; g.fillRect(r() * len, r() * th, 30 + r() * 160, 0.8); }
      [26, len - 26, len * 0.33, len * 0.67].forEach((bx) => { g.fillStyle = rg(g, bx - 1.5, th / 2 - 1.5, 0, 7, [[0, '#f4f7fa'], [0.6, '#818c99'], [1, '#39424d']]); g.beginPath(); g.arc(bx, th / 2, 6, 0, TAU); g.fill(); }); });
  function plate(ctx, x0, y, len, ang, a, o = {}) {                   // 쇠 뚜껑: 왼쪽 경첩(x0, y)에서 ang 만큼 열림. y = 아랫면
    if (o.flip) return slab(ctx, x0, y, len, ang, a);
    const th = 24, ca = Math.cos(ang), sa = Math.sin(ang), R = (u, v) => [x0 + u * ca + v * sa, y + u * sa - v * ca];   // u = 길이, v = 두께 위로
    const f = [R(0, 0), R(len, 0), R(len, th), R(0, th)], bk = f.map(([px, py]) => [px + DX, py + DY]);
    ctx.save(); ctx.globalAlpha *= a;
    poly(ctx, [f[3], f[2], bk[2], bk[3]]); ctx.fillStyle = lg(ctx, f[3][0], f[3][1], f[2][0] + DX, f[2][1] + DY, [[0, '#dfe5ec'], [0.28, '#aeb8c4'], [0.46, '#f2f5f8'], [0.6, '#b3bdc9'], [1, '#8b96a4']]); ctx.fill();
    if (ca > 0.2) { poly(ctx, [f[1], f[2], bk[2], bk[1]]); ctx.fillStyle = '#5c6673'; ctx.fill(); }
    else { poly(ctx, [f[0], f[1], bk[1], bk[0]]); ctx.fillStyle = '#4b5562'; ctx.fill(); poly(ctx, [f[1], f[2], bk[2], bk[1]]); ctx.fillStyle = '#98a3b1'; ctx.fill(); }
    ctx.save(); ctx.translate(x0, y); ctx.rotate(ang);
    const im = steel(len, th);
    ctx.drawImage(im, 0, -th, len, th);
    const gl = ((o.t || 0) * 90) % (len + 900) - 200; if (gl < len) { ctx.save(); ctx.beginPath(); ctx.rect(0, -th, len, th); ctx.clip(); ctx.fillStyle = lg(ctx, gl, 0, gl + 160, 0, [[0, 'rgba(255,255,255,0)'], [0.5, 'rgba(255,255,255,0.45)'], [1, 'rgba(255,255,255,0)']]); ctx.fillRect(gl, -th, 160, th); ctx.restore(); }   // 쇠에 비친 불빛이 천천히 지나감
    ctx.restore(); ctx.restore();
    if (o.rec !== false && ang > -0.05) M.recLocal(ctx, x0, y - th, x0 + len, y, { k: 'x' });
  }
  function slab(ctx, x0, y, len, ang, a) {                            // 왼쪽으로 넘어가는 뚜껑 (ang 0 → -π): 보이는 면만 골라 그림
    const th = 24, ca = Math.cos(ang), sa = Math.sin(ang), R = (u, v) => [x0 + u * ca + v * sa, y + u * sa - v * ca], f = [R(0, 0), R(len, 0), R(len, th), R(0, th)], mx = (f[0][0] + f[2][0]) / 2, my = (f[0][1] + f[2][1]) / 2;
    ctx.save(); ctx.globalAlpha *= a;
    f.forEach((p, i) => { const q = f[(i + 1) % 4]; let nx = q[1] - p[1], ny = p[0] - q[0]; if (nx * ((p[0] + q[0]) / 2 - mx) + ny * ((p[1] + q[1]) / 2 - my) < 0) { nx = -nx; ny = -ny; } if (nx * DX + ny * DY <= 0) return; const L = Math.hypot(nx, ny) || 1, up = -ny / L; poly(ctx, [p, q, [q[0] + DX, q[1] + DY], [p[0] + DX, p[1] + DY]]); ctx.fillStyle = up > 0.5 ? lg(ctx, Math.min(p[0], q[0]), 0, Math.max(p[0], q[0]) + DX, 0, [[0, '#aeb8c4'], [0.5, '#f2f5f8'], [1, '#b3bdc9']]) : `rgb(${Math.round(92 + 60 * Math.max(0, up))},${Math.round(102 + 62 * Math.max(0, up))},${Math.round(116 + 64 * Math.max(0, up))})`; ctx.fill(); });
    ctx.translate(x0, y); ctx.rotate(ang); if (ca < 0) { ctx.translate(0, -th); ctx.scale(1, -1); } ctx.drawImage(steel(), 0, -th, len, th); ctx.restore();
  }
  function rail(ctx, x, yb, yt, yc, a) {                              // 뚜껑이 오르내리는 쇠 기둥 (경첩 고리 yc)
    ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = lg(ctx, x - 8, 0, x + 8, 0, [[0, '#4a535f'], [0.35, '#c2cad4'], [0.6, '#8f9aa7'], [1, '#39414c']]); ctx.beginPath(); ctx.roundRect(x - 8, yt, 16, yb - yt, 6); ctx.fill();
    ctx.fillStyle = lg(ctx, x - 18, 0, x + 18, 0, [[0, '#59636f'], [0.4, '#dbe1e8'], [1, '#454e5a']]); ctx.beginPath(); ctx.roundRect(x - 17, yc - 30, 34, 44, 6); ctx.fill(); ctx.fillStyle = '#2a323c'; ctx.beginPath(); ctx.arc(x, yc - 12, 6, 0, TAU); ctx.fill(); ctx.restore();
  }
  function puff(ctx, x0, x1, y, q, seed, p = 1) {                     // 내려앉을 때 양옆 바닥으로 깔려 퍼지는 옅은 먼지
    if (q < 0 || q > 0.8) return; const r = M.rng(seed), e = E.outCubic(q / 0.8), al = seg(q, 0, 0.05) * (1 - q / 0.8); ctx.save();
    for (let i = 0; i < 22; i++) { const s = i % 2 ? -1 : 1, bx = s < 0 ? x0 : x1, d = (10 + r() * 190) * (0.25 + 0.75 * e) * p, R = (16 + r() * 22) * (0.6 + 0.9 * e), px = bx + s * d, py = y - 5 - r() * 14 - r() * 26 * e * p;
      ctx.save(); ctx.translate(px, py); ctx.scale(1.9, 0.62); ctx.fillStyle = rg(ctx, 0, 0, 0, R, [[0, `rgba(206,212,222,${0.17 * al})`], [1, 'rgba(206,212,222,0)']]); ctx.fillRect(-R, -R, R * 2, R * 2); ctx.restore(); }
    ctx.restore();
  }
  const land = (q, amp = 9) => (q < 0 ? 0 : -amp * Math.exp(-9 * q) * Math.abs(Math.sin(15 * q)));       // 내려앉고 작게 한두 번 튐
  const shiver = (q, amp = 5) => (q < 0 || q > 0.6 ? 0 : amp * Math.exp(-10 * q) * Math.sin(62 * q));     // 쾅 뒤의 떨림

  function label(ctx, p, cx, cy, h, a, z, focus) {                    // 칸 속 글: '작은 말|큰 숫자' 또는 한 줄
    if (!p.s || a <= 0.01) return;
    const cash = p.k === 'cash', off = p.k === 'empty', [s1, s2] = p.s.split('|'), col = off ? '#e8edf4' : '#ffffff';
    ctx.save(); ctx.globalAlpha *= a; const o = { soft: cash || off ? true : 'rgba(14,20,32,0.85)' };
    if (s2 == null) sans(ctx, s1, cx, cy + z * 0.35, z, { ...o, color: cash ? GOLD : col, weight: 900 });
    else { const zs = p.z2 || clamp(Math.round(z * 0.44), 48, 68);
      if (h > 225) { const gap = z * 0.2, H = zs * 0.74 + gap + z * 0.72, y0 = cy - H / 2; sans(ctx, s1, cx, y0 + zs * 0.74, zs, { ...o, color: col }); sans(ctx, s2, cx, y0 + H, z, { ...o, color: cash ? GOLD : col, weight: 900 }); }
      else { const w1 = width(ctx, s1, zs), w2 = width(ctx, s2, z, null, 900), g = z * 0.16, x0 = cx - (w1 + g + w2) / 2; sans(ctx, s1, x0, cy + z * 0.35, zs, { ...o, color: col, align: 'left' }); sans(ctx, s2, x0 + w1 + g, cy + z * 0.35, z, { ...o, color: cash ? GOLD : col, align: 'left', weight: 900 }); } }
    ctx.restore();
  }
  const PT = (p) => (Array.isArray(p) ? { s: p[0] || '', v: p[1], k: p[2] || 'loan', z: p[3] || 72, z2: p[4] } : p);
  function note(ctx, x, y, rot, s, t, i) {                            // 노란 쪽지 한 장 — 유리창 조각의 쪽지(X.hpNote)가 있으면 그 그림 그대로
    if (X.hpNote) { X.hpNote(ctx, x, y, 98 * s, rot + Math.sin(t * 1.3 + i * 1.7) * 0.012, i, 0); return; }
    const n = 86, im = M.cached(`hp3-note-${i % 4}`, 200, 200, (g) => {
      g.scale(2, 2); const r = M.rng(61 + i % 4 * 7), c = 16 + (i % 4) * 3; g.fillStyle = lg(g, 0, 0, 0, 86, [[0, '#f2cf4a'], [0.16, YEL], [1, '#ffd94f']]); g.beginPath(); g.moveTo(0, 0); g.lineTo(86, 0); g.lineTo(86, 86 - c); g.lineTo(86 - c, 86); g.lineTo(0, 86); g.closePath(); g.fill(); g.save(); g.clip(); grain(g, 0, 0, 86, 86, 0.14, 0.1); g.restore();
      g.fillStyle = lg(g, 86 - c, 86 - c, 86, 86, [[0, '#fff0a8'], [0.5, '#d9ac2c'], [1, '#c4951f']]); g.beginPath(); g.moveTo(86, 86 - c); g.lineTo(86 - c, 86); g.lineTo(86 - c + 2, 86 - c + 2); g.closePath(); g.fill();
      g.strokeStyle = 'rgba(64,44,12,0.55)'; g.lineWidth = 2.6; g.lineCap = 'round'; for (let j = 0; j < 3; j++) { const y0 = 28 + j * 15; g.beginPath(); g.moveTo(14, y0); let px = 14; const e = j === 2 ? 40 : 58 + r() * 12; while (px < e) { px += 5 + r() * 5; g.lineTo(px, y0 + (r() - 0.5) * 5); } g.stroke(); } });
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot + Math.sin(t * 1.3 + i * 1.7) * 0.012); ctx.scale(s, s); soft(ctx, -n / 2 + 4, -n / 2 + 8, n - 4, n - 2, 9, 0.5); ctx.drawImage(im, -n / 2, -n / 2, 100, 100); ctx.restore();
  }
  function slot(b, i, tidy) {                                        // 막대 양옆 두 줄 × 여섯 칸 (가운데 글을 안 가림). tidy = 서로 안 겹치게
    if (tidy) { const r = M.rng(900 + i * 13 + b.i * 211), col = (i + b.i) % 2, row = [2, 4, 0, 5, 1, 3][Math.floor(i / 2) % 6]; return [b.x + (col ? 1 : -1) * (b.w / 2 - 34) + (r() - 0.5) * 12, BASE - 42 - row * 86 + (r() - 0.5) * 6, (r() - 0.5) * 0.18]; }
    const r = M.rng(900 + i * 13 + b.i * 211), col = (i + b.i) % 2, row = [2, 4, 0, 5, 1, 3][Math.floor(i / 2) % 6]; return [b.x + (col ? 1 : -1) * (b.w / 2 - 26) + (r() - 0.5) * 20, BASE - 44 - row * 76 + (r() - 0.5) * 16, (r() - 0.5) * 0.26];
  }

  function sill(ctx) {                                                // 창턱 (막대가 서는 자리)
    const im = M.cached('hp3-sill', 2100, 300, (g) => {
      g.fillStyle = lg(g, 0, 0, 0, 72, [[0, '#2b323d'], [0.5, '#3a4351'], [1, '#4a5565']]); g.fillRect(0, 0, 2100, 72); const r = M.rng(15);
      for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(${r() < 0.5 ? '255,255,255' : '0,0,0'},${r() * 0.06})`; g.fillRect(r() * 2100, r() * 72, 80 + r() * 400, 1); }
      g.fillStyle = rg(g, 700, 30, 0, 900, [[0, 'rgba(255,208,138,0.20)'], [1, 'rgba(255,208,138,0)']]); g.fillRect(0, 0, 2100, 72);
      g.fillStyle = '#93a0b1'; g.fillRect(0, 71, 2100, 3); g.fillStyle = lg(g, 0, 74, 0, 300, [[0, '#262d38'], [0.25, '#181e27'], [1, '#0c1016']]); g.fillRect(0, 74, 2100, 226); g.fillStyle = 'rgba(0,0,0,0.5)'; g.fillRect(0, 0, 2100, 3); grain(g, 0, 0, 2100, 300, 0.18, 0.2); });
    ctx.drawImage(im, -90, BASE - 42); if (X.hpCover) X.hpCover(ctx, -90, BASE - 42, 2010, BASE + 258);
  }

  RAW('hp_stack', (ctx, it, k, age, info) => {
    const T = (v) => at(info, v), t = info.t, bars = it.bars, ev = (k2, i) => (it[k2] || []).filter((e) => e[1] === i).map((e) => [T(e[0]), ...e.slice(2)]).sort((a, b) => a[0] - b[0]);
    // 크기: zoom = 배율 또는 [처음 배율, [때, 배율, 초]…] · floor = 창턱이 놓일 화면 y. 가로 자리(x)는 모두 화면 px → ix 로 안쪽 자리로 바꿈
    const zk = [it.zoom == null ? 1 : it.zoom].flat(), Z = zk.slice(1).reduce((z, [c, v, d]) => lerp(z, v, E.inOutCubic(seg(age, T(c), T(c) + (d || 1.1)))), zk[0]), FL = it.floor == null ? BASE : it.floor, ix = (x) => 960 + (x - 960) / Z;
    ctx.save(); ctx.translate(0, FL - BASE); if (it.sill !== false) sill(ctx); ctx.translate(960, BASE); ctx.scale(Z, Z); ctx.translate(-960, -BASE);
    // 강조: 고른 칸만 밝게
    let fk = null, fa = 0; (it.focus || []).forEach(([c, kd]) => { const e = seg(age, T(c), T(c) + 0.5); if (e <= 0) return; if (kd) { fk = kd; fa = e; } else fa *= 1 - e; });
    const dimOf = (kd) => (fk && kd !== fk ? 0.62 * fa : 0);

    const st = bars.map((b0, i) => {                                  // 막대마다 지금 상태
      const b = { i, x: b0.x, w: b0.w || BW, name: b0.name || '', nz: b0.size || 62, na: 1, dy: 0 };
      ev('move', i).forEach(([T0, x, d]) => { b.x = lerp(b.x, x, E.inOutCubic(seg(age, T0, T0 + (d || 1.1)))); }); b.sx = b.x; b.x = ix(b.x);
      let tot = b0.total; (it.low ? [it.low].flat(Array.isArray(it.low[0]) && Array.isArray(it.low[0][0]) ? 1 : 0) : []).forEach((e) => { if (e[1] === i) tot *= lerp(1, e[2], E.inOutCubic(seg(age, T(e[0]), T(e[0]) + 1.5))); });
      ev('names', i).forEach(([T0, s, z]) => { const q = seg(age, T0, T0 + 0.5); if (q <= 0) return; if (s === b.name) b.nz = lerp(b.nz, z || b.nz, E.inOutCubic(q)); else { b.na = Math.abs(1 - 2 * q); if (q > 0.5) { b.name = s; if (z) b.nz = z; } } });
      // 뚜껑
      let lid = b0.lid != null ? { v: b0.lid, open: b0.left ? 1 : 0, left: b0.left ? 1 : null, a: 1, hit: 99 } : null, was = lid ? lid.v : null;
      ev('lid', i).forEach(([T0, v]) => {
        if (v === 'left') { if (!lid || age < T0) return; lid.left = E.inOutCubic(seg(age, T0, T0 + 0.7)); lid.open = lid.left; return; }
        if (v == null) { if (!lid || age < T0) return; if (lid.left) { lid.a = 1 - seg(age, T0, T0 + 0.3); return; } lid.open = E.inOutCubic(seg(age, T0, T0 + 0.55)); lid.a = 1 - seg(age, T0 + 0.5, T0 + 0.95); return; }
        if (!lid) { lid = { v, a: seg(age, T0 - 0.95, T0 - 0.6), open: 1 - Math.pow(seg(age, T0 - 0.34, T0), 2.4), hit: age - T0 }; if (lid.hit > 0) lid.open = 0.045 * Math.exp(-8 * lid.hit) * Math.abs(Math.sin(19 * lid.hit)); was = v; return; }
        const pre = seg(age, T0 - 0.5, T0 - 0.2), f = Math.pow(seg(age, T0 - 0.2, T0), 2); if (pre <= 0) return;
        b.rat = pre < 1 ? Math.sin(age * 70) * 1.6 * pre : 0; lid.v = lerp(was, v, f); if (age >= T0) { lid.hit = age - T0; was = v; }
      });
      b.lid = lid; b.dy = lid && lid.hit < 0.6 ? shiver(lid.hit, 6) : 0;
      // 칸
      let cur = (b0.parts || []).map(PT), tr = null; const lay = (ps) => { const cap = lid && lid.open < 0.02 ? lid.v : 99, sum = ps.reduce((a, p) => a + (p.k === 'cash' || p.k === 'empty' ? 0 : p.k === 'loan' ? Math.min(p.v, cap) : p.v), 0); let y = 0; return ps.map((p) => { const v = p.k === 'cash' || p.k === 'empty' ? Math.max(0, tot - sum) : p.k === 'loan' ? Math.min(p.v, cap) : p.v, q = { ...p, y0: y, y1: y + v }; y += v; return q; }); };
      for (const [T0, ps, d] of ev('at', i)) { const q = seg(age, T0, T0 + (d || 0.6)); if (q <= 0) break; const nx = ps.map(PT); if (q >= 1) { cur = nx; b.t1 = T0 + (d || 0.6); continue; } tr = { nx, q, d: d || 0.6 }; break; }
      const A = lay(cur); b.L = [];
      if (!tr) A.forEach((p) => b.L.push({ ...p, a: 1, la: 1 }));
      else { const Bn = lay(tr.nx), used = new Set(), q = tr.q, e = E.inOutCubic(q);
        A.forEach((p) => { const j = Bn.findIndex((n, m) => !used.has(m) && n.k === p.k); if (j < 0) { b.L.push({ ...p, a: 1, la: 1 - seg(q, 0, 0.3), leave: q }); return; } used.add(j); const n = Bn[j]; const same = n.s === p.s;
          b.L.push({ ...n, y0: lerp(p.y0, n.y0, e), y1: lerp(p.y1, n.y1, e), z: same ? lerp(p.z, n.z, e) : n.z, a: 1, la: same ? 1 : seg(q, 0.45, 0.8), old: same ? null : p, oa: 1 - seg(q, 0, 0.35), pop: same ? 1 : lerp(1.18, 1, E.outCubic(seg(q, 0.45, 1))) }); });
        Bn.forEach((n, j) => { if (!used.has(j)) b.L.push({ ...n, a: 1, la: seg(q, 0.55, 1), enter: q }); }); b.L.sort((p, n) => (p.leave != null ? 0 : 1) - (n.leave != null ? 0 : 1) || p.y0 - n.y0); }
      b.tot = tot; b.top = BASE - tot * U; return b;
    });

    const Y = (v) => BASE - v * U;
    const drawBar = (b, plain) => {
      const x0 = b.x - b.w / 2, hh = b.tot * U; if (x0 > 2100 || x0 + b.w + DX < -120) return;
      ctx.save(); ctx.translate(0, b.dy || 0);
      soft(ctx, x0 + 30, b.top + 18, b.w + 34, hh - 20, 46, 0.5);        // 유리에 진 그림자
      { const lo = b.L.find((p) => p.leave == null && p.y0 < 0.1), sit = !lo || lo.k === 'cash' || lo.k === 'empty' ? 0.3 : lo.enter == null ? 0.8 : lo.k === 'gold' ? 0.15 + 0.65 * seg(lo.enter, 0.6, 1) : 0.8; soft(ctx, x0 - 14, BASE - 16, b.w + DX + 26, 30, 16, sit); }   // 창턱에 닿는 자리
      const ga = b.L.some((p) => p.k === 'loan' && !p.leave) || b.L.length === 0 ? 1 : 0;
      const full = b.L.reduce((a, p) => (p.leave == null && (p.enter == null || p.enter > (p.k === 'gold' ? 0.995 : 0.6)) ? Math.max(a, p.y1) : a), 0);
      if (full < b.tot - 0.05 || b.L.length === 0) {                      // 아직 안 채운 값: 흰 뼈대 + 1억마다 눈금
        const y1 = Y(b.tot), y0 = Y(full); ctx.save(); ctx.globalAlpha *= 0.85; ctx.fillStyle = 'rgba(9,13,20,0.42)'; ctx.fillRect(x0, y1, b.w, y0 - y1); wire(ctx, x0, y1, b.w, y0 - y1, { c: '#e6ecf4', lw: 3.4, t }); ctx.fillStyle = 'rgba(230,236,244,0.75)';
        for (let v = Math.ceil(full) + 1; v < b.tot; v++) ctx.fillRect(x0, Y(v) - 1.2, v % 5 ? 16 : 34, 2.4); ctx.restore(); }
      const nm = () => { if (b.name) sans(ctx, b.name, b.x + DX * 0.4, b.top + DY - 24, b.nz, { alpha: b.na * (1 - 0.5 * fa), soft: true }); }, behind = b.L.some((p) => p.k === 'gold' && p.enter != null); if (!plain && behind) nm();   // 위에서 내려오는 돈다발은 이름 앞을 지나감
      b.L.forEach((p) => {
        let xx = x0, yt = Y(p.y1), h = (p.y1 - p.y0) * U, al = 1, dy = 0; const dm = dimOf(p.k);
        if (p.leave != null) { const q = E.inCubic(seg(p.leave, 0, 0.62)); al = 1 - seg(p.leave, 0.35, 0.62); if (p.k === 'loan') xx -= 620 * q; else if (p.k === 'home') xx += 700 * q; else al = 1 - seg(p.leave, 0, 0.4); if (al <= 0) return; }
        ctx.save(); ctx.globalAlpha *= al;
        if (p.k === 'cash' || p.k === 'empty') {
          const e = p.enter == null ? 1 : p.enter, g = p.k === 'cash', br = 0.5 + 0.5 * Math.sin(t * 1.9), on = fk === p.k ? fa : 0; if (h > 4) { ctx.save(); ctx.globalAlpha *= seg(e, 0, 0.6);
            ctx.fillStyle = 'rgba(8,11,18,0.62)'; ctx.fillRect(xx, yt, b.w, h); poly(ctx, [[xx + b.w, yt], [xx + b.w + DX, yt + DY], [xx + b.w + DX, yt + DY + h], [xx + b.w, yt + h]]); ctx.fillStyle = 'rgba(8,11,18,0.42)'; ctx.fill();
            if (g) { ctx.fillStyle = lg(ctx, 0, yt, 0, yt + h, [[0, 'rgba(255,201,60,0.03)'], [1, `rgba(255,201,60,${0.13 + 0.14 * on + 0.03 * br})`]]); ctx.fillRect(xx, yt, b.w, h); }
            ctx.fillStyle = g ? 'rgba(255,201,60,0.5)' : 'rgba(214,222,234,0.4)'; for (let v = 1; v < (p.y1 - p.y0) - 0.1; v++) { ctx.fillRect(xx + 3, yt + h - v * U - 1, v % 5 ? 12 : 26, 2); ctx.fillRect(xx + b.w - 3 - (v % 5 ? 12 : 26), yt + h - v * U - 1, v % 5 ? 12 : 26, 2); }
            wire(ctx, xx, yt, b.w, h - (b.lid && p.y0 > 0 ? 28 * b.lid.a * (1 - Math.min(1, b.lid.open * 4)) : 0), { c: g ? GOLD : '#c9d2de', lw: g ? 5.5 : 4, dash: [20, 15], t, open: p.y0 > 0.01, glow: g ? 1 + 1.4 * on * (0.7 + 0.3 * br) : 0 }); ctx.restore(); } }
        else {
          if (p.enter != null) { if (p.k === 'loan') { const hh2 = h * E.inOutCubic(seg(p.enter, 0, 0.9)); yt = BASE - p.y0 * U - hh2; h = hh2; }
            else if (p.k === 'gold') { const q = seg(p.enter, 0.45, 1); dy = -(yt + h + 160) * (1 - q * q); }
            else if (p.k === 'home') dy = -(U + 12) * (1 - Math.pow(p.enter, 2)); }
          else if (b.t1 != null && p.k !== 'loan') dy = land(age - b.t1, p.k === 'gold' ? 10 : 0);
          block(ctx, p.k, xx, yt + dy, b.w, h, 0);
          if (p.k === 'home') { const r = M.rng(5), n = 9; for (let j = 0; j < n; j++) { const c = Math.floor(r() * 4), f = Math.floor(r() * 9), tw = Math.sin(t * (0.5 + r() * 0.6) + r() * 9); if (tw > 0.2 && f * U + 24 < h) { ctx.fillStyle = `rgba(255,214,150,${0.5 * seg(tw, 0.2, 0.6)})`; const bw = (b.w - 28) / 4; ctx.fillRect(xx + 14 + c * bw + bw * 0.08, yt + dy + f * U + 7, bw * 0.5, 17); } } }
        }
        if (dm > 0 && h > 2) { ctx.fillStyle = `rgba(6,9,15,${dm})`; ctx.fillRect(xx, yt + dy, b.w, h); poly(ctx, [[xx + b.w, yt + dy], [xx + b.w + DX, yt + dy + DY], [xx + b.w + DX, yt + dy + DY + h], [xx + b.w, yt + dy + h]]); ctx.fill(); }
        p.box = [xx, yt + dy, h]; ctx.restore();
        p.al = al;
      });
      if (b.lid && b.lid.a > 0) { const l = b.lid, yy = Y(l.v) + (b.rat || 0), xl = x0 - 26, open = l.left == null ? -l.open * 1.5 : -Math.PI * l.left, len = l.left == null ? b.w + 60 : lerp(b.w + 60, (it.shelf && it.shelf[3]) || 300, seg(l.left, 0, 0.55)); rail(ctx, xl, BASE + 4, Math.min(Y(l.v) - 90, b.top + 120), yy, l.a); ctx.save(); if (open < -Math.PI / 2) { ctx.beginPath(); ctx.rect(x0 - 3000, -3000, 3000, 6000); ctx.clip(); } plate(ctx, xl, yy - (l.left ? 24 * E.inOutSine(l.left) : 0), len, open, l.a, { t, flip: l.left != null && l.left > 0 }); ctx.restore(); puff(ctx, x0 - 10, x0 + b.w + DX, yy, l.hit, 31 + b.i); if (l.hit >= 0 && l.hit < 0.16) { ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha *= 1 - l.hit / 0.16; ctx.fillStyle = lg(ctx, 0, yy - 40, 0, yy + 20, [[0, 'rgba(255,240,210,0)'], [0.6, 'rgba(255,240,210,0.5)'], [1, 'rgba(255,240,210,0)']]); ctx.fillRect(x0 - 20, yy - 40, b.w + 60, 60); ctx.restore(); } }
      if (!plain && (it.shelfBar || 0) === b.i && b.lid && b.lid.left > 0) { const l = b.lid, xl = x0 - 26, len = (it.shelf && it.shelf[3]) || 300, xe = xl - len, cx = (xe + xl) / 2 - 6;
        if (it.shelf) { const q = seg(age, T(it.shelf[0]), T(it.shelf[0]) + 0.3) * l.a; if (q > 0) sans(ctx, it.shelf[1], cx, Y(l.v) - 24 + DY - 14, it.shelf[2], { alpha: q, weight: 900, soft: true }); }
        if (it.gap) { const [c, lo, hi, s, z] = it.gap, q = seg(age, T(c), T(c) + 0.5) * (l.a > 0 ? 1 : 0); if (q > 0) { const e = E.inOutCubic(q), xs = lerp(x0, xe, e), yy = Y(hi), hh = (hi - lo) * U; ctx.save(); ctx.globalAlpha *= l.a; ctx.beginPath(); ctx.rect(xs, yy, Math.max(0, xl - 8 - xs), hh); ctx.rect(Math.max(xs, xl + 8), yy, x0 - Math.max(xs, xl + 8), hh); ctx.clip(); ctx.fillStyle = '#ffce2e'; ctx.fillRect(xs, yy, x0 - xs, hh); ctx.strokeStyle = 'rgba(150,96,4,0.55)'; ctx.lineWidth = 4; for (let u = xe - hh; u < x0 + hh; u += 18) { ctx.beginPath(); ctx.moveTo(u, yy + hh); ctx.lineTo(u + hh, yy); ctx.stroke(); } ctx.fillStyle = 'rgba(120,74,0,0.8)'; ctx.fillRect(xs, yy + hh - 2.5, x0 - xs, 2.5); ctx.restore();
          const qa = seg(age, T(c) + 0.3, T(c) + 0.55) * l.a, p = lerp(1.2, 1, E.outBack(seg(age, T(c) + 0.3, T(c) + 0.6))); if (qa > 0) { ctx.save(); ctx.translate(cx, Y(lo) + z * 0.62); ctx.scale(p, p); sans(ctx, s, 0, z * 0.36, z, { color: GOLD, alpha: qa, weight: 900, soft: true }); ctx.restore(); } } } }
      if (!plain) (it.over || []).filter((o) => o[1] === b.i).forEach(([c, , s, z, col, o]) => { const q = seg(age, T(c), T(c) + 0.15) * (o == null ? 1 : 1 - seg(age, T(o), T(o) + 0.2)); if (q <= 0) return; const p = lerp(1.22, 1, E.outBack(seg(age, T(c), T(c) + 0.3))); ctx.save(); ctx.translate(b.x + DX * 0.4, b.top + DY - 24 - b.nz * 1.08 - (it.zoom != null ? 26 : 0)); ctx.scale(p, p); sans(ctx, s, 0, 0, z, { color: col || YEL, alpha: q, weight: 900, soft: true }); ctx.restore(); });   // 이름 위 한 줄 (때)
      (it.marks || []).filter((m) => m[1] === b.i).forEach(([c, , v, s, z, o]) => {          // 옆에서 들어와 닿는 한도 눈금 (뚜껑의 자리)
        const q = seg(age, T(c) - 0.3, T(c) + 0.05) * (o == null ? 1 : 1 - seg(age, T(o), T(o) + 0.35)); if (q <= 0) return; const yy = Y(v) + 12, xr = x0 + b.w + 6 + 420 * (1 - E.outCubic(q)); ctx.save(); ctx.globalAlpha *= seg(q, 0, 0.35);
        const w = width(ctx, s, z || 56), W = w + 150; ctx.save(); ctx.globalAlpha *= 0.9; ctx.strokeStyle = '#e8edf3'; ctx.lineWidth = 4; ctx.setLineDash([14, 12]); ctx.beginPath(); ctx.moveTo(x0, yy - 12); ctx.lineTo(x0 + b.w, yy - 12); ctx.stroke(); ctx.restore();
        plate(ctx, xr, yy, W, 0, 1, { t, rec: false }); soft(ctx, xr + 62, yy + 14, w + 44, (z || 56) * 1.35, 12, 0.5); paperFill(ctx, xr + 60, yy + 6, w + 48, (z || 56) * 1.42, 33);
        sans(ctx, s, xr + 84, yy + 6 + (z || 56) * 1.06, z || 56, { color: INK, align: 'left', weight: 900 }); ctx.restore(); });
      if (!plain) {
        const side = seg(1950 - b.sx - 250 * Z, 0, 90) * seg(b.sx + 30 - 250 * Z, 0, 90); ctx.save(); ctx.globalAlpha *= side;   // 밀려 들어오고 나가는 막대의 글은 화면 안에 다 들어왔을 때만
        const strap = b.L.find((p) => p.k === 'gold' && p.s && p.box); if (strap) { const [xx, yy] = strap.box, z = strap.z, h2 = z * 1.7, cy = Y(b.tot * 0.52) + (yy - Y(strap.y1)); ctx.save(); ctx.globalAlpha *= strap.al;      // 전부 현금: 돈다발을 두른 넓은 띠지
          paperFill(ctx, xx, cy - h2 / 2, b.w, h2, 41); poly(ctx, [[xx + b.w, cy - h2 / 2], [xx + b.w + DX, cy - h2 / 2 + DY], [xx + b.w + DX, cy + h2 / 2 + DY], [xx + b.w, cy + h2 / 2]]); ctx.fillStyle = '#b5a888'; ctx.fill(); ctx.fillStyle = lg(ctx, xx, 0, xx + b.w, 0, [[0, 'rgba(255,255,255,0.15)'], [0.6, 'rgba(0,0,0,0)'], [1, 'rgba(60,40,10,0.2)']]); ctx.fillRect(xx, cy - h2 / 2, b.w, h2);
          ctx.fillStyle = 'rgba(60,34,4,0.35)'; ctx.fillRect(xx, cy + h2 / 2, b.w, 5); sans(ctx, strap.s, xx + b.w / 2, cy + z * 0.35, z, { color: INK, weight: 900, alpha: seg(cy - z * 0.5, -30, 40) }); ctx.restore(); }
        b.L.forEach((p) => { if (!p.box || p.k === 'gold') return; const [xx, yy, h0] = p.box, onLid = b.lid && Math.abs(p.y0 - b.lid.v) < 1.2 && p.y0 > 0 ? b.lid.a * (1 - Math.min(1, b.lid.open * 4)) : 0, h = h0 - 50 * onLid, cx = xx + b.w / 2, cy = yy + h / 2 - (p.k === 'loan' ? 6 : 0), dl = 1 - 0.9 * dimOf(p.k) / 0.62 * 0.6;
          if (p.k === 'home') { if (p.s) sign(ctx, p.s, cx, cy, p.z, { rot: -0.012 }); return; }
          if (p.old) label(ctx, p.old, cx, cy, h, p.oa * dl, p.old.z);
          ctx.save(); if (p.pop && p.pop !== 1) { ctx.translate(cx, cy); ctx.scale(p.pop, p.pop); ctx.translate(-cx, -cy); } label(ctx, p, cx, cy, h, p.la * dl * p.al, p.z); ctx.restore(); });
        if (!behind) nm();
        ctx.restore();
      }
      ctx.restore();
    };
    // 그리는 차례: 같은 막대(뒤) → 막대 → 조각 → 쪽지
    (it.copies || []).forEach(([c, X0], j) => { const x = ix(X0), T0 = T(c), q = seg(age, T0 - 0.42, T0); if (q <= 0) return; const s = st[0], cp = { ...s, x, sx: X0, i: 50 + j, lid: null, name: '', dy: q < 1 ? -(1100) * (1 - q * q) : land(age - T0, 9), L: s.L.map((p) => ({ ...p, leave: null, enter: null, a: 1 })) }; drawBar(cp, true); puff(ctx, x - s.w / 2, x + s.w / 2 + DX, BASE, age - T0, 71 + j); });
    st.forEach((b) => drawBar(b, false));
    st.forEach((b) => { if (b.t1 != null && b.L.some((p) => p.k === 'gold')) puff(ctx, b.x - b.w / 2, b.x + b.w / 2 + DX, BASE, age - b.t1, 17); });

    const pc = it.piece; if (pc) {                                    // 조각 = 가진 집 한 동 (한 층 = 1억)
      const b = st[pc.bar || 0], v = pc.v || 10, w = pc.w || BW, h = v * U, a0 = pc.in == null ? -9 : T(pc.in), q0 = seg(age, a0, a0 + 0.5); let gone = false;
      if (q0 > 0) {
        let px = ix(pc.x), py = BASE - (pc.y || 0) * U, al = pc.from ? 1 : seg(q0, 0, 0.5), sh = 1; const ax0 = px; if (pc.from) px += (1 - E.outCubic(seg(age, a0, a0 + (pc.fd || 0.95)))) * (2300 / Z); else if (pc.in != null) py += 46 * (1 - E.outCubic(q0)) * (pc.hang ? 0 : -1) + land(age - a0 - 0.5, 3);
        if (pc.slot != null) { const S0 = T(pc.slot), rise = E.inOutCubic(seg(age, S0, S0 + 0.36)), go = E.inOutCubic(seg(age, S0 + 0.24, S0 + 0.74)), top = BASE - (pc.over || 6) * U - U * 0 - 12; py = lerp(py, top, rise); px = lerp(px, b.x, go); sh = 1 - 0.6 * rise * (1 - go); if (age >= S0 + 0.74) gone = true; }   // 이때부터는 막대의 칸(home)이 이어받아 내려앉음
        if (pc.out != null) { al *= 1 - seg(age, T(pc.out), T(pc.out) + 0.2); if (al <= 0) gone = true; }
        const TS = pc.snap == null ? 1e9 : T(pc.snap);
        if (pc.go) { const [c, X2, y2] = pc.go, G0 = T(c), rise = E.inOutCubic(seg(age, G0, G0 + 0.6)), u = Math.pow(seg(Math.min(age, TS), G0 + 0.3, Math.min(TS, G0 + (pc.go[3] || 9))), 1.25), q = age - TS; px = lerp(px, ix(X2), u); py = lerp(py, BASE - y2 * U, rise); sh = 1 - 0.5 * rise; if (q < 0) py += Math.sin((age - G0) * 3.2) * 2.4 * rise; else { px -= 9 * Math.exp(-7 * q) * Math.cos(24 * q) - 9 * Math.exp(-7 * q); py += Math.sin((TS - G0) * 3.2) * 2.4 * rise * (1 - seg(q, 0, 0.12)) + 5 * Math.exp(-8 * q) * Math.sin(26 * q); } }   // 빈칸 쪽으로 들려 미끄러지다 snap 에서 덜컥 멈춤
        let pull = 0, tension = 0; if (pc.stuck != null) {            // 테이프만 늘어나고 안 떨어짐: 두 번 당겼다 놓임 → 나중에 거의 닿을 듯
          const tug = (S0, amp) => { const u = age - S0; if (u <= 0) return 0; if (u < 0.95) return amp * E.outCubic(seg(u, 0, 0.6)) + (u > 0.55 ? Math.sin(u * 55) * 1.8 : 0); const z = u - 0.95; return amp * Math.exp(-6 * z) * Math.cos(15 * z); };
          const S0 = T(pc.stuck), a1 = tug(S0, 62), a2 = tug(S0 + 1.75, 84); pull = a1 + a2; if (pc.near != null) { const n0 = T(pc.near) + 0.25, e = E.inOutCubic(seg(age, n0, n0 + 1.3)), hang = pc.reach || 92; pull = lerp(pull, hang + Math.sin(t * 46) * 0.9 + Math.sin(t * 2.2) * 2.5, e); }
          tension = clamp(pull / 90, 0, 1.2); px -= pull; }
        if (pc.ghost && !gone) { gone = true; const x0 = px - w / 2, yt = py - h; ctx.save(); ctx.globalAlpha *= al; ctx.fillStyle = 'rgba(8,11,18,0.55)'; ctx.fillRect(x0, yt, w, h); ctx.fillStyle = 'rgba(214,222,234,0.10)'; for (let f = 0; f < v; f++) for (let c = 0; c < 4; c++) ctx.fillRect(x0 + 24 + c * (w - 28) / 4, yt + f * U + 8, (w - 28) / 4 * 0.62, 16); wire(ctx, x0, yt, w, h, { c: '#c9d2de', lw: 4.5, dash: [20, 15], t }); if (pc.s) label(ctx, { s: pc.s, k: 'empty' }, px, yt + h / 2, h, 1, pc.z || 84); M.recLocal(ctx, x0, yt, x0 + w, py, { k: 'm', t: 'hp_stack' }); ctx.restore(); }   // 집이 있어야 할 빈자리
        if (!gone) {
          ctx.save(); ctx.globalAlpha *= al; const x0 = px - w / 2, yt = py - h, rt = pc.hang ? pull * 0.00012 : 0; ctx.translate(px, py); ctx.rotate(-rt); ctx.translate(-px, -py);
          soft(ctx, x0 + 26, yt + 24, w + 30, h - 14, 40, 0.5 * sh); if (!pc.hang) soft(ctx, x0 - 14, BASE - 16, w + DX + 26, 30, 16, 0.7 * (py > BASE - 6 ? 1 : 0.25));
          block(ctx, 'home', x0, yt, w, h, 0); { const r = M.rng(5), bw = (w - 28) / 4; for (let j = 0; j < 9; j++) { const c = Math.floor(r() * 4), f = Math.floor(r() * 9), tw = Math.sin(t * (0.5 + r() * 0.6) + r() * 9); if (tw > 0.2 && f * U + 24 < h) { ctx.fillStyle = `rgba(255,214,150,${0.5 * seg(tw, 0.2, 0.6)})`; ctx.fillRect(x0 + 14 + c * bw + bw * 0.08, yt + f * U + 7, bw * 0.5, 17); } } }
          const ls = pc.label == null ? 99 : age - T(pc.label); if (pc.s && ls > 0) sign(ctx, pc.s, px, yt + h / 2, pc.z || 84, { rot: -0.012, k: seg(ls, 0, 0.28) }); ctx.restore();
          if (pc.tapes !== false && age >= TS) [[-w / 2 + 22, 4, -0.74, 0], [w / 2 + 24, 2, 0.70, 0.11]].forEach(([tx, ty, r0, d]) => { const q = age - TS - d; if (q < 0) return; const p = lerp(1.7, 1, E.outCubic(seg(q, 0, 0.1))); ctx.save(); ctx.globalAlpha *= seg(q, 0, 0.04); ctx.translate(px + tx, yt + ty); ctx.rotate(r0); ctx.scale(p, p); soft(ctx, -70, -17, 140, 42, 8, 0.5 * seg(q, 0.05, 0.12)); tape(ctx, 0, 0, 148, 44, 0, 0.97); ctx.restore(); });   // '안 팔립니다'에 두 위 모서리에 탁 붙는 테이프 (유리에 붙인 종이처럼)
          if (pc.hang) [[0.12, -0.10], [0.86, 0.07]].forEach(([v1, sk], j) => {   // 유리에 붙은 종이 테이프: 조각이 당겨질수록 가운데가 가늘어지며 늘어남
            const ax = ax0 + w / 2 + DX + 58, ay = yt + h * v1 + DY * 0.6 + sk * 200, bx = px + w / 2 - 34, by = yt + h * v1 + 8, n = 27, m = n * (1 - 0.34 * tension), dx = ax - bx, dy = ay - by, L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L;
            ctx.save(); ctx.globalAlpha *= al; ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 8; ctx.shadowOffsetY = 5; ctx.beginPath(); ctx.moveTo(bx + nx * n, by + ny * n); ctx.quadraticCurveTo(bx + dx * 0.5 + nx * m * 0.86, by + dy * 0.5 + ny * m * 0.86, ax + nx * n, ay + ny * n);
            for (let z = 5; z >= 0; z--) { const q = -n + (2 * n) * z / 6; ctx.lineTo(ax + nx * q + (z % 2 ? 6 : 0), ay + ny * q); } ctx.lineTo(ax - nx * n, ay - ny * n); ctx.quadraticCurveTo(bx + dx * 0.5 - nx * m * 0.86, by + dy * 0.5 - ny * m * 0.86, bx - nx * n, by - ny * n); ctx.closePath();
            ctx.fillStyle = lg(ctx, bx, by, ax, ay, [[0, 'rgba(226,210,168,0.95)'], [0.5, `rgba(240,228,192,${0.95 - 0.25 * tension})`], [1, 'rgba(222,205,160,0.95)']]); ctx.fill(); ctx.shadowColor = 'transparent';
            ctx.strokeStyle = `rgba(120,96,50,${0.12 + 0.4 * tension})`; ctx.lineWidth = 1.6; for (let z = -2; z <= 2; z++) { ctx.beginPath(); ctx.moveTo(bx + nx * n * z * 0.36, by + ny * n * z * 0.36); ctx.quadraticCurveTo(bx + dx * 0.5 + nx * m * z * 0.28, by + dy * 0.5 + ny * m * z * 0.28, ax + nx * n * z * 0.36, ay + ny * n * z * 0.36); ctx.stroke(); }
            ctx.restore(); });
        }
      }
    }
    // 쪽지: 처음 장수 → 늘어남(notes) → 건너감(flow)
    const nk = it.zoom != null ? 0.86 : 1, cnt = bars.map((b0) => Array.from({ length: b0.notes || 0 }, () => -9)); (it.notes || []).forEach(([c, i, n]) => { const T0 = T(c); while (cnt[i].length < n) cnt[i].push(T0 + (cnt[i].length - (bars[i].notes || 0)) * 0.13 + i * 0.06); });
    const fl = it.flow ? { t0: T(it.flow[0]), t1: T(it.flow[1]), a: it.flow[2], b: it.flow[3], n: it.flow[4] } : null;
    const off = (i) => (it.notesOff || []).reduce((a, [c, b, d]) => (b === i ? a * (1 - seg(age, T(c), T(c) + (d || 0.3))) : a), 1);   // 그 막대의 쪽지가 모두 옅어짐 (notesOff)
    st.forEach((b, i) => cnt[i].forEach((T0, j) => { if (fl && fl.a === i && j >= cnt[i].length - fl.n) return; const q = seg(age, T0, T0 + 0.2), oa = off(i); if (q <= 0 || oa <= 0) return; const [x, y, r] = slot(b, j, it.zoom != null); ctx.save(); ctx.globalAlpha *= (it.zoom != null ? seg(q, 0, 0.12) : seg(q, 0, 0.5)) * oa; note(ctx, x, y, r, (1.35 - 0.35 * E.outCubic(q)) * nk, t, i * 12 + j); ctx.restore(); }));
    // 건너가는 길: 먼저 위로 떠올라(맨 위 = 그림칸 24) 이름 위를 넘고 내려앉음 — 곧장 가면 '12억'·'9억' 글자를 가로질러 겹쳐 보임. out·inn = 막대 폭만큼 긴 이름('(예: 16억)'까지)의 바깥으로 비켜 오르내리는 만큼
    if (fl) for (let j = 0; j < fl.n; j++) { const src = cnt[fl.a].length - 1 - j, T0 = lerp(fl.t0, fl.t1 - 0.72, fl.n > 1 ? j / (fl.n - 1) : 0), q = seg(age, T0, T0 + 0.72), [x0, y0, r0] = slot(st[fl.a], src, it.zoom != null), [x1, y1, r1] = slot(st[fl.b], cnt[fl.b].length + j, it.zoom != null), Tn = cnt[fl.a][src] || -9, ap = seg(age, Tn, Tn + 0.2); if (ap <= 0) continue;
      const e = E.inOutCubic(q), u = 1 - e, up = ((it.zoom == null ? 24 : BASE - (FL - 10) / Z) - 0.125 * (y0 + y1)) / 0.75, out = x0 > st[fl.a].x ? (it.zoom == null ? 170 : 560) : it.zoom == null ? 0 : y0 > 560 ? 220 : -150, inn = it.zoom == null ? 0 : x1 < st[fl.b].x ? -520 : 380, fx = u * u * (u + 3 * e) * x0 + 3 * u * u * e * out + 3 * u * e * e * inn + e * e * (e + 3 * u) * x1, fy = u * u * u * y0 + 3 * u * e * up + e * e * e * y1, dz = q > 0 && q < 1 ? 1 + 0.22 * Math.sin(e * Math.PI) : 1; ctx.save(); ctx.globalAlpha *= it.zoom != null ? seg(ap, 0, 0.12) : seg(ap, 0, 0.5); note(ctx, fx, fy, lerp(r0, r1, e) - Math.sin(e * Math.PI) * 0.5, dz * (1.35 - 0.35 * E.outCubic(ap)) * nk, t, fl.b * 12 + cnt[fl.b].length + j); ctx.restore(); }   // 번호는 내려앉을 막대 것 — 다음 장면이 이어받아도 쪽지 그림이 안 바뀜
    st.forEach((b) => { if (b.x > -300 && b.x < 2100 && X.hpCover) X.hpCover(ctx, b.x - b.w / 2, b.top, b.x + b.w / 2, BASE); if (b.L.length && b.x > -300 && b.x < 2100) M.recLocal(ctx, b.x - b.w / 2, b.top, b.x + b.w / 2 + DX, BASE, { k: 'm', t: 'hp_stack' }); });
    ctx.restore();
  });

  // ------------------------------------------------------------------ 종이 면을 식탁에 눕히기 (위가 조금 좁은 사다리꼴 + 넘어가는 낱장)
  // G = {x, y(위), w, h, kf(위쪽 너비 비율)} · (u, v) = 0~1
  const sv = (G, v) => lerp(G.kf, 1, v), yv = (G, v) => G.y + G.h * (v * (1 - G.p) + G.p * v * v);
  const at2 = (G, u, v) => [G.x + (u - 0.5) * G.w * sv(G, v), yv(G, v), sv(G, v)];
  function leaf(ctx, img, G, th, bend, o = {}) {                      // 왼쪽 등을 축으로 th(0 = 오른쪽에 누움, π = 왼쪽으로 넘어감) 만큼 돌린 낱장. bend = 휘는 정도
    const n = th === 0 || th === Math.PI ? 20 : 44, W = img.width, H = img.height; let px = 0, pz = 0;
    for (let i = 0; i < n; i++) {
      const u0 = i / n, a = clamp(th + bend * (0.5 - u0) * Math.sin(th), 0, Math.PI), nx = px + Math.cos(a) / n, nz = pz + Math.sin(a) / n, back = Math.cos(a) < 0, im = back && o.back ? o.back : img;
      const P = (d, z, v) => { const s = sv(G, v); return [G.x - 0.5 * G.w * s + d * G.w * s * (1 + z * 0.1), yv(G, v) - z * G.w * 0.36 * s]; };
      const [x0, y0] = P(px, pz, 0), [x1, y1] = P(nx, nz, 0), [x2, y2] = P(px, pz, 1), over = 1.05 / G.kf;
      ctx.save(); ctx.transform((x1 - x0) * over / (W / n), (y1 - y0) * over / (W / n), (x2 - x0) / H, (y2 - y0) / H, x0, y0);
      ctx.drawImage(im, i * W / n, 0, W / n, H, 0, 0, W / n, H);
      if (th > 0 && th < Math.PI) { const dk = back ? 0.34 * Math.sin(a) + 0.04 : 0.30 * Math.sin(a); ctx.fillStyle = `rgba(20,14,8,${dk})`; ctx.fillRect(0, 0, W / n, H); }
      ctx.restore(); px = nx; pz = nz;
    }
  }
  function lay(g, img, G, left) {                                     // 펼쳐진 면 한 장: 가로줄마다 너비만 달라짐 (left = 등 왼쪽 장)
    const W = img.width, H = img.height, n = Math.ceil(G.h * 1.5);
    for (let i = 0; i < n; i++) { const v0 = i / n, s = sv(G, v0), y0 = yv(G, v0), y1 = yv(G, (i + 1) / n), x0 = G.x - (left ? 1.5 : 0.5) * G.w * s; g.drawImage(img, 0, v0 * H, W, H / n, x0, y0, G.w * s, y1 - y0 + 0.7); }
  }
  function flat(key, G, S, draw) {                                    // 눕힌 면을 한 번 그려 둠 (안 바뀌는 것)
    const pad = 60, W = G.w + pad * 2, H = G.h + pad * 2;
    return M.cached(key, Math.ceil(W * S), Math.ceil(H * S), (g) => { g.scale(S, S); g.translate(W / 2 - G.x, pad - G.y); draw(g); });
  }
  const putFlat = (ctx, im, G, S) => ctx.drawImage(im, G.x - G.w / 2 - 60, G.y - 60, im.width / S, im.height / S);

  // ------------------------------------------------------------------ hp_book : 통장 한 쪽
  const GRN = '#3d6a70';
  function guilloche(g, W, H) {                                       // 통장 바탕 무늬: 엇갈려 흐르는 가는 물결선 (진짜 통장처럼 옅게 인쇄)
    g.save(); g.lineWidth = 1.7;
    for (let j = 0; j < 2; j++) { g.strokeStyle = j ? 'rgba(150,112,60,0.13)' : 'rgba(61,106,112,0.15)'; for (let y = -30; y < H + 30; y += 17) { g.beginPath(); for (let x = 0; x <= W; x += 9) { const v = y + (j ? 8.5 : 0) + 11 * Math.sin(x / 46 + y * 0.045 + j * 2.1) + 5 * Math.sin(x / 19 - y * 0.03 + j); x ? g.lineTo(x, v) : g.moveTo(x, v); } g.stroke(); } }
    g.restore();
  }
  function coverT(g, x, y) { g.save(); g.font = '800 96px "Pretendard", sans-serif'; g.textAlign = 'center'; g.letterSpacing = '26px'; g.fillStyle = 'rgba(0,0,0,0.45)'; g.fillText('통장', x, y + 2); g.fillStyle = 'rgba(236,228,206,0.78)'; g.fillText('통장', x, y); g.restore(); }
  function bookPage(it, G, kind, pg) {                                    // 줄과 머리띠만 있는 빈 쪽 (kind 'r' 오른쪽 · 'l' 왼쪽/뒷면 · 'c' 겉장)
    const S = 1.35, W = G.w, H = G.h, hd = it.head || 62, rows = it.n || 6, pitch = it.pitch || 58, cols = kind === 'l' && it.pre ? [] : (pg && pg.cols) || it.cols || [];   // 이자 통장의 왼쪽 쪽은 머리글 없이 (화면 끝에서 글자가 잘려 보여서)
    return M.cached(`hp3-bk-${kind}-${W}x${H}-${hd}-${rows}-${pitch}-${cols.join()}-${it.blocks || 1}-${it.hz || 36}${it.pre ? '-p' : ''}`, Math.ceil(W * S), Math.ceil(H * S), (g) => {
      g.scale(S, S); const r = M.rng(12);
      if (kind[0] === 'c') {                                             // 겉장: 짙은 비닐, 은행 이름 없음
        g.fillStyle = lg(g, 0, 0, W, H, [[0, '#2d4a5c'], [0.45, '#23404f'], [1, '#182d3a']]); g.fillRect(0, 0, W, H); grain(g, 0, 0, W, H, 0.4, 0.2); g.strokeStyle = 'rgba(255,255,255,0.12)'; g.lineWidth = 2.5; g.beginPath(); g.roundRect(20, 20, W - 40, H - 40, 16); g.stroke();
        g.fillStyle = lg(g, 0, 0, W, 0, [[0, 'rgba(0,0,0,0.45)'], [0.05, 'rgba(255,255,255,0.12)'], [0.12, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.18)']]); g.fillRect(0, 0, W, H);
        if (kind === 'c') coverT(g, W / 2 + 13, H * 0.4); return; }   // 'c0' = 글 없는 겉장 (덮인 뒤에는 글을 그때그때 그려 글자 검사가 봄)
      paperFill(g, 0, 0, W, H, kind === 'l' ? 8 : 5, '#f3ecd9');
      guilloche(g, W, H);
      g.fillStyle = 'rgba(61,106,112,0.17)'; g.fillRect(0, 26, W, hd); g.fillStyle = 'rgba(61,106,112,0.6)'; g.fillRect(0, 26, W, 2); g.fillRect(0, 26 + hd, W, 2);
      for (let i = 1; i <= Math.ceil((H - 26 - hd) / pitch); i++) { const y = 26 + hd + i * pitch; if (kind === 'r' && it.total && i > rows) break; if (i % 2 === 0) { g.fillStyle = 'rgba(61,106,112,0.055)'; g.fillRect(0, y - pitch, W, pitch); } g.fillStyle = 'rgba(61,106,112,0.30)'; g.fillRect(0, y - 1, W, 1.6); }
      const bl = it.blocks || 1, bw = W / bl; for (let b = 0; b < bl; b++) { (it.vl || [0.36]).forEach((v) => { g.fillStyle = 'rgba(61,106,112,0.32)'; g.fillRect(b * bw + v * bw, 26, 1.6, it.total ? hd + rows * pitch : H); }); if (b) { g.fillStyle = 'rgba(61,106,112,0.6)'; g.fillRect(b * bw - 1, 26, 3, it.total ? hd + rows * pitch : H); }
        cols.forEach(([s, u]) => { g.save(); g.font = `700 ${it.hz || 36}px "Pretendard", sans-serif`; g.textAlign = 'center'; g.fillStyle = GRN; g.fillText(s, b * bw + u * bw, 26 + hd / 2 + (it.hz || 36) * 0.36); g.restore(); }); }
      if (kind === 'l' && !it.pre) { g.fillStyle = 'rgba(35,48,74,0.55)'; g.font = `700 ${Math.round(pitch * 0.62)}px ${PRN}`; for (let i = 0; i < rows + 6; i++) { const y = 26 + hd + (i + 0.72) * pitch; if (y > H) break; g.fillText('저금', W * 0.12, y); g.fillText('300만 원', W * 0.52, y); } }
      g.fillStyle = kind === 'l' ? lg(g, 0, 0, W, 0, [[0, 'rgba(60,44,20,0)'], [0.86, 'rgba(60,44,20,0.05)'], [1, 'rgba(40,28,10,0.42)']]) : lg(g, 0, 0, W, 0, [[0, 'rgba(40,28,10,0.42)'], [0.06, 'rgba(60,44,20,0.10)'], [0.2, 'rgba(255,255,255,0.06)'], [1, 'rgba(60,44,20,0.05)']]); g.fillRect(0, 0, W, H);
    });
  }
  function bookRows(ctx, it, G, pg, n, part, pos, pn) {               // 찍힌 줄 n 줄 (줄은 통째로 한 번에 — 마지막 줄만 part 0~1 로 옅게 떠오름, 반쪽 글자 없음) · pn = 이름만 먼저 찍힌 줄 수
    const hd = it.head || 62, pitch = it.pitch || 58, rows = it.n || 6, bl = it.blocks || 1, z = it.size || 48;
    for (let i = 0; i < (it.pre ? (pn == null ? pg.rows.length : Math.max(pn, n)) : n); i++) {   // pre = 줄 이름(첫 칸)이 먼저 찍혀 있고(또는 pre=[t0,t1] 동안 한 줄씩 찍히고) 금액은 뒤에 차례로
      const row = pg.rows[i]; if (!row) break; const b = Math.floor(i / rows), y = 26 + hd + (i % rows + 0.5) * pitch + z * 0.35, bw = G.w / bl, last = i === n - 1 && part < 1;
      row.forEach(([s, u, col, al], j) => { if (it.pre && j && i >= n) return; const [px, py, sc] = pos((b * bw + u * bw) / G.w, y / G.h); ctx.save(); ctx.translate(px, py); ctx.scale(sc, sc); if (last && !(it.pre && it.pre !== 'join' && !j)) ctx.globalAlpha *= 0.35 + 0.65 * clamp(part * 2.2);
        X.text(ctx, s, 0, 0, { css: PRN, weight: 700, size: z, color: col || '#22304c', align: al || 'center', paper: true, alpha: 0.86 + 0.14 * ((i * 7 + j * 3) % 5) / 4 }); ctx.restore(); });
    }
  }
  RAW('hp_book', (ctx, it, k, age, info) => {
    const T = (v) => at(info, v), t = info.t, w = it.w || 1150, h = it.h || 556, G = { x: 0, y: -h / 2, w, h, kf: it.kf == null ? 0.93 : it.kf, p: it.kf === 1 ? 0 : 0.06 }, S = 1.35;
    const pages = it.pages, tm = pages.map((p) => T(p.t || 0)), FL = 0.62, pos = (u, v) => at2(G, u, v);
    let cur = 0; tm.forEach((v, i) => { if (i && age >= v) cur = i; });
    if (it.desk) { const im = desk(); ctx.drawImage(im, -im.width / 2, -im.height / 2); }
    // 펼친 통장: 왼쪽 장(화면 밖으로 이어짐) + 오른쪽 쪽
    const cl = it.close == null ? 0 : E.inOutCubic(seg(age, T(it.close), T(it.close) + (it.closeDur || 1.05))), lift = it.kf === 1 ? 0 : 1;
    soft(ctx, -w / 2 - (cl < 1 ? w * (1 - cl) : 0) - 4, -h / 2 + 20, w * (cl < 1 ? 2 - cl : 1) + 20, h, 26, 0.65); if (lift) soft(ctx, -w / 2 + 10, h / 2 - 34, w - 16, 44, 14, 0.7);
    const pg0 = pages[cur], right = flat(`hp3-bkr-${w}x${h}-${it.kf}-${it.n}-${it.blocks}-${!!it.total}-${(pg0.cols || []).join()}`, G, S, (g) => { for (let j = 5; j >= 1; j--) { g.save(); g.translate(j * 1.6, j * 2.4); poly(g, [at2(G, 0, 0), at2(G, 1, 0), at2(G, 1, 1), at2(G, 0, 1)].map((q) => q.slice(0, 2))); g.fillStyle = j % 2 ? '#d9cfb6' : '#b9ae93'; g.fill(); g.restore(); } lay(g, bookPage(it, G, 'r', pg0), G); });
    if (cl < 1 && !it.solo) { const lf = flat(`hp3-bkl-${w}x${h}-${it.kf}${it.pre ? '-p' : ''}`, { ...G, x: -w }, S, (g) => lay(g, bookPage(it, G, 'l'), { ...G, x: 0 }, 1)); if (cl === 0) putFlat(ctx, lf, { ...G, x: -w }, S); }
    putFlat(ctx, right, G, S);
    const pg = pages[cur], el = age - (tm[cur] + (cur ? FL * 0.12 : 0)), t0 = pg.t0 != null ? T(pg.t0) : null, N = pg.rows.length; let n, part;
    if (t0 != null) { const t1 = T(pg.t1), ev = N > 1 ? (t1 - t0) / (N - 1) : 1, f = (age - t0) / ev + 1; n = age < t0 ? 0 : Math.min(N, Math.floor(f)); part = n >= N && f >= N + 1 ? 1 : clamp((f - n) * 1.6); } else { const f = el / (it.every || 0.12); n = clamp(Math.floor(f), 0, N); part = clamp((f - n) * 1.6 + (n >= N ? 1 : 0)); if (n < N && f > 0) n += 1; }
    const bq = it.big ? seg(age, T(it.big[0]), T(it.big[0]) + 0.35) : 0; ctx.save(); ctx.globalAlpha *= 1 - 0.78 * bq; const pn = it.pre === 'join' ? 0 : Array.isArray(it.pre) ? (age < T(it.pre[0]) ? 0 : clamp(Math.floor((age - T(it.pre[0])) / Math.max(0.01, T(it.pre[1]) - T(it.pre[0])) * (N - 1)) + 1, 0, N)) : null; if (cl < 1) bookRows(ctx, it, G, pg, n, part, pos, pn); ctx.restore();
    if (pg.tab) { const [px, py, sc] = pos(it.tabU || 0.86, (26 + (it.head || 62) / 2) / h), z = it.tabZ || 60; ctx.save(); ctx.translate(px, py); ctx.scale(sc, sc); X.text(ctx, pg.tab, 0, z * 0.36, { font: 'sans', weight: 900, size: z, color: '#2b4a50', paper: true }); ctx.restore(); }
    const yf = 26 + (it.head || 62) + (it.n || 6) * (it.pitch || 58), foot = (g, ls, ap, P) => ls.forEach(([s, z, col], i) => { const H = ls.reduce((q, l) => q + l[1] * 0.74, 0) + 14 * (ls.length - 1), y = yf + (h - yf - H) * 0.04 + ls.slice(0, i).reduce((q, l) => q + l[1] * 0.74 + 14, 0) + z * 0.72, [px, py, sc] = P(0.5, y / h); g.save(); g.translate(px, py); g.scale(sc, sc); sans(g, s, 0, 0, z, { color: col || INK, weight: 900, alpha: ap }); g.restore(); });
    if (pg.foot) { const q = seg(age, T(pg.foot[0]), T(pg.foot[0]) + 0.25); if (q > 0) foot(ctx, pg.foot[1], q, pos); }   // 쪽 아래 빈 자리에 적힌 말
    if (it.total && cl < 1) { const [c, s1, s2, z, s0] = it.total, q = age - T(c); if (q > 0 && !s1) {   // 가운데 두 줄: 위 = 조건 한 줄(s0, 44px) · 아래 = 큰 붉은 글
      const e = E.outBack(seg(q, 0, 0.32)), z0 = 44, [px, py, sc] = pos(0.5, (yf + (h - yf) * 0.5) / h), w0 = Math.max(width(ctx, s0, z0), width(ctx, s2, z, null, 900)) + 76, hh = z0 + z * 1.02 + 34; ctx.save(); ctx.translate(px, py); ctx.scale(sc * lerp(1.12, 1, e), sc * lerp(1.12, 1, e)); ctx.globalAlpha *= seg(q, 0, 0.12); ctx.fillStyle = 'rgba(216,69,58,0.13)'; ctx.beginPath(); ctx.roundRect(-w0 / 2, -hh / 2, w0, hh, 10); ctx.fill();
      sans(ctx, s0, 0, -hh / 2 + 18 + z0 * 0.8, z0, { color: INK }); sans(ctx, s2, 0, hh / 2 - 20 - z * 0.04, z, { color: RED, weight: 900 }); ctx.restore();
    } else if (q > 0) { const e = E.outBack(seg(q, 0, 0.32)), zs = Math.round(z * 0.44), z0 = 44, [px, py, sc] = pos(0.5, (yf + (h - yf) * 0.5) / h), w1 = Math.max(width(ctx, s1, zs), s0 ? width(ctx, s0, z0) : 0), w2 = width(ctx, s2, z, null, 900), g = z * 0.2, x0 = -(w1 + g + w2) / 2;
      ctx.save(); ctx.translate(px, py); ctx.scale(sc * lerp(1.25, 1, e), sc * lerp(1.25, 1, e)); ctx.globalAlpha *= seg(q, 0, 0.12); ctx.fillStyle = 'rgba(216,69,58,0.13)'; ctx.beginPath(); ctx.roundRect(x0 - 30, -z * 0.56, w1 + g + w2 + 60, z * 1.12, 10); ctx.fill();
      if (s0) { sans(ctx, s0, x0, -14, z0, { color: INK, align: 'left' }); sans(ctx, s1, x0, z * 0.35, zs, { color: INK, align: 'left' }); } else sans(ctx, s1, x0, z * 0.35, zs, { color: INK, align: 'left' });
      sans(ctx, s2, x0 + w1 + g, z * 0.35, z, { color: RED, align: 'left', weight: 900 }); ctx.restore(); } }
    if (it.bills) { const L = pages[pages.length - 1]; bills(ctx, it, G, t, age, T(L.t0), T(L.t1), L.rows.length, cl); }
    // 쪽 넘김: 앞 쪽이 통째로 들려 왼쪽으로
    if (cur && age < tm[cur] + FL) { const q = E.inOutCubic(seg(age, tm[cur], tm[cur] + FL)), op = pages[cur - 1], im = M.cached(`hp3-bkf-${w}x${h}-${op.tab}-${op.rows.length}`, Math.ceil(w * 1.2), Math.ceil(h * 1.2), (g) => { g.scale(1.2, 1.2); g.drawImage(bookPage(it, G, 'r', op), 0, 0, w, h); quiet(() => { const F = { x: w / 2, y: 0, w, h, kf: 1, p: 0 }; bookRows(g, it, F, op, op.rows.length, 1, (u, v) => [u * w, v * h, 1]); if (op.tab) X.text(g, op.tab, (it.tabU || 0.86) * w, 26 + (it.head || 62) / 2 + (it.tabZ || 60) * 0.36, { font: 'sans', weight: 900, size: it.tabZ || 60, color: '#2b4a50', paper: true }); if (op.foot) foot(g, op.foot[1], 1, (u, v) => [u * w, v * h, 1]); }); });
      ctx.fillStyle = `rgba(20,14,8,${0.17 * Math.sin(q * Math.PI)})`; ctx.fillRect(-w / 2, -h / 2, w, h); leaf(ctx, im, G, q * Math.PI, 0.9, { back: mirror(bookPage(it, G, 'l'), `l${w}x${h}${it.pre ? 'p' : ''}`) }); }
    if (cl > 0) { if (cl < 1) { ctx.fillStyle = `rgba(20,14,8,${0.34 * seg(cl, 0.3, 1)})`; ctx.fillRect(-w / 2 * 0.95, -h / 2, w * 0.95, h); leaf(ctx, bookPage(it, G, 'c'), G, Math.PI * (1 - cl), 0.3, { back: mirror(bookPage(it, G, 'l'), `l${w}x${h}${it.pre ? 'p' : ''}`) }); }
      else { putFlat(ctx, flat(`hp3-bkc-${w}x${h}-${it.kf}`, G, S, (g) => lay(g, bookPage(it, G, 'c0'), G)), G, S); const [px, py, sc] = pos(0.5 + 13 / w, 0.4); ctx.save(); ctx.translate(px, py); ctx.scale(sc, 1); coverT(ctx, 0, 0); ctx.restore(); } }
    if (it.big) { const [c, s, z, by] = it.big, q = age - T(c); if (q > 0) { const e = seg(q, 0, 0.35); ctx.save(); ctx.globalAlpha *= e; ctx.fillStyle = `rgba(8,11,18,${it.bigDim == null ? 0.70 : it.bigDim})`; ctx.fillRect(-w / 2 - 400, -h / 2 - 300, w + 800, h + 600); ctx.restore(); ctx.save(); ctx.translate(it.bigX || 0, by || 0); const p = lerp(1.28, 1, E.outBack(seg(q, 0, 0.32))); ctx.scale(p, p); ctx.globalAlpha *= seg(q, 0, 0.12); sans(ctx, s, 0, z * 0.35, z, { color: GOLD, weight: 900, soft: true }); ctx.restore(); } }
    if (cl < 0.02) M.recLocal(ctx, -w / 2, -h / 2, w / 2, h / 2, { k: 'm', t: 'hp_book' });
  });
  const mirror = (im, key) => M.cached(`hp3-mir-${key}`, im.width, im.height, (g) => { g.translate(im.width, 0); g.scale(-1, 1); g.drawImage(im, 0, 0); });
  function desk() { return M.cached('hp3-desk', 2200, 1300, (g) => { g.fillStyle = '#171c25'; g.fillRect(0, 0, 2200, 1300); grain(g, 0, 0, 2200, 1300, 0.3, 0.3); }); }
  function bills(ctx, it, G, t, age, t0, t1, N, cl) {                 // 빠져나가는 돈: 줄이 하나 찍힐 때마다 식탁의 지폐 한 장이 미끄러져 어둠으로 (dir -1), 반대는 들어옴
    if (t0 == null) return; const im = billIm(), n = N, x = G.w / 2 + 128, y = 66; ctx.save();
    const left = clamp(n - (age < t0 ? 0 : (age - t0) / ((t1 - t0) / (N - 1)) + 1), 0, n);
    for (let j = 0; j < Math.floor(left); j++) { const r = M.rng(300 + j); ctx.save(); ctx.translate(x + (r() - 0.5) * 10, y - j * 4.6); ctx.rotate((r() - 0.5) * 0.07); if (!j) soft(ctx, -92, -30, 190, 96, 14, 0.7); ctx.drawImage(im, -98, -46, 196, 92); ctx.restore(); }
    for (let j = 0; j < N; j++) { const q = seg(age, t0 + j * (t1 - t0) / (N - 1), t0 + j * (t1 - t0) / (N - 1) + 0.62); if (q <= 0 || q >= 1) continue; const e = E.inCubic(q); ctx.save(); ctx.globalAlpha *= 1 - seg(q, 0.55, 1); ctx.translate(x + e * 420, y - (n - 1 - j) * 4.6 - Math.sin(q * Math.PI) * 26 + e * 60); ctx.rotate(0.02 + e * 0.35); soft(ctx, -88, -26, 184, 88, 14, 0.4); ctx.drawImage(im, -98, -46, 196, 92); ctx.restore(); }
    ctx.restore();
  }
  function billIm() { return M.cached('hp3-bill', 392, 184, (g) => { g.scale(2, 2); g.fillStyle = lg(g, 0, 0, 196, 92, [[0, '#dcb668'], [0.5, '#cf9f49'], [1, '#b98836']]); g.beginPath(); g.moveTo(8, 0); g.lineTo(188, 0); g.lineTo(196, 92); g.lineTo(0, 92); g.closePath(); g.fill(); g.save(); g.clip(); grain(g, 0, 0, 196, 92, 0.25, 0.2); g.restore(); g.strokeStyle = 'rgba(92,58,12,0.45)'; g.lineWidth = 1.6; g.strokeRect(16, 9, 164, 74); g.fillStyle = 'rgba(92,58,12,0.22)'; g.beginPath(); g.ellipse(136, 46, 26, 30, 0, 0, TAU); g.fill(); g.fillStyle = 'rgba(255,240,200,0.35)'; g.fillRect(26, 20, 56, 5); g.fillRect(26, 66, 40, 5); }); }

  // ------------------------------------------------------------------ hp_memo : 공책 한 장 · 연필 · 계산기
  const penT = (ctx, s, x, y, z, o = {}) => X.text(ctx, s, x, y, { css: PEN, weight: 400, size: z, color: INK, stroke: o.color || INK, sw: o.sw || 0.036, align: 'left', paper: true, ...o });
  function memoSheet(G) {
    const S = 1.4; return [flat(`hp3-memo-${G.w}x${G.h}`, G, S, (g) => {
      const page = M.canvas(Math.ceil(G.w * S), Math.ceil(G.h * S)), c = page.getContext('2d'); c.scale(S, S); paperFill(c, 0, 0, G.w, G.h, 17);
      c.strokeStyle = 'rgba(86,118,150,0.26)'; c.lineWidth = 1.8; for (let y = 128; y < G.h; y += 78) { c.beginPath(); c.moveTo(0, y); c.lineTo(G.w, y); c.stroke(); }
      c.strokeStyle = 'rgba(86,118,150,0.17)'; c.lineWidth = 1.5; for (let y = 50; y < G.h; y += 39) { if ((y - 128) % 78) { c.beginPath(); c.moveTo(0, y); c.lineTo(G.w, y); c.stroke(); } } for (let x = 87; x < G.w; x += 39) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, G.h); c.stroke(); }   // 계산용 모눈
      c.strokeStyle = 'rgba(200,92,80,0.26)'; c.beginPath(); c.moveTo(48, 0); c.lineTo(48, G.h); c.stroke();
      c.fillStyle = lg(c, 0, 0, 0, 60, [[0, 'rgba(60,40,14,0.22)'], [1, 'rgba(60,40,14,0)']]); c.fillRect(0, 0, G.w, 60);
      for (let j = 6; j >= 1; j--) { g.save(); g.translate(j * 1.2, j * 2.6); poly(g, [at2(G, 0, 0), at2(G, 1, 0), at2(G, 1, 1), at2(G, 0, 1)].map((q) => q.slice(0, 2))); g.fillStyle = j % 2 ? '#dfd5bd' : '#b8ac92'; g.fill(); g.restore(); }
      lay(g, page, G);
      for (let i = 0; i < 25; i++) { const [px, py, sc] = at2(G, 0.03 + i * 0.94 / 24, 0); g.save(); g.translate(px, py); g.scale(sc, sc); g.fillStyle = 'rgba(30,20,10,0.8)'; g.beginPath(); g.ellipse(0, 20, 7, 5, 0, 0, TAU); g.fill(); g.lineWidth = 5; g.lineCap = 'round'; g.strokeStyle = '#2a2f37'; g.beginPath(); g.moveTo(0, 20); g.bezierCurveTo(-12, 0, -10, -24, 2, -24); g.bezierCurveTo(11, -24, 9, -8, 6, -4); g.stroke(); g.lineWidth = 1.8; g.strokeStyle = 'rgba(226,234,244,0.8)'; g.beginPath(); g.moveTo(-4, 6); g.bezierCurveTo(-9, -8, -7, -20, 1, -21); g.stroke(); g.restore(); }   // 스프링
    }), S];
  }
  const calcIm = () => M.cached('hp3-calc', 520, 720, (g) => {        // 계산기 (화면은 꺼져 있음 — 가짜 숫자 없음)
    g.scale(2, 2); g.translate(10, 10); g.fillStyle = '#10141a'; g.beginPath(); g.roundRect(4, 8, 232, 336, 20); g.fill(); g.fillStyle = lg(g, 0, 0, 220, 330, [[0, '#525b68'], [0.5, '#3a424e'], [1, '#262c35']]); g.beginPath(); g.roundRect(0, 0, 232, 334, 20); g.fill(); g.save(); g.clip(); grain(g, 0, 0, 232, 334, 0.25, 0.12); g.restore();
    g.fillStyle = '#1a1f27'; g.beginPath(); g.roundRect(18, 20, 196, 66, 8); g.fill(); g.fillStyle = lg(g, 0, 26, 0, 80, [[0, '#8c9a86'], [1, '#a9b6a0']]); g.beginPath(); g.roundRect(24, 26, 184, 54, 4); g.fill(); g.fillStyle = 'rgba(255,255,255,0.18)'; g.beginPath(); g.moveTo(24, 26); g.lineTo(110, 26); g.lineTo(70, 80); g.lineTo(24, 80); g.fill();
    for (let r = 0; r < 5; r++) for (let c = 0; c < 4; c++) { const x = 20 + c * 50, y = 104 + r * 44, col = c === 3 ? ['#c79a54', '#8f6a32'] : r === 0 ? ['#7b8694', '#566070'] : ['#d5d9de', '#a4abb5']; g.fillStyle = 'rgba(0,0,0,0.5)'; g.beginPath(); g.roundRect(x + 1, y + 5, 42, 33, 7); g.fill(); g.fillStyle = lg(g, 0, y, 0, y + 33, [[0, col[0]], [1, col[1]]]); g.beginPath(); g.roundRect(x, y, 42, 32, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(x + 6, y + 2, 30, 1.6); } });
  const pencilIm = () => M.cached('hp3-pencil', 1100, 90, (g) => { g.scale(2, 2); g.translate(8, 8); const L = 440; g.fillStyle = '#c96a60'; g.beginPath(); g.roundRect(0, 2, 26, 22, 6); g.fill(); g.fillStyle = lg(g, 0, 2, 0, 24, [[0, '#e6eaee'], [0.5, '#98a2ad'], [1, '#59636e']]); g.fillRect(24, 2, 24, 22);
    g.fillStyle = lg(g, 0, 2, 0, 24, [[0, '#3f6d86'], [0.32, '#5f93ad'], [0.36, '#2c536a'], [0.7, '#2c536a'], [0.74, '#1d3a4c'], [1, '#152b39']]); g.fillRect(48, 2, L - 48, 22); g.fillStyle = lg(g, 0, 2, 0, 24, [[0, '#f0d7a8'], [1, '#b98f58']]); g.beginPath(); g.moveTo(L, 2); g.lineTo(L + 52, 13); g.lineTo(L, 24); g.closePath(); g.fill(); g.fillStyle = '#22262c'; g.beginPath(); g.moveTo(L + 38, 10); g.lineTo(L + 54, 13); g.lineTo(L + 38, 16); g.closePath(); g.fill(); });
  // 손으로 그린 막대: 아래 = 대출(푸른 색연필), 위 = 들고 올 돈(노란 형광펜 + 점선). hs = [[때, 위 칸 높이, 초]…] 로 위 칸만 늘고 줆
  function penBar(ctx, b, age, T, L) {
    const q0 = age - T(b.t); if (q0 <= 0) return; const oa = b.out == null ? 1 : 1 - seg(age, T(b.out), T(b.out) + 0.2); if (oa <= 0) return; const [px, py, s] = L(b.x, b.y), w = b.w, lh = b.loan[0] * E.outCubic(seg(q0, 0, 0.35)); let h = 0;
    (b.hs || []).forEach(([c, v, d], i) => { const q = seg(age, T(c), T(c) + (d || 0.7)); if (q > 0) h = lerp(h, v, i ? E.inOutCubic(q) : E.outCubic(q)); });
    ctx.save(); ctx.globalAlpha *= oa; ctx.translate(px, py); ctx.scale(s, s); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const hatch = (y0, y1, col, lw, gap, wob) => { if (y1 - y0 < 4) return; ctx.save(); ctx.beginPath(); ctx.rect(4, y0, w - 8, y1 - y0); ctx.clip(); ctx.strokeStyle = col; ctx.lineWidth = lw; const H = y1 - y0, r = M.rng(9); for (let u = -H; u < w + 20; u += gap) { ctx.beginPath(); ctx.moveTo(u + r() * wob, y1 + 4); ctx.lineTo(u + H + r() * wob, y0 - 4); ctx.stroke(); } ctx.restore(); };
    const box = (y0, y1, col, lw, dash) => { ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = lw; if (dash) ctx.setLineDash(dash); ctx.beginPath(); ctx.moveTo(-2, y1 + 1); ctx.lineTo(1, y0 + 2); ctx.quadraticCurveTo(w / 2, y0 - 4, w + 1, y0 + 1); ctx.lineTo(w - 1, y1 - 1); if (!dash) ctx.quadraticCurveTo(w / 2, y1 + 4, -4, y1); ctx.stroke(); ctx.restore(); };
    ctx.fillStyle = 'rgba(92,120,154,0.30)'; ctx.fillRect(2, -lh, w - 4, lh); hatch(-lh, 0, 'rgba(52,80,116,0.42)', 5, 15, 5); box(-lh, 0, INK, 6);
    if (h > 3) { const y1 = -lh - 3, y0 = y1 - h; ctx.fillStyle = 'rgba(255,208,40,0.62)'; ctx.fillRect(2, y0, w - 4, h); hatch(y0, y1, 'rgba(255,180,0,0.42)', 12, 30, 4); box(y0, y1, '#c07a00', 8, [24, 17]); const z = Math.min(b.cash[1], h * 0.92); if (z > 30) penT(ctx, b.cash[0], w / 2 - width(ctx, b.cash[0], z, PEN, 400) / 2, (y0 + y1) / 2 + z * 0.27, z, { sw: 0.055, alpha: seg(h, 60, 90) }); }
    if (lh > b.loan[0] * 0.9) penT(ctx, b.loan[1], w / 2 - width(ctx, b.loan[1], b.loan[2], PEN, 400) / 2, -lh / 2 + b.loan[2] * 0.27, b.loan[2], { sw: 0.055 });
    ctx.strokeStyle = INK; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(-26, 3); ctx.quadraticCurveTo(w / 2, 8, w + 28, 2); ctx.stroke(); ctx.restore();
  }
  RAW('hp_memo', (ctx, it, k, age, info) => {
    const T = (v) => at(info, v), w = it.w || 1240, h = it.h || 700, G = { x: 0, y: -h / 2, w, h, kf: 0.955, p: 0.04 }, L = (x, y) => { const v = (y + h / 2) / h, s = sv(G, clamp(v, 0, 1)); return [x * s, y, s]; };
    ctx.save(); ctx.rotate(it.tilt == null ? -0.008 : it.tilt);
    soft(ctx, -w / 2 + 4, -h / 2 + 24, w + 8, h - 10, 30, 0.7); const [im, S] = memoSheet(G); putFlat(ctx, im, G, S);
    if (it.calc !== false) { ctx.save(); ctx.translate(w / 2 + 168, 60); ctx.rotate(0.13); soft(ctx, -116, -146, 246, 330, 22, 0.75); ctx.drawImage(calcIm(), -125, -175, 260, 360); ctx.restore(); }
    if (it.pencil !== false) { const [px, py, pr, pl] = it.pencil || [w / 2 - 92, 288, -0.16, 232], pi = pencilIm(), cut = 128; ctx.save(); ctx.translate(px, py); ctx.rotate(pr); soft(ctx, -pl / 2 + 8, 2, pl - 24, 15, 8, 0.6); ctx.drawImage(pi, 0, 0, (pl - cut) * 2, 90, -pl / 2, -22, pl - cut, 45); ctx.drawImage(pi, 1100 - cut * 2 - 60, 0, cut * 2, 90, pl / 2 - cut, -22, cut, 45); ctx.restore();   // 가운데를 줄인 몽당연필 (길이 pl)
     }
    // 칸: 아래에 붙어 높이가 억만큼 (1억 = bu px)
    if (it.box && it.box.length) { const B = it.box.map((e) => [T(e[0]), e[1], e[2]]), bu = it.bu || 24, [bx, by, bw] = it.boxAt || [-w / 2 + 90, 300, 520]; let v = null, a = 0, wob = 0; B.forEach(([T0, eok, d], i) => { const q = seg(age, T0, T0 + (d || 0.9)); if (q <= 0) return; if (eok == null) { a *= 1 - seg(age, T0, T0 + 0.2); return; } if (v == null) { v = eok * (i ? 1 : E.outCubic(q)); a = 1; } else v = lerp(v, eok, E.inOutCubic(q)); wob = q < 1 ? 1 : 0; });
      if (v != null && a > 0.01) { const bh = v * bu, [x0, y1, s] = L(bx, by), x1 = x0 + bw * s, y0 = y1 - bh; ctx.save(); ctx.globalAlpha *= a; ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, bh); ctx.clip(); ctx.strokeStyle = 'rgba(255,193,30,0.55)'; ctx.lineWidth = 19; for (let q = -bh; q < x1 - x0 + 20; q += 25) { ctx.beginPath(); ctx.moveTo(x0 + q, y1 + 6); ctx.lineTo(x0 + q + bh + 12, y0 - 6); ctx.stroke(); } ctx.restore();
        ctx.strokeStyle = INK; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; [[0, 5.5], [2.4, 2.4]].forEach(([o, lw], j) => { ctx.lineWidth = lw; ctx.beginPath(); ctx.moveTo(x0 - 6, y1 + o); ctx.quadraticCurveTo((x0 + x1) / 2, y1 + 4 - j * 5, x1 + 4, y1 - o); ctx.lineTo(x1 - o, y0 - 5); ctx.quadraticCurveTo((x0 + x1) / 2, y0 + 4 - j * 6, x0 + o, y0 + 1); ctx.lineTo(x0 - o * 0.6, y1 + 6); ctx.stroke(); }); ctx.restore(); void wob; } }
    if (it.bar) penBar(ctx, it.bar, age, T, L);
    // 글: 한 글자(음절)씩 통째로 나타나고(왼쪽부터 닦으면 반쪽 글자가 보임), 지울 땐 덩어리 전체가 0.2초에 함께 옅어짐 (자국 없음). swap = 뒤쪽 글자만 바꿔 씀 · to = 자리와 크기를 옮김
    (it.lines || []).forEach((ln) => { const q = age - T(ln.t), oq = ln.out == null ? 0 : seg(age, T(ln.out), T(ln.out) + 0.2); if (q <= 0 || oq >= 1) return;
      const mv = ln.to ? E.inOutCubic(seg(age, T(ln.to[0]), T(ln.to[0]) + (ln.to[4] || 0.7))) : 0, [px, py, s] = L(ln.to ? lerp(ln.x, ln.to[1], mv) : ln.x, ln.to ? lerp(ln.y, ln.to[2], mv) : ln.y), z = ln.to ? lerp(ln.size, ln.to[3], mv) : ln.size, ch = Array.from(ln.s), N = ch.length, pw = (n) => width(ctx, ch.slice(0, n).join(''), z, PEN, 400), wd = pw(N), x0 = ln.align === 'center' ? -wd / 2 : 0;
      const rv = ln.steps ? ln.steps.reduce((v, [c, m], i) => { const n0 = i ? ln.steps[i - 1][1] : 0, k2 = seg(age, T(c), T(c) + clamp((m - n0) * 0.06, 0.25, 0.9)); return k2 > 0 ? lerp(n0, m, k2) : v; }, 0) : N * seg(q, 0, ln.dur || clamp(N * 0.05, 0.3, 1.0));   // 지금까지 쓴 글자 수
      const kn = ln.whole ? N : Math.min(N, Math.ceil(rv - 1e-6)), ka = !ln.whole && (kn < N || rv < N) ? clamp((rv - kn + 1) * 2.2) : 1;            // 다 보이는 글자 kn 개, 그 마지막 글자만 옅게 떠오름(ka) · whole = 줄이 통째로 0.2초에 옅게 떠오름
      const pen = (str, x) => penT(ctx, str, x, 0, z, { color: ln.color || INK, stroke: ln.color || INK, sw: ln.sw || it.sw || 0.036 });
      ctx.save(); ctx.globalAlpha *= (1 - oq) * (ln.whole ? seg(q, 0, 0.2) : 1); ctx.translate(px, py); ctx.scale(s, s); ctx.rotate(ln.rot || 0);
      (ln.mark || []).forEach(([a, b, c]) => { if (kn < b) return; const mq = c == null ? 1 : E.outCubic(seg(age, T(c), T(c) + 0.35)); if (mq <= 0) return; const u0 = x0 + pw(a) - 10, u1 = lerp(u0, x0 + pw(b) + 10, mq); ctx.save(); ctx.strokeStyle = 'rgba(255,190,24,0.82)'; ctx.lineWidth = z * 0.5; ctx.lineCap = 'butt'; ctx.beginPath(); ctx.moveTo(u0, -z * 0.27); ctx.quadraticCurveTo((u0 + u1) / 2, -z * 0.31, u1, -z * 0.25); ctx.stroke(); ctx.restore(); });
      if (ln.swap && age > T(ln.swap[0])) { const [c, n, nw, col] = ln.swap, k2 = age - T(c), xn = x0 + pw(n), rc = M.RECA; pen(ch.slice(0, n).join(''), x0); M.RECA = null; if (k2 < 0.2) { ctx.save(); ctx.globalAlpha *= 1 - k2 / 0.2; pen(ch.slice(n).join(''), xn); ctx.restore(); } else if (k2 > 0.25) { ctx.save(); ctx.globalAlpha *= seg(k2, 0.25, 0.37); penT(ctx, nw, xn, 0, z, { color: col || ln.color || INK, stroke: col || ln.color || INK, sw: ln.sw || it.sw || 0.036 }); ctx.restore(); } M.RECA = rc; }   // 한 줄을 두 조각으로 그림: 겹침 상자는 앞 조각 하나만 (맞닿은 두 상자를 겹침으로 세지 않게. 바꿔 쓴 글자도 모든 글자 검사에는 그대로 남음)
      else if (kn > 0) { const on = ka >= 1 ? kn : kn - 1; if (on) pen(ch.slice(0, on).join(''), x0); if (on < kn) { const rc = M.RECA; if (on) M.RECA = null; ctx.save(); ctx.globalAlpha *= ka; pen(ch[kn - 1], x0 + pw(kn - 1)); ctx.restore(); M.RECA = rc; } }   // 겹침 상자는 앞 조각 하나만
      ctx.restore(); });
    (it.under || []).forEach(([c, x, y, len, o]) => { const q = seg(age, T(c), T(c) + 0.45); if (q <= 0) return; const [px, py, s] = L(x, y); const fa = o == null ? 1 : 1 - seg(age, T(o), T(o) + 0.2); if (fa <= 0) return; ctx.save(); ctx.globalAlpha *= fa; ctx.beginPath(); ctx.rect(px - 20, py - 40, (len * s + 40) * q, 80); ctx.clip(); ctx.strokeStyle = RED; ctx.lineCap = 'round'; [[0, 8], [11, 5]].forEach(([d, lw], j) => { ctx.lineWidth = lw; ctx.beginPath(); ctx.moveTo(px + j * 14, py + d + 3); ctx.quadraticCurveTo(px + len * s * 0.5, py + d - 6, px + len * s - j * 22, py + d + 1); ctx.stroke(); }); ctx.restore(); });
    (it.arrow || []).forEach(([c, x0, y0, x1, y1, o]) => { const q = seg(age, T(c), T(c) + 0.35), fa = o == null ? 1 : 1 - seg(age, T(o), T(o) + 0.2); if (q <= 0 || fa <= 0) return; const [ax, ay] = L(x0, y0), [bx, by] = L(x1, y1), ex = lerp(ax, bx, q), ey = lerp(ay, by, q); ctx.save(); ctx.globalAlpha *= fa; ctx.strokeStyle = INK; ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(ax, ay); ctx.quadraticCurveTo(ax + (bx - ax) * 0.2, (ay + ey) / 2, ex, ey); ctx.stroke(); if (q > 0.9) { ctx.beginPath(); ctx.moveTo(bx - 20, by + 23); ctx.lineTo(bx, by); ctx.lineTo(bx + 20, by + 23); ctx.stroke(); } ctx.restore(); });
    ctx.restore();
    M.recLocal(ctx, -w / 2, -h / 2, w / 2, Math.min(h / 2, 330), { k: 'm', t: 'hp_memo' });
  });

  // ------------------------------------------------------------------ hp_kitchen : 사람 없는 밤 부엌 (창 = 진짜 사진)
  const WIN = [690, -30, 540, 304];                                   // 창 유리 (x, y, 너비, 높이 — 16:9, 화면 속으로 들어갈 때 안 찌그러짐)
  const LAMP = [452, 150], CLK = [1412, 118, 60], KS = 1.25;
  function kWall() {
    return M.cached('hp3-kwall', Math.ceil(2060 * KS), Math.ceil(640 * KS), (g) => {
      const flatC = M.canvas(Math.ceil(2060 * KS), Math.ceil(640 * KS)), c = flatC.getContext('2d'); c.scale(KS, KS); c.translate(70, 160);
      c.fillStyle = lg(c, 0, -160, 0, 420, [[0, '#1a222e'], [0.5, '#232d3b'], [1, '#1d2531']]); c.fillRect(-70, -160, 2060, 640);
      c.strokeStyle = 'rgba(150,170,196,0.10)'; c.lineWidth = 2; for (let y = 172; y < 380; y += 46) { c.beginPath(); c.moveTo(-70, y); c.lineTo(1990, y); c.stroke(); } for (let j = 0; j < 5; j++) for (let x = -70 + (j % 2) * 46; x < 1990; x += 92) { c.beginPath(); c.moveTo(x, 172 + j * 46); c.lineTo(x, 218 + j * 46); c.stroke(); }   // 벽 타일
      const cab = (x0, x1, y1, n) => { const w = (x1 - x0) / n; soft(c, x0, -160, x1 - x0, y1 + 176, 26, 0.7); c.fillStyle = lg(c, x0, 0, x1, 0, x0 < 500 ? [[0, '#28313e'], [1, '#4a4a4c']] : [[0, '#333a45'], [1, '#222a35']]); c.fillRect(x0, -160, x1 - x0, y1 + 160); for (let i = 0; i < n; i++) { const x = x0 + i * w; c.fillStyle = 'rgba(0,0,0,0.45)'; c.fillRect(x + w - 2, -160, 3, y1 + 160); c.fillStyle = 'rgba(255,255,255,0.07)'; c.fillRect(x + 1, -160, 2, y1 + 160); c.fillStyle = '#8d8a80'; c.beginPath(); c.roundRect(i % 2 ? x + 18 : x + w - 28, y1 - 62, 9, 40, 4); c.fill(); } c.fillStyle = 'rgba(0,0,0,0.5)'; c.fillRect(x0, y1 - 5, x1 - x0, 5); };
      cab(-70, 330, 96, 2); cab(1560, 1990, 96, 2);
      // 조리대와 그 위의 물건 (초점이 나간 뒤쪽)
      c.fillStyle = lg(c, 0, 344, 0, 400, [[0, '#77736b'], [0.2, '#55534f'], [1, '#2a2d33']]); c.fillRect(-70, 344, 2060, 100); c.fillStyle = 'rgba(255,226,180,0.35)'; c.fillRect(-70, 344, 1100, 2.5);
      const obj = (f) => { c.save(); f(); c.restore(); };
      obj(() => { soft(c, 130, 330, 150, 20, 10, 0.7); c.fillStyle = lg(c, 130, 0, 280, 0, [[0, '#8f3b30'], [0.45, '#d4604c'], [0.75, '#9c4034'], [1, '#5c241e']]); c.beginPath(); c.moveTo(146, 346); c.lineTo(136, 262); c.quadraticCurveTo(205, 214, 274, 262); c.lineTo(264, 346); c.closePath(); c.fill(); c.lineWidth = 11; c.strokeStyle = '#2b2422'; c.beginPath(); c.arc(205, 244, 50, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); c.lineWidth = 17; c.strokeStyle = '#a24435'; c.beginPath(); c.moveTo(266, 296); c.quadraticCurveTo(300, 286, 312, 256); c.stroke(); });   // 주전자
      obj(() => { [0, 1, 2].forEach((i) => { const x = 372 + i * 52; c.fillStyle = lg(c, x, 0, x + 42, 0, [[0, '#59513f'], [0.4, '#b59c6b'], [1, '#4d432f']]); c.beginPath(); c.roundRect(x, 278 - i * 8, 42, 68 + i * 8, 6); c.fill(); c.fillStyle = '#2a2520'; c.fillRect(x + 3, 268 - i * 8, 36, 13); }); });   // 양념 통
      obj(() => { for (let i = 0; i < 6; i++) { const x = 1290 + i * 27; c.fillStyle = lg(c, x, 0, x + 40, 0, [[0, '#c7ced6'], [0.4, '#eef2f5'], [1, '#6f7985']]); c.beginPath(); c.ellipse(x + 20, 302, 13, 44, 0.12, 0, TAU); c.fill(); } c.fillStyle = '#6b747f'; c.fillRect(1276, 332, 196, 8); });   // 접시 꽂이
      obj(() => { c.fillStyle = lg(c, 1600, 0, 1990, 0, [[0, '#8f98a3'], [0.08, '#bfc7d0'], [0.4, '#99a3ae'], [1, '#5a636f']]); c.beginPath(); c.roundRect(1604, 120, 420, 420, 14); c.fill(); c.fillStyle = 'rgba(0,0,0,0.35)'; c.fillRect(1604, 236, 420, 4); c.fillStyle = '#4b545f'; c.beginPath(); c.roundRect(1626, 262, 11, 96, 5); c.fill();
        [[1700, 268, '#f0e8d4', -0.05], [1792, 282, '#ffe066', 0.06]].forEach(([x, y, col, r]) => { c.save(); c.translate(x, y); c.rotate(r); c.fillStyle = 'rgba(0,0,0,0.3)'; c.fillRect(3, 4, 66, 74); c.fillStyle = col; c.fillRect(0, 0, 66, 74); c.fillStyle = 'rgba(60,40,20,0.3)'; [18, 32, 46].forEach((q) => c.fillRect(10, q, 44, 3)); c.fillStyle = '#d8453a'; c.beginPath(); c.arc(33, 5, 6, 0, TAU); c.fill(); c.restore(); }); });   // 냉장고와 붙인 쪽지
      c.globalCompositeOperation = 'soft-light'; c.fillStyle = rg(c, LAMP[0], LAMP[1] + 30, 0, 900, [[0, 'rgba(255,196,120,0.95)'], [0.4, 'rgba(255,184,104,0.40)'], [1, 'rgba(255,180,100,0)']]); c.fillRect(-70, -160, 2060, 640);
      c.globalCompositeOperation = 'screen'; c.fillStyle = rg(c, LAMP[0], LAMP[1] + 20, 0, 560, [[0, 'rgba(255,190,110,0.30)'], [1, 'rgba(255,190,110,0)']]); c.fillRect(-70, -160, 2060, 640);
      c.globalCompositeOperation = 'multiply'; c.fillStyle = lg(c, 900, 0, 1990, 0, [[0, 'rgba(255,255,255,1)'], [1, 'rgba(96,104,122,1)']]); c.fillRect(-70, -160, 2060, 640); c.globalCompositeOperation = 'source-over';
      g.filter = `blur(${3.2 * KS}px)`; g.drawImage(flatC, 0, 0); g.filter = 'none'; grain(g, 0, 0, 2060 * KS, 640 * KS, 0.15, 0.04);
    });
  }
  function kTable() {
    return M.cached('hp3-ktable', Math.ceil(2060 * KS), Math.ceil(680 * KS), (g) => {
      g.scale(KS, KS); g.translate(70, -370); const y0 = 402, y1 = 1050, r = M.rng(29), xe = (x, v) => 960 + (x - 960) * lerp(1, 1.5, v);
      const sh = lg(g, 0, 370, 0, 402, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.55)']]); g.fillStyle = sh; g.fillRect(-70, 370, 2060, 34);
      g.save(); g.beginPath(); g.moveTo(40, y0 + 10); g.quadraticCurveTo(44, y0, 60, y0); g.lineTo(1860, y0); g.quadraticCurveTo(1876, y0, 1880, y0 + 10); g.lineTo(2340, y1); g.lineTo(-420, y1); g.closePath(); g.clip();
      g.fillStyle = '#6d4a30'; g.fillRect(-70, y0, 2060, 660);
      for (let i = 0; i < 5; i++) { const v0 = Math.pow(i / 5, 1.35), v1 = Math.pow((i + 1) / 5, 1.35), ya = lerp(y0, y1, v0), yb = lerp(y0, y1, v1), d = (r() - 0.5) * 26; g.fillStyle = `rgb(${118 + d},${81 + d * 0.8},${52 + d * 0.6})`; g.fillRect(-70, ya, 2060, yb - ya);   // 널빤지 다섯 장
        for (let j = 0; j < 80; j++) { const v = r(), y = lerp(ya + 3, yb - 2, v), dk = r() < 0.62; g.strokeStyle = dk ? `rgba(44,24,10,${0.05 + r() * 0.16})` : `rgba(226,176,120,${0.04 + r() * 0.10})`; g.lineWidth = (0.8 + r() * 2.6) * lerp(0.6, 1.5, v0); let x = -70 + r() * 1700; g.beginPath(); g.moveTo(x, y); const n = 5 + r() * 10, am = (1 + r() * 5) * lerp(0.5, 1.5, v0); for (let q = 0; q < n; q++) { x += 60 + r() * 90; g.lineTo(x, y + Math.sin(x * 0.006 + i * 2 + j) * am); } g.stroke(); }
        if (i) { g.fillStyle = 'rgba(20,10,4,0.62)'; g.fillRect(-70, ya - 1, 2060, 2.6 * lerp(0.7, 1.4, v0)); g.fillStyle = 'rgba(255,214,160,0.16)'; g.fillRect(-70, ya + 2, 2060, 1.6); } }
      grain(g, -70, y0, 2060, 660, 0.24, 0.2);
      g.globalCompositeOperation = 'soft-light'; g.save(); g.translate(900, 610); g.scale(1, 0.46); g.fillStyle = rg(g, 0, 0, 60, 1050, [[0, 'rgba(255,220,160,0.85)'], [0.45, 'rgba(255,200,130,0.35)'], [1, 'rgba(255,190,110,0)']]); g.fillRect(-1300, -1300, 2700, 2700); g.restore();
      g.globalCompositeOperation = 'multiply'; g.save(); g.translate(900, 610); g.scale(1, 0.5); g.fillStyle = rg(g, 0, 0, 380, 1260, [[0, 'rgba(255,255,255,1)'], [0.5, 'rgba(150,140,140,1)'], [1, 'rgba(44,44,58,1)']]); g.fillRect(-1300, -1300, 2700, 2700); g.restore(); g.globalCompositeOperation = 'source-over';
      g.fillStyle = 'rgba(255,226,180,0.42)'; g.fillRect(40, y0, 1840, 2.4); g.fillStyle = lg(g, 700, 0, 1220, 0, [[0, 'rgba(160,190,230,0)'], [0.5, 'rgba(160,190,230,0.13)'], [1, 'rgba(160,190,230,0)']]); g.fillRect(660, y0 + 2, 600, 120); g.restore(); void xe;
    });
  }
  function kView(img) {                                               // 창밖 사진 (불빛 쪽을 잘라 밝힘) + 반짝일 자리 고르기
    const S = 1.6, w = Math.ceil(WIN[2] * S), h = Math.ceil(WIN[3] * S);
    return M.cached('hp3-kview', w, h, (g, c) => { const sw = img.width * 0.60, sh = sw * h / w; g.filter = 'brightness(1.75) contrast(1.04) saturate(1.15)'; g.drawImage(img, img.width * 0.015, img.height * 0.535 - sh * 0.56, sw, sh, 0, 0, w, h); g.filter = 'none';
      g.globalCompositeOperation = 'screen'; g.fillStyle = lg(g, 0, 0, 0, h * 0.6, [[0, 'rgba(24,36,62,0.65)'], [1, 'rgba(52,54,66,0.5)']]); g.fillRect(0, 0, w, h * 0.56); g.globalCompositeOperation = 'source-over';
      c.pts = []; try { const d = g.getImageData(0, 0, w, h).data, r = M.rng(8); for (let i = 0; i < 9000 && c.pts.length < 46; i++) { const x = Math.floor(r() * w), y = Math.floor(h * 0.36 + r() * h * 0.2), q = (y * w + x) * 4; if (d[q] + d[q + 1] + d[q + 2] > 520) c.pts.push([x / S, y / S, d[q], d[q + 1], d[q + 2], r() * 9, 0.5 + r() * 1.4]); } } catch (e) { c.pts = []; } });
  }
  function curtain(ctx, x, y, w, h, t, sd) {                          // 얇은 커튼: 아래로 갈수록 크게 흔들림
    const im = M.cached('hp3-curtain', 220, 760, (g) => { g.scale(2, 2); for (let i = 0; i < 110; i++) { const v = 0.5 + 0.5 * Math.sin(i * 0.36 + Math.sin(i * 0.11) * 1.6); g.fillStyle = `rgb(${Math.round(lerp(86, 176, v))},${Math.round(lerp(82, 164, v))},${Math.round(lerp(78, 146, v))})`; g.fillRect(i, 0, 1.4, 380); } g.fillStyle = lg(g, 0, 0, 0, 380, [[0, 'rgba(10,12,18,0.4)'], [0.3, 'rgba(10,12,18,0.12)'], [1, 'rgba(10,12,18,0.35)']]); g.fillRect(0, 0, 110, 380); grain(g, 0, 0, 110, 380, 0.3, 0.1); });
    ctx.save(); ctx.globalAlpha *= 0.94; const n = 26, sway = Math.sin(t * 0.62 + sd) * 9 + Math.sin(t * 0.37 + sd * 2) * 5; soft(ctx, x + 6, y + 12, w, h - 10, 14, 0.4);
    for (let i = 0; i < n; i++) { const v = i / n, dx = sway * v * v + Math.sin(t * 0.9 + v * 4 + sd) * 2.4 * v, ww = w * (1 + 0.04 * Math.sin(t * 0.5 + v * 3)); ctx.drawImage(im, 0, v * 760, 220, 760 / n + 1, x + dx, y + v * h, ww, h / n + 0.8); } ctx.restore();
  }
  RAW('hp_kitchen', (ctx, it, k, age, info) => {
    const t = info.t, T = (v) => at(info, v); ctx.save(); ctx.translate(-960, -440); const [wx, wy, ww, wh] = WIN;
    ctx.drawImage(kWall(), -70, -160, 2060, 640);
    // 창: 진짜 사진. 물결은 줄마다 조금씩, 불빛은 저마다 깜박임
    const img = X.imgs[it.img || 'hp_cm_hangang_night.jpg'] || X.imgs[String(it.img || 'hp_cm_hangang_night').replace(/\.jpg$/, '')];
    ctx.save(); ctx.beginPath(); ctx.rect(wx, wy, ww, wh); ctx.clip(); ctx.fillStyle = '#0a0f18'; ctx.fillRect(wx, wy, ww, wh);
    if (img && img.width) { const v = kView(img), S = v.width / ww, hz = 0.575; ctx.drawImage(v, wx, wy, ww, wh); const n = 30, y0 = hz * wh; for (let i = 0; i < n; i++) { const q = i / n, yy = y0 + (wh - y0) * q, hh = (wh - y0) / n + 0.6, dx = Math.sin(t * 1.7 + i * 1.9) * (0.5 + 2.6 * q) + Math.sin(t * 0.8 + i * 0.7) * 1.2 * q; ctx.drawImage(v, 0, yy * S, v.width, hh * S, wx + dx - 2, wy + yy, ww + 4, hh); }
      ctx.save(); ctx.globalCompositeOperation = 'screen'; v.pts.forEach(([x, y, r, g, b, ph, sp]) => { const a = 0.5 + 0.5 * Math.sin(t * sp + ph), R = 5 + 3 * a; ctx.fillStyle = rg(ctx, wx + x, wy + y, 0, R, [[0, `rgba(${r},${g},${b},${0.55 * a})`], [1, `rgba(${r},${g},${b},0)`]]); ctx.fillRect(wx + x - R, wy + y - R, R * 2, R * 2); });
      [[0, 1], [7, -1], [13, 1], [19, -1]].forEach(([o, s], j) => { const u = ((t * 0.045 + o * 0.137) % 1), px = wx + (s > 0 ? u : 1 - u) * ww, py = wy + wh * (0.553 + j * 0.003), c = s > 0 ? '255,232,190' : '255,92,70'; ctx.fillStyle = rg(ctx, px, py, 0, 6, [[0, `rgba(${c},0.9)`], [1, `rgba(${c},0)`]]); ctx.fillRect(px - 6, py - 6, 12, 12); }); ctx.restore(); }   // 강변길 차 불빛
    let dk = 0; (it.dim || []).forEach(([c, v]) => { dk = lerp(dk, v, E.inOutSine(seg(age, T(c), T(c) + 1.2))); }); if (dk) { ctx.fillStyle = `rgba(5,8,14,${dk})`; ctx.fillRect(wx, wy, ww, wh); }
    ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = rg(ctx, wx + 118, wy + 92, 4, 130, [[0, 'rgba(255,205,130,0.34)'], [0.16, 'rgba(255,190,110,0.14)'], [1, 'rgba(255,190,110,0)']]); ctx.fillRect(wx, wy, ww, wh); ctx.fillStyle = lg(ctx, wx, wy, wx + ww * 0.7, wy + wh, [[0, 'rgba(180,205,240,0.10)'], [0.4, 'rgba(180,205,240,0)'], [0.52, 'rgba(180,205,240,0.06)'], [0.6, 'rgba(180,205,240,0)']]); ctx.fillRect(wx, wy, ww, wh); ctx.restore();
    X.screen(ctx, wx, wy, wx + ww, wy + wh); M.recLocal(ctx, wx, wy, wx + ww, wy + wh, { k: 'm', t: 'nx_cine' });
    const fr = M.cached('hp3-kframe', Math.ceil(700 * KS), Math.ceil(420 * KS), (g) => { g.scale(KS, KS); g.translate(80, 40); const [W, H] = [ww, wh], b = 20; g.save(); g.shadowColor = 'rgba(0,0,0,0.6)'; g.shadowBlur = 24; g.fillStyle = '#3a4049'; g.fillRect(-b, -b, W + 2 * b, b); g.fillRect(-b, H, W + 2 * b, b); g.fillRect(-b, 0, b, H); g.fillRect(W, 0, b, H); g.restore();
      const al = (x, y, w, h, v) => { g.fillStyle = v ? lg(g, x, 0, x + w, 0, [[0, '#8b8a86'], [0.3, '#c9c3b6'], [0.7, '#8a8b8d'], [1, '#4b515b']]) : lg(g, 0, y, 0, y + h, [[0, '#b9b4a8'], [0.4, '#8d8f92'], [1, '#474e59']]); g.fillRect(x, y, w, h); }; al(-b, -b, W + 2 * b, b, 0); al(-b, H, W + 2 * b, b, 0); al(-b, 0, b, H, 1); al(W, 0, b, H, 1); al(W / 2 - 9, 0, 18, H, 1); g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(W / 2 + 9, 0, 5, H); g.fillRect(0, 0, W, 4); g.fillStyle = '#2b3038'; g.beginPath(); g.roundRect(W / 2 - 5, H * 0.5, 10, 34, 4); g.fill();
      g.fillStyle = lg(g, 0, H + b, 0, H + b + 16, [[0, '#a29d92'], [1, '#55585e']]); g.fillRect(-b - 16, H + b, W + 2 * b + 32, 16); }); ctx.drawImage(fr, wx - 80, wy - 40, 700, 420);
    curtain(ctx, wx - 74, wy - 34, 104, wh + 84, t, 0.4); curtain(ctx, wx + ww - 30, wy - 34, 104, wh + 84, t, 2.3);
    { const im = M.cached('hp3-rod', 1600, 30, (g) => { g.fillStyle = lg(g, 0, 6, 0, 22, [[0, '#b5aea0'], [0.4, '#7c786f'], [1, '#35373c']]); g.beginPath(); g.roundRect(0, 6, 1600, 16, 8); g.fill(); }); ctx.drawImage(im, wx - 110, wy - 42, ww + 220, 15); }
    // 시계 (초침이 똑딱)
    { const [cx, cy, R] = CLK; soft(ctx, cx - R + 8, cy - R + 14, R * 2, R * 2, 18, 0.6); ctx.fillStyle = lg(ctx, cx - R, cy - R, cx + R, cy + R, [[0, '#c9b793'], [1, '#5c5242']]); ctx.beginPath(); ctx.arc(cx, cy, R + 7, 0, TAU); ctx.fill(); ctx.fillStyle = rg(ctx, cx - 20, cy - 22, 4, R * 1.6, [[0, '#f1e9d6'], [1, '#a59c89']]); ctx.beginPath(); ctx.arc(cx, cy, R, 0, TAU); ctx.fill();
      ctx.strokeStyle = '#2a2622'; for (let i = 0; i < 12; i++) { const a = i * TAU / 12; ctx.lineWidth = i % 3 ? 2 : 4; ctx.beginPath(); ctx.moveTo(cx + Math.sin(a) * R * 0.8, cy - Math.cos(a) * R * 0.8); ctx.lineTo(cx + Math.sin(a) * R * 0.92, cy - Math.cos(a) * R * 0.92); ctx.stroke(); }
      const hr = (it.clock || 10.35) + t / 3600, hand = (a, l, w, c, b = 0) => { ctx.strokeStyle = c; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(cx - Math.sin(a) * b, cy + Math.cos(a) * b); ctx.lineTo(cx + Math.sin(a) * l, cy - Math.cos(a) * l); ctx.stroke(); }; hand(hr / 12 * TAU, R * 0.5, 6, '#2a2622'); hand((hr % 1) * TAU, R * 0.74, 4.2, '#2a2622');
      const s = Math.floor(t), f = t - s; hand((s + Math.min(1, f / 0.09) + (f < 0.3 ? 0.25 * Math.exp(-f * 16) * Math.sin(f * 60) : 0)) / 60 * TAU, R * 0.84, 2, RED, 12); ctx.fillStyle = '#2a2622'; ctx.beginPath(); ctx.arc(cx, cy, 4.5, 0, TAU); ctx.fill(); ctx.lineCap = 'butt'; }
    ctx.drawImage(kTable(), -70, 370, 2060, 680);
    // 매단 등 (아주 조금 흔들림) + 식탁에 번지는 빛
    { const sw = Math.sin(t * 0.7) * 0.012, [lx, ly] = LAMP, br = 0.94 + 0.06 * Math.sin(t * 1.3) * Math.sin(t * 0.53); ctx.save(); ctx.translate(lx, -160); ctx.rotate(sw); ctx.translate(-lx, 160); ctx.strokeStyle = '#12161c'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(lx, -170); ctx.lineTo(lx, ly - 70); ctx.stroke();
      ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = rg(ctx, lx, ly + 14, 6, 330, [[0, `rgba(255,214,150,${0.62 * br})`], [0.22, `rgba(255,190,110,${0.24 * br})`], [1, 'rgba(255,180,100,0)']]); ctx.fillRect(lx - 330, ly - 316, 660, 660); ctx.restore();
      ctx.fillStyle = lg(ctx, lx - 92, 0, lx + 92, 0, [[0, '#27323c'], [0.3, '#5d7480'], [0.5, '#8aa0aa'], [0.7, '#48606c'], [1, '#1c252d']]); ctx.beginPath(); ctx.moveTo(lx - 16, ly - 76); ctx.lineTo(lx + 16, ly - 76); ctx.quadraticCurveTo(lx + 30, ly - 40, lx + 92, ly); ctx.lineTo(lx - 92, ly); ctx.quadraticCurveTo(lx - 30, ly - 40, lx - 16, ly - 76); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#ffe9bd'; ctx.beginPath(); ctx.ellipse(lx, ly + 1, 88, 10, 0, 0, TAU); ctx.fill(); ctx.fillStyle = '#fff8e6'; ctx.beginPath(); ctx.ellipse(lx, ly + 3, 40, 6, 0, 0, TAU); ctx.fill(); ctx.restore(); }
    if (it.mug !== false) { const mx = 232, my = 560, im = M.cached('hp3-mug', 400, 400, (g) => { g.scale(2, 2); g.translate(20, 30); soft(g, 4, 104, 110, 22, 12, 0.7); g.strokeStyle = '#7d8a92'; g.lineWidth = 13; g.beginPath(); g.ellipse(110, 62, 24, 27, 0, 0, TAU); g.stroke(); g.fillStyle = lg(g, 0, 0, 108, 0, [[0, '#5d6a73'], [0.3, '#d8dcd9'], [0.6, '#a9b2b6'], [1, '#4a555e']]); g.beginPath(); g.moveTo(0, 14); g.lineTo(5, 106); g.quadraticCurveTo(54, 132, 103, 106); g.lineTo(108, 14); g.closePath(); g.fill(); g.fillStyle = '#e6e3d8'; g.beginPath(); g.ellipse(54, 14, 54, 15, 0, 0, TAU); g.fill(); g.fillStyle = '#3a2416'; g.beginPath(); g.ellipse(54, 16, 47, 11, 0, 0, TAU); g.fill(); });
      ctx.drawImage(im, mx - 84, my - 116, 200, 200); ctx.save(); ctx.globalCompositeOperation = 'screen'; for (let i = 0; i < 9; i++) { const q = ((t * 0.16 + i / 9) % 1), px = mx - 10 + Math.sin(q * 5 + i + t * 0.3) * 16 * q, py = my - 96 - q * 170, R = 16 + q * 38, a = 0.13 * Math.sin(q * Math.PI); ctx.fillStyle = rg(ctx, px, py, 0, R, [[0, `rgba(230,224,214,${a})`], [1, 'rgba(230,224,214,0)']]); ctx.fillRect(px - R, py - R, R * 2, R * 2); } ctx.restore(); }   // 식어 가는 찻잔의 김
    ctx.fillStyle = rg(ctx, 930, 420, 560, 1330, [[0, 'rgba(4,6,11,0)'], [1, 'rgba(4,6,11,0.72)']]); ctx.fillRect(-80, -170, 2080, 1230);
    ctx.restore();
  });

  // ------------------------------------------------------------------ 화면 속으로(portal·unportal) 넘김의 끝에 검은 테가 비치지 않게 (이 편 = 판 hpnight 만)
  // paper.js 의 portal() 은 바깥 그림이 다 옅어진 뒤에도 안쪽 그림 상자 R 이 화면보다 조금 작아, 0.2~0.3초쯤 까만 테가 보임 → 안쪽 그림만 화면 가운데 기준으로 살짝 키워 R 이 늘 화면을 덮게 함 (끝으로 갈수록 1배로 돌아감).
  const PS = M.scenes.paper;
  if (PS && !PS.hpEdge) {
    const init0 = PS.init, frame0 = PS.frame; let D = null; PS.hpEdge = true;
    PS.init = (d) => { D = d; return init0(d); };
    PS.frame = (ctx, t) => {
      const B = D && D.beats; if (!B || !X.L.mint) return frame0(ctx, t);
      let i = 0; while (i + 1 < B.length && t >= B[i + 1].t0) i++;
      const b = B[i], tr = b.vis.trans, P = X.L.P, k = (t - b.t0) / (b.vis.trDur || 1.3);
      if (!i || b.vis.theme !== 'hpnight' || (tr !== 'portal' && tr !== 'unportal') || b.gs !== b.t0 || k >= 1) return frame0(ctx, t);
      const e = E.inOutCubic(clamp(tr === 'portal' ? k : 1 - k)), g = E.inOutSine(seg(e, 0.66, 0.86)); if (g <= 0) return frame0(ctx, t);
      const own = ['rect', 'strokeRect', 'fillRect'].map((m) => [m, Object.prototype.hasOwnProperty.call(ctx, m) ? ctx[m] : null, ctx[m]]), back = (m) => { const o = own.find((q) => q[0] === m); if (o[1]) ctx[m] = o[1]; else delete ctx[m]; }, call = (m, a) => own.find((q) => q[0] === m)[2].apply(ctx, a);
      const cx = P.w / 2, cy = P.h / 2; let n = 0;
      ctx.rect = function (x, y, w, h) {                               // 첫 번째 = 판 전체 자르기, 두 번째 = portal 의 안쪽 그림 상자
        if (++n === 2) {
          back('rect'); const f = Math.max(1, cx / Math.max(1, cx - x), cx / Math.max(1, x + w - cx), cy / Math.max(1, cy - y), cy / Math.max(1, y + h - cy)) * 1.002, z = lerp(1, f, g);
          if (f < 1.6) { const mp = (a) => [cx + (a[0] - cx) * z, cy + (a[1] - cy) * z, a[2] * z, a[3] * z]; ctx.strokeRect = (...a) => { back('strokeRect'); call('strokeRect', mp(a)); ctx.fillRect = (...c) => { back('fillRect'); call('fillRect', mp(c)); }; }; ctx.translate(cx, cy); ctx.scale(z, z); ctx.translate(-cx, -cy); }   // 유리 테·반사도 같은 상자로
        }
        return call('rect', [x, y, w, h]);
      };
      try { return frame0(ctx, t); } finally { own.forEach(([m]) => back(m)); }
    };
  }
})();
