// 엔비디아 편 화면 담당 e 전용 조각 (9장 '부품 200만 개' · 10장 '그런데' · 결말). 이름은 모두 nxnve_ 로 시작 (eps/_nv_vis_e.py 에서 I("nxnve_이름", …)).
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. 시각 인자(cue|초)는 낱말 이름이면 그 낱말을 말하는 순간, 숫자면 조각이 나타난 뒤 초.
// 엔진이 it.s · it.sc(숫자) 로 조각 전체를 키우므로 크기 값은 side · scl 같은 다른 이름을 씀.
//   9장   nxnve_zoom   칩 한 장(다이 사진) → 기판 → 랙 → 줄지은 랙 → 공장 건물 (거듭제곱 줌 아웃)
//         nxnve_rubin  모양이 다른 칩 여섯이 날아와 시스템(랙) 윤곽 안에 들어가고 → 양산: 같은 랙이 줄지어 나옴
//         nxnve_rack   분필 랙: 칸(트레이)이 아래부터 차곡차곡 차고 칸마다 금빛 GPU 4 · 미색 CPU 2 (모두 72 · 36), 세는 숫자
//         nxnve_swarm  사방의 부품 점 수많은 것이 소용돌이치며 랙 하나로 빨려 들어감
//         nxnve_taiwan 분필 대만 지도 + 협력사 빛 점 150개가 차례로 켜짐
//         nxnve_tag    가격표가 10분의 1로 줄어듦(점선 옛 크기) · GPU 넷 중 셋이 점선으로 빠짐
//         nxnve_parab  포물선이 위로 휘어 솟는 빛 (빛 머리 · 빛 알갱이가 타고 오름)
//         nxnve_crown  왕관 모양의 칩: 어둠 속 금빛 · near 에 작은 빛들이 다가옴 · jewel 에 가운데 보석이 빛남
//   10장  nxnve_branch 시간 띠 한 줄이 2006 에서 두 갈래 (위 금빛 · 아래 청록)
//         nxnve_fork   갈림길 표지판 (GPU · 전용 칩) 앞에서 멈칫하는 빛 점
//         nxnve_voice  휴대폰 마이크 소리 물결 → 사람 수많은 휴대폰 → 데이터센터 → 옆에 한 채가 더 (×2)
//         nxnve_months 15칸 달력 띠가 차례로 금빛
//         nxnve_cost   같은 동전 한 닢 → GPU 막대 · 점선 목표 막대 ×10
//         nxnve_bars   CPU·GPU 막대 1 ↔ TPU 막대 15~30 · ghost 에 점선 '학습' 빈 막대
//         nxnve_keys   만능 열쇠 꾸러미 ↔ 자물쇠와 꼭 맞는 열쇠 · up 에 둘이 가운데 판 위로
//         nxnve_steps  TPU 세대 계단 1 → 8, 마지막 칸이 두 갈래 · 9,600 점 묶음
//         nxnve_stock  하루 종가 꺾은선 + 붉은 하루 · nxnve_post 게시물 모양 카드(글만)
//         nxnve_pepper 칩 + 고추 모양 이름표가 매달려 흔들림
//         nxnve_box    상자 하나의 네 소켓에 모양이 다른 칩 넷이 꽂힘
//         nxnve_clouds 구름 여럿이 빛나는 판 하나 위로 내려앉음
//         nxnve_crowd  사람 점이 가운데서 화면 가득 번짐 · nxnve_people 분필 사람 줄, 절반 넘게 금빛
//         nxnve_deal   두 회사 건물 사이로 열쇠(라이선스)와 사람 몇만 건너감
//         nxnve_sram   칩 단면: GPU(메모리는 칩 밖) ↔ 그록(메모리가 계산 칸 바로 옆) · 질문 → 짧은 길 → 답
//         nxnve_painter 3장의 화가들: 깎은 붓을 든 화가(TPU) · 물감을 손에 쥔 화가(그록) → 그록 쪽이 작업실 문 안으로
//         nxnve_fusion 빛나는 연결망 판에 모양이 다른 칩 셋이 내려앉아 이어짐
//         nxnve_plate  어두운 판 위 크고 작은 칩들 · 판 가장자리를 쥔 손
//   결말  nxnve_lineup 실사 위에 칩 윤곽이 줄지어 들어섬
//         nxnve_road   식당 → 칩 → CUDA → 공장 터 → 불 켜진 가게, 한 줄 길 · 손님 점들
//         nxnve_joy    분필 조이스틱 · nxnve_toys 어둠 속 장난감 실루엣, 하나에 희미한 빛
//   v1.3  nxnve_minimal 칩 속 회색 장치들이 하나씩 빠져나가고 빈자리를 금빛 곱셈 칸이 채움 (TPU 의 '뺀 것')
//         nxnve_systolic 바둑판 곱셈 칸 · 왼쪽 메모리에서 가는 관으로 숫자가 들어와 칸에서 칸으로 대각선 물결 · boost 에 관이 굵어지고 물결이 잦아짐
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b', LIGHT = '#f3efe6', GRAYT = '#a7a296';
  const CH = 'rgba(239,232,216,0.92)';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const chalk = (ctx, w, col, blur) => { ctx.strokeStyle = col || CH; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = blur == null ? 9 : blur; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const goldLine = (ctx, w, a) => { ctx.strokeStyle = `rgba(232,199,90,${a == null ? 1 : a})`; ctx.lineWidth = w || 4; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(255,212,130,0.85)'; };
  const glow = (ctx, x, y, r, a, rgb = '255,226,160') => {
    if (a <= 0 || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const txt = (ctx, s, x, y, o) => X.text(ctx, s, x, y, Object.assign({ font: 'hand', size: 40, color: LIGHT }, o || {}));
  const rr = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); };
  const quad = (a, c, b, u) => { const v = 1 - u; return [v * v * a[0] + 2 * v * u * c[0] + u * u * b[0], v * v * a[1] + 2 * v * u * c[1] + u * u * b[1]]; };
  const plen = (ps) => { let l = 0; for (let i = 1; i < ps.length; i++) l += Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]); return l; };
  function drawPaths(ctx, paths, p) {                                     // 길이를 따라 p(0~1) 만큼 그림
    let bud = p * paths.reduce((a, ps) => a + plen(ps), 0);
    paths.forEach((ps) => {
      if (bud <= 0 || ps.length < 2) return;
      ctx.beginPath(); ctx.moveTo(ps[0][0], ps[0][1]);
      for (let i = 1; i < ps.length && bud > 0; i++) {
        const [ax, ay] = ps[i - 1], [bx, by] = ps[i], l = Math.max(1e-6, Math.hypot(bx - ax, by - ay)), u = Math.min(1, bud / l);
        ctx.lineTo(ax + (bx - ax) * u, ay + (by - ay) * u); bud -= l;
      }
      ctx.stroke();
    });
  }
  const headAt = (paths, p) => {                                          // 그려지는 선의 끝(빛 머리) 자리
    let bud = p * paths.reduce((a, ps) => a + plen(ps), 0), last = paths[0][0];
    for (const ps of paths) for (let i = 1; i < ps.length; i++) {
      const l = Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]);
      if (bud <= l) { const u = l ? bud / l : 0; return [M.lerp(ps[i - 1][0], ps[i][0], u), M.lerp(ps[i - 1][1], ps[i][1], u)]; }
      bud -= l; last = ps[i];
    }
    return last;
  };
  // 칩 하나 (분필 윤곽 + 다리 + 속 격자). (x,y) 가운데 · side 한 변 · lit 0~1 금빛 · kind 'gpu'|'cpu'|'sw'|'nic'|'dpu'|'eth'|'plain'
  function chip(ctx, x, y, side, o = {}) {
    const lit = o.lit || 0, a = o.a == null ? 1 : o.a, k = o.kind || 'plain', w = side * (o.wr || 1), h = side * (o.hr || 1);
    if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); if (o.rot) ctx.rotate(o.rot);
    if (lit > 0) glow(ctx, 0, 0, Math.max(w, h) * 1.1, 0.35 * lit);
    const col = lit > 0.5 ? `rgba(240,212,130,${0.75 + 0.25 * lit})` : (o.col || CH), lw = Math.max(1.2, Math.min(4, side * 0.03)) * (o.lw || 1);
    ctx.fillStyle = o.fill || 'rgba(16,18,24,0.94)';
    rr(ctx, -w / 2, -h / 2, w, h, Math.min(w, h) * 0.06); ctx.fill();
    chalk(ctx, lw, col, side > 30 ? 8 : 0); ctx.stroke();
    if (side >= 14 && o.pins !== false) {                                  // 다리
      const n = Math.max(3, Math.round(Math.min(w, h) / 22)); ctx.lineWidth = lw * 0.8;
      for (let i = 0; i < n; i++) {
        const u = (i + 0.5) / n, px = -w / 2 + u * w, py = -h / 2 + u * h, L = side * 0.07;
        ctx.beginPath(); ctx.moveTo(px, -h / 2); ctx.lineTo(px, -h / 2 - L); ctx.moveTo(px, h / 2); ctx.lineTo(px, h / 2 + L);
        ctx.moveTo(-w / 2, py); ctx.lineTo(-w / 2 - L, py); ctx.moveTo(w / 2, py); ctx.lineTo(w / 2 + L, py); ctx.stroke();
      }
    }
    if (side >= 24) {                                                      // 속 무늬
      ctx.shadowBlur = 0; ctx.lineWidth = lw * 0.7; ctx.strokeStyle = lit > 0.5 ? 'rgba(240,212,130,0.7)' : 'rgba(239,232,216,0.45)';
      if (k === 'gpu') { rr(ctx, -w * 0.22, -h * 0.22, w * 0.44, h * 0.44, 3); ctx.stroke(); [-1, 1].forEach((s) => { ctx.strokeRect(s * w * 0.34 - w * 0.06, -h * 0.3, w * 0.12, h * 0.25); ctx.strokeRect(s * w * 0.34 - w * 0.06, h * 0.05, w * 0.12, h * 0.25); }); }
      else if (k === 'cpu') { for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) ctx.strokeRect(i * w * 0.2 - w * 0.08, j * h * 0.2 - h * 0.08, w * 0.16, h * 0.16); }
      else if (k === 'sw') { for (let i = 0; i < 8; i++) ctx.strokeRect(-w * 0.42 + i * w * 0.106, -h * 0.18, w * 0.07, h * 0.36); }
      else if (k === 'nic') { ctx.strokeRect(-w * 0.3, -h * 0.25, w * 0.3, h * 0.5); [0.18, 0.36].forEach((u) => { ctx.beginPath(); ctx.arc(u * w, 0, h * 0.13, 0, TAU); ctx.stroke(); }); }
      else if (k === 'dpu') { rr(ctx, -w * 0.38, -h * 0.3, w * 0.36, h * 0.6, 3); ctx.stroke(); for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(w * 0.08, -h * 0.25 + i * h * 0.25); ctx.lineTo(w * 0.4, -h * 0.25 + i * h * 0.25); ctx.stroke(); } }
      else if (k === 'eth') { for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.arc(-w * 0.36 + i * w * 0.145, 0, Math.min(w, h) * 0.08, 0, TAU); ctx.stroke(); } }
      else { ctx.strokeRect(-w * 0.28, -h * 0.28, w * 0.56, h * 0.56); }
    }
    ctx.restore();
  }
  X.nveChip = chip;

  // ================================================================ 9장 k147 — 칩 한 장 → 공장 한 채 (거듭제곱 줌 아웃)
  // it: img(다이 사진) · u0 처음 다이 크기(px) · a(cue|초) 물러나기 시작 · b(cue|초) 공장이 다 보임 · lite(cue|초) 공장 창에 불
  D.nxnve_zoom = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.a, 2), tb = tt(info, it.b, ta + 5), u0 = it.u0 || 560, u1 = it.u1 || 7.6;
    const e = E.inOutCubic(seg(age, ta, tb)), sc = u0 * Math.pow(u1 / u0, e), C1 = [0.7, -25], cx = C1[0] * e, cy = C1[1] * e;
    const ap = Math.min(1, age / (it.fin || 0.8)), tl = tt(info, it.lite, 99), lit = seg(age, tl, tl + 1.2);
    const P = (wx, wy) => [(wx - cx) * sc, (wy - cy) * sc];
    ctx.save(); ctx.globalAlpha *= ap;
    const box = (wx, wy, ww, wh, col, lw, fill) => { const [x, y] = P(wx, wy); if (ww * sc < 1.5) return; if (fill) { ctx.fillStyle = fill; ctx.fillRect(x, y, ww * sc, wh * sc); } ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.strokeRect(x, y, ww * sc, wh * sc); };
    const view = (wx, wy, ww, wh) => { const [x, y] = P(wx, wy); return x + ww * sc > -1100 && x < 1100 && y + wh * sc > -620 && y < 620; };
    // 공장 건물 (톱니 지붕) · 땅
    const bA = seg(sc, 60, 18);
    if (bA > 0) {
      ctx.save(); ctx.globalAlpha *= bA; chalk(ctx, 3.2, CH, 6);
      const roof = [[-78, 23], [-78, -55]]; for (let i = 0; i < 8; i++) { const x0 = -78 + i * 19.6; roof.push([x0 + 12.6, -75], [x0 + 12.6, -55 + 0.01], [x0 + 19.6, -55]); }
      roof.push([79, -55], [79, 23]);
      ctx.beginPath(); roof.forEach(([wx, wy], i) => { const [x, y] = P(wx, wy); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }); ctx.stroke();
      const g0 = P(-110, 23), g1 = P(110, 23); ctx.beginPath(); ctx.moveTo(g0[0], g0[1]); ctx.lineTo(g1[0], g1[1]); ctx.stroke();
      ctx.shadowBlur = 0;
      for (let i = 0; i < 8; i++) { const [x, y] = P(-78 + i * 19.6 + 13.4, -71); ctx.fillStyle = `rgba(255,214,130,${0.12 + 0.6 * lit * (0.75 + 0.25 * Math.sin(t * 2 + i))})`; ctx.fillRect(x, y, 5.4 * sc, 14 * sc); }
      if (lit > 0) glow(ctx, P(0, -16)[0], P(0, -16)[1], 700, 0.12 * lit);
      ctx.restore();
    }
    // 줄지은 랙 (13대) · 그 안 트레이 12칸 · 트레이 안 기판(칩 8)
    for (let r = 0; r < 13; r++) {
      const rx = 0.7 + (r - 6) * 11 - 4.5, ry = -35.5, rw = 9, rh = 58.5;
      if (!view(rx, ry, rw, rh)) continue;
      const own = r === 6, rackA = own ? 1 : seg(sc, 30, 12);
      if (rackA <= 0) continue;
      ctx.save(); ctx.globalAlpha *= rackA;
      box(rx, ry, rw, rh, own && sc > 40 ? 'rgba(239,232,216,0.7)' : 'rgba(239,232,216,0.8)', 2.2, 'rgba(14,15,19,0.9)');
      for (let i = 0; i < 12; i++) {
        const ty = -1.4 + (i - 7) * 4.6, tx = -2.8 + (r - 6) * 11;
        if (!view(tx, ty, 7, 4.2)) continue;
        const me = own && i === 7;
        if (sc * 4.2 < 3) { const [x, y] = P(tx, ty); ctx.fillStyle = `rgba(232,199,90,${0.25 + 0.35 * ((i + r) % 3 === 0)})`; ctx.fillRect(x, y + 1, 7 * sc, Math.max(1, 3.4 * sc)); continue; }
        box(tx, ty, 7, 4.2, me ? 'rgba(240,212,130,0.95)' : 'rgba(239,232,216,0.55)', 1.6, null);
        if (sc * 1 < 2.4 && !me) { const [x, y] = P(tx + 0.5, ty + 0.6); ctx.fillStyle = 'rgba(232,199,90,0.4)'; ctx.fillRect(x, y, 6 * sc, 3 * sc); continue; }
        for (let ci = 0; ci < 4; ci++) for (let cj = 0; cj < 2; cj++) {
          const wx = tx + 2.8 + (ci - 1) * 1.4, wy = ty + 1.4 + cj * 1.4;
          if (me && ci === 1 && cj === 0) continue;
          const [x, y] = P(wx, wy); chip(ctx, x, y, sc * 1.0, { lit: 0.35 + 0.65 * seg(sc, 200, 60), pins: sc > 40, kind: 'gpu' });
        }
      }
      ctx.restore();
    }
    // 우리 다이 (사진 → 금빛 칩)
    const [dx, dy] = P(0, 0), ds = sc, img = X.imgs[it.img];
    if (img && ds > 6) {
      ctx.save(); ctx.translate(dx, dy);
      const ph = seg(ds, 30, 140);
      if (ph > 0) { ctx.globalAlpha *= ph; ctx.filter = 'saturate(0.8) brightness(0.95) contrast(1.1)'; ctx.beginPath(); ctx.rect(-ds / 2, -ds / 2, ds, ds); ctx.clip(); X.drawImg(ctx, img, ds * 1.12, ds * 1.12, { zoom: 1, fx: 0.5, fy: 0.5 }); ctx.filter = 'none'; }
      ctx.restore();
      if (ds < 140) chip(ctx, dx, dy, ds, { lit: 1, fill: 'rgba(0,0,0,0)', pins: ds > 40, a: seg(ds, 140, 60) });
      goldLine(ctx, Math.max(2, Math.min(5, ds * 0.012)), 0.9); ctx.strokeRect(dx - ds / 2, dy - ds / 2, ds, ds); ctx.shadowBlur = 0;
    } else chip(ctx, dx, dy, Math.max(4, ds), { lit: 1, pins: false });
    glow(ctx, dx, dy, Math.max(18, ds * 0.9), 0.22 + 0.1 * Math.sin(t * 2.4));
    ctx.restore();
  };
  X.SELF.nxnve_zoom = 0.01;

  // ================================================================ 9장 k148 — 칩 여섯 → 시스템 윤곽 → 양산
  // it: gather(cue|초) 칩이 모임 · line(cue|초) 같은 랙이 줄지어 나옴 · rw rh 랙 크기 · R 처음 흩어진 반지름
  D.nxnve_rubin = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tg = tt(info, it.gather, 1.2), tl = tt(info, it.line, 99), rw = it.rw || 300, rh = it.rh || 540, R = it.R || 520;
    const kinds = [['gpu', 1, 1, 120], ['cpu', 1, 1, 96], ['sw', 1.9, 0.62, 100], ['nic', 1.4, 0.7, 90], ['dpu', 1.4, 0.8, 90], ['eth', 1.9, 0.62, 100]];
    const slots = [[-58, -170], [64, -170], [0, -60], [0, 40], [-60, 150], [60, 150]];
    const ap = Math.min(1, age / 0.6), lu = E.inOutCubic(seg(age, tl, tl + 1.6)), shift = -lu * 480;
    ctx.save(); ctx.globalAlpha *= ap;
    // 컨베이어 (양산)
    if (lu > 0) {
      chalk(ctx, 2.5, 'rgba(239,232,216,0.55)', 0); const gy = rh / 2 + 30;
      ctx.beginPath(); ctx.moveTo(shift - rw, gy); ctx.lineTo(1000, gy); ctx.stroke();
      for (let i = 0; i < 26; i++) { const x = ((i * 70 - (age - tl) * 90) % 1820 + 1820) % 1820 - 820; ctx.beginPath(); ctx.arc(x, gy + 14, 9, 0, TAU); ctx.stroke(); }
      for (let c = 1; c <= 4; c++) {
        const st = tl + 0.3 + c * 0.38, f = E.outCubic(seg(age, st, st + 1.0)); if (f <= 0) continue;
        const x = shift + c * (rw + 70) * f + (age - st) * 14;
        ctx.save(); ctx.globalAlpha *= f * (1 - 0.12 * c); glow(ctx, x, 0, rw * 0.9, 0.12); ctx.fillStyle = 'rgba(30,28,20,0.6)'; rr(ctx, x - rw / 2, -rh / 2, rw, rh, 10); ctx.fill(); chalk(ctx, 3.5, 'rgba(240,212,130,0.95)', 12); ctx.stroke();
        for (let q = 0; q < 9; q++) { ctx.strokeStyle = 'rgba(240,212,130,0.35)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x - rw / 2 + 16, -rh / 2 + 40 + q * 52); ctx.lineTo(x + rw / 2 - 16, -rh / 2 + 40 + q * 52); ctx.stroke(); }
        ctx.restore();
      }
    }
    ctx.translate(shift, 0);
    const gU = E.inOutCubic(seg(age, tg, tg + 1.8)), outl = seg(age, 0.2, 1.4), done = seg(age, tg + 1.6, tg + 2.3);
    chalk(ctx, 3.5, done > 0 ? `rgba(240,212,130,${0.6 + 0.4 * done})` : 'rgba(239,232,216,0.5)', done > 0 ? 16 : 6);
    if (gU <= 0) ctx.setLineDash([12, 10]);
    drawPaths(ctx, [[[-rw / 2, -rh / 2], [rw / 2, -rh / 2], [rw / 2, rh / 2], [-rw / 2, rh / 2], [-rw / 2, -rh / 2]]], outl); ctx.setLineDash([]);
    if (done > 0) glow(ctx, 0, 0, rw * 1.1, 0.18 * done * (0.85 + 0.15 * Math.sin(t * 2)));
    kinds.forEach(([kd, wr, hr, side], i) => {
      const a0 = (i / 6) * TAU + 0.25, sx = Math.cos(a0) * R * 1.3, sy = 40 + Math.sin(a0) * R * 0.48;
      const st = tg + i * 0.12, u = E.inOutCubic(seg(age, st, st + 1.4)), [tx, ty] = slots[i];
      const bob = (1 - u) * Math.sin(t * 1.4 + i) * 10, x = M.lerp(sx, tx, u), y = M.lerp(sy, ty, u) + bob, s2 = M.lerp(side * 1.25, side * 0.8, u);
      chip(ctx, x, y, s2, { kind: kd, wr, hr, lit: done, a: seg(age, 0.1 + i * 0.12, 0.6 + i * 0.12) });
    });
    ctx.restore();
  };
  X.SELF.nxnve_rubin = 0.01;

  // ================================================================ 9장 k149·k175 — 분필 랙: 트레이가 아래부터 참
  // it: rw rh · n 트레이 수(18) · fill(cue|초) · dur · pre(처음부터 다 참) · count(오른쪽에 세는 숫자) · draw 틀 그리는 시간
  D.nxnve_rack = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, rw = it.rw || 380, rh = it.rh || 660, n = it.n || 18, tf = tt(info, it.fill, 1), dur = it.dur || 3.2;
    const dr = it.pre ? 1 : E.inOutSine(seg(age, 0, it.draw || 1.0)), filled = it.pre ? n : n * seg(age, tf, tf + dur);
    ctx.save(); chalk(ctx, 4, CH, 8);
    drawPaths(ctx, [[[-rw / 2, rh / 2 + 24], [-rw / 2, -rh / 2], [rw / 2, -rh / 2], [rw / 2, rh / 2 + 24]], [[-rw / 2 - 30, rh / 2 + 24], [rw / 2 + 30, rh / 2 + 24]]], dr);
    ctx.shadowBlur = 0;
    const th = (rh - 30) / n, gw = (rw - 50) / 7.2;
    for (let i = 0; i < n; i++) {
      const y = rh / 2 - 15 - (i + 1) * th, f = seg(filled, i, i + 1); if (dr < 1) break;
      ctx.strokeStyle = 'rgba(239,232,216,0.32)'; ctx.lineWidth = 1.4; ctx.strokeRect(-rw / 2 + 14, y + 2, rw - 28, th - 4);
      if (f <= 0) continue;
      const drop = (1 - E.outCubic(f)) * -40;
      ctx.save(); ctx.globalAlpha *= f; ctx.translate(0, drop);
      for (let q = 0; q < 6; q++) {
        const gx = -rw / 2 + 25 + q * gw * 1.2 + (q >= 4 ? gw * 0.3 : 0), cpu = q >= 4, s = th - 12;
        ctx.fillStyle = cpu ? 'rgba(239,232,216,0.85)' : `rgba(232,199,90,${0.85 + 0.15 * Math.sin(t * 3 + i + q)})`;
        if (!cpu) { ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(255,212,130,0.8)'; }
        ctx.fillRect(gx, y + 6, cpu ? gw * 0.8 : gw, s); ctx.shadowBlur = 0;
      }
      ctx.restore();
    }
    if (it.count) {
      const g = Math.round(4 * filled), c = Math.round(2 * filled), cx = rw / 2 + 60;
      txt(ctx, `GPU ${g}`, cx, -40, { align: 'left', size: 64, color: GOLD, font: 'sans', weight: 800 });
      txt(ctx, `CPU ${c}`, cx, 50, { align: 'left', size: 64, color: LIGHT, font: 'sans', weight: 800 });
    }
    ctx.restore();
  };
  X.SELF.nxnve_rack = 0.01;

  // ================================================================ 9장 k150 — 부품 점 수많은 것이 랙 하나로 빨려 들어감
  // it: n 점 수 · go(cue|초) · dur · rw rh 랙 크기 · W H 흩어진 넓이
  D.nxnve_swarm = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 1500, tg = tt(info, it.go, 0.5), dur = it.dur || 3.0, rw = it.rw || 200, rh = it.rh || 360, W = it.W || 1700, H = it.H || 820;
    const R = M.rng(it.seed || 17), ap = Math.min(1, age / 0.6);
    ctx.save(); ctx.globalAlpha *= ap;
    let inside = 0;
    for (let i = 0; i < n; i++) {
      const sx = (R() - 0.5) * W, sy = (R() - 0.5) * H, tx = (R() - 0.5) * (rw - 30), ty = (R() - 0.5) * (rh - 30), d0 = R() * dur * 0.6, sz = 1.2 + R() * 2.2, gold = R() < 0.25;
      const u = E.inCubic(seg(age, tg + d0, tg + d0 + dur * 0.55));
      const ang = (1 - u) * 2.2 * (R() < 0.5 ? 1 : -1), ca = Math.cos(ang), sa = Math.sin(ang);
      const bx = M.lerp(sx, tx, u), by = M.lerp(sy, ty, u), x = bx * ca - by * sa * (1 - u) * 0.4, y = by * ca + bx * sa * (1 - u) * 0.4;
      const drift = (1 - u) * 6 * Math.sin(t * 0.8 + i);
      if (u >= 1) inside++;
      ctx.fillStyle = gold ? `rgba(240,212,130,${0.55 + 0.4 * u})` : `rgba(239,232,216,${0.35 + 0.5 * u})`;
      ctx.fillRect(x + drift - sz / 2, y - sz / 2, sz, sz);
    }
    const fr = inside / n;
    chalk(ctx, 3.5, `rgba(${fr > 0.5 ? '240,212,130' : '239,232,216'},${0.5 + 0.5 * fr})`, 6 + 14 * fr); rr(ctx, -rw / 2, -rh / 2, rw, rh, 8); ctx.stroke();
    for (let q = 1; q < 9; q++) { ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(-rw / 2 + 10, -rh / 2 + q * rh / 9); ctx.lineTo(rw / 2 - 10, -rh / 2 + q * rh / 9); ctx.stroke(); }
    if (fr > 0) glow(ctx, 0, 0, rw * 1.3, 0.25 * fr);
    ctx.restore();
  };
  X.SELF.nxnve_swarm = 0.01;

  // ================================================================ 9장 k150 — 분필 대만 지도 + 협력사 빛 점 150개
  // it: kx (경도 1도 px) · draw 그리는 시간 · pins(cue|초) · n · dur
  const TW = [[120.84, 21.9], [120.72, 22.0], [120.6, 22.3], [120.43, 22.5], [120.28, 22.62], [120.17, 22.95], [120.1, 23.2], [120.15, 23.5], [120.2, 23.8], [120.35, 24.1],
    [120.55, 24.4], [120.72, 24.65], [120.9, 24.85], [121.05, 25.03], [121.3, 25.15], [121.59, 25.28], [121.85, 25.12], [121.93, 24.98], [121.85, 24.85], [121.82, 24.55],
    [121.7, 24.25], [121.6, 24.0], [121.48, 23.6], [121.38, 23.2], [121.2, 22.85], [121.0, 22.6], [120.92, 22.3], [120.88, 22.05], [120.84, 21.9]];
  const inPoly = (p, poly) => { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const [xi, yi] = poly[i], [xj, yj] = poly[j]; if ((yi > p[1]) !== (yj > p[1]) && p[0] < ((xj - xi) * (p[1] - yi)) / (yj - yi) + xi) c = !c; } return c; };
  let twPins = null;
  D.nxnve_taiwan = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, kx = it.kx || 200, lon0 = 120.98, lat0 = 23.6, m = (d) => Math.log(Math.tan(Math.PI / 4 + (d * Math.PI) / 360)), Rm = (kx * 180) / Math.PI;
    const P = (lo, la) => [(lo - lon0) * kx, -(m(la) - m(lat0)) * Rm];
    const dr = E.inOutSine(seg(age, 0, it.draw || 1.4)), tp = tt(info, it.pins, 1.5), n = it.n || 150, dur = it.dur || 2.4;
    const ring = TW.map(([a, b]) => P(a, b));
    ctx.save(); chalk(ctx, 3.6, CH, 10); drawPaths(ctx, [ring], dr);
    if (dr >= 1) { ctx.fillStyle = 'rgba(239,232,216,0.04)'; ctx.beginPath(); ring.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.fill(); }
    ctx.shadowBlur = 0;
    if (!twPins) {
      const R = M.rng(150), C = [[121.45, 25.02, 0.16, 0.24], [121.0, 24.8, 0.12, 0.22], [120.68, 24.15, 0.14, 0.2], [120.25, 23.0, 0.1, 0.14], [120.33, 22.66, 0.08, 0.14], [120.55, 23.6, 0.25, 0.06]];
      twPins = [];
      while (twPins.length < 150) {
        let r = R(), c = C[C.length - 1]; for (const q of C) { if (r < q[3]) { c = q; break; } r -= q[3]; }
        const g = () => (R() + R() + R() - 1.5) / 1.5, p = [c[0] + g() * c[2], c[1] + g() * c[2] * 1.2];
        if (inPoly(p, TW)) twPins.push([p[0], p[1], R()]);
      }
    }
    for (let i = 0; i < Math.min(n, twPins.length); i++) {
      const [lo, la, r] = twPins[i], st = tp + (i / n) * dur, f = seg(age, st, st + 0.35); if (f <= 0) continue;
      const [x, y] = P(lo, la), pul = 0.75 + 0.25 * Math.sin(t * 3 + r * 9);
      glow(ctx, x, y, 14 * f, 0.5 * f * pul);
      ctx.fillStyle = `rgba(250,226,150,${f})`; ctx.beginPath(); ctx.arc(x, y, 3.2, 0, TAU); ctx.fill();
      if (f < 1) { ctx.strokeStyle = `rgba(240,212,130,${0.8 * (1 - f)})`; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(x, y, 4 + f * 26, 0, TAU); ctx.stroke(); }
    }
    ctx.restore();
  };
  X.SELF.nxnve_taiwan = 0.01;

  // ================================================================ 9장 k151 — 가격표 1/10 · GPU 넷 중 셋이 빠짐
  // it: cut(cue|초) 가격표가 줄어듦 · few(cue|초) GPU 셋이 점선으로 · gx 칩 줄 x(조각 기준) · tw th 가격표 크기 · label 가격표 글
  D.nxnve_tag = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tc = tt(info, it.cut, 1), tf = tt(info, it.few, 99), tw = it.tw || 360, th = it.th || 220, ap = Math.min(1, age / 0.6);
    const sh = E.inOutCubic(seg(age, tc, tc + 1.4)), s = M.lerp(1, 1 / Math.sqrt(10), sh), sw = Math.sin(t * 1.3) * 0.04 * (1 - sh * 0.5);
    const tag = (sc, dash, col, lab) => {
      ctx.save(); ctx.translate(0, -th * 0.5); ctx.rotate(sw); ctx.scale(sc, sc);
      chalk(ctx, 4 / sc, col, dash ? 0 : 10); if (dash) ctx.setLineDash([10 / sc, 10 / sc]);
      ctx.beginPath(); ctx.moveTo(-tw / 2 + 60, 0); ctx.lineTo(tw / 2, 0); ctx.lineTo(tw / 2, th); ctx.lineTo(-tw / 2 + 60, th); ctx.lineTo(-tw / 2, th / 2); ctx.closePath();
      if (!dash) { ctx.fillStyle = 'rgba(18,19,24,0.95)'; ctx.fill(); }
      ctx.stroke(); ctx.setLineDash([]); ctx.beginPath(); ctx.arc(-tw / 2 + 52, th / 2, 12, 0, TAU); ctx.stroke();
      if (lab) { ctx.shadowBlur = 0; txt(ctx, lab, 40, th / 2 + 22, { size: 64, color: col }); }
      ctx.restore();
    };
    ctx.save(); ctx.globalAlpha *= ap;
    chalk(ctx, 2, 'rgba(239,232,216,0.6)', 0); ctx.beginPath(); ctx.moveTo(-tw / 2, -th * 0.5 + th / 2); ctx.quadraticCurveTo(-tw / 2 - 90, -th * 0.9, -tw / 2 - 40, -th * 1.2); ctx.stroke();
    if (sh > 0) tag(1, true, 'rgba(239,232,216,0.4)', null);
    tag(s, false, sh > 0.6 ? GOLD : LIGHT, it.label || '추론 비용');
    // GPU 넷
    if (it.gx != null) {
      const fu = E.inOutSine(seg(age, tf, tf + 1.0)), ga = seg(age, 0.4, 1.2);
      for (let i = 0; i < 4; i++) {
        const x = it.gx + (i - 1.5) * 130, gone = i > 0 ? fu : 0;
        ctx.save(); if (gone > 0) ctx.setLineDash([8, 8]);
        chip(ctx, x, it.gy || 0, 100, { kind: 'gpu', a: ga * (1 - 0.6 * gone), lit: i === 0 ? fu : 0 });
        ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxnve_tag = 0.01;

  // ================================================================ 9장 k156 — 포물선이 위로 휘어 솟는 빛
  // it: w h · draw(cue|초) · dur
  D.nxnve_parab = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1100, h = it.h || 560, td = tt(info, it.draw, 0.6), dur = it.dur || 2.2;
    const ax = seg(age, 0, 0.8), p = E.inOutSine(seg(age, td, td + dur));
    const pts = []; for (let i = 0; i <= 60; i++) { const u = i / 60; pts.push([-w / 2 + u * w, h / 2 - Math.pow(u, 2.6) * h]); }
    ctx.save(); chalk(ctx, 2.4, 'rgba(239,232,216,0.55)', 0);
    drawPaths(ctx, [[[-w / 2 - 20, -h / 2 - 40], [-w / 2 - 20, h / 2 + 20], [w / 2 + 40, h / 2 + 20]]], ax);
    for (let i = 1; i <= 5; i++) { const y = h / 2 + 20 - i * (h / 5); ctx.strokeStyle = 'rgba(239,232,216,0.08)'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(-w / 2 - 20, y); ctx.lineTo(w / 2 + 40, y); ctx.stroke(); }
    goldLine(ctx, 7, 0.95); drawPaths(ctx, [pts], p); ctx.shadowBlur = 0;
    if (p > 0) {
      const hd = headAt([pts], p), pul = 0.8 + 0.2 * Math.sin(t * 4);
      glow(ctx, hd[0], hd[1], 70 * pul, 0.9); glow(ctx, hd[0], hd[1], 220, 0.18);
      const R = M.rng(5);
      for (let i = 0; i < 40; i++) { const u = ((t * 0.18 + R()) % 1) * p, q = headAt([pts], u), a = Math.sin((u / Math.max(p, 1e-3)) * Math.PI);
        ctx.fillStyle = `rgba(255,240,200,${0.8 * a})`; ctx.beginPath(); ctx.arc(q[0] + (R() - 0.5) * 8, q[1] + (R() - 0.5) * 8, 2.4, 0, TAU); ctx.fill(); }
    }
    ctx.restore();
  };
  X.SELF.nxnve_parab = 0.01;

  // ================================================================ 9장 k158 · 10장 k174 — 왕관 모양의 칩
  // it: side · near(cue|초) 작은 빛들이 다가옴 · n · jewel(cue|초) 가운데 보석이 빛남 · dim(cue|초) 흐려짐
  D.nxnve_crown = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, S = it.side || 300, ap = E.outCubic(seg(age, 0, it.fin || 1.0)), tn = tt(info, it.near, 99), tj = tt(info, it.jewel, 99), td = tt(info, it.dim, 99);
    const nu = seg(age, tn, tn + 3.5), ju = E.outCubic(seg(age, tj, tj + 0.9)), dim = 1 - 0.55 * seg(age, td, td + 0.8), pul = 0.85 + 0.15 * Math.sin(t * 2);
    ctx.save(); ctx.globalAlpha *= ap * dim;
    glow(ctx, 0, -S * 0.1, S * 1.6, 0.16 * pul);
    chip(ctx, 0, S * 0.12, S, { kind: 'plain', lit: 1 });
    const cy = -S * 0.38, pts = [[-S / 2, cy], [-S / 2, cy - S * 0.42], [-S * 0.27, cy - S * 0.18], [0, cy - S * 0.55], [S * 0.27, cy - S * 0.18], [S / 2, cy - S * 0.42], [S / 2, cy]];
    goldLine(ctx, 6, 0.95); ctx.fillStyle = 'rgba(40,32,14,0.85)'; ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.shadowBlur = 0; [[-S / 2, cy - S * 0.42], [0, cy - S * 0.55], [S / 2, cy - S * 0.42]].forEach(([x, y]) => { ctx.fillStyle = GOLD; ctx.beginPath(); ctx.arc(x, y, 9, 0, TAU); ctx.fill(); });
    // 가운데 보석
    const jy = cy - S * 0.16, jr = S * 0.09;
    ctx.fillStyle = ju > 0 ? `rgba(208,101,91,${0.6 + 0.4 * ju})` : 'rgba(120,60,55,0.7)'; ctx.beginPath(); ctx.moveTo(0, jy - jr); ctx.lineTo(jr, jy); ctx.lineTo(0, jy + jr); ctx.lineTo(-jr, jy); ctx.closePath(); ctx.fill();
    if (ju > 0) { glow(ctx, 0, jy, S * 0.7 * ju, 0.55 * ju * pul, '255,190,150'); for (let i = 0; i < 8; i++) { const a = (i / 8) * TAU + t * 0.2; ctx.strokeStyle = `rgba(255,214,170,${0.35 * ju})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(Math.cos(a) * jr * 1.6, jy + Math.sin(a) * jr * 1.6); ctx.lineTo(Math.cos(a) * jr * (2.6 + ju * 1.4), jy + Math.sin(a) * jr * (2.6 + ju * 1.4)); ctx.stroke(); } }
    ctx.restore();
    if (nu > 0) {                                                          // 다가오는 작은 빛들 (다른 칩들)
      const R = M.rng(it.seed || 33), n = it.n || 14;
      for (let i = 0; i < n; i++) {
        const a = R() * TAU, d0 = 900 + R() * 300, d1 = S * (1.15 + R() * 0.6), dl = R() * 1.6, u = E.outCubic(seg(age, tn + dl, tn + dl + 2.6)), d = M.lerp(d0, d1, u);
        const x = Math.cos(a) * d * 1.25, y = Math.sin(a) * d * 0.62, fl = 0.6 + 0.4 * Math.sin(t * (2 + R() * 3) + i);
        glow(ctx, x, y, 26, 0.75 * u * fl, R() < 0.5 ? '169,205,226' : '255,226,160');
        ctx.fillStyle = `rgba(255,248,230,${0.9 * u})`; ctx.fillRect(x - 2, y - 2, 4, 4);
      }
    }
  };
  X.SELF.nxnve_crown = 0.01;

  // ================================================================ 10장 k159 — 시간 띠 한 줄이 2006 에서 두 갈래
  // it: x0 왼쪽 끝 · line(cue|초) · split(cue|초) · L 갈래 길이 · dy 갈래 벌어짐
  D.nxnve_branch = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, x0 = it.x0 == null ? -760 : it.x0, tl = tt(info, it.line, 0.3), ts = tt(info, it.split, tl + 1.2), L = it.L || 700, dy = it.dy || 230;
    const p = E.inOutSine(seg(age, tl, tl + 1.1)), q = E.inOutSine(seg(age, ts, ts + 1.6));
    const base = [[x0, 0], [0, 0]], up = [], dn = [];
    for (let i = 0; i <= 30; i++) { const u = i / 30, x = u * L, y = -dy * E.inOutSine(Math.min(1, u * 1.6)); up.push([x, y]); dn.push([x, -y]); }
    ctx.save();
    chalk(ctx, 4, 'rgba(239,232,216,0.85)', 8); drawPaths(ctx, [base], p);
    for (let i = 0; i <= 8; i++) { const x = x0 + (i / 8) * -x0; if (x - x0 > p * -x0) break; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x, -10); ctx.lineTo(x, 10); ctx.stroke(); }
    if (p >= 1) { glow(ctx, 0, 0, 40, 0.7 * (0.8 + 0.2 * Math.sin(t * 3))); ctx.fillStyle = LIGHT; ctx.beginPath(); ctx.arc(0, 0, 7, 0, TAU); ctx.fill(); }
    if (q > 0) {
      goldLine(ctx, 6, 0.95); drawPaths(ctx, [up], q);
      ctx.strokeStyle = 'rgba(127,179,200,0.95)'; ctx.shadowColor = 'rgba(127,179,200,0.9)'; drawPaths(ctx, [dn], q); ctx.shadowBlur = 0;
      const hu = headAt([up], q), hd = headAt([dn], q);
      glow(ctx, hu[0], hu[1], 46, 0.8); glow(ctx, hd[0], hd[1], 46, 0.8, '169,205,226');
    }
    ctx.restore();
  };
  X.SELF.nxnve_branch = 0.01;

  // ================================================================ 10장 k160 — 갈림길 표지판 (GPU · 전용 칩) 앞에서 멈칫하는 빛 점
  // it: draw 길 그리는 시간 · come(cue|초) 빛 점이 걸어옴 · wait(cue|초) 멈칫(어두워짐) · la lb 표지판 글
  D.nxnve_fork = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, dr = E.inOutSine(seg(age, 0, it.draw || 1.4)), tc = tt(info, it.come, 0.8), tw = tt(info, it.wait, 99);
    ctx.save(); chalk(ctx, 4, CH, 8);
    const road = [[[-90, 380], [-40, 60]], [[90, 380], [40, 60]], [[-40, 60], [-420, -200]], [[40, 60], [-300, -260]], [[40, 60], [420, -200]], [[-40, 60], [300, -260]]];
    drawPaths(ctx, road, dr); ctx.shadowBlur = 0;
    ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.setLineDash([16, 18]); ctx.lineWidth = 2.5; drawPaths(ctx, [[[0, 370], [0, 70]], [[0, 60], [-360, -228]], [[0, 60], [360, -228]]], dr); ctx.setLineDash([]);
    const sa = seg(age, 0.6, 1.4);                                          // 표지판
    if (sa > 0) {
      ctx.save(); ctx.globalAlpha *= sa; chalk(ctx, 4, CH, 8);
      ctx.beginPath(); ctx.moveTo(0, 40); ctx.lineTo(0, -330); ctx.stroke();
      const sign = (dir, y, s, col) => {
        ctx.save(); ctx.translate(0, y); ctx.rotate(dir * -0.06);
        const w = 270, h = 74; ctx.beginPath();
        if (dir < 0) { ctx.moveTo(10, -h / 2); ctx.lineTo(-w + 30, -h / 2); ctx.lineTo(-w, 0); ctx.lineTo(-w + 30, h / 2); ctx.lineTo(10, h / 2); }
        else { ctx.moveTo(-10, -h / 2); ctx.lineTo(w - 30, -h / 2); ctx.lineTo(w, 0); ctx.lineTo(w - 30, h / 2); ctx.lineTo(-10, h / 2); }
        ctx.closePath(); ctx.fillStyle = 'rgba(18,19,24,0.95)'; ctx.fill(); chalk(ctx, 3.5, col, 8); ctx.stroke(); ctx.shadowBlur = 0;
        txt(ctx, s, dir * (w / 2), 16, { size: 46, color: col, font: 'sans', weight: 800 });
        ctx.restore();
      };
      sign(-1, -270, it.la || 'GPU', LIGHT); sign(1, -180, it.lb || '전용 칩', GOLD);
      ctx.restore();
    }
    const cu = E.outCubic(seg(age, tc, tc + 2.2)), wu = seg(age, tw, tw + 1.0);
    if (cu > 0) {                                                           // 빛 점: 걸어와 갈림길에서 멈칫, 양쪽을 번갈아 봄
      const y = M.lerp(360, 100, cu), look = cu >= 1 ? Math.sin(t * 1.6) * 26 * (1 - wu * 0.7) : 0, a = 1 - 0.55 * wu;
      glow(ctx, look, y, 60, 0.75 * a); ctx.fillStyle = `rgba(255,246,220,${a})`; ctx.beginPath(); ctx.arc(look, y, 9, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxnve_fork = 0.01;

  // ================================================================ 10장 k161 — 휴대폰 음성 검색 → 데이터센터 ×2
  // it: talk(cue|초) 소리 물결 · many(cue|초) 휴대폰이 수많이 · dbl(cue|초) 건물이 한 채 더 · bx 건물 x · px 휴대폰 x
  const dcDraw = (ctx, w, h, p, col, lit) => {                             // 분필 데이터센터 (바닥 가운데 0,0)
    chalk(ctx, 3.6, col, 8);
    drawPaths(ctx, [[[-w / 2, 0], [-w / 2, -h], [w / 2, -h], [w / 2, 0]], [[-w / 2 - 40, 0], [w / 2 + 40, 0]], [[-w / 2 + 30, -h], [-w / 2 + 30, -h - 36], [-w / 2 + 80, -h - 36], [-w / 2 + 80, -h]]], p);
    ctx.shadowBlur = 0;
    if (p >= 0.6) {
      const a = seg(p, 0.6, 1);
      for (let r = 0; r < 4; r++) { const x = -w / 2 + 30 + r * ((w - 60) / 4), rw = (w - 60) / 4 - 18;
        ctx.strokeStyle = `rgba(239,232,216,${0.55 * a})`; ctx.lineWidth = 2; ctx.strokeRect(x, -h + 26, rw, h - 46);
        for (let q = 0; q < 7; q++) { ctx.fillStyle = `rgba(${lit ? '240,212,130' : '239,232,216'},${(lit ? 0.75 : 0.35) * a})`; ctx.fillRect(x + 8, -h + 40 + q * ((h - 70) / 7), rw - 16, 4); } }
    }
  };
  D.nxnve_voice = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tk = tt(info, it.talk, 0.4), tm = tt(info, it.many, 99), tdb = tt(info, it.dbl, 99), bx = it.bx == null ? 420 : it.bx, px = it.px == null ? -520 : it.px;
    const ap = Math.min(1, age / 0.6), wv = seg(age, tk, tk + 0.6), mu = seg(age, tm, tm + 1.6), du = E.inOutCubic(seg(age, tdb, tdb + 1.4));
    ctx.save(); ctx.globalAlpha *= ap;
    // 휴대폰 하나 (마이크)
    ctx.save(); ctx.translate(px, 0); chalk(ctx, 4, CH, 8); rr(ctx, -80, -150, 160, 300, 22); ctx.fillStyle = 'rgba(16,18,24,0.95)'; ctx.fill(); ctx.stroke();
    ctx.lineWidth = 3; rr(ctx, -16, -50, 32, 62, 16); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 4, 30, 0.1, Math.PI - 0.1); ctx.moveTo(0, 34); ctx.lineTo(0, 56); ctx.moveTo(-18, 56); ctx.lineTo(18, 56); ctx.stroke();
    ctx.shadowBlur = 0;
    if (wv > 0) for (let i = 0; i < 4; i++) { const ph = ((t * 0.9 + i / 4) % 1), r = 90 + ph * 140; ctx.strokeStyle = `rgba(240,212,130,${0.7 * wv * (1 - ph)})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, -10, r, -0.7, 0.7); ctx.stroke(); }
    ctx.restore();
    // 수많은 휴대폰 (작은 빛 점 + 작은 물결) → 건물로 흐름
    if (mu > 0) {
      const R = M.rng(61), n = 70;
      for (let i = 0; i < n; i++) {
        const x = px - 220 + R() * 520, y = -330 + R() * 660, st = R() * 1.2, f = seg(age, tm + st, tm + st + 0.5); if (f <= 0) continue;
        ctx.strokeStyle = `rgba(239,232,216,${0.6 * f})`; ctx.lineWidth = 1.6; ctx.strokeRect(x - 7, y - 12, 14, 24);
        const ph = (t * 1.1 + R()) % 1; ctx.strokeStyle = `rgba(240,212,130,${0.5 * f * (1 - ph)})`; ctx.beginPath(); ctx.arc(x, y, 12 + ph * 16, -0.6, 0.6); ctx.stroke();
      }
      for (let i = 0; i < 46; i++) { const u = (t * 0.32 + i / 46) % 1, sy = -250 + ((i * 53) % 500), a = [px + 240, sy], b = [bx - 170, -120], c = [(a[0] + b[0]) / 2, Math.min(a[1], b[1]) - 60], q = quad(a, c, b, u);
        ctx.fillStyle = `rgba(255,236,190,${0.75 * mu * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(q[0], q[1], 2.6, 0, TAU); ctx.fill(); }
    }
    // 데이터센터 (원래 한 채 + 한 채 더)
    ctx.save(); ctx.translate(bx - du * 190, 200); dcDraw(ctx, 340, 300, seg(age, 0.2, 1.6), CH, mu > 0); ctx.restore();
    if (du > 0) { ctx.save(); ctx.translate(bx - 190 + du * 380, 200); ctx.globalAlpha *= Math.min(1, du * 1.5);
      if (du < 0.7) ctx.setLineDash([12, 10]); dcDraw(ctx, 340, 300, 1, du > 0.7 ? 'rgba(240,212,130,0.95)' : 'rgba(239,232,216,0.6)', du > 0.7); ctx.setLineDash([]); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxnve_voice = 0.01;

  // ================================================================ 10장 k162 — 15칸 달력 띠 (설계 → 배치)
  // it: n · cw ch · at(cue|초) · dur
  D.nxnve_months = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 15, cw = it.cw || 54, ch = it.ch || 64, gap = 8, ta = tt(info, it.at, 0.5), dur = it.dur || 2.4, W = n * cw + (n - 1) * gap;
    const dr = seg(age, 0, 0.6), f = n * seg(age, ta, ta + dur);
    ctx.save(); ctx.globalAlpha *= dr;
    for (let i = 0; i < n; i++) {
      const x = -W / 2 + i * (cw + gap), u = seg(f, i, i + 1);
      ctx.fillStyle = u > 0 ? `rgba(232,199,90,${0.25 + 0.6 * u})` : 'rgba(239,232,216,0.04)'; ctx.fillRect(x, -ch / 2, cw, ch);
      chalk(ctx, 2, u > 0 ? 'rgba(240,212,130,0.95)' : 'rgba(239,232,216,0.5)', u > 0 ? 10 : 0); ctx.strokeRect(x, -ch / 2, cw, ch); ctx.shadowBlur = 0;
      if (u >= 1 && i === n - 1) glow(ctx, x + cw / 2, 0, 90, 0.5 * (0.8 + 0.2 * Math.sin(t * 3)));
    }
    ctx.restore();
  };
  X.SELF.nxnve_months = 0.01;

  // ================================================================ 10장 k208 — 같은 동전 한 닢 → GPU 막대 · 목표 막대 ×10
  // it: coin(cue|초) · goal(cue|초) · u 막대 한 칸 높이 · bx 막대 x(왼쪽 GPU, 오른쪽 목표)
  D.nxnve_cost = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tc = tt(info, it.coin, 0.4), tg = tt(info, it.goal, 99), u = it.u || 50, bx = it.bx || [120, 420], base = it.base || 300;
    const cu = E.outCubic(seg(age, tc, tc + 0.8)), gu = E.inOutCubic(seg(age, tg, tg + 1.8));
    ctx.save();
    const coin = (x, y, a) => { ctx.save(); ctx.globalAlpha *= a; glow(ctx, x, y, 110, 0.35);
      const g = ctx.createLinearGradient(x - 70, y, x + 70, y); g.addColorStop(0, '#8a6a22'); g.addColorStop(0.45, '#f2d27a'); g.addColorStop(1, '#a07a28');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, 70, 0, TAU); ctx.fill(); ctx.strokeStyle = 'rgba(255,236,170,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(x, y, 54, 0, TAU); ctx.stroke();
      X.text(ctx, '$', x, y + 26, { font: 'serif', size: 72, color: 'rgba(90,64,20,0.95)', weight: 800 }); ctx.restore(); };
    coin(-430, base - 180 - (1 - cu) * 120, cu);
    chalk(ctx, 3, 'rgba(239,232,216,0.6)', 0); ctx.beginPath(); ctx.moveTo(-40, base); ctx.lineTo(600, base); ctx.stroke();
    if (cu > 0.5) { const p = seg(cu, 0.5, 1); ctx.strokeStyle = `rgba(239,232,216,${0.5 * p})`; ctx.setLineDash([8, 10]); ctx.beginPath(); ctx.moveTo(-340, base - 180); ctx.lineTo(-60, base - 180); ctx.stroke(); ctx.setLineDash([]); }
    // GPU 막대 (1)
    const g1 = E.outCubic(seg(age, tc + 0.4, tc + 1.2)) * u;
    ctx.fillStyle = 'rgba(239,232,216,0.8)'; ctx.fillRect(bx[0] - 50, base - g1, 100, g1);
    // 목표 막대 (×10, 점선이 솟음)
    if (gu > 0) {
      const h = gu * u * 10; ctx.save(); goldLine(ctx, 4, 0.95); ctx.setLineDash([14, 10]); ctx.strokeRect(bx[1] - 50, base - h, 100, h); ctx.setLineDash([]); ctx.shadowBlur = 0;
      for (let i = 1; i < 10; i++) { const y = base - i * u; if (y < base - h) break; ctx.strokeStyle = 'rgba(232,199,90,0.35)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(bx[1] - 50, y); ctx.lineTo(bx[1] + 50, y); ctx.stroke(); }
      glow(ctx, bx[1], base - h, 70, 0.6 * (0.8 + 0.2 * Math.sin(t * 3))); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnve_cost = 0.01;

  // ================================================================ 10장 k163·164 — CPU·GPU 막대 1 ↔ TPU 막대 15~30 (추론)
  // it: H 30배 높이 · grow(cue|초) · ghost(cue|초) 점선 '학습' 빈 막대 · only 'ghost' 면 빈 막대만(같은 장면 뒤 비트) · bw 막대 폭 · la lb lc 막대 아래 글
  D.nxnve_bars = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, H = it.H || 600, tg = tt(info, it.grow, 0.6), th = tt(info, it.ghost, 99), bw = it.bw || 120, u = H / 30;
    const ax = seg(age, 0, 0.7), g = E.outCubic(seg(age, tg, tg + 1.8)), gh = seg(age, th, th + 0.9);
    ctx.save();
    if (it.only !== 'ghost') {
    chalk(ctx, 3, 'rgba(239,232,216,0.65)', 0); drawPaths(ctx, [[[-360, 0], [360, 0]]], ax);
    ctx.fillStyle = 'rgba(239,232,216,0.82)'; const h1 = u * Math.min(1, g * 3); ctx.fillRect(-200 - bw / 2, -h1, bw, h1);
    const h15 = u * 15 * g, h30 = u * 30 * g;
    const gr = ctx.createLinearGradient(0, -h15, 0, -h30); gr.addColorStop(0, 'rgba(232,199,90,0.7)'); gr.addColorStop(1, 'rgba(232,199,90,0.05)');
    ctx.fillStyle = gr; ctx.fillRect(140 - bw / 2, -h30, bw, h30 - h15);
    ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(255,212,130,0.8)'; ctx.fillStyle = 'rgba(232,199,90,0.95)'; ctx.fillRect(140 - bw / 2, -h15, bw, h15); ctx.shadowBlur = 0;
    if (g > 0.6) { ctx.strokeStyle = 'rgba(232,199,90,0.8)'; ctx.setLineDash([8, 8]); ctx.lineWidth = 2.5; ctx.strokeRect(140 - bw / 2, -h30, bw, h30 - h15); ctx.setLineDash([]); }
    txt(ctx, it.la || 'CPU·GPU', -200, 56, { size: 40, color: LIGHT });
    txt(ctx, it.lb || 'TPU', 140, 56, { size: 44, color: GOLD });
    }
    if (gh > 0) {
      chalk(ctx, 3, 'rgba(239,232,216,0.65)', 0); drawPaths(ctx, [[[360, 0], [540, 0]]], gh); ctx.shadowBlur = 0;
      ctx.save(); ctx.globalAlpha *= gh; ctx.strokeStyle = 'rgba(239,232,216,0.6)'; ctx.lineWidth = 3; ctx.setLineDash([10, 10]); ctx.strokeRect(440 - bw / 2, -u * 10, bw, u * 10); ctx.setLineDash([]);
      txt(ctx, '?', 440, -u * 5 + 22, { size: 70, color: 'rgba(239,232,216,0.7)', font: 'serif' }); txt(ctx, it.lc || '학습', 440, 56, { size: 40, color: GRAYT });
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnve_bars = 0.01;

  // ================================================================ 10장 k165·177 — 만능 열쇠 꾸러미 ↔ 자물쇠와 꼭 맞는 열쇠 · up 에 가운데 판 위로
  // it: lx rx 두 무리 x · fit(cue|초) 열쇠가 꽂혀 돎 · pre(이미 꽂힘) · up(cue|초) 가운데 판 위로 함께 오름 · py 판 y
  const keyShape = (ctx, L, bits, col, lw) => {                          // 열쇠 (머리 원 + 몸 + 이빨) (0,0) = 머리 가운데, 몸은 +y 방향
    chalk(ctx, lw || 3.4, col, 8); ctx.fillStyle = 'rgba(18,19,24,0.95)';
    ctx.beginPath(); ctx.arc(0, 0, L * 0.2, 0, TAU); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, L * 0.07, 0, TAU); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, L * 0.2); ctx.lineTo(0, L); ctx.stroke();
    ctx.beginPath(); bits.forEach((b, i) => { const y = L * (0.62 + i * 0.12); ctx.moveTo(0, y); ctx.lineTo(L * 0.1 + b * L * 0.14, y); ctx.lineTo(L * 0.1 + b * L * 0.14, y + L * 0.07); ctx.lineTo(0, y + L * 0.07); }); ctx.stroke();
  };
  D.nxnve_keys = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, lx = it.lx == null ? -470 : it.lx, rx = it.rx == null ? 470 : it.rx, tf = tt(info, it.fit, 1.5), tu = tt(info, it.up, 99), py = it.py == null ? 250 : it.py;
    const ap = Math.min(1, age / 0.7), fu = it.pre ? 1 : E.inOutCubic(seg(age, tf, tf + 1.2)), turn = it.pre ? 1 : E.inOutSine(seg(age, tf + 1.2, tf + 1.9)), up = E.inOutCubic(seg(age, tu, tu + 2.0));
    const pa = E.outCubic(seg(age, tu - 0.2, tu + 0.8));
    ctx.save(); ctx.globalAlpha *= ap;
    if (pa > 0) {                                                            // 가운데 빛나는 판
      ctx.save(); ctx.globalAlpha *= pa; ctx.translate(0, py);
      glow(ctx, 0, 0, 520, 0.18); ctx.fillStyle = 'rgba(40,34,20,0.85)'; ctx.beginPath(); ctx.ellipse(0, 0, 520, 70, 0, 0, TAU); ctx.fill();
      goldLine(ctx, 4, 0.9); ctx.beginPath(); ctx.ellipse(0, 0, 520, 70, 0, 0, TAU); ctx.stroke(); ctx.shadowBlur = 0;
      for (let i = -3; i <= 3; i++) { ctx.strokeStyle = 'rgba(232,199,90,0.25)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(i * 140, -60 * Math.sqrt(1 - (i * 140 / 520) ** 2)); ctx.lineTo(i * 140, 60 * Math.sqrt(1 - (i * 140 / 520) ** 2)); ctx.stroke(); }
      ctx.restore();
    }
    // 왼쪽: 만능 열쇠 꾸러미 (흔들림)
    const L0 = [M.lerp(lx, -240, up), M.lerp(-60, py - 260, up)];
    ctx.save(); ctx.translate(L0[0], L0[1]);
    chalk(ctx, 4, CH, 8); ctx.beginPath(); ctx.arc(0, -120, 70, 0, TAU); ctx.stroke();
    const bitsL = [[1, 0.3, 0.7], [0.5, 1, 0.2], [0.8, 0.8, 0.4], [0.2, 0.6, 1], [1, 0.1, 0.5], [0.4, 0.9, 0.9], [0.7, 0.3, 0.1]];
    bitsL.forEach((b, i) => { const a = -1.1 + i * 0.37 + Math.sin(t * 1.8 + i) * 0.06; ctx.save(); ctx.translate(Math.cos(a + Math.PI / 2) * 70, -120 + Math.sin(a + Math.PI / 2) * 70); ctx.rotate(a); keyShape(ctx, 170, b, i === 3 ? GOLD : CH, 3); ctx.restore(); });
    ctx.restore();
    // 오른쪽: 자물쇠 + 꼭 맞는 열쇠
    const R0 = [M.lerp(rx, 240, up), M.lerp(-40, py - 230, up)];
    ctx.save(); ctx.translate(R0[0], R0[1]);
    const open = turn * 40, lc = turn > 0.5 ? GOLD : CH;
    chalk(ctx, 5, lc, turn > 0.5 ? 16 : 8); ctx.beginPath(); ctx.moveTo(-70, -60); ctx.lineTo(-70, -130 - open); ctx.arc(0, -130 - open, 70, Math.PI, 0); ctx.lineTo(70, -60 - (open > 0 ? open : 0)); ctx.stroke();
    ctx.fillStyle = 'rgba(18,19,24,0.97)'; rr(ctx, -110, -70, 220, 190, 18); ctx.fill(); chalk(ctx, 4.5, lc, 8); ctx.stroke();
    ctx.beginPath(); ctx.arc(0, 10, 16, 0, TAU); ctx.moveTo(0, 26); ctx.lineTo(0, 60); ctx.stroke();
    const kx = M.lerp(330, 150, fu);                                         // 열쇠: 오른쪽에서 와서 꽂히고 돎
    ctx.save(); ctx.translate(kx, 10); ctx.rotate(-Math.PI / 2 + turn * 0.0); ctx.scale(1, 1 - 0.85 * Math.sin(turn * Math.PI / 2) * 0.0);
    ctx.rotate(0); keyShape(ctx, 150, [0.6, 1, 0.3], fu >= 1 ? GOLD : CH, 3.4); ctx.restore();
    if (turn > 0) glow(ctx, 0, 10, 160 * turn, 0.35 * turn);
    ctx.restore();
    ctx.restore();
  };
  X.SELF.nxnve_keys = 0.01;

  // ================================================================ 10장 k166 — TPU 세대 계단 1 → 8, 마지막 칸 두 갈래 · 9,600 점 묶음
  // it: sw sh 칸 폭·높이 · draw · split(cue|초) · pod(cue|초) · px 점 묶음 x(조각 기준) · cols rows
  D.nxnve_steps = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, sw = it.sw || 88, sh = it.sh || 58, dr = it.draw || 2.2, ts = tt(info, it.split, 99), tp = tt(info, it.pod, 99), px = it.px == null ? 560 : it.px;
    const su = E.inOutCubic(seg(age, ts, ts + 1.2));
    ctx.save();
    for (let i = 0; i < 8; i++) {
      const f = E.outCubic(seg(age, (i / 8) * dr, (i / 8) * dr + 0.45)); if (f <= 0) break;
      const x = -4 * sw + i * sw, h = (i + 1) * sh, last = i === 7;
      ctx.save(); ctx.globalAlpha *= f;
      if (last && su > 0) {                                                   // 마지막 칸 → 두 갈래 (8t 학습 · 8i 추론)
        const off = su * 34;
        ctx.fillStyle = 'rgba(232,199,90,0.85)'; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(255,212,130,0.8)'; ctx.fillRect(x - off * 0.4, -h - off, sw * 0.48, h);
        ctx.fillStyle = 'rgba(127,179,200,0.85)'; ctx.shadowColor = 'rgba(127,179,200,0.8)'; ctx.fillRect(x + sw * 0.52 + off * 0.4, -h + off * 0.2, sw * 0.48, h - off * 0.2); ctx.shadowBlur = 0;
        txt(ctx, '8t', x + sw * 0.24 - off * 0.4, -h - off - 18, { size: 36, color: GOLD, font: 'sans', weight: 800, alpha: su });
        txt(ctx, '8i', x + sw * 0.76 + off * 0.4, -h + off * 0.2 - 18, { size: 36, color: TEAL, font: 'sans', weight: 800, alpha: su });
      } else {
        ctx.fillStyle = `rgba(232,199,90,${0.15 + 0.08 * i})`; ctx.fillRect(x, -h * f, sw - 6, h * f);
        chalk(ctx, 2.4, `rgba(240,212,130,${0.5 + 0.06 * i})`, 6); ctx.strokeRect(x, -h * f, sw - 6, h * f); ctx.shadowBlur = 0;
      }
      txt(ctx, String(i + 1), x + sw / 2 - 3, 46, { size: 38, color: i === 7 ? GOLD : GRAYT, font: 'sans', weight: 700 });
      ctx.restore();
    }
    chalk(ctx, 2.4, 'rgba(239,232,216,0.5)', 0); ctx.beginPath(); ctx.moveTo(-4 * sw - 30, 0); ctx.lineTo(4 * sw + 30, 0); ctx.stroke();
    const pu = seg(age, tp, tp + 2.0);
    if (pu > 0) {                                                             // 9,600 점 (120 × 80)
      const cols = it.cols || 120, rows = it.rows || 80, gp = it.gp || 4.6, W = cols * gp, Hh = rows * gp, n = cols * rows, on = n * E.inOutSine(pu);
      ctx.save(); ctx.translate(px - W / 2, -Hh - 10);
      for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
        const idx = c * rows + r; if (idx > on) continue;
        const tw = 0.6 + 0.4 * Math.sin(t * 2 + c * 0.3 + r * 0.2);
        ctx.fillStyle = `rgba(240,212,130,${0.55 * tw + 0.2})`; ctx.fillRect(c * gp, r * gp, 2.6, 2.6);
      }
      chalk(ctx, 2, 'rgba(239,232,216,0.55)', 0); ctx.strokeRect(-8, -8, W + 14, Hh + 14);
      if (pu >= 1) glow(ctx, W / 2, Hh / 2, W * 0.7, 0.12);
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnve_steps = 0.01;

  // ================================================================ 10장 k168 — 하루 종가 꺾은선 + 붉은 하루
  // it: v [종가…] · hi 강조할 칸 번호 · at(cue|초) 강조 · w h · lo hi2 세로 범위 · draw
  D.nxnve_stock = (ctx, it, k, age, info) => {
    const v = it.v || [], n = v.length, w = it.w || 760, h = it.h || 360, lo = it.lo || Math.min(...v) * 0.98, hi2 = it.hi2 || Math.max(...v) * 1.01, ta = tt(info, it.at, 1.2);
    const p = E.inOutSine(seg(age, 0, it.draw || 1.6)), hu = seg(age, ta, ta + 0.7), t = info ? info.t : age;
    const P = (i, val) => [-w / 2 + (i / (n - 1)) * w, h / 2 - ((val - lo) / (hi2 - lo)) * h];
    ctx.save(); chalk(ctx, 2, 'rgba(239,232,216,0.45)', 0); ctx.beginPath(); ctx.moveTo(-w / 2, h / 2 + 10); ctx.lineTo(w / 2, h / 2 + 10); ctx.stroke();
    const pts = v.map((val, i) => P(i, val)), hiI = it.hi == null ? -1 : it.hi;
    if (p > 0) {                                                          // 꺾은선 아래 옅은 면 (그려진 만큼)
      const nn = Math.max(1, Math.floor(p * (n - 1))), g = ctx.createLinearGradient(0, -h / 2, 0, h / 2 + 10);
      g.addColorStop(0, 'rgba(239,232,216,0.16)'); g.addColorStop(1, 'rgba(239,232,216,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(pts[0][0], h / 2 + 10); for (let i = 0; i <= nn; i++) ctx.lineTo(pts[i][0], pts[i][1]); ctx.lineTo(pts[nn][0], h / 2 + 10); ctx.closePath(); ctx.fill();
    }
    chalk(ctx, 4, 'rgba(239,232,216,0.85)', 6); drawPaths(ctx, [hiI > 0 ? pts.slice(0, hiI) : pts], p);
    if (hiI > 0 && p >= 1) {
      chalk(ctx, 4, 'rgba(239,232,216,0.85)', 6); drawPaths(ctx, [pts.slice(hiI)], seg(age, ta + 0.5, ta + 1.4));
      const a = pts[hiI - 1], b = pts[hiI];
      ctx.strokeStyle = RED; ctx.lineWidth = 7; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(208,101,91,0.9)'; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(M.lerp(a[0], b[0], hu), M.lerp(a[1], b[1], hu)); ctx.stroke(); ctx.shadowBlur = 0;
      if (hu > 0) { glow(ctx, b[0], b[1], 60, 0.6 * hu * (0.8 + 0.2 * Math.sin(t * 4)), '208,101,91'); ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(b[0], b[1], 9 * hu, 0, TAU); ctx.fill();
        ctx.strokeStyle = `rgba(208,101,91,${0.6 * hu})`; ctx.lineWidth = 2; ctx.setLineDash([6, 8]); ctx.beginPath(); ctx.moveTo(b[0], b[1] + 14); ctx.lineTo(b[0], h / 2 + 10); ctx.stroke(); ctx.setLineDash([]); }
    }
    ctx.restore();
  };
  X.SELF.nxnve_stock = 0.01;

  // 게시물 모양 카드 (글만, 상표 그림 없음). it: w h · name · lines [글…] · foot · fin
  D.nxnve_post = (ctx, it, k, age, info) => {
    const w = it.w || 720, h = it.h || 300, a = E.outCubic(seg(age, 0, it.fin || 0.7)); if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(0, (1 - a) * 24);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.fillStyle = 'rgba(22,24,30,0.97)'; rr(ctx, -w / 2, -h / 2, w, h, 22); ctx.fill(); ctx.restore();
    ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 2; rr(ctx, -w / 2, -h / 2, w, h, 22); ctx.stroke();
    ctx.fillStyle = 'rgba(239,232,216,0.15)'; ctx.beginPath(); ctx.arc(-w / 2 + 58, -h / 2 + 58, 28, 0, TAU); ctx.fill();
    X.text(ctx, it.name || '', -w / 2 + 104, -h / 2 + 68, { font: 'sans', size: 30, weight: 800, color: LIGHT, align: 'left' });
    (it.lines || []).forEach((s, i) => X.text(ctx, s, -w / 2 + 40, -h / 2 + 140 + i * 50, { font: 'sans', size: it.fs || 38, weight: 600, color: '#e8e4da', align: 'left' }));
    if (it.foot) X.text(ctx, it.foot, -w / 2 + 40, h / 2 - 30, { font: 'sans', size: 24, weight: 500, color: GRAYT, align: 'left' });
    ctx.restore();
  };
  X.SELF.nxnve_post = 0.01;

  // ================================================================ 10장 k170 — 칩 + 고추 모양 이름표
  // it: side · tag(cue|초) 이름표가 매달림 · label
  D.nxnve_pepper = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, S = it.side || 300, ap = E.outCubic(seg(age, 0, 0.8)), tg = tt(info, it.tag, 1), tu = E.outCubic(seg(age, tg, tg + 0.9));
    ctx.save(); ctx.globalAlpha *= ap;
    chip(ctx, 0, 0, S, { kind: 'cpu', lit: tu * 0.7 });
    if (tu > 0) {
      const sw = Math.sin(t * 1.5) * 0.08 * (0.6 + 0.4 * (1 - tu)), ax = S / 2 + 6, ay = -S / 2 + 30;
      ctx.save(); ctx.translate(ax, ay); ctx.rotate(-0.55 + sw);
      chalk(ctx, 2.2, 'rgba(239,232,216,0.7)', 0); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, 70 * tu); ctx.stroke();
      ctx.translate(0, 70 * tu); ctx.rotate(0.35);
      const P = [[0, 0], [40, 30], [70, 90], [72, 170], [52, 250], [20, 300], [5, 320], [-2, 290], [-14, 220], [-26, 140], [-30, 60], [-20, 18], [0, 0]];
      ctx.fillStyle = 'rgba(70,32,30,0.9)'; ctx.beginPath(); P.forEach(([x, y], i) => (i ? ctx.lineTo(x * 0.8, y * 0.8 + 30) : ctx.moveTo(x * 0.8, y * 0.8 + 30))); ctx.closePath(); ctx.fill();
      chalk(ctx, 3.5, RED, 12); ctx.stroke();
      chalk(ctx, 3.2, CH, 6); ctx.beginPath(); ctx.moveTo(0, 30); ctx.quadraticCurveTo(-6, 10, 10, -4); ctx.stroke();       // 꼭지
      ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(255,214,190,0.4)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(16, 70); ctx.quadraticCurveTo(30, 140, 18, 200); ctx.stroke();
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnve_pepper = 0.01;

  // ================================================================ 10장 k171 — 상자 하나의 네 소켓에 모양이 다른 칩 넷
  // it: w h · drops [[cue|초, kind, wr, hr, 이름]] · lit(cue|초) 상자가 빛남
  D.nxnve_box = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1180, h = it.h || 300, ds = it.drops || [], ap = seg(age, 0, 0.8), n = ds.length;
    ctx.save(); ctx.globalAlpha *= ap;
    ctx.fillStyle = 'rgba(18,19,24,0.9)'; rr(ctx, -w / 2, -h / 2, w, h, 20); ctx.fill(); chalk(ctx, 4, CH, 8); ctx.stroke(); ctx.shadowBlur = 0;
    ds.forEach(([c, kd, wr, hr, name], i) => {
      const x = -w / 2 + (i + 0.5) * (w / n), tc = tt(info, c, 1 + i * 0.6), f = seg(age, tc, tc + 0.7), e = E.outCubic(f);
      ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.setLineDash([8, 8]); ctx.lineWidth = 2; ctx.strokeRect(x - 95, -95, 190, 190); ctx.setLineDash([]);
      if (f <= 0) return;
      chip(ctx, x, M.lerp(-420, 0, e), 130, { kind: kd, wr, hr, lit: seg(age, tc + 0.6, tc + 1.2) * (i === 0 ? 1 : 0.6), a: Math.min(1, f * 2) });
      if (f >= 1) { const g = seg(age, tc + 0.7, tc + 1.2); glow(ctx, x, 0, 120, 0.3 * g * (1 - seg(age, tc + 1.2, tc + 2.2) * 0.6)); }
      txt(ctx, name, x, h / 2 + 70, { size: 44, color: i === 0 ? GOLD : LIGHT, alpha: seg(age, tc + 0.4, tc + 0.9) });
    });
    ctx.restore();
  };
  X.SELF.nxnve_box = 0.01;

  // ================================================================ 10장 k173 — 구름 여럿이 빛나는 판 하나 위로
  // it: drop(cue|초) · n · one(cue|초) 판이 환해짐 · W 판 반폭
  const cloud = (ctx, x, y, s, col) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = 'rgba(18,19,24,0.94)';
    ctx.beginPath(); ctx.moveTo(-80, 30); ctx.arc(-50, 0, 34, Math.PI * 0.6, Math.PI * 1.55); ctx.arc(-6, -22, 44, Math.PI * 1.1, Math.PI * 1.95); ctx.arc(48, -2, 34, Math.PI * 1.4, Math.PI * 0.35); ctx.lineTo(-80, 30); ctx.closePath();
    ctx.fill(); chalk(ctx, 3.5 / s, col, 8); ctx.stroke(); ctx.restore();
  };
  D.nxnve_clouds = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, td = tt(info, it.drop, 0.5), to = tt(info, it.one, 99), n = it.n || 5, W = it.W || 560, ap = seg(age, 0, 0.8), ou = seg(age, to, to + 1.0);
    ctx.save(); ctx.globalAlpha *= ap;
    glow(ctx, 0, 0, W * 1.1, 0.12 + 0.2 * ou); ctx.fillStyle = 'rgba(38,33,22,0.85)'; ctx.beginPath(); ctx.ellipse(0, 0, W, 80, 0, 0, TAU); ctx.fill();
    goldLine(ctx, 4, 0.6 + 0.4 * ou); ctx.beginPath(); ctx.ellipse(0, 0, W, 80, 0, 0, TAU); ctx.stroke(); ctx.shadowBlur = 0;
    for (let i = 0; i < 18; i++) { const a = (i / 18) * TAU + t * 0.15, x = Math.cos(a) * W * 0.8, y = Math.sin(a) * 56; ctx.fillStyle = `rgba(240,212,130,${0.35 + 0.4 * ou})`; ctx.beginPath(); ctx.arc(x, y, 3, 0, TAU); ctx.fill(); }
    const spots = [[-360, -10], [-170, -40], [20, -8], [200, -42], [370, -12], [-80, 30], [120, 30]];
    for (let i = 0; i < n; i++) {
      const st = td + i * 0.32, f = E.outCubic(seg(age, st, st + 0.9)); if (f <= 0) continue;
      const [x, y] = spots[i % spots.length], yy = M.lerp(y - 520, y - 70, f) + Math.sin(t * 1.2 + i) * 4 * f;
      cloud(ctx, x, yy, 0.95, ou > 0 ? `rgba(${M.lerp(239, 240, ou)},${M.lerp(232, 212, ou)},${M.lerp(216, 130, ou)},0.95)` : CH);
      if (f >= 1) { ctx.strokeStyle = `rgba(240,212,130,${0.25 + 0.4 * ou})`; ctx.lineWidth = 2; ctx.setLineDash([4, 8]); ctx.beginPath(); ctx.moveTo(x, yy + 30); ctx.lineTo(x, y); ctx.stroke(); ctx.setLineDash([]); }
    }
    ctx.restore();
  };
  X.SELF.nxnve_clouds = 0.01;

  // ================================================================ 10장 k174 — 사람 점이 가운데서 화면 가득 번짐
  // it: at(cue|초) · dur · n · W H · cx cy 번지는 곳(조각 기준)
  D.nxnve_crowd = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.at, 0.3), dur = it.dur || 2.6, n = it.n || 2600, W = it.W || 1800, H = it.H || 860, cx = it.cx || 0, cy = it.cy || 0;
    const R = M.rng(it.seed || 77), r = E.outCubic(seg(age, ta, ta + dur)) * Math.hypot(W, H) * 0.55;
    ctx.save();
    for (let i = 0; i < n; i++) {
      const x = (R() - 0.5) * W, y = (R() - 0.5) * H, d = Math.hypot((x - cx) * 0.8, y - cy), sz = 1.6 + R() * 1.6, ph = R() * TAU;
      if (d > r) continue;
      const edge = seg(r - d, 0, 80), tw = 0.55 + 0.45 * Math.sin(t * 1.4 + ph);
      ctx.fillStyle = R() < 0.12 ? `rgba(240,212,130,${0.8 * edge * tw})` : `rgba(239,232,216,${0.55 * edge * tw})`;
      ctx.beginPath(); ctx.arc(x, y, sz, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxnve_crowd = 0.01;

  // 분필 사람 줄. it: n · gap · lit(cue|초) · k 금빛이 되는 수 · ht 키
  D.nxnve_people = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 20, gap = it.gap || 62, tl = tt(info, it.lit, 99), kk = it.k || 11, ht = it.ht || 90, ap = seg(age, 0, 0.8);
    ctx.save(); ctx.globalAlpha *= ap;
    for (let i = 0; i < n; i++) {
      const x = (i - (n - 1) / 2) * gap, g = seg(age, tl + i * 0.08, tl + i * 0.08 + 0.4) * (i < kk ? 1 : 0), col = g > 0.5 ? GOLD : CH;
      if (g > 0) glow(ctx, x, -ht * 0.55, 46, 0.3 * g);
      chalk(ctx, 3, col, g > 0.5 ? 12 : 4); ctx.beginPath(); ctx.arc(x, -ht + 12, 12, 0, TAU); ctx.moveTo(x, -ht + 24); ctx.lineTo(x, -ht * 0.35); ctx.moveTo(x - 16, -ht * 0.62); ctx.lineTo(x + 16, -ht * 0.62);
      ctx.moveTo(x, -ht * 0.35); ctx.lineTo(x - 12, 0); ctx.moveTo(x, -ht * 0.35); ctx.lineTo(x + 12, 0); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.nxnve_people = 0.01;

  // ================================================================ 10장 k152 — 두 회사 건물 사이로 열쇠(라이선스)와 사람 몇만 건너감
  // it: dx 건물 사이 반거리 · key(cue|초) · ppl(cue|초) · np 사람 수 · stay(cue|초) 오른쪽 건물은 그대로 빛남(회사는 사지 않음)
  const bldg = (ctx, x, w, h, col, p) => {
    chalk(ctx, 3.6, col, 8);
    drawPaths(ctx, [[[x - w / 2, 0], [x - w / 2, -h], [x + w / 2, -h], [x + w / 2, 0]], [[x - w / 2 - 30, 0], [x + w / 2 + 30, 0]]], p);
    ctx.shadowBlur = 0; if (p < 1) return;
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { ctx.strokeStyle = 'rgba(239,232,216,0.4)'; ctx.lineWidth = 2; ctx.strokeRect(x - w / 2 + 28 + c * ((w - 56) / 3), -h + 30 + r * ((h - 90) / 4), (w - 56) / 3 - 18, (h - 90) / 4 - 22); }
    ctx.strokeStyle = 'rgba(239,232,216,0.6)'; ctx.strokeRect(x - 24, -56, 48, 56);
  };
  D.nxnve_deal = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, dx = it.dx || 520, tk = tt(info, it.key, 1), tp = tt(info, it.ppl, 99), np = it.np || 4, ts = tt(info, it.stay, 99);
    const p = E.inOutSine(seg(age, 0, 1.4)), su = seg(age, ts, ts + 0.8);
    ctx.save();
    bldg(ctx, -dx, 300, 380, CH, p); bldg(ctx, dx, 260, 330, su > 0 ? `rgba(239,232,216,${0.92})` : CH, p);
    if (su > 0) glow(ctx, dx, -170, 260, 0.14 * su);
    chalk(ctx, 2.4, 'rgba(239,232,216,0.35)', 0); ctx.setLineDash([10, 12]); ctx.beginPath(); ctx.moveTo(dx - 160, -40); ctx.quadraticCurveTo(0, -180, -dx + 180, -40); ctx.stroke(); ctx.setLineDash([]);
    const A = [dx - 160, -40], Cc = [0, -180], B = [-dx + 180, -40];
    const ku = E.inOutSine(seg(age, tk, tk + 2.0));                             // 열쇠 (금빛)
    if (ku > 0) { const q = quad(A, Cc, B, ku); glow(ctx, q[0], q[1] - 20, 70, 0.5); ctx.save(); ctx.translate(q[0], q[1] - 20); ctx.rotate(-Math.PI / 2 + Math.sin(t * 3) * 0.1); keyShape(ctx, 110, [0.6, 1, 0.3], GOLD, 3.4); ctx.restore(); }
    for (let i = 0; i < np; i++) {                                              // 사람 몇 명 (분필)
      const st = tp + i * 0.45, u = E.inOutSine(seg(age, st, st + 2.4)); if (u <= 0) continue;
      const q = quad([A[0], 0], [0, -60], [B[0], 0], u), bob = Math.abs(Math.sin(u * 30)) * 6;
      ctx.save(); ctx.translate(q[0], q[1] - bob); chalk(ctx, 3, CH, 6);
      ctx.beginPath(); ctx.arc(0, -64, 10, 0, TAU); ctx.moveTo(0, -54); ctx.lineTo(0, -24); ctx.moveTo(-12, -44); ctx.lineTo(12, -40); ctx.moveTo(0, -24); ctx.lineTo(-10 + Math.sin(u * 30) * 6, 0); ctx.moveTo(0, -24); ctx.lineTo(10 - Math.sin(u * 30) * 6, 0); ctx.stroke(); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnve_deal = 0.01;

  // ================================================================ 10장 k154 — 칩 단면: GPU(메모리 칩 밖) ↔ 그록(메모리가 계산 칸 바로 옆)
  // it: mem(cue|초) 그록 칩 안 메모리 칸이 켜짐 · ask(cue|초) 질문 쪽지 → 답 · gx 왼쪽 그림 x · qx 오른쪽 그림 x
  D.nxnve_sram = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tm = tt(info, it.mem, 1), ta = tt(info, it.ask, 99), gx = it.gx == null ? -470 : it.gx, qx = it.qx == null ? 420 : it.qx;
    const ap = seg(age, 0, 0.8), mu = seg(age, tm, tm + 1.0), au = seg(age, ta, ta + 1.6);
    ctx.save(); ctx.globalAlpha *= ap;
    // 왼쪽: GPU 칩 + 칩 밖 메모리, 긴 길
    chip(ctx, gx, 0, 220, { kind: 'plain' });
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => { const mx = gx + sx * 230, my = sy * 120; ctx.fillStyle = 'rgba(239,232,216,0.12)'; ctx.fillRect(mx - 40, my - 50, 80, 100); chalk(ctx, 2.4, 'rgba(239,232,216,0.7)', 0); ctx.strokeRect(mx - 40, my - 50, 80, 100);
      for (let q = 0; q < 5; q++) { ctx.beginPath(); ctx.moveTo(mx - 30, my - 38 + q * 20); ctx.lineTo(mx + 30, my - 38 + q * 20); ctx.stroke(); }
      for (let q = 0; q < 6; q++) { const u = ((t * 0.5 + q / 6 + sx * 0.1) % 1); const x0 = mx - sx * 40, x1 = gx + sx * 110, px = M.lerp(x0, x1, u), py = M.lerp(my, sy * 40, u); ctx.fillStyle = `rgba(239,232,216,${0.6 * Math.sin(u * Math.PI)})`; ctx.fillRect(px - 2, py - 2, 4, 4); } });
    // 오른쪽: 그록 칩 — 계산 칸(금빛)과 메모리 칸(청록)이 번갈아 한 칩 안에
    const W = 420, H = 300;
    ctx.fillStyle = 'rgba(16,18,24,0.95)'; rr(ctx, qx - W / 2, -H / 2, W, H, 12); ctx.fill(); chalk(ctx, 4, CH, 8); ctx.stroke(); ctx.shadowBlur = 0;
    for (let r = 0; r < 4; r++) for (let c = 0; c < 6; c++) {
      const x = qx - W / 2 + 22 + c * 64, y = -H / 2 + 22 + r * 66, mem = (c + r) % 2 === 1, lit = mem ? mu : 1;
      ctx.fillStyle = mem ? `rgba(127,179,200,${0.12 + 0.6 * lit * (0.8 + 0.2 * Math.sin(t * 3 + c + r))})` : 'rgba(232,199,90,0.55)'; ctx.fillRect(x, y, 52, 54);
      ctx.strokeStyle = mem ? `rgba(169,205,226,${0.3 + 0.6 * lit})` : 'rgba(240,212,130,0.9)'; ctx.lineWidth = 1.6; ctx.strokeRect(x, y, 52, 54);
    }
    if (au > 0) {                                                               // 질문 쪽지 → 짧은 화살표 → 답
      const qa = seg(au, 0, 0.3), aa = seg(au, 0.55, 0.9), y0 = H / 2 + 110;
      ctx.save(); ctx.globalAlpha *= qa; chalk(ctx, 3, CH, 6); rr(ctx, qx - 250, y0 - 36, 150, 72, 10); ctx.stroke(); ctx.shadowBlur = 0; txt(ctx, '질문', qx - 175, y0 + 14, { size: 40 }); ctx.restore();
      const ar = seg(au, 0.25, 0.55); goldLine(ctx, 5, 0.95); ctx.beginPath(); ctx.moveTo(qx - 85, y0); ctx.lineTo(qx - 85 + ar * 150, y0); ctx.stroke();
      if (ar >= 1) { ctx.beginPath(); ctx.moveTo(qx + 45, y0 - 14); ctx.lineTo(qx + 65, y0); ctx.lineTo(qx + 45, y0 + 14); ctx.stroke(); } ctx.shadowBlur = 0;
      ctx.save(); ctx.globalAlpha *= aa; goldLine(ctx, 3, 0.95); rr(ctx, qx + 85, y0 - 36, 150, 72, 10); ctx.stroke(); ctx.shadowBlur = 0; txt(ctx, '답', qx + 160, y0 + 14, { size: 42, color: GOLD }); glow(ctx, qx + 160, y0, 90, 0.35 * aa); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnve_sram = 0.01;

  // ================================================================ 10장 k212 — 3장의 화가들: 깎은 붓(TPU) · 물감을 손에 쥔 화가(그록) → 그록 쪽이 엔비디아 작업실 문 안으로
  // it: a(cue|초) 왼쪽 화가 · b(cue|초) 오른쪽 화가 · door(cue|초) 작업실 문이 열림 · walk(cue|초) 오른쪽 화가가 문 안으로 · ax bx dx 자리
  const painter = (ctx, x, y, s, col, step) => {                          // 분필 사람 (3장 담당 b 의 figure 와 같은 비율: 머리 원 · 몸 · 다리 · 팔), (x,y) 발 · 키 = 230
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); chalk(ctx, 4 / s, col, 8);
    const h = 230, r = h * 0.11, sw = Math.sin(step) * 0.35;
    ctx.beginPath(); ctx.arc(0, -h + r, r, 0, TAU); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, -h + 2 * r); ctx.lineTo(0, -h * 0.42); ctx.moveTo(0, -h * 0.42); ctx.lineTo(-h * 0.13 * Math.cos(sw) - 4, 0); ctx.moveTo(0, -h * 0.42); ctx.lineTo(h * 0.13 * Math.cos(-sw) + 4, 0);
    const sy = -h + 2.9 * r; ctx.moveTo(0, sy); ctx.lineTo(-h * 0.18, sy + h * 0.2); ctx.stroke();
    ctx.restore();
  };
  D.nxnve_painter = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.a, 0.6), tb = tt(info, it.b, 2), td = tt(info, it.door, 99), tw = tt(info, it.walk, 99);
    const ax = it.ax == null ? -560 : it.ax, bx = it.bx == null ? -60 : it.bx, dx = it.dx == null ? 560 : it.dx;
    const au = seg(age, ta, ta + 0.9), bu = seg(age, tb, tb + 0.9), du = E.inOutSine(seg(age, td, td + 1.2)), wu = E.inOutSine(seg(age, tw, tw + 2.6));
    ctx.save();
    // 작업실 (엔비디아) — 벽과 문, 문이 열리면 따뜻한 빛
    const dp = seg(age, 0.2, 1.6);
    chalk(ctx, 3.6, CH, 8); drawPaths(ctx, [[[dx - 220, 0], [dx - 220, -330], [dx + 260, -330], [dx + 260, 0]], [[dx - 300, 0], [dx + 320, 0]]], dp); ctx.shadowBlur = 0;
    if (dp >= 1) {
      if (du > 0) { ctx.fillStyle = `rgba(255,214,140,${0.35 * du})`; ctx.fillRect(dx - 60, -230, 120, 230); glow(ctx, dx, -110, 260, 0.3 * du); }
      chalk(ctx, 3.4, du > 0.3 ? GOLD : CH, 8); ctx.strokeRect(dx - 60, -230, 120, 230);
      ctx.beginPath(); ctx.moveTo(dx - 60, -230); ctx.lineTo(dx - 60 - 70 * du, -214); ctx.lineTo(dx - 60 - 70 * du, -14); ctx.lineTo(dx - 60, 0); ctx.stroke(); ctx.shadowBlur = 0;
      for (let i = 0; i < 6; i++) { ctx.fillStyle = 'rgba(232,199,90,0.25)'; ctx.fillRect(dx + 110 + (i % 3) * 40, -300 + Math.floor(i / 3) * 60, 28, 40); }   // 안쪽 칩 선반
    }
    // 왼쪽 화가 (TPU): 한 가지 무늬로 깎은 붓 (붓끝이 톱니) — 제자리
    if (au > 0) {
      ctx.save(); ctx.globalAlpha *= au; painter(ctx, ax, 0, 1, CH, 0);
      chalk(ctx, 4, CH, 8); ctx.beginPath(); ctx.moveTo(ax, -157); ctx.lineTo(ax + 40, -120); ctx.stroke(); ctx.shadowBlur = 0;
      ctx.save(); ctx.translate(ax + 40, -120); ctx.rotate(-0.9 + Math.sin(t * 1.2) * 0.05); chalk(ctx, 5, CH, 8); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -150); ctx.stroke();
      ctx.fillStyle = 'rgba(232,199,90,0.9)'; ctx.beginPath(); ctx.moveTo(-16, -150); ctx.lineTo(16, -150); for (let q = 0; q <= 4; q++) ctx.lineTo(16 - q * 8, -150 - (q % 2 ? 18 : 34)); ctx.closePath(); ctx.fill(); ctx.restore();
      ctx.save(); ctx.translate(ax + 150, -90); for (let r = 0; r < 4; r++) for (let c = 0; c < 4; c++) { ctx.strokeStyle = `rgba(232,199,90,${0.6 * au})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(c * 34, r * 30); ctx.lineTo(c * 34 + 14, r * 30 - 12); ctx.lineTo(c * 34 + 28, r * 30); ctx.stroke(); } ctx.restore();   // 같은 무늬만 반복
      ctx.restore();
    }
    // 오른쪽 화가 (그록): 손에 물감 통 → 작업실 문 안으로 걸어 들어감
    if (bu > 0) {
      const x = M.lerp(bx, dx, wu), fade = 1 - seg(wu, 0.82, 1), sc = 1 - 0.18 * wu;
      ctx.save(); ctx.globalAlpha *= bu * fade; painter(ctx, x, 0, sc, CH, wu * 22);
      const hx = x + 44 * sc, hy = -112 * sc;
      chalk(ctx, 3.6, CH, 6); ctx.beginPath(); ctx.moveTo(x, -157 * sc); ctx.lineTo(hx, hy); ctx.stroke();
      ctx.fillStyle = 'rgba(127,179,200,0.85)'; ctx.fillRect(hx - 18 * sc, hy - 6 * sc, 36 * sc, 40 * sc); chalk(ctx, 3, 'rgba(169,205,226,0.95)', 10); ctx.strokeRect(hx - 18 * sc, hy - 6 * sc, 36 * sc, 40 * sc);
      ctx.beginPath(); ctx.arc(hx, hy - 6 * sc, 20 * sc, Math.PI, 0); ctx.stroke(); glow(ctx, hx, hy + 14 * sc, 60 * sc, 0.4, '127,179,200');
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnve_painter = 0.01;

  // ================================================================ 10장 k176 — 빛나는 연결망 판 위로 다른 모양의 칩 셋
  // it: w h · drops [[cue|초, kind, wr, hr]] (판 오른쪽 세 자리) · own 엔비디아 칩 수(왼쪽)
  D.nxnve_fusion = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1300, h = it.h || 520, ds = it.drops || [], ap = seg(age, 0, 0.9);
    const own = [[-480, -120], [-480, 120], [-260, -120], [-260, 120]], slots = [[190, -150], [190, 0], [190, 150]], hub = [-60, 0];
    ctx.save(); ctx.globalAlpha *= ap;
    ctx.fillStyle = 'rgba(16,18,24,0.9)'; rr(ctx, -w / 2, -h / 2, w, h, 18); ctx.fill(); chalk(ctx, 3, 'rgba(239,232,216,0.55)', 0); ctx.stroke();
    ctx.strokeStyle = 'rgba(232,199,90,0.08)'; ctx.lineWidth = 1; for (let x = -w / 2 + 40; x < w / 2; x += 40) { ctx.beginPath(); ctx.moveTo(x, -h / 2); ctx.lineTo(x, h / 2); ctx.stroke(); } for (let y = -h / 2 + 40; y < h / 2; y += 40) { ctx.beginPath(); ctx.moveTo(-w / 2, y); ctx.lineTo(w / 2, y); ctx.stroke(); }
    const link = (a, b, on) => { if (on <= 0) return; const pts = [a, [M.lerp(a[0], b[0], 0.5), a[1]], [M.lerp(a[0], b[0], 0.5), b[1]], b]; goldLine(ctx, 3.5, 0.85); drawPaths(ctx, [pts], on); ctx.shadowBlur = 0;
      if (on >= 1) for (let q = 0; q < 4; q++) { const u = (t * 0.45 + q / 4) % 1, p = headAt([pts], u); ctx.fillStyle = 'rgba(255,240,200,0.9)'; ctx.beginPath(); ctx.arc(p[0], p[1], 3, 0, TAU); ctx.fill(); } };
    own.forEach((p) => link(p, hub, seg(age, 0.4, 1.4)));
    glow(ctx, hub[0], hub[1], 70, 0.6 * (0.8 + 0.2 * Math.sin(t * 3))); goldLine(ctx, 3, 0.9); ctx.beginPath(); ctx.arc(hub[0], hub[1], 22, 0, TAU); ctx.stroke(); ctx.shadowBlur = 0;
    own.forEach(([x, y]) => chip(ctx, x, y, 120, { kind: 'gpu', lit: 1 }));
    slots.forEach(([x, y], i) => { ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.setLineDash([8, 8]); ctx.lineWidth = 2; ctx.strokeRect(x - 90, y - 58, 180, 116); ctx.setLineDash([]);
      const d = ds[i]; if (!d) return; const tc = tt(info, d[0], 1 + i), f = E.outCubic(seg(age, tc, tc + 0.8)); if (f <= 0) return;
      link([x, y], hub, seg(age, tc + 0.7, tc + 1.4));
      chip(ctx, x, M.lerp(y - 380, y, f), 92, { kind: d[1], wr: d[2] || 1, hr: d[3] || 1, col: 'rgba(169,205,226,0.95)', a: Math.min(1, f * 2), rot: d[4] || 0 }); });
    ctx.restore();
  };
  X.SELF.nxnve_fusion = 0.01;

  // ================================================================ 10장 k178 — 어두운 판 위 크고 작은 칩들 · 판 가장자리를 쥔 손
  // it: chips(cue|초) 칩들이 솟음 · hand(cue|초) 손 · W 판 반폭
  D.nxnve_plate = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tc = tt(info, it.chips, 0.5), th = tt(info, it.hand, 99), W = it.W || 640, ap = seg(age, 0, 1.0), hu = E.inOutCubic(seg(age, th, th + 1.6));
    ctx.save(); ctx.globalAlpha *= ap;
    glow(ctx, 0, 0, W * 1.1, 0.1);
    ctx.fillStyle = 'rgba(24,24,30,0.96)'; ctx.beginPath(); ctx.moveTo(-W, 30); ctx.lineTo(-W * 0.62, -170); ctx.lineTo(W * 0.62, -170); ctx.lineTo(W, 30); ctx.closePath(); ctx.fill();
    chalk(ctx, 3, 'rgba(239,232,216,0.6)', 6); ctx.stroke(); ctx.fillStyle = 'rgba(14,14,18,0.98)'; ctx.fillRect(-W, 30, W * 2, 26); ctx.strokeRect(-W, 30, W * 2, 26); ctx.shadowBlur = 0;
    const R = M.rng(78), cs = [];
    for (let i = 0; i < 18; i++) { const v = R(), u = R() - 0.5, y = M.lerp(-150, 10, v), sx = M.lerp(0.62, 1, (y + 170) / 200) * W * 1.7, s = M.lerp(44, 104, v) * (0.7 + R() * 0.6); cs.push([u * sx, y, s, R()]); }
    cs.sort((a, b) => a[1] - b[1]).forEach(([x, y, s, r], i) => { const f = E.outCubic(seg(age, tc + r * 1.4, tc + r * 1.4 + 0.7)); if (f <= 0) return; chip(ctx, x, y - s * 0.55 - (1 - f) * 60, s, { kind: r < 0.3 ? 'gpu' : r < 0.6 ? 'cpu' : 'plain', lit: r < 0.35 ? 0.8 : 0, a: f, col: r > 0.7 ? 'rgba(169,205,226,0.9)' : undefined, pins: false }); });
    if (hu > 0) {                                                            // 판 오른쪽 가장자리를 쥔 손 (분필)
      ctx.save(); ctx.translate(W + 40 + (1 - hu) * 260, 40); chalk(ctx, 4, CH, 8); ctx.globalAlpha *= hu;
      ctx.beginPath(); ctx.moveTo(260, 70); ctx.quadraticCurveTo(150, 40, 70, 30);            // 팔
      ctx.moveTo(260, 140); ctx.quadraticCurveTo(140, 110, 70, 70);
      ctx.moveTo(70, 30); ctx.quadraticCurveTo(10, 10, -40, -8); ctx.quadraticCurveTo(-58, -10, -54, 6); ctx.quadraticCurveTo(-30, 14, 0, 26);   // 엄지 (판 위)
      for (let f = 0; f < 4; f++) { const y = 48 + f * 18; ctx.moveTo(70, y - 4); ctx.quadraticCurveTo(-30, y + 8, -38, y + 22 - f * 2); ctx.quadraticCurveTo(-28, y + 36, 0, y + 30); }   // 손가락 (판 아래)
      ctx.stroke(); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnve_plate = 0.01;

  // ================================================================ 결말 k213 — 실사 위에 칩 윤곽이 줄지어 들어섬 (원근 줄)
  // it: rows [[y, x0, x1, 크기, 개수]] (조각 기준) · at(cue|초) · dur
  D.nxnve_lineup = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.at, 0.5), dur = it.dur || 3, rows = it.rows || [];
    let idx = 0; const tot = rows.reduce((a, r) => a + r[4], 0);
    ctx.save();
    rows.forEach(([y, x0, x1, s, n], ri) => {
      for (let i = 0; i < n; i++, idx++) {
        const st = ta + (idx / tot) * dur, f = E.outCubic(seg(age, st, st + 0.5)); if (f <= 0) continue;
        const x = M.lerp(x0, x1, n > 1 ? i / (n - 1) : 0.5), pul = 0.8 + 0.2 * Math.sin(t * 2.4 + idx);
        glow(ctx, x, y, s * 0.9, 0.25 * f * pul);
        ctx.save(); ctx.globalAlpha *= f; goldLine(ctx, Math.max(1.6, s * 0.05), 0.9); ctx.strokeRect(x - s / 2, y - s / 2 - (1 - f) * 20, s, s);
        ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(240,212,130,0.55)'; ctx.lineWidth = 1.2; ctx.strokeRect(x - s * 0.25, y - s * 0.25 - (1 - f) * 20, s * 0.5, s * 0.5); ctx.restore();
      }
    });
    ctx.restore();
  };
  X.SELF.nxnve_lineup = 0.01;

  // ================================================================ 결말 k215 — 식당 → 칩 → CUDA → 공장 터 → 불 켜진 가게, 한 줄 길
  // it: stops [[x, kind, cue|초]] kind 'diner'|'chip'|'cuda'|'plant'|'shop' · lit(cue|초) 가게에 불 · guests(cue|초) 손님 점 · y 길 높이(조각 기준 0)
  const drawStop = (ctx, kind, x, f, t, lit, sz) => {
    ctx.save(); ctx.globalAlpha *= f; ctx.translate(x, 0); if (sz) ctx.scale(sz, sz);
    if (kind === 'diner') {                                                  // 밤 식당 칸막이 자리 + 커피잔
      chalk(ctx, 3, CH, 6); ctx.strokeRect(-90, -150, 180, 110); ctx.beginPath(); ctx.moveTo(-90, -96); ctx.lineTo(90, -96); ctx.moveTo(0, -150); ctx.lineTo(0, -40); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-80, -10); ctx.lineTo(-80, -60); ctx.lineTo(-40, -60); ctx.moveTo(80, -10); ctx.lineTo(80, -60); ctx.lineTo(40, -60); ctx.moveTo(-50, -30); ctx.lineTo(50, -30); ctx.stroke();
      [-20, 18].forEach((cx) => { ctx.beginPath(); ctx.moveTo(cx - 10, -50); ctx.lineTo(cx - 8, -34); ctx.lineTo(cx + 8, -34); ctx.lineTo(cx + 10, -50); ctx.stroke(); });
      ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(255,214,140,0.25)'; ctx.fillRect(-88, -148, 86, 50); ctx.fillRect(2, -148, 86, 50);
    } else if (kind === 'chip') chip(ctx, 0, -70, 120, { kind: 'gpu', lit: 0.8 });
    else if (kind === 'cuda') { ctx.fillStyle = 'rgba(18,19,24,0.95)'; rr(ctx, -80, -120, 160, 96, 8); ctx.fill(); chalk(ctx, 3, CH, 6); ctx.stroke(); ctx.shadowBlur = 0; X.text(ctx, 'CUDA', 0, -58, { font: 'sans', size: 40, weight: 800, color: GOLD }); }
    else if (kind === 'plant') {                                             // 공장 터 (톱니 지붕 + 줄지은 칩 윤곽)
      chalk(ctx, 3, CH, 6); ctx.beginPath(); ctx.moveTo(-120, 0); ctx.lineTo(-120, -90); for (let i = 0; i < 4; i++) { ctx.lineTo(-120 + i * 60 + 40, -130); ctx.lineTo(-120 + i * 60 + 40, -90); ctx.lineTo(-120 + (i + 1) * 60, -90); } ctx.lineTo(120, 0); ctx.stroke();
      ctx.shadowBlur = 0; for (let i = 0; i < 5; i++) { ctx.strokeStyle = 'rgba(240,212,130,0.8)'; ctx.lineWidth = 2; ctx.strokeRect(-100 + i * 42, -60, 26, 26); }
    } else if (kind === 'shop') {                                            // 가게 (4장): 불이 켜지면 창이 따뜻하게
      if (lit > 0) { glow(ctx, 0, -90, 260, 0.35 * lit); ctx.fillStyle = `rgba(255,214,140,${0.5 * lit * (0.85 + 0.15 * Math.sin(t * 2))})`; ctx.fillRect(-100, -130, 90, 80); ctx.fillRect(20, -140, 70, 140); }
      chalk(ctx, 3.4, lit > 0.5 ? GOLD : CH, 8); ctx.beginPath(); ctx.moveTo(-130, 0); ctx.lineTo(-130, -170); ctx.lineTo(130, -170); ctx.lineTo(130, 0); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-150, -170); ctx.lineTo(0, -230); ctx.lineTo(150, -170); ctx.stroke(); ctx.strokeRect(-100, -130, 90, 80); ctx.strokeRect(20, -140, 70, 140);
    }
    ctx.restore();
  };
  D.nxnve_road = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, st = it.stops || [], tl = tt(info, it.lit, 99), tg = tt(info, it.guests, 99), x0 = st.length ? st[0][0] - 160 : -800, x1 = st.length ? st[st.length - 1][0] + 160 : 800;
    const lit = seg(age, tl, tl + 1.0);
    ctx.save();
    let reach = x0;
    st.forEach(([x, , c]) => { const tc = tt(info, c, 0); if (age >= tc) reach = Math.max(reach, M.lerp(reach, x, Math.min(1, (age - tc) / 0.9))); });
    chalk(ctx, 3.4, 'rgba(239,232,216,0.8)', 6); ctx.beginPath(); ctx.moveTo(x0, 0); ctx.lineTo(reach, 0); ctx.stroke();
    ctx.setLineDash([12, 14]); ctx.strokeStyle = 'rgba(239,232,216,0.25)'; ctx.beginPath(); ctx.moveTo(reach, 0); ctx.lineTo(x1, 0); ctx.stroke(); ctx.setLineDash([]); ctx.shadowBlur = 0;
    const hx = reach; glow(ctx, hx, 0, 40, 0.6);
    st.forEach(([x, kind, c]) => { const tc = tt(info, c, 0), f = seg(age, tc, tc + 0.8); if (f > 0) drawStop(ctx, kind, x, f, t, kind === 'shop' ? lit : 0, it.sz || 1); });
    const gu = seg(age, tg, tg + 3.0);
    if (gu > 0 && st.length) {                                              // 손님 점들이 길을 따라 가게로
      const xs = st[st.length - 1][0];
      for (let i = 0; i < 18; i++) { const u = ((t * 0.12 + i / 18) % 1), x = M.lerp(xs - 520, xs - 60 * (it.sz || 1), u), a = gu * Math.sin(u * Math.PI);
        glow(ctx, x, -24, 16, 0.55 * a); ctx.fillStyle = `rgba(255,244,214,${a})`; ctx.beginPath(); ctx.arc(x, -24, 4, 0, TAU); ctx.fill(); }
    }
    ctx.restore();
  };
  X.SELF.nxnve_road = 0.01;

  // ================================================================ 결말 k180 — 분필 조이스틱
  // it: draw · tilt(cue|초) 막대가 기울며 버튼이 빛남
  D.nxnve_joy = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, dr = E.inOutSine(seg(age, 0, it.draw || 1.4)), tl = tt(info, it.tilt, 99), tu = seg(age, tl, tl + 0.6);
    const a = tu > 0 ? Math.sin((age - tl) * 3) * 0.25 * Math.min(1, tu * 2) : 0;
    ctx.save(); chalk(ctx, 4.5, CH, 10);
    drawPaths(ctx, [[[-200, 0], [-170, -90], [170, -90], [200, 0], [-200, 0]]], dr);
    if (dr > 0.5) {
      const p = seg(dr, 0.5, 1); ctx.save(); ctx.globalAlpha *= p; ctx.translate(-60, -90); ctx.rotate(a);
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -170); ctx.stroke(); ctx.fillStyle = 'rgba(70,32,30,0.95)'; ctx.beginPath(); ctx.arc(0, -196, 34, 0, TAU); ctx.fill(); chalk(ctx, 4, RED, 12); ctx.stroke(); ctx.restore();
      chalk(ctx, 4, CH, 8); ctx.beginPath(); ctx.ellipse(-60, -90, 50, 14, 0, 0, TAU); ctx.stroke();
      [[70, -110], [130, -120]].forEach(([x, y], i) => { const on = tu > 0 && Math.sin(t * 4 + i * 2) > 0; if (on) glow(ctx, x, y, 40, 0.6); ctx.fillStyle = on ? GOLD : 'rgba(239,232,216,0.2)'; ctx.beginPath(); ctx.ellipse(x, y, 22, 9, 0, 0, TAU); ctx.fill(); chalk(ctx, 3, on ? GOLD : CH, 6); ctx.stroke(); });
    }
    ctx.restore();
  };
  X.SELF.nxnve_joy = 0.01;

  // ================================================================ 결말 k182 — 어둠 속 장난감 실루엣들, 그중 하나에 희미한 빛
  // it: glow(cue|초) 빛이 켜짐 · pick 빛나는 장난감 번호 · gap
  D.nxnve_toys = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tg = tt(info, it.glow, 1.5), pick = it.pick == null ? 3 : it.pick, gap = it.gap || 250, gu = seg(age, tg, tg + 2.2);
    const toys = ['top', 'rocket', 'robot', 'blocks', 'kite', 'ball', 'pad'];
    ctx.save();
    toys.forEach((kd, i) => {
      const x = (i - (toys.length - 1) / 2) * gap, f = seg(age, 0.2 + i * 0.25, 1.2 + i * 0.25), me = i === pick, a = (0.55 + (me ? 0.45 * gu : 0)) * f;
      if (f <= 0) return;
      ctx.save(); ctx.translate(x, 0); ctx.globalAlpha *= a;
      if (me && gu > 0) { glow(ctx, 0, -70, 150, 0.28 * gu * (0.8 + 0.2 * Math.sin(t * 1.6))); }
      chalk(ctx, 3.4, me && gu > 0.3 ? 'rgba(240,212,130,0.95)' : 'rgba(239,232,216,0.55)', me ? 12 : 0); ctx.fillStyle = 'rgba(10,10,13,0.96)';
      ctx.beginPath();
      if (kd === 'top') { ctx.moveTo(0, 0); ctx.lineTo(-56, -70); ctx.quadraticCurveTo(0, -120, 56, -70); ctx.closePath(); ctx.moveTo(0, -100); ctx.lineTo(0, -140); }
      else if (kd === 'rocket') { ctx.moveTo(0, -160); ctx.quadraticCurveTo(36, -110, 30, -20); ctx.lineTo(-30, -20); ctx.quadraticCurveTo(-36, -110, 0, -160); ctx.moveTo(-30, -40); ctx.lineTo(-52, 0); ctx.lineTo(-28, -20); ctx.moveTo(30, -40); ctx.lineTo(52, 0); ctx.lineTo(28, -20); }
      else if (kd === 'robot') { ctx.rect(-40, -150, 80, 60); ctx.rect(-50, -84, 100, 84); ctx.moveTo(0, -150); ctx.lineTo(0, -172); }
      else if (kd === 'blocks') { ctx.rect(-70, -60, 64, 60); ctx.rect(4, -60, 64, 60); ctx.rect(-36, -124, 64, 64); }
      else if (kd === 'kite') { ctx.moveTo(0, -190); ctx.lineTo(50, -120); ctx.lineTo(0, -40); ctx.lineTo(-50, -120); ctx.closePath(); ctx.moveTo(0, -40); ctx.quadraticCurveTo(20, -10, -6, 10); }
      else if (kd === 'ball') { ctx.arc(0, -58, 58, 0, TAU); ctx.moveTo(-58, -58); ctx.quadraticCurveTo(0, -20, 58, -58); }
      else if (kd === 'pad') { ctx.moveTo(-80, -40); ctx.quadraticCurveTo(-90, -100, -40, -100); ctx.lineTo(40, -100); ctx.quadraticCurveTo(90, -100, 80, -40); ctx.quadraticCurveTo(70, -10, 40, -30); ctx.lineTo(-40, -30); ctx.quadraticCurveTo(-70, -10, -80, -40); ctx.closePath(); }
      ctx.fill(); ctx.stroke(); ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxnve_toys = 0.01;

  // ================================================================ v1.3 k220 '뺀 것' — 칩 틀 속 회색 장치(크기 제각각) → cut 에 하나씩 빠져나감 → fill 에 금빛 곱셈 칸이 채움
  // it: w h 칩 크기 · cut(cue|초) · fill(cue|초) · cols rows 곱셈 칸 수
  D.nxnve_minimal = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 760, H = it.h || 520, tc = tt(info, it.cut, 1.5), tf = tt(info, it.fill, 3.0);
    const ap = E.outCubic(Math.min(1, age / 0.6)); if (ap <= 0) return;
    ctx.save(); ctx.globalAlpha *= ap;
    glow(ctx, 0, 0, W * 0.75, 0.12);
    ctx.fillStyle = 'rgba(14,15,20,0.96)'; ctx.fillRect(-W / 2, -H / 2, W, H);
    chalk(ctx, 4); ctx.strokeRect(-W / 2, -H / 2, W, H);
    for (let i = 0; i < 9; i++) { const u = -W / 2 + 40 + i * (W - 80) / 8; ctx.beginPath(); ctx.moveTo(u, -H / 2); ctx.lineTo(u, -H / 2 - 22); ctx.moveTo(u, H / 2); ctx.lineTo(u, H / 2 + 22); ctx.stroke(); }
    ctx.shadowBlur = 0;
    const parts = it.parts || [[-0.36, -0.28, 0.22, 0.34], [-0.1, -0.3, 0.2, 0.22], [0.16, -0.26, 0.24, 0.3], [-0.34, 0.14, 0.3, 0.24], [0.02, 0.04, 0.18, 0.34], [0.26, 0.12, 0.16, 0.26]];
    parts.forEach(([px, py, pw, ph], i) => {                               // 회색 장치: 하나씩 밖으로 밀려나며 흐려짐
      const s0 = tc + i * 0.28, q = E.inOutCubic(seg(age, s0, s0 + 0.9)); if (q >= 1) return;
      const dx = (px + pw / 2) * W, dy = (py + ph / 2) * H, out = q * 260, ang = Math.atan2(dy, dx || 1);
      ctx.save(); ctx.globalAlpha *= (1 - q); ctx.translate(Math.cos(ang) * out, Math.sin(ang) * out);
      ctx.fillStyle = 'rgba(120,118,112,0.22)'; ctx.fillRect(px * W, py * H, pw * W, ph * H);
      ctx.strokeStyle = 'rgba(190,186,176,0.75)'; ctx.lineWidth = 2.4; ctx.strokeRect(px * W, py * H, pw * W, ph * H);
      ctx.beginPath(); for (let j = 1; j < 3; j++) { const yy = py * H + j * ph * H / 3; ctx.moveTo(px * W + 10, yy); ctx.lineTo(px * W + pw * W - 10, yy); } ctx.stroke();
      ctx.restore();
    });
    const C = it.cols || 16, R = it.rows || 10, cw = (W - 60) / C, chh = (H - 60) / R, n = C * R;
    for (let i = 0; i < n; i++) {                                          // 금빛 곱셈 칸: 가운데부터 퍼지며 채워지고 천천히 반짝
      const c = i % C, r = Math.floor(i / C), d = Math.hypot(c - (C - 1) / 2, (r - (R - 1) / 2) * 1.3) / Math.hypot(C / 2, R * 0.65);
      const q = E.outCubic(seg(age, tf + d * 1.2, tf + d * 1.2 + 0.5)); if (q <= 0) continue;
      const on = 0.5 + 0.5 * Math.sin(t * 3 + c * 0.7 + r * 1.1);
      ctx.fillStyle = `rgba(232,199,90,${q * (0.28 + 0.4 * on)})`;
      ctx.fillRect(-W / 2 + 30 + c * cw + 3, -H / 2 + 30 + r * chh + 3, cw - 6, chh - 6);
    }
    ctx.restore();
  };
  X.SELF.nxnve_minimal = 0.01;

  // ================================================================ v1.3 k221 · k225 물결(시스톨릭) 계산
  // it: cols rows cs 칸 크기 · wave(cue|초) 물결 시작 · per 한 바퀴(초) · mem 왼쪽 메모리 상자와 관 · pipe 관 굵기 · boost(cue|초) 관이 굵어지고 물결이 세 배로 잦고 밝아짐
  D.nxnve_systolic = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, C = it.cols || 10, R = it.rows || 8, cs = it.cs || 58, Wg = C * cs, Hg = R * cs, x0 = -Wg / 2, y0 = -Hg / 2;
    const tw = tt(info, it.wave, 0.8), tb = tt(info, it.boost, 1e9), bo = E.inOutCubic(seg(age, tb, tb + 1.4));
    const ap = it.pre ? 1 : E.outCubic(Math.min(1, age / 0.6)); if (ap <= 0) return;   // pre = 앞 비트에서 그대로 이어짐 (나타나는 효과 없음)
    ctx.save(); ctx.globalAlpha *= ap;
    // 물결 위상은 화면 시각(t)으로 — 비트가 바뀌어도 끊기지 않음. boost 뒤에는 세 배 빠르게 (속도 변화를 적분해 위상이 튀지 않게)
    const per0 = it.per || 3.0, L = C + R + 3, db = age - tb, F = db <= 0 ? 0 : db < 1.4 ? db * db / 2.8 : db - 0.7;
    const ph = ((t + 2 * F) / per0) * L, el = age - tw, live = it.pre ? 1 : (el > 0 ? Math.min(1, el / 0.6) : 0);
    const lit = (d) => { const u = ((ph - d) % L + L) % L; return u < 2.6 ? Math.max(0, 1 - Math.abs(u - 0.9) / 1.7) : 0; };
    glow(ctx, 0, 0, Math.max(Wg, Hg) * 0.8, 0.08 + 0.12 * bo);
    for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
      const on = live * lit(r + c), x = x0 + c * cs, y = y0 + r * cs;
      ctx.fillStyle = `rgba(232,199,90,${0.1 + 0.08 * bo + on * (0.55 + 0.35 * bo)})`; ctx.fillRect(x + 5, y + 5, cs - 10, cs - 10);
      ctx.strokeStyle = 'rgba(239,232,216,0.42)'; ctx.lineWidth = 1.6; ctx.strokeRect(x + 5, y + 5, cs - 10, cs - 10);
    }
    for (let r = 0; r < R; r++) { const on = live * lit(r); ctx.fillStyle = `rgba(239,232,216,${0.25 + 0.7 * on})`; ctx.beginPath(); ctx.arc(x0 - 20, y0 + (r + 0.5) * cs, 7 + 4 * on, 0, TAU); ctx.fill(); }
    for (let c = 0; c < C; c++) { const on = live * lit(c); ctx.fillStyle = `rgba(127,179,200,${0.25 + 0.7 * on})`; ctx.beginPath(); ctx.arc(x0 + (c + 0.5) * cs, y0 - 20, 7 + 4 * on, 0, TAU); ctx.fill(); }
    if (it.mem) {                                                         // 왼쪽 메모리 상자 → 관 → 격자 왼쪽 가장자리
      const mx = x0 - 330, mw = 170, mh = 230;
      ctx.fillStyle = 'rgba(20,24,30,0.95)'; ctx.fillRect(mx - mw / 2, -mh / 2, mw, mh);
      chalk(ctx, 3.4, 'rgba(159,199,216,0.9)', 8); ctx.strokeRect(mx - mw / 2, -mh / 2, mw, mh);
      for (let j = 1; j < 6; j++) { ctx.beginPath(); ctx.moveTo(mx - mw / 2 + 14, -mh / 2 + j * mh / 6); ctx.lineTo(mx + mw / 2 - 14, -mh / 2 + j * mh / 6); ctx.stroke(); }
      ctx.shadowBlur = 0;
      const pw = (it.pipe || 4) * (1 + 5 * bo), ax = mx + mw / 2, bx = x0 - 40;
      ctx.strokeStyle = 'rgba(159,199,216,0.75)'; ctx.lineWidth = pw; ctx.beginPath(); ctx.moveTo(ax, 0); ctx.lineTo(bx, 0); ctx.stroke();
      const nd = Math.round(3 + 12 * bo), sp = 140 * (1 + 1.5 * bo);
      for (let i = 0; i < nd; i++) { const u = ((t * sp / (bx - ax) + i / nd) % 1), yy = (i % 3 - 1) * pw * 0.25;
        ctx.fillStyle = 'rgba(232,199,90,0.95)'; ctx.beginPath(); ctx.arc(ax + u * (bx - ax), yy, 5 + 2 * bo, 0, TAU); ctx.fill(); }
    }
    ctx.restore();
  };
  X.SELF.nxnve_systolic = 0.01;
})();
