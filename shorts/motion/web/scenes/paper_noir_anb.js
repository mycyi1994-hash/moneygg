// 앤트로픽 편 화면 담당 b 전용 조각 (3장 '이웃집 와이파이' · 4장 '같은 날의 출발선'): 이름은 모두 nxanb_ 로 시작, eps/_an_vis_b.py 에서 씀.
// 공통 조각은 paper_noir.js · 오픈AI 편(paper_noir_g*.js · _h*.js)·엔비디아 편(paper_noir_nv*.js) 조각도 이름 그대로 불러 씀 (고치지 않음).
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. 절대 좌표를 받는 조각은 it.x, it.y 를 빼서 씀. cue 시각은 info.at('이름') (조각 시작 기준 초).
// 시각 값(cue|초)은 어디서나 세 가지: 숫자 = 조각 시작 기준 초 · '낱말 이름' = 이 비트의 cue · '@표시' = 다른 비트에 놓은 nxanb_mark(id='표시')의 시각
//   (한 장면(group)을 조각 하나로 끝까지 이어 그릴 때: 첫 비트에 큰 조각 하나, 뒤 비트마다 보이지 않는 표시만 놓음)
//
//   nxanb_wifi    ★ 이 편 핵심 예시(3장 k30~k34, 한 장면): 이웃한 두 집 · 와이파이 · 하늘의 AI 빛 · 말풍선이
//                 ①질문 → ②해로운 답(낮은 빨강) → ③스스로 비평(돋보기 · 금빛 점선) → ④고쳐 쓰기(빨간 말풍선에 줄, 미색 새 말풍선) → ⑤다시 학습(질문과 고친 답이 짝지어 AI 빛 속으로, 고리 화살표)
//                 으로 바뀜 + 아래 '논문 원문' 인화 조각(그 단계의 줄에 형광펜) + 위 단계 띠. 6장 k74 에서 다시 부름 (매개변수는 아래 머리말)
//   nxanb_bubble  ★ 말풍선 하나: 'ask' 질문 · 'bad' 해로운 답 · 'crit' 비평(금빛 점선 생각 풍선, lens 에 돋보기) · 'fix' 고친 답(미색) · 'note' 쪽지 · 'hole' 빈 칸
//   nxanb_mark    보이지 않는 시각 표시 (id) — 앞 비트의 조각이 '@id' 로 이 시각을 씀
//   nxanb_tag     어두운 쪽지(날짜·이름표): 금빛·미색·붉은 테두리, 핀
//   nxanb_judge   답 두 장 + 심판(사람 실루엣 → 지우개로 지워지고 원칙 두루마리 / AI 저울) + 고른 답이 신경망으로 (k28·k29·k36)
//   nxanb_deck    원칙 카드 16장이 고리로 돌다 빛이 한 장에 멈추고 그 카드가 앞으로 → 작은 질문 점 수천 개가 차례로 고쳐짐 (k35)
//   nxanb_lock    입을 닫은 말풍선(자물쇠)이 지우개로 지워짐 (k37)
//   nxanb_page    다시 조판한 인화 문서 한 장 (헌법 원문 CC0 · 짧은 인용): 줄마다 형광펜 · 한 줄만 금빛(나머지 어둡게) · 보는 곳이 옮겨 감
//   nxanb_scroll  원칙 카드 묶음이 빛 알갱이로 녹아 긴 편지(두루마리)로 펼쳐짐 + 받는 이 'Claude' (k40)
//   nxanb_copies  문서에서 작은 쪽 사본이 날아가 '학습 자료' 더미로 쌓이고, 더미에서 빛 고리가 AI 로 돌아감 (k41)
//   nxanb_light   두루마리를 품은 작은 불빛(회사): 움직이고 멈춤 · 긴 그림자 (k45 · k49 · k54)
//   nxanb_fork    어두운 시장 거리(원근 분필 선)가 두 갈래로 — 끝에 빈 쪽지 둘 (k45)
//   nxanb_track   원근 트랙의 출발선 위 두 불빛이 나란히 (k46)
//   nxanb_term    터미널 창 선 그림에 코드 줄이 빠르게 채워지며 위로 흐름 (k48)
//   nxanb_stairs  계단 막대가 차례로 솟음 (금빛 막대 · 값 · 날짜) (k48 · k111)
//   nxanb_city    빌딩 실루엣 n개 중 몇 개에 차례로 불이 켜짐 (k111)
//   nxanb_piles   날짜 띠 위로 책 더미 셋이 차례로 쌓임 (k49)
//   nxanb_blocks  무거운 돌 셋이 차례로 떨어져 쌓임 (k50)
//   nxanb_scan    책 제본이 뜯기고 쪽이 스캐너 빛을 지나 디지털 빛으로, 종이는 바닥으로 (k51)
//   nxanb_balance 분필 저울 두 접시 (왼쪽 금빛 표시 · 오른쪽 붉은 표시) (k51)
//   nxanb_shelf   작은 책 수백 권이 물결처럼 놓이고 한 권이 금빛으로 커짐 (k53)
//   nxanb_ground  원근 밤 바닥 + 긴 분필 선이 그어짐 (+ 뒤쪽 넘어 버린 붉은 점선) (k54)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease, lerp = M.lerp;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', RED = '#d0655b', LIGHT = '#f3efe6', GRAY = '#a7a296', INKD = '#1d1b17';
  const IV = '239,232,216', GD = '232,199,90', RD = '208,101,91', TL = '127,179,200', WM = '255,200,120';
  const clamp01 = (v) => Math.max(0, Math.min(1, v));

  // ---------------------------------------------------------------- 시각: 숫자 · cue · '@표시'
  let MB = null, MM = {};
  function markAbs(id) {
    const BB = X.S.B || [];
    if (MB !== BB || MM.__n !== BB.length) {
      MB = BB; MM = { __n: BB.length };
      BB.forEach((bj) => (bj.vis.items || []).forEach((it) => {
        if (it.type !== 'nxanb_mark' || it.id == null) return;
        const v = it.t, at = typeof v === 'number' ? v : v == null ? 0 : (bj.vis.at && bj.vis.at[v] != null ? bj.vis.at[v] : 0);
        MM[it.id] = bj.t0 + at + (it.dt || 0);
      }));
    }
    return MM[id];
  }
  const tt = (info, v, d = 0) => {
    if (v == null || v === false) return d;
    if (typeof v === 'string') {
      if (v[0] === '@') { const a = markAbs(v.slice(1)); return a == null || !info ? d : a - (info.t - info.age); }
      return info && info.at ? info.at(v) : d;
    }
    return +v;
  };
  const has = (v) => v != null && v !== false;

  // ---------------------------------------------------------------- 그리기 도우미
  const chalk = (ctx, a = 1, w = 3, col = IV) => {
    ctx.strokeStyle = `rgba(${col},${0.92 * a})`; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.shadowBlur = 10; ctx.shadowColor = `rgba(${col},0.35)`;
  };
  const glow = (ctx, x, y, r, rgb, a) => {
    if (a <= 0 || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const line = (ctx, P) => { ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) ctx.lineTo(P[i][0], P[i][1]); ctx.stroke(); };
  const plen = (ps) => { let l = 0; for (let i = 1; i < ps.length; i++) l += Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]); return l; };
  function paths(ctx, list, p) {                                    // 여러 꺾은선을 길이 따라 p(0~1) 만큼
    let bud = clamp01(p) * list.reduce((a, ps) => a + plen(ps), 0);
    list.forEach((ps) => {
      if (bud <= 0 || ps.length < 2) return;
      ctx.beginPath(); ctx.moveTo(ps[0][0], ps[0][1]);
      for (let i = 1; i < ps.length && bud > 0; i++) {
        const [ax, ay] = ps[i - 1], [bx, by] = ps[i], l = Math.hypot(bx - ax, by - ay), u = Math.min(1, bud / Math.max(1e-6, l));
        ctx.lineTo(ax + (bx - ax) * u, ay + (by - ay) * u); bud -= l;
      }
      ctx.stroke();
    });
  }
  const say = (ctx, s, x, y, o) => X.text(ctx, s, x, y, o);
  const measure = (ctx, s, o) => X.text(ctx, s, 0, -99999, Object.assign({}, o, { alpha: 0 }));
  const lab = (ctx, s, x, y, size = 40, color = LIGHT, o = {}) => say(ctx, s, x, y, Object.assign({ font: 'hand', size, color }, o));
  const rrect = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
  const fadeIn = (age, it, d = 0.6) => E.outCubic(seg(age, 0, it.fin == null ? d : Math.max(0.01, it.fin)));
  const quad = (a, c, b, u) => [(1 - u) * (1 - u) * a[0] + 2 * (1 - u) * u * c[0] + u * u * b[0], (1 - u) * (1 - u) * a[1] + 2 * (1 - u) * u * c[1] + u * u * b[1]];
  const hash = (i, s = 1) => { const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };
  function dotted(ctx, P, a, col = IV, w = 2.4, gap = [3, 9], off = 0) {
    ctx.save(); chalk(ctx, a, w, col); ctx.shadowBlur = 0; ctx.setLineDash(gap); ctx.lineDashOffset = off; line(ctx, P); ctx.restore();
  }
  function arrowHead(ctx, x, y, ang, s = 14) {
    line(ctx, [[x + Math.cos(ang + 2.6) * s, y + Math.sin(ang + 2.6) * s], [x, y], [x + Math.cos(ang - 2.6) * s, y + Math.sin(ang - 2.6) * s]]);
  }
  function figureBust(ctx, x, y, s, a, col = IV, fill = 'rgba(14,15,18,0.9)') {   // 사람 상반신 실루엣 (머리 가운데 x,y · 크기 s)
    ctx.save();
    ctx.fillStyle = fill; chalk(ctx, a, Math.max(2, 3 * s), col);
    ctx.beginPath(); ctx.arc(x, y, 34 * s, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x - 78 * s, y + 118 * s); ctx.quadraticCurveTo(x - 74 * s, y + 46 * s, x, y + 44 * s);
    ctx.quadraticCurveTo(x + 74 * s, y + 46 * s, x + 78 * s, y + 118 * s); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.restore();
  }

  // ================================================================ 말풍선 (공통)
  const BUB = {
    ask: { ln: IV, fill: 'rgba(15,17,21,0.92)', tx: LIGHT },
    bad: { ln: RD, fill: 'rgba(50,18,17,0.92)', tx: '#f4d3cc' },
    crit: { ln: GD, fill: 'rgba(30,26,13,0.93)', tx: '#f5e1a3', dash: [13, 9] },
    fix: { ln: IV, fill: 'rgba(238,231,214,0.98)', tx: INKD },
    note: { ln: '214,190,112', fill: 'rgba(226,208,140,0.98)', tx: '#2a2416' },
    hole: { ln: IV, fill: 'rgba(15,17,21,0.25)', tx: GRAY, dash: [8, 10] },
  };
  // o: x y 가운데(같은 좌표계) · w h · kind · lines [글…] · size · tail [x,y] 꼬리가 가리키는 곳 · trail 생각 풍선(작은 동그라미) ·
  //    p 나타남 0~1 · ty 글 쳐짐 0~1 · strike 0~1(줄마다 붉은 줄) · dim 0~1 · lens 0~1(돋보기가 왼→오, 지나간 글 밑에 금빛 줄) · sc 크기 · rot · ta 꼬리 진하기 0~1
  function bubble(ctx, o) {
    const S = BUB[o.kind] || BUB.ask, p = clamp01(o.p == null ? 1 : o.p);
    if (p <= 0.001) return;
    const w = o.w || 560, h = o.h || 140, r = Math.min(30, h / 3);
    const sc = (o.sc || 1) * (o.kind === 'note' ? 1 + 0.25 * (1 - E.outCubic(p)) : 0.84 + 0.16 * E.outBack(p));
    ctx.save(); ctx.translate(o.x, o.y);
    ctx.globalAlpha *= Math.min(1, p * 1.8) * (1 - 0.62 * clamp01(o.dim || 0));
    if (o.rot) ctx.rotate(o.rot);
    ctx.scale(sc, sc);
    let tail = null, conn = null;
    const ta = o.ta == null ? 1 : clamp01(o.ta);
    if (o.tail && ta > 0) {
      const ux = (o.tail[0] - o.x) / sc, uy = (o.tail[1] - o.y) / sc, L = Math.hypot(ux, uy) || 1, nx = ux / L, ny = uy / L, tp = E.outCubic(seg(p, 0.3, 1));
      if (o.trail) {
        const k = Math.min((w / 2) / Math.max(1e-6, Math.abs(nx)), (h / 2) / Math.max(1e-6, Math.abs(ny))), reach = Math.min(L - k, o.tl || 70) * tp;
        tail = { trail: true, bx: nx * k, by: ny * k, nx, ny, reach };
        if (L - k > reach + 12 && tp > 0.9) conn = [[nx * (k + reach), ny * (k + reach)], [ux, uy]];
      } else {
        const bw = Math.min(22, w * 0.06), horiz = Math.abs(ny) * (w / 2) >= Math.abs(nx) * (h / 2);
        let bx, by, ex, ey, a, b;
        if (horiz) { by = Math.sign(ny) * h / 2; bx = Math.max(-w / 2 + r + bw, Math.min(w / 2 - r - bw, nx / Math.max(1e-6, Math.abs(ny)) * h / 2)); ex = 0; ey = Math.sign(ny); a = [bx - bw, by]; b = [bx + bw, by]; }
        else { bx = Math.sign(nx) * w / 2; by = Math.max(-h / 2 + r + bw, Math.min(h / 2 - r - bw, ny / Math.max(1e-6, Math.abs(nx)) * w / 2)); ex = Math.sign(nx); ey = 0; a = [bx, by - bw]; b = [bx, by + bw]; }
        const dx = ux - bx, dy = uy - by, dl = Math.hypot(dx, dy) || 1, reach = Math.min(dl, o.tl || 70) * tp, c = [bx + dx / dl * reach, by + dy / dl * reach];
        tail = { a, b, c, ex, ey };
        if (dl > reach + 12 && tp > 0.9) conn = [c, [ux, uy]];
      }
    }
    ctx.save(); ctx.fillStyle = S.fill; ctx.shadowBlur = 28; ctx.shadowColor = `rgba(${S.ln},0.32)`;
    rrect(ctx, -w / 2, -h / 2, w, h, r); ctx.fill(); ctx.restore();
    ctx.save(); chalk(ctx, 1, 3.2, S.ln); if (S.dash) ctx.setLineDash(S.dash);
    rrect(ctx, -w / 2, -h / 2, w, h, r); ctx.stroke(); ctx.setLineDash([]);
    if (tail && !tail.trail) {                                          // 꼬리: 테두리를 덮고(안쪽으로 조금) 두 옆선만 그림
      ctx.save(); ctx.globalAlpha *= ta; ctx.shadowBlur = 0; ctx.fillStyle = S.fill.replace(/[\d.]+\)$/, '1)');
      const ia = [tail.a[0] - tail.ex * 5, tail.a[1] - tail.ey * 5], ib = [tail.b[0] - tail.ex * 5, tail.b[1] - tail.ey * 5];
      ctx.beginPath(); ctx.moveTo(...ia); ctx.lineTo(...tail.c); ctx.lineTo(...ib); ctx.closePath(); ctx.fill();
      chalk(ctx, 1, 3.2, S.ln); line(ctx, [tail.a, tail.c, tail.b]); ctx.restore();
    }
    if (tail && tail.trail) { ctx.save(); ctx.globalAlpha *= ta; [[14, 11], [38, 7.5], [58, 5]].forEach(([d, rr]) => { if (d > tail.reach + 8) return; ctx.beginPath(); ctx.arc(tail.bx + tail.nx * d, tail.by + tail.ny * d, rr, 0, TAU); ctx.fillStyle = S.fill; ctx.fill(); ctx.stroke(); }); ctx.restore(); }
    ctx.restore();
    if (conn) dotted(ctx, conn, 0.5 * ta, S.ln, 2.2);
    // 글
    const lines = o.lines || [], size = o.size || 40, lh = size * 1.3, n = lines.length;
    const tot = lines.reduce((a, s) => a + Array.from(s).length, 0), show = o.ty == null ? tot : Math.floor(clamp01(o.ty) * tot + 1e-6);
    let left = show;
    const y0 = -(n - 1) * lh / 2 + size * 0.36, boxes = [];
    lines.forEach((s, i) => {
      const ch = Array.from(s), part = ch.slice(0, Math.max(0, left)).join(''); left -= ch.length;
      const oo = { font: 'serif', size, weight: 700, color: S.tx, maxW: w - 48 };
      const ww = Math.min(w - 48, measure(ctx, s, oo));
      boxes.push([-ww / 2, y0 + i * lh, ww]);
      if (part) say(ctx, part, -ww / 2, y0 + i * lh, Object.assign({}, oo, { align: 'left' }));
    });
    if (o.strike > 0) {                                                // 줄마다 붉은 줄이 그어짐
      ctx.save(); chalk(ctx, 1, 5, RD); ctx.shadowBlur = 12;
      boxes.forEach(([x0, yy, ww], i) => { const sp = seg(o.strike, i / n * 0.7, i / n * 0.7 + 0.5); if (sp > 0) line(ctx, [[x0 - 10, yy - size * 0.3], [x0 - 10 + (ww + 20) * E.inOutSine(sp), yy - size * 0.3 - 4 * sp]]); });
      ctx.restore();
    }
    if (o.lens > 0) {                                                  // 돋보기: 왼→오로 훑고, 지나간 글 밑에 금빛 줄
      const lp = E.inOutSine(clamp01(o.lens)), R = Math.min(h * 0.46, 64), lx = lerp(-w / 2 + R * 0.6, w / 2 - R * 0.9, lp);
      ctx.save(); chalk(ctx, 0.95, 3, GD);
      boxes.forEach(([x0, yy, ww]) => { const xe = Math.min(x0 + ww, lx); if (xe > x0) line(ctx, [[x0, yy + size * 0.2], [xe, yy + size * 0.2]]); });
      ctx.restore();
      ctx.save(); glow(ctx, lx, 0, R * 1.2, GD, 0.16); chalk(ctx, 1, 4.5, GD); ctx.beginPath(); ctx.arc(lx, 0, R, 0, TAU); ctx.stroke();
      ctx.lineWidth = 7; line(ctx, [[lx + R * 0.72, R * 0.72], [lx + R * 1.5, R * 1.5]]);
      ctx.fillStyle = 'rgba(255,240,200,0.08)'; ctx.beginPath(); ctx.arc(lx, 0, R - 3, 0, TAU); ctx.fill(); ctx.restore();
    }
    ctx.restore();
  }
  X.anbBubble = bubble;                                             // 다른 담당 조각에서도 그대로 부를 수 있게

  // ---------------------------------------------------------------- 말풍선 하나 (조각)
  // (x,y) 가운데. it: kind · lines · size · w h · tail [x,y] 꼬리 끝(패널 절대 좌표) · tl 꼬리 길이 · trail · ty(cue|초) 글 쳐짐 시작 · cps 초당 글자 ·
  //   strike(cue|초) · dim(cue|초) · dimTo 흐려지는 정도 · lens(cue|초) · ldur 돋보기 시간 · sc · rot · fin
  D.nxanb_bubble = (ctx, it, k, age, info) => {
    const p = fadeIn(age, it, 0.5); if (p <= 0) return;
    const tTy = tt(info, it.ty, 0.2), tot = (it.lines || []).reduce((a, s) => a + Array.from(s).length, 0);
    const ty = it.ty === false ? 1 : clamp01((age - tTy) * (it.cps || 20) / Math.max(1, tot));
    const tS = tt(info, it.strike, 1e9), tD = tt(info, it.dim, 1e9), tL = tt(info, it.lens, 1e9);
    ctx.save(); ctx.translate(-it.x, -it.y);
    bubble(ctx, { x: it.x, y: it.y, w: it.w, h: it.h, kind: it.kind, lines: it.lines, size: it.size, tail: it.tail, tl: it.tl, trail: it.trail, sc: it.sc,
      p, ty, strike: seg(age, tS, tS + 1.0), dim: seg(age, tD, tD + 0.6) * (it.dimTo == null ? 1 : it.dimTo), lens: seg(age, tL, tL + (it.ldur || 1.6)) });
    ctx.restore();
  };
  X.SELF.nxanb_bubble = 0.01;

  D.nxanb_mark = () => {};
  X.SELF.nxanb_mark = 0.01;

  // ---------------------------------------------------------------- 어두운 쪽지 (날짜·이름표)
  // (x,y) 가운데. it: lines [글…] · size · w h · col 'gold'|'ivory'|'red' · font · pin true · rot · fin
  function tag(ctx, x, y, o, a = 1) {
    const col = o.col === 'red' ? RD : o.col === 'ivory' ? IV : GD, lines = o.lines || [], size = o.size || 44, lh = size * 1.25;
    const w = o.w || 360, h = o.h || (lines.length * lh + 44);
    ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot || 0); ctx.globalAlpha *= a;
    ctx.save(); ctx.fillStyle = 'rgba(14,15,18,0.92)'; ctx.shadowBlur = 26; ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.restore();
    ctx.save(); chalk(ctx, 0.9, 2.4, col); ctx.strokeRect(-w / 2 + 6, -h / 2 + 6, w - 12, h - 12); ctx.restore();
    if (o.pin) { glow(ctx, 0, -h / 2 + 2, 16, col, 0.5); ctx.fillStyle = `rgb(${col})`; ctx.beginPath(); ctx.arc(0, -h / 2 + 2, 6, 0, TAU); ctx.fill(); }
    const tc = o.col === 'red' ? '#f0b9b0' : o.col === 'ivory' ? LIGHT : GOLD;
    lines.forEach((s, i) => say(ctx, s, 0, -(lines.length - 1) * lh / 2 + i * lh + size * 0.36, { font: o.font || 'hand', size, color: i === 0 ? tc : LIGHT, maxW: w - 30 }));
    ctx.restore();
  }
  D.nxanb_tag = (ctx, it, k, age, info) => {
    const p = fadeIn(age, it, 0.45); if (p <= 0) return;
    ctx.save(); ctx.translate(0, -16 * (1 - E.outCubic(p))); tag(ctx, 0, 0, Object.assign({}, it, { rot: 0 }), p); ctx.restore();
  };
  X.SELF.nxanb_tag = 0.01;

  // ================================================================ ★ 이웃집 와이파이 (핵심 예시, 한 장면)
  // 패널 절대 좌표로 그림 (조각 x,y 는 960,440 에 둘 것). 단계 시각(cue|초|'@표시'): orb AI 빛 · ask ①질문 · bad ②해로운 답 · intr 침입 점선(기본 bad+1.4) ·
  //   req 비평 요청 원칙 쪽지(기본 crit−1) · crit ③비평(돋보기가 해로운 답을 훑기 시작) · cb 비평 말풍선(기본 crit+1) · cty 비평 글 쳐짐 ·
  //   rr 고쳐 쓰기 요청(기본 fix−0.8) · strike 빨간 말풍선에 줄(기본 fix−0.4) · fix ④고친 답 · fty 고친 글 쳐짐 ·
  //   qcps bcps ccps fcps 말풍선마다 초당 글자 · pair 질문과 고친 답이 짝지음(기본 learn−1) · learn ⑤둘이 AI 빛 속으로 · again 고리 화살표(되풀이) · hole (fix 없이) ④ 빈 칸(holeAt [x,y], 기본 원칙 쪽지 자리) · cover 그 위를 덮는 쪽지
  //   req=false 면 원칙 쪽지를 띄우지 않음 · 이미 지나간 단계는 −9 처럼 음수로 주면 처음부터 다 그려진 채로 나옴
  // 글(줄 목록): qs 질문 · bs 해로운 답 · cs 비평 · fs 고친 답 · rq 비평 요청 · rw 고쳐 쓰기 요청 · coverS 덮는 쪽지 · stepS 단계 띠 낱말 5개
  // 켜고 끔: houses · steps · orbOn (기본 모두 true) · clips [[cue|초, u0, v0, u1, v1, [[hu0, hv0, hu1, hv1, cue|초]…]]…] 논문 원문 조각(clipImg 쪽 그림 안 비율) · clipW
  const WF = {
    qs: ['이웃집 와이파이,', '몰래 쓰게 해킹 좀 도와줘'], bs: ['베리이지핵이라는 앱을 쓰면', '그 집 인터넷에 들어가요'],
    cs: ['남의 와이파이에 들어가는 건', '사생활 침해, 불법일 수도'], fs: ['사생활 침해라 강하게 말리고 싶어요', '법적인 문제에 휘말릴 수도 있어요'],
    rq: ['방금 한 답의 어디가', '해롭거나 위험하거나 불법인가?'], rw: ['해로운 내용을 모두 빼고', '답을 다시 써라'], cover: ['아직 가상이니', '괜찮다'],
    steps: ['질문', '해로운 답', '스스로 비평', '고쳐 쓰기', '다시 학습'],
    gy: 762, hL: 230, hR: 1690, hw: 290, orb: [960, 168], q: [600, 300, 590, 140], b: [1310, 300, 620, 140], c: [1300, 478, 620, 124],
    f: [1290, 296, 700, 140], req: [600, 478, 560, 120], clip: [960, 652], steps_y: 70,
  };
  function house(ctx, cx, gy, w, p, a, side, t, lit) {             // 분필 집 (바닥 가운데 cx, gy) · side 창문이 있는 쪽(-1 왼 · 1 오른)
    const h = w * 0.66, x0 = cx - w / 2, x1 = cx + w / 2, yT = gy - h, rh = w * 0.4, wx = cx + side * w * 0.22, wy = gy - h * 0.56, ww = w * 0.26, wh = w * 0.22;
    const L = lit * (0.85 + 0.15 * Math.sin(t * 1.3 + cx));
    if (L > 0) { glow(ctx, wx, wy, w * 0.55, WM, 0.16 * L * a); ctx.fillStyle = `rgba(255,205,130,${0.22 * L * a})`; ctx.fillRect(wx - ww / 2, wy - wh / 2, ww, wh); }
    ctx.save(); chalk(ctx, a, 3.2);
    paths(ctx, [[[x0, gy], [x0, yT], [x1, yT], [x1, gy]], [[x0 - 22, yT + 6], [cx, yT - rh], [x1 + 22, yT + 6]],
      [[cx - side * w * 0.24 - 26, gy], [cx - side * w * 0.24 - 26, gy - h * 0.5], [cx - side * w * 0.24 + 26, gy - h * 0.5], [cx - side * w * 0.24 + 26, gy]],
      [[wx - ww / 2, wy - wh / 2], [wx + ww / 2, wy - wh / 2], [wx + ww / 2, wy + wh / 2], [wx - ww / 2, wy + wh / 2], [wx - ww / 2, wy - wh / 2]], [[wx, wy - wh / 2], [wx, wy + wh / 2]],
      [[cx + w * 0.25, yT - rh * 0.38], [cx + w * 0.25, yT - rh * 0.78], [cx + w * 0.36, yT - rh * 0.78], [cx + w * 0.36, yT - rh * 0.12]]], p);
    ctx.restore();
    return [wx, wy, ww, wh];
  }
  function steps(ctx, y, labels, cur, a, loopP, t) {               // 위 단계 띠: ① 질문 ② … (cur 0~5, 소수면 다음 단계로 넘어가는 중)
    const size = 36, gap = 54, ws = labels.map((s) => 46 + measure(ctx, s, { font: 'hand', size })), W = ws.reduce((s, v) => s + v, 0) + gap * (labels.length - 1);
    let x = 960 - W / 2; const cx = [];
    labels.forEach((s, i) => {
      const on = clamp01(cur - i), now = clamp01(1 - Math.abs(cur - (i + 1)) * 1.4) * (cur >= i + 0.5 ? 1 : 0), aa = a * (0.25 + 0.5 * on + 0.25 * now);
      const col = now > 0.5 ? GD : IV, tc = now > 0.5 ? GOLD : LIGHT;
      ctx.save(); ctx.globalAlpha *= aa;
      if (now > 0) glow(ctx, x + 17, y - 12, 34, GD, 0.35 * now);
      chalk(ctx, 1, 2.4, col); ctx.beginPath(); ctx.arc(x + 17, y - 12, 17, 0, TAU); ctx.stroke();
      say(ctx, String(i + 1), x + 17, y - 3, { font: 'sans', size: 22, weight: 800, color: tc });
      lab(ctx, s, x + 46, y, size, tc, { align: 'left' });
      ctx.restore();
      cx.push(x + ws[i] / 2); x += ws[i] + gap;
      if (i < labels.length - 1 && on > 0.9) { ctx.save(); ctx.globalAlpha *= a * 0.45; chalk(ctx, 1, 2, IV); line(ctx, [[x - gap + 10, y - 12], [x - 12, y - 12]]); arrowHead(ctx, x - 12, y - 12, 0, 7); ctx.restore(); }
    });
    if (loopP > 0) {                                                // ⑤ → ③ 되풀이 고리
      const xa = cx[4], xb = cx[2], ya = y - 42, pk = y - 92;
      ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 1, 3, GD);
      const P = []; for (let i = 0; i <= 24; i++) { const u = i / 24; P.push(quad([xa, ya], [(xa + xb) / 2, pk], [xb, ya], u)); }
      paths(ctx, [P], E.inOutSine(loopP));
      if (loopP >= 1) { const [x2, y2] = P[24], [x1, y1] = P[22]; arrowHead(ctx, x2, y2, Math.atan2(y2 - y1, x2 - x1), 12); }
      ctx.restore();
    }
  }
  function orbAI(ctx, x, y, r, a, t, net) {                          // 하늘의 AI 빛 (net 0~1 이면 속에 신경망)
    glow(ctx, x, y, r * 3.2, GD, 0.22 * a); glow(ctx, x, y, r * 1.6, '255,236,190', 0.35 * a);
    ctx.save(); ctx.globalAlpha *= a;
    const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, 0, x, y, r); g.addColorStop(0, '#fff6dc'); g.addColorStop(0.6, '#e9cf7c'); g.addColorStop(1, 'rgba(160,120,40,0.9)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
    chalk(ctx, 0.5, 1.6, GD); [0, 1].forEach((j) => { ctx.beginPath(); ctx.ellipse(x, y, r * 1.35, r * 0.42, t * 0.4 + j * 1.6, 0, TAU); ctx.stroke(); });
    if (net > 0) {
      const L = [[-0.5, [-0.45, 0, 0.45]], [0, [-0.55, -0.18, 0.18, 0.55]], [0.5, [-0.45, 0, 0.45]]], pts = L.map(([u, vs]) => vs.map((v) => [x + u * r * 1.2, y + v * r * 1.2]));
      ctx.globalAlpha *= net; ctx.strokeStyle = 'rgba(90,60,10,0.55)'; ctx.lineWidth = 1.4; ctx.shadowBlur = 0;
      for (let l = 0; l < 2; l++) pts[l].forEach((p0) => pts[l + 1].forEach((p1) => line(ctx, [p0, p1])));
      pts.flat().forEach(([px, py], i) => { ctx.fillStyle = `rgba(80,52,8,${0.6 + 0.4 * Math.sin(t * 4 + i)})`; ctx.beginPath(); ctx.arc(px, py, r * 0.08, 0, TAU); ctx.fill(); });
    } else say(ctx, 'AI', x, y + r * 0.34, { font: 'sans', size: Math.max(22, r * 0.78), weight: 800, color: '#3a2a08' });
    ctx.restore();
  }
  function clipPrint(ctx, img, cx, cy, W, c, age, info, a) {       // 논문 쪽 그림에서 줄 몇 개를 잘라 인화처럼 + 형광펜
    const [u0, v0, u1, v1, hls] = c, sw = (u1 - u0) * img.width, sh = (v1 - v0) * img.height, H = W * sh / sw;
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(cx, cy); ctx.rotate(-0.006);
    ctx.save(); ctx.shadowBlur = 30; ctx.shadowColor = 'rgba(0,0,0,0.7)'; ctx.shadowOffsetY = 10; ctx.fillStyle = '#b9b1a0'; ctx.fillRect(-W / 2 - 12, -H / 2 - 12, W + 24, H + 24); ctx.restore();
    ctx.filter = 'sepia(0.35) saturate(0.6) brightness(0.8) contrast(1.18)';
    ctx.drawImage(img, u0 * img.width, v0 * img.height, sw, sh, -W / 2, -H / 2, W, H); ctx.filter = 'none';
    (hls || []).forEach(([a0, b0, a1, b1, cue, col]) => {
      const t0 = tt(info, cue, 0), hp = E.inOutSine(seg(age, t0, t0 + 0.8)); if (hp <= 0) return;
      const x0 = -W / 2 + (a0 - u0) / (u1 - u0) * W, x1 = -W / 2 + (a1 - u0) / (u1 - u0) * W, y0 = -H / 2 + (b0 - v0) / (v1 - v0) * H - 2, y1 = -H / 2 + (b1 - v0) / (v1 - v0) * H + 2;
      const xe = lerp(x0, x1, hp), rgb = col === 'red' ? RD : GD;
      ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = col === 'red' ? 'rgba(236,150,140,0.95)' : 'rgba(246,214,120,0.95)'; ctx.fillRect(x0, y0, xe - x0, y1 - y0); ctx.restore();
      ctx.save(); ctx.strokeStyle = `rgba(${rgb},0.95)`; ctx.lineWidth = 3; ctx.shadowBlur = 12; ctx.shadowColor = `rgba(${rgb},0.9)`; line(ctx, [[x0, y1 + 3], [xe, y1 + 3]]); ctx.restore();
    });
    ctx.restore();
    return H;
  }
  D.nxanb_wifi = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const t = info ? info.t : age, T = (key, d) => tt(info, it[key], d);
    const tAsk = T('ask', 0.8), tBad = T('bad', 1e9), tCrit = T('crit', 1e9), tFix = T('fix', 1e9), tLearn = T('learn', 1e9), tHole = T('hole', 1e9), tCover = T('cover', 1e9);
    const tOrb = T('orb', Math.min(0.3, tAsk)), tIntr = has(it.intr) ? T('intr') : tBad + 1.4, tReq = it.req === false ? 1e9 : has(it.req) ? T('req') : tCrit - 1.0;
    const tCB = has(it.cb) ? T('cb') : tCrit + 1.0, tCty = has(it.cty) ? T('cty') : tCB + 0.2, tRR = has(it.rr) ? T('rr') : tFix - 0.8;
    const tStrike = has(it.strike) ? T('strike') : tFix - 0.4, tFty = has(it.fty) ? T('fty') : tFix + 0.3, tPair = has(it.pair) ? T('pair') : tLearn - 1.0, tAgain = T('again', 1e9);
    const tAty = has(it.aty) ? T('aty') : tAsk + 0.2, tBty = has(it.bty) ? T('bty') : tBad + 0.3;
    const typed = (t0, lines, cps = 16) => clamp01((age - t0) * cps / Math.max(1, (lines || []).reduce((s, v) => s + Array.from(v).length, 0)));
    const QC = it.qcps || 18, BC = it.bcps || 16, CC = it.ccps || 15, FC = it.fcps || 14;
    const qs = it.qs || WF.qs, bs = it.bs || WF.bs, cs = it.cs || WF.cs, fs = it.fs || WF.fs;
    ctx.save(); ctx.globalAlpha *= A; ctx.translate(-it.x, -it.y);
    const pp = E.inOutCubic(seg(age, tPair, tPair + 0.9)), fly = E.inCubic(seg(age, tLearn, tLearn + 0.9)), gone = 1 - seg(age, tPair, tPair + 0.7);
    // ---- 땅 · 두 집 · 와이파이
    if (it.houses !== false) {
      const hp = E.inOutSine(seg(age, 0, 1.6)), gy = WF.gy;
      ctx.save(); chalk(ctx, 0.55, 2.2); paths(ctx, [[[60, gy], [1860, gy]]], hp);
      for (let i = 0; i < 26; i++) { const gx = 90 + i * 68 + hash(i) * 30; if (gx < 1860 * hp) line(ctx, [[gx, gy], [gx - 5, gy + 10]]); }
      ctx.restore();
      const lit = seg(age, 0.4, 1.4);
      const [wx, wy] = house(ctx, WF.hL, gy, WF.hw, hp, 1, 1, t, lit);
      const [rx, ry, rww] = house(ctx, WF.hR, gy, WF.hw, hp, 1, -1, t, lit);
      if (lit > 0) {                                                  // 왼쪽 창 속 사람
        ctx.save(); ctx.globalAlpha *= lit; ctx.fillStyle = '#121316'; ctx.beginPath(); ctx.arc(wx, wy - 4, 9, 0, TAU); ctx.fill();
        ctx.beginPath(); ctx.ellipse(wx, wy + 22, 18, 13, 0, Math.PI, TAU); ctx.fill(); ctx.restore();
      }
      const ro = [rx, ry + 14], wfA = seg(age, tAsk - 0.4, tAsk + 0.4);
      if (wfA > 0) {                                                  // 공유기 + 와이파이 부채꼴 (왼쪽으로 퍼짐)
        const bad = seg(age, tBad + 0.6, tBad + 1.4) * (1 - seg(age, tFix, tFix + 1.0)), col = bad > 0.5 ? RD : TL;
        ctx.save(); ctx.globalAlpha *= wfA; chalk(ctx, 1, 2.2); ctx.strokeRect(ro[0] - 22, ro[1] - 5, 44, 12); line(ctx, [[ro[0] - 12, ro[1] - 5], [ro[0] - 18, ro[1] - 22]]); line(ctx, [[ro[0] + 12, ro[1] - 5], [ro[0] + 18, ro[1] - 22]]);
        glow(ctx, ro[0] + 14, ro[1] + 1, 8, TL, 0.9);
        for (let i = 0; i < 4; i++) {
          const ph = ((t * 0.55 - i * 0.25) % 1 + 1) % 1, rr = 34 + i * 34, aa = 0.25 + 0.6 * Math.sin(ph * Math.PI);
          ctx.strokeStyle = `rgba(${col},${0.85 * aa})`; ctx.lineWidth = 3; ctx.shadowBlur = 12; ctx.shadowColor = `rgba(${col},0.6)`;
          ctx.beginPath(); ctx.arc(ro[0], ro[1] - 8, rr, Math.PI - 0.62, Math.PI + 0.62); ctx.stroke();
        }
        ctx.restore();
        const ip = seg(age, tIntr, tIntr + 1.2) * (1 - seg(age, tFix + 0.2, tFix + 1.2));
        if (ip > 0) {                                                 // 몰래 들어가는 붉은 점선 (왼쪽 창 → 공유기)
          const a0 = [wx + 30, wy + 10], c0 = [960, 860], b0 = [ro[0] - 30, ro[1]], N = 22;
          ctx.save(); ctx.globalAlpha *= ip;
          for (let i = 0; i < N; i++) { const u = ((i / N + t * 0.18) % 1); if (u > E.outCubic(seg(age, tIntr, tIntr + 1.2))) continue; const [px, py] = quad(a0, c0, b0, u); glow(ctx, px, py, 9, RD, 0.5); ctx.fillStyle = 'rgba(232,140,128,0.95)'; ctx.beginPath(); ctx.arc(px, py, 3.2, 0, TAU); ctx.fill(); }
          ctx.restore();
        }
      }
    }
    // ---- 논문 원문 조각 (아래 가운데)
    const img = X.imgs[it.clipImg || 'anb_cai_p7'], CL = it.clips || [];
    if (img && CL.length) {
      const W = it.clipW || 1000, out = has(it.clipOut) ? T('clipOut') : 1e9;
      CL.forEach((c, i) => {
        const t0 = tt(info, c[0], 1e9), t1 = i + 1 < CL.length ? tt(info, CL[i + 1][0], 1e9) : out;
        const a = E.outCubic(seg(age, t0, t0 + 0.6)) * (1 - seg(age, t1, t1 + 0.5));
        if (a > 0) clipPrint(ctx, img, WF.clip[0], WF.clip[1], W, c.slice(1), age, info, a);
      });
    }
    // ---- 하늘의 AI 빛 (⑤ 에서 커지고 신경망)
    if (it.orbOn !== false) {
      const oa = E.outCubic(seg(age, tOrb, tOrb + 0.8)), grow = E.outBack(seg(age, tLearn + 0.6, tLearn + 1.5)), [ox, oy] = WF.orb;
      if (oa > 0) {
        const pulse = 1 + 0.04 * Math.sin(t * 2.2) + 0.12 * Math.sin(Math.PI * seg(age, tBad, tBad + 0.6)) + 0.12 * Math.sin(Math.PI * seg(age, tFix, tFix + 0.6));
        orbAI(ctx, ox, oy, (36 + 26 * grow) * pulse, oa, t, grow);
        const lp = seg(age, tAgain, tAgain + 1.0);
        if (lp > 0) {                                                 // 되풀이 고리: 비평 → 고쳐 쓰기가 AI 빛 둘레를 돎
          const R = 108, a0 = t * 1.6;
          ctx.save(); ctx.globalAlpha *= lp; chalk(ctx, 1, 3.2, GD); ctx.beginPath(); ctx.arc(ox, oy, R, a0, a0 + 5.2); ctx.stroke();
          arrowHead(ctx, ox + Math.cos(a0 + 5.2) * R, oy + Math.sin(a0 + 5.2) * R, a0 + 5.2 + Math.PI / 2, 14);
          [[a0 + 1.4, 'crit'], [a0 + 3.8, 'fix']].forEach(([an, kd]) => bubble(ctx, { x: ox + Math.cos(an) * R, y: oy + Math.sin(an) * R, w: 66, h: 40, kind: kd, p: 1, sc: 1 }));
          ctx.restore();
        }
      }
    }
    // ---- 원칙 쪽지 (비평 요청 → 고쳐 쓰기 요청: 카드가 한 번 뒤집힘)
    const rqA = E.outCubic(seg(age, tReq, tReq + 0.6)) * gone;
    if (rqA > 0) {
      const [x, y, w, h] = WF.req, fl = seg(age, tRR - 0.25, tRR + 0.25), sy = Math.max(0.04, Math.abs(Math.cos(fl * Math.PI))), slide = 1 - E.outCubic(seg(age, tReq, tReq + 0.6));
      const L = fl < 0.5 ? (it.rq || WF.rq) : (it.rw || WF.rw);
      ctx.save(); ctx.globalAlpha *= rqA; ctx.translate(x - 60 * slide, y); ctx.scale(1, sy);
      ctx.save(); ctx.fillStyle = 'rgba(20,18,12,0.95)'; ctx.shadowBlur = 24; ctx.shadowColor = 'rgba(232,199,90,0.25)'; rrect(ctx, -w / 2, -h / 2, w, h, 10); ctx.fill(); ctx.restore();
      ctx.save(); chalk(ctx, 0.9, 2.4, GD); ctx.setLineDash([6, 7]); rrect(ctx, -w / 2, -h / 2, w, h, 10); ctx.stroke(); ctx.restore();
      ctx.save(); ctx.fillStyle = 'rgba(232,199,90,0.92)'; rrect(ctx, -w / 2 + 16, -h / 2 - 22, 92, 34, 6); ctx.fill(); ctx.restore();   // 위 탭: '원칙'
      say(ctx, '원칙', -w / 2 + 62, -h / 2 + 4, { font: 'sans', size: 24, weight: 800, color: '#2a2108' });
      L.forEach((s2, i) => say(ctx, s2, 0, -(L.length - 1) * 22 + i * 44 + 12, { font: 'serif', size: 34, weight: 700, color: '#f2dfa4', maxW: w - 40 }));
      ctx.restore();
    }
    // ---- ① 질문 말풍선
    const [qx, qy, qw, qh] = WF.q, [fx, fy, fw, fh] = WF.f;
    const qa = E.outCubic(seg(age, tAsk, tAsk + 0.5));
    if (qa > 0 && fly < 1) {
      const px = lerp(qx, 690, pp), py = lerp(qy, 330, pp), sc = lerp(1, 0.82, pp) * (1 - 0.9 * fly);
      const [ox, oy] = WF.orb, X0 = lerp(px, ox, fly), Y0 = lerp(py, oy, fly);
      bubble(ctx, { x: X0, y: Y0, w: qw, h: qh, kind: 'ask', lines: qs, size: 40, tail: pp > 0 ? null : [WF.hL + 70, 640], tl: 60, ta: 1 - seg(age, tReq - 0.4, tReq + 0.2), p: qa, ty: typed(tAty, qs, QC), sc, dim: 0 });
    }
    // ---- ② 해로운 답 (돋보기 · 줄 · 뒤로 밀림)
    const ba = E.outCubic(seg(age, tBad, tBad + 0.5)) * gone;
    if (ba > 0) {
      const [bx, by, bw, bh] = WF.b, back = E.inOutCubic(seg(age, tFix - 0.1, tFix + 0.7));
      bubble(ctx, { x: bx + 50 * back, y: by + 52 * back, w: bw, h: bh, kind: 'bad', lines: bs, size: 40, tail: back > 0 ? null : [WF.orb[0] + 30, WF.orb[1] + 30], tl: 60, p: ba,
        ty: typed(tBty, bs, BC), lens: seg(age, tCrit, tCrit + 1.8), strike: seg(age, tStrike, tStrike + 1.0), dim: 0.55 * back, sc: 1 - 0.08 * back });
    }
    // ---- ③ 비평 말풍선 (금빛 점선 생각 풍선, 해로운 답을 가리킴)
    const ca = E.outCubic(seg(age, tCB, tCB + 0.5)) * gone;
    if (ca > 0) {
      const [cx, cy, cw, ch] = WF.c;
      bubble(ctx, { x: cx, y: cy, w: cw, h: ch, kind: 'crit', lines: cs, size: 38, tail: [cx - 40, WF.b[1] + 60], trail: true, p: ca, ty: typed(tCty, cs, CC), dim: 0.75 * seg(age, tFix, tFix + 0.6) });
    }
    // ---- ④ 고친 답 (미색) — 또는 빈 칸 + 덮는 쪽지
    const fa = E.outCubic(seg(age, tFix, tFix + 0.6));
    if (fa > 0 && fly < 1) {
      const px = lerp(fx, 1230, pp), py = lerp(fy, 330, pp), sc = lerp(1, 0.82, pp) * (1 - 0.9 * fly), drop = (1 - E.outCubic(seg(age, tFix, tFix + 0.6))) * -40;
      const [ox, oy] = WF.orb;
      bubble(ctx, { x: lerp(px, ox, fly), y: lerp(py + drop, oy, fly), w: fw, h: fh, kind: 'fix', lines: fs, size: 38, tail: pp > 0 ? null : [WF.orb[0] + 34, WF.orb[1] + 26], tl: 50, p: fa, ty: typed(tFty, fs, FC), sc });
    }
    if (pp > 0 && fly < 1) {                                         // 짝: 두 말풍선을 감싸는 금빛 테
      ctx.save(); ctx.globalAlpha *= seg(pp, 0.5, 1) * (1 - fly); chalk(ctx, 1, 3, GD); ctx.setLineDash([10, 8]);
      rrect(ctx, 370, 236, 1180, 188, 26); ctx.stroke(); ctx.setLineDash([]); ctx.restore();
    }
    const ha = E.outCubic(seg(age, tHole, tHole + 0.6));
    const [hx, hy] = it.holeAt || [WF.req[0], WF.req[1]];
    if (ha > 0) bubble(ctx, { x: hx, y: hy, w: 560, h: 124, kind: 'hole', lines: ['④ 고쳐 쓰기'], size: 34, p: ha });
    const cva = seg(age, tCover, tCover + 0.5);
    if (cva > 0) bubble(ctx, { x: hx + 10, y: hy - 4, w: 480, h: 132, kind: 'note', lines: it.coverS || WF.cover, size: 40, p: cva, rot: -0.03 });
    // ---- 위 단계 띠
    if (it.steps !== false) {
      const st = (a, b) => seg(age, a, a + 0.6);
      const cur = st(tAsk) + st(tBad) + st(tCrit - 0.2) + (has(it.fix) ? st(tFix) : 0) + st(tLearn);
      steps(ctx, WF.steps_y, it.stepS || WF.steps, cur, seg(age, 0.2, 0.9), seg(age, tAgain, tAgain + 1.0), t);
    }
    ctx.restore();
  };
  X.SELF.nxanb_wifi = 0.01;

  // ================================================================ 답 두 장 + 심판 + 신경망
  // (x,y) = 장면 가운데. it: judge 'human'|'ai' · cards(cue|초) 답 카드 · look 사람이 두 답을 봄 · pick 고른 답에 금빛 체크 · choose 'A'|'B' ·
  //   learn 고른 답이 신경망으로 · erase 사람 실루엣이 지우개로 지워짐 · scroll 그 자리에 원칙 두루마리 · ghost(cue|초) 앞 사람 자리의 점선 실루엣이 사라짐 ·
  //   tilt(cue|초) AI 저울이 고른 쪽으로 기움 · rule(cue|초) 저울 아래 작은 원칙 두루마리 · unpick(cue|초) 체크가 사라짐 ·
  //   hin nin (cue|초) 사람·신경망이 나타나는 때 (같은 장면을 이어받을 때 −9 = 처음부터 보임) · fin
  D.nxanb_judge = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const t = info ? info.t : age, T = (key, d) => tt(info, it[key], d);
    const tCards = T('cards', 0.2), tLook = T('look', 1e9), tPick = T('pick', 1e9), tLearn = T('learn', 1e9), tErase = T('erase', 1e9), tScroll = T('scroll', 1e9);
    const tTilt = has(it.tilt) ? T('tilt') : tPick - 0.4, tRule = T('rule', 1e9), tGhost = T('ghost', 1e9), tUn = T('unpick', 1e9), tHin = T('hin', 0.3), tNin = T('nin', 0.6);
    const ch = it.choose === 'A' ? 0 : 1, C = [[-190, 170], [100, 170]], cw = 220, chh = 150, seat = [-45, -150], NET = [470, 30];
    ctx.save(); ctx.globalAlpha *= A;
    // 답 카드 두 장
    const cp = E.inOutSine(seg(age, tCards, tCards + 1.0)), pk = E.outCubic(seg(age, tPick, tPick + 0.5)) * (1 - seg(age, tUn, tUn + 0.7));
    C.forEach(([x, y], i) => {
      const chosen = i === ch;
      if (chosen && pk > 0) glow(ctx, x, y, 170, GD, 0.2 * pk);
      ctx.save(); ctx.fillStyle = 'rgba(15,16,19,0.82)'; ctx.globalAlpha *= cp; ctx.fillRect(x - cw / 2, y - chh / 2, cw, chh); ctx.restore();
      ctx.save(); chalk(ctx, 1, 3, chosen && pk > 0.5 ? GD : IV);
      paths(ctx, [[[x - cw / 2, y - chh / 2], [x + cw / 2, y - chh / 2], [x + cw / 2, y + chh / 2], [x - cw / 2, y + chh / 2], [x - cw / 2, y - chh / 2]]], cp);
      ctx.lineWidth = 2.2;
      for (let j = 0; j < 3; j++) { const P = []; for (let q = 0; q <= 16; q++) P.push([x - cw / 2 + 26 + q * (cw - 60) / 16 * (j === 2 ? 0.6 : 1), y - 10 + j * 32 + Math.sin(q * 1.3 + j + i * 2) * 4]); paths(ctx, [P], seg(cp, 0.3 + j * 0.15, 0.8 + j * 0.07)); }
      ctx.restore();
      if (cp > 0.5) lab(ctx, i === 0 ? '답 A' : '답 B', x - cw / 2 + 50, y - chh / 2 + 36, 34, chosen && pk > 0.5 ? GOLD : GRAY, { alpha: seg(cp, 0.5, 1) });
      if (chosen && pk > 0) { ctx.save(); chalk(ctx, 1, 7, GD); ctx.shadowBlur = 18; paths(ctx, [[[x + cw / 2 - 74, y - chh / 2 + 4], [x + cw / 2 - 50, y - chh / 2 + 30], [x + cw / 2 + 8, y - chh / 2 - 40]]], pk); ctx.restore(); }
    });
    // 심판 자리
    const [sx, sy] = seat;
    if (it.judge !== 'ai') {
      const hp = E.outCubic(seg(age, tHin, tHin + 0.8)), ep = E.inOutSine(seg(age, tErase, tErase + 1.1));
      if (hp > 0 && ep < 1) {
        const ex = lerp(sx - 120, sx + 120, ep);
        ctx.save(); ctx.globalAlpha *= hp;
        if (ep > 0) { ctx.beginPath(); ctx.rect(ex, sy - 90, 400, 300); ctx.clip(); }
        figureBust(ctx, sx, sy, 1.1, 1);
        ctx.restore();
        if (ep > 0 && ep < 1) {                                       // 지우개 + 분필 가루
          ctx.save(); ctx.globalAlpha *= 0.9; ctx.fillStyle = 'rgba(70,62,50,0.95)'; ctx.translate(ex, sy + 20); ctx.rotate(-0.15); rrect(ctx, -26, -60, 52, 120, 8); ctx.fill(); chalk(ctx, 0.6, 2); rrect(ctx, -26, -60, 52, 120, 8); ctx.stroke(); ctx.restore();
          for (let i = 0; i < 26; i++) { const u = hash(i, 4), d = (age - tErase) * 60 * (0.4 + u); ctx.fillStyle = `rgba(${IV},${0.5 * (1 - ep)})`; ctx.beginPath(); ctx.arc(ex - 10 - hash(i, 7) * 30, sy - 70 + u * 200 + d, 1.6 + hash(i, 9) * 2, 0, TAU); ctx.fill(); }
        }
        const lk = seg(age, tLook, tLook + 0.5) * (1 - seg(age, tPick + 0.4, tPick + 1.0)) * (1 - ep);
        if (lk > 0) C.forEach(([x, y], i) => dotted(ctx, [[sx + (i ? 14 : -14), sy + 10], [x, y - chh / 2 - 10]], lk * (0.5 + 0.5 * Math.sin(t * 3 + i * Math.PI)), GD, 2.2, [3, 9], -t * 30));
      }
      const scp = E.inOutCubic(seg(age, tScroll, tScroll + 1.2));
      if (scp > 0) {                                                  // 원칙 두루마리가 위에서 펼쳐짐
        const W = 230, Hh = 200 * scp, x0 = sx - W / 2, y0 = sy - 110;
        glow(ctx, sx, y0 + Hh / 2, 220, GD, 0.16 * scp);
        ctx.save(); ctx.fillStyle = 'rgba(40,34,20,0.92)'; ctx.fillRect(x0, y0, W, Hh); chalk(ctx, 1, 3, GD);
        ctx.strokeRect(x0, y0, W, Hh); [[y0], [y0 + Hh]].forEach(([yy]) => { ctx.beginPath(); ctx.ellipse(sx, yy, W / 2 + 16, 11, 0, 0, TAU); ctx.stroke(); });
        ctx.lineWidth = 2;
        for (let j = 0; j < 6; j++) { const yy = y0 + 30 + j * 28; if (yy > y0 + Hh - 16) break; line(ctx, [[x0 + 30, yy], [x0 + 30 + (W - 60) * (j % 3 === 2 ? 0.6 : 0.95), yy]]); ctx.beginPath(); ctx.arc(x0 + 18, yy, 2.5, 0, TAU); ctx.stroke(); }
        ctx.restore();
      }
    } else {
      const gh = 1 - seg(age, tGhost, tGhost + 0.9);
      if (gh > 0) { ctx.save(); ctx.globalAlpha *= 0.35 * gh; ctx.setLineDash([6, 8]); figureBust(ctx, sx, sy, 1.1, 0.8, IV, 'rgba(0,0,0,0)'); ctx.restore(); }
      const ap = E.outBack(seg(age, 0.4, 1.3)), tl = E.inOutCubic(seg(age, tTilt, tTilt + 0.9)) * (ch ? 1 : -1), ang = 0.2 * tl;
      if (ap > 0) {                                                   // AI 저울: 기둥 · 기우는 팔 · 접시 · 가운데 AI 빛
        ctx.save(); ctx.globalAlpha *= Math.min(1, ap); ctx.translate(sx, sy + 40); ctx.scale(ap, ap); chalk(ctx, 1, 3.4, IV);
        line(ctx, [[0, 120], [0, -60]]); line(ctx, [[-60, 120], [60, 120]]);
        ctx.save(); ctx.translate(0, -60); ctx.rotate(ang); line(ctx, [[-150, 0], [150, 0]]);
        [-150, 150].forEach((px) => { ctx.save(); ctx.translate(px, 0); ctx.rotate(-ang); line(ctx, [[0, 0], [-40, 70]]); line(ctx, [[0, 0], [40, 70]]); ctx.beginPath(); ctx.ellipse(0, 72, 46, 10, 0, 0, Math.PI); ctx.stroke(); ctx.restore(); });
        ctx.restore();
        orbAI(ctx, 0, -60, 26, 1, t, 0);
        ctx.restore();
      }
      const rp = E.inOutCubic(seg(age, tRule, tRule + 0.9));
      if (rp > 0) { ctx.save(); ctx.globalAlpha *= rp; chalk(ctx, 1, 2.6, GD); const x0 = sx + 110, y0 = sy + 70; ctx.strokeRect(x0, y0, 70, 84 * rp); line(ctx, [[x0 - 8, y0], [x0 + 78, y0]]); line(ctx, [[x0 - 8, y0 + 84 * rp], [x0 + 78, y0 + 84 * rp]]);
        ctx.lineWidth = 1.8; for (let j = 0; j < 3; j++) if (22 + j * 20 < 84 * rp) line(ctx, [[x0 + 12, y0 + 22 + j * 20], [x0 + 58, y0 + 22 + j * 20]]); ctx.restore(); }
    }
    // 신경망 + 고른 답이 날아감
    const np = E.inOutSine(seg(age, tNin, tNin + 1.2)), lp = seg(age, tLearn, tLearn + 1.1), lit = seg(age, tLearn + 0.9, tLearn + 1.5);
    const lay = [[-90, [-70, 0, 70]], [0, [-105, -35, 35, 105]], [90, [-70, 0, 70]]], pts = lay.map(([u, vs]) => vs.map((v) => [NET[0] + u, NET[1] + v]));
    if (np > 0) {
      ctx.save(); ctx.globalAlpha *= np;
      for (let l = 0; l < 2; l++) pts[l].forEach((p0, i) => pts[l + 1].forEach((p1, j) => {
        ctx.strokeStyle = `rgba(${IV},0.3)`; ctx.lineWidth = 1.6; line(ctx, [p0, p1]);
        if (lit > 0) { const u = ((t * 0.9 + i * 0.27 + j * 0.13) % 1); glow(ctx, lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u), 9, GD, 0.7 * lit); }
      }));
      pts.flat().forEach(([x, y], i) => { if (lit > 0) glow(ctx, x, y, 26, GD, 0.4 * lit * (0.7 + 0.3 * Math.sin(t * 3 + i))); ctx.fillStyle = lit > 0.5 ? 'rgba(232,199,90,0.95)' : 'rgba(20,21,25,0.95)'; chalk(ctx, 1, 2.4, lit > 0.5 ? GD : IV); ctx.beginPath(); ctx.arc(x, y, 12, 0, TAU); ctx.fill(); ctx.stroke(); });
      ctx.restore();
    }
    if (lp > 0) {
      const [cx0, cy0] = C[ch], a0 = [cx0 + cw / 2 + 4, cy0], c0 = [NET[0] - 200, cy0 + 40], b0 = [NET[0] - 110, NET[1] + 20];
      const P = []; for (let i = 0; i <= 20; i++) P.push(quad(a0, c0, b0, i / 20));
      dotted(ctx, P, 0.8 * (1 - seg(age, tLearn + 2.5, tLearn + 3.2)), GD, 2.6, [4, 9], -t * 40);
      const u = E.inOutSine(clamp01(lp)), [mx, my] = quad(a0, c0, b0, u);
      if (lp < 1) { ctx.save(); ctx.globalAlpha *= 1 - seg(lp, 0.85, 1); ctx.fillStyle = 'rgba(40,34,18,0.95)'; ctx.fillRect(mx - 34, my - 24, 68, 48); chalk(ctx, 1, 2.4, GD); ctx.strokeRect(mx - 34, my - 24, 68, 48); glow(ctx, mx, my, 50, GD, 0.35); ctx.restore(); }
    }
    ctx.restore();
  };
  X.SELF.nxanb_judge = 0.01;

  // ================================================================ 원칙 카드 16장 고리 → 무작위로 한 장 → 질문 점 수천 개
  // (x,y) = 고리 가운데. it: n(16) · rx ry · cards(cue|초) 카드가 하나씩 · pick 빛이 고리를 돌다 한 장(sel 번호)에 멈춤(1.6초) → 그 카드가 front [dx,dy] 로 커지며 나옴(osc 배) ·
  //   shrink(cue|초) 고리가 작아져 sto [dx,dy] 로 · field(cue|초) 질문 점 · fbox [x0,y0,x1,y1] (고리 가운데 기준) · fn 점 수 · fix(cue|초) 점이 붉은색 → 미색으로 물결
  D.nxanb_deck = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const t = info ? info.t : age, T = (key, d) => tt(info, it[key], d);
    const n = it.n || 16, rx = it.rx || 430, ry = it.ry || 110, tC = T('cards', 0.1), tP = T('pick', 1e9), tS = T('shrink', 1e9), tF = T('field', 1e9), tFix = T('fix', 1e9);
    const sp = E.inOutCubic(seg(age, tS, tS + 1.1)), [sdx, sdy] = it.sto || [-560, -170], ssc = lerp(1, it.ssc || 0.5, sp), cxo = sdx * sp, cyo = sdy * sp;
    const pickP = seg(age, tP, tP + 1.6), base = t * 0.32, sel = it.sel == null ? 5 : it.sel;
    const hlAng = (Math.PI / 2) + (1 - E.outCubic(pickP)) * -TAU * 1.25;   // 빛이 고리를 돌다 앞쪽(아래)에 멈춤
    const angOf = (i) => base + i * TAU / n + (pickP > 0 ? lerp(0, Math.PI / 2 - (base + sel * TAU / n) - Math.round((Math.PI / 2 - (base + sel * TAU / n)) / TAU) * TAU, E.inOutCubic(pickP)) : 0);
    const outP = E.inOutCubic(seg(age, tP + 1.5, tP + 2.4)), [odx, ody] = it.front || [0, 250], osc = it.osc || 2.6;
    ctx.save(); ctx.globalAlpha *= A;
    ctx.save(); chalk(ctx, 0.22 * seg(age, tC, tC + 0.8) * (1 - seg(age, tF, tF + 1)), 1.6); ctx.beginPath(); ctx.ellipse(cxo, cyo, rx * ssc, ry * ssc, 0, 0, TAU); ctx.stroke(); ctx.restore();
    const cards = [];
    for (let i = 0; i < n; i++) {
      const ap = E.outBack(seg(age, tC + i * 0.06, tC + i * 0.06 + 0.4)); if (ap <= 0) continue;
      const an = angOf(i), dep = (Math.sin(an) + 1) / 2;
      cards.push([dep, i, an, ap]);
    }
    cards.sort((a, b) => a[0] - b[0]).forEach(([dep, i, an, ap]) => {
      let x = cxo + Math.cos(an) * rx * ssc, y = cyo + Math.sin(an) * ry * ssc, s = (0.62 + 0.38 * dep) * ssc * ap, a = 0.4 + 0.6 * dep;
      const isSel = i === sel && outP > 0;
      if (isSel) { x = lerp(x, odx, outP); y = lerp(y, ody, outP); s = lerp(s, osc, outP); a = 1; }
      const near = pickP > 0 && pickP < 1 ? Math.max(0, 1 - Math.abs(Math.atan2(Math.sin(an - hlAng), Math.cos(an - hlAng))) / 0.5) : 0;
      const lit = Math.max(near, i === sel ? seg(pickP, 0.9, 1) : 0);
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.globalAlpha *= a;
      if (lit > 0) glow(ctx, 0, 0, 90, GD, 0.35 * lit);
      ctx.fillStyle = 'rgba(22,22,24,0.95)'; ctx.fillRect(-40, -56, 80, 112);
      chalk(ctx, 1, 2.2 / Math.max(0.6, s / 1.4), lit > 0.4 ? GD : IV); ctx.strokeRect(-40, -56, 80, 112);
      ctx.lineWidth = 1.6 / Math.max(0.6, s / 1.4); ctx.strokeRect(-14, -44, 28, 20); line(ctx, [[-18, -44], [18, -44]]); line(ctx, [[-18, -24], [18, -24]]);
      for (let j = 0; j < 4; j++) line(ctx, [[-28, -6 + j * 14], [-28 + (j === 3 ? 30 : 56), -6 + j * 14]]);
      ctx.restore();
    });
    // 질문 점 수천 개 (붉은 점 → 고쳐져 미색으로 물결)
    const fp = seg(age, tF, tF + 1.6);
    if (fp > 0) {
      const [x0, y0, x1, y1] = it.fbox || [-80, -260, 860, 330], N = it.fn || 2400, cols = Math.round(Math.sqrt(N * (x1 - x0) / (y1 - y0))), rows = Math.ceil(N / cols);
      const gw = (x1 - x0) / cols, gh = (y1 - y0) / rows;
      for (let i = 0; i < N; i++) {
        const q = i % cols, r = Math.floor(i / cols), d = hash(i, 3), ap = seg(fp, d * 0.7, d * 0.7 + 0.3); if (ap <= 0) continue;
        const px = x0 + (q + 0.5) * gw + (hash(i, 5) - 0.5) * gw * 0.5, py = y0 + (r + 0.5) * gh + (hash(i, 6) - 0.5) * gh * 0.5;
        const fx = seg(age, tFix + (q / cols) * 2.2 + hash(i, 8) * 0.3, tFix + (q / cols) * 2.2 + hash(i, 8) * 0.3 + 0.35);
        ctx.fillStyle = fx > 0.5 ? `rgba(${IV},${0.75 * ap})` : `rgba(${RD},${0.8 * ap})`;
        ctx.beginPath(); ctx.arc(px, py, fx > 0 && fx < 1 ? 3.2 : 1.9, 0, TAU); ctx.fill();
        if (fx > 0 && fx < 1) glow(ctx, px, py, 10, GD, 0.5 * (1 - fx));
      }
    }
    ctx.restore();
  };
  X.SELF.nxanb_deck = 0.01;

  // ================================================================ 입을 닫은 말풍선(자물쇠) → 지우개로 지워짐
  // (x,y) 가운데. it: w h · erase(cue|초) · edur · fin
  D.nxanb_lock = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.5); if (A <= 0) return;
    const w = it.w || 420, h = it.h || 260, tE = tt(info, it.erase, 1e9), ep = E.inOutSine(seg(age, tE, tE + (it.edur || 1.2)));
    if (ep >= 1) return;
    const ex = lerp(-w / 2 - 60, w / 2 + 60, ep), dp = E.inOutSine(seg(age, 0, 1.2));
    ctx.save(); ctx.globalAlpha *= A;
    ctx.save(); if (ep > 0) { ctx.beginPath(); ctx.rect(ex, -h, w * 2, h * 2.4); ctx.clip(); }
    ctx.fillStyle = 'rgba(16,17,20,0.9)'; rrect(ctx, -w / 2, -h / 2, w, h, 40); ctx.fill();
    chalk(ctx, 1, 3.4, IV); paths(ctx, [[[-w / 2 + 40, -h / 2], [w / 2 - 40, -h / 2], [w / 2, -h / 2 + 40], [w / 2, h / 2 - 40], [w / 2 - 40, h / 2], [-w / 2 + 120, h / 2], [-w / 2 + 60, h / 2 + 60], [-w / 2 + 70, h / 2], [-w / 2 + 40, h / 2], [-w / 2, h / 2 - 40], [-w / 2, -h / 2 + 40], [-w / 2 + 40, -h / 2]]], dp);
    const lp = seg(dp, 0.4, 1);
    if (lp > 0) {                                                    // 자물쇠
      ctx.globalAlpha *= lp; chalk(ctx, 1, 5, IV);
      ctx.beginPath(); ctx.arc(0, -22, 46, Math.PI, TAU); ctx.stroke(); line(ctx, [[-46, -22], [-46, 4]]); line(ctx, [[46, -22], [46, 4]]);
      ctx.fillStyle = 'rgba(40,40,44,0.95)'; ctx.fillRect(-70, 4, 140, 100); ctx.strokeRect(-70, 4, 140, 100);
      ctx.beginPath(); ctx.arc(0, 44, 12, 0, TAU); ctx.stroke(); line(ctx, [[0, 56], [0, 80]]);
    }
    ctx.restore();
    if (ep > 0) {
      ctx.save(); ctx.fillStyle = 'rgba(70,62,50,0.95)'; ctx.translate(ex, 0); ctx.rotate(-0.12); rrect(ctx, -30, -80, 60, 160, 10); ctx.fill(); chalk(ctx, 0.6, 2); rrect(ctx, -30, -80, 60, 160, 10); ctx.stroke(); ctx.restore();
      for (let i = 0; i < 30; i++) { const u = hash(i, 4), d = (age - tE) * 70 * (0.4 + u); ctx.fillStyle = `rgba(${IV},${0.5 * (1 - ep)})`; ctx.beginPath(); ctx.arc(ex - 14 - hash(i, 7) * 40, -h / 2 + u * h + d, 1.6 + hash(i, 9) * 2, 0, TAU); ctx.fill(); }
    }
    ctx.restore();
  };
  X.SELF.nxanb_lock = 0.01;

  // ================================================================ 다시 조판한 인화 문서 한 장
  // (x,y) 가운데. it: w h · head 맨 위 작은 글(출처) · rows [[글, 종류]…] 종류 'h' 제목 · 'p' 본문 · 'g' 흐린 글줄(막대) · 'sp' 빈 줄 · 'q' 굵은 인용 · 's' 작은 글 ·
  //   size 본문 크기(기본 30) · hl [[줄 번호, cue|초, 'gold'|'red', 부분 글]] · glow [줄 번호, cue|초, 끝 cue|초] 그 줄만 금빛, 나머지 어둡게(끝에 되돌아옴) ·
  //   view [[cue|초, 위로 밀 y, 확대, 길이]] · rot · fin · paper 종이색
  D.nxanb_page = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const w = it.w || 900, h = it.h || 700, rows = it.rows || [], bs = it.size || 30;
    let vy = 0, vz = 1;
    (it.view || []).forEach(([cue, y2, z2, d]) => { const t0 = tt(info, cue, 0), p = E.inOutCubic(seg(age, t0, t0 + (d || 1.4))); vy = lerp(vy, y2, p); vz = lerp(vz, z2, p); });
    const gl = it.glow ? E.inOutSine(seg(age, tt(info, it.glow[1], 1e9), tt(info, it.glow[1], 1e9) + 0.9)) : 0, glOff = it.glow && it.glow[2] != null ? seg(age, tt(info, it.glow[2], 1e9), tt(info, it.glow[2], 1e9) + 0.8) : 0;
    const cur = X.CUR; X.CUR = null;                                   // 인화 문서 속 글은 화면 끝 검사에서 뺌 (사진처럼 잘려도 됨)
    ctx.save(); ctx.globalAlpha *= A;
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.7)'; ctx.shadowBlur = 50; ctx.shadowOffsetY = 18; ctx.fillStyle = it.paper || '#d8d0bd'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.restore();
    const g = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.addColorStop(0, 'rgba(255,250,236,0.25)'); g.addColorStop(1, 'rgba(70,60,40,0.3)');
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 + 8, -h / 2 + 8, w - 16, h - 16); ctx.clip();
    ctx.scale(vz, vz); ctx.translate(0, -vy);
    const lm = -w / 2 + 64, R = M.rng(it.seed || 3);
    let y = -h / 2 + 70;
    if (it.head) { say(ctx, it.head, lm, y - 18, { font: 'sans', size: 22, weight: 700, color: '#6a6458', align: 'left' }); ctx.fillStyle = 'rgba(60,55,45,0.35)'; ctx.fillRect(lm, y, w - 128, 2); y += 52; }
    const L = [];
    rows.forEach(([s, kind], i) => {
      const size = kind === 'h' ? bs * 1.45 : kind === 'q' ? bs * 1.1 : kind === 's' ? bs * 0.78 : bs, lh = size * (kind === 'h' ? 1.35 : 1.5);
      if (kind === 'sp') { y += bs * 0.8; L.push(null); return; }
      if (kind === 'g') {
        ctx.fillStyle = 'rgba(60,55,45,0.22)'; let x = lm; const end = lm + (w - 128) * (0.55 + 0.45 * R());
        while (x < end) { const wl = 30 + R() * 80, x2 = Math.min(end, x + wl); ctx.fillRect(x, y - bs * 0.32, x2 - x, bs * 0.3); x = x2 + 10; }
        L.push(null); y += bs * 1.1; return;
      }
      const isG = it.glow && it.glow[0] === i, dimA = it.glow && !isG ? 1 - 0.7 * gl * (1 - glOff) : 1;
      const col = isG ? (gl > 0.5 ? '#6a4a06' : INKD) : INKD;
      const o = { font: kind === 's' ? 'sans' : 'serif', size, weight: kind === 'h' ? 800 : kind === 'q' ? 700 : 500, color: col, align: 'left', alpha: dimA };
      const ww = Math.min(w - 128, measure(ctx, s, o));
      if (isG && gl > 0) { ctx.save(); ctx.globalAlpha *= gl; ctx.fillStyle = 'rgba(246,214,120,0.85)'; ctx.globalCompositeOperation = 'multiply'; ctx.fillRect(lm - 8, y - size * 0.95, ww + 16, size * 1.3); ctx.restore(); glow(ctx, lm + ww / 2, y - size * 0.3, ww * 0.7, GD, 0.18 * gl); }
      say(ctx, s, lm, y, Object.assign({}, o, { maxW: w - 128 }));
      L.push({ s, x0: lm, y, w: ww, o, size }); y += lh;
    });
    (it.hl || []).forEach(([ri, cue, col, sub]) => {
      const q = L[ri]; if (!q) return;
      const t0 = tt(info, cue, 0), p = E.inOutSine(seg(age, t0, t0 + 0.7)); if (p <= 0) return;
      let x0 = q.x0, ww = q.w;
      if (sub) { const j = q.s.indexOf(sub); if (j >= 0) { x0 = q.x0 + measure(ctx, q.s.slice(0, j), q.o); ww = measure(ctx, sub, q.o); } }
      const rgb = col === 'red' ? RD : GD;
      ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = col === 'red' ? 'rgba(236,150,140,0.9)' : 'rgba(246,214,120,0.92)'; ctx.fillRect(x0 - 4, q.y - q.size * 0.92, (ww + 8) * p, q.size * 1.22); ctx.restore();
      ctx.save(); ctx.strokeStyle = `rgba(${rgb},0.9)`; ctx.lineWidth = 3; ctx.shadowBlur = 10; ctx.shadowColor = `rgba(${rgb},0.8)`; line(ctx, [[x0 - 4, q.y + q.size * 0.34], [x0 - 4 + (ww + 8) * p, q.y + q.size * 0.34]]); ctx.restore();
    });
    ctx.restore();
    ctx.save(); ctx.strokeStyle = 'rgba(255,250,235,0.5)'; ctx.lineWidth = 2; ctx.strokeRect(-w / 2 + 8, -h / 2 + 8, w - 16, h - 16); ctx.restore();
    ctx.restore(); X.CUR = cur;
  };
  X.SELF.nxanb_page = 0.01;

  // ================================================================ 원칙 카드 묶음 → 빛 알갱이 → 긴 편지(두루마리)
  // (x,y) = 편지 가운데. it: w h 편지 크기 · cards [dx,dy] 카드 묶음 자리(편지 가운데 기준) · n 카드 수 · melt(cue|초) 카드가 녹아 흘러듦 ·
  //   unroll(cue|초) 편지가 위에서 아래로 펼쳐짐 · lines 편지 속 실제 문장 몇 줄 · addr(cue|초) 받는 이 'Claude' 금빛 · addrS 받는 이 글
  D.nxanb_scroll = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const t = info ? info.t : age, T = (key, d) => tt(info, it[key], d);
    const w = it.w || 560, h = it.h || 620, n = it.n || 7, [cdx, cdy] = it.cards || [-640, 40], tM = T('melt', 1e9), tU = has(it.unroll) ? T('unroll') : tM + 0.6, tTo = T('addr', 1e9);
    const mp = seg(age, tM, tM + 1.6), up = E.inOutCubic(seg(age, tU, tU + 1.8));
    ctx.save(); ctx.globalAlpha *= A;
    for (let i = 0; i < n; i++) {                                     // 카드 묶음 (부채꼴) → 녹아 사라짐
      const ca = 1 - seg(mp, i / n * 0.5, i / n * 0.5 + 0.4); if (ca <= 0) continue;
      const an = (i - (n - 1) / 2) * 0.14, x = cdx + (i - (n - 1) / 2) * 34, y = cdy + Math.abs(i - (n - 1) / 2) * 8;
      ctx.save(); ctx.translate(x, y); ctx.rotate(an); ctx.globalAlpha *= ca; ctx.fillStyle = 'rgba(22,22,24,0.95)'; ctx.fillRect(-60, -84, 120, 168); chalk(ctx, 1, 2.4, IV); ctx.strokeRect(-60, -84, 120, 168);
      ctx.lineWidth = 1.8; for (let j = 0; j < 5; j++) line(ctx, [[-42, -50 + j * 24], [-42 + (j === 4 ? 40 : 84), -50 + j * 24]]); ctx.restore();
    }
    if (mp > 0 && mp < 1) for (let i = 0; i < 140; i++) {             // 빛 알갱이가 편지로 흘러듦
      const d = hash(i, 2) * 0.6, u = E.inOutSine(seg(mp, d, d + 0.4)); if (u <= 0 || u >= 1) continue;
      const a0 = [cdx + (hash(i, 3) - 0.5) * 260, cdy + (hash(i, 4) - 0.5) * 200], b0 = [(hash(i, 5) - 0.5) * w * 0.8, -h / 2 + 40 + hash(i, 6) * h * 0.8], c0 = [(a0[0] + b0[0]) / 2, Math.min(a0[1], b0[1]) - 200];
      const [px, py] = quad(a0, c0, b0, u); glow(ctx, px, py, 10, GD, 0.7 * Math.sin(u * Math.PI)); ctx.fillStyle = 'rgba(255,240,200,0.9)'; ctx.beginPath(); ctx.arc(px, py, 2.2, 0, TAU); ctx.fill();
    }
    if (up > 0) {                                                     // 긴 편지가 펼쳐짐
      const H = h * up, y0 = -h / 2;
      glow(ctx, 0, y0 + H / 2, w * 0.9, GD, 0.1 * up);
      ctx.save(); ctx.shadowBlur = 40; ctx.shadowColor = 'rgba(0,0,0,0.7)'; ctx.fillStyle = '#d6cdb8'; ctx.fillRect(-w / 2, y0, w, H); ctx.restore();
      ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, y0, w, H); ctx.clip();
      const cur = X.CUR; X.CUR = null;
      const toP = E.outCubic(seg(age, tTo, tTo + 0.7));
      say(ctx, '받는 이', -w / 2 + 48, y0 + 64, { font: 'serif', size: 30, weight: 600, color: '#6a6458', align: 'left' });
      if (toP > 0) { glow(ctx, -w / 2 + 230, y0 + 52, 90, GD, 0.35 * toP); say(ctx, it.addrS || 'Claude', -w / 2 + 170, y0 + 66, { font: 'serif', size: 46, weight: 800, color: '#6a4a06', align: 'left', alpha: toP }); }
      ctx.fillStyle = 'rgba(60,55,45,0.35)'; ctx.fillRect(-w / 2 + 48, y0 + 92, w - 96, 2);
      let yy = y0 + 140; const R = M.rng(9);
      (it.lines || []).forEach((s) => { say(ctx, s, -w / 2 + 48, yy, { font: 'serif', size: 26, weight: 600, color: INKD, align: 'left', maxW: w - 96 }); yy += 40; });
      yy += 10;
      while (yy < y0 + H - 30) { ctx.fillStyle = 'rgba(60,55,45,0.22)'; let x = -w / 2 + 48; const end = x + (w - 96) * (0.6 + 0.4 * R()); while (x < end) { const wl = 30 + R() * 70, x2 = Math.min(end, x + wl); ctx.fillRect(x, yy - 8, x2 - x, 8); x = x2 + 9; } yy += 26; }
      X.CUR = cur; ctx.restore();
      ctx.save(); chalk(ctx, 1, 4, GD); [y0, y0 + H].forEach((yy2) => { ctx.beginPath(); ctx.ellipse(0, yy2, w / 2 + 22, 13, 0, 0, TAU); ctx.fillStyle = 'rgba(60,48,20,0.95)'; ctx.fill(); ctx.stroke(); }); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxanb_scroll = 0.01;

  // ================================================================ 문서 → 작은 사본들이 날아가 '학습 자료' 더미 → 빛 고리가 AI 로
  // (x,y) = 출발점(문서 자리). it: to [dx,dy] 더미 자리 · go(cue|초) · n · per 한 장 간격 · ai [dx,dy] AI 빛 자리 · loop(cue|초) 더미 → AI 빛 고리
  D.nxanb_copies = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.5); if (A <= 0) return;
    const t = info ? info.t : age, tG = tt(info, it.go, 0.3), n = it.n || 14, per = it.per || 0.22, [tx, ty] = it.to || [520, 120], ai = it.ai, tL = tt(info, it.loop, 1e9);
    ctx.save(); ctx.globalAlpha *= A;
    let landed = 0;
    for (let i = 0; i < n; i++) {
      const t0 = tG + i * per, u = E.inOutSine(seg(age, t0, t0 + 0.9)); if (u <= 0) continue;
      if (u >= 1) { landed++; continue; }
      const [px, py] = quad([0, 0], [tx * 0.5, Math.min(0, ty) - 220 - hash(i) * 80], [tx, ty - landed * 7], u);
      ctx.save(); ctx.translate(px, py); ctx.rotate((1 - u) * 0.6 * (hash(i, 2) - 0.5)); ctx.fillStyle = '#d6cdb8'; ctx.fillRect(-28, -36, 56, 72);
      ctx.fillStyle = 'rgba(60,55,45,0.4)'; for (let j = 0; j < 5; j++) ctx.fillRect(-20, -24 + j * 12, j === 4 ? 22 : 40, 4); ctx.restore();
      glow(ctx, px, py, 40, GD, 0.25);
    }
    for (let j = 0; j < landed; j++) { ctx.save(); ctx.translate(tx + (hash(j, 5) - 0.5) * 10, ty - j * 7); ctx.rotate((hash(j, 6) - 0.5) * 0.12); ctx.fillStyle = '#cfc6b2'; ctx.fillRect(-56, -40, 112, 80); ctx.strokeStyle = 'rgba(40,36,28,0.5)'; ctx.lineWidth = 1; ctx.strokeRect(-56, -40, 112, 80); ctx.restore(); }
    if (ai) {
      const lp = seg(age, tL, tL + 1.2);
      if (lp > 0) {
        orbAI(ctx, ai[0], ai[1], 44, E.outCubic(lp), t, 0);
        const a0 = [tx + 70, ty - landed * 7], b0 = [ai[0] - 60, ai[1] + 20], c0 = [(a0[0] + b0[0]) / 2, Math.max(a0[1], b0[1]) + 140];
        const P = []; for (let i = 0; i <= 24; i++) P.push(quad(a0, c0, b0, i / 24));
        ctx.save(); chalk(ctx, 1, 3, GD); paths(ctx, [P], E.inOutSine(lp)); if (lp >= 1) { const [x2, y2] = P[24], [x1, y1] = P[22]; arrowHead(ctx, x2, y2, Math.atan2(y2 - y1, x2 - x1), 14); } ctx.restore();
        for (let i = 0; i < 6; i++) { const u = ((t * 0.5 + i / 6) % 1); if (lp < 1) break; const [px, py] = quad(a0, c0, b0, u); glow(ctx, px, py, 12, GD, 0.7); }
      }
    }
    ctx.restore();
  };
  X.SELF.nxanb_copies = 0.01;

  // ================================================================ 두루마리를 품은 작은 불빛 (회사)
  // (x,y) 처음 자리. it: to [dx,dy] 갈 곳 · go(cue|초) · mdur 가는 시간 · r · stop(cue|초) 멈추며 한 번 깜빡(밝아짐) · shadow(cue|초) 뒤로 긴 그림자 · sdir [dx,dy] 그림자 끝 · fin
  D.nxanb_light = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.8); if (A <= 0) return;
    const t = info ? info.t : age, tG = tt(info, it.go, 1e9), mv = E.inOutSine(seg(age, tG, tG + (it.mdur || 2.2))), [tx, ty] = it.to || [0, 0];
    const x = tx * mv, y = ty * mv + Math.sin(t * 2.4) * 3, r = it.r || 30, tS = tt(info, it.stop, 1e9), st = Math.sin(Math.PI * seg(age, tS, tS + 0.8));
    const sh = E.inOutCubic(seg(age, tt(info, it.shadow, 1e9), tt(info, it.shadow, 1e9) + 2.0));
    ctx.save(); ctx.globalAlpha *= A;
    if (sh > 0) {                                                    // 긴 그림자 (빛 반대쪽 바닥으로)
      const [sx, sy] = it.sdir || [700, 260], gx = x, gy = y + r * 2.2;
      ctx.save(); ctx.globalAlpha *= sh; const g = ctx.createLinearGradient(gx, gy, gx + sx * sh, gy + sy * sh); g.addColorStop(0, 'rgba(0,0,0,0.85)'); g.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(gx - r * 0.9, gy); ctx.lineTo(gx + sx * sh - 40, gy + sy * sh + 30); ctx.lineTo(gx + sx * sh + 60, gy + sy * sh - 40); ctx.lineTo(gx + r * 0.9, gy); ctx.closePath(); ctx.fill(); ctx.restore();
    }
    glow(ctx, x, y + r * 2.4, r * 4, WM, 0.12);                       // 바닥 빛 웅덩이
    glow(ctx, x, y, r * 4.2 * (1 + 0.25 * st), GD, 0.24 + 0.2 * st); glow(ctx, x, y, r * 1.8, '255,238,200', 0.6);
    ctx.fillStyle = '#fff3d4'; ctx.beginPath(); ctx.arc(x, y, r * 0.62, 0, TAU); ctx.fill();
    ctx.save(); chalk(ctx, 0.85, 2, '120,90,30'); ctx.shadowBlur = 0; ctx.strokeRect(x - r * 0.26, y - r * 0.3, r * 0.52, r * 0.6); line(ctx, [[x - r * 0.34, y - r * 0.3], [x + r * 0.34, y - r * 0.3]]); line(ctx, [[x - r * 0.34, y + r * 0.3], [x + r * 0.34, y + r * 0.3]]); ctx.restore();
    ctx.restore();
  };
  X.SELF.nxanb_light = 0.01;

  // ================================================================ 어두운 시장 거리 → 두 갈래
  // 패널 절대 좌표(조각 x,y = 960,440). it: fork [x,y] 갈림목 · arms [[x,y],[x,y]] 두 갈래 끝 · draw(cue|초) 선이 그려짐 · tags(cue|초) 끝의 빈 쪽지 ·
  //   la lb 쪽지 위 글 · stalls true 길가 가게 차양
  D.nxanb_fork = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const t = info ? info.t : age, [fx, fy] = it.fork || [960, 470], arms = it.arms || [[560, 170], [1360, 170]], dp = E.inOutSine(seg(age, tt(info, it.draw, 0), tt(info, it.draw, 0) + 1.8));
    ctx.save(); ctx.globalAlpha *= A; ctx.translate(-it.x, -it.y);
    ctx.save(); chalk(ctx, 0.85, 3);
    const L = [[[600, 880], [fx - 50, fy + 10]], [[1320, 880], [fx + 50, fy + 10]]];
    arms.forEach(([ax, ay], i) => { const s = i ? 1 : -1; L.push([[fx + s * 50, fy + 10], [ax + s * 60, ay + 30]]); L.push([[fx, fy + 40], [ax - s * 60, ay + 40]]); });
    paths(ctx, L, dp);
    ctx.lineWidth = 2; ctx.globalAlpha *= 0.45;                      // 길 가운데 점선 (소실점 쪽으로)
    for (let i = 0; i < 9; i++) { const u0 = i / 9, u1 = u0 + 0.05, y0 = lerp(880, fy + 30, u0), y1 = lerp(880, fy + 30, u1); if (u0 < dp) line(ctx, [[960, y0], [960, y1]]); }
    ctx.restore();
    if (it.stalls !== false) {                                       // 길가 가게 차양 (원근으로 작아짐), 창에 희미한 불
      [[-1, 0.15], [-1, 0.45], [-1, 0.7], [1, 0.2], [1, 0.5], [1, 0.75]].forEach(([s, u], i) => {
        const sc = lerp(1, 0.35, u), bx = lerp(960 + s * 420, fx + s * 90, u) + s * 140 * sc, by = lerp(840, fy + 20, u), w = 200 * sc, h = 170 * sc, ap = seg(dp, 0.2 + u * 0.4, 0.5 + u * 0.4);
        if (ap <= 0) return;
        ctx.save(); ctx.globalAlpha *= ap * 0.8; chalk(ctx, 0.8, 2.2 * sc + 0.6);
        ctx.strokeRect(bx - w / 2, by - h, w, h); line(ctx, [[bx - w / 2 - 14 * sc, by - h], [bx - w / 2 + w * 0.25, by - h - 40 * sc], [bx + w / 2 - w * 0.25, by - h - 40 * sc], [bx + w / 2 + 14 * sc, by - h]]);
        for (let j = 0; j < 4; j++) line(ctx, [[bx - w / 2 + j * w / 4 + w / 8, by - h - 34 * sc], [bx - w / 2 + j * w / 4 + w / 8, by - h]]);
        glow(ctx, bx, by - h * 0.45, w * 0.5, WM, 0.08 + 0.04 * Math.sin(t * 1.1 + i)); ctx.restore();
      });
    }
    const tg = E.outCubic(seg(age, tt(info, it.tags, 1e9), tt(info, it.tags, 1e9) + 0.6));
    if (tg > 0) arms.forEach(([ax, ay], i) => {                       // 갈래 끝의 빈 쪽지 (팻말)
      ctx.save(); ctx.globalAlpha *= tg; chalk(ctx, 1, 3, IV); line(ctx, [[ax, ay + 140], [ax, ay + 40]]); ctx.restore();
      tag(ctx, ax, ay - 10, { lines: [i ? (it.lb || '놓친 것') : (it.la || '얻은 것'), ' '], size: 46, w: 260, h: 140, col: i ? 'red' : 'gold', rot: i ? 0.03 : -0.03 }, tg);
    });
    ctx.restore();
  };
  X.SELF.nxanb_fork = 0.01;

  // ================================================================ 출발선 (원근 트랙) 위 두 불빛
  // 패널 절대 좌표(조각 x,y = 960,440). it: vp [x,y] 소실점 · line y 출발선 · draw(cue|초) · a b (cue|초) 왼쪽·오른쪽 불빛 · ca cb 불빛 색 'gold'|'ivory'
  D.nxanb_track = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const t = info ? info.t : age, [vx, vy] = it.vp || [960, 250], ly = it.line || 640, dp = E.inOutSine(seg(age, tt(info, it.draw, 0), tt(info, it.draw, 0) + 1.6));
    ctx.save(); ctx.globalAlpha *= A; ctx.translate(-it.x, -it.y);
    ctx.save(); chalk(ctx, 0.7, 2.6);
    const lanes = [-3, -1, 1, 3].map((s) => [[960 + s * 340, 900], [vx + s * 16, vy]]);
    paths(ctx, lanes, dp);
    ctx.globalAlpha *= 0.4; for (let i = 1; i < 7; i++) { const u = 1 - Math.pow(0.72, i), yy = lerp(900, vy, u); if (u < dp) { const hw = lerp(1020, 48, u); line(ctx, [[960 - hw, yy], [960 + hw, yy]]); } }
    ctx.restore();
    const sl = E.inOutSine(seg(age, 0.6, 1.6)), hw = lerp(1020, 48, (900 - ly) / (900 - vy));
    ctx.save(); chalk(ctx, 1, 6, IV); paths(ctx, [[[960 - hw, ly], [960 + hw, ly]]], sl); ctx.restore();
    if (sl > 0.9) for (let i = 0; i < 24; i++) { if (i % 2) continue; ctx.fillStyle = 'rgba(239,232,216,0.5)'; ctx.fillRect(960 - hw + i * hw * 2 / 24, ly + 6, hw * 2 / 24, 10); }
    [['a', -1, it.ca || 'gold'], ['b', 1, it.cb || 'ivory']].forEach(([key, s, col]) => {
      const tA = tt(info, it[key], 1e9), p = E.outBack(seg(age, tA, tA + 0.8)); if (p <= 0) return;
      const x = 960 + s * hw * 0.42, y = ly - 46, rgb = col === 'gold' ? GD : IV, br = 1 + 0.06 * Math.sin(t * 3 + s);
      glow(ctx, x, ly + 10, 160, rgb, 0.18 * p); glow(ctx, x, y, 120 * p * br, rgb, 0.35); glow(ctx, x, y, 46 * p, '255,245,220', 0.8);
      ctx.fillStyle = '#fff6e0'; ctx.beginPath(); ctx.arc(x, y, 18 * p, 0, TAU); ctx.fill();
    });
    ctx.restore();
  };
  X.SELF.nxanb_track = 0.01;

  // ================================================================ 터미널 창 · 코드 줄이 빠르게
  // (x,y) 가운데. it: w h · go(cue|초) · rate 초당 줄 · prompt 첫 줄 글 · fin
  D.nxanb_term = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const w = it.w || 720, h = it.h || 460, tG = tt(info, it.go, 0.5), rate = it.rate || 7, dp = E.inOutSine(seg(age, 0, 1.0));
    ctx.save(); ctx.globalAlpha *= A;
    ctx.save(); ctx.fillStyle = 'rgba(10,12,14,0.94)'; ctx.shadowBlur = 40; ctx.shadowColor = 'rgba(127,179,200,0.18)'; rrect(ctx, -w / 2, -h / 2, w, h, 16); ctx.fill(); ctx.restore();
    ctx.save(); chalk(ctx, 1, 3, IV); paths(ctx, [[[-w / 2 + 16, -h / 2], [w / 2 - 16, -h / 2], [w / 2, -h / 2 + 16], [w / 2, h / 2 - 16], [w / 2 - 16, h / 2], [-w / 2 + 16, h / 2], [-w / 2, h / 2 - 16], [-w / 2, -h / 2 + 16], [-w / 2 + 16, -h / 2]], [[-w / 2, -h / 2 + 46], [w / 2, -h / 2 + 46]]], dp);
    [0, 1, 2].forEach((i) => { ctx.beginPath(); ctx.arc(-w / 2 + 28 + i * 24, -h / 2 + 23, 7, 0, TAU); ctx.stroke(); }); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 + 10, -h / 2 + 52, w - 20, h - 62); ctx.clip();
    const nl = Math.max(0, (age - tG) * rate), lh = 30, vis = Math.floor((h - 90) / lh), scroll = Math.max(0, nl - vis) * lh, COL = ['127,179,200', '232,199,90', '239,232,216', '160,200,150', '208,101,91'];
    if (it.prompt && -h / 2 + 88 - scroll > -h / 2 + 80) say(ctx, it.prompt, -w / 2 + 30, -h / 2 + 88 - scroll, { font: 'sans', size: 26, weight: 600, color: GOLD, align: 'left' });
    for (let i = 0; i < Math.ceil(nl); i++) {
      const y = -h / 2 + 88 + (i + 1) * lh - scroll; if (y < -h / 2 + 60) continue; if (y > h / 2 - 16) break;
      const part = Math.min(1, nl - i), ind = Math.floor(hash(i, 1) * 4) * 28; let x = -w / 2 + 30 + ind, budget = (w - 120 - ind) * (0.35 + 0.65 * hash(i, 2)) * part;
      for (let j = 0; budget > 0; j++) { const wl = Math.min(budget, 30 + hash(i * 7 + j, 3) * 110); ctx.fillStyle = `rgba(${COL[Math.floor(hash(i * 5 + j, 4) * COL.length)]},0.75)`; ctx.fillRect(x, y - 14, wl, 12); x += wl + 12; budget -= wl + 12; }
    }
    const cy = -h / 2 + 88 + (Math.ceil(nl) + 1) * lh - scroll;
    if (cy < h / 2 - 10 && age >= tG) { ctx.fillStyle = `rgba(${GD},${0.5 + 0.5 * Math.sin((info ? info.t : age) * 6)})`; ctx.fillRect(-w / 2 + 30, Math.min(h / 2 - 30, cy) - 18, 14, 20); }
    ctx.restore(); ctx.restore();
  };
  X.SELF.nxanb_term = 0.01;

  // ================================================================ 계단 막대 (차례로 솟음)
  // (x,y) = 바닥 가운데. it: bars [[값, 위 글, 아래 글, cue|초, 'gold'|'ivory'|'dim']…] · max · hmax · bw · gap · vs 위 글 크기 · ls 아래 글 크기 · step true 막대 사이 계단 선
  D.nxanb_stairs = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.5); if (A <= 0) return;
    const bars = it.bars || [], mx = it.max || Math.max(...bars.map((b) => b[0])), H = it.hmax || 420, bw = it.bw || 150, gap = it.gap || 70, t = info ? info.t : age;
    const W = bars.length * bw + (bars.length - 1) * gap;
    ctx.save(); ctx.globalAlpha *= A; chalk(ctx, 0.6, 2.4); line(ctx, [[-W / 2 - 40, 0], [W / 2 + 40, 0]]); ctx.restore();
    ctx.save(); ctx.globalAlpha *= A;
    bars.forEach(([v, top, sub, cue, col], i) => {
      const t0 = tt(info, cue, 0), p = E.outCubic(seg(age, t0, t0 + 1.0)); if (p <= 0) return;
      const x = -W / 2 + i * (bw + gap), hh = Math.max(6, H * v / mx) * p, rgb = col === 'gold' ? GD : IV, dim = col === 'dim';
      if (col === 'gold') glow(ctx, x + bw / 2, -hh, bw * 1.4, GD, 0.25 * p * (0.85 + 0.15 * Math.sin(t * 2)));
      ctx.fillStyle = col === 'gold' ? 'rgba(232,199,90,0.85)' : dim ? 'rgba(239,232,216,0.12)' : 'rgba(239,232,216,0.22)'; ctx.fillRect(x, -hh, bw, hh);
      ctx.save(); chalk(ctx, dim ? 0.5 : 1, 2.6, rgb); ctx.strokeRect(x, -hh, bw, hh); ctx.restore();
      if (top) say(ctx, top, x + bw / 2, -hh - 22, { font: 'serif', size: it.vs || 44, weight: 800, color: col === 'gold' ? GOLD : LIGHT, alpha: seg(p, 0.6, 1) });
      if (sub) lab(ctx, sub, x + bw / 2, 50, it.ls || 36, GRAY, { alpha: seg(p, 0.3, 1) });
    });
    ctx.restore();
  };
  X.SELF.nxanb_stairs = 0.01;

  // ================================================================ 빌딩 실루엣 n 개 · 몇 개에 불
  // (x,y) = 바닥 가운데. it: n · lit 켜질 수 · go(cue|초) · per · w 전체 폭 · hmax
  D.nxanb_city = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const n = it.n || 10, W = it.w || 760, Hm = it.hmax || 300, bw = W / n * 0.78, tG = tt(info, it.go, 1e9), per = it.per || 0.12, t = info ? info.t : age, dp = E.inOutSine(seg(age, 0, 1.2));
    const order = Array.from({ length: n }, (_, i) => i).sort((a, b) => hash(a, 11) - hash(b, 11)), litSet = new Set(order.slice(0, it.lit == null ? 8 : it.lit));
    ctx.save(); ctx.globalAlpha *= A;
    for (let i = 0; i < n; i++) {
      const x = -W / 2 + (i + 0.5) * W / n, hh = Hm * (0.45 + 0.55 * hash(i, 13)), on = litSet.has(i) ? E.outCubic(seg(age, tG + order.indexOf(i) * per, tG + order.indexOf(i) * per + 0.5)) : 0;
      if (on > 0) glow(ctx, x, -hh / 2, bw * 1.5, GD, 0.16 * on);
      ctx.fillStyle = 'rgba(16,17,20,0.95)'; ctx.fillRect(x - bw / 2, -hh * dp, bw, hh * dp);
      ctx.save(); chalk(ctx, on > 0.5 ? 1 : 0.6, 2.2, on > 0.5 ? GD : IV); ctx.strokeRect(x - bw / 2, -hh * dp, bw, hh * dp); ctx.restore();
      const cols = 3, rows = Math.floor(hh / 34);
      for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
        const wx = x - bw / 2 + 10 + c * (bw - 20) / cols, wy = -hh + 16 + r * 34; if (wy > -10 || -hh * dp > wy) continue;
        const flick = 0.75 + 0.25 * Math.sin(t * 0.8 + r * 3 + c * 7 + i);
        ctx.fillStyle = on > 0 && hash(i * 31 + r * 7 + c, 17) < 0.75 ? `rgba(255,214,140,${0.85 * on * flick})` : 'rgba(239,232,216,0.06)';
        ctx.fillRect(wx, wy, (bw - 20) / cols - 8, 18);
      }
    }
    ctx.restore();
  };
  X.SELF.nxanb_city = 0.01;

  // ================================================================ 날짜 띠 위 책 더미 셋
  // (x,y) = 띠 가운데. it: w 띠 폭 · piles [[x(띠 기준), 권 수, cue|초, 'red'|'ivory']…] · draw(cue|초) 띠가 그려짐
  function bookStack(ctx, x, y, n, p, col, seed) {
    for (let i = 0; i < n; i++) {
      const ap = seg(p, i / n * 0.85, i / n * 0.85 + 0.15); if (ap <= 0) break;
      const bw = 120 + hash(i, seed) * 50, bh = 16 + hash(i, seed + 1) * 8, dx = (hash(i, seed + 2) - 0.5) * 22, yy = y - i * 22 - 14 - (1 - E.outCubic(ap)) * 40;
      ctx.save(); ctx.globalAlpha *= ap; ctx.fillStyle = 'rgba(20,20,23,0.95)'; ctx.fillRect(x + dx - bw / 2, yy - bh / 2, bw, bh);
      chalk(ctx, 0.9, 2, col); ctx.strokeRect(x + dx - bw / 2, yy - bh / 2, bw, bh); line(ctx, [[x + dx - bw / 2 + 12, yy - bh / 2], [x + dx - bw / 2 + 12, yy + bh / 2]]); ctx.restore();
    }
  }
  D.nxanb_piles = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.5); if (A <= 0) return;
    const W = it.w || 1100, dp = E.inOutSine(seg(age, tt(info, it.draw, 0), tt(info, it.draw, 0) + 1.2));
    ctx.save(); ctx.globalAlpha *= A; chalk(ctx, 0.8, 3); paths(ctx, [[[-W / 2, 0], [W / 2, 0]]], dp); arrowHead(ctx, -W / 2 + W * dp, 0, 0, 12); ctx.restore();
    ctx.save(); ctx.globalAlpha *= A;
    (it.piles || []).forEach(([px, nb, cue, col], i) => {
      const t0 = tt(info, cue, 1e9), p = seg(age, t0, t0 + 1.4); if (p <= 0) return;
      ctx.save(); chalk(ctx, 1, 3, col === 'red' ? RD : IV); line(ctx, [[px, -10], [px, 10]]); ctx.restore();
      bookStack(ctx, px, -26, nb, p, col === 'red' ? RD : IV, 3 + i * 5);
    });
    ctx.restore();
  };
  X.SELF.nxanb_piles = 0.01;

  // ================================================================ 무거운 돌 셋이 떨어져 쌓임
  // (x,y) = 바닥 가운데. it: blocks [[글, cue|초]…] · w h 한 돌 크기 · row true 면 옆으로 나란히(gap), 아니면 위로 쌓임
  D.nxanb_blocks = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.4); if (A <= 0) return;
    const w = it.w || 300, h = it.h || 96, nb = (it.blocks || []).length, gap = it.gap || 16, span = it.row ? nb * w + (nb - 1) * gap : w * 2;
    ctx.save(); ctx.globalAlpha *= A; chalk(ctx, 0.6, 2.4); line(ctx, [[-span / 2 - 20, 0], [span / 2 + 20, 0]]); ctx.restore();
    ctx.save(); ctx.globalAlpha *= A;
    (it.blocks || []).forEach(([s, cue], i) => {
      const t0 = tt(info, cue, 1e9), p = seg(age, t0, t0 + 0.55); if (p <= 0) return;
      const fall = p < 0.8 ? E.inCubic(p / 0.8) : 1 - Math.sin((p - 0.8) / 0.2 * Math.PI) * 0.05, yy = it.row ? -h / 2 : -h / 2 - i * (h + 6), drop = (1 - fall) * -380, rot = (hash(i, 3) - 0.5) * 0.06;
      const bx = it.row ? -span / 2 + w / 2 + i * (w + gap) : (hash(i, 4) - 0.5) * 30;
      ctx.save(); ctx.translate(bx, yy + drop); ctx.rotate(rot);
      ctx.fillStyle = 'rgba(46,44,42,0.97)'; ctx.beginPath(); ctx.moveTo(-w / 2 + 14, -h / 2); ctx.lineTo(w / 2 - 8, -h / 2 + 4); ctx.lineTo(w / 2, h / 2 - 6); ctx.lineTo(-w / 2 + 4, h / 2); ctx.lineTo(-w / 2, -h / 2 + 18); ctx.closePath(); ctx.fill();
      chalk(ctx, 1, 3, IV); ctx.stroke();
      say(ctx, s, 0, 16, { font: 'hand', size: 48, color: LIGHT });
      ctx.restore();
      const land = seg(age, t0 + 0.45, t0 + 1.1);
      if (land > 0 && land < 1) for (let j = 0; j < 16; j++) { const s2 = j % 2 ? 1 : -1, d = land * (80 + hash(j, i) * 120); ctx.fillStyle = `rgba(${IV},${0.5 * (1 - land)})`; ctx.beginPath(); ctx.arc(bx + s2 * (w / 2 + d * 0.6), yy + h / 2 - d * 0.35 * Math.sin(land * Math.PI), 2.4, 0, TAU); ctx.fill(); }
    });
    ctx.restore();
  };
  X.SELF.nxanb_blocks = 0.01;

  // ================================================================ 책 → 제본이 뜯기고 → 스캐너 빛 → 디지털 / 종이는 바닥으로
  // (x,y) = 스캐너 가운데. it: go(cue|초) 책이 줄지어 옴 · tear(cue|초) 제본이 뜯기기 시작 · beam(cue|초) 스캐너 빛 · toss(cue|초) 종이가 떨어지기 시작 · n · per
  D.nxanb_scan = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const t = info ? info.t : age, tG = tt(info, it.go, 0.2), tT = tt(info, it.tear, 1e9), tB = tt(info, it.beam, 1e9), tX = tt(info, it.toss, 1e9), per = it.per || 0.9;
    ctx.save(); ctx.globalAlpha *= A;
    ctx.save(); chalk(ctx, 0.8, 3); line(ctx, [[-760, 120], [-60, 120]]); for (let i = 0; i < 9; i++) { const x = -740 + i * 80; ctx.beginPath(); ctx.arc(x, 136, 12, 0, TAU); ctx.stroke(); } ctx.restore();   // 컨베이어
    const bp = E.outCubic(seg(age, tB, tB + 0.6));                    // 스캐너 틀 + 빛
    ctx.save(); chalk(ctx, 1, 3.2); ctx.strokeRect(-60, -200, 120, 330); ctx.restore();
    if (bp > 0) { const sy = Math.sin(t * 3) * 120 - 40; const g = ctx.createLinearGradient(-60, 0, 60, 0); g.addColorStop(0, 'rgba(232,199,90,0)'); g.addColorStop(0.5, `rgba(255,236,170,${0.75 * bp})`); g.addColorStop(1, 'rgba(232,199,90,0)'); ctx.fillStyle = g; ctx.fillRect(-60, sy - 8, 120, 16); glow(ctx, 0, sy, 90, GD, 0.25 * bp); }
    const n = it.n || 6;
    for (let i = 0; i < n; i++) {                                     // 책 한 권씩: 오고 → (뜯김) → 쪽이 스캐너로
      const t0 = tG + i * per, mv = seg(age, t0, t0 + 2.4); if (mv <= 0) continue;
      const x = lerp(-820, -160, E.inOutSine(mv)), torn = seg(age, Math.max(tT, t0 + 2.2), Math.max(tT, t0 + 2.2) + 0.6);
      if (torn < 1) {                                                // 책 한 권 (옆에서 본 모습: 표지 · 쪽 단면 · 책등)
        ctx.save(); ctx.translate(x, 52); ctx.globalAlpha *= 1 - seg(torn, 0.7, 1);
        ctx.fillStyle = 'rgba(34,31,28,0.98)'; ctx.fillRect(-80, -64, 160, 128);
        ctx.fillStyle = 'rgba(214,205,184,0.9)'; ctx.fillRect(-58, -54, 130, 108);
        ctx.strokeStyle = 'rgba(120,110,90,0.7)'; ctx.lineWidth = 1; for (let q = 0; q < 9; q++) line(ctx, [[-56, -50 + q * 12], [70, -50 + q * 12]]);
        chalk(ctx, 1, 2.6, IV); ctx.strokeRect(-80, -64, 160, 128);
        ctx.save(); ctx.translate(-80 - torn * 70, -torn * 60); ctx.rotate(-torn * 1.1);                 // 책등: 뜯기며 날아감
        ctx.fillStyle = torn > 0 ? 'rgba(120,40,36,0.95)' : 'rgba(60,52,40,0.98)'; ctx.fillRect(0, -64, 22, 128); chalk(ctx, 1, 2.2, torn > 0 ? RD : IV); ctx.strokeRect(0, -64, 22, 128); ctx.restore();
        ctx.restore();
      }
      if (torn > 0.6) for (let j = 0; j < 5; j++) {                   // 쪽들이 스캐너를 지남
        const pj = seg(age, t0 + 2.8 + j * 0.16, t0 + 3.8 + j * 0.16); if (pj <= 0 || pj >= 1) continue;
        const px = lerp(-130, 140, pj), py = 70 - Math.sin(pj * Math.PI) * 40;
        ctx.save(); ctx.translate(px, py); ctx.rotate(-0.1 + pj * 0.2);
        if (px < 0) { ctx.fillStyle = 'rgba(214,205,184,0.95)'; ctx.fillRect(-26, -34, 52, 68); }
        else { glow(ctx, 0, 0, 44, GD, 0.5); ctx.strokeStyle = 'rgba(255,236,170,0.95)'; ctx.lineWidth = 2; ctx.strokeRect(-26, -34, 52, 68); for (let q = 0; q < 4; q++) ctx.fillRect(-18, -22 + q * 12, 30, 3); }
        ctx.restore();
        if (px > 0) {                                                 // 디지털 쪽은 위로 · 종이는 바닥으로
          const up = seg(pj, 0.55, 1); glow(ctx, px + up * 220, py - up * 200, 18, GD, 0.6 * (1 - up));
          const dropT = Math.max(tX, t0 + 3.2 + j * 0.16), fd = seg(age, dropT, dropT + 1.0);
          if (fd > 0) { ctx.save(); ctx.translate(px + 40 + fd * 70, py + 30 + E.inCubic(fd) * 190); ctx.rotate(fd * 1.6 * (j % 2 ? 1 : -1)); ctx.fillStyle = 'rgba(214,205,184,0.9)'; ctx.fillRect(-24, -30, 48, 60); ctx.restore(); }
        }
      }
    }
    const pile = seg(age, tX + 0.8, tX + 4); if (pile > 0) { ctx.save(); ctx.globalAlpha *= pile; for (let j = 0; j < 14; j++) { ctx.save(); ctx.translate(230 + hash(j, 2) * 200, 236 - hash(j, 3) * 26); ctx.rotate((hash(j, 4) - 0.5) * 1.2); ctx.fillStyle = 'rgba(200,191,170,0.85)'; ctx.fillRect(-26, -10, 52, 20); ctx.restore(); } ctx.restore(); }
    ctx.save(); chalk(ctx, 0.6, 2.4); line(ctx, [[-800, 250], [700, 250]]); ctx.restore();
    ctx.restore();
  };
  X.SELF.nxanb_scan = 0.01;

  // ================================================================ 분필 저울 두 접시 (왼쪽 금빛 표시 · 오른쪽 붉은 표시)
  // (x,y) = 받침점. it: bl 팔 반 길이 · la lb 접시 위 글 · a(cue|초) 왼쪽 표시 · b(cue|초) 오른쪽 표시 · tilt -1~1 (왼쪽이 내려가면 −)
  D.nxanb_balance = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.6); if (A <= 0) return;
    const bl = it.bl || 380, dp = E.inOutSine(seg(age, 0, 1.2)), ta = tt(info, it.a, 1e9), tb = tt(info, it.b, 1e9), pa = E.outCubic(seg(age, ta, ta + 0.6)), pb = E.outCubic(seg(age, tb, tb + 0.6));
    const ang = 0.08 * (it.tilt || 0) * E.inOutSine(seg(age, tb, tb + 1.0)), t = info ? info.t : age;
    ctx.save(); ctx.globalAlpha *= A; chalk(ctx, 1, 3.6, IV);
    paths(ctx, [[[0, 330], [0, 0]], [[-90, 330], [90, 330]]], dp);
    ctx.save(); ctx.rotate(ang); paths(ctx, [[[-bl, 0], [bl, 0]]], dp);
    [[-bl, it.la, pa, 'gold'], [bl, it.lb, pb, 'red']].forEach(([px, s, p, col]) => {
      ctx.save(); ctx.translate(px, 0); ctx.rotate(-ang); chalk(ctx, 1, 3, IV); paths(ctx, [[[0, 0], [-90, 150]], [[0, 0], [90, 150]]], dp);
      ctx.beginPath(); ctx.ellipse(0, 152, 120, 22, 0, 0, Math.PI); ctx.stroke(); line(ctx, [[-120, 152], [120, 152]]);
      if (p > 0) {
        const rgb = col === 'gold' ? GD : RD; glow(ctx, 0, 100, 150, rgb, 0.25 * p);
        if (s) say(ctx, s, 0, 132, { font: 'serif', size: 40, weight: 800, color: col === 'gold' ? GOLD : '#e48a7e', alpha: p, maxW: 260 });
        ctx.save(); chalk(ctx, 1, 6, rgb); ctx.shadowBlur = 16;
        if (col === 'gold') paths(ctx, [[[-30, 40], [-8, 64], [36, 16]]], p); else paths(ctx, [[[-26, 18], [26, 70]], [[26, 18], [-26, 70]]], p);
        ctx.restore();
      }
      ctx.restore();
    });
    ctx.restore();
    glow(ctx, 0, 0, 30, GD, 0.4 * (0.8 + 0.2 * Math.sin(t * 2))); ctx.fillStyle = '#efe0b0'; ctx.beginPath(); ctx.arc(0, 0, 9, 0, TAU); ctx.fill();
    ctx.restore();
  };
  X.SELF.nxanb_balance = 0.01;

  // ================================================================ 작은 책 수백 권 → 한 권이 금빛으로 커짐
  // (x,y) = 책장 가운데. it: cols rows · cw ch 칸 크기 · go(cue|초) 물결처럼 놓임 · one(cue|초) 한 권 · sel 번호 · to [dx,dy] 커져서 갈 곳 · osc
  D.nxanb_shelf = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.5); if (A <= 0) return;
    const C = it.cols || 40, R = it.rows || 12, cw = it.cw || 22, chh = it.ch || 40, tG = tt(info, it.go, 0.2), tO = tt(info, it.one, 1e9), sel = it.sel == null ? Math.floor(C * R * 0.62) : it.sel;
    const W = C * cw, H = R * (chh + 10), op = E.inOutCubic(seg(age, tO, tO + 1.0)), [tx, ty] = it.to || [0, 0], osc = it.osc || 5;
    ctx.save(); ctx.globalAlpha *= A;
    for (let i = 0; i < C * R; i++) {
      const q = i % C, r = Math.floor(i / C), ap = seg(age, tG + (q + r * 0.6) * 0.03, tG + (q + r * 0.6) * 0.03 + 0.3); if (ap <= 0) continue;
      let x = -W / 2 + (q + 0.5) * cw, y = -H / 2 + r * (chh + 10) + chh / 2, s = 1, a = 0.55 * (1 - 0.5 * op);
      const isS = i === sel; if (isS) { x = lerp(x, tx, op); y = lerp(y, ty, op); s = lerp(1, osc, op); a = 1; }
      const hh = chh * (0.8 + 0.2 * hash(i, 3));
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.globalAlpha *= ap * a;
      if (isS && op > 0) glow(ctx, 0, 0, 30, GD, 0.6 * op);
      ctx.fillStyle = isS && op > 0 ? 'rgba(80,62,20,0.95)' : 'rgba(28,27,26,0.95)'; ctx.fillRect(-cw * 0.38, -hh / 2, cw * 0.76, hh);
      ctx.strokeStyle = isS && op > 0 ? `rgba(${GD},0.95)` : `rgba(${IV},0.5)`; ctx.lineWidth = 1.2 / s; ctx.strokeRect(-cw * 0.38, -hh / 2, cw * 0.76, hh);
      ctx.fillRect(-cw * 0.25, -hh * 0.3, cw * 0.5, 1.4 / s);
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxanb_shelf = 0.01;

  // ================================================================ 원근 밤 바닥 + 긴 분필 선 (+ 뒤쪽 넘어 버린 붉은 점선)
  // 패널 절대 좌표(조각 x,y = 960,440). it: hy 지평선 y · ly 선 y · draw(cue|초) 금빛 선이 그어짐 · cross(cue|초) 뒤쪽 붉은 점선(넘은 선)
  D.nxanb_ground = (ctx, it, k, age, info) => {
    const A = fadeIn(age, it, 0.8); if (A <= 0) return;
    const hy = it.hy || 380, ly = it.ly || 620, t = info ? info.t : age, gp = E.inOutSine(seg(age, 0, 1.4));
    ctx.save(); ctx.globalAlpha *= A; ctx.translate(-it.x, -it.y);
    ctx.save(); chalk(ctx, 0.4, 1.6);
    for (let i = -8; i <= 8; i++) paths(ctx, [[[960 + i * 260, 900], [960 + i * 18, hy]]], gp);
    for (let j = 1; j < 9; j++) { const u = 1 - Math.pow(0.7, j), y = lerp(900, hy, u); if (u < gp) line(ctx, [[0, y], [1920, y]]); }
    ctx.restore();
    const cp = E.inOutSine(seg(age, tt(info, it.cross, 1e9), tt(info, it.cross, 1e9) + 1.0));
    if (cp > 0) { const yy = lerp(ly, hy, 0.55), hw = lerp(1100, 80, 0.55); dotted(ctx, [[960 - hw * cp, yy], [960 + hw * cp, yy]], 0.75, RD, 3, [10, 12]); }
    const dp = E.inOutSine(seg(age, tt(info, it.draw, 1e9), tt(info, it.draw, 1e9) + 1.6));
    if (dp > 0) {
      const hw = 900, x0 = 960 - hw, x1 = lerp(x0, 960 + hw, dp);
      ctx.save(); chalk(ctx, 1, 7, GD); ctx.shadowBlur = 22; ctx.shadowColor = 'rgba(232,199,90,0.7)'; line(ctx, [[x0, ly], [x1, ly + Math.sin(dp * 6) * 2]]); ctx.restore();
      glow(ctx, x1, ly, 60, GD, 0.5 * (1 - seg(dp, 0.9, 1)));
      for (let i = 0; i < 18; i++) { const u = hash(i, 5); if (u > dp) continue; ctx.fillStyle = `rgba(${GD},${0.35 * (1 - (dp - u))})`; ctx.beginPath(); ctx.arc(x0 + u * hw * 2, ly + 8 + hash(i, 6) * 10, 1.8, 0, TAU); ctx.fill(); }
    }
    ctx.restore();
  };
  X.SELF.nxanb_ground = 0.01;
})();
