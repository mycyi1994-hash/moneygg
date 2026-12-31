// scenes/paper.js — '종이 콜라주' 해설 쇼츠 범용 장면. 파이썬(shorts/motion/paper.py)이 비트를 줌.
// d = {title, beats:[{t0, t1, gs, caps, capT, hook, hook_at, react, quip:{t,s}, cam:[{t,x,y,z,d}], shakes:[{t,a}],
//      vis:{kind, dark, group, trans, …, at:{낱말 시각}}}], images, geo, total, sfx, plan}
// 카메라: 같은 group 안에서는 이어지는 한 장면(천천히 다가감 + cam 키프레임으로 '그쪽으로 확대'),
// 장면이 바뀌면 trans: slide(휙 넘김·잔상) · tear(종이가 찢어지며 칠판이 드러남) · drop(새 종이가 위에서 툭) · zoom(빨려 들어감) ·
//   crumple(구겨져 뭉쳐지고 휙 던져짐) · burn(불이 번지며 타 버림) · page(책장처럼 넘어감) · flash(사진기 번쩍) · cut ·
//   dissolve(천천히 겹쳐 바뀜) · black(검게 어두워졌다가 밝아짐) — 실사 다큐(cine)용
// d.mascot === false 면 개미·소품·한마디를 그리지 않음 (실사 다큐)
// 쾅 순간(shakes)엔 패널이 흔들리고, 훅엔 살짝 번쩍 + 펀치 줌. 위 제목·아래 자막은 흔들리지 않음.
// 배경은 깊이감(뒤라서 카메라보다 덜 움직임), vis.film = 옛 필름 회상(세피아·깜빡임·긁힘·화면 떨림), vis.bg = 'cork'|'desk'
'use strict';
M.scenes.paper = (() => {
  let D, B, bufA, bufB, bufC;
  const idx = (t) => { let i = 0; for (let j = 0; j < B.length; j++) if (t >= B[j].t0) i = j; return i; };
  const punch = (age) => (age < 0 ? 0 : Math.exp(-age / 0.18) * Math.min(1, age / 0.03));
  const TR = { slide: 0.38, tear: 0.8, drop: 0.55, zoom: 0.5, crumple: 0.85, burn: 1.15, page: 0.7, flash: 0.35, dissolve: 0.9, black: 0.85, spin: 0.95, portal: 1.3, unportal: 1.3 };

  function init(d) {
    D = d; B = d.beats;
    M.PAPER.setStyle(d.style || 'collage');                         // 그림체: collage(기본) · news(옛 신문) · riso(리소 인쇄)
    if (d.look === 'mijoo') M.PAPER.mijoo();                        // 미주일기 문법: 패널 = 화면 전체, 작은 자막, 고정 카메라
    if (d.look === 'noir') M.PAPER.noir();                          // 어둡고 신비로운 판: 미주일기 문법 + 늘 검정 판·미색 글
    if (d.look === 'mint') M.PAPER.mint();
    M.PAPER.L.glide = !!d.glide;                                     // 긴 카메라를 한결같은 속도로 (4편부터)
    if (d.still) M.PAPER.L.noBoil = true;                            // 글자·그림 스톱모션 떨림 끔 (경제 롱폼 2편부터)                          // 지폐 판화 판 (경제 롱폼 고유): 위조방지 종이 · 판화 사진 · 펜촉 그림
    B.forEach((b, i) => { const p = B[i - 1]; if (typeof b.gs !== 'number') b.gs = p && b.vis.group && p.vis.group === b.vis.group ? p.gs : b.t0; });   // 그림판 시작: 엔진이 정해 줌 (삽입 컷 뒤 돌아오기 resume 2026-12-19)
    B.forEach((b) => { b.ge = B.filter((x) => x.gs === b.gs).reduce((a, x) => Math.max(a, x.t1), b.t1); });
    B.forEach((b, i) => { const p = B[i - 1]; if (p && p.gs === b.gs && b.vis.plate === undefined && p.vis.plate) b.vis.plate = p.vis.plate; });   // 같은 장면이면 배경 영상 이어짐
    const X = M.PAPER, P = X.L.P;
    bufA = M.canvas(P.w, P.h); bufB = M.canvas(P.w, P.h); bufC = M.canvas(P.w, P.h);
    X.S.B = B;                                                        // 같은 그룹의 앞 비트 그림(items)을 이어 그릴 때 씀
    const loads = Object.entries(d.images || {}).map(([k, src]) => new Promise((res) => {
      const im = new Image(); im.onload = () => { X.imgs[k] = im; res(); };
      im.onerror = () => { console.error(`그림을 못 불러옴: ${k} (${src})`); res(); };   // 예전엔 조용히 빈칸 → 검사기가 멈춤 (2026-12-19)
      im.src = src;
    }));
    if (d.geo) loads.push(fetch(d.geo).then((r) => r.json()).then((j) => { X.geo = j; }).catch(() => {}));
    if (d.flags && d.flags.length) loads.push(M.preloadFlags(d.flags, '4x3'));
    X.clips = X.clips || {};                                          // 옛 기록 영상: 구간마다 프레임 그림 목록 (X.film 은 필름 결 효과 함수)
    // 2026-11-11: 실사가 초당 30장·가로 1280 이 되며 브라우저마다 모든 프레임을 미리 불러오면 메모리가 넘침('Target crashed')
    // → 필요한 프레임만 불러옴(앞으로 12장 미리), 멀어진 프레임은 버림. 아직 안 온 프레임은 window.__pendingLoads 에 올리고
    //   렌더러가 기다렸다가 같은 프레임을 다시 그림(render.py) → 화면은 그대로 정확.
    window.__pendingLoads = window.__pendingLoads || [];
    Object.entries(d.footage || {}).forEach(([k, f]) => {
      const arr = new Array(f.n), ok = new Array(f.n).fill(false);
      const load = (i) => {
        if (i < 0 || i >= f.n || arr[i]) return;
        const im = new Image();
        window.__pendingLoads.push(new Promise((res) => { im.onload = () => { ok[i] = true; res(); };
          im.onerror = () => { console.error(`옛 영상 프레임을 못 불러옴: ${k} ${i + 1}번`); res(); }; }));
        im.src = `${f.dir}/${String(i + 1).padStart(4, '0')}.jpg`; arr[i] = im;
      };
      X.clips[k] = { fps: f.fps || 15, n: f.n, frames: arr,
        get(i) {
          for (let j = i; j < i + 12; j++) load(j);
          if (arr.length > 0 && (i % 30) === 0) for (let j = 0; j < f.n; j++) if (arr[j] && Math.abs(j - i) > 90) { arr[j] = undefined; ok[j] = false; }
          return ok[i] ? arr[i] : null;
        } };
    });
    return Promise.all(loads).then(() => ({
      duration: d.total, intro: 0, animEnd: d.end || d.total, cues: [], sfx: d.sfx || [], plan: d.plan || null, triumphant: true, bgm: d.bgm !== false,
      intensityAt: (s) => { const b = B[idx(s)]; return b.hook && s - b.t0 < 2 ? 0.9 : 0.6; },
    }));
  }

  // 긴 카메라(2.5초+)의 속도: 처음·끝 12% 만 부드럽게, 가운데는 한결같이 — inOutCubic 은 긴 이동의 앞뒤 1/4 이 거의 멎어 완성 영상에서 '멈춤'으로 잡힘 (2026-12-28 집값 편, 에피소드 glide: True)
  function glide(u) { const r = 0.12, v = 1 / (1 - r); return u < r ? v * u * u / (2 * r) : u > 1 - r ? 1 - v * (1 - u) * (1 - u) / (2 * r) : v * (u - r / 2); }
  // 카메라: 그룹 첫 비트부터 지금 비트까지 키프레임을 차례로 적용 (그룹 안에선 끊기지 않음)
  function camAt(i, t) {
    const X = M.PAPER, b = B[i];
    let cam = { x: X.L.cx, y: X.L.cy, z: 1 };
    for (let j = 0; j <= i; j++) {
      const bj = B[j];
      if (bj.gs !== b.gs) continue;
      (bj.cam || []).forEach((k) => {
        const ta = bj.t0 + k.t, u = M.seg(t, ta, ta + (k.d || 0.7)), e = X.L.glide && (k.d || 0.7) >= 2.5 ? glide(u) : M.ease.inOutCubic(u);
        if (e <= 0) return;
        cam = { x: M.lerp(cam.x, k.x, e), y: M.lerp(cam.y, k.y, e), z: M.lerp(cam.z, k.z, e) };
      });
    }
    // 늘 움직이는 카메라 (행동강령): 장면(그룹) 내내 천천히 다가가며(vis.drift, 기본 6%) 정해진 쪽으로 살짝 흘러감
    const e = M.ease.inOutSine(M.seg(t, b.gs, b.ge)), rr = M.rng(Math.floor(b.gs * 7) + 11);
    // 어두운 판(noir)은 아주 천천히 다가감(2.5%), 미주일기(mijoo)는 서 있음
    const MJ = X.L.mijoo, amt = b.vis.drift == null ? (X.L.noir ? 0.025 : MJ ? 0 : 0.06) : b.vis.drift, px = (rr() - 0.5) * 110 * (amt / 0.06), py = (rr() - 0.5) * 46 * (amt / 0.06);
    const drift = 1 + amt * e;
    const ha = b.t0 + (b.hook_at || 0), pk = !MJ && b.hook && b.t0 + (b.hook_at || 0) > 0 ? 0.03 * punch(t - ha) : 0;
    const wv = X.ST.name === 'cine' && !M.PROBE ? M.rng(900 + Math.floor(t * 12)) : null;   // 실사 다큐: 필름 흔들림 (1초 12번, 1px 안팎)
    const gx = wv ? (wv() - 0.5) * 1.6 : 0, gy = wv ? (wv() - 0.5) * 1.2 : 0;
    const sw = b.vis.sway || 0;                                       // sway: 손에 든 카메라처럼 늘 조금씩 흔들리며 흘러감 (멈춤 막기, 2026-12-14 월튼 편)
    const sx = sw ? Math.sin(t * 0.9) * 14 * sw + Math.sin(t * 0.37) * 22 * sw : 0, sy = sw ? Math.cos(t * 0.71) * 9 * sw : 0, sz = sw ? Math.sin(t * 0.45) * 0.012 * sw : 0;
    if (MJ) return { x: cam.x + px * e + sx, y: cam.y + py * e + sy, z: cam.z * drift + sz };           // 미주일기: 카메라는 서 있다 (키프레임만)
    return { x: cam.x + px * e + Math.sin(t * 0.7) * 4 + gx, y: cam.y + py * e + Math.cos(t * 0.53) * 3 + gy, z: cam.z * drift + pk };
  }

  // 한 장면을 오프스크린 버퍼에 그림 (패널 좌표 그대로)
  function render(buf, i, t) {
    const X = M.PAPER, P = X.L.P, b = B[i];
    const set = X.setOf ? X.setOf(b) : null;                         // 지폐 판 '장면 종류' (scenes/paper_mint_sets.js): 금고·책상·지도·전광판…
    if (X.L.mint) X.mintTheme(X.themeOf ? X.themeOf(b) : (b.vis.theme || 'green'));   // 지폐 판: 이 장면의 지폐 색 (녹색·청회색·적갈색·보라·금색·바탕별 잉크)
    const c = buf.getContext('2d');
    if (buf === bufA) M.GLYC = buf;                                  // 검사기 글자 기록은 지금 비트를 그리는 버퍼에서만 (lib.js)
    c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, P.w, P.h);
    X.MR.length = 0;                                                  // 이 장면에 그린 사진 상자 (지폐 판 글자 띠 자동)
    X.SCREENS = [];                                                   // 이 장면의 화면(TV·창문·액자) 상자 — portal 전환이 그 속으로 들어감 (X.screen)
    c.save(); c.translate(-P.x, -P.y);
    const cam = camAt(i, t);
    X.S.z = cam.z; X.S.cam = cam;                                    // 지도처럼 화면에서 굵기를 일정하게 할 때 · 깊이감
    if (b.vis.film) { const r = M.rng(700 + Math.floor(t * 12)); c.translate((r() - 0.5) * 5, (r() - 0.5) * 4); }   // 옛 필름 화면 떨림
    if (set) X.setBg(c, t, b);                                       // 바탕 = 그 장면 종류의 물건 (나무 책상·지도 바다·전광판…)
    else {
    if (X.L.mijoo) X.background(c, X.L.noir ? (['blueprint', 'chalk'].includes(b.vis.bg) ? b.vis.bg : true) : (b.vis.dark ? true : null));   // 어두운 판: 기본 검정 판 · 청사진 · 분필 칠판
    if (X.L.noir && !['blueprint', 'chalk'].includes(b.vis.bg)) X.atmosNoir(c, t);   // 빛 웅덩이 + 안개 (검정 판에서만)
    if (X.L.mint) X.mintLive(c, t);                                   // 지폐 판: 가운데 기요셰 장미가 아주 천천히 돎
    }
    c.translate(X.L.cx, X.L.sy || X.L.cy); c.scale(cam.z, cam.z); c.translate(-cam.x, -cam.y);
    if (!X.L.mijoo) X.layer(c, 0.6, () => X.background(c, b.vis.bg || b.vis.dark));     // 배경은 뒤에 있으니 덜 움직임
    if (b.vis.plate) X.layer(c, 0.75, () => X.plate(c, b.vis.plate, t - b.gs));   // 실사 다큐: 흐린 옛 영상·사진 배경
    const fn = X.V[b.vis.kind];
    if (fn) { c.save(); fn(c, b.vis, t - b.gs, t, b); c.restore(); }
    c.restore();
    if (X.L.noir) { X.motes(c, t); X.vignette(c); }
    if (X.L.mint) { if (set) X.setOver(c, t, b); else X.mintVig(c); }
    return buf;
  }

  // 찢어진 선 (x 0→패널 폭 따라 들쭉날쭉)
  function tearPts(seed, y0, w = 1080) {
    const r = M.rng(seed), pts = [];
    for (let x = -20; x <= w + 20; x += 18) pts.push([x, y0 + (r() - 0.5) * 34 + Math.sin(x / 90) * 22]);
    return pts;
  }

  // 구겨짐: 앞 장면이 쭈글쭈글 뭉쳐지며(윤곽이 들쭉날쭉·주름·면 그늘) 작아지고 → 오른쪽 위로 휙 던져짐
  function crumple(ctx, old, k) {
    const P = M.PAPER.L.P, ea = M.ease.inOutCubic(M.seg(k, 0, 0.6)), et = M.ease.inCubic(M.seg(k, 0.55, 1));
    const r = M.rng(91), s = M.lerp(1, 0.24, ea), R0 = Math.min(P.w, P.h) * 0.5;
    const bx = P.w / 2 + et * P.w * 0.85, by = P.h / 2 - et * P.h * 0.85 - Math.sin(et * Math.PI) * 60;
    const N = 30, pts = [];
    for (let i = 0; i < N; i++) {
      const a = (i / N) * Math.PI * 2, ca = Math.cos(a), sa = Math.sin(a), j = r();
      const m = 1 / Math.max(Math.abs(ca) / (P.w / 2), Math.abs(sa) / (P.h / 2));
      const R = R0 * s * (1 - 0.34 * ea * j);
      pts.push([M.lerp(ca * m * s, ca * R, ea), M.lerp(sa * m * s, sa * R, ea)]);
    }
    const path = () => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); };
    ctx.save(); ctx.translate(bx, by); ctx.rotate(et * 7 + ea * 0.35);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 18 + 40 * et; path(); ctx.fillStyle = '#e9e2d3'; ctx.fill(); ctx.restore();
    ctx.save(); path(); ctx.clip();
    const sx = M.lerp(1, R0 * 2 / P.w, ea) * s, sy = M.lerp(1, R0 * 2 / P.h, ea) * s;
    ctx.drawImage(old, -P.w / 2 * sx, -P.h / 2 * sy, P.w * sx, P.h * sy);
    const nc = Math.floor(5 + 22 * ea);
    for (let i = 0; i < nc; i++) {                                    // 주름: 밝은 선 + 어두운 선 짝
      const a = r() * Math.PI, ox = (r() - 0.5) * P.w * s, oy = (r() - 0.5) * P.h * s, Lc = P.w * s, dx = Math.cos(a) * Lc, dy = Math.sin(a) * Lc;
      ctx.lineWidth = 2.5; ctx.strokeStyle = `rgba(255,255,255,${0.55 * ea})`; ctx.beginPath(); ctx.moveTo(ox - dx, oy - dy); ctx.lineTo(ox + dx, oy + dy); ctx.stroke();
      ctx.strokeStyle = `rgba(50,35,15,${0.4 * ea})`; ctx.beginPath(); ctx.moveTo(ox - dx + 2.5, oy - dy + 2.5); ctx.lineTo(ox + dx + 2.5, oy + dy + 2.5); ctx.stroke();
    }
    for (let i = 0; i < 16; i++) {                                    // 면 그늘 (구겨진 면마다 빛을 다르게 받음)
      const cx = (r() - 0.5) * P.w * s, cy = (r() - 0.5) * P.h * s, rr = R0 * s * (0.3 + r() * 0.5), lt = r() < 0.5;
      ctx.fillStyle = lt ? `rgba(255,255,255,${0.22 * ea * r()})` : `rgba(40,28,12,${0.3 * ea * r()})`;
      ctx.beginPath(); ctx.moveTo(cx, cy); for (let q = 0; q < 3; q++) { const a = r() * Math.PI * 2; ctx.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr); } ctx.closePath(); ctx.fill();
    }
    ctx.restore();
    ctx.lineWidth = 2; ctx.strokeStyle = `rgba(90,75,50,${0.5 * ea})`; path(); ctx.stroke();
    ctx.restore();
  }
  // 불탐: 불이 붙은 곳(vis.burnAt 패널 비율, 기본 아래 가운데)부터 들쭉날쭉 번지며 탐 → 그을린 갈색 가장자리 + 주황 불꽃 띠 + 불똥
  const BN = { w: 135, h: 120 };
  let burnField = null, burnMask, burnChar, burnGlow;
  function burnInit() {
    const P0 = M.PAPER.L.P;
    BN.w = Math.round(P0.w / 8); BN.h = Math.round(P0.h / 8);          // 세로 패널 135×120 · 가로 240×110
    burnMask = M.canvas(BN.w, BN.h); burnChar = M.canvas(BN.w, BN.h); burnGlow = M.canvas(BN.w, BN.h);
    burnField = new Float32Array(BN.w * BN.h);
    const r = M.rng(73);
    [[26, 0.6], [11, 0.3], [4, 0.1]].forEach(([cell, amp]) => {         // 부드러운 잡음 (세 겹)
      const gw = Math.ceil(BN.w / cell) + 2, g = Array.from({ length: gw * (Math.ceil(BN.h / cell) + 2) }, () => r());
      for (let y = 0; y < BN.h; y++) for (let x = 0; x < BN.w; x++) {
        const fx = x / cell, fy = y / cell, ix = Math.floor(fx), iy = Math.floor(fy), u = fx - ix, v = fy - iy;
        const su = u * u * (3 - 2 * u), sv = v * v * (3 - 2 * v), q = iy * gw + ix;
        burnField[y * BN.w + x] += amp * ((g[q] * (1 - su) + g[q + 1] * su) * (1 - sv) + (g[q + gw] * (1 - su) + g[q + gw + 1] * su) * sv);
      }
    });
  }
  function burn(ctx, old, k, at) {
    const P = M.PAPER.L.P, [ox, oy] = at || [0.5, 1.0];
    if (!burnField) burnInit();
    const front = k * 1.3 - 0.08;
    const mc = burnMask.getContext('2d'), cc = burnChar.getContext('2d'), gc = burnGlow.getContext('2d');
    const mi = mc.createImageData(BN.w, BN.h), ci = cc.createImageData(BN.w, BN.h), gi = gc.createImageData(BN.w, BN.h);
    const far = Math.hypot(Math.max(ox, 1 - ox) * P.w, Math.max(oy, 1 - oy) * P.h);
    const sparks = [];
    for (let y = 0; y < BN.h; y++) for (let x = 0; x < BN.w; x++) {
      const p = y * BN.w + x, q = p * 4;
      const d = Math.hypot((x / BN.w - ox) * P.w, (y / BN.h - oy) * P.h) / far;
      const e = 0.72 * d + 0.28 * burnField[p] - front;               // > 0 = 아직 안 탐
      mi.data[q + 3] = M.clamp((e + 0.006) / 0.012) * 255;
      if (e > 0 && e < 0.1) { const c = Math.pow(1 - e / 0.1, 0.8); ci.data[q] = 38; ci.data[q + 1] = 20; ci.data[q + 2] = 6; ci.data[q + 3] = c * 250; }
      const ae = Math.abs(e - 0.002);
      if (ae < 0.01) {                                                // 타들어 가는 가는 불꽃 띠 (주황 → 가운데 노랑)
        const h = 1 - ae / 0.01;
        gi.data[q] = 255; gi.data[q + 1] = 90 + 130 * h * h; gi.data[q + 2] = 20 + 40 * h * h; gi.data[q + 3] = Math.min(255, h * 300);
        if ((p * 7919) % 97 < 4) sparks.push([x, y]);
      }
    }
    mc.putImageData(mi, 0, 0); cc.putImageData(ci, 0, 0); gc.putImageData(gi, 0, 0);
    const c2 = bufC.getContext('2d');
    c2.setTransform(1, 0, 0, 1, 0, 0); c2.globalCompositeOperation = 'source-over'; c2.clearRect(0, 0, P.w, P.h);
    c2.drawImage(old, 0, 0);
    c2.imageSmoothingEnabled = true;
    c2.globalCompositeOperation = 'destination-in'; c2.drawImage(burnMask, 0, 0, P.w, P.h);
    c2.globalCompositeOperation = 'source-atop'; c2.drawImage(burnChar, 0, 0, P.w, P.h);
    c2.globalCompositeOperation = 'source-over';
    ctx.drawImage(bufC, 0, 0);
    ctx.save(); ctx.imageSmoothingEnabled = true;
    ctx.globalAlpha = 0.9; ctx.drawImage(burnGlow, 0, 0, P.w, P.h);
    ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = 0.35; ctx.drawImage(burnGlow, 0, -5, P.w, P.h); ctx.globalAlpha = 1;
    const rs = M.rng(7);                                                 // 연기: 불 띠에서 회색 김이 피어오름
    ctx.globalCompositeOperation = 'source-over';
    sparks.forEach(([x, y], j) => { if (j % 5) return; const u = (k * 3 + rs()) % 1; ctx.fillStyle = `rgba(70,62,55,${0.16 * (1 - u)})`; ctx.beginPath(); ctx.arc(x / BN.w * P.w + (rs() - 0.5) * 40, y / BN.h * P.h - u * 120, 18 + u * 40, 0, Math.PI * 2); ctx.fill(); });
    ctx.globalCompositeOperation = 'lighter';
    const r = M.rng(Math.floor(k * 40));                                 // 불똥: 불 띠에서 위로 날림
    sparks.forEach(([x, y]) => {
      if (r() < 0.5) return;
      const up = r() * 90, px = x / BN.w * P.w + (r() - 0.5) * 30, py = y / BN.h * P.h - up;
      ctx.fillStyle = `rgba(255,${150 + r() * 90},60,${0.9 - up / 120})`; ctx.beginPath(); ctx.arc(px, py, 1.5 + r() * 3, 0, Math.PI * 2); ctx.fill();
    });
    ctx.restore();
  }
  // 책장 넘김: 오른쪽 끝부터 접혀 왼쪽으로 넘어감 (접힌 뒷면 + 둥근 그늘 + 새 장면 위 그림자)
  function pageTurn(ctx, old, cur, k) {
    const P = M.PAPER.L.P, e = M.ease.inOutCubic(k), xf = P.w * (1 - e), fw = (P.w - xf) * 0.5;
    ctx.drawImage(cur, 0, 0);
    let g = ctx.createLinearGradient(xf, 0, xf + 110, 0);
    g.addColorStop(0, 'rgba(30,20,10,0.42)'); g.addColorStop(1, 'rgba(30,20,10,0)'); ctx.fillStyle = g; ctx.fillRect(xf, 0, 110, P.h);
    ctx.save(); ctx.beginPath(); ctx.rect(0, 0, xf, P.h); ctx.clip(); ctx.drawImage(old, 0, 0);
    g = ctx.createLinearGradient(xf - fw - 60, 0, xf - fw, 0);
    g.addColorStop(0, 'rgba(30,20,10,0)'); g.addColorStop(1, 'rgba(30,20,10,0.3)'); ctx.fillStyle = g; ctx.fillRect(xf - fw - 60, 0, 60, P.h);
    ctx.restore();
    if (fw < 1) return;
    ctx.save(); ctx.beginPath(); ctx.rect(xf - fw, 0, fw, P.h); ctx.clip();
    ctx.fillStyle = '#efe8da'; ctx.fillRect(xf - fw, 0, fw, P.h);
    ctx.save(); ctx.globalAlpha = 0.12; ctx.translate(xf, 0); ctx.scale(-0.5, 1); ctx.translate(-xf, 0); ctx.drawImage(old, 0, 0); ctx.restore();
    g = ctx.createLinearGradient(xf - fw, 0, xf, 0);
    g.addColorStop(0, 'rgba(40,28,12,0.22)'); g.addColorStop(0.55, 'rgba(255,255,255,0.28)'); g.addColorStop(0.85, 'rgba(255,255,255,0.05)'); g.addColorStop(1, 'rgba(40,28,12,0.2)');
    ctx.fillStyle = g; ctx.fillRect(xf - fw, 0, fw, P.h);
    ctx.restore();
    ctx.strokeStyle = 'rgba(90,75,50,0.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(xf - fw, 0); ctx.lineTo(xf - fw, P.h); ctx.stroke();
  }

  function shakeAt(i, t) {
    let x = 0, y = 0, r = 0;
    if (M.PAPER.L.mijoo) return { x, y, r };                          // 미주일기: 흔들림 없음
    for (let j = Math.max(0, i - 1); j <= i; j++) {
      (B[j].shakes || []).forEach((s) => {
        const a0 = t - (B[j].t0 + s.t);
        if (a0 < 0 || a0 > 0.6) return;
        const A = (s.a || 1) * Math.exp(-a0 / 0.14);
        x += A * 14 * Math.sin(2 * Math.PI * 27 * a0); y += A * 10 * Math.cos(2 * Math.PI * 23 * a0); r += A * 0.008 * Math.sin(2 * Math.PI * 19 * a0);
      });
    }
    return { x, y, r };
  }

  function punchAt(ctx, i, t) {
    let best = null, e = 0;
    for (let j = Math.max(0, i - 1); j <= i; j++) (B[j].punch || []).forEach((p) => {
      const a0 = t - (B[j].t0 + p.t); if (a0 < 0 || a0 > 0.7) return;
      const v = (a0 < 0.07 ? a0 / 0.07 : Math.exp(-(a0 - 0.07) / 0.17)) * (p.a || 1);
      if (v > e) { e = v; best = p; }
    });
    if (!best) return;
    const s = 1 + 0.032 * e, px = best.x, py = best.y;
    ctx.translate(px, py + 6 * e); ctx.scale(s, s); ctx.translate(-px, -py);
  }

  // portal: 바깥 장면(out)의 화면 상자 r 이 패널 가득으로 커지고, 그 속에 안쪽 장면(inn)이 보임. k 0→1 = 들어감 (unportal 은 1→0)
  function portal(ctx, out, inn, r, k, P) {
    const e = M.ease.inOutCubic(Math.max(0, Math.min(1, k))), rw = r[2] - r[0], rh = r[3] - r[1];
    const R = [r[0] * (1 - e), r[1] * (1 - e), r[2] + (P.w - r[2]) * e, r[3] + (P.h - r[3]) * e], Rw = R[2] - R[0], Rh = R[3] - R[1];
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, P.w, P.h);
    ctx.save(); ctx.globalAlpha = 1 - M.seg(e, 0.75, 1);              // 바깥 장면: 화면 상자가 R 에 오도록 같이 커짐 (카메라가 화면 쪽으로 빨려 감)
    ctx.translate(R[0] - r[0] * Rw / rw, R[1] - r[1] * Rh / rh); ctx.scale(Rw / rw, Rh / rh); ctx.drawImage(out, 0, 0); ctx.restore();
    const z = Math.max(Rw / P.w, Rh / P.h);                           // 안쪽 장면: 상자를 꽉 채우게(가운데 맞춤) 그리고 상자 밖은 자름
    ctx.save(); ctx.beginPath(); ctx.rect(R[0], R[1], Rw, Rh); ctx.clip();
    ctx.translate(R[0] + Rw / 2, R[1] + Rh / 2); ctx.scale(z, z); ctx.drawImage(inn, -P.w / 2, -P.h / 2); ctx.restore();
    if (e < 0.98) { ctx.save(); ctx.globalAlpha = 0.5 * (1 - e); ctx.strokeStyle = '#000'; ctx.lineWidth = 6; ctx.strokeRect(R[0], R[1], Rw, Rh); ctx.restore();   // 유리 테 + 반사
      const g = ctx.createLinearGradient(R[0], R[1], R[0] + Rw * 0.6, R[1] + Rh); g.addColorStop(0, `rgba(255,255,255,${0.14 * (1 - e)})`); g.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = g; ctx.fillRect(R[0], R[1], Rw, Rh); }
  }

  function frame(ctx, t) {
    const X = M.PAPER, P = X.L.P;
    X.S.t = t;
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, M.W, M.H);
    const i = idx(t), b = B[i], p = B[i - 1];
    const age = t - b.t0;
    const sh = shakeAt(i, t);
    ctx.save();
    ctx.beginPath(); ctx.rect(P.x, P.y, P.w, P.h); ctx.clip();
    ctx.translate(P.x + P.w / 2 + sh.x, P.y + P.h / 2 + sh.y); ctx.rotate(sh.r); ctx.translate(-P.w / 2, -P.h / 2);
    if (X.L.mint) punchAt(ctx, i, t);                                 // 지폐 판: 큰 숫자가 찍힐 때 그쪽으로 살짝 다가갔다 돌아옴 + 아래로 '쿵'
    let tr = b.vis.trans || 'slide', dur = TR[tr] || 0.38;
    if (X.L.mijoo) {                                                  // 미주일기: 미끄러짐·디졸브(0.5초)·어두워졌다 밝아지기만
      if (X.L.mint && tr === 'black') tr = 'rosette';                 // 지폐 판: 검게 어두워지는 대신 기요셰 장미가 열리며 바뀜
      if (!['slide', 'dissolve', 'black', 'cut', 'portal', 'unportal'].concat(X.L.noir ? ['zoom'] : [], X.L.mint ? ['rosette', 'page', 'press', 'counter', 'ink', 'lift', 'resolve', 'iris', 'glow', 'drop', 'zoom', 'flash', 'tv', 'leak'] : []).includes(tr)) tr = 'dissolve';   // 어두운 판: 앞 장면의 한 점으로 빨려 들어감(zoom)도 씀
      dur = tr === 'black' ? TR.black : tr === 'zoom' ? 1.0 : tr === 'rosette' ? 0.95 : tr === 'page' ? 0.7 : tr === 'press' ? 0.55 : tr === 'counter' ? 0.6
        : tr === 'ink' ? 0.85 : tr === 'lift' ? 0.8 : tr === 'resolve' ? 0.9 : tr === 'iris' ? 0.6 : tr === 'glow' ? 0.85 : tr === 'drop' ? 0.55 : tr === 'flash' ? 0.45 : tr === 'tv' ? 0.6 : tr === 'leak' ? 0.85
        : tr === 'portal' || tr === 'unportal' ? TR.portal : 0.5;
    }
    if (b.vis.trDur) dur = b.vis.trDur;
    const moving = p && b.gs === b.t0 && age < dur && tr !== 'cut';
    if (!moving) ctx.drawImage(render(bufA, i, t), 0, 0);
    else {
      const k = age / dur, cur = render(bufA, i, t), scCur = X.SCREENS, old = render(bufB, i - 1, t), scOld = X.SCREENS;
      if (tr === 'slide') {                                      // 휙 넘김 + 잔상
        const e = M.ease.inOutCubic(k), bl = Math.sin(k * Math.PI) * 70;
        [[old, -e * P.w], [cur, (1 - e) * P.w]].forEach(([cv, ox]) => {
          if (!X.L.mijoo) { ctx.globalAlpha = 0.28; ctx.drawImage(cv, ox - bl, 0); ctx.drawImage(cv, ox + bl, 0); }
          ctx.globalAlpha = 1; ctx.drawImage(cv, ox, 0);
        });
        const sx = (1 - e) * P.w, g = ctx.createLinearGradient(sx - 40, 0, sx, 0);       // 두 장이 겹치는 이음매에 옅은 그림자
        g.addColorStop(0, 'rgba(40,30,15,0)'); g.addColorStop(1, 'rgba(40,30,15,0.28)');
        ctx.fillStyle = g; ctx.fillRect(sx - 40, 0, 40, P.h);
      } else if (tr === 'tear') {                                // 종이가 가운데서 찢어져 위아래로 날아감
        ctx.drawImage(cur, 0, 0);
        const e = M.ease.inCubic(M.seg(k, 0.12, 1)), pts = tearPts(7, P.h * 0.48, P.w);
        [-1, 1].forEach((sd) => {
          ctx.save();
          ctx.translate(sd < 0 ? 0 : P.w, P.h * 0.48); ctx.rotate(sd * 0.1 * e * (sd < 0 ? 1 : -1)); ctx.translate(sd < 0 ? 0 : -P.w, -P.h * 0.48);
          ctx.translate(0, sd * e * P.h * 0.75);
          ctx.beginPath(); ctx.moveTo(-40, sd < 0 ? -40 : P.h + 40);
          pts.forEach(([x, y]) => ctx.lineTo(x, y + (k < 0.12 ? 0 : sd * 6)));
          ctx.lineTo(P.w + 40, sd < 0 ? -40 : P.h + 40); ctx.closePath();
          ctx.save(); ctx.clip(); ctx.drawImage(old, 0, 0); ctx.restore();
          ctx.strokeStyle = '#fbf8f1'; ctx.lineWidth = 10; ctx.lineJoin = 'round'; ctx.beginPath();     // 찢어진 흰 단면
          pts.forEach(([x, y], j) => (j ? ctx.lineTo(x, y + sd * 6) : ctx.moveTo(x, y + sd * 6))); ctx.stroke();
          ctx.restore();
        });
      } else if (tr === 'drop') {                                // 새 종이가 위에서 툭
        ctx.drawImage(old, 0, 0);
        ctx.fillStyle = `rgba(0,0,0,${0.35 * k})`; ctx.fillRect(0, 0, P.w, P.h);
        const e = M.ease.outBack(Math.min(1, k * 1.15));
        ctx.save(); ctx.translate(0, -(1 - e) * P.h); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 20;
        ctx.drawImage(cur, 0, 0); ctx.restore();
      } else if (tr === 'zoom') {                                // 앞 장면으로 빨려 들어감
        const zf = b.vis.zoomAt || [P.w / 2, P.h / 2], e = X.L.noir ? k * k : M.ease.inCubic(k), zs = X.L.noir ? 1 + 4.5 * e : 1 + 2.2 * e;   // 어두운 판: 문·윤곽 속으로 깊이 빨려 들어감
        ctx.save(); ctx.translate(zf[0], zf[1]); ctx.scale(zs, zs); ctx.translate(-zf[0], -zf[1]);
        ctx.globalAlpha = 1 - M.seg(k, 0.4, 1); ctx.drawImage(old, 0, 0); ctx.restore();
        const e2 = M.ease.outCubic(M.seg(k, 0.35, 1));
        ctx.save(); ctx.globalAlpha = e2; ctx.translate(P.w / 2, P.h / 2); ctx.scale(1.25 - 0.25 * e2, 1.25 - 0.25 * e2); ctx.translate(-P.w / 2, -P.h / 2);
        ctx.drawImage(cur, 0, 0); ctx.restore();
      } else if (tr === 'portal' || tr === 'unportal') {            // 세트의 화면(TV·창문·액자) 속으로 들어가 화면 가득 / 화면 가득에서 물러나 화면 속으로 (2026-12-19)
        const back = tr === 'unportal', sc = (back ? scCur : scOld) || [];
        const big = sc.reduce((a, r) => (!a || (r[2] - r[0]) * (r[3] - r[1]) > (a[2] - a[0]) * (a[3] - a[1]) ? r : a), null);
        const r = b.vis.portal || big || [P.w * 0.3, P.h * 0.3, P.w * 0.7, P.h * 0.7];
        portal(ctx, back ? cur : old, back ? old : cur, r, back ? 1 - k : k, P);
      } else if (tr === 'crumple') { ctx.drawImage(cur, 0, 0); crumple(ctx, old, k); }
      else if (tr === 'burn') { ctx.drawImage(cur, 0, 0); burn(ctx, old, k, b.vis.burnAt); }
      else if (tr === 'page') pageTurn(ctx, old, cur, k);
      else if (tr === 'flash') {                                     // 사진기 번쩍 (훅·사진 장면)
        ctx.drawImage(cur, 0, 0);
        ctx.fillStyle = `rgba(255,253,246,${Math.exp(-k * 5)})`; ctx.fillRect(0, 0, P.w, P.h);
      } else if (tr === 'dissolve') {                                // 천천히 겹쳐 바뀜
        ctx.drawImage(old, 0, 0); ctx.globalAlpha = M.ease.inOutSine(k); ctx.drawImage(cur, 0, 0); ctx.globalAlpha = 1;
      } else if (tr === 'spin') {                                    // 1930년대 영화식: 새 신문이 빙글빙글 돌며 날아와 멈춤
        ctx.drawImage(old, 0, 0); ctx.fillStyle = `rgba(0,0,0,${0.55 * Math.min(1, k * 1.5)})`; ctx.fillRect(0, 0, P.w, P.h);
        const e = M.ease.outCubic(k), sc = 0.05 + 0.95 * e;
        ctx.save(); ctx.translate(P.w / 2, P.h / 2); ctx.rotate((1 - e) * Math.PI * 4); ctx.scale(sc, sc);
        ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 50; ctx.drawImage(cur, -P.w / 2, -P.h / 2); ctx.restore();
      } else if (tr === 'rosette') {                                 // 지폐 판: 가운데서 기요셰 장미 모양 구멍이 커지며 새 장면이 드러남 + 테두리 잉크 선
        ctx.drawImage(old, 0, 0);
        const e = M.ease.inOutCubic(k), R = e * Math.hypot(P.w, P.h) * 0.62, cx = P.w / 2, cy = P.h * 0.48;
        const path = () => { ctx.beginPath(); for (let a = 0; a <= 360; a += 2) { const th = a * Math.PI / 180, rr = R * (1 + 0.07 * Math.sin(12 * th + k * 5) + 0.03 * Math.sin(5 * th - k * 3));
          const x = cx + Math.cos(th) * rr, y = cy + Math.sin(th) * rr; a ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.closePath(); };
        ctx.save(); path(); ctx.clip(); ctx.drawImage(cur, 0, 0); ctx.restore();
        if (k < 0.97) { ctx.save(); path(); ctx.strokeStyle = X.OC(0.75); ctx.lineWidth = 2.2; ctx.stroke();
          ctx.globalAlpha = 0.35; ctx.lineWidth = 1; ctx.beginPath(); ctx.arc(cx, cy, R * 0.92, 0, Math.PI * 2); ctx.stroke(); ctx.restore(); }
      } else if (tr === 'press') {                                   // 지폐 판: 새 판이 위에서 '꾹' 눌려 찍힘 (살짝 크게 → 제자리 + 잉크 번짐 테)
        ctx.drawImage(old, 0, 0);
        const e = M.ease.outCubic(M.seg(k, 0, 0.55)), sc = 1.06 - 0.06 * e;
        ctx.save(); ctx.globalAlpha = Math.min(1, k * 2.6); ctx.translate(P.w / 2, P.h / 2); ctx.scale(sc, sc); ctx.translate(-P.w / 2, -P.h / 2);
        ctx.shadowColor = X.IK(0.45); ctx.shadowBlur = 40 * (1 - e); ctx.drawImage(cur, 0, 0); ctx.restore();
        const ring = M.seg(k, 0.45, 1);
        if (ring > 0 && ring < 1) { ctx.save(); ctx.globalAlpha = 0.5 * (1 - ring); ctx.strokeStyle = '#9a5e10'; ctx.lineWidth = 3; ctx.strokeRect(14 + ring * 30, 14 + ring * 30, P.w - 28 - ring * 60, P.h - 28 - ring * 60); ctx.restore(); }
      } else if (tr === 'counter') {                                 // 지폐 판: 지폐 세는 기계처럼 세로 띠가 차례로 넘어감
        ctx.drawImage(old, 0, 0);
        const n = 9, bw = P.w / n;
        for (let j = 0; j < n; j++) {
          const u = M.ease.inOutCubic(M.seg(k, j * 0.05, j * 0.05 + 0.55)); if (u <= 0) continue;
          ctx.save(); ctx.beginPath(); ctx.rect(j * bw, 0, bw + 1, P.h); ctx.clip();
          if (u < 1) { ctx.translate(j * bw + bw / 2, 0); ctx.scale(Math.max(0.02, Math.abs(Math.cos(Math.PI * (1 - u) / 2))), 1); ctx.translate(-(j * bw + bw / 2), 0); }
          ctx.drawImage(cur, 0, 0);
          if (u < 1) { ctx.fillStyle = X.IK(0.25 * (1 - u)); ctx.fillRect(j * bw, 0, bw, P.h); }
          ctx.restore();
        }
      } else if (tr === 'ink') {                                     // 지폐 판 → 어두운 바탕: 짙은 잉크가 한 점에서 번져 화면을 덮음 (번진 자리로 새 장면)
        ctx.drawImage(old, 0, 0);
        const e = M.ease.inOutCubic(k), [cx, cy] = b.vis.inkAt || [P.w * 0.32, P.h * 0.62], R = e * Math.hypot(P.w, P.h) * 0.95;
        const blob = (rr) => { ctx.beginPath(); for (let a = 0; a <= 360; a += 3) { const th = a * Math.PI / 180, q = rr * (1 + 0.16 * Math.sin(7 * th + 1.3) + 0.09 * Math.sin(13 * th - 0.7) + 0.05 * Math.sin(29 * th));
          const x = cx + Math.cos(th) * q, y = cy + Math.sin(th) * q; a ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.closePath(); };
        ctx.save(); blob(R * 1.06); ctx.fillStyle = 'rgba(8,14,11,0.55)'; ctx.fill(); ctx.restore();          // 번지는 가장자리 (옅은 잉크 테)
        ctx.save(); blob(R); ctx.clip(); ctx.drawImage(cur, 0, 0); ctx.restore();
      } else if (tr === 'lift') {                                    // 어두운 바탕 → 밝은 바탕: 금고 문이 열리듯 가운데 세로 빛이 퍼짐
        ctx.drawImage(old, 0, 0);
        const e = M.ease.inOutCubic(k), half = e * P.w * 0.52, cx = P.w / 2;
        ctx.save(); ctx.beginPath(); ctx.rect(cx - half, 0, half * 2, P.h); ctx.clip(); ctx.drawImage(cur, 0, 0); ctx.restore();
        [-1, 1].forEach((sd) => { const x = cx + sd * half, g = ctx.createLinearGradient(x - 90 * sd, 0, x + 30 * sd, 0);
          g.addColorStop(0, 'rgba(255,240,205,0)'); g.addColorStop(0.75, `rgba(255,240,205,${0.75 * (1 - e)})`); g.addColorStop(1, 'rgba(255,240,205,0)');
          ctx.fillStyle = g; ctx.fillRect(Math.min(x - 90 * sd, x + 30 * sd), 0, 120, P.h); });
      } else if (tr === 'resolve') {                                 // → 진짜 사진: 판화 선(가로줄)이 굵어지며 사진이 드러남
        ctx.drawImage(old, 0, 0);
        const e = M.ease.inOutSine(k), sp = 9, th = Math.min(sp, e * sp * 1.15);
        if (th >= sp) ctx.drawImage(cur, 0, 0);
        else { ctx.save(); ctx.beginPath(); for (let y = 0; y < P.h; y += sp) { const wv = Math.sin(y * 0.05 + k * 4) * 2; ctx.rect(0, y + wv + (sp - th) / 2, P.w, th); } ctx.clip(); ctx.drawImage(cur, 0, 0); ctx.restore(); }
      } else if (tr === 'iris') {                                    // → 확대경: 둥근 렌즈가 커지며 화면이 됨 (놋쇠 테)
        ctx.drawImage(old, 0, 0);
        const e = M.ease.inOutCubic(k), [cx, cy] = b.vis.irisAt || [P.w * 0.3, P.h * 0.4], R = 40 + e * Math.hypot(P.w, P.h);
        ctx.save(); ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.clip(); ctx.drawImage(cur, 0, 0); ctx.restore();
        if (k < 0.95) { ctx.save(); ctx.strokeStyle = '#60421a'; ctx.lineWidth = 22; ctx.beginPath(); ctx.arc(cx, cy, R + 11, 0, Math.PI * 2); ctx.stroke();
          ctx.strokeStyle = '#cca658'; ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(cx, cy, R + 4, 0, Math.PI * 2); ctx.stroke(); ctx.restore(); }
      } else if (tr === 'glow') {                                    // → 빛에 비춤: 화면이 하얗게 밝아졌다 비친 종이로
        const a = k < 0.5 ? M.ease.inOutSine(k / 0.5) : 1 - M.ease.inOutSine((k - 0.5) / 0.5);
        ctx.drawImage(k < 0.5 ? old : cur, 0, 0);
        const g = ctx.createRadialGradient(P.w / 2, P.h * 0.45, 0, P.w / 2, P.h * 0.45, P.w * 0.7);
        g.addColorStop(0, `rgba(255,252,242,${a})`); g.addColorStop(1, `rgba(250,236,205,${a * 0.85})`); ctx.fillStyle = g; ctx.fillRect(0, 0, P.w, P.h);
      } else if (tr === 'tv') {                                      // 70년대 TV 채널 돌림: 앞 화면이 가로줄로 접혀 꺼짐 → 지지직 → 새 화면이 위로 굴렀다 잡힘 (2026-12-08 볼커 편)
        ctx.fillStyle = '#050605'; ctx.fillRect(0, 0, P.w, P.h);
        if (k < 0.34) { const e = M.ease.inCubic(k / 0.34), sy = Math.max(0.006, 1 - e);
          ctx.save(); ctx.translate(0, P.h / 2); ctx.scale(1, sy); ctx.translate(0, -P.h / 2); ctx.filter = `brightness(${1 + e * 1.5})`; ctx.drawImage(old, 0, 0); ctx.restore(); ctx.filter = 'none'; }
        if (k > 0.28 && k < 0.62) { const a = Math.sin(Math.PI * M.seg(k, 0.28, 0.62)), r = M.rng(Math.floor(t * 30) + 5);
          ctx.save(); ctx.globalAlpha = 0.85 * a; for (let y = 0; y < P.h; y += 6) { const v = Math.floor(40 + r() * 200); ctx.fillStyle = `rgb(${v},${v},${v})`; ctx.fillRect((r() - 0.5) * 40, y, P.w + 40, 6); } ctx.restore(); }
        if (k > 0.5) { const e = M.ease.outCubic(M.seg(k, 0.5, 1)), roll = (1 - e) * P.h * 0.55;
          ctx.save(); ctx.globalAlpha = Math.min(1, M.seg(k, 0.5, 0.62) * 1.5); ctx.drawImage(cur, 0, -roll); if (roll > 1) ctx.drawImage(cur, 0, P.h - roll + 10); ctx.restore();
          if (roll > 1) { ctx.fillStyle = '#050605'; ctx.fillRect(0, P.h - roll, P.w, 10); } }
      } else if (tr === 'leak') {                                    // 필름 빛샘: 따뜻한 주황빛이 번져 하얗게 탔다가 새 장면 (70년대 필름)
        const a = k < 0.5 ? M.ease.inOutSine(k / 0.5) : 1 - M.ease.inOutSine((k - 0.5) / 0.5);
        ctx.drawImage(k < 0.5 ? old : cur, 0, 0);
        ctx.save(); ctx.globalCompositeOperation = 'screen';
        const g = ctx.createRadialGradient(P.w * (0.1 + 0.5 * k), P.h * 0.3, 0, P.w * (0.1 + 0.5 * k), P.h * 0.3, P.w * 0.9);
        g.addColorStop(0, `rgba(255,236,200,${a})`); g.addColorStop(0.4, `rgba(255,140,50,${a * 0.85})`); g.addColorStop(1, `rgba(170,40,20,${a * 0.5})`);
        ctx.fillStyle = g; ctx.fillRect(0, 0, P.w, P.h); ctx.restore();
      } else if (tr === 'black') {                                   // 검게 어두워졌다가 새 장면이 밝아짐 (장이 바뀔 때)
        const a = k < 0.45 ? M.ease.inOutSine(k / 0.45) : 1 - M.ease.inOutSine(M.seg(k, 0.55, 1));
        ctx.drawImage(k < 0.5 ? old : cur, 0, 0);
        ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.fillRect(0, 0, P.w, P.h);
      }
    }
    ctx.restore();
    // 필름 결 · 훅 번쩍
    ctx.save(); ctx.beginPath(); ctx.rect(P.x, P.y, P.w, P.h); ctx.clip();
    const cine = X.ST.name === 'cine';
    if (cine && b.vis.atmos !== false) X.atmos(ctx, b.vis.atmos || {});   // 실사 다큐: 빛줄기·먼지·연기·빛 번짐 (색보정 전에 깔아 같은 색으로)
    X.post(ctx);                                                     // 그림체 색 입히기 (기본 그림체는 그대로)
    if (b.vis.film) X.film(ctx, typeof b.vis.film === 'number' ? b.vis.film : 1);
    if (b.vis.glow !== false && !cine && !X.L.mijoo) X.glow(ctx, b.vis.dark);   // 미주일기: 흐르는 빛 얼룩 없음
    X.grain(ctx, cine || b.vis.dark || b.vis.bg === 'desk');
    const ha = b.t0 + (b.hook_at || 0);
    if (!X.L.mijoo && b.hook && t >= ha && t - ha < 0.25) { ctx.fillStyle = `rgba(255,252,240,${0.22 * Math.exp(-(t - ha) / 0.07)})`; ctx.fillRect(P.x, P.y, P.w, P.h); }
    ctx.restore();
    // 마스코트 개미 + 한마디
    const ha2 = b.hook_at || 0;
    const mood = b.react || (b.hook && age >= ha2 - 0.05 ? 'shock' : 'idle');
    let hop = b.hook && b.t0 > 0 ? Math.sin(M.seg(age, ha2, ha2 + 0.36) * Math.PI) * 18 : 0;
    // 가로 롱폼: 새 장(chap)이 시작되면 개미가 왼쪽 밖에서 총총 걸어 들어옴 (0.8초)
    let mx = X.L.mascot.x;
    if (X.L.wide && b.chap && i > 0 && b.gs === b.t0) {
      const wk = M.seg(t - b.t0, 0.15, 0.95);
      if (wk < 1) { mx = M.lerp(-140, X.L.mascot.x, M.ease.outCubic(wk)); hop += Math.abs(Math.sin(wk * Math.PI * 5)) * 10; }
    }
    const ant = D.mascot !== false;
    if (M.MASCOT && ant) M.MASCOT.draw(ctx, mx, X.L.mascot.y - hop, X.L.mascot.s, mood, t);
    if (ant && b.prop && X.I && X.I[b.prop.name || b.prop]) {                 // 개미 소품 (돋보기·다이아몬드·돈다발 …): 손 옆에서 톡 나와 살랑
      const pr = b.prop.name ? b.prop : { name: b.prop }, pk = M.ease.outBack(M.seg(age, 0.15, 0.45)), sw = Math.sin(t * 3.1) * 0.08;
      if (pk > 0) { ctx.save(); ctx.translate(mx + 78, X.L.mascot.y - 118 - hop + Math.sin(t * 2.2) * 4); ctx.rotate(sw); ctx.scale(pk, pk);
        X.I[pr.name](ctx, 0, 0, pr.s || 0.32, pr.o || {}); ctx.restore(); }
    }
    if (ant && b.quip) {
      const qa = age - b.quip.t, out = M.seg(qa, 2.0, 2.3);
      if (qa >= 0 && out < 1) { ctx.save(); ctx.globalAlpha = 1 - out; X.bubble(ctx, mx + 120 + 0, X.L.mascot.y - 150, b.quip.s, M.seg(qa, 0, 0.22)); ctx.restore(); }
    }
    if (X.L.wide && X.L.tab) {                                        // 가로 롱폼: 제목 대신 왼쪽 위 장 이름표 (비트의 chap, '' 이면 숨김)
      let ch = null, ct = 0;
      for (let j = 0; j <= i; j++) { const c = B[j].chap; if (c != null && c !== ch) { ch = c; ct = B[j].t0; } }
      if (ch) X.tab(ctx, ch, M.seg(t - ct, 0.1, 0.5));
    } else X.title(ctx, D.title);
    // 자막: 쪽(page)마다, 말하는 순간 낱말이 톡 (크게, 패널 바로 아래)
    const caps = b.caps || (b.cap ? [[0, b.cap]] : []);
    let k = -1;
    caps.forEach(([a], j) => { if (age >= a - 1e-6) k = j; });
    if (k >= 0) {
      const [at, s] = caps[k];
      const tm = b.capT && b.capT[k] ? b.capT[k].map((x) => x - at) : null;
      if (X.L.mint) X.mintTheme(X.themeOf ? X.themeOf(b) : (b.vis.theme || 'green'));   // 지폐 판: 자막 띠도 지금 장면의 지폐 색·바탕
      const C2 = X.L.cap;
      M.LAB.caption(ctx, s, i === 0 && k === 0 && !tm ? 1 : age - at, { times: tm, size: C2.size, y: C2.y, lh: C2.lh, w: C2.w, mid: C2.mid, box: C2.box,
        boxColor: C2.boxColor, color: C2.color, font: C2.font, weight: C2.weight });
    }
  }
  return { init, frame };
})();
