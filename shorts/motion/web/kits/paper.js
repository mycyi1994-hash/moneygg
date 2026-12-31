// kits/paper.js — '종이 콜라주' 해설 스타일 키트 (M.PAPER)
// 레퍼런스: 미주일기류 다큐 해설(Vox·조니 해리스 스타일). 구겨진 종이 / 칠판 배경 · 명조 제목 · 굵은 손글씨 메모 ·
// 폴라로이드·옛 그림 · 오려 붙인 메모 카드 · 도장 · 선 그림 아이콘 · 남색/먼지 낀 분홍 잉크 · 빨간 마커 동그라미.
// 배치: 위 제목 2줄(검정) · 가운데 큰 패널(y 430~1390) · 아래 큰 자막 2줄(검정, y 1470·1556). 그 아래는 유튜브 글자 자리.
//       가로 롱폼(M.wide, 1920×1080): 패널 y 0~880 · 아래 검정 띠에 자막 · 왼쪽 위 장 이름표(tab) · 왼쪽 아래 개미
// 움직임: 툭 붙는 등장(slap) · 스톱모션 떨림(boil) · 손으로 그리는 동그라미(circle) · 숫자 촤라락(roll) · 먼지 터짐(dust) · 필름 결(grain)
// 3판 추가: 손이 들고 와 내려놓기(reach) · 탐정 보드 압정·빨간 실(pushpin·yarn) · 타자기 글자(typed) · 그림 말풍선(speech) ·
//          반응 스티커(sticker) · 옛 필름 회상(film) · 깊이감(layer) · 코르크/책상 배경(background 'cork'·'desk')
// 글자 표시: *분홍* ^남색^  (제목에서는 *…* 가 분홍 상자 강조)
'use strict';
M.PAPER = (() => {
  const W = M.W;
  const C = {
    paper: '#e9e2d3', paper2: '#f6f1e6', ink: '#23365e', pink: '#c64b5f', red: '#e0383c', gray: '#7b7466', soft: '#a39b88',
    chalk: '#f1eee4', board: '#1e2123', yel: '#ffd23a', white: '#ffffff', shadow: 'rgba(40,30,15,0.28)', hl: '#ffd84a',
    gold: '#d9a53f', green: '#5f8a4b',
  };
  // 세로 쇼츠(1080×1920): 위 제목 · 가운데 패널 y 430~1390 · 아래 자막.
  // 가로 롱폼(1920×1080, M.wide): 패널이 화면 위쪽 거의 전부(y 0~880) · 아래 검정 띠에 자막 · 왼쪽 위 장(章) 이름표 · 왼쪽 아래 개미
  const WIDE = !!M.wide;
  const P = WIDE ? { x: 0, y: 0, w: M.W, h: 880 } : { x: 0, y: 430, w: 1080, h: 960 };
  const L = WIDE
    ? { wide: true, titleY: [0, 0], P, cx: P.x + P.w / 2, cy: P.y + P.h / 2, mascot: { x: 112, y: 852, s: 0.6 },
      cap: { y: 962, mid: 980, lh: 74, size: 58, w: 1640 }, tab: { x: 36, y: 30, size: 40, h: 64 } }
    : { titleY: [300, 392], P, cx: 540, cy: P.y + P.h / 2, mascot: { x: 110, y: 1336, s: 0.58 },
      cap: { y: 1470, lh: 86, size: 68, w: 1010 } };
  const V = {};
  const imgs = {};
  const S = { t: 0 };                                       // 지금 시각 (장면이 프레임마다 넣음)
  let serifF = (w, s) => `${w} ${s}px "Myeongjo", "Pretendard", serif`;
  let handF = (s) => `700 ${s}px "Gaegu", "NanumPen", "Pretendard", cursive`;   // 굵은 손글씨 (폰에서도 또렷) — 지폐 판(mint)은 함렛으로 바꿈
  const sansF = (w, s) => `${w} ${s}px "Pretendard", sans-serif`;
  const MK = { '*': C.pink, '^': C.ink };
  const num = (v, d = 0) => Number(v).toLocaleString('ko-KR', { minimumFractionDigits: d, maximumFractionDigits: d });

  // ---------------------------------------------------------------- 질감 (한 번 그려 두고 재사용)
  function paperTexMJ() {                                   // 미주일기 종이: 고른 연회색 + 옅은 구김 면·접힌 선 (얼룩 그늘 없음)
    return M.cached('paper-mj', P.w, P.h, (c) => {
      const r = M.rng(41);
      c.fillStyle = C.paper; c.fillRect(0, 0, P.w, P.h);
      for (let i = 0; i < 90; i++) {                       // 구김 면: 아주 옅은 밝고 어두운 조각
        const x = r() * P.w, y = r() * P.h, n = 3 + Math.floor(r() * 3), R = 120 + r() * 320;
        c.fillStyle = r() < 0.5 ? 'rgba(255,255,255,0.02)' : 'rgba(70,60,45,0.014)';
        c.beginPath();
        for (let k = 0; k < n; k++) { const a = (k / n) * Math.PI * 2 + r() * 0.8; const px = x + Math.cos(a) * R * (0.5 + r()), py = y + Math.sin(a) * R * (0.5 + r()); k ? c.lineTo(px, py) : c.moveTo(px, py); }
        c.closePath(); c.fill();
      }
      for (let i = 0; i < 40; i++) {                       // 접힌 선
        let x = r() * P.w, y = r() * P.h; const ang = r() * Math.PI, pts = [[x, y]];
        for (let k = 0; k < 3; k++) { x += Math.cos(ang + (r() - 0.5) * 0.5) * (120 + r() * 260); y += Math.sin(ang + (r() - 0.5) * 0.5) * (120 + r() * 260); pts.push([x, y]); }
        [['rgba(255,255,255,0.20)', 0], ['rgba(80,70,52,0.07)', 1.4]].forEach(([col, off]) => {
          c.strokeStyle = col; c.lineWidth = 1.1; c.beginPath();
          pts.forEach(([px, py], j) => (j ? c.lineTo(px + off, py + off) : c.moveTo(px + off, py + off))); c.stroke();
        });
      }
      for (let i = 0; i < 26000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(90,75,50,0.035)' : 'rgba(255,255,255,0.045)'; c.fillRect(r() * P.w, r() * P.h, 1.4, 1.4); }
    });
  }
  function paperTex() {
    if (L.mijoo) return paperTexMJ();
    return M.cached('paper-tex2', P.w, P.h, (c) => {
      const r = M.rng(77);
      c.fillStyle = C.paper; c.fillRect(0, 0, P.w, P.h);
      for (let i = 0; i < 70; i++) {                       // 구김: 부드러운 그늘·빛 조각
        const x = r() * P.w, y = r() * P.h, rad = 60 + r() * 260, dark = r() < 0.55;
        const g = c.createRadialGradient(x, y, 0, x, y, rad);
        g.addColorStop(0, dark ? 'rgba(120,105,80,0.09)' : 'rgba(255,255,255,0.16)'); g.addColorStop(1, 'rgba(0,0,0,0)');
        c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      }
      for (let i = 0; i < 22; i++) {                       // 접힌 자국 (아주 옅게)
        let x = r() * P.w, y = r() * P.h;
        const pts = [[x, y]];
        const ang = r() * Math.PI;
        for (let k = 0; k < 4; k++) { x += Math.cos(ang + (r() - 0.5) * 0.9) * (60 + r() * 140); y += Math.sin(ang + (r() - 0.5) * 0.9) * (60 + r() * 140); pts.push([x, y]); }
        [['rgba(255,255,255,0.22)', 0], ['rgba(90,78,58,0.10)', 1.6]].forEach(([col, off]) => {
          c.strokeStyle = col; c.lineWidth = 1.3; c.beginPath();
          pts.forEach(([px, py], j) => (j ? c.lineTo(px + off, py + off) : c.moveTo(px + off, py + off)));
          c.stroke();
        });
      }
      for (let i = 0; i < 30000; i++) {                    // 종이 결·섬유
        c.fillStyle = r() < 0.5 ? 'rgba(90,75,50,0.05)' : 'rgba(255,255,255,0.06)';
        c.fillRect(r() * P.w, r() * P.h, 1.4, 1.4);
      }
      c.strokeStyle = 'rgba(110,95,70,0.07)'; c.lineWidth = 1;
      for (let i = 0; i < 260; i++) { const x = r() * P.w, y = r() * P.h, a = r() * 6.28, l = 6 + r() * 16; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); c.stroke(); }
      const v = c.createRadialGradient(P.w / 2, P.h / 2, P.h * 0.35, P.w / 2, P.h / 2, P.h * 0.85);
      v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(70,55,30,0.22)');
      c.fillStyle = v; c.fillRect(0, 0, P.w, P.h);
    });
  }
  function boardTex() {
    return M.cached('board-tex2', P.w, P.h, (c) => {
      const r = M.rng(5);
      c.fillStyle = C.board; c.fillRect(0, 0, P.w, P.h);
      for (let i = 0; i < 46; i++) {                       // 분필 지운 자국
        const x = r() * P.w, y = r() * P.h, rad = 60 + r() * 260;
        const g = c.createRadialGradient(x, y, 0, x, y, rad);
        g.addColorStop(0, 'rgba(255,255,255,0.045)'); g.addColorStop(1, 'rgba(255,255,255,0)');
        c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      }
      for (let i = 0; i < 16000; i++) { c.fillStyle = 'rgba(255,255,255,0.035)'; c.fillRect(r() * P.w, r() * P.h, 1.3, 1.3); }
      const v = c.createRadialGradient(P.w / 2, P.h / 2, P.h * 0.3, P.w / 2, P.h / 2, P.h * 0.85);
      v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.5)');
      c.fillStyle = v; c.fillRect(0, 0, P.w, P.h);
    });
  }
  // ---------------------------------------------------------------- 그림체 3가지 (같은 장면을 다른 인쇄물처럼)
  //  collage: 종이 콜라주 (기본) · news: 옛날 신문 (회색 신문지 + 망점 사진 + 빨간 펜만 색) ·
  //  riso: 리소 인쇄 (크림 종이에 청록·형광 분홍·노랑 잉크, 판이 살짝 어긋남) ·
  //  cine: 실사 다큐 (어두운 무대 + 화면 가득 사진·영상 + 영화 색보정: S자 대비·채도 덜기·청록 그늘/따뜻한 빛·비네트)
  // 색은 그림을 다 그린 뒤 패널 화소를 한 번에 바꿔서(post) 입힘 → 장면 코드는 그림체를 몰라도 됨
  const ST = { name: 'collage' };
  const STYLES = { collage: { box: C.pink }, news: { box: '#c4161c' }, riso: { box: '#ff48b0' }, cine: { box: '#b3121f' } };
  function setStyle(name) { ST.name = STYLES[name] ? name : 'collage'; }
  function newsTex() {
    return M.cached('news-tex', P.w, P.h, (c) => {
      const r = M.rng(41);
      c.fillStyle = '#ebe6d8'; c.fillRect(0, 0, P.w, P.h);
      c.fillStyle = 'rgba(60,55,45,0.09)';                     // 신문 단(段)과 글줄 (아주 옅게)
      for (let col = 0; col < 4; col++) {
        const x0 = 30 + col * 262;
        for (let y = 30; y < P.h - 20; y += 15) if (r() > 0.06) c.fillRect(x0, y, 236 - (r() < 0.12 ? 90 * r() : 0), 5);
      }
      c.fillStyle = 'rgba(60,55,45,0.10)';
      for (let col = 1; col < 4; col++) c.fillRect(30 + col * 262 - 13, 24, 1.5, P.h - 48);
      for (let i = 0; i < 26000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(80,70,50,0.05)' : 'rgba(255,255,255,0.06)'; c.fillRect(r() * P.w, r() * P.h, 1.4, 1.4); }
      for (let i = 0; i < 18; i++) {                         // 누렇게 바랜 얼룩
        const x = r() * P.w, y = r() * P.h, rad = 30 + r() * 120, g = c.createRadialGradient(x, y, 0, x, y, rad);
        g.addColorStop(0, 'rgba(150,120,60,0.08)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      }
      const v = c.createRadialGradient(P.w / 2, P.h / 2, P.h * 0.35, P.w / 2, P.h / 2, P.h * 0.85);
      v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(60,50,30,0.2)'); c.fillStyle = v; c.fillRect(0, 0, P.w, P.h);
    });
  }
  function risoTex() {
    return M.cached('riso-tex', P.w, P.h, (c) => {
      const r = M.rng(43);
      c.fillStyle = '#f7f0e2'; c.fillRect(0, 0, P.w, P.h);
      for (let i = 0; i < 22000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(120,100,70,0.05)' : 'rgba(255,255,255,0.08)'; c.fillRect(r() * P.w, r() * P.h, 1.6, 1.6); }
    });
  }
  function cineTex() {                                       // 실사 다큐: 가운데가 아주 살짝 밝은 숯색 무대 + 고운 결
    return M.cached('cine-tex', P.w, P.h, (c) => {
      const r = M.rng(61);
      c.fillStyle = '#0d0e11'; c.fillRect(0, 0, P.w, P.h);
      const g = c.createRadialGradient(P.w * 0.5, P.h * 0.42, 0, P.w * 0.5, P.h * 0.42, P.w * 0.62);
      g.addColorStop(0, 'rgba(58,64,74,0.55)'); g.addColorStop(0.55, 'rgba(30,34,40,0.35)'); g.addColorStop(1, 'rgba(0,0,0,0)');
      c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      for (let i = 0; i < 26000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(255,255,255,0.025)' : 'rgba(0,0,0,0.12)'; c.fillRect(r() * P.w, r() * P.h, 1.5, 1.5); }
    });
  }
  function corkTex() {                                       // 코르크 게시판 (탐정 보드). 신문·리소 그림체에선 색을 빼 둠 (빨강·분홍 잉크로 물들지 않게)
    const plain = ST.name !== 'collage';                     // 신문·리소: 밝고 결이 옅게 (망점·잉크로 바뀔 때 잡음처럼 보이지 않게)
    return M.cached('cork-tex-' + (plain ? 'gray' : 'brown'), P.w, P.h, (c) => {
      const r = M.rng(55);
      c.fillStyle = plain ? '#d6cebf' : '#b48656'; c.fillRect(0, 0, P.w, P.h);
      const a = plain ? 0.35 : 1;
      for (let i = 0; i < (plain ? 26000 : 70000); i++) {
        const v = r(), s = 1 + r() * 3.2;
        c.fillStyle = v < 0.34 ? `rgba(92,58,28,${0.26 * a})` : v < 0.68 ? `rgba(232,196,148,${0.24 * a})` : `rgba(60,36,16,${0.2 * a})`;
        c.fillRect(r() * P.w, r() * P.h, s, s * (0.5 + r()));
      }
      const v = c.createRadialGradient(P.w / 2, P.h / 2, P.h * 0.3, P.w / 2, P.h / 2, P.h * 0.85);
      v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(40,22,8,${plain ? 0.12 : 0.38})`); c.fillStyle = v; c.fillRect(0, 0, P.w, P.h);
    });
  }
  function deskTex() {                                       // 나무 책상 (위에서 내려다본 사진·서류 장면)
    return M.cached('desk-tex', P.w, P.h, (c) => {
      const r = M.rng(57);
      c.fillStyle = '#6d4a2e'; c.fillRect(0, 0, P.w, P.h);
      for (let y = 0; y < P.h; y += 2) {                    // 나뭇결: 가로로 흐르는 물결 줄
        const a = 0.05 + 0.07 * Math.abs(Math.sin(y * 0.031) * Math.sin(y * 0.0071 + 1.3));
        c.fillStyle = `rgba(${r() < 0.5 ? '40,24,12' : '150,104,64'},${a})`; c.fillRect(0, y, P.w, 2);
      }
      c.strokeStyle = 'rgba(35,20,10,0.18)'; c.lineWidth = 2;
      for (let i = 0; i < 40; i++) {
        const y0 = r() * P.h; c.beginPath();
        for (let x = 0; x <= P.w; x += 30) { const y = y0 + Math.sin(x * 0.006 + i) * 16 + Math.sin(x * 0.02 + i * 3) * 4; x ? c.lineTo(x, y) : c.moveTo(x, y); }
        c.stroke();
      }
      for (let i = 0; i < 6; i++) { c.fillStyle = 'rgba(30,16,6,0.5)'; c.fillRect(0, (i + 1) * P.h / 6 + (r() - 0.5) * 20, P.w, 3); }   // 판자 이음매
      const v = c.createRadialGradient(P.w / 2, P.h / 2, P.h * 0.25, P.w / 2, P.h / 2, P.h * 0.85);
      v.addColorStop(0, 'rgba(255,220,170,0.08)'); v.addColorStop(1, 'rgba(20,10,4,0.5)'); c.fillStyle = v; c.fillRect(0, 0, P.w, P.h);
    });
  }
  // 배경은 카메라보다 넉넉하게 (가장자리가 비지 않게 1.3배로 깔아 둠). bg: 없음=종이 · true/'board'=칠판 · 'cork' · 'desk'
  // cine 그림체: 없음·true = 어두운 무대 (칠판은 'board' 로 따로)
  function blueprintTex() {                                // 어두운 청사진: 짙은 남색 + 가는 격자
    return M.cached('noir-blue', P.w, P.h, (c) => {
      const g = c.createRadialGradient(P.w / 2, P.h * 0.45, 0, P.w / 2, P.h / 2, P.w * 0.7);
      g.addColorStop(0, '#13233a'); g.addColorStop(1, '#070d17'); c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      for (let x = 0; x <= P.w; x += 40) { c.strokeStyle = x % 200 === 0 ? 'rgba(140,180,220,0.10)' : 'rgba(140,180,220,0.045)'; c.lineWidth = 1; c.beginPath(); c.moveTo(x, 0); c.lineTo(x, P.h); c.stroke(); }
      for (let y = 0; y <= P.h; y += 40) { c.strokeStyle = y % 200 === 0 ? 'rgba(140,180,220,0.10)' : 'rgba(140,180,220,0.045)'; c.beginPath(); c.moveTo(0, y); c.lineTo(P.w, y); c.stroke(); }
      const r = M.rng(9); for (let i = 0; i < 9000; i++) { c.fillStyle = 'rgba(200,220,255,0.03)'; c.fillRect(r() * P.w, r() * P.h, 1.2, 1.2); }
    });
  }
  function slateTex() {                                    // 분필 칠판: 녹빛이 도는 검정 + 지운 자국
    return M.cached('noir-slate', P.w, P.h, (c) => {
      const r = M.rng(17); c.fillStyle = '#121714'; c.fillRect(0, 0, P.w, P.h);
      for (let i = 0; i < 60; i++) {
        const x = r() * P.w, y = r() * P.h, rad = 80 + r() * 320, g = c.createRadialGradient(x, y, 0, x, y, rad);
        g.addColorStop(0, 'rgba(220,230,220,0.05)'); g.addColorStop(1, 'rgba(220,230,220,0)'); c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      }
      for (let i = 0; i < 40; i++) {                       // 지우개 자국 (가로로 긴 흔적)
        const x = r() * P.w, y = r() * P.h, w = 160 + r() * 360; c.fillStyle = 'rgba(220,230,220,0.025)'; c.fillRect(x, y, w, 26 + r() * 30);
      }
      for (let i = 0; i < 18000; i++) { c.fillStyle = 'rgba(230,235,230,0.03)'; c.fillRect(r() * P.w, r() * P.h, 1.3, 1.3); }
    });
  }
  function background(ctx, bg) {
    if (L.mint) { ctx.drawImage(mintTex(), P.x, P.y, P.w, P.h); return; }   // 지폐 판: 카메라 밖(패널 좌표)에 그대로 — 테두리가 화면 끝에 보이게
    if (L.noir && (bg === 'blueprint' || bg === 'chalk')) { ctx.drawImage(bg === 'blueprint' ? blueprintTex() : slateTex(), P.x - P.w * 0.15, P.y - P.h * 0.15, P.w * 1.3, P.h * 1.3); return; }
    const tex = bg === 'cork' ? corkTex() : bg === 'desk' ? deskTex() : bg === 'board' ? boardTex() : ST.name === 'cine' ? cineTex() : bg ? boardTex()
      : ST.name === 'news' ? newsTex() : ST.name === 'riso' ? risoTex() : paperTex();
    ctx.drawImage(tex, P.x - P.w * 0.15, P.y - P.h * 0.15, P.w * 1.3, P.h * 1.3);
  }
  const clamp01 = (x) => (x < 0 ? 0 : x > 1 ? 1 : x);
  // 옛날 신문: 회색조 + 대비 + 중간 밝기(사진)엔 망점 + 빨강·분홍만 빨간 잉크로 남김
  function postNews(a, w) {
    for (let i = 0, p = 0; i < a.length; i += 4, p++) {
      const r = a[i], g = a[i + 1], b = a[i + 2];
      let L = (0.299 * r + 0.587 * g + 0.114 * b) / 255;
      L = clamp01((L - 0.5) * 1.18 + 0.52);
      if (L > 0.3 && L < 0.82) {                                   // 망점 (8px 격자)
        const x = p % w, y = (p / w) | 0;
        const dot = Math.cos(x * 0.785) * Math.cos(y * 0.785);
        L = clamp01((L - 0.5 + 0.2 * dot) * 2.1 + 0.5);
      }
      const red = clamp01(((r - Math.max(g, b)) / 255 - 0.2) * 3.6);       // 또렷한 빨강만 (코르크·살색은 회색으로)
      const gr = 28 + (236 - 28) * L, gg = 27 + (230 - 27) * L, gb = 24 + (214 - 24) * L;
      a[i] = gr + (198 - gr) * red; a[i + 1] = gg + (30 - gg) * red; a[i + 2] = gb + (34 - gb) * red;
    }
  }
  // 리소 인쇄: 어두움 → 청록 잉크, 빨강·그늘 → 형광 분홍(3px 어긋나게), 노랑 → 노랑 잉크. 잉크는 곱하기로 섞임 + 고정 거친 결
  function postRiso(a, w) {
    const src = new Uint8ClampedArray(a);
    const n = a.length / 4;
    for (let p = 0; p < n; p++) {
      const i = p * 4, r = src[i], g = src[i + 1], b = src[i + 2];
      const L = (0.299 * r + 0.587 * g + 0.114 * b) / 255;
      const q = Math.max(0, p - 3 - 2 * w) * 4, r2 = src[q], g2 = src[q + 1], b2 = src[q + 2];
      const L2 = (0.299 * r2 + 0.587 * g2 + 0.114 * b2) / 255;
      const h = (((p * 2654435761) >>> 0) / 4294967296 - 0.5) * 0.16;   // 화소마다 고정된 잉크 결 (잉크 묻은 곳만)
      const red = clamp01(((r - Math.max(g, b)) / 255 - 0.12) * 3.4);          // 빨강·분홍 → 분홍 잉크만 (청록 빼고). 노랑(형광펜)은 분홍이 안 섞이게
      const red2 = clamp01(((r2 - Math.max(g2, b2)) / 255 - 0.12) * 3.4);
      const tl0 = clamp01((1 - L - 0.1) * 1.3) * (1 - red);
      const pk0 = clamp01(red2 * 1.2 + clamp01(0.62 - L2) * 0.3);
      const tl = tl0 > 0.02 ? clamp01(tl0 + h) : 0, pk = pk0 > 0.02 ? clamp01(pk0 + h) : 0;
      const yl = clamp01(((Math.min(r, g) - b) / 255) * 2.6 - 0.2);
      const mt = [1 - tl, 1 - tl * (1 - 0.51), 1 - tl * (1 - 0.54)];  // 청록 #00838a
      const mp = [1, 1 - pk * (1 - 0.28), 1 - pk * (1 - 0.69)];       // 형광 분홍 #ff48b0
      const my = [1, 1 - yl * (1 - 0.91), 1 - yl];                    // 노랑 #ffe800
      a[i] = 247 * mt[0] * mp[0] * my[0]; a[i + 1] = 240 * mt[1] * mp[1] * my[1]; a[i + 2] = 226 * mt[2] * mp[2] * my[2];
    }
  }
  // 실사 다큐: 영화 색보정 — 채도 22% 덜기 → 그늘은 청록·밝은 곳은 따뜻하게(흑백 옛 사진도 은은한 두 톤) →
  // S자 대비(검정은 살짝 들리고 흰색은 부드럽게, 12~244). 비네트는 그 뒤에 그라데이션으로 덮음
  let CLUT = null;
  function postCine(a) {
    if (!CLUT) {
      CLUT = new Float32Array(256);
      for (let i = 0; i < 256; i++) { const x = i / 255, sc = x + 0.52 * x * (1 - x) * (2 * x - 1); CLUT[i] = 7 + sc * 240; }
    }
    for (let i = 0; i < a.length; i += 4) {
      let r = a[i], g = a[i + 1], b = a[i + 2];
      const Y = 0.299 * r + 0.587 * g + 0.114 * b, l = Y / 255, ws = (1 - l) * (1 - l) * 0.9, wh = l * l * 0.9;
      r = Y + (r - Y) * 0.78 - 12 * ws + 14 * wh; g = Y + (g - Y) * 0.78 + 3 * ws + 5 * wh; b = Y + (b - Y) * 0.78 + 12 * ws - 12 * wh;
      a[i] = CLUT[r < 0 ? 0 : r > 255 ? 255 : r | 0]; a[i + 1] = CLUT[g < 0 ? 0 : g > 255 ? 255 : g | 0]; a[i + 2] = CLUT[b < 0 ? 0 : b > 255 ? 255 : b | 0];
    }
  }
  function vignette(ctx) {
    const v = M.cached('cine-vig', P.w, P.h, (c) => {
      const g = c.createRadialGradient(P.w / 2, P.h / 2, P.h * 0.42, P.w / 2, P.h / 2, P.w * 0.62);
      g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.42)'); c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
    });
    ctx.drawImage(v, P.x, P.y);
  }
  function post(ctx) {
    if (ST.name === 'collage') return;
    const img = ctx.getImageData(P.x, P.y, P.w, P.h);
    (ST.name === 'news' ? postNews : ST.name === 'cine' ? postCine : postRiso)(img.data, P.w);
    ctx.putImageData(img, P.x, P.y);
    if (ST.name === 'cine') vignette(ctx);
  }
  // ---------------------------------------------------------------- 실사 다큐(cine) '살아 있는 배경' (2026-10 '9점' 작업)
  // atmos: 영사기 빛줄기(위 왼쪽에서 비스듬히, 천천히 숨 쉬듯) + 그 빛 안에서 반짝이는 먼지 + 두 겹 옅은 연기(서로 반대로 흐름) +
  //        15초마다 한 번 가장자리에서 번지는 따뜻한 빛(light leak) + 1초 12번 아주 옅은 깜빡임. o = vis.atmos {beam:'left'|'right'|false, haze, leak, dust}
  function beamTex(side) {
    return M.cached('cine-beam-' + side, P.w, P.h, (c) => {
      c.filter = 'blur(38px)';
      const sx = side === 'right' ? P.w + 60 : -60, dir = side === 'right' ? -1 : 1;
      const g = c.createLinearGradient(sx, -40, sx + dir * P.w * 0.9, P.h * 0.9);
      g.addColorStop(0, 'rgba(255,236,200,0.55)'); g.addColorStop(0.45, 'rgba(255,226,180,0.22)'); g.addColorStop(1, 'rgba(255,220,170,0)');
      c.fillStyle = g; c.beginPath(); c.moveTo(sx, -40); c.lineTo(sx + dir * P.w * 0.62, P.h + 40); c.lineTo(sx + dir * P.w * 1.05, P.h + 40);
      c.lineTo(sx + dir * 120, -40); c.closePath(); c.fill();
      c.filter = 'none';
    });
  }
  function hazeTex(i) {
    return M.cached('cine-haze-' + i, 480, 220, (c) => {
      const r = M.rng(300 + i);
      for (let k = 0; k < 90; k++) {
        const x = r() * 480, y = r() * 220, rad = 20 + r() * 70, g = c.createRadialGradient(x, y, 0, x, y, rad);
        g.addColorStop(0, `rgba(255,255,255,${0.05 + r() * 0.08})`); g.addColorStop(1, 'rgba(255,255,255,0)');
        c.fillStyle = g; c.fillRect(0, 0, 480, 220);
      }
    });
  }
  function atmos(ctx, o = {}) {
    if (M.PROBE || ST.name !== 'cine') return;
    const t = S.t, side = o.beam === undefined ? 'left' : o.beam;
    ctx.save(); ctx.beginPath(); ctx.rect(P.x, P.y, P.w, P.h); ctx.clip();
    ctx.globalCompositeOperation = 'screen';
    if (side) { ctx.globalAlpha = (o.beamA || 0.3) * (0.8 + 0.2 * Math.sin(t * 0.6)); ctx.drawImage(beamTex(side), P.x, P.y); }
    const hz = o.haze == null ? 1 : o.haze;
    if (hz > 0) {                                                     // 두 겹 연기: 크게 늘려 천천히 흐름
      [[0, 7, 0.26], [1, -5, 0.18]].forEach(([i, v, a]) => {
        const ox = ((t * v) % (P.w * 0.4)) - P.w * 0.2;
        ctx.globalAlpha = a * hz; ctx.drawImage(hazeTex(i), P.x - P.w * 0.2 + ox, P.y - P.h * 0.1, P.w * 1.4, P.h * 1.2);
      });
    }
    const nd = o.dust == null ? 70 : o.dust, r = M.rng(77);          // 빛 속 먼지: 빛줄기 안이면 밝게
    for (let i = 0; i < nd; i++) {
      const x0 = r() * P.w, y0 = r() * P.h, vx = (r() - 0.3) * 9, vy = (r() - 0.6) * 6, ph = r() * 6.28, sz = 0.8 + r() * 1.9;
      const x = ((x0 + vx * t + Math.sin(t * 0.7 + ph) * 14) % P.w + P.w) % P.w, y = ((y0 + vy * t + Math.cos(t * 0.5 + ph) * 10) % P.h + P.h) % P.h;
      const along = side === 'right' ? (P.w - x) : x, inBeam = side ? Math.abs(y - along * 0.95) < 90 + along * 0.35 : false;
      ctx.globalAlpha = (inBeam ? 0.75 : 0.22) * (0.6 + 0.4 * Math.sin(t * 2.1 + ph));
      ctx.fillStyle = '#fff2dc'; ctx.beginPath(); ctx.arc(P.x + x, P.y + y, sz, 0, Math.PI * 2); ctx.fill();
    }
    if (o.leak !== false) {                                           // 15초마다 한 번, 3초 동안 가장자리에서 번지는 따뜻한 빛
      const per = 15, ph = (t + (o.leakAt || 4)) % per;
      if (ph < 3) {
        const k = Math.sin(Math.PI * ph / 3), left = Math.floor((t + 4) / per) % 2 === 0;
        const lx = P.x + (left ? -40 : P.w + 40), g = ctx.createRadialGradient(lx, P.y + P.h * 0.35, 0, lx, P.y + P.h * 0.35, P.h * 0.95);
        g.addColorStop(0, `rgba(255,150,70,${0.22 * k})`); g.addColorStop(0.5, `rgba(255,110,40,${0.08 * k})`); g.addColorStop(1, 'rgba(255,100,30,0)');
        ctx.globalAlpha = 1; ctx.fillStyle = g; ctx.fillRect(P.x, P.y, P.w, P.h);
      }
    }
    ctx.globalCompositeOperation = 'source-over';
    const fl = M.rng(4000 + Math.floor(t * 12))();                    // 영사기 깜빡임 (아주 옅게)
    ctx.globalAlpha = 1; ctx.fillStyle = `rgba(0,0,0,${0.01 + fl * 0.025})`; ctx.fillRect(P.x, P.y, P.w, P.h);
    ctx.restore();
  }
  // plate: 장면 뒤에 흐리고 어둡게 까는 '살아 있는 배경' — 옛 영상(clip·seq, 반복 재생) 또는 사진(img).
  //   p = {clip | seq:[[구간, 초]…] | img, dim 0.55, blur 2(작게 흐림 → 늘려서 더 부드러움), rate 1, zoom 1.18, sharp(false)}
  const PB = {};
  function plate(ctx, p, age) {
    let src = null;
    if (p.img) src = imgs[p.img];
    else {
      let name = p.clip, a = age;
      if (p.seq && p.seq.length) {
        const tot = p.seq.reduce((u, q) => u + q[1], 0); let x = age % tot;
        for (const [c, d] of p.seq) { if (x < d) { name = c; a = x; break; } x -= d; }
      }
      const F = (M.PAPER.clips || {})[name];
      if (F && F.frames.length) src = F.frames[Math.floor(Math.max(0, a) * F.fps * (p.rate || 1)) % F.frames.length];
    }
    if (!src || !src.width) return;
    const bw = p.sharp ? 960 : 384, bh = p.sharp ? 440 : 176, key = bw + 'x' + bh;
    if (!PB[key]) PB[key] = M.canvas(bw, bh);
    const c = PB[key].getContext('2d');
    c.save(); c.filter = p.blur === 0 ? 'none' : `blur(${p.blur || 2}px)`;
    const ir = src.width / src.height, r = bw / bh;
    let sw = src.width, sh = src.height; if (ir > r) sw = src.height * r; else sh = src.width / r;
    c.drawImage(src, (src.width - sw) / 2, (src.height - sh) / 2, sw, sh, -4, -4, bw + 8, bh + 8);
    c.restore();
    const z = (p.zoom || 1.18) + 0.03 * Math.sin(age * 0.12);
    ctx.save(); ctx.imageSmoothingEnabled = true;
    ctx.drawImage(PB[key], P.x + P.w / 2 - P.w * z / 2, P.y + P.h / 2 - P.h * z / 2, P.w * z, P.h * z);
    ctx.fillStyle = `rgba(6,7,10,${p.dim == null ? 0.55 : p.dim})`; ctx.fillRect(P.x - P.w * 0.2, P.y - P.h * 0.2, P.w * 1.4, P.h * 1.4);
    ctx.restore();
  }
  // 원근 기울기(가짜 3D): 그림을 세로 띠로 잘라 띠마다 크기를 달리 그림 → y축으로 돌아간 종이처럼 보임. ang 라디안(+ = 오른쪽이 멀어짐)
  const TB = {};
  function tiltDraw(ctx, src, w, h, ang, o = {}) {
    const key = Math.round(w) + 'x' + Math.round(h);
    if (!TB[key]) TB[key] = M.canvas(Math.round(w), Math.round(h));
    const b = TB[key], c = b.getContext('2d');
    c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, b.width, b.height);
    c.translate(b.width / 2, b.height / 2); (o.draw || (() => drawImg(c, src, w, h, o)))(c); c.setTransform(1, 0, 0, 1, 0, 0);
    const N = 40, f = o.f || 1700, sa = Math.sin(ang), ca = Math.cos(ang);
    if (o.shadow !== false) {                                       // 그림자는 기울어진 네모 하나로 (띠마다 그리면 겹쳐 얼룩짐)
      const sL = f / (f - (w / 2) * sa), sR = f / (f + (w / 2) * sa), xL = (-w / 2) * ca * sL, xR = (w / 2) * ca * sR;
      ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 12; ctx.fillStyle = '#1a1a1a';
      ctx.beginPath(); ctx.moveTo(xL, -h * sL / 2); ctx.lineTo(xR, -h * sR / 2); ctx.lineTo(xR, h * sR / 2); ctx.lineTo(xL, h * sL / 2); ctx.closePath(); ctx.fill();
      ctx.restore();
    }
    for (let i = 0; i < N; i++) {
      const u0 = -w / 2 + (w * i) / N, u1 = u0 + w / N;
      const s0 = f / (f + u0 * sa), s1 = f / (f + u1 * sa), x0 = u0 * ca * s0, x1 = u1 * ca * s1, sm = (s0 + s1) / 2;
      ctx.drawImage(b, (w * i) / N, 0, w / N + 0.6, h, x0, -h * sm / 2, x1 - x0 + 0.6, h * sm);
    }
  }
  // 필름 결 + 떠다니는 먼지 (패널 위에 아주 옅게, 1초에 6번 바뀜). 결을 부드럽게 해서 영상 용량이 커지지 않게
  // (예전: 1초 12번 + 각진 잡음 → 1분 47초가 187MB. 유튜브가 다시 압축할 때도 깨짐이 덜함)
  function grain(ctx, dark) {
    if (M.PROBE) return;                                              // 화면 검사 중엔 결·먼지 빼고 (진짜 움직임만 잼)
    const f = Math.floor(S.t * 6) % 4, gw = Math.round(P.w / 4), gh = Math.round(P.h / 4);   // 세로 270×240 (패널의 1/4)
    const pat = (f) => M.cached('grain2-' + f, gw, gh, (c) => {
      const r = M.rng(100 + f), id = c.createImageData(gw, gh);
      for (let i = 0; i < id.data.length; i += 4) { const v = r() * 255; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 20; }
      c.putImageData(id, 0, 0);
    });
    ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.imageSmoothingEnabled = true;
    if (L.glide) {                                                    // 4편부터: 무늬 여섯이 이어지며 서로 녹아듦 — 1초 6번 통째로 바뀌면 어두운 화면이 6번씩 깜박임 (2026-12-28 집값 편 1차 렌더: 5프레임마다 화면 전체가 튐)
      const g = S.t * 5, i = Math.floor(g), u = (g - i) * Math.PI / 2, ga = ctx.globalAlpha;
      ctx.globalAlpha = ga * Math.cos(u); ctx.drawImage(pat(i % 6), P.x, P.y, P.w, P.h); ctx.globalAlpha = ga * Math.sin(u); ctx.drawImage(pat((i + 1) % 6), P.x, P.y, P.w, P.h);
    } else ctx.drawImage(pat(f), P.x, P.y, P.w, P.h);
    ctx.restore();
    const r = M.rng(31);
    ctx.save(); ctx.fillStyle = dark ? 'rgba(255,255,255,0.22)' : 'rgba(255,250,235,0.55)';
    for (let i = 0; i < 16; i++) {
      const x = (r() * P.w + S.t * (8 + r() * 14)) % P.w, y = P.y + ((r() * P.h - S.t * (5 + r() * 10)) % P.h + P.h) % P.h;
      ctx.globalAlpha = 0.35 + 0.35 * Math.sin(S.t * 1.7 + i);
      ctx.beginPath(); ctx.arc(x, y, 1.5 + r() * 2.2, 0, Math.PI * 2); ctx.fill();
    }
    ctx.restore();
  }

  // 은은한 빛: 따뜻한 빛 번짐 두 개가 아주 천천히 떠다님 (화면이 멈춰 보이지 않게, 눈에 거슬리지 않게 아주 옅게)
  function glow(ctx, dark) {
    if (M.PROBE) return;
    const t = S.t;
    ctx.save(); ctx.globalCompositeOperation = dark ? 'screen' : 'soft-light';
    [[0.13, 0.0, 0.55], [0.09, 2.1, 0.4]].forEach(([sp, ph, a]) => {
      const x = P.x + P.w * (0.5 + 0.42 * Math.sin(t * sp + ph)), y = P.y + P.h * (0.45 + 0.3 * Math.cos(t * sp * 0.8 + ph));
      const r = P.w * 0.42, g = ctx.createRadialGradient(x, y, 0, x, y, r);
      g.addColorStop(0, `rgba(255,214,150,${(dark ? 0.07 : 0.22) * a})`); g.addColorStop(1, 'rgba(255,214,150,0)');
      ctx.fillStyle = g; ctx.fillRect(P.x, P.y, P.w, P.h);
    });
    ctx.restore();
  }

  // ---------------------------------------------------------------- 움직임 도우미
  // 스톱모션 '떨림': 1초에 8번 바뀌는 아주 작은 흔들림 (손으로 오려 붙인 느낌)
  function boil(ctx, seed, amp = 1) {
    if (M.PROBE || L.noir || L.noBoil) return;      // noBoil = 에피소드 still (2026-11-16 시청자 '글씨가 너무 떨린다') · 어두운 판(noir)은 고정 카메라 문법: 1초 8번 손떨림을 끔 (확대 장면에서 1~3화소씩 뚝뚝 끊겨 보이던 원인, 2026-11-11)
    const f = Math.floor(S.t * 8);
    const r = M.rng((seed * 9973 + f * 131) | 0);
    ctx.translate((r() - 0.5) * 2.6 * amp, (r() - 0.5) * 2.6 * amp);
    ctx.rotate((r() - 0.5) * 0.01 * amp);
  }
  // 툭 붙는 등장: k 0→1 동안 1.35배 → 제자리(튕김), 살짝 돌며 붙음. 다 붙은 뒤에도 boil 로 살아 있음
  function slap(ctx, x, y, k, fn, o = {}) {
    if (k <= 0) return;
    const kk = Math.min(1, k), e = M.ease.outBack(kk), f = o.from == null ? 1.35 : o.from;
    ctx.save(); ctx.translate(x, y + (o.drop || 0) * (1 - M.ease.outCubic(kk)));
    ctx.rotate((o.rot || 0) + (1 - kk) * (o.spin == null ? 0.14 : o.spin));
    const sc = f + (1 - f) * e; ctx.scale(sc, sc); ctx.globalAlpha *= Math.min(1, kk * 3);
    if (o.boil !== false) boil(ctx, o.seed || 1, o.amp || 1);
    fn(); ctx.restore();
  }
  // 숫자 촤라락 (v0 → v1)
  function roll(v0, v1, k) { return v0 + (v1 - v0) * M.ease.outCubic(M.clamp(k)); }
  // 손으로 그린 빨간 동그라미 (k = 그려진 정도)
  function circle(ctx, cx, cy, rx, ry, k, o = {}) {
    if (k <= 0) return;
    const r = M.rng(o.seed || 5), w0 = r() * 6, w1 = r() * 6, N = 90, n = Math.max(2, Math.floor(N * Math.min(1, k)));
    ctx.save(); ctx.strokeStyle = o.color || C.red; ctx.lineWidth = o.width || 8; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.globalAlpha *= o.alpha || 0.92;
    ctx.beginPath();
    for (let i = 0; i <= n; i++) {
      const u = (i / N) * 1.12, a = -Math.PI * 0.62 + u * Math.PI * 2;
      const d = 1 + 0.06 * Math.sin(a * 2 + w0) + 0.04 * Math.sin(a * 3 + w1) + u * 0.06;
      const x = cx + Math.cos(a) * rx * d, y = cy + Math.sin(a) * ry * d;
      i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    }
    ctx.stroke(); ctx.restore();
  }
  // 손글씨 밑줄 (빨간 마커, 살짝 휘고 끝이 올라감)
  function underline(ctx, x, y, w, k, o = {}) {
    if (k <= 0) return;
    ctx.save(); ctx.strokeStyle = o.color || C.red; ctx.lineWidth = o.width || 7; ctx.lineCap = 'round'; ctx.globalAlpha *= o.alpha || 0.9;
    ctx.beginPath(); ctx.moveTo(x, y);
    const n = 20;
    for (let i = 1; i <= n * Math.min(1, k); i++) { const u = i / n; ctx.lineTo(x + w * u, y + Math.sin(u * 3.1) * 5 - u * u * 8); }
    ctx.stroke(); ctx.restore();
  }
  // 쾅 순간 종이 부스러기·먼지 터짐 (age = 쾅 이후 초)
  function dust(ctx, x, y, age, o = {}) {
    if (age < 0 || age > 0.9) return;
    const r = M.rng(o.seed || 7), n = o.n || 18, p = o.power || 1, e = M.ease.outCubic(Math.min(1, age / 0.5));
    ctx.save();
    for (let i = 0; i < 7; i++) {                          // 둥근 먼지 구름
      const a = r() * Math.PI * 2, d = (30 + 150 * e) * p;
      ctx.globalAlpha = (1 - age / 0.9) * 0.28; ctx.fillStyle = o.cloud || '#f1ead9';
      ctx.beginPath(); ctx.arc(x + Math.cos(a) * d, y + Math.sin(a) * d * 0.45, (24 + age * 70) * p, 0, Math.PI * 2); ctx.fill();
    }
    for (let i = 0; i < n; i++) {                          // 종이 부스러기
      const a = r() * Math.PI * 2, sp = (110 + r() * 360) * p;
      const px = x + Math.cos(a) * sp * e, py = y + Math.sin(a) * sp * 0.6 * e + 260 * age * age;
      const s = 3 + r() * 7;
      ctx.globalAlpha = (1 - age / 0.9) * 0.85; ctx.fillStyle = r() < 0.5 ? '#fbf8f1' : 'rgba(120,100,70,0.85)';
      ctx.save(); ctx.translate(px, py); ctx.rotate(r() * 6 + age * 6); ctx.fillRect(-s / 2, -s / 2, s, s * 0.7); ctx.restore();
    }
    ctx.restore();
  }
  // 반짝이 (금빛 별)
  function sparkle(ctx, x, y, s, a) {
    if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = '#ffe7a0';
    ctx.beginPath(); ctx.moveTo(0, -18); ctx.quadraticCurveTo(2, -2, 18, 0); ctx.quadraticCurveTo(2, 2, 0, 18); ctx.quadraticCurveTo(-2, 2, -18, 0); ctx.quadraticCurveTo(-2, -2, 0, -18); ctx.fill();
    ctx.restore();
  }

  // ---------------------------------------------------------------- 글자
  function parse(s, base) {
    const out = [];
    String(s == null ? '' : s).split(/(\*[^*]+\*|\^[^^]+\^)/).forEach((p) => {
      if (!p) return;
      const k = p[0];
      if (MK[k] && p.length > 2 && p[p.length - 1] === k) out.push({ s: p.slice(1, -1), c: MK[k], hl: k === '*' });
      else out.push({ s: p, c: base, hl: false });
    });
    return out;
  }
  // 한 줄 글자. o: font(serif|hand|sans) size weight color align alpha rot maxW box(분홍 상자 강조) stroke(테두리색) plate(글 뒤 띠 색)
  const MR = [];                                           // 이 프레임에 그린 사진·영상·서류 상자 (지폐 판 글자 띠 자동) — scenes/paper.js 가 프레임마다 비움
  function screen(ctx, x0, y0, x1, y1) {                  // 세트의 화면(TV·창문·액자·전화) 상자를 그림판 좌표로 남김 → portal 전환이 그 속으로 들어감 (2026-12-19)
    const m = ctx.getTransform(), P = [[x0, y0], [x1, y0], [x0, y1], [x1, y1]].map(([x, y]) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f]);
    const xs = P.map((q) => q[0]), ys = P.map((q) => q[1]);
    if (ctx.globalAlpha > 0.5) (M.PAPER.SCREENS || (M.PAPER.SCREENS = [])).push([Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)].map(Math.round));
  }
  function lumOf(c) {                                     // 글자색 밝기 0~1 (#rgb·#rrggbb·rgb(a)) — 모르면 밝다고 봄
    const v = String(c || '').trim(); let m = /^#([0-9a-f]{3}|[0-9a-f]{6})$/i.exec(v), r, g, b;
    if (m) { const h = m[1].length === 3 ? m[1].split('').map((q) => q + q).join('') : m[1]; [r, g, b] = [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16)); }
    else if ((m = /^rgba?\((\d+),\s*(\d+),\s*(\d+)/i.exec(v))) [r, g, b] = [+m[1], +m[2], +m[3]];
    else return 1;
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255;
  }
  function text(ctx, s, x, y, o = {}) {
    const fam = o.font === 'hand' && ST.name === 'cine' ? 'sans' : (o.font || 'serif'), size0 = o.size || 60;   // 실사 다큐엔 손글씨 대신 고딕
    const font = (sz) => (o.css ? `${o.weight || 400} ${sz}px ${o.css}` : fam === 'hand' ? handF(sz) : fam === 'sans' ? sansF(o.weight || 800, sz) : serifF(o.weight || 800, sz));
    const segs = parse(s, o.color || C.ink);
    ctx.save();
    let size = size0;
    ctx.font = font(size); ctx.letterSpacing = '0px';
    let w = segs.reduce((a, p) => a + ctx.measureText(p.s).width, 0);
    if (o.maxW && w > o.maxW) { size *= o.maxW / w; ctx.font = font(size); w = o.maxW; }
    ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    ctx.translate(x, y); if (o.rot) ctx.rotate(o.rot);
    let cx = o.align === 'left' ? 0 : o.align === 'right' ? -w : -w / 2;
    ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
    if (M.REC && M.PAPER.CUR && ctx.globalAlpha > 0.3) {           // 화면 검사(qa.py): 화면 끝에 닿는 글자 상자만 모음 (패널 좌표, 카메라 포함)
      const m = ctx.getTransform(), PP = L.P;
      let a0 = 1e9, b0 = 1e9, a1 = -1e9, b1 = -1e9;
      [[cx, -size * 0.86], [cx + w, -size * 0.86], [cx, size * 0.26], [cx + w, size * 0.26]].forEach(([px, py]) => {
        const qx = m.a * px + m.c * py + m.e, qy = m.b * px + m.d * py + m.f;
        a0 = Math.min(a0, qx); a1 = Math.max(a1, qx); b0 = Math.min(b0, qy); b1 = Math.max(b1, qy);
      });
      if (a0 < 40 || a1 > PP.w - 40 || b0 < 10 || b1 > PP.h - 6)
        M.REC.push({ type: M.PAPER.CUR.type, s: String(s).slice(0, 18), x0: Math.round(a0), y0: Math.round(b0), x1: Math.round(a1), y1: Math.round(b1) });
    }
    if ((M.RECA && ctx.globalAlpha > 0.3) || (L.mint && !o.plate && !o.paper && !o.soft && MR.length)) {   // o.paper = 제 종이 위 글자(카드·쪽지·증서): 띠 없음, 검사에서도 '띠 있는 글'로 봄
      const m = ctx.getTransform(), q = [[cx, -size * 0.8], [cx + w, -size * 0.8], [cx, size * 0.18], [cx + w, size * 0.18]].map(([px, py]) => [m.a * px + m.c * py + m.e, m.b * px + m.d * py + m.f]);
      const bx = [Math.min(...q.map((v) => v[0])), Math.min(...q.map((v) => v[1])), Math.max(...q.map((v) => v[0])), Math.max(...q.map((v) => v[1]))];
      if (L.mint && !o.plate && !o.paper && !o.soft) {       // 지폐 판: 판화 사진·영상·서류 위에 얹힌 글자는 저절로 종이색 띠 (선 판화 위 글자가 묻히지 않게)
        const ar = Math.max(1, (bx[2] - bx[0]) * (bx[3] - bx[1]));
        if (MR.some((r) => Math.max(0, Math.min(bx[2], r[2]) - Math.max(bx[0], r[0])) * Math.max(0, Math.min(bx[3], r[3]) - Math.max(bx[1], r[1])) > 0.12 * ar)) o = { ...o, plate: o.rawText && lumOf(o.color) < 0.5 ? 'rgba(244,237,220,0.9)' : 'rgba(6,7,10,0.78)' };   // 제 색 글자(raw): 어두운 글엔 종이색 띠, 밝은 글엔 어두운 띠 (2026-12-08 볼커 편: 금색 글이 종이색 띠 위에서 안 보였음)
      }
      if (M.RECA && ctx.globalAlpha > 0.3) {                 // 겹침 검사(qa.overlaps): 모든 글자 상자 (패널 좌표, 카메라 포함) — 띠가 있으면 띠 크기로
        let bb = bx;
        if (o.plate) { const px = size * 0.75, q2 = [[cx - px, -size * 0.98], [cx + w + px, size * 0.38]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]); bb = [q2[0][0], q2[0][1], q2[1][0], q2[1][1]]; }
        M.RECA.push({ k: 't', s: String(s).slice(0, 24), plate: !!(o.plate || o.paper || o.soft), b: bx.map(Math.round), pb: bb.map(Math.round) });
      }
    }
    if (o.plate) {                                         // 글 뒤 옅은 띠 (실사 다큐 출처 글: 밝은 영상·신문 위에서도 읽히게)
      const px = size * 0.75, hh = size * 1.36;
      ctx.save(); ctx.shadowColor = o.plate; ctx.shadowBlur = size * 0.9; ctx.shadowOffsetX = 0; ctx.shadowOffsetY = 0;
      ctx.fillStyle = o.plate; ctx.beginPath(); ctx.roundRect(cx - px, -size * 0.98, w + px * 2, hh, hh / 2); ctx.fill(); ctx.restore();
    }
    if (o.soft) {                                          // 부드러운 그늘 (2026-12-24 4편): 진짜 영상 위 글에 알약 띠 대신 글자 모양 그림자만 넓게 번짐
      ctx.save(); ctx.shadowColor = o.soft === true ? 'rgba(3,5,10,0.95)' : o.soft; ctx.shadowOffsetX = 0; ctx.shadowOffsetY = 0; ctx.fillStyle = 'rgba(3,5,10,0.9)';
      [Math.min(90, size * 0.75 + 14), Math.min(40, size * 0.3 + 6)].forEach((bl) => { ctx.shadowBlur = bl; let qx = cx; segs.forEach((p) => { ctx.fillText(p.s, qx, 0); qx += ctx.measureText(p.s).width; }); });
      ctx.restore();
    }
    segs.forEach((p) => {
      const pw = ctx.measureText(p.s).width;
      if (o.box && p.hl) {                                 // 분홍 상자 강조 (레퍼런스 썸네일처럼)
        ctx.fillStyle = o.boxColor || C.pink; ctx.fillRect(cx - size * 0.12, -size * 0.86, pw + size * 0.24, size * 1.12);
        ctx.fillStyle = '#ffffff';
      } else ctx.fillStyle = p.c;
      if (o.stroke) { ctx.lineWidth = size * (o.sw || 0.14); ctx.strokeStyle = o.stroke; ctx.lineJoin = 'round'; ctx.strokeText(p.s, cx, 0); }
      ctx.fillText(p.s, cx, 0);
      cx += pw;
    });
    ctx.restore();
    return w;
  }
  const serif = (ctx, s, x, y, o = {}) => text(ctx, s, x, y, { ...o, font: 'serif' });
  const hand = (ctx, s, x, y, o = {}) => text(ctx, s, x, y, { color: C.pink, ...o, font: 'hand', size: o.size || 54 });

  // 노란 형광펜 (k = 0~1 그려진 정도). y = 띠의 가운데 → 글자 아래쪽 절반에 걸치게 (글자 기준선 - 글자 크기×0.2)
  function marker(ctx, x, y, w, k = 1, o = {}) {
    if (k <= 0) return;
    ctx.save();
    ctx.globalAlpha *= o.alpha == null ? 0.6 : o.alpha;
    ctx.strokeStyle = o.color || C.hl; ctx.lineWidth = o.width || 20; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + w * 0.5, y + 4, x + w * k, y - 2); ctx.stroke();
    ctx.restore();
  }

  // ---------------------------------------------------------------- 종이 조각들
  function shadowed(ctx, fn, o = {}) {
    ctx.save(); ctx.shadowColor = o.shadow || C.shadow; ctx.shadowBlur = o.blur || 18; ctx.shadowOffsetX = 4; ctx.shadowOffsetY = o.lift || 8;
    fn(); ctx.restore();
  }
  function tape(ctx, x, y, w, rot) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
    ctx.fillStyle = 'rgba(232,222,196,0.82)'; ctx.fillRect(-w / 2, -16, w, 32);
    ctx.strokeStyle = 'rgba(160,145,110,0.35)'; ctx.lineWidth = 1; ctx.strokeRect(-w / 2, -16, w, 32);
    ctx.restore();
  }
  // 그림을 w×h 틀에 채워 그림. o.zoom(1=꽉 채움) · o.fx/fy(초점 0~1) → 켄 번즈 (천천히 다가가며 훑기)
  // 그림에서 잘라 쓸 원본 구역 [sx, sy, sw, sh] (w×h 틀을 꽉 채우게, zoom·fx·fy 켄 번즈)
  function imgRect(img, w, h, o = {}) {
    const ir = img.width / img.height, r = w / h;
    let sw = img.width, sh = img.height, sx = 0, sy = 0;
    if (ir > r) sw = img.height * r; else sh = img.width / r;
    const z = o.zoom || 1;
    if (o.fx == null && o.fy == null && z === 1) { sx = (img.width - sw) / 2; sy = ir > r ? 0 : (img.height - sh) * 0.3; }
    else {
      sw /= z; sh /= z;
      const fx = o.fx == null ? 0.5 : o.fx, fy = o.fy == null ? 0.5 : o.fy;
      sx = M.clamp(fx * img.width - sw / 2, 0, img.width - sw); sy = M.clamp(fy * img.height - sh / 2, 0, img.height - sh);
    }
    return [sx, sy, sw, sh];
  }
  function drawImg(ctx, img, w, h, o = {}) {
    const [sx, sy, sw, sh] = imgRect(img, w, h, o);
    ctx.drawImage(img, sx, sy, sw, sh, -w / 2, -h / 2, w, h);
  }
  // 폴라로이드: 가운데 (cx, cy), 사진 크기 w×h. o.caption 손글씨, o.k 등장(0~1), o.print(얇은 테두리 인화지), o.zoom/fx/fy
  function polaroid(ctx, img, cx, cy, w, h, rot = 0, o = {}) {
    const k = o.k == null ? 1 : o.k;
    if (k <= 0) return;
    const pad = o.print ? 12 : 18, bot = o.caption ? 74 : (o.print ? 12 : 22);
    slap(ctx, cx, cy, k, () => {
      shadowed(ctx, () => { ctx.fillStyle = L.noir ? '#a9a293' : '#fbf8f1'; ctx.fillRect(-w / 2 - pad, -h / 2 - pad, w + 2 * pad, h + pad + bot); }, { blur: 20 + (1 - Math.min(1, k)) * 30, lift: 8 + (1 - Math.min(1, k)) * 26 });
      if (L.noir) ctx.filter = 'saturate(0.55) brightness(0.8) contrast(1.1)';     // 어두운 판: 사진은 눌러진 영화 색
      if (img) drawImg(ctx, img, w, h, o); else { ctx.fillStyle = '#d8cfbd'; ctx.fillRect(-w / 2, -h / 2, w, h); }
      if (L.noir) ctx.filter = 'none';
      if (o.caption) hand(ctx, o.caption, 0, h / 2 + bot - 22, { size: 40, color: C.ink, maxW: w });
      if (o.tape !== false) tape(ctx, 0, -h / 2 - pad + 2, Math.min(150, w * 0.5), (o.tapeRot || 0.06));
      if (o.inner) o.inner();
    }, { rot, from: o.from || 1.25, spin: o.spin == null ? 0.1 : o.spin, seed: o.seed || 3, amp: o.amp == null ? 0.6 : o.amp, drop: o.drop });
  }
  // 메모 카드 (찢긴 아랫단)
  function card(ctx, cx, cy, w, h, rot = 0, o = {}) {
    const k = o.k == null ? 1 : o.k;
    if (k <= 0) return null;
    slap(ctx, cx, cy, k, () => {
      const r = M.rng(o.seed || 3);
      shadowed(ctx, () => {
        ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.lineTo(w / 2, -h / 2); ctx.lineTo(w / 2, h / 2);
        for (let x = w / 2; x > -w / 2; x -= 18) ctx.lineTo(x - 9, h / 2 + (r() - 0.5) * 10);
        ctx.lineTo(-w / 2, h / 2); ctx.closePath();
        ctx.fillStyle = o.fill || C.paper2; ctx.fill();
      }, { blur: 18 + (1 - Math.min(1, k)) * 26, lift: 8 + (1 - Math.min(1, k)) * 22 });
      if (o.lines) {                                       // 줄 노트
        ctx.strokeStyle = 'rgba(35,54,94,0.12)'; ctx.lineWidth = 2;
        for (let y = -h / 2 + 70; y < h / 2 - 10; y += 46) { ctx.beginPath(); ctx.moveTo(-w / 2 + 24, y); ctx.lineTo(w / 2 - 24, y); ctx.stroke(); }
      }
      if (o.tape !== false) tape(ctx, 0, -h / 2, Math.min(140, w * 0.45), -0.05);
      if (o.inner) o.inner();
    }, { rot, from: o.from || 1.2, spin: o.spin == null ? 0.08 : o.spin, seed: o.seed || 3, amp: o.amp == null ? 0.5 : o.amp, boil: o.boil });
    return { cx, cy, w, h, rot };
  }
  // 빨간 도장 (k: 쾅 찍히는 정도). 따로 그린 판에 잉크 덜 묻은 자국을 낸 뒤 붙임 (아래 그림에 구멍이 나지 않게), 긴 글자는 원 안에 맞춤
  let stampBuf = null;
  function stamp(ctx, s, cx, cy, r, rot, k, color = C.pink) {
    if (k <= 0) return;
    const sc = 1 + 1.4 * (1 - M.ease.outCubic(Math.min(1, k))), R = Math.ceil(r + 10), size = R * 2;
    if (!stampBuf || stampBuf.width < size) stampBuf = M.canvas(Math.max(size, 320), Math.max(size, 320));
    const c = stampBuf.getContext('2d');
    c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; c.clearRect(0, 0, size, size);
    c.translate(R, R);
    c.strokeStyle = color; c.lineWidth = 8; c.beginPath(); c.arc(0, 0, r, 0, Math.PI * 2); c.stroke();
    c.lineWidth = 3; c.beginPath(); c.arc(0, 0, r - 14, 0, Math.PI * 2); c.stroke();
    let fs = r * (String(s).length > 2 ? 0.48 : 0.62);
    c.font = serifF(800, fs);
    const tw = c.measureText(s).width;
    if (tw > r * 1.5) { fs *= r * 1.5 / tw; c.font = serifF(800, fs); }
    c.fillStyle = color; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, 0, 4);
    const rr = M.rng(11);                                  // 잉크가 덜 묻은 자국 (도장 판에서만 지움)
    c.globalCompositeOperation = 'destination-out'; c.globalAlpha = 0.5;
    for (let i = 0; i < 70; i++) c.fillRect((rr() - 0.5) * r * 2, (rr() - 0.5) * r * 2, 3 + rr() * 6, 2 + rr() * 3);
    c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1;
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(sc, sc); ctx.globalAlpha *= Math.min(1, k * 2.5) * 0.92;
    ctx.drawImage(stampBuf, 0, 0, size, size, -R, -R, size, size);
    ctx.restore();
  }
  // 손으로 그린 화살표 (곡선, k = 그려진 정도)
  function arrow(ctx, x1, y1, x2, y2, o = {}) {
    const k = o.k == null ? 1 : o.k;
    if (k <= 0) return;
    const bend = o.bend == null ? 0.25 : o.bend;
    const mx = (x1 + x2) / 2 - (y2 - y1) * bend, my = (y1 + y2) / 2 + (x2 - x1) * bend;
    ctx.save(); ctx.strokeStyle = o.color || C.pink; ctx.lineWidth = o.width || 6; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.beginPath();
    const N = 30, n = Math.max(1, Math.round(N * k));
    ctx.moveTo(x1, y1);
    for (let i = 1; i <= n; i++) {
      const t = i / N;
      ctx.lineTo((1 - t) * (1 - t) * x1 + 2 * (1 - t) * t * mx + t * t * x2, (1 - t) * (1 - t) * y1 + 2 * (1 - t) * t * my + t * t * y2);
    }
    ctx.stroke();
    if (k >= 1) {
      const a = Math.atan2(y2 - my, x2 - mx);
      ctx.beginPath(); ctx.moveTo(x2 - 28 * Math.cos(a - 0.45), y2 - 28 * Math.sin(a - 0.45)); ctx.lineTo(x2, y2);
      ctx.lineTo(x2 - 28 * Math.cos(a + 0.45), y2 - 28 * Math.sin(a + 0.45)); ctx.stroke();
    }
    ctx.restore();
  }
  // 수채 얼룩
  function blob(ctx, cx, cy, r, color = 'rgba(120,128,140,0.22)', seed = 1) {
    const rr = M.rng(seed);
    ctx.save(); ctx.fillStyle = color; ctx.beginPath();
    for (let i = 0; i <= 24; i++) {
      const a = (i / 24) * Math.PI * 2, d = r * (0.78 + rr() * 0.3);
      const x = cx + Math.cos(a) * d, y = cy + Math.sin(a) * d * 0.8;
      i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    }
    ctx.closePath(); ctx.fill(); ctx.restore();
  }
  // 선 그림 '그려지는' 효과: 왼쪽부터 지우개를 걷어 내듯 (clip)
  function wipe(ctx, x, y, w, h, k, fn) {
    if (k <= 0) return;
    ctx.save(); ctx.beginPath(); ctx.rect(x, y, w * Math.min(1, k), h); ctx.clip(); fn(); ctx.restore();
  }
  function ink(ctx, o = {}) {
    ctx.strokeStyle = o.color || C.ink; ctx.fillStyle = o.fill || o.color || C.ink;
    ctx.lineWidth = o.width || 5; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  }
  // 꼬리표 (끈 달린 가격표) — 끈 끝 (x, y) 에 매달려 흔들림
  function tag(ctx, x, y, label, o = {}) {
    const k = o.k == null ? 1 : o.k;
    if (k <= 0) return;
    const sw = Math.sin(S.t * 2.4 + (o.seed || 0)) * 0.08 + (1 - Math.min(1, k)) * 0.6;
    ctx.save(); ctx.translate(x, y); ctx.rotate((o.rot || 0) + sw); ctx.globalAlpha *= Math.min(1, k * 3);
    ink(ctx, { width: 3, color: C.gray }); ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(10, 30, 0, 60); ctx.stroke();
    const w = o.w || 220, h = o.h || 96;
    ctx.translate(0, 60);
    shadowed(ctx, () => {
      ctx.beginPath(); ctx.moveTo(-w / 2 + 26, 0); ctx.lineTo(w / 2 - 26, 0); ctx.lineTo(w / 2, 26); ctx.lineTo(w / 2, h); ctx.lineTo(-w / 2, h); ctx.lineTo(-w / 2, 26); ctx.closePath();
      ctx.fillStyle = o.fill || '#f3e6c4'; ctx.fill();
    }, { blur: 10 });
    ctx.fillStyle = 'rgba(80,60,30,0.5)'; ctx.beginPath(); ctx.arc(0, 16, 6, 0, Math.PI * 2); ctx.fill();
    text(ctx, label, 0, h * 0.78, { font: 'serif', size: o.size || 40, color: o.color || C.pink, maxW: w - 24 });
    ctx.restore();
  }
  // 말풍선 (개미 한마디) — 꼬리가 왼쪽 아래(개미 쪽)
  function bubble(ctx, x, y, s, k) {
    if (k <= 0) return;
    const e = M.ease.outBack(Math.min(1, k));
    ctx.save(); ctx.translate(x, y); ctx.scale(e, e); ctx.globalAlpha *= Math.min(1, k * 3);
    ctx.font = handF(40);
    const w = ctx.measureText(s).width + 44, h = 66;
    shadowed(ctx, () => {
      ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 30); ctx.fillStyle = '#fffdf6'; ctx.fill();
      ctx.beginPath(); ctx.moveTo(-w / 2 + 26, h / 2 - 6); ctx.lineTo(-w / 2 + 4, h / 2 + 26); ctx.lineTo(-w / 2 + 52, h / 2 - 4); ctx.fill();
    }, { blur: 10, lift: 4 });
    ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(35,54,94,0.5)'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 30); ctx.stroke();
    text(ctx, s, 0, 14, { font: 'hand', size: 40, color: C.ink });
    ctx.restore();
  }

  // ---------------------------------------------------------------- 새 효과: 깊이감 · 손 · 탐정 보드 · 타자기 · 그림 말풍선 · 스티커 · 옛 필름
  // 깊이감(parallax): 카메라가 움직일 때 f<1 은 덜(뒤), f>1 은 더(앞) 움직임. 카메라 변환이 걸린 상태에서 부름 (S.cam = 장면이 넣음)
  function layer(ctx, f, fn) {
    const cam = S.cam;
    if (!cam || f === 1) { fn(); return; }
    const zf = 1 + (cam.z - 1) * f;
    ctx.save();
    ctx.translate(cam.x, cam.y); ctx.scale(zf / cam.z, zf / cam.z);
    ctx.translate(-(L.cx + f * (cam.x - L.cx)), -(L.cy + f * (cam.y - L.cy)));
    fn(); ctx.restore();
  }
  // 손 그림 (손끝이 0,0 · 팔은 +y 로 뻗음). 위를 가리킴
  function handShape(ctx, o = {}) {
    const skin = o.skin || '#f0c6a0', sleeve = o.sleeve || '#34466f';
    ink(ctx, { width: 4 });
    ctx.fillStyle = sleeve; ctx.fillRect(-60, 172, 120, 1500); ctx.strokeRect(-60, 172, 120, 1500);
    ctx.fillStyle = 'rgba(255,255,255,0.12)'; ctx.fillRect(-60, 172, 28, 1500);
    ctx.fillStyle = '#f6f1e6'; ctx.fillRect(-66, 150, 132, 34); ctx.strokeRect(-66, 150, 132, 34);         // 소맷부리
    ctx.fillStyle = skin;
    ctx.beginPath(); ctx.roundRect(-58, 38, 116, 122, 34); ctx.fill(); ctx.stroke();                      // 손바닥
    ctx.save(); ctx.translate(-50, 104); ctx.rotate(-0.75);                                             // 엄지
    ctx.beginPath(); ctx.roundRect(-14, -70, 28, 80, 14); ctx.fill(); ctx.stroke(); ctx.restore();
    [[-39, 18], [-13, 0], [13, 4], [39, 20]].forEach(([fx, top]) => {                                  // 손가락 넷 (손끝이 물건을 누름)
      ctx.beginPath(); ctx.roundRect(fx - 12, top, 24, 82 - top * 0.4, 12); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(fx - 6, top + 26); ctx.lineTo(fx + 6, top + 26); ctx.stroke();       // 마디
    });
    ctx.fillStyle = skin; ctx.fillRect(-52, 60, 104, 30);                                                // 손가락 뿌리 이음매 가림
    ctx.beginPath(); ctx.moveTo(-52, 92); ctx.quadraticCurveTo(0, 104, 52, 92); ctx.stroke();
  }
  // 손이 들고 와서 내려놓기: k 0→0.45 들고 들어옴 · 0.45~0.58 '탁' 누름 · 0.58→1 손만 빠짐 (물건은 남음)
  // o.from: bottom|right|left|top · o.w/o.h 물건 크기(그림자·잡는 곳) · o.rot
  function reach(ctx, x, y, k, fn, o = {}) {
    if (k <= 0) return;
    const ang = { bottom: 0, right: -Math.PI / 2, top: Math.PI, left: Math.PI / 2 }[o.from || 'bottom'];
    const ux = -Math.sin(ang), uy = Math.cos(ang), far = o.far || 1100, w = o.w || 300, h = o.h || 300;
    const kin = M.ease.outCubic(M.seg(k, 0, 0.45)), kout = M.ease.inCubic(M.seg(k, 0.58, 1));
    const lift = 1 - M.ease.outCubic(M.seg(k, 0.4, 0.55));          // 들려 있는 정도 (그림자가 멀고 큼)
    const ix = x + ux * far * (1 - kin), iy = y + uy * far * (1 - kin);
    ctx.save(); ctx.globalAlpha *= 0.22 * lift; ctx.fillStyle = '#2a1d0e';                              // 들려 있을 때 그림자 (놓으면 사라짐)
    ctx.beginPath(); ctx.ellipse(ix + 18 + 30 * lift, iy + 24 + 40 * lift, w * 0.5, h * 0.5, o.rot || 0, 0, Math.PI * 2); ctx.fill(); ctx.restore();
    ctx.save(); ctx.translate(ix, iy); ctx.rotate((o.rot || 0) + (1 - kin) * 0.12 * (o.spin == null ? 1 : o.spin));
    const sc = 1 + 0.05 * lift; ctx.scale(sc, sc);
    if (k >= 0.58 && o.boil !== false) boil(ctx, o.seed || 2, o.amp == null ? 0.5 : o.amp);
    fn(); ctx.restore();
    if (kout >= 1) return;
    const half = (ang === 0 || ang === Math.PI) ? h / 2 : w / 2;
    const gx = ix + ux * (half - 26) + ux * far * kout, gy = iy + uy * (half - 26) + uy * far * kout;
    ctx.save(); ctx.translate(gx, gy); ctx.rotate(ang + (o.tilt || 0.12)); ctx.scale(o.hs || 1, o.hs || 1); handShape(ctx, o); ctx.restore();
  }
  // 탐정 보드: 압정 · 빨간 실 (처져 있고, 다 이어지면 살짝 출렁)
  function pushpin(ctx, x, y, k = 1, color = '#d8312c') {
    if (k <= 0) return;
    const kk = Math.min(1, k), e = M.ease.outBack(kk);
    ctx.save(); ctx.translate(x, y - (1 - M.ease.outCubic(kk)) * 40); ctx.scale(e, e);
    ctx.fillStyle = 'rgba(0,0,0,0.28)'; ctx.beginPath(); ctx.ellipse(7, 9, 14, 7, 0.3, 0, Math.PI * 2); ctx.fill();
    const g = ctx.createRadialGradient(-5, -9, 2, 0, -4, 17);
    g.addColorStop(0, '#ff9c92'); g.addColorStop(1, color);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, -4, 15, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = 'rgba(70,10,10,0.55)'; ctx.lineWidth = 2; ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,0.75)'; ctx.beginPath(); ctx.arc(-5, -10, 4, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  function yarn(ctx, x1, y1, x2, y2, k, o = {}) {
    if (k <= 0) return;
    const len = Math.hypot(x2 - x1, y2 - y1), age = o.age == null ? 9 : o.age;
    const wob = Math.exp(-Math.max(0, age) / 0.25) * Math.sin(Math.max(0, age) * 30);    // 팽팽해질 때 출렁
    const sag = (o.sag == null ? 0.1 : o.sag) * len * (1 + 0.4 * wob);
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2 + sag;
    const n = Math.max(2, Math.round(40 * Math.min(1, k)));
    const pt = (u) => [(1 - u) * (1 - u) * x1 + 2 * (1 - u) * u * mx + u * u * x2, (1 - u) * (1 - u) * y1 + 2 * (1 - u) * u * my + u * u * y2];
    ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    [[o.color || '#cf2a2a', o.width || 5, []], ['rgba(90,0,0,0.45)', 1.6, [5, 7]]].forEach(([col, lw, dash]) => {   // 실 + 꼬임
      ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.setLineDash(dash); ctx.beginPath();
      for (let i = 0; i <= n; i++) { const [px, py] = pt((i / n) * Math.min(1, k)); i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
      ctx.stroke();
    });
    ctx.restore();
    return pt(Math.min(1, k));
  }
  // 타자기 글자: k 만큼 한 글자씩 (글자마다 살짝 들쭉날쭉·잉크 농도 다름) + 깜빡이는 커서
  function typed(ctx, s, x, y, k, o = {}) {
    const chars = Array.from(String(s)), n = Math.floor(chars.length * M.clamp(k) + 1e-6);
    if (k <= 0) return;
    const size = o.size || 52, font = o.font === 'sans' ? sansF(o.weight || 700, size) : o.font === 'hand' ? handF(size) : serifF(o.weight || 700, size);
    ctx.save(); ctx.font = font; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
    let w = ctx.measureText(s).width, sc = 1;
    if (o.maxW && w > o.maxW) { sc = o.maxW / w; w = o.maxW; }
    ctx.translate(x, y); if (o.rot) ctx.rotate(o.rot); ctx.scale(sc, sc);
    const x0 = (o.align === 'left' ? 0 : o.align === 'right' ? -w : -w / 2) / sc, r = M.rng(o.seed || 17);
    let cx = x0;
    chars.forEach((ch, i) => {
      const jy = (r() - 0.5) * 3.5, ja = 0.78 + r() * 0.22, cw = ctx.measureText(ch).width;
      if (i < n) { ctx.globalAlpha = ja; ctx.fillStyle = o.color || C.ink; ctx.fillText(ch, cx, jy); }
      cx += cw;
    });
    ctx.globalAlpha = 1;
    if (k < 1 || Math.floor(S.t * 2.5) % 2 === 0) {                 // 커서
      const before = chars.slice(0, n).join('');
      ctx.fillStyle = o.cursor || C.pink; ctx.fillRect(x0 + ctx.measureText(before).width + 4, -size * 0.8, size * 0.09, size * 0.95);
    }
    ctx.restore();
  }
  // 그림 속 인물 말풍선: (x, y) 가운데, 꼬리 끝 = o.tail [tx, ty] (패널 좌표). o.shout = 뾰족한 외침 풍선
  function speech(ctx, x, y, s, k, o = {}) {
    if (k <= 0) return;
    const lines = String(s).split('\n'), size = o.size || 46, e = M.ease.outBack(Math.min(1, k));
    ctx.save(); ctx.font = handF(size);
    const w = Math.max(...lines.map((l) => ctx.measureText(l).width)) + size * 1.1, h = lines.length * size * 1.12 + size * 0.75;
    ctx.translate(x, y); ctx.scale(e, e); ctx.globalAlpha *= Math.min(1, k * 3);
    const tx = (o.tail ? o.tail[0] : x - w * 0.3) - x, ty = (o.tail ? o.tail[1] : y + h) - y;
    const ta = Math.atan2(ty, tx), bx = Math.cos(ta) * w * 0.3, by = Math.sin(ta) * h * 0.3;
    const body = () => {
      ctx.beginPath();
      if (o.shout) {
        const N = 22;
        for (let i = 0; i <= N; i++) { const a = (i / N) * Math.PI * 2, rr = i % 2 ? 0.86 : 1.12; const px = Math.cos(a) * w * 0.58 * rr, py = Math.sin(a) * h * 0.66 * rr; i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
        ctx.closePath();
      } else ctx.roundRect(-w / 2, -h / 2, w, h, Math.min(h / 2, 40));
    };
    const tail = () => { ctx.beginPath(); ctx.moveTo(bx - Math.sin(ta) * 22, by + Math.cos(ta) * 22); ctx.lineTo(tx, ty); ctx.lineTo(bx + Math.sin(ta) * 22, by - Math.cos(ta) * 22); ctx.closePath(); };
    shadowed(ctx, () => { ctx.fillStyle = o.fill || '#fffdf6'; body(); ctx.fill(); tail(); ctx.fill(); }, { blur: 12, lift: 5 });
    // 겉선만 남김: 8px 로 풍선·꼬리를 그은 뒤 둘을 다시 칠해 안쪽 절반을 덮음 → 보이는 선 4px,
    // 풍선 안으로 들어온 꼬리 선(글자 위를 가로지르던 것)과 꼬리 밑동의 풍선 테두리가 사라짐
    ctx.lineWidth = 8; ctx.strokeStyle = o.line || C.ink; ctx.lineJoin = 'round';
    body(); ctx.stroke(); tail(); ctx.stroke();
    ctx.fillStyle = o.fill || '#fffdf6'; body(); ctx.fill(); tail(); ctx.fill();
    lines.forEach((ln, i) => text(ctx, ln, 0, -h / 2 + size * 0.38 + (i + 1) * size * 1.12 - size * 0.22, { font: 'hand', size, color: o.color || C.ink }));
    ctx.restore();
  }
  // 반응 스티커: 흰 테두리 굵은 손글씨가 툭 (예: '헐!', '겨우?')
  function sticker(ctx, s, x, y, k, o = {}) {
    slap(ctx, x, y, k, () => {
      shadowed(ctx, () => text(ctx, s, 0, 0, { font: 'hand', size: o.size || 84, color: o.color || C.red, stroke: '#fffdf6' }), { blur: 10, lift: 6 });
      text(ctx, s, 0, 0, { font: 'hand', size: o.size || 84, color: o.color || C.red });
    }, { rot: o.rot || -0.08, from: o.from || 2.0, seed: o.seed || 9 });
  }
  // 옛 필름 (회상 장면): 세피아 + 깜빡임 + 세로 긁힘 + 얼룩 + 비네트 (1초 12번 바뀜). 패널 위에 덮음
  function film(ctx, a = 1) {
    if (a <= 0) return;
    const f = Math.floor(S.t * 12), r = M.rng(500 + f);
    ctx.save(); ctx.beginPath(); ctx.rect(P.x, P.y, P.w, P.h); ctx.clip();
    ctx.globalCompositeOperation = 'color'; ctx.fillStyle = `rgba(150,105,55,${0.75 * a})`; ctx.fillRect(P.x, P.y, P.w, P.h);
    ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(255,236,200,${0.6 * a})`; ctx.fillRect(P.x, P.y, P.w, P.h);
    ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = `rgba(20,12,4,${(0.04 + r() * 0.1) * a})`; ctx.fillRect(P.x, P.y, P.w, P.h);           // 밝기 깜빡임
    const ns = Math.floor(r() * 3);
    for (let i = 0; i < ns; i++) {                                                                          // 세로 긁힘
      const sx = P.x + r() * P.w; ctx.strokeStyle = `rgba(255,248,230,${(0.25 + r() * 0.35) * a})`; ctx.lineWidth = 1 + r() * 1.5;
      ctx.beginPath(); ctx.moveTo(sx, P.y); ctx.lineTo(sx + (r() - 0.5) * 12, P.y + P.h); ctx.stroke();
    }
    for (let i = 0; i < 7; i++) {                                                                           // 먼지·머리카락
      ctx.fillStyle = `rgba(25,15,5,${(0.3 + r() * 0.4) * a})`;
      const px = P.x + r() * P.w, py = P.y + r() * P.h;
      if (r() < 0.8) { ctx.beginPath(); ctx.arc(px, py, 1 + r() * 3, 0, Math.PI * 2); ctx.fill(); }
      else { ctx.strokeStyle = ctx.fillStyle; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(px, py); ctx.quadraticCurveTo(px + 20, py + 10, px + 10 + r() * 30, py + 30); ctx.stroke(); }
    }
    const v = ctx.createRadialGradient(P.x + P.w / 2, P.y + P.h / 2, P.h * 0.25, P.x + P.w / 2, P.y + P.h / 2, P.h * 0.75);
    v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(25,14,4,${0.55 * a})`); ctx.fillStyle = v; ctx.fillRect(P.x, P.y, P.w, P.h);
    ctx.restore();
  }

  // ---------------------------------------------------------------- 위·아래 (레터박스)
  function title(ctx, lines) {
    if (L.vmint) { lines.forEach((ln, i) => text(ctx, ln, W / 2, L.titleY[i], { font: 'serif', size: 76, weight: 800, color: MINT.ink, maxW: 980, rawText: true })); return; }   // rawText: 사진 위에선 잉크 글씨 뒤에 종이색 띠 (어두운 띠 위 잉크 = 안 읽힘, 2026-12-14)   // 세로 지폐 판: 종이 위 잉크, *…* 는 황토
    lines.forEach((ln, i) => text(ctx, ln, W / 2, L.titleY[i], { font: 'serif', size: 72, weight: 800, color: L.noir ? '#f3efe6' : '#ffffff', maxW: 1000, box: !L.noir, boxColor: STYLES[ST.name].box }));   // 어두운 판: 상자 없이 *…* 는 금색
  }
  // 가로 롱폼: 왼쪽 위 장(章) 이름표 — 검은 라벨 띠에 흰 명조, *…* 는 분홍 상자. k = 0→1 왼쪽에서 미끄러져 들어옴
  function tab(ctx, s, k = 1) {
    if (!s || k <= 0 || !L.tab) return;
    const T = L.tab, size = T.size, pad = 26;
    ctx.save(); ctx.font = serifF(800, size);
    const w = parse(s, '#fff').reduce((a, p) => a + ctx.measureText(p.s).width, 0) + pad * 2;
    const e = M.ease.outCubic(Math.min(1, k)), x = T.x - (1 - e) * (w + T.x + 40);
    shadowed(ctx, () => { ctx.fillStyle = 'rgba(18,18,20,0.9)'; ctx.beginPath(); ctx.roundRect(x, T.y, w, T.h, 8); ctx.fill(); }, { blur: 14, lift: 5, shadow: 'rgba(0,0,0,0.35)' });
    ctx.fillStyle = STYLES[ST.name].box; ctx.fillRect(x, T.y, 8, T.h);
    text(ctx, s, x + pad, T.y + T.h / 2 + size * 0.36, { font: 'serif', size, weight: 800, color: '#ffffff', align: 'left', box: true, boxColor: STYLES[ST.name].box });
    ctx.restore();
  }

  // 미주일기 문법 (2026-11-10 사용자 지적: 화면이 기존 '특이점' 콜라주와 같음 → 레퍼런스 분석 4장 수치로)
  // 종이 한 장(#e1ddd3)이 화면 전체 · 잉크 3색(남색·버건디·노랑 형광펜) · 작은 반투명 자막 한 줄(검은 띠 없음) · 장 이름표 없음
  function mijoo() {
    Object.assign(C, { paper: '#e1ddd3', paper2: '#ecebe6', ink: '#284161', pink: '#8a373a', red: '#8a373a', yel: '#e1c870', hl: '#e1c870',
      gray: '#6b6862', soft: '#9b9a96', board: '#141413', gold: '#e1c870', green: '#284161' });
    L.mijoo = true;
    if (WIDE) {
      P.h = M.H; L.sy = 540;                                       // 패널 = 화면 전체, 카메라 기준점 y 440 → 화면 540 (그림은 100px 아래로)
      L.cap = { y: 1003, mid: 1003, lh: 52, size: 40, w: 1500, box: 0.62 };
      L.tab = null;
    }
  }

  // 어둡고 신비로운 판 (2026-11-10 사용자: '이 채널은 어둡고 신비로운 느낌, 특이점(밝은 종이)과 달라야 함')
  // 미주일기 문법(여백·낱말 하나·작은 자막·고정 카메라)은 그대로, 바탕은 늘 깊은 검정 판, 글·선은 미색, 강조는 금색·낮은 빨강
  const NOIR_MAP = { '#284161': '#a9bccb', '#1b1b1f': '#e8e4da', '#8a373a': '#d0655b', '#7b7466': '#9a958a', '#44413d': '#cfc9bb',
    '#6b6862': '#a7a296', '#23365e': '#a9bccb', '#e0383c': '#d0655b', '#c64b5f': '#d0655b', '#9b9a96': '#6f6c66' };
  const noirSeen = new WeakMap();
  function noirItem(it) {
    if (noirSeen.has(it)) return noirSeen.get(it);
    const walk = (v) => (typeof v === 'string' ? (NOIR_MAP[v.toLowerCase()] || v) : Array.isArray(v) ? v.map(walk)
      : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, walk(x)])) : v);
    const out = walk(it);
    const SF = M.PAPER && M.PAPER.SELF, selfAnim = !out.in && SF && SF[out.type] != null;      // 스스로 움직이는 그림(계단·손잡이 등)은 그대로
    if (!selfAnim && (!out.in || ['slap', 'pop', 'slam', 'drop', 'big'].includes(out.in))) { out.in = 'fade'; if (out.dur == null) out.dur = 0.9; }   // 어둠에서 천천히 떠오름
    if (out.enter && ['slam', 'slap', 'pop', 'drop'].includes(out.enter)) out.enter = 'fade';
    noirSeen.set(it, out); return out;
  }
  let DAY = null, NIGHT = null;
  function noir() {
    mijoo();
    DAY = { ...C };                                          // 밝은 바탕을 가진 물건(사진 인화·카드·휴대폰)은 낮 잉크로 그림
    Object.assign(C, { ink: '#e8e4da', gray: '#a7a296', soft: '#6f6c66', board: '#0e0f12', red: '#d0655b', pink: '#d0655b', green: '#a9bccb' });
    NIGHT = { ...C };
    MK['*'] = '#e8c75a';                                     // *…* 강조는 금색
    L.noir = true;
  }
  function dayInk(on) { if (DAY) Object.assign(C, on ? DAY : NIGHT); }
  // 기술 그림(계단·건물·손잡이 등)이 코드 안에 박아 둔 밝은 종이 채움·남색 선을 어두운 판에 맞게 바꿈
  const NOIR_PAPER = new Set(['#e9e3d6', '#f6f1e6', '#fbf8f1', '#fdfdfd', '#e9e2d3', '#fffdf6', '#e1ddd3', '#f4efe3', '#efe8da']);   // #ecebe6·#efece6 은 어두운 판 위 미색 글이라 빼 둠
  function noirColor(v, fill) {
    if (typeof v !== 'string') return v;
    const l = v.toLowerCase().replace(/\s+/g, '');
    if (NOIR_MAP[l]) return NOIR_MAP[l];
    if (fill && NOIR_PAPER.has(l)) return '#1d1e23';
    if (fill && /^rgba\((246,241,230|251,248,241|255,253,246|233,227,214)/.test(l)) return 'rgba(29,30,35,0.95)';
    return v;
  }
  function noirCtx(ctx, fn) {
    const pr = Object.getPrototypeOf(ctx), fd = Object.getOwnPropertyDescriptor(pr, 'fillStyle'), sd = Object.getOwnPropertyDescriptor(pr, 'strokeStyle');
    if (!fd || !sd) return fn();
    Object.defineProperty(ctx, 'fillStyle', { configurable: true, get() { return fd.get.call(this); }, set(v) { fd.set.call(this, noirColor(v, true)); } });
    Object.defineProperty(ctx, 'strokeStyle', { configurable: true, get() { return sd.get.call(this); }, set(v) { sd.set.call(this, noirColor(v, false)); } });
    const sb = ctx.shadowBlur, sc = ctx.shadowColor;
    ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(240,226,196,0.28)';                  // 선·글이 은은하게 빛남
    try { return fn(); } finally { delete ctx.fillStyle; delete ctx.strokeStyle; ctx.shadowBlur = sb; ctx.shadowColor = sc; }
  }
  // ================================================================ 지폐 판화 판 (look='mint', 2026-11-13 경제 롱폼 고유 판)
  // 사용자: "다른 영상과 똑같은 깔 아니냐 → 독자적인 깔". 어두운 별 하늘·금색(only-AI)도, 밝은 종이 콜라주(도파민 경제)도 아닌 '돈 그 자체'의 판:
  //   위조방지 종이(미색 + 섬유 + 기요셰 무늬 + 미세 글자 테두리) · 잉크 3색 = 짙은 녹흑(본문) · 황토(숫자·강조) · 주홍(경고·일련번호) ·
  //   사진·옛 영상은 지폐 초상화처럼 선으로 새긴 판화(scenes/paper_mint.js) · 그림은 만년필 펜촉이 그려 나감 · 글은 함렛(새긴 듯한 명조) ·
  //   자막은 녹흑 띠에 미색 글 · 장면 전환은 기요셰 장미 무늬가 열리며 바뀜(rosette).
  // 지폐 색 테마 (2026-11-14 "다채롭게": 이야기 부분마다 지폐 한 장의 색 — 녹색·청회색·적갈색·보라·금색). 비트 vis.theme 로 고름.
  const THEMES = {
    green: { paper: '#ece4cf', ink: '#1f3a32', ink2: '#3f5c50', ochre: '#9a5e10', tint: '#3f5c50', pa: '#f1eadb', pb: '#e2d7bd' },
    blue: { paper: '#e7e5dc', ink: '#1c3150', ink2: '#425878', ochre: '#9c5a1c', tint: '#4a6286', pa: '#efeee6', pb: '#d9d8cd' },
    brown: { paper: '#eee1cc', ink: '#4a2216', ink2: '#6d4232', ochre: '#a8741c', tint: '#8a5a44', pa: '#f4e9d7', pb: '#e4d0b5' },
    purple: { paper: '#e9e2da', ink: '#34224d', ink2: '#5a4772', ochre: '#9a6714', tint: '#6a5a8a', pa: '#f0eae2', pb: '#dcd2c8' },
    gold: { paper: '#eee5cc', ink: '#2a2418', ink2: '#544a38', ochre: '#a87a16', tint: '#9a7a3a', pa: '#f4ecd6', pb: '#e2d3ae' },
    // 2026-11-14 '장면 종류 13가지' (scenes/paper_mint_sets.js): 바탕마다 잉크 — 어두운 바탕은 미색 글·금색 강조, 자막 띠도 바탕에 맞춤
    vault: { paper: '#13201a', ink: '#e9dfc4', ink2: '#b8ae94', ochre: '#d6b366', tint: '#8a9a84', pa: '#1b2c24', pb: '#080f0c', dark: 1, band: '10,16,13', capBox: 'rgba(233,223,196,0.94)', capText: '#1f3a32' },
    poster: { paper: '#123528', ink: '#efe6cc', ink2: '#c9bfa2', ochre: '#d6b366', tint: '#3c7a5c', pa: '#1d4a37', pb: '#0b241a', dark: 1, band: '10,30,22', capBox: 'rgba(236,226,200,0.95)', capText: '#1f3a32' },
    desk: { paper: '#3e2618', ink: '#f0e2c4', ink2: '#d4c2a0', ochre: '#e8c06a', tint: '#b08a5a', pa: '#5b3a25', pb: '#2e1c12', dark: 1, band: '30,18,10' },
    felt: { paper: '#1f3d30', ink: '#efe4c8', ink2: '#c9c0a4', ochre: '#e6cf8f', tint: '#7aa08a', pa: '#244536', pb: '#13271e', dark: 1, band: '12,26,20', capBox: 'rgba(236,226,200,0.95)', capText: '#1f3a32' },
    board: { paper: '#0c0b0a', ink: '#f3e3c0', ink2: '#cdbf9f', ochre: '#ffb341', tint: '#8a7a5a', pa: '#141210', pb: '#050505', dark: 1, band: '0,0,0' },
    archive: { paper: '#101010', ink: '#f0eadc', ink2: '#cfc8b8', ochre: '#e0bd6a', tint: '#9a9488', pa: '#161616', pb: '#060606', dark: 1, band: '8,8,8', capBox: 'rgba(10,10,10,0.7)', capText: '#f0eadc' },
    map: { paper: '#e8dcbc', ink: '#1f2a26', ink2: '#4a4a40', ochre: '#9a5e10', tint: '#4a6a72', pa: '#eadfbf', pb: '#d9caa3', band: '232,220,188' },
    lt: { paper: '#e6eef3', ink: '#1f2a26', ink2: '#33424a', ochre: '#9a5e10', tint: '#4a6070', pa: '#f4f8fa', pb: '#c9d6de', band: '236,242,246' },
    backlit: { paper: '#f7efdc', ink: '#1f3a32', ink2: '#3f5c50', ochre: '#9a5e10', tint: '#3f5c50', pa: '#fffaf0', pb: '#d9c7a0', band: '250,244,230' },
    // 2026-11-15 AI 골드러시 시안 (scenes/paper_ai.js): silicon = B '은판'(지폐 판의 2026년 쪽, 은색 잉크·금색 강조) · tech = C '현대 테크'(고딕 자막)
    silicon: { paper: '#0b1220', ink: '#e4ebf3', ink2: '#a9b6c6', ochre: '#e0bd6a', tint: '#7d93ad', pa: '#132036', pb: '#060a12', dark: 1, band: '8,14,26', capBox: 'rgba(214,223,234,0.95)', capText: '#0f1c30' },
    tech: { paper: '#05070c', ink: '#f4f7fb', ink2: '#9fb0c4', ochre: '#46dcff', tint: '#5d7fa6', pa: '#0b1220', pb: '#020306', dark: 1, band: '5,7,12', capBox: 'rgba(8,12,20,0.80)', capText: '#ffffff', capFont: 'sans' },
  };
  const MINT = { name: '', verm: '#b0362a', sepia: '#4b3220', gray: '#6c675a' };
  const MINT_MAP = {};
  const rgbOf = (h) => { const v = parseInt(h.slice(1), 16); return `${(v >> 16) & 255},${(v >> 8) & 255},${v & 255}`; };
  const IK = (a) => `rgba(${MINT.inkRGB},${a})`, OC = (a) => `rgba(${MINT.ochreRGB},${a})`, I2 = (a) => `rgba(${MINT.tintRGB},${a})`;
  function mintTheme(name) {
    const th = THEMES[name] || THEMES.green, nm = THEMES[name] ? name : 'green';
    if (MINT.name === nm) return;
    Object.assign(MINT, th, { name: nm, inkRGB: rgbOf(th.ink), ochreRGB: rgbOf(th.ochre), tintRGB: rgbOf(th.tint), bandRGB: th.band || '236,228,207', dark: !!th.dark });
    Object.keys(MINT_MAP).forEach((k) => delete MINT_MAP[k]);
    Object.assign(MINT_MAP, { '#f3efe6': MINT.ink, '#efe8d8': MINT.ink, '#e8e4da': MINT.ink, '#ecebe6': MINT.ink, '#ffffff': MINT.ink, '#fff': MINT.ink,
      '#e8c75a': MINT.ochre, '#e1c870': MINT.ochre, '#a7a296': MINT.gray, '#9a958a': MINT.gray, '#d0655b': MINT.verm, '#8a373a': MINT.verm,
      '#7fb3c8': MINT.ink2, '#a9bccb': MINT.ink2, '#cfc9bb': MINT.ink2, '#284161': MINT.ink, '#1b1b1f': MINT.ink, '#44413d': MINT.ink2, '#6b6862': MINT.gray,
      '#1f3a32': MINT.ink, '#3f5c50': MINT.ink2, '#9a5e10': MINT.ochre });
    if (L.mint) {
      Object.assign(C, { paper: MINT.paper, ink: MINT.ink, gold: MINT.ochre, board: MINT.ink, green: MINT.ink });
      MK['*'] = MINT.ochre;
      const c0 = L.cap && (L.cap.base || { size: L.cap.size, mid: L.cap.mid });      // 판이 자막 크기·높이를 안 적으면 화면 꼴의 원래 값
      if (L.cap) L.cap = { ...L.cap, boxColor: th.capBox || IK(0.92), color: th.capText || (th.dark ? '#1f3a32' : '#f1e9d4'), font: th.capFont || 'serif',
        base: c0, size: th.capSize || c0.size, mid: th.capMid || c0.mid, weight: th.capWeight };
      if (L.cap && th.dark && !th.capBox) L.cap.boxColor = 'rgba(31,58,50,0.93)', L.cap.color = '#f1e9d4';
    }
  }
  mintTheme('green');
  function mintColor(v) {
    if (typeof v !== 'string') return v;
    const l = v.toLowerCase().replace(/\s+/g, '');
    if (MINT_MAP[l]) return MINT_MAP[l];
    let m = /^rgba\((239,232,216|240,226,196|255,244,214|255,246,222|236,228,206|243,239,230),([\d.]+)\)$/.exec(l);
    if (m) return IK(m[2]);
    m = /^rgba\((232,199,90|255,214,150|255,225,160|255,236,190|255,220,150),([\d.]+)\)$/.exec(l);
    if (m) return OC(Math.min(1, +m[2] * 0.8));
    m = /^rgba\((6,7,10|14,15,18|0,0,0),([\d.]+)\)$/.exec(l);
    if (m) return `rgba(${MINT.bandRGB || '236,228,207'},${m[2]})`;  // 실사 위 글 받침(어두운 띠) → 바탕색 띠 (밝은 판 = 종이색, 어두운 판 = 어두운 띠)
    return v;
  }
  function mintCtx(ctx, fn) {
    const pr = Object.getPrototypeOf(ctx), fd = Object.getOwnPropertyDescriptor(pr, 'fillStyle'), sd = Object.getOwnPropertyDescriptor(pr, 'strokeStyle');
    if (!fd || !sd) return fn();
    Object.defineProperty(ctx, 'fillStyle', { configurable: true, get() { return fd.get.call(this); }, set(v) { fd.set.call(this, mintColor(v)); } });
    Object.defineProperty(ctx, 'strokeStyle', { configurable: true, get() { return sd.get.call(this); }, set(v) { sd.set.call(this, mintColor(v)); } });
    const sb = ctx.shadowBlur; ctx.shadowBlur = 0;
    try { return fn(); } finally { delete ctx.fillStyle; delete ctx.strokeStyle; ctx.shadowBlur = sb; }
  }
  function rosette(c, cx, cy, R, r, d, n, rot = 0) {             // 기요셰(하이포트로코이드) 한 줄
    c.beginPath();
    for (let i = 0; i <= n; i++) {
      const t = (i / n) * Math.PI * 2 * r / gcd(Math.round(R), Math.round(r)) ;
      const x = (R - r) * Math.cos(t) + d * Math.cos(((R - r) / r) * t), y = (R - r) * Math.sin(t) - d * Math.sin(((R - r) / r) * t);
      const xr = x * Math.cos(rot) - y * Math.sin(rot), yr = x * Math.sin(rot) + y * Math.cos(rot);
      i ? c.lineTo(cx + xr, cy + yr) : c.moveTo(cx + xr, cy + yr);
    }
    c.stroke();
  }
  function gcd(a, b) { while (b) [a, b] = [b, a % b]; return a || 1; }
  function mintTex() {                                     // 위조방지 종이 (한 번 그려 둠)
    return M.cached('mint-paper-' + MINT.name, P.w, P.h, (c) => {
      const r = M.rng(41);
      const g = c.createRadialGradient(P.w / 2, P.h * 0.45, P.h * 0.2, P.w / 2, P.h / 2, P.w * 0.75);
      g.addColorStop(0, MINT.pa); g.addColorStop(1, MINT.pb); c.fillStyle = g; c.fillRect(0, 0, P.w, P.h);
      c.lineWidth = 0.6;                                          // 모서리 기요셰 장미 둘: 꽃잎 고리 띠 (가는 선이 보이게 성기게)
      [[P.w * 0.035, P.h * 0.95, 230, 0.11], [P.w * 0.97, P.h * 0.06, 200, 0.10]].forEach(([x, y, R, a], j) => {
        for (let q = 0; q < 3; q++) { c.strokeStyle = IK(a); rosette(c, x, y, R - q * 7, R / (24 + j * 4), 22 + q * 5, 1600, q * 0.06); }
      });
      c.lineWidth = 0.8;                                          // 위아래 띠: 가는 물결선 여러 겹 (지폐 테두리)
      [[34, 1], [P.h - 34, -1]].forEach(([y0]) => {
        for (let q = 0; q < 7; q++) {
          c.strokeStyle = IK(0.10); c.beginPath();
          for (let x = 0; x <= P.w; x += 4) { const y = y0 + (q - 3) * 3.2 + Math.sin(x * 0.045 + q * 0.9) * 4; x ? c.lineTo(x, y) : c.moveTo(x, y); }
          c.stroke();
        }
      });
      c.strokeStyle = IK(0.22); c.lineWidth = 1.2; c.strokeRect(54, 54, P.w - 108, P.h - 108);   // 안쪽 테 두 줄
      c.strokeStyle = IK(0.12); c.lineWidth = 0.8; c.strokeRect(62, 62, P.w - 124, P.h - 124);
      c.font = '600 11px "Hahmlet", serif'; c.fillStyle = IK(0.20); c.textBaseline = 'middle';   // 미세 글자 테두리
      const mt = 'VALUE · TIME · RISK · INTEREST · CAPITAL · '.repeat(40);
      c.fillText(mt, 70, 47); c.fillText(mt, 70, P.h - 47);
      for (let i = 0; i < 260; i++) {                             // 섬유 (붉은·푸른 짧은 실)
        const x = r() * P.w, y = r() * P.h, a = r() * 6.28, l = 6 + r() * 12;
        c.strokeStyle = r() < 0.5 ? 'rgba(176,54,42,0.16)' : 'rgba(45,93,107,0.16)'; c.lineWidth = 0.9;
        c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + Math.cos(a + 1) * l * 0.6, y + Math.sin(a + 1) * l * 0.6, x + Math.cos(a) * l, y + Math.sin(a) * l); c.stroke();
      }
      for (let i = 0; i < 14000; i++) { c.fillStyle = r() < 0.5 ? 'rgba(90,70,40,0.035)' : 'rgba(255,255,255,0.05)'; c.fillRect(r() * P.w, r() * P.h, 1.4, 1.4); }
    });
  }
  function mintLive(ctx, t) {                              // 아주 천천히 도는 가는 기요셰 고리 하나 (화면이 멈춰 보이지 않게, 글 밑에 깔릴 만큼 옅게)
    ctx.save(); ctx.lineWidth = 0.6; ctx.strokeStyle = IK(0.05);
    rosette(ctx, P.w * 0.5, P.h * 0.48, 470, 470 / 30, 470 / 30 * 0.85, 1500, t * 0.03);
    [[58, 58, 1], [P.w - 58, 58, -1], [58, P.h - 58, -1], [P.w - 58, P.h - 58, 1]].forEach(([x, y, d], j) => {   // 테 모서리 메달: 지폐 귀퉁이 장미가 돎
      ctx.fillStyle = MINT.dark ? MINT.paper : 'rgba(241,234,219,0.92)'; ctx.beginPath(); ctx.arc(x, y, 34, 0, Math.PI * 2); ctx.fill();
      ctx.lineWidth = 0.7; ctx.strokeStyle = OC(0.55); rosette(ctx, x, y, 30, 30 / 7, 6, 500, d * t * 0.12 + j);
      ctx.lineWidth = 1.1; ctx.strokeStyle = IK(0.4); ctx.beginPath(); ctx.arc(x, y, 34, 0, Math.PI * 2); ctx.stroke();
    });
    ctx.restore();
  }
  function mintVig(ctx) {                                  // 종이 가장자리가 살짝 바랜 듯
    const g = ctx.createRadialGradient(P.w / 2, P.h * 0.47, P.h * 0.38, P.w / 2, P.h / 2, P.w * 0.66);
    g.addColorStop(0, 'rgba(110,80,40,0)'); g.addColorStop(1, 'rgba(110,80,40,0.22)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, P.w, P.h);
  }
  function mint() {
    mijoo();
    Object.assign(C, { paper: MINT.paper, paper2: '#f3ecdc', ink: MINT.ink, pink: MINT.verm, red: MINT.verm, yel: '#e3c565', hl: '#e3c565',
      gray: MINT.gray, soft: '#9a937f', board: MINT.ink, gold: MINT.ochre, green: MINT.ink });
    MK['*'] = MINT.ochre;
    serifF = (w, s) => `${Math.min(800, Math.max(500, w))} ${s}px "Hahmlet", "Myeongjo", serif`;
    handF = (s) => `600 ${s}px "Hahmlet", "Myeongjo", serif`;
    if (WIDE) L.cap = { ...L.cap, box: 0.9, boxColor: IK(0.92), color: '#f1e9d4', font: 'serif' };
    else {                                                          // 세로 쇼츠 (2026-11-14): 화면 전체가 증권 종이 — 위 제목도 종이 위 잉크, 자막은 녹색 띠
      P.y = 0; P.h = M.H; L.cy = M.H / 2; L.titleY = [250, 348];
      L.cap = { ...L.cap, y: 1500, box: 0.9, boxColor: IK(0.92), color: '#f1e9d4', font: 'serif' };
      L.vmint = true;
    }
    L.mint = true;
  }
  function fogTex() {                                      // 안개: 크고 흐린 덩어리 (한 번 그려 두고 천천히 흘려 씀)
    return M.cached('noir-fog', P.w * 2, P.h, (c) => {
      const r = M.rng(23);
      for (let i = 0; i < 26; i++) {
        const x = r() * P.w * 2, y = P.h * (0.25 + r() * 0.7), rad = 220 + r() * 420;
        const g = c.createRadialGradient(x, y, 0, x, y, rad);
        g.addColorStop(0, 'rgba(200,205,215,0.05)'); g.addColorStop(1, 'rgba(200,205,215,0)');
        c.fillStyle = g; c.fillRect(0, 0, P.w * 2, P.h);
      }
    });
  }
  function atmosNoir(ctx, t) {                             // 가운데 빛 웅덩이(천천히 숨 쉼) + 흘러가는 안개 두 겹
    const br = 0.035 + 0.01 * Math.sin(t * 0.35);
    const g = ctx.createRadialGradient(P.w / 2, P.h * 0.47, 0, P.w / 2, P.h * 0.5, P.w * 0.48);
    g.addColorStop(0, `rgba(255,232,190,${br})`); g.addColorStop(1, 'rgba(255,232,190,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, P.w, P.h);
    const f = fogTex();
    [[8, 0.55], [14, 0.35]].forEach(([sp, a], j) => {
      const x = -((t * sp + j * 700) % P.w);
      ctx.save(); ctx.globalAlpha = a; ctx.drawImage(f, x, j * 40); ctx.drawImage(f, x + P.w * 2, j * 40); ctx.restore();
    });
  }
  function motes(ctx, t) {                                 // 떠다니는 아주 옅은 먼지 빛 (신비로운 느낌, 천천히 위로)
    const r = M.rng(5);
    ctx.save();
    for (let i = 0; i < 46; i++) {
      const x0 = r() * P.w, y0 = r() * P.h, sp = 6 + r() * 14, ph = r() * 6.28, sz = 0.8 + r() * 2.2;
      const x = (x0 + Math.sin(t * 0.21 + ph) * 26) % P.w, y = ((y0 - t * sp) % P.h + P.h) % P.h;
      const a = 0.05 + 0.10 * (0.5 + 0.5 * Math.sin(t * 0.7 + ph));
      ctx.fillStyle = `rgba(236,228,206,${a})`; ctx.beginPath(); ctx.arc(x, y, sz, 0, Math.PI * 2); ctx.fill();
    }
    ctx.restore();
  }
  function vignette(ctx) {                                  // 가장자리 그늘 (가운데로 빛이 모임)
    const g = ctx.createRadialGradient(P.w / 2, P.h * 0.46, P.h * 0.32, P.w / 2, P.h * 0.5, P.w * 0.62);
    g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.7)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, P.w, P.h);
  }

  return { MR, screen, IK, OC, I2, THEMES, mintTheme, C, L, V, S, ST, STYLES, setStyle, mijoo, noir, noirItem, noirCtx, mint, mintCtx, mintColor, mintLive, mintVig, rosette, MINT, vignette, motes, atmosNoir, dayInk, post, imgs, num, parse, text, serif, hand, marker, shadowed, tape, polaroid, drawImg, imgRect, card, stamp, arrow, blob, wipe,
    atmos, plate, tiltDraw,
    ink, background, grain, glow, title, tab, serifF, handF, sansF, boil, slap, roll, circle, underline, dust, sparkle, tag, bubble,
    layer, handShape, reach, pushpin, yarn, typed, speech, sticker, film };
})();
