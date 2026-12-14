// 앤트로픽 편 화면 담당 d 전용 조각 (7장 '속도를 늦추자는 회사' · 8장 '그런데' · 결말): 이름은 모두 nxand_ 로 시작, eps/_an_vis_d.py 에서 씀.
// 공통 조각은 paper_noir.js · 오픈AI 편(paper_noir_g*.js · _h*.js)·엔비디아 편(paper_noir_nv*.js) 조각도 이름 그대로 불러 씀 (고치지 않음).
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. 절대 좌표를 받는 조각은 it.x, it.y 를 빼서 씀. cue 시각은 info.at('이름') (조각 시작 기준 초).
// 시각 인자(cue|초): 낱말 이름이면 그 낱말을 말하는 순간, 숫자면 조각이 나타난 뒤 초. 엔진이 it.s · it.sc(숫자)로 키우므로 크기 값은 R · W · side 같은 다른 이름.
// 번쩍임·깜빡임 없음 (빛은 천천히 숨 쉬듯), 큰 그림은 fin 0.3초 이상으로 들어옴.
//   7장  nxand_gauge   속도계: 눈금이 그려지고 바늘이 cue 마다 옮겨 감 · 붉은 칸에 들면 붉은 빛이 천천히 번짐 · hold 에 멈춘 채 숨 쉼
//        nxand_candle  어둠 속 촛불 하나 (불꽃이 천천히 흔들림)
//        nxand_late    시간 띠 두 줄: 아버지(꺼진 점) → 몇 년 뒤 치료법(금빛) · 50년 전(점선) ↔ 지금(이겨 냄 금빛 고리)
//        nxand_swarm   지구본 위로 붉은 점 무리가 그물처럼 번지다 멈추고, 그 끝을 금빛 선이 두름
//        nxand_salt    미사일이 줄지어 서고 일정 개수에서 묶임 → 같은 선이 AI 세대 계단의 기울기를 눌러 줌
//        nxand_cal     달력 칸 9.12 → 9.22 가 차례로 넘어가고 마지막 칸 위에 새 불빛
//        nxand_unsc    유엔 안보리 말굽 탁자(분필) · 뒤 벽 화면에 화상 연결
//        nxand_desks   사무실 책상 여섯: 노트북 · 출입증이 하나씩 놓이고 사람이 앉음
//        nxand_proof   칠판 aⁿ+bⁿ=cⁿ · 작은 점 1,000개가 증명 줄을 한 줄씩 밝히며 내려감 · 30시간 ↔ 11일 막대
//   8장  nxand_ladder  어둠에서 떠오르는 분필 사다리 (칸마다 ASL-1~4)
//        nxand_climb   사다리를 오르는 빛 (같은 자리·크기로 겹침)
//        nxand_bsl     생물안전등급 실험실 문 넷이 사다리 칸 옆에 · 점선으로 이어짐
//        nxand_sign    '잠시 멈춤' 표지가 내려옴 → swap 에 점선 테두리 '공개 목표' 쪽지로 바뀌며 들림
//        nxand_scale   저울 (접시 위 사람 다섯 · 주식 한 장 · 빈 접시), tilt 키프레임으로 기울고 접시 이름이 바뀜
//        nxand_eye     감시의 눈: off 에 감기고 on 에 다시 뜸
//        nxand_coin    판 위에 세워진 동전 하나가 흔들림 (내기)
//        nxand_fork3   세 갈래 길: 왼쪽 '만들지 않음'(어둠) · 오른쪽 '너무 빨리'(붉은 낭떠러지) · 가운데 좁은 금빛 길을 걷는 빛
//        nxand_track   원근 경주 트랙과 달리는 불빛들 · erase 에 지워짐 · fork 에 갈림길 여럿 · seat 에 빈 심판석 · star 에 별 하나
//   결말 nxand_dish    별하늘 아래 전파 망원경(분필) → scroll 에 그 자리에 헌법 두루마리가 펼쳐짐
//        nxand_dc      어두운 데이터센터 창에 작은 불빛이 하나둘 켜짐 · 아래 시간 화살표 1~2년(금빛) → 훨씬 늦어질 수도(점선)
//        nxand_press   좁은 길 양옆으로 밀려드는 붉은 화살 (비난) · nxand_drip 문에서 꾸러미가 하나씩 나와 사람 점이 밝아짐 (조금씩 내놓기)
//        nxand_seat    빈 심판석 + 별 하나 (트랙 없이, 다른 담당의 트랙 위에 겹칠 때)
//        nxand_fence   (예비) 6장 '연습장' 울타리 작은 그림 — 담당 c 의 조각이 있으면 그것을 씀
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b', LIGHT = '#f3efe6', GRAYT = '#a7a296';
  const CH = 'rgba(239,232,216,0.92)';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const fin = (age, f) => (f != null && f <= 0.06 ? 1 : E.outCubic(seg(age, 0, f == null ? 0.6 : f)));
  const chalk = (ctx, w, col, blur) => { ctx.strokeStyle = col || CH; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = blur == null ? 9 : blur; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const goldLine = (ctx, w, a) => { ctx.strokeStyle = `rgba(232,199,90,${a == null ? 1 : a})`; ctx.lineWidth = w || 4; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(255,212,130,0.85)'; };
  const redLine = (ctx, w, a) => { ctx.strokeStyle = `rgba(208,101,91,${a == null ? 1 : a})`; ctx.lineWidth = w || 4; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(208,101,91,0.8)'; };
  const glow = (ctx, x, y, r, a, rgb = '255,226,160') => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const txt = (ctx, s, x, y, o) => X.text(ctx, s, x, y, Object.assign({ font: 'hand', size: 44, color: LIGHT }, o || {}));
  const rr = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); };
  const plen = (ps) => { let l = 0; for (let i = 1; i < ps.length; i++) l += Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]); return l; };
  function drawPaths(ctx, paths, p) {                                     // 길이를 따라 p(0~1) 만큼 그림
    if (p <= 0) return;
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
  const headAt = (ps, p) => {                                             // 그려지는 선의 끝(빛 머리) 자리
    let bud = p * plen(ps);
    for (let i = 1; i < ps.length; i++) {
      const l = Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]);
      if (bud <= l) { const u = l ? bud / l : 0; return [M.lerp(ps[i - 1][0], ps[i][0], u), M.lerp(ps[i - 1][1], ps[i][1], u)]; }
      bud -= l;
    }
    return ps[ps.length - 1];
  };
  const ell = (cx, cy, rx, ry, a0, a1, n = 48) => Array.from({ length: n + 1 }, (_, i) => { const a = M.lerp(a0, a1, i / n); return [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]; });
  const spring = (x) => (x <= 0 ? 0 : 1 - Math.exp(-x * 3.0) * (Math.cos(x * 6) + 0.5 * Math.sin(x * 6)));
  // 키프레임 [[cue|초, 값]…] → 지금 값 (앞 값에서 다음 값으로 부드럽게)
  const keyed = (info, age, keys, v0, dur, ease) => {
    let v = v0; (keys || []).forEach(([c, val]) => { const tc = tt(info, c, 0), e = (ease || E.inOutCubic)(seg(age, tc, tc + dur)); if (age >= tc) v = M.lerp(v, val, e); });
    return v;
  };

  // ================================================================ 7장 k76 · k82 — 속도계
  // it: R · draw · needle [[cue|초, 0~1]…] · nd 바늘 시간 · red 붉은 칸 시작 · hold(cue|초) 멈춘 채 숨 쉼 · lo hi 양 끝 글 · fin
  D.nxand_gauge = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.R || 300, d = E.inOutSine(seg(age, 0, it.draw || 1.0)), a = fin(age, it.fin);
    const red = it.red == null ? 0.72 : it.red, th = tt(info, it.hold, 1e9), hd = seg(age, th, th + 0.8);
    let v = keyed(info, age, it.needle, it.v0 || 0, it.nd || 1.4);
    v += hd * Math.sin(t * 7.0) * 0.0035;                                   // 멈춘 채 아주 작게 떨림
    const A = (u) => Math.PI + u * Math.PI, pul = 0.72 + 0.28 * Math.sin(t * 1.6);
    ctx.save(); ctx.globalAlpha *= a;
    const inRed = seg(v, red - 0.02, red + 0.06);
    if (inRed > 0) glow(ctx, Math.cos(A(0.86)) * R * 0.8, Math.sin(A(0.86)) * R * 0.8, R * 1.1, 0.22 * inRed * pul, '208,101,91');
    if (hd > 0) glow(ctx, 0, -R * 0.35, R * 0.9, 0.12 * hd * (0.75 + 0.25 * Math.sin(t * 1.2)), '232,199,90');
    ctx.lineCap = 'butt';
    ctx.lineWidth = 16; ctx.strokeStyle = 'rgba(239,232,216,0.16)'; ctx.beginPath(); ctx.arc(0, 0, R, A(0), A(Math.min(red, d))); ctx.stroke();
    if (d > red) { ctx.strokeStyle = `rgba(208,101,91,${0.45 + 0.4 * inRed * pul})`; ctx.shadowBlur = 18 * inRed; ctx.shadowColor = 'rgba(208,101,91,0.9)'; ctx.beginPath(); ctx.arc(0, 0, R, A(red), A(d)); ctx.stroke(); ctx.shadowBlur = 0; }
    ctx.lineWidth = 16; ctx.strokeStyle = 'rgba(239,232,216,0.6)'; ctx.beginPath(); ctx.arc(0, 0, R, A(0), A(Math.min(v, red, d))); ctx.stroke();   // 지나온 칸
    chalk(ctx, 2.4, 'rgba(239,232,216,0.62)', 0);
    for (let i = 0; i <= 40; i++) {
      const u = i / 40; if (u > d) break;
      const an = A(u), r0 = R - 26, r1 = R - (i % 5 ? 40 : 58);
      if (u >= red) ctx.strokeStyle = 'rgba(208,101,91,0.8)';
      ctx.beginPath(); ctx.moveTo(Math.cos(an) * r0, Math.sin(an) * r0); ctx.lineTo(Math.cos(an) * r1, Math.sin(an) * r1); ctx.stroke();
    }
    if (it.lo && d > 0.2) txt(ctx, it.lo, -R - 10, 64, { size: 44, color: GRAYT, alpha: seg(d, 0.2, 0.5) });
    if (it.hi && d > 0.9) txt(ctx, it.hi, R + 10, 64, { size: 44, color: RED, alpha: seg(d, 0.9, 1) });
    if (d > 0.4) {                                                            // 바늘
      const na = seg(d, 0.4, 0.8), an = A(v), nl = R * 0.84;
      ctx.globalAlpha *= na; chalk(ctx, 7, IVORY, 12);
      ctx.beginPath(); ctx.moveTo(-Math.cos(an) * 34, -Math.sin(an) * 34); ctx.lineTo(Math.cos(an) * nl, Math.sin(an) * nl); ctx.stroke();
      ctx.strokeStyle = RED; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(Math.cos(an) * nl * 0.76, Math.sin(an) * nl * 0.76); ctx.lineTo(Math.cos(an) * nl, Math.sin(an) * nl); ctx.stroke();
      ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(20,22,28,1)'; ctx.beginPath(); ctx.arc(0, 0, 26, 0, TAU); ctx.fill(); chalk(ctx, 3, IVORY, 0); ctx.stroke();
      if (hd > 0) { ctx.fillStyle = `rgba(232,199,90,${0.6 * hd})`; ctx.beginPath(); ctx.arc(0, 0, 10, 0, TAU); ctx.fill(); }
    }
    ctx.restore();
  };
  X.SELF.nxand_gauge = 0.01;

  // ================================================================ 7장 k77 — 촛불 하나
  // it: h 초 높이 · w 폭 · fin · dim(cue|초) 불이 조금 낮아짐
  D.nxand_candle = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, h = it.h || 200, w = it.w || 64, a = fin(age, it.fin == null ? 1.0 : it.fin);
    const td = tt(info, it.dim, 1e9), dm = 1 - 0.35 * seg(age, td, td + 1.5);
    const lit = E.outCubic(seg(age, 0.3, 1.6)), br = (0.85 + 0.1 * Math.sin(t * 1.1) + 0.05 * Math.sin(t * 2.3)) * lit * dm;
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, -h - 46, 380 * (0.9 + 0.1 * br), 0.2 * br, '255,200,130');
    glow(ctx, 0, -h - 46, 130, 0.35 * br, '255,226,170');
    ctx.fillStyle = 'rgba(16,15,14,0.95)'; ctx.fillRect(-w / 2, -h, w, h);       // 초
    chalk(ctx, 3.5, CH, 8); ctx.beginPath(); ctx.moveTo(-w / 2, 0); ctx.lineTo(-w / 2, -h); ctx.moveTo(w / 2, 0); ctx.lineTo(w / 2, -h); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(0, -h, w / 2, w * 0.14, 0, 0, TAU); ctx.stroke();
    ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-w * 0.18, -h + 4); ctx.quadraticCurveTo(-w * 0.24, -h + 40, -w * 0.2, -h + 66); ctx.stroke();   // 촛농
    ctx.lineWidth = 3.5; ctx.beginPath(); ctx.ellipse(0, 2, w * 1.5, w * 0.32, 0, 0, TAU); ctx.stroke();   // 받침
    ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(0, -h - 2); ctx.lineTo(0, -h - 20); ctx.stroke();       // 심지
    if (lit > 0) {                                                             // 불꽃 (천천히 흔들림)
      const sw = Math.sin(t * 1.3) * 3.5 + Math.sin(t * 2.9) * 1.6, fh = (64 + 5 * Math.sin(t * 2.1)) * lit * dm, fw = 17 * lit;
      ctx.save(); ctx.translate(0, -h - 18); ctx.shadowBlur = 0;
      const g = ctx.createLinearGradient(0, 0, 0, -fh); g.addColorStop(0, 'rgba(255,190,110,0.95)'); g.addColorStop(0.5, 'rgba(255,226,160,0.95)'); g.addColorStop(1, 'rgba(255,248,226,0.2)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(0, 2);
      ctx.bezierCurveTo(-fw * 1.2, -fh * 0.25, -fw * 0.5, -fh * 0.7, sw, -fh); ctx.bezierCurveTo(fw * 0.5, -fh * 0.7, fw * 1.2, -fh * 0.25, 0, 2); ctx.fill();
      ctx.fillStyle = 'rgba(255,252,240,0.85)'; ctx.beginPath(); ctx.ellipse(sw * 0.3, -fh * 0.32, fw * 0.32, fh * 0.2, 0, 0, TAU); ctx.fill();
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxand_candle = 0.01;

  // ================================================================ 7장 k77 — 두 줄 시간 띠 (늦게 온 치료법 · 50년 전이면 못 고쳤을 병)
  // it: W · draw · pa pb (윗줄 x) · a(cue|초) 아버지 점 · b(cue|초) 치료법 빛 · dy 둘째 줄 · c(cue|초) 둘째 줄 · pg pp(아랫줄 x) · d(cue|초) 이겨 냄
  D.nxand_late = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.W || 1000, dr = E.inOutSine(seg(age, 0, it.draw || 1.0)), dy = it.dy || 240;
    const pa = it.pa == null ? -W * 0.3 : it.pa, pb = it.pb == null ? W * 0.22 : it.pb, pg = it.pg == null ? -W * 0.38 : it.pg, pp = it.pp == null ? W * 0.3 : it.pp;
    const ta = tt(info, it.a, 0.6), tb = tt(info, it.b, 2), tc = tt(info, it.c, 1e9), td = tt(info, it.d, 1e9);
    const ea = E.outCubic(seg(age, ta, ta + 0.7)), eb = seg(age, tb, tb + 1.2), ec = E.inOutSine(seg(age, tc, tc + 1.0)), ed = seg(age, td, td + 1.0);
    ctx.save();
    chalk(ctx, 3.5, 'rgba(239,232,216,0.8)', 8);
    drawPaths(ctx, [[[-W / 2, 0], [W / 2, 0]]], dr);
    ctx.lineWidth = 2; for (let i = 0; i <= 10; i++) { const x = -W / 2 + (W * i) / 10; if ((i / 10) > dr) break; ctx.beginPath(); ctx.moveTo(x, -8); ctx.lineTo(x, 8); ctx.stroke(); }
    if (ea > 0) {                                                             // 아버지: 꺼진 점 (회색 고리)
      ctx.globalAlpha = ea; chalk(ctx, 3.5, 'rgba(167,162,150,0.95)', 0); ctx.beginPath(); ctx.arc(pa, 0, 18, 0, TAU); ctx.stroke();
      ctx.fillStyle = 'rgba(14,15,18,1)'; ctx.fill(); ctx.globalAlpha = 1;
    }
    if (eb > 0) {                                                             // 몇 년 뒤: 점선 호 → 치료법 금빛
      const p = E.inOutSine(seg(eb, 0, 0.6)), arc = ell((pa + pb) / 2, 0, (pb - pa) / 2, 70, Math.PI, TAU, 40);
      ctx.setLineDash([8, 10]); chalk(ctx, 3, 'rgba(239,232,216,0.7)', 0); drawPaths(ctx, [arc], p); ctx.setLineDash([]);
      const q = E.outCubic(seg(eb, 0.5, 1));
      if (q > 0) { glow(ctx, pb, 0, 90 * q, 0.55 * q * (0.85 + 0.15 * Math.sin(t * 1.4))); ctx.fillStyle = `rgba(255,236,190,${q})`; ctx.beginPath(); ctx.arc(pb, 0, 14, 0, TAU); ctx.fill(); }
    }
    if (ec > 0) {                                                             // 둘째 줄
      ctx.save(); ctx.translate(0, dy);
      chalk(ctx, 3.5, 'rgba(239,232,216,0.8)', 8); drawPaths(ctx, [[[-W / 2, 0], [W / 2, 0]]], ec);
      ctx.globalAlpha = ec; ctx.setLineDash([6, 8]); chalk(ctx, 3, 'rgba(167,162,150,0.9)', 0); ctx.beginPath(); ctx.arc(pg, 0, 18, 0, TAU); ctx.stroke(); ctx.setLineDash([]);
      ctx.beginPath(); ctx.moveTo(pg - 10, -10); ctx.lineTo(pg + 10, 10); ctx.moveTo(pg + 10, -10); ctx.lineTo(pg - 10, 10); ctx.stroke();
      ctx.globalAlpha = 1;
      if (ed > 0) {
        const p = E.inOutSine(seg(ed, 0, 0.6)), arc = ell((pg + pp) / 2, 0, (pp - pg) / 2, 60, Math.PI, TAU, 40);
        ctx.setLineDash([8, 10]); chalk(ctx, 3, 'rgba(239,232,216,0.55)', 0); drawPaths(ctx, [arc], p); ctx.setLineDash([]);
        const q = E.outCubic(seg(ed, 0.4, 1));
        if (q > 0) { glow(ctx, pp, 0, 80 * q, 0.45 * q); goldLine(ctx, 5, q); ctx.beginPath(); ctx.arc(pp, 0, 24 * q, 0, TAU); ctx.stroke(); ctx.shadowBlur = 0; ctx.fillStyle = `rgba(255,236,190,${q})`; ctx.beginPath(); ctx.arc(pp, 0, 9, 0, TAU); ctx.fill(); }
      }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxand_late = 0.01;

  // ================================================================ 7장 k78 — 지구본 위로 번지는 에이전트 무리 → 멈춤 · 금빛 선
  // it: R · tilt · rot0 · seed [경도, 위도](도) · go(cue|초) · dur · max(0~1) · stop(cue|초) · fin
  const swarmCache = {};
  function swarmData(N, lon, lat) {
    const key = `${N}:${lon}:${lat}`; if (swarmCache[key]) return swarmCache[key];
    const P = [], la = lat * Math.PI / 180, lo = lon * Math.PI / 180, s = [Math.cos(la) * Math.sin(lo), Math.sin(la), Math.cos(la) * Math.cos(lo)];
    const r = M.rng(77);
    for (let i = 0; i < N; i++) { const y = 1 - (2 * (i + 0.5)) / N, q = Math.sqrt(1 - y * y), ph = i * 2.399963 + r() * 0.3; P.push([Math.cos(ph) * q, y, Math.sin(ph) * q]); }
    const d = P.map((p) => Math.acos(Math.max(-1, Math.min(1, p[0] * s[0] + p[1] * s[1] + p[2] * s[2]))) + r() * 0.12);
    const order = P.map((_, i) => i).sort((a, b) => d[a] - d[b]), rank = new Array(N); order.forEach((p, i) => { rank[p] = i; });
    const nb = P.map((p, i) => { const best = [[9, -1], [9, -1]]; P.forEach((q, j) => { if (j === i) return; const dd = (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 + (p[2] - q[2]) ** 2; if (dd < best[1][0]) { best[1] = [dd, j]; best.sort((x, y) => x[0] - y[0]); } }); return best.map((b) => b[1]); });
    let u = [0, 1, 0]; if (Math.abs(s[1]) > 0.9) u = [1, 0, 0];
    const cr = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], nz = (a) => { const l = Math.hypot(...a); return a.map((v) => v / l); };
    const e1 = nz(cr(s, u)), e2 = cr(s, e1);
    return (swarmCache[key] = { P, d, order, rank, nb, s, e1, e2 });
  }
  D.nxand_swarm = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, R = it.R || 300, N = it.n || 900, a = fin(age, it.fin == null ? 0.8 : it.fin);
    const S = swarmData(N, it.seed ? it.seed[0] : -40, it.seed ? it.seed[1] : 30);
    const tg = tt(info, it.go, 0.5), ts = tt(info, it.stop, 1e9), dur = it.dur || 6, mx = it.max || 0.7;
    const fAt = (x) => E.inOutSine(seg(x, tg, tg + dur)) * mx, f = fAt(Math.min(age, ts)), cnt = Math.floor(f * N), stp = seg(age, ts, ts + 1.4);
    const rot = (it.rot0 || 0.6) + t * 0.07, tl = it.tilt == null ? 0.32 : it.tilt, cr = Math.cos(rot), sr = Math.sin(rot), ct = Math.cos(tl), st = Math.sin(tl);
    const pj = (p) => { const x1 = p[0] * cr + p[2] * sr, z1 = -p[0] * sr + p[2] * cr, y2 = p[1] * ct - z1 * st, z2 = p[1] * st + z1 * ct; return [x1 * R, -y2 * R, z2]; };
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, 0, R * 1.5, 0.12, '127,179,200');
    ctx.fillStyle = 'rgba(8,11,18,0.94)'; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
    chalk(ctx, 1.6, 'rgba(127,179,200,0.42)', 0);                              // 위선·경선
    for (let la = -60; la <= 60; la += 30) { const pts = []; for (let lo = 0; lo <= 360; lo += 6) { const L = la * Math.PI / 180, O = lo * Math.PI / 180; pts.push(pj([Math.cos(L) * Math.sin(O), Math.sin(L), Math.cos(L) * Math.cos(O)])); } ctx.beginPath(); let on = false; pts.forEach(([x, y, z]) => { if (z > 0) { if (on) ctx.lineTo(x, y); else ctx.moveTo(x, y); on = true; } else on = false; }); ctx.stroke(); }
    for (let lo = 0; lo < 180; lo += 30) { const pts = []; for (let la = 0; la <= 360; la += 6) { const L = la * Math.PI / 180, O = lo * Math.PI / 180; pts.push(pj([Math.cos(L) * Math.sin(O), Math.sin(L), Math.cos(L) * Math.cos(O)])); } ctx.beginPath(); let on = false; pts.forEach(([x, y, z]) => { if (z > 0) { if (on) ctx.lineTo(x, y); else ctx.moveTo(x, y); on = true; } else on = false; }); ctx.stroke(); }
    const Q = S.P.map(pj);
    ctx.lineWidth = 1.3;                                                       // 그물 (켜진 점끼리)
    for (let i = 0; i < N; i++) {
      if (S.rank[i] >= cnt || Q[i][2] <= 0) continue;
      S.nb[i].forEach((j) => { if (j < 0 || S.rank[j] >= cnt || Q[j][2] <= 0) return; ctx.strokeStyle = `rgba(208,101,91,${(0.4 - 0.15 * stp) * Q[i][2]})`; ctx.beginPath(); ctx.moveTo(Q[i][0], Q[i][1]); ctx.lineTo(Q[j][0], Q[j][1]); ctx.stroke(); });
    }
    for (let i = 0; i < N; i++) {
      const [x, y, z] = Q[i]; if (z <= 0) continue;
      if (S.rank[i] < cnt) {
        const fresh = Math.max(0, 1 - (cnt - S.rank[i]) / 40) * (1 - stp), s = 2.2 + z * 1.6 + fresh * 2;
        ctx.fillStyle = `rgba(208,101,91,${0.22 * z})`; ctx.beginPath(); ctx.arc(x, y, s * 2.3, 0, TAU); ctx.fill();
        ctx.fillStyle = `rgba(255,${190 - 40 * (1 - fresh)},${170 - 60 * (1 - fresh)},${0.55 + 0.45 * z})`; ctx.fillRect(x - s * 0.5, y - s * 0.5, s, s);
      } else { ctx.fillStyle = `rgba(239,232,216,${0.12 * z})`; ctx.fillRect(x - 1, y - 1, 2, 2); }
    }
    if (stp > 0 && cnt > 4) {                                                  // 멈춘 앞줄을 두르는 금빛 선
      const df = S.d[S.order[Math.max(0, cnt - 1)]] + 0.04, ring = [];
      for (let i = 0; i <= 90; i++) { const th = (i / 90) * TAU, c = Math.cos(df), s = Math.sin(df); ring.push(pj([0, 1, 2].map((m) => c * S.s[m] + s * (Math.cos(th) * S.e1[m] + Math.sin(th) * S.e2[m])))); }
      goldLine(ctx, 4.5, 0.95); let budget = Math.floor(stp * 90); ctx.beginPath(); let on = false;
      ring.forEach(([x, y, z], i) => { if (i > budget) return; if (z > 0) { if (on) ctx.lineTo(x, y); else ctx.moveTo(x, y); on = true; } else on = false; }); ctx.stroke(); ctx.shadowBlur = 0;
    }
    chalk(ctx, 2, 'rgba(127,179,200,0.55)', 14); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke();
    ctx.restore();
  };
  X.SELF.nxand_swarm = 0.01;

  // ================================================================ 7장 k101 — 미사일 수를 묶은 선 → AI 세대 계단의 기울기를 눌러 줌
  // it: W · n 미사일 수 · cap 묶이는 개수 · mis(cue|초) · lim(cue|초) · ai(cue|초) · press(cue|초) · steps 계단 수 · H 계단 최고 높이
  D.nxand_salt = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.W || 1300, n = it.n || 12, cap = it.cap || 8, sp = W / n;
    const tm = tt(info, it.mis, 0.3), tl = tt(info, it.lim, 2.5), ta = tt(info, it.ai, 1e9), tp = tt(info, it.press, 1e9);
    const lp = seg(age, tl, tl + 0.9), out = E.inOutSine(seg(age, ta, ta + 0.9));
    ctx.save();
    if (out < 1) {                                                             // 미사일 줄
      ctx.save(); ctx.globalAlpha *= 1 - out;
      for (let i = 0; i < n; i++) {
        const x = -W / 2 + sp * (i + 0.5), f = E.outCubic(seg(age, tm + i * 0.13, tm + i * 0.13 + 0.5)); if (f <= 0) continue;
        const ghost = i >= cap ? lp : 0, hh = 170, bw = 24;
        ctx.save(); ctx.translate(x, (1 - f) * 60); ctx.globalAlpha *= f * (1 - 0.7 * ghost);
        if (ghost > 0) ctx.setLineDash([7, 8]);
        chalk(ctx, 3.2, CH, ghost > 0 ? 0 : 8); ctx.fillStyle = 'rgba(16,17,21,0.9)';
        ctx.beginPath(); ctx.moveTo(-bw / 2, 0); ctx.lineTo(-bw / 2, -hh); ctx.quadraticCurveTo(-bw / 2, -hh - 30, 0, -hh - 46); ctx.quadraticCurveTo(bw / 2, -hh - 30, bw / 2, -hh); ctx.lineTo(bw / 2, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(-bw / 2, -10); ctx.lineTo(-bw / 2 - 16, 4); ctx.lineTo(-bw / 2, -40); ctx.moveTo(bw / 2, -10); ctx.lineTo(bw / 2 + 16, 4); ctx.lineTo(bw / 2, -40); ctx.stroke();
        ctx.setLineDash([]); ctx.restore();
      }
      if (lp > 0) {                                                            // 묶는 선: 위에 금빛 괄호 + 칸 사이 막대
        const x0 = -W / 2 + sp * 0.15, x1 = -W / 2 + sp * cap - sp * 0.15, y = -260, xb = -W / 2 + sp * cap;
        goldLine(ctx, 5, 0.95); drawPaths(ctx, [[[x0, y + 26], [x0, y], [x1, y], [x1, y + 26]]], E.inOutSine(lp));
        drawPaths(ctx, [[[xb, -280], [xb, 30]]], E.inOutSine(seg(lp, 0.3, 1))); ctx.shadowBlur = 0;
      }
      chalk(ctx, 3, 'rgba(239,232,216,0.6)', 0); drawPaths(ctx, [[[-W / 2 - 20, 0], [W / 2 + 20, 0]]], E.inOutSine(seg(age, tm - 0.3, tm + 0.6)));
      ctx.restore();
    }
    if (out > 0) {                                                             // AI 세대 계단
      const m = it.steps || 7, sw = W / m, H = it.H || 520, pe = E.inOutCubic(seg(age, tp, tp + 1.6)), grow = E.inOutSine(seg(age, ta + 0.3, ta + 2.0));
      const hExp = (i) => 40 * Math.pow(H / 40, i / (m - 1)), hLin = (i) => 40 + (H * 0.42 - 40) * (i / (m - 1));
      const hs = Array.from({ length: m }, (_, i) => M.lerp(hExp(i), hLin(i), pe));
      const path = [[-W / 2, 0]]; hs.forEach((h, i) => { path.push([-W / 2 + sw * i, -h]); path.push([-W / 2 + sw * (i + 1), -h]); }); path.push([W / 2, 0]);
      ctx.globalAlpha *= out; chalk(ctx, 4, CH, 10); drawPaths(ctx, [path], grow);
      chalk(ctx, 3, 'rgba(239,232,216,0.6)', 0); ctx.beginPath(); ctx.moveTo(-W / 2 - 20, 0); ctx.lineTo(W / 2 + 20, 0); ctx.stroke();
      hs.forEach((h, i) => {                                                   // 칸마다 작은 칩 (AI 한 세대)
        const f = seg(grow, i / m, (i + 1) / m); if (f <= 0) return;
        const cx = -W / 2 + sw * (i + 0.5), cy = -h - 34, s = 34;
        ctx.save(); ctx.globalAlpha *= f; ctx.fillStyle = 'rgba(16,18,24,0.94)'; rr(ctx, cx - s / 2, cy - s / 2, s, s, 4); ctx.fill();
        const lit = i === m - 1 ? 1 : 0.4; ctx.strokeStyle = lit > 0.5 ? GOLD : CH; ctx.lineWidth = 2.6; ctx.shadowBlur = lit > 0.5 ? 14 : 0; ctx.shadowColor = 'rgba(255,212,130,0.8)'; ctx.stroke();
        ctx.shadowBlur = 0; ctx.lineWidth = 1.6; ctx.strokeRect(cx - s * 0.22, cy - s * 0.22, s * 0.44, s * 0.44);
        ctx.restore();
      });
      if (pe > 0) {                                                            // 위에서 내려와 기울기를 눌러 주는 금빛 선
        const y0 = -hLin(0) - 80, y1 = -hLin(m - 1) - 80, drop = (1 - pe) * -260;
        goldLine(ctx, 6, Math.min(1, pe * 2)); ctx.beginPath(); ctx.moveTo(-W / 2, y0 + drop); ctx.lineTo(W / 2, y1 + drop - (1 - pe) * 200); ctx.stroke(); ctx.shadowBlur = 0;
      } else if (grow >= 1) {
        const [hx, hy] = [-W / 2 + sw * (m - 0.5), -hs[m - 1] - 34]; glow(ctx, hx, hy, 90, 0.4 * (0.8 + 0.2 * Math.sin(t * 2)), '255,190,150');
      }
    }
    ctx.restore();
  };
  X.SELF.nxand_salt = 0.01;

  // ================================================================ 7장 k80 — 달력 칸 9.12 → 9.22 · 새 불빛
  // it: d0 첫 날 · n 칸 수 · cw ch · gap · mon 달 글 · go(cue|초) 칸이 넘어감 · dur · lite(cue|초) 새 불빛
  D.nxand_cal = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 11, cw = it.cw || 120, ch = it.ch || 150, gap = it.gap || 14, d0 = it.d0 || 12, Wt = n * cw + (n - 1) * gap;
    const tg = tt(info, it.go, 1.0), dur = it.dur || 2.2, tl = tt(info, it.lite, tg + dur + 0.2), lp = seg(age, tl, tl + 1.2);
    ctx.save();
    for (let i = 0; i < n; i++) {
      const x = -Wt / 2 + i * (cw + gap), f = E.outCubic(seg(age, 0.05 * i, 0.05 * i + 0.5)); if (f <= 0) continue;
      const ti = tg + (dur * (i - 1)) / Math.max(1, n - 2), pass = i === 0 ? 0 : E.inOutSine(seg(age, ti, ti + 0.35)), last = i === n - 1;
      const flip = i === 0 ? 1 : Math.abs(Math.cos(Math.PI * Math.min(1, pass) * (pass < 1 ? 1 : 0)));   // 넘어갈 때 한 번 접혔다 펴짐
      ctx.save(); ctx.globalAlpha *= f; ctx.translate(x + cw / 2, 0); ctx.scale(1, pass > 0 && pass < 1 ? Math.max(0.15, flip) : 1);
      const first = i === 0, lit = last ? lp : 0;
      ctx.fillStyle = first ? 'rgba(48,40,22,0.95)' : pass >= 1 ? `rgba(36,34,30,0.96)` : 'rgba(18,19,23,0.95)';
      rr(ctx, -cw / 2, -ch / 2, cw, ch, 10); ctx.fill();
      ctx.strokeStyle = first || lit > 0 ? GOLD : pass >= 1 ? 'rgba(239,232,216,0.75)' : 'rgba(239,232,216,0.35)'; ctx.lineWidth = first || lit > 0 ? 3.5 : 2.2;
      ctx.shadowBlur = first || lit > 0 ? 14 : 0; ctx.shadowColor = 'rgba(255,212,130,0.8)'; ctx.stroke(); ctx.shadowBlur = 0;
      ctx.fillStyle = first || lit > 0 ? 'rgba(232,199,90,0.9)' : 'rgba(239,232,216,0.25)'; ctx.fillRect(-cw / 2 + 2, -ch / 2 + 2, cw - 4, 30);
      X.text(ctx, it.mon || '9월', 0, -ch / 2 + 25, { font: 'sans', size: 22, weight: 800, color: '#141413' });
      X.text(ctx, String(d0 + i), 0, 34, { font: 'serif', size: 64, weight: 800, color: first || lit > 0 ? GOLD : pass >= 1 ? LIGHT : 'rgba(239,232,216,0.55)' });
      ctx.restore();
    }
    if (lp > 0) {                                                              // 마지막 칸 위 새 불빛
      const x = Wt / 2 - cw / 2, y = -ch / 2 - 130, pul = 0.85 + 0.15 * Math.sin(t * 1.5);
      glow(ctx, x, y, 160 * lp, 0.55 * lp * pul); glow(ctx, x, y, 50, 0.9 * lp);
      ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.15);
      for (let i = 0; i < 10; i++) { const an = (i / 10) * TAU; ctx.strokeStyle = `rgba(255,226,160,${0.4 * lp})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(Math.cos(an) * 34, Math.sin(an) * 34); ctx.lineTo(Math.cos(an) * (60 + 30 * lp), Math.sin(an) * (60 + 30 * lp)); ctx.stroke(); }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxand_cal = 0.01;

  // ================================================================ 7장 k81 — 유엔 안보리 말굽 탁자 · 뒤 벽 화면 (화상 연결)
  // it: rx ry 탁자 · draw · seats 자리 수 · lit(cue|초) 자리 불빛 · scr(cue|초) 화면 · sw sh 화면 크기 · sy 화면 높이
  D.nxand_unsc = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, rx = it.rx || 560, ry = it.ry || 190, dr = E.inOutSine(seg(age, 0, it.draw || 1.6));
    const tl = tt(info, it.lit, 1e9), ts = tt(info, it.scr, 1e9), sp = E.outCubic(seg(age, ts, ts + 1.0)), sw = it.sw || 360, sh = it.sh || 220, sy = it.sy == null ? -ry - 250 : it.sy;
    const a0 = Math.PI * 0.82, a1 = Math.PI * 2.18;                          // 앞(아래)이 열린 말굽
    ctx.save();
    if (sp > 0) {                                                              // 뒤 벽의 큰 화면
      glow(ctx, 0, sy, sw * 1.1, 0.18 * sp, '200,220,236');
      ctx.globalAlpha = sp; ctx.fillStyle = 'rgba(28,36,46,0.95)'; rr(ctx, -sw / 2, sy - sh / 2, sw, sh, 8); ctx.fill();
      chalk(ctx, 3, 'rgba(200,220,236,0.9)', 12); ctx.stroke();
      const g = ctx.createLinearGradient(0, sy - sh / 2, 0, sy + sh / 2); g.addColorStop(0, 'rgba(200,220,236,0.16)'); g.addColorStop(1, 'rgba(200,220,236,0.04)');
      ctx.fillStyle = g; ctx.fillRect(-sw / 2 + 4, sy - sh / 2 + 4, sw - 8, sh - 8);
      chalk(ctx, 3, 'rgba(226,234,240,0.85)', 6);                               // 화면 속 사람 (머리와 어깨)
      ctx.beginPath(); ctx.arc(0, sy - 18, 34, 0, TAU); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-82, sy + sh / 2 - 6); ctx.quadraticCurveTo(-74, sy + 30, 0, sy + 26); ctx.quadraticCurveTo(74, sy + 30, 82, sy + sh / 2 - 6); ctx.stroke();
      ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, sy + sh / 2); ctx.lineTo(0, -ry - 30); ctx.stroke();   // 화면 받침
      ctx.globalAlpha = 1;
    }
    ctx.fillStyle = 'rgba(14,15,18,0.9)';
    chalk(ctx, 4, CH, 10);
    const outer = ell(0, 0, rx, ry, a0, a1, 80), inner = ell(0, 10, rx - 90, ry - 46, a0, a1, 80);
    drawPaths(ctx, [outer], dr); drawPaths(ctx, [inner], dr);
    if (dr > 0.9) { ctx.beginPath(); ctx.moveTo(outer[0][0], outer[0][1]); ctx.lineTo(inner[0][0], inner[0][1]); ctx.moveTo(outer[80][0], outer[80][1]); ctx.lineTo(inner[80][0], inner[80][1]); ctx.stroke(); }
    chalk(ctx, 3, 'rgba(239,232,216,0.6)', 0); ctx.strokeRect(-110, 30, 220, 70);   // 가운데 탁자
    const n = it.seats || 15;
    for (let i = 0; i < n; i++) {                                             // 자리 (바깥 둘레의 작은 원)
      const u = (i + 0.5) / n, an = M.lerp(a0, a1, u), x = Math.cos(an) * (rx + 46), y = Math.sin(an) * (ry + 30);
      const f = seg(dr, u * 0.8, u * 0.8 + 0.2); if (f <= 0) continue;
      const li = seg(age, tl + i * 0.08, tl + i * 0.08 + 0.5);
      ctx.save(); ctx.globalAlpha *= f; if (li > 0) glow(ctx, x, y, 34, 0.5 * li);
      ctx.fillStyle = li > 0 ? `rgba(232,199,90,${0.5 + 0.5 * li})` : 'rgba(18,19,23,1)'; ctx.beginPath(); ctx.arc(x, y, 14, 0, TAU); ctx.fill();
      chalk(ctx, 2.4, li > 0 ? GOLD : CH, 0); ctx.stroke(); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxand_unsc = 0.01;

  // ================================================================ 7장 k79 — 사무실 책상 여섯: 노트북 · 출입증 · 사람
  // it: dx dy 간격 · draw · go(cue|초) 노트북·출입증이 하나씩 · sit(cue|초) 사람이 앉음 · work(cue|초) 화면이 켜지고 사람이 금빛
  D.nxand_desks = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, dx = it.dx || 380, dy = it.dy || 250, dr = E.inOutSine(seg(age, 0, it.draw || 1.2));
    const tg = tt(info, it.go, 1.2), tw = tt(info, it.work, 1e9), tsit = tt(info, it.sit, tw);
    const pos = []; for (let r = 0; r < 2; r++) for (let c = 0; c < 3; c++) pos.push([(c - 1) * dx + (r ? 40 : -40), (r - 0.5) * dy]);
    ctx.save();
    pos.forEach(([x, y], i) => {
      const f = seg(dr, i / 8, i / 8 + 0.35); if (f <= 0) return;
      ctx.save(); ctx.translate(x, y); ctx.globalAlpha *= f;
      const wk = E.outCubic(seg(age, tw + i * 0.15, tw + i * 0.15 + 0.7)), st = E.outCubic(seg(age, tsit + i * 0.15, tsit + i * 0.15 + 0.7));
      if (st > 0) {                                                            // 앉은 사람 (책상 뒤) — sit 에 나타나고 work 에 금빛
        ctx.save(); ctx.globalAlpha *= st; chalk(ctx, 3, wk > 0.5 ? 'rgba(232,199,90,0.9)' : 'rgba(239,232,216,0.85)', 8); ctx.fillStyle = 'rgba(14,15,18,0.95)';
        ctx.beginPath(); ctx.arc(0, -112, 22, 0, TAU); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(-46, -50); ctx.quadraticCurveTo(-42, -84, 0, -86); ctx.quadraticCurveTo(42, -84, 46, -50); ctx.stroke(); ctx.restore();
      }
      ctx.fillStyle = 'rgba(16,17,21,0.96)'; chalk(ctx, 3.2, CH, 8);          // 책상 (윗판 평행사변형 + 앞면 + 다리)
      ctx.beginPath(); ctx.moveTo(-130, -40); ctx.lineTo(110, -40); ctx.lineTo(140, 10); ctx.lineTo(-100, 10); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-100, 10); ctx.lineTo(-100, 26); ctx.lineTo(140, 26); ctx.lineTo(140, 10); ctx.moveTo(-90, 26); ctx.lineTo(-90, 80); ctx.moveTo(130, 26); ctx.lineTo(130, 80); ctx.stroke();
      const lp = E.outCubic(seg(age, tg + i * 0.32, tg + i * 0.32 + 0.45));
      if (lp > 0) {                                                            // 노트북 (화면 + 몸통)
        ctx.save(); ctx.translate(0, (1 - lp) * -40); ctx.globalAlpha *= lp;
        if (wk > 0) glow(ctx, -10, -52, 70, 0.3 * wk * (0.85 + 0.15 * Math.sin(t * 1.3 + i)), '200,220,236');
        ctx.fillStyle = wk > 0 ? `rgba(60,78,96,${0.6 + 0.3 * wk})` : 'rgba(22,24,30,0.98)'; chalk(ctx, 2.6, CH, 0);
        ctx.beginPath(); ctx.moveTo(-48, -22); ctx.lineTo(-40, -86); ctx.lineTo(28, -86); ctx.lineTo(36, -22); ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(-56, -22); ctx.lineTo(44, -22); ctx.lineTo(56, -6); ctx.lineTo(-44, -6); ctx.closePath(); ctx.stroke();
        ctx.restore();
      }
      const bp = E.outCubic(seg(age, tg + i * 0.32 + 0.2, tg + i * 0.32 + 0.7));
      if (bp > 0) {                                                            // 출입증 (금빛 카드 + 줄)
        ctx.save(); ctx.translate(92, -16 - (1 - bp) * 50); ctx.rotate(0.18 * (1 - bp) - 0.1); ctx.globalAlpha *= bp;
        ctx.fillStyle = 'rgba(232,199,90,0.92)'; rr(ctx, -16, -22, 32, 40, 4); ctx.fill();
        ctx.fillStyle = 'rgba(20,20,20,0.85)'; ctx.fillRect(-9, -14, 18, 12);
        ctx.strokeStyle = 'rgba(232,199,90,0.8)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-10, -22); ctx.quadraticCurveTo(-30, -44, 4, -48); ctx.quadraticCurveTo(30, -44, 10, -22); ctx.stroke();
        ctx.restore();
      }
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxand_desks = 0.01;

  // ================================================================ 7장 k100 — 페르마의 마지막 정리: 증명 줄을 한 줄씩 밝히는 점 1,000개 · 30시간 ↔ 11일
  // it: W H 칠판 · lines 줄 수 · go(cue|초) 내려가기 시작 · dur · bars(cue|초) 막대 · bx by bw
  const proofCache = {};
  D.nxand_proof = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.W || 1000, H = it.H || 600, L = it.lines || 10, a = fin(age, it.fin == null ? 0.6 : it.fin);
    const tg = tt(info, it.go, 1.5), dur = it.dur || 5, q = E.inOutSine(seg(age, tg, tg + dur)), tb = tt(info, it.bars, 1e9);
    const top = -H / 2 + 150, lh = (H - 190) / L;
    const key = `${W}:${L}`, G = proofCache[key] || (proofCache[key] = (() => {
      const r = M.rng(41), lines = [];
      for (let i = 0; i < L; i++) { const segs = [], ind = (i % 3) * 40 + 20; let x = -W / 2 + 60 + ind; const end = W / 2 - 120 - r() * 160; while (x < end) { const w = 14 + r() * 60; segs.push([x, Math.min(end, x + w), r() < 0.25]); x += w + 10 + r() * 14; } lines.push(segs); }
      const dots = Array.from({ length: 1000 }, () => [r(), r(), r(), r()]);
      return { lines, dots };
    })());
    ctx.save(); ctx.globalAlpha *= a;
    const eq = E.inOutSine(seg(age, 0.1, 1.1));                                // 식 aⁿ + bⁿ = cⁿ (왼→오로 드러남)
    ctx.save(); ctx.beginPath(); ctx.rect(-W / 2, -H / 2, W * eq, 140); ctx.clip();
    const parts = [['a', 'n'], [' + ', ''], ['b', 'n'], [' = ', ''], ['c', 'n']], fs = 78;
    let x = -250; parts.forEach(([b, s]) => { const w1 = X.text(ctx, b, x, -H / 2 + 90, { font: 'serif', size: fs, color: LIGHT, align: 'left' }); x += w1; if (s) { const w2 = X.text(ctx, s, x + 2, -H / 2 + 52, { font: 'serif', size: 44, color: GOLD, align: 'left' }); x += w2 + 10; } });
    ctx.restore();
    chalk(ctx, 2, 'rgba(239,232,216,0.3)', 0); ctx.beginPath(); ctx.moveTo(-W / 2 + 40, -H / 2 + 125); ctx.lineTo(W / 2 - 40, -H / 2 + 125); ctx.stroke();
    const cur = q * L;
    G.lines.forEach((segs, i) => {
      const y = top + i * lh, wr = seg(age, 0.6 + i * 0.06, 1.0 + i * 0.06); if (wr <= 0) return;
      const lit = Math.max(0, Math.min(1, cur - i));
      segs.forEach(([x0, x1, sym]) => {
        const u = (x0 + W / 2) / W, on = lit > u ? 1 : 0;
        ctx.strokeStyle = on ? 'rgba(232,199,90,0.95)' : `rgba(239,232,216,${0.42 * wr})`; ctx.lineWidth = sym ? 2.4 : 3.2; ctx.shadowBlur = on ? 8 : 0; ctx.shadowColor = 'rgba(255,212,130,0.7)';
        ctx.beginPath();
        if (sym) { ctx.moveTo(x0, y - 6); ctx.lineTo(x1, y - 6); ctx.moveTo(x0, y + 4); ctx.lineTo(x1, y + 4); }
        else { const n = Math.max(2, Math.round((x1 - x0) / 12)); for (let j = 0; j <= n; j++) { const xx = M.lerp(x0, x1, j / n), yy = y + Math.sin(j * 1.7 + i) * 7; if (j) ctx.lineTo(xx, yy); else ctx.moveTo(xx, yy); } }
        ctx.stroke();
      });
      ctx.shadowBlur = 0;
      if (lit >= 1) { const cx = W / 2 - 70, ck = seg(cur - i, 1, 1.4); goldLine(ctx, 4, ck); ctx.beginPath(); ctx.moveTo(cx - 12, y); ctx.lineTo(cx - 2, y + 10); ctx.lineTo(cx + 16, y - 12); ctx.stroke(); ctx.shadowBlur = 0; }
    });
    const gather = E.outCubic(seg(age, 0.4, 1.6)), yc = q >= 1 ? top + (L - 1) * lh : age < tg ? top + 30 : top + Math.min(L - 1, cur) * lh, done = seg(age, tg + dur, tg + dur + 1.2);
    G.dots.forEach(([u, v, w, z], i) => {                                        // 점 1,000개 (에이전트)
      const ph = t * (0.6 + z) + i, wait = E.inOutSine(1 - seg(age, tg - 0.1, tg + 1.0)), spread = 1 - 0.55 * (1 - done);
      const ca = u * TAU + t * (0.12 + 0.12 * z), cr = Math.sqrt(v), cx = Math.cos(ca) * cr * W * 0.46, cy = top + 70 + Math.sin(ca) * cr * 120;   // 기다릴 때: 칠판 위쪽을 넓게 떠도는 무리
      const lx = (u - 0.5) * (W - 140) + Math.sin(ph) * 10, ly = yc + (v - 0.5) * 34 * spread + Math.cos(ph * 1.3) * 6;
      const x = M.lerp((u - 0.5) * W * 1.6, M.lerp(lx, cx, wait), gather), y = M.lerp(-H, M.lerp(ly, cy, wait), gather);
      ctx.fillStyle = `rgba(255,${210 + 40 * w},${130 + 90 * w},${(0.25 + 0.45 * z) * gather * (1 - 0.5 * done)})`; ctx.fillRect(x - 1.1, y - 1.1, 2.2, 2.2);
    });
    const bp = seg(age, tb, tb + 1.4);
    if (bp > 0) {                                                              // 30시간 ↔ 11일(264시간) 막대
      const bx = it.bx == null ? -W / 2 + 40 : it.bx, by = it.by == null ? H / 2 + 60 : it.by, bw = it.bw || 760, e1 = E.inOutSine(seg(bp, 0, 0.6)), e2 = E.inOutSine(seg(bp, 0.4, 1));
      ctx.fillStyle = 'rgba(167,162,150,0.55)'; ctx.fillRect(bx, by - 14, bw * e1, 28);
      ctx.fillStyle = 'rgba(232,199,90,0.95)'; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(255,212,130,0.8)'; ctx.fillRect(bx, by + 40, bw * (30 / 264) * e2, 28); ctx.shadowBlur = 0;
    }
    ctx.restore();
  };
  X.SELF.nxand_proof = 0.01;

  // ================================================================ 8장 k83 — 어둠에서 떠오르는 분필 사다리 (칸마다 ASL)
  // it: H w · n 칸 수 · rise(cue|초) · labs 칸 이름 · lab(cue|초) 이름이 붙음 · lx 이름 x · fin
  const rungY = (H, n, i) => H / 2 - (H * (i + 0.6)) / (n + 0.4);
  D.nxand_ladder = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, H = it.H || 620, w = it.w || 170, n = it.n || 4, tr = tt(info, it.rise, 0), p = E.inOutSine(seg(age, tr, tr + (it.dur || 1.8)));
    const tl = tt(info, it.lab, tr + 0.8), labs = it.labs || ['ASL-1', 'ASL-2', 'ASL-3', 'ASL-4'];
    if (p <= 0) return;
    ctx.save(); ctx.translate(0, (1 - p) * 140); ctx.globalAlpha *= Math.min(1, p * 1.4);
    glow(ctx, 0, H * 0.1, H * 0.7, 0.08 * p, '239,232,216');
    ctx.save(); ctx.beginPath(); ctx.rect(-w * 2, H / 2 + 20 - (H + 60) * p, w * 4, (H + 60) * p + 10); ctx.clip();
    chalk(ctx, 5, CH, 12);
    ctx.beginPath(); ctx.moveTo(-w / 2, H / 2); ctx.lineTo(-w / 2 + 8, -H / 2); ctx.moveTo(w / 2, H / 2); ctx.lineTo(w / 2 - 8, -H / 2); ctx.stroke();
    for (let i = 0; i < n; i++) { const y = rungY(H, n, i); ctx.beginPath(); ctx.moveTo(-w / 2 + 4, y); ctx.lineTo(w / 2 - 4, y); ctx.stroke(); }
    ctx.restore();
    labs.forEach((s, i) => { const f = seg(age, tl + i * 0.2, tl + i * 0.2 + 0.5); if (f > 0 && i < n) txt(ctx, s, it.lx == null ? w / 2 + 30 : it.lx, rungY(H, n, i) + 14, { font: 'sans', size: 40, weight: 700, color: i >= 2 ? '#e6b0a8' : LIGHT, align: 'left', alpha: f }); });
    ctx.restore();
  };
  X.SELF.nxand_ladder = 0.01;

  // ---------------------------------------------------------------- 사다리를 오르는 빛 (사다리와 같은 x, y, H, n)
  // it: H n · climb(cue|초) · to 멈추는 칸(소수) · dur · halt(cue|초) 멈칫하며 어두워짐
  D.nxand_climb = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, H = it.H || 620, n = it.n || 4, tc = tt(info, it.climb, 0.5), th = tt(info, it.halt, 1e9);
    const r = (it.from || -0.4) + ((it.to == null ? 2.4 : it.to) - (it.from || -0.4)) * E.inOutSine(seg(age, tc, tc + (it.dur || 2.4)));
    const y = H / 2 - (H * (r + 0.6)) / (n + 0.4), hd = seg(age, th, th + 0.8), a = fin(age, it.fin == null ? 0.5 : it.fin);
    const pul = 0.8 + 0.2 * Math.sin(t * 2), br = (1 - 0.45 * hd) * a;
    glow(ctx, 0, y, 110, 0.55 * br * pul); glow(ctx, 0, y, 30, 0.95 * br);
    ctx.fillStyle = `rgba(255,248,226,${br})`; ctx.beginPath(); ctx.arc(0, y, 9, 0, TAU); ctx.fill();
  };
  X.SELF.nxand_climb = 0.01;

  // ---------------------------------------------------------------- 생물안전등급 실험실 문 넷 (사다리 칸과 같은 높이) · 점선으로 이어짐
  // it: H n (사다리와 같게) · gx 사다리까지 거리(+ 오른쪽) · draw · link(cue|초)
  D.nxand_bsl = (ctx, it, k, age, info) => {
    const H = it.H || 620, n = it.n || 4, gx = it.gx || 300, tl = tt(info, it.link, 1e9), lk = E.inOutSine(seg(age, tl, tl + 0.9));
    ctx.save();
    for (let i = 0; i < n; i++) {
      const y = rungY(H, n, i), f = E.outCubic(seg(age, 0.15 + i * 0.25, 0.65 + i * 0.25)); if (f <= 0) continue;
      ctx.save(); ctx.globalAlpha *= f; ctx.translate(0, y);
      ctx.fillStyle = 'rgba(18,20,24,0.96)'; chalk(ctx, 3, 'rgba(169,205,226,0.9)', 8);
      ctx.fillRect(-38, -60, 76, 104); ctx.strokeRect(-38, -60, 76, 104);
      ctx.beginPath(); ctx.arc(0, -30, 13, 0, TAU); ctx.stroke();                 // 둥근 창
      ctx.beginPath(); ctx.arc(26, 0, 3.5, 0, TAU); ctx.stroke();                 // 손잡이
      txt(ctx, `BSL-${i + 1}`, -58, 14, { font: 'sans', size: 40, weight: 700, color: 'rgba(169,205,226,0.95)', align: 'right' });
      if (lk > 0) { ctx.setLineDash([6, 9]); chalk(ctx, 2.6, 'rgba(239,232,216,0.7)', 0); drawPaths(ctx, [[[44, -8], [gx - 10, -8]]], lk); ctx.setLineDash([]); }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxand_bsl = 0.01;

  // ---------------------------------------------------------------- '잠시 멈춤' 표지 → 점선 테두리 '공개 목표' 쪽지 (들림)
  // it: W Hs · drop(cue|초) 위에서 내려옴(pre=true 면 처음부터 걸려 있음) · swap(cue|초) · la la2 · lb lb2 · lift 들리는 높이
  D.nxand_sign = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.W || 300, Hs = it.Hs || 130, td = it.pre ? -10 : tt(info, it.drop, 0.4), ts = tt(info, it.swap, 1e9);
    const dp = it.pre ? 1 : seg(age, td, td + 0.9), sw = E.inOutSine(seg(age, ts, ts + 1.2)), lift = (it.lift || 150) * sw;
    if (dp <= 0) return;
    const yy = -420 * (1 - E.outCubic(dp)) - lift, swing = it.pre ? 0 : Math.exp(-Math.max(0, age - td - 0.9) * 1.6) * Math.sin(Math.max(0, age - td - 0.9) * 5) * 0.05 * dp;
    ctx.save(); ctx.translate(0, yy); ctx.rotate(swing + sw * -0.04);
    ctx.strokeStyle = `rgba(239,232,216,${0.5 * (1 - sw)})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-W * 0.35, -Hs / 2); ctx.lineTo(-W * 0.35, -Hs / 2 - 400); ctx.moveTo(W * 0.35, -Hs / 2); ctx.lineTo(W * 0.35, -Hs / 2 - 400); ctx.stroke();
    ctx.fillStyle = `rgba(${M.lerp(58, 30, sw)},${M.lerp(22, 28, sw)},${M.lerp(22, 30, sw)},0.96)`; rr(ctx, -W / 2, -Hs / 2, W, Hs, 10); ctx.fill();
    if (sw < 1) { redLine(ctx, 5, 1 - sw); rr(ctx, -W / 2, -Hs / 2, W, Hs, 10); ctx.stroke(); ctx.shadowBlur = 0; }
    if (sw > 0) { ctx.setLineDash([10, 9]); ctx.strokeStyle = `rgba(239,232,216,${0.85 * sw})`; ctx.lineWidth = 3; rr(ctx, -W / 2, -Hs / 2, W, Hs, 10); ctx.stroke(); ctx.setLineDash([]); }
    const ta = it.pre ? 1 : seg(dp, 0.8, 1);                                          // 떨어지는 동안엔 글 없이 (화면 위 끝 잘림 검사)
    const o1 = (1 - seg(sw, 0, 0.45)) * ta, o2 = seg(sw, 0.55, 1);
    if (o1 > 0) { txt(ctx, it.la || '잠시 멈춤', 0, -2, { font: 'serif', size: 54, color: '#f2c3bb', alpha: o1 }); txt(ctx, it.lb || 'pause', 0, 44, { font: 'sans', size: 40, weight: 700, color: '#e6b0a8', alpha: o1 }); }
    if (o2 > 0) { txt(ctx, it.la2 || '공개 목표', 0, -2, { font: 'serif', size: 54, color: LIGHT, alpha: o2 }); txt(ctx, it.lb2 || 'public goals', 0, 44, { font: 'sans', size: 40, weight: 700, color: GRAYT, alpha: o2 }); }
    ctx.restore();
  };
  X.SELF.nxand_sign = 0.01;

  // ================================================================ 8장 k89 · k118 · k115 · k116 — 저울
  // it: bl 팔 반 길이 · H 기둥 · tilt [[cue|초, 라디안]…] (+ = 오른쪽이 내려감) · a0 처음 기울기 · left right 'people5'|'share'|'none' · lin rin(cue|초)
  //     la lb 접시 아래 글 · lt(cue|초) 글이 나타남 · lb2 lbAt(cue|초) 오른쪽 글 바뀜 · la2 laAt · lcol rcol col2 · draw(0 = 처음부터) · fin
  D.nxand_scale = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, bl = it.bl || 330, H = it.H || 380, sl = it.str || 150, pr = it.pan || 120, a = fin(age, it.fin == null ? 0.8 : it.fin);
    let ang = it.a0 || 0, prev = ang;
    (it.tilt || []).forEach(([c, v]) => { const tc = tt(info, c, 0); ang += (v - prev) * spring(age - tc); prev = v; });
    ang += Math.sin(t * 0.9) * 0.006;
    const dr = it.draw === 0 ? 1 : E.inOutSine(seg(age, 0, it.draw || 1.0));
    ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 5.5, CH, 12);
    drawPaths(ctx, [[[0, H], [0, 0]], [[-120, H], [120, H]]], dr);
    const ends = [-1, 1].map((sd) => [Math.cos(ang) * bl * sd, Math.sin(ang) * bl * sd]);
    if (dr > 0.4) {
      const db = seg(dr, 0.4, 0.8); drawPaths(ctx, [[ends[0], [0, 0], ends[1]]], db);
      ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(20,22,28,1)'; ctx.beginPath(); ctx.arc(0, 0, 14, 0, TAU); ctx.fill(); chalk(ctx, 3, IVORY, 0); ctx.stroke();
    }
    const pans = [];
    if (dr > 0.7) ends.forEach(([ex, ey], j) => {                               // 줄과 접시 (늘 아래로)
      const py = ey + sl, pa = seg(dr, 0.7, 1); pans.push([ex, py]);
      ctx.save(); ctx.globalAlpha *= pa; chalk(ctx, 2.5, CH, 0);
      ctx.beginPath(); ctx.moveTo(ex, ey); ctx.lineTo(ex - pr * 0.8, py); ctx.moveTo(ex, ey); ctx.lineTo(ex + pr * 0.8, py); ctx.stroke();
      chalk(ctx, 5, CH, 8); ctx.beginPath(); ctx.ellipse(ex, py, pr, pr * 0.22, 0, 0, Math.PI); ctx.stroke(); ctx.beginPath(); ctx.moveTo(ex - pr, py); ctx.lineTo(ex + pr, py); ctx.stroke();
      ctx.restore();
    });
    const put = (kind, j, tin) => {
      if (!kind || kind === 'none' || !pans[j]) return;
      const f = E.outCubic(seg(age, tt(info, tin, 0.6), tt(info, tin, 0.6) + 0.6)); if (f <= 0) return;
      const [px, py] = pans[j];
      ctx.save(); ctx.globalAlpha *= f; ctx.translate(px, py - (1 - f) * 60);
      if (kind === 'people5') {
        for (let i = 0; i < 5; i++) { const x = (i - 2) * 42, y = -8; chalk(ctx, 3, 'rgba(169,205,226,0.95)', 8); ctx.fillStyle = 'rgba(14,16,20,0.95)';
          ctx.beginPath(); ctx.arc(x, y - 52, 13, 0, TAU); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x - 18, y); ctx.quadraticCurveTo(x - 16, y - 34, x, y - 36); ctx.quadraticCurveTo(x + 16, y - 34, x + 18, y); ctx.stroke(); }
      } else if (kind === 'share') {
        ctx.rotate(-0.06); ctx.fillStyle = 'rgba(40,34,18,0.96)'; rr(ctx, -64, -84, 128, 80, 6); ctx.fill();
        goldLine(ctx, 3.5, 0.95); rr(ctx, -64, -84, 128, 80, 6); ctx.stroke(); ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(232,199,90,0.6)'; ctx.lineWidth = 1.6; rr(ctx, -56, -76, 112, 64, 4); ctx.stroke();
        X.text(ctx, '1주', 0, -30, { font: 'serif', size: 40, weight: 800, color: GOLD });
      } else if (kind === 'weight') {
        ctx.fillStyle = 'rgba(30,28,26,0.96)'; chalk(ctx, 3, CH, 6); ctx.beginPath(); ctx.moveTo(-44, -4); ctx.lineTo(-30, -66); ctx.lineTo(30, -66); ctx.lineTo(44, -4); ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.arc(0, -76, 12, Math.PI, TAU); ctx.stroke();
      }
      ctx.restore();
    };
    put(it.left, 0, it.lin); put(it.right, 1, it.rin);
    const lab = (s, s2, at2, j, col) => {
      if (!s || !pans[j]) return;
      const t2 = at2 == null ? 1e9 : tt(info, at2, 1e9), sw = E.inOutSine(seg(age, t2, t2 + 0.7)), tl = tt(info, it.lt, 0), ap = seg(dr, 0.85, 1) * seg(age, tl, tl + 0.6);
      const [px, py] = pans[j];
      const o1 = 1 - seg(sw, 0, 0.45), o2 = seg(sw, 0.55, 1);
      if (o1 > 0) txt(ctx, s, px, py + 78, { size: 46, color: col || LIGHT, alpha: ap * o1 });
      if (o2 > 0 && s2) txt(ctx, s2, px, py + 78, { size: 46, color: it.col2 || GOLD, alpha: ap * o2 });
    };
    lab(it.la, it.la2, it.laAt, 0, it.lcol); lab(it.lb, it.lb2, it.lbAt, 1, it.rcol);
    ctx.restore();
  };
  X.SELF.nxand_scale = 0.01;

  // ---------------------------------------------------------------- 감시의 눈: off 에 감기고, on 에 다시 뜸
  // it: W 눈 폭 · off(cue|초) · on(cue|초) · fin
  D.nxand_eye = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.W || 220, h = W * 0.42, a = fin(age, it.fin == null ? 0.6 : it.fin);
    const to = tt(info, it.off, 1e9), tn = tt(info, it.on, 1e9), cl = E.inOutSine(seg(age, to, to + 0.9)) * (1 - E.inOutSine(seg(age, tn, tn + 0.9))), op = 1 - cl;
    const reopen = seg(age, tn, tn + 0.9);
    ctx.save(); ctx.globalAlpha *= a;
    const col = reopen > 0 ? GOLD : CH;
    if (op > 0.05) glow(ctx, 0, 0, W * 0.7, 0.18 * op, reopen > 0 ? '255,226,160' : '200,220,236');
    ctx.save(); ctx.beginPath(); ctx.moveTo(-W / 2, 0); ctx.quadraticCurveTo(0, -h * op, W / 2, 0); ctx.quadraticCurveTo(0, h, -W / 2, 0); ctx.closePath(); ctx.clip();
    if (op > 0.05) { ctx.fillStyle = reopen > 0 ? 'rgba(232,199,90,0.85)' : 'rgba(169,205,226,0.8)'; ctx.beginPath(); ctx.arc(0, 4, h * 0.55, 0, TAU); ctx.fill(); ctx.fillStyle = '#0d0e11'; ctx.beginPath(); ctx.arc(0, 4, h * 0.22, 0, TAU); ctx.fill(); }
    ctx.restore();
    chalk(ctx, 4, col, 10); ctx.beginPath(); ctx.moveTo(-W / 2, 0); ctx.quadraticCurveTo(0, -h * op, W / 2, 0); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-W / 2, 0); ctx.quadraticCurveTo(0, h, W / 2, 0); ctx.stroke();
    if (cl > 0.6) { ctx.lineWidth = 2.5; for (let i = -2; i <= 2; i++) { const x = i * W * 0.15; ctx.beginPath(); ctx.moveTo(x, h * 0.5 * cl * 0.5 + 6); ctx.lineTo(x * 1.1, h * 0.5 * cl * 0.5 + 22); ctx.stroke(); } }   // 감은 눈의 속눈썹
    ctx.restore();
  };
  X.SELF.nxand_eye = 0.01;

  // ================================================================ 8장 k84 — 판 위에 세워진 동전 하나가 흔들림 (계산된 내기)
  // it: r 반지름 · fin · plank 판 길이
  D.nxand_coin = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, r = it.r || 120, a = fin(age, it.fin == null ? 0.8 : it.fin), pl = it.plank || 520;
    const tilt = 0.11 * Math.sin(t * 1.9) + 0.03 * Math.sin(t * 3.7), turn = 0.55 + 0.35 * Math.sin(t * 0.55), thick = 22;
    ctx.save(); ctx.globalAlpha *= a;
    chalk(ctx, 4, CH, 8); ctx.beginPath(); ctx.moveTo(-pl / 2, 0); ctx.lineTo(pl / 2, 0); ctx.stroke();      // 판
    ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.beginPath(); ctx.moveTo(-pl / 2 + 20, 16); ctx.lineTo(pl / 2 - 20, 16); ctx.stroke();
    ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(0,0,0,0.5)'; ctx.beginPath(); ctx.ellipse(Math.sin(tilt) * r * 0.6, 4, r * 0.7, 9, 0, 0, TAU); ctx.fill();
    glow(ctx, 0, -r, r * 2.1, 0.2 * (0.85 + 0.15 * Math.sin(t * 1.3)));
    ctx.save(); ctx.rotate(tilt); ctx.translate(0, -r);
    const rx = r * Math.max(0.16, Math.abs(Math.cos(turn)));
    ctx.fillStyle = 'rgba(120,96,40,0.98)'; ctx.beginPath(); ctx.ellipse(thick * 0.5, 0, rx, r, 0, 0, TAU); ctx.fill();   // 두께
    ctx.fillRect(0, -r, thick * 0.5, 2 * r);
    const g = ctx.createLinearGradient(-rx, -r, rx, r); g.addColorStop(0, '#f5dc8c'); g.addColorStop(0.5, '#d6ac48'); g.addColorStop(1, '#8c6a26');
    ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(0, 0, rx, r, 0, 0, TAU); ctx.fill();
    ctx.strokeStyle = 'rgba(90,66,22,0.85)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(0, 0, rx * 0.82, r * 0.82, 0, 0, TAU); ctx.stroke();
    ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(0, -r * 0.28, rx * 0.22, r * 0.22, 0, 0, TAU); ctx.stroke();       // 가운데 무늬 (작은 원 + 줄)
    ctx.beginPath(); ctx.moveTo(-rx * 0.4, r * 0.25); ctx.lineTo(rx * 0.4, r * 0.25); ctx.moveTo(-rx * 0.3, r * 0.42); ctx.lineTo(rx * 0.3, r * 0.42); ctx.stroke();
    const sh = (Math.sin(t * 0.8) + 1) / 2;                                    // 천천히 지나가는 반사광
    ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, rx, r, 0, 0, TAU); ctx.clip(); const gx = M.lerp(-rx * 1.4, rx * 1.4, sh), g2 = ctx.createLinearGradient(gx - 40, -r, gx + 40, r);
    g2.addColorStop(0, 'rgba(255,250,230,0)'); g2.addColorStop(0.5, 'rgba(255,250,230,0.35)'); g2.addColorStop(1, 'rgba(255,250,230,0)'); ctx.fillStyle = g2; ctx.fillRect(-rx, -r, rx * 2, r * 2); ctx.restore();
    ctx.restore(); ctx.restore();
  };
  X.SELF.nxand_coin = 0.01;

  // ================================================================ 8장 k85 · k93 — 세 갈래 길: 만들지 않음(어둠) · 너무 빨리(붉은 낭떠러지) · 가운데 좁은 금빛 길
  // it: draw · l(cue|초) 왼쪽이 어두워짐 · r(cue|초) 오른쪽 붉게 · mid(cue|초) 가운데 금빛 · walk(cue|초) 빛이 걸어감 · press(cue|초) 좁은 길 양옆에 붉은 압력
  D.nxand_fork3 = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, dr = E.inOutSine(seg(age, 0, it.draw || 1.4)), Y0 = it.y0 || 330;
    const tl = tt(info, it.l, 1e9), tr = tt(info, it.r, 1e9), tm = tt(info, it.mid, 1e9), tw = tt(info, it.walk, 1e9), tp = tt(info, it.press, 1e9);
    const el = seg(age, tl, tl + 1.0), er = seg(age, tr, tr + 1.0), em = E.inOutSine(seg(age, tm, tm + 1.2)), ew = E.inOutSine(seg(age, tw, tw + 4.5)), ep = seg(age, tp, tp + 1.0);
    const trunk = [[[-70, Y0], [-60, 150]], [[70, Y0], [60, 150]]];               // 줄기 → 세 갈래 (바깥 가장자리는 줄기에서, 안쪽은 갈라지는 점에서)
    const left = [[[-60, 150], [-300, 30], [-640, -100]], [[-24, 126], [-270, -20], [-610, -150]]];
    const right = [[[60, 150], [330, 40], [600, -170]], [[24, 126], [300, -10], [570, -210]]];
    ctx.save();
    ctx.save(); chalk(ctx, 5, CH, 10); drawPaths(ctx, trunk, seg(dr, 0, 0.4)); ctx.globalAlpha *= 1 - 0.55 * el; drawPaths(ctx, left, seg(dr, 0.3, 1));
    ctx.setLineDash([10, 16]); chalk(ctx, 2.5, 'rgba(239,232,216,0.45)', 0); drawPaths(ctx, [[[0, Y0], [0, 140]], [[-42, 138], [-285, 5], [-625, -125]], [[42, 138], [315, 15], [585, -190]]], seg(dr, 0.4, 1)); ctx.setLineDash([]); ctx.restore();   // 길 가운데 점선
    if (el > 0) { const g = ctx.createRadialGradient(-640, -80, 0, -640, -80, 260); g.addColorStop(0, `rgba(4,4,6,${0.9 * el})`); g.addColorStop(1, 'rgba(4,4,6,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(-640, -80, 260, 0, TAU); ctx.fill();
      for (let i = 0; i < 5; i++) { const x = -560 + i * 34, y = -70 + Math.sin(i) * 16, f = 1 - seg(el, 0.2 + i * 0.12, 0.5 + i * 0.12); ctx.fillStyle = `rgba(255,226,160,${0.7 * f})`; ctx.beginPath(); ctx.arc(x, y, 5, 0, TAU); ctx.fill(); } }
    ctx.save(); chalk(ctx, 5, er > 0 ? `rgba(208,101,91,${0.6 + 0.4 * er})` : CH, 10); drawPaths(ctx, right, seg(dr, 0.3, 1)); ctx.restore();
    if (er > 0) { redLine(ctx, 4.5, er); ctx.beginPath(); ctx.moveTo(570, -210); ctx.lineTo(600, -170); ctx.lineTo(590, -130); ctx.lineTo(620, -100); ctx.lineTo(600, -60); ctx.lineTo(630, -30); ctx.stroke(); ctx.shadowBlur = 0;
      ctx.fillStyle = `rgba(208,101,91,${0.6 * er})`; for (let i = 0; i < 4; i++) { const yy = -40 + i * 40 + ((t * 30) % 40); ctx.fillRect(640 + i * 8, yy, 3, 10); } }
    const midL = [[-12, 126], [-12, -300]], midR = [[12, 126], [12, -300]];
    if (em > 0) { goldLine(ctx, 3.5, 0.95); drawPaths(ctx, [midL, midR], em); ctx.shadowBlur = 0; glow(ctx, 0, -300, 100 * em, 0.25 * em); }
    else { ctx.save(); chalk(ctx, 2.5, 'rgba(239,232,216,0.4)', 0); ctx.setLineDash([6, 10]); drawPaths(ctx, [midL, midR], dr); ctx.setLineDash([]); ctx.restore(); }
    if (ep > 0) for (let i = 0; i < 6; i++) { const sd = i % 2 ? 1 : -1, y = 160 - Math.floor(i / 2) * 150, x = sd * (60 + 10 * Math.sin(t * 1.2 + i)); redLine(ctx, 3, 0.7 * ep); ctx.beginPath(); ctx.moveTo(x + sd * 50, y - 20); ctx.lineTo(x, y); ctx.lineTo(x + sd * 50, y + 20); ctx.stroke(); ctx.shadowBlur = 0; }
    if (ew > 0 || em >= 1) {                                                   // 좁은 길을 걷는 빛
      const y = M.lerp(Y0 - 20, -260, ew), pul = 0.85 + 0.15 * Math.sin(t * 2.2);
      glow(ctx, 0, y, 80, 0.6 * pul); ctx.fillStyle = 'rgba(255,248,226,0.95)'; ctx.beginPath(); ctx.arc(0, y, 9, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxand_fork3 = 0.01;

  // ================================================================ 8장 k86 · k94 · 결말 k97 — 원근 경주 트랙
  // it: rx ry 바깥 타원 · lanes · draw · run 달리는 불빛 수 · erase(cue|초) 트랙이 지워짐 · fork(cue|초) 갈림길 여럿 · lose(cue|초) 불빛이 붉게 어두워짐
  //     seat(cue|초) 빈 심판석 · sx sy 심판석 자리 · star(cue|초) 별 하나 · stx sty · dim 전체 밝기 · speed
  const branchCache = {};
  D.nxand_track = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, rx = it.rx || 700, ry = it.ry || 210, nl = it.lanes || 4, lw = it.lw || 46, dr = it.draw === 0 ? 1 : E.inOutSine(seg(age, 0, it.draw || 1.6));
    const te = tt(info, it.erase, 1e9), tf = tt(info, it.fork, 1e9), tlo = tt(info, it.lose, 1e9), tse = tt(info, it.seat, 1e9), tst = tt(info, it.star, 1e9);
    const er = E.inOutSine(seg(age, te, te + 1.6)), fk = E.inOutSine(seg(age, tf, tf + 2.4)), lo = seg(age, tlo, tlo + 1.2), se = seg(age, tse, tse + 1.4), stp = seg(age, tst, tst + 2.0);
    const dim = it.dim == null ? 1 : it.dim, a = fin(age, it.fin == null ? 0.6 : it.fin);
    ctx.save(); ctx.globalAlpha *= a * dim;
    for (let i = 0; i <= nl; i++) {                                           // 레인 (앞쪽부터 지워짐)
      const ax = rx - i * lw, ay = ry - i * lw * 0.3, keep = 1 - er, a0 = Math.PI / 2 + Math.PI * er, a1 = Math.PI / 2 + TAU - Math.PI * er;
      if (keep <= 0.001) continue;
      chalk(ctx, i === 0 || i === nl ? 3.5 : 2, i === 0 || i === nl ? CH : 'rgba(239,232,216,0.45)', i === 0 ? 8 : 0);
      drawPaths(ctx, [ell(0, 0, ax, ay, a0, a1, 90)], dr);
    }
    if (dr > 0.8 && er < 1) { chalk(ctx, 3, `rgba(239,232,216,${0.7 * (1 - er)})`, 0); ctx.beginPath(); ctx.moveTo(0, ry - nl * lw * 0.3); ctx.lineTo(0, ry); ctx.stroke(); }   // 출발선
    const n = it.run == null ? 5 : it.run;
    for (let j = 0; j < n; j++) {                                              // 달리는 불빛 (꼬리)
      const lane = j % nl, ax = rx - (lane + 0.5) * lw, ay = ry - (lane + 0.5) * lw * 0.3, sp = (it.speed || 0.32) * (1 + 0.12 * Math.sin(j * 2.1)) * (1 - 0.85 * er);
      const th0 = Math.PI / 2 + j * 0.42 + (it.lead || 0) * j, th = th0 + (t * sp) % TAU, fa = seg(dr, 0.6, 1) * (1 - 0.6 * er);
      if (fa <= 0) continue;
      const rgb = lo > 0 ? '208,101,91' : j === 0 ? '255,226,160' : '239,232,216';
      for (let q = 6; q >= 0; q--) { const tq = th - q * 0.035, x = Math.cos(tq) * ax, y = Math.sin(tq) * ay; ctx.fillStyle = `rgba(${rgb},${fa * (1 - q / 7) * (1 - 0.5 * lo) * (y > 0 ? 1 : 0.6)})`; ctx.beginPath(); ctx.arc(x, y, (y > 0 ? 7 : 5) * (1 - q / 9), 0, TAU); ctx.fill(); }
      const x = Math.cos(th) * ax, y = Math.sin(th) * ay; glow(ctx, x, y, 34, 0.45 * fa * (1 - 0.6 * lo), rgb);
    }
    if (fk > 0) {                                                              // 갈림길 여럿 (트랙 둘레에서 바깥으로)
      const key = `${rx}:${ry}`, B = branchCache[key] || (branchCache[key] = (() => {
        const r = M.rng(86), out = [];
        for (let i = 0; i < 9; i++) {
          const an = (i / 9) * TAU + 0.3 + r() * 0.2, x0 = Math.cos(an) * rx * 0.75, y0 = Math.sin(an) * ry * 0.75, dx = Math.cos(an), dy = Math.sin(an) * 0.55, L = 200 + r() * 140;
          const mx = x0 + dx * L * 0.55, my = y0 + dy * L * 0.55, nx = -dy, ny = dx;
          out.push([[x0, y0], [mx, my], [mx + dx * L * 0.5 + nx * 70, my + dy * L * 0.5 + ny * 70]]);
          out.push([[mx, my], [mx + dx * L * 0.5 - nx * 70, my + dy * L * 0.5 - ny * 70]]);
        }
        return out;
      })());
      chalk(ctx, 3, 'rgba(239,232,216,0.85)', 8);
      B.forEach((ps, i) => { const f = seg(fk, (i % 9) * 0.05, (i % 9) * 0.05 + 0.6); drawPaths(ctx, [ps], f); if (f > 0.95) { const [ex, ey] = ps[ps.length - 1]; glow(ctx, ex, ey, 26, 0.5, i % 3 ? '239,232,216' : '255,226,160'); } });
    }
    if (se > 0) {                                                              // 빈 심판석 (높은 의자 · 사다리 · 위에서 비추는 빛)
      const sx = it.sx == null ? rx + 200 : it.sx, sy = it.sy == null ? -30 : it.sy, d2 = E.inOutSine(se), pul = 0.85 + 0.15 * Math.sin(t * 1.1);
      ctx.save(); ctx.translate(sx, sy);
      const g = ctx.createLinearGradient(0, -340, 0, 120); g.addColorStop(0, `rgba(255,236,190,${0.02 * d2})`); g.addColorStop(1, `rgba(255,236,190,${0.13 * d2 * pul})`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-30, -340); ctx.lineTo(30, -340); ctx.lineTo(150, 120); ctx.lineTo(-150, 120); ctx.closePath(); ctx.fill();
      chalk(ctx, 4, CH, 10);
      drawPaths(ctx, [[[-60, 110], [-40, -60]], [[60, 110], [40, -60]], [[-50, 40], [50, 40]], [[-46, -10], [46, -10]], [[-60, -60], [60, -60]], [[-50, -60], [-50, -150], [50, -150], [50, -60]], [[-60, -100], [-80, -100], [-80, -60]], [[60, -100], [80, -100], [80, -60]]], d2);
      ctx.restore();
    }
    if (stp > 0) {                                                             // 별 하나 (희미하게 빛남)
      const sx = it.stx == null ? 0 : it.stx, sy = it.sty == null ? -ry - 220 : it.sty, pul = 0.75 + 0.25 * Math.sin(t * 0.9);
      glow(ctx, sx, sy, 90 * stp, 0.35 * stp * pul, '255,240,210');
      ctx.strokeStyle = `rgba(255,244,220,${0.55 * stp * pul})`; ctx.lineWidth = 1.6;
      [[0, 1], [1, 0]].forEach(([u, v]) => { ctx.beginPath(); ctx.moveTo(sx - u * 46, sy - v * 46); ctx.lineTo(sx + u * 46, sy + v * 46); ctx.stroke(); });
      ctx.fillStyle = `rgba(255,250,236,${stp})`; ctx.beginPath(); ctx.arc(sx, sy, 4.5, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxand_track = 0.01;

  // ================================================================ 결말 k95 — 별하늘 아래 전파 망원경(분필) → 그 자리에 헌법 두루마리
  // it: S 크기 · draw · ping(cue|초) 하늘로 신호 · scroll(cue|초) 망원경이 물러나고 두루마리가 펼쳐짐 · fin
  D.nxand_dish = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, S = it.S || 1, dr = it.draw === 0 ? 1 : E.inOutSine(seg(age, 0, it.draw || 1.8)), a = fin(age, it.fin == null ? 0.8 : it.fin);
    const tp = tt(info, it.ping, 1e9), ts = tt(info, it.scroll, 1e9), sc = E.inOutSine(seg(age, ts, ts + 1.4)), un = E.inOutCubic(seg(age, ts + 0.6, ts + 2.4));
    ctx.save(); ctx.globalAlpha *= a; ctx.scale(S, S);
    ctx.save(); ctx.globalAlpha *= 1 - 0.85 * sc;
    chalk(ctx, 4.5, CH, 12);
    const dish = ell(0, -170, 230, 70, Math.PI * 0.05, Math.PI * 0.95, 40).map(([x, y]) => [x, y]);   // 아래로 오목한 접시 (기울어짐)
    ctx.save(); ctx.translate(0, -170); ctx.rotate(-0.42); ctx.translate(0, 170);
    drawPaths(ctx, [ell(0, -170, 230, 64, 0, Math.PI, 40), [[-230, -170], [230, -170]]], dr);
    drawPaths(ctx, [[[-150, -150], [0, -330]], [[150, -150], [0, -330]], [[0, -110], [0, -330]]], seg(dr, 0.4, 1));   // 받침대 · 수신기
    if (dr > 0.8) { ctx.beginPath(); ctx.arc(0, -338, 10, 0, TAU); ctx.stroke(); }
    const pg = seg(age, tp, tp + 3.0);
    if (pg > 0) for (let i = 0; i < 4; i++) { const u = (age - tp - i * 0.7) * 0.5; if (u <= 0 || u > 1) continue; ctx.strokeStyle = `rgba(169,205,226,${0.5 * (1 - u)})`; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(0, -338, 40 + u * 300, -Math.PI * 0.8, -Math.PI * 0.2); ctx.stroke(); }
    ctx.restore();
    chalk(ctx, 4.5, CH, 10);
    drawPaths(ctx, [[[-40, -120], [-120, 120]], [[40, -120], [120, 120]], [[-80, 20], [80, 20]], [[-170, 120], [170, 120]], [[0, -170], [0, -120]]], seg(dr, 0.2, 0.9));
    ctx.restore();
    if (un > 0) {                                                              // 헌법 두루마리 (양 끝 막대 · 줄글 · 금빛)
      const W = 420 * un, H = 300, y = -120, pul = 0.85 + 0.15 * Math.sin(t * 1.2);
      glow(ctx, 0, y, 380, 0.3 * un * pul);
      ctx.fillStyle = 'rgba(230,222,200,0.96)'; ctx.fillRect(-W / 2, y - H / 2, W, H);
      const g = ctx.createLinearGradient(-W / 2, 0, W / 2, 0); g.addColorStop(0, 'rgba(90,70,40,0.35)'); g.addColorStop(0.15, 'rgba(90,70,40,0)'); g.addColorStop(0.85, 'rgba(90,70,40,0)'); g.addColorStop(1, 'rgba(90,70,40,0.35)'); ctx.fillStyle = g; ctx.fillRect(-W / 2, y - H / 2, W, H);
      ctx.save(); ctx.beginPath(); ctx.rect(-W / 2 + 10, y - H / 2, W - 20, H); ctx.clip();
      const r = M.rng(95); ctx.fillStyle = 'rgba(40,36,30,0.55)';
      for (let i = 0; i < 9; i++) { let x = -190; const yy = y - H / 2 + 50 + i * 26, end = i === 8 ? 40 : 190; while (x < end) { const w = 18 + r() * 50; ctx.fillRect(x, yy, Math.min(w, end - x), 5); x += w + 9; } }
      ctx.restore();
      [-1, 1].forEach((sd) => { const x = sd * (W / 2 + 8); ctx.fillStyle = 'rgba(120,92,44,0.98)'; rr(ctx, x - 14, y - H / 2 - 26, 28, H + 52, 12); ctx.fill(); goldLine(ctx, 3, 0.9); rr(ctx, x - 14, y - H / 2 - 26, 28, H + 52, 12); ctx.stroke(); ctx.shadowBlur = 0; });
    }
    ctx.restore();
  };
  X.SELF.nxand_dish = 0.01;

  // ================================================================ 결말 k96 — 어두운 데이터센터 · 창마다 작은 불빛 (천재들의 나라) · 시간 화살표
  // it: W H 건물 · rows cols · draw · go(cue|초) 불이 켜지기 시작 · dur · tl(cue|초) 1~2년 금빛 화살표 · far(cue|초) 점선 연장 · ty 화살표 높이 · tw 금빛 길이 · fw 점선 길이
  const dcCache = {};
  D.nxand_dc = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.W || 1100, H = it.H || 340, R = it.rows || 5, C = it.cols || 18, dr = E.inOutSine(seg(age, 0, it.draw || 1.4));
    const tg = tt(info, it.go, 1.0), dur = it.dur || 6, tl = tt(info, it.tl, 1e9), tf = tt(info, it.far, 1e9);
    const key = `${R}:${C}`, ord = dcCache[key] || (dcCache[key] = (() => { const r = M.rng(96); return Array.from({ length: R * C }, () => r()); })());
    ctx.save();
    ctx.fillStyle = 'rgba(12,13,16,0.96)'; ctx.fillRect(-W / 2, -H, W, H);
    chalk(ctx, 4, CH, 10);
    drawPaths(ctx, [[[-W / 2 - 160, 0], [W / 2 + 160, 0]], [[-W / 2, 0], [-W / 2, -H], [W / 2, -H], [W / 2, 0]], [[-W / 2, -H], [-W / 2 + 60, -H - 50], [W / 2 + 60, -H - 50], [W / 2, -H]], [[W / 2 + 60, -H - 50], [W / 2 + 60, -50], [W / 2, 0]]], dr);
    const cw = (W - 80) / C, chh = (H - 70) / R, on = (u) => E.inOutSine(seg(age, tg + Math.pow(u, 0.8) * dur, tg + Math.pow(u, 0.8) * dur + 0.6));
    for (let rI = 0; rI < R; rI++) for (let c = 0; c < C; c++) {
      const x = -W / 2 + 40 + c * cw, y = -H + 40 + rI * chh, f = seg(dr, 0.5, 1); if (f <= 0) continue;
      const l = on(ord[rI * C + c]), pul = 0.85 + 0.15 * Math.sin(t * (0.8 + ord[rI * C + c]) + c);
      ctx.fillStyle = l > 0 ? `rgba(255,${200 + 30 * l},${120 + 60 * l},${(0.25 + 0.7 * l) * pul})` : `rgba(239,232,216,${0.06 * f})`;
      ctx.fillRect(x + 4, y + 4, cw - 10, chh - 14);
      if (l > 0.5) glow(ctx, x + cw / 2, y + chh / 2, cw * 0.9, 0.12 * l * pul);
    }
    const ty = it.ty == null ? 110 : it.ty, x0 = it.tx == null ? -W / 2 : it.tx, tw = it.tw || 300, fw = it.fw || 760;
    const e1 = E.inOutSine(seg(age, tl, tl + 1.0)), e2 = E.inOutSine(seg(age, tf, tf + 1.6));
    if (e1 > 0) { goldLine(ctx, 6, 0.95); ctx.beginPath(); ctx.moveTo(x0, ty); ctx.lineTo(x0 + tw * e1, ty); ctx.stroke(); ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(255,236,190,1)'; ctx.beginPath(); ctx.arc(x0, ty, 8, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.arc(x0 + tw * e1, ty, 7, 0, TAU); ctx.fill(); }
    if (e2 > 0) { ctx.setLineDash([12, 12]); const g = ctx.createLinearGradient(x0 + tw, 0, x0 + tw + fw, 0); g.addColorStop(0, 'rgba(239,232,216,0.8)'); g.addColorStop(1, 'rgba(239,232,216,0)'); ctx.strokeStyle = g; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(x0 + tw + 14, ty); ctx.lineTo(x0 + tw + 14 + fw * e2, ty); ctx.stroke(); ctx.setLineDash([]); }
    ctx.restore();
  };
  X.SELF.nxand_dc = 0.01;

  // ================================================================ (예비) 6장 '연습장' 울타리 작은 그림 — 담당 c 의 조각이 있으면 그것을 씀
  // it: W H · draw · leak(cue|초) 틈으로 새어 나가는 선
  D.nxand_fence = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.W || 420, H = it.H || 150, dr = it.draw === 0 ? 1 : E.inOutSine(seg(age, 0, it.draw || 1.2)), tk = tt(info, it.leak, 0.6), lk = E.inOutSine(seg(age, tk, tk + 1.4));
    const sk = 0.45, P = (u, v) => [-W / 2 + u * W + v * H * sk, H / 2 - v * H];   // 원근 바닥 (u 가로, v 깊이)
    ctx.save(); chalk(ctx, 3, CH, 8);
    const gapU = 0.62, rails = [];
    [[0, 0, gapU - 0.06, 0], [gapU + 0.06, 0, 1, 0], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 0, 0]].forEach(([u0, v0, u1, v1]) => rails.push([P(u0, v0), P(u1, v1)]));
    drawPaths(ctx, rails.map(([a, b]) => [[a[0], a[1] - 40], [b[0], b[1] - 40]]), dr);
    drawPaths(ctx, rails.map(([a, b]) => [[a[0], a[1] - 18], [b[0], b[1] - 18]]), dr);
    ctx.lineWidth = 2.6;
    for (let i = 0; i <= 10; i++) { const u = i / 10; if (Math.abs(u - gapU) < 0.07 || u / 1 > dr) continue; [[u, 0], [u, 1]].forEach(([uu, vv]) => { const [x, y] = P(uu, vv); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - 52); ctx.stroke(); }); }
    for (let i = 1; i < 4; i++) { const v = i / 4; [[0, v], [1, v]].forEach(([uu, vv]) => { const [x, y] = P(uu, vv); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - 52); ctx.stroke(); }); }
    if (lk > 0) { const [gx, gy] = P(gapU, 0), path = [[gx - 60, gy - 60], [gx, gy - 20], [gx + 60, gy + 30], [gx + 200, gy + 50]]; redLine(ctx, 3.5, 0.9); drawPaths(ctx, [path], lk); ctx.shadowBlur = 0; const [hx, hy] = headAt(path, lk); glow(ctx, hx, hy, 30, 0.6, '208,101,91'); }
    ctx.restore();
  };
  X.SELF.nxand_fence = 0.01;
  // ---------------------------------------------------------------- 8장 k93 — 좁은 길 양옆으로 밀려드는 붉은 화살 (비난)
  // it: ys [[y, 쪽(-1|1), cue|초]…] · gap 길까지 거리
  D.nxand_press = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, gap = it.gap || 70;
    (it.ys || []).forEach(([y, sd, c], i) => {
      const tc = tt(info, c, 0.3 * i), f = E.outCubic(seg(age, tc, tc + 0.7)); if (f <= 0) return;
      const x = sd * (gap + 140 * (1 - f) + 8 * Math.sin(t * 1.4 + i));
      redLine(ctx, 4, 0.85 * f);
      for (let j = 0; j < 2; j++) { const xx = x + sd * j * 34; ctx.beginPath(); ctx.moveTo(xx + sd * 44, y - 26); ctx.lineTo(xx, y); ctx.lineTo(xx + sd * 44, y + 26); ctx.stroke(); }
      ctx.shadowBlur = 0;
    });
  };
  X.SELF.nxand_press = 0.01;

  // ---------------------------------------------------------------- 8장 k90 — 조금씩 내놓기: 문에서 작은 빛 꾸러미가 하나씩 나와 사람 점들 사이로 가고, 사람 점이 조금씩 밝아짐
  // it: W · go(cue|초) · n 꾸러미 수 · every 간격(초) · crowd 사람 점 수
  D.nxand_drip = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.W || 640, tg = tt(info, it.go, 0.8), n = it.n || 6, ev = it.every || 0.9, dr = E.inOutSine(seg(age, 0, 1.0)), a = fin(age, 0.6);
    const gx = -W / 2, R = M.rng(90), crowd = Array.from({ length: it.crowd || 34 }, () => [-W * 0.05 + R() * W * 0.55, -110 + R() * 220, R()]);
    ctx.save(); ctx.globalAlpha *= a;
    chalk(ctx, 4, CH, 10); drawPaths(ctx, [[[gx - 50, 90], [gx - 50, -60], [gx, -110], [gx + 50, -60], [gx + 50, 90]], [[gx - 120, 90], [W / 2 + 40, 90]]], dr);
    const arrived = Math.max(0, Math.min(n, (age - tg) / ev - 1.2));
    crowd.forEach(([x, y, z], i) => {
      const lit = Math.max(0, Math.min(1, arrived / n - z * 0.35)) , pul = 0.85 + 0.15 * Math.sin(t * 1.2 + i);
      if (lit > 0.05) glow(ctx, x, y, 22, 0.35 * lit * pul);
      ctx.fillStyle = `rgba(${Math.round(M.lerp(239, 255, lit))},${Math.round(M.lerp(232, 222, lit))},${Math.round(M.lerp(216, 150, lit))},${0.35 + 0.6 * lit})`; ctx.beginPath(); ctx.arc(x, y, 5.5, 0, TAU); ctx.fill();
    });
    for (let i = 0; i < n; i++) {                                           // 꾸러미: 하나씩, 천천히
      const ts = tg + i * ev, u = E.inOutSine(seg(age, ts, ts + 1.8)); if (u <= 0 || u >= 1) continue;
      const x = M.lerp(gx, W * 0.1 + (i % 3) * 70, u), y = -20 - Math.sin(u * Math.PI) * 60 + (i % 2) * 30;
      glow(ctx, x, y, 34, 0.55); ctx.fillStyle = 'rgba(255,236,190,0.95)'; rr(ctx, x - 8, y - 8, 16, 16, 3); ctx.fill();
    }
    if (age > tg) glow(ctx, gx, -10, 70, 0.3 * (0.85 + 0.15 * Math.sin(t * 2)));
    ctx.restore();
  };
  X.SELF.nxand_drip = 0.01;

  // ---------------------------------------------------------------- 결말 k97 — 트랙 바깥의 빈 심판석 + 별 하나 (트랙 없이)
  // it: at(cue|초) 의자 · star(cue|초) · stx sty 별 자리(상대)
  D.nxand_seat = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.at, 0), se = seg(age, ta, ta + 1.4), tst = tt(info, it.star, 1e9), stp = seg(age, tst, tst + 2.0);
    if (se > 0) {
      const d2 = E.inOutSine(se), pul = 0.85 + 0.15 * Math.sin(t * 1.1);
      const g = ctx.createLinearGradient(0, -340, 0, 120); g.addColorStop(0, `rgba(255,236,190,${0.02 * d2})`); g.addColorStop(1, `rgba(255,236,190,${0.13 * d2 * pul})`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-30, -340); ctx.lineTo(30, -340); ctx.lineTo(150, 120); ctx.lineTo(-150, 120); ctx.closePath(); ctx.fill();
      chalk(ctx, 4, CH, 10);
      drawPaths(ctx, [[[-60, 110], [-40, -60]], [[60, 110], [40, -60]], [[-50, 40], [50, 40]], [[-46, -10], [46, -10]], [[-60, -60], [60, -60]], [[-50, -60], [-50, -150], [50, -150], [50, -60]], [[-60, -100], [-80, -100], [-80, -60]], [[60, -100], [80, -100], [80, -60]]], d2);
      ctx.shadowBlur = 0;
    }
    if (stp > 0) {
      const sx = it.stx || 0, sy = it.sty == null ? -460 : it.sty, pul = 0.75 + 0.25 * Math.sin(t * 0.9);
      glow(ctx, sx, sy, 90 * stp, 0.35 * stp * pul, '255,240,210');
      ctx.strokeStyle = `rgba(255,244,220,${0.55 * stp * pul})`; ctx.lineWidth = 1.6;
      [[0, 1], [1, 0]].forEach(([u, v]) => { ctx.beginPath(); ctx.moveTo(sx - u * 46, sy - v * 46); ctx.lineTo(sx + u * 46, sy + v * 46); ctx.stroke(); });
      ctx.fillStyle = `rgba(255,250,236,${stp})`; ctx.beginPath(); ctx.arc(sx, sy, 4.5, 0, TAU); ctx.fill();
    }
  };
  X.SELF.nxand_seat = 0.01;

  // ================================================================ v1.4 (2026-11-12) 8장 k89 — 저울 대신 동전 하나의 앞뒤 (지배 구조의 두 얼굴, 뒤 k84 의 세워진 동전과 이어짐)
  // it: r 반지름 · flip(cue|초) 앞면(사람 점 다섯) → 뒷면(주식 1주 · 50.1%) 으로 천천히 돎 · fin
  D.nxand_coin2 = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, r = it.r || 170, a = fin(age, it.fin == null ? 0.8 : it.fin), tf = tt(info, it.flip, 1e9);
    const ph = E.inOutSine(seg(age, tf, tf + 1.6)) * Math.PI, sx = Math.cos(ph), back = sx < 0, rx = r * Math.max(0.04, Math.abs(sx));
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, 0, r * 2.0, 0.2 * (0.85 + 0.15 * Math.sin(t * 1.2)));
    ctx.fillStyle = 'rgba(120,96,40,0.98)'; ctx.beginPath(); ctx.ellipse(10 * Math.sign(sx || 1), 6, rx, r, 0, 0, TAU); ctx.fill();
    const g = ctx.createLinearGradient(-rx, -r, rx, r); g.addColorStop(0, '#f5dc8c'); g.addColorStop(0.5, '#d6ac48'); g.addColorStop(1, '#8c6a26');
    ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(0, 0, rx, r, 0, 0, TAU); ctx.fill();
    ctx.strokeStyle = 'rgba(90,66,22,0.85)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(0, 0, rx * 0.86, r * 0.86, 0, 0, TAU); ctx.stroke();
    ctx.save(); ctx.scale(Math.max(0.04, Math.abs(sx)), 1); ctx.strokeStyle = 'rgba(70,50,16,0.95)'; ctx.fillStyle = 'rgba(70,50,16,0.95)'; ctx.lineWidth = 6; ctx.lineCap = 'round';
    if (!back) {
      for (let i = 0; i < 5; i++) { const x = (i - 2) * 50, y = 34; ctx.beginPath(); ctx.arc(x, y - 58, 15, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.moveTo(x - 20, y + 4); ctx.quadraticCurveTo(x - 18, y - 36, x, y - 38); ctx.quadraticCurveTo(x + 18, y - 36, x + 20, y + 4); ctx.stroke(); }
    } else {
      ctx.lineWidth = 5; rr(ctx, -78, -64, 156, 96, 8); ctx.stroke();
      X.text(ctx, '1주', 0, -2, { font: 'serif', size: 52, weight: 800, color: 'rgba(70,50,16,0.95)' });
      X.text(ctx, '50.1%', 0, 92, { font: 'serif', size: 50, weight: 800, color: 'rgba(70,50,16,0.95)' });
    }
    ctx.restore();
    const sh = (Math.sin(t * 0.8) + 1) / 2;
    ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, rx, r, 0, 0, TAU); ctx.clip(); const gx = M.lerp(-rx * 1.4, rx * 1.4, sh), g2 = ctx.createLinearGradient(gx - 40, -r, gx + 40, r);
    g2.addColorStop(0, 'rgba(255,250,230,0)'); g2.addColorStop(0.5, 'rgba(255,250,230,0.3)'); g2.addColorStop(1, 'rgba(255,250,230,0)'); ctx.fillStyle = g2; ctx.fillRect(-rx, -r, rx * 2, r * 2); ctx.restore();
    ctx.restore();
  };
  X.SELF.nxand_coin2 = 0.01;
})();
