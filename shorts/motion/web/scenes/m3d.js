// 3D 미제사건 쇼츠 엔진 (scene 'm3d') — three.js(r128) 로 3D 장면을 그려 2D 캔버스 위에 얹고 제목·자막·HUD 를 씀.
// 화면: 위 검정(제목 2줄 y 250·340) · 가운데 3D 패널(y 400~1400, 위아래가 검정으로 스며듦) · 아래 자막 2줄(y 1490·1576).
// 에피소드: scenes/m3d_<키>.js 가 M.M3D.ep('키', (A) => ({ shot(name, lt, b, t) → {scene, cam, hud(ctx)} })) 로 등록.
// d = paper.build() 결과 + {ep, tex:{이름: 주소}} — beats[i].vis.shot 이 장면 이름, vis.at = cue 시각.
(() => {
  const W = 1080, H = 1920;
  const P = { x: 0, y: 400, w: 1080, h: 1000 };
  const EPS = {};
  let D, B, R, glc, E, grains = [];
  const tex = {};
  const RED = '#e2262f', YEL = '#ffd23f';

  const idx = (t) => { let i = 0; for (let j = 0; j < B.length; j++) if (t >= B[j].t0) i = j; return i; };
  const sm = (x) => x * x * (3 - 2 * x);

  // ------------------------------------------------------------ 3D 도우미
  const V3 = (a) => new THREE.Vector3(a[0], a[1], a[2]);
  // 카메라 키프레임: keys = [[t, [x,y,z], [lx,ly,lz], fov?]] (t = 비트 안 초). 사이는 부드럽게(sm) 이음
  function camKeys(cam, lt, keys) {
    let k = 0;
    while (k < keys.length - 1 && lt >= keys[k + 1][0]) k++;
    const a = keys[k], b = keys[Math.min(k + 1, keys.length - 1)];
    const f = b === a ? 0 : sm(M.clamp((lt - a[0]) / Math.max(1e-6, b[0] - a[0])));
    const lp = (u, v) => [0, 1, 2].map((j) => M.lerp(u[j], v[j], f));
    cam.position.set(...lp(a[1], b[1]));
    cam.lookAt(...lp(a[2], b[2]));
    const fov = M.lerp(a[3] || 45, b[3] || a[3] || 45, f);
    if (cam.fov !== fov) { cam.fov = fov; cam.updateProjectionMatrix(); }
    return cam;
  }
  function camera(fov = 45, near = 0.1, far = 3000) { return new THREE.PerspectiveCamera(fov, P.w / P.h, near, far); }
  // 3D 점 → 화면 좌표 (전체 1080×1920 기준). 카메라 뒤면 null
  function proj(cam, p) {
    const v = (p.isVector3 ? p.clone() : V3(p)).project(cam);
    if (v.z > 1) return null;
    return { x: P.x + (v.x + 1) / 2 * P.w, y: P.y + (1 - v.y) / 2 * P.h };
  }
  function canvasTex(w, h, draw) {
    const c = document.createElement('canvas'); c.width = w; c.height = h;
    draw(c.getContext('2d'), w, h);
    const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; t.anisotropy = 4;
    return t;
  }
  // 지형: size×size, seg 칸, hfn(x, z) → 높이, cfn(h, x, z) → [r,g,b] (0~1)
  function terrain(size, seg, hfn, cfn, mat = {}) {
    const g = new THREE.PlaneGeometry(size, size, seg, seg);
    g.rotateX(-Math.PI / 2);
    const pos = g.attributes.position, col = new Float32Array(pos.count * 3);
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i), z = pos.getZ(i), h = hfn(x, z);
      pos.setY(i, h);
      const c = cfn(h, x, z); col[i * 3] = c[0]; col[i * 3 + 1] = c[1]; col[i * 3 + 2] = c[2];
    }
    g.setAttribute('color', new THREE.BufferAttribute(col, 3));
    g.computeVertexNormals();
    return new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: 0.95, ...mat }));
  }
  // 값 노이즈 (결정적)
  function noise2(seed = 1) {
    const hash = (x, y) => { let h = (x * 374761393 + y * 668265263 + seed * 2147483647) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967295; };
    const n = (x, y) => {
      const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi, u = sm(xf), v = sm(yf);
      const a = hash(xi, yi), b = hash(xi + 1, yi), c = hash(xi, yi + 1), d = hash(xi + 1, yi + 1);
      return M.lerp(M.lerp(a, b, u), M.lerp(c, d, u), v);
    };
    return (x, y, oct = 4) => { let s = 0, a = 1, f = 1, tot = 0; for (let o = 0; o < oct; o++) { s += a * n(x * f, y * f); tot += a; a *= 0.5; f *= 2.03; } return s / tot; };
  }
  // 빗줄기: n개 선분, 상자 [x0,x1]×[y0,y1]×[z0,z1], 속도 sp. update(t) 로 위치 갱신 (결정적)
  function rain(n, box, sp = 60, len = 1.6, color = 0x9fb4cc, op = 0.45) {
    const r = M.rng(77), base = [];
    for (let i = 0; i < n; i++) base.push([M.lerp(box[0], box[1], r()), r(), M.lerp(box[4], box[5], r())]);
    const pos = new Float32Array(n * 6);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const obj = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color, transparent: true, opacity: op, fog: true }));
    obj.frustumCulled = false;
    obj.update = (t) => {
      const hgt = box[3] - box[2];
      base.forEach(([x, f, z], i) => {
        const y = box[3] - ((f * hgt + t * sp) % hgt);
        pos.set([x + 0.15, y, z, x - 0.05, y - len, z], i * 6);
      });
      g.attributes.position.needsUpdate = true;
    };
    return obj;
  }
  // 지폐(20달러풍 녹색) 텍스처
  function billTex() {
    return canvasTex(256, 110, (g, w, h) => {
      g.fillStyle = '#c9d3b4'; g.fillRect(0, 0, w, h);
      g.strokeStyle = '#3f5a3a'; g.lineWidth = 5; g.strokeRect(6, 6, w - 12, h - 12);
      g.fillStyle = '#6c8462'; g.beginPath(); g.ellipse(w / 2, h / 2, 34, 40, 0, 0, Math.PI * 2); g.fill();
      g.fillStyle = '#2e4a2c'; g.font = '900 38px Pretendard'; g.fillText('20', 18, 46); g.fillText('20', w - 62, h - 18);
      g.globalAlpha = 0.25; for (let i = 0; i < 40; i++) { g.fillRect(10 + i * 6, 14, 2, h - 28); }
    });
  }
  // 흩날리는 지폐 n장: center·spread 안에서 떨어지며 돎. update(t)
  function bills(n, center, spread, fall = 3, seed = 3) {
    const r = M.rng(seed), geo = new THREE.PlaneGeometry(1.0, 0.43);
    const mat = new THREE.MeshStandardMaterial({ map: tex.__bill || (tex.__bill = billTex()), side: THREE.DoubleSide, roughness: 0.8 });
    const im = new THREE.InstancedMesh(geo, mat, n);
    const ps = [];
    for (let i = 0; i < n; i++) ps.push({ x: (r() - 0.5) * spread[0], y: r() * spread[1], z: (r() - 0.5) * spread[2], a: r() * 6, b: r() * 6, s: 0.6 + r() * 0.8, w: 0.6 + r() * 1.4 });
    const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), s = new THREE.Vector3(), p = new THREE.Vector3();
    im.frustumCulled = false;
    im.update = (t, k = 1) => {
      ps.forEach((o, i) => {
        const y = center[1] + o.y - ((t * fall * o.s) % spread[1]);
        p.set(center[0] + o.x + Math.sin(t * o.w + o.a) * 0.8, y, center[2] + o.z + Math.cos(t * o.w * 0.8 + o.b) * 0.8);
        e.set(t * o.w * 2 + o.a, t * o.w + o.b, t * 1.3 * o.s); q.setFromEuler(e); s.setScalar(k * o.s);
        im.setMatrixAt(i, m.compose(p, q, s));
      });
      im.instanceMatrix.needsUpdate = true;
    };
    return im;
  }
  function stars(n = 900, rad = 900, seed = 9) {
    const r = M.rng(seed), pos = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) {
      const u = r() * Math.PI * 2, v = Math.acos(r() * 0.9);
      pos.set([Math.cos(u) * Math.sin(v) * rad, Math.cos(v) * rad, Math.sin(u) * Math.sin(v) * rad], i * 3);
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    return new THREE.Points(g, new THREE.PointsMaterial({ color: 0xcfd8ff, size: 1.6, sizeAttenuation: false, fog: false, transparent: true, opacity: 0.8 }));
  }
  // 굵은 선(관 모양) — 비행 경로·지도 선. pts = [[x,y,z]…], k = 0~1 까지만 그림 (drawRange)
  function tube(pts, rad, color, emissive = 1.0) {
    const curve = new THREE.CatmullRomCurve3(pts.map(V3));
    const segs = Math.max(20, pts.length * 12);
    const g = new THREE.TubeGeometry(curve, segs, rad, 8, false);
    const mat = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0.95, toneMapped: false });
    const m = new THREE.Mesh(g, mat);
    const total = g.index.count;
    m.k = (k) => { g.setDrawRange(0, Math.floor(total * M.clamp(k) / 6) * 6); m.visible = k > 0.001; };
    m.curve = curve;
    return m;
  }
  // 빛나는 점(핀) 스프라이트
  function glowTex(rgb = '255,220,140') {
    return canvasTex(128, 128, (g) => {
      const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
      gr.addColorStop(0, `rgba(${rgb},1)`); gr.addColorStop(0.25, `rgba(${rgb},0.65)`); gr.addColorStop(1, `rgba(${rgb},0)`);
      g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
    });
  }
  function glow(rgb, size) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(rgb), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }));
    s.scale.setScalar(size); return s;
  }
  // 그림 입체화(2.5D): 이미지 + 깊이 함수 depth(u, v) 0~1 (1 = 가까움) → 잘게 나눈 판을 앞으로 밀어냄
  function relief(img, w, depthFn, amt, seg = 220) {
    const h = w * img.height / img.width;
    const g = new THREE.PlaneGeometry(w, h, seg, Math.round(seg * h / w));
    const pos = g.attributes.position, uv = g.attributes.uv;
    for (let i = 0; i < pos.count; i++) pos.setZ(i, depthFn(uv.getX(i), 1 - uv.getY(i)) * amt);
    g.computeVertexNormals();
    const t = new THREE.Texture(img); t.needsUpdate = true; t.encoding = THREE.sRGBEncoding; t.anisotropy = 8;
    return new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: t, toneMapped: false }));
  }

  // 사람(낮은 폴리곤): o.coat 옷 · o.cap 모자 색(경찰모) · o.legs 바지 색
  function person(o = {}) {
    const g = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: o.coat || 0x1d1f24, roughness: 0.8 });
    const lm = new THREE.MeshStandardMaterial({ color: o.legs || o.coat || 0x1d1f24, roughness: 0.8 }), skin = new THREE.MeshStandardMaterial({ color: 0xc89a7a, roughness: 0.7 });
    const add = (geo, mat, x, y, z) => { const q = new THREE.Mesh(geo, mat); q.position.set(x, y, z); q.castShadow = true; g.add(q); return q; };
    add(new THREE.CylinderGeometry(0.21, 0.25, 0.75, 12), m, 0, 1.05, 0);
    add(new THREE.SphereGeometry(0.21, 12, 10), m, 0, 1.42, 0).scale.set(1.05, 0.5, 0.8);
    add(new THREE.SphereGeometry(0.13, 14, 12), skin, 0, 1.6, 0);
    add(new THREE.CylinderGeometry(0.075, 0.07, 0.72, 8), lm, -0.1, 0.36, 0); add(new THREE.CylinderGeometry(0.075, 0.07, 0.72, 8), lm, 0.1, 0.36, 0);
    add(new THREE.CylinderGeometry(0.06, 0.055, 0.62, 8), m, -0.28, 1.08, 0).rotation.z = 0.12; add(new THREE.CylinderGeometry(0.06, 0.055, 0.62, 8), m, 0.28, 1.08, 0).rotation.z = -0.12;
    if (o.cap) { add(new THREE.CylinderGeometry(0.15, 0.14, 0.09, 14), new THREE.MeshStandardMaterial({ color: o.cap }), 0, 1.72, 0); add(new THREE.CylinderGeometry(0.17, 0.17, 0.02, 14), new THREE.MeshStandardMaterial({ color: 0x111111 }), 0, 1.68, 0.04); }
    return g;
  }
  // ------------------------------------------------------------ 2D 글자·HUD
  const sansF = (w, s) => `${w} ${s}px "Pretendard", sans-serif`;
  const serifF = (w, s) => `${w} ${s}px "Myeongjo", "Pretendard", serif`;
  const titleF = (s) => `${s}px "BlackHanSans", "Pretendard", sans-serif`;
  function parse(s, base) {
    const out = [];
    String(s).split(/(\*[^*]+\*|~[^~]+~)/).forEach((p) => {
      if (!p) return;
      if (p.length > 2 && p[0] === '*' && p.endsWith('*')) out.push({ s: p.slice(1, -1), c: YEL });
      else if (p.length > 2 && p[0] === '~' && p.endsWith('~')) out.push({ s: p.slice(1, -1), c: '#ff5a5a' });
      else out.push({ s: p, c: base });
    });
    return out;
  }
  // 한 줄 글자: 그림자 + (o.box 빨간 상자 강조)
  function text(ctx, s, x, y, o = {}) {
    const size0 = o.size || 60, fnt = o.font || ((sz) => sansF(o.weight || 800, sz));
    ctx.save();
    let size = size0; ctx.font = fnt(size);
    const segs = parse(s, o.color || '#fff');
    let w = segs.reduce((a, p) => a + ctx.measureText(p.s).width, 0);
    if (o.maxW && w > o.maxW) { size *= o.maxW / w; ctx.font = fnt(size); w = o.maxW; }
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    ctx.translate(x, y); if (o.scale) ctx.scale(o.scale, o.scale);
    let cx = o.align === 'left' ? 0 : o.align === 'right' ? -w : -w / 2;
    ctx.textBaseline = 'alphabetic';
    segs.forEach((p) => {
      const pw = ctx.measureText(p.s).width;
      if (o.box && p.c !== (o.color || '#fff')) {
        ctx.fillStyle = RED; ctx.fillRect(cx - 8, -size * 0.86, pw + 16, size * 1.12);
        ctx.fillStyle = '#fff'; ctx.fillText(p.s, cx, 0);
      } else {
        if (o.stroke) { ctx.lineWidth = o.stroke; ctx.strokeStyle = 'rgba(0,0,0,0.9)'; ctx.lineJoin = 'round'; ctx.strokeText(p.s, cx, 0); }
        ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = o.blur == null ? 14 : o.blur; ctx.shadowOffsetY = 3;
        ctx.fillStyle = o.box ? '#fff' : p.c; ctx.fillText(p.s, cx, 0);
        ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;
      }
      cx += pw;
    });
    ctx.restore();
    return w;
  }
  // 큰 숫자 쾅: age 0 에 2.3배 → 제자리 (빨강 빛 번짐)
  function slam(ctx, s, x, y, age, o = {}) {
    if (age < 0) return;
    const k = M.ease.outCubic(M.seg(age, 0, 0.22)), sc = M.lerp(2.3, 1, k);
    const a = M.seg(age, 0, 0.08) * (o.out != null ? 1 - M.seg(age, o.out, o.out + 0.3) : 1);
    if (a <= 0) return;
    text(ctx, s, x, y, { size: o.size || 150, font: (sz) => sansF(900, sz), color: o.color || '#fff', scale: sc, alpha: a, stroke: 10, blur: 30, maxW: o.maxW || 980 });
    if (age < 0.25) { ctx.save(); ctx.globalAlpha = (1 - age / 0.25) * 0.35; ctx.fillStyle = '#fff'; ctx.fillRect(P.x, P.y, P.w, P.h); ctx.restore(); }
  }
  // 3D 점에 붙는 이름표 (점 + 줄 + 검은 띠 글자)
  function label(ctx, pt, s, k, o = {}) {
    if (!pt || k <= 0 || pt.x < 20 || pt.x > W - 20 || pt.y < P.y + 70 || pt.y > P.y + P.h - 60) return;
    const e = M.ease.outCubic(M.clamp(k)), dy = o.dy == null ? -110 : o.dy, dx = o.dx || 0;
    ctx.save(); ctx.globalAlpha *= M.clamp(k * 3);
    ctx.strokeStyle = o.color || '#fff'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(pt.x, pt.y); ctx.lineTo(pt.x + dx * e, pt.y + dy * e); ctx.stroke();
    ctx.fillStyle = o.color || '#fff'; ctx.beginPath(); ctx.arc(pt.x, pt.y, 9, 0, Math.PI * 2); ctx.fill();
    const size = o.size || 44;
    ctx.font = sansF(800, size);
    const w = parse(s, '#fff').reduce((a, p) => a + ctx.measureText(p.s).width, 0) + 36;
    let bx = pt.x + dx * e - w / 2; bx = M.clamp(bx, 40, W - 40 - w);
    const by = pt.y + dy * e - size - 18;
    ctx.globalAlpha *= M.seg(k, 0.3, 0.8);
    ctx.fillStyle = 'rgba(10,10,12,0.82)'; ctx.fillRect(bx, by, w, size + 26);
    ctx.fillStyle = o.color || RED; ctx.fillRect(bx, by, 7, size + 26);
    text(ctx, s, bx + 22, by + size + 4, { size, align: 'left', blur: 0 });
    ctx.restore();
  }
  // 날짜·장소 띠 (패널 왼쪽 아래, 타자기처럼)
  function dateline(ctx, s, age) {
    if (age < 0) return;
    const n = Math.floor(M.clamp(age / 0.6) * s.length);
    if (!n) return;
    ctx.save(); ctx.font = sansF(700, 38);
    const str = s.slice(0, n), w = ctx.measureText(s).width;
    ctx.fillStyle = 'rgba(0,0,0,0.6)'; ctx.fillRect(40, P.y + P.h - 150, w + 44, 62);
    ctx.fillStyle = RED; ctx.fillRect(40, P.y + P.h - 150, 6, 62);
    ctx.fillStyle = '#f2f2f2'; ctx.fillText(str, 62, P.y + P.h - 106);
    ctx.restore();
  }
  // 위쪽 작은 꼬리표 ('재구성' 등)
  function chip(ctx, s, x = W - 44, y = P.y + 40) {
    ctx.save(); ctx.font = sansF(700, 32);
    const w = ctx.measureText(s).width + 30;
    ctx.fillStyle = 'rgba(0,0,0,0.55)'; ctx.fillRect(x - w, y, w, 50);
    ctx.strokeStyle = 'rgba(255,255,255,0.45)'; ctx.lineWidth = 2; ctx.strokeRect(x - w, y, w, 50);
    ctx.fillStyle = 'rgba(255,255,255,0.85)'; ctx.fillText(s, x - w + 15, y + 36);
    ctx.restore();
  }
  // 도장 (빨간 테두리 글자, 쾅)
  function stamp(ctx, s, x, y, age, o = {}) {
    if (age < 0) return;
    const k = M.ease.outCubic(M.seg(age, 0, 0.16)), sc = M.lerp(1.9, 1, k);
    ctx.save(); ctx.globalAlpha = M.seg(age, 0, 0.06) * 0.92; ctx.translate(x, y); ctx.rotate(o.rot == null ? -0.12 : o.rot); ctx.scale(sc, sc);
    const size = o.size || 84; ctx.font = sansF(900, size);
    const w = ctx.measureText(s).width + 50;
    ctx.strokeStyle = o.color || RED; ctx.lineWidth = 9; ctx.strokeRect(-w / 2, -size * 0.85, w, size * 1.3);
    ctx.fillStyle = o.color || RED; ctx.textAlign = 'center'; ctx.fillText(s, 0, size * 0.3);
    ctx.restore();
  }
  // 댓글 A/B 알약
  function ab(ctx, a, b, age, y = P.y + P.h - 330) {
    [a, b].forEach((s, j) => {
      const k = M.ease.outBack(M.seg(age, j * 0.35, j * 0.35 + 0.35));
      if (k <= 0) return;
      ctx.save(); ctx.globalAlpha = M.clamp(k); ctx.translate(W / 2, y + j * 130); ctx.scale(k, k);
      ctx.font = sansF(800, 52);
      const w = Math.min(960, ctx.measureText(s).width + 150);
      ctx.fillStyle = 'rgba(12,12,14,0.88)'; ctx.beginPath(); ctx.roundRect(-w / 2, -55, w, 110, 55); ctx.fill();
      ctx.fillStyle = j ? '#3d7bff' : RED; ctx.beginPath(); ctx.arc(-w / 2 + 55, 0, 38, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.fillText(j ? 'B' : 'A', -w / 2 + 55, 18);
      ctx.textAlign = 'left'; ctx.fillText(s, -w / 2 + 112, 18);
      ctx.restore();
    });
  }
  // 숫자가 촤라락 굴러감
  function roll(v0, v1, age, d = 0.9) { return v0 + (v1 - v0) * M.ease.outCubic(M.seg(age, 0, d)); }
  const num = (v) => Math.round(v).toLocaleString('en-US');

  // ------------------------------------------------------------ 화면 공통 (필름 결·비네트·패널 가장자리)
  function makeGrain() {
    for (let k = 0; k < 6; k++) {
      const c = document.createElement('canvas'); c.width = 540; c.height = 500;
      const g = c.getContext('2d'), im = g.createImageData(540, 500), r = M.rng(100 + k);
      for (let i = 0; i < im.data.length; i += 4) { const v = r() * 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 26; }
      g.putImageData(im, 0, 0); grains.push(c);
    }
  }
  function finish(ctx, t) {
    ctx.save();
    ctx.globalCompositeOperation = 'overlay';
    ctx.drawImage(grains[Math.floor(t * 24) % grains.length], P.x, P.y, P.w, P.h);
    ctx.restore();
    const v = ctx.createRadialGradient(W / 2, P.y + P.h / 2, P.h * 0.3, W / 2, P.y + P.h / 2, P.h * 0.78);
    v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.55)');
    ctx.fillStyle = v; ctx.fillRect(P.x, P.y, P.w, P.h);
    const top = ctx.createLinearGradient(0, P.y, 0, P.y + 120); top.addColorStop(0, '#000'); top.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = top; ctx.fillRect(0, P.y, W, 120);
    const bot = ctx.createLinearGradient(0, P.y + P.h - 140, 0, P.y + P.h); bot.addColorStop(0, 'rgba(0,0,0,0)'); bot.addColorStop(1, '#000');
    ctx.fillStyle = bot; ctx.fillRect(0, P.y + P.h - 140, W, 140);
  }
  function shakeAt(b, lt) {
    let x = 0, y = 0;
    (b.shakes || []).forEach((s) => {
      const a0 = lt - s.t; if (a0 < 0 || a0 > 0.6) return;
      const A = (s.a || 1) * Math.exp(-a0 / 0.12) * 16;
      x += Math.sin(a0 * 91) * A; y += Math.cos(a0 * 77) * A;
    });
    return { x, y };
  }

  // ------------------------------------------------------------ 진입점
  async function init(d) {
    D = d; B = d.beats;
    glc = document.createElement('canvas'); glc.width = P.w; glc.height = P.h;
    R = new THREE.WebGLRenderer({ canvas: glc, antialias: true, preserveDrawingBuffer: true });
    R.outputEncoding = THREE.sRGBEncoding;
    R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.0;
    R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
    makeGrain();
    // 언리얼이 그린 장면(그림 묶음): d.bgseq = {장면 이름: {dir, n, fps}} → 그 장면은 three.js 대신 이 그림을 바탕으로 씀
    const BGS = {};
    await Promise.all(Object.entries(d.bgseq || {}).flatMap(([k, f]) => { BGS[k] = { fps: f.fps || 30, frames: [] };
      return Array.from({ length: f.n }, (_, i) => new Promise((res) => { const im = new Image(); im.onload = res; im.onerror = res;
        im.src = `${f.dir}/${String(i + 1).padStart(4, '0')}.${f.ext || 'png'}`; BGS[k].frames[i] = im; })); }));
    A.bgs = BGS;
    await Promise.all(Object.entries(d.tex || {}).map(([k, src]) => new Promise((res) => {
      const im = new Image(); im.onload = () => { tex[k] = im; res(); }; im.onerror = () => res(); im.src = src;
    })));
    await Promise.all(Object.entries(d.json || {}).map(([k, src]) => fetch(src).then((r) => r.json()).then((j) => { A.json[k] = j; }).catch(() => {})));
    if (!EPS[d.ep]) throw new Error('m3d: 없는 에피소드 ' + d.ep);
    E = EPS[d.ep](A);
    return {
      duration: d.total, intro: 0, animEnd: d.total, cues: [], sfx: d.sfx || [], plan: d.plan || null, triumphant: true, bgm: d.bgm !== false,
      intensityAt: (s) => { const b = B[idx(s)]; return b.hook && s - b.t0 < 2 ? 0.9 : 0.6; },
    };
  }
  function frame(ctx, t) {
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
    const i = idx(t), b = B[i], lt = t - b.t0;
    A.b = b; A.i = i; A.t = t; A.lt = lt; A.at = (name) => (name == null ? 0 : typeof name === 'number' ? name : (b.vis.at || {})[name]);
    const out = E.shot(b.vis.shot, lt, b, t) || {};
    const sh = shakeAt(b, lt);
    const ue = A.bgs && A.bgs[b.vis.shot];
    if (ue && ue.frames.length) {                                    // 언리얼 그림이 있으면 그걸 바탕으로 (HUD·이름표는 같은 카메라라 그대로 맞음)
      ctx.drawImage(ue.frames[Math.min(ue.frames.length - 1, Math.floor(lt * ue.fps + 1e-6))], P.x + sh.x, P.y + sh.y, P.w, P.h);
    } else if (out.scene && out.cam) {
      R.toneMappingExposure = out.exposure || 1.0;
      R.render(out.scene, out.cam);
      ctx.drawImage(glc, P.x + sh.x, P.y + sh.y);
    }
    if (out.hud) { ctx.save(); ctx.translate(sh.x * 0.5, sh.y * 0.5); out.hud(ctx); ctx.restore(); }
    finish(ctx, t);
    if (out.recon !== false) chip(ctx, out.chip || '3D 재구성');
    // 컷 순간 짧은 번쩍 (vis.cut = 'flash' 흰 · 'dip' 검정 · 'none')
    const cut = b.vis.cut || 'flash';
    if (i > 0 && cut !== 'none' && lt < 0.22) {
      ctx.save(); ctx.globalAlpha = (1 - lt / 0.22) * (cut === 'dip' ? 0.95 : 0.5);
      ctx.fillStyle = cut === 'dip' ? '#000' : '#fff'; ctx.fillRect(P.x, P.y, P.w, P.h); ctx.restore();
    }
    // 제목 2줄 (위 검정)
    D.title.forEach((ln, j) => text(ctx, ln, W / 2, [250, 345][j], { size: 74, font: titleF, maxW: 1000, box: true }));
    // 자막
    const caps = b.caps || [];
    let k = -1;
    caps.forEach(([a], j) => { if (lt >= a - 1e-6) k = j; });
    if (k >= 0) {
      const [at, s] = caps[k];
      const tm = b.capT && b.capT[k] ? b.capT[k].map((x) => x - at) : null;
      M.LAB.caption(ctx, s, lt - at, { times: tm, size: 64, y: 1500, lh: 84, w: 1000 });
    }
  }
  // window.__m3dcam(t): 그 순간 장면 이름·카메라(위치·바라보는 점·세로 화각) — 언리얼 좌표(cm, X=x, Y=z, Z=y)로
  window.__m3dcam = (t) => {
    const i = idx(t), b = B[i], lt = t - b.t0;
    A.b = b; A.i = i; A.t = t; A.lt = lt; A.at = (name) => (name == null ? 0 : typeof name === 'number' ? name : (b.vis.at || {})[name]);
    const out = E.shot(b.vis.shot, lt, b, t) || {};
    if (!out.cam) return { shot: b.vis.shot, beat: i };
    const c = out.cam, dir = new THREE.Vector3(); c.getWorldDirection(dir);
    const p = c.position, q = p.clone().add(dir.multiplyScalar(10));
    const ue = (v) => [v.x * 100, v.z * 100, v.y * 100].map((x) => Math.round(x * 10) / 10);
    return { shot: b.vis.shot, beat: i, lt: Math.round(lt * 1000) / 1000, pos: ue(p), target: ue(q), vfov: c.fov, aspect: c.aspect };
  };
  const A = { json: {}, THREE, P, W, H, V3, person, camKeys, camera, proj, canvasTex, terrain, noise2, rain, bills, stars, tube, glow, glowTex, relief, tex,
    text, slam, label, dateline, chip, stamp, ab, roll, num, sansF, serifF, RED, YEL, sm };
  M.M3D = { ep: (k, f) => { EPS[k] = f; }, A };
  M.scenes = M.scenes || {};
  M.scenes.m3d = { init, frame };
})();
