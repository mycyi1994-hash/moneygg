// 3D 미제사건 2편: 가드너 미술관 도난 — '3D 공간 재구성' (밤의 전시실·금빛 액자·손전등) + 실제 명화(퍼블릭 도메인)를 2.5D 로 입체화.
// 단위 1 = 1m. 전시실: 가로 14 (x -7~7) · 깊이 18 (z -9~9) · 높이 6. 렘브란트는 왼쪽 벽(x=-7), 페르메이르는 안쪽 벽(z=-9).
M.M3D.ep('gardner', (A) => {
  const T = A.THREE;
  const N = A.noise2(3);

  // ---------------------------------------------------------------- 재질
  const damask = A.canvasTex(512, 512, (g, w, h) => {
    g.fillStyle = '#1d2a22'; g.fillRect(0, 0, w, h);
    g.strokeStyle = 'rgba(160,140,80,0.22)'; g.lineWidth = 3;
    for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) {
      const cx = x * 128 + (y % 2) * 64 + 32, cy = y * 128 + 64;
      g.beginPath(); g.ellipse(cx, cy, 26, 44, 0, 0, 6.3); g.stroke();
      g.beginPath(); g.moveTo(cx, cy - 44); g.bezierCurveTo(cx + 30, cy - 20, cx - 30, cy + 20, cx, cy + 44); g.stroke();
    }
  });
  damask.wrapS = damask.wrapT = T.RepeatWrapping; damask.repeat.set(5, 2.4);
  const planks = A.canvasTex(512, 512, (g, w, h) => {
    const r = M.rng(5);
    for (let i = 0; i < 8; i++) { const c = 60 + r() * 25; g.fillStyle = `rgb(${c + 30},${c + 12},${c - 10})`; g.fillRect(0, i * 64, w, 64); g.fillStyle = 'rgba(0,0,0,0.5)'; g.fillRect(0, i * 64, w, 3); g.fillRect(r() * w, i * 64, 3, 64); }
    for (let i = 0; i < 300; i++) { g.fillStyle = `rgba(30,18,8,${r() * 0.15})`; g.fillRect(r() * w, r() * h, 40 + r() * 80, 1.5); }
  });
  planks.wrapS = planks.wrapT = T.RepeatWrapping; planks.repeat.set(4, 6);
  const gold = new T.MeshStandardMaterial({ color: 0xb8892f, metalness: 0.9, roughness: 0.32 });
  const backing = new T.MeshStandardMaterial({ color: 0x24302a, roughness: 1, map: damask });

  // ---------------------------------------------------------------- 전시실
  const room = new T.Scene();
  room.background = new T.Color(0x020304);
  room.fog = new T.FogExp2(0x05070a, 0.035);
  const amb = new T.HemisphereLight(0x48607e, 0x0d0a08, 0.55); room.add(amb);
  const moon = new T.DirectionalLight(0x8fa8d8, 0.7); moon.position.set(6, 8, 6); room.add(moon);
  const wallM = new T.MeshStandardMaterial({ map: damask, roughness: 0.95 });
  const addBox = (sc, w, h, d, mat, x, y, z) => { const m = new T.Mesh(new T.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.receiveShadow = true; sc.add(m); return m; };
  const floor = new T.Mesh(new T.PlaneGeometry(14, 18), new T.MeshStandardMaterial({ map: planks, roughness: 0.55, metalness: 0.1 }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; room.add(floor);
  addBox(room, 0.2, 6, 18, wallM, -7.1, 3, 0); addBox(room, 0.2, 6, 18, wallM, 7.1, 3, 0); addBox(room, 14, 6, 0.2, wallM, 0, 3, -9.1); addBox(room, 14, 6, 0.2, wallM, 0, 3, 9.1);
  addBox(room, 14.4, 0.3, 18.4, new T.MeshStandardMaterial({ color: 0x1a1410 }), 0, 6.1, 0);
  for (let i = -3; i <= 3; i++) addBox(room, 14, 0.35, 0.35, new T.MeshStandardMaterial({ color: 0x2c2016 }), 0, 5.8, i * 2.6);
  // 창문 (달빛)
  [-4, 0, 4].forEach((z) => { const w = new T.Mesh(new T.PlaneGeometry(1.6, 2.8), new T.MeshBasicMaterial({ color: 0x2d4566, toneMapped: false })); w.position.set(7.0, 3.4, z); w.rotation.y = -Math.PI / 2; room.add(w); });
  // 비상구 등 (초록 빛)
  const exitL = new T.PointLight(0x3cff8a, 0.6, 8, 2); exitL.position.set(0, 5, 8.6); room.add(exitL);
  addBox(room, 0.8, 0.3, 0.05, new T.MeshBasicMaterial({ color: 0x2cff7a, toneMapped: false }), 0, 5.2, 8.95);
  // 의자 · 진열장
  addBox(room, 1.6, 0.9, 0.8, new T.MeshStandardMaterial({ color: 0x3a2618, roughness: 0.6 }), -2.5, 0.45, 2);
  addBox(room, 1.2, 1.2, 1.2, new T.MeshStandardMaterial({ color: 0x2a1c12, roughness: 0.5 }), 3.5, 0.6, -4);

  // 액자: (가로 w, 세로 h) 그림 칸, 두께 t. 반환 group (그림 판은 userData.art)
  function frame(w, h, t = 0.16) {
    const g = new T.Group();
    [[w + 2 * t, t, 0, (h + t) / 2], [w + 2 * t, t, 0, -(h + t) / 2], [t, h, -(w + t) / 2, 0], [t, h, (w + t) / 2, 0]].forEach(([fw, fh, x, y]) => {
      const m = new T.Mesh(new T.BoxGeometry(fw, fh, 0.12), gold); m.position.set(x, y, 0.06); m.castShadow = true; g.add(m);
      const m2 = new T.Mesh(new T.BoxGeometry(fw * 0.98, fh * 0.45, 0.16), gold); m2.position.set(x, y, 0.1); g.add(m2);
    });
    const back = new T.Mesh(new T.PlaneGeometry(w, h), backing); back.position.z = 0.01; g.add(back);
    return g;
  }
  const hang = (g, x, y, z, ry) => { g.position.set(x, y, z); g.rotation.y = ry; room.add(g); return g; };
  // 깊이 지도 (그림 입체화): 1 = 앞으로 튀어나옴
  const stormDepth = (u, v) => {
    const boat = Math.exp(-(((u - 0.3) / 0.24) ** 2 + ((v - 0.58) / 0.2) ** 2));
    const wave = M.clamp((v - 0.62) / 0.38) * 0.7, mast = Math.exp(-(((u - 0.27) / 0.08) ** 2)) * M.clamp((0.6 - v) / 0.5) * 0.5;
    return Math.max(boat, wave, mast) + N(u * 8, v * 8, 3) * 0.12;
  };
  const concertDepth = (u, v) => {
    const people = Math.exp(-(((u - 0.55) / 0.22) ** 2 + ((v - 0.55) / 0.25) ** 2));
    const floorD = M.clamp((v - 0.7) / 0.3) * 0.8, back = v < 0.35 ? 0 : 0.1;
    return Math.max(people, floorD, back);
  };
  const STORM = { w: 1.28 * 1.35, img: A.tex.storm }, CONC = { w: 0.65 * 2.0, img: A.tex.concert };
  const stH = STORM.w * STORM.img.height / STORM.img.width, coH = CONC.w * CONC.img.height / CONC.img.width;
  const fStorm = hang(frame(STORM.w, stH), -6.95, 3.0, -1.5, Math.PI / 2);
  const fConc = hang(frame(CONC.w, coH), 1.6, 2.7, -8.95, 0);
  const artStorm = A.relief(STORM.img, STORM.w, stormDepth, 0.22); artStorm.position.z = 0.04; fStorm.add(artStorm);
  const artConc = A.relief(CONC.img, CONC.w, concertDepth, 0.12); artConc.position.z = 0.04; fConc.add(artConc);
  // 다른 빈 액자들 (도난당한 13점 중 나머지 자리 — 그림은 지어내지 않고 빈 칸으로)
  const others = [[-6.95, 3.1, 3.4, Math.PI / 2, 1.1, 1.4], [-6.95, 2.6, -5.6, Math.PI / 2, 0.8, 1.0], [-2.4, 3.0, -8.95, 0, 1.0, 1.3], [5.0, 3.2, -8.95, 0, 0.9, 1.1], [6.95, 3.0, -6.6, -Math.PI / 2, 1.0, 0.8]]
    .map(([x, y, z, r, w, h]) => hang(frame(w, h), x, y, z, r));
  // 그림 비추는 작은 조명 (각 액자 위)
  const spots = [[fStorm, 1], [fConc, 1], ...others.map((f) => [f, 0.5])].map(([f, k]) => {
    const s = new T.SpotLight(0xffd8a0, 2.2 * k, 7, 0.55, 0.6, 1.5);
    const wp = new T.Vector3(); f.getWorldPosition(wp);
    const n = new T.Vector3(0, 0, 1).applyQuaternion(f.quaternion);
    s.position.copy(wp).add(n.clone().multiplyScalar(1.6)).add(new T.Vector3(0, 2.2, 0)); s.target.position.copy(wp);
    room.add(s); room.add(s.target); return s;
  });
  // 도둑의 손전등
  const torch = new T.SpotLight(0xfff4d6, 5, 16, 0.28, 0.5, 1.2); room.add(torch); room.add(torch.target);
  const torchCone = new T.Mesh(new T.ConeGeometry(1.1, 6, 24, 1, true), new T.MeshBasicMaterial({ color: 0xfff1c9, transparent: true, opacity: 0.06, blending: T.AdditiveBlending, depthWrite: false, side: T.DoubleSide, toneMapped: false }));
  torchCone.geometry.translate(0, -3, 0); room.add(torchCone);
  const thief = A.person({ coat: 0x1b2440, cap: 0x1b2440, legs: 0x141a2c }); thief.scale.setScalar(1.1); room.add(thief);
  // 칼자국 (빨간 빛 선이 그림 가장자리를 따라 그려짐) — 렘브란트 액자 위
  const cutPts = []; { const w = STORM.w / 2 - 0.05, h = stH / 2 - 0.05; [[-w, h], [w, h], [w, -h], [-w, -h], [-w, h]].forEach(([x, y]) => cutPts.push([x, y, 0.3])); }
  const cutLine = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color: 0xff3b3b, toneMapped: false }));
  fStorm.add(cutLine);
  const cutAt = (k) => {
    const L = cutPts.length - 1, n = Math.max(2, Math.ceil(k * L * 20)), pts = [];
    for (let i = 0; i <= n; i++) { const f = Math.min(k * L, (i / n) * k * L), j = Math.min(L - 1, Math.floor(f)), u = f - j; const a = cutPts[j], b = cutPts[j + 1]; pts.push(new T.Vector3(M.lerp(a[0], b[0], u), M.lerp(a[1], b[1], u), 0.3)); }
    cutLine.geometry.dispose(); cutLine.geometry = new T.TubeGeometry(new T.CatmullRomCurve3(pts, false, 'catmullrom', 0), Math.max(8, n * 2), 0.025, 6, false);
    cutLine.visible = k > 0.01;
  };
  // 먼지 입자
  const dustN = 700, dpos = new Float32Array(dustN * 3), dr = M.rng(31), dbase = [];
  for (let i = 0; i < dustN; i++) dbase.push([(dr() - 0.5) * 14, dr() * 6, (dr() - 0.5) * 18, dr() * 6]);
  const dg = new T.BufferGeometry(); dg.setAttribute('position', new T.BufferAttribute(dpos, 3));
  const dust = new T.Points(dg, new T.PointsMaterial({ color: 0xffe6b0, size: 2, sizeAttenuation: false, transparent: true, opacity: 0.35, depthWrite: false, blending: T.AdditiveBlending }));
  room.add(dust);
  const dustAt = (t) => { dbase.forEach(([x, y, z, p], i) => dpos.set([x + Math.sin(t * 0.3 + p) * 0.3, (y + t * 0.05) % 6, z + Math.cos(t * 0.2 + p) * 0.3], i * 3)); dg.attributes.position.needsUpdate = true; };
  const roomCam = A.camera(46, 0.05, 80);
  // 그림 상태: k = 1 걸려 있음 → 0 사라짐 (앞으로 살짝 떠오르며 투명해짐)
  const artState = (art, k) => { art.visible = k > 0.01; art.material.transparent = k < 1; art.material.opacity = k; art.position.z = 0.04 + (1 - k) * 0.35; };
  function setTorch(t, aim, from) { torch.position.set(...from); torch.target.position.set(...aim); torchCone.position.copy(torch.position); torchCone.lookAt(torch.target.position); torchCone.rotateX(-Math.PI / 2); }

  // ---------------------------------------------------------------- 바깥 (1990.3.18 새벽, 보스턴)
  const street = new T.Scene(); street.background = new T.Color(0x03050a); street.fog = new T.FogExp2(0x060a12, 0.03);
  street.add(new T.HemisphereLight(0x3f5478, 0x0a0806, 0.5));
  const lampL = new T.PointLight(0xffb867, 3, 22, 1.6); lampL.position.set(-6, 5.5, 4); street.add(lampL);
  const facadeTex = A.canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#5c4a3d'; g.fillRect(0, 0, w, h); const r = M.rng(2); for (let y = 0; y < h; y += 16) for (let x = (y / 16) % 2 * 16; x < w; x += 32) { g.fillStyle = `rgba(${70 + r() * 30},${50 + r() * 20},${40 + r() * 15},0.9)`; g.fillRect(x, y, 30, 14); } });
  facadeTex.wrapS = facadeTex.wrapT = T.RepeatWrapping; facadeTex.repeat.set(4, 2);
  const facade = new T.Mesh(new T.BoxGeometry(30, 14, 1), new T.MeshStandardMaterial({ map: facadeTex, roughness: 0.9 })); facade.position.set(0, 7, -2); street.add(facade);
  for (let r = 0; r < 2; r++) for (let c = 0; c < 6; c++) { if (r === 0 && (c === 2 || c === 3)) continue; const w = new T.Mesh(new T.PlaneGeometry(1.4, 2.2), new T.MeshStandardMaterial({ color: 0x0c1220, roughness: 0.2, metalness: 0.6 })); w.position.set(-11 + c * 4.4, 3.5 + r * 5, -1.45); street.add(w); }
  const door = new T.Mesh(new T.BoxGeometry(2.2, 3.4, 0.2), new T.MeshStandardMaterial({ color: 0x2a1a10, roughness: 0.6 })); door.position.set(0, 1.7, -1.4); street.add(door);
  const doorLight = new T.PointLight(0xffd9a0, 1.2, 8, 2); doorLight.position.set(0, 4, 0.5); street.add(doorLight);
  const road = new T.Mesh(new T.PlaneGeometry(80, 60), new T.MeshStandardMaterial({ color: 0x101215, roughness: 0.25, metalness: 0.5 })); road.rotation.x = -Math.PI / 2; road.position.z = 20; street.add(road);
  const walk = new T.Mesh(new T.BoxGeometry(80, 0.2, 4), new T.MeshStandardMaterial({ color: 0x1e1e20, roughness: 0.9 })); walk.position.set(0, 0.1, 0.5); street.add(walk);
  // 경찰차 (빨강·파랑 번쩍)
  const car = new T.Group(); car.position.set(6, 0, 6); car.rotation.y = -0.3; street.add(car);
  const body = new T.Mesh(new T.BoxGeometry(4.6, 0.9, 1.9), new T.MeshStandardMaterial({ color: 0x1b2a4a, metalness: 0.6, roughness: 0.3 })); body.position.y = 0.75; car.add(body);
  const cab = new T.Mesh(new T.BoxGeometry(2.4, 0.7, 1.7), new T.MeshStandardMaterial({ color: 0x0b0f18, metalness: 0.8, roughness: 0.15 })); cab.position.set(-0.2, 1.5, 0); car.add(cab);
  [[-1.5, 0.95], [1.5, 0.95], [-1.5, -0.95], [1.5, -0.95]].forEach(([x, z]) => { const w = new T.Mesh(new T.CylinderGeometry(0.38, 0.38, 0.3, 16), new T.MeshStandardMaterial({ color: 0x080808 })); w.rotation.x = Math.PI / 2; w.position.set(x, 0.38, z); car.add(w); });
  const bulbR = new T.Mesh(new T.BoxGeometry(0.5, 0.18, 0.4), new T.MeshBasicMaterial({ color: 0xff2020, toneMapped: false })); bulbR.position.set(-0.2, 1.95, 0.35); car.add(bulbR);
  const bulbB = new T.Mesh(new T.BoxGeometry(0.5, 0.18, 0.4), new T.MeshBasicMaterial({ color: 0x2050ff, toneMapped: false })); bulbB.position.set(-0.2, 1.95, -0.35); car.add(bulbB);
  const flR = new T.PointLight(0xff2020, 0, 18, 1.5); flR.position.set(6, 2.4, 6.4); street.add(flR);
  const flB = new T.PointLight(0x2050ff, 0, 18, 1.5); flB.position.set(6, 2.4, 5.6); street.add(flB);
  const cops = [-0.7, 0.7].map((x) => { const p = A.person({ coat: 0x0c1322, cap: 0x0c1322, legs: 0x080c16 }); p.position.set(x, 0.2, 0.2); p.rotation.y = Math.PI; street.add(p); return p; });
  const sRain = A.rain(1500, [-20, 20, 0, 14, -2, 22], 26, 0.9, 0x8fa4bd, 0.28); street.add(sRain);
  const strCam = A.camera(44, 0.1, 200);
  const flash = (t) => { const p = (t * 2.6) % 1; flR.intensity = p < 0.5 ? 6 : 0; flB.intensity = p >= 0.5 ? 6 : 0; bulbR.visible = p < 0.5; bulbB.visible = p >= 0.5; };

  // ---------------------------------------------------------------- 경비실 · 지하실
  const desk = new T.Scene(); desk.background = new T.Color(0x030405); desk.fog = new T.FogExp2(0x05070a, 0.05);
  desk.add(new T.HemisphereLight(0x3d4f6e, 0x0a0806, 0.5));
  const monL = new T.PointLight(0x7fb0ff, 2.5, 8, 2); monL.position.set(0, 1.6, 0.4); desk.add(monL);
  addBox(desk, 3.4, 1.0, 1.2, new T.MeshStandardMaterial({ color: 0x3b2a1c, roughness: 0.6 }), 0, 0.5, 0);
  addBox(desk, 0.9, 0.7, 0.6, new T.MeshStandardMaterial({ color: 0x202226 }), -0.6, 1.35, -0.2);
  addBox(desk, 0.8, 0.6, 0.05, new T.MeshBasicMaterial({ color: 0x5f8fd8, toneMapped: false }), -0.6, 1.38, 0.11);
  addBox(desk, 12, 6, 0.2, new T.MeshStandardMaterial({ color: 0x3a3630, roughness: 1 }), 0, 3, -3);
  const dfloor = new T.Mesh(new T.PlaneGeometry(30, 30), new T.MeshStandardMaterial({ color: 0x2a2622, roughness: 0.7 })); dfloor.rotation.x = -Math.PI / 2; desk.add(dfloor);
  const guard = A.person({ coat: 0x5a5f66, legs: 0x2a2d33 }); guard.position.set(0.6, 0, -0.9); desk.add(guard);
  const dCops = [-0.6, 0.6].map((x) => { const p = A.person({ coat: 0x16213b, cap: 0x16213b, legs: 0x101828 }); p.position.set(x + 0.4, 0, 3.4); p.rotation.y = Math.PI; desk.add(p); return p; });
  const dCam = A.camera(44, 0.05, 80);
  const base = new T.Scene(); base.background = new T.Color(0x020202); base.fog = new T.FogExp2(0x040404, 0.08);
  const bulb = new T.PointLight(0xffc477, 1.3, 9, 1.8); base.add(bulb);
  const bulbM = new T.Mesh(new T.SphereGeometry(0.08, 10, 10), new T.MeshBasicMaterial({ color: 0xffe2a8, toneMapped: false })); base.add(bulbM);
  base.add(new T.AmbientLight(0x1a1a20, 0.6));
  const bfloor = new T.Mesh(new T.PlaneGeometry(20, 20), new T.MeshStandardMaterial({ color: 0x2a2a28, roughness: 0.9 })); bfloor.rotation.x = -Math.PI / 2; base.add(bfloor);
  addBox(base, 12, 5, 0.3, new T.MeshStandardMaterial({ color: 0x3b3833, roughness: 1 }), 0, 2.5, -2.5);
  for (let i = 0; i < 3; i++) { const p = new T.Mesh(new T.CylinderGeometry(0.08, 0.08, 12, 10), new T.MeshStandardMaterial({ color: 0x4a4038, metalness: 0.6, roughness: 0.4 })); p.rotation.z = Math.PI / 2; p.position.set(0, 3.6 + i * 0.3, -2.2); base.add(p); }
  [-0.9, 0.9].forEach((x) => {
    addBox(base, 0.55, 0.06, 0.55, new T.MeshStandardMaterial({ color: 0x3a2a1a }), x, 0.5, -1.4);
    addBox(base, 0.55, 0.7, 0.06, new T.MeshStandardMaterial({ color: 0x3a2a1a }), x, 0.85, -1.67);
    const g = A.person({ coat: 0x5a5f66, legs: 0x2a2d33 }); g.position.set(x, 0.15, -1.4); g.scale.set(1, 0.85, 1); base.add(g);
    for (let k = 0; k < 3; k++) { const tape = new T.Mesh(new T.TorusGeometry(0.27, 0.035, 6, 20), new T.MeshStandardMaterial({ color: 0x8a8d90, roughness: 0.5, metalness: 0.3 })); tape.rotation.x = Math.PI / 2; tape.position.set(x, 0.75 + k * 0.22, -1.4); base.add(tape); }
  });
  const bCam = A.camera(42, 0.05, 50);

  // ---------------------------------------------------------------- 장면들
  const dl = (s, ctx, at = 0) => A.dateline(ctx, s, A.lt - at);
  const reset = () => { artState(artStorm, 1); artState(artConc, 1); cutLine.visible = false; artStorm.rotation.x = 0; artStorm.position.y = 0; thief.visible = false; torch.intensity = 0; torchCone.visible = false; };
  const shots = {
    vanish(lt, b, t) {                             // 0초: 밤의 전시실 → '5억 달러' 쾅, 그림이 사라지고 빈 액자만
      reset(); dustAt(t);
      const g = M.seg(lt, A.at('gone') - 0.3, A.at('gone') + 0.6);
      artState(artStorm, 1 - g); artState(artConc, 1 - M.seg(lt, A.at('gone') - 0.1, A.at('gone') + 0.8));
      torch.intensity = 5; torchCone.visible = true;
      setTorch(t, [-6.9, 3 + Math.sin(t * 2) * 0.4, -1.5 + Math.sin(t * 1.3) * 0.8], [-2, 2.2, 1.5]);
      A.camKeys(roomCam, lt, [[0, [-3.3, 2.9, 1.0], [-6.9, 3.0, -1.5], 46], [A.at('gone') + 0.8, [-2.0, 2.8, 2.6], [-6.4, 2.9, -2.0], 48], [b.t1 - b.t0, [1.5, 2.6, 5.0], [-5, 2.8, -2.5], 50]]);
      return { scene: room, cam: roomCam, hud: (ctx) => { A.slam(ctx, '5억 달러', 540, 640, lt - 0.05, { size: 180, color: '#ffd23f' }); A.slam(ctx, '81분', 540, 790, lt - 0.45, { size: 110 }); } };
    },
    empty(lt, b, t) {                              // 지금도 걸려 있는 빈 액자 (렘브란트 자리)
      reset(); dustAt(t); artState(artStorm, 0); artState(artConc, 0);
      A.camKeys(roomCam, lt, [[0, [-3.2, 2.8, 1.2], [-7, 3, -1.5], 46], [b.t1 - b.t0, [-4.6, 3.0, -0.4], [-7, 3, -1.5], 42]]);
      return { scene: room, cam: roomCam, exposure: 1.1, chip: '3D 재구성 · 지금도 빈 액자', hud: (ctx) => {
        A.label(ctx, A.proj(roomCam, [-6.9, 3.0 - stH / 2 - 0.3, -1.5]), '렘브란트 · 1633', M.seg(lt, 0.4, 0.9), { dy: 140, color: '#ffd23f', size: 40 });
        A.stamp(ctx, '빈 액자', 760, 700, lt - A.at('frame'), { size: 96 });
      } };
    },
    door(lt, b, t) {                               // 미술관 앞: 경찰차 불빛 · 경찰복 두 사람이 문을 두드림
      flash(t); sRain.update(t);
      cops.forEach((c, k) => { c.position.z = 0.2 + Math.max(0, 2 - lt * 0.8) * (k ? 1 : 1.2); });
      const kn = lt - A.at('knock'); doorLight.intensity = 1.2 + (kn > 0 && kn < 0.6 ? Math.abs(Math.sin(kn * 30)) * 0.8 : 0);
      A.camKeys(strCam, lt, [[0, [9, 3.2, 16], [0, 2, 0], 46], [b.t1 - b.t0, [4.5, 2.2, 7.5], [0, 1.8, -0.5], 40]]);
      return { scene: street, cam: strCam, exposure: 0.7, hud: (ctx) => {
        dl('1990.3.18 새벽 1시 24분 · 보스턴', ctx, 0.2);
        A.label(ctx, A.proj(strCam, [0, 2.0, 0.2]), '경찰복 차림 2명', M.seg(lt, A.at('cops') - 0.2, A.at('cops') + 0.3), { dy: -260, color: '#ff4848' });
      } };
    },
    guard(lt, b, t) {                              // 경비실: 문을 열어 줌 → 수갑
      dCops.forEach((c, k) => { c.position.z = M.lerp(3.4, 0.9, M.ease.inOutCubic(M.seg(lt, A.at('open'), A.at('open') + 1.2))); });
      guard.rotation.y = M.lerp(0, Math.PI, M.seg(lt, A.at('cuff') - 0.2, A.at('cuff') + 0.3));
      monL.intensity = 2.5 + Math.sin(t * 40) * 0.15;
      A.camKeys(dCam, lt, [[0, [3.2, 2.4, 4.2], [0, 1.2, 0.6], 44], [b.t1 - b.t0, [2.0, 1.9, 2.8], [0.2, 1.3, 0.2], 40]]);
      return { scene: desk, cam: dCam, hud: (ctx) => {
        A.slam(ctx, '"신고가 들어왔다"', 540, 640, lt - 0.05, { size: 88, out: 1.6 });
        A.stamp(ctx, '수갑', 740, 820, lt - A.at('cuff'), { size: 110 });
      } };
    },
    basement(lt, b, t) {                           // 지하실: 흔들리는 전구 아래 묶인 경비원 둘
      const sw = Math.sin(t * 2.2) * 0.35;
      bulb.position.set(Math.sin(sw) * 1.2, 2.9 - (1 - Math.cos(sw)) * 1.2, -0.6); bulbM.position.copy(bulb.position);
      A.camKeys(bCam, lt, [[0, [0, 1.8, 3.4], [0, 0.9, -1.4], 46], [b.t1 - b.t0, [0.3, 1.4, 2.2], [0, 0.9, -1.4], 40]]);
      return { scene: base, cam: bCam, exposure: 0.8, hud: (ctx) => { dl('지하실 · 아침까지', ctx, 0.3); A.stamp(ctx, '묶인 채', 540, 700, lt - A.at('tied'), { size: 96 }); } };
    },
    cut(lt, b, t) {                                // 렘브란트 '갈릴리 바다의 폭풍' — 그림 입체화 + 칼자국이 가장자리를 따라감
      reset(); dustAt(t); thief.visible = false;
      cutAt(M.seg(lt, A.at('knife') - 0.2, A.at('knife') + 1.4));
      const off = M.ease.inCubic(M.seg(lt, A.at('knife') + 1.5, A.at('knife') + 2.4));
      artStorm.position.z = 0.04 + off * 1.2; artStorm.position.y = -off * 0.6; artStorm.rotation.x = -off * 0.5;
      artStorm.material.transparent = off > 0; artStorm.material.opacity = 1 - off * 0.8;
      const yaw = Math.sin(lt * 0.5) * 0.35;
      const cx = -6.95 + 2.6 * Math.cos(yaw), cz = -1.5 + 2.6 * Math.sin(yaw) * 0.9;
      A.camKeys(roomCam, lt, [[0, [-3.6, 3.1, -0.6], [-6.95, 3.0, -1.5], 42], [A.at('knife'), [cx, 3.0, cz], [-6.95, 3.0, -1.5], 38], [b.t1 - b.t0, [-4.6, 2.9, -2.2], [-6.95, 2.9, -1.5], 36]]);
      return { scene: room, cam: roomCam, exposure: 1.15, chip: '그림: 렘브란트 1633 (퍼블릭 도메인)', hud: (ctx) => {
        A.text(ctx, '갈릴리 바다의 폭풍', 540, 1270, { size: 52, alpha: M.seg(lt, A.at('sea') - 0.2, A.at('sea') + 0.3), font: (s) => A.serifF(800, s) });
        A.stamp(ctx, '칼로 오려 냄', 720, 700, lt - A.at('knife') - 0.4, { size: 84 });
      } };
    },
    concert(lt, b, t) {                            // 페르메이르 '합주' → '13점'
      reset(); dustAt(t); artState(artStorm, 0);
      artState(artConc, 1 - M.seg(lt, A.at('n') - 0.2, A.at('n') + 0.6));
      A.camKeys(roomCam, lt, [[0, [1.0, 2.6, -5.2], [1.6, 2.7, -9], 44], [b.t1 - b.t0, [1.5, 2.7, -6.8], [1.6, 2.7, -9], 40]]);
      return { scene: room, cam: roomCam, exposure: 1.1, chip: '그림: 페르메이르 (퍼블릭 도메인)', hud: (ctx) => {
        A.text(ctx, '페르메이르 · 합주', 540, 1270, { size: 52, alpha: M.seg(lt, A.at('vermeer') - 0.2, A.at('vermeer') + 0.3), font: (s) => A.serifF(800, s) });
        A.slam(ctx, '모두 13점', 540, 680, lt - A.at('n'), { size: 150, color: '#ffd23f' });
      } };
    },
    reward(lt, b, t) {                             // 빈 전시실 + 현상금 1,000만 달러 → 돌아온 그림 0
      reset(); dustAt(t); artState(artStorm, 0); artState(artConc, 0);
      A.camKeys(roomCam, lt, [[0, [5.8, 4.4, 8.2], [-2, 2.4, -3], 54], [b.t1 - b.t0, [4.8, 3.6, 6.6], [-2.5, 2.6, -4], 50]]);
      return { scene: room, cam: roomCam, hud: (ctx) => {
        A.slam(ctx, '$10,000,000', 540, 650, lt - A.at('money'), { size: 140, color: '#ffd23f' });
        A.text(ctx, '현상금', 540, 520, { size: 54, alpha: M.seg(lt - A.at('money'), 0.1, 0.3) });
        A.stamp(ctx, '돌아온 그림 0 / 13', 540, 860, lt - A.at('zero'), { size: 80 });
      } };
    },
    will(lt, b, t) {                               // 설립자의 뜻 → 빈 액자
      reset(); dustAt(t); artState(artStorm, 0); artState(artConc, 0);
      A.camKeys(roomCam, lt, [[0, [-0.8, 2.6, 1.0], [-7, 3, -1.5], 50], [b.t1 - b.t0, [-2.6, 2.9, -0.6], [-7, 3, -1.5], 44]]);
      return { scene: room, cam: roomCam, chip: '3D 재구성 · 지금도 빈 액자', hud: (ctx) => {
        const a = M.seg(lt, A.at('will') - 0.3, A.at('will') + 0.2);
        if (a > 0) {
          ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(243,239,226,0.94)'; ctx.translate(540, 700); ctx.rotate(-0.03);
          ctx.fillRect(-330, -110, 660, 200); ctx.restore();
          A.text(ctx, '"전시를 바꾸지 말 것"', 540, 708, { size: 58, color: '#2a2a2a', blur: 0, alpha: a, font: (s) => A.serifF(800, s) });
          A.text(ctx, '설립자 유언의 요지', 540, 770, { size: 34, color: '#555', blur: 0, alpha: a });
        }
        A.stamp(ctx, '빈 액자 그대로', 540, 920, lt - A.at('frames'), { size: 80 });
      } };
    },
    ending(lt, b, t) {                             // 전시실에서 물러나며 댓글 A/B
      reset(); dustAt(t); artState(artStorm, 0); artState(artConc, 0);
      torch.intensity = 3; torchCone.visible = true; setTorch(t, [Math.sin(t) * 4, 2.5, -8.9], [0, 3, 2]);
      A.camKeys(roomCam, lt, [[0, [0, 2.6, 6], [0, 2.8, -6], 50], [b.t1 - b.t0, [0, 3.2, 8.4], [0, 2.8, -6], 56]]);
      return { scene: room, cam: roomCam, hud: (ctx) => { A.slam(ctx, '행방불명 13점', 540, 640, lt - 0.2, { size: 120 }); A.stamp(ctx, '미제', 540, 860, lt - A.at('end'), { size: 130 }); } };
    },
  };
  return { shot: (name, lt, b, t) => shots[name](lt, b, t) };
});
