// scenes/paper_mint3d.js — 지폐 판 3D 조각 (2026-11-14 사용자 "통·동전이 너무 허접 → 3D 로")
//   mint_coins3d : 동전이 하나씩 돌며 떨어져 튕기고 쌓여 더미가 자람 (판화 셰이더: 빛을 덜 받을수록 굵은 빗금, 앞면 동심원 무늬, 옆면 톱니)
//     it: w h (그릴 상자) · n 동전 수 · grow [시작초, 끝초] (더미가 자라는 시간) · full 처음부터 쌓여 있는 비율(0~1)
//         rain [[시작초, 끝초, 초당 개수]] 더미 위로 계속 떨어지는 동전 · cam 'low'|'high' · spin 카메라가 도는 빠르기 · seed
//   모든 움직임은 나이(age)의 함수 — 같은 시각이면 늘 같은 그림 (나눠 그리기·부분 다시 그리기와 맞음).
'use strict';
(() => {
  const X = M.PAPER, D = X.D;
  let R = null, glc = null, mk = null;
  const cache = new Map();

  const VERT = `
    varying vec3 vN; varying vec2 vUv; varying vec3 vLocal;
    void main() {
      vUv = uv; vLocal = position;
      #ifdef USE_INSTANCING
        mat4 mw = modelMatrix * instanceMatrix;
        vN = normalize(mat3(viewMatrix) * mat3(mw) * normal);
        gl_Position = projectionMatrix * viewMatrix * mw * vec4(position, 1.0);
      #else
        vN = normalize(normalMatrix * normal);
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      #endif
    }`;
  // 판화 셰이더: 밝기 → 사선 빗금 두께 (어두울수록 굵게, 더 어두우면 교차 빗금), 하이라이트는 종이색 그대로
  const FRAG = `
    uniform vec3 uInk; uniform vec3 uBase; uniform vec3 uHi; uniform vec3 uLight; uniform float uSp; uniform float uFace;
    varying vec3 vN; varying vec2 vUv; varying vec3 vLocal;
    float lines(vec2 p, float ang, float sp) { float c = cos(ang), s = sin(ang); float u = (p.x * c + p.y * s) / sp; return abs(fract(u) - 0.5) * 2.0; }
    void main() {
      vec3 n = normalize(vN);
      float d = max(dot(n, normalize(uLight)), 0.0);
      float shade = 0.34 + 0.66 * d;
      float spec = pow(max(dot(reflect(-normalize(uLight), n), vec3(0.0, 0.0, 1.0)), 0.0), 18.0);
      vec2 p = gl_FragCoord.xy;
      float ink = 0.0;
      float t1 = clamp((0.95 - shade) * 1.25, 0.0, 0.95);
      ink = max(ink, step(lines(p, 0.78, uSp), t1));
      float t2 = clamp((0.55 - shade) * 1.6, 0.0, 0.9);
      ink = max(ink, step(lines(p, -0.62, uSp * 1.15), t2));
      if (uFace > 0.5) {                       // 앞·뒷면: 테두리 두 줄 + 가운데 동심원 결
        float r = length(vUv - 0.5) * 2.0;
        ink = max(ink, step(abs(r - 0.9), 0.035));
        ink = max(ink, step(abs(r - 0.76), 0.02));
        ink = max(ink, step(abs(fract(r * 7.0) - 0.5), 0.07) * step(r, 0.7) * 0.85);
      } else {                                 // 옆면: 톱니(세로 줄)
        ink = max(ink, step(abs(fract(vUv.x * 90.0) - 0.5), 0.18));
      }
      vec3 col = mix(uBase, uHi, smoothstep(0.35, 0.9, spec));
      col = mix(col, uInk, ink * (1.0 - smoothstep(0.45, 0.85, spec)));
      gl_FragColor = vec4(col, 1.0);
    }`;

  function hex(c) { const v = parseInt(c.slice(1), 16); return new THREE.Vector3(((v >> 16) & 255) / 255, ((v >> 8) & 255) / 255, (v & 255) / 255); }
  function mats(theme) {
    const th = theme || {};
    const u = (face) => ({ uInk: { value: hex(th.coinInk || '#5a3508') }, uBase: { value: hex(th.coinBase || '#d9b065') }, uHi: { value: hex('#fbf1d2') },
      uLight: { value: new THREE.Vector3(-0.45, 0.8, 0.55) }, uSp: { value: 4.2 }, uFace: { value: face } });
    const side = new THREE.ShaderMaterial({ uniforms: u(0), vertexShader: VERT, fragmentShader: FRAG });
    const face = new THREE.ShaderMaterial({ uniforms: u(1), vertexShader: VERT, fragmentShader: FRAG });
    return [side, face, face];
  }

  // 더미 모양: 원뿔꼴로 아래부터 차오름. 동전마다 자리(쉬는 위치·기울기)와 떨어질 시각을 미리 정함 (결정적)
  function build(it) {
    const key = JSON.stringify([it.n, it.seed, it.grow, it.full, it.rain, it.r, it.w, it.h]);
    if (cache.has(key)) return cache.get(key);
    const rng = M.rng(it.seed || 7), n = it.n || 260, R0 = it.r || 3.2;
    const rest = [];
    // 원뿔 더미: 층 간격 dy, 층마다 그 높이의 원 넓이만큼 동전 (총 n 개가 되도록 높이 H 를 맞춤)
    const dy = 0.07, area = Math.PI * 0.42 * 0.42 / 0.8;
    let H = R0 * 0.5;
    const total = (HH) => { let s2 = 0; for (let y = 0; y < HH; y += dy) { const r = R0 * (1 - y / HH); s2 += Math.max(1, Math.PI * r * r / area); } return s2; };
    for (let k = 0; k < 30 && Math.abs(total(H) - n) > n * 0.03; k++) H *= Math.pow(n / total(H), 0.6);
    for (let y = 0, layer = 0; y < H && rest.length < n; y += dy, layer++) {
      const rad = R0 * (1 - y / H), cnt = Math.max(1, Math.round(Math.PI * rad * rad / area));
      for (let j = 0; j < cnt && rest.length < n; j++) {
        const a = rng() * Math.PI * 2, rr = Math.sqrt(rng()) * rad;
        rest.push({ x: Math.cos(a) * rr, z: Math.sin(a) * rr, y: 0.04 + y + rng() * 0.03,
          rx: (rng() - 0.5) * (0.25 + 0.5 * rr / R0), rz: (rng() - 0.5) * (0.25 + 0.5 * rr / R0), ry: rng() * 6.28, layer });
      }
    }
    rest.sort((p1, p2) => p1.y - p2.y);
    const g = it.grow || [0, 4], full = it.full == null ? 0.25 : it.full;
    const n0 = Math.floor(n * full);
    rest.forEach((c, k) => { c.t = k < n0 ? -99 : g[0] + (g[1] - g[0]) * ((k - n0) / Math.max(1, n - n0)) + (rng() - 0.5) * 0.25; c.drop = 2.8 + rng() * 2; c.sx = (rng() - 0.5) * 1.6; c.sz = (rng() - 0.5) * 1.6; c.spin = 4 + rng() * 7; });
    const rain = [];                                             // 계속 떨어지는 동전 (더미 위로 튕겨 굴러 사라짐)
    (it.rain || []).forEach(([a, b, rate]) => {
      for (let tt = a; tt < b; tt += 1 / rate) { const aa = rng() * 6.28, rr = Math.sqrt(rng()) * R0 * 0.75;
        rain.push({ t: tt + rng() * 0.3, x: Math.cos(aa) * rr, z: Math.sin(aa) * rr, h: 2.6 + rng() * 2.2, spin: 5 + rng() * 6, ry: rng() * 6.28, out: aa, tilt: (rng() - 0.5) * 1.2 }); }
    });
    const geo = new THREE.CylinderGeometry(0.42, 0.42, 0.075, 40, 1);
    const mesh = new THREE.InstancedMesh(geo, mats(it.theme), rest.length + rain.length);
    const scene = new THREE.Scene(); scene.add(mesh);
    const sc2 = document.createElement('canvas'); sc2.width = sc2.height = 128;                       // 더미 아래 부드러운 그림자 (가운데 진하고 가장자리로 사라짐)
    const g2 = sc2.getContext('2d'), gr = g2.createRadialGradient(64, 64, 8, 64, 64, 64);
    gr.addColorStop(0, 'rgba(58,42,20,0.30)'); gr.addColorStop(0.6, 'rgba(58,42,20,0.12)'); gr.addColorStop(1, 'rgba(58,42,20,0)'); g2.fillStyle = gr; g2.fillRect(0, 0, 128, 128);
    const shadow = new THREE.Mesh(new THREE.CircleGeometry(R0 * 1.18, 48), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(sc2), transparent: true, depthWrite: false }));
    shadow.rotation.x = -Math.PI / 2; shadow.position.y = 0.001; scene.add(shadow);
    const cam = new THREE.PerspectiveCamera(30, (it.w || 900) / (it.h || 700), 0.1, 200);
    const out = { rest, rain, mesh, scene, cam, shadow, R0, m: new THREE.Matrix4(), q: new THREE.Quaternion(), e: new THREE.Euler(), v: new THREE.Vector3(), s: new THREE.Vector3(1, 1, 1) };
    cache.set(key, out);
    return out;
  }

  function place(S, idx, x, y, z, rx, ry, rz, sc) {
    S.e.set(rx, ry, rz); S.q.setFromEuler(S.e); S.v.set(x, y, z); S.s.set(sc, sc, sc);
    S.m.compose(S.v, S.q, S.s); S.mesh.setMatrixAt(idx, S.m);
  }

  D.mint_coins3d = (ctx, it, k, age) => {
    if (typeof THREE === 'undefined') return;
    const w = Math.round(it.w || 900), h = Math.round(it.h || 700);
    if (!R) { glc = document.createElement('canvas'); R = new THREE.WebGLRenderer({ canvas: glc, antialias: true, alpha: true, preserveDrawingBuffer: true }); R.setClearColor(0x000000, 0); }
    if (glc.width !== w || glc.height !== h) R.setSize(w, h, false);
    const S = build(it), t = age;
    let idx = 0;
    S.rest.forEach((c) => {                                       // 쌓이는 동전: 떨어짐(돌면서) → 한 번 튕김 → 제자리
      const u = t - c.t;
      if (u < 0) { place(S, idx++, 0, -50, 0, 0, 0, 0, 0.0001); return; }
      const fall = 0.55, bounce = 0.22;
      if (u < fall) {
        const e = u / fall, y = c.y + c.drop * (1 - e * e);
        place(S, idx++, c.x + c.sx * (1 - e), y, c.z + c.sz * (1 - e), c.rx + c.spin * (1 - e), c.ry, c.rz + c.spin * 0.6 * (1 - e), 1);
      } else if (u < fall + bounce) {
        const e = (u - fall) / bounce, y = c.y + Math.sin(e * Math.PI) * 0.22;
        place(S, idx++, c.x, y, c.z, c.rx * (1 - e) + c.rx, c.ry, c.rz, 1);
      } else place(S, idx++, c.x, c.y, c.z, c.rx, c.ry, c.rz, 1);
    });
    let top = 0.1;                                                 // 지금 더미 높이 (이미 내려앉은 동전 중 가장 높은 것)
    S.rest.forEach((c) => { if (t - c.t > 0.55 && c.y > top) top = c.y; });
    const Hc = S.rest.length ? S.rest[S.rest.length - 1].y + 0.05 : 1;
    S.rain.forEach((c) => {                                       // 계속 떨어지는 동전: 더미 겉면에 떨어져 비탈을 따라 굴러 내려가며 사라짐
      const u = t - c.t;
      if (u < 0 || u > 1.5) { place(S, idx++, 0, -50, 0, 0, 0, 0, 0.0001); return; }
      const rr0 = Math.hypot(c.x, c.z), surf = Math.max(0.06, top * (1 - rr0 / S.R0)) + 0.05;
      if (u < 0.55) { const e = u / 0.55; place(S, idx++, c.x, surf + c.h * (1 - e * e), c.z, c.spin * u + c.tilt, c.ry, c.spin * 0.7 * u, 1); return; }
      const e = (u - 0.55) / 0.95, rr = rr0 + e * (S.R0 * 1.05 - rr0), y = Math.max(0.04, top * (1 - rr / S.R0)) + 0.05;
      place(S, idx++, Math.cos(c.out) * rr, y + Math.abs(Math.sin(e * 10)) * 0.08 * (1 - e), Math.sin(c.out) * rr,
        Math.PI / 2 * (1 - e) + 0.25, c.ry + e * 5, 0, e > 0.85 ? (1 - e) / 0.15 : 1);
    });
    void Hc;
    S.mesh.instanceMatrix.needsUpdate = true;
    const spin = it.spin == null ? 0.05 : it.spin, ang = 0.6 + t * spin, low = it.cam === 'low';
    const dist = S.R0 * (low ? 4.4 : 5.0) * (it.zoom ? 1 / it.zoom : 1), camY = S.R0 * (low ? 0.9 : 1.6) * (it.zoom ? 1 / it.zoom : 1);
    S.cam.aspect = w / h; S.cam.updateProjectionMatrix();
    S.cam.position.set(Math.sin(ang) * dist, camY, Math.cos(ang) * dist); S.cam.lookAt(0, S.R0 * 0.08, 0);
    R.render(S.scene, S.cam);
    if (!mk || mk.width !== w || mk.height !== h) { mk = document.createElement('canvas'); mk.width = w; mk.height = h; }
    const mc = mk.getContext('2d');                                // 상자 가장자리에서 잘린 동전이 칼로 자른 듯 보이지 않게: 위·양옆을 부드럽게 사라지게
    mc.globalCompositeOperation = 'copy'; mc.drawImage(glc, 0, 0); mc.globalCompositeOperation = 'destination-in';
    const gv = mc.createLinearGradient(0, 0, 0, h); gv.addColorStop(0, 'rgba(0,0,0,0)'); gv.addColorStop(0.2, 'rgba(0,0,0,1)'); gv.addColorStop(1, 'rgba(0,0,0,1)');
    mc.fillStyle = gv; mc.fillRect(0, 0, w, h);
    const gh2 = mc.createLinearGradient(0, 0, w, 0); gh2.addColorStop(0, 'rgba(0,0,0,0)'); gh2.addColorStop(0.08, 'rgba(0,0,0,1)'); gh2.addColorStop(0.92, 'rgba(0,0,0,1)'); gh2.addColorStop(1, 'rgba(0,0,0,0)');
    mc.fillStyle = gh2; mc.fillRect(0, 0, w, h); mc.globalCompositeOperation = 'source-over';
    ctx.drawImage(mk, -w / 2, -h / 2, w, h);
    if (M.RECA && ctx.globalAlpha > 0.3) {                         // 겹침 검사: 동전 더미가 차지하는 곳(상자 가운데 아래쪽)을 그림 상자로
      const m = ctx.getTransform(), q = [[-w * 0.47, -h * 0.3], [w * 0.47, h * 0.4]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
      M.RECA.push({ k: 'i', b: [q[0][0], q[0][1], q[1][0], q[1][1]].map(Math.round) });
    }
  };
  X.SELF.mint_coins3d = 0.01;
})();

// ---------------------------------------------------------------- mint_vat3d : 플로트 '통'을 3D 판화로 (2026-11-14 사용자 "통이 너무 허접")
//   유리 통 + 놋쇠 테 + 받침, 안에 동전이 빽빽이 차 있음(옆면 = 쌓인 동전 테, 윗면 = 동전 무늬 + 위에 흩어진 동전 몇 개).
//   bf_tank 와 같은 값: w h (통 안쪽 크기 = 화면에서 통이 차지하는 상자) · level [시작, 끝] · lt [cue|초, cue|초] ·
//   srcs [[x, y, cue|초]…] (동전이 떨어지기 시작하는 곳, 통 가운데 기준 px) · rate · tap [x, y, cue|초] (꼭지) ·
//   crack [x, y, cue|초] + drain · seed. 정사영 카메라라 px 좌표가 그대로 맞음 (윗면 타원 뒤쪽 끝 = 상자 위, 앞쪽 바닥 = 상자 아래).
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, E = M.ease, TAU = Math.PI * 2;
  const tt = (info, v, d) => (v == null ? d : typeof v === 'number' ? v : info && info.at ? info.at(v) : d);
  let R = null, glc = null, mk = null;
  const cache = new Map();
  const PHI = 0.22, CP = Math.cos(PHI), SP = Math.sin(PHI);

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
  // uKind: 0 동전 옆 · 1 동전 앞뒤 · 2 통 안쪽 벽/바닥 (금속판) · 3 앞쪽 유리 · 4 쌓인 동전 옆면 · 5 쌓인 동전 윗면 · 6 놋쇠 테 · 7 받침 (테마 잉크 금속)
  const FRAG = `
    uniform vec3 uInk; uniform vec3 uBase; uniform vec3 uHi; uniform vec3 uLight; uniform float uSp; uniform float uKind; uniform float uLvl; uniform float uA;
    varying vec3 vN; varying vec2 vUv; varying vec3 vLocal; varying vec3 vView;
    float lines(vec2 p, float ang, float sp) { float c = cos(ang), s = sin(ang); float u = (p.x * c + p.y * s) / sp; return abs(fract(u) - 0.5) * 2.0; }
    float h1(float n) { return fract(sin(n * 127.1) * 43758.5453); }
    float h2(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
    void main() {
      vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n;
      float d = max(dot(n, normalize(uLight)), 0.0);
      float shade = 0.34 + 0.66 * d;
      float spec = pow(max(dot(reflect(-normalize(uLight), n), vec3(0.0, 0.0, 1.0)), 0.0), 18.0);
      vec2 p = gl_FragCoord.xy;
      float t1 = clamp((0.95 - shade) * 1.25, 0.0, 0.95), t2 = clamp((0.55 - shade) * 1.6, 0.0, 0.9);
      float ink = max(step(lines(p, 0.78, uSp), t1), step(lines(p, -0.62, uSp * 1.15), t2));
      float alpha = 1.0;
      if (uKind < 0.5) { ink = max(ink, step(abs(fract(vUv.x * 90.0) - 0.5), 0.18)); }
      else if (uKind < 1.5) { float r = length(vUv - 0.5) * 2.0; ink = max(ink, step(abs(r - 0.9), 0.035)); ink = max(ink, step(abs(r - 0.76), 0.02));
        ink = max(ink, step(abs(fract(r * 7.0) - 0.5), 0.07) * step(r, 0.7) * 0.85); }
      else if (uKind < 2.5) {                       // 안쪽 금속판: 가로 이음매 + 리벳 줄
        float yy = vLocal.y; float seam = step(abs(fract(yy * 3.2) - 0.5), 0.035);
        float ang = atan(vLocal.z, vLocal.x); float riv = step(length(vec2(fract(ang * 6.0) - 0.5, (fract(yy * 3.2 + 0.5) - 0.5) * 2.2)), 0.09);
        ink = max(ink * 0.8, max(seam, riv)); }
      else if (uKind < 3.5) {                       // 유리: 거의 투명 · 가장자리(실루엣)와 세로 빛줄기만 잉크
        float rim = pow(1.0 - abs(n.z), 2.2); float ang = atan(vLocal.z, vLocal.x);
        float streak = smoothstep(0.06, 0.0, abs(ang - 1.95)) + 0.6 * smoothstep(0.03, 0.0, abs(ang - 2.12));
        float hatch = step(lines(p, 1.5708, uSp * 1.3), 0.22) * smoothstep(0.55, 0.95, rim);
        alpha = clamp(0.05 + 0.55 * rim * rim + hatch * 0.45, 0.0, 0.85);
        gl_FragColor = vec4(mix(uInk, uHi, clamp(streak, 0.0, 1.0)), max(alpha, streak * 0.55) * uA); return; }
      else if (uKind < 4.5) {                       // 쌓인 동전 옆면: 동전 두께마다 가로줄, 동전마다 끊김
        float yy = vLocal.y * uLvl; float row = floor(yy / 0.05); float ang = atan(vLocal.z, vLocal.x);
        float segW = 0.35 + 0.35 * h1(row); float cu = ang / segW + h1(row + 3.0) * 3.0; float cell = floor(cu);
        float fy = fract(yy / 0.05), sh = (h2(vec2(row, cell)) - 0.5) * 0.25;            // 동전마다 살짝 위아래로 어긋남
        float edge = step(abs(fy - 0.5 - sh), 0.07);
        float gap = step(abs(fract(cu) - 0.5), 0.015) * step(abs(fy - 0.5 - sh), 0.5);
        float face = smoothstep(0.0, 0.5, fract(cu)) * smoothstep(1.0, 0.5, fract(cu));     // 동전 옆면의 둥근 빛
        ink = max(ink * (0.9 - 0.35 * face), max(edge, gap * 0.8)); spec = max(spec, face * step(0.8, h2(vec2(cell, row + 9.0))) * 0.6); }
      else if (uKind < 5.5) {                       // 쌓인 동전 윗면: 동전이 엇갈려 깔린 무늬 (벌집 격자 + 흔들림)
        vec2 q = vLocal.xz / 0.17; q.x += step(1.0, mod(floor(q.y), 2.0)) * 0.5;
        vec2 c = floor(q), f = fract(q) - 0.5 + (vec2(h2(c), h2(c + 7.0)) - 0.5) * 0.18;
        float r = length(f) * 2.0;
        ink = max(ink * 0.7, max(step(abs(r - 0.86), 0.07), step(abs(r - 0.6), 0.035) * 0.8));
        ink = max(ink, step(0.97, r) * 0.9);
        spec = max(spec, step(0.93, h2(c + 1.3)) * smoothstep(0.5, 0.0, r) * 0.9); }
      else if (uKind < 6.5) { ink = ink * 0.85; }
      else { ink = max(ink, step(abs(fract(vLocal.y * 40.0) - 0.5), 0.1) * 0.6); }
      vec3 col = mix(uBase, uHi, smoothstep(0.35, 0.9, spec));
      col = mix(col, uInk, ink * (1.0 - smoothstep(0.45, 0.85, spec)));
      gl_FragColor = vec4(col, alpha * uA);
    }`;

  function v3(c) { const v = parseInt(c.slice(1), 16); return new THREE.Vector3(((v >> 16) & 255) / 255, ((v >> 8) & 255) / 255, (v & 255) / 255); }
  function mat(kind, ink, base, extra) {
    return new THREE.ShaderMaterial(Object.assign({ uniforms: { uInk: { value: v3(ink) }, uBase: { value: v3(base) }, uHi: { value: v3('#fbf1d2') },
      uLight: { value: new THREE.Vector3(-0.5, 0.75, 0.6) }, uSp: { value: 4.0 }, uKind: { value: kind }, uLvl: { value: 1 }, uA: { value: 1 } },
      vertexShader: VERT, fragmentShader: FRAG }, extra || {}));
  }

  function build(it) {
    const th = X.MINT.name || 'green';
    const key = JSON.stringify([th, it.w, it.h, it.srcs, it.tap, it.rate, it.seed]);
    if (cache.has(key)) return cache.get(key);
    const w = it.w || 420, h = it.h || 360, s = w / 2;                               // 1 단위 = 통 반지름 = w/2 px
    const Hv = Math.max(0.5, (h / s - 2 * SP) / CP), cu = Hv * CP / 2;               // 통 높이 · 화면 가운데(위쪽 +)
    const GOLDI = '#5a3508', GOLDB = '#d9b065', INK = X.MINT.ink || '#1f3a32', PAP = X.MINT.pa || '#f1eadb';
    const scene = new THREE.Scene();
    const wallIn = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, Hv, 72, 1, true), mat(2, INK, '#e9dfc8', { side: THREE.BackSide }));
    wallIn.position.y = Hv / 2; scene.add(wallIn);
    const floor = new THREE.Mesh(new THREE.CircleGeometry(1, 72), mat(2, INK, '#e3d8bf')); floor.rotation.x = -Math.PI / 2; floor.position.y = 0.002; scene.add(floor);
    const mg = new THREE.CylinderGeometry(0.985, 0.985, 1, 72, 1, false); mg.translate(0, 0.5, 0);
    const massMat = [mat(4, GOLDI, GOLDB), mat(5, GOLDI, GOLDB), mat(5, GOLDI, GOLDB)];
    const mass = new THREE.Mesh(mg, massMat); scene.add(mass);
    const glass = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.0, Hv, 72, 1, true), mat(3, INK, PAP, { transparent: true, depthWrite: false, side: THREE.FrontSide }));
    glass.position.y = Hv / 2; glass.renderOrder = 10; scene.add(glass);
    [Hv, 0.0, Hv * 0.5].forEach((y, i) => {                                        // 놋쇠 테 (위·아래·가운데 가는 띠)
      const tor = new THREE.Mesh(new THREE.TorusGeometry(1.0, i === 2 ? 0.018 : 0.04, 10, 96), mat(6, GOLDI, '#c99a4a'));
      tor.rotation.x = Math.PI / 2; tor.position.y = y; tor.renderOrder = 11; scene.add(tor);
    });
    const plinth = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.16, 0.13, 72), mat(7, INK, '#ddd2b8')); plinth.position.y = -0.085; scene.add(plinth);
    // 꼭지 (오른쪽 벽 아래): 가로 관 + 아래로 꺾인 주둥이
    let tapW = null;
    if (it.tap) {
      const tx = it.tap[0] / s, ty = (cu - it.tap[1] / s) / CP;                    // 앞쪽 평면(z=0) 기준 물줄기 시작점
      const pipe = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, tx - 0.92, 24), mat(6, GOLDI, '#c99a4a'));
      pipe.rotation.z = Math.PI / 2; pipe.position.set((tx + 0.92) / 2, ty + 0.14, 0); scene.add(pipe);
      const noz = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.045, 0.16, 24), mat(6, GOLDI, '#c99a4a')); noz.position.set(tx, ty + 0.07, 0); scene.add(noz);
      const valve = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.016, 8, 24), mat(6, GOLDI, '#c99a4a')); valve.position.set((tx + 1) / 2, ty + 0.27, 0); valve.rotation.x = 0.3; scene.add(valve);
      tapW = { x: tx, y: ty };
    }
    // 떨어지는 동전 (줄기마다 rate 개, 꼭지 7개) + 윗면에 흩어진 동전 26개
    const rng = M.rng(it.seed || 19), drops = [];
    (it.srcs || []).forEach(([sx, sy], si) => { const n = Math.min(9, Math.round((it.rate || 22) * 0.35));     // 3D 동전은 크므로 2D 알갱이의 1/3
      for (let i = 0; i < n; i++) drops.push({ si, x0: sx / s, y0: (cu - sy / s) / CP, tx: Math.max(-0.7, Math.min(0.7, sx * 0.15 / s)) + (rng() - 0.5) * 0.45, tz: (rng() - 0.5) * 0.6,
        off: (i + rng() * 0.6) / n, sp: 0.62, jx: (rng() - 0.5) * 0.3, spin: 4 + rng() * 6, ry: rng() * 6.28, rx0: rng() * 6.28 }); });
    if (tapW) for (let i = 0; i < 7; i++) drops.push({ tap: true, off: rng(), jx: (rng() - 0.5) * 0.03, spin: 4 + rng() * 5, ry: rng() * 6.28 });
    const deco = [];
    for (let i = 0; i < 26; i++) { const a = rng() * TAU, r = Math.sqrt(rng()) * 0.82; deco.push({ x: Math.cos(a) * r, z: Math.sin(a) * r, rx: (rng() - 0.5) * 0.5, rz: (rng() - 0.5) * 0.5, ry: rng() * 6.28 }); }
    const cg = new THREE.CylinderGeometry(0.085, 0.085, 0.022, 32, 1);
    const coins = new THREE.InstancedMesh(cg, [mat(0, GOLDI, GOLDB), mat(1, GOLDI, GOLDB), mat(1, GOLDI, GOLDB)], drops.length + deco.length);
    coins.renderOrder = 5; scene.add(coins);
    const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 80);
    cam.position.set(0, SP * 30, CP * 30); cam.lookAt(0, 0, 0);
    const out = { s, Hv, cu, mass, massMat, glass, coins, drops, deco, scene, cam, tapW, m: new THREE.Matrix4(), q: new THREE.Quaternion(), e: new THREE.Euler(), v: new THREE.Vector3(), sc: new THREE.Vector3(1, 1, 1) };
    cache.set(key, out);
    return out;
  }
  function put(S, i, x, y, z, rx, ry, rz, k) { S.e.set(rx, ry, rz); S.q.setFromEuler(S.e); S.v.set(x, y, z); S.sc.set(k, k, k); S.m.compose(S.v, S.q, S.sc); S.coins.setMatrixAt(i, S.m); }

  D.mint_vat3d = (ctx, it, k, age, info) => {
    if (typeof THREE === 'undefined') return;
    const t = info ? info.t : age, w = it.w || 420, h = it.h || 360, a = Math.min(1, age / (it.fin || 0.6));
    const S = build(it), s = S.s;
    // 수위
    const lv = it.level || [0.6, 0.6], lt = it.lt || [0, 3];
    const t0 = tt(info, lt[0], 0), t1 = tt(info, lt[1], t0 + 3);
    let L = M.lerp(lv[0], lv[1], E.inOutSine(seg(age, t0, t1)));
    const ck = it.crack ? tt(info, it.crack[2], 99) : 99;
    if (age > ck && it.drain) L -= it.drain * E.inOutSine(seg(age, ck, ck + 3));
    const ly = Math.max(0.02, L * S.Hv * 0.97);
    S.mass.scale.y = ly; S.massMat.forEach((m) => { m.uniforms.uLvl.value = ly; });
    // 동전
    let i = 0;
    S.drops.forEach((c) => {
      if (c.tap) {
        const s0 = tt(info, it.tap[2], 0), u = (t * 0.7 + c.off) % 1;
        if (age < s0 || age - s0 < u * 1.2) { put(S, i++, 0, -50, 0, 0, 0, 0, 0.0001); return; }
        put(S, i++, S.tapW.x + c.jx, S.tapW.y - u * u * (160 / s) / CP, 0.05, c.spin * u, c.ry, 0.4, u > 0.85 ? (1 - u) / 0.15 : 1); return;
      }
      const st = it.srcs[c.si][2], s0 = tt(info, st, 0), u = (t * c.sp + c.off) % 1;
      if (age < s0 || age - s0 < u * 1.2) { put(S, i++, 0, -50, 0, 0, 0, 0, 0.0001); return; }
      const x = M.lerp(c.x0, c.tx, u) + c.jx * (1 - u), y = M.lerp(c.y0, ly + 0.03, u * u), z = M.lerp(0, c.tz, u);
      put(S, i++, x, y, z, c.rx0 + c.spin * u, c.ry, c.spin * 0.6 * u, u > 0.93 ? Math.max(0.0001, (1 - u) / 0.07) : 1);
    });
    S.deco.forEach((c) => put(S, i++, c.x, ly + 0.014, c.z, c.rx, c.ry, c.rz, ly > 0.05 ? 1 : 0.0001));
    S.coins.instanceMatrix.needsUpdate = true;
    // 캔버스 범위 (통 가운데 기준 px): 위 = 줄기 시작/통 윗면, 아래 = 받침/꼭지 줄기
    const srcTop = Math.min(-h / 2, ...(it.srcs || []).map((q) => q[1])) - 40;
    const yTop = Math.round(srcTop), yBot = Math.round(h / 2 + 0.25 * s + (it.tap ? 190 : 30));
    const mx = Math.round(Math.max(0.2 * s + 20, it.tap ? it.tap[0] - w / 2 + 70 : 0, ...(it.srcs || []).map((q) => Math.abs(q[0]) - w / 2 + 60))), cw = Math.round(w + 2 * mx), chh = yBot - yTop;
    if (!R) { glc = document.createElement('canvas'); R = new THREE.WebGLRenderer({ canvas: glc, antialias: true, alpha: true, preserveDrawingBuffer: true }); R.setClearColor(0x000000, 0); }
    if (glc.width !== cw || glc.height !== chh) R.setSize(cw, chh, false);
    const cam = S.cam; cam.left = -cw / 2 / s; cam.right = cw / 2 / s; cam.top = S.cu - yTop / s; cam.bottom = S.cu - yBot / s; cam.updateProjectionMatrix();
    R.render(S.scene, cam);
    ctx.save(); ctx.globalAlpha *= a; const A0 = ctx.globalAlpha;
    // 바닥 그림자
    const gy = h / 2 + 0.17 * s, gs = ctx.createRadialGradient(0, gy, 10, 0, gy, s * 1.25);
    gs.addColorStop(0, X.IK(0.22)); gs.addColorStop(1, X.IK(0)); ctx.fillStyle = gs;
    ctx.save(); ctx.translate(0, gy); ctx.scale(1, 0.16); ctx.beginPath(); ctx.arc(0, 0, s * 1.25, 0, TAU); ctx.fill(); ctx.restore();
    ctx.drawImage(glc, -cw / 2, yTop, cw, chh);
    // 윗면 반짝임 + 떨어진 곳 잔물결 (2D)
    const sy = (S.cu - ly * CP) * s, ry = 0.985 * s * SP;
    const rr = M.rng((it.seed || 19) + 5);
    for (let q = 0; q < 9; q++) {
      const ax = (rr() - 0.5) * 1.5 * s, az = (rr() - 0.5) * 1.5, ph = rr() * TAU, gl = Math.sin(t * 1.3 + ph * 3.1);
      if (gl < 0.84 || ax * ax / (s * s) + az * az > 0.7) continue;
      const qq = (gl - 0.84) / 0.16, L2 = 5 + 13 * qq, cx = ax, cy = sy + az * ry;
      ctx.globalAlpha = a * qq; ctx.strokeStyle = 'rgba(255,248,226,0.95)'; ctx.lineWidth = 1.8;
      ctx.beginPath(); ctx.moveTo(cx - L2, cy); ctx.lineTo(cx + L2, cy); ctx.moveTo(cx, cy - L2); ctx.lineTo(cx, cy + L2); ctx.stroke();
      ctx.fillStyle = '#fffaf0'; ctx.beginPath(); ctx.arc(cx, cy, 2 + qq * 1.5, 0, TAU); ctx.fill();
    }
    (it.srcs || []).forEach(([sx, , st]) => {
      const s0 = tt(info, st, 0); if (age < s0 + 0.6) return;
      const tx0 = Math.max(-0.7 * s, Math.min(0.7 * s, sx * 0.15));
      for (let q = 0; q < 2; q++) { const u = ((age - s0) * 1.4 + q / 2) % 1, rw = 14 + u * 80;
        ctx.globalAlpha = a * 0.5 * (1 - u); ctx.strokeStyle = 'rgba(110,64,10,0.9)'; ctx.lineWidth = 1.6;
        ctx.beginPath(); ctx.ellipse(tx0, sy, rw, rw * SP * 1.2, 0, 0, TAU); ctx.stroke(); }
    });
    // 금 + 새는 동전
    if (it.crack && age > ck) {
      const [cx, cy] = it.crack, p = E.outCubic(seg(age, ck, ck + 0.6));
      ctx.globalAlpha = a; ctx.strokeStyle = X.MINT.verm || '#b0362a'; ctx.lineWidth = 3.4; ctx.lineCap = 'round'; ctx.beginPath();
      const pts = [[0, 0], [12, 16], [-7, 33], [9, 50], [-3, 68], [6, 80]];
      pts.forEach((q, j) => { if (j / (pts.length - 1) > p) return; j ? ctx.lineTo(cx + q[0], cy - 38 + q[1]) : ctx.moveTo(cx + q[0], cy - 38 + q[1]); }); ctx.stroke();
      const r2 = M.rng(91);
      for (let j = 0; j < 9; j++) { const u = ((t * 0.9 + r2()) % 1), x = cx - 10 - u * 70 * (0.5 + r2()), y = cy + u * u * 230;
        ctx.globalAlpha = a * p * (1 - u); ctx.fillStyle = '#c99a4a'; ctx.strokeStyle = '#5a3508'; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.ellipse(x, y, 7, 2.6 + 2 * Math.abs(Math.sin(t * 8 + j)), 0, 0, TAU); ctx.fill(); ctx.stroke(); }
    }
    if (M.RECA && A0 > 0.3) {                                       // 겹침 검사: 통 몸통 + 받침 (위에서 반짝임이 globalAlpha 를 바꾸므로 처음 값으로)
      const m = ctx.getTransform(), b = [[-w / 2 - 0.12 * s, -h / 2], [w / 2 + 0.12 * s, h / 2 + 0.2 * s]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
      M.RECA.push({ k: 'i', t: 'vat', b: [b[0][0], b[0][1], b[1][0], b[1][1]].map(Math.round) });
      (it.srcs || []).forEach(([sx, sy0, st]) => {                  // 떨어지는 동전 줄기도 그림 — 글자를 지나가면 겹침 (길을 따라 작은 상자 8개)
        if (age < tt(info, st, 0)) return;
        const tx = Math.max(-0.7 * s, Math.min(0.7 * s, sx * 0.15)), sy = (S.cu - ly * CP) * s, rr = 0.2 * s;
        for (let j = 0; j < 8; j++) { const u = (j + 0.5) / 8, x = M.lerp(sx, tx, u), y = M.lerp(sy0, sy, u * u);
          const q = [[x - rr, y - rr], [x + rr, y + rr]].map(([u2, v]) => [m.a * u2 + m.c * v + m.e, m.b * u2 + m.d * v + m.f]);
          M.RECA.push({ k: 'i', t: 'coins', b: [q[0][0], q[0][1], q[1][0], q[1][1]].map(Math.round) }); }
      });
    }
    ctx.restore();
  };
  X.SELF.mint_vat3d = 0.01;
})();

// ---------------------------------------------------------------- mint_stacks3d : 3D 동전 탑 막대그래프 (숫자 장면, 2026-11-14 '다채롭게')
//   it: w h (상자: 바닥 = 상자 아래, 가장 높은 탑 꼭대기 = 상자 위) · bars [[값, 아래 이름, 위 숫자 글, 시작 cue|초, 종류]] (종류 'gold'|'red'|'ink')
//       max (값 눈금, 없으면 가장 큰 값) · r 동전 반지름 px (기본 칸 너비의 0.34, 최대 70) · grow 탑 하나가 쌓이는 초 (1.4) · stagger 다음 탑까지 (0.35)
//       ls 이름 글자 크기(40) · vs 숫자 글자 크기(48) · seed. 동전은 한 닢씩 위에서 떨어져 쌓이고, 다 쌓이면 위에 숫자가 찍힘.
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, E = M.ease, TAU = Math.PI * 2;
  const tt = (info, v, d) => (v == null ? d : typeof v === 'number' ? v : info && info.at ? info.at(v) : d);
  const PHI = 0.32, CP = Math.cos(PHI), SP = Math.sin(PHI), SC = 100;
  let R = null, glc = null;
  const cache = new Map();
  const VERT = `varying vec3 vN; varying vec2 vUv;
    void main() { vUv = uv; mat4 mw = modelMatrix * instanceMatrix; vN = normalize(mat3(viewMatrix) * mat3(mw) * normal); gl_Position = projectionMatrix * viewMatrix * mw * vec4(position, 1.0); }`;
  const FRAG = `uniform vec3 uInk; uniform vec3 uBase; uniform vec3 uHi; uniform float uFace;
    varying vec3 vN; varying vec2 vUv;
    float lines(vec2 p, float ang, float sp) { float c = cos(ang), s = sin(ang); float u = (p.x * c + p.y * s) / sp; return abs(fract(u) - 0.5) * 2.0; }
    void main() { vec3 n = normalize(vN); vec3 L = normalize(vec3(-0.45, 0.8, 0.55)); float d = max(dot(n, L), 0.0); float shade = 0.34 + 0.66 * d;
      float spec = pow(max(dot(reflect(-L, n), vec3(0.0, 0.0, 1.0)), 0.0), 18.0); vec2 p = gl_FragCoord.xy;
      float ink = max(step(lines(p, 0.78, 4.0), clamp((0.95 - shade) * 1.25, 0.0, 0.95)), step(lines(p, -0.62, 4.6), clamp((0.55 - shade) * 1.6, 0.0, 0.9)));
      if (uFace > 0.5) { float r = length(vUv - 0.5) * 2.0; ink = max(ink, step(abs(r - 0.9), 0.04)); ink = max(ink, step(abs(r - 0.74), 0.025));
        ink = max(ink, step(abs(fract(r * 6.0) - 0.5), 0.07) * step(r, 0.68) * 0.8); }
      else { ink = max(ink, step(abs(fract(vUv.x * 80.0) - 0.5), 0.2)); }
      vec3 col = mix(uBase, uHi, smoothstep(0.35, 0.9, spec)); col = mix(col, uInk, ink * (1.0 - smoothstep(0.45, 0.85, spec)));
      gl_FragColor = vec4(col, 1.0); }`;
  const KIND = { gold: ['#5a3508', '#d9b065'], red: ['#5e140e', '#d27a62'], ink: ['#1c2a26', '#b9b6a6'], silver: ['#0f1b2e', '#c4ceda'] };
  function v3(c) { const v = parseInt(c.slice(1), 16); return new THREE.Vector3(((v >> 16) & 255) / 255, ((v >> 8) & 255) / 255, (v & 255) / 255); }
  function mats(kind) {
    const [ink, base] = KIND[kind] || KIND.gold;
    const u = (f) => new THREE.ShaderMaterial({ uniforms: { uInk: { value: v3(ink) }, uBase: { value: v3(base) }, uHi: { value: v3('#fbf1d2') }, uFace: { value: f } }, vertexShader: VERT, fragmentShader: FRAG });
    const side = u(0), face = u(1); return [side, face, face];
  }
  function build(it) {
    const key = JSON.stringify([it.w, it.h, it.bars, it.max, it.r, it.seed]);
    if (cache.has(key)) return cache.get(key);
    const w = it.w || 1200, h = it.h || 600, bars = it.bars || [], n = Math.max(1, bars.length);
    const colW = w / n, r = Math.min(70, it.r || colW * 0.34), th = Math.max(5, r * 0.2);
    const mx = it.max || Math.max(...bars.map((b) => b[0]), 1e-9);
    const nMax = Math.max(1, Math.floor((h - 2 * r * SP) / (th * CP)));
    const rng = M.rng(it.seed || 23), scene = new THREE.Scene(), meshes = {}, cg = new THREE.CylinderGeometry(r / SC, r / SC, th / SC, 40, 1);
    const stacks = bars.map((b, i) => {
      const cnt = b[0] <= 0 ? 0 : Math.max(1, Math.round((b[0] / mx) * nMax)), kind = b[4] || 'gold';
      const coins = []; for (let k = 0; k < cnt; k++) coins.push({ dx: (rng() - 0.5) * 0.09 * r, dz: (rng() - 0.5) * 0.09 * r, ry: rng() * TAU, tx: (rng() - 0.5) * 0.05, tz: (rng() - 0.5) * 0.05 });
      return { x: -w / 2 + (i + 0.5) * colW, cnt, kind, coins };
    });
    const per = {}; stacks.forEach((s2) => { per[s2.kind] = (per[s2.kind] || 0) + s2.cnt; });
    Object.entries(per).forEach(([kind, c]) => { const m = new THREE.InstancedMesh(cg, mats(kind), Math.max(1, c)); scene.add(m); meshes[kind] = m; });
    const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 200); cam.position.set(0, SP * 60, CP * 60); cam.lookAt(0, 0, 0);
    const out = { w, h, r, th, stacks, meshes, scene, cam, m4: new THREE.Matrix4(), q: new THREE.Quaternion(), e: new THREE.Euler(), v: new THREE.Vector3(), sc: new THREE.Vector3(1, 1, 1) };
    cache.set(key, out); return out;
  }
  D.mint_stacks3d = (ctx, it, k, age, info) => {
    if (typeof THREE === 'undefined') return;
    const S = build(it), { w, h, r, th } = S, a = Math.min(1, age / (it.fin || 0.4));
    const grow = it.grow || 1.4, stag = it.stagger == null ? 0.35 : it.stagger;
    const Y0 = h / 2 - r * SP, idx = {}, tops = [];
    Object.keys(S.meshes).forEach((kk) => { idx[kk] = 0; });
    S.stacks.forEach((st, i) => {
      const b = it.bars[i], T0 = b[3] == null ? 0.2 + i * stag : tt(info, b[3], 0.2 + i * stag), mesh = S.meshes[st.kind];
      let shown = 0;
      st.coins.forEach((c, kk) => {
        const tl = T0 + (grow * kk) / Math.max(1, st.cnt), u = age - tl;
        S.e.set(c.tx, c.ry, c.tz); S.q.setFromEuler(S.e);
        let y = (kk + 0.5) * th, sc = 1;
        if (u < 0) sc = 0.0001;
        else if (u < 0.22) { const e = u / 0.22; y += (1 - e * e) * 90; }
        if (u >= 0) shown = kk + 1;
        S.v.set((st.x + c.dx) / SC, y / SC, c.dz / SC); S.sc.set(sc, sc, sc); S.m4.compose(S.v, S.q, S.sc); mesh.setMatrixAt(idx[st.kind]++, S.m4);
      });
      tops.push({ x: st.x, y: Y0 - shown * th * CP - r * SP, done: st.cnt === 0 ? age >= T0 : age >= T0 + grow + 0.15, T1: T0 + grow + 0.15, T0 });
    });
    Object.values(S.meshes).forEach((m) => { m.instanceMatrix.needsUpdate = true; });
    const pad = 30, cw = Math.round(w + 2 * r + 2 * pad), yTop = Math.round(-h / 2 - 140), yBot = Math.round(h / 2 + r * SP + 30), chh = yBot - yTop;
    if (!R) { glc = document.createElement('canvas'); R = new THREE.WebGLRenderer({ canvas: glc, antialias: true, alpha: true, preserveDrawingBuffer: true }); R.setClearColor(0x000000, 0); }
    if (glc.width !== cw || glc.height !== chh) R.setSize(cw, chh, false);
    const cam = S.cam; cam.left = -cw / 2 / SC; cam.right = cw / 2 / SC; cam.top = (Y0 - yTop) / SC; cam.bottom = (Y0 - yBot) / SC; cam.updateProjectionMatrix();
    R.render(S.scene, cam);
    ctx.save(); ctx.globalAlpha *= a; const A0 = ctx.globalAlpha;
    S.stacks.forEach((st, i) => { if (age < tops[i].T0) return; const gy = h / 2, g = ctx.createRadialGradient(st.x, gy, 4, st.x, gy, r * 1.6);       // 탑마다 바닥 그림자 (쌓이기 시작한 탑만)
      g.addColorStop(0, X.IK(0.2)); g.addColorStop(1, X.IK(0)); ctx.fillStyle = g; ctx.save(); ctx.translate(st.x, gy); ctx.scale(1, 0.3); ctx.beginPath(); ctx.arc(0, 0, r * 1.6, 0, TAU); ctx.restore(); ctx.fill(); });
    ctx.save(); ctx.strokeStyle = X.IK(0.55); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-w / 2, h / 2 + r * SP + 6); ctx.lineTo(w / 2, h / 2 + r * SP + 6); ctx.stroke(); ctx.restore();   // 바닥 선
    ctx.drawImage(glc, -cw / 2, yTop, cw, chh);
    const ls = it.ls || 40, vs = it.vs || 48;
    tops.forEach((tp, i) => {
      const b = it.bars[i], col = (b[4] === 'red') ? X.MINT.verm : X.MINT.ink;
      if (b[1]) { ctx.save(); ctx.globalAlpha = A0 * Math.min(1, seg(age, tp.T0 - 0.1, tp.T0 + 0.3)); X.text(ctx, b[1], tp.x, h / 2 + r * SP + 26 + ls * 0.9, { font: 'sans', size: ls, color: X.MINT.ink2 || col, weight: 700, maxW: w / it.bars.length - 8 }); ctx.restore(); }
      if (b[2] && tp.done) { const p = E.outBack ? E.outBack(seg(age, tp.T1, tp.T1 + 0.35)) : seg(age, tp.T1, tp.T1 + 0.35);
        ctx.save(); ctx.globalAlpha = A0 * Math.min(1, seg(age, tp.T1, tp.T1 + 0.2)); ctx.translate(tp.x, tp.y - 18); ctx.scale(0.6 + 0.4 * p, 0.6 + 0.4 * p);
        X.text(ctx, b[2], 0, 0, { font: 'serif', size: vs, color: b[4] === 'red' ? X.MINT.verm : X.MINT.ochre, weight: 800, maxW: Math.max(160, w / it.bars.length + 40) }); ctx.restore(); }
    });
    if (M.RECA && A0 > 0.3) {                                        // 겹침 검사: 탑마다 그림 상자 (지금 높이)
      const m = ctx.getTransform();
      tops.forEach((tp) => { const q = [[tp.x - r, tp.y + r * SP * 0.2], [tp.x + r, h / 2 + r * SP]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
        if (q[1][1] - q[0][1] > 4) M.RECA.push({ k: 'i', t: 'stack', b: [q[0][0], q[0][1], q[1][0], q[1][1]].map(Math.round) }); });
    }
    ctx.restore();
  };
  X.SELF.mint_stacks3d = 0.01;
})();
