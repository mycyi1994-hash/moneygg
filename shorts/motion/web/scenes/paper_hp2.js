// 집값 편(housing) 전용 조각: hp_pane(초점 나간 창밖 · 흐린 낮 배경) · hp_sheet(시세 종이). 기준 = docs/편/housing/08_화면고침.md.
// 부르는 쪽은 파이썬 도우미 shorts/motion/eps/_hp_parts2.py (pane · glass · backdrop · sheet · grid) — 파라미터 뜻도 거기에.
//
//   hp_pane   유리창 (x=960, y=440, 2040×1180). 겹 = 렌즈로 흐린 거리(코드로 그린 하늘·건물·창·간판·가로등·젖은 길) → 흐르는 차 불빛·바뀌는 신호등 → 유리(가게 안 불빛 비침·빛줄기·먼지·지문·물방울) → 문틀.
//             조용한 판(calm·day)은 먼 풍경이 한쪽으로 한결같이 흐르고(초당 28px·44px) 창턱 위로 차 불빛 두 줄이 엇갈려 지나감 = 막대·숫자만 있는 장면이 완성본에서 '멈춤'으로 안 잡힘 (2026-12-28). it.flow = 그 빠르기 배수.
//             진짜 영상을 하나도 안 부름 = '진짜 자료'로 세지 않음(검사 상자 없음). day = 우리 사진을 아주 세게 흐린 낮 바탕(문틀 없음).
//   hp_sheet  테이프로 붙인 종이 한 장(딱지·손글씨·쪽지·떨어지기) 또는 grid = 종이 여러 장 + '계약' 도장.
//   시각 자리에는 초(그림 시작 기준) · cue 이름 · 'cue+0.3'/'cue-0.2' 를 다 씀. 조각이 나온 순간(0초)이거나 그 전이면 움직임 없이 다 된 그림.
//
//   다른 파일이 쓰는 것: X.hpCover(ctx, x0, y0, x1, y1) = 유리를 가린 상자를 알림(지금은 진짜 영상 상자가 없어 아무 일도 안 함 — 부르는 쪽이 깨지지 않게 남겨 둠) ·
//                       X.hpNote(ctx, x, y, 크기, 돌림, 번호, 들림 0~1) = 집 그림 노란 쪽지 한 장 · X.hpAmb() = 지금 유리창의 어두움(0~1)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, ease = M.ease, TAU = Math.PI * 2;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); X.SELF[name] = self; };
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = M.lerp;
  const INK = '#1d1712', RED = '#d8453a', PAPER = '#f4ecd8', NOTE = '#ffe066', WARM = '255,208,138';
  const PEN = '"NanumPen", "Gaegu", cursive';
  const FW = 2040, FH = 1180;                                         // 덮는 크기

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

  X.hpCover = () => {};                                               // 예전: 비친 진짜 영상이 가려진 만큼 줄여 셈 → 이제 셀 영상이 없음
  X.hpAmb = () => (X.HPG && X.HPG.t === X.S.t ? X.HPG.dim : 0);

  // ================================================================ 유리 겉·문틀 (한 번 그려 두고 다시 씀)
  // 유리 겉: 먼지 점 · 지문 · 닦은 자국 · 마른 물방울 (한 번만 그림. 떼고 남은 테이프 조각은 정체 모를 네모로 보여 뺌)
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
  // ================================================================ hp_pane: 초점 나간 창밖 (진짜 영상 없음)
  // 진짜 카메라가 하는 일을 그대로 셈: 장면(하늘·건물·창·간판·가로등·젖은 길)을 '빛의 세기'로 그린 뒤 조리개 모양 원반으로 번지게 하고(가장자리로 갈수록 고양이 눈처럼 눌림),
  // 필름처럼 눌러 담음 → 불빛 하나하나가 저절로 둥근 빛망울이 됨. 움직이는 차 불빛은 같은 원반을 screen 으로 얹음(필름 곡선과 같은 셈).
  const PW = 1100, PH = 640;                                          // 반 크기 판 (화면보다 사방으로 60~80px 넉넉 — 흔들려도 끝이 안 보임)
  const L3 = { warm: [1, 0.66, 0.30], soft: [1, 0.80, 0.52], neu: [1, 0.90, 0.72], cool: [0.66, 0.84, 1], fluo: [0.82, 1, 0.90], tung: [1, 0.46, 0.14], white: [1, 0.88, 0.68], xen: [0.86, 0.94, 1],
    red: [1, 0.016, 0.010], green: [0.012, 1, 0.36], blue: [0.10, 0.32, 1], yel: [1, 0.60, 0.03], pink: [1, 0.20, 0.48], mint: [0.20, 0.95, 0.72], amb: [1, 0.40, 0.03] };
  // hz 지평선·vx 길 끝(가운데가 0) · sky 위→아래 · amb 벽이 받는 빛 · win 불 켜진 창 비율 · winI 창 세기 · shop 가게 불 · lamp 가로등 [색, 세기] · wet 젖은 길 · cars 차 수 · R 번짐(px) · ev 노출 · dim 종이가 어두워지는 만큼
  const MOOD = {
    rain:   { hz: 110, vx: 330, sky: ['#060911', '#10141f', '#262732'], wall: [30, 34, 46], win: 0.34, winI: 1.0, shop: 0.85, sign: 1.0, lamp: ['soft', 2.6], wet: 0.62, cars: 1.0, R: 46, ev: 1.0, dim: 0.28 },
    dusk:   { hz: 130, vx: 300, sky: ['#12264a', '#2f4f82', '#8b8fae'], wall: [44, 58, 88], win: 0.36, winI: 0.9, shop: 0.8, sign: 0.75, lamp: ['warm', 2.0], wet: 0.10, cars: 1.0, R: 42, ev: 1.0, dim: 0.14 },
    night:  { hz: 120, vx: 360, sky: ['#04060b', '#090c14', '#1d1a1c'], wall: [22, 23, 30], win: 0.16, winI: 0.8, shop: 0.42, sign: 0.6, lamp: ['tung', 2.4], wet: 0.14, cars: 0.55, R: 48, ev: 1.0, dim: 0.36 },
    cloudy: { hz: 120, vx: 320, sky: ['#aab4bd', '#c4cbd0', '#d6d9d8'], wall: [146, 146, 142], win: 0.10, winI: 0.35, shop: 0.4, sign: 0.35, lamp: null, wet: 0.05, cars: 0.8, R: 40, ev: 1.0, dim: 0, day: true },
  };
  // 원반 흐림: ch = [빨강·초록·파랑] 빛의 세기(선형). rim = 테두리가 밝은 정도, eye = 가장자리에서 눌리는 정도. 줄마다 누적합을 써서 반지름만큼만 셈
  function lens(ch, W, H, R, rim = 0.3, eye = 0.5) {
    const tab = (r) => { const n = Math.ceil(r) + 1, w = new Int16Array(2 * n + 1).fill(-1); for (let d = -n; d <= n; d++) { const q = r * r - d * d; if (q >= 0) w[d + n] = Math.floor(Math.sqrt(q)); } return [n, w]; };
    return ch.map((src, ci) => {
      const Rc = R * [1.035, 1, 0.965][ci], sum = new Float64Array((W + 1) * H), out = new Float32Array(W * H);     // 색마다 원반 크기가 조금 다름 = 렌즈의 색 번짐(테두리의 옅은 보라·초록)
      for (let y = 0; y < H; y++) { let s = 0; const o = y * (W + 1), i = y * W; for (let x = 0; x < W; x++) { s += src[i + x]; sum[o + x + 1] = s; } }
      const [nv, wv] = tab(Rc * 1.14), a = 1 / (Math.PI * Rc * Rc * (1 - rim * 0.7));
      [[Rc, a], [Rc * 0.84, -a * rim]].forEach(([r, g]) => {
        const [n, w] = tab(r);
        for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
          const ox = Math.round(-eye * R * (x - W / 2) / (W / 2)), oy = Math.round(-eye * R * (y - H / 2) / (W / 2)); let s = 0;
          for (let d = -n; d <= n; d++) {
            const wa = w[d + n], e = d - oy + nv; if (wa < 0 || e < 0 || e > 2 * nv) continue; const wb = wv[e]; if (wb < 0) continue;
            let x0 = Math.max(-wa, ox - wb) + x, x1 = Math.min(wa, ox + wb) + x + 1; if (x0 < 0) x0 = 0; if (x1 > W) x1 = W; if (x1 <= x0) continue;
            let yy = y + d; if (yy < 0) yy = 0; else if (yy >= H) yy = H - 1; const q = yy * (W + 1); s += sum[q + x1] - sum[q + x0];
          }
          out[y * W + x] += s * g;
        }
      });
      return out;
    });
  }
  const LUT = Float32Array.from({ length: 256 }, (_, i) => Math.pow(i / 255, 2.2));
  function develop(ch, W, H, ev, sat = 1.06, sd = 1, gr = 0.013) {                  // 빛의 세기 → 화면 색 (밝은 곳은 필름처럼 눌림) + 아주 고운 필름 입자
    const c = M.canvas(W, H), g = c.getContext('2d'), im = g.createImageData(W, H), d = im.data, r = M.rng(900 + sd);
    const g8 = Float32Array.from({ length: 4097 }, (_, i) => Math.pow(1 - Math.exp(-(i / 4096) * (i / 4096) * 8), 1 / 2.2)), f = (x) => g8[Math.min(4096, Math.round(Math.sqrt(Math.max(0, x) * ev / 8) * 4096))], [cr, cg, cb] = ch;
    for (let i = 0, n = W * H; i < n; i++) {
      const v0 = f(cr[i]), v1 = f(cg[i]), v2 = f(cb[i]), l = v0 * 0.3 + v1 * 0.59 + v2 * 0.11, q = (r() + r() - 1) * gr, j = i * 4;
      d[j] = clamp(l + (v0 - l) * sat + q) * 255; d[j + 1] = clamp(l + (v1 - l) * sat + q) * 255; d[j + 2] = clamp(l + (v2 - l) * sat + q) * 255; d[j + 3] = 255;
    }
    g.putImageData(im, 0, 0); return c;
  }
  const GAIN = 6;                                                     // 빛 그림(8비트) 하나가 담는 가장 센 빛
  const em = (c, I) => `rgb(${L3[c].map((v) => Math.round(255 * Math.pow(Math.min(1, v * I / GAIN), 1 / 2.2))).join(',')})`;
  function cityPlate(name, seed, calm, soft) {
    const S = calm ? 0.25 : 0.5, W = Math.round(PW * 2 * S), H = Math.round(PH * 2 * S);
    return M.cached(`hp-city-${name}-${seed}-${calm ? 1 : 0}-${soft || 1}`, W, H, (out) => {
      const m = MOOD[name], r = M.rng(1300 + seed * 37), F = 1500, sg = seed % 2 ? -1 : 1, day = !!m.day;
      const A = M.canvas(W, H), B = M.canvas(W, H), a = A.getContext('2d'), b = B.getContext('2d');              // a = 받은 빛(물건 색), b = 스스로 내는 빛
      [a, b].forEach((g) => { g.setTransform(S * sg, 0, 0, S, W / 2, H / 2); });
      const XY = (x, h, z) => [m.vx + F * x / z, m.hz + F * (1.55 - h) / z], pts = [], occ = [];
      const poly = (q) => { const p = new Path2D(); q.forEach(([x, y], i) => (i ? p.lineTo(x, y) : p.moveTo(x, y))); p.closePath(); return p; };
      const solid = (p, col, z) => { a.fillStyle = col; a.fill(p); b.fillStyle = '#000'; b.fill(p); if (z != null) occ.push([z, p]); };
      const glow = (p, c, I) => { b.fillStyle = em(c, I); b.fill(p); };
      const wallQ = (xw, z0, z1, h0, h1) => poly([XY(xw, h0, z0), XY(xw, h0, z1), XY(xw, h1, z1), XY(xw, h1, z0)]);
      const pick = (o) => { let q = r() * Object.values(o).reduce((s, v) => s + v, 0); for (const k in o) { q -= o[k]; if (q <= 0) return k; } return Object.keys(o)[0]; };
      const logn = () => Math.exp((r() + r() + r() - 1.5) * 1.5);       // 창마다 밝기가 크게 다름
      // 하늘
      let q = a.createLinearGradient(0, -PH, 0, m.hz); m.sky.forEach((c, i) => q.addColorStop(i / 2, c)); a.fillStyle = q; a.fillRect(-PW * 1.2, -PH, PW * 2.4, PH * 2); b.fillStyle = '#000'; b.fillRect(-PW * 1.2, -PH, PW * 2.4, PH * 2);
      if (day) for (let i = 0; i < 9; i++) { a.fillStyle = `rgba(${r() < 0.5 ? '255,255,255' : '150,162,174'},0.10)`; a.beginPath(); a.ellipse((r() - 0.5) * PW * 2, -PH + r() * PH * 0.9, 200 + r() * 320, 40 + r() * 60, 0, 0, TAU); a.fill(); }
      const tone = (k, j = 0.12) => `rgb(${m.wall.map((v, i) => Math.round(clamp(v * k * (1 + (r() - 0.5) * j * (i + 1) * 0.6), 0, 255))).join(',')})`;
      // 먼 아파트 동 (길 끝 언저리)
      for (let i = 0; i < 11; i++) {
        const z = 620 - i * 34, x = -230 + i * 37 + (r() - 0.5) * 70, w = 20 + r() * 34, h = 42 + r() * 52, p = poly([XY(x, 0, z), XY(x + w, 0, z), XY(x + w, h, z), XY(x, h, z)]); solid(p, tone(day ? 1.12 : 1.18 - i * 0.03), z);
        for (let f = 4; f < h - 3; f += 2.9) for (let u = 2; u < w - 2; u += 5.2) if (day) { const [X1, Y1] = XY(x + u, f, z); a.fillStyle = 'rgba(70,84,98,0.55)'; a.fillRect(X1, Y1, 8, 4); } else if (r() < m.win * 0.8) pts.push([...XY(x + u, f, z), z, pick({ soft: 5, neu: 3, warm: 2, cool: 1 }), 0.075 * logn() * m.winI]);
      }
      // 길 양쪽 건물 (왼쪽 = 길 건너, 오른쪽 = 우리 쪽)
      const rows = [[-17, 11, 3.3], [4.6, 7.5, 2.4]], todo = [];
      rows.forEach(([xw, zs]) => { let z = zs; while (z < 210) { const len = 9 + r() * 15, hh = r() < 0.22 ? 32 + r() * 22 : 10 + r() * 17; todo.push([z + len, xw, z, z + len, hh]); z += len + 0.8 + (r() < 0.25 ? 5 : 0); } });
      todo.sort((u, v) => v[0] - u[0]).forEach(([, xw, z0, z1, hh]) => {
        const k = day ? 0.72 + r() * 0.5 : 0.55 + r() * 0.75, xb = xw + (xw < 0 ? -1 : 1) * 12;
        if (z1 < 400) solid(poly([XY(xw, 0, z0), XY(xb, 0, z0), XY(xb, hh, z0), XY(xw, hh, z0)]), tone(k * 0.7), z0);          // 앞을 보는 벽
        solid(wallQ(xw, z0, z1, 0, hh), tone(k), z0);
        const shop = r() < 0.86, hot = m.shop * (0.5 + r() * 1.1), sc = pick({ white: 4, soft: 5, warm: 3, fluo: 1.2, cool: 0.8 });
        for (let f = 4.6; f < hh - 1.6; f += 3.1) { const busy = r();     // 층마다: 사무실처럼 다 켜진 층도, 다 꺼진 층도
          for (let u = z0 + 0.8; u < z1 - 1.6; u += 3) {
            const on = r() < (busy > 0.86 ? 0.85 : m.win), wq = wallQ(xw, u, u + 2, f, f + 1.6);
            if (day) { a.fillStyle = `rgba(${on ? '232,226,206' : '62,76,90'},0.62)`; a.fill(wq); } else { a.fillStyle = 'rgba(8,11,18,0.55)'; a.fill(wq); }
            if (on) { const c = busy > 0.86 ? pick({ fluo: 2, cool: 1, neu: 2 }) : pick({ soft: 5, neu: 2, warm: 3, tung: 1, cool: 0.7 }), I = m.winI * 0.75 * logn(); if (z0 < 70) glow(wq, c, I); else pts.push([...XY(xw, f + 0.8, u + 1), u, c, I * 0.05]); }
          } }
        if (shop) glow(wallQ(xw, z0 + 0.5, z1 - 0.5, 0.35, 2.7), sc, hot * 0.9);
        for (let u = z0 + 0.4; u < z1 - 2;) { const len = 2.4 + r() * 4, c = pick({ red: 3, blue: 2, green: 2, yel: 2.4, white: 3, pink: 0.8, amb: 1.6, mint: 0.8 }); if (r() < 0.82) { const s = wallQ(xw, u, Math.min(z1 - 0.3, u + len), 3.05, 4.15); if (day) { a.fillStyle = `rgba(${L3[c].map((v) => Math.round(60 + 150 * Math.sqrt(v))).join(',')},0.85)`; a.fill(s); } glow(s, c, m.sign * (0.5 + r() * 1.3)); } u += len + 0.3; }
        for (let u = z0 + 1; u < z1; u += 3.4 + r() * 5) if (r() < 0.7) {   // 튀어나온 세로 간판
          const c = pick({ red: 3, blue: 2, green: 2, yel: 2, white: 3, pink: 1, amb: 1.4 }), h0 = 4.2 + r() * 4, hs = 1.6 + r() * 3, s = xw < 0 ? 1 : -1, sq = poly([XY(xw, h0, u), XY(xw + s * 0.95, h0, u), XY(xw + s * 0.95, h0 + hs, u), XY(xw, h0 + hs, u)]);
          if (day) { a.fillStyle = `rgba(${L3[c].map((v) => Math.round(70 + 140 * Math.sqrt(v))).join(',')},0.9)`; a.fill(sq); } glow(sq, c, m.sign * (0.45 + r() * 1.1));
        }
      });
      // 길
      const road = poly([XY(-15, 0, 2), XY(-15, 0, 900), XY(3.2, 0, 900), XY(3.2, 0, 2)]), ground = poly([[-PW * 1.2, m.hz + 3], [PW * 1.2, m.hz + 3], [PW * 1.2, PH], [-PW * 1.2, PH]]);
      a.save(); a.clip(ground); q = a.createLinearGradient(0, m.hz, 0, PH);
      if (day) { q.addColorStop(0, '#9a9d9e'); q.addColorStop(1, '#74777a'); } else { const w = m.wall; q.addColorStop(0, `rgb(${w.map((v) => Math.round(v * 1.05)).join(',')})`); q.addColorStop(1, `rgb(${w.map((v) => Math.round(v * 0.5)).join(',')})`); }
      a.fillStyle = q; a.fill(road);
      for (let z = 3; z < 90; z += 7) { a.fillStyle = day ? 'rgba(240,240,232,0.7)' : 'rgba(150,150,150,0.35)'; a.fill(poly([XY(-7.7, 0, z), XY(-7.5, 0, z), XY(-7.5, 0, z + 3.4), XY(-7.7, 0, z + 3.4)])); }
      a.restore();
      // 젖은 길에 비친 불빛: 지평선 아래로 뒤집어 길게 늘임
      if (m.wet > 0) {
        const T0 = M.canvas(W, H), t = T0.getContext('2d'), hy = H / 2 + m.hz * S; t.globalCompositeOperation = 'lighter'; const n = 26;
        for (let i = 0; i < n; i++) { const f = 0.55 + 1.5 * i / n; t.globalAlpha = 0.11 * (1 - 0.6 * i / n); t.setTransform(1, 0, 0, -f, 0, hy + hy * f); t.drawImage(B, 0, 0, W, hy, 0, 0, W, hy); }
        b.save(); b.clip(ground); b.globalCompositeOperation = 'lighter'; b.globalAlpha = Math.min(1, m.wet * 1.25); b.setTransform(1, 0, 0, 1, 0, 0); b.drawImage(T0, 0, 0); b.restore();
      }
      // 가로등 줄 · 나무
      if (m.lamp) [-14.4, 1.9].forEach((x, j) => { for (let z = 17 + j * 11 + r() * 6; z < 200; z += 27 + z * 0.12) pts.push([...XY(x + (j ? -1.4 : 1.4), 7.6, z), z, m.lamp[0], m.lamp[1] * Math.pow(24 / Math.max(24, z), 0.95), 1]); });
      for (let z = 118; z > 8; z -= 9 + r() * 7) [-14.6, 2.9].forEach((x, j) => {
        if (r() < 0.36 || (j && z < 12)) return; const zz = z + j * 3, hc = 4.6 + r() * 1.4, tr = 1.6 + r() * 0.9, [tx, ty] = XY(x, 0, zz), [, ty2] = XY(x, hc, zz), tw = F * 0.22 / zz;
        solid(poly([[tx - tw / 2, ty], [tx + tw / 2, ty], [tx + tw / 2, ty2], [tx - tw / 2, ty2]]), day ? '#4a443c' : '#07090c', zz);
        for (let i = 0; i < 46; i++) { const g0 = r() * TAU, g1 = Math.sqrt(r()) * tr, [lx, ly] = XY(x + Math.cos(g0) * g1, hc + Math.sin(g0) * g1 * 0.8, zz), lr = F * (0.22 + r() * 0.34) / zz, p = new Path2D(); p.ellipse(lx, ly, lr, lr * 0.8, r() * 3, 0, TAU);
          const v = 0.6 + r() * 0.8; solid(p, day ? `rgb(${Math.round(86 * v)},${Math.round(104 * v)},${Math.round(70 * v)})` : name === 'dusk' ? `rgb(${Math.round(20 * v)},${Math.round(30 * v)},${Math.round(44 * v)})` : `rgb(${Math.round(14 * v)},${Math.round(18 * v)},${Math.round(16 * v)})`, i % 3 ? null : zz); }
      });
      // 빛의 세기로 바꿔 → 점 불빛을 얹고 → 렌즈로 흐림 → 인화
      const da = a.getImageData(0, 0, W, H).data, db = b.getImageData(0, 0, W, H).data, ch = [0, 1, 2].map(() => new Float32Array(W * H)), R = m.R * S * (calm ? 1.65 : 1) * (soft || 1);
      for (let i = 0, n = W * H; i < n; i++) for (let k = 0; k < 3; k++) ch[k][i] = LUT[da[i * 4 + k]] * 1.05 + LUT[db[i * 4 + k]] * GAIN;
      const t2 = M.canvas(4, 4).getContext('2d');
      pts.forEach(([x, y, z, c, I, big]) => {
        if (occ.some(([oz, p]) => oz < z - 0.5 && t2.isPointInPath(p, x, y)) && !(big && r() < 0.35)) return;
        const put = (yy, k) => { const u = Math.round(W / 2 + sg * x * S), v = Math.round(H / 2 + yy * S); if (u < 0 || u >= W || v < 0 || v >= H) return; for (let j = 0; j < 3; j++) ch[j][v * W + u] += L3[c][j] * I * k * Math.PI * R * R; };
        put(y, 1); if (m.wet > 0.02) { const y1 = 2 * m.hz - y, len = 40 + Math.abs(m.hz - y) * 0.9, n = Math.ceil(len * S); for (let j = 0; j < n; j++) put(y1 - len * 0.4 + len * j / n, m.wet * 3.0 * Math.sin(Math.PI * Math.sqrt((j + 0.5) / n)) / n * (big ? 1 : 0.6)); }
      });
      const c = develop(lens(ch, W, H, R, calm ? 0.05 : 0.3, 0.42), W, H, m.ev * (calm ? 0.62 : 1), 1.08, seed, calm ? 0.002 : 0.009); out.filter = `blur(${calm ? 1.6 : 0.9}px)${day ? ' contrast(1.16) saturate(1.2) brightness(1.04)' : ''}`; out.drawImage(c, 0, 0); out.filter = 'none';
    });
  }
  // 진짜 사진을 아주 세게 흐린 낮 배경 (유리창틀 없음). key = 사진 이름
  const DAYS = { sanggye: { img: 'hp_cm_sanggye', R: 30, crop: [0.02, 0.10, 0.96, 0.86], ev: 1.0 }, aptrows: { img: 'hp_cm_aptrows', R: 30, crop: [0, 0, 1, 0.78], ev: 1.0 }, seoul2012: { img: 'hp_cm_seoul2012', R: 30, crop: [0, 0.05, 1, 0.75], ev: 1.0 } };
  function dayPlate(key, calm, soft) {                                // soft = 흐린 정도 배수 (1 = 기본, 작을수록 또렷)
    const S = 0.25, W = Math.round(PW * 2 * S), H = Math.round(PH * 2 * S);
    return M.cached(`hp-day-${key}-${calm ? 1 : 0}-${soft || 1}`, W, H, (out) => {
      const q = DAYS[key], im = X.imgs[q.img]; if (!im || !im.width) { console.error(`hp_pane: 사진 ${q.img} 없음`); return; }
      const c0 = M.canvas(W, H), g = c0.getContext('2d'), [x0, y0, w0, h0] = q.crop, sw0 = im.width * w0, sh0 = im.height * h0, k = Math.max(W / sw0, H / sh0), sw = W / k, sh = H / k;
      g.drawImage(im, im.width * x0 + (sw0 - sw) / 2, im.height * y0 + (sh0 - sh) / 2, sw, sh, 0, 0, W, H);
      const d = g.getImageData(0, 0, W, H).data, ch = [0, 1, 2].map(() => new Float32Array(W * H));
      for (let i = 0, n = W * H; i < n; i++) { const l = (d[i * 4] * 0.3 + d[i * 4 + 1] * 0.59 + d[i * 4 + 2] * 0.11) / 255, up = 1 + 2.4 * Math.pow(clamp((l - 0.72) / 0.28), 2); for (let j = 0; j < 3; j++) ch[j][i] = LUT[d[i * 4 + j]] * up * 1.5; }   // 밝은 벽은 원래 더 밝았던 만큼 되살림
      const c = develop(lens(ch, W, H, q.R * S * 2 * (calm ? 0.95 : 0.66) * (soft || 1), 0.18, 0.3), W, H, q.ev, 1.12, 3, 0.0015); out.filter = 'blur(1.2px) contrast(1.28) saturate(1.55)'; out.drawImage(c, 0, 0); out.filter = 'none';
    });
  }
  function cloud() { return M.cached('hp-cloud', 350, 40, (g) => { const q = g.createLinearGradient(0, 0, 350, 0); [[0, 0], [0.2, 0.18], [0.42, 0.9], [0.62, 1], [0.84, 0.2], [1, 0]].forEach(([p, a]) => q.addColorStop(p, `rgba(12,18,30,${a})`)); g.fillStyle = q; g.fillRect(0, 0, 350, 40); }); }
  // 빛망울 한 알 (움직이는 차 불빛·신호등): 테두리가 조금 밝고, 속에 아주 옅은 나이테와 먼지
  function orb(c, I) {
    return M.cached(`hp-orb-${c}-${Math.round(I * 10)}`, 132, 132, (g) => {
      const n = 132, R = 60, im = g.createImageData(n, n), r = M.rng(77), dots = Array.from({ length: 5 }, () => [(r() - 0.5) * 80, (r() - 0.5) * 80, 3 + r() * 7]);
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
        const dx = x - n / 2 + 0.5, dy = y - n / 2 + 0.5, d = Math.hypot(dx, dy), i = (y * n + x) * 4; let p = d < R * 0.84 ? 0.76 + 0.05 * Math.sin(d * 0.55) * (d / R) : lerp(0.76, 1, clamp((d / R - 0.84) / 0.09));
        dots.forEach(([u, v, s]) => { const e = Math.hypot(dx - u, dy - v) / s; if (e < 1) p *= 1 - 0.09 * (1 - e * e); });
        for (let k = 0; k < 3; k++) { const e = clamp((R * [1.03, 1, 0.97][k] - d) / 2.4 + 0.5); im.data[i + k] = 255 * Math.pow(1 - Math.exp(-L3[c][k] * I * p * e), 1 / 2.2); } im.data[i + 3] = 255;
      }
      g.putImageData(im, 0, 0);
    });
  }
  function halo(c) { return M.cached('hp-halo-' + c, 200, 200, (g) => { const q = g.createRadialGradient(100, 100, 0, 100, 100, 100), k = L3[c].map((v) => Math.round(255 * Math.pow(v, 1 / 2.2))).join(','); [[0, 0.5], [0.2, 0.3], [0.5, 0.09], [1, 0]].forEach(([p, a]) => q.addColorStop(p, `rgba(${k},${a})`)); g.fillStyle = q; g.fillRect(0, 0, 200, 200); }); }
  function shade2() { return M.cached('hp-carbody', 200, 140, (g) => { g.filter = 'blur(14px)'; g.fillStyle = '#04060a'; g.beginPath(); g.roundRect(34, 30, 132, 84, 26); g.fill(); g.filter = 'none'; }); }
  function light(o, x, y, R, c, I, a, soft) {                          // 원반 하나를 screen 으로 (가장자리로 갈수록 고양이 눈)
    if (a <= 0.01 || Math.abs(x) > PW + R || Math.abs(y) > PH + R) return; const f = Math.min(1.1, Math.hypot(x, y) / 1000), sq = 1 - 0.30 * f * f;
    o.save(); o.globalAlpha = a; o.translate(x, y); o.rotate(Math.atan2(y, x)); o.scale(sq, 1); const s = R * 132 / 120 * 2 * (120 / 120); o.drawImage(orb(c, I), -s / 2, -s / 2, s, s);
    o.globalAlpha = a * 0.34 * (soft || 1); o.drawImage(halo(c), -R * 3.2, -R * 3.2, R * 6.4, R * 6.4); o.restore();
  }
  const step = (t, per, ph, on) => { const q = ((t + ph) % per + per) % per; return q < on; };
  function traffic(o, m, seed, T, calm, amount, soft) {
    const F = 1500, sg = seed % 2 ? -1 : 1, v0 = calm ? 0.65 : 1, tt = T * v0 + 40 + seed * 7.3, R0 = m.R * (calm ? 1.55 : 1) * (soft || 1), I0 = calm ? 0.5 : 1, day = !!m.day, r = M.rng(4100 + seed * 19);
    const at = (x, h, z) => [sg * (m.vx + F * x / z), m.hz + F * (1.55 - h) / z], cyc = 17, go = ((T * (calm ? 0.6 : 1) + 6 + (seed * 5.3) % 11) % cyc);   // 신호: 0~8 초록 · 8~10 노랑 · 10~17 빨강
    o.globalCompositeOperation = 'source-over';
    const cars = [];
    [[-2.8, 1, 5.2], [-5.9, 1, 6.1], [-9.4, -1, 6.8], [-12.5, -1, 5.6]].forEach(([x, dir, v], li) => { const n = Math.round((li % 2 ? 6 : 7) * m.cars * (amount == null ? 1 : amount)), Z = 150; for (let i = 0; i < n; i++) { const j = r(), k = r(), z = 2.2 + ((((i + j * 0.6) / n * Z + dir * v * tt * (0.55)) % Z) + Z) % Z; cars.push([z, x + (k - 0.5) * 0.5, dir, k, i]); } });
    cars.sort((a, b) => b[0] - a[0]).forEach(([z, x, dir, k, i]) => {
      const far = clamp((150 - z) / 26), near = clamp((z - 2.2) / 1.4), a = far * near * (calm ? 0.8 : 1), R = R0 * (1 - 0.7 / z) + F * 0.05 / z; if (a <= 0.01) return;
      const [cx, cy] = at(x, 0.75, z), bw = F * 1.9 / z, bh = F * 1.5 / z;
      if (z < 60) { o.globalCompositeOperation = 'source-over'; o.globalAlpha = a * (day ? 0.5 : 0.42) * clamp((60 - z) / 25); o.drawImage(shade2(), cx - (bw + R) * 0.76, cy - (bh + R) * 0.86, (bw + R) * 1.52, (bh + R) * 1.62); }
      o.globalCompositeOperation = 'screen';
      const brake = dir > 0 && go > 8 && z > 22, c = dir > 0 ? 'red' : k < 0.3 ? 'xen' : k < 0.8 ? 'white' : 'soft', I = I0 * (dir > 0 ? (brake ? 2.6 : 1.1) : 2.0 * Math.pow(30 / Math.max(14, z), 0.35)) * (day ? (dir > 0 ? 0.7 : 0.25) : 1);
      [-0.68, 0.68].forEach((dx) => { const [lx, ly] = at(x + dx, dir > 0 ? 0.85 : 0.68, z); light(o, lx, ly, R, c, I, a);
        const wet = (m.wet || 0.05) * (dir > 0 ? 0.8 : 1), [, wy] = at(x, -0.85, z); if (!day) { o.save(); o.globalAlpha = a * wet * 0.8; o.drawImage(halo(c), lx - R * 1.15, ly + R * 0.2, R * 2.3, (wy - ly) * 1.7 + R * 3.4); o.restore(); } });   // 길에 길게 비친 빛
      if (dir > 0 && k > 0.86 && step(T, 0.9, k * 5, 0.45)) { const [lx, ly] = at(x + 0.72, 0.9, z); light(o, lx, ly, R, 'amb', 1.6 * I0, a); }                         // 깜빡이
    });
    // 신호등 (길 건너·횡단보도)
    o.globalCompositeOperation = 'screen';
    const sig = go < 8 ? 'green' : go < 9.6 ? 'yel' : 'red', sh = { green: 0.5, yel: 0, red: -0.5 }[sig], fl = 1 - 0.65 * Math.exp(-Math.min(go, Math.abs(go - 8), Math.abs(go - 9.6)) * 14);
    [[-3.4, 5.6, 44, 1.5], [-10, 5.6, 48, 1.1]].forEach(([x, h, z, I]) => { const [lx, ly] = at(x + sh, h, z); light(o, lx, ly, R0, sig, I * I0 * (day ? 0.9 : 1.2), fl); });
    { const [lx, ly] = at(2.6, 2.75, 15), w = go < 8 ? 'red' : 'green'; light(o, lx, ly + (w === 'red' ? -12 : 12), R0 * 0.96, w, 1.2 * I0, w === 'green' && go > 13 ? (step(T, 1, 0, 0.55) ? 1 : 0.1) : 1); }
    o.globalCompositeOperation = 'source-over'; o.globalAlpha = 1;
  }
  // 조용한 바탕(calm·day)이 한쪽으로 한결같이 흐름: 빠르기 v(px/초)로 곧게 가다 끝(±A)에서 둥글게 돌아섬 (사인으로 흔들면 양 끝에서 멎어 '멈춤'으로 잡힘). 시작부터 제 빠르기
  function flow(T, A, v, dir) { const K = 0.97, H = 2.3 * A / v, th = Math.PI * T / H - 1.36; return dir * A * Math.asin(K * Math.sin(th)) / Math.asin(K); }
  // 앞길을 가로지르는 차(조용한 창): 앞불빛·꼬리등 한 쌍씩 두 줄이 서로 반대로, 같은 빠르기로 지나감. 창턱 바로 위 낮은 자리라 막대의 글과 겹치지 않음
  function crossing(o, m, seed, T, soft, amount) {
    const r = M.rng(5200 + seed * 23), R0 = m.R * 1.55 * soft; o.globalCompositeOperation = 'screen';
    [[172, 1, 128, 0.86], [224, -1, 164, 1.08]].forEach(([y, dir, v, k]) => {
      const n = Math.round(6 * amount), L = 2 * PW + 700; for (let i = 0; i < n; i++) {
        const u = ((((i + r() * 0.55) / n * L + T * v) % L) + L) % L - L / 2, x = dir * u, len = (118 + r() * 60) * k, c = r() < 0.6 ? 'white' : 'soft', dy = (r() - 0.5) * 14;
        light(o, x + dir * len / 2, y + dy, R0 * k, c, 0.7, 0.8, soft); light(o, x - dir * len / 2, y + dy - 5, R0 * k * 0.94, 'red', 0.77, 0.8, soft);
      }
    });
    o.globalCompositeOperation = 'source-over'; o.globalAlpha = 1;
  }
  // 비 온 뒤 유리의 물방울: 방울마다 창밖을 거꾸로 담음 (또렷 — 유리는 초점이 맞는 자리)
  function drops(seed, plate) {
    return M.cached('hp-drops-' + seed, FW, FH, (g) => {
      const r = M.rng(2600 + seed * 23), sx = plate.width / (PW * 2), one = (x, y, R) => {
        const h = R * (1.08 + r() * 0.3), w = R * (0.86 + r() * 0.22); g.save(); g.translate(x, y); g.rotate((r() - 0.5) * 0.5); const p = () => { g.beginPath(); g.ellipse(0, 0, w, h, 0, 0, TAU); };
        g.fillStyle = 'rgba(2,4,8,0.34)'; g.beginPath(); g.ellipse(1.2, R * 0.16, w * 1.05, h * 1.03, 0, 0, TAU); g.fill();
        g.save(); p(); g.clip(); const k = 11, cx = (x + PW - FW / 2 + FW / 2 - 0) * sx, cy = (y + PH) * sx, sw = w * 2 * k * sx, sh = h * 2 * k * sx, X0 = clamp(cx - sw / 2, 0, Math.max(0, plate.width - sw)), Y0 = clamp(cy - sh / 2, 0, Math.max(0, plate.height - sh));
        g.scale(-1, -1); g.filter = 'brightness(1.25) contrast(1.1)'; g.drawImage(plate, X0, Y0, Math.min(sw, plate.width), Math.min(sh, plate.height), -w, -h, w * 2, h * 2); g.filter = 'none'; g.scale(-1, -1);
        const q = g.createRadialGradient(0, h * 0.12, R * 0.3, 0, 0, R * 1.24); q.addColorStop(0, 'rgba(0,0,0,0)'); q.addColorStop(0.72, 'rgba(0,2,6,0.10)'); q.addColorStop(1, 'rgba(0,2,6,0.74)'); g.fillStyle = q; g.fillRect(-w - 2, -h - 2, w * 2 + 4, h * 2 + 4); g.restore();
        if (R > 3) { g.strokeStyle = 'rgba(214,228,248,0.42)'; g.lineWidth = Math.max(0.7, R * 0.09); g.beginPath(); g.ellipse(0, 0, w * 0.86, h * 0.86, 0, 0.5, 1.9); g.stroke(); g.fillStyle = 'rgba(255,255,255,0.85)'; g.beginPath(); g.ellipse(-w * 0.34, -h * 0.46, R * 0.14, R * 0.09, -0.6, 0, TAU); g.fill(); }
        g.restore();
      };
      g.translate(FW / 2, FH / 2); const box = (R) => [(r() - 0.5) * (FW - R), (r() - 0.5) * (FH - R)];
      for (let i = 0; i < 1500; i++) { const [x, y] = box(4); one(x, y, 0.9 + r() * 1.7); }
      for (let i = 0; i < 330; i++) { const [x, y] = box(10); one(x, y, 2.6 + r() * r() * 6.5); }
      for (let i = 0; i < 46; i++) { const [x, y] = box(30); one(x, y, 9 + r() * 8.5); }
      for (let i = 0; i < 9; i++) { let [x, y] = box(200); const n = 6 + Math.floor(r() * 10); for (let j = 0; j < n; j++) { y += 14 + r() * 26; x += (r() - 0.5) * 5; one(x, y, 1.6 + r() * 3.4); } one(x, y + 20, 10 + r() * 6); }   // 흘러내린 자국
    });
  }
  function runner(ctx, seed, T, plate) {                              // 천천히 흘러내리는 방울 둘 (멈췄다 미끄러짐)
    const im = M.cached('hp-drop1-' + seed, 60, 76, (g) => { const s = drops(seed, plate); void s; g.translate(30, 40); const p = () => { g.beginPath(); g.moveTo(0, -30); g.bezierCurveTo(13, -14, 17, 2, 16, 12); g.bezierCurveTo(14, 27, -14, 27, -16, 12); g.bezierCurveTo(-17, 2, -13, -14, 0, -30); };
      g.save(); p(); g.clip(); g.scale(-1, -1); g.filter = 'brightness(1.3)'; g.drawImage(plate, plate.width * 0.3, plate.height * 0.35, plate.width * 0.3, plate.height * 0.45, -18, -30, 36, 62); g.filter = 'none'; g.scale(-1, -1); const q = g.createRadialGradient(0, 4, 5, 0, 0, 30); q.addColorStop(0, 'rgba(0,0,0,0)'); q.addColorStop(1, 'rgba(0,2,6,0.75)'); g.fillStyle = q; g.fillRect(-30, -40, 60, 76); g.restore();
      g.fillStyle = 'rgba(255,255,255,0.9)'; g.beginPath(); g.ellipse(-6, -8, 2.6, 1.8, -0.6, 0, TAU); g.fill(); });
    const r = M.rng(88 + seed); for (let i = 0; i < 2; i++) { const x = (r() - 0.5) * 1700, per = 9 + r() * 5, q = ((T + r() * 9) % per) / per, n = Math.floor((T + r() * 0) / per), s = q * 5, st = Math.floor(s) + Math.pow(clamp((s - Math.floor(s)) * 1.6), 3), y = -620 + st / 5 * 1300; void n; ctx.drawImage(im, x - 22 + Math.sin(st * 3) * 7, y, 44, 56); }
  }

  let OUT = null; const TOP = {};
  const RW = FW / 2, RH = FH / 2;
  RAW('hp_pane', (ctx, it, k, age, info) => {
    const { T } = timer(it, age, info), sd = it.seed || 0, calm = !!it.calm, ga = ctx.globalAlpha, base = ctx.getTransform().inverse(), sway = Math.sin(T * 0.42 + sd) * (calm ? 5 : 9);
    if (it.day) {                                                    // 흐린 낮 사진만 (유리·문틀 없음)
      const p = dayPlate(it.day, calm, it.soft), dim = it.dim == null ? 0 : it.dim, z = 1.34, pan = flow(T, 410, 44 * (it.flow == null ? 1 : it.flow), -1); ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high';
      ctx.drawImage(p, -PW * z + pan, -PH * z, PW * 2 * z, PH * 2 * z); const v = it.level == null ? (calm ? 0.74 : 0.92) : it.level; if (v < 1) { ctx.fillStyle = `rgba(9,13,21,${1 - v})`; ctx.fillRect(-FW / 2, -FH / 2, FW, FH); }
      [[-1500, 165, 0.40], [600, 134, 0.30]].forEach(([x0, v1, a]) => {     // 구름 그림자가 동네 위를 천천히 지나감 (멈춘 사진으로 안 보이게)
        const x = (((x0 + sd * 400 + T * v1) % 4200) + 4200) % 4200 - 2100; ctx.save(); ctx.transform(1, 0, -0.3, 1, 0, 0); ctx.globalAlpha = ga * a; ctx.drawImage(cloud(), x - 700, -FH / 2, 1400, FH); ctx.restore(); });
      ctx.globalAlpha = ga * 0.6; ctx.drawImage(vigTex(), -FW / 2, -FH / 2, FW, FH); ctx.globalAlpha = ga; X.HPG = { t: X.S.t, dim }; return;
    }
    const m = MOOD[it.mood] || MOOD.night, plate = cityPlate(MOOD[it.mood] ? it.mood : 'night', sd, calm, it.soft), dim = it.dim == null ? m.dim : it.dim, lamp = it.lamp == null ? 0.5 : it.lamp, wetA = it.wet == null ? (it.mood === 'rain' && !calm ? 1 : 0) : it.wet, wetGlass = wetA > 0;   // wet = 유리에 맺힌 물방울 0~1 (조용한 창에도 줄 수 있음)
    if (!OUT) OUT = M.canvas(RW, RH);
    const o = OUT.getContext('2d'), HALF = [0.5, 0, 0, 0.5, RW / 2, RH / 2]; o.setTransform(1, 0, 0, 1, 0, 0); o.globalCompositeOperation = 'source-over'; o.globalAlpha = 1; o.fillStyle = '#05070c'; o.fillRect(0, 0, RW, RH);
    const far = (f, fn) => {                                          // f 가 작을수록 멀리 (카메라를 덜 따라옴)
      ctx.save(); ctx.translate(-(it.x || 0), -(it.y || 0)); let q = null; X.layer(ctx, f, () => { ctx.translate(it.x || 0, it.y || 0); q = base.multiply(ctx.getTransform()); }); ctx.restore();
      o.save(); o.setTransform(...HALF); o.transform(q.a, q.b, q.c, q.d, q.e, q.f); fn(); o.restore();
    };
    far(it.far == null ? 0.42 : it.far, () => {
      o.imageSmoothingEnabled = true;
      if (calm) { o.translate(flow(T, 320, 28 * (it.flow == null ? 1 : it.flow), sd % 2 ? 1 : -1), -20); o.scale(1.26, 1.26); } else o.translate(sway, 0);   // 23초(가장 긴 막대 그림판)까지 한 방향
      o.drawImage(plate, -PW, -PH, PW * 2, PH * 2); traffic(o, m, sd, T, calm, it.traffic, it.soft); if (calm) crossing(o, m, sd, T, it.soft || 1, it.traffic == null ? 1 : it.traffic); });
    o.save(); o.setTransform(...HALF);
    if (calm) { o.fillStyle = 'rgba(5,8,14,0.34)'; o.fillRect(-FW / 2, -FH / 2, FW, FH); }
    o.globalCompositeOperation = 'screen';
    if (!m.day) {                                                    // 모퉁이를 도는 차의 앞불빛이 유리를 천천히 훑고 감
      const v = calm ? 190 : 260, x = (((sd * 911 + T * v) % 3400) + 3400) % 3400 - 1700, a = calm ? 0.15 : 0.10; o.save(); o.globalAlpha = a; o.drawImage(halo('soft'), x - 760, -620, 1520, 1240); o.restore();
    }
    if (lamp > 0) {                                                  // 유리에 비친 가게 안 조명: 모서리에 번진 따뜻한 빛 (모양 없는 빛 — 정체 모를 네모로 안 보이게)
      const sx = it.flip ? -1 : 1; [[0.62 * sx, -0.62, 760, 0.17], [-0.74 * sx, 0.72, 620, 0.11]].forEach(([u, v, R, a]) => { const x = u * FW / 2, y = v * FH / 2, q = o.createRadialGradient(x, y, 0, x, y, R), b = a * lamp * 2 * (calm ? 0.6 : 1) * (0.97 + 0.03 * Math.sin(T * 0.7)); q.addColorStop(0, `rgba(255,196,120,${b})`); q.addColorStop(0.45, `rgba(255,178,96,${b * 0.36})`); q.addColorStop(1, 'rgba(255,170,90,0)'); o.fillStyle = q; o.fillRect(-FW / 2, -FH / 2, FW, FH); });
    }
    [[0.13, 22, 0], [0.08, -14, 900]].forEach(([a, v, x0], i) => {     // 유리를 타고 흐르는 비스듬한 빛줄기
      const x = (((sd * 337 + x0 + 420 + T * v) % (FW + 900)) + FW + 900) % (FW + 900) - 450 - FW / 2;
      o.save(); o.globalAlpha = a * (it.glare == null ? 1 : it.glare) * (calm ? 0.5 : 1) * (0.85 + 0.15 * Math.sin(T * 0.8 + i)); o.transform(1, 0, -0.42, 1, 0, 0); o.drawImage(streakTex(), x - 350, -FH / 2, i ? 460 : 700, FH); o.restore();
    });
    o.restore();
    ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high'; ctx.drawImage(OUT, -FW / 2, -FH / 2, FW, FH);
    if (wetGlass) { ctx.globalAlpha = ga * wetA; ctx.drawImage(drops(sd, plate), -FW / 2, -FH / 2); runner(ctx, sd, T, plate); ctx.globalAlpha = ga; }
    // 유리 겉: 먼지·지문 + 가장자리 어둠을 한 장으로 구워 둠
    const key = `${sd % 4}|${calm}|${it.mood}|${wetGlass ? 1 : 0}`;
    if (TOP.key !== key) { if (!TOP.c) TOP.c = M.canvas(FW, FH); TOP.key = key; const g = TOP.c.getContext('2d'); g.globalAlpha = 1; g.clearRect(0, 0, FW, FH); g.globalAlpha = wetGlass ? 0.3 : calm ? 0.45 : 0.7; g.drawImage(dirt(sd % 4), 0, 0); g.globalAlpha = m.day ? 0.55 : 0.8; g.drawImage(vigTex(), 0, 0, FW, FH); }
    ctx.drawImage(TOP.c, -FW / 2, -FH / 2);
    // 문틀 한 줄 (gap = 화면 x) · 가로 문틀(rail = 화면 y) · 손잡이
    const gaps = it.gap == null ? [] : [].concat(it.gap), sw = it.gapW || 58;
    gaps.forEach((gx) => {
      const lx = gx - (it.x || 0); ctx.drawImage(sashTex(sw, FH), lx - sw / 2 - 30, -FH / 2);
      const q = 0.5 + 0.5 * Math.sin(T * 0.9 + gx); ctx.fillStyle = `rgba(200,220,245,${0.07 + 0.09 * q})`; ctx.fillRect(lx - sw / 2 + 9, -FH / 2, 3, FH);   // 새시 모서리를 타는 빛
      if (it.handle) handle(ctx, lx + (it.handle < 0 ? -1 : 1) * (sw / 2 + 46), it.handleY == null ? 60 : it.handleY - (it.y || 0), T);
    });
    if (it.rail != null) { ctx.save(); ctx.translate(0, it.rail - (it.y || 0)); ctx.rotate(Math.PI / 2); ctx.drawImage(sashTex(sw, FW), -sw / 2 - 30, -FW / 2); ctx.restore(); }
    X.HPG = { t: X.S.t, dim };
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

  // 노란 쪽지 네 가지: 굵은 펜으로 그린 집만 (낙서 줄 없음 — 폰에서 'mmm' 으로 읽힘). 0 세모 지붕 집 · 1 아파트 · 2 굴뚝 있는 집 · 3 아파트 두 동
  function noteTex(v, dim) {
    const d = Math.round(dim * 8) / 8;
    return tex(`n|${v}|${d}`, 200, 200, 1.7, (g) => {
      const r = M.rng(40 + v * 11), n = 150, y0 = -n / 2;
      const path = () => { g.beginPath(); g.moveTo(-n / 2, y0); g.lineTo(n / 2, y0); g.quadraticCurveTo(n / 2 + 2, 20, n / 2 - 5, n / 2 - 6); g.quadraticCurveTo(10, n / 2 + 5, -n / 2 + 1, n / 2 - 1); g.closePath(); };
      g.save(); g.filter = 'blur(6px)'; g.fillStyle = 'rgba(2,4,8,0.5)'; g.beginPath(); g.moveTo(-n / 2 + 4, y0 + 8); g.lineTo(n / 2 - 2, y0 + 8); g.lineTo(n / 2 + 4, n / 2 + 7); g.lineTo(-n / 2 + 6, n / 2 + 13); g.fill(); g.restore();   // 아래로 갈수록 들려 넓어지는 그늘
      path(); g.fillStyle = '#ffd84a'; g.fill(); g.save(); g.clip(); const q = g.createLinearGradient(0, y0, 0, n / 2); const c = [['#ffe066', '#ffd84a'], ['#ffe57d', '#ffdc58'], ['#ffdc5a', '#fbd042'], ['#ffe472', '#ffd950']][v % 4];
      q.addColorStop(0, '#f2cb47'); q.addColorStop(0.16, c[0]); q.addColorStop(0.7, c[1]); q.addColorStop(0.9, '#ffeb9a'); q.addColorStop(1, '#e9c03c'); g.fillStyle = q; g.fillRect(-n, -n, n * 2, n * 2);
      for (let i = 0; i < 120; i++) { g.fillStyle = `rgba(120,90,10,${r() * 0.05})`; g.fillRect((r() - 0.5) * n, (r() - 0.5) * n, 2, 1); }
      g.strokeStyle = g.fillStyle = ['#22304f', INK, '#22304f', INK][v % 4]; g.lineWidth = 7; g.lineCap = g.lineJoin = 'round'; g.translate(0, 5);
      const j = () => (r() - 0.5) * 3.4, ln = (...p) => { g.beginPath(); p.forEach(([x, y], i) => (i ? g.lineTo(x + j(), y + j()) : g.moveTo(x + j(), y + j()))); g.stroke(); }, win = (x, y, z) => { g.save(); g.translate(x, y); g.rotate((r() - 0.5) * 0.12); g.fillRect(-z / 2, -z / 2, z, z); g.restore(); };
      const apt = (x, y, w, h, nx, ny) => { ln([x - w / 2, y], [x - w / 2, y - h], [x + w / 2, y - h], [x + w / 2, y], [x - w / 2, y]); for (let f = 0; f < ny; f++) for (let u = 0; u < nx; u++) win(x + (u - (nx - 1) / 2) * (w / (nx + 0.35)), y - h + (f + 0.95) * (h / (ny + 0.9)), 9.5); };
      if (v % 4 === 0) { ln([-50, -2], [0, -46], [50, -3]); ln([-36, -10], [-36, 44], [36, 44], [36, -10]); ln([-9, 43], [-9, 18], [11, 18], [11, 43]); }
      else if (v % 4 === 1) apt(0, 46, 66, 96, 3, 4);
      else if (v % 4 === 2) { ln([-54, 0], [-8, -40], [40, 0]); ln([22, -16], [22, -42], [36, -42], [36, -6]); ln([-40, -8], [-40, 44], [28, 44], [28, -8]); win(-18, 12, 17); ln([4, 43], [4, 14], [18, 14], [18, 43]); }
      else { apt(-27, 46, 44, 92, 2, 4); apt(31, 46, 40, 66, 2, 3); }
      g.translate(0, -5); if (d > 0) { g.globalCompositeOperation = 'multiply'; g.fillStyle = AMB(d * 0.9); g.fillRect(-n, -n, n * 2, n * 2); }
      g.restore();
    });
  }
  X.hpNote = (ctx, x, y, size, rot = 0, v = 0, lift = 0, dim) => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); const s = size / 150 * (1 + 0.3 * lift); ctx.scale(s, s);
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

  // 빨간 펜 손글씨 한 줄 (가운데 x): 글자 하나씩 통째로 적힘 (글자를 반쪽씩 드러내지 않음). q = 0~1
  // 금액은 덩어리째: '+900만' 이 '+90' 에서 끊겨 보이면 다른 금액으로 읽힘 → 숫자가 시작되면 단위 한 글자까지 한 번에
  const whole = (s, n) => { const re = /[+\-−]?\d[\d,.]*[^\d\s]?/g; let m; while ((m = re.exec(s))) { if (n > m.index && n < m.index + m[0].length) return m.index + m[0].length; } return n; };
  function handText(ctx, s, x, y, size, q, o) {
    const z = size * Math.min(1, (o.maxW || 1e9) / measure(ctx, s, size, { css: PEN })), w = measure(ctx, s, z, { css: PEN }), n = whole(s, Math.min(s.length, Math.ceil(q * s.length - 1e-6))); if (n <= 0) return;
    txt(ctx, s.slice(0, n), x - w / 2, y, { css: PEN, weight: 400, size: z, color: RED, stroke: RED, sw: o.sw, align: 'left' });
  }

  // ================================================================ hp_sheet
  // 쪽지가 앉는 자리 [가로, 세로] (±1 = 종이 끝, 바깥으로 벗어난 만큼) — 붙는 순서대로 좌우를 번갈아, 여섯이 한쪽에 몰리지 않게
  const RINGS = [[1, -0.52], [-1, 0.34], [1, 0.42], [-1, -0.62], [0.42, 1], [-0.42, 1], [1, 0.98], [-1, 0.98], [0, 1], [1.47, -0.05], [-1.47, -0.1], [0, -1]];
  function notes(ctx, it, tm, hw, hh, dim, keep) {                     // keep = 이 종이 글자 상자들(가운데 기준) — 쪽지는 여기서 40px 밖으로 밀려남
    const ev = (it.notes || []).map(([c, n]) => [tm.at(c), n, c]); if (!ev.length) return;
    const top = it.most || 6, N = Math.min(top, Math.max(...ev.map((e) => e[1]))), nw = it.nw || 140, r = M.rng(77 + (it.seed || 0)), x0 = it.x || 0, y0 = it.y || 0;
    for (let i = 0; i < N; i++) {
      let prev = 0, inT = null, outT = null;
      ev.forEach(([, n0, c]) => { const n = Math.min(n0, top); if (n > prev && i >= prev && i < n && inT == null) inT = tm.since(c) - (i - prev) * (it.gapT || 0.07); else if (n < prev && i >= n && i < prev) outT = tm.since(c) - (prev - 1 - i) * 0.12; prev = n; });
      const j1 = r() - 0.5, j2 = r() - 0.5, j3 = r() - 0.5, [u, v] = RINGS[i % RINGS.length]; if (inT == null || inT < 0) continue;
      const ns = nw * (0.96 + ((i * 7) % 5) * 0.025); let rot = j3 * 0.34 + (Math.abs(j3) < 0.1 ? 0.07 * (i % 2 ? 1 : -1) : 0), x = Math.abs(u) === 1 ? u * (hw + ns * 0.12) + j1 * ns * 0.16 : u * hw + j1 * ns * 0.3, y = Math.abs(v) === 1 ? v * (hh + ns * 0.12) + j2 * ns * 0.14 : v * hh + j2 * ns * 0.22;
      const half = ns / 2 * (Math.abs(Math.cos(rot)) + Math.abs(Math.sin(rot))) + 4;
      for (let q = 0; q < 3; q++) (keep || []).forEach(([a0, b0, a1, b1]) => {   // 글자 둘레 40px 안이면 가장 가까운 바깥쪽으로
        const L = x + half - (a0 - 40), Rr = a1 + 40 - (x - half), U = y + half - (b0 - 40), Dn = b1 + 40 - (y - half); if (L <= 0 || Rr <= 0 || U <= 0 || Dn <= 0) return;
        const m = Math.abs(u) === 1 ? (u < 0 ? L : Rr) : (v < 0 ? U : Dn); if (Math.abs(u) === 1) x += (u < 0 ? -1 : 1) * m; else y += (v < 0 ? -1 : 1) * m;
      });
      if (!it.move) { x = clamp(x, 40 + half - x0, 1880 - half - x0); y = clamp(y, 24 + half - y0, 862 - half - y0); }                         // 화면 끝에서 잘리지 않게
      let lift = 0; const a = Math.min(inT, 1e5), e = seg(a, 0, 0.2); if (e < 1) { lift = 1 - ease.outCubic(e); y -= 40 * lift; rot += 0.3 * lift * Math.sign(j3 || 1); }
      if (a < 1.2) rot += 0.05 * Math.exp(-a * 5) * Math.sin(a * 26);
      rot += Math.sin(tm.T * 1.1 + i * 1.7) * 0.007;
      if (outT != null && outT > 0) { const q = outT; y += 1500 * q * q; x += Math.sin(q * 5 + i) * 40; rot += q * (j3 > 0 ? 2 : -2); if (y > 1100) continue; }
      X.hpNote(ctx, x, y, ns, rot, i, lift, dim);                      // 반투명 없음: 떠 있다가 내려앉을 뿐, 늘 꽉 찬 색
    }
  }

  // 넓은 벽(wall)에서 도장을 찍을 칸: 글 자리(box) 밖, 화면 안, 서로 옆에 붙지 않게 흩어 고름 → {칸 번호: 찍히는 차례}
  const PICKS = {};
  function wallPicks(it, NX, NY, cw, ch, sn) {
    const wl = it.wall, key = [NX, NY, wl.n, sn, it.seed, wl.box].join('|'); if (PICKS[key]) return PICKS[key];
    const r = M.rng(911 + (it.seed || 0)), out = {}, z = wl.z, x0 = it.x || 0, y0 = it.y || 0, b = wl.box, pool = []; let n = 0;
    for (let i = 0; i < wl.n; i++) { const x = x0 + (i % NX - NX / 2 + 0.5) * cw * z, y = y0 + (Math.floor(i / NX) - NY / 2 + 0.5) * ch * z; const mx = cw * z * 0.45, my = ch * z * 0.45; if ((!b || x < b[0] - mx || x > b[2] + mx || y < b[1] - my || y > b[3] + my) && y < 850 - my && x > 130 && x < 1790) pool.push([r(), i]); }
    pool.sort((p, q) => p[0] - q[0]);
    for (const near of [1, 0]) for (const [, i] of pool) { if (n >= sn) break; if (out[i] != null || (near && [i - 1, i + 1, i - NX, i + NX].some((j) => out[j] != null))) continue; out[i] = n++; }
    if (n < sn) console.error(`hp_sheet grid: 도장 ${sn}개를 찍을 자리가 모자람 (${n})`);
    return (PICKS[key] = out);
  }
  function gridSheets(ctx, it, tm, dim) {                             // 작은 종이 여러 장 + 빨간 '계약' 도장
    let [nx, ny] = it.grid, W = it.w || 1800, H = it.h || 840; const cw = W / nx, ch = H / ny, pw = Math.round(it.pw || Math.min(270, cw * 0.88)), ph = Math.round(it.ph || Math.min(150, ch * 0.88)), size = it.ts || Math.round(clamp(pw * 0.27, 36, 64));
    const dz = Math.round(it.dz || clamp(pw * 0.29, 40, 72)), dw = Math.round(Math.min(pw * 1.02, dz * 2.75)), dh = Math.round(dz * 1.55);   // 도장: 종이 글자를 다 덮는 크기
    const gx = it.split ? (it.splitW || 80) : 0;                       // split = 몇째 칸 뒤에 문틀 자리를 비움
    const X0 = (c) => -W / 2 + (c + 0.5) * (W - gx) / nx + (it.split && c >= it.split ? gx : 0);
    const [sc, sc2, sn] = it.sold || [null, null, 0], c0 = it.cont === true ? 30 : 0, s0 = it.sold ? tm.at(sc) : 0, s1 = it.sold ? tm.at(sc2) : 0, sCols = Math.min(nx, it.soldCols || nx);
    const qk = it.quiet ? ease.inOutSine(tm.k(it.quiet[0], 0.45)) : 0, qb = it.quiet && it.quiet[1], ql = it.quiet && it.quiet[2] != null ? it.quiet[2] : 0.25;
    const wl = it.wall, z = wl ? lerp(1, wl.z, ease.inOutCubic(tm.k(wl.at, wl.d || 1.1))) : 1, picks = wl ? wallPicks(it, wl.cols, wl.rows, cw, ch, sn) : null;   // wall = 뒤로 물러나며 훨씬 많은 종이가 드러남
    if (wl) { nx = wl.cols; ny = wl.rows; W = cw * nx; H = ch * ny; ctx.scale(z, z); }
    const r = M.rng(613 + (it.seed || 0)), bases = ['#f8f1e0', '#f4ecd8', '#f3ead2', '#eef0ea', '#f7efe6'];
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
      const a = r(), b = r(), c = r(), d = Math.floor(r() * 5), x = X0(i) + (a - 0.5) * Math.max(8, (cw - pw) * 1.05), y = -H / 2 + (j + 0.5) * ch + (b - 0.5) * Math.max(8, (ch - ph) * 0.95);
      if (wl && (j * nx + i >= wl.n || Math.abs(x) * z > 1080 + pw * z || Math.abs(y) * z > 640 + ph * z)) continue;
      const gust = Math.pow(Math.max(0, Math.sin(tm.T * 0.9 - i * 0.42 - j * 0.16)), 6) * Math.sin(tm.T * 9 + i * 2 + j) * 0.035;   // 바람이 왼쪽에서 오른쪽으로 한 번씩 훑음
      const px = (it.x || 0) + x * z, py = (it.y || 0) + y * z, hx = pw * 0.3 * z, hy = ph * 0.3 * z, inQ = qk > 0 && (!qb || (px + hx > qb[0] && px - hx < qb[2] && py + hy > qb[1] && py - hy < qb[3])) ? qk : 0, low = wl ? 1 - seg(Math.max(py + ph * z / 2 - 820, -95 - (py - ph * z / 2), Math.abs(px - 960) + pw * z / 2 - 955), -55, 0) : 1; if (low <= 0.01) continue;   // 화면 끝·자막 자리에 걸치는 종이는 물러나며 들어올 때 나타남 (처음엔 30장이 온전히)
      ctx.save(); ctx.globalAlpha *= low; ctx.translate(x, y - ph / 2 + 8); ctx.rotate((c - 0.5) * 0.13 + gust); ctx.translate(0, ph / 2 - 8);
      const idx = picks ? (picks[j * nx + i] == null ? 1e9 : picks[j * nx + i]) : j * sCols + i, soldAt = it.sold ? (sn > 1 ? s0 + (s1 - s0) * idx / (sn - 1) : s0) : 0, sold = it.sold && (picks || i < sCols) && idx < sn ? seg(soldAt - c0 <= 0.02 ? 9 : tm.T + c0 - soldAt, 0, 0.13) : 0;
      const live = !!M.RECA, tv = (i * 5 + j * 3 + d) % 3;            // 검사할 땐 글자를 따로 그려 자리를 남기고, 렌더 땐 글까지 구운 그림을 씀
      blit(ctx, tex(`g|${pw}|${ph}|${d}|${tv}|${Math.round(dim * 12)}|${live ? '' : it.title + size}`, pw + 120, ph + 120, 1.3, (g) => {
        shadow(g, pw, ph, 0, 0.9); blit(g, paperTex(pw, ph, { seed: d, base: bases[d], cu: 15, flat: true, S: 1.4, key: 'g', dim }));
        if (!live) { g.fillStyle = INK; g.textAlign = 'center'; g.font = `800 ${size}px "Pretendard", sans-serif`; g.fillText(it.title, 0, size * 0.36 + 4, pw - 22); }
        tape(g, (tv - 1) * 7, -ph / 2 + 2, Math.max(58, pw * 0.3), (tv - 1) * 0.07, tv, 0.95 - 0.3 * dim);
      }));
      if (live && !sold) { ctx.save(); ctx.globalAlpha *= 1 - (1 - ql + 0.1) * inQ; txt(ctx, it.title, 0, size * 0.36 + 4, { size, weight: 800, maxW: pw - 22 }); ctx.restore(); }
      if (sold > 0) {                                                 // 도장: 크게 떠 있다가 탁 내려찍힘 (0.13초), 저마다 조금씩 다른 기울기
        const e = ease.outCubic(sold), z = 1.55 - 0.55 * e; ctx.save(); ctx.translate((b - 0.5) * 8, 6); ctx.rotate(-0.1 + (c - 0.5) * 0.2); ctx.scale(z, z); if (live) ctx.globalAlpha *= 1 - (1 - ql + 0.1) * inQ; if (e < 1 || !live) shadow(ctx, dw - 8, dh - 8, 0.5 * (1 - e), 0.9); blit(ctx, stampTex(dw, dh, (i + j * 2) % 3, dim)); txt(ctx, it.deal || '계약', 0, dz * 0.355, { size: dz, weight: 900, color: '#fff8ee', maxW: dw - 30 }); ctx.restore();
      }
      if (inQ > 0) { ctx.globalAlpha *= (1 - ql) * inQ; ctx.fillStyle = '#0a0f18'; edge(ctx, pw + 2, ph + 2, 15); ctx.fill(); }
      ctx.restore();
    }
  }
  function stampTex(w, h, v, dim) {                                   // 빨간 네모 도장: 둥근 모서리, 두 겹 흰 테, 군데군데 덜 찍힌 자국
    const d = Math.round(dim * 6) / 6;
    return tex(`stamp|${w}|${h}|${v}|${d}`, w + 12, h + 12, 1.8, (g) => {
      const r = M.rng(700 + v * 13); g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, h * 0.16); g.save(); g.clip(); g.fillStyle = '#dd3024'; g.fillRect(-w, -h, w * 2, h * 2);
      const q = g.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); q.addColorStop(0, 'rgba(255,110,84,0.42)'); q.addColorStop(0.5, 'rgba(255,110,84,0)'); q.addColorStop(1, 'rgba(120,6,0,0.30)'); g.fillStyle = q; g.fillRect(-w, -h, w * 2, h * 2);
      for (let i = 0; i < 46; i++) { const t = r() * TAU, k = 0.86 + r() * 0.2; g.fillStyle = `rgba(250,238,216,${0.10 + r() * 0.24})`; g.beginPath(); g.ellipse(Math.cos(t) * w / 2 * k, Math.sin(t) * h / 2 * k, 1 + r() * 4, 0.8 + r() * 2, r() * 3, 0, TAU); g.fill(); }
      if (d > 0) { g.globalCompositeOperation = 'multiply'; g.fillStyle = AMB(d * 0.5); g.fillRect(-w, -h, w * 2, h * 2); g.globalCompositeOperation = 'source-over'; } g.restore();
      g.strokeStyle = 'rgba(255,246,232,0.92)'; g.lineWidth = Math.max(2.4, h * 0.045); g.beginPath(); g.roundRect(-w / 2 + h * 0.09, -h / 2 + h * 0.09, w - h * 0.18, h - h * 0.18, h * 0.1); g.stroke();
    });
  }

  RAW('hp_sheet', (ctx, it, k, age, info) => {
    const tm = timer(it, age, info), dim = it.dim == null ? X.hpAmb() : it.dim;
    if (it.grid) { gridSheets(ctx, it, tm, dim); return; }
    const inA = it.stick == null ? 1e6 : tm.since(it.stick); if (inA < 0) return;
    const FT = it.fall != null ? it.fall : it.off, fly = (FT != null && tm.since(FT) > 0.12) || (it.move || []).some(([c]) => { const a = tm.since(c); return a > 0.12 && a < (it.moveT || 0.95) - 0.12; });
    const rec = [M.RECA, M.GLYC, M.REC]; if (fly) M.RECA = M.GLYC = M.REC = null;   // 떨어지거나 옮겨 가는 동안 스치는 글은 겹침·잘림으로 세지 않음
    sheetBody(ctx, it, tm, inA); if (fly) [M.RECA, M.GLYC, M.REC] = rec;
  }, 0.01);
  function sheetBody(ctx, it, tm, inA) {
    const T = tm.T, sd = it.seed || 0, dim = it.dim == null ? X.hpAmb() : it.dim;
    // ---- 글과 칸 크기
    const tl = Array.isArray(it.title) ? it.title : [[0, it.title]], ts = it.ts || 60, vs = it.vs || 96, vmax = Math.max(vs, it.big ? it.big[1] : 0), fx = it.fix || [], IN = it.row ? 14 : 20;
    const SUB = it.val == null && it.sub, ss = it.ss || Math.round(ts * 0.74), pen = it.pen ? (Array.isArray(it.pen[0]) ? it.pen : [it.pen]) : [], tags = it.tag || [];
    const w = it.w || 560, HT = it.val != null ? ts * 1.75 : SUB ? ts * 1.95 : 0, HF = fx.reduce((a, f) => a + (f[2] || 110) * 1.02, 0), HO = it.foot ? 58 : 0, HP = pen.length ? (pen[0][2] || 126) * 0.88 + 34 : 0, HG = tags.length ? 30 : 0;
    const h = it.h || Math.round(it.row ? Math.max(ts * 1.9, vmax * 1.32) + IN * 2 : SUB ? IN * 2 + HT + ss * 1.75 + HP + HG : it.val == null ? ts * 3.4 : IN * 2 + HT + vmax * 1.42 + HF + HO + HP + HG + (HF ? 10 : 0));
    const split = it.row ? -w / 2 + (it.cell || 0.4) * w : -h / 2 + IN + HT, band = it.band || '#2d4a66';
    const print = (g) => {                                             // 인쇄: 문서 표 테두리 두 줄 + 제목 칸 색 + 가름줄
      const x0 = -w / 2 + IN, y0 = -h / 2 + IN, ww = w - IN * 2, hh = h - IN * 2; if (it.val == null && h < 150) return;   // 얇은 띠종이엔 테두리 없음
      if (it.val != null) { g.fillStyle = band; g.globalAlpha = 0.17; if (it.row) g.fillRect(x0, y0, split - x0, hh); else g.fillRect(x0, y0, ww, HT); g.globalAlpha = 1; }
      g.strokeStyle = band; g.lineWidth = 4.5; g.strokeRect(x0, y0, ww, hh); g.lineWidth = 1.4; g.strokeRect(x0 + 6.5, y0 + 6.5, ww - 13, hh - 13);
      if (SUB && !it.rise) { g.lineWidth = 2.4; g.globalAlpha = 0.8; g.beginPath(); g.moveTo(x0 + 44, split - ts * 0.08); g.lineTo(x0 + ww - 44, split - ts * 0.08); g.stroke(); g.globalAlpha = 1; }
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
    const FT = it.fall != null ? it.fall : it.off, off = FT == null ? -1 : tm.since(FT); if (off > 3) { ctx.restore(); return; }
    tags.forEach(([c]) => { const a = tm.since(c); if (a > 0 && a < 1) rot += 0.012 * Math.exp(-a * 8) * Math.sin(a * 42); });   // 딱지를 탁 붙일 때 종이가 흔들림
    ctx.save(); ctx.scale(sc, sc);
    if (off >= 0) {                                                   // 한쪽이 먼저 떨어져 휘청하고 → 팔랑이며 화면 밖으로 (테이프·딱지·쪽지도 같이, 자리에 남는 것 없음)
      const a1 = ease.inOutSine(seg(off, 0, 0.3)), f = Math.max(0, off - 0.24), s = sd % 2 ? 1 : -1; lift = Math.max(lift, a1);
      ctx.translate(s * tx, ty); ctx.rotate(rot + s * -0.2 * a1 - s * f * 0.9); ctx.translate(-s * tx, -ty); ctx.translate(-s * f * 130, 0);
      const dy = 1450 * f * f; if (dy > 1110 - py + Math.hypot(hw, hh) * sc) { ctx.restore(); ctx.restore(); return; }
      const m = ctx.getTransform(); m.f += dy * Math.hypot(m.b, m.d); ctx.setTransform(m); ctx.scale(1, 1 - 0.34 * Math.abs(Math.sin(f * 7)));
    } else if (it.tilt != null && tm.since(it.tilt) >= 0) {            // 오른쪽 테이프가 떨어져 왼쪽 테이프 하나에 매달림
      const a = Math.min(tm.since(it.tilt), 60), th = (it.tiltA || 0.17) * (1 - Math.exp(-a * 2.3) * Math.cos(a * 7.2)) + Math.sin(T * 0.9) * 0.004; lift = Math.max(lift, 0.35 * seg(a, 0, 0.3));
      ctx.translate(-tx, ty); ctx.rotate(rot + th); ctx.translate(tx, -ty);
    } else ctx.rotate(rot);
    shadow(ctx, w, h, lift); const body = paperTex(w, h, { seed: sd, dim, base: it.base, key: `${it.row ? 'r' : ''}${it.val == null ? (SUB ? 2 : 0) : 1}|${Math.round(split)}|${band}`, draw: print }); blit(ctx, body);
    // ---- 인쇄한 글
    ctx.save(); ctx.globalAlpha *= 1 - (1 - ql) * qk;
    // rise = 손글씨 자리를 비워 두지 않음: 처음엔 글이 rise 배로 크게 한가운데에 있다가, 손글씨가 써지기 0.45초 전부터 제자리로 올라감
    const RC = it.rise ? (fx[0] || pen[0] || [])[0] : null, RK = it.rise ? 1 - ease.inOutCubic(seg(tm.since(RC) + 0.45, 0, 0.5)) : 0, ry0 = -h / 2 + IN, rh = SUB ? HT + ss * 1.75 : 0, rs = 1 + ((it.rise || 1) - 1) * RK, rd = SUB ? (0 - (ry0 + rh / 2)) * RK : 0;
    const rbox = (q) => { if (!it.rise || !SUB) return q; const c = ry0 + rh / 2, k = it.rise; return [Math.min(q[0], q[0] * k), Math.min(q[1], (q[1] - c) * k), Math.max(q[2], q[2] * k), Math.max(q[3], (q[3] - c) * k)]; };   // 쪽지는 두 자리 모두를 피함
    if (SUB && it.rise) { ctx.save(); ctx.translate(0, ry0 + rh / 2 + rd); ctx.scale(rs, rs); ctx.translate(0, -(ry0 + rh / 2)); ctx.save(); ctx.strokeStyle = band; ctx.globalAlpha *= 0.8; ctx.lineWidth = 2.4 / rs; ctx.beginPath(); ctx.moveTo((-w / 2 + IN + 44) / rs, split - ts * 0.08); ctx.lineTo((w / 2 - IN - 44) / rs, split - ts * 0.08); ctx.stroke(); ctx.restore(); }
    const tcx = it.row ? (-w / 2 + IN + split) / 2 : 0, tcy = it.row ? 0 : it.val == null && !SUB ? (it.ty || 0) : -h / 2 + IN + HT / 2 + (SUB ? ts * 0.03 : 0), tmw = (it.row ? split + w / 2 - IN : w - IN * 2) - 36;
    tl.forEach(([c, s, z], i) => {
      const nx = tl[i + 1], a = i ? tm.since(c) : 1e6, size = z || ts; if (a < 0 || (nx && tm.since(nx[0]) > 0.16)) return;
      if (!i) { const rc = [M.RECA, M.GLYC]; if (nx && tm.since(nx[0]) >= 0) M.RECA = M.GLYC = null; txt(ctx, s, tcx, tcy + size * 0.36, { size, weight: 800, maxW: tmw }); [M.RECA, M.GLYC] = rc; return; }   // 새 종이띠가 덮는 0.16초 동안 밑 글은 겹침으로 세지 않음
      const e = ease.outCubic(seg(a, 0, 0.2)), q = 1.25 - 0.25 * e, hs = Math.min((HT || ts * 1.7) + 16, size * 1.5), ws = Math.min((w - 18) / (SUB ? rs : 1), measure(ctx, s, size, { weight: 900 }) + 92);   // 새 종이띠를 제목 위에 덧붙임
      ctx.save(); ctx.translate(tcx, tcy - 3); ctx.rotate(-0.012); ctx.scale(q, q); ctx.globalAlpha *= Math.min(1, e * 2); shadow(ctx, ws, hs, 0.25 * (1 - e)); blit(ctx, paperTex(Math.round(ws), Math.round(hs), { seed: sd + 5, dim: dim * 0.8, base: '#fffaf0', cu: 12, flat: true }));
      txt(ctx, s, 0, size * 0.36, { size, weight: 900, maxW: ws - 40 }); ctx.restore();
    });
    const keep = [[Math.max(...tl.map((q) => Math.min(tmw, measure(ctx, q[1], q[2] || ts, { weight: 900 })))), tcx, tcy, Math.max(...tl.map((q) => q[2] || ts))]].map(([tw, x, y, z]) => rbox([x - tw / 2, y - z * 0.5, x + tw / 2, y + z * 0.5]));   // 쪽지가 피할 글자 상자
    if (SUB) { const y = split + (h / 2 - IN - HP * 0.8 - HG * 0.7 - split) / 2 - ts * 0.03, tw = txt(ctx, it.sub, 0, y + ss * 0.355, { size: ss, weight: 700, color: '#4a4238', maxW: w - 90 }); keep.push(rbox([-tw / 2, y - ss * 0.5, tw / 2, y + ss * 0.5])); }
    if (SUB && it.rise) ctx.restore();
    if (it.val != null && (it.vt == null || tm.since(it.vt) >= 0)) {
      const vv = Array.isArray(it.val) ? it.val : [[0, it.val]], cur = vv.reduce((a, q, i) => (i === 0 || tm.since(q[0]) >= 0 ? q : a), vv[0]);
      let size = vs * rs, pop = 1; if (it.big) { const q = tm.since(it.big[0]); size = lerp(vs, it.big[1], q < 0 ? 0 : ease.outBack(seg(q, 0, 0.34))); } if (it.vt != null) pop = 1.5 - 0.5 * ease.outCubic(seg(tm.since(it.vt), 0, 0.2));
      const room = it.up != null ? (w / 2 - IN - 16) - (measure(ctx, cur[1], vs, { weight: 900 }) / 2 + vs * 1.25) : 0;
      const vcx = it.row ? (split + w / 2 - IN) / 2 : Math.min(0, room), vTop = it.row ? -h / 2 : split, vBot = it.row ? h / 2 : h / 2 - IN - HF - HO - HP - HG - (HF ? 10 : 0), vcy = (vTop + lerp(vBot, h / 2 - IN, RK)) / 2, mw = (it.row ? w / 2 - IN - split : w - IN * 2) - 40;
      ctx.save(); ctx.translate(vcx, vcy); ctx.scale(pop, pop); const vw = txt(ctx, cur[1], 0, size * 0.355, { size, weight: 900, maxW: mw, color: it.vc || INK }); ctx.restore(); keep.push([vcx - vw / 2, vcy - size * 0.5, vcx + vw / 2 + (it.up != null ? size * 1.3 : 0), vcy + size * 0.5]);
      (it.strike || []).forEach((c, i) => { const q = tm.k(c, 0.32); if (q > 0) penLine(ctx, wob(vcx - vw / 2 - 20, vcy + size * (0.06 + i * -0.16), vcx + vw / 2 + 22, vcy + size * (-0.05 + i * 0.17), 60 + i * 9 + sd, 4), ease.inOutSine(q), Math.max(9, size * 0.11)); });
      if (it.up != null) {                                            // 손으로 그린 위 화살표 (값을 더 부름)
        const q = tm.k(it.up, 0.4), ax = vcx + vw / 2 + size * 0.82, s = size * 0.92; if (q > 0) { penLine(ctx, wob(ax - 4, vcy + s * 0.62, ax + 4, vcy - s * 0.6, 12, 3).map(([a, b], i) => [a + Math.sin(i / 7) * 3, b]), seg(q, 0, 0.6), 13);
          penLine(ctx, [[ax - s * 0.34, vcy - s * 0.2], [ax - s * 0.14, vcy - s * 0.44], [ax + 4, vcy - s * 0.64]], seg(q, 0.55, 0.8), 13); penLine(ctx, [[ax + 4, vcy - s * 0.64], [ax + s * 0.2, vcy - s * 0.4], [ax + s * 0.36, vcy - s * 0.22]], seg(q, 0.75, 1), 13); }
      }
    }
    if (HF) keep.push([-w / 2 + 40, h / 2 - IN - HO - HF, w / 2 - 40, h / 2 - IN - HO]); if (it.foot) keep.push([-w / 2 + 60, h / 2 - IN - HO, w / 2 - 60, h / 2 - IN]);
    let fy = h / 2 - IN - HO - HF - HP - HG - 4;
    fx.forEach(([c, s, z = 110, wt = 1], i) => {                       // 빨간 펜 손글씨 (왼쪽부터 한 글자씩)
      const q = tm.k(c, 0.12 + 0.045 * String(s).length); if (q > 0) {
        ctx.save(); ctx.translate(0, fy + z * 0.72); ctx.rotate(-0.022); handText(ctx, s, 0, 0, z, q, { sw: 0.008 + 0.022 * wt, maxW: w - 70 }); ctx.restore();
      } fy += z * 1.02;
    });
    pen.forEach(([c, s0, z = 126, dx = 0, dy = 0]) => {                 // 빨간 손글씨: 비스듬히, 인쇄한 테두리에서 24px 안쪽. 끝의 ↑ 는 손으로 그은 화살표
      const up = /↑\s*$/.test(s0), s = s0.replace(/\s*↑\s*$/, ''), d1 = 0.16 + 0.05 * s.length, q = tm.k(c, d1), aw = up ? z * 0.8 : 0, room = w - 2 * (IN + 32), fw0 = measure(ctx, s, z, { css: PEN }), k = Math.min(1, room / (fw0 + aw)), zz = z * k, fw = fw0 * k, x0 = -(fw + aw * k) / 2 + dx, yb = h / 2 - IN - HG - 30 - (fw + aw * k) * 0.016 - zz * 0.08 + dy; keep.push([x0 - 10, yb - zz * 0.8, x0 + fw + aw * k + 10, yb + zz * 0.2]); if (q <= 0) return;
      ctx.save(); ctx.translate(0, yb); ctx.rotate(-0.032); handText(ctx, s, x0 + fw / 2, 0, zz, q, { sw: 0.034 });
      if (up) { const u = tm.since(c) - d1, ax = x0 + fw + aw * k * 0.56, t0 = -zz * 0.86, lw = zz * 0.1; penLine(ctx, wob(ax - 3, zz * 0.12, ax + 3, t0, 12, 2.4), seg(u, 0, 0.16), lw); penLine(ctx, [[ax - zz * 0.24, t0 + zz * 0.30], [ax - zz * 0.1, t0 + zz * 0.12], [ax + 3, t0 - 2]], seg(u, 0.15, 0.24), lw); penLine(ctx, [[ax + 3, t0 - 2], [ax + zz * 0.15, t0 + zz * 0.15], [ax + zz * 0.27, t0 + zz * 0.29]], seg(u, 0.23, 0.32), lw); }
      ctx.restore();
    });
    if (it.foot) txt(ctx, it.foot, 0, h / 2 - IN - 20, { size: it.fs || 40, weight: 600, color: '#5a5044', maxW: w - 70 });
    ctx.restore();
    if (qk > 0) { ctx.save(); ctx.globalAlpha *= (1 - ql) * qk; ctx.fillStyle = '#0a0f18'; edge(ctx, w + 2, h + 2, Math.min(46, h * 0.16)); ctx.fill(); ctx.restore(); }
    // ---- 테이프 · 빨간 딱지 (종이와 한 몸이라 같이 기울고 같이 떨어짐)
    { const tk = seg(inA, 0.12, 0.26), hung = it.tilt != null && tm.since(it.tilt) >= 0 && off < 0; if (tk > 0) { tape(ctx, -tx, ty, 92, -0.55, sd % 3, tk); if (hung) tape(ctx, tx - 12, ty + 12, 60, 0.75, (sd + 1) % 3, tk * 0.9); else tape(ctx, tx, ty, 92, 0.55, (sd + 1) % 3, tk); } }
    M.recLocal(ctx, -hw, -hh, hw, hh, { t: 'hp_sheet' });
    tags.forEach(([c, s, ux, uy, ur], i) => {                          // 기본 자리: 첫째 왼쪽 아래 끝, 둘째 오른쪽 아래로 더 내려서 (엇갈린 기울기)
      const z = (it.tz || 68) + i * 4, tw = Math.round(measure(ctx, s, z, { weight: 900 }) + z * 1.1), th = Math.round(z * 1.62), a = tm.since(c), x = ux != null ? ux : i % 2 ? hw - tw / 2 + 54 : -hw + tw / 2 - 44, y = uy != null ? uy : hh - 14 + (i % 2 ? 58 : 0) + Math.floor(i / 2) * 90, rt = ur != null ? ur : [-0.105, 0.075, -0.05][i % 3];
      keep.push([x - tw / 2, y - th / 2, x + tw / 2, y + th / 2]); if (a < 0) return; const e = ease.outCubic(seg(a, 0, 0.15)), k = 1.42 - 0.42 * e;
      ctx.save(); ctx.globalAlpha *= 1 - (1 - ql) * qk; ctx.translate(x, y - 26 * (1 - e)); ctx.rotate(rt + (1 - e) * 0.12 * Math.sign(rt)); ctx.scale(k, k); shadow(ctx, tw - 6, th - 6, 0.9 * (1 - e) + 0.05, 1.1); blit(ctx, tagTex(tw, th, i, dim)); txt(ctx, s, 0, z * 0.355, { size: z, weight: 900, color: '#fff8ee', maxW: tw - 30 }); M.recLocal(ctx, -tw / 2, -th / 2, tw / 2, th / 2, { t: 'hp_sheet' }); ctx.restore();
    });
    const gone = off >= 0; if (gone && it.notes) { ctx.globalAlpha *= 1 - (1 - ql) * qk; notes(ctx, it, tm, hw, hh, dim, keep); }          // 떨어질 땐 쪽지도 종이에 붙은 채로
    ctx.restore();
    if (it.notes && !gone) { ctx.globalAlpha *= 1 - (1 - ql) * qk; notes(ctx, it, tm, hw * sc, hh * sc, dim, keep.map((q) => q.map((v) => v * sc))); }
    ctx.restore();
  }
  function tagTex(w, h, v, dim) {                                     // 빨간 딱지: 가위로 자른 네모, 가장자리 흰 줄, 살짝 들린 모서리 빛
    const d = Math.round(dim * 6) / 6;
    return tex(`tag|${w}|${h}|${v % 3}|${d}`, w + 12, h + 12, 1.7, (g) => {
      const r = M.rng(300 + v * 9), x = w / 2, y = h / 2, j = () => (r() - 0.5) * 5; g.beginPath(); g.moveTo(-x + j(), -y + j()); g.lineTo(x + j(), -y + j()); g.lineTo(x + j(), y + j()); g.lineTo(-x + j(), y + j()); g.closePath();
      const q = g.createLinearGradient(-x, -y, x * 0.6, y); q.addColorStop(0, '#ee4a3a'); q.addColorStop(0.55, '#dc3527'); q.addColorStop(1, '#bf281d'); g.fillStyle = q; g.fill(); g.save(); g.clip();
      for (let i = 0; i < w * h / 170; i++) { g.fillStyle = r() < 0.5 ? 'rgba(90,0,0,0.07)' : 'rgba(255,220,200,0.07)'; g.fillRect((r() - 0.5) * w, (r() - 0.5) * h, 1 + r() * 3, 1); }
      g.strokeStyle = 'rgba(255,246,232,0.85)'; g.lineWidth = 3; g.strokeRect(-x + 9, -y + 9, w - 18, h - 18);
      const l = g.createLinearGradient(0, -y, 0, -y + h * 0.5); l.addColorStop(0, 'rgba(255,255,255,0.20)'); l.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = l; g.fillRect(-x, -y, w, h);
      if (d > 0) { g.globalCompositeOperation = 'multiply'; g.fillStyle = AMB(d * 0.6); g.fillRect(-w, -h, w * 2, h * 2); } g.restore();
    });
  }
})();
