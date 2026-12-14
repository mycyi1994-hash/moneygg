// scenes/paper_openai_e.js — 오픈AI 편 화면 담당 E (6장 '그런데' · 결말 · 다음 편 예고) 가 더한 그림
// 조각 종류 (모두 스스로 움직임):
//   oa_e_split  계산 상자 하나가 '학습' / '사용' 두 칸으로 갈라지고 '사용' 칸이 커짐
//   oa_e_funnel 인터넷 글 쪽지가 깔때기로 쏟아져 들어감 (아래로 점이 흘러 나옴)
//   oa_e_drum   '데이터' 기름 드럼 — 눈금이 바닥으로 내려감 (꼭지에서 방울)
//   oa_e_ride   여러 갈래 길 위를 자전거가 달려 처음 보는 길(점선)로 들어섬
//   oa_e_chain  번개 → 머리 사이를 잇는 굵은 사슬 (고리가 하나씩 걸림)
//   oa_e_shadow 계단 위로 드리우는 커다란 그림자 (위에서 번져 내려옴)
//   oa_e_box    속이 보이지 않는 닫힌 상자 + 물음표
//   oa_e_world  글로 적은 대로 그려지는 세계(선 풍경이 왼→오로 생성) + 그 안을 걷는 사람
//   oa_e_frames 1초 = 필름 칸 24개, 차례로 불이 들어옴
//   oa_e_stones 물 위 디딤돌 + 끝에 깃발 (작은 사람이 돌을 건넘)
//   oa_e_pie    원 하나 '전부' → 조각 하나 '일부'로 갈라져 나옴
//   oa_e_pic    색을 덜어 낸 사진 (폴라로이드 또는 동그라미, 켄 번즈) — 분홍 조명 사진 등
//   oa_e_mic    팟캐스트 마이크 + 퍼지는 소리 물결
//   oa_e_think  생각 풍선 (점이 늘어나고 '생각하는 시간' 막대가 길어짐)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, I = X.I, PI2 = Math.PI * 2;
  const RED = '#8a373a', NAVY = '#284161', YEL = '#e1c870', PAPER = '#fbf8f1', GRAY = '#7b7466', INK = '#1b1b1f';
  const at = (info, v, d = 0) => (v == null ? d : info.at(v));
  const eo = (x) => 1 - Math.pow(1 - M.clamp(x), 3);
  const rr = (c, x, y, w, h, r) => { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r);
    c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); };
  const ink = (c, w = 5, col = INK) => { c.lineWidth = w; c.strokeStyle = col; c.lineJoin = 'round'; c.lineCap = 'round'; };
  const poly = (c, pts) => { c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); };
  // 꺾은선 위 거리 비율 u(0~1) 의 점과 방향
  const along = (pts, u) => {
    const L = []; let tot = 0;
    for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); tot += d; }
    let s = M.clamp(u) * tot;
    for (let i = 0; i < L.length; i++) {
      if (s <= L[i] || i === L.length - 1) {
        const f = L[i] ? M.clamp(s / L[i]) : 0, a = pts[i], b = pts[i + 1];
        return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, Math.atan2(b[1] - a[1], b[0] - a[0])];
      }
      s -= L[i];
    }
    return [pts[0][0], pts[0][1], 0];
  };
  // 꺾은선을 앞에서부터 u 만큼만 그림
  const partial = (c, pts, u) => {
    if (u <= 0) return;
    const [ex, ey] = along(pts, u), out = [pts[0]];
    const L = []; let tot = 0;
    for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); tot += d; }
    let s = u * tot;
    for (let i = 0; i < L.length && s > L[i]; i++) { out.push(pts[i + 1]); s -= L[i]; }
    out.push([ex, ey]); poly(c, out); c.stroke();
  };
  // 작은 사람 (선 그림) — ph 걸음 위상
  const walker = (c, x, y, s, ph, col = INK) => {
    c.save(); c.translate(x, y); c.scale(s, s); ink(c, 6, col);
    const sw = Math.sin(ph) * 0.5;
    c.beginPath(); c.arc(0, -96, 16, 0, PI2); c.fillStyle = col; c.fill();
    poly(c, [[0, -78], [0, -34]]); c.stroke();
    poly(c, [[0, -34], [Math.sin(sw) * 28, 0]]); c.stroke(); poly(c, [[0, -34], [-Math.sin(sw) * 28, 0]]); c.stroke();
    poly(c, [[0, -66], [-Math.sin(sw) * 24, -40]]); c.stroke(); poly(c, [[0, -66], [Math.sin(sw) * 24, -40]]); c.stroke();
    c.restore();
  };

  // ---------------------------------------------------------------- 계산 상자 → 학습 | 사용
  // it.split 갈라지는 시각 · it.grow '사용'이 커지는 시각 · it.w/h · it.labels [전체, 왼쪽, 오른쪽] · it.subs [왼쪽 작은 글, 오른쪽 작은 글] · it.gf 커지는 비율
  X.D.oa_e_split = (ctx, it, k, age, info) => {
    const W = it.w || 900, H = it.h || 300, labs = it.labels || ['계산', '학습', '사용'], subs = it.subs || [];
    const e1 = eo((age - at(info, it.split, 1)) / 0.5), e2 = eo((age - at(info, it.grow, 2)) / 0.8);
    const gap = 40 * e1, lw = W / 2, rw = W / 2 + W * (it.gf == null ? 0.5 : it.gf) * e2, tot = lw + rw + gap, x0 = -tot / 2;
    const box = (x, w, fill, lab, col, sz, sub) => {
      X.shadowed(ctx, () => { ctx.fillStyle = fill; rr(ctx, x, -H / 2, w, H, 16); ctx.fill(); }, { blur: 12, lift: 6 });
      ink(ctx, 6); rr(ctx, x, -H / 2, w, H, 16); ctx.stroke();
      if (lab) X.text(ctx, lab, x + w / 2, sub ? -4 : 26, { font: 'serif', size: sz, color: col });
      if (sub) X.text(ctx, sub, x + w / 2, H / 2 - 40, { font: 'hand', size: 52, color: col, alpha: e1, maxW: w - 40 });
    };
    if (e1 <= 0.02) { box(-W / 2, W, '#e9e3d6', labs[0], INK, 120); return; }
    box(x0, lw, '#dfe6ee', labs[1], NAVY, 96, subs[0]);
    box(x0 + lw + gap, rw, '#f1d9d6', labs[2], RED, 96 + 30 * e2, e2 > 0.3 ? subs[1] : null);
    if (e1 < 1) X.text(ctx, labs[0], 0, -H / 2 - 40, { font: 'hand', size: 54, color: GRAY, alpha: 1 - e1 });
  };
  X.SELF.oa_e_split = 0.4;

  // ---------------------------------------------------------------- 깔때기 (글 쪽지가 쏟아져 들어감)
  // it.w 깔때기 입 폭 · it.n 쪽지 수 · it.label 입 위 글
  X.D.oa_e_funnel = (ctx, it, k, age) => {
    const W = it.w || 520, top = -170, neck = 120, nw = 70;
    for (let i = 0; i < (it.n || 14); i++) {                         // 위에서 떨어지는 쪽지 (계속 되풀이)
      const per = 1.6, ph = ((age + i * 0.37) % per) / per, r = M.rng(30 + i), x0 = (r() - 0.5) * W * 0.9;
      const y = top - 260 + ph * 300, x = x0 * (1 - Math.max(0, ph - 0.7) * 2.2), a = Math.min(1, ph * 4) * (ph > 0.92 ? (1 - ph) / 0.08 : 1);
      if (age < i * 0.12) continue;
      ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate((r() - 0.5) * 0.8 + ph * (r() - 0.5));
      ctx.fillStyle = PAPER; ctx.fillRect(-46, -30, 92, 60); ink(ctx, 3, '#9a917e'); ctx.strokeRect(-46, -30, 92, 60);
      ctx.strokeStyle = '#b9b2a2'; ctx.lineWidth = 3; for (let j = 0; j < 3; j++) { poly(ctx, [[-34, -14 + j * 14], [24 - (j === 2) * 26, -14 + j * 14]]); ctx.stroke(); }
      ctx.restore();
    }
    X.shadowed(ctx, () => { poly(ctx, [[-W / 2, top], [W / 2, top], [nw / 2, neck - 40], [nw / 2, neck + 60], [-nw / 2, neck + 60], [-nw / 2, neck - 40]]);
      ctx.closePath(); ctx.fillStyle = '#c9ced6'; ctx.fill(); }, { blur: 14, lift: 6 });
    ink(ctx, 6); poly(ctx, [[-W / 2, top], [W / 2, top], [nw / 2, neck - 40], [nw / 2, neck + 60], [-nw / 2, neck + 60], [-nw / 2, neck - 40]]); ctx.closePath(); ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,0.35)'; poly(ctx, [[-W / 2 + 30, top + 14], [-W / 2 + 90, top + 14], [-nw / 2 + 6, neck - 40]]); ctx.closePath(); ctx.fill();
    for (let j = 0; j < 4; j++) {                                    // 아래로 흘러 나오는 점
      const y = neck + 80 + ((age * 160 + j * 40) % 160);
      ctx.fillStyle = NAVY; ctx.beginPath(); ctx.arc(0, y, 9, 0, PI2); ctx.fill();
    }
    if (it.label) X.text(ctx, it.label, 0, top - 300, { font: 'hand', size: 50, color: GRAY });
  };
  X.SELF.oa_e_funnel = 0.4;

  // ---------------------------------------------------------------- 데이터 기름 드럼 (눈금이 바닥으로)
  // it.label 드럼 글 · it.drain 줄기 시작(cue|초) · it.ddur 줄어드는 시간 · it.to 남는 양(0~1)
  X.D.oa_e_drum = (ctx, it, k, age, info) => {
    const w = 340, h = 440, d0 = at(info, it.drain, 0.6), e = eo((age - d0) / (it.ddur || 2.6)), lvl = 1 - (1 - (it.to == null ? 0.07 : it.to)) * e;
    X.shadowed(ctx, () => { ctx.fillStyle = '#2f3a4a'; rr(ctx, -w / 2, -h / 2, w, h, 20); ctx.fill(); }, { blur: 18, lift: 8 });
    ink(ctx, 6); rr(ctx, -w / 2, -h / 2, w, h, 20); ctx.stroke();
    ctx.fillStyle = '#3f4c60'; [-h / 2 + 36, h / 2 - 36].forEach((y) => { ctx.fillRect(-w / 2, y - 9, w, 18); });
    ctx.fillStyle = '#566479'; ctx.beginPath(); ctx.ellipse(0, -h / 2 + 4, w / 2 - 6, 16, 0, 0, PI2); ctx.fill();
    X.text(ctx, it.label || '데이터', 0, -h / 2 + 118, { font: 'serif', size: 72, color: '#ffffff' });
    const gx = -w / 2 + 70, gw = w - 140, gy = -h / 2 + 160, gh = h - 230;           // 들여다보는 창 + 기름 높이
    ctx.fillStyle = '#e9e3d6'; ctx.fillRect(gx, gy, gw, gh);
    ctx.fillStyle = INK; ctx.fillRect(gx, gy + gh * (1 - lvl), gw, gh * lvl);
    ctx.fillStyle = 'rgba(255,255,255,0.18)'; ctx.fillRect(gx + 10, gy + gh * (1 - lvl), 14, gh * lvl);
    ink(ctx, 4, '#c9b27c'); ctx.strokeRect(gx, gy, gw, gh);
    for (let i = 1; i < 5; i++) { poly(ctx, [[gx + gw, gy + gh * i / 5], [gx + gw + 22, gy + gh * i / 5]]); ctx.stroke(); }
    ctx.fillStyle = '#566479'; ctx.fillRect(w / 2 - 6, h / 2 - 90, 60, 24); ctx.fillRect(w / 2 + 34, h / 2 - 90, 20, 46);
    if (e > 0 && e < 1) for (let j = 0; j < 3; j++) {                // 꼭지에서 떨어지는 방울
      const ph = ((age * 1.6 + j / 3) % 1), y = h / 2 - 40 + ph * 120;
      ctx.fillStyle = INK; ctx.globalAlpha = 1 - ph; ctx.beginPath(); ctx.arc(w / 2 + 44, y, 10, 0, PI2); ctx.fill(); ctx.globalAlpha = 1;
    }
    if (e > 0.85) X.text(ctx, '바닥', gx + gw + 70, gy + gh - 4, { font: 'hand', size: 54, color: RED, alpha: (e - 0.85) / 0.15, align: 'left' });
  };
  X.SELF.oa_e_drum = 0.5;

  // ---------------------------------------------------------------- 자전거가 처음 보는 길로
  // it.roads [[[x, y]…]…] 아는 길 · it.fresh [[x, y]…] 처음 보는 길(점선) · it.path 자전거가 달리는 길 · it.go 출발 · it.dur 달리는 시간 · it.loop
  X.D.oa_e_ride = (ctx, it, k, age, info) => {
    const roads = it.roads || [], fresh = it.fresh, path = it.path || roads[0] || [[-400, 0], [400, 0]];
    roads.forEach((p, i) => {
      const e = eo((age - i * 0.12) / 0.6); if (e <= 0) return;
      ctx.save(); ink(ctx, it.rw || 56, '#d8d1c1'); partial(ctx, p, e); ink(ctx, 5, '#fbf8f1'); ctx.setLineDash([22, 18]); partial(ctx, p, e); ctx.restore();
    });
    if (fresh) {
      const e = eo((age - at(info, it.freshT, 0.5)) / 0.7);
      if (e > 0) { ctx.save(); ink(ctx, 10, RED); ctx.setLineDash([26, 18]); partial(ctx, fresh, e); ctx.restore(); }
    }
    let u = M.clamp((age - at(info, it.go, 0.4)) / (it.dur || 3.5));
    if (it.loop && u >= 1) u = ((age - at(info, it.go, 0.4)) / (it.dur || 3.5)) % 1;
    const [x, y, a] = along(path, M.ease.inOutSine(u)), bob = Math.sin(age * 9) * 3, bs = it.bs || 1.5;
    ctx.save(); ctx.translate(x, y - 64 * bs + bob); ctx.rotate(a * 0.25); ctx.scale(bs, bs);
    I.oa_bike(ctx, 0, 0, 0.9, { width: 6 });
    ink(ctx, 7, NAVY); poly(ctx, [[-14, -30], [-4, -86]]); ctx.stroke();            // 탄 사람
    poly(ctx, [[-4, -82], [34, -54]]); ctx.stroke(); poly(ctx, [[-14, -30], [Math.sin(age * 9) * 14, 20]]); ctx.stroke();
    ctx.fillStyle = NAVY; ctx.beginPath(); ctx.arc(-2, -108, 17, 0, PI2); ctx.fill();
    ctx.restore();
  };
  X.SELF.oa_e_ride = 0.6;

  // ---------------------------------------------------------------- 사슬 (고리가 하나씩 걸림)
  // it.to [dx, dy] 끝점(조각 기준) · it.n 고리 수 · it.dur 걸리는 시간 · it.color
  X.D.oa_e_chain = (ctx, it, k, age) => {
    const [dx, dy] = it.to || [600, 0], n = it.n || 9, L = Math.hypot(dx, dy), a = Math.atan2(dy, dx), step = L / n;
    ctx.save(); ctx.rotate(a);
    for (let i = 0; i < n; i++) {
      const e = eo((age - i * (it.dur || 0.9) / n) / 0.2); if (e <= 0) break;
      const cx = step * (i + 0.5), sag = Math.sin((i + 0.5) / n * Math.PI) * (it.sag || 26);
      ctx.save(); ctx.translate(cx, sag); ctx.scale(e, e);
      ink(ctx, 12, it.color || '#4a4f57'); ctx.beginPath();
      if (i % 2 === 0) ctx.ellipse(0, 0, step * 0.62, step * 0.3, 0, 0, PI2); else ctx.ellipse(0, 0, step * 0.62, 7, 0, 0, PI2);
      ctx.stroke(); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.oa_e_chain = 0.9;

  // ---------------------------------------------------------------- 커다란 그림자 (위에서 번져 내려옴)
  // it.w/h 그림자 크기 · it.grow 커지는 시각 · it.gdur · it.a 진하기
  X.D.oa_e_shadow = (ctx, it, k, age, info) => {
    const W = it.w || 1500, H = it.h || 760, e = eo((age - at(info, it.grow, 0)) / (it.gdur || 2.4)), a = (it.a || 0.62) * Math.max(0.15, e);
    const r = M.rng(it.seed || 9), pts = [];
    for (let i = 0; i < 28; i++) {
      const th = (i / 28) * PI2, wob = 1 + (r() - 0.5) * 0.18 + Math.sin(age * 0.8 + i) * 0.02;
      pts.push([Math.cos(th) * W / 2 * wob * (0.45 + 0.55 * e), Math.sin(th) * H / 2 * wob * (0.35 + 0.65 * e) - (1 - e) * H * 0.4]);
    }
    ctx.save(); ctx.filter = 'blur(18px)'; ctx.fillStyle = `rgba(20,22,30,${a})`; poly(ctx, pts); ctx.closePath(); ctx.fill(); ctx.restore();
  };
  X.SELF.oa_e_shadow = 0.6;

  // ---------------------------------------------------------------- 닫힌 상자 + 물음표
  // it.label 상자 앞 글 · it.q 물음표 시각 · it.sub 아래 글
  X.D.oa_e_box = (ctx, it, k, age, info) => {
    const w = 460, h = 300, d = 150;
    const front = [[-w / 2, -h / 2 + d * 0.3], [w / 2, -h / 2 + d * 0.3], [w / 2, h / 2 + d * 0.3], [-w / 2, h / 2 + d * 0.3]];
    const top = [[-w / 2, -h / 2 + d * 0.3], [-w / 2 + d * 0.6, -h / 2 - d * 0.3], [w / 2 + d * 0.6, -h / 2 - d * 0.3], [w / 2, -h / 2 + d * 0.3]];
    const side = [[w / 2, -h / 2 + d * 0.3], [w / 2 + d * 0.6, -h / 2 - d * 0.3], [w / 2 + d * 0.6, h / 2 - d * 0.3], [w / 2, h / 2 + d * 0.3]];
    X.shadowed(ctx, () => { poly(ctx, front); ctx.closePath(); ctx.fillStyle = '#b48a5a'; ctx.fill(); }, { blur: 18, lift: 8 });
    [[top, '#c9a06d'], [side, '#9c7448'], [front, '#b48a5a']].forEach(([p, f]) => { poly(ctx, p); ctx.closePath(); ctx.fillStyle = f; ctx.fill(); ink(ctx, 5); ctx.stroke(); });
    ctx.fillStyle = 'rgba(232,222,196,0.85)';                         // 테이프
    poly(ctx, [[-w / 2 + d * 0.3, -h / 2], [w / 2 + d * 0.3, -h / 2], [w / 2 + d * 0.3 - 6, -h / 2 + 26], [-w / 2 + d * 0.3 - 6, -h / 2 + 26]]); ctx.closePath(); ctx.fill();
    ctx.fillRect(-30, -h / 2 + d * 0.3, 60, h * 0.42);
    if (it.label) X.text(ctx, it.label, 0, h / 2 - 30, { font: 'serif', size: 76, color: '#1b1b1f' });
    const qa = age - at(info, it.q, 1e9);
    if (qa >= 0) X.slap(ctx, w / 2 + 40, -h / 2 - 150, M.clamp(qa / 0.35), () => X.text(ctx, '?', 0, 0, { font: 'serif', size: 230, color: RED, rot: 0.08 }), { seed: 91, from: 1.8 });
  };
  X.SELF.oa_e_box = 0.5;

  // ---------------------------------------------------------------- 글로 적은 대로 생기는 세계 (선 풍경) + 걷는 사람
  // it.w/h 틀 크기 · it.gen 생성 시작 · it.gdur 생성 시간 · it.walk 걷기 시작 · it.prompt 위 입력 글(타자)
  X.D.oa_e_world = (ctx, it, k, age, info) => {
    const W = it.w || 1100, H = it.h || 560, g0 = at(info, it.gen, 0.2), ge = M.clamp((age - g0) / (it.gdur || 2.6));
    X.shadowed(ctx, () => { ctx.fillStyle = '#f3efe5'; ctx.fillRect(-W / 2, -H / 2, W, H); }, { blur: 16, lift: 8 });
    ctx.save(); ctx.beginPath(); ctx.rect(-W / 2, -H / 2, W, H); ctx.clip();
    const wa = age - at(info, it.walk, 1e9), pan = wa > 0 ? wa * 60 : 0;          // 걷기 시작하면 풍경이 천천히 흐름
    ctx.save(); ctx.beginPath(); ctx.rect(-W / 2, -H / 2, W * ge, H); ctx.clip(); ctx.translate(-pan, 0);
    const sky = ctx.createLinearGradient(0, -H / 2, 0, H / 2); sky.addColorStop(0, '#dfe8ee'); sky.addColorStop(1, '#f3efe5');
    ctx.fillStyle = sky; ctx.fillRect(-W / 2, -H / 2, W + 2000, H);
    ink(ctx, 5, NAVY); ctx.beginPath(); ctx.arc(W * 0.3, -H * 0.28, 44, 0, PI2); ctx.stroke();
    const hill = (amp, base, fr, ph, col, fill) => {
      ctx.beginPath(); ctx.moveTo(-W / 2, H / 2);
      for (let x = -W / 2; x <= W / 2 + 2000; x += 20) ctx.lineTo(x, base + Math.sin(x * fr + ph) * amp + Math.sin(x * fr * 2.7 + ph * 2) * amp * 0.3);
      ctx.lineTo(W / 2 + 2000, H / 2); ctx.closePath(); ctx.fillStyle = fill; ctx.fill(); ink(ctx, 5, col); ctx.stroke();
    };
    hill(46, -H * 0.02, 0.006, 1, GRAY, '#d9dccf');
    hill(30, H * 0.16, 0.009, 2.4, '#5f7a5a', '#c9d3b6');
    for (let i = 0; i < 9; i++) {                                    // 나무
      const x = -W / 2 + 80 + i * 210, y = H * 0.16 + Math.sin(x * 0.009 + 2.4) * 30 + Math.sin(x * 0.009 * 2.7 + 4.8) * 9;
      ctx.fillStyle = '#7f9a6f'; poly(ctx, [[x - 34, y], [x, y - 110], [x + 34, y]]); ctx.closePath(); ctx.fill(); ink(ctx, 4, '#3d5a3a'); ctx.stroke();
      poly(ctx, [[x, y], [x, y + 18]]); ctx.stroke();
    }
    ctx.fillStyle = '#e9e3d6'; ctx.beginPath(); ctx.moveTo(-W / 2, H / 2); ctx.quadraticCurveTo(0, H * 0.3, W / 2 + 2000, H * 0.36); ctx.lineTo(W / 2 + 2000, H / 2); ctx.closePath(); ctx.fill();
    ctx.restore();
    if (ge > 0 && ge < 1) {                                          // 만들어지는 줄 (노란 빛)
      const sx = -W / 2 + W * ge; ctx.fillStyle = 'rgba(225,200,112,0.85)'; ctx.fillRect(sx - 5, -H / 2, 10, H);
      const gr = ctx.createLinearGradient(sx - 80, 0, sx, 0); gr.addColorStop(0, 'rgba(225,200,112,0)'); gr.addColorStop(1, 'rgba(225,200,112,0.35)');
      ctx.fillStyle = gr; ctx.fillRect(sx - 80, -H / 2, 80, H);
    }
    if (wa > 0) walker(ctx, -W * 0.12 + Math.min(wa, 2) * 20, H * 0.4, 1.0, wa * 7, RED);
    ctx.restore();
    ink(ctx, 6); ctx.strokeRect(-W / 2, -H / 2, W, H);
    if (it.prompt) {
      const n = Math.max(0, Math.min(it.prompt.length, Math.floor((age - g0 + 1.2) / 0.06)));
      ctx.fillStyle = '#ffffff'; rr(ctx, -W / 2 + 30, -H / 2 - 54, W - 60, 84, 16); ctx.fill(); ink(ctx, 3, '#b9b2a2'); ctx.stroke();
      X.text(ctx, it.prompt.slice(0, n) + (Math.floor(age * 2) % 2 ? '' : '|'), -W / 2 + 60, -H / 2 + 2, { font: 'sans', size: 40, color: INK, align: 'left' });
    }
  };
  X.SELF.oa_e_world = 0.5;

  // ---------------------------------------------------------------- 1초 = 필름 칸 24개
  // it.cols · it.cw/ch 칸 크기 · it.fps 불 들어오는 빠르기
  X.D.oa_e_frames = (ctx, it, k, age) => {
    const cols = it.cols || 8, rows = Math.ceil(24 / cols), cw = it.cw || 120, ch = it.ch || 80, gx = 18, gy = 34;
    const W = cols * (cw + gx) - gx, H = rows * (ch + gy) - gy, cur = Math.floor(age * (it.fps || 12)) % 24;
    ctx.fillStyle = '#23262c'; rr(ctx, -W / 2 - 34, -H / 2 - 34, W + 68, H + 68, 14); ctx.fill();
    for (let i = 0; i < 24; i++) {
      const a = age - i * 0.04; if (a < 0) continue;
      const c = i % cols, r = Math.floor(i / cols), x = -W / 2 + c * (cw + gx), y = -H / 2 + r * (ch + gy);
      ctx.fillStyle = i === cur ? '#f6e27c' : '#e9e3d6'; ctx.fillRect(x, y, cw, ch);
      ink(ctx, 3, '#7b7466');                                        // 칸마다 조금씩 움직인 작은 산·사람
      ctx.beginPath(); ctx.moveTo(x + 4, y + ch * 0.7); ctx.quadraticCurveTo(x + cw * 0.4, y + ch * 0.3, x + cw - 4, y + ch * 0.6); ctx.stroke();
      ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(x + 14 + (cw - 28) * (i / 23), y + ch * 0.62, 6, 0, PI2); ctx.fill();
      ctx.fillStyle = '#4a4f57'; for (let j = 0; j < 4; j++) ctx.fillRect(x + j * cw / 4 + 8, y - 22, 14, 12);
    }
  };
  X.SELF.oa_e_frames = 0.6;

  // ---------------------------------------------------------------- 물 위 디딤돌 + 깃발
  // it.n 돌 수 · it.w 폭 · it.flag 깃발 글 · it.hop 건너기 시작 · it.hdur
  X.D.oa_e_stones = (ctx, it, k, age, info) => {
    const n = it.n || 5, W = it.w || 1300, sp = W / (n - 1);
    ctx.save(); ctx.fillStyle = '#c8d6e0'; ctx.fillRect(-W / 2 - 160, -40, W + 320, 180); ctx.restore();
    ink(ctx, 4, '#7d97ad');
    for (let r = 0; r < 4; r++) {                                    // 물결
      ctx.beginPath();
      for (let x = -W / 2 - 140; x <= W / 2 + 140; x += 12) ctx.lineTo(x, -10 + r * 40 + Math.sin(x * 0.03 + age * 2 + r) * 5);
      ctx.stroke();
    }
    const sx = (i) => -W / 2 + i * sp, sy = (i) => 40 - Math.sin(i * 1.3) * 12;
    for (let i = 0; i < n; i++) {
      const e = eo((age - i * 0.22) / 0.35); if (e <= 0) continue;
      ctx.save(); ctx.translate(sx(i), sy(i)); ctx.scale(e, e);
      ctx.fillStyle = i === n - 1 ? '#d9cdb4' : '#b9b2a2'; ctx.beginPath(); ctx.ellipse(0, 0, 92, 40, 0, 0, PI2); ctx.fill(); ink(ctx, 5); ctx.stroke();
      ctx.restore();
    }
    const fe = eo((age - at(info, it.flagT, n * 0.22)) / 0.4);
    if (fe > 0) {
      const fx = sx(n - 1), fy = sy(n - 1) - 10;
      ink(ctx, 7); poly(ctx, [[fx, fy], [fx, fy - 260 * fe]]); ctx.stroke();
      if (fe >= 1) {
        const wv = Math.sin(age * 4) * 8;
        ctx.fillStyle = RED; ctx.beginPath(); ctx.moveTo(fx, fy - 260); ctx.quadraticCurveTo(fx + 90, fy - 250 + wv, fx + 180, fy - 230); ctx.lineTo(fx + 180, fy - 150);
        ctx.quadraticCurveTo(fx + 90, fy - 170 + wv, fx, fy - 160); ctx.closePath(); ctx.fill(); ink(ctx, 4); ctx.stroke();
        X.text(ctx, it.flag || 'AGI', fx + 88, fy - 186, { font: 'sans', size: 52, color: '#ffffff' });
      }
    }
    const ha = age - at(info, it.hop, 1e9);
    if (ha >= 0) {                                                   // 돌에서 돌로 깡충
      const hd = it.hdur || 0.7, idx = Math.min(n - 1, Math.floor(ha / hd)), f = idx >= n - 1 ? 0 : (ha % hd) / hd;
      const x = sx(idx) + (idx < n - 1 ? sp * M.ease.inOutSine(f) : 0), y = sy(idx) - 26 - Math.sin(f * Math.PI) * 90;
      walker(ctx, x, y, 0.9, idx < n - 1 ? f * 6 : 0, NAVY);
    }
  };
  X.SELF.oa_e_stones = 0.8;

  // ---------------------------------------------------------------- 원 '전부' → 조각 '일부'
  // it.r · it.whole 원 글 · it.part 조각 글 · it.rest 나머지 글 · it.split 갈라지는 시각 · it.frac 조각 크기(0~1)
  X.D.oa_e_pie = (ctx, it, k, age, info) => {
    const r = it.r || 230, e = eo((age - at(info, it.split, 1e9)) / 0.7), frac = it.frac || 0.3, a0 = -Math.PI / 2 - frac * Math.PI, a1 = a0 + frac * PI2;
    const out = 120 * e, mid = (a0 + a1) / 2;
    if (e <= 0) {
      X.shadowed(ctx, () => { ctx.fillStyle = '#f1d9d6'; ctx.beginPath(); ctx.arc(0, 0, r, 0, PI2); ctx.fill(); }, { blur: 14, lift: 6 });
      ink(ctx, 6); ctx.beginPath(); ctx.arc(0, 0, r, 0, PI2); ctx.stroke();
      X.text(ctx, it.whole || '전부', 0, 34, { font: 'serif', size: 104, color: RED });
      return;
    }
    X.shadowed(ctx, () => { ctx.fillStyle = e > 0 ? '#dfe6ee' : '#f1d9d6'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r, a1, a0 + PI2); ctx.closePath(); ctx.fill(); }, { blur: 14, lift: 6 });
    ink(ctx, 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r, a1, a0 + PI2); ctx.closePath(); ctx.stroke();
    ctx.save(); ctx.translate(Math.cos(mid) * out, Math.sin(mid) * out);
    ctx.fillStyle = '#f1d9d6'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r, a0, a1); ctx.closePath(); ctx.fill(); ink(ctx, 6); ctx.stroke();
    if (e > 0.5) X.text(ctx, it.part || '일부', Math.cos(mid) * r * 0.58, Math.sin(mid) * r * 0.58 + 22, { font: 'serif', size: 64, color: RED, alpha: (e - 0.5) * 2 });
    ctx.restore();
    X.text(ctx, it.rest || '?', 0, r * 0.25 + 30, { font: 'hand', size: it.rs || 60, color: NAVY, alpha: e, maxW: r * 1.5 });
  };
  X.SELF.oa_e_pie = 0.5;

  // ---------------------------------------------------------------- 색을 덜어 낸 사진 (photo 와 같되 채도 it.sat)
  // it.img · it.w/h · it.zoom [처음, 끝] · it.fx/fy 또는 it.pan [[fx, fy], [fx, fy]] · it.kb 켄 번즈 초 · it.sat 채도(0~1) · it.round 동그라미 · it.caption
  X.D.oa_e_pic = (ctx, it, k, age) => {
    const img = X.imgs[it.img], w = it.w || 420, h = it.h || 320, kb = M.ease.inOutSine(M.clamp(age / (it.kb || 7)));
    const zz = it.zoom || [1, 1.07], z = zz[0] + (zz[1] - zz[0]) * kb;
    const fx = it.pan ? it.pan[0][0] + (it.pan[1][0] - it.pan[0][0]) * kb : it.fx, fy = it.pan ? it.pan[0][1] + (it.pan[1][1] - it.pan[0][1]) * kb : it.fy;
    const filt = `saturate(${it.sat == null ? 0.55 : it.sat})`;
    if (it.round) {
      X.shadowed(ctx, () => { ctx.fillStyle = PAPER; ctx.beginPath(); ctx.ellipse(0, 0, w / 2 + 10, h / 2 + 10, 0, 0, PI2); ctx.fill(); }, { blur: 16, lift: 7 });
      ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, w / 2, h / 2, 0, 0, PI2); ctx.clip(); ctx.filter = filt;
      if (img) X.drawImg(ctx, img, w, h, { zoom: z, fx, fy }); else { ctx.fillStyle = '#d8cfbd'; ctx.fillRect(-w / 2, -h / 2, w, h); }
      ctx.restore();
      if (it.caption) X.text(ctx, it.caption, 0, h / 2 + 64, { font: 'hand', size: it.cs || 44, color: INK, stroke: 'rgba(251,248,241,0.9)' });
      return;
    }
    ctx.save(); ctx.filter = filt;
    X.polaroid(ctx, img, 0, 0, w, h, 0, { k: 1, caption: it.caption, zoom: z, fx, fy, tape: it.tape, seed: it.seed || 3, amp: 0.5 });
    ctx.restore();
  };
  X.SELF.oa_e_pic = 0.3;

  // ---------------------------------------------------------------- 팟캐스트 마이크 (소리 물결이 계속 퍼짐)
  // it.s 크기는 조각 배율 · it.label 아래 글
  X.D.oa_e_mic = (ctx, it, k, age) => {
    for (let j = 0; j < 3; j++) {                                    // 소리 물결
      const ph = ((age * 0.7 + j / 3) % 1), r = 120 + ph * 170;
      ctx.save(); ctx.globalAlpha *= (1 - ph) * 0.9; ink(ctx, 8, RED);
      [-1, 1].forEach((sd) => { ctx.beginPath(); ctx.arc(0, -70, r, sd > 0 ? -0.6 : Math.PI - 0.6, sd > 0 ? 0.6 : Math.PI + 0.6); ctx.stroke(); });
      ctx.restore();
    }
    X.shadowed(ctx, () => { ctx.fillStyle = '#3b4250'; rr(ctx, -62, -200, 124, 230, 62); ctx.fill(); }, { blur: 14, lift: 6 });
    ink(ctx, 6); rr(ctx, -62, -200, 124, 230, 62); ctx.stroke();
    ctx.strokeStyle = '#8b96a5'; ctx.lineWidth = 3;
    for (let y = -170; y < 10; y += 20) { ctx.beginPath(); ctx.moveTo(-50, y); ctx.lineTo(50, y); ctx.stroke(); }
    ink(ctx, 9); ctx.beginPath(); ctx.arc(0, -40, 96, 0.15 * Math.PI, 0.85 * Math.PI); ctx.stroke();
    poly(ctx, [[0, 56], [0, 140]]); ctx.stroke(); poly(ctx, [[-80, 140], [80, 140]]); ctx.stroke();
    if (it.label) X.text(ctx, it.label, 0, 220, { font: 'hand', size: it.ls || 52, color: INK });
  };
  X.SELF.oa_e_mic = 0.5;

  // ---------------------------------------------------------------- 생각 풍선: it.grow 부터 점이 하나씩 늘고 아래 '생각하는 시간' 막대가 길어짐
  // it.w/h 풍선 크기 · it.label 막대 글 · it.tail [dx, dy] 꼬리가 향하는 곳(조각 기준)
  X.D.oa_e_think = (ctx, it, k, age, info) => {
    const W = it.w || 440, H = it.h || 250, g = age - at(info, it.grow, 0.6), e = eo(g / 3.0), [tx, ty] = it.tail || [-300, 230];
    [[0.25, 16], [0.5, 24], [0.75, 34]].forEach(([f, r], j) => {        // 꼬리 방울
      const a = eo((age - j * 0.12) / 0.3); if (a <= 0) return;
      ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = PAPER; ink(ctx, 5, NAVY);
      ctx.beginPath(); ctx.arc(tx * (1 - f), ty * (1 - f) + H * 0.3 * f, r, 0, PI2); ctx.fill(); ctx.stroke(); ctx.restore();
    });
    const sc = eo((age - 0.3) / 0.4); if (sc <= 0) return;
    ctx.save(); ctx.scale(sc, sc);
    const bumps = 11, path = () => {
      ctx.beginPath();
      for (let i = 0; i <= bumps; i++) {
        const a0 = (i / bumps) * PI2, a1 = ((i + 1) / bumps) * PI2, am = (a0 + a1) / 2;
        const x0 = Math.cos(a0) * W / 2, y0 = Math.sin(a0) * H / 2, x1 = Math.cos(a1) * W / 2, y1 = Math.sin(a1) * H / 2;
        if (i === 0) ctx.moveTo(x0, y0);
        ctx.quadraticCurveTo(Math.cos(am) * W / 2 * 1.18, Math.sin(am) * H / 2 * 1.22, x1, y1);
      }
      ctx.closePath();
    };
    X.shadowed(ctx, () => { path(); ctx.fillStyle = PAPER; ctx.fill(); }, { blur: 14, lift: 6 });
    ink(ctx, 6, NAVY); path(); ctx.stroke();
    const n = g < 0 ? 1 : Math.min(7, 1 + Math.floor(g / 0.45));             // 점이 늘어남
    for (let i = 0; i < n; i++) { ctx.fillStyle = i === n - 1 && g > 0 ? RED : NAVY; ctx.beginPath(); ctx.arc(-W * 0.33 + i * W * 0.11, -12, 13, 0, PI2); ctx.fill(); }
    const bw = W * 0.7 * (0.15 + 0.85 * e);                                    // 생각하는 시간 막대
    ctx.fillStyle = '#e9e3d6'; ctx.fillRect(-W * 0.35, 30, W * 0.7, 26); ctx.fillStyle = RED; ctx.fillRect(-W * 0.35, 30, bw, 26);
    ink(ctx, 3, NAVY); ctx.strokeRect(-W * 0.35, 30, W * 0.7, 26);
    X.text(ctx, it.label || '생각하는 시간', 0, 108, { font: 'hand', size: 48, color: INK });
    ctx.restore();
  };
  X.SELF.oa_e_think = 0.5;
})();
