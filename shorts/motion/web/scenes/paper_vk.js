// scenes/paper_vk.js — 경제 롱폼 3편 '대통령 대 중앙은행'(1970년대 물가와 볼커) 전용 조각 (2026-12-08). 모두 제 색(X.RAWC).
//   인물: nixon · burns(파이프) · ford(WIN 배지) · carter(카디건) · volcker(시가·큰 키) · reagan · 70년대 보통 사람(builder·farmer·driver·shopper)
//   vk_tv     나무 상자 브라운관 TV — 화면에 사진·옛 영상(주사선·둥근 화면·번짐), 켜짐·채널 돌림(지지직)·아래 자막 띠
//   vk_room   70년대 거실 (나무 벽판·갈색 카펫·스탠드) — TV 뒤 배경
//   vk_flap   플랩 숫자판 (공항·은행 전광판처럼 숫자가 촤라락 넘어가 멈춤) — 금리·물가·기름값
//   vk_tape   릴 테이프 녹음기 (백악관 녹음테이프) — 릴이 돌고 바늘이 흔들림
//   vk_gauge  물가 계기판 (반원 눈금 + 빨간 구간, 바늘이 넘어가 흔들리며 멈춤)
//   vk_tags   가격표 총 스티커가 물건 위에 겹겹이 붙음 (해마다 오른 값)
//   vk_bill   100달러 지폐가 산 물건만큼 줄어듦 (구매력) — 그린 지폐(실제 지폐 사진 아님)
//   vk_grade  시대 색: '70' 코다크롬(따뜻·자홍 그늘·빛샘·먼지) · '80' 차갑고 단단하게
//   vk_lower  70년대 TV 아래 자막 띠 (노란 글자)
'use strict';
(() => {
  const X = M.PAPER, D = X.D;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const at = (info, v) => (v == null ? 0 : typeof v === 'number' ? info.at(0) + v : info.at(v));
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const seg = (v, a, b) => clamp((v - a) / (b - a));
  const eo = (k) => 1 - Math.pow(1 - k, 3);
  const eback = (k) => { const c = 1.6; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
  const OUT = '#2a211c', SANS = '"Pretendard", sans-serif', HAHM = '"Hahmlet", serif', BHS = '"BlackHanSans", "Pretendard", sans-serif';

  // ============================================================ 인물 (실제 인물을 닮게 단순화한 일러스트)
  const P = X.grP || {};
  Object.assign(P, {
    nixon: { skin: '#eec39c', hair: 'wave', hairC: '#3b3029', beard: null, coat: '#2d3442', lapel: '#252b37', shirt: '#f2f1ec', tie: 'tie', tieC: '#5a2430', brow: '#2c231d', nose: 'big', jowls: true, smile: 0.2, pin: 'flag' },
    burns: { skin: '#efcaa8', hair: 'part', hairC: '#e9e6df', beard: null, coat: '#3a3530', lapel: '#302b27', shirt: '#f3f0e8', tie: 'tie', tieC: '#3d4a5c', brow: '#bdb6aa', glasses: true, mouth: 'pipe', smile: 0.15 },
    ford: { skin: '#f0c7a2', hair: 'side', hairC: '#b9a37a', beard: null, coat: '#33415a', lapel: '#2a364b', shirt: '#f2f1ec', tie: 'tie', tieC: '#7a2a2a', brow: '#8a7656', smile: 0.6, pin: 'win' },
    carter: { skin: '#f1c6a0', hair: 'side', hairC: '#9a7650', beard: null, coat: '#b49a6e', lapel: '#a08758', shirt: '#eef0f2', tie: 'tie', tieC: '#2f4a6e', brow: '#7a5a3c', smile: 0.9, sweater: true },
    volcker: { skin: '#eec9a6', hair: 'bald', hairC: '#9c9890', beard: null, coat: '#30343a', lapel: '#272a30', shirt: '#eef0f2', tie: 'tie', tieC: '#4a4f58', brow: '#6e6a62', glasses: true, mouth: 'cigar', smile: 0.1 },
    reagan: { skin: '#f0c4a0', hair: 'wave', hairC: '#3e2a1e', beard: null, coat: '#2c3140', lapel: '#232835', shirt: '#f3f2ee', tie: 'tie', tieC: '#8a2430', brow: '#3a281c', smile: 0.7 },
    builder: { skin: '#e3b48c', hair: 'hat', hairC: '#5a4030', hatC: '#e8c23a', beard: 'stubble', coat: '#7a5a3a', lapel: '#6a4c30', shirt: '#c9553a', tie: null, braces: null, brow: '#4a3424', smile: 0.2 },
    farmer: { skin: '#dcaa82', hair: 'hat', hairC: '#6a4a30', hatC: '#c9a25a', beard: null, coat: '#3e5a86', lapel: '#334c72', shirt: '#b8473a', tie: null, braces: '#3e5a86', brow: '#5a3c26' },
    driver: { skin: '#eebf98', hair: 'messy', hairC: '#6a4426', beard: null, coat: '#8a5a32', lapel: '#7a4c28', shirt: '#e6cf8f', tie: null, brow: '#4e3420', smile: 0.2 },
    shopper: { skin: '#f2c9a6', hair: 'bob', hairC: '#7a4a2a', beard: null, coat: '#c87a3a', lapel: '#b66a2e', shirt: '#f3e2b5', tie: null, sweater: true, brow: '#5a3820', smile: 0.4 },
  });

  // 단발 (70년대 여성 머리) — paper_gr 의 head() 가 모르는 모양은 여기서 (뒤·앞 두 번)
  X.grHair = X.grHair || {};
  X.grHair.bob = (ctx, p, front) => {
    ctx.fillStyle = p.hairC; ctx.strokeStyle = OUT; ctx.lineWidth = 5;
    ctx.beginPath();
    if (!front) { ctx.moveTo(-140, 90); ctx.bezierCurveTo(-170, -60, -110, -170, 0, -172); ctx.bezierCurveTo(110, -170, 170, -60, 140, 90); ctx.quadraticCurveTo(0, 120, -140, 90); }
    else { ctx.moveTo(-118, 10); ctx.bezierCurveTo(-130, -120, -60, -168, 0, -166); ctx.bezierCurveTo(70, -168, 132, -120, 118, 10); ctx.bezierCurveTo(96, -70, 40, -92, 0, -84); ctx.bezierCurveTo(-46, -96, -100, -70, -118, 10); }
    ctx.closePath(); ctx.fill(); ctx.stroke();
  };

  // 옷깃 배지
  X.grPin = (ctx, kind) => {
    ctx.save(); ctx.translate(-118, 70);
    if (kind === 'win') {
      ctx.fillStyle = '#c8202a'; ctx.beginPath(); ctx.arc(0, 0, 30, 0, Math.PI * 2); ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = OUT; ctx.stroke();
      ctx.fillStyle = '#fff'; ctx.font = `900 22px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('WIN', 0, 1);
    } else if (kind === 'flag') {
      ctx.fillStyle = '#f3f1ea'; ctx.fillRect(-18, -12, 36, 24); ctx.fillStyle = '#b2232f'; for (let i = 0; i < 4; i++) ctx.fillRect(-18, -12 + i * 6.5, 36, 3);
      ctx.fillStyle = '#2b3a6b'; ctx.fillRect(-18, -12, 16, 12); ctx.lineWidth = 2; ctx.strokeStyle = OUT; ctx.strokeRect(-18, -12, 36, 24);
    }
    ctx.restore();
  };
  // 입에 문 것
  X.grMouth = (ctx, kind, x, y) => {
    ctx.save(); ctx.translate(x, y); ctx.lineCap = 'round';
    if (kind === 'pipe') {
      ctx.strokeStyle = OUT; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(-6, 2); ctx.quadraticCurveTo(40, 18, 70, 18); ctx.stroke();
      ctx.strokeStyle = '#3a2a20'; ctx.lineWidth = 9; ctx.stroke();
      ctx.fillStyle = '#6a3e22'; ctx.beginPath(); ctx.roundRect(58, -26, 40, 54, 10); ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = OUT; ctx.stroke();
      ctx.fillStyle = '#2a1a12'; ctx.beginPath(); ctx.ellipse(78, -24, 16, 6, 0, 0, Math.PI * 2); ctx.fill();
    } else if (kind === 'cigar') {
      ctx.strokeStyle = OUT; ctx.lineWidth = 20; ctx.beginPath(); ctx.moveTo(-4, 4); ctx.lineTo(84, 18); ctx.stroke();
      ctx.strokeStyle = '#7a4a26'; ctx.lineWidth = 12; ctx.stroke();
      ctx.strokeStyle = '#b8b2a8'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(78, 17); ctx.lineTo(88, 19); ctx.stroke();
      ctx.strokeStyle = '#d4a23a'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(14, 7); ctx.lineTo(22, 8); ctx.stroke();
    }
    ctx.restore();
  };

  // 손에 든 물건 (paper_gr 의 X.grProp 를 넓힘)
  const base = X.grProp;
  const blob = (ctx, fn, fill, w = 5) => { ctx.beginPath(); fn(); ctx.fillStyle = fill; ctx.fill(); if (w) { ctx.lineWidth = w; ctx.strokeStyle = OUT; ctx.stroke(); } };
  X.grProp = (ctx, kind, hx, hy, e, noHand) => {
    const mine = { win: 1, lumber: 1, key: 1, gascan: 1, mic: 1, reel: 1, bill: 1, sign: 1, cigar: 1, pipe: 1 };
    if (!mine[kind]) return base(ctx, kind, hx, hy, e, noHand);
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-0.35 + 0.35 * e);
    if (kind === 'win') {                                             // WIN 배지 (크게)
      blob(ctx, () => { ctx.arc(0, -120, 92, 0, Math.PI * 2); }, '#c8202a', 6);
      blob(ctx, () => { ctx.arc(0, -120, 74, 0, Math.PI * 2); }, '#f4f1e8', 4);
      ctx.fillStyle = '#c8202a'; ctx.font = `900 64px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('WIN', 0, -116);
    } else if (kind === 'lumber') {                                   // 2×4 각목 (주택업자들이 연준에 보낸 것)
      ctx.rotate(0.5); blob(ctx, () => { ctx.rect(-26, -330, 52, 330); }, '#d9b27a', 5); if (noHand && M.recLocal) M.recLocal(ctx, -26, -330, 26, 0, { t: 'gr_prop', surf: 1 });   // 글을 적는 판 → 빈 판 검사
      ctx.strokeStyle = 'rgba(120,80,40,0.5)'; ctx.lineWidth = 3; for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(-18 + i * 9, -320); ctx.lineTo(-14 + i * 9, -10); ctx.stroke(); }
    } else if (kind === 'key') {                                      // 집·차 열쇠
      blob(ctx, () => { ctx.arc(0, -150, 46, 0, Math.PI * 2); }, '#d8b84a', 5);
      blob(ctx, () => { ctx.arc(0, -150, 18, 0, Math.PI * 2); }, '#f4efe2', 4);
      blob(ctx, () => { ctx.rect(-10, -106, 20, 110); ctx.rect(10, -40, 26, 14); ctx.rect(10, -14, 20, 12); }, '#d8b84a', 4);
    } else if (kind === 'gascan') {                                   // 기름통
      blob(ctx, () => { ctx.roundRect(-80, -230, 160, 190, 14); }, '#c4302a', 6);
      blob(ctx, () => { ctx.rect(-30, -262, 30, 34); }, '#8a8f96', 4);
      ctx.lineWidth = 10; ctx.strokeStyle = OUT; ctx.beginPath(); ctx.moveTo(-50, -230); ctx.quadraticCurveTo(10, -300, 60, -230); ctx.stroke();
    } else if (kind === 'mic') {                                      // 연설 마이크 묶음
      for (let i = -1; i <= 1; i++) { ctx.save(); ctx.rotate(i * 0.18); blob(ctx, () => { ctx.rect(-8, -220, 16, 180); }, '#3a3d44', 3); blob(ctx, () => { ctx.ellipse(0, -232, 22, 30, 0, 0, Math.PI * 2); }, '#5a5e66', 4); ctx.restore(); }
    } else if (kind === 'reel') {                                     // 테이프 릴
      blob(ctx, () => { ctx.arc(0, -140, 100, 0, Math.PI * 2); }, '#b9bcc2', 6);
      blob(ctx, () => { ctx.arc(0, -140, 70, 0, Math.PI * 2); }, '#4a3426', 4);
      for (let i = 0; i < 3; i++) { ctx.save(); ctx.translate(0, -140); ctx.rotate(i * 2.094); blob(ctx, () => { ctx.ellipse(0, -44, 14, 22, 0, 0, Math.PI * 2); }, '#e9ecef', 3); ctx.restore(); }
    } else if (kind === 'bill') {                                     // 지폐 한 장 (그림)
      blob(ctx, () => { ctx.rect(-130, -220, 260, 120); }, '#cfdcc0', 5);
      ctx.strokeStyle = '#3e5a3a'; ctx.lineWidth = 3; ctx.strokeRect(-118, -208, 236, 96);
      ctx.fillStyle = '#3e5a3a'; ctx.font = `800 44px ${HAHM}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('$', 0, -158);
    } else if (kind === 'sign') {                                     // 시위 손팻말 (빈 판 + 굵은 줄)
      blob(ctx, () => { ctx.rect(-10, -300, 20, 300); }, '#b98a52', 4);
      blob(ctx, () => { ctx.rect(-150, -460, 300, 180); }, '#f4efe2', 6); if (noHand && M.recLocal) M.recLocal(ctx, -150, -460, 150, -280, { t: 'gr_prop', surf: 1 });
      ctx.fillStyle = '#b2232f'; ctx.font = `900 64px ${BHS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('금리!', 0, -370);
    } else if (kind === 'cigar' || kind === 'pipe') { X.grMouth(ctx, kind, -40, -120); }
    if (!noHand) blob(ctx, () => { ctx.ellipse(0, 0, 32, 36, 0, 0, Math.PI * 2); }, (X.grP && X.grP._skin) || '#efc8a2', 5);
    ctx.restore();
  };

  // ============================================================ 공용: 그림·옛 영상의 지금 프레임, 꽉 채워 자르기
  function srcOf(it, age) {
    if (it.clip) {
      const cl = X.clips && X.clips[it.clip]; if (!cl) return null;
      const fi = it.frame != null ? it.frame : Math.floor(Math.max(0, age) * cl.fps * (it.rate || 1)) % (it.loop ? cl.n : 1e9);
      return cl.get(Math.min(cl.n - 1, fi));
    }
    return X.imgs[it.img] || null;
  }
  function cropOf(img, W, H, z, fx, fy) {
    const iw = img.videoWidth || img.naturalWidth || img.width, ih = img.videoHeight || img.naturalHeight || img.height;
    let sw, sh; if (iw / ih > W / H) { sh = ih; sw = ih * W / H; } else { sw = iw; sh = iw * H / W; }
    sw /= z; sh /= z;
    const cx = (fx == null ? 0.5 : fx) * iw, cy = (fy == null ? 0.5 : fy) * ih;
    return [clamp(cx - sw / 2, 0, iw - sw), clamp(cy - sh / 2, 0, ih - sh), sw, sh];
  }
  X.srcOf = srcOf; X.cropOf = cropOf;                                // 세트의 화면(scenes/paper_set.js)도 같은 방식으로 그림·옛 영상을 채움
  function recBox(ctx, x0, y0, x1, y1, t, extra) {
    if (!M.RECA || ctx.globalAlpha <= 0.3) return;
    const m = ctx.getTransform(), q = [[x0, y0], [x1, y1]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
    M.RECA.push({ k: 'm', t, ...(extra || {}), b: [Math.min(q[0][0], q[1][0]), Math.min(q[0][1], q[1][1]), Math.max(q[0][0], q[1][0]), Math.max(q[0][1], q[1][1])].map(Math.round) });
  }
  function recText(ctx, x0, y0, x1, y1, t) {
    if (!M.RECA || ctx.globalAlpha <= 0.3) return;
    const m = ctx.getTransform(), q = [[x0, y0], [x1, y1]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
    M.RECA.push({ k: 't', t, plate: 1, b: [Math.min(q[0][0], q[1][0]), Math.min(q[0][1], q[1][1]), Math.max(q[0][0], q[1][0]), Math.max(q[0][1], q[1][1])].map(Math.round) });
  }
  const NOISE = {};
  function noise(w, h, seed) {                                       // 지지직 잡음 판 (몇 장을 돌려 씀)
    const key = `${w}x${h}_${seed % 6}`;
    if (!NOISE[key]) {
      const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'), im = g.createImageData(w, h), r = M.rng(seed % 6 + 31);
      for (let i = 0; i < w * h; i++) { const v = 40 + r() * 215; im.data[i * 4] = v; im.data[i * 4 + 1] = v; im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
      g.putImageData(im, 0, 0); NOISE[key] = c;
    }
    return NOISE[key];
  }
  function woodFill(ctx, x, y, w, h, base, seed) {                   // 나무결 (호두나무 TV 상자·벽판)
    ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
    ctx.fillStyle = base; ctx.fillRect(x, y, w, h);
    const r = M.rng(seed || 5); ctx.globalAlpha = 0.22; ctx.strokeStyle = '#1e120a';
    for (let i = 0; i < Math.max(8, w / 18); i++) {
      const yy = y + r() * h, amp = 4 + r() * 10, ph = r() * 6; ctx.lineWidth = 1 + r() * 2.5; ctx.beginPath();
      for (let xx = x; xx <= x + w; xx += 20) { const v = yy + Math.sin(xx / (60 + r() * 30) + ph) * amp; xx === x ? ctx.moveTo(xx, v) : ctx.lineTo(xx, v); } ctx.stroke();
    }
    ctx.restore();
  }

  // ============================================================ vk_tv
  // {w(상자 너비, 기본 900), img|clip, src:[[t, {img|clip|grade|fx|fy}]…](채널), on:초(켜짐), grade, zoom:[a,b], fx, fy, rate, loop,
  //  stand:true(다리), label:{s, t, sub}(아래 자막 띠), knob:true, glow}
  RAW('vk_tv', (ctx, it, k, age, info) => {
    const W = it.w || 900, H = W * 0.74, sw = W * 0.7, sh = H * 0.78, sx = -W / 2 + W * 0.06, sy = -H / 2 + H * 0.11;
    // 지금 채널
    let cur = it, chT = -1;
    (it.src || []).forEach(([t, s]) => { const T = at(info, t); if (age >= T) { cur = { ...it, ...s, img: s.img, clip: s.clip }; chT = T; } });
    const onT = it.on == null ? -1 : at(info, it.on);
    // 그림자 + 다리
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 24;
    if (it.stand !== false) { ctx.fillStyle = '#2a1a10'; [-1, 1].forEach((s) => { ctx.beginPath(); ctx.moveTo(s * W * 0.36, H / 2 - 4); ctx.lineTo(s * W * 0.4, H / 2 + H * 0.22); ctx.lineTo(s * W * 0.37, H / 2 + H * 0.22); ctx.lineTo(s * W * 0.32, H / 2 - 4); ctx.closePath(); ctx.fill(); }); }
    ctx.fillStyle = '#5a361c'; ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 26); ctx.fill(); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 26); ctx.clip(); woodFill(ctx, -W / 2, -H / 2, W, H, '#6a4122', 11); ctx.restore();
    ctx.lineWidth = 5; ctx.strokeStyle = '#24150b'; ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 26); ctx.stroke();
    // 오른쪽 조작판: 스피커 망 + 채널 다이얼 2개
    const px = sx + sw + W * 0.035, pw = W / 2 - px - W * 0.035;
    ctx.fillStyle = '#2b2622'; ctx.beginPath(); ctx.roundRect(px, sy, pw, sh, 12); ctx.fill();
    ctx.strokeStyle = 'rgba(200,180,150,0.22)'; ctx.lineWidth = 2; for (let yy = sy + sh * 0.5; yy < sy + sh - 10; yy += 10) { ctx.beginPath(); ctx.moveTo(px + 10, yy); ctx.lineTo(px + pw - 10, yy); ctx.stroke(); }
    [0.16, 0.36].forEach((u, i) => {
      const kx = px + pw / 2, ky = sy + sh * u, kr = pw * 0.32, rot = (i === 0 && chT >= 0 ? Math.min(1, (age - chT) / 0.25) * 0.9 : 0) + i * 0.6;
      ctx.fillStyle = '#c9c2b4'; ctx.beginPath(); ctx.arc(kx, ky, kr, 0, Math.PI * 2); ctx.fill(); ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.stroke();
      ctx.save(); ctx.translate(kx, ky); ctx.rotate(rot); ctx.fillStyle = '#3a3530'; ctx.fillRect(-kr * 0.15, -kr * 0.95, kr * 0.3, kr * 1.9); ctx.restore();
    });
    // 화면 (둥근 모서리 브라운관)
    const R = Math.min(sw, sh) * 0.12;
    const scr = () => { ctx.beginPath(); ctx.moveTo(sx + R, sy - 6); ctx.quadraticCurveTo(sx + sw / 2, sy - 16, sx + sw - R, sy - 6); ctx.quadraticCurveTo(sx + sw + 6, sy - 6, sx + sw + 6, sy + R);
      ctx.quadraticCurveTo(sx + sw + 14, sy + sh / 2, sx + sw + 6, sy + sh - R); ctx.quadraticCurveTo(sx + sw + 6, sy + sh + 6, sx + sw - R, sy + sh + 6); ctx.quadraticCurveTo(sx + sw / 2, sy + sh + 16, sx + R, sy + sh + 6);
      ctx.quadraticCurveTo(sx - 6, sy + sh + 6, sx - 6, sy + sh - R); ctx.quadraticCurveTo(sx - 14, sy + sh / 2, sx - 6, sy + R); ctx.quadraticCurveTo(sx - 6, sy - 6, sx + R, sy - 6); ctx.closePath(); };
    ctx.save(); ctx.lineWidth = 18; ctx.strokeStyle = '#1b1612'; scr(); ctx.stroke(); scr(); ctx.clip();
    ctx.fillStyle = '#0c0f0d'; ctx.fillRect(sx - 20, sy - 20, sw + 40, sh + 40);
    const ka = onT >= 0 ? age - onT : 9;                              // 켜짐: 가운데 가로줄이 펴짐
    const vOpen = ka < 0 ? 0 : clamp(ka / 0.35), sinceCh = chT >= 0 ? age - chT : 9;
    const im = srcOf(cur, chT >= 0 ? age - chT : age);
    if (im && im.width && vOpen > 0) {
      const z = M.lerp(...(cur.zoom || [1.02, 1.1]), M.ease.inOutSine(seg(age, 0, 9)));
      const [a, b, c, d] = cropOf(im, sw, sh, z, cur.fx, cur.fy);
      ctx.save(); ctx.translate(sx + sw / 2, sy + sh / 2); ctx.scale(1, Math.max(0.004, eo(vOpen))); ctx.translate(-(sx + sw / 2), -(sy + sh / 2));
      const roll = sinceCh < 0.5 ? (1 - eo(sinceCh / 0.5)) * sh * 0.9 : 0;     // 채널 바꾸면 화면이 위로 굴렀다가 잡힘
      ctx.filter = cur.grade || it.grade || 'saturate(1.15) contrast(1.08) sepia(0.12)';
      ctx.drawImage(im, a, b, c, d, sx, sy - roll, sw, sh);
      if (roll) ctx.drawImage(im, a, b, c, d, sx, sy - roll + sh + 8, sw, sh);
      ctx.filter = 'none'; ctx.restore();
      if (vOpen < 1) { ctx.fillStyle = `rgba(255,255,255,${0.9 * (1 - vOpen)})`; ctx.fillRect(sx, sy + sh / 2 - 3, sw, 6); }
    }
    if (sinceCh >= 0 && sinceCh < 0.22) {                               // 채널 사이 지지직
      const n = noise(240, 180, Math.floor(age * 30)); ctx.globalAlpha = 0.9 * (1 - sinceCh / 0.22); ctx.drawImage(n, sx, sy, sw, sh); ctx.globalAlpha = 1;
    }
    // 주사선 + 굴러가는 띠 + 가장자리 어둠 + 유리 반사
    ctx.globalAlpha = 0.16; ctx.fillStyle = '#000'; for (let yy = sy; yy < sy + sh; yy += 4) ctx.fillRect(sx - 10, yy, sw + 20, 2); ctx.globalAlpha = 1;
    const bandY = sy + ((age * 90) % (sh + 200)) - 100, gb = ctx.createLinearGradient(0, bandY - 60, 0, bandY + 60);
    gb.addColorStop(0, 'rgba(255,255,255,0)'); gb.addColorStop(0.5, 'rgba(255,255,255,0.05)'); gb.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = gb; ctx.fillRect(sx - 10, bandY - 60, sw + 20, 120);
    const gv = ctx.createRadialGradient(sx + sw / 2, sy + sh / 2, Math.min(sw, sh) * 0.3, sx + sw / 2, sy + sh / 2, Math.max(sw, sh) * 0.72);
    gv.addColorStop(0, 'rgba(0,0,0,0)'); gv.addColorStop(1, 'rgba(0,0,0,0.6)'); ctx.fillStyle = gv; ctx.fillRect(sx - 20, sy - 20, sw + 40, sh + 40);
    const gl = ctx.createLinearGradient(sx, sy, sx + sw * 0.6, sy + sh * 0.6); gl.addColorStop(0, 'rgba(255,255,255,0.13)'); gl.addColorStop(0.4, 'rgba(255,255,255,0.0)');
    ctx.fillStyle = gl; ctx.fillRect(sx - 10, sy - 10, sw + 20, sh + 20);
    ctx.restore();
    // 겹침 검사·사진 띠: 화면이 사진 상자
    recBox(ctx, sx, sy, sx + sw, sy + sh, 'nx_cine');
    if (X.L.mint) { const m = ctx.getTransform(); X.MR.push([m.e + sx * m.a, m.f + sy * m.d, m.e + (sx + sw) * m.a, m.f + (sy + sh) * m.d]); }
    recBox(ctx, -W / 2, -H / 2, W / 2, H / 2, 'vk_tv');
    X.screen(ctx, sx, sy, sx + sw, sy + sh);                           // portal 전환: 이 TV 화면 속으로 들어가 화면 가득
    // 아래 자막 띠 (70년대 방송: 노란 글자 + 검은 띠)
    if (it.label) {
      const L = it.label, kk = seg(age, at(info, L.t || 0.4), at(info, L.t || 0.4) + 0.3); if (kk > 0) {
        const fs = L.size || 44, ly = sy + sh - fs * 1.15;
        ctx.save(); ctx.globalAlpha *= kk; ctx.font = `800 ${fs}px ${SANS}`; const tw = ctx.measureText(L.s).width;
        ctx.fillStyle = 'rgba(10,10,14,0.72)'; ctx.fillRect(sx + 24, ly - fs * 0.7, tw + 40, fs * 1.4);
        ctx.fillStyle = '#f6d64a'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(L.s, sx + 44, ly);
        recText(ctx, sx + 24, ly - fs * 0.7, sx + 64 + tw, ly + fs * 0.7, 'vk_lower');
        ctx.restore();
      }
    }
  }, 0.01);

  // ============================================================ vk_room — 70년대 거실 (화면 전체, x=960 y=440)
  RAW('vk_room', (ctx, it, k, age) => {
    ctx.save(); ctx.translate(-960, -440);
    woodFill(ctx, -100, -80, 2120, 860, it.wall || '#7a4a26', 21);       // 나무 벽판 (세로 판 이음)
    ctx.strokeStyle = 'rgba(20,10,5,0.35)'; ctx.lineWidth = 4; for (let x = -100; x < 2020; x += 150) { ctx.beginPath(); ctx.moveTo(x, -80); ctx.lineTo(x, 780); ctx.stroke(); }
    const fl = ctx.createLinearGradient(0, 760, 0, 1040); fl.addColorStop(0, '#6e3d1c'); fl.addColorStop(1, '#3a1d0c');   // 갈색 카펫
    ctx.fillStyle = fl; ctx.fillRect(-100, 760, 2120, 300);
    const r = M.rng(4); ctx.globalAlpha = 0.25; ctx.fillStyle = '#a86a3a'; for (let i = 0; i < 900; i++) ctx.fillRect(-100 + r() * 2120, 770 + r() * 270, 3, 6); ctx.globalAlpha = 1;
    ctx.fillStyle = '#3a2210'; ctx.fillRect(-100, 748, 2120, 18);
    if (it.lamp !== false) {                                         // 스탠드 빛
      const g = ctx.createRadialGradient(it.lampX || 1700, 160, 20, it.lampX || 1700, 160, 700); g.addColorStop(0, 'rgba(255,200,120,0.35)'); g.addColorStop(1, 'rgba(255,200,120,0)');
      ctx.fillStyle = g; ctx.fillRect(-100, -80, 2120, 1120);
      ctx.fillStyle = '#e8c48a'; ctx.beginPath(); ctx.moveTo((it.lampX || 1700) - 90, 40); ctx.lineTo((it.lampX || 1700) + 90, 40); ctx.lineTo((it.lampX || 1700) + 60, 190); ctx.lineTo((it.lampX || 1700) - 60, 190); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#3a2a1a'; ctx.fillRect((it.lampX || 1700) - 6, 190, 12, 560);
    }
    const gv = ctx.createRadialGradient(960, 440, 300, 960, 440, 1300); gv.addColorStop(0, 'rgba(0,0,0,0)'); gv.addColorStop(1, 'rgba(0,0,0,0.55)');
    ctx.fillStyle = gv; ctx.fillRect(-100, -80, 2120, 1120);
    ctx.restore();
  }, 0.01);

  // ============================================================ vk_flap — 플랩 숫자판
  // {s: '19.1%' (최종), from: '10.9%' (시작, 생략 = 빈칸), go(넘기 시작: cue|초, 생략 = 나타날 때), dur(넘어가는 시간), cw(칸 너비 90), ch, label(위 작은 글), color}
  const FLAP = ' 0123456789.%$-+,';   // 숫자·기호만 돌림 (2026-12-19: 한글이 있으면 넘기는 중 '억'·'뱃' 반쪽이 스침) — 목록에 없는 글자는 다 넘긴 뒤에만 나옴
  RAW('vk_flap', (ctx, it, k, age, info) => {
    const S = String(it.s), F = String(it.from == null ? '' : it.from).padStart(S.length, ' '), n = S.length;
    const cw = it.cw || 92, chh = it.ch || cw * 1.45, gap = cw * 0.1, W = n * cw + (n - 1) * gap;
    const T = it.go == null ? 0 : at(info, it.go), dur = it.dur || 1.4;
    if (it.label) { ctx.save(); ctx.font = `700 ${it.labelSize || 40}px ${SANS}`; ctx.fillStyle = it.labelColor || (info.dark ? '#f3efe6' : OUT); ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
      ctx.fillText(it.label, 0, -chh / 2 - 26); const lw = ctx.measureText(it.label).width; recText(ctx, -lw / 2, -chh / 2 - 26 - (it.labelSize || 40), lw / 2, -chh / 2 - 16, 'vk_flap'); ctx.restore(); }
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12; ctx.fillStyle = '#16181c';
    ctx.beginPath(); ctx.roundRect(-W / 2 - 22, -chh / 2 - 18, W + 44, chh + 36, 14); ctx.fill(); ctx.restore();
    for (let i = 0; i < n; i++) {
      const x0 = -W / 2 + i * (cw + gap), a = FLAP.indexOf(F[i]) < 0 ? 0 : FLAP.indexOf(F[i]), b = FLAP.indexOf(S[i]) < 0 ? 0 : FLAP.indexOf(S[i]);
      const steps = a === b ? 0 : ((b - a + FLAP.length) % FLAP.length) + (b === 0 ? 0 : FLAP.length * (i % 2));
      const u = clamp((age - T - i * 0.06) / dur), pos = steps * eo(u), idx = Math.floor(pos), frac = pos - idx;
      const chA = FLAP[(a + idx) % FLAP.length], chB = FLAP[(a + idx + 1) % FLAP.length];
      const cell = (c, y0, y1) => {                                    // 위·아래 반쪽
        ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, cw, y1 - y0); ctx.clip();
        ctx.fillStyle = '#25282e'; ctx.fillRect(x0, -chh / 2, cw, chh);
        ctx.fillStyle = it.color || '#f4f1e8'; ctx.font = `800 ${Math.round(chh * 0.72)}px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        if (c !== ' ') ctx.fillText(c, x0 + cw / 2, 4);
        ctx.restore();
      };
      if (u >= 1 || steps === 0) { const c = u >= 1 ? S[i] : F[i]; cell(c, -chh / 2, 0); cell(c, 0, chh / 2); }
      else {
        cell(chB, -chh / 2, 0); cell(chA, 0, chh / 2);                  // 뒤: 위 = 다음 글자, 아래 = 지금 글자
        const sc = Math.cos(frac * Math.PI);                            // 판이 경첩(가운데)에서 접혀 내려옴
        ctx.save(); ctx.scale(1, Math.max(0.001, Math.abs(sc)));
        if (sc > 0) cell(chA, -chh / 2, 0); else cell(chB, 0, chh / 2);
        ctx.restore();
      }
      ctx.fillStyle = '#0b0c0e'; ctx.fillRect(x0, -2, cw, 4);
      ctx.strokeStyle = 'rgba(255,255,255,0.06)'; ctx.lineWidth = 2; ctx.strokeRect(x0, -chh / 2, cw, chh);
    }
    recText(ctx, -W / 2 - 22, -chh / 2 - 18, W / 2 + 22, chh / 2 + 18, 'vk_flap');
  }, 0.01);

  // ============================================================ vk_tape — 릴 테이프 녹음기
  // {w(기본 760), play:[[from,to]…] 릴이 도는 때, label:'1971.10.10 · 대통령 집무실', level(바늘 세기)}
  RAW('vk_tape', (ctx, it, k, age, info) => {
    const W = it.w || 760, H = W * 0.78;
    const playing = (it.play || [[0, 99]]).some(([a, b]) => age >= at(info, a) && age < at(info, b));
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 34; ctx.shadowOffsetY = 18; ctx.fillStyle = '#c9c4b8';
    ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 18); ctx.fill(); ctx.restore();
    ctx.lineWidth = 5; ctx.strokeStyle = OUT; ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 18); ctx.stroke();
    ctx.fillStyle = '#2a2c30'; ctx.fillRect(-W / 2 + 20, H * 0.12, W - 40, H * 0.34);              // 아래 조작판
    const spin = (it.spin0 || 0) + (playing ? age * 2.2 : 0);
    [-1, 1].forEach((s, i) => {                                       // 릴 둘
      const rx = s * W * 0.25, ry = -H * 0.16, rr = W * 0.2, fill = i === 0 ? 0.85 : 0.5;
      ctx.fillStyle = '#4a3426'; ctx.beginPath(); ctx.arc(rx, ry, rr * fill, 0, Math.PI * 2); ctx.fill();
      ctx.save(); ctx.translate(rx, ry); ctx.rotate(spin * (i === 0 ? 1 : 1.4));
      ctx.fillStyle = 'rgba(210,214,220,0.95)'; ctx.beginPath(); ctx.arc(0, 0, rr, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#3a2a20';
      for (let j = 0; j < 3; j++) { ctx.rotate(2.094); ctx.beginPath(); ctx.ellipse(0, -rr * 0.58, rr * 0.2, rr * 0.3, 0, 0, Math.PI * 2); ctx.fill(); }
      ctx.restore();
      ctx.save(); ctx.translate(rx, ry); ctx.rotate(spin * (i === 0 ? 1 : 1.4)); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(0, 0, rr, 0, Math.PI * 2); ctx.stroke();
      ctx.fillStyle = '#e9ecef'; ctx.beginPath(); ctx.arc(0, 0, rr * 0.12, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); ctx.restore();
    });
    ctx.strokeStyle = '#3a2a20'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-W * 0.25, -H * 0.16 + W * 0.17); ctx.lineTo(-W * 0.06, H * 0.06); ctx.lineTo(W * 0.06, H * 0.06); ctx.lineTo(W * 0.25, -H * 0.16 + W * 0.1); ctx.stroke();
    [-1, 1].forEach((s) => {                                          // VU 바늘 둘
      const vx = s * W * 0.2, vy = H * 0.3, vw = W * 0.24, vh = H * 0.2;
      ctx.fillStyle = '#efe4c2'; ctx.fillRect(vx - vw / 2, vy - vh / 2, vw, vh); ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.strokeRect(vx - vw / 2, vy - vh / 2, vw, vh);
      ctx.fillStyle = '#b2232f'; ctx.fillRect(vx + vw * 0.18, vy - vh * 0.42, vw * 0.28, 4);
      const r = M.rng(Math.floor(age * 14) + (s > 0 ? 3 : 7)), lv = playing ? (it.level || 0.6) * (0.4 + 0.6 * r()) : 0.02;
      ctx.save(); ctx.translate(vx, vy + vh * 0.42); ctx.rotate(-0.9 + 1.8 * lv); ctx.strokeStyle = '#1a1a1a'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -vh * 0.75); ctx.stroke(); ctx.restore();
    });
    if (it.label) {
      ctx.save(); ctx.font = `700 ${it.labelSize || 34}px ${SANS}`; const lw = ctx.measureText(it.label).width + 30;
      ctx.fillStyle = '#f4efe2'; ctx.fillRect(-lw / 2, -H / 2 + 14, lw, 50); ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.strokeRect(-lw / 2, -H / 2 + 14, lw, 50);
      ctx.fillStyle = OUT; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(it.label, 0, -H / 2 + 40);
      recText(ctx, -lw / 2, -H / 2 + 14, lw / 2, -H / 2 + 64, 'vk_tape'); ctx.restore();
    }
    recBox(ctx, -W / 2, -H / 2, W / 2, H / 2, 'vk_tape');
  }, 0.01);

  // ============================================================ vk_gauge — 물가 계기판
  // {r(반지름 300), max(눈금 끝 16), from, to, go(cue|초), dur, unit:'%', label, ticks:[0,4,8,12,16], red:[10,16], digits:1}
  RAW('vk_gauge', (ctx, it, k, age, info) => {
    const R = it.r || 300, mx = it.max || 16, T = it.go == null ? 0 : at(info, it.go), dur = it.dur || 1.6, u = clamp((age - T) / dur);
    const ov = u >= 1 ? Math.sin((age - T - dur) * 9) * Math.exp(-(age - T - dur) * 3) * 0.02 * mx : 0;   // 멈출 때 바늘이 떨림
    const v = M.lerp(it.from || 0, it.to, eo(u)) + ov, ang = (x) => Math.PI * (1 + clamp(x / mx, -0.02, 1.02));
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14; ctx.fillStyle = '#f1ead8';
    ctx.beginPath(); ctx.arc(0, 0, R * 1.08, Math.PI, 0); ctx.lineTo(R * 1.08, R * 0.32); ctx.lineTo(-R * 1.08, R * 0.32); ctx.closePath(); ctx.fill(); ctx.restore();
    ctx.lineWidth = 6; ctx.strokeStyle = OUT; ctx.beginPath(); ctx.arc(0, 0, R * 1.08, Math.PI, 0); ctx.lineTo(R * 1.08, R * 0.32); ctx.lineTo(-R * 1.08, R * 0.32); ctx.closePath(); ctx.stroke();
    const [ra, rb] = it.red || [mx * 0.62, mx];
    ctx.lineWidth = R * 0.12; ctx.strokeStyle = '#c8302a'; ctx.beginPath(); ctx.arc(0, 0, R * 0.86, ang(ra), ang(rb)); ctx.stroke();
    ctx.strokeStyle = '#e0a83a'; ctx.beginPath(); ctx.arc(0, 0, R * 0.86, ang(ra * 0.6), ang(ra)); ctx.stroke();
    ctx.fillStyle = OUT; ctx.font = `700 ${Math.round(R * 0.13)}px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    (it.ticks || [0, mx / 4, mx / 2, mx * 3 / 4, mx]).forEach((x) => { const a = ang(x); ctx.lineWidth = 4; ctx.strokeStyle = OUT; ctx.beginPath(); ctx.moveTo(Math.cos(a) * R * 0.74, Math.sin(a) * R * 0.74); ctx.lineTo(Math.cos(a) * R * 0.66, Math.sin(a) * R * 0.66); ctx.stroke();
      ctx.fillText(`${x}`, Math.cos(a) * R * 0.54, Math.sin(a) * R * 0.54 + 6); });
    ctx.save(); ctx.rotate(ang(v)); ctx.fillStyle = '#1e1e22'; ctx.beginPath(); ctx.moveTo(0, -R * 0.035); ctx.lineTo(R * 0.86, 0); ctx.lineTo(0, R * 0.035); ctx.closePath(); ctx.fill(); ctx.restore();
    ctx.fillStyle = '#1e1e22'; ctx.beginPath(); ctx.arc(0, 0, R * 0.07, 0, Math.PI * 2); ctx.fill();
    const s = `${Math.max(0, u >= 1 ? it.to : v).toFixed(it.digits == null ? 1 : it.digits)}${it.unit || '%'}`;
    ctx.font = `800 ${Math.round(R * 0.28)}px ${SANS}`; ctx.fillStyle = v >= ra ? '#b2232f' : OUT; if (it.from || u > 0) ctx.fillText(s, 0, R * 0.2);   // 시작 값이 없으면 바늘이 움직이기 전 '0.0%' 를 띄우지 않음
    if (it.label) { const ls = it.labelSize || Math.max(40, Math.round(R * 0.16)); ctx.font = `700 ${ls}px ${SANS}`; ctx.fillStyle = it.labelColor || (info.dark ? '#f3efe6' : OUT); ctx.fillText(it.label, 0, -R * 1.08 - ls * 0.9); }
    recText(ctx, -R * 1.08, -R * 1.08 - (it.label ? Math.max(40, R * 0.16) * 1.5 : 0), R * 1.08, R * 0.32, 'vk_gauge');
  }, 0.01);

  // ============================================================ vk_tags — 가격표 스티커가 겹겹이
  // {item:'milk'|'bread'|'gas'|'beef'|'house', tags:[{s:'$1.32', sub:'1970', t}], size}
  function drawItemArt(ctx, kind) {
    if (kind === 'milk') {
      blob(ctx, () => { ctx.moveTo(-120, -120); ctx.lineTo(120, -120); ctx.lineTo(120, 260); ctx.lineTo(-120, 260); ctx.closePath(); }, '#f6f4ee', 6);
      blob(ctx, () => { ctx.moveTo(-120, -120); ctx.lineTo(0, -230); ctx.lineTo(120, -120); ctx.closePath(); }, '#e9e4d8', 6);
      blob(ctx, () => { ctx.rect(-120, 20, 240, 90); }, '#3a6ab0', 0);
      ctx.fillStyle = '#fff'; ctx.font = `900 56px ${SANS}`; ctx.textAlign = 'center'; ctx.fillText('MILK', 0, 86);
    } else if (kind === 'bread') {
      blob(ctx, () => { ctx.ellipse(0, 40, 230, 120, 0, 0, Math.PI * 2); }, '#d79a4e', 6);
      ctx.strokeStyle = '#a8642a'; ctx.lineWidth = 6; for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.moveTo(i * 70 - 30, -40); ctx.quadraticCurveTo(i * 70, 20, i * 70 + 30, -40); ctx.stroke(); }
    } else if (kind === 'gas') {                                       // 70년대 주유기
      blob(ctx, () => { ctx.roundRect(-140, -260, 280, 520, 20); }, '#d8342c', 6);
      blob(ctx, () => { ctx.rect(-100, -200, 200, 150); }, '#f4efe2', 5);
      blob(ctx, () => { ctx.arc(0, -300, 60, 0, Math.PI * 2); }, '#f4efe2', 5);
      ctx.lineWidth = 16; ctx.strokeStyle = OUT; ctx.beginPath(); ctx.moveTo(140, 20); ctx.quadraticCurveTo(230, 80, 200, 240); ctx.stroke();
    } else if (kind === 'beef') {
      blob(ctx, () => { ctx.ellipse(0, 40, 220, 150, 0.1, 0, Math.PI * 2); }, '#c84a46', 6);
      blob(ctx, () => { ctx.ellipse(-40, 20, 90, 60, 0.3, 0, Math.PI * 2); }, '#f1d6c8', 0);
      blob(ctx, () => { ctx.ellipse(-40, 20, 30, 20, 0.3, 0, Math.PI * 2); }, '#f6f2ea', 3);
    } else if (kind === 'house') {
      blob(ctx, () => { ctx.rect(-200, -20, 400, 280); }, '#e6d2a8', 6);
      blob(ctx, () => { ctx.moveTo(-240, -10); ctx.lineTo(0, -220); ctx.lineTo(240, -10); ctx.closePath(); }, '#8a3a2a', 6);
      blob(ctx, () => { ctx.rect(-40, 120, 80, 140); }, '#6a4428', 5);
      blob(ctx, () => { ctx.rect(-160, 40, 90, 80); ctx.rect(70, 40, 90, 80); }, '#9ec3d8', 5);
    }
  }
  RAW('vk_tags', (ctx, it, k, age, info) => {
    const s = it.size || 1;
    ctx.save(); ctx.scale(s, s); ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.4)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12; drawItemArt(ctx, it.item || 'milk'); ctx.restore();
    const top = (it.tags || []).map(tg => seg(age, at(info, tg.t || 0), at(info, tg.t || 0) + 0.22) > 0).lastIndexOf(true);   // 겹겹이 붙인 것 = 맨 위 한 장만 검사 상자
    (it.tags || []).forEach((tg, i) => {
      const T = at(info, tg.t || 0), kk = seg(age, T, T + 0.22); if (kk <= 0) return;
      const sc = 1.4 - 0.4 * eo(kk), r = M.rng(i * 17 + 3), x = (tg.x != null ? tg.x : -60 + r() * 120) + i * 8, y = (tg.y != null ? tg.y : -40 + i * 26), rot = (r() - 0.5) * 0.3;
      ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc); ctx.globalAlpha *= clamp(kk * 2);
      ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 8; ctx.shadowOffsetY = 4;
      ctx.fillStyle = tg.color || (i === (it.tags.length - 1) ? '#f08a2a' : '#f2b44a'); ctx.beginPath(); ctx.roundRect(-150, -62, 300, 124, 16); ctx.fill(); ctx.shadowColor = 'transparent';
      ctx.strokeStyle = 'rgba(80,40,10,0.6)'; ctx.lineWidth = 3; ctx.setLineDash([8, 6]); ctx.strokeRect(-140, -52, 280, 104); ctx.setLineDash([]);
      ctx.fillStyle = '#2a1608'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `900 64px ${SANS}`; ctx.fillText(tg.s, 0, tg.sub ? -8 : 4);
      if (tg.sub) { ctx.font = `700 30px ${SANS}`; ctx.fillText(tg.sub, 0, 40); }
      if (i === top) recText(ctx, -150, -62, 150, 62, 'vk_tags');
      ctx.restore();
    });
    ctx.restore();
  }, 0.01);

  // ============================================================ vk_bill — 100달러 지폐 (그린 것)가 구매력만큼 줄어듦
  // {w(800), to:0.401, go(cue|초), dur, label:'1970년 100달러', label2:'1982년엔 40.1달러어치'}
  RAW('vk_bill', (ctx, it, k, age, info) => {
    const W = it.w || 800, H = W * 0.425, T = it.go == null ? 0.6 : at(info, it.go), u = eo(clamp((age - T) / (it.dur || 2.2))), f = M.lerp(1, it.to || 0.5, u);
    const draw = (w, h, a, ghost) => {
      ctx.save(); ctx.globalAlpha *= a;
      if (ghost) { ctx.setLineDash([16, 10]); ctx.lineWidth = 5; ctx.strokeStyle = 'rgba(240,235,220,0.75)'; ctx.strokeRect(-w / 2, -h / 2, w, h); ctx.restore(); return; }
      ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 12; ctx.fillStyle = '#d7e2c6'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.shadowColor = 'transparent';
      ctx.strokeStyle = '#2f5135'; ctx.lineWidth = Math.max(2, w * 0.006); ctx.strokeRect(-w / 2 + w * 0.03, -h / 2 + h * 0.06, w * 0.94, h * 0.88);
      for (let i = 0; i < 14; i++) { ctx.globalAlpha = 0.18 * a; ctx.beginPath(); ctx.ellipse(0, 0, w * (0.1 + i * 0.012), h * (0.3 + i * 0.012), 0, 0, Math.PI * 2); ctx.stroke(); }
      ctx.globalAlpha = a; ctx.fillStyle = '#c9d6b6'; ctx.beginPath(); ctx.ellipse(0, 0, w * 0.13, h * 0.36, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#2f5135'; ctx.font = `900 ${Math.round(h * 0.3)}px ${HAHM}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('100', -w * 0.36, -h * 0.25); ctx.fillText('100', w * 0.36, h * 0.25);
      ctx.restore();
    };
    draw(W, H, 1, true);
    draw(W * Math.sqrt(f), H * Math.sqrt(f), 1, false);
    ctx.fillStyle = it.labelColor || (info.dark ? '#f3efe6' : OUT); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    if (it.label) { ctx.font = `700 ${it.labelSize || 46}px ${SANS}`; ctx.fillText(it.label, 0, -H / 2 - 50); const lw = ctx.measureText(it.label).width; recText(ctx, -lw / 2, -H / 2 - 80, lw / 2, -H / 2 - 20, 'vk_bill'); }
    if (it.label2 && u > 0.6) { ctx.save(); ctx.globalAlpha *= seg(u, 0.6, 1); ctx.font = `800 ${it.label2Size || 56}px ${SANS}`; ctx.fillStyle = it.label2Color || (info.dark ? '#f6d64a' : '#b2232f'); ctx.fillText(it.label2, 0, H / 2 + 62);
      const lw = ctx.measureText(it.label2).width; recText(ctx, -lw / 2, H / 2 + 28, lw / 2, H / 2 + 96, 'vk_bill'); ctx.restore(); }
  }, 0.01);

  // ============================================================ vk_grade — 시대 색 (화면 전체, x=960 y=440, 모든 비트 맨 위)
  RAW('vk_grade', (ctx, it, k, age) => {
    const W = 2100, H = 1000, era = it.era || '70', r = M.rng(Math.floor(age * 12) + 3);
    ctx.save(); ctx.translate(-960, -440);
    if (era === '70') {                                               // 코다크롬: 따뜻한 중간톤 + 자홍빛 그늘 + 빛샘 + 먼지
      ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(232,150,70,${it.a == null ? 0.3 : it.a})`; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(250,236,246,0.9)'; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'screen';
      const lx = ((age * 0.05) % 1) * 400 - 200, g = ctx.createRadialGradient(-60 + lx, 120, 20, -60 + lx, 120, 620);
      g.addColorStop(0, `rgba(255,120,40,${it.leak == null ? 0.22 : it.leak})`); g.addColorStop(1, 'rgba(255,120,40,0)'); ctx.fillStyle = g; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'source-over'; ctx.fillStyle = 'rgba(20,10,5,0.55)';
      for (let i = 0; i < 5; i++) if (r() < 0.6) { ctx.beginPath(); ctx.arc(r() * W, r() * H, 1 + r() * 2.5, 0, Math.PI * 2); ctx.fill(); }      // 먼지
    } else if (era === '80') {                                        // 1979~82: 차갑고 단단하게
      ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(60,110,150,${it.a == null ? 0.3 : it.a})`; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.03 + 0.02 * r(); ctx.fillStyle = '#dfe8ff'; ctx.fillRect(-90, -60, W, H);
    } else if (era === 'now') {                                       // 2026: 깨끗한 디지털 — 낮은 채도 청회색 + 화면 위아래 아주 옅은 빛 번짐 (필름 먼지·깜빡임 없음)
      ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(90,130,160,${it.a == null ? 0.22 : it.a})`; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'screen'; const g = ctx.createLinearGradient(0, -60, 0, 940);
      g.addColorStop(0, 'rgba(120,180,230,0.07)'); g.addColorStop(0.5, 'rgba(120,180,230,0)'); g.addColorStop(1, 'rgba(120,180,230,0.05)'); ctx.fillStyle = g; ctx.fillRect(-90, -60, W, H);
    }
    ctx.restore();
  }, 0.01);

  // ============================================================ vk_bg — 이 편의 바탕 (화면 전체, x=960 y=440, 맨 아래)
  // kind: 'cream' 70년대 크림 종이 + 주황·겨자·갈색 세 줄 띠 + 망점 · 'wood' 나무 벽판 · 'board' 연준 회의실 마호가니 · 'navy' 1979~82 짙은 남색 · 'now' 2026 짙은 숯색
  RAW('vk_bg', (ctx, it, k, age) => {
    const kind = it.kind || 'cream', W = 2200, H = 1200;
    ctx.save(); ctx.translate(-960, -440);
    if (kind === 'cream') {
      ctx.fillStyle = '#efe3c8'; ctx.fillRect(-140, -120, W, H);
      const r = M.rng(9); ctx.globalAlpha = 0.07; ctx.fillStyle = '#6a4a2a'; for (let i = 0; i < 1600; i++) ctx.fillRect(-140 + r() * W, -120 + r() * H, 2, 2); ctx.globalAlpha = 1;
      const cols = it.cols || ['#d9622b', '#e3a53a', '#7a3e1c'], side = it.side || 1;   // 세 줄 띠 (오른쪽 위 → 아래로 휘어짐)
      ctx.save(); if (side < 0) { ctx.translate(1920, 0); ctx.scale(-1, 1); }
      cols.forEach((c, i) => { ctx.strokeStyle = c; ctx.lineWidth = 34; ctx.lineCap = 'butt'; ctx.beginPath(); const o = i * 40;   // 2026-12-08: 오른쪽 위 모서리에만 (전엔 오른쪽 글자를 가로질렀음)
        ctx.moveTo(1650 + o, -140); ctx.lineTo(1650 + o, 40); ctx.quadraticCurveTo(1650 + o, 250 + o, 1900 + o, 250 + o); ctx.lineTo(2100, 250 + o); ctx.stroke(); });
      if (M.RECA) {                                                    // 띠 자리를 '글자 금지 구역'(x)으로 남김 → 검사기가 띠에 먹힌 글자를 찾음 (2026-12-19, 3:50 '49 / 50')
        const n = cols.length - 1, q = (o, u) => { const v = 1 - u; return [v * v * 1650 + 2 * v * u * 1650 + u * u * 1900 + o, v * v * 40 + 2 * v * u * (250 + o) + u * u * (250 + o)]; };
        recBox(ctx, 1633, -140, 1667 + n * 40, 40, 'vk_bg', { k: 'x' });
        for (let j = 0; j < 6; j++) { const P = [q(0, j / 6), q(0, (j + 1) / 6), q(n * 40, j / 6), q(n * 40, (j + 1) / 6)];
          recBox(ctx, Math.min(...P.map(p => p[0])) - 17, Math.min(...P.map(p => p[1])) - 17, Math.max(...P.map(p => p[0])) + 17, Math.max(...P.map(p => p[1])) + 17, 'vk_bg', { k: 'x' }); }
        recBox(ctx, 1900, 233, 2100, 267 + n * 40, 'vk_bg', { k: 'x' });
      }
      ctx.restore();
      ctx.globalAlpha = 0.1; ctx.fillStyle = '#8a5a2a'; for (let y = -100; y < 1000; y += 22) for (let x = -120 + (y / 22 % 2) * 11; x < 2060; x += 22) { ctx.beginPath(); ctx.arc(x, y, 2.2, 0, Math.PI * 2); ctx.fill(); }
      ctx.globalAlpha = 1;
    } else if (kind === 'wood') { woodFill(ctx, -140, -120, W, H, '#6e4322', 33); ctx.strokeStyle = 'rgba(20,10,5,0.35)'; ctx.lineWidth = 4; for (let x = -140; x < 2060; x += 160) { ctx.beginPath(); ctx.moveTo(x, -120); ctx.lineTo(x, 1080); ctx.stroke(); } }
    else if (kind === 'board') { woodFill(ctx, -140, -120, W, H, '#4a1e12', 44); const g = ctx.createRadialGradient(960, 400, 100, 960, 400, 1200); g.addColorStop(0, 'rgba(255,220,170,0.18)'); g.addColorStop(1, 'rgba(0,0,0,0.5)'); ctx.fillStyle = g; ctx.fillRect(-140, -120, W, H); }
    else if (kind === 'navy') { const g = ctx.createLinearGradient(0, -120, 0, 1080); g.addColorStop(0, '#16243a'); g.addColorStop(1, '#0a1220'); ctx.fillStyle = g; ctx.fillRect(-140, -120, W, H);
      ctx.strokeStyle = 'rgba(140,170,210,0.07)'; ctx.lineWidth = 1.5; for (let x = -140; x < 2060; x += 80) { ctx.beginPath(); ctx.moveTo(x, -120); ctx.lineTo(x, 1080); ctx.stroke(); } for (let y = -120; y < 1080; y += 80) { ctx.beginPath(); ctx.moveTo(-140, y); ctx.lineTo(2060, y); ctx.stroke(); } }
    else if (kind === 'now') { const g = ctx.createRadialGradient(960, 380, 100, 960, 380, 1300); g.addColorStop(0, '#22262c'); g.addColorStop(1, '#0c0d10'); ctx.fillStyle = g; ctx.fillRect(-140, -120, W, H); }
    ctx.restore();
  }, 0.01);

  // ============================================================ vk_lower — 70년대 방송 자막 띠 (화면 아무 데나)
  RAW('vk_lower', (ctx, it, k, age, info) => {
    const fs = it.size || 46, kk = eo(seg(age, 0, 0.3));
    ctx.save(); ctx.font = `800 ${fs}px ${SANS}`; const tw = ctx.measureText(it.s).width;
    ctx.globalAlpha *= kk; ctx.translate(-(1 - kk) * 60, 0);
    ctx.fillStyle = 'rgba(10,10,14,0.75)'; ctx.fillRect(-20, -fs * 0.75, tw + 40, fs * 1.5);
    ctx.fillStyle = it.color || '#f6d64a'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(it.s, 0, 2);
    recText(ctx, -20, -fs * 0.75, tw + 20, fs * 0.75, 'vk_lower');
    ctx.restore();
  }, 0.3);

  // ============================================================ vk_air — 공기층 (화면 전체, x=960 y=440): 'smoke' 담배·파이프 연기 · 'lamp' 스탠드 빛 속 먼지 · 'now' 2026 차가운 빛 점
  RAW('vk_air', (ctx, it, k, age) => {
    const kind = it.kind || 'lamp', n = it.n || 46, r = M.rng(it.seed || 7);
    ctx.save(); ctx.translate(-960, -440);
    if (kind === 'smoke') {
      ctx.globalCompositeOperation = 'screen';
      for (let i = 0; i < Math.round(n / 4); i++) {
        const x0 = r() * 1920, y0 = 300 + r() * 700, sp = 8 + r() * 16, ph = r() * 6, rr = 140 + r() * 260;
        const x = x0 + Math.sin(age * 0.25 + ph) * 60 + age * sp * 0.4, y = y0 - age * sp - Math.sin(age * 0.4 + ph) * 30;
        const yy = ((y % 1300) + 1300) % 1300 - 200, g = ctx.createRadialGradient(x % 2100, yy, 0, x % 2100, yy, rr);
        g.addColorStop(0, `rgba(235,225,210,${(it.a || 0.07) * (0.6 + 0.4 * Math.sin(age * 0.5 + ph))})`); g.addColorStop(1, 'rgba(235,225,210,0)');
        ctx.fillStyle = g; ctx.fillRect(0, -100, 1920, 1100);
      }
    } else {
      const now = kind === 'now', c = now ? '150,210,255' : '255,206,140';
      if (!now && it.beam !== false) {                                // 블라인드 사이 빛줄기 (기울어진 띠 셋)
        ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.transform(1, 0, -0.55, 1, 0, 0);
        for (let i = 0; i < 3; i++) { const bx = 700 + i * 260 + Math.sin(age * 0.2 + i) * 30, g = ctx.createLinearGradient(bx, 0, bx + 120, 0);
          g.addColorStop(0, 'rgba(255,210,150,0)'); g.addColorStop(0.5, `rgba(255,210,150,${0.07 - i * 0.015})`); g.addColorStop(1, 'rgba(255,210,150,0)'); ctx.fillStyle = g; ctx.fillRect(bx, -100, 120, 1100); }
        ctx.restore();
      }
      for (let i = 0; i < n; i++) {
        const x0 = r() * 1920, y0 = r() * 900, sp = 6 + r() * 18, ph = r() * 6, sz = 1.2 + r() * 2.6, tw = 0.5 + 0.5 * Math.sin(age * (1 + r() * 2) + ph);
        const x = (x0 + Math.sin(age * 0.3 + ph) * 40 + 1920) % 1920, y = ((y0 + (now ? -1 : 0.35) * age * sp) % 900 + 900) % 900;
        ctx.fillStyle = `rgba(${c},${(now ? 0.35 : 0.45) * tw})`;
        if (now) ctx.fillRect(x, y, sz * 1.6, sz * 1.6); else { ctx.beginPath(); ctx.arc(x, y, sz, 0, Math.PI * 2); ctx.fill(); }
      }
    }
    ctx.restore();
  }, 0.01);

  // ============================================================ vk_tap — 돈의 수도꼭지 (연준 = 수도꼭지, 돌리면 동전 물줄기가 굵어지거나 가늘어짐)
  // {open:[[t, 0~1]…] 꼭지 열림, label, sub, w(크기 1)}
  RAW('vk_tap', (ctx, it, k, age, info) => {
    const s = it.w || 1, keys = (it.open || [[0, 0.5]]).map(([t, v]) => [at(info, t), v]);
    let v = keys[0][1]; for (let i = 0; i < keys.length; i++) { const [t, vv] = keys[i]; if (age >= t) { const prev = i ? keys[i - 1][1] : vv; v = M.lerp(prev, vv, eo(clamp((age - t) / 0.8))); } }
    ctx.save(); ctx.scale(s, s);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14;
    blob(ctx, () => { ctx.rect(-420, -230, 300, 90); }, '#9aa3ad', 6);                                  // 벽에서 나온 관
    blob(ctx, () => { ctx.roundRect(-140, -260, 190, 150, 30); }, '#b9c1c9', 6);                       // 꼭지 몸통
    blob(ctx, () => { ctx.moveTo(30, -170); ctx.quadraticCurveTo(150, -170, 150, -60); ctx.lineTo(90, -60); ctx.quadraticCurveTo(90, -120, 30, -120); ctx.closePath(); }, '#b9c1c9', 6);
    ctx.restore();
    ctx.save(); ctx.translate(-45, -275); ctx.rotate(v * Math.PI * 0.9);                                // 손잡이 (열수록 돎)
    blob(ctx, () => { ctx.rect(-110, -18, 220, 36); }, '#c8302a', 5); blob(ctx, () => { ctx.arc(0, 0, 26, 0, Math.PI * 2); }, '#e9ecef', 4); ctx.restore();
    const flow = clamp(v), wdt = 10 + 70 * flow, n = Math.round(4 + 26 * flow);                       // 물줄기 = 떨어지는 동전
    if (flow > 0.02) {
      const g = ctx.createLinearGradient(0, -60, 0, 420); g.addColorStop(0, 'rgba(240,200,90,0.55)'); g.addColorStop(1, 'rgba(240,200,90,0)');
      ctx.fillStyle = g; ctx.fillRect(120 - wdt / 2, -60, wdt, 480);
      const rr = M.rng(5);
      for (let i = 0; i < n; i++) { const ph = rr(), y = -60 + ((age * (260 + rr() * 120) + ph * 480) % 480), x = 120 + (rr() - 0.5) * wdt * 0.8;
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.35 + 0.65 * Math.abs(Math.sin(age * 6 + ph * 9)));
        blob(ctx, () => { ctx.arc(0, 0, 16, 0, Math.PI * 2); }, '#e8c75a', 3); ctx.restore(); }
    }
    ctx.restore();
    ctx.fillStyle = it.labelColor || (info.dark ? '#f3efe6' : OUT); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    if (it.label) { ctx.font = `800 ${it.labelSize || 50}px ${SANS}`; ctx.fillText(it.label, -80 * s, -440 * s); const lw = ctx.measureText(it.label).width; recText(ctx, -80 * s - lw / 2, -440 * s - 34, -80 * s + lw / 2, -440 * s + 34, 'vk_tap'); }
    recBox(ctx, -420 * s, -300 * s, 200 * s, 420 * s, 'vk_tap');
  }, 0.01);

  // ============================================================ vk_states — 미국 50개 주 타일 지도 (1972 대선: 49곳 색칠, 매사추세츠만 남음)
  // {win:'#c8302a', lose:'#3a6ab0', loser:['MA'], go, dur(칠해지는 시간), cell(칸 크기 78), label}
  const TILE = [['AK',0,0],['ME',11,0],['VT',10,1],['NH',11,1],['WA',1,2],['ID',2,2],['MT',3,2],['ND',4,2],['MN',5,2],['IL',6,2],['WI',7,2],['MI',8,2],['NY',9,2],['RI',10,2],['MA',11,2],
    ['OR',1,3],['NV',2,3],['WY',3,3],['SD',4,3],['IA',5,3],['IN',6,3],['OH',7,3],['PA',8,3],['NJ',9,3],['CT',10,3],['CA',1,4],['UT',2,4],['CO',3,4],['NE',4,4],['MO',5,4],['KY',6,4],['WV',7,4],['VA',8,4],['MD',9,4],['DE',10,4],
    ['AZ',2,5],['NM',3,5],['KS',4,5],['AR',5,5],['TN',6,5],['NC',7,5],['SC',8,5],['OK',4,6],['LA',5,6],['MS',6,6],['AL',7,6],['GA',8,6],['HI',0,7],['TX',4,7],['FL',9,7]];
  RAW('vk_states', (ctx, it, k, age, info) => {
    const c = it.cell || 78, gap = c * 0.1, W = 12 * c, H = 8 * c, T = it.go == null ? 0.2 : at(info, it.go), dur = it.dur || 2.2, losers = it.loser || ['MA'];
    const order = TILE.map((t, i) => [t, (t[1] + t[2] * 0.6) / 18 + (M.rng(i + 3)() * 0.08)]);
    order.forEach(([[ab, cx, cy], o]) => {
      const x = -W / 2 + cx * c, y = -H / 2 + cy * c, lose = losers.includes(ab), u = clamp((age - T - o * dur) / 0.25);
      ctx.save(); ctx.translate(x + c / 2, y + c / 2); const sc = 1 + 0.18 * Math.sin(Math.PI * u); ctx.scale(sc, sc);
      ctx.fillStyle = u <= 0 ? '#e8e2d2' : lose ? (it.lose || '#3a6ab0') : (it.win || '#c8302a'); ctx.globalAlpha = 1;
      ctx.beginPath(); ctx.roundRect(-c / 2 + gap / 2, -c / 2 + gap / 2, c - gap, c - gap, 8); ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = OUT; ctx.stroke();
      ctx.fillStyle = u > 0 ? '#fff' : '#7a6e5e'; ctx.font = `800 ${Math.round(c * 0.32)}px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(ab, 0, 2);
      ctx.restore();
    });
    recBox(ctx, -W / 2, -H / 2, W / 2, H / 2, 'vk_states');
    if (it.label) { ctx.fillStyle = it.labelColor || (info.dark ? '#f3efe6' : OUT); ctx.font = `800 ${it.labelSize || 48}px ${SANS}`; ctx.textAlign = 'center'; ctx.fillText(it.label, 0, -H / 2 - 40);
      const lw = ctx.measureText(it.label).width; recText(ctx, -lw / 2, -H / 2 - 80, lw / 2, -H / 2 - 10, 'vk_states'); }
  }, 0.01);

  // ============================================================ vk_tally — 바를 정 표시 (다섯 개씩 묶음 획) + 세는 숫자
  // {n:34, go, dur, label, per(줄당 묶음 4), size}
  RAW('vk_tally', (ctx, it, k, age, info) => {
    const n = it.n || 34, T = it.go == null ? 0.3 : at(info, it.go), dur = it.dur || 2.6, shown = Math.floor(clamp((age - T) / dur) * n + 1e-6);
    const sz = it.size || 1, gw = 150 * sz, per = it.per || 4, rows = Math.ceil(n / 5 / per), lh = 140 * sz;
    const W = per * gw + 280 * sz;
    ctx.save(); ctx.translate(-W / 2, -rows * lh / 2);
    ctx.strokeStyle = it.color || (info.dark ? '#f3efe6' : OUT); ctx.lineCap = 'round'; ctx.lineWidth = 9 * sz;
    for (let i = 0; i < shown; i++) {
      const g = Math.floor(i / 5), j = i % 5, gx = (g % per) * gw, gy = Math.floor(g / per) * lh, r = M.rng(i + 5);
      ctx.beginPath();
      if (j < 4) { const x = gx + 20 * sz + j * 26 * sz + (r() - 0.5) * 4; ctx.moveTo(x, gy + 10 * sz); ctx.lineTo(x + (r() - 0.5) * 6, gy + 100 * sz); }
      else { ctx.moveTo(gx + 4 * sz, gy + 80 * sz); ctx.lineTo(gx + 120 * sz, gy + 30 * sz); }
      ctx.stroke();
    }
    ctx.fillStyle = it.numColor || '#b2232f'; ctx.font = `900 ${Math.round(150 * sz)}px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(`${shown}`, per * gw + 150 * sz, rows * lh / 2);
    recText(ctx, per * gw + 40 * sz, rows * lh / 2 - 80 * sz, per * gw + 270 * sz, rows * lh / 2 + 80 * sz, 'vk_tally');
    recBox(ctx, 0, 0, per * gw, rows * lh, 'vk_tally');
    if (it.label) { ctx.fillStyle = it.labelColor || (info.dark ? '#f3efe6' : OUT); ctx.font = `700 ${it.labelSize || 46}px ${SANS}`; ctx.fillText(it.label, W / 2, -60 * sz);
      const lw = ctx.measureText(it.label).width; recText(ctx, W / 2 - lw / 2, -60 * sz - 32, W / 2 + lw / 2, -60 * sz + 32, 'vk_tally'); }
    ctx.restore();
  }, 0.01);

  // ============================================================ vk_post — 대문자 게시 글 카드 (타자기 글자가 한 줄씩 찍힘, 플랫폼 상표 없음)
  // {lines:['U.S. INTEREST RATES ARE FAR TOO HIGH!', …], head:'2026.12.6 · 트럼프 대통령 SNS 게시 글 (보도 인용)', w, size, hl:[줄 번호…]}
  RAW('vk_post', (ctx, it, k, age, info) => {
    const L = it.lines || [], fs = it.size || 50, W = it.w || 1300, H = 120 + L.length * fs * 1.45 + 40;
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14; ctx.fillStyle = '#f7f5ef';
    ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 18); ctx.fill(); ctx.restore();
    ctx.lineWidth = 4; ctx.strokeStyle = OUT; ctx.beginPath(); ctx.roundRect(-W / 2, -H / 2, W, H, 18); ctx.stroke();
    ctx.fillStyle = '#6b655c'; ctx.font = `700 ${Math.round(fs * 0.66)}px ${SANS}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    if (it.head) ctx.fillText(it.head, -W / 2 + 44, -H / 2 + 60);
    recBox(ctx, -W / 2, -H / 2, W / 2, H / 2, 'vk_post');
    L.forEach((ln, i) => {
      const T = at(info, (it.t0 == null ? 0.3 : it.t0) + i * (it.step || 0.5)), n = Math.floor(clamp((age - T) / Math.max(0.3, ln.length * 0.025)) * ln.length);
      if (n <= 0) return;
      const y = -H / 2 + 130 + i * fs * 1.45;
      if ((it.hl || []).includes(i) && n >= ln.length) { ctx.fillStyle = 'rgba(246,214,74,0.75)'; ctx.font = `900 ${fs}px "Courier New", monospace`; const tw = ctx.measureText(ln).width; ctx.fillRect(-W / 2 + 36, y - fs * 0.62, tw * clamp((age - T - 0.4) / 0.35) + 16, fs * 1.24); }
      ctx.fillStyle = '#16181c'; ctx.font = `900 ${fs}px "Courier New", monospace`; ctx.fillText(ln.slice(0, n), -W / 2 + 44, y);
      const tw = ctx.measureText(ln).width; recText(ctx, -W / 2 + 40, y - fs * 0.62, -W / 2 + 48 + tw, y + fs * 0.62, 'vk_post');
    });
  }, 0.01);

  // ============================================================ vk_obj — 항의 물건·상징 (coffin 차 열쇠 든 관 · tractor · letters 편지 더미 · envelope 청구서 봉투 · phone 70년대 전화기)
  // {kind, s(크기), label, go(나타남), sway}
  RAW('vk_obj', (ctx, it, k, age, info) => {
    const s = it.s || 1, T = it.go == null ? 0 : at(info, it.go), u = clamp((age - T) / 0.45); if (u <= 0) return;
    ctx.save(); ctx.scale(s * eback(u), s * eback(u)); ctx.rotate((it.rot || 0) + Math.sin(age * 0.7) * (it.sway == null ? 0.02 : it.sway));
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 12;
    const kd = it.kind;
    if (kd === 'coffin') {
      blob(ctx, () => { ctx.moveTo(-90, -260); ctx.lineTo(90, -260); ctx.lineTo(150, -120); ctx.lineTo(110, 260); ctx.lineTo(-110, 260); ctx.lineTo(-150, -120); ctx.closePath(); }, '#4a2c1a', 6);
      ctx.restore(); ctx.save();
      ctx.strokeStyle = '#2a170c'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-60, -200); ctx.lineTo(60, -200); ctx.stroke();
      for (let i = 0; i < 6; i++) { const r = M.rng(i + 9); ctx.save(); ctx.translate(-70 + r() * 140, -60 + r() * 260); ctx.rotate(r() * 6); ctx.scale(0.55, 0.55);
        blob(ctx, () => { ctx.arc(0, -150, 46, 0, Math.PI * 2); }, '#d8b84a', 5); blob(ctx, () => { ctx.arc(0, -150, 18, 0, Math.PI * 2); }, '#4a2c1a', 4);
        blob(ctx, () => { ctx.rect(-10, -106, 20, 110); ctx.rect(10, -40, 26, 14); }, '#d8b84a', 4); ctx.restore(); }
    } else if (kd === 'tractor') {
      blob(ctx, () => { ctx.roundRect(-200, -150, 260, 130, 12); }, '#c8302a', 6);
      blob(ctx, () => { ctx.roundRect(20, -260, 150, 240, 10); }, '#c8302a', 6);
      blob(ctx, () => { ctx.rect(40, -240, 110, 90); }, '#9ec3d8', 4);
      blob(ctx, () => { ctx.rect(-150, -210, 22, 70); }, '#3a3d44', 4);
      const wr = age * 2; [[110, 20, 120], [-150, 50, 80]].forEach(([wx, wy, rr]) => { ctx.save(); ctx.translate(wx, wy); ctx.rotate(wr * 100 / rr);
        blob(ctx, () => { ctx.arc(0, 0, rr, 0, Math.PI * 2); }, '#22252a', 6); blob(ctx, () => { ctx.arc(0, 0, rr * 0.45, 0, Math.PI * 2); }, '#e8c23a', 4);
        ctx.strokeStyle = '#555'; ctx.lineWidth = 6; for (let j = 0; j < 8; j++) { ctx.rotate(Math.PI / 4); ctx.beginPath(); ctx.moveTo(0, rr * 0.8); ctx.lineTo(0, rr); ctx.stroke(); } ctx.restore(); });
    } else if (kd === 'letters') {
      for (let i = 0; i < 14; i++) { const r = M.rng(i + 2); ctx.save(); ctx.translate((r() - 0.5) * 360, 160 - i * 22 + (r() - 0.5) * 20); ctx.rotate((r() - 0.5) * 0.6);
        blob(ctx, () => { ctx.rect(-130, -70, 260, 140); }, i % 3 ? '#f4efe2' : '#e8dcc0', 4);
        ctx.strokeStyle = '#8a7a62'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-130, -70); ctx.lineTo(0, 10); ctx.lineTo(130, -70); ctx.stroke();
        ctx.fillStyle = '#b2232f'; ctx.fillRect(80, -56, 34, 40); ctx.restore(); }
    } else if (kd === 'envelope') {
      blob(ctx, () => { ctx.rect(-260, -160, 520, 320); }, '#f4efe2', 6);
      ctx.strokeStyle = OUT; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-260, -160); ctx.lineTo(0, 30); ctx.lineTo(260, -160); ctx.stroke();
      ctx.restore(); ctx.save();
      ctx.fillStyle = '#b2232f'; ctx.font = `900 72px ${BHS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(it.text || '청구서', 0, 90);
      ctx.strokeStyle = '#b2232f'; ctx.lineWidth = 6; ctx.strokeRect(-150, 40, 300, 100);
    } else if (kd === 'phone') {
      blob(ctx, () => { ctx.roundRect(-190, -40, 380, 200, 40); }, '#2a2c30', 6);
      blob(ctx, () => { ctx.arc(0, 60, 82, 0, Math.PI * 2); }, '#d9d4c6', 5);
      for (let j = 0; j < 10; j++) { const a = -Math.PI * 0.2 + j * Math.PI * 0.16; blob(ctx, () => { ctx.arc(Math.cos(a) * 56, 60 + Math.sin(a) * 56, 13, 0, Math.PI * 2); }, '#2a2c30', 2); }
      ctx.save(); ctx.translate(0, -70 - (it.ring ? Math.abs(Math.sin(age * 30)) * 8 : 0));
      blob(ctx, () => { ctx.moveTo(-230, 0); ctx.quadraticCurveTo(-200, -70, -120, -60); ctx.lineTo(120, -60); ctx.quadraticCurveTo(200, -70, 230, 0); ctx.lineTo(160, 20); ctx.lineTo(110, -10); ctx.lineTo(-110, -10); ctx.lineTo(-160, 20); ctx.closePath(); }, '#2a2c30', 6);
      ctx.restore();
    }
    ctx.restore();
    ctx.restore();
    recBox(ctx, -280 * s, -300 * s, 280 * s, 280 * s, 'vk_obj');
    if (it.label) { ctx.fillStyle = it.labelColor || (info.dark ? '#f3efe6' : OUT); ctx.font = `800 ${it.labelSize || 46}px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText(it.label, 0, 330 * s); const lw = ctx.measureText(it.label).width; recText(ctx, -lw / 2, 330 * s - 32, lw / 2, 330 * s + 32, 'vk_obj'); }
  }, 0.01);

  // ============================================================ vk_scale — 저울 (왼쪽 '미룬 고통' 가벼움 → 오른쪽 '치른 고통' 무거움으로 기욺)
  // {l:'번스', r:'볼커', lsub, rsub, go, tilt(최종 기울기 라디안, 오른쪽 아래 +), w}
  RAW('vk_scale', (ctx, it, k, age, info) => {
    const W = it.w || 900, T = it.go == null ? 0.4 : at(info, it.go), u = clamp((age - T) / 1.2), osc = u >= 1 ? Math.sin((age - T - 1.2) * 4) * Math.exp(-(age - T - 1.2) * 2) * 0.04 : 0;
    const tilt = (it.tilt == null ? 0.22 : it.tilt) * eback(u) + osc;
    blob(ctx, () => { ctx.moveTo(-90, 300); ctx.lineTo(90, 300); ctx.lineTo(20, -200); ctx.lineTo(-20, -200); ctx.closePath(); }, '#8a6a3a', 5);
    ctx.save(); ctx.translate(0, -200); ctx.rotate(tilt);
    blob(ctx, () => { ctx.rect(-W / 2, -12, W, 24); }, '#a8823e', 5);
    [-1, 1].forEach((sd) => {
      ctx.save(); ctx.translate(sd * W / 2 * 0.92, 0); ctx.rotate(-tilt);
      ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-110, 220); ctx.moveTo(0, 0); ctx.lineTo(110, 220); ctx.stroke();
      blob(ctx, () => { ctx.moveTo(-150, 220); ctx.lineTo(150, 220); ctx.quadraticCurveTo(0, 300, -150, 220); }, '#c9a25a', 5);
      const lab = sd < 0 ? it.l : it.r, sub = sd < 0 ? it.lsub : it.rsub;
      ctx.fillStyle = info.dark ? '#f3efe6' : OUT; ctx.font = `900 ${it.size || 64}px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      if (lab) { ctx.fillText(lab, 0, 340); const lw = ctx.measureText(lab).width; recText(ctx, -lw / 2, 300, lw / 2, 380, 'vk_scale'); }
      if (sub) { ctx.font = `700 ${it.subSize || 42}px ${SANS}`; ctx.fillStyle = sd > 0 ? '#c8302a' : (info.dark ? '#d8d2c4' : '#6b655c'); ctx.fillText(sub, 0, 410); const lw = ctx.measureText(sub).width; recText(ctx, -lw / 2, 380, lw / 2, 440, 'vk_scale'); }
      ctx.restore();
    });
    ctx.restore();
    recBox(ctx, -W / 2 - 160, -260, W / 2 + 160, 300, 'vk_scale');
  }, 0.01);
})();
