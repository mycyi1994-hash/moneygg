// scenes/paper_dotcom.js — 종이 콜라주 '닷컴 버블 (펫츠닷컴)' 편에만 쓰는 장면 (M.PAPER.V 에 'dotcom_' 로 시작하는 이름으로 등록)
// dotcom_web(1999년 브라우저) · dotcom_parade(양말 인형 풍선 퍼레이드) · dotcom_truck(사료 트럭 + 배송비 영수증) ·
// dotcom_shrink(주식 증서가 11달러 → 17센트로 쪼그라듦) · dotcom_stairs(상자가 계단을 굴러떨어짐) · dotcom_rise(멍든 상자가 일어나 47배) ·
// dotcom_pie(지분 30%)
// 모두 그림을 그린 뒤 V.items 로 같은 비트의 조각(items)도 그림 → 숫자·글·도장은 파이썬 items 로 짬.
'use strict';
(() => {
  const X = M.PAPER, C = X.C, V = X.V;
  const seg = M.seg, eo = M.ease.outCubic, eb = M.ease.outBack;
  const A = (v, k, d) => (v.at && v.at[k] != null ? v.at[k] : d);   // 그 낱말을 말하는 시각 (없으면 기본값)
  const K = (age, t0, d = 0.28) => seg(age, t0, t0 + d);          // 등장 진행도 (0→1)
  const items = (ctx, v, gage, t, b) => V.items(ctx, v, gage, t, b);

  // ---------------------------------------------------------------- 그림 도우미
  function browser(ctx, cx, cy, w, h, o = {}) {                     // 1999년 풍 창: 회색 틀 · 남색 제목 줄 · 주소 칸 · 흰 본문
    const x0 = cx - w / 2, y0 = cy - h / 2;
    X.shadowed(ctx, () => { ctx.fillStyle = '#d4d0c8'; ctx.fillRect(x0, y0, w, h); }, { blur: 20, lift: 10 });
    ctx.save(); X.ink(ctx, { width: 3 });
    ctx.strokeRect(x0, y0, w, h);
    const g = ctx.createLinearGradient(x0, 0, x0 + w, 0); g.addColorStop(0, '#1d3d84'); g.addColorStop(1, '#5d86c9');
    ctx.fillStyle = g; ctx.fillRect(x0 + 6, y0 + 6, w - 12, 50);
    X.text(ctx, o.title || '인터넷 1999', x0 + 24, y0 + 44, { font: 'sans', weight: 800, size: 32, color: '#ffffff', align: 'left' });
    [0, 1, 2].forEach((i) => {                                      // _ □ X 단추
      const bx = x0 + w - 48 - i * 46;
      ctx.fillStyle = '#d4d0c8'; ctx.fillRect(bx, y0 + 14, 36, 32); ctx.strokeRect(bx, y0 + 14, 36, 32);
      X.text(ctx, ['X', '□', '_'][i], bx + 18, y0 + 41, { font: 'sans', weight: 900, size: 26, color: C.ink });
    });
    X.text(ctx, '주소', x0 + 24, y0 + 104, { font: 'sans', weight: 700, size: 30, color: C.ink, align: 'left' });
    ctx.fillStyle = '#ffffff'; ctx.fillRect(x0 + 96, y0 + 70, w - 120, 46); ctx.strokeRect(x0 + 96, y0 + 70, w - 120, 46);
    ctx.fillStyle = '#ffffff'; ctx.fillRect(x0 + 16, y0 + 130, w - 32, h - 146); ctx.strokeRect(x0 + 16, y0 + 130, w - 32, h - 146);
    ctx.restore();
    return { addrX: x0 + 110, addrY: y0 + 104 };
  }
  function sack(ctx, x, y, s, label) {                               // 사료 포대
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 5 });
    ctx.fillStyle = '#e8c27a';
    ctx.beginPath(); ctx.moveTo(-70, -90); ctx.lineTo(70, -90); ctx.quadraticCurveTo(84, 0, 76, 92); ctx.lineTo(-76, 92); ctx.quadraticCurveTo(-84, 0, -70, -90); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-70, -90); ctx.lineTo(-56, -112); ctx.lineTo(56, -112); ctx.lineTo(70, -90); ctx.stroke();
    ctx.fillStyle = C.pink; ctx.beginPath(); ctx.ellipse(0, 6, 50, 38, 0, 0, Math.PI * 2); ctx.fill();
    X.text(ctx, label || '사료', 0, 20, { font: 'hand', size: 40, color: '#ffffff' });
    ctx.restore();
  }
  function truck(ctx, x, y, s, t, o = {}) {                           // 배달 트럭 (오른쪽을 봄)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 6 });
    ctx.fillStyle = o.fill || '#e9e2d3'; ctx.fillRect(-260, -170, 330, 190); ctx.strokeRect(-260, -170, 330, 190);   // 짐칸
    ctx.fillStyle = C.pink; ctx.beginPath(); ctx.moveTo(70, -110); ctx.lineTo(170, -110); ctx.lineTo(220, -40); ctx.lineTo(220, 20); ctx.lineTo(70, 20); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#cfe0ea'; ctx.beginPath(); ctx.moveTo(90, -96); ctx.lineTo(160, -96); ctx.lineTo(198, -44); ctx.lineTo(90, -44); ctx.closePath(); ctx.fill(); ctx.stroke();
    X.text(ctx, o.label || '빠른 배달', -95, -66, { font: 'hand', size: 54, color: C.pink, maxW: 300 });
    [-190, -20, 150].forEach((wx) => {                              // 바퀴 (굴러감)
      ctx.fillStyle = '#2a2a2e'; ctx.beginPath(); ctx.arc(wx, 30, 40, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.save(); ctx.translate(wx, 30); ctx.rotate(-(o.roll || 0)); ctx.strokeStyle = '#bbb'; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.moveTo(-26, 0); ctx.lineTo(26, 0); ctx.moveTo(0, -26); ctx.lineTo(0, 26); ctx.stroke(); ctx.restore();
    });
    ctx.restore();
  }
  function box(ctx, x, y, s, rot, o = {}) {                           // 상자 (로고 없음): 갈색 골판지 + 테이프 (+ 반창고·멍)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); X.ink(ctx, { width: 6 });
    ctx.fillStyle = '#c8955a'; ctx.fillRect(-110, -90, 220, 180); ctx.strokeRect(-110, -90, 220, 180);
    ctx.fillStyle = '#e6c48c'; ctx.fillRect(-24, -90, 48, 180); ctx.strokeRect(-24, -90, 48, 180);
    ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-110, -40); ctx.lineTo(110, -40); ctx.stroke();
    if (o.dent) { ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(60, -90); ctx.lineTo(80, -60); ctx.lineTo(110, -70); ctx.stroke(); }
    if (o.face) {                                                     // 눈·입 (살아 있는 상자)
      ctx.fillStyle = C.ink; [[-62, 10], [62, 10]].forEach(([ex, ey]) => { ctx.beginPath(); ctx.arc(ex, ey, 9, 0, Math.PI * 2); ctx.fill(); });
      ctx.lineWidth = 5; ctx.beginPath(); if (o.face === 'happy') ctx.arc(0, 40, 24, 0.2, Math.PI - 0.2); else ctx.arc(0, 66, 22, Math.PI + 0.3, -0.3); ctx.stroke();
    }
    if (o.band) {                                                     // 반창고
      ctx.save(); ctx.translate(-66, -58); ctx.rotate(-0.6); ctx.fillStyle = '#f2c8a0'; ctx.fillRect(-46, -14, 92, 28); ctx.strokeRect(-46, -14, 92, 28);
      ctx.fillStyle = '#e8b088'; ctx.fillRect(-12, -14, 24, 28); ctx.restore();
    }
    ctx.restore();
  }
  X.I.dotcom_box = (ctx, x, y, s, o = {}) => box(ctx, x, y, s, 0, o);     // items 에서 icon 으로 쓰게 등록
  X.I.dotcom_sack = (ctx, x, y, s, o = {}) => sack(ctx, x, y, s, o.label);

  // ---------------------------------------------------------------- 장면
  V.dotcom_web = (ctx, v, gage, t, b) => {                           // 1999년 브라우저 창 + 주소 칸에 타자 + 그 안에 조각들
    const age = t - b.t0, k = K(age, 0.05, 0.3);
    X.slap(ctx, 540, v.cy || 790, k, () => {
      const r = browser(ctx, 0, 0, v.w || 900, v.h || 560, { title: v.title });
      X.typed(ctx, v.addr || 'www.pets.com', r.addrX, r.addrY - 6, seg(age, A(v, 'addr', 0.4), A(v, 'addr', 0.4) + 0.9), { font: 'sans', size: 32, align: 'left', color: C.ink });
    }, { seed: 3, amp: 0.4, from: 1.15 });
    items(ctx, v, gage, t, b);
  };
  V.dotcom_parade = (ctx, v, gage, t, b) => {                        // 거리 · 구경꾼 · 떠오르는 양말 인형 풍선
    const age = t - b.t0, up = eo(seg(age, A(v, 'balloon', 1.0) - 0.6, A(v, 'balloon', 1.0) + 1.4));
    ctx.save(); ctx.fillStyle = 'rgba(110,140,170,0.14)'; ctx.fillRect(-200, 300, 1480, 900); ctx.restore();
    [[90, 340], [250, 420], [420, 300], [660, 380], [840, 330], [1000, 440]].forEach(([bx, bh], i) => X.I.building(ctx, bx, 1240, 1, { w: 150, h: bh, fill: i % 2 ? 'rgba(246,241,230,0.95)' : 'rgba(232,222,200,0.95)' }));
    ctx.save(); X.ink(ctx, { width: 5 }); ctx.beginPath(); ctx.moveTo(-100, 1240); ctx.lineTo(1180, 1240); ctx.stroke(); ctx.restore();
    const by = M.lerp(1180, 720, up) + Math.sin(t * 2.2) * 10, bx = 560 + Math.sin(t * 1.3) * 14;
    ctx.save(); X.ink(ctx, { color: C.gray, width: 3 });                                  // 줄 (구경꾼 손까지)
    [[-60, 470], [0, 560], [60, 650]].forEach(([dx, hx]) => { ctx.beginPath(); ctx.moveTo(bx + dx, by + 150); ctx.quadraticCurveTo((bx + hx) / 2, (by + 1300) / 2, hx, 1250); ctx.stroke(); });
    ctx.restore();
    ctx.save(); ctx.translate(bx, by); ctx.rotate(Math.sin(t * 1.7) * 0.06); X.I.sockdog(ctx, 0, 0, 1.15 + 0.15 * up, { fill: '#f6efe2' }); ctx.restore();
    for (let i = 0; i < 9; i++) {                                    // 구경꾼 머리 (아래 줄)
      const px = 300 + i * 66; if (px > 930) break;
      X.I.person(ctx, px, 1300 + (i % 2) * 14, 0.42, { fill: i % 3 === 0 ? 'rgba(198,75,95,0.35)' : 'rgba(35,54,94,0.2)' });
    }
    items(ctx, v, gage, t, b);
  };
  V.dotcom_truck = (ctx, v, gage, t, b) => {                         // 트럭이 들어와 서고 → 사료 포대 → 배송비 영수증 (조각)
    const age = t - b.t0, a0 = A(v, 'bag', 0.2), k = eo(seg(age, a0 - 0.4, a0 + 0.6));
    const x = M.lerp(-420, 420, k), roll = (x + 420) / 40;
    ctx.save(); X.ink(ctx, { width: 4 }); ctx.beginPath(); ctx.moveTo(-200, 1040); ctx.lineTo(1280, 1040); ctx.stroke(); ctx.restore();
    if (k < 1) { ctx.save(); ctx.globalAlpha = 0.35 * (1 - k); X.ink(ctx, { color: C.gray, width: 4 }); [0, 1, 2].forEach((i) => { ctx.beginPath(); ctx.moveTo(x - 320 - i * 40, 860 + i * 40); ctx.lineTo(x - 420 - i * 60, 860 + i * 40); ctx.stroke(); }); ctx.restore(); }
    ctx.save(); ctx.translate(0, k < 1 ? Math.sin(age * 40) * 2 : 0);
    [[-170, -232], [-60, -232], [-115, -330]].forEach(([dx, dy], i) => { const kk = K(age, a0 + 0.25 + i * 0.18, 0.3); if (kk > 0) X.slap(ctx, x + dx, 1000 + dy + 10, kk, () => sack(ctx, 0, 0, 0.62, '사료'), { seed: 70 + i, drop: -120, from: 1.1 }); });
    truck(ctx, x, 1000, 1.0, t, { roll });
    ctx.restore();
    items(ctx, v, gage, t, b);
  };
  V.dotcom_shrink = (ctx, v, gage, t, b) => {                        // 주식 증서가 쪼그라듦 (11달러 → 17센트)
    const age = t - b.t0, a0 = A(v, 'c17', 1.0), k = M.ease.inOutCubic(seg(age, a0 - 0.2, a0 + 0.9));
    const s = M.lerp(1.45, 0.42, k), shake = k > 0 && k < 1 ? Math.sin(age * 50) * 3 : 0;
    X.slap(ctx, 330 + shake, 840, K(age, 0.05, 0.3), () => { ctx.scale(s, s); X.I.cert(ctx, 0, 0, 1, { label: 'PETS.COM', w: 300, h: 200 }); }, { rot: -0.05, seed: 11, amp: 0.4 });
    const price = X.roll(11, 0.17, seg(age, a0 - 0.2, a0 + 0.9));                 // 1주 값 11달러 → 0.17달러 (촤라락)
    X.slap(ctx, 760, 780, K(age, 0.1, 0.3), () => {
      X.text(ctx, price.toFixed(2), 0, 0, { font: 'serif', size: 150, color: k > 0.5 ? C.pink : C.ink, maxW: 460 });
      X.text(ctx, '달러', 0, 80, { font: 'serif', size: 64, color: C.ink });
    }, { seed: 12, amp: 0.4 });
    items(ctx, v, gage, t, b);
  };
  V.dotcom_stairs = (ctx, v, gage, t, b) => {                        // 상자가 계단 다섯 칸을 굴러떨어짐 (106 → 5.97 달러)
    const age = t - b.t0, a0 = A(v, 'from', 0.3), a1 = A(v, 'to', 2.0);
    const N = 5, sx = 150, sy = 600, dx = 150, dy = 120;
    ctx.save(); X.ink(ctx, { width: 5 }); ctx.fillStyle = 'rgba(35,54,94,0.10)';
    ctx.beginPath(); ctx.moveTo(sx - 60, sy); for (let i = 0; i < N; i++) { ctx.lineTo(sx + (i + 1) * dx, sy + i * dy); ctx.lineTo(sx + (i + 1) * dx, sy + (i + 1) * dy); }
    ctx.lineTo(sx + (N + 1) * dx, sy + N * dy); ctx.lineTo(sx + (N + 1) * dx, 1360); ctx.lineTo(sx - 60, 1360); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
    const u = seg(age, a0, a1) * N, i = Math.min(N - 1, Math.floor(u)), f = u - i;
    const hop = u >= N ? 0 : Math.sin(f * Math.PI) * 70;
    const bx = sx + 20 + (u >= N ? N : i + f) * dx, by = sy - 70 + (u >= N ? N : i + M.ease.inCubic(f)) * dy - hop;
    box(ctx, bx, by, 0.55, u * 1.57, { dent: u > 2, face: u >= N ? 'sad' : null });
    if (u >= N) X.dust(ctx, bx, by + 50, age - a1, { seed: 5, power: 0.7 });
    items(ctx, v, gage, t, b);
  };
  V.dotcom_rise = (ctx, v, gage, t, b) => {                          // 멍든 상자가 반창고 붙이고 일어섬 → 커짐
    const age = t - b.t0, a0 = A(v, 'survive', 0.4), a1 = A(v, 'x47', 2.0);
    const up = eb(seg(age, a0, a0 + 0.5)), grow = eo(seg(age, a1 - 0.1, a1 + 0.6));
    const s = 0.8 + 0.25 * grow, y = 1170 - 110 * up - 40 * grow;
    box(ctx, 310, y, s, (1 - up) * 1.4, { dent: true, band: up > 0.5, face: up > 0.5 ? 'happy' : 'sad' });
    if (grow > 0) for (let j = 0; j < 6; j++) X.sparkle(ctx, 310 + Math.cos(j + t * 2) * 170 * s, y + Math.sin(j * 1.7 + t * 2) * 130 * s, 0.9, grow * (0.5 + 0.5 * Math.sin(t * 6 + j)));
    items(ctx, v, gage, t, b);
  };
  V.dotcom_pie = (ctx, v, gage, t, b) => {                           // 지분 원그래프 (아마존 30.4%)
    const age = t - b.t0, a0 = A(v, 'stake', 0.8), k = eo(seg(age, a0 - 0.1, a0 + 0.6)), cx = v.cx || 330, cy = v.cy || 930, R = 190;
    const frac = (v.frac || 0.304) * k, st = -Math.PI / 2;
    ctx.save(); X.ink(ctx, { color: C.chalk, width: 6 });
    ctx.fillStyle = 'rgba(241,238,228,0.12)'; ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    if (frac > 0) {
      const pop = 22 * eb(seg(age, a0 + 0.5, a0 + 0.8)), mid = st + frac * Math.PI;
      ctx.translate(Math.cos(mid) * pop, Math.sin(mid) * pop);
      ctx.fillStyle = C.pink; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, R, st, st + frac * Math.PI * 2); ctx.closePath(); ctx.fill(); ctx.stroke();
    }
    ctx.restore();
    items(ctx, v, gage, t, b);
  };
})();
