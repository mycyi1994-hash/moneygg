// 3D 미제사건 1편: D.B. 쿠퍼 — '3D 지도 비행' (지형·강·도시 불빛 위 비행 경로) + 비 내리는 밤 727 뒷계단 근접 장면.
// 지도: 1단위 ≈ 1km (위도 1도 = 110, 경도 1도 = 76). 가운데 = 북위 46.45°, 서경 122.6°. 북쪽 = -z, 동쪽 = +x.
M.M3D.ep('cooper', (A) => {
  const T = A.THREE;
  const LL = (lat, lon) => [(lon + 122.6) * 76, 0, -(lat - 46.45) * 110];
  const SEA = LL(47.45, -122.31), PDX = LL(45.59, -122.60), JUMP = LL(45.95, -122.56), TENA = LL(45.72, -122.77), TAC = LL(47.25, -122.44);
  const VAN = LL(45.63, -122.67);
  const N = A.noise2(5), N2 = A.noise2(9);

  // ---------------------------------------------------------------- 지도 장면
  const map = new T.Scene();
  map.background = new T.Color(0x05070d);
  map.fog = new T.FogExp2(0x070c16, 0.0024);
  map.add(new T.HemisphereLight(0x5f7fb0, 0x0b0f14, 0.55));
  const moon = new T.DirectionalLight(0xa9c2ff, 0.9); moon.position.set(-120, 160, -60); map.add(moon);
  const RIV = [[45.66, -121.9], [45.57, -122.2], [45.57, -122.45], [45.61, -122.65], [45.66, -122.76], [45.80, -122.78], [45.95, -122.84],
    [46.10, -122.90], [46.18, -123.10], [46.20, -123.4], [46.24, -123.9]].map(([a, b]) => LL(a, b));
  const LEWIS = [[45.95, -122.2], [45.94, -122.45], [45.88, -122.62], [45.86, -122.76]].map(([a, b]) => LL(a, b));
  const SOUND = [[47.9, -122.45], [47.6, -122.42], [47.35, -122.40], [47.25, -122.47], [47.1, -122.75]].map(([a, b]) => LL(a, b));
  const segD = (x, z, pts) => {
    let best = 1e9;
    for (let i = 0; i < pts.length - 1; i++) {
      const [ax, , az] = pts[i], [bx, , bz] = pts[i + 1], dx = bx - ax, dz = bz - az;
      const u = A.sm ? Math.max(0, Math.min(1, ((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz))) : 0;
      best = Math.min(best, Math.hypot(x - ax - u * dx, z - az - u * dz));
    }
    return best;
  };
  const PEAKS = [[46.85, -121.76, 44, 16], [46.19, -122.19, 26, 9], [45.37, -121.70, 32, 11], [46.20, -121.49, 30, 11]].map(([a, b, h, r]) => [...LL(a, b), h * 0.5, r]);
  const hgt = (x, z) => {
    const east = M.clamp((x - 30) / 60), west = M.clamp((-x - 55) / 50);
    let h = 1.2 + N(x * 0.03 + 50, z * 0.03 + 50, 5) * (3 + east * 16 + west * 9) + N2(x * 0.11, z * 0.11, 3) * 2.2;
    PEAKS.forEach(([px, , pz, ph, pr]) => { const d = Math.hypot(x - px, z - pz); h += ph * Math.exp(-(d * d) / (pr * pr)); });
    const r = Math.min(segD(x, z, RIV) / 1.6, segD(x, z, LEWIS) / 0.8, segD(x, z, SOUND) / 3.2);
    if (r < 2.5) h = M.lerp(-1.2, h, A.sm(M.clamp((r - 0.6) / 1.9)));
    return h;
  };
  const ground = A.terrain(440, 300, hgt, (h, x, z) => {
    if (h < 0.2) return [0.05, 0.07, 0.09];
    const snow = M.clamp((h - 12) / 8), g = 0.6 + N2(x * 0.3, z * 0.3, 2) * 0.5;
    return [M.lerp(0.06 * g, 0.42, snow), M.lerp(0.12 * g, 0.47, snow), M.lerp(0.08 * g, 0.56, snow)];
  });
  map.add(ground);
  const water = new T.Mesh(new T.PlaneGeometry(440, 440), new T.MeshStandardMaterial({ color: 0x0d2238, roughness: 0.25, metalness: 0.6 }));
  water.rotation.x = -Math.PI / 2; water.position.y = 0.05; map.add(water);
  // 강 빛줄기 (달빛 반사처럼 옅게)
  const rivLine = A.tube(RIV.map(([x, , z]) => [x, 0.25, z]), 0.35, 0x3b6c99); rivLine.material.opacity = 0.55; map.add(rivLine);
  // 도시 불빛
  const cityPts = [];
  const city = (c, n, r, seed) => { const rr = M.rng(seed); for (let i = 0; i < n; i++) { const a = rr() * 6.283, d = Math.pow(rr(), 1.7) * r; cityPts.push(c[0] + Math.cos(a) * d, 1.4, c[2] + Math.sin(a) * d); } };
  city(SEA, 900, 9, 1); city(LL(47.61, -122.33), 900, 8, 2); city(PDX, 700, 6, 3); city(LL(45.52, -122.68), 1100, 9, 4); city(VAN, 500, 5, 5); city(TAC, 500, 6, 6);
  const cg = new T.BufferGeometry(); cg.setAttribute('position', new T.Float32BufferAttribute(cityPts, 3));
  map.add(new T.Points(cg, new T.PointsMaterial({ color: 0xffc46b, size: 2.2, sizeAttenuation: false, transparent: true, opacity: 0.9, blending: T.AdditiveBlending, depthWrite: false })));
  [SEA, PDX, LL(45.52, -122.68), LL(47.61, -122.33)].forEach((c) => { const g = A.glow('255,190,110', 30); g.position.set(c[0], 3, c[2]); map.add(g); });
  // 비행 경로: 포틀랜드 → 시애틀 (오후), 시애틀 → 남쪽 (밤, 뛰어내린 곳 지나 레노 쪽으로)
  const route1 = A.tube([[PDX[0], 4, PDX[2]], [PDX[0] + 6, 10, PDX[2] - 60], [SEA[0] - 4, 10, SEA[2] + 60], [SEA[0], 4, SEA[2]]], 0.7, 0xffd23f); map.add(route1);
  const route2 = A.tube([[SEA[0], 4, SEA[2]], [SEA[0] - 6, 9, SEA[2] + 70], [JUMP[0] + 4, 9, JUMP[2] - 50], [JUMP[0], 8, JUMP[2]], [JUMP[0] - 6, 8, JUMP[2] + 80]], 0.7, 0xff4848); map.add(route2);
  const link = A.tube([[JUMP[0], 3, JUMP[2]], [M.lerp(JUMP[0], TENA[0], 0.5), 9, M.lerp(JUMP[2], TENA[2], 0.5)], [TENA[0], 2, TENA[2]]], 0.45, 0xffffff); map.add(link);
  // 뛰어내린 곳(추정) 빨간 고리 · 수색 격자
  const ring = new T.Mesh(new T.RingGeometry(7, 8.2, 64), new T.MeshBasicMaterial({ color: 0xff3b3b, transparent: true, side: T.DoubleSide, toneMapped: false }));
  ring.rotation.x = -Math.PI / 2; ring.position.set(JUMP[0], hgt(JUMP[0], JUMP[2]) + 1.2, JUMP[2]); map.add(ring);
  const cells = [];
  for (let gx = -4; gx < 4; gx++) for (let gz = -4; gz < 4; gz++) {
    const cx = JUMP[0] + gx * 4 + 2, cz = JUMP[2] + gz * 4 + 2;
    const m = new T.Mesh(new T.PlaneGeometry(3.6, 3.6), new T.MeshBasicMaterial({ color: 0x6fd1ff, transparent: true, opacity: 0, side: T.DoubleSide, depthWrite: false, toneMapped: false }));
    m.rotation.x = -Math.PI / 2; m.position.set(cx, hgt(cx, cz) + 1.5, cz); map.add(m);
    cells.push({ m, d: Math.hypot(gx + 0.5, gz + 0.5) + M.rng(gx * 9 + gz + 50)() * 1.5 });
  }
  const pinTena = A.glow('255,220,120', 16); pinTena.position.set(TENA[0], 3, TENA[2]); map.add(pinTena);
  const pinJump = A.glow('255,70,70', 16); pinJump.position.set(JUMP[0], 6, JUMP[2]); map.add(pinJump);
  // 구름 띠 (지도 위)
  const cloudTex = A.canvasTex(256, 256, (g) => {
    const r = M.rng(4);
    for (let i = 0; i < 26; i++) {
      const x = 60 + r() * 136, y = 80 + r() * 96, s = 30 + r() * 60, gr = g.createRadialGradient(x, y, 0, x, y, s);
      gr.addColorStop(0, 'rgba(120,135,160,0.32)'); gr.addColorStop(1, 'rgba(120,135,160,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
    }
  });
  const clouds = [];
  for (let i = 0; i < 46; i++) {
    const r = M.rng(300 + i), s = new T.Sprite(new T.SpriteMaterial({ map: cloudTex, transparent: true, depthWrite: false, opacity: 0.22, fog: true }));
    s.position.set(-180 + r() * 360, 30 + r() * 14, -200 + r() * 400); s.scale.setScalar(50 + r() * 60); map.add(s); clouds.push([s, s.position.x]);
  }
  const mapCam = A.camera(45, 0.5, 2000);

  // ---------------------------------------------------------------- 727 (노스웨스트 오리엔트풍: 흰·은색 몸통, 빨간 꼬리)
  function jet() {
    const g = new T.Group();
    const body = new T.MeshStandardMaterial({ color: 0xd9dde2, metalness: 0.55, roughness: 0.35 });
    const belly = new T.MeshStandardMaterial({ color: 0x8b9099, metalness: 0.7, roughness: 0.3 });
    const red = new T.MeshStandardMaterial({ color: 0xb3141c, metalness: 0.3, roughness: 0.45 });
    const add = (geo, mat, x, y, z, rx = 0, ry = 0, rz = 0) => { const m = new T.Mesh(geo, mat); m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.castShadow = true; g.add(m); return m; };
    add(new T.CylinderGeometry(2, 2, 30, 32), body, 0, 0, 0, 0, 0, Math.PI / 2);
    add(new T.CylinderGeometry(1.98, 1.98, 30, 32, 1, true, Math.PI * 0.62, Math.PI * 0.76), belly, 0, -0.02, 0, 0, 0, Math.PI / 2);
    const nose = add(new T.SphereGeometry(2, 32, 16), body, 15, 0, 0); nose.scale.set(3.2, 1, 1);
    add(new T.CylinderGeometry(2, 0.7, 12, 32), body, -21, 0.45, 0, 0, 0, -Math.PI / 2 - 0.08);
    // 창문 불빛
    const wm = new T.MeshBasicMaterial({ color: 0xffd99a, toneMapped: false });
    for (let i = 0; i < 26; i++) [-1, 1].forEach((s) => add(new T.BoxGeometry(0.45, 0.42, 0.1), wm, 12 - i * 1.05, 0.55, s * 1.97));
    add(new T.BoxGeometry(1.4, 0.7, 3.6), new T.MeshBasicMaterial({ color: 0x1a2533 }), 19.4, 0.95, 0, 0, 0, -0.35);
    // 날개 (뒤로 젖힘)
    [-1, 1].forEach((s) => {
      const w = add(new T.BoxGeometry(6.5, 0.35, 15), body, -1.5, -0.9, s * 8.6, 0, s * 0.5, 0);
      w.scale.set(1, 1, 1);
      const tip = new T.Mesh(new T.SphereGeometry(0.28, 8, 8), new T.MeshBasicMaterial({ color: s < 0 ? 0xff2020 : 0x20ff60, toneMapped: false }));
      tip.position.set(-5.7, -0.9, s * 15.6); g.add(tip);
    });
    // 꼬리 (T자) · 엔진 3개
    add(new T.BoxGeometry(6, 8.5, 0.5), red, -23.5, 4.8, 0, 0, 0, 0.42);
    add(new T.BoxGeometry(3.2, 0.3, 11), red, -26.2, 8.8, 0, 0, 0.35, 0);
    [-1, 1].forEach((s) => {
      add(new T.CylinderGeometry(1.05, 0.95, 6, 20), belly, -20.5, 1.1, s * 2.9, 0, 0, Math.PI / 2);
      add(new T.CircleGeometry(0.9, 20), new T.MeshBasicMaterial({ color: 0x0c0d10 }), -17.45, 1.1, s * 2.9, 0, Math.PI / 2, 0);
    });
    add(new T.CylinderGeometry(0.9, 0.9, 3, 20), belly, -18.5, 2.6, 0, 0, 0, Math.PI / 2);
    add(new T.BoxGeometry(18, 0.12, 0.08), red, 2, 0.05, 2.0); add(new T.BoxGeometry(18, 0.12, 0.08), red, 2, 0.05, -2.0);
    // 뒷계단 (꼬리 아래, 경첩은 앞쪽): stair.rotation.z 0 = 닫힘, -0.55 = 열림
    const stair = new T.Group(); stair.position.set(-17, -1.6, 0); g.add(stair);
    const st = new T.Mesh(new T.BoxGeometry(9, 0.3, 2.4), new T.MeshStandardMaterial({ color: 0x9aa0a8, metalness: 0.5, roughness: 0.4, emissive: 0x3a2a14 })); st.position.set(-4.5, 0, 0); stair.add(st);
    for (let i = 0; i < 10; i++) { const s = new T.Mesh(new T.BoxGeometry(0.18, 0.3, 2.2), new T.MeshBasicMaterial({ color: 0xffc98a, toneMapped: false })); s.position.set(-0.6 - i * 0.85, 0.25, 0); stair.add(s); }
    const lamp = new T.PointLight(0xffc98a, 0, 30, 1.5); lamp.position.set(-2, -0.6, 0); stair.add(lamp);
    const bcn = new T.Mesh(new T.SphereGeometry(0.35, 10, 10), new T.MeshBasicMaterial({ color: 0xff2a2a, toneMapped: false })); bcn.position.set(-2, 2.1, 0); g.add(bcn);
    g.userData = { stair, lamp, bcn };
    return g;
  }
  function person(coat = 0x1d1f24) {
    const g = new T.Group(), m = new T.MeshStandardMaterial({ color: coat, roughness: 0.8 }), skin = new T.MeshStandardMaterial({ color: 0xc89a7a, roughness: 0.7 });
    const add = (geo, mat, x, y, z) => { const o = new T.Mesh(geo, mat); o.position.set(x, y, z); o.castShadow = true; g.add(o); return o; };
    add(new T.CylinderGeometry(0.42, 0.5, 1.5, 12), m, 0, 1.6, 0);
    add(new T.SphereGeometry(0.3, 14, 12), skin, 0, 2.62, 0);
    add(new T.BoxGeometry(0.75, 0.15, 0.32), new T.MeshStandardMaterial({ color: 0x050505 }), 0, 2.68, 0.2);
    add(new T.CylinderGeometry(0.16, 0.14, 1.0, 8), m, -0.2, 0.5, 0); add(new T.CylinderGeometry(0.16, 0.14, 1.0, 8), m, 0.2, 0.5, 0);
    add(new T.BoxGeometry(0.7, 0.9, 0.35), new T.MeshStandardMaterial({ color: 0x4b5232 }), 0, 1.7, -0.42);
    return g;
  }

  // ---------------------------------------------------------------- 근접 장면 (비 내리는 밤하늘의 727)
  const sky = new T.Scene();
  sky.background = new T.Color(0x04060b);
  sky.fog = new T.FogExp2(0x070a12, 0.0045);
  const hemi = new T.HemisphereLight(0x6d86b5, 0x0b0d10, 0.45); sky.add(hemi);
  const key = new T.DirectionalLight(0xbcd0ff, 1.2); key.position.set(30, 60, 40); sky.add(key);
  const plane = jet(); sky.add(plane);
  const coop = person(); sky.add(coop);
  const skyRain = A.rain(2600, [-90, 90, -70, 70, -70, 70], 90, 3.2, 0x9fb4cc, 0.38); sky.add(skyRain);
  const skyBills = A.bills(420, [0, 0, 0], [40, 46, 26], 0, 11); sky.add(skyBills);
  const skyClouds = [];
  for (let i = 0; i < 60; i++) {
    const r = M.rng(700 + i), s = new T.Sprite(new T.SpriteMaterial({ map: cloudTex, transparent: true, depthWrite: false, opacity: 0.4 }));
    s.position.set(-300 + r() * 600, -60 + r() * 120, -260 + r() * 200); s.scale.setScalar(90 + r() * 120); sky.add(s); skyClouds.push([s, s.position.x, 0.5 + r()]);
  }
  // 아래 숲 (뛰어내린 사람이 떨어져 가는 곳)
  const forestTex = A.canvasTex(512, 512, (g) => { const r = M.rng(8); g.fillStyle = '#0a130e'; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${20 + r() * 25},${40 + r() * 40},${28 + r() * 20},0.9)`; g.beginPath(); g.arc(r() * 512, r() * 512, 3 + r() * 6, 0, 6.3); g.fill(); } });
  forestTex.wrapS = forestTex.wrapT = T.RepeatWrapping; forestTex.repeat.set(12, 12);
  const floor = new T.Mesh(new T.PlaneGeometry(4000, 4000), new T.MeshStandardMaterial({ map: forestTex, roughness: 1 }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = -420; sky.add(floor);
  const skyCam = A.camera(50, 0.3, 3000);
  function flySky(t, speed = 1) {               // 비행기는 제자리, 구름·비가 뒤로 흘러 '나는' 느낌
    plane.position.y = Math.sin(t * 0.9) * 0.4; plane.rotation.x = Math.sin(t * 0.6) * 0.03;
    skyClouds.forEach(([s, x0, v]) => { s.position.x = ((x0 - t * 160 * speed * v) % 600 + 900) % 600 - 300; });
    skyRain.update(t); skyRain.rotation.z = 0.5;
    floorScroll(t * speed);
    plane.userData.bcn.visible = (t * 1.3) % 1 < 0.18;
  }
  function floorScroll(t) { forestTex.offset.x = (t * 0.25) % 1; }
  const lightning = (t, at) => { const a = t - at; return a > 0 && a < 0.35 ? (a < 0.06 || (a > 0.12 && a < 0.18) ? 1 : 0.25) : 0; };

  // ---------------------------------------------------------------- 숲 (밤 수색) · 해변(테나 바, 1980 낮) · 가방 · 활주로
  const forest = new T.Scene();
  forest.background = new T.Color(0x060a12); forest.fog = new T.FogExp2(0x0a1220, 0.016);
  forest.add(new T.HemisphereLight(0x5a78a8, 0x050607, 0.9));
  const fGround = A.terrain(260, 120, (x, z) => N(x * 0.04, z * 0.04, 3) * 6, () => [0.04, 0.07, 0.05]); forest.add(fGround);
  const treeG = new T.ConeGeometry(1.6, 9, 7), treeM = new T.MeshStandardMaterial({ color: 0x0f2a1c, roughness: 1, flatShading: true });
  const trees = new T.InstancedMesh(treeG, treeM, 2400);
  { const r = M.rng(21), m4 = new T.Matrix4(); for (let i = 0; i < 2400; i++) { const x = (r() - 0.5) * 240, z = (r() - 0.5) * 240, s = 0.7 + r() * 0.8; m4.makeScale(s, s * (0.8 + r() * 0.6), s); m4.setPosition(x, N(x * 0.04, z * 0.04, 3) * 6 + 4 * s, z); trees.setMatrixAt(i, m4); } }
  forest.add(trees);
  const beams = [0, 1, 2].map((k) => { const s = new T.SpotLight(0xfff1c9, 3.2, 90, 0.22, 0.5, 1.2); s.position.set(-20 + k * 20, 5, 30); forest.add(s); forest.add(s.target); return s; });
  const beamCones = beams.map(() => { const c = new T.Mesh(new T.ConeGeometry(9, 60, 24, 1, true), new T.MeshBasicMaterial({ color: 0xfff1c9, transparent: true, opacity: 0.13, blending: T.AdditiveBlending, depthWrite: false, side: T.DoubleSide, toneMapped: false })); c.geometry.translate(0, -30, 0); forest.add(c); return c; });
  const fRain = A.rain(1800, [-40, 40, -2, 40, -40, 50], 40, 1.5, 0x8fa4bd, 0.35); forest.add(fRain);
  const forCam = A.camera(50, 0.3, 600);

  const beach = new T.Scene();
  beach.background = new T.Color(0x9aa6b1); beach.fog = new T.Fog(0x9aa6b1, 20, 120);
  beach.add(new T.HemisphereLight(0xc9d2dc, 0x4b4436, 0.55));
  const sun = new T.DirectionalLight(0xfff2dc, 0.9); sun.position.set(-20, 30, 10); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024);
  Object.assign(sun.shadow.camera, { left: -15, right: 15, top: 15, bottom: -15 }); beach.add(sun);
  const sand = A.terrain(160, 160, (x, z) => (z < -8 ? -1.5 : 0) + N(x * 0.2, z * 0.2, 3) * 0.6 + Math.max(0, z) * 0.04,
    (h, x, z) => { const w = 0.62 + N2(x * 0.8, z * 0.8, 2) * 0.12; return [0.42 * w + 0.05, 0.37 * w + 0.04, 0.28 * w + 0.03]; });
  sand.receiveShadow = true; beach.add(sand);
  const river = new T.Mesh(new T.PlaneGeometry(400, 200), new T.MeshStandardMaterial({ color: 0x5b6b72, roughness: 0.15, metalness: 0.5 }));
  river.rotation.x = -Math.PI / 2; river.position.set(0, -0.15, -108); beach.add(river);
  const bundles = [];
  const billMat = new T.MeshStandardMaterial({ map: A.canvasTex(256, 110, (g) => { g.fillStyle = '#a9ad8f'; g.fillRect(0, 0, 256, 110); g.strokeStyle = '#4c5a42'; g.lineWidth = 6; g.strokeRect(8, 8, 240, 94); g.fillStyle = '#596b4e'; g.beginPath(); g.ellipse(128, 55, 32, 38, 0, 0, 6.3); g.fill(); g.fillStyle = '#3d4a35'; g.font = '900 36px Pretendard'; g.fillText('20', 20, 46); g.globalAlpha = 0.5; g.fillStyle = '#6b5a3c'; for (let i = 0; i < 9; i++) { g.beginPath(); g.arc(30 + i * 27, 20 + (i % 3) * 30, 14, 0, 6.3); g.fill(); } }), roughness: 0.9 });
  [[-1.4, 0.3, 0.4], [0.2, -0.5, -0.2], [1.5, 0.6, 0.25]].forEach(([x, z, r]) => {
    const b = new T.Mesh(new T.BoxGeometry(1.6, 0.55, 0.7), [billMat, billMat, billMat, billMat, billMat, billMat].map((m, i) => (i === 2 ? m : new T.MeshStandardMaterial({ color: 0x8e8f74, roughness: 1 }))));
    b.position.set(x, 0.05, z); b.rotation.set(0.12, r, 0.08); b.castShadow = true; beach.add(b); bundles.push(b);
  });
  const beachCam = A.camera(40, 0.1, 400);

  const studio = new T.Scene(); studio.background = new T.Color(0x030303);
  const spot = new T.SpotLight(0xfff0d0, 2.2, 40, 0.5, 0.6, 1.5); spot.position.set(2, 12, 3); spot.castShadow = true; studio.add(spot); studio.add(spot.target);
  studio.add(new T.AmbientLight(0x202024, 0.6));
  const table = new T.Mesh(new T.BoxGeometry(30, 1, 20), new T.MeshStandardMaterial({ color: 0x2a1d14, roughness: 0.6 })); table.position.y = -0.5; table.receiveShadow = true; studio.add(table);
  const caseM = new T.MeshStandardMaterial({ color: 0x1c1a18, roughness: 0.5, metalness: 0.2 });
  const base = new T.Mesh(new T.BoxGeometry(7, 1.4, 4.6), caseM); base.position.y = 0.7; base.castShadow = true; studio.add(base);
  const lidG = new T.Group(); lidG.position.set(0, 1.4, -2.3); studio.add(lidG);
  const lid = new T.Mesh(new T.BoxGeometry(7, 0.5, 4.6), caseM); lid.position.set(0, 0, 2.3); lidG.add(lid);
  const inner = new T.Mesh(new T.BoxGeometry(6.6, 0.1, 4.2), new T.MeshStandardMaterial({ color: 0x3a1010 })); inner.position.y = 1.36; studio.add(inner);
  for (let i = 0; i < 8; i++) { const c = new T.Mesh(new T.CylinderGeometry(0.32, 0.32, 3.6, 16), new T.MeshStandardMaterial({ color: 0xb21d1d, roughness: 0.6 })); c.rotation.z = Math.PI / 2; c.position.set(-0.6, 1.75, -1.7 + i * 0.48 - (i > 3 ? 0 : 0)); c.castShadow = true; studio.add(c); }
  const bat = new T.Mesh(new T.BoxGeometry(1.4, 0.9, 1.0), new T.MeshStandardMaterial({ color: 0x6b6f75, metalness: 0.4 })); bat.position.set(2.3, 1.85, 0.8); studio.add(bat);
  [0xd8282a, 0x2a62d8, 0xe8c22a].forEach((c, k) => { const cv = new T.CatmullRomCurve3([new T.Vector3(1.2, 1.9, -1 + k * 0.6), new T.Vector3(1.8, 2.6 + k * 0.2, -0.4 + k * 0.4), new T.Vector3(2.3, 2.4, 0.6)]); const w = new T.Mesh(new T.TubeGeometry(cv, 20, 0.06, 6), new T.MeshStandardMaterial({ color: c })); studio.add(w); });
  const stuCam = A.camera(40, 0.1, 200);

  const tarmac = new T.Scene(); tarmac.background = new T.Color(0x05070b); tarmac.fog = new T.FogExp2(0x0a0e15, 0.012);
  tarmac.add(new T.HemisphereLight(0x5a6e90, 0x0a0a0a, 0.6));
  const flood = new T.SpotLight(0xffe2b0, 5, 160, 0.6, 0.7, 1.2); flood.position.set(30, 30, 40); flood.castShadow = true; tarmac.add(flood); tarmac.add(flood.target);
  const asphalt = new T.Mesh(new T.PlaneGeometry(800, 800), new T.MeshStandardMaterial({ color: 0x15181c, roughness: 0.18, metalness: 0.6 }));
  asphalt.rotation.x = -Math.PI / 2; asphalt.receiveShadow = true; tarmac.add(asphalt);
  const rl = new T.InstancedMesh(new T.SphereGeometry(0.35, 8, 8), new T.MeshBasicMaterial({ color: 0xffb35c, toneMapped: false }), 120);
  { const m4 = new T.Matrix4(); for (let i = 0; i < 120; i++) { m4.makeTranslation(-300 + (i % 60) * 10, 0.3, i < 60 ? -28 : 28); rl.setMatrixAt(i, m4); } } tarmac.add(rl);
  const jet2 = jet(); jet2.position.set(0, 4.6, 0); tarmac.add(jet2);
  const chutes = [];
  for (let k = 0; k < 4; k++) { const c = new T.Mesh(new T.BoxGeometry(1.6, 1.1, 1.2), new T.MeshStandardMaterial({ color: 0x4b5232, roughness: 0.9 })); c.position.set(-14 + k * 2.1, 0.55, 9); c.castShadow = true; tarmac.add(c); chutes.push(c); }
  const bag = new T.Mesh(new T.SphereGeometry(1.1, 16, 12), new T.MeshStandardMaterial({ color: 0xc9b98f, roughness: 1 })); bag.scale.set(1, 0.8, 0.8); bag.position.set(-5, 0.9, 9.5); tarmac.add(bag);
  const tRain = A.rain(2400, [-60, 60, 0, 40, -40, 40], 50, 1.8, 0x9fb4cc, 0.4); tarmac.add(tRain);
  const tarCam = A.camera(42, 0.2, 1000);

  // ---------------------------------------------------------------- 장면들
  const dl = (s, ctx, at = 0) => A.dateline(ctx, s, A.lt - at);
  const shots = {
    jump(lt, b, t) {                               // 0초: 뒷계단이 열린 채 나는 727, 남자가 떨어지고 지폐가 흩날림 + '20만 달러' 쾅
      flySky(t); plane.visible = true; coop.visible = true;
      plane.userData.stair.rotation.z = -0.55; plane.userData.stair.scale.x = 1; plane.userData.lamp.intensity = 6; coop.scale.setScalar(1.5);
      const f = Math.max(0, lt - 0.5);
      coop.position.set(-24 - f * f * 3.2 - f * 6, -4 - f * f * 6, 0.5); coop.rotation.set(f * 1.4, 0.4, f * 2.1);
      skyBills.position.set(-26 - lt * 3, -6 - lt * 2, 0); skyBills.update(lt * 1.4, 0.9);
      skyBills.visible = true;
      hemi.intensity = 0.45 + lightning(lt, 0.02) * 3 + lightning(lt, 3.2) * 2;
      A.camKeys(skyCam, lt, [[0, [-36, -12, 34], [-10, -3, 0], 52], [b.t1 - b.t0, [-44, -20, 30], [-20, -9, 0], 56]]);
      return { scene: sky, cam: skyCam, hud: (ctx) => { A.slam(ctx, '20만 달러', 540, 640, lt - 0.05, { size: 170, color: '#ffd23f' }); A.slam(ctx, '$200,000', 540, 800, lt - A.at('money'), { size: 90 }); dl('1971.11.24 · 워싱턴주 상공', ctx, 0.4); } };
    },
    dark(lt, b, t) {                               // 손전등이 훑는 밤 숲 + '행방불명'
      fRain.update(t);
      beams.forEach((s, k) => { s.target.position.set(Math.sin(t * 0.7 + k * 2) * 25 + (k - 1) * 15, 0, Math.cos(t * 0.5 + k) * 10 - 10);
        const c = beamCones[k]; c.position.copy(s.position); c.lookAt(s.target.position); c.rotateX(-Math.PI / 2); });
      A.camKeys(forCam, lt, [[0, [0, 30, 60], [0, 6, 0], 50], [b.t1 - b.t0, [0, 16, 42], [0, 4, -4], 46]]);
      return { scene: forest, cam: forCam, hud: (ctx) => { A.slam(ctx, '55년째', 540, 720, lt - 0.1, { size: 160 }); A.stamp(ctx, '행방불명', 540, 900, lt - A.at('nobody'), { size: 96 }); } };
    },
    route(lt, b, t) {                              // 포틀랜드 → 시애틀 비행 경로가 그려짐
      const k = M.clamp((lt - A.at('pdx') + 0.4) / (A.at('sea') - A.at('pdx') + 1.6));
      route1.k(k); route2.k(0); link.k(0); ring.visible = false; pinTena.visible = false; pinJump.visible = false; cells.forEach((c) => (c.m.material.opacity = 0));
      clouds.forEach(([s, x0]) => { s.position.x = x0 + t * 2; });
      const p = route1.curve.getPoint(Math.max(0.001, k));
      A.camKeys(mapCam, lt, [[0, [36, 80, 190], [0, 0, 88], 45], [A.at('sea') + 1, [60, 150, 60], [14, 0, -45], 50], [b.t1 - b.t0, [55, 120, 0], [18, 0, -95], 46]]);
      return { scene: map, cam: mapCam, hud: (ctx) => {
        A.label(ctx, A.proj(mapCam, PDX), '포틀랜드', M.seg(lt, A.at('pdx') - 0.2, A.at('pdx') + 0.3), { color: '#ffd23f' });
        A.label(ctx, A.proj(mapCam, SEA), '시애틀', M.seg(lt, A.at('sea') - 0.2, A.at('sea') + 0.3), { color: '#ffd23f' });
        const pp = A.proj(mapCam, [p.x, p.y, p.z]); if (pp && k > 0 && k < 1) { ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(pp.x, pp.y, 10, 0, 6.3); ctx.fill(); }
        dl('1971.11.24 오후 · 노스웨스트 305편', ctx, 0.2);
        const na = lt - A.at('note');
        if (na > 0) {                                 // 쪽지 (글씨는 알아볼 수 없게 — 원문을 지어내지 않음)
          const e = M.ease.outBack(M.seg(na, 0, 0.35));
          ctx.save(); ctx.translate(540, 1060 + (1 - e) * 300); ctx.rotate(-0.08); ctx.globalAlpha = M.clamp(e);
          ctx.fillStyle = '#f3efe2'; ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.fillRect(-230, -130, 460, 260); ctx.shadowBlur = 0;
          ctx.strokeStyle = '#2b3550'; ctx.lineWidth = 5; ctx.lineCap = 'round';
          for (let r = 0; r < 4; r++) { ctx.beginPath(); for (let x = -190; x < 170 - (r === 3 ? 160 : 0); x += 14) ctx.lineTo(x, -70 + r * 48 + Math.sin(x * 0.3 + r) * 6); ctx.stroke(); }
          ctx.restore(); A.text(ctx, '승무원에게 건넨 쪽지', 540, 1240, { size: 40, alpha: M.seg(na, 0.3, 0.6) });
        }
      } };
    },
    bomb(lt, b) {                                  // 가방 속 '폭탄' (승무원이 본 빨간 막대·전선·배터리)
      lidG.rotation.x = -M.lerp(0.05, 1.9, M.ease.outCubic(M.seg(lt, 0, 0.5)));
      A.camKeys(stuCam, lt, [[0, [0, 9, 13], [0, 1.4, 0], 40], [b.t1 - b.t0, [0.5, 6.4, 7.5], [0.2, 1.6, -0.4], 36]]);
      return { scene: studio, cam: stuCam, exposure: 0.85, hud: (ctx) => { A.stamp(ctx, '폭탄?', 760, 700, lt - A.at('bomb'), { size: 110 }); } };
    },
    tarmac(lt, b, t) {                             // 시애틀 활주로: 돈 가방 + 낙하산 4개, 다시 뜨는 비행기
      tRain.update(t);
      const go = Math.max(0, lt - A.at('fly'));
      jet2.position.x = go * go * 4; jet2.userData.bcn.visible = (t * 1.3) % 1 < 0.18;
      jet2.userData.stair.rotation.z = -0.35;
      A.camKeys(tarCam, lt, [[0, [-26, 3, 22], [-8, 2, 6], 44], [b.t1 - b.t0, [-30, 4.5, 30], [2, 4, 0], 48]]);
      return { scene: tarmac, cam: tarCam, hud: (ctx) => {
        const ca = lt - A.at('chutes');
        chutes.forEach((c, k) => { const pp = A.proj(tarCam, [c.position.x, 2.2, c.position.z]); if (pp && ca > k * 0.12) { ctx.fillStyle = '#ffd23f'; ctx.font = A.sansF(900, 54); ctx.textAlign = 'center'; ctx.fillText(String(k + 1), pp.x, pp.y - 10); ctx.textAlign = 'left'; } });
        A.label(ctx, A.proj(tarCam, bag.position), '현금 20만 달러', M.seg(lt, 0.2, 0.7), { dy: -150, dx: 60 });
        A.slam(ctx, '낙하산 4개', 540, 640, ca, { size: 120 });
        dl('시애틀-타코마 공항 · 밤', ctx, 0.2);
      } };
    },
    stairs(lt, b, t) {                             // 뒷계단이 내려가고 → 사라짐
      flySky(t + 30); plane.visible = true;
      const o = M.ease.inOutCubic(M.seg(lt, A.at('open') - 0.4, A.at('open') + 0.6));
      plane.userData.stair.rotation.z = -0.55 * o; plane.userData.lamp.intensity = 6 * o; coop.scale.setScalar(1.5);
      const g = lt - A.at('gone'), gg = Math.max(0, g);
      plane.userData.stair.scale.x = 0.25 + 0.75 * o;
      coop.position.set(-21.5 - gg * 8, -4.6 - gg * gg * 14, 0); coop.rotation.set(0, Math.PI / 2, gg * 1.5);
      coop.visible = o > 0.9 && g < 1.4; skyBills.visible = false;
      hemi.intensity = 0.45 + lightning(lt, A.at('gone') + 0.05) * 3;
      A.camKeys(skyCam, lt, [[0, [-30, -9, 24], [-17, -2.5, 0], 46], [A.at('gone'), [-33, -11, 20], [-21, -5, 0], 44], [b.t1 - b.t0, [-38, -20, 18], [-26, -16, 0], 48]]);
      return { scene: sky, cam: skyCam, hud: (ctx) => { dl('밤 8시쯤 (추정) · 워싱턴주 남서부 숲 위', ctx, 0.3); A.stamp(ctx, '사라짐', 540, 760, g, { size: 110 }); } };
    },
    grid(lt, b, t) {                               // 뛰어내린 곳(추정) 주변 수색 격자가 차례로 켜짐 → '발견 0'
      route1.k(1); route2.k(1); link.k(0); ring.visible = true; pinJump.visible = true; pinTena.visible = false;
      const sweep = lt * 2.2;
      cells.forEach((c) => { c.m.material.opacity = M.clamp(sweep - c.d) * 0.28 + (M.clamp(sweep - c.d) > 0 && M.clamp(sweep - c.d) < 1 ? 0.3 : 0); });
      ring.scale.setScalar(1 + Math.sin(t * 4) * 0.05);
      A.camKeys(mapCam, lt, [[0, [JUMP[0] + 10, 70, JUMP[2] + 40], [JUMP[0], 0, JUMP[2]], 45], [b.t1 - b.t0, [JUMP[0] + 4, 52, JUMP[2] + 22], [JUMP[0], 0, JUMP[2]], 42]]);
      return { scene: map, cam: mapCam, hud: (ctx) => {
        A.label(ctx, A.proj(mapCam, [JUMP[0], 6, JUMP[2]]), '뛰어내린 곳 (추정)', M.seg(lt, 0.1, 0.5), { dy: -170, color: '#ff4848' });
        A.text(ctx, '낙하산 · 시신', 300, 1180, { size: 50, alpha: M.seg(lt, 1.2, 1.5) });
        A.stamp(ctx, '발견 0', 760, 1180, lt - A.at('none'), { size: 96 });
      } };
    },
    tena(lt, b, t) {                               // 컬럼비아강을 따라 날아가 테나 바 → 모래 속 돈다발 (1980년)
      const cut = A.at('cash') - 0.9;
      if (lt < cut) {
        route1.k(0); route2.k(0); link.k(0); ring.visible = false; pinJump.visible = false; pinTena.visible = true; cells.forEach((c) => (c.m.material.opacity = 0));
        pinTena.scale.setScalar(16 + Math.sin(t * 5) * 3);
        A.camKeys(mapCam, lt, [[0, [60, 40, 110], [10, 0, 82], 46], [cut, [-2, 7, 86], [-14, 0, 78], 44]]);
        return { scene: map, cam: mapCam, hud: (ctx) => { A.label(ctx, A.proj(mapCam, [RIV[3][0], 0.5, RIV[3][2]]), '컬럼비아강', M.seg(lt, 0.3, 0.8), { dy: -120 }); A.label(ctx, A.proj(mapCam, [TENA[0], 1, TENA[2]]), '테나 바', M.seg(lt, A.at('river'), A.at('river') + 0.5), { dy: -150, color: '#ffd23f' }); dl('1980.2.10 · 9년 뒤', ctx, 0.2); } };
      }
      const l2 = lt - cut;
      A.camKeys(beachCam, l2, [[0, [3, 5, 9], [0, 0, 0], 40], [b.t1 - b.t0 - cut, [1.6, 2.6, 4.4], [0, 0.1, 0], 34]]);
      return { scene: beach, cam: beachCam, exposure: 0.8, chip: '3D 재구성 · 1980년 테나 바', hud: (ctx) => { A.slam(ctx, '$5,800', 540, 660, lt - A.at('cash'), { size: 180, color: '#ffd23f' }); A.text(ctx, '모래 속 돈다발 3뭉치', 540, 780, { size: 46, alpha: M.seg(lt - A.at('cash'), 0.4, 0.8) }); } };
    },
    distance(lt, b, t) {                           // 일련번호 일치 → 뛰어내린 곳과 돈이 나온 곳 사이 선
      route1.k(0); route2.k(1); ring.visible = true; pinJump.visible = true; pinTena.visible = true; cells.forEach((c) => (c.m.material.opacity = 0));
      link.k(M.seg(lt, A.at('far') - 0.6, A.at('far') + 0.6));
      const mid = [M.lerp(JUMP[0], TENA[0], 0.5), 0, M.lerp(JUMP[2], TENA[2], 0.5)];
      A.camKeys(mapCam, lt, [[0, [mid[0] + 40, 70, mid[2] + 60], mid, 44], [b.t1 - b.t0, [mid[0] + 20, 58, mid[2] + 42], mid, 42]]);
      return { scene: map, cam: mapCam, hud: (ctx) => {
        A.stamp(ctx, '일련번호 일치', 540, 690, lt - A.at('match') - 0.3, { size: 84, rot: -0.06 });
        A.label(ctx, A.proj(mapCam, [JUMP[0], 6, JUMP[2]]), '뛰어내린 곳 (추정)', M.seg(lt, A.at('far') - 0.8, A.at('far') - 0.3), { dy: -130, color: '#ff4848' });
        A.label(ctx, A.proj(mapCam, [TENA[0], 2, TENA[2]]), '돈이 나온 곳', M.seg(lt, A.at('far') - 0.3, A.at('far') + 0.2), { dy: 150, color: '#ffd23f' });
      } };
    },
    rest(lt, b, t) {                               // 나머지 돈이 어둠 속으로 흩어짐 → '0장'
      flySky(t + 60, 0.4); plane.visible = false; coop.visible = false;
      skyBills.visible = true; skyBills.position.set(0, -20, 0); skyBills.update(t * 1.2 + 5, 2.4);
      hemi.intensity = 0.45 + lightning(lt, 0.15) * 2.5 + lightning(lt, A.at('zero')) * 2;
      A.camKeys(skyCam, lt, [[0, [0, -6, 26], [0, 4, 0], 55], [b.t1 - b.t0, [0, -14, 20], [0, -2, 0], 60]]);
      return { scene: sky, cam: skyCam, hud: (ctx) => { A.slam(ctx, '$194,200', 540, 700, lt - A.at('rest'), { size: 170, color: '#ffd23f' }); A.stamp(ctx, '나온 돈 0장', 540, 880, lt - A.at('zero'), { size: 90 }); } };
    },
    ending(lt, b, t) {                             // 밤 지도 위로 남쪽으로 사라지는 비행 경로 + 수사 종료 + 댓글 A/B
      plane.visible = true;
      route1.k(1); route2.k(1); link.k(1); ring.visible = true; pinJump.visible = true; pinTena.visible = true;
      clouds.forEach(([s, x0]) => { s.position.x = x0 + t * 2; });
      A.camKeys(mapCam, lt, [[0, [80, 120, 160], [0, 0, 20], 48], [b.t1 - b.t0, [110, 150, 200], [0, 0, 0], 50]]);
      return { scene: map, cam: mapCam, hud: (ctx) => { A.stamp(ctx, '2016 수사 종료', 540, 640, lt - A.at('close'), { size: 84, color: '#e6e6e6' }); A.stamp(ctx, '미제', 540, 860, lt - A.at('end'), { size: 130 }); } };
    },
  };
  return { shot: (name, lt, b, t) => shots[name](lt, b, t) };
});
