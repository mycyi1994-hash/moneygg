// scenes/paper_gr.js — 경제 롱폼 2편 'AI 골드러시' 전용 조각 (2026-11-16 시청자 피드백: "인물을 캐릭터로 그려 직접 말하게",
// "자료 화면 밑에 직독직해", "롱테이크", "글씨가 떨리지 않게"). 모두 제 색(X.RAWC) — 지폐 잉크로 바꾸지 않음.
//   gr_char  말하는 인물 캐릭터 (눈 깜빡임·숨쉬기·입 움직임·손짓·표정·말풍선)
//   gr_dual  직독직해 — 영어 원문 줄에 형광펜이 지나가고 바로 밑에 한글 해석이 따라 나옴
// 시간 값(talk·say·lines[].t·…)은 cue 이름 또는 비트 시작부터 초 — info.at(이름)으로 '조각 나이' 기준으로 바꿈.
'use strict';
(() => {
  const X = M.PAPER, D = X.D;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const at = (info, v) => (v == null ? 0 : typeof v === 'number' ? info.at(0) + v : info.at(v));   // 조각 나이 기준 시각
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const seg = (v, a, b) => clamp((v - a) / (b - a));
  const eo = (k) => 1 - Math.pow(1 - k, 3);
  const eback = (k) => { const c = 1.6; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
  const OUT = '#2a211c';

  // ============================================================ 인물 프리셋 (편 전용 그림 — 실제 인물을 닮게 단순화한 일러스트)
  // hair: 'swept'|'bald'|'side'|'short'|'messy'|'hat'|'tophat' · beard: 'chops'|'full'|'stubble'|'scruff' · coat: 색 · shirt · tie: 'cravat'|'bow'|'tie'|null
  const P = {
    brannan: { skin: '#efc8a2', hair: 'bald', hairC: '#4a3426', beard: 'chops', beardC: '#4a3426', coat: '#2b2a33', lapel: '#22212a', shirt: '#f4efe4', tie: 'cravat', tieC: '#1b1a20', brow: '#3c2a1f' },
    levi: { skin: '#eec7a3', hair: 'side', hairC: '#5a4636', beard: 'full', beardC: '#6a5544', coat: '#3a3a44', lapel: '#2e2e37', shirt: '#f4efe4', tie: 'bow', tieC: '#1d1c22', brow: '#4b3a2c' },
    miner: { skin: '#e2b08a', hair: 'hat', hairC: '#6b4a2e', hatC: '#7b5a39', beard: 'scruff', beardC: '#5b4330', coat: '#a8392f', lapel: '#8c2c24', shirt: '#a8392f', tie: null, braces: '#4a3a2a', brow: '#4a3424' },
    jensen: { skin: '#f0caa6', hair: 'swept', hairC: '#3b3b40', hairC2: '#9a9aa2', beard: null, coat: '#141416', lapel: '#26262b', shirt: '#1d1d21', tie: null, leather: true, brow: '#2c2c30', smile: 0.6 },
    altman: { skin: '#f2cdb0', hair: 'messy', hairC: '#6a4e36', beard: null, coat: '#8d9097', lapel: '#7b7e86', shirt: '#7b7e86', tie: null, sweater: true, brow: '#4e3926' },
    chambers: { skin: '#f0c9a8', hair: 'side', hairC: '#b9b6b0', beard: null, coat: '#2b3242', lapel: '#232937', shirt: '#eef0f4', tie: 'tie', tieC: '#2f5fa8', glasses: true, brow: '#8f8b85' },
    banker: { skin: '#eec5a0', hair: 'side', hairC: '#3a2e26', beard: 'stubble', coat: '#30343c', lapel: '#272a31', shirt: '#f1efe8', tie: 'tie', tieC: '#8a2a2a', brow: '#3a2e26' },
    worker: { skin: '#e6bb95', hair: 'short', hairC: '#2a2420', beard: null, coat: '#e9ecef', lapel: '#d7dbe0', shirt: '#e9ecef', tie: null, suit: true, brow: '#2a2420' },
  };
  X.grP = P;                                                        // 편마다 인물을 더함 (paper_vk.js: 닉슨·번스·볼커 …)

  function line(ctx, pts, w = 6, c = OUT) {
    ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.lineWidth = w; ctx.strokeStyle = c; ctx.stroke();
  }
  function blob(ctx, fn, fill, w = 6) { ctx.beginPath(); fn(); ctx.fillStyle = fill; ctx.fill(); if (w) { ctx.lineWidth = w; ctx.strokeStyle = OUT; ctx.stroke(); } }

  // 몸통 (어깨 폭 380, 목 y −40, 아래 끝 y 420)
  function body(ctx, p, arm, hold) {
    ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    blob(ctx, () => { ctx.rect(-42, -120, 84, 90); }, p.skin, 5);          // 목
    // 왼팔 (늘 내림)
    ctx.lineWidth = 64; ctx.strokeStyle = OUT; ctx.beginPath(); ctx.moveTo(-168, 40); ctx.quadraticCurveTo(-215, 180, -200, 330); ctx.stroke();
    ctx.lineWidth = 52; ctx.strokeStyle = p.coat; ctx.stroke();
    blob(ctx, () => { ctx.ellipse(-198, 352, 30, 34, 0, 0, Math.PI * 2); }, p.skin, 5);
    // 셔츠·목
    blob(ctx, () => { ctx.moveTo(-62, -60); ctx.lineTo(62, -60); ctx.lineTo(46, 222); ctx.lineTo(-46, 222); ctx.closePath(); }, p.shirt);   // 셔츠가 V 자 깃 아래까지 (가슴이 비어 뒤가 비치던 것, 2026-11-19)
    // 코트 (양쪽 판)
    const coat = () => { ctx.moveTo(-70, -48); ctx.quadraticCurveTo(-190, -30, -205, 60); ctx.lineTo(-225, 430); ctx.lineTo(225, 430); ctx.lineTo(205, 60); ctx.quadraticCurveTo(190, -30, 70, -48); ctx.lineTo(28, 180); ctx.lineTo(0, 200); ctx.lineTo(-28, 180); ctx.closePath(); };
    if (p.sweater) {
      blob(ctx, () => { ctx.moveTo(-60, -50); ctx.quadraticCurveTo(-195, -30, -210, 60); ctx.lineTo(-225, 430); ctx.lineTo(225, 430); ctx.lineTo(210, 60); ctx.quadraticCurveTo(195, -30, 60, -50); ctx.quadraticCurveTo(0, 0, -60, -50); ctx.closePath(); }, p.coat);
      line(ctx, [[-62, -46], [0, -6], [62, -46]], 5, 'rgba(42,33,28,0.6)');
    } else {
      blob(ctx, coat, p.coat);
      // 깃 (lapel)
      ctx.fillStyle = p.lapel;
      [[-1], [1]].forEach(([s]) => { ctx.beginPath(); ctx.moveTo(s * 64, -50); ctx.lineTo(s * 120, 40); ctx.lineTo(s * 70, 70); ctx.lineTo(s * 26, 176); ctx.closePath(); ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = OUT; ctx.stroke(); });
      if (p.leather) {                                                  // 가죽 재킷: 지퍼·광택
        line(ctx, [[34, 190], [40, 430]], 4, '#5a5a62');
        ctx.save(); ctx.globalAlpha = 0.22; ctx.fillStyle = '#ffffff';
        ctx.beginPath(); ctx.ellipse(-140, 160, 18, 90, 0.15, 0, Math.PI * 2); ctx.fill(); ctx.beginPath(); ctx.ellipse(150, 200, 14, 70, -0.15, 0, Math.PI * 2); ctx.fill(); ctx.restore();
      }
      if (p.braces) { line(ctx, [[-50, -40], [-60, 430]], 14, p.braces); line(ctx, [[50, -40], [60, 430]], 14, p.braces); }
    }
    if (p.pin && X.grPin) X.grPin(ctx, p.pin);                       // 옷깃 배지 (포드의 WIN 배지 등)
    ctx.save(); ctx.globalAlpha *= 0.18; ctx.fillStyle = '#000';            // 명암 2단: 코트 오른쪽 그늘 (빛은 왼쪽 위)
    ctx.beginPath(); ctx.moveTo(90, -30); ctx.quadraticCurveTo(200, -10, 210, 80); ctx.lineTo(225, 430); ctx.lineTo(120, 430); ctx.quadraticCurveTo(150, 200, 90, -30); ctx.closePath(); ctx.fill(); ctx.restore();
    if (p.tie === 'cravat') blob(ctx, () => { ctx.moveTo(-40, -46); ctx.quadraticCurveTo(0, -20, 40, -46); ctx.lineTo(30, 10); ctx.quadraticCurveTo(0, 30, -30, 10); ctx.closePath(); }, p.tieC, 4);
    if (p.tie === 'bow') { blob(ctx, () => { ctx.moveTo(0, -30); ctx.lineTo(-48, -52); ctx.lineTo(-48, -8); ctx.closePath(); ctx.moveTo(0, -30); ctx.lineTo(48, -52); ctx.lineTo(48, -8); ctx.closePath(); }, p.tieC, 4); }
    if (p.tie === 'tie') blob(ctx, () => { ctx.moveTo(-14, -44); ctx.lineTo(14, -44); ctx.lineTo(10, -24); ctx.lineTo(24, 150); ctx.lineTo(0, 178); ctx.lineTo(-24, 150); ctx.lineTo(-10, -24); ctx.closePath(); }, p.tieC, 4);
    // 팔 (손짓): arm = 0(내림) → 1(들어 펼침)
    const sx = 170, sy = 40, e = arm;
    const ex = sx + 40 + 80 * e, ey = sy + 190 - 170 * e, hx = ex - 20 + 150 * e, hy = ey + 120 - 230 * e;
    ctx.lineWidth = 64; ctx.strokeStyle = OUT; ctx.beginPath(); ctx.moveTo(sx, sy); ctx.quadraticCurveTo(ex, ey, hx, hy); ctx.stroke();
    ctx.lineWidth = 52; ctx.strokeStyle = p.coat; ctx.stroke();
    blob(ctx, () => { ctx.ellipse(hx, hy, 32, 36, 0, 0, Math.PI * 2); }, p.skin, 5);
    if (M.recLocal) M.recLocal(ctx, hx - 40, hy - (hold ? 340 : 70), hx + (hold ? 140 : 40), hy + 42, { t: 'gr_hand' });   // 든 손·물건 (몸 상자 밖으로 나옴 → 화면 끝 잘림 검사, 2026-12-19 6:23 번스)
    if (hold) X.grProp(ctx, hold, hx, hy, e);
    else if (e > 0.4) { line(ctx, [[hx - 18, hy - 30], [hx - 26, hy - 58]], 5); line(ctx, [[hx + 2, hy - 34], [hx + 2, hy - 64]], 5); line(ctx, [[hx + 20, hy - 30], [hx + 28, hy - 56]], 5); }
  }


  // 손에 든 물건 (캐릭터 손 위치 hx, hy · e = 팔 든 정도)
  function prop(ctx, kind, hx, hy, e, noHand) {
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-0.35 + 0.35 * e);
    if (kind === 'shovel') {                                     // 삽: 나무 자루 + 쇠 날
      ctx.lineCap = 'round'; line(ctx, [[0, 40], [0, -250]], 26); line(ctx, [[0, 40], [0, -250]], 16, '#a8743c');
      blob(ctx, () => { ctx.moveTo(-58, -250); ctx.lineTo(58, -250); ctx.quadraticCurveTo(62, -360, 0, -410); ctx.quadraticCurveTo(-62, -360, -58, -250); ctx.closePath(); }, '#9aa0a8');
      ctx.globalAlpha *= 0.35; blob(ctx, () => { ctx.ellipse(-20, -320, 10, 40, 0.2, 0, Math.PI * 2); }, '#ffffff', 0); ctx.globalAlpha /= 0.35;
    } else if (kind === 'pan') {                                 // 금 거르는 냄비 + 사금
      blob(ctx, () => { ctx.ellipse(0, -70, 150, 52, 0, 0, Math.PI * 2); }, '#5b4636');
      blob(ctx, () => { ctx.ellipse(0, -76, 112, 36, 0, 0, Math.PI * 2); }, '#7a6450', 4);
      for (let i = 0; i < 9; i++) blob(ctx, () => { ctx.ellipse(-50 + (i * 37) % 100, -80 + (i * 13) % 18, 9, 6, i, 0, Math.PI * 2); }, '#f2c94c', 2);
    } else if (kind === 'bottle') {                              // 금이 든 작은 병 (브래넌, 1848)
      blob(ctx, () => { ctx.roundRect(-34, -190, 68, 140, 14); }, 'rgba(210,235,240,0.75)');
      blob(ctx, () => { ctx.rect(-16, -222, 32, 34); }, '#8a6a42', 4);
      for (let i = 0; i < 14; i++) blob(ctx, () => { ctx.ellipse(-20 + (i * 17) % 40, -70 - (i * 11) % 50, 7, 5, i, 0, Math.PI * 2); }, '#f2c94c', 1.5);
    } else if (kind === 'jeans') {                               // 리벳 박은 바지
      blob(ctx, () => { ctx.moveTo(-90, -260); ctx.lineTo(90, -260); ctx.lineTo(100, -20); ctx.lineTo(18, -20); ctx.lineTo(0, -170); ctx.lineTo(-18, -20); ctx.lineTo(-100, -20); ctx.closePath(); }, '#2f4f86');
      line(ctx, [[-80, -235], [80, -235]], 4, '#e3b04b');
      [[-62, -215], [62, -215], [-82, -238], [82, -238]].forEach(([x, y]) => blob(ctx, () => { ctx.arc(x, y, 7, 0, Math.PI * 2); }, '#f2c94c', 2));
    } else if (kind === 'chip') {                                // GPU 칩 (금 핀)
      blob(ctx, () => { ctx.roundRect(-110, -230, 220, 190, 12); }, '#2f6b4f');
      blob(ctx, () => { ctx.rect(-55, -180, 110, 90); }, '#1e1f24', 4);
      ctx.fillStyle = '#e3b04b'; for (let i = 0; i < 8; i++) { ctx.fillRect(-100 + i * 27, -46, 12, 14); }
    } else if (kind === 'pencil') {                              // 연필 한 묶음
      for (let i = 0; i < 4; i++) { ctx.save(); ctx.rotate((i - 1.5) * 0.12); blob(ctx, () => { ctx.rect(-10, -230, 20, 190); }, '#f2c94c', 4); blob(ctx, () => { ctx.moveTo(-10, -230); ctx.lineTo(10, -230); ctx.lineTo(0, -262); ctx.closePath(); }, '#e8c9a0', 3); ctx.restore(); }
    } else if (kind === 'paper') {                               // 종이 한 장 (일기·보고서)
      blob(ctx, () => { ctx.rect(-80, -250, 160, 210); }, '#f4efe2');
      ctx.strokeStyle = 'rgba(60,60,60,0.5)'; ctx.lineWidth = 3; for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.moveTo(-60, -220 + i * 28); ctx.lineTo(50 - (i % 3) * 20, -220 + i * 28); ctx.stroke(); }
    } else if (kind === 'coin') {                                // 금화
      blob(ctx, () => { ctx.ellipse(0, -110, 70, 70, 0, 0, Math.PI * 2); }, '#e8b93a');
      blob(ctx, () => { ctx.ellipse(0, -110, 50, 50, 0, 0, Math.PI * 2); }, '#f2cf5b', 3);
    }
    if (!noHand) blob(ctx, () => { ctx.ellipse(0, 0, 32, 36, 0, 0, Math.PI * 2); }, P._skin || '#efc8a2', 5);   // 쥔 손을 위에 다시
    ctx.restore();
  }

  X.grProp = prop;                                                  // gr_prop(확대 샷)이 같은 그림을 씀

  // 머리 (가운데 0, −200 · 얼굴 폭 230) — look: 얼굴이 향한 쪽 −1~1, o: 입 벌림 0~1, blink: 0~1, mood
  function head(ctx, p, look, o, blink, mood) {
    const hx = look * 10;
    ctx.save(); ctx.translate(0, -215);
    // 뒤 머리카락 (긴 것)
    if (X.grHair && X.grHair[p.hair]) X.grHair[p.hair](ctx, p, false);   // 편이 더한 머리 모양 (뒤)
    if (p.hair === 'messy') blob(ctx, () => { ctx.ellipse(0, -40, 132, 120, 0, 0, Math.PI * 2); }, p.hairC);
    // 귀
    [-1, 1].forEach((s) => blob(ctx, () => { ctx.ellipse(s * 116 + hx * 0.3, 10, 22, 32, 0, 0, Math.PI * 2); }, p.skin, 5));
    // 얼굴
    blob(ctx, () => { ctx.moveTo(-112, -40); ctx.bezierCurveTo(-118, 70, -70, 150, 0, 155); ctx.bezierCurveTo(70, 150, 118, 70, 112, -40); ctx.bezierCurveTo(108, -150, -108, -150, -112, -40); ctx.closePath(); }, p.skin);
    // 턱수염·구레나룻
    if (p.beard === 'chops' || p.beard === 'full') {
      blob(ctx, () => {
        ctx.moveTo(-112, -10); ctx.bezierCurveTo(-120, 110, -60, 190, 0, 192); ctx.bezierCurveTo(60, 190, 120, 110, 112, -10);
        ctx.lineTo(96, 30); ctx.bezierCurveTo(80, 100, 40, 108, 0, 104); ctx.bezierCurveTo(-40, 108, -80, 100, -96, 30); ctx.closePath();
      }, p.beardC, 5);
      if (p.beard === 'full') blob(ctx, () => { ctx.moveTo(-44 + hx, 70); ctx.quadraticCurveTo(hx, 52, 44 + hx, 70); ctx.quadraticCurveTo(hx, 84, -44 + hx, 70); }, p.beardC, 4);
    }
    if (p.beard === 'scruff') { ctx.save(); ctx.fillStyle = p.beardC; ctx.globalAlpha = 0.85; const r = M.rng(7); for (let i = 0; i < 260; i++) { const a = Math.PI * (0.1 + 0.8 * r()), rr = 70 + 80 * r(); ctx.fillRect(Math.cos(a) * rr * 1.05, 30 + Math.sin(a) * rr * 0.9, 4, 6); } ctx.restore(); }
    if (p.beard === 'stubble') { ctx.save(); ctx.globalAlpha = 0.18; ctx.fillStyle = '#3a2e26'; ctx.beginPath(); ctx.ellipse(0, 95, 85, 55, 0, 0, Math.PI); ctx.fill(); ctx.restore(); }
    // 머리카락
    ctx.fillStyle = p.hairC; ctx.lineWidth = 5; ctx.strokeStyle = OUT;
    if (p.hair === 'bald') { blob(ctx, () => { ctx.moveTo(-114, -10); ctx.quadraticCurveTo(-122, -80, -92, -100); ctx.lineTo(-84, -40); ctx.closePath(); ctx.moveTo(114, -10); ctx.quadraticCurveTo(122, -80, 92, -100); ctx.lineTo(84, -40); ctx.closePath(); }, p.hairC, 5); }
    if (p.hair === 'side' || p.hair === 'short') blob(ctx, () => { ctx.moveTo(-116, -20); ctx.bezierCurveTo(-128, -150, 110, -175, 118, -30); ctx.bezierCurveTo(100, -88, 10, -96, -30, -84); ctx.bezierCurveTo(-70, -80, -100, -60, -116, -20); ctx.closePath(); }, p.hairC);
    if (p.hair === 'swept') {
      blob(ctx, () => { ctx.moveTo(-114, -30); ctx.bezierCurveTo(-130, -120, -80, -178, 10, -182); ctx.bezierCurveTo(100, -184, 140, -120, 116, -34); ctx.bezierCurveTo(104, -80, 70, -104, 20, -108); ctx.bezierCurveTo(-30, -112, -90, -96, -114, -30); ctx.closePath(); }, p.hairC);
      ctx.save(); ctx.strokeStyle = p.hairC2; ctx.lineWidth = 6; ctx.globalAlpha = 0.85;
      [[-90, -70, -10, -168], [-40, -104, 50, -170], [10, -110, 100, -140], [60, -100, 112, -80]].forEach(([a, b, c, d]) => { ctx.beginPath(); ctx.moveTo(a, b); ctx.quadraticCurveTo((a + c) / 2, d - 16, c, d + 30); ctx.stroke(); });
      ctx.restore();
    }
    if (p.hair === 'wave') blob(ctx, () => { ctx.moveTo(-116, -10); ctx.bezierCurveTo(-134, -120, -70, -190, 10, -186); ctx.bezierCurveTo(96, -190, 138, -120, 118, -16);
      ctx.bezierCurveTo(108, -70, 84, -92, 50, -96); ctx.quadraticCurveTo(20, -78, -6, -100); ctx.quadraticCurveTo(-34, -80, -64, -98); ctx.bezierCurveTo(-96, -84, -110, -54, -116, -10); ctx.closePath(); }, p.hairC);
    if (p.hair === 'part') blob(ctx, () => { ctx.moveTo(-116, -6); ctx.bezierCurveTo(-130, -110, -60, -176, -4, -170); ctx.lineTo(6, -150); ctx.lineTo(14, -170);
      ctx.bezierCurveTo(70, -176, 132, -110, 116, -6); ctx.bezierCurveTo(108, -80, 60, -120, 10, -128); ctx.bezierCurveTo(-50, -120, -104, -80, -116, -6); ctx.closePath(); }, p.hairC);
    if (p.hair === 'messy') { const r = M.rng(11); for (let i = 0; i < 9; i++) { const a = -Math.PI * (0.12 + 0.76 * i / 8); blob(ctx, () => { ctx.ellipse(Math.cos(a) * 92, -40 + Math.sin(a) * 92, 34 + r() * 8, 26, a, 0, Math.PI * 2); }, p.hairC, 4); } }
    if (p.hair === 'hat') {
      blob(ctx, () => { ctx.ellipse(0, -78, 190, 40, 0, 0, Math.PI * 2); }, p.hatC);
      blob(ctx, () => { ctx.moveTo(-104, -84); ctx.bezierCurveTo(-110, -200, 110, -200, 104, -84); ctx.closePath(); }, p.hatC);
      line(ctx, [[-104, -96], [104, -96]], 14, '#4a321e');
    }
    if (X.grHair && X.grHair[p.hair]) X.grHair[p.hair](ctx, p, true);    // 편이 더한 머리 모양 (앞)
    // 눈썹
    const bro = mood === 'shock' ? -14 : mood === 'worry' ? -6 : mood === 'smug' ? 4 : 0, tilt = mood === 'worry' ? 8 : mood === 'smug' ? -6 : 0;
    ctx.lineCap = 'round';
    line(ctx, [[-72 + hx, -40 + bro + tilt], [-26 + hx, -46 + bro - tilt]], 11, p.brow);
    line(ctx, [[26 + hx, -46 + bro - tilt], [72 + hx, -40 + bro + tilt]], 11, p.brow);
    // 눈
    const er = mood === 'shock' ? 21 : 17, open = 1 - blink;
    [-48, 48].forEach((ex) => {
      if (open < 0.25) { line(ctx, [[ex - 18 + hx, -6], [ex + 18 + hx, -6]], 6); return; }
      blob(ctx, () => { ctx.ellipse(ex + hx, -6, er, er * 1.1 * open, 0, 0, Math.PI * 2); }, '#fffdf8', 5);
      ctx.fillStyle = OUT; ctx.beginPath(); ctx.ellipse(ex + hx + look * 6, -4, 8, 9 * open, 0, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(ex + hx + look * 6 + 3, -8, 2.6, 0, Math.PI * 2); ctx.fill();
    });
    if (p.glasses) { ctx.lineWidth = 6; ctx.strokeStyle = '#3a3a40'; [-48, 48].forEach((ex) => { ctx.beginPath(); ctx.roundRect(ex - 34 + hx, -34, 68, 56, 14); ctx.stroke(); }); line(ctx, [[-14 + hx, -10], [14 + hx, -10]], 5, '#3a3a40'); }
    // 코
    if (p.nose === 'big') { line(ctx, [[2 + hx * 1.6, -4], [-4 + hx * 1.6, 30], [18 + hx * 1.6, 54], [0 + hx * 1.6, 62]], 6, 'rgba(42,33,28,0.8)'); }
    else line(ctx, [[4 + hx * 1.6, -2], [-6 + hx * 1.6, 46], [10 + hx * 1.6, 52]], 5, 'rgba(42,33,28,0.75)');
    if (p.jowls) { ctx.save(); ctx.globalAlpha = 0.2; ctx.fillStyle = '#2a211c'; [-1, 1].forEach((s) => { ctx.beginPath(); ctx.ellipse(s * 82 + hx, 108, 26, 40, s * 0.3, 0, Math.PI * 2); ctx.fill(); }); ctx.restore();
      ctx.lineWidth = 4; ctx.strokeStyle = 'rgba(42,33,28,0.45)'; [-1, 1].forEach((s) => { ctx.beginPath(); ctx.moveTo(s * 58 + hx, 64); ctx.quadraticCurveTo(s * 74 + hx, 104, s * 62 + hx, 132); ctx.stroke(); }); }
    // 볼
    ctx.save(); ctx.globalAlpha = 0.16; ctx.fillStyle = '#d0533e'; [-1, 1].forEach((s) => { ctx.beginPath(); ctx.ellipse(s * 70 + hx, 46, 22, 13, 0, 0, Math.PI * 2); ctx.fill(); }); ctx.restore();
    // 입
    const my = 92, sm = (p.smile || 0.3) * (mood === 'worry' ? -0.6 : mood === 'shock' ? 0 : 1), mw = 36 + 6 * o;
    if (p.beard === 'full') { /* 콧수염 아래 */ }
    if (o > 0.08) {
      blob(ctx, () => { ctx.moveTo(-mw + hx, my); ctx.quadraticCurveTo(hx, my - 6 + sm * 8, mw + hx, my); ctx.quadraticCurveTo(hx, my + 10 + 40 * o, -mw + hx, my); ctx.closePath(); }, '#6b2420', 5);
      ctx.save(); ctx.clip(); ctx.fillStyle = '#e06a62'; ctx.beginPath(); ctx.ellipse(hx, my + 14 + 34 * o, 22, 12, 0, 0, Math.PI * 2); ctx.fill(); ctx.restore();
      ctx.fillStyle = '#fffaf0'; ctx.fillRect(-mw * 0.6 + hx, my - 2 + sm * 2, mw * 1.2, 7);
    } else if (mood === 'shock') blob(ctx, () => { ctx.ellipse(hx, my + 4, 15, 20, 0, 0, Math.PI * 2); }, '#6b2420', 5);
    else { ctx.beginPath(); ctx.moveTo(-mw + hx, my - sm * 6); ctx.quadraticCurveTo(hx, my + 16 * sm, mw + hx, my - sm * 6); ctx.lineWidth = 6; ctx.strokeStyle = OUT; ctx.stroke(); }
    if (p.mouth && X.grMouth && o < 0.2) X.grMouth(ctx, p.mouth, hx + mw * 0.7, my);   // 파이프(번스)·시가(볼커) — 말할 땐 뺌
    ctx.restore();
  }

  // 말풍선 (머리 옆, 꼬리는 입 쪽) — 글은 Hahmlet, 줄바꿈은 '/' 또는 너비
  function wrap(ctx, s, maxW) {
    const out = [];
    String(s).split('/').forEach((part) => {
      let cur = '';
      part.trim().split(' ').forEach((w) => { const nx = cur ? cur + ' ' + w : w; if (ctx.measureText(nx).width > maxW && cur) { out.push(cur); cur = w; } else cur = nx; });
      if (cur) out.push(cur);
    });
    return out;
  }
  const PENF = (sz) => `400 ${sz}px "NanumPen", "Gaegu", cursive`;
  function bubble(ctx, o, k) {
    if (k <= 0) return;
    const think = o.kind === 'think', size = (o.size || 46) * (think ? 1.18 : 1), side = o.side || 1;
    const FONT = think ? PENF(size) : `700 ${size}px "Hahmlet", "Myeongjo", serif`;
    ctx.save(); ctx.font = FONT;
    const lines = wrap(ctx, o.s, o.maxW || 600), lh = size * 1.32;
    const tw = Math.max(...lines.map((l) => ctx.measureText(l).width)), en = o.en ? size * 0.62 : 0;
    ctx.font = `600 ${Math.round(size * 0.58)}px "Pretendard", sans-serif`;
    const ew = o.en ? ctx.measureText(o.en).width : 0;
    const w = Math.max(tw, ew) + size * 1.4, h = lines.length * lh + size * 0.9 + (o.en ? en + 10 : 0);
    let bx = o.x, by = o.y; const e = eback(clamp(k));
    if (o.auto) {                                                     // 머리 바로 위 (side 0 = 가운데, ±1 = 머리 옆 위)
      bx = side === 0 ? 0 : side * (w * 0.5 + 20); by = o.headTop - h * 0.5 - (think ? 46 : 30);
    }
    if (o.ax != null) {                                              // 화면 안으로 (패널 가로 250~1770 · 세로 30~)
      bx = clamp(o.ax + bx, 290 + w / 2, 1690 - w / 2) - o.ax;   // 카메라가 다가가며 흘러도 끝에 닿지 않게 by = Math.max(by, 40 + h / 2 - o.ay);
    }
    ctx.translate(bx, by); ctx.scale(e, e);
    ctx.shadowColor = 'rgba(0,0,0,0.28)'; ctx.shadowBlur = 22; ctx.shadowOffsetY = 8;
    ctx.fillStyle = o.fill || (think ? '#fbf7ea' : '#fffdf6'); ctx.strokeStyle = OUT; ctx.lineWidth = 6;
    const tx = (o.tx - bx), ty = (o.ty - by);
    if (think) {                                                     // 생각 구름: 둥근 덩어리 + 머리 쪽으로 작아지는 동그라미 셋
      const cloud = () => { ctx.beginPath(); const n = Math.max(8, Math.round((w + h) / 70));
        for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2, cx = Math.cos(a) * w * 0.5, cy = Math.sin(a) * h * 0.56, r = Math.min(w, h) * 0.26 + (i % 2) * 10; ctx.moveTo(cx + r, cy); ctx.arc(cx, cy, r, 0, Math.PI * 2); }
        ctx.rect(-w * 0.5, -h * 0.5, w, h); };
      ctx.lineWidth = 12; ctx.strokeStyle = OUT; cloud(); ctx.stroke(); ctx.shadowColor = 'transparent'; cloud(); ctx.fill();   // 굵은 테를 먼저 그리고 속을 덮어 바깥 테만 남김
      [[0.35, 20], [0.62, 14], [0.84, 9]].forEach(([u, r]) => { const px = tx * u, py = h * 0.5 + (ty - h * 0.5) * u; ctx.beginPath(); ctx.arc(px, py + 20, r, 0, Math.PI * 2); ctx.fill(); ctx.lineWidth = 5; ctx.stroke(); });
    } else {
      ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 34);
      const bx2 = clamp(tx, -w / 2 + 50, w / 2 - 50);
      ctx.moveTo(bx2 - 28, h / 2 - 2); ctx.lineTo(tx, ty); ctx.lineTo(bx2 + 28, h / 2 - 2);
      ctx.fill(); ctx.shadowColor = 'transparent'; ctx.stroke();
      ctx.fillStyle = o.fill || '#fffdf6'; ctx.fillRect(bx2 - 26, h / 2 - 9, 52, 12);
    }
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    let y = -h / 2 + size * 0.55 + lh / 2;
    if (o.en) { ctx.fillStyle = '#6a6256'; ctx.fillText(o.en, 0, y - lh / 2 + en / 2); y += en + 10; }
    ctx.font = FONT; ctx.fillStyle = o.color || (think ? '#3a2f26' : OUT);
    lines.forEach((l) => { ctx.fillText(l, 0, y); y += lh; });
    ctx.restore();
    if (M.RECA) {                                                   // 생각 구름은 둥근 덩어리가 상자 밖으로 나옴 → 실제 크기로 (2026-11-19 겹침 놓침)
      const m = ctx.getTransform(), r = think ? Math.min(w, h) * 0.26 + 10 : 0, hw = w / 2 + r, hh = think ? h * 0.56 + r : h / 2;
      M.RECA.push({ k: 't', t: 'gr_say', s: think ? 'think' : 'say', plate: 1, b: [m.e + (bx - hw) * m.a, m.f + (by - hh) * m.d, m.e + (bx + hw) * m.a, m.f + (by + hh) * m.d].map(Math.round) });
    }
  }

  // gr_char: {who, x, y, s, look, mood, moods:[[t, mood]…], talk:[[from, to]…], arm:[[from, to]…], say:{s, en, t, out, x, y, side}, flip, enterFrom}
  RAW('gr_char', (ctx, it, k, age, info) => {
    const p = { ...(P[it.who] || P.banker), ...(it.p || {}) };
    const tt = age;
    // 등장: 아래에서 쑥 올라옴 (0.45초) — enter none 이면 처음부터
    const ein = it.rise === false ? 1 : eo(seg(tt, 0, 0.45));
    let mood = it.mood || 'idle';
    (it.moods || []).forEach(([t, m]) => { if (tt >= at(info, t)) mood = m; });
    const talking = (it.talk || []).some(([a, b]) => tt >= at(info, a) && tt < at(info, b));
    let arm = 0;
    (it.arm || []).forEach(([a, b]) => { const A = at(info, a), B = at(info, b); arm = Math.max(arm, eo(seg(tt, A, A + 0.35)) * (1 - eo(seg(tt, B - 0.3, B)))); });
    // 입: 1초 12장 (만화처럼 세 단계)
    let o = 0;
    if (talking) { const f = Math.floor(tt * 12), r = M.rng((f * 131 + (it.seed || 3)) | 0); o = [0.15, 0.55, 0.95][Math.floor(r() * 3)]; }
    // 깜빡임: 3.2~4.6초마다 0.14초
    const per = 3.2 + ((it.seed || 3) % 7) * 0.2, ph = (tt + (it.seed || 3) * 0.37) % per, blink = ph < 0.14 ? Math.sin(ph / 0.14 * Math.PI) : 0;
    const breath = Math.sin(tt * 2.1 + (it.seed || 0)) * 0.012;
    const look = it.look == null ? 0 : it.look;
    // 걷기·이동 (move:[[t, dx]…] 패널 px, 움직이는 동안 위아래로 흔들림)
    let mx = 0, moving = 0;
    if (it.move) { const pts = it.move.map(([t, dx]) => [at(info, t), dx]);
      if (tt <= pts[0][0]) mx = pts[0][1]; else if (tt >= pts[pts.length - 1][0]) mx = pts[pts.length - 1][1];
      else for (let i = 1; i < pts.length; i++) if (tt < pts[i][0]) { const kk = (tt - pts[i - 1][0]) / (pts[i][0] - pts[i - 1][0]); mx = pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * kk; moving = 1; break; } }
    ctx.save();
    const sc0 = typeof it.s === 'number' ? it.s : 1;
    ctx.translate(mx / sc0, moving ? -Math.abs(Math.sin(tt * 9)) * 18 : 0);
    ctx.translate(0, (1 - ein) * 520); ctx.globalAlpha *= clamp(ein * 2);
    if (it.flip) ctx.scale(-1, 1);
    // 바닥 그림자
    if (it.ground || it.legs) { ctx.save(); ctx.globalAlpha *= 0.25; ctx.fillStyle = '#000'; ctx.beginPath(); ctx.ellipse(0, it.legs ? 832 : 430, it.legs ? 220 : 260, 30, 0, 0, Math.PI * 2); ctx.fill(); ctx.restore(); }
    if (it.legs) {                                                   // 다리 (바지 + 구두) — 걸을 때 번갈아 흔듦 (2026-12-15 정주영 편: 허리에서 끊겨 떠 보이던 것)
      const pc = p.pants || '#3a3632', sw = moving ? Math.sin(tt * 9) * 0.12 : 0;
      [[-1, sw], [1, -sw]].forEach(([sd, o]) => { ctx.save(); ctx.translate(sd * 82, 380); ctx.rotate(o);
        ctx.beginPath(); ctx.roundRect(-60, 0, 120, 420, 18); ctx.fillStyle = pc; ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = OUT; ctx.stroke();
        ctx.fillStyle = 'rgba(0,0,0,0.15)'; ctx.fillRect(sd * 20 - 6, 30, 12, 360);
        ctx.beginPath(); ctx.ellipse(sd * 22, 424, 84, 32, 0, 0, Math.PI * 2); ctx.fillStyle = '#26201c'; ctx.fill(); ctx.stroke(); ctx.restore(); });
    }
    ctx.scale(1, 1 + breath); ctx.translate(0, -breath * 400);
    const nod = talking ? Math.sin(tt * 7.5) * 0.025 : Math.sin(tt * 0.9) * 0.012;
    P._skin = p.skin;
    body(ctx, p, it.hold ? Math.max(arm, it.holdUp == null ? 0.55 : it.holdUp) : arm, it.hold);
    ctx.save(); ctx.translate(0, -60); ctx.rotate(nod); ctx.translate(0, 60);
    head(ctx, p, it.flip ? -look : look, o, blink, mood);
    ctx.restore();
    ctx.restore();
    if (M.RECA) { const m = ctx.getTransform(), sc = Math.hypot(m.a, m.b), dx = (mx / sc0) * m.a;   // 걷기(move)만큼 옮김 (2026-12-19: 전엔 처음 자리에 남아 걸어 나간 인물을 못 봄)
      M.RECA.push({ k: 'm', t: 'gr_char', b: [m.e + dx - 230 * sc, m.f - 400 * sc, m.e + dx + 230 * sc, m.f + (it.legs ? 850 : 430) * sc].map(Math.round) }); }
    // 말풍선 (조각 좌표 기준, 캐릭터 크기와 무관하게 글자 크기 유지)
    const BL = [...(it.say ? [it.say] : []), ...(it.bubbles || [])];   // 말(인용 = 말풍선) · 생각(구름)
    BL.forEach((sy, bi) => {
      const T = at(info, sy.t || 0), kk = seg(tt, T, T + 0.35);
      const nxt = BL[bi + 1], outAt = sy.out != null ? sy.out : (nxt ? nxt.t : null);
      const ko = outAt != null ? seg(tt, at(info, outAt) - 0.05, at(info, outAt) + 0.2) : 0;
      if (kk > 0 && ko < 1) {
        const s = typeof it.s === 'number' ? it.s : 1;
        ctx.save(); ctx.scale(1 / s, 1 / s); ctx.globalAlpha *= 1 - ko;
        const side = sy.side != null ? sy.side : 0;
        const think = sy.kind === 'think';
        ctx.translate(mx, 0);
        bubble(ctx, { ...sy, auto: sy.x == null, headTop: -372 * s, ax: (it.x || 960) + mx, ay: it.y || 600, x: sy.x || 0, y: sy.y || 0,
                      tx: think ? side * 40 * s : (side || 0.3) * 60 * s, ty: think ? -360 * s : -385 * s, side }, kk);   // 말 꼬리는 머리 위에서 멈춤 (얼굴을 가로지르지 않게, 2026-11-19)
        ctx.restore();
      }
    });
  }, 0.01);

  // ============================================================ 직독직해
  // gr_dual: {x, y, w, lines:[{en, ko, t, hl:[시작 글자, 끝 글자] (생략 = 줄 전체)}…], size, paper:true, head:'출처 머리말', font}
  // 줄마다: t 에 영어 줄이 타자처럼 나옴(0.6초) → 노란 형광펜이 왼→오 (0.7초) → 한글 해석이 밑에서 떠오름
  RAW('gr_dual', (ctx, it, k, age, info) => {
    const W = it.w || 1400, x0 = -W / 2, ls = it.lines || [];
    let size = it.size || 46;
    {                                                                // 2026-12-08: 긴 원문 줄이 종이 밖·화면 밖으로 넘치던 문제 → 가장 긴 줄이 W 안에 들게 글자 크기를 줄임
      const fam = it.font || '"Myeongjo", "Times New Roman", serif';
      let wide = 0;
      ctx.save();
      ls.forEach((ln) => {
        ctx.font = `italic 500 ${size}px ${fam}`; wide = Math.max(wide, ctx.measureText(ln.en || '').width);
        ctx.font = `700 ${Math.round(size * 0.92)}px "Hahmlet", "Myeongjo", serif`; wide = Math.max(wide, ctx.measureText('→ ' + (ln.ko || '')).width + 8);
      });
      ctx.restore();
      if (wide > W) size *= W / wide;
    }
    const lh = size * (ls.some((ln) => ln.ko) ? 2.85 : 1.55);   // 해석이 없으면(자막이 맡음) 빈 줄·화살표 없이
    const H = ls.length * lh + (it.head ? size * 1.6 : 0) + size * 1.4;
    ctx.save();
    if (it.paper !== false) {                                        // 종이 한 장 (오래된 신문지 색)
      ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 12;
      ctx.fillStyle = it.fill || '#f2ead6'; ctx.fillRect(x0 - 50, -H / 2, W + 100, H);
      ctx.shadowColor = 'transparent';
      ctx.strokeStyle = 'rgba(80,60,30,0.25)'; ctx.lineWidth = 2; ctx.strokeRect(x0 - 36, -H / 2 + 14, W + 72, H - 28);
    }
    let y = -H / 2 + size * 1.1;
    if (it.head) {
      ctx.font = `600 ${Math.max(36, Math.round(size * 0.6))}px "Pretendard", sans-serif`; ctx.fillStyle = '#7a6a52'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
      ctx.fillText(it.head, x0, y); y += size * 1.6;
    }
    ls.forEach((ln, i) => {
      // 2026-11-19: 상자만 먼저 뜨고 속이 비어 있던 문제 → 줄은 비트 시작부터 차례로(0.5초 간격) 다 나오고, cue(t)에는 형광펜만
      const T = at(info, ln.at != null ? ln.at : (it.t0 || 0.15) + i * 0.5), a = tt0(age, T);
      const HL = ln.t != null ? tt0(age, at(info, ln.t)) : a - 0.65;
      if (a < 0) { y += lh; return; }
      const fe = `${it.serifEn ? '500' : '500'} ${size}px ${it.font || '"Myeongjo", "Times New Roman", serif'}`;
      ctx.font = `italic ${fe}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
      const full = ln.en, n = Math.ceil(full.length * clamp(a / (ln.typ || 0.6))), shown = full.slice(0, n);
      // 형광펜
      const hk = Math.min(seg(a, (ln.typ || 0.6) + 0.05, (ln.typ || 0.6) + 0.75), seg(HL, 0, 0.7));
      if (hk > 0) {
        const [h0, h1] = ln.hl || [0, full.length];
        const xa = x0 + ctx.measureText(full.slice(0, h0)).width - 6, xb = x0 + ctx.measureText(full.slice(0, h1)).width + 6;
        ctx.save(); ctx.globalAlpha *= 0.55; ctx.fillStyle = ln.hc || '#f5d23a';
        ctx.beginPath(); ctx.moveTo(xa, y - size * 0.5); ctx.lineTo(xa + (xb - xa) * hk, y - size * 0.55); ctx.lineTo(xa + (xb - xa) * hk, y + size * 0.48); ctx.lineTo(xa, y + size * 0.45); ctx.closePath(); ctx.fill(); ctx.restore();
      }
      ctx.fillStyle = '#2a2420'; ctx.fillText(shown, x0, y);
      // 한글 해석
      const kk = seg(a, (ln.typ || 0.6) + 0.2, (ln.typ || 0.6) + 0.6);
      if (kk > 0 && ln.ko) {
        ctx.save(); ctx.globalAlpha *= kk; ctx.font = `700 ${Math.round(size * 0.92)}px "Hahmlet", "Myeongjo", serif`; ctx.fillStyle = ln.kc || '#9a3a1a';
        ctx.fillText('→ ' + ln.ko, x0 + 8, y + size * 1.22 + (1 - eo(kk)) * 14); ctx.restore();
      }
      if (M.RECA) { const m = ctx.getTransform(), sc = Math.hypot(m.a, m.b); M.RECA.push({ k: 't', t: 'gr_dual', s: 'dual', plate: 1, b: [m.e + x0 * sc, m.f + (y - size * 0.6) * sc, m.e + (x0 + W) * sc, m.f + (y + size * (ln.ko ? 1.8 : 0.7)) * sc].map(Math.round) }); }
      y += lh;
    });
    ctx.restore();
  }, 0.01);
  function tt0(age, T) { return age - T; }
})();

// ============================================================ 롱테이크: 돈이 흘러가는 길 (한 화면, 컷 없이 20~30초)
// gr_flow: {stations:[{kind, x, label, sub, t}], H, coin:{y}, cam:[[t, x, z]…] (생략 = 정거장마다 t 에 그 x 로)} — 세상은 가로로 길고
// 카메라(조각 안)가 정거장 사이를 미끄러짐. 동전이 처음부터 끝까지 길을 따라 흐름. 패널 가운데(960, 440) 기준.
(() => {
  const X = M.PAPER, D = X.D;
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const OUT = '#2a211c';
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const seg = (v, a, b) => clamp((v - a) / (b - a));
  const ease = (k) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
  const at = (info, v) => (v == null ? 0 : typeof v === 'number' ? info.at(0) + v : info.at(v));
  const R = (ctx, x, y, w, h, r, fill, lw = 5) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.fillStyle = fill; ctx.fill(); if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = OUT; ctx.stroke(); } };

  const DRAW = {
    phone(ctx, a, st) {                                                // 손에 든 휴대폰 + 대화창 + 구독료
      R(ctx, -150, -300, 300, 560, 44, '#1d1d22');
      R(ctx, -128, -262, 256, 470, 20, '#f6f4ee', 0);
      [[-100, -230, 170, '#e4e1d8'], [-60, -170, 170, '#cfe3d6'], [-100, -110, 200, '#e4e1d8'], [-60, -40, 150, '#cfe3d6']].forEach(([x, y, w, c], i) => {
        if (a > 0.3 + i * 0.35) R(ctx, x, y, w, 46, 18, c, 0);
      });
      const k = seg(a, 1.6, 2.2);
      if (k > 0) { ctx.save(); ctx.globalAlpha *= k; R(ctx, -110, 60, 220, 110, 18, '#fff6d8', 4); ctx.fillStyle = OUT; ctx.font = '700 34px "Hahmlet", serif'; ctx.textAlign = 'center'; ctx.fillText(st.price || '구독료', 0, 128); ctx.restore(); }
    },
    lab(ctx, a, st) {                                                  // AI 회사 건물 (로고 없음) + 나가는 돈
      R(ctx, -240, -260, 480, 520, 10, '#e9e4d8');
      for (let r = 0; r < 5; r++) for (let c = 0; c < 4; c++) R(ctx, -200 + c * 104, -220 + r * 92, 70, 60, 6, (r + c + Math.floor(a * 3)) % 3 ? '#9fb7c9' : '#f3d77a', 3);
      R(ctx, -60, 170, 120, 90, 6, '#6b5a48');
      ctx.fillStyle = OUT; ctx.font = '700 40px "Hahmlet", serif'; ctx.textAlign = 'center'; ctx.fillText(st.sign || 'AI 회사', 0, -290);
    },
    dc(ctx, a) {                                                       // 데이터센터 서버 줄 (불빛 깜빡)
      for (let c = 0; c < 5; c++) {
        const x = -330 + c * 135;
        R(ctx, x, -250, 115, 500, 8, '#2b2f36');
        for (let r = 0; r < 14; r++) {
          R(ctx, x + 10, -236 + r * 34, 95, 26, 4, '#3a3f48', 0);
          const on = (Math.sin(a * 9 + c * 3.1 + r * 1.7) > 0.2);
          ctx.fillStyle = on ? '#6ff0a0' : '#2d6b48'; ctx.fillRect(x + 82, -228 + r * 34, 10, 10);
        }
      }
    },
    gpu(ctx, a) {                                                      // 그래픽 칩 기판: 가운데 큰 칩 + 둘레 메모리 8개
      R(ctx, -330, -230, 660, 460, 18, '#2f6b4f');
      ctx.strokeStyle = 'rgba(255,230,150,0.35)'; ctx.lineWidth = 3;
      for (let i = 0; i < 18; i++) { ctx.beginPath(); ctx.moveTo(-320, -210 + i * 24); ctx.lineTo(-300 + (i % 5) * 20, -210 + i * 24); ctx.lineTo(-280 + (i % 5) * 20, -190 + i * 24); ctx.stroke(); }
      R(ctx, -120, -120, 240, 240, 10, '#1e1f24');
      ctx.fillStyle = '#b8b9c0'; ctx.font = '700 34px "Pretendard", sans-serif'; ctx.textAlign = 'center'; ctx.fillText('GPU', 0, 12);
      const n = Math.floor(clamp(a / 0.25) * 8 + 0.0001);
      [[-200, -150], [-200, -50], [-200, 50], [-200, 150], [200, -150], [200, -50], [200, 50], [200, 150]].forEach(([x, y], i) => {
        if (i < n) { R(ctx, x - 50, y - 40, 100, 80, 6, '#c9a64a', 4); ctx.fillStyle = OUT; ctx.font = '700 24px "Pretendard", sans-serif'; ctx.fillText('HBM', x, y + 9); }
      });
    },
    hbm(ctx, a) {                                                      // 메모리 12층이 차례로 쌓임 + 수직 통로
      const n = Math.floor(clamp(a / 2.2) * 12 + 0.0001);
      for (let i = 0; i < 12; i++) {
        const y = 200 - i * 34, k = i < n ? 1 : 0;
        if (!k) continue;
        ctx.beginPath(); ctx.moveTo(-220, y); ctx.lineTo(0, y + 70); ctx.lineTo(220, y); ctx.lineTo(0, y - 70); ctx.closePath();
        ctx.fillStyle = i % 2 ? '#d9b65c' : '#c99f3c'; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = OUT; ctx.stroke();
      }
      if (n >= 12) { ctx.strokeStyle = 'rgba(255,255,255,0.8)'; ctx.lineWidth = 3; [-120, -40, 40, 120].forEach((x) => { ctx.beginPath(); ctx.moveTo(x, 200 - Math.abs(x) * 0.32 + 30); ctx.lineTo(x, -174 - Math.abs(x) * 0.32 + 30); ctx.stroke(); }); }
    },
    fab(ctx, a) {                                                      // 반도체 공장 + 도는 웨이퍼
      R(ctx, -300, -120, 600, 380, 8, '#e7e9ec');
      ctx.beginPath(); ctx.moveTo(-300, -120); ctx.lineTo(-150, -200); ctx.lineTo(0, -120); ctx.lineTo(150, -200); ctx.lineTo(300, -120); ctx.closePath(); ctx.fillStyle = '#cfd4da'; ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = OUT; ctx.stroke();
      ctx.save(); ctx.translate(0, 60); ctx.rotate(a * 0.8);
      ctx.beginPath(); ctx.arc(0, 0, 140, 0, Math.PI * 2); ctx.fillStyle = '#9aa6c8'; ctx.fill(); ctx.lineWidth = 5; ctx.stroke();
      ctx.strokeStyle = 'rgba(255,255,255,0.55)'; ctx.lineWidth = 2;
      for (let i = -6; i <= 6; i++) { ctx.beginPath(); ctx.moveTo(i * 20, -Math.sqrt(140 * 140 - (i * 20) ** 2)); ctx.lineTo(i * 20, Math.sqrt(140 * 140 - (i * 20) ** 2)); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-Math.sqrt(140 * 140 - (i * 20) ** 2), i * 20); ctx.lineTo(Math.sqrt(140 * 140 - (i * 20) ** 2), i * 20); ctx.stroke(); }
      const g = ctx.createLinearGradient(-140, -140, 140, 140); g.addColorStop(0, 'rgba(255,120,200,0.25)'); g.addColorStop(0.5, 'rgba(120,255,220,0.25)'); g.addColorStop(1, 'rgba(255,230,120,0.25)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, 140, 0, Math.PI * 2); ctx.fill();
      ctx.restore();
    },
    vault(ctx, a, st) {                                                // 이익이 쌓이는 금고 (동전 더미)
      R(ctx, -230, -230, 460, 460, 24, '#6a6e76');
      ctx.beginPath(); ctx.arc(0, 0, 150, 0, Math.PI * 2); ctx.fillStyle = '#80858e'; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = OUT; ctx.stroke();
      ctx.save(); ctx.rotate(a * 0.6); for (let i = 0; i < 6; i++) { ctx.rotate(Math.PI / 3); ctx.fillStyle = OUT; ctx.fillRect(-6, -150, 12, 60); } ctx.restore();
      ctx.beginPath(); ctx.arc(0, 0, 40, 0, Math.PI * 2); ctx.fillStyle = '#c9a64a'; ctx.fill(); ctx.stroke();
    },
  };

  RAW('gr_flow', (ctx, it, k, age, info) => {
    const S = it.stations || [];
    const T = S.map((s) => at(info, s.t));
    // 카메라 x: 정거장 시각마다 그 x, 사이는 1.4초 동안 부드럽게 (그 밖엔 천천히 흐름)
    let cx = S.length ? S[0].x : 0;
    for (let i = 0; i < S.length; i++) {
      if (age >= T[i] - 1.4) { const kk = ease(seg(age, T[i] - 1.4, T[i])); cx = (i ? S[i - 1].x : S[0].x) + (S[i].x - (i ? S[i - 1].x : S[0].x)) * kk; }
    }
    cx += Math.sin(age * 0.35) * 18 + (age - (T.filter((t) => t <= age).pop() || 0)) * 6;   // 멈춰 있지 않게
    const z = it.z || 1;
    ctx.save(); ctx.scale(z, z); ctx.translate(-cx, 0);
    // 길 (바탕선) + 흐르는 동전
    const y0 = it.road == null ? 170 : it.road, x0 = S.length ? S[0].x - 900 : -900, x1 = S.length ? S[S.length - 1].x + 900 : 900;
    ctx.save(); ctx.strokeStyle = 'rgba(42,33,28,0.35)'; ctx.lineWidth = 10; ctx.setLineDash([26, 18]); ctx.lineDashOffset = -age * 60;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y0); ctx.stroke(); ctx.restore();
    for (let i = 0; i < 40; i++) {
      const px = x0 + ((i * 160 + age * (it.speed || 260)) % (x1 - x0)), py = y0 - 8 + Math.sin(i * 1.3 + age * 3) * 6;
      ctx.beginPath(); ctx.ellipse(px, py, 22, 22, 0, 0, Math.PI * 2); ctx.fillStyle = '#e6c25a'; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = '#7a5a1a'; ctx.stroke();
      ctx.fillStyle = '#7a5a1a'; ctx.font = '700 22px "Hahmlet", serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('₩', px, py + 1);
    }
    S.forEach((st, i) => {
      const a = age - T[i] + (st.lead == null ? 1.2 : st.lead);
      if (a < 0) return;
      const pop = clamp(a / 0.5), e = 1 + 1.6 * Math.pow(pop - 1, 3) + 0.6 * Math.pow(pop - 1, 2);
      ctx.save(); ctx.translate(st.x, st.y == null ? -170 : st.y); ctx.scale(e * (st.s || 0.78), e * (st.s || 0.78));
      (DRAW[st.kind] || (() => {}))(ctx, a, st);
      ctx.restore();
      const lk = seg(a, 0.6, 1.1);
      if (lk > 0 && st.label) {
        ctx.save(); ctx.globalAlpha *= lk; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.font = '800 64px "Hahmlet", serif'; const w = ctx.measureText(st.label).width + 60;
        R(ctx, st.x - w / 2, y0 + 40, w, 92, 14, '#fffaf0', 5);
        ctx.fillStyle = OUT; ctx.fillText(st.label, st.x, y0 + 88);
        if (st.sub) { ctx.font = '800 50px "Hahmlet", serif'; const sw = ctx.measureText(st.sub).width + 44; R(ctx, st.x - sw / 2, y0 + 146, sw, 72, 12, st.subBg || '#9a3a1a', 0); ctx.fillStyle = '#fffaf0'; ctx.fillText(st.sub, st.x, y0 + 184); }
        ctx.restore();
        if (M.RECA) { const m = ctx.getTransform(), L = m.e + (st.x - w / 2) * m.a, Rr = m.e + (st.x + w / 2) * m.a; if (L > 80 && Rr < M.W - 80) M.RECA.push({ k: 't', t: 'gr_flow', s: st.label, plate: 1, b: [m.e + (st.x - w / 2) * m.a, m.f + (y0 + 40) * m.d, m.e + (st.x + w / 2) * m.a, m.f + (y0 + 220) * m.d].map(Math.round) }); }
      }
    });
    ctx.restore();
  }, 0.01);
})();

// ============================================================ 막대·선·사람 (편 전용, 제 색)
(() => {
  const X = M.PAPER, D = X.D;
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const OUT = '#2a211c';
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const seg = (v, a, b) => clamp((v - a) / (b - a));
  const eo = (k) => 1 - Math.pow(1 - k, 3);
  const at = (info, v) => (v == null ? 0 : typeof v === 'number' ? info.at(0) + v : info.at(v));
  const COL = { gold: '#d9a93a', red: '#b8352a', ink: '#24433a', gray: '#8b8478', blue: '#3a5f8f', green: '#3f8a5a', dark: '#2b2a33' };
  const col = (c) => COL[c] || c || COL.ink;
  const tbox = (ctx, b) => { if (M.RECA) { const m = ctx.getTransform(); M.RECA.push({ k: 't', t: 'gr', s: 'bar', plate: 1, b: [m.a * b[0] + m.e, m.d * b[1] + m.f, m.a * b[2] + m.e, m.d * b[3] + m.f].map(Math.round) }); } };

  // gr_bars: 세로 막대 {bars:[{v, label, val(보일 숫자 글), c, t}], w(전체 폭), h(최대 높이), bw, light(어두운 바탕이면 true)}
  RAW('gr_bars', (ctx, it, k, age, info) => {
    const B = it.bars || [], n = B.length, W = it.w || 1200, H = it.h || 480, bw = it.bw || Math.min(260, W / n * 0.6);
    const vmax = it.vmax || Math.max(...B.map((b) => b.v)), fg = it.light ? '#f3efe6' : OUT;
    ctx.save();
    ctx.strokeStyle = fg; ctx.globalAlpha *= 0.5; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-W / 2, H / 2); ctx.lineTo(W / 2, H / 2); ctx.stroke(); ctx.globalAlpha /= 0.5;
    B.forEach((b, i) => {
      const T = at(info, b.t != null ? b.t : (it.t0 || 0) + i * (it.step || 0.35)), kk = eo(seg(age, T, T + 0.7));
      if (kk <= 0) return;
      const x = -W / 2 + (i + 0.5) * W / n, h = H * b.v / vmax * kk;
      ctx.fillStyle = col(b.c); ctx.fillRect(x - bw / 2, H / 2 - h, bw, h);
      ctx.lineWidth = 4; ctx.strokeStyle = OUT; ctx.strokeRect(x - bw / 2, H / 2 - h, bw, h);
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.font = `700 ${it.lsz || 42}px "Hahmlet", serif`; ctx.fillStyle = fg; ctx.fillText(b.label, x, H / 2 + (it.lsz || 42) * 0.95);
      tbox(ctx, [x - bw * 0.6, H / 2 + 10, x + bw * 0.6, H / 2 + (it.lsz || 42) * 1.6]);
      if (b.val && kk > 0.6) { ctx.globalAlpha *= seg(kk, 0.6, 1); ctx.font = `800 ${it.vsz || 54}px "Hahmlet", serif`; ctx.fillStyle = b.vc || fg; ctx.fillText(b.val, x, H / 2 - h - (it.vsz || 54) * 0.75); ctx.globalAlpha /= Math.max(0.01, seg(kk, 0.6, 1)); tbox(ctx, [x - bw * 0.6, H / 2 - h - (it.vsz || 54) * 1.3, x + bw * 0.6, H / 2 - h - 10]); }
    });
    ctx.restore();
  }, 0.01);

  // gr_line: 선 그래프가 시간에 따라 그려지고, 조각 안 카메라가 펜 끝을 따라감 (롱테이크)
  // {pts:[[x(0~1), v]…], vmax, w, h, draw:[[t, 비율]…] (언제 어디까지), zoom:[[t, z]…], marks:[{i, s, sub, t, c, side}], ref:{v, s}, light}
  RAW('gr_line', (ctx, it, k, age, info) => {
    const P = it.pts || [], W = it.w || 1600, H = it.h || 640, vmax = it.vmax || Math.max(...P.map((p) => p[1]));
    const key = (arr, def) => { const a = (arr || []).map(([t, v]) => [at(info, t), v]); if (!a.length) return def; if (age <= a[0][0]) return a[0][1]; for (let i = 1; i < a.length; i++) if (age < a[i][0]) { const kk = (age - a[i - 1][0]) / (a[i][0] - a[i - 1][0]); return a[i - 1][1] + (a[i][1] - a[i - 1][1]) * (kk < 0.5 ? 2 * kk * kk : 1 - Math.pow(-2 * kk + 2, 2) / 2); } return a[a.length - 1][1]; };
    const f = clamp(key(it.draw, 1)), z = key(it.zoom, 1);
    const X0 = (u) => -W / 2 + u * W, Y0 = (v) => H / 2 - H * v / vmax;
    const m = Math.max(1, Math.floor(f * (P.length - 1)));
    const tip = P[Math.min(P.length - 1, m)], tx = X0(tip[0]), ty = Y0(tip[1]);
    const fol = it.follow == null ? 0.65 : it.follow;
    ctx.save(); ctx.scale(z, z); ctx.translate(-tx * fol * (1 - 1 / z) * 1.0, -ty * fol * (1 - 1 / z));
    const fg = it.light ? '#f3efe6' : OUT;
    // 눈금
    ctx.strokeStyle = fg; ctx.globalAlpha *= 0.18; ctx.lineWidth = 2;
    (it.grid || []).forEach((v) => { ctx.beginPath(); ctx.moveTo(-W / 2, Y0(v)); ctx.lineTo(W / 2, Y0(v)); ctx.stroke(); });
    ctx.globalAlpha /= 0.18;
    ctx.font = '600 30px "Pretendard", sans-serif'; ctx.fillStyle = fg; ctx.globalAlpha *= 0.7; ctx.textAlign = 'center';
    const axb = (x0, y0, x1, y1, s) => { if (M.RECA) { const q = ctx.getTransform(); M.RECA.push({ k: 't', t: 'gr_axis', s, plate: 1, b: [q.a * x0 + q.e, q.d * y0 + q.f, q.a * x1 + q.e, q.d * y1 + q.f].map(Math.round) }); } };
    (it.xt || []).forEach(([u, s]) => { ctx.fillText(s, X0(u), H / 2 + 44); const tw = ctx.measureText(s).width; axb(X0(u) - tw / 2, H / 2 + 20, X0(u) + tw / 2, H / 2 + 50, s); }); ctx.globalAlpha /= 0.7;
    (it.grid || []).forEach((v) => { ctx.textAlign = 'right'; ctx.globalAlpha *= 0.6; const s = (it.yfmt || '$') + v; ctx.fillText(s, -W / 2 - 14, Y0(v) + 10); ctx.globalAlpha /= 0.6;
      const tw = ctx.measureText(s).width; axb(-W / 2 - 14 - tw, Y0(v) - 12, -W / 2 - 14, Y0(v) + 14, s); });
    if (it.ref) { ctx.save(); ctx.setLineDash([14, 12]); ctx.strokeStyle = '#b8352a'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-W / 2, Y0(it.ref.v)); ctx.lineTo(W / 2, Y0(it.ref.v)); ctx.stroke(); ctx.restore(); }
    // 선 아래 채움 + 선
    ctx.beginPath(); ctx.moveTo(X0(P[0][0]), H / 2); for (let i = 0; i <= m; i++) ctx.lineTo(X0(P[i][0]), Y0(P[i][1])); ctx.lineTo(tx, H / 2); ctx.closePath();
    ctx.fillStyle = it.fill || 'rgba(217,169,58,0.22)'; ctx.fill();
    ctx.beginPath(); for (let i = 0; i <= m; i++) { const x = X0(P[i][0]), y = Y0(P[i][1]); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
    ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.lineWidth = 7 / Math.sqrt(z); ctx.strokeStyle = it.color || '#b8352a'; ctx.stroke();
    ctx.beginPath(); ctx.arc(tx, ty, 11 / Math.sqrt(z), 0, Math.PI * 2); ctx.fillStyle = it.color || '#b8352a'; ctx.fill();
    // 표시
    (it.marks || []).forEach((mk) => {
      const T = at(info, mk.t), kk = eo(seg(age, T, T + 0.45)); if (kk <= 0 || mk.i > m) return;
      const p = P[mk.i], x = X0(p[0]), y = Y0(p[1]), sz = (mk.size || 46) / z, dy = (mk.dy == null ? -70 : mk.dy) / z;
      ctx.save(); ctx.globalAlpha *= kk;
      ctx.beginPath(); ctx.arc(x, y, 16 / z * kk + 4, 0, Math.PI * 2); ctx.lineWidth = 4 / z; ctx.strokeStyle = mk.c || '#b8352a'; ctx.stroke();
      ctx.font = `800 ${sz}px "Hahmlet", serif`; ctx.textAlign = mk.align || 'center'; ctx.textBaseline = 'middle';
      const w = ctx.measureText(mk.s).width + sz * 0.8, bx = mk.align === 'left' ? x + (mk.dx || 0) / z - sz * 0.4 : mk.align === 'right' ? x + (mk.dx || 0) / z - w + sz * 0.4 : x + (mk.dx || 0) / z - w / 2;
      ctx.fillStyle = mk.bg || '#fffaf0'; ctx.strokeStyle = OUT; ctx.lineWidth = 3 / z;
      ctx.beginPath(); ctx.roundRect(bx, y + dy - sz * 0.75, w, sz * 1.5 + (mk.sub ? sz * 0.95 : 0), 10 / z); ctx.fill(); ctx.stroke();
      ctx.fillStyle = mk.c || OUT; ctx.fillText(mk.s, x + (mk.dx || 0) / z, y + dy);
      if (mk.sub) { ctx.font = `700 ${sz * 0.68}px "Hahmlet", serif`; ctx.fillStyle = '#5a5146'; ctx.fillText(mk.sub, x + (mk.dx || 0) / z, y + dy + sz * 0.95); }
      if (M.RECA && kk > 0.5) { const q = ctx.getTransform(), y0 = y + dy - sz * 0.75, y1 = y0 + sz * 1.5 + (mk.sub ? sz * 0.95 : 0);   // 겹침 검사 (2026-11-19: 제목·눈금을 덮던 것)
        M.RECA.push({ k: 't', t: 'gr_line', s: mk.s, plate: 1, b: [q.a * bx + q.e, q.d * y0 + q.f, q.a * (bx + w) + q.e, q.d * y1 + q.f].map(Math.round) }); }
      ctx.restore();
    });
    ctx.restore();
  }, 0.01);

  // gr_people: 사람 n명 줄 — k명이 차례로 걸어 나감 {n, go, t, gap, s, label}
  RAW('gr_people', (ctx, it, k, age, info) => {
    const n = it.n || 4, go = it.go == null ? 3 : it.go, gap = it.gap || 220, s = it.s || 1, T = at(info, it.gt || 0);   // go=0 = 아무도 안 나감 (전엔 0 이 3으로 바뀌었음)
    for (let i = 0; i < n; i++) {
      const leave = i < go ? eo(seg(age, T + i * 0.35, T + i * 0.35 + 1.4)) : 0;
      const x = -gap * (n - 1) / 2 + i * gap + leave * 900, y = 0, a = 1 - seg(leave, 0.6, 1);
      ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y + Math.abs(Math.sin(age * 9 + i)) * -10 * (leave > 0 && leave < 1 ? 1 : 0)); ctx.scale(s, s);
      ctx.fillStyle = i < go ? '#3a3f48' : '#7a7468'; ctx.strokeStyle = OUT; ctx.lineWidth = 5;
      ctx.beginPath(); ctx.arc(0, -150, 48, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-70, 130); ctx.quadraticCurveTo(-74, -80, 0, -84); ctx.quadraticCurveTo(74, -80, 70, 130); ctx.closePath(); ctx.fill(); ctx.stroke();
      if (i < go) { ctx.fillStyle = '#7b5a39'; ctx.beginPath(); ctx.ellipse(0, -186, 74, 16, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.ellipse(0, -205, 44, 30, 0, Math.PI, 0); ctx.fill(); ctx.stroke(); }
      ctx.restore();
    }
  }, 0.01);
})();

// gr_page: 옛 지면·문서 재구성 한 장 {head(큰 제목), sub(날짜 줄), lines:[글…], w, h, size, tl(줄 간격 초), paper}
// 줄은 타자처럼 차례로 찍힘. 글자는 신문 명조. 재구성 화면임은 설명란 [자료]에.
(() => {
  const X = M.PAPER, D = X.D;
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  RAW('gr_page', (ctx, it, k, age) => {
    const w = it.w || 800, h = it.h || 760, pad = it.pad || 56, sz = it.size || 40, lh = sz * 1.5;
    ctx.save();
    ctx.shadowColor = 'rgba(0,0,0,0.42)'; ctx.shadowBlur = 34; ctx.shadowOffsetX = 8; ctx.shadowOffsetY = 16;
    ctx.fillStyle = it.paper || '#eee5cf'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.shadowColor = 'transparent';
    const g = ctx.createRadialGradient(0, 0, w * 0.2, 0, 0, w * 0.75); g.addColorStop(0, 'rgba(120,90,40,0)'); g.addColorStop(1, 'rgba(120,90,40,0.22)');
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    const r = M.rng(it.seed || 3); ctx.fillStyle = 'rgba(90,70,40,0.10)'; for (let i = 0; i < 260; i++) ctx.fillRect(-w / 2 + r() * w, -h / 2 + r() * h, 2, 2);
    let y = -h / 2 + pad;
    ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic'; ctx.fillStyle = '#231d17';
    if (it.head) {
      let hs = it.headSize || sz * 1.45; ctx.font = `800 ${hs}px "Myeongjo", "Times New Roman", serif`;
      const hw = ctx.measureText(it.head).width; if (hw > w - pad * 2) { hs *= (w - pad * 2) / hw; ctx.font = `800 ${hs}px "Myeongjo", "Times New Roman", serif`; }
      y += hs; ctx.fillText(it.head, 0, y); y += 16;
      ctx.lineWidth = 3; ctx.strokeStyle = '#231d17'; ctx.beginPath(); ctx.moveTo(-w / 2 + pad, y); ctx.lineTo(w / 2 - pad, y); ctx.stroke();
      ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(-w / 2 + pad, y + 6); ctx.lineTo(w / 2 - pad, y + 6); ctx.stroke(); y += 10;
    }
    if (it.sub) { ctx.font = `italic 500 ${sz * 0.72}px "Myeongjo", "Times New Roman", serif`; y += sz * 0.9; ctx.fillText(it.sub, 0, y); y += sz * 0.5; }
    ctx.textAlign = it.align || 'left';
    const x0 = it.align === 'center' ? 0 : -w / 2 + pad;
    (it.lines || []).forEach((s, i) => {
      y += lh; const a = age - (it.t0 || 0.15) - i * (it.tl || 0.3); if (a < 0) return;
      const o = typeof s === 'string' ? { s } : s;
      ctx.font = `${o.b ? 700 : 500} ${(o.size || sz)}px "Myeongjo", "Times New Roman", serif`; ctx.fillStyle = o.c || '#231d17';
      const n = Math.ceil(o.s.length * clamp(a / 0.35)); ctx.fillText(o.s.slice(0, n), x0, y);
      if (M.RECA) { const m = ctx.getTransform(); const tw = ctx.measureText(o.s).width; M.RECA.push({ k: 't', t: 'gr_page', s: 'page', plate: 1, b: [m.e + x0, m.f + y - sz, m.e + x0 + tw, m.f + y + 8].map(Math.round) }); }
    });
    ctx.restore();
  }, 0.01);
})();


// ============================================================ 공기 (2026-11-19 "영상미가 부족, 2배 풍성"): 화면 위를 늘 떠도는 입자·빛
// gr_air: {kind: 'dust'(1848 먼지·햇빛 결) | 'gold'(사금 반짝) | 'data'(2026 빛 점·작은 사각) | 'coins'(떨어지는 금화), n, beam(빛줄기 true)}
(() => {
  const X = M.PAPER, D = X.D;
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  RAW('gr_air', (ctx, it, k, age) => {
    const W = 2100, H = 1000, n = it.n || 60, kind = it.kind || 'dust', r = M.rng(it.seed || 11);
    ctx.save(); if (it.cover) ctx.scale(it.cover, it.cover); ctx.translate(-960, -440);   // cover: 세로 쇼츠에서 가로 판을 키워 덮음
    if (it.beam) {                                                  // 비스듬한 빛줄기 두 갈래 (천천히 흔들림)
      ctx.save(); ctx.globalCompositeOperation = 'screen';
      [[0.28, 0.0], [0.62, 1.7]].forEach(([u, ph]) => {
        const x = u * W + Math.sin(age * 0.25 + ph) * 60, g = ctx.createLinearGradient(x, -100, x + 380, H);
        const c = kind === 'data' ? '120,200,255' : '255,214,150';
        g.addColorStop(0, `rgba(${c},${0.13 * (it.beam === true ? 1 : it.beam)})`); g.addColorStop(1, `rgba(${c},0)`);
        ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x - 60, -100); ctx.lineTo(x + 120, -100); ctx.lineTo(x + 560, H); ctx.lineTo(x + 180, H); ctx.closePath(); ctx.fill();
      });
      ctx.restore();
    }
    for (let i = 0; i < n; i++) {
      const sp = 0.4 + r(), x0 = r() * W, y0 = r() * H, ph = r() * 6.28, sz = 1 + r() * 3.2;
      let x, y, a;
      if (kind === 'coins') {
        y = ((y0 + age * 260 * sp) % (H + 200)) - 100; x = x0 + Math.sin(age * 1.5 + ph) * 20; a = 0.9;
        ctx.save(); ctx.translate(x, y); ctx.scale(Math.cos(age * 4 * sp + ph), 1); ctx.fillStyle = '#e8b93a'; ctx.strokeStyle = '#7a5a1a'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.arc(0, 0, 16 + sz * 3, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); ctx.restore(); continue;
      }
      if (kind === 'data') {                                        // 아래에서 위로 흐르는 작은 빛 사각
        y = H - ((H - y0 + age * 40 * sp) % H); x = x0 + Math.sin(age * 0.5 + ph) * 12; a = 0.25 + 0.35 * (0.5 + 0.5 * Math.sin(age * 2 * sp + ph));
        ctx.fillStyle = `rgba(140,215,255,${a})`; ctx.fillRect(x, y, sz * 1.6, sz * 1.6); continue;
      }
      x = (x0 + age * 14 * sp) % W; y = (y0 - age * 8 * sp + H) % H + Math.sin(age * 0.7 + ph) * 18;
      const tw = 0.5 + 0.5 * Math.sin(age * 1.8 * sp + ph);
      if (kind === 'gold') { a = 0.25 + 0.6 * Math.pow(tw, 6); ctx.fillStyle = `rgba(255,214,110,${a})`; ctx.beginPath(); ctx.arc(x, y, sz * 1.3, 0, Math.PI * 2); ctx.fill();
        if (tw > 0.97) { ctx.strokeStyle = `rgba(255,236,180,${a})`; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x - 12, y); ctx.lineTo(x + 12, y); ctx.moveTo(x, y - 12); ctx.lineTo(x, y + 12); ctx.stroke(); } }
      else { a = 0.12 + 0.22 * tw; ctx.fillStyle = `rgba(255,236,200,${a})`; ctx.beginPath(); ctx.arc(x, y, sz, 0, Math.PI * 2); ctx.fill(); }
    }
    ctx.restore();
  }, 0.01);
})();

// ============================================================ 3판 (2026-11-19 영상미 계획): 사진 깊이 · 시대 색 · 확대 물건
(() => {
  const X = M.PAPER, D = X.D;
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const at = (info, v) => (v == null ? 0 : typeof v === 'number' ? info.at(0) + v : info.at(v));
  const key = (info, arr, age, def) => {                             // [[t, v]…] 키프레임 (부드럽게)
    const a = (arr || []).map(([t, v]) => [at(info, t), v]); if (!a.length) return def;
    if (age <= a[0][0]) return a[0][1];
    for (let i = 1; i < a.length; i++) if (age < a[i][0]) { const k = (age - a[i - 1][0]) / (a[i][0] - a[i - 1][0]), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      const p = a[i - 1][1], q = a[i][1]; return Array.isArray(p) ? p.map((v, j) => v + (q[j] - v) * e) : p + (q - p) * e; }
    return a[a.length - 1][1];
  };

  // gr_depth: 사진 한 장을 깊이 겹으로 나눠 카메라가 그 사이를 지나감 (2.5D) + 초점 이동
  // {img|clip, layers:[{band:[y0,y1](0~1, 가로 띠) | ell:[cx,cy,rx,ry] | poly:[[x,y]…], d(깊이 0 먼 ~ 1 가까운), feather}],
  //  cam:[[t,[x,y,z]]…] (x·y = -1~1 흐름, z = 확대), focus:[[t, d]…] (초점 깊이 0~1), grade}
  const CACHE = {};
  function layerCanvas(img, L, W, H, idx, keyId) {
    const k = keyId + ':' + idx;
    if (CACHE[k]) return CACHE[k];
    const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
    g.drawImage(img, 0, 0, W, H);
    if (L.band || L.ell || L.poly || L.mask) {
      const m = document.createElement('canvas'); m.width = W; m.height = H; const mg = m.getContext('2d');
      mg.filter = `blur(${(L.feather == null ? 0.02 : L.feather) * W}px)`; mg.fillStyle = '#000';
      const mk = L.mask && X.imgs[L.mask];                              // 자동 앞 겹 (depth.py: 사람·물체 알파 그림, 2026-12-19)
      if (L.mask && !(mk && mk.width)) return null;                      // 아직 못 받은 겹은 그리지 않고 저장도 안 함 (빈 겹이 굳지 않게)
      if (mk && mk.width) mg.drawImage(mk, 0, 0, W, H);
      if (L.band) { mg.fillRect(-W, L.band[0] * H, W * 3, (L.band[1] - L.band[0]) * H); }
      if (L.ell) { mg.beginPath(); mg.ellipse(L.ell[0] * W, L.ell[1] * H, L.ell[2] * W, L.ell[3] * H, 0, 0, Math.PI * 2); mg.fill(); }
      if (L.poly) { mg.beginPath(); L.poly.forEach(([x, y], i) => (i ? mg.lineTo(x * W, y * H) : mg.moveTo(x * W, y * H))); mg.closePath(); mg.fill(); }
      g.globalCompositeOperation = 'destination-in'; g.drawImage(m, 0, 0);
    }
    CACHE[k] = c; return c;
  }
  RAW('gr_depth', (ctx, it, k, age, info) => {
    const img = X.imgs[it.img]; if (!img || !img.width) return;
    const W = it.w || 2040, H = it.h || 1180, iw = img.naturalWidth || img.width, ih = img.naturalHeight || img.height;
    const sc = Math.max(W / iw, H / ih) * 1.12, dw = iw * sc, dh = ih * sc;   // 겹이 움직여도 끝이 안 보이게 12% 크게
    const cam = key(info, it.cam, age, [0, 0, 1]), focus = key(info, it.focus, age, null);
    const layers = [{ d: 0 }, ...(it.layers || [])];
    ctx.save(); ctx.beginPath(); ctx.rect(-W / 2, -H / 2, W, H); ctx.clip();
    layers.forEach((L, i) => {
      const lc = i === 0 ? null : layerCanvas(img, L, Math.round(dw), Math.round(dh), i, it.img + (it.id || ''));
      if (i && !lc) return;
      const par = 0.25 + 0.75 * L.d, z = 1 + (cam[2] - 1) * (0.6 + 0.6 * L.d);
      const ox = -cam[0] * 90 * par, oy = -cam[1] * 60 * par;
      ctx.save(); ctx.translate(ox, oy); ctx.scale(z, z);
      const blur = focus == null ? 0 : Math.min(it.blurMax || 9, Math.abs(L.d - focus) * 10);   // blurMax: 자동 입체는 배경을 덜 흐림 (글자·간판이 배경에 있어도 읽히게)
      ctx.filter = `${it.grade || ''} ${blur > 0.4 ? `blur(${blur.toFixed(1)}px)` : ''}`.trim() || 'none';
      if (i === 0) ctx.drawImage(img, -dw / 2, -dh / 2, dw, dh);
      else {
        if (L.d > 0.6) { ctx.save(); ctx.filter = 'blur(18px) brightness(0)'; ctx.globalAlpha *= 0.35; ctx.drawImage(lc, -dw / 2 + 14, -dh / 2 + 22); ctx.restore(); ctx.filter = `${it.grade || ''} ${blur > 0.4 ? `blur(${blur.toFixed(1)}px)` : ''}`.trim() || 'none'; }
        ctx.drawImage(lc, -dw / 2, -dh / 2);
      }
      ctx.restore();
    });
    ctx.restore();
    { const m = ctx.getTransform(), q = [m.e - W / 2 * m.a, m.f - H / 2 * m.d, m.e + W / 2 * m.a, m.f + H / 2 * m.d];
      if (M.RECA) M.RECA.push({ k: 'm', t: 'nx_cine', b: q.map(Math.round) });
      if (X.L.mint && X.MR) X.MR.push(q); }                         // 사진 위 글자에 종이 띠가 저절로 (지폐 판 규칙)
  }, 0.01);

  // gr_grade: 시대 색보정 + 빛 (패널 전체 위, depth 0) — era 'w'(1848: 따뜻한 세피아·밝은 곳 번짐·긁힘·깜빡임) | 's'(2026: 청록·남색·빛 줄무늬)
  RAW('gr_grade', (ctx, it, k, age) => {
    const W = 2100, H = 1000, era = it.era || 'w', r = M.rng(Math.floor(age * 12) + 7);
    ctx.save(); ctx.translate(-960, -440);
    if (era === 'w') {
      ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(214,160,90,${it.a == null ? 0.38 : it.a})`; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'screen';                     // 할레이션: 위쪽에서 번지는 따뜻한 빛
      const g = ctx.createRadialGradient(W * 0.3, -40, 40, W * 0.3, -40, 900); g.addColorStop(0, 'rgba(255,190,120,0.16)'); g.addColorStop(1, 'rgba(255,190,120,0)');
      ctx.fillStyle = g; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'source-over';
      ctx.globalAlpha *= 0.035 + 0.025 * r(); ctx.fillStyle = '#fff3d6'; ctx.fillRect(-90, -60, W, H);    // 필름 깜빡임
      ctx.globalAlpha = 0.18; ctx.strokeStyle = '#f5e6c8'; ctx.lineWidth = 1.3;
      for (let i = 0; i < 3; i++) if (r() < 0.55) { const x = r() * W; ctx.beginPath(); ctx.moveTo(x, -60); ctx.lineTo(x + (r() - 0.5) * 12, H); ctx.stroke(); }   // 세로 긁힘
    } else {
      ctx.globalCompositeOperation = 'soft-light'; const g = ctx.createLinearGradient(0, 0, W, H); g.addColorStop(0, `rgba(40,150,190,${it.a == null ? 0.32 : it.a})`); g.addColorStop(1, 'rgba(30,40,110,0.3)');
      ctx.fillStyle = g; ctx.fillRect(-90, -60, W, H);
      ctx.globalCompositeOperation = 'screen';                     // 빛 줄무늬 (렌즈 빛) 천천히 지나감
      const x = ((age * 70) % (W + 800)) - 400, gl = ctx.createLinearGradient(x - 160, 0, x + 160, 0);
      gl.addColorStop(0, 'rgba(120,210,255,0)'); gl.addColorStop(0.5, 'rgba(120,210,255,0.07)'); gl.addColorStop(1, 'rgba(120,210,255,0)');
      ctx.fillStyle = gl; ctx.save(); ctx.transform(1, 0, -0.35, 1, 0, 0); ctx.fillRect(x - 160, -60, 320, H); ctx.restore();
    }
    ctx.restore();
  }, 0.01);

  // gr_prop: 물건 확대(삽입 샷) — 캐릭터 손의 물건 그림을 크게, 천천히 돌며 빛이 훑음 {kind, s, spin, shine}
  RAW('gr_prop', (ctx, it, k, age) => {
    const s = it.ps || 3, e = Math.min(1, age / 0.5), eb = 1 + 1.4 * Math.pow(e - 1, 3) + 0.4 * Math.pow(e - 1, 2);
    ctx.save(); ctx.scale(s * eb, s * eb); ctx.rotate((it.rot0 || 0) + Math.sin(age * 0.6) * (it.sway == null ? 0.05 : it.sway));
    ctx.translate(0, 110);
    X.grProp(ctx, it.kind, 0, 0, 1, true);
    ctx.restore();
    if (it.shine !== false) {                                        // 빛이 한 번씩 훑음
      const u = ((age * 0.45) % 1.6) - 0.3; if (u > 0 && u < 1) { ctx.save(); ctx.globalCompositeOperation = 'screen'; const x = -300 + 600 * u, g = ctx.createLinearGradient(x - 60, 0, x + 60, 0);
        g.addColorStop(0, 'rgba(255,240,200,0)'); g.addColorStop(0.5, 'rgba(255,240,200,0.35)'); g.addColorStop(1, 'rgba(255,240,200,0)'); ctx.fillStyle = g; ctx.transform(1, 0, -0.4, 1, 0, 0); ctx.fillRect(x - 60, -420, 120, 840); ctx.restore(); }
    }
  }, 0.01);
})();
