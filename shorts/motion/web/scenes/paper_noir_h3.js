// 오픈AI 편 대본 v2 (2026-11-11) — 화면 h3 전용 맞춤 그림 조각 (이름은 반드시 nxh3_ 로 시작, eps/_oa_vis_h3.py 에서 I("nxh3_이름", …)).
// 4장 '돈과 닷새' · 5장 '더 큰 계단' (k 53 ~ 161). 공통 조각은 paper_noir.js · 구간 조각은 paper_noir_g*.js (고치지 않고 그대로 부름).
//   nxh3_page   실제 문서 한 쪽(법원 소장 등): 영화 색 + 가장자리 어둠, 천천히 다가감, 한 줄씩 금빛 형광펜이 그어짐 (사진 안 비율 좌표)
//   nxh3_cal    닷새 달력 다섯 칸 (2023.11.17 금 ~ 21 화): 같은 자리에서 칸이 붉게·금빛으로 바뀌어 4장 내내 이어짐
//   nxh3_race   저금통(기부금) 높이 ↔ 해마다 10배로 솟는 계산 곡선 (선을 넘으면 붉게)
//   nxh3_toggle GPT-4o 스위치가 꺼지고 말풍선이 쏟아진 뒤 다시 켜짐
//   nxh3_agent  에이전트 로봇이 스스로 할 일 목록을 쓰고 도구(돋보기·코드 창)를 차례로 집어 들고 끝까지 체크
//   nxh3_stack  투자사 이름표가 날아와 금빛 막대 하나로 쌓임 (비율 = 투자액)
//   nxh3_tag    건물에 매달린 가격표 (흔들림)
//   nxh3_pulse  한 점에서 금빛(붉은) 고리가 퍼져 나감
//   nxh3_table  분필 회의 탁자와 의자 (빈자리 = 점선)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', RED = '#d0655b', LIGHT = '#f3efe6', GRAY = '#a7a296';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const glow = (ctx, x, y, r, a, rgb = '255,226,160') => {
    if (a <= 0 || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const chalk = (ctx, col = 'rgba(239,232,216,0.92)', w = 4, blur = 10, sc = 'rgba(240,226,196,0.35)') => {
    ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = blur; ctx.shadowColor = sc;
  };
  const line = (ctx, pts) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); };
  const part = (ctx, pts, p) => {                                 // 꺾은선을 p(0~1) 만큼 그림
    if (pts.length < 2 || p <= 0) return pts[0];
    let tot = 0; for (let i = 1; i < pts.length; i++) tot += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    let bud = tot * Math.min(1, p), hx = pts[0][0], hy = pts[0][1];
    ctx.beginPath(); ctx.moveTo(hx, hy);
    for (let i = 1; i < pts.length && bud > 0; i++) {
      const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]), u = Math.min(1, bud / l);
      hx = M.lerp(pts[i - 1][0], pts[i][0], u); hy = M.lerp(pts[i - 1][1], pts[i][1], u); ctx.lineTo(hx, hy); bud -= l;
    }
    ctx.stroke(); return [hx, hy];
  };
  const rr = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
  const say = (ctx, s, x, y, o) => X.text(ctx, s, x, y, o);

  // ================================================================ 실제 문서 한 쪽 + 금빛 형광펜
  // it: img · w h · zoom [시작, 끝] · fx fy (다가가는 곳, 사진 안 비율) · kb 다가가는 시간 · grade · fin · feather
  //     hl [[u0, v0, u1, v1, cue|초, 'gold'|'red', 긋는 시간]] (사진 안 비율 좌표: 왼쪽 위 0,0)
  D.nxh3_page = (ctx, it, k, age, info) => {
    const img = X.imgs[it.img]; if (!img) return;
    const w = it.w || 900, h = it.h || 800, kb = E.inOutSine(seg(age, 0, it.kb || 9)), zz = it.zoom || [1, 1.08];
    const z = M.lerp(zz[0], zz[1], kb), o = { zoom: z, fx: it.fx, fy: it.fy }, a = Math.min(1, age / (it.fin || 0.8));
    // 종이를 따로 그린 뒤 가장자리를 투명하게 녹여서 얹음 (어두운 테두리 선이 보이지 않게)
    const cv = pageBuf(it, w, h), c = cv.getContext('2d');
    c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; c.clearRect(0, 0, w, h);
    c.translate(w / 2, h / 2);
    c.filter = it.grade || 'sepia(0.28) saturate(0.55) brightness(0.74) contrast(1.15)';
    X.drawImg(c, img, w, h, o); c.filter = 'none';
    ctx.save(); ctx.globalAlpha *= a;
    const ctx0 = ctx; ctx = c;                                     // 아래 형광펜도 버퍼에 그림
    ctx.save();
    const [sx, sy, sw, sh] = X.imgRect(img, w, h, o), mx = (u) => -w / 2 + (u * img.width - sx) * w / sw, my = (v) => -h / 2 + (v * img.height - sy) * h / sh;
    (it.hl || []).forEach(([u0, v0, u1, v1, cue, col, du]) => {
      const t0 = tt(info, cue, 1), p = E.inOutSine(seg(age, t0, t0 + (du || 0.8))); if (p <= 0) return;
      const x0 = mx(u0), x1 = mx(u1), y0 = my(v0), y1 = my(v1), xe = M.lerp(x0, x1, p), rgb = col === 'red' ? '208,101,91' : '232,199,90';
      ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(${col === 'red' ? '236,150,140' : '246,214,120'},0.95)`;
      ctx.fillRect(x0, y0, xe - x0, y1 - y0); ctx.restore();
      ctx.save(); ctx.fillStyle = `rgba(${rgb},0.16)`; ctx.fillRect(x0, y0, xe - x0, y1 - y0);
      ctx.strokeStyle = `rgba(${rgb},0.95)`; ctx.lineWidth = 4; ctx.shadowBlur = 14; ctx.shadowColor = `rgba(${rgb},0.9)`;
      line(ctx, [[x0, y1 + 4], [xe, y1 + 4]]); ctx.restore();
    });
    ctx.restore();
    const fe = it.feather == null ? 0.12 : it.feather;                // 가장자리: 안쪽은 그대로, 바깥으로 갈수록 투명
    c.globalCompositeOperation = 'destination-out';                    // 네 가장자리 띠만큼 지움 (겹치는 모서리는 곱해져 더 옅어짐)
    [[-w / 2, 0, -w / 2 + w * fe, 0, -w / 2, -h / 2, w * fe, h], [w / 2, 0, w / 2 - w * fe, 0, w / 2 - w * fe, -h / 2, w * fe, h],
     [0, -h / 2, 0, -h / 2 + h * fe, -w / 2, -h / 2, w, h * fe], [0, h / 2, 0, h / 2 - h * fe, -w / 2, h / 2 - h * fe, w, h * fe]].forEach((q) => {
      const g = c.createLinearGradient(q[0], q[1], q[2], q[3]); g.addColorStop(0, 'rgba(0,0,0,1)'); g.addColorStop(1, 'rgba(0,0,0,0)');
      c.fillStyle = g; c.fillRect(q[4], q[5], q[6], q[7]);
    });
    c.globalCompositeOperation = 'source-over';
    ctx = ctx0;
    ctx.drawImage(cv, -w / 2, -h / 2, w, h);
    ctx.restore();
  };
  X.SELF.nxh3_page = 0.01;
  const bufs = new WeakMap();
  function pageBuf(it, w, h) {
    let cv = bufs.get(it);
    if (!cv || cv.width !== Math.round(w) || cv.height !== Math.round(h)) { cv = document.createElement('canvas'); cv.width = Math.round(w); cv.height = Math.round(h); bufs.set(it, cv); }
    return cv;
  }

  // ================================================================ 닷새 달력 다섯 칸 (item 위치 = 가운데 칸 가운데)
  // it: cw ch gap · days [[날, 요일]…] · pre true 면 이미 그려진 채 · draw 그리는 시간 · fin
  //     marks [[칸, cue|초, 'red'|'gold'|'pass'|'ring']] (뒤 것이 앞 것을 덮음, 'ring' 은 덧그림) · five [cue|초, 'red'|'gold'] 다섯 칸을 묶는 괄호
  const DAYS = [['17', '금'], ['18', '토'], ['19', '일'], ['20', '월'], ['21', '화']];
  D.nxh3_cal = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, cw = it.cw || 150, ch = it.ch || 112, gap = it.gap || 22, days = it.days || DAYS, n = days.length;
    const pd = it.pre ? 1 : E.inOutSine(seg(age, 0, it.draw || 1.2)), fa = it.pre ? 1 : Math.min(1, age / (it.fin || 0.4));
    const cx = (i) => (i - (n - 1) / 2) * (cw + gap);
    ctx.save(); ctx.globalAlpha *= fa;
    days.forEach(([d, wd], i) => {
      const pi = seg(pd, i / (n + 1), (i + 2) / (n + 1)); if (pi <= 0) return;
      let st = null, sp = 0, ring = 0;
      (it.marks || []).forEach(([j, cue, kind]) => {
        if (j !== i) return; const tm = tt(info, cue, 0), p = seg(age, tm, tm + 0.5); if (p <= 0) return;
        if (kind === 'ring') ring = Math.max(ring, p); else { st = kind; sp = p; }
      });
      const x = cx(i), x0 = x - cw / 2, y0 = -ch / 2;
      ctx.save();
      if (st === 'red' || st === 'gold') {
        const rgb = st === 'red' ? '208,101,91' : '232,199,90';
        glow(ctx, x, 0, cw * 1.05, 0.22 * sp, rgb);
        ctx.fillStyle = `rgba(${rgb},${0.30 * sp})`; rr(ctx, x0, y0, cw, ch, 12); ctx.fill();
      }
      if (st === 'pass') { ctx.fillStyle = `rgba(6,7,9,${0.45 * sp})`; rr(ctx, x0, y0, cw, ch, 12); ctx.fill(); }
      const col = st === 'red' ? `rgba(208,101,91,${0.5 + 0.5 * sp})` : st === 'gold' ? `rgba(232,199,90,${0.5 + 0.5 * sp})` : 'rgba(239,232,216,0.85)';
      chalk(ctx, col, st === 'red' || st === 'gold' ? 4 : 3);
      ctx.save(); ctx.beginPath(); ctx.rect(x0 - 10, y0 - 10, (cw + 20) * pi, ch + 20); ctx.clip();
      rr(ctx, x0, y0, cw, ch, 12); ctx.stroke();
      ctx.lineWidth = 2; line(ctx, [[x0 + 8, y0 + 26], [x0 + cw - 8, y0 + 26]]);
      ctx.fillStyle = 'rgba(239,232,216,0.6)'; [0.3, 0.7].forEach((u) => { ctx.beginPath(); ctx.arc(x0 + cw * u, y0, 5, 0, TAU); ctx.fill(); });   // 달력 고리
      ctx.restore();
      ctx.shadowBlur = 0; ctx.globalAlpha *= pi;
      const dim = st === 'pass' ? 1 - 0.55 * sp : 1;
      say(ctx, d, x, y0 + 26 + (ch - 26) * 0.56, { font: 'serif', size: Math.round(ch * 0.48), color: st === 'red' ? '#f3d9d4' : st === 'gold' ? '#fff3cf' : `rgba(243,239,230,${dim})` });
      say(ctx, wd, x, y0 + ch - 9, { font: 'hand', size: 30, color: st === 'red' ? RED : st === 'gold' ? GOLD : wd === '토' || wd === '일' ? `rgba(167,162,150,${dim})` : `rgba(207,201,187,${dim})` });
      if (st === 'pass') { chalk(ctx, `rgba(239,232,216,${0.55 * sp})`, 3, 0); part(ctx, [[x0 + 16, y0 + ch - 12], [x0 + cw - 16, y0 + 34]], sp); }
      if (ring > 0) { chalk(ctx, `rgba(232,199,90,${ring * (0.6 + 0.4 * Math.sin(t * 4))})`, 3, 16, 'rgba(232,199,90,0.8)'); rr(ctx, x0 - 10, y0 - 10, cw + 20, ch + 20, 18); ctx.stroke(); }
      ctx.restore();
    });
    if (it.five) {                                                          // 다섯 칸을 묶는 괄호 (닷새)
      const tf = tt(info, it.five[0], 0), p = E.inOutSine(seg(age, tf, tf + 0.9)), rgb = it.five[1] === 'red' ? '208,101,91' : '232,199,90';
      if (p > 0) {
        const xa = cx(0) - cw / 2, xb = cx(n - 1) + cw / 2, y = ch / 2 + 22;
        ctx.save(); chalk(ctx, `rgba(${rgb},0.95)`, 4, 14, `rgba(${rgb},0.8)`);
        part(ctx, [[xa, y - 10], [xa, y], [xb, y], [xb, y - 10]], p); ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxh3_cal = 0.01;

  // ================================================================ 저금통(기부금) ↔ 해마다 10배로 솟는 계산 (item 위치 = 그래프 왼쪽 아래 원점)
  // it: w h · yrs 눈금 수 · ax(cue|초) 축 · pig(cue|초) 저금통·금빛 기부금 선 · comp(cue|초) 계산 곡선 · cdur · gap(cue|초) 벌어진 틈 표시
  D.nxh3_race = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 1100, H = it.h || 560, N = it.yrs || 4, lvl = it.lvl || 0.16;
    const pa = E.inOutSine(seg(age, tt(info, it.ax, 0), tt(info, it.ax, 0) + 0.9)), tp = tt(info, it.pig, 0.3), pp = E.outCubic(seg(age, tp, tp + 0.8));
    const tc = tt(info, it.comp, 2), pc = seg(age, tc, tc + (it.cdur || 2.4)), tg = tt(info, it.gap, 99), pg = E.outCubic(seg(age, tg, tg + 0.7));
    ctx.save();
    chalk(ctx, 'rgba(239,232,216,0.75)', 3);
    part(ctx, [[0, -H - 20], [0, 0], [W + 30, 0]], pa);
    if (pa >= 1) { ctx.lineWidth = 3; for (let i = 1; i <= N; i++) { const x = W * i / N; line(ctx, [[x, -10], [x, 10]]); }
      ctx.shadowBlur = 0; for (let i = 1; i <= N; i++) say(ctx, `${i}년`, W * i / N, 52, { font: 'hand', size: 34, color: GRAY }); }
    const don = (u) => -H * lvl * (0.35 + 0.65 * u);                       // 기부금: 천천히 쌓이는 금빛 선
    if (pp > 0) {
      const px = -150, py = -10;                                           // 저금통 (원점 왼쪽)
      ctx.save(); ctx.globalAlpha *= pp; if (X.I.piggy) X.I.piggy(ctx, px, py - 70, 1.15, { color: IVORY, fill: 'rgba(0,0,0,0)', width: 5 }); ctx.restore();
      const r = M.rng(5); for (let i = 0; i < 7; i++) {                    // 동전이 하나씩 떨어짐
        const s = tp + 0.2 + i * 0.22, u = seg(age, s, s + 0.4); if (u <= 0 || u >= 1) continue;
        ctx.fillStyle = `rgba(232,199,90,${1 - u * 0.6})`; ctx.beginPath(); ctx.ellipse(px + (r() - 0.5) * 10, py - 260 + u * 150, 14, 6, 0, 0, TAU); ctx.fill();
      }
      const pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40; pts.push([W * u, don(u)]); }
      chalk(ctx, `rgba(232,199,90,${0.95 * pp})`, 6, 16, 'rgba(232,199,90,0.8)'); part(ctx, pts, E.inOutSine(seg(age, tp + 0.3, tp + 1.6)));
    }
    if (pc > 0) {                                                           // 계산: 1년에 10배 (선형 눈금 위에서는 끝에서 치솟음)
      const pts = []; for (let i = 0; i <= 120; i++) { const u = i / 120; pts.push([W * u, -H * (Math.pow(10, N * u) - 1) / (Math.pow(10, N) - 1)]); }
      const cross = pts.findIndex(([x, y], i) => i > 0 && y < don(x / W)), q = pc * 120;
      ctx.save(); chalk(ctx, 'rgba(239,232,216,0.95)', 5, 12);
      part(ctx, pts.slice(0, Math.max(2, Math.min(cross, Math.ceil(q) + 1))), Math.min(1, q / Math.max(1, cross)));
      if (q > cross) { chalk(ctx, 'rgba(208,101,91,0.98)', 6, 18, 'rgba(208,101,91,0.9)'); const tail = pts.slice(cross - 1); part(ctx, tail, (q - cross + 1) / tail.length); }
      const hd = pts[Math.min(120, Math.floor(q))]; glow(ctx, hd[0], hd[1], 40, 0.6, q > cross ? '208,101,91' : '255,236,190');
      ctx.restore();
    }
    if (pg > 0) {                                                           // 마지막 해의 벌어진 틈 (붉은 화살표)
      const x = W - 6, y0 = don(1) - 8, y1 = -H + 16;
      ctx.save(); chalk(ctx, `rgba(208,101,91,${pg})`, 4, 12, 'rgba(208,101,91,0.8)'); ctx.setLineDash([12, 10]);
      line(ctx, [[x + 40, y0], [x + 40, M.lerp(y0, y1, pg)]]); ctx.setLineDash([]); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxh3_race = 0.01;

  // ================================================================ GPT-4o 스위치 (item 위치 = 스위치 가운데)
  // it: w · label · off(cue|초) 꺼짐 · on2(cue|초) 다시 켜짐 · bubbles [[dx, dy, 글, cue|초, 크기]] 말풍선 · fs
  D.nxh3_toggle = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 360, H = W * 0.46, a = E.outCubic(seg(age, 0, 0.6));
    const tf = tt(info, it.off, 99), tn = tt(info, it.on2, 99), off = E.inOutCubic(seg(age, tf, tf + 0.35)) * (1 - E.inOutCubic(seg(age, tn, tn + 0.35)));
    ctx.save(); ctx.globalAlpha *= a;
    const lit = 1 - off;
    glow(ctx, 0, 0, W * 0.95, 0.3 * lit);
    ctx.fillStyle = `rgba(${Math.round(M.lerp(30, 120, lit))},${Math.round(M.lerp(30, 96, lit))},${Math.round(M.lerp(34, 40, lit))},0.85)`;
    rr(ctx, -W / 2, -H / 2, W, H, H / 2); ctx.fill();
    chalk(ctx, lit > 0.5 ? 'rgba(232,199,90,0.95)' : 'rgba(239,232,216,0.7)', 5, 14, lit > 0.5 ? 'rgba(232,199,90,0.8)' : 'rgba(240,226,196,0.3)');
    rr(ctx, -W / 2, -H / 2, W, H, H / 2); ctx.stroke();
    const kx = M.lerp(-W / 2 + H / 2, W / 2 - H / 2, lit);
    ctx.fillStyle = lit > 0.5 ? '#fff3cf' : '#8e8a82'; ctx.shadowBlur = 0; ctx.beginPath(); ctx.arc(kx, 0, H / 2 - 12, 0, TAU); ctx.fill();
    say(ctx, lit > 0.5 ? 'ON' : 'OFF', lit > 0.5 ? -W * 0.18 : W * 0.18, 16, { font: 'sans', size: 42, weight: 800, color: lit > 0.5 ? '#2a2210' : '#cfc9bb' });
    if (it.label) say(ctx, it.label, 0, -H / 2 - 40, { font: 'serif', size: it.fs || 64, color: lit > 0.5 ? GOLD : LIGHT });
    (it.bubbles || []).forEach(([dx, dy, s, cue, fs], i) => {              // 말풍선이 하나씩 튀어나옴
      const tb = tt(info, cue, 1), p = E.outBack(seg(age, tb, tb + 0.4)); if (p <= 0) return;
      const sz = fs || 36; ctx.save(); ctx.font = `700 ${sz}px sans-serif`; const bw = Math.max(ctx.measureText(s).width * 1.05, sz * 2) + 50, bh = sz * 1.9;
      ctx.translate(dx, dy + Math.sin(t * 2 + i) * 4); ctx.scale(p, p);
      ctx.fillStyle = 'rgba(16,18,24,0.92)'; rr(ctx, -bw / 2, -bh / 2, bw, bh, 22); ctx.fill();
      chalk(ctx, 'rgba(239,232,216,0.9)', 3, 8); rr(ctx, -bw / 2, -bh / 2, bw, bh, 22); ctx.stroke();
      const sgn = dx > 0 ? -1 : 1; line(ctx, [[sgn * bw * 0.2, bh / 2 - 2], [sgn * bw * 0.32, bh / 2 + 22], [sgn * bw * 0.06, bh / 2 - 2]]);
      ctx.shadowBlur = 0; say(ctx, s, 0, sz * 0.36, { font: 'sans', size: sz, weight: 700, color: LIGHT });
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxh3_toggle = 0.01;

  // ================================================================ 에이전트 (item 위치 = 로봇 발 가운데)
  // it: plan(cue|초) 할 일 목록이 한 줄씩 · tool(cue|초) 도구를 차례로 · done(cue|초) 체크 · items [글…] 할 일 · lx ly 목록 자리(상대)
  D.nxh3_agent = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, a = E.outCubic(seg(age, 0, 0.7)), tp = tt(info, it.plan, 1), tl = tt(info, it.tool, 2.5), td = tt(info, it.done, 4);
    const items = it.items || ['자료 찾기', '코드 짜기', '시험해 보기'], lx = it.lx == null ? 330 : it.lx, ly = it.ly == null ? -470 : it.ly, gap = 92;
    ctx.save(); ctx.globalAlpha *= a;
    glow(ctx, 0, -190, 220, 0.18);
    if (X.I.oa_robot) X.I.oa_robot(ctx, 0, -190, 1.5, { color: IVORY, fill: 'rgba(0,0,0,0)', width: 5 });
    const eye = 0.5 + 0.5 * Math.sin(t * 3); glow(ctx, 0, -250, 60, 0.25 * eye, '232,199,90');
    // 할 일 목록 (오른쪽 위)
    ctx.save(); chalk(ctx, 'rgba(239,232,216,0.85)', 3); rr(ctx, lx - 40, ly - 60, 520, 60 + items.length * gap + 30, 16);
    ctx.save(); ctx.beginPath(); ctx.rect(lx - 50, ly - 70, 540 * E.inOutSine(seg(age, tp - 0.3, tp + 0.3)), 600); ctx.clip(); ctx.stroke(); ctx.restore(); ctx.restore();
    items.forEach((s, i) => {
      const p = seg(age, tp + i * 0.35, tp + i * 0.35 + 0.4), y = ly + 10 + i * gap; if (p <= 0) return;
      ctx.save(); ctx.globalAlpha *= p; chalk(ctx, 'rgba(239,232,216,0.9)', 3, 6); ctx.strokeRect(lx, y - 24, 40, 40);
      ctx.shadowBlur = 0; say(ctx, s, lx + 70, y + 10, { font: 'hand', size: 44, color: LIGHT, align: 'left' }); ctx.restore();
      const pc = seg(age, td + i * 0.3, td + i * 0.3 + 0.3); if (pc > 0) { ctx.save(); chalk(ctx, GOLD, 6, 14, 'rgba(232,199,90,0.85)'); part(ctx, [[lx + 6, y - 2], [lx + 18, y + 12], [lx + 46, y - 30]], pc); ctx.restore(); }
    });
    // 도구 두 개 (아래 오른쪽): 돋보기 · 코드 창 — 차례로 빛나며 로봇 손에서 빛 선이 이어짐
    const tools = [[lx + 60, 30], [lx + 330, 30]];
    tools.forEach(([x, y], i) => {
      const p = seg(age, tl + i * 0.6, tl + i * 0.6 + 0.45), on = p > 0 ? 0.55 + 0.45 * Math.sin(t * 3 + i) : 0;
      ctx.save(); chalk(ctx, p > 0 ? 'rgba(232,199,90,0.95)' : 'rgba(239,232,216,0.55)', 4, p > 0 ? 16 : 6, p > 0 ? 'rgba(232,199,90,0.8)' : 'rgba(240,226,196,0.3)');
      if (i === 0) { ctx.beginPath(); ctx.arc(x, y - 70, 46, 0, TAU); ctx.stroke(); line(ctx, [[x + 33, y - 37], [x + 80, y + 10]]); }
      else { rr(ctx, x - 90, y - 130, 180, 130, 12); ctx.stroke(); ctx.lineWidth = 3; line(ctx, [[x - 90, y - 104], [x + 90, y - 104]]);
        line(ctx, [[x - 50, y - 70], [x - 70, y - 52], [x - 50, y - 34]]); line(ctx, [[x + 50, y - 70], [x + 70, y - 52], [x + 50, y - 34]]); line(ctx, [[x + 12, y - 78], [x - 12, y - 26]]); }
      ctx.restore();
      if (p > 0) { glow(ctx, x, y - 60, 110, 0.2 * on, '232,199,90');
        ctx.save(); chalk(ctx, `rgba(232,199,90,${0.8 * p})`, 3, 10, 'rgba(232,199,90,0.8)'); ctx.setLineDash([10, 10]); ctx.lineDashOffset = -t * 30;
        line(ctx, [[110, -170], [x - (i ? 95 : 50), y - 70]]); ctx.restore(); }
    });
    ctx.restore();
  };
  X.SELF.nxh3_agent = 0.01;

  // ================================================================ 투자사 이름표 → 금빛 막대 하나 (item 위치 = 막대 바닥 가운데)
  // it: bw 막대 폭 · H 전체 높이 · segs [[이름, 값, cue|초, 'r,g,b', 이름 시작 x(상대), 이름 y(상대)]] · total(cue|초) 막대가 빛나며 괄호
  D.nxh3_stack = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, bw = it.bw || 220, H = it.H || 620, S = it.segs || [], tot = S.reduce((a, s) => a + s[1], 0), a = E.outCubic(seg(age, 0, 0.6));
    ctx.save(); ctx.globalAlpha *= a;
    chalk(ctx, 'rgba(239,232,216,0.7)', 3); ctx.setLineDash([12, 10]); ctx.strokeRect(-bw / 2, -H, bw, H); ctx.setLineDash([]);
    let y = 0;
    S.forEach(([nm, v, cue, rgb, nx, ny], i) => {
      const hh = H * v / tot, tc = tt(info, cue, 1 + i), fly = E.inOutCubic(seg(age, tc, tc + 0.9)), land = seg(age, tc + 0.75, tc + 1.0), col = rgb || '232,199,90';
      if (fly > 0) {
        const sx = nx == null ? -700 : nx, sy = ny == null ? -H * 0.5 : ny, ex = 0, ey = y - hh / 2, px = M.lerp(sx, ex, fly), py = M.lerp(sy, ey, fly) - Math.sin(fly * Math.PI) * 80;
        if (fly < 1) {                                                     // 날아오는 금빛 덩어리
          ctx.save(); glow(ctx, px, py, 70, 0.5, col); ctx.fillStyle = `rgba(${col},0.9)`; rr(ctx, px - bw * 0.3, py - Math.max(10, hh * 0.25), bw * 0.6, Math.max(20, hh * 0.5), 6); ctx.fill(); ctx.restore();
        }
        if (land > 0) {
          ctx.save(); ctx.fillStyle = `rgba(${col},${0.25 + 0.45 * land})`; ctx.fillRect(-bw / 2 + 4, y - hh * land, bw - 8, hh * land);
          chalk(ctx, `rgba(${col},0.95)`, 3, 12, `rgba(${col},0.8)`); ctx.strokeRect(-bw / 2 + 4, y - hh * land, bw - 8, hh * land); ctx.restore();
        }
        const ta = E.outCubic(seg(age, tc, tc + 0.4));                     // 이름표: 처음 자리에 나타났다가 막대 옆에 붙음
        const lx = M.lerp(sx, bw / 2 + 30, E.inOutCubic(seg(age, tc + 0.6, tc + 1.2))), lyy = M.lerp(sy - 70, y - hh / 2 + 14, E.inOutCubic(seg(age, tc + 0.6, tc + 1.2)));
        ctx.save(); ctx.globalAlpha *= ta; ctx.shadowBlur = 0; say(ctx, nm, lx, lyy, { font: 'hand', size: 50, color: LIGHT, align: 'left' }); ctx.restore();
      }
      y -= hh;
    });
    const tg = tt(info, it.total, 99), pg = seg(age, tg, tg + 0.7);
    if (pg > 0) {
      glow(ctx, 0, -H / 2, H * 0.75, 0.22 * pg);
      ctx.save(); chalk(ctx, `rgba(232,199,90,${pg})`, 5, 18, 'rgba(232,199,90,0.9)'); ctx.strokeRect(-bw / 2, -H, bw, H);
      part(ctx, [[-bw / 2 - 30, -H], [-bw / 2 - 50, -H], [-bw / 2 - 50, 0], [-bw / 2 - 30, 0]], pg); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxh3_stack = 0.01;

  // ================================================================ 매달린 가격표 (item 위치 = 매다는 점)
  // it: w h · len 끈 길이 · at(cue|초) 내려옴 · lines [[글, 크기, 색]…] · swing
  D.nxh3_tag = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 560, h = it.h || 230, L = it.len || 120, ta = tt(info, it.at, 0), p = E.outBack(seg(age, ta, ta + 0.8));
    if (p <= 0) return;
    const sw = Math.sin(t * 1.3) * 0.035 * (it.swing == null ? 1 : it.swing);
    ctx.save(); ctx.rotate(sw); ctx.translate(0, -(1 - p) * 220); ctx.globalAlpha *= Math.min(1, p * 1.5);
    chalk(ctx, 'rgba(239,232,216,0.85)', 3); line(ctx, [[0, 0], [0, L]]);
    const y0 = L, pts = [[-w / 2 + 40, y0], [w / 2 - 40, y0], [w / 2, y0 + 40], [w / 2, y0 + h], [-w / 2, y0 + h], [-w / 2, y0 + 40]];
    glow(ctx, 0, y0 + h / 2, w * 0.7, 0.18);
    ctx.fillStyle = 'rgba(18,16,12,0.92)'; ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.closePath(); ctx.fill();
    chalk(ctx, 'rgba(232,199,90,0.95)', 4, 16, 'rgba(232,199,90,0.8)'); ctx.stroke();
    ctx.beginPath(); ctx.arc(0, y0 + 26, 9, 0, TAU); ctx.stroke();
    ctx.shadowBlur = 0; let yy = y0 + 70;
    (it.lines || []).forEach(([s, sz, col]) => { yy += sz * 0.95; say(ctx, s, 0, yy, { font: 'serif', size: sz, color: col || LIGHT }); yy += sz * 0.25; });
    ctx.restore();
  };
  X.SELF.nxh3_tag = 0.01;

  // ================================================================ 퍼지는 고리 (item 위치 = 가운데)
  // it: at(cue|초) · n 고리 수 · r0 r1 · dur · rgb · every 고리 사이(초) · fill 가운데 빛
  D.nxh3_pulse = (ctx, it, k, age, info) => {
    const ta = tt(info, it.at, 0), n = it.n || 3, du = it.dur || 1.6, ev = it.every || 0.35, rgb = it.rgb || '232,199,90';
    ctx.save();
    for (let i = 0; i < n; i++) {
      const u = seg(age, ta + i * ev, ta + i * ev + du); if (u <= 0 || u >= 1) continue;
      const r = M.lerp(it.r0 || 20, it.r1 || 400, E.outCubic(u));
      ctx.strokeStyle = `rgba(${rgb},${0.85 * (1 - u)})`; ctx.lineWidth = 5 * (1 - u) + 1.5; ctx.shadowBlur = 18; ctx.shadowColor = `rgba(${rgb},0.8)`;
      ctx.beginPath(); ctx.arc(0, 0, r, 0, TAU); ctx.stroke();
    }
    if (it.fill) glow(ctx, 0, 0, (it.r1 || 400) * 0.6, 0.3 * seg(age, ta, ta + 0.5), rgb);
    ctx.restore();
  };
  X.SELF.nxh3_pulse = 0.01;

  // ================================================================ 분필 회의 탁자 (item 위치 = 탁자 가운데)
  // it: rx ry 탁자 · seats [[각(도), 'solid'|'empty', cue|초(빈자리가 되는 때)]] · draw · col
  D.nxh3_table = (ctx, it, k, age, info) => {
    const rx = it.rx || 300, ry = it.ry || 90, p = E.inOutSine(seg(age, 0, it.draw || 1.0)), t = info ? info.t : age;
    ctx.save(); chalk(ctx, it.col || 'rgba(239,232,216,0.85)', 4);
    ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, -Math.PI / 2, -Math.PI / 2 + TAU * p); ctx.stroke();
    ctx.lineWidth = 2; ctx.globalAlpha *= 0.5; ctx.beginPath(); ctx.ellipse(0, 0, rx - 22, ry - 16, 0, -Math.PI / 2, -Math.PI / 2 + TAU * p); ctx.stroke(); ctx.globalAlpha /= 0.5;
    (it.seats || []).forEach(([deg, kind, cue], i) => {
      const f = E.outCubic(seg(p, 0.3 + i * 0.08, 0.6 + i * 0.08)); if (f <= 0) return;
      const a = deg * Math.PI / 180, x = Math.cos(a) * (rx + 70), y = Math.sin(a) * (ry + 60), te = cue == null ? null : tt(info, cue), em = kind === 'empty' ? 1 : te == null ? 0 : seg(age, te, te + 0.6);
      ctx.save(); ctx.translate(x, y); ctx.globalAlpha *= f;
      chalk(ctx, em > 0.5 ? `rgba(208,101,91,${0.5 + 0.4 * Math.sin(t * 3)})` : 'rgba(239,232,216,0.85)', 3.5, 8);
      if (em > 0.5) ctx.setLineDash([9, 8]);
      ctx.beginPath(); ctx.arc(0, 0, 34, 0, TAU); ctx.stroke(); ctx.setLineDash([]);
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxh3_table = 0.01;
})();
