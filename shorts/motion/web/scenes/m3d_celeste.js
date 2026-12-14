// 3D 미제사건 3편: 메리 셀레스트 — '2.5D 그림 입체화'(1861년 이 배의 그림을 색으로 깊이를 나눠 앞으로 밀어냄)
// + 안개 낀 3D 바다(물결 정점 애니메이션)·브리간틴 배·술통 1,701개 창고·3D 대서양 지도. 단위 1 = 1m (지도 장면은 따로).
M.M3D.ep('celeste', (A) => {
  const T = A.THREE;
  const N = A.noise2(12);

  // ---------------------------------------------------------------- 1. 그림 입체화
  const art = new T.Scene(); art.background = new T.Color(0x0b0d10);
  const img = A.tex.ship;
  const MW = 120, MH = 90, mask = new Float32Array(MW * MH);
  {
    const c = document.createElement('canvas'); c.width = MW; c.height = MH;
    const g = c.getContext('2d'); g.drawImage(img, 0, 0, MW, MH);
    const d = g.getImageData(0, 0, MW, MH).data;
    for (let y = 0; y < MH; y++) for (let x = 0; x < MW; x++) {
      const i = (y * MW + x) * 4, r = d[i], gg = d[i + 1], b = d[i + 2], v = y / MH;
      let z;
      if (v > 0.9) z = 1.0;                                            // 아래 글씨 띠 (가장 앞)
      else if (v > 0.765) z = 0.35 + (v - 0.765) / 0.135 * 0.6;        // 바다: 아래로 갈수록 가까움
      else {
        const warm = r - b > 6 || r + gg + b < 260;                    // 돛(따뜻한 색)·선체(어두움) = 배
        z = warm && x > MW * 0.06 && x < MW * 0.97 && v > 0.1 ? 0.62 : 0.0;
      }
      mask[y * MW + x] = z;
    }
    for (let pass = 0; pass < 3; pass++) {                             // 가장자리 부드럽게
      const cp = mask.slice();
      for (let y = 1; y < MH - 1; y++) for (let x = 1; x < MW - 1; x++) {
        let s = 0; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) s += cp[(y + dy) * MW + x + dx];
        mask[y * MW + x] = s / 9;
      }
    }
  }
  const depth = (u, v) => {
    const x = M.clamp(u) * (MW - 1), y = M.clamp(v) * (MH - 1), x0 = Math.floor(x), y0 = Math.floor(y), x1 = Math.min(MW - 1, x0 + 1), y1 = Math.min(MH - 1, y0 + 1), fx = x - x0, fy = y - y0;
    return M.lerp(M.lerp(mask[y0 * MW + x0], mask[y0 * MW + x1], fx), M.lerp(mask[y1 * MW + x0], mask[y1 * MW + x1], fx), fy);
  };
  const PW = 16;
  const relief = A.relief(img, PW, depth, 2.6, 260); art.add(relief);
  const PH = PW * img.height / img.width;
  const mistTex = A.canvasTex(256, 256, (g) => { const r = M.rng(3); for (let i = 0; i < 30; i++) { const x = 40 + r() * 176, y = 70 + r() * 116, s = 30 + r() * 60, gr = g.createRadialGradient(x, y, 0, x, y, s); gr.addColorStop(0, 'rgba(210,215,220,0.3)'); gr.addColorStop(1, 'rgba(210,215,220,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); } });
  const mists = [];
  for (let i = 0; i < 16; i++) { const r = M.rng(50 + i), s = new T.Sprite(new T.SpriteMaterial({ map: mistTex, transparent: true, depthWrite: false, opacity: 0.0 })); s.position.set(-10 + r() * 20, -3 + r() * 6, 1.5 + r() * 3); s.scale.setScalar(5 + r() * 6); art.add(s); mists.push([s, s.position.x, r()]); }
  const artCam = A.camera(40, 0.1, 200);

  // ---------------------------------------------------------------- 2. 바다 + 배
  const sea = new T.Scene();
  const fogC = 0x55606a; sea.background = new T.Color(fogC); sea.fog = new T.FogExp2(fogC, 0.0075);
  sea.add(new T.HemisphereLight(0xc8d2dc, 0x2b3238, 0.7));
  const sunL = new T.DirectionalLight(0xe8eef4, 0.8); sunL.position.set(-40, 60, 30); sunL.castShadow = true; sunL.shadow.mapSize.set(1024, 1024);
  Object.assign(sunL.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30 }); sea.add(sunL);
  const og = new T.PlaneGeometry(600, 600, 180, 180); og.rotateX(-Math.PI / 2);
  const opos = og.attributes.position, obase = Float32Array.from(opos.array);
  const ocean = new T.Mesh(og, new T.MeshStandardMaterial({ color: 0x1a2f3a, roughness: 0.3, metalness: 0.35, flatShading: true }));
  ocean.receiveShadow = true; sea.add(ocean);
  const wave = (x, z, t) => 0.55 * Math.sin(x * 0.06 + t * 0.9) + 0.4 * Math.sin(z * 0.08 - t * 0.7 + x * 0.02) + 0.18 * Math.sin((x + z) * 0.21 + t * 1.6) + 0.08 * Math.sin(x * 0.5 - t * 2.1);
  const oceanAt = (t) => { for (let i = 0; i < opos.count; i++) { const x = obase[i * 3], z = obase[i * 3 + 2]; opos.setY(i, wave(x, z, t)); } opos.needsUpdate = true; og.computeVertexNormals(); };
  // 브리간틴: 길이 31m 쯤 (+x = 뱃머리)
  function brig() {
    const g = new T.Group();
    const hullShape = new T.Shape(); hullShape.moveTo(-15, -3.4); hullShape.lineTo(9, -3.6); hullShape.quadraticCurveTo(15, -2.5, 17, 0); hullShape.quadraticCurveTo(15, 2.5, 9, 3.6); hullShape.lineTo(-15, 3.4); hullShape.quadraticCurveTo(-16.5, 0, -15, -3.4);
    const hg = new T.ExtrudeGeometry(hullShape, { depth: 3.6, bevelEnabled: true, bevelThickness: 0.4, bevelSize: 0.5, bevelSegments: 3, curveSegments: 16 });
    hg.rotateX(-Math.PI / 2); hg.translate(0, -2.6, 0);
    { const p = hg.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), x = p.getX(i); if (y < -0.5) { p.setZ(i, p.getZ(i) * M.lerp(0.55, 1, M.clamp((y + 3) / 2.5))); } p.setY(i, y + Math.pow(Math.abs(x) / 17, 2) * 0.9); } hg.computeVertexNormals(); }
    const hull = new T.Mesh(hg, new T.MeshStandardMaterial({ color: 0x1b1e22, roughness: 0.6 })); hull.castShadow = true; g.add(hull);
    const stripe = new T.Mesh(new T.BoxGeometry(30, 0.25, 7.6), new T.MeshStandardMaterial({ color: 0xd8d2c0 })); stripe.position.set(0.5, 1.15, 0); stripe.scale.z = 0.98; g.add(stripe);
    const deck = new T.Mesh(new T.BoxGeometry(29, 0.2, 6.4), new T.MeshStandardMaterial({ color: 0x8a6a48, roughness: 0.8 })); deck.position.set(0, 1.3, 0); deck.receiveShadow = true; g.add(deck);
    const mastM = new T.MeshStandardMaterial({ color: 0x5a4130, roughness: 0.7 }), sailM = new T.MeshStandardMaterial({ color: 0xe6dcc4, roughness: 0.9, side: T.DoubleSide });
    const add = (geo, mat, x, y, z, rx = 0, ry = 0, rz = 0) => { const m = new T.Mesh(geo, mat); m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.castShadow = true; g.add(m); return m; };
    add(new T.CylinderGeometry(0.22, 0.3, 22, 10), mastM, 6, 12, 0); add(new T.CylinderGeometry(0.22, 0.3, 21, 10), mastM, -5, 11.5, 0);
    add(new T.CylinderGeometry(0.15, 0.2, 12, 8), mastM, 19, 4, 0, 0, 0, -1.2);
    const sail = (w, h, bulge, x, y, z, ry) => { const sg = new T.PlaneGeometry(w, h, 10, 10); const p = sg.attributes.position; for (let i = 0; i < p.count; i++) { const u = p.getX(i) / w, v = p.getY(i) / h; p.setZ(i, bulge * (1 - 4 * u * u) * (1 - 4 * v * v)); } sg.computeVertexNormals(); return add(sg, sailM, x, y, z, 0, ry, 0); };
    [[5.5, 9, 4.2], [5, 14, 3.6], [4.2, 18.4, 3.0]].forEach(([y, , ], k) => {});
    [[4.8, 9.2, 4.0], [4.2, 13.8, 3.6], [3.2, 18, 3.0]].forEach(([hh, y, w2], k) => { add(new T.CylinderGeometry(0.1, 0.1, w2 * 2 + 1, 6), mastM, 6, y + hh / 2, 0, Math.PI / 2, 0, 0); sail(w2 * 2, hh, 0.7, 6.3, y, 0, Math.PI / 2); });
    sail(9, 12, 0.8, -9.5, 9, 0, 0);
    const jib = new T.Shape(); jib.moveTo(0, 0); jib.lineTo(11, 0); jib.lineTo(0, 13); const jg = new T.ShapeGeometry(jib); add(jg, sailM, 7, 3.5, 0.1, 0, 0, 0);
    // 구명보트 자리 (뒤쪽 갑판, 보트걸이 2개)
    const davM = new T.MeshStandardMaterial({ color: 0x2b2b2b, metalness: 0.5, roughness: 0.4 });
    [-11.5, -8.5].forEach((x) => { add(new T.TorusGeometry(1.0, 0.09, 6, 16, Math.PI), davM, x, 2.3, 3.0, 0, Math.PI / 2, 0); });
    const hatch = add(new T.BoxGeometry(2.6, 0.5, 2.2), new T.MeshStandardMaterial({ color: 0x5a432e }), 1, 1.6, 0);
    g.userData = { hatch };
    return g;
  }
  const ship = brig(); sea.add(ship);
  function yawl() { const g = new T.Group(); const s = new T.Mesh(new T.SphereGeometry(1, 20, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), new T.MeshStandardMaterial({ color: 0x6b4c32, roughness: 0.8, side: T.DoubleSide })); s.scale.set(5, 1.3, 1.8); s.rotation.x = 0; g.add(s); return g; }
  const boat = yawl(); sea.add(boat);
  const crew = [];
  for (let i = 0; i < 10; i++) { const kid = i === 9; const p = A.person({ coat: i === 7 ? 0x1c2333 : i === 8 ? 0x5a2f34 : 0x2d2a26, legs: 0x1a1a1a, cap: i < 7 ? 0x2a2a2a : null }); if (kid) p.scale.setScalar(0.55); p.position.set(-10 + i * 2.1, 1.4, -1.2 + (i % 2) * 0.8); p.rotation.y = Math.PI / 2 - 0.4; ship.add(p); crew.push(p); }
  const rope = new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 1, 6), new T.MeshStandardMaterial({ color: 0xc9b58a })); sea.add(rope);
  const fumesN = 260, fpos = new Float32Array(fumesN * 3), fbase = [], fr = M.rng(8);
  for (let i = 0; i < fumesN; i++) fbase.push([fr() * 2.4 - 1.2, fr(), fr() * 2 - 1, fr()]);
  const fg = new T.BufferGeometry(); fg.setAttribute('position', new T.BufferAttribute(fpos, 3));
  const fumes = new T.Points(fg, new T.PointsMaterial({ map: A.glowTex('215,230,170'), color: 0xd9e8a8, size: 2.4, transparent: true, opacity: 0.45, depthWrite: false, blending: T.AdditiveBlending }));
  ship.add(fumes);
  const fumesAt = (t, k) => { fbase.forEach(([x, f, z, p], i) => { const u = (f + t * 0.35) % 1; fpos.set([1 + x * (1 + u * 3), 1.8 + u * 7, z * (1 + u * 3) + Math.sin(t + p * 6) * 0.4], i * 3); }); fg.attributes.position.needsUpdate = true; fumes.material.opacity = 0.45 * k; fumes.visible = k > 0.01; };
  const seaCam = A.camera(44, 0.2, 1200);
  function shipAt(t, x = 0, z = 0, yaw = 0.25) {
    const h = wave(x, z, t), hx = wave(x + 6, z, t) - wave(x - 6, z, t), hz = wave(x, z + 3, t) - wave(x, z - 3, t);
    ship.position.set(x, h + 1.7, z); ship.rotation.set(Math.atan2(hz, 6) * 0.8, yaw, -Math.atan2(hx, 12) * 0.8);
  }

  // ---------------------------------------------------------------- 3. 창고: 술통 1,701개
  const hold = new T.Scene(); hold.background = new T.Color(0x070504); hold.fog = new T.FogExp2(0x0a0705, 0.05);
  hold.add(new T.HemisphereLight(0x6b5a48, 0x0a0806, 0.5));
  const lanterns = [[-4, 3.2, -3], [3, 3.2, 2], [0, 3.2, -9]].map(([x, y, z]) => { const l = new T.PointLight(0xffb15c, 2.4, 14, 1.6); l.position.set(x, y, z); hold.add(l); const m = new T.Mesh(new T.SphereGeometry(0.12, 8, 8), new T.MeshBasicMaterial({ color: 0xffd08a, toneMapped: false })); m.position.copy(l.position); hold.add(m); return l; });
  const prof = []; for (let i = 0; i <= 10; i++) { const v = i / 10; prof.push(new T.Vector2(0.27 + Math.sin(v * Math.PI) * 0.07, v * 0.9 - 0.45)); }
  const barG = new T.LatheGeometry(prof, 14);
  const staves = A.canvasTex(256, 128, (g, w, h) => { const r = M.rng(4); for (let i = 0; i < 16; i++) { const c = 110 + r() * 40; g.fillStyle = `rgb(${c},${c * 0.72},${c * 0.45})`; g.fillRect(i * 16, 0, 16, h); g.fillStyle = 'rgba(0,0,0,0.4)'; g.fillRect(i * 16, 0, 1.5, h); } g.fillStyle = '#2b2622'; [0.15, 0.45, 0.55, 0.85].forEach((y) => g.fillRect(0, y * h - 4, w, 8)); });
  const barM = new T.MeshStandardMaterial({ map: staves, roughness: 0.75 });
  const NB = 1701, bars = new T.InstancedMesh(barG, barM, NB);
  const COLS = 27, ROWS = 21, gap = 0.7, bpos = [];
  { const m4 = new T.Matrix4(); for (let i = 0; i < NB; i++) { const layer = Math.floor(i / (COLS * ROWS)), j = i % (COLS * ROWS), cx = j % COLS, cz = Math.floor(j / COLS); const x = (cx - COLS / 2) * gap + (layer % 2) * gap / 2, z = (cz - ROWS / 2) * gap + (layer % 2) * gap / 2, y = 0.45 + layer * 0.9; bpos.push([x, y, z]); m4.makeTranslation(x, y, z); bars.setMatrixAt(i, m4); } }
  hold.add(bars);
  const EMPTY = [1180, 1203, 1240, 1262, 1301, 1327, 1366, 1390, 1420];      // 맨 윗층에서 고른 9개 (위치만, 실제 배치는 알 수 없음)
  const redM = new T.MeshStandardMaterial({ color: 0x9a2a1c, roughness: 0.6, emissive: 0x6a0a00, emissiveIntensity: 0 });
  const reds = new T.InstancedMesh(barG, redM, 9); { const m4 = new T.Matrix4(); EMPTY.forEach((k, i) => { const [x, y, z] = bpos[k]; m4.makeScale(1.04, 1.04, 1.04); m4.setPosition(x, y + 0.01, z); reds.setMatrixAt(i, m4); }); }
  hold.add(reds);
  const hfloor = new T.Mesh(new T.PlaneGeometry(40, 40), new T.MeshStandardMaterial({ color: 0x2a1d12, roughness: 0.9 })); hfloor.rotation.x = -Math.PI / 2; hold.add(hfloor);
  for (let i = -6; i <= 6; i++) { const rb = new T.Mesh(new T.BoxGeometry(0.3, 0.4, 20), new T.MeshStandardMaterial({ color: 0x3a2818 })); rb.position.set(i * 2.4, 4.4, 0); hold.add(rb); }
  const holdCam = A.camera(48, 0.05, 80);
  // 두 통 비교 (붉은 참나무 vs 흰 참나무) + 새는 방울
  const cmp = new T.Scene(); cmp.background = new T.Color(0x0a0705); cmp.fog = new T.FogExp2(0x0a0705, 0.04);
  cmp.add(new T.HemisphereLight(0x7b6a58, 0x0a0806, 0.6));
  const cl = new T.SpotLight(0xffd9a8, 4, 20, 0.6, 0.6, 1.4); cl.position.set(0, 6, 3); cmp.add(cl); cmp.add(cl.target);
  const whiteB = new T.Mesh(barG, new T.MeshStandardMaterial({ map: staves, color: 0xffffff, roughness: 0.75 })); whiteB.scale.setScalar(3); whiteB.position.set(1.3, 1.35, 0); cmp.add(whiteB);
  const redB = new T.Mesh(barG, new T.MeshStandardMaterial({ map: staves, color: 0xd2705a, roughness: 0.75 })); redB.scale.setScalar(3); redB.position.set(-1.3, 1.35, 0); cmp.add(redB);
  const cfloor = new T.Mesh(new T.PlaneGeometry(30, 30), new T.MeshStandardMaterial({ color: 0x23180f, roughness: 0.4, metalness: 0.2 })); cfloor.rotation.x = -Math.PI / 2; cmp.add(cfloor);
  const drops = new T.InstancedMesh(new T.SphereGeometry(0.05, 8, 8), new T.MeshStandardMaterial({ color: 0xe8f0ff, roughness: 0.05, metalness: 0.3, transparent: true, opacity: 0.85 }), 24); cmp.add(drops);
  const puddle = new T.Mesh(new T.CircleGeometry(1, 32), new T.MeshStandardMaterial({ color: 0x5a4a3a, roughness: 0.05, metalness: 0.6, transparent: true, opacity: 0.7 })); puddle.rotation.x = -Math.PI / 2; puddle.position.set(-1.3, 0.01, 0.9); cmp.add(puddle);
  const dropsAt = (t) => { const m4 = new T.Matrix4(); for (let i = 0; i < 24; i++) { const ph = (t * 0.9 + i / 24) % 1, sx = [-1.65, -1.2, -0.95][i % 3], sy = [0.9, 1.6, 0.6][i % 3]; m4.makeTranslation(sx, sy - ph * ph * sy, 0.75); drops.setMatrixAt(i, m4); } drops.instanceMatrix.needsUpdate = true; };
  const cmpCam = A.camera(40, 0.05, 60);

  // ---------------------------------------------------------------- 4. 대서양 지도 (Natural Earth 1:50m)
  const LON0 = -32, LAT0 = 41, KX = 4.0;
  const mp = (lon, lat) => [(lon - LON0) * KX * Math.cos(LAT0 * Math.PI / 180) / 0.755 * 0.755, 0, -(lat - LAT0) * KX];
  const atlas = new T.Scene(); atlas.background = new T.Color(0x05080d); atlas.fog = new T.FogExp2(0x05080d, 0.0035);
  atlas.add(new T.HemisphereLight(0xb0c0d8, 0x101418, 1.0));
  const MAPW = 2048, MAPH = 1024, LW = 160, LH = 80;       // 경도 -100~60, 위도 0~80 (2048×1024 텍스처)
  const mapTex = A.canvasTex(MAPW, MAPH, (g) => {
    const gr = g.createLinearGradient(0, 0, 0, MAPH); gr.addColorStop(0, '#0d2233'); gr.addColorStop(1, '#0a1a28'); g.fillStyle = gr; g.fillRect(0, 0, MAPW, MAPH);
    g.strokeStyle = 'rgba(120,160,190,0.12)'; g.lineWidth = 2;
    for (let lo = -100; lo <= 60; lo += 10) { const x = (lo + 100) / LW * MAPW; g.beginPath(); g.moveTo(x, 0); g.lineTo(x, MAPH); g.stroke(); }
    for (let la = 0; la <= 80; la += 10) { const y = (80 - la) / LH * MAPH; g.beginPath(); g.moveTo(0, y); g.lineTo(MAPW, y); g.stroke(); }
    const world = (A.json.world || {}).c || [];
    g.fillStyle = '#c9b68f'; g.strokeStyle = '#7a6748'; g.lineWidth = 2;
    world.forEach((c) => (c.r || []).forEach((ring) => { g.beginPath(); ring.forEach(([lo, la], i) => { const x = (lo + 100) / LW * MAPW, y = (80 - la) / LH * MAPH; i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.closePath(); g.fill(); g.stroke(); }));
  });
  const kxw = KX * Math.cos(LAT0 * Math.PI / 180);
  const mpx = (lon, lat) => [(lon - LON0) * kxw, 0, -(lat - LAT0) * KX];
  const mapPlane = new T.Mesh(new T.PlaneGeometry(LW * kxw, LH * KX), new T.MeshBasicMaterial({ map: mapTex, toneMapped: false, fog: false }));
  mapPlane.rotation.x = -Math.PI / 2; mapPlane.position.set(((-100 + 60) / 2 - LON0) * kxw, 0, -((0 + 80) / 2 - LAT0) * KX); atlas.add(mapPlane);
  const NY = mpx(-74.0, 40.7), GE = mpx(8.9, 44.4), FOUND = mpx(-17.25, 38.33), AZ = mpx(-25.5, 37.8), GIB = mpx(-5.6, 36.0);
  const routeA = A.tube([[NY[0], 0.6, NY[2]], [M.lerp(NY[0], AZ[0], 0.5), 3.5, M.lerp(NY[2], AZ[2], 0.5) - 6], [AZ[0], 1.2, AZ[2] - 2], [FOUND[0], 0.6, FOUND[2]]], 1.0, 0xffd23f); atlas.add(routeA);
  const routeB = A.tube([[FOUND[0], 0.6, FOUND[2]], [GIB[0], 1.6, GIB[2]], [GIB[0] + 6, 1.4, GIB[2] - 2], [GE[0], 0.6, GE[2]]], 0.8, 0x9aa7b4); routeB.material.opacity = 0.6; atlas.add(routeB);
  const pinF = A.glow('255,80,80', 12); pinF.position.set(FOUND[0], 1, FOUND[2]); atlas.add(pinF);
  const atlasCam = A.camera(42, 0.5, 2000);

  // ---------------------------------------------------------------- 장면들
  const dl = (s, ctx, at = 0) => A.dateline(ctx, s, A.lt - at);
  const resetShip = () => { crew.forEach((p) => (p.visible = false)); boat.visible = false; rope.visible = false; fumesAt(0, 0); ship.visible = true; };
  const tint = (k) => { relief.material.color.setRGB(M.lerp(1, 0.62, k), M.lerp(1, 0.68, k), M.lerp(1, 0.74, k)); };
  const shots = {
    drift(lt, b, t) {                              // 0초: 1861년 그림이 입체로 열림 → 안개 → '사람 0명'
      tint(M.seg(lt, 1.0, 4.0));
      mists.forEach(([s, x0, r]) => { s.position.x = x0 + t * (0.4 + r * 0.5); s.material.opacity = 0.08 + 0.22 * M.seg(lt, 0.5, 4); });
      A.camKeys(artCam, lt, [[0, [-5.5, 1.0, 15.5], [0.6, 0.4, 0], 40], [b.t1 - b.t0, [5.0, -0.6, 14.0], [1.0, 0.8, 0], 38]]);
      return { scene: art, cam: artCam, chip: '그림: 1861년 이 배 (퍼블릭 도메인) · 입체화', hud: (ctx) => {
        A.slam(ctx, '사람 0명', 540, 650, lt - 0.05, { size: 170, color: '#ffd23f' });
        dl('1872.12 · 대서양 한가운데', ctx, 0.3);
      } };
    },
    food(lt, b, t) {                               // 안개 낀 3D 바다, 텅 빈 배 + '식량 6개월 치'
      resetShip(); oceanAt(t); shipAt(t);
      const a = lt * 0.12;
      A.camKeys(seaCam, lt, [[0, [58 * Math.cos(0.7), 12, 58 * Math.sin(0.7)], [0, 7, 0], 44], [b.t1 - b.t0, [52 * Math.cos(1.15), 9, 52 * Math.sin(1.15)], [0, 7, 0], 42]]);
      return { scene: sea, cam: seaCam, hud: (ctx) => { A.slam(ctx, '식량 6개월 치', 540, 640, lt - A.at('food'), { size: 130 }); A.text(ctx, '물도 넉넉 · 배도 멀쩡', 540, 760, { size: 48, alpha: M.seg(lt, A.at('food') + 0.6, A.at('food') + 1.0) }); } };
    },
    route(lt, b, t) {                              // 3D 대서양: 뉴욕 → 제노바 항로 (도착하지 못함) + 발견 지점
      routeA.k(M.seg(lt, A.at('ny') - 0.3, A.at('ge') + 1.2)); routeB.k(M.seg(lt, A.at('ge'), A.at('ge') + 1.0));
      pinF.scale.setScalar(12 + Math.sin(t * 5) * 3); pinF.visible = lt > A.at('ge') + 0.8;
      A.camKeys(atlasCam, lt, [[0, [-60, 210, 190], [-40, 0, 0], 46], [A.at('ge') + 0.6, [0, 290, 240], [0, 0, 0], 50], [b.t1 - b.t0, [40, 130, 110], [44, 0, 8], 46]]);
      return { scene: atlas, cam: atlasCam, chip: '3D 지도 재구성', hud: (ctx) => {
        A.text(ctx, '*메리 셀레스트*호', 540, 620, { size: 84, alpha: M.seg(lt, 0.1, 0.4), font: (s) => A.serifF(800, s) });
        A.label(ctx, A.proj(atlasCam, NY), '뉴욕', M.seg(lt, A.at('ny') - 0.2, A.at('ny') + 0.3), { color: '#ffd23f' });
        A.label(ctx, A.proj(atlasCam, GE), '제노바', M.seg(lt, A.at('ge') - 0.2, A.at('ge') + 0.3), { color: '#ffd23f' });
        A.label(ctx, A.proj(atlasCam, FOUND), '발견 지점', M.seg(lt, A.at('ge') + 0.9, A.at('ge') + 1.4), { color: '#ff4848', dy: 120 });
        dl('1872.11.7 뉴욕 출항 · 술 1,701통', ctx, 0.2);
      } };
    },
    crew(lt, b, t) {                               // 갑판 위 10명 → 선장·아내·두 살 딸
      resetShip(); oceanAt(t); shipAt(t); crew.forEach((p) => (p.visible = true));
      const k = M.seg(lt, A.at('girl') - 1.4, A.at('girl'));
      crew.forEach((p, i) => { p.children.forEach((c) => { if (c.material) { c.material.transparent = true; c.material.opacity = i >= 7 ? 1 : 1 - k * 0.65; } }); });
      A.camKeys(seaCam, lt, [[0, [3, 6.5, 10.5], [-1, 4.2, 0], 46], [b.t1 - b.t0, [7, 5.8, 8.5], [4, 4.2, -0.5], 40]]);
      return { scene: sea, cam: seaCam, hud: (ctx) => {
        A.slam(ctx, '10명', 540, 580, lt - A.at('ten'), { size: 130 });
        const lab = [[7, '선장'], [8, '아내'], [9, '두 살 딸']];
        lab.forEach(([i, s], j) => { const w = new T.Vector3(); crew[i].getWorldPosition(w); w.y += i === 9 ? 1.3 : 2.1; A.label(ctx, A.proj(seaCam, w), s, M.seg(lt, A.at('girl') - 1.2 + j * 0.35, A.at('girl') - 0.8 + j * 0.35), { dy: -70 - j * 40, color: j === 2 ? '#ff4848' : '#ffd23f', size: 40 }); });
      } };
    },
    boat(lt, b, t) {                               // 뒤 갑판: 비어 있는 보트걸이 · 끊긴 밧줄 → '사라져'
      resetShip(); oceanAt(t); shipAt(t);
      A.camKeys(seaCam, lt, [[0, [-3, 9, 14], [-10, 3.4, 3], 44], [b.t1 - b.t0, [-5.5, 7, 11], [-10, 3.4, 3], 40]]);
      return { scene: sea, cam: seaCam, hud: (ctx) => {
        const w = new T.Vector3(-10, 2.5, 3.2); ship.localToWorld(w);
        const p = A.proj(seaCam, w);
        if (p) { const k = M.seg(lt, 0.4, 1.0); ctx.save(); ctx.setLineDash([16, 12]); ctx.strokeStyle = `rgba(255,80,80,${k})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(p.x, p.y, 220, 70, 0, 0, Math.PI * 2 * k); ctx.stroke(); ctx.restore(); }
        A.stamp(ctx, '구명보트 없음', 540, 700, lt - A.at('gone'), { size: 90 });
      } };
    },
    barrels(lt, b, t) {                            // 창고: 술통 1,701개 → 9개가 빨갛게
      lanterns.forEach((l, i) => (l.intensity = 2.4 + Math.sin(t * 7 + i * 2) * 0.25));
      redM.emissiveIntensity = M.seg(lt, A.at('nine') - 0.1, A.at('nine') + 0.4) * (0.8 + Math.sin(t * 6) * 0.2);
      reds.visible = lt > A.at('nine') - 0.1;
      A.camKeys(holdCam, lt, [[0, [-9, 4.6, 9], [0, 1.5, 0], 50], [A.at('nine'), [-3, 5.6, 6], [1.5, 2, -1], 48], [b.t1 - b.t0, [-1, 5.2, 4.2], [2, 2, -1.5], 44]]);
      return { scene: hold, cam: holdCam, chip: '3D 재구성 · 통 배치는 상상', hud: (ctx) => {
        A.slam(ctx, A.num(A.roll(0, 1701, lt - A.at('all') + 0.6, 0.9)) + '통', 540, 640, lt - A.at('all') + 0.6, { size: 150 });
        A.stamp(ctx, '빈 통 9개', 540, 830, lt - A.at('nine'), { size: 92 });
      } };
    },
    oak(lt, b, t) {                                // 붉은 참나무 통에서 새는 술
      dropsAt(t); puddle.scale.setScalar(0.8 + M.seg(lt, 0, 4) * 0.8);
      A.camKeys(cmpCam, lt, [[0, [0, 3.4, 9.5], [0, 2.0, 0], 40], [b.t1 - b.t0, [-0.6, 2.8, 7.6], [-0.4, 1.9, 0], 38]]);
      return { scene: cmp, cam: cmpCam, hud: (ctx) => {
        A.label(ctx, A.proj(cmpCam, [-1.3, 2.9, 0]), '*붉은 참나무* · 잘 샘', M.seg(lt, A.at('red') - 0.2, A.at('red') + 0.3), { dy: -60, color: '#ff4848', size: 42 });
        A.label(ctx, A.proj(cmpCam, [1.3, 2.9, 0]), '흰 참나무', M.seg(lt, A.at('red') + 0.3, A.at('red') + 0.8), { dy: -60, size: 42 });
      } };
    },
    theory(lt, b, t) {                             // 추측: 술 냄새(김) → 보트로 피함 → 밧줄이 끊어지고 배는 떠나감
      resetShip(); oceanAt(t);
      const sx = lt * 2.2; shipAt(t, sx, 0, 0.25);
      fumesAt(t, M.seg(lt, A.at('fear') - 0.5, A.at('fear') + 0.4) * (1 - M.seg(lt, A.at('snap'), A.at('snap') + 1.5)));
      const snap = lt - A.at('snap');
      const stern = new T.Vector3(-16, 1.2, 0); ship.localToWorld(stern);
      const bx = snap < 0 ? stern.x - 14 : stern.x - 14 - snap * snap * 1.5 - snap * 2.2, bz = stern.z + (snap > 0 ? snap * 1.2 : 0);
      boat.visible = lt > A.at('fear'); boat.position.set(bx, wave(bx, bz, t) + 0.25, bz); boat.rotation.set(0, 0.25 + Math.max(0, snap) * 0.3, wave(bx, bz, t + 0.5) * 0.05);
      const bf = new T.Vector3(bx + 3.3, boat.position.y + 0.5, bz);
      rope.visible = boat.visible && snap < 0.05;
      if (rope.visible) { const mid = stern.clone().add(bf).multiplyScalar(0.5); rope.position.copy(mid); rope.scale.y = stern.distanceTo(bf); rope.lookAt(bf); rope.rotateX(Math.PI / 2); }
      A.camKeys(seaCam, lt, [[0, [sx - 6, 13, 62], [sx - 14, 4, 0], 48], [b.t1 - b.t0, [sx - 16, 11, 64], [sx - 24, 3, 0], 50]]);
      return { scene: sea, cam: seaCam, chip: '추측 재구성', hud: (ctx) => {
        A.text(ctx, '술 냄새 → 폭발할까 겁이 나', 540, 640, { size: 52, alpha: M.seg(lt, A.at('fear'), A.at('fear') + 0.3) * (1 - M.seg(lt, A.at('snap') - 0.2, A.at('snap'))) });
        A.stamp(ctx, '밧줄이 끊어졌다면?', 540, 680, snap, { size: 80, rot: -0.05 });
        A.chip(ctx, '유력한 추측일 뿐', 1036, 1270);
      } };
    },
    ending(lt, b, t) {                             // 홀로 떠가는 배 → 안개 속으로, 댓글 A/B
      resetShip(); oceanAt(t); shipAt(t, lt * 1.2, 0, 0.25);
      A.camKeys(seaCam, lt, [[0, [44, 9, 46], [0, 7, 0], 44], [b.t1 - b.t0, [70, 16, 84], [4, 7, 0], 46]]);
      return { scene: sea, cam: seaCam, hud: (ctx) => { A.slam(ctx, '돌아온 사람 0명', 540, 640, lt - 0.2, { size: 120 }); A.stamp(ctx, '미제', 540, 860, lt - A.at('end'), { size: 130 }); } };
    },
  };
  return { shot: (name, lt, b, t) => shots[name](lt, b, t) };
});
