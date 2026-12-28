// 집값 편(housing) 전용 조각: hp_glass(중개소 유리창) · hp_sheet(시세 종이). 설계 = docs/편/housing/06_샷표.md 3절.
// 부르는 쪽은 파이썬 도우미 shorts/motion/eps/_hp_parts2.py (window · sheet · grid · beat_sheets) — 파라미터 뜻도 거기에.
//
//   hp_glass  부동산 유리창 앞에 선 눈 (x=960, y=440, 2040×1180). 겹 = 어두운 중개소 안(등불) → 거리 비침(좌우 뒤집힘, 카메라가 움직이면 덜 따라옴)
//             → 유리(빛줄기·먼지·지문·떼고 남은 테이프) → 문틀. 비친 영상은 빛이라 '더해서'(screen) 얹음 = 밝은 곳은 거리, 어두운 곳은 가게 안이 보임.
//   hp_sheet  유리에 테이프로 붙인 종이 한 장(또는 grid = 작은 종이 여러 장) + 둘레의 노란 쪽지.
//   시각 자리에는 초(그림 시작 기준) · cue 이름 · 'cue+0.3'/'cue-0.2' 를 다 씀. 조각이 나온 순간(0초)이거나 그 전이면 움직임 없이 다 된 그림.
//
//   다른 파일이 쓰는 것: X.hpCover(ctx, x0, y0, x1, y1) = 유리를 가린 상자를 알림(남은 가장 큰 네모만 진짜 영상으로 셈) ·
//                       X.hpNote(ctx, x, y, 크기, 돌림, 번호, 들림 0~1) = 노란 쪽지 한 장 · X.hpAmb() = 지금 유리창의 어두움(0~1)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, ease = M.ease, TAU = Math.PI * 2;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); X.SELF[name] = self; };
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = M.lerp;
  const INK = '#1d1712', RED = '#d8453a', PAPER = '#f4ecd8', NOTE = '#ffe066', WARM = '255,208,138';
  const PEN = '"NanumPen", "Gaegu", cursive';
  const FW = 2040, FH = 1180, VW = 1960, VH = 898;                    // 덮는 크기 · 샷표 자르기 값이 기준으로 삼은 화면(1960×898)

  // ---------------------------------------------------------------- 시각 (cue·초·'cue+0.3')
  const OWNER = new WeakMap();
  function owner(it) {                                                // 이 조각이 든 비트 (cue 이름이 진짜 있는지 보려고)
    if (OWNER.has(it)) return OWNER.get(it);
    const b = (X.S.B || []).find((q) => (q.vis.items || []).includes(it)) || null; OWNER.set(it, b); return b;
  }
  const SEEN = new Set();
  function timer(it, age, info) {
    const c0 = it.cont === true ? 30 : 0;                             // cont = 앞 그림에서 이어지는 같은 조각 (엔진이 나이를 30초 밀어 둠)
    const at = (v) => {
      if (v == null) return Infinity;
      if (typeof v === 'number') return info.at(v);
      const b = owner(it), has = (n) => !b || (b.vis.at && b.vis.at[n] != null);
      let n = v, d = 0;
      if (!has(n)) { const m = /^(.+?)([+-]\d+(?:\.\d+)?)$/.exec(v); if (m) { n = m[1]; d = +m[2]; } }
      if (!has(n) && !SEEN.has(it.type + n)) { SEEN.add(it.type + n); console.error(`${it.type}: 모르는 cue '${v}' (비트 cue 표에 없음)`); }
      return info.at(n) + d;
    };
    const since = (v) => (at(v) - c0 <= 0.02 ? 1e6 : age - at(v));    // 그 순간부터 흐른 초 (처음부터 된 일 = 아주 오래전)
    return { T: age - c0, at, since, k: (v, d) => seg(since(v), 0, d) };
  }

  // ---------------------------------------------------------------- 유리를 가린 자리 (진짜 영상 넓이를 정직하게)
  function boxOf(ctx, x0, y0, x1, y1) {
    const m = ctx.getTransform(), q = [[x0, y0], [x1, y0], [x0, y1], [x1, y1]].map(([x, y]) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f]);
    const xs = q.map((v) => v[0]), ys = q.map((v) => v[1]);
    return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)].map(Math.round);
  }
  const area = (b) => Math.max(0, b[2] - b[0]) * Math.max(0, b[3] - b[1]);
  X.hpCover = (ctx, x0, y0, x1, y1) => {                              // 남은 네모들을 이 상자로 쪼개고 가장 큰 것을 유리의 기록 상자로
    const G = X.HPG; if (!M.RECA || !G || G.t !== X.S.t || !G.rec || ctx.globalAlpha <= 0.3) return;
    const c = boxOf(ctx, x0, y0, x1, y1), out = [];
    G.free.forEach((f) => {
      if (c[2] <= f[0] || c[0] >= f[2] || c[3] <= f[1] || c[1] >= f[3]) { out.push(f); return; }
      [[f[0], f[1], c[0], f[3]], [c[2], f[1], f[2], f[3]], [f[0], f[1], f[2], c[1]], [f[0], c[3], f[2], f[3]]].forEach((q) => { if (area(q) > 9000) out.push(q); });
    });
    G.free = out.filter((a, i) => !out.some((b, j) => i !== j && b[0] <= a[0] && b[1] <= a[1] && b[2] >= a[2] && b[3] >= a[3] && (area(b) > area(a) || j < i))).slice(0, 80);
    G.rec.b = G.free.reduce((a, b) => (area(b) > area(a) ? b : a), [0, 0, 1, 1]);
  };
  X.hpAmb = () => (X.HPG && X.HPG.t === X.S.t ? X.HPG.dim : 0);

  // ================================================================ hp_glass
  // 중개소 안 (한 번 그려 흐려 둔 그림, 반 크기). room: 0 천장 등 두 줄 · 1 매달린 등과 선반 · 2 액자와 갓등 · 3 불 꺼진 가게(비상등)
  function interior(room) {
    return M.cached('hp-room-' + room, FW / 2, FH / 2, (c) => {
      const W = FW / 2, H = FH / 2, r = M.rng(211 + room * 17);
      const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#111824'); g.addColorStop(0.62, '#18212e'); g.addColorStop(1, '#0b1018');
      c.fillStyle = g; c.fillRect(0, 0, W, H);
      const s = M.canvas(W, H), k = s.getContext('2d');
      const box = (x, y, w, h, col) => { k.fillStyle = col; k.fillRect(x, y, w, h); };
      const glow = (x, y, R, a, col = WARM) => { const q = k.createRadialGradient(x, y, 2, x, y, R); q.addColorStop(0, `rgba(${col},${a})`); q.addColorStop(1, `rgba(${col},0)`); k.fillStyle = q; k.fillRect(x - R, y - R, R * 2, R * 2); };
      box(150, 150, 720, 260, '#1d2736'); box(150, 404, 720, 8, '#0c121b');                                       // 안쪽 벽
      if (room === 0) {
        [[0, 0.55], [1, 0.8], [2, 1.2]].forEach(([i, s]) => [-1, 0, 1].forEach((q) => {          // 천장 네모 등 아홉 개 (안쪽으로 갈수록 작아짐)
          const cx = 500 + q * 300 * s, y = 176 - i * 20 - i * i * 24, hw = 78 * s, hh = 9 * s * s, sk = q * 26 * s; k.fillStyle = `rgba(255,226,178,${0.62 + i * 0.14})`;
          k.beginPath(); k.moveTo(cx - hw - sk * 0.4, y - hh); k.lineTo(cx + hw - sk * 0.4, y - hh); k.lineTo(cx + hw * 1.12 + sk * 0.6, y + hh); k.lineTo(cx - hw * 1.12 + sk * 0.6, y + hh); k.fill(); glow(cx, y, 120 * s, 0.13);
        }));
        box(610, 330, 250, 150, '#0e141d'); box(650, 262, 108, 72, '#26384b'); glow(704, 298, 110, 0.4, '150,190,230');   // 책상·모니터
      } else if (room === 1) {
        [330, 560, 790].forEach((x) => { box(x - 1, 0, 2, 96, '#05080d'); k.fillStyle = `rgba(${WARM},1)`; k.beginPath(); k.ellipse(x, 108, 27, 9, 0, 0, TAU); k.fill(); k.fillStyle = '#05080d'; k.beginPath(); k.moveTo(x - 9, 78); k.lineTo(x + 9, 78); k.lineTo(x + 34, 106); k.quadraticCurveTo(x, 98, x - 34, 106); k.fill(); glow(x, 116, 170, 0.34); });
        for (let y = 0; y < 3; y++) { box(170, 226 + y * 62, 240, 6, '#0a0f17'); for (let x = 176; x < 400;) { const w = 7 + r() * 13, h = 30 + r() * 20; box(x, 226 + y * 62 - h, w - 2, h, ['#2c3a4b', '#3d352c', '#454238', '#253240'][Math.floor(r() * 4)]); x += w; } }
        box(560, 360, 330, 130, '#0d131c');
      } else if (room === 2) {
        [[210, 150, 108, 78], [342, 138, 84, 104], [452, 156, 116, 74]].forEach(([x, y, w, h]) => { box(x, y, w, h, '#0a0f17'); box(x + 6, y + 6, w - 12, h - 12, '#29323d'); box(x + 16, y + 15, w - 32, h - 30, '#38424d'); });   // 벽에 건 액자 셋 (글자 없음)
        k.fillStyle = 'rgba(255,222,168,1)'; k.beginPath(); k.moveTo(690, 262); k.lineTo(742, 262); k.lineTo(766, 306); k.lineTo(666, 306); k.fill(); box(713, 306, 5, 66, '#05080d'); glow(716, 304, 150, 0.36); box(560, 372, 330, 130, '#0d131c');   // 책상 위 갓등
      } else {
        glow(770, 150, 90, 0.75, '120,235,170'); box(744, 138, 54, 22, 'rgba(150,245,190,0.95)'); glow(220, 420, 260, 0.13);
        box(180, 340, 300, 150, '#0a0f17'); box(230, 268, 92, 62, '#141d29');
      }
      k.fillStyle = '#070b11'; k.beginPath(); k.ellipse(930, 470, 60, 130, 0, 0, TAU); k.fill();                    // 큰 화분 그림자
      for (let i = 0; i < 9; i++) { k.save(); k.translate(930, 400); k.rotate(-1.3 + i * 0.32); k.beginPath(); k.ellipse(0, -80, 13, 84, 0, 0, TAU); k.fill(); k.restore(); }
      c.filter = `blur(${room < 3 ? 2.6 : 4}px)`; c.drawImage(s, 0, 0); c.filter = 'none';
    });
  }
  // 유리 겉: 먼지 점 · 지문 · 닦은 자국 · 마른 물방울 · 떼고 남은 테이프 (한 번만 그림)
  function dirt(sd) {
    return M.cached('hp-dirt-' + sd, FW, FH, (c) => {
      const r = M.rng(97 + sd * 31); c.lineCap = 'round';
      c.save(); c.filter = 'blur(14px)';
      for (let i = 0; i < 7; i++) {                                    // 걸레로 닦은 둥근 자국
        const x = r() * FW, y = r() * FH, R = 120 + r() * 260, a0 = r() * TAU; c.strokeStyle = `rgba(210,225,245,${0.05 + r() * 0.05})`; c.lineWidth = 26 + r() * 46;
        c.beginPath(); c.arc(x, y, R, a0, a0 + 1.1 + r() * 1.2); c.stroke();
      }
      c.restore();
      for (let i = 0; i < 1500; i++) { c.fillStyle = `rgba(235,240,250,${0.05 + r() * r() * 0.34})`; const s = 0.7 + r() * 1.7; c.fillRect(r() * FW, r() * FH, s, s); }
      for (let i = 0; i < 46; i++) { const x = r() * FW, y = r() * FH, R = 3 + r() * 8; c.strokeStyle = `rgba(230,238,250,${0.08 + r() * 0.12})`; c.lineWidth = 1.2; c.beginPath(); c.arc(x, y, R, 0, TAU); c.stroke(); }
      for (let q = 0; q < 3; q++) {                                    // 지문 세 무더기 (손가락 네 개씩)
        const bx = 200 + r() * (FW - 400), by = FH * 0.45 + r() * FH * 0.35, rt = -0.4 + r() * 0.8;
        for (let f = 0; f < 4; f++) { c.save(); c.translate(bx + f * 54, by - [0, 26, 22, -8][f]); c.rotate(rt + (f - 1.5) * 0.1); c.lineWidth = 1.5;
          for (let e = 1; e < 10; e++) for (let g = 0; g < 3; g++) { const a0 = g * TAU / 3 + r() * 0.9; c.strokeStyle = `rgba(232,240,252,${(0.15 - e * 0.008) * (0.4 + r() * 0.6)})`; c.beginPath(); c.ellipse((r() - 0.5) * 1.2, e < 5 ? 0 : 4, e * 2.4, e * 3.4, 0, a0, a0 + 1.1 + r() * 0.9); c.stroke(); } c.restore(); }   // 끊긴 결
      }
      for (let i = 0; i < 4; i++) { c.save(); c.translate(260 + r() * (FW - 520), 190 + r() * (FH - 420)); c.rotate(-0.5 + r()); c.fillStyle = 'rgba(236,232,214,0.2)'; c.fillRect(-24, -11, 48, 22); c.fillStyle = 'rgba(255,255,255,0.12)'; c.fillRect(-24, -11, 48, 3); c.restore(); }
    });
  }
  function streakTex() {                                              // 비스듬한 빛줄기 두 가닥 (천천히 옆으로 흐름)
    return M.cached('hp-streak', 700, 300, (c) => {
      const g = c.createLinearGradient(0, 0, 700, 0);
      [[0, 0], [0.12, 0], [0.2, 0.8], [0.3, 0.9], [0.36, 0.05], [0.44, 0], [0.47, 0.45], [0.52, 0.5], [0.55, 0], [1, 0]].forEach(([p, a]) => g.addColorStop(p, `rgba(226,238,255,${a})`));
      c.fillStyle = g; c.fillRect(0, 0, 700, 300);
      const v = c.createLinearGradient(0, 0, 0, 300); v.addColorStop(0, 'rgba(0,0,0,1)'); v.addColorStop(0.55, 'rgba(0,0,0,0.62)'); v.addColorStop(1, 'rgba(0,0,0,0.1)');
      c.globalCompositeOperation = 'destination-in'; c.fillStyle = v; c.fillRect(0, 0, 700, 300);
    });
  }
  function vigTex() {
    return M.cached('hp-vig', FW / 4, FH / 4, (c) => {
      const w = FW / 4, h = FH / 4, g = c.createRadialGradient(w / 2, h * 0.46, h * 0.34, w / 2, h / 2, w * 0.62);
      g.addColorStop(0, 'rgba(4,7,13,0)'); g.addColorStop(1, 'rgba(4,7,13,0.68)'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    });
  }
  // 문틀: 어두운 알루미늄 새시 (세로 한 줄). 가운데 줄 = 양쪽 유리를 무는 고무 + 턱 + 가는 빛
  function sashTex(w, len) {
    return M.cached(`hp-sash-${w}`, w + 60, len, (c) => {
      const x = 30, r = M.rng(71); let g = c.createLinearGradient(0, 0, 30, 0); g.addColorStop(0, 'rgba(3,5,9,0)'); g.addColorStop(1, 'rgba(3,5,9,0.62)'); c.fillStyle = g; c.fillRect(0, 0, 30, len);
      g = c.createLinearGradient(x + w, 0, x + w + 30, 0); g.addColorStop(0, 'rgba(3,5,9,0.62)'); g.addColorStop(1, 'rgba(3,5,9,0)'); c.fillStyle = g; c.fillRect(x + w, 0, 30, len);
      g = c.createLinearGradient(x, 0, x + w, 0);
      [[0, '#06090e'], [0.09, '#0a0e14'], [0.1, '#3b444f'], [0.17, '#5d6873'], [0.2, '#39424d'], [0.48, '#2a323c'], [0.5, '#141a21'], [0.54, '#313a45'], [0.8, '#262d36'], [0.88, '#434d58'], [0.9, '#0a0e14'], [1, '#05080c']].forEach(([p, q]) => g.addColorStop(p, q));
      c.fillStyle = g; c.fillRect(x, 0, w, len);
      for (let i = 0; i < 260; i++) { c.fillStyle = `rgba(${r() < 0.5 ? '255,255,255' : '0,0,0'},${r() * 0.05})`; c.fillRect(x + 6 + r() * (w - 12), r() * len, 1, 20 + r() * 160); }
    });
  }
  let TMP = null, OUT = null; const TOP = {};
  const RW = FW / 2, RH = FH / 2;
  const keyed = (v, t, d0) => {                                       // 자르는 자리: 수 하나 또는 {t0, dt, v: [...]} (카메라가 흔들려도 건물을 따라감)
    if (v == null) return d0; if (typeof v === 'number') return v;
    const q = clamp((t - v.t0) / v.dt, 0, v.v.length - 1), i = Math.min(v.v.length - 2, Math.floor(q)); return clamp(lerp(v.v[i], v.v[i + 1], q - i));
  };
  let SPOT = null;
  function veil(c, im, h, t, X0, Y0, w, hh) {                          // 읽히면 안 되는 간판 자리를 제 색으로 뭉갬. h = {t0, dt, p: [[x,y]…] 가운데(원본 비율), w: [처음,끝], h: [처음,끝]}
    const q = (t - h.t0) / h.dt; if (q < -4 || q > h.p.length + 3) return;
    const k = clamp(q, 0, h.p.length - 1), i = Math.min(h.p.length - 2, Math.floor(k)), f = k - i, u = k / (h.p.length - 1), bw = lerp(h.w[0], h.w[1], u), bh = lerp(h.h[0], h.h[1], u);
    const cx = lerp(h.p[i][0], h.p[i + 1][0], f), cy = lerp(h.p[i][1], h.p[i + 1][1], f), iw = im.width, ih = im.height;
    if (!SPOT) SPOT = M.canvas(3, 4); const g = SPOT.getContext('2d'); g.drawImage(im, clamp(cx - bw / 2) * iw, clamp(cy - bh / 2) * ih, bw * iw, bh * ih, 0, 0, 3, 4);
    c.drawImage(SPOT, X0 + (cx - bw / 2) * w, Y0 + (cy - bh / 2) * hh, bw * w, bh * hh);
  }
  function putFrame(o, sg, srcT, a, blend, grade) {                          // 한 구간의 지금 장면을 비침 판(반 크기)에: 샷표 자르기 값(1960×898 기준)을 지키고 그 밖까지 넓혀 그림
    const cl = X.clips && X.clips[sg[0]]; if (!cl) return false;
    const f = clamp((sg[1] + srcT) * cl.fps, 0, cl.n - 1), i = Math.floor(f), im = cl.get(i); if (!im || !im.width) return false;
    const iw = im.width, ih = im.height, z = sg[3] || 1, sw = iw / z, sh = sw * VH / VW, k = VW / sw;
    const st = sg[1] + srcT, X0 = -VW / 2 - (iw - sw) * keyed(sg[4], st, 0.5) * k, Y0 = -VH / 2 - (ih - sh) * keyed(sg[5], st, 0.5) * k, w = iw * k, h = ih * k;
    if (!TMP) TMP = M.canvas(RW, RH);
    const c = TMP.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.clearRect(0, 0, RW, RH); c.setTransform(-0.5, 0, 0, 0.5, RW / 2, RH / 2); c.imageSmoothingEnabled = true;   // 좌우 뒤집음
    const one = (q) => {
      c.drawImage(q, X0, Y0, w, h); if (sg[6]) veil(c, q, sg[6], st, X0, Y0, w, h);
      const up = Y0 + FH / 2 + 4, dn = FH / 2 - Y0 - h + 4;              // 사진 밖 위·아래는 거울처럼 되비춘 띠로 이음 (옆은 화면 밖이라 끝 줄만 늘임)
      if (up > 4) { c.save(); c.translate(0, Y0 + 1); c.scale(1, -1); c.drawImage(q, 0, 0, iw, up / k, X0, 0, w, up); c.restore(); }
      if (dn > 4) { c.save(); c.translate(0, Y0 + h - 1); c.scale(1, -1); c.drawImage(q, 0, ih - dn / k, iw, dn / k, X0, -dn, w, dn); c.restore(); }
      if (X0 > -FW / 2) c.drawImage(q, 0, 0, 2, ih, -FW / 2 - 4, Y0, X0 + FW / 2 + 5, h);
      if (X0 + w < FW / 2) c.drawImage(q, iw - 2, 0, 2, ih, X0 + w - 1, Y0, FW / 2 - X0 - w + 5, h);
    };
    one(im);
    const fr = f - i;                                                 // 느리게 틀 때 앞뒤 장면을 섞어 뚝뚝 끊기지 않게
    if (blend && fr > 0.06 && i + 1 < cl.n) { const n2 = cl.get(i + 1); if (n2 && n2.width) { c.globalAlpha = fr; one(n2); } }
    c.globalAlpha = 1; o.save(); o.filter = grade || 'saturate(0.95) brightness(0.9) contrast(1.12)'; o.globalAlpha *= a; o.drawImage(TMP, -FW / 2, -FH / 2, FW, FH); o.restore(); return true;
  }
  RAW('hp_glass', (ctx, it, k, age, info) => {
    const { T } = timer(it, age, info), P = X.L.P;
    if (it.alpha) ctx.globalAlpha /= it.alpha;                        // alpha = 비침의 진하기 (엔진이 조각 전체에 곱한 것을 되돌림)
    const A = it.alpha == null ? 0.8 : it.alpha, dim = clamp(Array.isArray(it.dim) ? it.dim.reduce((a, [t, v], i, q) => (T >= t ? (i + 1 < q.length ? lerp(v, q[i + 1][1], ease.inOutSine(seg(T, t, q[i + 1][0]))) : v) : i ? a : v), 0) : it.dim || 0), rate = it.rate || 1, sd = it.seed || 0, lamp = it.lamp == null ? 0.7 : it.lamp;
    const ga = ctx.globalAlpha, base = ctx.getTransform().inverse();
    // 유리 뒤의 모든 겹을 반 크기 판에서 합친 뒤 한 번만 크게 올림 (빠르고, 살짝 흐려 종이보다 뒤에 있는 것이 느껴짐)
    if (!OUT) OUT = [M.canvas(RW, RH), M.canvas(RW, RH)];
    const o = OUT[0].getContext('2d'), rf = OUT[1].getContext('2d'), HALF = [0.5, 0, 0, 0.5, RW / 2, RH / 2];
    o.setTransform(1, 0, 0, 1, 0, 0); o.globalCompositeOperation = 'source-over'; o.globalAlpha = 1; o.fillStyle = '#0d131c'; o.fillRect(0, 0, RW, RH);
    const far = (f, fn) => {                                          // f 가 작을수록 멀리 (카메라를 덜 따라옴)
      ctx.save(); ctx.translate(-(it.x || 0), -(it.y || 0)); let m = null; X.layer(ctx, f, () => { ctx.translate(it.x || 0, it.y || 0); m = base.multiply(ctx.getTransform()); }); ctx.restore();
      o.save(); o.setTransform(...HALF); o.transform(m.a, m.b, m.c, m.d, m.e, m.f); fn(); o.restore();
    };
    if (lamp > 0) far(0.78, () => { o.globalAlpha = lamp; if (it.flip) o.scale(-1, 1); o.drawImage(interior(it.room || 0), -FW / 2, -FH / 2, FW, FH); });
    // 비침: 구간을 1초씩 겹쳐 이음 (구간 길이는 원본 초 → 화면 시간 = 길이 ÷ rate)
    const sq = it.seq && it.seq.length ? it.seq : [[it.clip, it.off || 0, 1e6, it.zoom || 1, it.fx, it.fy, it.hide, it.grade]];
    rf.setTransform(1, 0, 0, 1, 0, 0); rf.globalCompositeOperation = 'source-over'; rf.globalAlpha = 1; rf.fillStyle = '#000'; rf.fillRect(0, 0, RW, RH); rf.setTransform(...HALF);
    let t0 = 0;
    sq.forEach((sg, i) => {
      const d = i === sq.length - 1 ? 1e6 : (sg[2] || 5) / rate, a = T - t0;
      if (a >= 0 && a <= d) putFrame(rf, sg, a * rate, i ? ease.inOutSine(seg(a, 0, 1)) : 1, rate !== 1, sg[7]);
      t0 += d - 1;
    });
    if (it.tint !== null) { rf.globalCompositeOperation = 'multiply'; rf.fillStyle = it.tint || '#d3dfec'; rf.fillRect(-FW / 2, -FH / 2, FW, FH); }   // 유리빛
    const sway = Math.sin(T * 0.42 + sd) * 9;                          // 서 있는 눈의 작은 흔들림: 먼 거리만 아주 조금 미끄러짐
    far(it.far == null ? 0.42 : it.far, () => {
      o.globalCompositeOperation = 'screen'; o.globalAlpha = A; o.drawImage(OUT[1], -FW / 2 - 24 + sway, -FH / 2 - 14, FW + 48, FH + 28);
      o.globalAlpha = A * 0.16; o.drawImage(OUT[1], -FW / 2 - 9 + sway, -FH / 2 - 21, FW + 48, FH + 28);        // 겹유리의 두 번째 비침 (옅은 그림자)
    });
    o.save(); o.setTransform(...HALF); o.globalCompositeOperation = 'screen';                                      // 유리를 타고 흐르는 비스듬한 빛줄기
    [[0.2, 26, 0], [0.13, -17, 900]].forEach(([a, v, x0], i) => {
      const x = (((sd * 337 + x0 + 420 + T * v) % (FW + 900)) + FW + 900) % (FW + 900) - 450 - FW / 2;
      o.save(); o.globalAlpha = a * (it.glare == null ? 1 : it.glare) * (1 - 0.45 * dim) * (0.85 + 0.15 * Math.sin(T * 0.8 + i)); o.transform(1, 0, -0.42, 1, 0, 0); o.drawImage(streakTex(), x - 350, -FH / 2, i ? 460 : 700, FH); o.restore();
    });
    o.restore();
    ctx.imageSmoothingEnabled = true; ctx.drawImage(OUT[0], -FW / 2, -FH / 2, FW, FH);
    // 유리 겉: 처마 그늘 + 어둑함 + 먼지·지문 + 가장자리 어둠을 한 장으로 구워 둠 (어둑함이 바뀔 때만 다시)
    const ev = it.eave == null ? 0.42 : it.eave, dq = Math.round(dim * 40) / 40, key = `${sd % 4}|${ev}|${dq}`;
    if (TOP.key !== key) {
      if (!TOP.c) TOP.c = M.canvas(FW, FH); TOP.key = key; const g = TOP.c.getContext('2d'); g.globalAlpha = 1; g.clearRect(0, 0, FW, FH);
      if (ev > 0) { const q = g.createLinearGradient(0, FH / 2 - 440, 0, FH / 2 - 40); q.addColorStop(0, `rgba(6,10,18,${ev})`); q.addColorStop(0.45, `rgba(6,10,18,${ev * 0.42})`); q.addColorStop(1, 'rgba(6,10,18,0)'); g.fillStyle = q; g.fillRect(0, 0, FW, FH / 2); }   // 가게 처마 그늘 (밝은 하늘이 하얗게 뜨지 않게)
      if (dq > 0) { g.fillStyle = `rgba(7,11,20,${0.5 * dq})`; g.fillRect(0, 0, FW, FH); }
      g.globalAlpha = 0.72 - 0.25 * dq; g.drawImage(dirt(sd % 4), 0, 0); g.globalAlpha = 0.75 + 0.25 * dq; g.drawImage(vigTex(), 0, 0, FW, FH);
    }
    ctx.drawImage(TOP.c, -FW / 2, -FH / 2);
    // 문틀 한 줄 (gap = 화면 x) · 가로 문틀(rail = 화면 y) · 손잡이
    const gaps = it.gap == null ? [] : [].concat(it.gap), sw = it.gapW || 58;
    gaps.forEach((gx) => {
      const lx = gx - (it.x || 0); ctx.drawImage(sashTex(sw, FH), lx - sw / 2 - 30, -FH / 2);
      const q = 0.5 + 0.5 * Math.sin(T * 0.9 + gx); ctx.fillStyle = `rgba(200,220,245,${0.07 + 0.09 * q})`; ctx.fillRect(lx - sw / 2 + 9, -FH / 2, 3, FH);   // 새시 모서리를 타는 빛
      if (it.handle) handle(ctx, lx + (it.handle < 0 ? -1 : 1) * (sw / 2 + 46), it.handleY == null ? 60 : it.handleY - (it.y || 0), T);
    });
    if (it.rail != null) { ctx.save(); ctx.translate(0, it.rail - (it.y || 0)); ctx.rotate(Math.PI / 2); ctx.drawImage(sashTex(sw, FW), -sw / 2 - 30, -FW / 2); ctx.restore(); }
    X.HPG = { t: X.S.t, dim, rec: null, free: [] };
    if (M.RECA && ga > 0.3 && it.media !== false) {                    // 진짜 영상 상자 — 뒤에 그리는 종이·막대가 X.hpCover 로 줄임
      const b = boxOf(ctx, -FW / 2, -FH / 2, FW / 2, FH / 2), f = [Math.max(0, b[0]), Math.max(0, b[1]), Math.min(P.w, b[2]), Math.min(P.h, b[3])];
      const rec = { k: 'm', t: 'hp_glass', b: f }; M.RECA.push(rec); X.HPG.rec = rec; X.HPG.free = [f];
    }
  }, 0.01);
  function handle(ctx, x, y, T) {                                     // 유리문 손잡이: 둥근 쇠막대
    const L = 330, w = 24; ctx.save(); ctx.translate(x, y);
    ctx.fillStyle = 'rgba(3,5,9,0.4)'; ctx.fillRect(-w / 2 + 14, -L / 2 + 12, w, L);
    [-1, 1].forEach((s) => { ctx.fillStyle = '#1c232b'; ctx.fillRect(-46, s * (L / 2 - 44) - 9, 46, 18); ctx.fillStyle = '#55606b'; ctx.fillRect(-46, s * (L / 2 - 44) - 9, 46, 3); });
    const g = ctx.createLinearGradient(-w / 2, 0, w / 2, 0); [[0, '#1b2128'], [0.22, '#8b97a3'], [0.32, '#dfe7ee'], [0.45, '#7a8591'], [0.8, '#2b333c'], [1, '#141a20']].forEach(([p, q]) => g.addColorStop(p, q));
    ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-w / 2, -L / 2, w, L, w / 2); ctx.fill();
    const q = ctx.createRadialGradient(-3, Math.sin(T * 0.5) * 90, 0, -3, Math.sin(T * 0.5) * 90, 60); q.addColorStop(0, 'rgba(255,255,255,0.35)'); q.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = q; ctx.fillRect(-w / 2 + 3, -L / 2 + 8, w - 6, L - 16);
    ctx.restore();
  }

  // ================================================================ 종이 (한 번 그려 두고 다시 씀)
  const TEX = new Map();
  function tex(key, w, h, S, fn) {                                    // 가운데가 (0,0) 인 그림판. S = 또렷함 배율
    let q = TEX.get(key);
    if (!q) { const c = M.canvas(Math.ceil(w * S), Math.ceil(h * S)), g = c.getContext('2d'); g.setTransform(S, 0, 0, S, w * S / 2, h * S / 2); fn(g); q = { c, w, h }; TEX.set(key, q); }
    return q;
  }
  const blit = (ctx, q, x = 0, y = 0, s = 1) => ctx.drawImage(q.c, x - q.w * s / 2, y - q.h * s / 2, q.w * s, q.h * s);
  function edge(g, w, h, cu) {                                        // 종이 모양: 아래 변이 살짝 부르고 오른쪽 아래 모서리가 들림
    const x = -w / 2, y = -h / 2; g.beginPath(); g.moveTo(x, y); g.lineTo(x + w, y + 0.5); g.lineTo(x + w - 0.5, y + h - cu * 1.5);
    g.quadraticCurveTo(x + w - 1, y + h - cu * 0.7, x + w - cu * 0.62, y + h - cu * 0.36); g.quadraticCurveTo(x + w - cu * 1.2, y + h - 1, x + w - cu * 2.1, y + h);
    g.quadraticCurveTo(x + w * 0.4, y + h + 2, x, y + h - 1); g.closePath();
  }
  const AMB = (d) => { const f = (a, b) => Math.round(lerp(a, b, d)); return `rgb(${f(255, 196)},${f(255, 176)},${f(255, 146)})`; };   // 밤엔 가게 불빛을 받은 따뜻한 어둑함
  function paperTex(w, h, o) {                                        // o: seed, dim(0~1), base, cu(모서리), draw(g) = 인쇄
    const d = Math.round((o.dim || 0) * 12) / 12;
    return tex(`p|${w}|${h}|${o.seed}|${d}|${o.base || ''}|${o.key || ''}`, w + 8, h + 8, o.S || 1.6, (g) => {
      const r = M.rng(500 + (o.seed || 0) * 13), cu = o.cu == null ? Math.min(46, h * 0.16) : o.cu;
      g.save(); edge(g, w, h, cu); g.clip();
      let q = g.createLinearGradient(-w / 2, -h / 2, w * 0.3, h / 2); q.addColorStop(0, o.base || '#f8f1e0'); q.addColorStop(0.6, o.base || PAPER); q.addColorStop(1, '#e6dcc4'); g.fillStyle = q; g.fillRect(-w, -h, w * 2, h * 2);
      for (let i = 0; i < w * h / 260; i++) { g.fillStyle = r() < 0.5 ? 'rgba(110,90,60,0.05)' : 'rgba(255,255,255,0.12)'; g.fillRect((r() - 0.5) * w, (r() - 0.5) * h, 1 + r() * 2.4, 0.9); }
      if (o.draw) o.draw(g);
      if (!o.flat) [[0, 1], [1, 0]].forEach(([vx], j) => {             // 접었다 편 자국 (가로·세로 한 줄)
        const p = (j ? w : h) * (r() - 0.5) * 0.12, L = j ? h : w;
        g.save(); if (j) g.rotate(Math.PI / 2); let s = g.createLinearGradient(0, p - 16, 0, p + 16); s.addColorStop(0, 'rgba(90,70,40,0)'); s.addColorStop(0.47, 'rgba(90,70,40,0.10)'); s.addColorStop(0.5, 'rgba(255,255,255,0.55)'); s.addColorStop(0.53, 'rgba(90,70,40,0.07)'); s.addColorStop(1, 'rgba(90,70,40,0)');
        g.fillStyle = s; g.fillRect(-L, p - 16, L * 2, 32); g.restore();
      });
      g.save(); g.translate(w / 2, h / 2); g.rotate(-Math.atan2(cu * 1.5, cu * 2.1)); q = g.createLinearGradient(0, -cu * 2.4, 0, 0);   // 들린 모서리: 어두운 골 → 밝은 등
      q.addColorStop(0, 'rgba(80,60,30,0)'); q.addColorStop(0.42, 'rgba(80,60,30,0.17)'); q.addColorStop(0.62, 'rgba(255,253,244,0.75)'); q.addColorStop(0.8, 'rgba(205,190,158,0.6)'); g.fillStyle = q; g.fillRect(-cu * 6, -cu * 2.4, cu * 12, cu * 2.6); g.restore();
      if (d > 0) { g.globalCompositeOperation = 'multiply'; g.fillStyle = AMB(d); g.fillRect(-w, -h, w * 2, h * 2); g.globalCompositeOperation = 'source-over'; }
      g.restore();
      g.strokeStyle = `rgba(255,255,255,${0.55 - 0.4 * d})`; g.lineWidth = 1.2; g.beginPath(); g.moveTo(-w / 2, h / 2 - 2); g.lineTo(-w / 2 + 0.6, -h / 2 + 0.6); g.lineTo(w / 2, -h / 2 + 0.6); g.stroke();
    });
  }
  function shadowTex(w, h, bl) { return tex(`s|${w}|${h}|${bl}`, w + bl * 6, h + bl * 6, 0.5, (g) => { g.filter = `blur(${bl * 0.5}px)`; g.fillStyle = 'rgba(2,4,8,1)'; g.fillRect(-w / 2, -h / 2, w, h); }); }
  function shadow(ctx, w, h, lift, a = 1) {                           // 유리에 바싹 붙은 그늘 + 들릴수록 멀어지는 넓은 그늘
    const ga = ctx.globalAlpha; ctx.globalAlpha = ga * a * (0.5 - 0.25 * lift); blit(ctx, shadowTex(w, h, 10), 5 + lift * 8, 8 + lift * 12);
    ctx.globalAlpha = ga * a * (0.34 + 0.12 * lift); blit(ctx, shadowTex(w, h, 34), 10 + lift * 26, 18 + lift * 44); ctx.globalAlpha = ga;
  }
  function tapeTex(w, h, v) {                                         // 반투명 테이프: 톱니로 끊긴 끝, 가운데 빛줄기, 속에 잡힌 공기 방울
    return tex(`t|${w}|${h}|${v}`, w + 8, h + 8, 1.8, (g) => {
      const r = M.rng(900 + v * 7), n = 7, x = w / 2, y = h / 2; g.beginPath(); g.moveTo(-x, -y); g.lineTo(x, -y);
      for (let i = 1; i <= n; i++) g.lineTo(x - (i % 2 ? 4.5 : 0), -y + h * i / n); for (let i = n; i >= 0; i--) g.lineTo(-x + (i % 2 ? 4.5 : 0), -y + h * i / n); g.closePath();
      g.save(); g.clip(); const q = g.createLinearGradient(0, -y, 0, y); q.addColorStop(0, 'rgba(255,253,240,0.62)'); q.addColorStop(0.2, 'rgba(238,230,205,0.42)'); q.addColorStop(0.75, 'rgba(226,216,188,0.46)'); q.addColorStop(1, 'rgba(255,253,240,0.6)'); g.fillStyle = q; g.fillRect(-x, -y, w, h);
      g.fillStyle = 'rgba(255,255,255,0.34)'; g.fillRect(-x, -y + h * 0.26, w, h * 0.12);
      for (let i = 0; i < 9; i++) { g.fillStyle = `rgba(255,255,255,${0.1 + r() * 0.2})`; g.beginPath(); g.ellipse((r() - 0.5) * w, (r() - 0.5) * h, 3 + r() * 9, 1.5 + r() * 3, r(), 0, TAU); g.fill(); } g.restore();
    });
  }
  function tape(ctx, x, y, w, rot, v, a = 1) { ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha *= a; blit(ctx, tapeTex(w, 38, v)); ctx.restore(); }

  // 노란 쪽지 네 가지 (작은 집 그림·흘려 쓴 줄 — 읽히는 글은 없음)
  function noteTex(v, dim) {
    const d = Math.round(dim * 8) / 8;
    return tex(`n|${v}|${d}`, 200, 200, 1.5, (g) => {
      const r = M.rng(40 + v * 11), n = 150, y0 = -n / 2;
      const path = () => { g.beginPath(); g.moveTo(-n / 2, y0); g.lineTo(n / 2, y0); g.quadraticCurveTo(n / 2 + 2, 20, n / 2 - 5, n / 2 - 6); g.quadraticCurveTo(10, n / 2 + 5, -n / 2 + 1, n / 2 - 1); g.closePath(); };
      g.save(); g.filter = 'blur(6px)'; g.fillStyle = 'rgba(2,4,8,0.5)'; g.beginPath(); g.moveTo(-n / 2 + 4, y0 + 8); g.lineTo(n / 2 - 2, y0 + 8); g.lineTo(n / 2 + 4, n / 2 + 7); g.lineTo(-n / 2 + 6, n / 2 + 13); g.fill(); g.restore();   // 아래로 갈수록 들려 넓어지는 그늘
      path(); g.save(); g.clip(); const q = g.createLinearGradient(0, y0, 0, n / 2); const c = [['#ffe066', '#ffd84a'], ['#ffe57d', '#ffdc58'], ['#ffdc5a', '#fbd042'], ['#ffe472', '#ffd950']][v % 4];
      q.addColorStop(0, '#f2cb47'); q.addColorStop(0.16, c[0]); q.addColorStop(0.7, c[1]); q.addColorStop(0.9, '#ffeb9a'); q.addColorStop(1, '#e9c03c'); g.fillStyle = q; g.fillRect(-n, -n, n * 2, n * 2);
      for (let i = 0; i < 120; i++) { g.fillStyle = `rgba(120,90,10,${r() * 0.05})`; g.fillRect((r() - 0.5) * n, (r() - 0.5) * n, 2, 1); }
      g.strokeStyle = ['#27324f', INK, '#27324f', '#7a2a22'][v % 4]; g.lineWidth = 4.2; g.lineCap = g.lineJoin = 'round';
      const scr = (x, y, w, s) => {                                     // 흘려 쓴 한 줄 (읽히지 않음): 낱말 두세 덩어리, 획마다 높이·폭이 다름
        const p = M.rng(s); let cx = x; g.lineWidth = 3.4;
        while (cx < x + w - 10) { const n = 3 + Math.floor(p() * 3); g.beginPath(); g.moveTo(cx, y + p() * 4); for (let k = 0; k < n && cx < x + w; k++) { const a = 6 + p() * 6, up = p() < 0.3 ? 17 : 9 + p() * 4; g.bezierCurveTo(cx + a * 0.1, y - up, cx + a * 0.9, y - up * 0.9, cx + a * (0.5 + p() * 0.4), y + 2 + p() * 3); cx += a; g.lineTo(cx, y - 2 + p() * 3); } g.stroke(); cx += 8 + p() * 5; }
        g.lineWidth = 4.2;
      };
      if (v % 2 === 0) { g.beginPath(); g.moveTo(-38, 4); g.lineTo(-2, -34 + v); g.lineTo(36, 2); g.moveTo(-28, -2); g.lineTo(-27, 38); g.lineTo(27, 37); g.lineTo(27, -4); g.moveTo(-7, 37); g.lineTo(-7, 15); g.lineTo(9, 14); g.lineTo(9, 37); g.stroke(); if (v === 2) scr(-34, 58, 66, 9); }
      else { scr(-50, -18, 98, 3 + v); scr(-50, 12, 84, 8 + v); scr(-50, 42, v === 1 ? 50 : 72, 12 + v); }
      if (d > 0) { g.globalCompositeOperation = 'multiply'; g.fillStyle = AMB(d * 0.9); g.fillRect(-n, -n, n * 2, n * 2); }
      g.restore();
    });
  }
  X.hpNote = (ctx, x, y, size, rot = 0, v = 0, lift = 0, dim) => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); const s = size / 150 * (1 + 0.3 * lift); ctx.scale(s, s);
    if (lift > 0) { ctx.globalAlpha *= 1 - 0.35 * lift; }
    blit(ctx, noteTex(((v % 4) + 4) % 4, dim == null ? X.hpAmb() : dim)); ctx.restore();
  };

  // 빨간 펜: 손으로 그은 줄 (가운데가 굵고 끝이 날림)
  function penLine(ctx, pts, k, w, col = RED) {
    if (k <= 0) return; const n = pts.length - 1, m = n * Math.min(1, k); ctx.save(); ctx.strokeStyle = col; ctx.lineCap = 'round'; ctx.globalAlpha *= 0.94;
    for (let i = 0; i < m; i++) { const f = Math.min(1, m - i), a = pts[i], b = pts[i + 1], u = (i + 0.5) / n; ctx.lineWidth = w * (0.62 + 0.5 * Math.sin(Math.PI * Math.min(1, u * 1.15))); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(lerp(a[0], b[0], f), lerp(a[1], b[1], f)); ctx.stroke(); }
    ctx.restore();
  }
  const wob = (x0, y0, x1, y1, sd, amp = 4) => { const r = M.rng(sd), a = r() * 6, b = r() * 6; return Array.from({ length: 25 }, (_, i) => { const u = i / 24; return [lerp(x0, x1, u), lerp(y0, y1, u) + Math.sin(u * 4 + a) * amp + Math.sin(u * 9 + b) * amp * 0.35]; }); };
  function measure(ctx, s, size, o) { ctx.save(); ctx.font = o.css ? `${o.weight || 400} ${size}px ${o.css}` : `${o.weight || 800} ${size}px "Pretendard", sans-serif`; const w = ctx.measureText(s).width; ctx.restore(); return w; }
  const txt = (ctx, s, x, y, o) => X.text(ctx, s, x, y, { font: 'sans', paper: true, color: INK, ...o });

  // ================================================================ hp_sheet
  const RINGS = [[1, -0.52, 0], [-1, 0.06, 1], [0.3, 1, 2], [1, 0.62, 1], [-1, -0.6, 2], [-0.66, 1, 3], [1, 0.08, 3], [-1, 0.7, 0], [0.76, 1, 1], [-0.2, 1, 0], [0.52, 1.0, 3], [-0.44, 1.0, 1]];   // [가로 자리, 세로 자리, 쪽지 종류] — ±1 = 종이 끝
  function notes(ctx, it, tm, hw, hh, dim) {
    const ev = (it.notes || []).map(([c, n]) => [tm.at(c), n, c]); if (!ev.length) return;
    const N = Math.max(...ev.map((e) => e[1])), nw = it.nw || 140, inn = it.flood ? 0.02 : 0.33, r = M.rng(77 + (it.seed || 0));
    for (let i = 0; i < N; i++) {
      let prev = 0, inT = null, outT = null;
      ev.forEach(([, n, c]) => { if (n > prev && i >= prev && i < n && inT == null) inT = tm.since(c) - (i - prev) * (it.gapT || 0.055); else if (n < prev && i >= n && i < prev) outT = tm.since(c) - (prev - 1 - i) * 0.12; prev = n; });
      const j1 = (r() - 0.5), j2 = (r() - 0.5), j3 = (r() - 0.5), [u, v, kind] = RINGS[i % RINGS.length]; if (inT == null || inT < 0) continue;
      const side = Math.abs(u) === 1 && v !== 1, wild = i > 2; let x = side ? u * (hw + nw * inn) : u * hw, y = v === 1 ? hh + nw * (it.flood ? -0.12 : 0.36) : v * hh;
      if (i > 9) { y += it.flood ? -nw * 0.5 : nw * 0.5; x *= 0.9; }
      x += side ? u * Math.abs(j1) * nw * (wild ? 0.5 : 0.2) : j1 * nw * 0.8; y += v === 1 ? Math.abs(j2) * nw * 0.5 : j2 * nw * (wild ? 0.7 : 0.14); let rot = j3 * (wild ? 0.46 : 0.26), lift = 0; const ns = nw * (0.94 + ((i * 7) % 5) * 0.035);
      const a = Math.min(inT, 1e5), e = seg(a, 0, 0.2); if (e < 1) { lift = 1 - ease.outCubic(e); y -= 40 * lift; rot += 0.35 * lift * Math.sign(j3 || 1); }
      if (a < 1.2) rot += 0.05 * Math.exp(-a * 5) * Math.sin(a * 26);
      rot += Math.sin(tm.T * 1.1 + i * 1.7) * 0.007;
      if (outT != null && outT > 0) { const q = outT; y += 1500 * q * q; x += Math.sin(q * 5 + i) * 40; rot += q * (j3 > 0 ? 2 : -2); if (y > 1100) continue; }
      ctx.save(); ctx.globalAlpha *= Math.min(1, seg(a, 0, 0.07)); X.hpNote(ctx, x, y, ns, rot, kind, lift, dim); ctx.restore();
    }
  }

  function gridSheets(ctx, it, tm, dim) {                             // 작은 종이 여러 장 + '계약' 딱지
    const [nx, ny] = it.grid, W = it.w || 1800, H = it.h || 840, cw = W / nx, ch = H / ny, pw = Math.round(it.pw || Math.min(166, cw * 0.86)), ph = Math.round(it.ph || Math.min(112, ch * 0.8)), size = it.ts || 38;
    const gx = it.split ? (it.splitW || 80) : 0;                       // split = 몇째 칸 뒤에 문틀 자리를 비움
    const X0 = (c) => -W / 2 + (c + 0.5) * (W - gx) / nx + (it.split && c >= it.split ? gx : 0);
    const [sc, sc2, sn] = it.sold || [null, null, 0], c0 = it.cont === true ? 30 : 0, s0 = it.sold ? tm.at(sc) : 0, s1 = it.sold ? tm.at(sc2) : 0, sCols = it.soldCols || 4;
    const qk = it.quiet ? ease.inOutSine(tm.k(it.quiet[0], 0.45)) : 0, qb = it.quiet && it.quiet[1], ql = it.quiet && it.quiet[2] != null ? it.quiet[2] : 0.25;
    const r = M.rng(613 + (it.seed || 0)), bases = ['#f8f1e0', '#f4ecd8', '#f3ead2', '#eef0ea', '#f7efe6'];
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
      const a = r(), b = r(), c = r(), d = Math.floor(r() * 5), x = X0(i) + (a - 0.5) * Math.max(8, (cw - pw) * 1.05), y = -H / 2 + (j + 0.5) * ch + (b - 0.5) * Math.max(8, (ch - ph) * 0.95);
      const gust = Math.pow(Math.max(0, Math.sin(tm.T * 0.9 - i * 0.42 - j * 0.16)), 6) * Math.sin(tm.T * 9 + i * 2 + j) * 0.035;   // 바람이 왼쪽에서 오른쪽으로 한 번씩 훑음
      const px = (it.x || 0) + x, py = (it.y || 0) + y, inQ = qk > 0 && (!qb || (px + pw * 0.3 > qb[0] && px - pw * 0.3 < qb[2] && py + ph * 0.3 > qb[1] && py - ph * 0.3 < qb[3])) ? qk : 0;
      ctx.save(); ctx.translate(x, y - ph / 2 + 8); ctx.rotate((c - 0.5) * 0.13 + gust); ctx.translate(0, ph / 2 - 8);
      const idx = j * sCols + i, soldAt = it.sold ? (sn > 1 ? s0 + (s1 - s0) * idx / (sn - 1) : s0) : 0, sold = it.sold && i < sCols && idx < sn ? seg(soldAt - c0 <= 0.02 ? 9 : tm.T + c0 - soldAt, 0, 0.13) : 0;
      const live = !!M.RECA, tv = (i * 5 + j * 3 + d) % 3;            // 검사할 땐 글자를 따로 그려 자리를 남기고, 렌더 땐 글까지 구운 그림을 씀
      blit(ctx, tex(`g|${pw}|${ph}|${d}|${tv}|${Math.round(dim * 12)}|${live ? '' : it.title + size}`, pw + 120, ph + 120, 1.3, (g) => {
        shadow(g, pw, ph, 0, 0.9); blit(g, paperTex(pw, ph, { seed: d, base: bases[d], cu: 15, flat: true, S: 1.4, key: 'g', dim }));
        if (!live) { g.fillStyle = INK; g.textAlign = 'center'; g.font = `800 ${size}px "Pretendard", sans-serif`; g.fillText(it.title, 0, size * 0.36 + 4, pw - 22); }
        tape(g, (tv - 1) * 7, -ph / 2 + 2, 58, (tv - 1) * 0.07, tv, 0.95 - 0.3 * dim);
      }));
      if (live && !sold) { ctx.save(); ctx.globalAlpha *= 1 - (1 - ql + 0.1) * inQ; txt(ctx, it.title, 0, size * 0.36 + 4, { size, weight: 800, maxW: pw - 22 }); ctx.restore(); }
      if (sold > 0) { const e = ease.outCubic(sold), s = 1.7 - 0.7 * e; ctx.save(); ctx.globalAlpha *= Math.min(1, sold * 3); ctx.rotate((c - 0.5) * 0.5); ctx.scale(s, s); blit(ctx, dealTex(dim), 0, 5); txt(ctx, it.deal || '계약', 0, 5 + 14, { size: 40, weight: 900, color: '#fff6ea' }); ctx.restore(); }
      if (inQ > 0) { ctx.globalAlpha *= (1 - ql) * inQ; ctx.fillStyle = '#0a0f18'; edge(ctx, pw + 2, ph + 2, 15); ctx.fill(); }
      ctx.restore();
    }
    X.hpCover(ctx, -W / 2, -H / 2, W / 2, H / 2);
  }
  function dealTex(dim) {                                             // 빨간 둥근 딱지
    const d = Math.round(dim * 6) / 6;
    return tex(`deal|${d}`, 150, 150, 1.6, (g) => {
      g.save(); g.filter = 'blur(5px)'; g.fillStyle = 'rgba(20,4,2,0.5)'; g.beginPath(); g.arc(3, 6, 53, 0, TAU); g.fill(); g.restore();
      const q = g.createRadialGradient(-18, -22, 4, 0, 0, 58); q.addColorStop(0, '#ea5b4d'); q.addColorStop(0.55, RED); q.addColorStop(1, '#b8342b'); g.fillStyle = q; g.beginPath(); g.arc(0, 0, 54, 0, TAU); g.fill();
      if (d > 0) { g.globalCompositeOperation = 'source-atop'; g.fillStyle = `rgba(20,10,30,${0.22 * d})`; g.fillRect(-75, -75, 150, 150); }
    });
  }

  RAW('hp_sheet', (ctx, it, k, age, info) => {
    const tm = timer(it, age, info), dim = it.dim == null ? X.hpAmb() : it.dim;
    if (it.grid) { gridSheets(ctx, it, tm, dim); return; }
    const inA = it.stick == null ? 1e6 : tm.since(it.stick); if (inA < 0) return;
    const fly = (it.off != null && tm.since(it.off) > 0.12) || (it.move || []).some(([c]) => { const a = tm.since(c); return a > 0.12 && a < (it.moveT || 0.95) - 0.12; });
    const rec = [M.RECA, M.GLYC, M.REC]; if (fly) M.RECA = M.GLYC = M.REC = null;   // 떨어지거나 옮겨 가는 동안 스치는 글은 겹침·잘림으로 세지 않음
    sheetBody(ctx, it, tm, inA); if (fly) [M.RECA, M.GLYC, M.REC] = rec;
  }, 0.01);
  function sheetBody(ctx, it, tm, inA) {
    const T = tm.T, sd = it.seed || 0, dim = it.dim == null ? X.hpAmb() : it.dim;
    // ---- 글과 칸 크기
    const tl = Array.isArray(it.title) ? it.title : [[0, it.title]], ts = it.ts || 60, vs = it.vs || 96, vmax = Math.max(vs, it.big ? it.big[1] : 0), fx = it.fix || [], IN = it.row ? 14 : 20;
    const w = it.w || 560, HT = it.val == null ? 0 : ts * 1.75, HF = fx.reduce((a, f) => a + (f[2] || 110) * 1.02, 0), HO = it.foot ? 58 : 0;
    const h = it.h || Math.round(it.row ? Math.max(ts * 1.9, vmax * 1.32) + IN * 2 : it.val == null ? ts * 3.4 : IN * 2 + HT + vmax * 1.42 + HF + HO + (HF ? 10 : 0));
    const split = it.row ? -w / 2 + (it.cell || 0.4) * w : -h / 2 + IN + HT, band = it.band || '#2d4a66';
    const print = (g) => {                                             // 인쇄: 문서 표 테두리 두 줄 + 제목 칸 색 + 가름줄
      const x0 = -w / 2 + IN, y0 = -h / 2 + IN, ww = w - IN * 2, hh = h - IN * 2; if (it.val == null && h < 150) return;   // 얇은 띠종이엔 테두리 없음
      if (it.val != null) { g.fillStyle = band; g.globalAlpha = 0.17; if (it.row) g.fillRect(x0, y0, split - x0, hh); else g.fillRect(x0, y0, ww, HT); g.globalAlpha = 1; }
      g.strokeStyle = band; g.lineWidth = 4.5; g.strokeRect(x0, y0, ww, hh); g.lineWidth = 1.4; g.strokeRect(x0 + 6.5, y0 + 6.5, ww - 13, hh - 13);
      if (it.val != null) { g.lineWidth = 3; g.beginPath(); if (it.row) { g.moveTo(split, y0 + 6); g.lineTo(split, y0 + hh - 6); } else { g.moveTo(x0 + 6, split); g.lineTo(x0 + ww - 6, split); } g.stroke(); }
    };
    // ---- 자리: 옮기기 · 커지기 · 붙기 · 떨어지기 · 기울기
    let px = it.x || 0, py = it.y || 0, lift = 0, rot = it.lean == null ? (M.rng(31 + sd)() - 0.5) * 0.022 : it.lean, sc = 1, al = 1;
    (it.move || []).forEach(([c, mx, my, bg]) => {
      const q = tm.k(c, it.moveT || 0.95); if (q <= 0) return; const e = ease.inOutCubic(q), b = bg != null ? bg : (my > py ? 1 : -1) * Math.min(150, Math.abs(my - py) * 0.4);
      px = lerp(px, mx, e) + b * Math.sin(Math.PI * e); py = lerp(py, my, e); lift = Math.max(lift, Math.sin(Math.PI * q)); rot += Math.sin(Math.PI * e) * 0.05 * Math.sign(b || 1);
    });
    if (it.grow) { const q = tm.k(it.grow[0], 0.85), e = ease.inOutCubic(q); sc *= lerp(1, it.grow[1], e); lift = Math.max(lift, 0.8 * Math.sin(Math.PI * q)); }
    if (inA < 0.6) { const q = seg(inA, 0, 0.24), e = ease.outCubic(q); sc *= 1.16 - 0.16 * e; py -= 34 * (1 - e); lift = Math.max(lift, 1 - e); al = Math.min(1, q * 4); rot += 0.05 * (1 - e); }
    rot += Math.sin(T * 0.62 + sd * 1.3) * 0.0022;                      // 붙어 있어도 아주 조금 숨 쉼
    const ox = px - (it.x || 0), oy = py - (it.y || 0), hw = w / 2, hh = h / 2, tx = hw - 34, ty = -hh + 4;
    const qk = it.quiet ? ease.inOutSine(tm.k(it.quiet[0], 0.5)) : 0, ql = it.quiet && it.quiet[2] != null ? it.quiet[2] : 0.25;
    ctx.save(); ctx.translate(ox, oy); ctx.globalAlpha *= al;
    const off = it.off == null ? -1 : tm.since(it.off);
    if (off >= 0) { ctx.save(); ctx.rotate(rot); tape(ctx, -tx, ty, 92, -0.55, sd % 3, 0.8); tape(ctx, tx, ty, 92, 0.55, (sd + 1) % 3, 0.8); ctx.restore(); }   // 떨어진 자리엔 테이프만 남음
    if (off > 3) { ctx.restore(); return; }
    ctx.save(); ctx.scale(sc, sc);
    if (off >= 0) {                                                   // 한쪽이 먼저 떨어져 휘청하고 → 팔랑이며 바닥으로
      const a1 = ease.inOutSine(seg(off, 0, 0.3)), f = Math.max(0, off - 0.24), s = sd % 2 ? 1 : -1; lift = Math.max(lift, a1);
      ctx.translate(s * tx, ty); ctx.rotate(rot + s * -0.2 * a1 - s * f * 0.9); ctx.translate(-s * tx, -ty); ctx.translate(-s * f * 130, 0);
      const dy = 1450 * f * f; if (dy > 1150) { ctx.restore(); ctx.restore(); return; }
      const m = ctx.getTransform(); m.f += dy * Math.hypot(m.b, m.d); ctx.setTransform(m); ctx.scale(1, 1 - 0.34 * Math.abs(Math.sin(f * 7)));
    } else if (it.tilt != null && tm.since(it.tilt) >= 0) {            // 오른쪽 테이프가 떨어져 왼쪽 테이프 하나에 매달림
      const a = Math.min(tm.since(it.tilt), 60), th = (it.tiltA || 0.17) * (1 - Math.exp(-a * 2.3) * Math.cos(a * 7.2)) + Math.sin(T * 0.9) * 0.004; lift = Math.max(lift, 0.35 * seg(a, 0, 0.3));
      ctx.translate(-tx, ty); ctx.rotate(rot + th); ctx.translate(tx, -ty);
    } else ctx.rotate(rot);
    shadow(ctx, w, h, lift); const body = paperTex(w, h, { seed: sd, dim, base: it.base, key: `${it.row ? 'r' : ''}${it.val == null ? 0 : 1}|${Math.round(split)}|${band}`, draw: print }); blit(ctx, body);
    // ---- 인쇄한 글
    ctx.save(); ctx.globalAlpha *= 1 - (1 - ql) * qk;
    const tcx = it.row ? (-w / 2 + IN + split) / 2 : 0, tcy = it.row ? 0 : it.val == null ? (it.ty || 0) : -h / 2 + IN + HT / 2, tmw = (it.row ? split + w / 2 - IN : w - IN * 2) - 36;
    tl.forEach(([c, s, z], i) => {
      const nx = tl[i + 1], a = i ? tm.since(c) : 1e6, size = z || ts; if (a < 0 || (nx && tm.since(nx[0]) > 0.16)) return;
      if (!i) { const rc = [M.RECA, M.GLYC]; if (nx && tm.since(nx[0]) >= 0) M.RECA = M.GLYC = null; txt(ctx, s, tcx, tcy + size * 0.36, { size, weight: 800, maxW: tmw }); [M.RECA, M.GLYC] = rc; return; }   // 새 종이띠가 덮는 0.16초 동안 밑 글은 겹침으로 세지 않음
      const e = ease.outCubic(seg(a, 0, 0.2)), q = 1.25 - 0.25 * e, hs = Math.min(HT + 16, size * 1.5), ws = Math.min(w - 18, measure(ctx, s, size, { weight: 900 }) + 92);   // 새 종이띠를 제목 위에 덧붙임
      ctx.save(); ctx.translate(tcx, tcy - 3); ctx.rotate(-0.012); ctx.scale(q, q); ctx.globalAlpha *= Math.min(1, e * 2); shadow(ctx, ws, hs, 0.25 * (1 - e)); blit(ctx, paperTex(Math.round(ws), Math.round(hs), { seed: sd + 5, dim: dim * 0.8, base: '#fffaf0', cu: 12, flat: true }));
      txt(ctx, s, 0, size * 0.36, { size, weight: 900, maxW: ws - 40 }); ctx.restore();
    });
    if (it.val != null && (it.vt == null || tm.since(it.vt) >= 0)) {
      const vv = Array.isArray(it.val) ? it.val : [[0, it.val]], cur = vv.reduce((a, q, i) => (i === 0 || tm.since(q[0]) >= 0 ? q : a), vv[0]);
      let size = vs, pop = 1; if (it.big) { const q = tm.since(it.big[0]); size = lerp(vs, it.big[1], q < 0 ? 0 : ease.outBack(seg(q, 0, 0.34))); } if (it.vt != null) pop = 1.5 - 0.5 * ease.outCubic(seg(tm.since(it.vt), 0, 0.2));
      const room = it.up != null ? (w / 2 - IN - 16) - (measure(ctx, cur[1], vs, { weight: 900 }) / 2 + vs * 1.25) : 0;
      const vcx = it.row ? (split + w / 2 - IN) / 2 : Math.min(0, room), vTop = it.row ? -h / 2 : split, vBot = it.row ? h / 2 : h / 2 - IN - HF - HO - (HF ? 10 : 0), vcy = (vTop + vBot) / 2, mw = (it.row ? w / 2 - IN - split : w - IN * 2) - 40;
      ctx.save(); ctx.translate(vcx, vcy); ctx.scale(pop, pop); const vw = txt(ctx, cur[1], 0, size * 0.355, { size, weight: 900, maxW: mw, color: it.vc || INK }); ctx.restore();
      (it.strike || []).forEach((c, i) => { const q = tm.k(c, 0.32); if (q > 0) penLine(ctx, wob(vcx - vw / 2 - 20, vcy + size * (0.06 + i * -0.16), vcx + vw / 2 + 22, vcy + size * (-0.05 + i * 0.17), 60 + i * 9 + sd, 4), ease.inOutSine(q), Math.max(9, size * 0.11)); });
      if (it.up != null) {                                            // 손으로 그린 위 화살표 (값을 더 부름)
        const q = tm.k(it.up, 0.4), ax = vcx + vw / 2 + size * 0.82, s = size * 0.92; if (q > 0) { penLine(ctx, wob(ax - 4, vcy + s * 0.62, ax + 4, vcy - s * 0.6, 12, 3).map(([a, b], i) => [a + Math.sin(i / 7) * 3, b]), seg(q, 0, 0.6), 13);
          penLine(ctx, [[ax - s * 0.34, vcy - s * 0.2], [ax - s * 0.14, vcy - s * 0.44], [ax + 4, vcy - s * 0.64]], seg(q, 0.55, 0.8), 13); penLine(ctx, [[ax + 4, vcy - s * 0.64], [ax + s * 0.2, vcy - s * 0.4], [ax + s * 0.36, vcy - s * 0.22]], seg(q, 0.75, 1), 13); }
      }
    }
    let fy = h / 2 - IN - HO - HF - 4;
    fx.forEach(([c, s, z = 110, wt = 1], i) => {                       // 빨간 펜 손글씨 (왼쪽부터 써짐)
      const q = tm.k(c, 0.12 + 0.045 * String(s).length); if (q > 0) {
        const fw = Math.min(w - 70, measure(ctx, s, z, { css: PEN })); ctx.save(); ctx.translate(0, fy + z * 0.72); ctx.rotate(-0.022); if (q < 1) { ctx.beginPath(); ctx.rect(-fw / 2 - 20, -z * 1.2, (fw + 40) * q, z * 2); ctx.clip(); }
        txt(ctx, s, 0, 0, { css: PEN, weight: 400, size: z, color: RED, stroke: RED, sw: 0.008 + 0.022 * wt, maxW: w - 70 }); ctx.restore();
      } fy += z * 1.02;
    });
    if (it.foot) txt(ctx, it.foot, 0, h / 2 - IN - 20, { size: it.fs || 40, weight: 600, color: '#5a5044', maxW: w - 70 });
    ctx.restore();
    if (qk > 0) { ctx.save(); ctx.globalAlpha *= (1 - ql) * qk; ctx.fillStyle = '#0a0f18'; edge(ctx, w + 2, h + 2, Math.min(46, h * 0.16)); ctx.fill(); ctx.restore(); }
    // ---- 테이프
    if (off < 0) { const tk = seg(inA, 0.12, 0.26), hung = it.tilt != null && tm.since(it.tilt) >= 0; if (tk > 0) { tape(ctx, -tx, ty, 92, -0.55, sd % 3, tk); if (hung) tape(ctx, tx - 12, ty + 12, 60, 0.75, (sd + 1) % 3, tk * 0.9); else tape(ctx, tx, ty, 92, 0.55, (sd + 1) % 3, tk); } }
    X.hpCover(ctx, -hw, -hh, hw, hh); M.recLocal(ctx, -hw, -hh, hw, hh, { t: 'hp_sheet' });
    ctx.restore();
    if (it.notes) { ctx.globalAlpha *= 1 - (1 - ql) * qk; notes(ctx, it, tm, hw * sc, hh * sc, dim); if (N12(it, tm) > 5) X.hpCover(ctx, -hw * sc - 80, -hh * sc, hw * sc + 80, hh * sc + 90); }
    ctx.restore();
  }
  const N12 = (it, tm) => (it.notes || []).reduce((a, [c, n]) => (tm.since(c) >= 0 ? n : a), 0);
})();
