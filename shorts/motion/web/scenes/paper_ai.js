// scenes/paper_ai.js — 경제 롱폼 2편 'AI 골드러시' 판 시안 (2026-11-15 사용자: "1번(곡괭이 장수) 좋은데 지금 영상미와 맞지 않을 수도 → 비교 시안 3개")
//   바탕(vis.set, 지폐 판 look='mint' 안에서):
//     silicon = B '은판' — 지폐 판의 2026년 쪽. 짙은 남색 + 은색 지폐 물결선 + 천천히 도는 웨이퍼(다이 격자 + 기요셰 고리) + 은색 미세 글자 테두리
//     tech    = C '현대 테크' — 검정 + 청록·보라 빛 + 원근 격자 바닥 (지폐 테두리 없음, 자막 고딕)
//   조각:
//     ai_hbm3d  3D HBM 메모리: 바탕 기판 → 베이스 다이 → DRAM 12층이 하나씩 떨어져 쌓임(동전 쌓기와 운율) + 가운데 TSV 기둥
//               mode 'engrave' = 판화 셰이더(잉크 = 지금 지폐 테마, 빛을 덜 받을수록 굵은 빗금) | 'clean' = 현대 광택 + 빛나는 TSV·데이터 맥동
//               it: w h · n 층 수 · grow [첫 층, 끝 층](cue|초) · gap 층 사이 · spin · elev · close cue|초(층이 붙어 한 덩어리로)
//     tech_text · tech_num(숫자가 올라가며 둥근 게이지) · tech_bars(막대) · tech_tag(하단 이름표) · tech_glass(유리 카드) · tech_fade(사진 위 그늘)
//   모든 움직임은 나이(age)의 함수 — 같은 시각이면 늘 같은 그림.
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, E = M.ease, TAU = Math.PI * 2;
  const tt = (info, v, d) => (v == null ? d : typeof v === 'number' ? v : info && info.at ? info.at(v) : d);
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const SANS = '"Pretendard", sans-serif';

  function noise(key, w, h, a, seed) {
    return M.cached('ai-noise-' + key, w, h, (c) => {
      const r = M.rng(seed);
      for (let i = 0; i < w * h / 10; i++) { c.fillStyle = (i % 2 ? 'rgba(255,255,255,' : 'rgba(0,0,0,') + (a * (0.3 + r() * 0.7)) + ')'; c.fillRect(r() * w, r() * h, 1.3, 1.3); }
    });
  }
  function glow(ctx, x, y, r, col, a) {
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`);
    ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2);
  }
  function motes(ctx, t, col, n, seed, a0, P) {
    const r = M.rng(seed);
    ctx.save();
    for (let i = 0; i < n; i++) {
      const x0 = r() * P.w, y0 = r() * P.h, sp = 6 + r() * 14, ph = r() * 6.28, sz = 1 + r() * 2.4;
      const x = (x0 + Math.sin(t * 0.21 + ph) * 30 + t * 3) % P.w, y = ((y0 - t * sp) % P.h + P.h) % P.h;
      ctx.fillStyle = `rgba(${col},${a0 * (0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * 0.9 + ph)))})`;
      ctx.beginPath(); ctx.arc(x, y, sz, 0, TAU); ctx.fill();
    }
    ctx.restore();
  }
  function vig(ctx, a, P) {
    const R = Math.max(P.w, P.h), g = ctx.createRadialGradient(P.w / 2, P.h * 0.48, R * 0.26, P.w / 2, P.h / 2, R * 0.68);
    g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`);
    ctx.fillStyle = g; ctx.fillRect(0, 0, P.w, P.h);
  }

  // ---------------------------------------------------------------- B '은판' 바탕
  function siliconTex() {
    const P = X.L.P;
    return M.cached('ai-silicon', P.w, P.h, (c) => {
      const g = c.createLinearGradient(0, 0, 0, P.h); g.addColorStop(0, '#13203a'); g.addColorStop(1, '#070b15');
      c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      c.lineWidth = 0.8;                                              // 지폐 바탕 물결선 (은색, 아주 옅게)
      for (let k = 0; k < 64; k++) {
        const y0 = (k / 64) * P.h * 1.12 - P.h * 0.06;
        c.strokeStyle = `rgba(196,210,230,${k % 4 === 0 ? 0.075 : 0.04})`;
        c.beginPath();
        for (let x = -12; x <= P.w + 12; x += 10) { const y = y0 + Math.sin(x / 150 + k * 0.41) * 15 + Math.sin(x / 41 + k * 1.3) * 2.6; if (x < 0) c.moveTo(x, y); else c.lineTo(x, y); }
        c.stroke();
      }
      c.drawImage(noise('sil', P.w, P.h, 0.05, 31), 0, 0);
    });
  }
  function waferTex(R) {                                              // 웨이퍼: 다이 격자 + 납작한 홈 + 둘레 기요셰 고리(지폐 메달처럼) + 아주 옅은 무지개 결
    const S = Math.ceil(2 * R + 60);
    return M.cached('ai-wafer-' + R, S, S, (c) => {
      const cx = S / 2, cy = S / 2, rw = R * 0.84;
      c.save(); c.beginPath(); c.arc(cx, cy, rw, 0, TAU); c.clip();
      const cg = c.createConicGradient ? c.createConicGradient(0.6, cx, cy) : null;
      if (cg) { [['150,170,255', 0], ['120,220,230', 0.2], ['210,160,240', 0.45], ['150,200,255', 0.7], ['150,170,255', 1]].forEach(([col, s]) => cg.addColorStop(s, `rgba(${col},0.07)`)); c.fillStyle = cg; c.fillRect(0, 0, S, S); }
      const dw = R * 0.105, dh = R * 0.13;
      c.strokeStyle = 'rgba(205,218,236,0.20)'; c.lineWidth = 1;
      for (let gx = -12; gx <= 12; gx++) for (let gy = -10; gy <= 10; gy++) {
        const x = cx + gx * dw - dw / 2, y = cy + gy * dh - dh / 2;
        const far = Math.max(Math.hypot(x - cx, y - cy), Math.hypot(x + dw - cx, y - cy), Math.hypot(x - cx, y + dh - cy), Math.hypot(x + dw - cx, y + dh - cy));
        if (far > rw * 0.97) continue;
        c.strokeRect(x + 2, y + 2, dw - 4, dh - 4);
        c.fillStyle = 'rgba(205,218,236,0.07)'; c.fillRect(x + dw * 0.18, y + dh * 0.46, dw * 0.64, dh * 0.08);
      }
      c.restore();
      c.strokeStyle = 'rgba(214,226,242,0.55)'; c.lineWidth = 2;        // 웨이퍼 테두리 + 아래 납작한 홈
      c.beginPath(); const fa = 0.16; c.arc(cx, cy, rw, Math.PI / 2 + fa, Math.PI / 2 - fa + TAU); c.closePath(); c.stroke();
      for (let j = 0; j < 30; j++) {                                   // 기요셰 고리 (물결 원 30겹이 엮임)
        c.strokeStyle = `rgba(200,214,234,${j % 3 === 0 ? 0.24 : 0.12})`; c.lineWidth = 0.9; c.beginPath();
        for (let a = 0; a <= TAU + 0.004; a += TAU / 900) {
          const r = R * 0.935 + R * 0.05 * Math.sin(a * 40 + j * (TAU / 30)) * (0.7 + 0.3 * Math.cos(a * 4));
          const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r; if (a === 0) c.moveTo(x, y); else c.lineTo(x, y);
        }
        c.stroke();
      }
      c.strokeStyle = 'rgba(214,226,242,0.38)'; c.lineWidth = 1.3;
      [0.875, 0.995].forEach((f) => { c.beginPath(); c.arc(cx, cy, R * f, 0, TAU); c.stroke(); });
    });
  }
  function siliconBg(ctx, t, b) {
    const P = X.L.P, o = b.vis.wafer || {};
    ctx.drawImage(siliconTex(), 0, 0);
    glow(ctx, P.w * 0.18, P.h * 0.05, P.w * 0.55, '150,180,230', 0.13 + 0.02 * Math.sin(t * 0.8));
    const R = Math.round(o.R || P.h * 0.6), wt = waferTex(R);
    ctx.save(); ctx.globalAlpha = o.a == null ? 0.9 : o.a;
    ctx.translate(o.x == null ? P.w * 0.31 : o.x, o.y == null ? P.h * 0.52 : o.y); ctx.rotate(t * (o.spin == null ? 0.018 : o.spin));
    ctx.drawImage(wt, -wt.width / 2, -wt.height / 2); ctx.restore();
    const sw = ((t * 0.09) % 1.6) - 0.3;                               // 은박 빛 한 줄이 천천히 훑음
    if (sw > -0.2 && sw < 1.2) { const x = sw * P.w, g = ctx.createLinearGradient(x - 220, 0, x + 220, 0);
      g.addColorStop(0, 'rgba(220,232,250,0)'); g.addColorStop(0.5, 'rgba(220,232,250,0.05)'); g.addColorStop(1, 'rgba(220,232,250,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, P.w, P.h); }
  }

  // ---------------------------------------------------------------- C '현대 테크' 바탕
  function techBg(ctx, t, b) {
    const P = X.L.P, o = b.vis.tech || {};
    ctx.fillStyle = '#04060b'; ctx.fillRect(0, 0, P.w, P.h);
    glow(ctx, P.w * 0.24 + Math.sin(t * 0.3) * 40, P.h * 0.38, P.w * 0.5, '0,190,255', 0.15 + 0.03 * Math.sin(t * 0.7));
    glow(ctx, P.w * 0.82, P.h * 0.22 + Math.cos(t * 0.25) * 30, P.w * 0.45, '120,80,255', 0.13);
    if (o.grid === false) return;
    const hy = P.h * (o.hy || 0.64), vx = P.w * 0.5;
    ctx.save(); ctx.beginPath(); ctx.rect(0, hy, P.w, P.h - hy); ctx.clip();
    ctx.strokeStyle = 'rgba(80,200,255,0.11)'; ctx.lineWidth = 1;
    for (let k = -26; k <= 26; k++) { ctx.beginPath(); ctx.moveTo(vx + k * 34, hy); ctx.lineTo(vx + k * 300, P.h + 30); ctx.stroke(); }
    const ph = (t * 0.32) % 1;
    for (let j = 0; j < 14; j++) { const u = (j + ph) / 14, y = hy + (P.h - hy) * Math.pow(u, 2.2); ctx.globalAlpha = 0.2 + 0.8 * u; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(P.w, y); ctx.stroke(); }
    ctx.restore();
    const g = ctx.createLinearGradient(0, hy - 2, 0, hy + 90); g.addColorStop(0, 'rgba(4,6,11,0)'); g.addColorStop(0, 'rgba(60,190,255,0.16)'); g.addColorStop(1, 'rgba(4,6,11,0)');
    ctx.fillStyle = g; ctx.fillRect(0, hy - 2, P.w, 92);
  }

  if (X.MINTSET) {
    X.MINTSET.silicon = { theme: 'silicon', col: '200,214,232', bg: siliconBg, over(ctx, t) { const P = X.L.P; motes(ctx, t, '205,220,240', 40, 41, 0.16, P); vig(ctx, 0.55, P); } };
    X.MINTSET.tech = { theme: 'tech', frame: false, bg: techBg, over(ctx, t) { const P = X.L.P; motes(ctx, t, '120,220,255', 34, 43, 0.22, P); vig(ctx, 0.5, P); } };
  }

  // ---------------------------------------------------------------- 3D HBM
  (() => {
    let R = null, glc = null;
    const cache = new Map();
    const VERT = `
      varying vec3 vN; varying vec2 vUv; varying vec3 vLocal; varying vec3 vView;
      void main() {
        vUv = uv; vLocal = position;
        #ifdef USE_INSTANCING
          mat4 mw = modelMatrix * instanceMatrix;
        #else
          mat4 mw = modelMatrix;
        #endif
        vec4 wp = mw * vec4(position, 1.0);
        vN = normalize(mat3(viewMatrix) * mat3(mw) * normal);
        vView = (viewMatrix * wp).xyz;
        gl_Position = projectionMatrix * viewMatrix * wp;
      }`;
    // uKind: 0 DRAM 윗면 · 1 옆면 · 2 베이스 다이 윗면 · 3 기판 · 4 TSV
    const PAT = `
      float lines(vec2 p, float ang, float sp) { float c = cos(ang), s = sin(ang); float u = (p.x * c + p.y * s) / sp; return abs(fract(u) - 0.5) * 2.0; }
      float pat(float kind, vec2 u) {
        if (kind < 0.5) {
          float strip = step(abs(u.y - 0.5), 0.075);
          float g = max(step(abs(fract(u.x * 8.0) - 0.5), 0.03), step(abs(fract(u.y * 4.0) - 0.5), 0.022)) * (1.0 - strip);
          float border = step(min(min(u.x, 1.0 - u.x), min(u.y, 1.0 - u.y)), 0.022);
          float dots = strip * step(length(vec2(fract(u.x * 26.0) - 0.5, fract(u.y * 26.0) - 0.5)), 0.24);
          float edge = step(abs(abs(u.y - 0.5) - 0.075), 0.006);
          return max(max(g * 0.85, border), max(dots, edge));
        } else if (kind < 2.5) {
          float bumps = step(length(vec2(fract(u.x * 18.0) - 0.5, fract(u.y * 18.0) - 0.5)), 0.2);
          float border = step(min(min(u.x, 1.0 - u.x), min(u.y, 1.0 - u.y)), 0.03);
          return max(bumps * 0.8, border);
        } else if (kind < 3.5) {
          float tr = step(abs(fract(u.x * 14.0 + u.y * 3.0) - 0.5), 0.04) * step(0.55, fract(u.y * 7.0));
          float border = step(min(min(u.x, 1.0 - u.x), min(u.y, 1.0 - u.y)), 0.015);
          return max(tr * 0.7, border);
        }
        return 0.0;
      }`;
    const FRAG_E = `
      uniform vec3 uInk; uniform vec3 uBase; uniform vec3 uHi; uniform float uKind; uniform float uSp; uniform float uA;
      varying vec3 vN; varying vec2 vUv; varying vec3 vLocal; varying vec3 vView;
      ${PAT}
      void main() {
        vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n;
        vec3 L = normalize(vec3(-0.45, 0.8, 0.55));
        float d = max(dot(n, L), 0.0), shade = 0.36 + 0.64 * d;
        float spec = pow(max(dot(reflect(-L, n), vec3(0.0, 0.0, 1.0)), 0.0), 22.0);
        vec2 p = gl_FragCoord.xy;
        float ink = max(step(lines(p, 0.78, uSp), clamp((0.95 - shade) * 1.25, 0.0, 0.95)), step(lines(p, -0.62, uSp * 1.15), clamp((0.55 - shade) * 1.6, 0.0, 0.9)));
        if (uKind > 3.5) ink = 1.0;
        else if (abs(uKind - 1.0) < 0.5) ink = max(ink, step(lines(p, 0.0, uSp * 0.75), 0.42));
        else ink = max(ink * 0.75, pat(uKind, vUv));
        vec3 col = mix(uBase, uHi, smoothstep(0.35, 0.9, spec));
        col = mix(col, uInk, clamp(ink, 0.0, 1.0) * (1.0 - smoothstep(0.45, 0.85, spec)));
        gl_FragColor = vec4(col, uA);
      }`;
    const FRAG_C = `
      uniform vec3 uBody; uniform vec3 uGlow; uniform vec3 uGlow2; uniform float uKind; uniform float uA; uniform float uT; uniform float uFlash;
      varying vec3 vN; varying vec2 vUv; varying vec3 vLocal; varying vec3 vView;
      ${PAT}
      void main() {
        vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n;
        vec3 L = normalize(vec3(-0.5, 0.85, 0.45)), V = normalize(-vView);
        float d = max(dot(n, L), 0.0);
        float fres = pow(1.0 - max(dot(n, V), 0.0), 3.0);
        float spec = pow(max(dot(reflect(-L, n), V), 0.0), 46.0);
        vec3 col = uBody * (0.32 + 0.78 * d) + vec3(0.9, 0.95, 1.0) * spec * 0.6 + uGlow * fres * 0.45;
        if (uKind > 3.5) { col = uGlow * 1.5 + vec3(0.4); }
        else if (uKind < 0.5 || abs(uKind - 2.0) < 0.5 || abs(uKind - 3.0) < 0.5) {
          float pt = pat(uKind, vUv);
          float pulse = 0.55 + 0.45 * sin(uT * 3.2 - vUv.x * 18.0);
          col += mix(uGlow2, uGlow, vUv.x) * pt * (uKind < 0.5 ? 0.42 * pulse : 0.22);
        } else { col += uGlow * 0.12 * step(0.5, fract(vLocal.y * 40.0)); }
        col += uGlow * uFlash * 0.9;
        gl_FragColor = vec4(col, uA);
      }`;
    function v3(c) { const v = parseInt(c.slice(1), 16); return new THREE.Vector3(((v >> 16) & 255) / 255, ((v >> 8) & 255) / 255, (v & 255) / 255); }
    function matE(kind, pal) {
      return new THREE.ShaderMaterial({ uniforms: { uInk: { value: v3(pal.ink) }, uBase: { value: v3(pal.base) }, uHi: { value: v3(pal.hi) }, uKind: { value: kind }, uSp: { value: pal.sp || 4.0 }, uA: { value: 1 } },
        vertexShader: VERT, fragmentShader: FRAG_E });
    }
    function matC(kind, pal) {
      return new THREE.ShaderMaterial({ uniforms: { uBody: { value: v3(kind === 2 ? '#1a2130' : kind === 3 ? '#0e1520' : '#2a3446') }, uGlow: { value: v3(pal.glow || '#35d6ff') },
        uGlow2: { value: v3(pal.glow2 || '#7a5cff') }, uKind: { value: kind }, uA: { value: 1 }, uT: { value: 0 }, uFlash: { value: 0 } }, vertexShader: VERT, fragmentShader: FRAG_C });
    }
    function boxMats(top, side, mk, pal) { const s = mk(side, pal), tp = mk(top, pal); return [s, s, tp, s, s, s]; }   // BoxGeometry 면 순서: +x −x +y −y +z −z
    function build(it, pal) {
      const key = JSON.stringify([it.mode, it.n, it.gap, pal]);
      if (cache.has(key)) return cache.get(key);
      const mk = it.mode === 'clean' ? matC : matE, scene = new THREE.Scene(), n = it.n || 12;
      const sub = new THREE.Mesh(new THREE.BoxGeometry(2.3, 0.12, 2.0), boxMats(3, 1, mk, pal)); sub.position.y = -0.06; scene.add(sub);
      const base = new THREE.Mesh(new THREE.BoxGeometry(1.42, 0.1, 1.24), boxMats(2, 1, mk, pal)); base.position.y = 0.05; scene.add(base);
      const dieG = new THREE.BoxGeometry(1.32, 0.06, 1.14), layers = [];
      for (let k = 0; k < n; k++) { const m = new THREE.Mesh(dieG, boxMats(0, 1, mk, pal)); scene.add(m); layers.push(m); }
      const tsvG = new THREE.CylinderGeometry(0.014, 0.014, 1, 8, 1), tsv = new THREE.InstancedMesh(tsvG, mk(4, pal), 18);
      scene.add(tsv);
      const cam = new THREE.PerspectiveCamera(24, 1, 0.1, 100);
      const out = { scene, layers, tsv, cam, sub, base, n, m4: new THREE.Matrix4(), q: new THREE.Quaternion(), v: new THREE.Vector3(), s: new THREE.Vector3() };
      cache.set(key, out); return out;
    }
    function pal(it) {
      if (it.mode === 'clean') return { glow: it.glow || '#35d6ff', glow2: it.glow2 || '#7a5cff' };
      const MI = X.MINT;                                                // 판화: 지금 지폐 테마의 잉크와 종이 (어두운 바탕이면 은빛 몸통 + 짙은 잉크)
      if (it.ink && it.base) return { ink: it.ink, base: it.base, hi: it.hi || '#fbf7ec', sp: it.sp || 4.0 };
      return MI.dark ? { ink: it.ink || '#0f1b2e', base: it.base || '#c4ceda', hi: '#f2f6fb', sp: it.sp || 4.0 }
        : { ink: it.ink || MI.ink, base: it.base || '#e2d8bf', hi: '#fbf6e8', sp: it.sp || 4.0 };
    }
    D.ai_hbm3d = (ctx, it, k, age, info) => {
      if (typeof THREE === 'undefined') return;
      const w = Math.round(it.w || 900), h = Math.round(it.h || 800), P0 = pal(it), S = build(it, P0), n = S.n, clean = it.mode === 'clean';
      if (!R) { glc = document.createElement('canvas'); R = new THREE.WebGLRenderer({ canvas: glc, antialias: true, alpha: true, preserveDrawingBuffer: true }); R.setClearColor(0x000000, 0); }
      if (glc.width !== w || glc.height !== h) R.setSize(w, h, false);
      const g0 = tt(info, (it.grow || [0.3, 3])[0], 0.3), g1 = tt(info, (it.grow || [0.3, 3])[1], 3), fall = 0.42;
      const cl = it.close != null ? E.inOutCubic(seg(age, tt(info, it.close, 99), tt(info, it.close, 99) + 0.8)) : 0;
      const gap = (it.gap == null ? 0.1 : it.gap) * (1 - cl) + 0.008 * cl, pitch = 0.06 + gap, y0 = 0.1 + 0.03;
      let top = 0.1, landed = 0;
      S.layers.forEach((m, kk) => {
        const tk = g0 + (g1 - g0) * (n > 1 ? kk / (n - 1) : 0), u = age - tk, yk = y0 + kk * pitch;
        const mats = Array.isArray(m.material) ? m.material : [m.material];
        if (u < -fall) { m.visible = false; return; }
        m.visible = true;
        let y = yk, rz = 0;
        if (u < 0) { const e = 1 + u / fall; y = yk + 2.6 * (1 - e * e); rz = (1 - e) * 0.22 * (kk % 2 ? 1 : -1); }
        else if (u < 0.16) { y = yk + Math.sin((u / 0.16) * Math.PI) * 0.035; landed = kk + 1; }
        else landed = kk + 1;
        m.position.set(0, y, 0); m.rotation.set(0, 0, rz);
        if (clean) { const fl = u >= 0 ? Math.exp(-u * 5) : 0; new Set(mats).forEach((mt) => { mt.uniforms.uFlash.value = fl; mt.uniforms.uT.value = age; }); }
        if (u >= 0) top = Math.max(top, yk + 0.03);
      });
      if (clean) [S.sub, S.base].forEach((m) => new Set(m.material).forEach((mt) => { mt.uniforms.uT.value = age; }));
      const hgt = Math.max(0.0001, top - 0.1);                           // TSV 기둥: 베이스 위에서 지금 쌓인 꼭대기까지 (가운데 띠 2줄 × 9)
      for (let j = 0; j < 18; j++) {
        const x = -0.5 + (j % 9) * 0.125, z = j < 9 ? -0.045 : 0.045;
        S.v.set(x, 0.1 + hgt / 2, z); S.q.identity(); S.s.set(1, landed ? hgt : 0.0001, 1); S.m4.compose(S.v, S.q, S.s); S.tsv.setMatrixAt(j, S.m4);
      }
      S.tsv.instanceMatrix.needsUpdate = true;
      if (clean) { S.tsv.material.uniforms.uT.value = age; }
      const spin = it.spin == null ? 0.07 : it.spin, ang = (it.ang == null ? 0.72 : it.ang) + age * spin, elev = it.elev == null ? 0.42 : it.elev;
      const H = y0 + (n - 1) * (0.06 + (it.gap == null ? 0.1 : it.gap)) + 0.06, cy = H * 0.42, dist = (it.dist || 6.4) * Math.max(1, H / 1.9);
      S.cam.aspect = w / h; S.cam.updateProjectionMatrix();
      S.cam.position.set(Math.sin(ang) * Math.cos(elev) * dist, cy + Math.sin(elev) * dist, Math.cos(ang) * Math.cos(elev) * dist); S.cam.lookAt(0, cy, 0);
      R.render(S.scene, S.cam);
      const pr = (x, y, z) => { S.v.set(x, y, z).project(S.cam); return [S.v.x * w / 2, -S.v.y * h / 2]; };
      const [gx, gy] = pr(0, -0.12, 0), sc = Math.abs(pr(1.3, -0.12, 0)[0] - gx) + Math.abs(pr(0, -0.12, 1.2)[0] - gx) + 120;
      ctx.save(); ctx.translate(gx, gy); ctx.scale(1, 0.32);             // 바닥 그림자(판화) / 바닥 빛(현대)
      const gg = ctx.createRadialGradient(0, 0, 4, 0, 0, sc);
      if (clean) { gg.addColorStop(0, 'rgba(53,214,255,0.32)'); gg.addColorStop(1, 'rgba(53,214,255,0)'); }
      else { gg.addColorStop(0, X.IK(0.28)); gg.addColorStop(1, X.IK(0)); }
      ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(0, 0, sc, 0, TAU); ctx.fill(); ctx.restore();
      if (clean) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha *= 0.55; ctx.filter = 'blur(16px)'; ctx.drawImage(glc, -w / 2, -h / 2, w, h); ctx.restore(); }
      ctx.drawImage(glc, -w / 2, -h / 2, w, h);
      if (M.RECA && ctx.globalAlpha > 0.3) {                             // 겹침 검사: 칩 덩어리가 차지하는 곳
        const pts = [[-1.15, -0.12, -1], [1.15, -0.12, -1], [-1.15, -0.12, 1], [1.15, -0.12, 1], [-0.7, top, -0.6], [0.7, top, -0.6], [-0.7, top, 0.6], [0.7, top, 0.6]].map(([a, b2, c]) => pr(a, b2, c));
        const m = ctx.getTransform(), q = pts.map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
        M.RECA.push({ k: 'i', t: 'hbm', b: [Math.min(...q.map((p) => p[0])), Math.min(...q.map((p) => p[1])), Math.max(...q.map((p) => p[0])), Math.max(...q.map((p) => p[1]))].map(Math.round) });
      }
    };
    X.SELF.ai_hbm3d = 0.01;
    X.RAWC.add('ai_hbm3d');
  })();

  // ---------------------------------------------------------------- C 테크 조각 (제 색)
  function recText(ctx, s, x0, y0, x1, y1) {
    if (!M.RECA || ctx.globalAlpha <= 0.3) return;
    const m = ctx.getTransform(), q = [[x0, y0], [x1, y0], [x0, y1], [x1, y1]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
    const b = [Math.min(...q.map((p) => p[0])), Math.min(...q.map((p) => p[1])), Math.max(...q.map((p) => p[0])), Math.max(...q.map((p) => p[1]))].map(Math.round);
    M.RECA.push({ k: 't', s: String(s).slice(0, 24), plate: true, b, pb: b });
  }
  function ttext(ctx, s, x, y, o) {                                    // 고딕 한 줄 (그라디언트·빛·자간)
    const size = o.size || 48;
    ctx.save(); ctx.font = `${o.weight || 700} ${size}px ${SANS}`; ctx.letterSpacing = (o.track || 0) + 'px';
    const tw = ctx.measureText(s).width, x0 = o.align === 'left' ? x : o.align === 'right' ? x - tw : x - tw / 2;
    ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
    let fill = o.color || '#f4f7fb';
    if (o.grad) { const g = ctx.createLinearGradient(x0, y - size * 0.8, x0 + tw, y); g.addColorStop(0, o.grad[0]); g.addColorStop(1, o.grad[1]); fill = g; }
    if (o.glow) { ctx.shadowColor = o.glow; ctx.shadowBlur = size * (o.glowR || 0.32); }
    if (o.outline) { ctx.lineWidth = o.outline; ctx.strokeStyle = fill; ctx.strokeText(s, x0, y); } else { ctx.fillStyle = fill; ctx.fillText(s, x0, y); }
    ctx.restore();
    recText(ctx, s, x0, y - size * 0.8, x0 + tw, y + size * 0.18);
    return tw;
  }
  RAW('tech_text', (ctx, it, k, age) => {
    const e = E.outCubic(seg(age, 0, it.dur || 0.5));
    ctx.save(); ctx.globalAlpha *= e; ctx.translate(0, (1 - e) * (it.rise == null ? 26 : it.rise));
    ttext(ctx, it.s, 0, 0, it); ctx.restore();
  }, 0.5);
  RAW('tech_tag', (ctx, it, k, age) => {                                // 하단 이름표: 빛나는 세로 막대 + 작은 영문 머리 + 큰 이름
    const e = E.outCubic(seg(age, 0, 0.6)), h = it.h || 120;
    ctx.save(); ctx.globalAlpha *= seg(age, 0, 0.3);
    const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, '#35d6ff'); g.addColorStop(1, '#7a5cff');
    ctx.fillStyle = g; ctx.shadowColor = 'rgba(53,214,255,0.8)'; ctx.shadowBlur = 18; ctx.fillRect(0, -h / 2, 6, h * e); ctx.shadowBlur = 0;
    ctx.beginPath(); ctx.rect(14, -h / 2 - 20, 1400, h + 40); ctx.clip();
    ctx.translate(-(1 - e) * 120, 0);
    if (it.top) ttext(ctx, it.top, 30, -h / 2 + 38, { size: it.topSize || 30, weight: 700, color: '#6fe3ff', track: 6, align: 'left' });
    ttext(ctx, it.s, 28, h / 2 - 8, { size: it.size || 64, weight: 800, align: 'left' });
    ctx.restore();
  }, 0.6);
  RAW('tech_glass', (ctx, it, k, age) => {                              // 유리 카드 (옅은 흰 막 + 위쪽 빛 테두리)
    const w = it.w || 600, h = it.h || 400, r = it.r || 28, e = E.outCubic(seg(age, 0, 0.5));
    ctx.save(); ctx.globalAlpha *= e; ctx.translate(0, (1 - e) * 30);
    ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18;
    ctx.fillStyle = 'rgba(18,24,36,0.66)'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, r); ctx.fill(); ctx.shadowColor = 'transparent';
    const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, 'rgba(255,255,255,0.10)'); g.addColorStop(1, 'rgba(255,255,255,0.02)');
    ctx.fillStyle = g; ctx.fill();
    const bg = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); bg.addColorStop(0, 'rgba(120,230,255,0.55)'); bg.addColorStop(0.5, 'rgba(255,255,255,0.10)'); bg.addColorStop(1, 'rgba(140,110,255,0.4)');
    ctx.strokeStyle = bg; ctx.lineWidth = 1.6; ctx.stroke();
    ctx.restore();
  }, 0.5);
  RAW('tech_num', (ctx, it, k, age) => {                                 // 숫자가 0 → v 로 올라가며 둥근 게이지가 차오름
    const r = it.r || 210, dur = it.count || 1.1, e = E.outCubic(seg(age, 0, dur)), v = (it.v || 0) * e, frac = (it.frac == null ? (it.v || 0) / 100 : it.frac) * e;
    ctx.save(); ctx.globalAlpha *= seg(age, 0, 0.25);
    ctx.lineCap = 'round';
    ctx.strokeStyle = 'rgba(255,255,255,0.08)'; ctx.lineWidth = 20; ctx.beginPath(); ctx.arc(0, 0, r, 0, TAU); ctx.stroke();
    for (let j = 0; j < 60; j++) { const a = -Math.PI / 2 + j / 60 * TAU, on = j / 60 <= frac; ctx.strokeStyle = on ? 'rgba(160,235,255,0.55)' : 'rgba(255,255,255,0.12)'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(Math.cos(a) * (r + 22), Math.sin(a) * (r + 22)); ctx.lineTo(Math.cos(a) * (r + (j % 5 ? 30 : 38)), Math.sin(a) * (r + (j % 5 ? 30 : 38))); ctx.stroke(); }
    if (frac > 0.002) {
      const cg = ctx.createConicGradient(-Math.PI / 2, 0, 0); cg.addColorStop(0, '#35d6ff'); cg.addColorStop(Math.max(0.01, frac), '#8b6bff'); cg.addColorStop(1, '#8b6bff');
      ctx.strokeStyle = cg; ctx.lineWidth = 20; ctx.shadowColor = 'rgba(53,214,255,0.9)'; ctx.shadowBlur = 26;
      ctx.beginPath(); ctx.arc(0, 0, r, -Math.PI / 2, -Math.PI / 2 + frac * TAU); ctx.stroke(); ctx.shadowBlur = 0;
      const a = -Math.PI / 2 + frac * TAU; ctx.fillStyle = '#ffffff'; ctx.shadowColor = '#35d6ff'; ctx.shadowBlur = 20; ctx.beginPath(); ctx.arc(Math.cos(a) * r, Math.sin(a) * r, 9, 0, TAU); ctx.fill(); ctx.shadowBlur = 0;
    }
    const size = it.size || 150, s = Math.round(v) + '';
    ctx.font = `800 ${size}px ${SANS}`; const nw = ctx.measureText(s).width; ctx.font = `700 ${size * 0.45}px ${SANS}`; const pw = ctx.measureText(it.suffix || '%').width;
    const x0 = -(nw + pw + 6) / 2;
    ttext(ctx, s, x0, size * 0.32, { size, weight: 800, grad: ['#ffffff', '#9fe9ff'], glow: 'rgba(53,214,255,0.55)', align: 'left' });
    ttext(ctx, it.suffix || '%', x0 + nw + 6, size * 0.32, { size: size * 0.45, weight: 700, color: '#9fe9ff', align: 'left' });
    if (it.sub) ttext(ctx, it.sub, 0, size * 0.32 + 64, { size: it.subSize || 34, weight: 600, color: 'rgba(220,232,245,0.8)', track: 2 });
    ctx.restore();
  }, 0.5);
  RAW('tech_bars', (ctx, it, k, age) => {                                // 가로 막대 (위 이름 · 끝 값), 차례로 자람
    const rows = it.rows || [], w = it.w || 620, rh = it.rh || 110, mx = it.max || Math.max(...rows.map((r) => r[1]), 1);
    ctx.save();
    rows.forEach(([lab, val, vt], i) => {
      const t0 = i * (it.stagger == null ? 0.45 : it.stagger), e = E.outCubic(seg(age, t0, t0 + 0.8)), y = -((rows.length - 1) * rh) / 2 + i * rh;
      if (e <= 0) return;
      ctx.save(); ctx.globalAlpha *= seg(age, t0, t0 + 0.25);
      ttext(ctx, lab, -w / 2, y - 26, { size: it.ls || 34, weight: 600, color: 'rgba(220,232,245,0.85)', align: 'left' });
      ctx.fillStyle = 'rgba(255,255,255,0.07)'; ctx.beginPath(); ctx.roundRect(-w / 2, y - 6, w * 0.82, 30, 15); ctx.fill();
      const bw = w * 0.82 * (val / mx) * e, g = ctx.createLinearGradient(-w / 2, 0, -w / 2 + w * 0.82, 0);
      g.addColorStop(0, i ? '#7a5cff' : '#2fb7ff'); g.addColorStop(1, i ? '#c08bff' : '#6ff0ff');
      ctx.fillStyle = g; ctx.shadowColor = i ? 'rgba(150,110,255,0.8)' : 'rgba(53,214,255,0.8)'; ctx.shadowBlur = 18;
      ctx.beginPath(); ctx.roundRect(-w / 2, y - 6, Math.max(30, bw), 30, 15); ctx.fill(); ctx.shadowBlur = 0;
      if (e > 0.6) ttext(ctx, vt, -w / 2 + w * 0.82 + 24, y + 22, { size: it.vs || 46, weight: 800, align: 'left', color: '#ffffff' });
      ctx.restore();
    });
    ctx.restore();
  }, 0.5);
  RAW('tech_photo', (ctx, it, k, age) => {                               // 둥근 모서리 사진 카드 (빛 테두리 + 아래 작은 설명)
    const im = X.imgs[it.img]; if (!im || !im.width) return;
    const w = it.w || 640, h = it.h || 420, r = it.r || 22, z = M.lerp(1.0, 1.06, seg(age, 0, 8));
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 44; ctx.shadowOffsetY = 20;
    ctx.fillStyle = '#0b1018'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, r); ctx.fill(); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, r); ctx.clip();
    const ir = im.width / im.height, rr = w / h; let sw = im.width, sh = im.height; if (ir > rr) sw = sh * rr; else sh = sw / rr; sw /= z; sh /= z;
    ctx.filter = it.grade || 'contrast(1.1) brightness(0.9)'; ctx.drawImage(im, (im.width - sw) / 2, (im.height - sh) / 2, sw, sh, -w / 2, -h / 2, w, h); ctx.filter = 'none';
    const g = ctx.createLinearGradient(0, h * 0.1, 0, h / 2); g.addColorStop(0, 'rgba(4,6,11,0)'); g.addColorStop(1, 'rgba(4,6,11,0.8)'); ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.restore();
    const bg = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); bg.addColorStop(0, 'rgba(120,230,255,0.7)'); bg.addColorStop(1, 'rgba(140,110,255,0.5)');
    ctx.strokeStyle = bg; ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, r); ctx.stroke();
    if (it.cap) ttext(ctx, it.cap, -w / 2 + 26, h / 2 - 24, { size: it.capSize || 32, weight: 600, color: '#e6f2ff', align: 'left' });
    if (M.RECA && ctx.globalAlpha > 0.3) { const m = ctx.getTransform(), q = [[-w / 2, -h / 2], [w / 2, h / 2]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
      M.RECA.push({ k: 'm', t: 'tech_photo', b: [q[0][0], q[0][1], q[1][0], q[1][1]].map(Math.round) }); }
  }, 0.01);
  RAW('tech_fade', (ctx, it) => {                                        // 사진 위 그늘 (글이 읽히게): dir left|right|bottom
    const w = it.w || 1980, h = it.h || 1120, a = it.a == null ? 0.75 : it.a, d = it.dir || 'left';
    const g = d === 'bottom' ? ctx.createLinearGradient(0, h / 2, 0, -h / 2 + h * 0.3) : ctx.createLinearGradient(d === 'left' ? -w / 2 : w / 2, 0, d === 'left' ? -w / 2 + w * 0.6 : w / 2 - w * 0.6, 0);
    g.addColorStop(0, `rgba(4,6,11,${a})`); g.addColorStop(1, 'rgba(4,6,11,0)');
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
  }, 0.01);
})();
