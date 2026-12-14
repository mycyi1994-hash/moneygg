// 엔비디아 편 화면 담당 b 전용 조각 (3장 '점 수백만 개' · 4장 '가장 나빴던 해'). 이름은 모두 nxnvb_ 로 시작, eps/_nv_vis_b.py 에서 씀.
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초). 크기 값에 s · sc 는 쓰지 않음(엔진이 조각 전체를 키움).
//   nxnvb_canvas  ★ 이 편 핵심 예시: 모나리자 점 그림 — 매끈한 그림 → 점 격자 → 한 붓(한 점씩) / 수백 붓(한꺼번에) → 계산 격자
//                 (8장·10장 담당이 다시 부름 — 매개변수는 아래 머리말)
//   nxnvb_patch   점 그림 한 귀퉁이 확대: 칸마다 작은 사람 하나, '기다림' 화살표가 끊기고 모든 칸이 동시에 칠해짐
//   nxnvb_chip    칩 틀 + 코어: CPU(큰 일꾼 몇) / GPU(작은 코어 수백), 한 줄씩 또는 한꺼번에 켜짐
//   nxnvb_race    진행 막대 경주 (왼쪽 = 캔버스 진행도를 id 로 찾아 그대로, 오른쪽 = 이미 끝)
//   nxnvb_frame   금빛 액자 속에 갇힌 붓 수백 개(벽에 튕김) → lock 에 잠김 · open 에 문이 열리고 붓이 밖으로 날아감
//   nxnvb_globe   지구 사진 위 위도·경도 격자 + 칸마다 같은 식 f(x)
//   nxnvb_mol     분자(공·막대)가 천천히 돌고, 둘레 3D 격자 칸마다 f(x)
//   nxnvb_dispatch 개발자 책상에서 쪽지 수천 장이 코어 격자로 날아감 (쪽지마다 점·구름·분자)
//   nxnvb_belt    그래픽카드 상자가 줄지어 지나가며 'CUDA' 도장 → room: 자기 방 PC 화면에 CUDA 코드
//   nxnvb_cal     달력이 한 장씩 뜯겨 날아감 (성과 없는 해들)
//   nxnvb_hall    대학 강의실 (계단식 좌석 · 칠판 CUDA · 강사)
//   nxnvb_doors   복도의 닫힌 문들, 사람이 GPU 를 들고 문마다 두드림 (문은 열리지 않음)
//   nxnvb_bowl    시리얼 그릇 (알갱이가 쏟아짐)
//   nxnvb_top500  500칸 격자 중 78%+ 가 금빛으로 켜짐
//   nxnvb_quark   가장 작은 입자 셋이 빛 끈으로 묶여 떨림 (입자 사이의 힘)
//   nxnvb_counter 텅 빈 계산대 위로 감사 편지가 내려앉고, 금전등록기 0
//   nxnvb_storm   먹구름 두 덩이가 양쪽에서 다가오고 가운데 작은 CUDA 쪽지는 아래로 비켜남
//   nxnvb_laptop  분필 노트북 + 칩에 금이 감
//   nxnvb_price   나스닥 종가 선그래프 (보는 구간이 바뀜: 하루 폭락 → 낭떠러지) · 표시 점
//   nxnvb_people  사람 아이콘 줄에서 일부가 흐려짐 + 봉투에 '0'
//   nxnvb_bars    매출·연구개발비 막대 (앞 해 ↔ 그해)
//   nxnvb_lines   매출(평평) ↔ 연구개발비(오름) 선그래프 · flag 끝 깃발과 물음표
//   nxnvb_shop    불 켜 둔 빈 가게 (눈, 문 앞은 비어 있음)
//   nxnvb_zero    휴대폰 → 되돌아 나오는 화살표 → 빈 땅 간판 '0달러 시장' → 로봇 팔
//   nxnvb_doc     실제 문서 한 쪽 (SEC 공시): 보는 곳이 cue 에 맞춰 옮겨 가고 줄마다 금빛 형광펜
//   nxnvb_quote   인용 카드 (영어 원문이 쳐지고 한국어 · 출처)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', RED = '#d0655b', LIGHT = '#f3efe6', GRAY = '#a7a296';
  const IV = '239,232,216', GD = '232,199,90', RD = '208,101,91', BL = '170,205,235';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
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
    let bud = Math.max(0, Math.min(1, p)) * list.reduce((a, ps) => a + plen(ps), 0);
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
  const rect = (ctx, x, y, w, h) => { ctx.beginPath(); ctx.rect(x, y, w, h); ctx.stroke(); };
  const say = (ctx, s, x, y, o) => X.text(ctx, s, x, y, o);
  const lab = (ctx, s, x, y, size = 40, color = LIGHT, o = {}) => say(ctx, s, x, y, Object.assign({ font: 'hand', size, color }, o));
  const figure = (ctx, x, y, h, a = 1, col = IV, arm = 0, armTo = null) => {   // 분필 사람 (발 = x,y · 키 h) · arm 0 내림 1 위로 · armTo [x,y] 오른팔 끝
    const r = h * 0.11; ctx.save(); chalk(ctx, a, Math.max(1.6, h / 42), col);
    ctx.beginPath(); ctx.arc(x, y - h + r, r, 0, TAU); ctx.stroke();
    line(ctx, [[x, y - h + 2 * r], [x, y - h * 0.42]]);
    line(ctx, [[x, y - h * 0.42], [x - h * 0.13, y]]); line(ctx, [[x, y - h * 0.42], [x + h * 0.13, y]]);
    const sy = y - h + 2.9 * r;
    line(ctx, [[x, sy], [x - h * 0.18, M.lerp(sy + h * 0.24, sy - h * 0.2, arm)]]);
    if (armTo) line(ctx, [[x, sy], armTo]); else line(ctx, [[x, sy], [x + h * 0.18, M.lerp(sy + h * 0.24, sy - h * 0.2, arm)]]);
    ctx.restore();
    return [x, sy];
  };
  const fade = (age, it) => E.outCubic(seg(age, 0, it.fin || 0.5));
  const outA = (age, info, it) => (it.dim ? 1 - seg(age, tt(info, it.dim[0], 1e9), tt(info, it.dim[0], 1e9) + 0.6) * (it.dim[1] == null ? 0.6 : it.dim[1]) : 1);

  // ---------------------------------------------------------------- 같은 장면(그룹)의 앞 비트에 놓인 조각 찾기 (id) → 그 조각의 시작 시각
  function findItem(id) {
    const BB = X.S.B || [];
    for (const bj of BB) for (const it of (bj.vis.items || [])) if (it.id === id) {
      const at = (v) => (typeof v === 'number' ? v : v == null ? 0 : (bj.vis.at && bj.vis.at[v] != null ? bj.vis.at[v] : 0));
      const T0 = bj.t0 + at(it.t) + (it.dt || 0);
      return { it, bj, T0, rel: (v) => bj.t0 + at(v) - T0 };
    }
    return null;
  }

  // ================================================================ ★ 모나리자 점 그림 (핵심 예시)
  // 그림 색은 실제 그림(퍼블릭 도메인 모나리자)을 cols×rows 로 줄여 칸마다 평균 색을 씀.
  // (x,y) = 그림 가운데. it:
  //   img 그림 키(기본 'nvb_mona') · cw ch 그림 틀 크기(기본 300×447) · cols rows 격자(기본 20×30) · id (다른 조각이 진행도를 찾는 이름)
  //   photo true  처음엔 매끈한 그림 → split(cue|초) 에 가운데부터 물결처럼 점으로 쪼개짐 (0.9초)
  //   empty true  처음엔 빈 점(옅은 분필 고리) · fill0 처음부터 칠해진 비율(0~1)
  //   one(cue|초) 한 점씩 차례로 칠함 — rate 초당 점 수(기본 7) · cursor 붓 끝 금빛(기본 true) · rgb true 면 붓 옆에 'R G B' 계산 쪽지
  //   all(cue|초) 남은 점을 한꺼번에 — alld 퍼지는 시간(기본 0.5)
  //   crewAt(cue|초) 일꾼이 나타나는 때 · stop(cue|초) 한 점씩 칠하기가 멈춤
  //   crew  'one' 분필 화가 한 명(왼쪽에 서서 긴 붓) · 'many' 작은 사람 수백 명(box=[x0,y0,x1,y1] 그림 가운데 기준, 기본 오른쪽) ·
  //         'gun' 페인트볼 대포 하나(gun=[x,y]) · 'guns' 포신 격자(gun=[x,y], gw 폭)
  //   fine(cue|초) 점이 2·4·8배로 잘게 (2.4초) — '수백만 개' · pages(cue|초) 같은 그림이 여러 장 넘어감(np 장)
  //   calc(cue|초) 점 → 네모 칸 + 칸마다 작은 'f' (계산 격자) · frame(cue|초) 금빛 액자 · plate false 면 받침 없음 · dim [cue|초, 정도] · fin
  const gridCache = {};
  function gridOf(img, key, cols, rows, ar) {
    const ck = `${key}:${cols}x${rows}`;
    if (gridCache[ck]) return gridCache[ck];
    const out = [];
    if (!img) { for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) out.push([120 + 80 * c / cols, 100 + 60 * r / rows, 60]); return out; }
    const [sx, sy, sw, sh] = X.imgRect(img, ar * 100, 100, {});
    let src = img, w = sw, h = sh, ox = sx, oy = sy;
    while (w / 2 > cols * 2) {                                          // 반씩 줄여 평균 색 (한 번에 줄이면 몇 화소만 뽑힘)
      const c = document.createElement('canvas'); c.width = Math.round(w / 2); c.height = Math.round(h / 2);
      c.getContext('2d').drawImage(src, ox, oy, w, h, 0, 0, c.width, c.height);
      src = c; ox = 0; oy = 0; w = c.width; h = c.height;
    }
    const c = document.createElement('canvas'); c.width = cols; c.height = rows;
    const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(src, ox, oy, w, h, 0, 0, cols, rows);
    const d = g.getImageData(0, 0, cols, rows).data;
    for (let i = 0; i < cols * rows; i++) out.push([d[i * 4], d[i * 4 + 1], d[i * 4 + 2]]);
    return (gridCache[ck] = out);
  }
  const fineCache = {};
  function fineOf(img, key, cols, rows, cw, ch, m) {                 // m 배 잘게 칠해진 점 그림 (한 번 그려 둠)
    const ck = `${key}:${cols}x${rows}:${m}:${cw}x${ch}`;
    if (fineCache[ck]) return fineCache[ck];
    const C = cols * m, R = rows * m, cs = Math.min(cw / C, ch / R), G = gridOf(img, key, C, R, cw / ch), S2 = 2;
    const c = document.createElement('canvas'); c.width = Math.round(cw * S2); c.height = Math.round(ch * S2);
    const g = c.getContext('2d'); g.scale(S2, S2);
    const x0 = (cw - cs * C) / 2, y0 = (ch - cs * R) / 2, rr = cs * 0.43;
    for (let r = 0; r < R; r++) for (let q = 0; q < C; q++) {
      const [cr, cg, cb] = G[r * C + q]; g.fillStyle = `rgb(${cr},${cg},${cb})`;
      g.beginPath(); g.arc(x0 + (q + 0.5) * cs, y0 + (r + 0.5) * cs, rr, 0, TAU); g.fill();
    }
    return (fineCache[ck] = c);
  }
  const hash = (i, s = 1) => { const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };

  function canvasState(it, age, info) {                              // 칠해진 점 수 · 한꺼번에 칠하기 진행
    const cols = it.cols || 20, rows = it.rows || 30, N = cols * rows, rate = it.rate || 7;
    const tOne = it.one != null ? tt(info, it.one, 1e9) : 1e9, tAll = it.all != null ? tt(info, it.all, 1e9) : 1e9;
    const base = Math.floor((it.fill0 || 0) * N);
    const tStop = it.stop != null ? tt(info, it.stop, 1e9) : 1e9;
    const nf = base + Math.max(0, (Math.min(age, tStop) - tOne) * rate);
    return { cols, rows, N, rate, tOne, tAll, tStop, n: Math.min(N, Math.floor(nf)), nf: Math.min(N, nf), base, alld: it.alld || 0.5 };
  }
  X.nvbProgress = (id, t) => {                                       // 다른 조각이 이 캔버스의 진행도(0~1)를 물을 때
    const f = findItem(id); if (!f) return 0;
    const age = t - f.T0, info = { at: f.rel }, st = canvasState(f.it, age, info);
    const pa = age >= st.tAll ? seg(age, st.tAll, st.tAll + st.alld + 0.25) : 0;
    return Math.max(st.nf / st.N, pa);
  };

  D.nxnvb_canvas = (ctx, it, k, age, info) => {
    const cw = it.cw || 300, ch = it.ch || 447, key = it.img || 'nvb_mona', img = X.imgs[key];
    const st = canvasState(it, age, info), { cols, rows, N } = st;
    const cs = Math.min(cw / cols, ch / rows), gx0 = -cs * cols / 2, gy0 = -cs * rows / 2, rr = cs * 0.42;
    const G = gridOf(img, key, cols, rows, cw / ch);
    const a = fade(age, it) * outA(age, info, it);
    if (a <= 0) return;
    const t = info ? info.t : age;
    ctx.save(); ctx.globalAlpha *= a;
    const tSplit = it.photo ? tt(info, it.split, 1e9) : -1e9, sp = seg(age, tSplit, tSplit + 0.9);
    const tFine = tt(info, it.fine, 1e9), fn = E.inOutSine(seg(age, tFine, tFine + 2.4));
    const tCalc = tt(info, it.calc, 1e9), cq = E.inOutCubic(seg(age, tCalc, tCalc + 1.0));
    const tPages = tt(info, it.pages, 1e9), pg = seg(age, tPages, tPages + 0.5);
    if (it.plate !== false) {                                           // 그림 받침 (어두운 판 위 옅은 판)
      ctx.save(); ctx.fillStyle = 'rgba(255,248,230,0.035)'; ctx.fillRect(-cw / 2 - 10, -ch / 2 - 10, cw + 20, ch + 20);
      chalk(ctx, 0.35, 1.5); ctx.shadowBlur = 0; ctx.strokeRect(-cw / 2 - 10, -ch / 2 - 10, cw + 20, ch + 20); ctx.restore();
    }
    if (pg > 0) {                                                       // 그림책처럼 넘어가는 여러 장 (뒤에 쌓인 장 + 앞장이 넘어감)
      const np = it.np || 5, full = fineOf(img, key, cols, rows, cw, ch, 1);
      for (let j = np; j >= 1; j--) {
        ctx.save(); ctx.globalAlpha *= pg * (0.5 - j * 0.07); ctx.translate(j * 16 * pg, -j * 12 * pg);
        ctx.fillStyle = '#121316'; ctx.fillRect(-cw / 2, -ch / 2, cw, ch); ctx.drawImage(full, -cw / 2, -ch / 2, cw, ch);
        chalk(ctx, 0.5, 1.4); ctx.shadowBlur = 0; ctx.strokeRect(-cw / 2, -ch / 2, cw, ch); ctx.restore();
      }
    }
    if (it.photo && sp < 1 && img) {                                    // 매끈한 그림
      ctx.save(); ctx.globalAlpha *= 1 - sp; ctx.beginPath(); ctx.rect(-cw / 2, -ch / 2, cw, ch); ctx.clip();
      ctx.filter = 'saturate(0.85) brightness(0.95) contrast(1.05)'; X.drawImg(ctx, img, cw, ch, {}); ctx.filter = 'none'; ctx.restore();
    }
    if (sp > 0 || !it.photo) {
      if (fn > 0) {                                                     // 점이 점점 잘게: 1 → 2 → 4 → 8배 (앞 단계와 겹쳐 바뀜)
        const lv = fn * 3, i0 = Math.min(2, Math.floor(lv)), fr = lv - i0, ms = [1, 2, 4, 8];
        ctx.drawImage(fineOf(img, key, cols, rows, cw, ch, ms[i0]), -cw / 2, -ch / 2, cw, ch);
        if (fr > 0) { ctx.save(); ctx.globalAlpha *= E.inOutSine(fr); ctx.drawImage(fineOf(img, key, cols, rows, cw, ch, ms[i0 + 1]), -cw / 2, -ch / 2, cw, ch); ctx.restore(); }
      } else {
        const one = st.tOne < 1e8 && age >= st.tOne;
        const empty0 = it.empty || it.fill0 != null;
        for (let r = 0; r < rows; r++) for (let q = 0; q < cols; q++) {
          const i = r * cols + q, cx = gx0 + (q + 0.5) * cs, cy = gy0 + (r + 0.5) * cs;
          let w = 1;                                                    // 칠해진 정도 0~1
          if (it.photo) { const d = Math.hypot(q / cols - 0.5, r / rows - 0.42) * 1.6; w = seg(sp, d * 0.45, d * 0.45 + 0.55); }
          else if (empty0) {
            w = i < st.base ? 1 : 0;
            if (one && i < st.n) w = 1; else if (one && i === st.n) w = st.nf - st.n;
            if (age >= st.tAll) { const d0 = hash(i, 3) * st.alld; w = Math.max(w, seg(age, st.tAll + d0, st.tAll + d0 + 0.22)); }
          }
          const [cr, cg, cb] = G[i];
          if (w < 1) {                                                  // 빈 점: 옅은 분필 고리
            ctx.strokeStyle = `rgba(${IV},${0.2 * (1 - w)})`; ctx.lineWidth = Math.max(1, cs * 0.06);
            ctx.beginPath(); ctx.arc(cx, cy, rr * 0.86, 0, TAU); ctx.stroke();
          }
          if (w > 0) {
            const R0 = it.photo ? M.lerp(cs * 0.72, rr, w) : rr * (0.5 + 0.5 * E.outBack(Math.min(1, w)));
            ctx.fillStyle = `rgba(${cr},${cg},${cb},${it.photo ? Math.min(1, w * 1.6) : w})`;
            if (cq > 0) {                                               // 계산 격자: 점 → 네모 칸
              const hs = M.lerp(R0, cs * 0.46, cq);
              ctx.beginPath(); ctx.roundRect(cx - hs, cy - hs, hs * 2, hs * 2, M.lerp(R0, cs * 0.08, cq)); ctx.fill();
            } else { ctx.beginPath(); ctx.arc(cx, cy, R0, 0, TAU); ctx.fill(); }
          }
          if (cq > 0) {
            ctx.strokeStyle = `rgba(${GD},${0.55 * cq})`; ctx.lineWidth = 1; ctx.strokeRect(cx - cs * 0.47, cy - cs * 0.47, cs * 0.94, cs * 0.94);
            if (cs >= 14) {
              const ph = seg(age, tCalc + 0.5 + hash(i, 7) * 0.8, tCalc + 0.9 + hash(i, 7) * 0.8);
              if (ph > 0) say(ctx, 'f', cx, cy + cs * 0.2, { font: 'serif', size: cs * 0.62, weight: 700, color: `rgba(20,18,14,${0.75 * ph})` });
            }
          }
        }
        if (one && st.n < N && it.cursor !== false && age < st.tAll && age < st.tStop) {   // 붓 끝 (지금 칠하는 점) + 계산 쪽지
          const i = st.n, q = i % cols, r = Math.floor(i / cols), cx = gx0 + (q + 0.5) * cs, cy = gy0 + (r + 0.5) * cs;
          glow(ctx, cx, cy, cs * 1.6, GD, 0.55);
          ctx.strokeStyle = GOLD; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx, cy, rr * 1.15, 0, TAU); ctx.stroke();
          if (it.rgb) {
            const [cr, cg, cb] = G[i], bx = cw / 2 + 30, by = Math.max(-ch / 2 + 40, Math.min(ch / 2 - 40, cy));
            ctx.save(); ctx.strokeStyle = `rgba(${GD},0.6)`; ctx.setLineDash([4, 6]); ctx.lineWidth = 1.5; line(ctx, [[cx + rr * 1.2, cy], [bx - 8, by]]); ctx.restore();
            ctx.fillStyle = `rgb(${cr},${cg},${cb})`; ctx.fillRect(bx, by - 16, 32, 32); ctx.strokeStyle = IVORY; ctx.lineWidth = 1.5; ctx.strokeRect(bx, by - 16, 32, 32);
            say(ctx, `R ${cr}  G ${cg}  B ${cb}`, bx + 46, by + 10, { font: 'sans', size: 26, weight: 600, color: LIGHT, align: 'left' });
          }
        }
      }
    }
    if (pg > 0) {                                                       // 앞장이 넘어감 (왼쪽 모서리를 축으로)
      const per = 0.28, ph = ((age - tPages) % per) / per, full = fineOf(img, key, cols, rows, cw, ch, 1), sx = Math.cos(ph * Math.PI);
      ctx.save(); ctx.globalAlpha *= pg; ctx.translate(-cw / 2, 0); ctx.scale(sx, 1); ctx.translate(cw / 2, 0);
      ctx.fillStyle = '#16171a'; ctx.fillRect(-cw / 2, -ch / 2, cw, ch);
      if (sx > 0) ctx.drawImage(full, -cw / 2, -ch / 2, cw, ch);
      ctx.fillStyle = `rgba(0,0,0,${0.5 * Math.sin(ph * Math.PI)})`; ctx.fillRect(-cw / 2, -ch / 2, cw, ch);
      ctx.restore();
    }
    // ---- 일꾼 (화가 한 명 · 작은 사람 수백 · 대포 하나 · 포신 격자)
    const cellXY = (i) => [gx0 + ((i % cols) + 0.5) * cs, gy0 + (Math.floor(i / cols) + 0.5) * cs];
    const tCrew = tt(info, it.crewAt, 0), ca = E.outCubic(seg(age, tCrew, tCrew + 0.6));
    ctx.save(); ctx.globalAlpha *= ca;
    if (ca <= 0) { /* 일꾼은 아직 */ } else if (it.crew === 'one') {
      const fh = it.fh || ch * 0.62, fx = -cw / 2 - (it.fdx || 120), fy = ch / 2;
      let tip;
      if (st.tOne < 1e8 && age >= st.tOne && st.n < N) {
        const p0 = cellXY(Math.max(0, st.n - 1)), p1 = cellXY(st.n), f = E.inOutSine(Math.min(1, (st.nf - st.n) * 1.6));
        tip = st.n === 0 ? p1 : [M.lerp(p0[0], p1[0], f), M.lerp(p0[1], p1[1], f)];
      } else tip = [fx + fh * 0.45, fy - fh * 0.95];
      const sh = [fx, fy - fh + 2.9 * fh * 0.11], hand = [M.lerp(sh[0], tip[0], 0.16), M.lerp(sh[1], tip[1], 0.16) + 4];
      figure(ctx, fx, fy, fh, 1, IV, 0, hand);
      ctx.save(); chalk(ctx, 0.85, 2.2, GD); line(ctx, [hand, tip]); ctx.restore();       // 긴 붓
      glow(ctx, tip[0], tip[1], 14, GD, 0.7);
    } else if (it.crew === 'many') {
      const bx = it.box || [cw / 2 + 50, -ch / 2, cw / 2 + 300, ch / 2], nC = Math.ceil(Math.sqrt(N * (bx[2] - bx[0]) / (bx[3] - bx[1])));
      const nR = Math.ceil(N / nC), gw = (bx[2] - bx[0]) / nC, gh = (bx[3] - bx[1]) / nR, fh = Math.min(gh * 0.95, 18);
      for (let i = 0; i < N; i++) {
        const j = (i * 7919) % N, hx = bx[0] + ((j % nC) + 0.5) * gw + (hash(i, 2) - 0.5) * gw * 0.5, hy = bx[1] + (Math.floor(j / nC) + 0.9) * gh;
        const d0 = hash(i, 3) * st.alld, fly = E.inOutCubic(seg(age, st.tAll + d0 - 0.25, st.tAll + d0));
        const [tx, ty] = cellXY(i), bob = Math.sin(t * 3 + i) * 1.2;
        if (fly >= 1) { const gone = seg(age, st.tAll + d0, st.tAll + d0 + 0.3); if (gone < 1) glow(ctx, tx, ty, cs * 0.9, GD, 0.5 * (1 - gone)); continue; }
        const mx = (hx + tx) / 2, my = Math.min(hy, ty) - 60 - hash(i, 5) * 80;
        const u = fly, x = (1 - u) * (1 - u) * hx + 2 * (1 - u) * u * mx + u * u * tx, y = (1 - u) * (1 - u) * (hy + bob) + 2 * (1 - u) * u * my + u * u * ty;
        const lit = age >= st.tAll - 0.4 ? 1 : 0.55;
        ctx.strokeStyle = `rgba(${IV},${0.8 * lit})`; ctx.lineWidth = 1.3;
        ctx.beginPath(); ctx.arc(x, y - fh * 0.85, fh * 0.13, 0, TAU); ctx.moveTo(x, y - fh * 0.72); ctx.lineTo(x, y - fh * 0.3);
        ctx.moveTo(x, y - fh * 0.3); ctx.lineTo(x - fh * 0.12, y); ctx.moveTo(x, y - fh * 0.3); ctx.lineTo(x + fh * 0.12, y); ctx.stroke();
        ctx.strokeStyle = `rgba(${GD},${0.9 * lit})`; ctx.beginPath(); ctx.moveTo(x, y - fh * 0.6); ctx.lineTo(x + fh * 0.32, y - fh * 1.05); ctx.stroke();
      }
    } else if (it.crew === 'gun' || it.crew === 'guns') {
      const [gxp, gyp] = it.gun || [0, ch / 2 + 190];
      if (it.crew === 'gun') {
        let aim = [0, -ch / 2];
        if (st.tOne < 1e8 && age >= st.tOne && st.n < N) {
          aim = cellXY(st.n); const f = st.nf - st.n, mz = [gxp, gyp - 40];
          if (f < 0.75) { const u = E.outCubic(f / 0.75); glow(ctx, M.lerp(mz[0], aim[0], u), M.lerp(mz[1], aim[1], u), 12, GD, 0.85);    // 날아가는 페인트볼
            ctx.fillStyle = IVORY; ctx.beginPath(); ctx.arc(M.lerp(mz[0], aim[0], u), M.lerp(mz[1], aim[1], u), 4.5, 0, TAU); ctx.fill(); }
        }
        const ang = Math.atan2(aim[1] - gyp, aim[0] - gxp);
        ctx.save(); chalk(ctx, 0.95, 3); ctx.translate(gxp, gyp);
        ctx.beginPath(); ctx.arc(0, 26, 30, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 26, 6, 0, TAU); ctx.stroke();
        line(ctx, [[-70, 60], [70, 60]]);
        ctx.rotate(ang + Math.PI / 2); rect(ctx, -13, -96, 26, 96); ctx.restore();
      } else {
        const gw = it.gw || cw * 0.9, nb = it.nb || 12, mb = it.mb || 6, bw = gw / nb, bh = bw * 0.9, fire = st.tAll;
        ctx.save(); chalk(ctx, 0.95, 2.4); ctx.translate(gxp, gyp);
        rect(ctx, -gw / 2 - 12, -mb * bh / 2 - 12, gw + 24, mb * bh + 24);
        for (let r = 0; r < mb; r++) for (let q = 0; q < nb; q++) { ctx.beginPath(); ctx.arc(-gw / 2 + (q + 0.5) * bw, -mb * bh / 2 + (r + 0.5) * bh, bw * 0.33, 0, TAU); ctx.stroke(); }
        line(ctx, [[-gw / 2 - 40, mb * bh / 2 + 40], [gw / 2 + 40, mb * bh / 2 + 40]]);
        ctx.restore();
        const fp = seg(age, fire, fire + st.alld + 0.2);
        if (fp > 0 && fp < 1) {                                         // 모든 포신이 한꺼번에: 빛 줄기 수백 개
          for (let i = 0; i < N; i += 1) {
            const [tx, ty] = cellXY(i), d0 = hash(i, 3) * st.alld, u = seg(age, fire + d0 - 0.18, fire + d0);
            if (u <= 0 || u >= 1) continue;
            const q = (i % cols) / cols, r = Math.floor(i / cols) / rows, sx = gxp - gw / 2 + q * gw, sy = gyp - mb * bh / 2 + r * mb * bh;
            const x = M.lerp(sx, tx, u), y = M.lerp(sy, ty, u);
            ctx.strokeStyle = `rgba(${GD},${0.5 * (1 - u)})`; ctx.lineWidth = 1.2; line(ctx, [[M.lerp(sx, tx, Math.max(0, u - 0.25)), M.lerp(sy, ty, Math.max(0, u - 0.25))], [x, y]]);
          }
          glow(ctx, gxp, gyp - mb * bh / 2, gw * 0.6, GD, 0.14 * Math.sin(fp * Math.PI));
        }
      }
    }
    ctx.restore();
    if (it.frame != null) {                                             // 금빛 액자
      const fp = E.inOutCubic(seg(age, tt(info, it.frame, 0), tt(info, it.frame, 0) + 1.2)), m = it.fm || 34;
      if (fp > 0) {
        ctx.save(); chalk(ctx, 1, 5, GD);
        const P = [[-cw / 2 - m, -ch / 2 - m], [cw / 2 + m, -ch / 2 - m], [cw / 2 + m, ch / 2 + m], [-cw / 2 - m, ch / 2 + m], [-cw / 2 - m, -ch / 2 - m]];
        paths(ctx, [P], fp); ctx.lineWidth = 2;
        const m2 = m * 0.45, P2 = [[-cw / 2 - m2, -ch / 2 - m2], [cw / 2 + m2, -ch / 2 - m2], [cw / 2 + m2, ch / 2 + m2], [-cw / 2 - m2, ch / 2 + m2], [-cw / 2 - m2, -ch / 2 - m2]];
        paths(ctx, [P2], fp);
        if (fp >= 1) [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([sx, sy]) => { ctx.beginPath(); ctx.arc(sx * (cw / 2 + m * 0.72), sy * (ch / 2 + m * 0.72), m * 0.32, 0, TAU); ctx.stroke(); });
        ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxnvb_canvas = 0.01;

  // ================================================================ 점 그림 한 귀퉁이 확대: 칸마다 작은 사람 하나
  // (x,y) 가운데. it: img · src [q0, r0] 원래 격자(scols×srows)에서 가져올 칸 · scols srows · cols rows 보이는 칸 수 · cs 칸 크기
  //   chain(cue|초) 칸 사이 '기다림' 화살표가 차례로 → cut(cue|초) 화살표가 끊기며 칸이 벌어짐 → go(cue|초) 모든 칸이 동시에 칠해짐
  D.nxnvb_patch = (ctx, it, k, age, info) => {
    const key = it.img || 'nvb_mona', img = X.imgs[key], C = it.cols || 6, R = it.rows || 4, cs = it.cell || 110;
    const SC = it.scols || 20, SR = it.srows || 30, G = gridOf(img, key, SC, SR, (it.ar || 300 / 447)), [q0, r0] = it.src || [7, 8];
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const t = info ? info.t : age;
    const tc = tt(info, it.chain, 0.3), tcut = tt(info, it.cut, 1e9), tgo = tt(info, it.go, 1e9);
    const gap = E.inOutCubic(seg(age, tcut, tcut + 0.8)) * cs * 0.18, W = C * cs + (C - 1) * gap, H = R * cs + (R - 1) * gap;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.fillStyle = 'rgba(10,11,14,0.92)'; ctx.fillRect(-W / 2 - 30, -H / 2 - 30, W + 60, H + 60);
    chalk(ctx, 0.9, 2, GD); ctx.shadowBlur = 0; ctx.strokeRect(-W / 2 - 30, -H / 2 - 30, W + 60, H + 60);
    const pos = (q, r) => [-W / 2 + q * (cs + gap) + cs / 2, -H / 2 + r * (cs + gap) + cs / 2];
    for (let r = 0; r < R; r++) for (let q = 0; q < C; q++) {
      const i = r * C + q, [cx, cy] = pos(q, r), [cr, cg, cb] = G[Math.min(G.length - 1, (r0 + r) * SC + q0 + q)];
      ctx.save(); chalk(ctx, 0.35, 1.5); ctx.shadowBlur = 0; ctx.strokeRect(cx - cs / 2, cy - cs / 2, cs, cs); ctx.restore();
      const d0 = hash(i, 9) * 0.25, w = seg(age, tgo + d0, tgo + d0 + 0.6);
      ctx.strokeStyle = `rgba(${IV},0.25)`; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx - cs * 0.08, cy - cs * 0.05, cs * 0.27, 0, TAU); ctx.stroke();
      if (w > 0) { ctx.fillStyle = `rgba(${cr},${cg},${cb},${w})`; ctx.beginPath(); ctx.arc(cx - cs * 0.08, cy - cs * 0.05, cs * 0.27 * E.outBack(w), 0, TAU); ctx.fill(); }
      const fx = cx + cs * 0.3, fy = cy + cs * 0.42, fh = cs * 0.5, wob = age >= tgo ? Math.sin(t * 14 + i) * 0.35 : 0;   // 칸마다 작은 사람 (붓을 듦)
      const tip = [cx - cs * 0.08 + Math.cos(wob) * cs * 0.12, cy - cs * 0.05 + Math.sin(wob * 2) * cs * 0.1];
      const hand = figure(ctx, fx, fy, fh, 0.85, IV, 0, [fx - fh * 0.2, fy - fh * 0.62]);
      ctx.save(); chalk(ctx, 0.85, 1.8, GD); line(ctx, [[fx - fh * 0.2, fy - fh * 0.62], age >= tgo ? tip : [fx - fh * 0.32, fy - fh * 1.05]]); ctx.restore();
      void hand;
    }
    const ca = seg(age, tc, tc + 0.4) * (1 - seg(age, tcut, tcut + 0.6));   // 기다림 화살표 (한 줄로 이어짐) → 끊김
    if (ca > 0) {
      for (let i = 0; i < C * R - 1; i++) {
        const q = i % C, r = Math.floor(i / C), [ax, ay] = pos(q, r), [bx, by] = pos((i + 1) % C, Math.floor((i + 1) / C));
        const on = seg(age, tc + i * 0.08, tc + i * 0.08 + 0.2); if (on <= 0) continue;
        ctx.save(); ctx.globalAlpha *= ca * on; chalk(ctx, 0.8, 2.4, RD); ctx.setLineDash([7, 7]);
        if (q < C - 1) line(ctx, [[ax + cs * 0.22, ay - cs * 0.05], [bx - cs * 0.38, by - cs * 0.05]]);
        else line(ctx, [[ax, ay + cs * 0.3], [bx + (C - 1) * (cs + gap) * 0 + 0, by - cs * 0.42]]);
        ctx.restore();
      }
    }
    const cut = seg(age, tcut, tcut + 0.6);                               // 끊긴 자리에 금빛 가위표 대신 빈 틈이 빛남
    if (cut > 0 && cut < 1) glow(ctx, 0, 0, W * 0.6, GD, 0.12 * Math.sin(cut * Math.PI));
    ctx.restore();
  };
  X.SELF.nxnvb_patch = 0.01;

  // ================================================================ 칩 틀 + 코어
  // (x,y) 가운데. it: w h · cols rows 코어 수 · big true 면 코어마다 큰 일꾼(머리 위 빛) · name 칩 이름 · pins
  //   draw(cue|초) 틀이 그려짐 · lit(cue|초) 코어가 켜짐 (big: 하나씩 · 아니면 물결처럼 한꺼번에) · busy(cue|초) 코어가 일함(반짝임)
  D.nxnvb_chip = (ctx, it, k, age, info) => {
    const w = it.w || 520, h = it.h || 200, C = it.cols || 4, R = it.rows || 1, a = fade(age, it) * outA(age, info, it);
    if (a <= 0) return;
    const t = info ? info.t : age, td = tt(info, it.draw, 0), dp = E.inOutCubic(seg(age, td, td + 1.0));
    const tl = tt(info, it.lit, td + 0.9), tb = tt(info, it.busy, 1e9);
    ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 0.95, 3);
    paths(ctx, [[[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2], [-w / 2, -h / 2]]], dp);
    if (dp > 0.6 && it.pins !== false) {                                   // 칩 다리
      ctx.lineWidth = 2; const np = Math.round(w / 34), pa = seg(dp, 0.6, 1);
      for (let i = 0; i < np; i++) { const x = -w / 2 + (i + 0.5) * w / np; line(ctx, [[x, -h / 2], [x, -h / 2 - 14 * pa]]); line(ctx, [[x, h / 2], [x, h / 2 + 14 * pa]]); }
    }
    ctx.restore();
    const m = it.margin || 18, cw = (w - 2 * m) / C, chh = (h - 2 * m) / R;
    for (let r = 0; r < R; r++) for (let q = 0; q < C; q++) {
      const i = r * C + q, cx = -w / 2 + m + (q + 0.5) * cw, cy = -h / 2 + m + (r + 0.5) * chh;
      const d0 = it.big ? i * 0.35 : (Math.hypot(q / C - 0.5, r / R - 0.5)) * 0.6 + hash(i, 4) * 0.15, on = E.outCubic(seg(age, tl + d0, tl + d0 + 0.35));
      if (on <= 0) continue;
      const busy = age >= tb ? 0.5 + 0.5 * Math.sin(t * (it.big ? 3 : 7) + i * 1.7) : 0;
      ctx.save(); ctx.globalAlpha *= a * on;
      ctx.fillStyle = `rgba(${GD},${0.10 + 0.22 * busy})`; ctx.fillRect(cx - cw * 0.42, cy - chh * 0.42, cw * 0.84, chh * 0.84);
      ctx.strokeStyle = `rgba(${GD},${0.75})`; ctx.lineWidth = it.big ? 2.4 : 1; ctx.strokeRect(cx - cw * 0.42, cy - chh * 0.42, cw * 0.84, chh * 0.84);
      if (it.big) {                                                         // 큰 일꾼 (영리함 = 머리 위 빛)
        const fh = chh * 0.62; figure(ctx, cx, cy + chh * 0.32, fh, 1, IV, busy > 0.6 ? 1 : 0);
        glow(ctx, cx, cy + chh * 0.32 - fh + fh * 0.11, fh * 0.3, GD, 0.35 + 0.4 * busy);
      } else if (cw > 9) { ctx.fillStyle = `rgba(${IV},${0.5 + 0.5 * busy})`; ctx.beginPath(); ctx.arc(cx, cy, Math.min(cw, chh) * 0.13, 0, TAU); ctx.fill(); }
      ctx.restore();
    }
    if (it.name) { ctx.save(); ctx.globalAlpha *= a * seg(dp, 0.5, 1); say(ctx, it.name, it.nx || 0, it.ny != null ? it.ny : -h / 2 - 34, { font: 'serif', size: it.ns || 52, weight: 800, color: it.nc || GOLD }); ctx.restore(); }
    void t;
  };
  X.SELF.nxnvb_chip = 0.01;

  // ================================================================ 진행 막대 경주
  // (x,y) = 막대 둘의 가운데. it: ref 왼쪽 캔버스 id(진행도를 그대로) · w 막대 길이 · gap 두 막대 사이 · la lb 이름 · done 오른쪽 끝 글
  D.nxnvb_race = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const w = it.w || 560, gap = it.gap || 120, t = info ? info.t : age;
    const p0 = it.ref ? X.nvbProgress(it.ref, t) : seg(age, 0, 30), p1 = E.outCubic(seg(age, tt(info, it.go, 0.4), tt(info, it.go, 0.4) + 0.35));
    ctx.save(); ctx.globalAlpha *= a;
    [[p0, it.la || '한 명', IV, -gap / 2], [p1, it.lb || '수백 명', GD, gap / 2]].forEach(([p, nm, col, y]) => {
      ctx.save(); chalk(ctx, 0.6, 2); ctx.shadowBlur = 0; ctx.strokeRect(-w / 2, y - 22, w, 44); ctx.restore();
      ctx.fillStyle = `rgba(${col},0.85)`; ctx.fillRect(-w / 2 + 4, y - 18, (w - 8) * p, 36);
      lab(ctx, nm, -w / 2 - 30, y + 14, 44, `rgb(${col})`, { align: 'right' });
      say(ctx, `${Math.round(p * 100)}%`, w / 2 + 30, y + 14, { font: 'sans', size: 36, weight: 700, color: `rgb(${col})`, align: 'left' });
    });
    ctx.restore();
  };
  X.SELF.nxnvb_race = 0.01;

  // ================================================================ 금빛 액자 속에 갇힌 붓들
  // (x,y) 가운데. it: w h 안쪽 크기 · n 붓 수 · lock(cue|초) 자물쇠·빗장 · open(cue|초) 액자 문이 양쪽으로 열리고 붓이 to [x,y](절대) 쪽으로 날아감 · paint true 면 안쪽에 모나리자 점 그림
  D.nxnvb_frame = (ctx, it, k, age, info) => {
    const w = it.w || 360, h = it.h || 520, n = it.n || 260, a = fade(age, it) * outA(age, info, it);
    if (a <= 0) return;
    const t = info ? info.t : age, tl = tt(info, it.lock, 1e9), to = tt(info, it.open, 1e9), op = E.inOutCubic(seg(age, to, to + 1.2));
    const lk = E.outBack(seg(age, tl, tl + 0.5)) * (1 - op), m = 30;
    ctx.save(); ctx.globalAlpha *= a;
    if (it.paint) { ctx.save(); ctx.globalAlpha *= 0.55; ctx.drawImage(fineOf(X.imgs[it.img || 'nvb_mona'], it.img || 'nvb_mona', 20, 30, w, h, 2), -w / 2, -h / 2, w, h); ctx.restore(); }
    const tx = it.to ? it.to[0] - (it.x || 0) : w * 2, ty = it.to ? it.to[1] - (it.y || 0) : 0;
    for (let i = 0; i < n; i++) {                                         // 붓: 안에서 튕겨 다님 → 열리면 밖으로
      const vx = (hash(i, 1) - 0.5) * 160, vy = (hash(i, 2) - 0.5) * 160, px = hash(i, 3) * w, py = hash(i, 4) * h;
      const bx = ((px + vx * t) % (2 * w) + 2 * w) % (2 * w), by = ((py + vy * t) % (2 * h) + 2 * h) % (2 * h);
      let x = (bx > w ? 2 * w - bx : bx) - w / 2, y = (by > h ? 2 * h - by : by) - h / 2;
      const d0 = hash(i, 6) * 0.9, fl = E.inOutCubic(seg(age, to + 0.3 + d0, to + 1.3 + d0));
      if (fl > 0) { const ex = tx + (hash(i, 7) - 0.5) * (it.spread || 520), ey = ty + (hash(i, 8) - 0.5) * (it.spread || 520) * 0.8;
        x = M.lerp(x, ex, fl); y = M.lerp(y, ey, fl) - Math.sin(fl * Math.PI) * 120; }
      const ang = Math.atan2(vy, vx) + (fl > 0 ? fl * 2 : 0), L = 16;
      ctx.strokeStyle = `rgba(${GD},${0.75 * (1 - 0.6 * seg(fl, 0.85, 1))})`; ctx.lineWidth = 1.6;
      line(ctx, [[x - Math.cos(ang) * L / 2, y - Math.sin(ang) * L / 2], [x + Math.cos(ang) * L / 2, y + Math.sin(ang) * L / 2]]);
      ctx.fillStyle = `rgba(${IV},0.85)`; ctx.beginPath(); ctx.arc(x + Math.cos(ang) * L / 2, y + Math.sin(ang) * L / 2, 2.2, 0, TAU); ctx.fill();
    }
    const fd = E.inOutCubic(seg(age, 0, 1.2));                            // 액자 (열리면 두 문짝이 바깥으로 접힘)
    const side = (sgn) => {
      ctx.save(); ctx.translate(sgn * (w / 2 + m), 0); ctx.scale(1 - op * 0.85, 1); ctx.translate(-sgn * (w / 2 + m), 0);
      chalk(ctx, 1, 6, GD);
      paths(ctx, [[[0, -h / 2 - m], [sgn * (w / 2 + m), -h / 2 - m], [sgn * (w / 2 + m), h / 2 + m], [0, h / 2 + m]]], fd);
      ctx.lineWidth = 2.2; paths(ctx, [[[0, -h / 2 - m * 0.4], [sgn * (w / 2 + m * 0.4), -h / 2 - m * 0.4], [sgn * (w / 2 + m * 0.4), h / 2 + m * 0.4], [0, h / 2 + m * 0.4]]], fd);
      if (fd >= 1) [[-1], [1]].forEach(([sy]) => { ctx.beginPath(); ctx.arc(sgn * (w / 2 + m * 0.7), sy * (h / 2 + m * 0.7), m * 0.3, 0, TAU); ctx.stroke(); });
      ctx.restore();
    };
    side(-1); side(1);
    if (lk > 0) {                                                          // 빗장 셋 + 자물쇠
      ctx.save(); ctx.globalAlpha *= Math.min(1, lk); chalk(ctx, 1, 4, RD);
      [-0.3, 0, 0.3].forEach((f) => line(ctx, [[-w / 2 - m, f * h], [M.lerp(-w / 2 - m, w / 2 + m, Math.min(1, lk)), f * h]]));
      ctx.translate(w / 2 + m, 0); ctx.scale(lk, lk); ctx.fillStyle = '#1a1412'; ctx.fillRect(-26, -10, 52, 44); ctx.strokeRect(-26, -10, 52, 44);
      ctx.beginPath(); ctx.arc(0, -10, 18, Math.PI, 0); ctx.stroke(); ctx.restore();
    }
    if (op > 0) glow(ctx, 0, 0, w, GD, 0.25 * Math.sin(op * Math.PI));
    ctx.restore();
  };
  X.SELF.nxnvb_frame = 0.01;

  // ================================================================ 지구 사진 위 격자 + 칸마다 같은 식
  // (x,y) = 지구 가운데. it: img · r 반지름 · tilt · grid(cue|초) 위도·경도 선이 그려짐 · eq(cue|초) 칸마다 f(x) · fill 칸 하나 금빛(지금 계산 중)
  D.nxnvb_globe = (ctx, it, k, age, info) => {
    const R = it.r || 300, img = X.imgs[it.img || 'nvb_earth'], a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const t = info ? info.t : age, tg = tt(info, it.grid, 1e9), gp = E.inOutSine(seg(age, tg, tg + 1.6)), te = tt(info, it.eq, 1e9);
    const rot = t * 0.05;
    ctx.save(); ctx.globalAlpha *= a;
    if (img && it.photo !== false) {
      ctx.save(); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.clip();
      ctx.filter = it.grade || 'saturate(0.8) brightness(0.85) contrast(1.1)';
      const z = 1.0 + 0.04 * E.inOutSine(seg(age, 0, 12)), S = R * 2 / 0.86 * z; ctx.drawImage(img, -S / 2, -S / 2 - R * 0.01, S, S); ctx.filter = 'none'; ctx.restore();
    }
    const proj = (lat, lon) => {                                              // 정사영 (앞면만)
      const la = lat * Math.PI / 180, lo = lon * Math.PI / 180 + rot, x = Math.cos(la) * Math.sin(lo), z = Math.cos(la) * Math.cos(lo), y = -Math.sin(la);
      const ti = (it.tilt || 0.35), y2 = y * Math.cos(ti) - z * Math.sin(ti), z2 = y * Math.sin(ti) + z * Math.cos(ti);
      return [x * R, y2 * R, z2];
    };
    if (gp > 0) {
      ctx.save(); ctx.lineWidth = 1.4; ctx.strokeStyle = `rgba(${GD},0.6)`; ctx.shadowBlur = 6; ctx.shadowColor = `rgba(${GD},0.5)`;
      const draw = (pts) => { ctx.beginPath(); let on = false; pts.forEach(([x, y, z]) => { if (z < 0) { on = false; return; } if (!on) { ctx.moveTo(x, y); on = true; } else ctx.lineTo(x, y); }); ctx.stroke(); };
      const step = it.step || 15;
      for (let lat = -75; lat <= 75; lat += step) { const pts = []; for (let lo = -180; lo <= 180 * (2 * gp - 1); lo += 4) pts.push(proj(lat, lo)); draw(pts); }
      for (let lo = -180; lo < 180; lo += step) { const pts = []; for (let la = -90; la <= -90 + 180 * gp; la += 4) pts.push(proj(la, lo)); draw(pts); }
      ctx.restore();
      if (te < 1e8) {                                                       // 칸마다 같은 식 f(x)
        let n = 0;
        for (let lat = -75 + step / 2; lat < 75; lat += step) for (let lo = -180 + step / 2; lo < 180; lo += step) {
          const [x, y, z] = proj(lat, lo); n++;
          if (z < 0.25) continue;
          const d0 = hash(n, 11) * 1.2, p = seg(age, te + d0, te + d0 + 0.4); if (p <= 0) continue;
          say(ctx, 'f(x)', x, y + 8, { font: 'serif', size: 22 * (0.6 + 0.4 * z), weight: 700, color: `rgba(232,199,90,${0.95 * p})` });
        }
      }
    }
    glow(ctx, 0, 0, R * 1.15, '120,170,230', 0.08);
    ctx.restore();
  };
  X.SELF.nxnvb_globe = 0.01;

  // ================================================================ 분자 + 둘레 3D 격자
  // (x,y) 가운데. it: size · draw(cue|초) · grid(cue|초) 둘레 격자 · eq(cue|초) 칸마다 f(x)
  const MOL = [[0, 0, 0, 1], [1.2, 0.5, 0.2, 0], [-1.1, 0.6, -0.3, 0], [0.2, -1.2, 0.4, 2], [-0.4, 0.3, 1.2, 0], [1.9, 1.4, 0.6, 3], [-2.0, 1.2, -0.8, 3],
    [0.9, -2.0, 0.9, 3], [-0.5, -0.4, -1.2, 2], [-1.1, -1.2, -1.8, 3], [0.3, 1.0, 2.1, 3]];
  const BONDS = [[0, 1], [0, 2], [0, 3], [0, 4], [1, 5], [2, 6], [3, 7], [0, 8], [8, 9], [4, 10]];
  D.nxnvb_mol = (ctx, it, k, age, info) => {
    const sz = it.size || 90, a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const t = info ? info.t : age, td = tt(info, it.draw, 0), dp = seg(age, td, td + 1.2), tg = tt(info, it.grid, 1e9), gp = E.inOutSine(seg(age, tg, tg + 1.2)), te = tt(info, it.eq, 1e9);
    const ry = t * 0.4, rx = 0.35;
    const P = (x, y, z) => { const x1 = x * Math.cos(ry) + z * Math.sin(ry), z1 = -x * Math.sin(ry) + z * Math.cos(ry), y1 = y * Math.cos(rx) - z1 * Math.sin(rx), z2 = y * Math.sin(rx) + z1 * Math.cos(rx); return [x1 * sz, y1 * sz, z2]; };
    ctx.save(); ctx.globalAlpha *= a;
    if (gp > 0) {                                                            // 3D 격자 (상자 4×4×4)
      ctx.save(); ctx.strokeStyle = `rgba(${BL},${0.35 * gp})`; ctx.lineWidth = 1;
      const L = 3, n = 4;
      for (let i = 0; i <= n; i++) for (let j = 0; j <= n; j++) {
        const u = -L + 2 * L * i / n, v = -L + 2 * L * j / n;
        [[[u, v, -L], [u, v, -L + 2 * L * gp]], [[u, -L, v], [u, -L + 2 * L * gp, v]], [[-L, u, v], [-L + 2 * L * gp, u, v]]].forEach(([p, q]) => line(ctx, [P(...p).slice(0, 2), P(...q).slice(0, 2)]));
      }
      ctx.restore();
      if (te < 1e8) { let c = 0; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) for (let l = 0; l < 4; l++) { c++; if ((i + j + l) % 2) continue;
        const [x, y, z] = P(-L + 1.5 * L / 2 * i + 0.75, -L + 1.5 * L / 2 * j + 0.75, -L + 1.5 * L / 2 * l + 0.75), p = seg(age, te + hash(c, 13) * 1.0, te + hash(c, 13) * 1.0 + 0.4);
        if (p > 0) say(ctx, 'f(x)', x, y + 7, { font: 'serif', size: 18 + 6 * z / 3, weight: 700, color: `rgba(232,199,90,${(0.55 + 0.15 * z) * p})` }); } }
    }
    const pts = MOL.map(([x, y, z, ty]) => [...P(x, y, z), ty]);
    ctx.save(); chalk(ctx, 0.9, 3);
    BONDS.forEach(([i, j], n) => { const p = seg(dp, n / BONDS.length * 0.7, n / BONDS.length * 0.7 + 0.3); if (p > 0) line(ctx, [[pts[i][0], pts[i][1]], [M.lerp(pts[i][0], pts[j][0], p), M.lerp(pts[i][1], pts[j][1], p)]]); });
    ctx.restore();
    pts.map((p, i) => [p, i]).sort((u, v) => u[0][2] - v[0][2]).forEach(([[x, y, z, ty], i]) => {
      const p = seg(dp, i / MOL.length * 0.7, i / MOL.length * 0.7 + 0.3); if (p <= 0) return;
      const r = (ty === 3 ? 0.18 : 0.32) * sz * (0.85 + 0.1 * z) * E.outBack(p), col = ty === 1 ? GD : ty === 2 ? RD : IV;
      ctx.fillStyle = '#121316'; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
      ctx.save(); chalk(ctx, 0.95, 2.4, col); ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.stroke(); ctx.restore();
      glow(ctx, x - r * 0.3, y - r * 0.3, r * 0.8, col, 0.25);
    });
    ctx.restore();
  };
  X.SELF.nxnvb_mol = 0.01;

  // ================================================================ 개발자 책상 → 쪽지 수천 장이 코어 격자로
  // (x,y) 기준점. it: desk [x,y](상대) · grid [x,y,w,h](상대) · cols rows · go(cue|초) 쪽지가 날기 시작 · kinds [[cue|초, 'dot'|'cloud'|'mol']…] 그때부터 그 쪽지 · all(cue|초) 모든 코어 금빛
  const ICON = {
    blank: (ctx, x, y, r) => { ctx.fillRect(x - r * 0.6, y - 2, r * 1.2, 2.5); ctx.fillRect(x - r * 0.6, y + 4, r * 0.8, 2.5); },
    dot: (ctx, x, y, r) => { ctx.beginPath(); ctx.arc(x, y, r * 0.45, 0, TAU); ctx.fill(); },
    cloud: (ctx, x, y, r) => { ctx.beginPath(); ctx.arc(x - r * 0.35, y + r * 0.1, r * 0.35, 0, TAU); ctx.arc(x + r * 0.1, y - r * 0.12, r * 0.45, 0, TAU); ctx.arc(x + r * 0.5, y + r * 0.12, r * 0.3, 0, TAU); ctx.fill(); },
    mol: (ctx, x, y, r) => { ctx.beginPath(); ctx.arc(x, y, r * 0.3, 0, TAU); ctx.arc(x + r * 0.55, y - r * 0.35, r * 0.2, 0, TAU); ctx.arc(x - r * 0.5, y + r * 0.35, r * 0.2, 0, TAU); ctx.fill();
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + r * 0.55, y - r * 0.35); ctx.moveTo(x, y); ctx.lineTo(x - r * 0.5, y + r * 0.35); ctx.stroke(); },
  };
  D.nxnvb_dispatch = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const t = info ? info.t : age, [dx, dy] = it.desk || [-560, 160], [gx, gy, gw, gh] = it.grid || [260, -40, 760, 520], C = it.cols || 24, R = it.rows || 16;
    const tgo = tt(info, it.go, 0.8), tall = tt(info, it.all, 1e9), kinds = (it.kinds || [[0, 'dot']]).map(([c, kd]) => [tt(info, c, 0), kd]);
    ctx.save(); ctx.globalAlpha *= a;
    ctx.save(); chalk(ctx, 0.95, 3);                                          // 책상 · 노트북 · 개발자
    const dp = seg(age, 0, 1.0);
    paths(ctx, [[[dx - 200, dy], [dx + 200, dy]], [[dx - 170, dy], [dx - 170, dy + 150]], [[dx + 170, dy], [dx + 170, dy + 150]],
      [[dx - 60, dy], [dx - 75, dy - 8], [dx + 85, dy - 8], [dx + 70, dy]], [[dx - 55, dy - 8], [dx - 40, dy - 110], [dx + 90, dy - 110], [dx + 75, dy - 8]]], dp);
    ctx.restore();
    figure(ctx, dx - 130, dy + 150, 210, seg(age, 0.3, 1.0), IV, 0, [dx - 60, dy - 20]);
    ctx.save(); ctx.globalAlpha *= seg(age, 0.6, 1.1); [0, 1, 2].forEach((j) => { ctx.fillStyle = `rgba(${GD},0.8)`; ctx.fillRect(dx - 25, dy - 90 + j * 22, 60 + (j % 2) * 30, 6); }); ctx.restore();
    const cw = gw / C, chh = gh / R, gp = seg(age, 0.2, 1.2);                 // 코어 격자
    for (let r = 0; r < R; r++) for (let q = 0; q < C; q++) {
      const i = r * C + q, cx = gx - gw / 2 + (q + 0.5) * cw, cy = gy - gh / 2 + (r + 0.5) * chh, on = seg(gp, hash(i, 1) * 0.5, hash(i, 1) * 0.5 + 0.5);
      if (on <= 0) continue;
      const hit = seg(age, tgo + 0.6 + hash(i, 2) * 3.2, tgo + 0.9 + hash(i, 2) * 3.2), all = seg(age, tall + hash(i, 5) * 0.3, tall + hash(i, 5) * 0.3 + 0.3);
      const lv = Math.max(hit * (0.55 + 0.45 * Math.sin(t * 6 + i)), all);
      ctx.fillStyle = `rgba(${GD},${0.08 + 0.55 * lv})`; ctx.fillRect(cx - cw * 0.4, cy - chh * 0.4, cw * 0.8, chh * 0.8);
      ctx.strokeStyle = `rgba(${BL},${0.5 * on})`; ctx.lineWidth = 1; ctx.strokeRect(cx - cw * 0.4, cy - chh * 0.4, cw * 0.8, chh * 0.8);
    }
    if (age >= tgo) {                                                          // 날아가는 쪽지
      const n = it.n || 160, per = 1.4;
      for (let j = 0; j < n; j++) {
        const ph = (age - tgo) / per + hash(j, 9), cyc = Math.floor(ph), u = ph - cyc; if ((age - tgo) < hash(j, 9) * per) continue;
        if (age >= tall + 0.6) continue;
        const ii = Math.floor(hash(j * 31 + cyc, 4) * C * R), q = ii % C, r = Math.floor(ii / C), tx = gx - gw / 2 + (q + 0.5) * cw, ty = gy - gh / 2 + (r + 0.5) * chh;
        const sx = dx + 20, sy = dy - 70, mx = (sx + tx) / 2, my = Math.min(sy, ty) - 140 - hash(j, 3) * 120, e = E.inOutSine(u);
        const x = (1 - e) * (1 - e) * sx + 2 * (1 - e) * e * mx + e * e * tx, y = (1 - e) * (1 - e) * sy + 2 * (1 - e) * e * my + e * e * ty;
        const tAbs = tgo + (cyc + hash(j, 9)) * per; let kd = 'dot'; kinds.forEach(([c, kk]) => { if (tAbs >= c) kd = kk; });
        ctx.save(); ctx.globalAlpha *= Math.sin(u * Math.PI) * 0.95 * (1 - seg(age, tall, tall + 0.6)); ctx.translate(x, y); ctx.rotate((hash(j, 6) - 0.5) * 0.6 + u * 0.8);   // 2026-11-12: 한 프레임에 다 꺼지던 것 → 0.6초 옅어짐
        ctx.fillStyle = 'rgba(236,228,206,0.92)'; ctx.fillRect(-15, -11, 30, 22);
        ctx.fillStyle = kd === 'dot' ? '#b0613e' : kd === 'cloud' ? '#5b7d9c' : kd === 'mol' ? '#6b5a8e' : '#8d877a'; ctx.strokeStyle = ctx.fillStyle; ctx.lineWidth = 1.5; ICON[kd](ctx, 0, 0, 10);
        ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxnvb_dispatch = 0.01;

  // ================================================================ 그래픽카드 상자 줄 + CUDA 도장 → 자기 방 PC
  // (x,y) = 줄 가운데. it: stamp(cue|초) 도장이 찍히기 시작 · room(cue|초) 줄이 물러나고 방 책상·PC·코드가 그려짐 · code [줄…]
  D.nxnvb_belt = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const ts = tt(info, it.stamp, 1e9), troom = tt(info, it.room, 1e9), rp = E.inOutCubic(seg(age, troom, troom + 1.0));
    ctx.save(); ctx.globalAlpha *= a;
    if (rp < 1) {
      ctx.save(); ctx.globalAlpha *= 1 - rp; ctx.translate(0, -rp * 80);
      const sp = 150, bw = 220, bh = 130, off = (age * sp) % 300;
      ctx.save(); chalk(ctx, 0.7, 2.5); line(ctx, [[-960, 110], [960, 110]]); line(ctx, [[-960, 130], [960, 130]]);
      for (let x = -960 - off % 60; x < 960; x += 60) { ctx.beginPath(); ctx.arc(x + off % 60, 120, 9, 0, TAU); ctx.stroke(); } ctx.restore();
      for (let j = -4; j <= 4; j++) {
        const x = j * 300 + off - 150, y = 110 - bh / 2 - 4, idx = Math.floor((age * sp) / 300) - j;   // 상자 번호 (계속 같은 상자를 따라감)
        ctx.save(); chalk(ctx, 0.95, 3); rect(ctx, x - bw / 2, y - bh / 2, bw, bh);
        ctx.lineWidth = 2; rect(ctx, x - bw / 2 + 16, y - bh / 2 + 22, bw * 0.55, bh * 0.5);                 // 상자 그림: 그래픽카드 (팬 둘)
        ctx.beginPath(); ctx.arc(x - bw / 2 + 16 + bw * 0.16, y - bh / 2 + 22 + bh * 0.25, bh * 0.16, 0, TAU); ctx.arc(x - bw / 2 + 16 + bw * 0.4, y - bh / 2 + 22 + bh * 0.25, bh * 0.16, 0, TAU); ctx.stroke();
        if (Math.abs(x + bw * 0.22) < 760) say(ctx, 'GeForce', x + bw * 0.22, y + bh * 0.33, { font: 'sans', size: 22, weight: 700, color: GRAY });   // 화면 끝에 걸린 상자는 글 없이 (끝 잘림 검사)
        ctx.restore();
        const stampAt = ts + (x > 0 ? 0 : 99);                                                                // 가운데를 지날 때 도장
        const passT = (age * sp + j * -300 - off) ; void passT; void idx;
        const st = age >= ts ? seg(x, -40, 40) : 0;
        if ((st > 0 || (age >= ts && x > 40)) && Math.abs(x + bw * 0.22) < 740) {   // 화면 끝에 걸린 상자는 도장 없이 (끝 잘림 검사)
          const sa = x > 40 ? 1 : st;
          ctx.save(); ctx.translate(x + bw * 0.22, y - bh * 0.12); ctx.rotate(-0.12); ctx.scale(1 + (1 - sa) * 0.6, 1 + (1 - sa) * 0.6); ctx.globalAlpha *= sa;
          ctx.strokeStyle = GOLD; ctx.lineWidth = 3; ctx.strokeRect(-56, -22, 112, 44); say(ctx, 'CUDA', 0, 13, { font: 'sans', size: 34, weight: 800, color: GOLD }); ctx.restore();
        }
        void stampAt;
      }
      if (age >= ts) { ctx.save(); chalk(ctx, 0.9, 3, GD); line(ctx, [[0, -260], [0, -150]]); ctx.fillStyle = 'rgba(232,199,90,0.2)'; ctx.fillRect(-40, -150, 80, 26); ctx.strokeRect(-40, -150, 80, 26); ctx.restore(); }
      ctx.restore();
    }
    if (rp > 0) {                                                            // 자기 방: 책상 · 게임용 PC · 화면에 CUDA 코드
      ctx.save(); ctx.globalAlpha *= rp; chalk(ctx, 0.95, 3);
      const dp = seg(age, troom, troom + 1.4);
      paths(ctx, [[[-520, 160], [520, 160]], [[-480, 160], [-480, 300]], [[480, 160], [480, 300]],
        [[-330, 120], [330, 120], [330, -280], [-330, -280], [-330, 120]], [[-40, 120], [-60, 160]], [[40, 120], [60, 160]],
        [[380, 160], [380, -120], [470, -120], [470, 160]], [[-250, 152], [150, 152]]], dp);
      ctx.restore();
      ctx.save(); ctx.globalAlpha *= rp; ctx.fillStyle = 'rgba(12,16,22,0.9)'; ctx.fillRect(-318, -268, 636, 376); ctx.restore();
      [[425, -90], [425, -60], [425, -30]].forEach(([x, y], j) => glow(ctx, x, y, 10, j === 0 ? '120,220,160' : GD, 0.6 * rp));
      const code = it.code || [], cps = it.cps || 26, t0 = troom + 0.8;
      let left = Math.max(0, (age - t0) * cps);
      code.forEach((ln, j) => {
        if (left <= 0) return;
        const s = ln.slice(0, Math.floor(left)); left -= ln.length + 4;
        say(ctx, s, -296, -222 + j * 44, { font: 'sans', size: it.fs || 25, weight: 600, color: ln.startsWith('//') || ln.startsWith('  //') ? GRAY : j === 0 ? GOLD : LIGHT, align: 'left' });
      });
    }
    ctx.restore();
  };
  X.SELF.nxnvb_belt = 0.01;

  // ================================================================ 달력이 한 장씩 뜯겨 날아감
  // (x,y) 가운데. it: w h · go(cue|초) 뜯기 시작 · per 한 장 시간 · n 장 수 · words [각 장 글] (없으면 빈 칸 달력)
  D.nxnvb_cal = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const w = it.w || 300, h = it.h || 340, tg = tt(info, it.go, 0.6), per = it.per || 0.9, n = it.n || 6;
    const done = Math.max(0, Math.min(n - 1, Math.floor((age - tg) / per))), fr = age >= tg ? ((age - tg) % per) / per : 0;
    ctx.save(); ctx.globalAlpha *= a;
    const page = (j, ox, oy, rot, al) => {
      ctx.save(); ctx.translate(ox, oy); ctx.rotate(rot); ctx.globalAlpha *= al;
      ctx.fillStyle = '#1a1b1e'; ctx.fillRect(-w / 2, -h / 2, w, h); chalk(ctx, 0.9, 2.5); ctx.shadowBlur = 0; ctx.strokeRect(-w / 2, -h / 2, w, h);
      ctx.fillStyle = 'rgba(208,101,91,0.75)'; ctx.fillRect(-w / 2, -h / 2, w, 54);
      [-w * 0.3, w * 0.3].forEach((x) => { ctx.beginPath(); ctx.arc(x, -h / 2, 9, 0, TAU); ctx.stroke(); });
      const wd = (it.words || [])[j]; if (wd) say(ctx, wd, 0, -h / 2 + 40, { font: 'sans', size: 30, weight: 700, color: LIGHT });
      ctx.strokeStyle = `rgba(${IV},0.3)`; ctx.lineWidth = 1;
      for (let r = 0; r < 5; r++) for (let c = 0; c < 7; c++) ctx.strokeRect(-w / 2 + 14 + c * (w - 28) / 7, -h / 2 + 70 + r * (h - 90) / 5, (w - 28) / 7 - 4, (h - 90) / 5 - 4);
      ctx.restore();
    };
    if (done < n - 1) page(done + 1, 0, 0, 0, 1);
    page(done, 0, 0, 0, done < n - 1 || age < tg ? 1 : 1);
    if (age >= tg && done < n - 1) { const u = E.inCubic(fr); page(done, u * 420, -u * 180 + u * u * 300, u * 1.2, 1 - u); }
    ctx.restore();
  };
  X.SELF.nxnvb_cal = 0.01;

  // ================================================================ 대학 강의실 (계단식 좌석 · 칠판 · 강사)
  // (x,y) 가운데. it: board 칠판 글 · draw(cue|초) · fill(cue|초) 좌석에 학생이 하나씩 · n 학생 수
  D.nxnvb_hall = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const td = tt(info, it.draw, 0), dp = E.inOutSine(seg(age, td, td + 1.6)), tf = tt(info, it.fill, 1e9), t = info ? info.t : age;
    ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 0.95, 3);
    paths(ctx, [[[-420, -300], [420, -300], [420, -60], [-420, -60], [-420, -300]], [[-440, -50], [440, -50]]], dp);                   // 칠판
    for (let r = 0; r < 4; r++) { const y = 70 + r * 62, ww = 520 + r * 120; paths(ctx, [[[-ww / 2, y], [ww / 2, y]], [[-ww / 2, y], [-ww / 2 - 30, y + 40]], [[ww / 2, y], [ww / 2 + 30, y + 40]]], seg(dp, 0.3 + r * 0.1, 0.7 + r * 0.1)); }
    ctx.restore();
    if (dp > 0.3) { ctx.save(); ctx.globalAlpha *= a * seg(dp, 0.3, 0.8); say(ctx, it.board || 'CUDA', 0, -150, { font: 'hand', size: 96, color: GOLD });
      say(ctx, '__global__ void', 0, -88, { font: 'sans', size: 30, weight: 600, color: 'rgba(239,232,216,0.6)' }); ctx.restore(); }
    figure(ctx, 470, 20, 200, a * seg(dp, 0.5, 1), IV, 0, [420, -150]);
    const n = it.n || 28;
    for (let i = 0; i < n; i++) {
      const r = i % 4, c = Math.floor(i / 4), cols = Math.ceil(n / 4), ww = 520 + r * 120, x = -ww / 2 + 40 + (c + 0.5) * (ww - 80) / cols, y = 70 + r * 62;
      const p = seg(age, tf + hash(i, 3) * 2.2, tf + hash(i, 3) * 2.2 + 0.3); if (p <= 0) continue;
      ctx.save(); ctx.globalAlpha *= a * p; ctx.strokeStyle = `rgba(${IV},0.85)`; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(x, y - 30, 9, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(x, y - 4, 16, Math.PI, 0); ctx.stroke(); ctx.restore();
    }
    void t; ctx.restore();
  };
  X.SELF.nxnvb_hall = 0.01;

  // ================================================================ 닫힌 문 복도 — GPU 를 들고 문마다 두드림
  // (x,y) = 바닥 가운데. it: n 문 수 · walk(cue|초) 걷기 시작 · per 문 하나 시간
  D.nxnvb_doors = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const n = it.n || 5, gap = it.gap || 300, tw = tt(info, it.walk, 0.6), per = it.per || 1.6, t = info ? info.t : age;
    ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 0.9, 3);
    line(ctx, [[-(n / 2) * gap - 100, 0], [(n / 2) * gap + 100, 0]]);
    for (let i = 0; i < n; i++) {
      const x = (i - (n - 1) / 2) * gap; rect(ctx, x - 70, -300, 140, 300); ctx.beginPath(); ctx.arc(x + 45, -150, 6, 0, TAU); ctx.stroke();
    }
    ctx.restore();
    const ph = Math.max(0, (age - tw) / per), di = Math.min(n - 1, Math.floor(ph)), fr = ph - Math.floor(ph);
    const x0 = (di - (n - 1) / 2) * gap - 130, x1 = (Math.min(n - 1, di + 1) - (n - 1) / 2) * gap - 130;
    const fx = fr < 0.55 || di >= n - 1 ? x0 : M.lerp(x0, x1, E.inOutSine((fr - 0.55) / 0.45)), knock = fr < 0.55 ? Math.abs(Math.sin(fr / 0.55 * Math.PI * 3)) : 0;
    const hand = [fx + 50 + knock * 18, -170];
    figure(ctx, fx, 0, 220, a, IV, 0, hand);
    ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = GOLD; ctx.lineWidth = 2.5; ctx.strokeRect(fx - 72, -150, 56, 34); ctx.restore();   // 들고 있는 GPU
    glow(ctx, fx - 44, -133, 30, GD, 0.25 * a);
    for (let i = 0; i <= Math.min(di, n - 1); i++) {                         // 지나온 문: 붉은 가위표 (아무도 안 엶)
      const p = i < di ? 1 : seg(fr, 0.5, 0.7); if (p <= 0 || age < tw) continue;
      const x = (i - (n - 1) / 2) * gap; ctx.save(); ctx.globalAlpha *= a * p; chalk(ctx, 0.85, 4, RD); line(ctx, [[x - 22, -340], [x + 22, -380]]); line(ctx, [[x - 22, -380], [x + 22, -340]]); ctx.restore();
    }
    void t;
  };
  X.SELF.nxnvb_doors = 0.01;

  // ================================================================ 시리얼 그릇 (알갱이가 쏟아짐)
  D.nxnvb_bowl = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const R = it.r || 150, dp = seg(age, 0, 1.0);
    ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 0.95, 3.5);
    paths(ctx, [[[-R, 0], ...Array.from({ length: 21 }, (_, i) => [-R * Math.cos(i / 20 * Math.PI), R * 0.85 * Math.sin(i / 20 * Math.PI)])], [[-R * 0.4, R * 0.85], [-R * 0.5, R * 1.0], [R * 0.5, R * 1.0], [R * 0.4, R * 0.85]]], dp);
    ctx.beginPath(); ctx.ellipse(0, 0, R, R * 0.22, 0, 0, TAU); ctx.globalAlpha *= seg(dp, 0.5, 1); ctx.stroke();
    ctx.restore();
    const n = 46;
    for (let i = 0; i < n; i++) {                                           // 알갱이: 위에서 쏟아져 그릇에 쌓임
      const d0 = 0.6 + hash(i, 1) * 1.8, u = seg(age, d0, d0 + 0.7); if (u <= 0) continue;
      const ex = (hash(i, 2) - 0.5) * R * 1.5, ey = -hash(i, 3) * R * 0.16 - 6, sx = ex * 0.2, sy = -R * 2.2;
      const x = M.lerp(sx, ex, u), y = M.lerp(sy, ey, E.inCubic(u));
      ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate(hash(i, 4) * 6 + u * 4); ctx.strokeStyle = `rgba(${GD},0.95)`; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.arc(0, 0, 9, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, 3, 0, TAU); ctx.stroke(); ctx.restore();
    }
  };
  X.SELF.nxnvb_bowl = 0.01;

  // ================================================================ TOP500: 500칸 중 pct 가 금빛
  // (x,y) 가운데. it: cols(25) rows(20) cs · pct(0.78) · go(cue|초) 켜지기 시작 · dur
  D.nxnvb_top500 = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const C = it.cols || 25, R = it.rows || 20, cs = it.cell || 22, N = C * R, on = Math.ceil((it.pct || 0.78) * N) + (it.extra || 1);
    const tg = tt(info, it.go, 0.5), dur = it.dur || 1.6, W = C * cs, H = R * cs;
    ctx.save(); ctx.globalAlpha *= a;
    for (let i = 0; i < N; i++) {
      const q = i % C, r = Math.floor(i / C), x = -W / 2 + q * cs, y = -H / 2 + r * cs, ord = (r * C + q);
      const lit = ord < on ? seg(age, tg + (ord / on) * dur, tg + (ord / on) * dur + 0.2) : 0;
      ctx.fillStyle = lit > 0 ? `rgba(${GD},${0.25 + 0.65 * lit})` : `rgba(${IV},0.12)`; ctx.fillRect(x + 2, y + 2, cs - 4, cs - 4);
    }
    ctx.restore();
  };
  X.SELF.nxnvb_top500 = 0.01;

  // ================================================================ 가장 작은 입자 셋이 빛 끈으로 묶임
  D.nxnvb_quark = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const R = it.r || 90, t = info ? info.t : age, cols = ['220,90,80', '110,200,140', '110,150,230'];
    const P = [0, 1, 2].map((i) => { const an = i / 3 * TAU + t * 0.6, wob = 1 + 0.18 * Math.sin(t * 2.3 + i * 2); return [Math.cos(an) * R * wob, Math.sin(an) * R * wob * 0.8]; });
    ctx.save(); ctx.globalAlpha *= a;
    P.forEach((p, i) => { const q = P[(i + 1) % 3]; ctx.strokeStyle = `rgba(${GD},0.75)`; ctx.lineWidth = 2.2; ctx.beginPath();
      for (let u = 0; u <= 1.001; u += 0.05) { const x = M.lerp(p[0], q[0], u), y = M.lerp(p[1], q[1], u), n = Math.sin(u * Math.PI * 6 + t * 8) * 7 * Math.sin(u * Math.PI);
        const dx = q[1] - p[1], dy = p[0] - q[0], L = Math.hypot(dx, dy) || 1; if (u === 0) ctx.moveTo(x + dx / L * n, y + dy / L * n); else ctx.lineTo(x + dx / L * n, y + dy / L * n); }
      ctx.stroke(); });
    P.forEach(([x, y], i) => { glow(ctx, x, y, 34, cols[i], 0.6); ctx.fillStyle = `rgb(${cols[i]})`; ctx.beginPath(); ctx.arc(x, y, 11, 0, TAU); ctx.fill(); });
    ctx.restore();
  };
  X.SELF.nxnvb_quark = 0.01;

  // ================================================================ 텅 빈 계산대 + 감사 편지 + 금전등록기 0
  // (x,y) = 계산대 위 가운데. it: drop(cue|초) 편지가 내려앉음 · zero(cue|초) 등록기 0 이 붉게
  D.nxnvb_counter = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const dp = seg(age, 0, 1.2), td = tt(info, it.drop, 0.8), tz = tt(info, it.zero, td + 1.2), t = info ? info.t : age;
    ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 0.95, 3);
    paths(ctx, [[[-460, 0], [460, 0]], [[-430, 0], [-430, 230]], [[430, 0], [430, 230]], [[-460, 230], [460, 230]]], dp);
    paths(ctx, [[[200, 0], [200, -150], [380, -150], [380, 0]], [[215, -150], [240, -230], [360, -230], [370, -150]]], seg(dp, 0.3, 1));
    ctx.restore();
    const zp = seg(age, tz, tz + 0.4);
    ctx.save(); ctx.globalAlpha *= a * seg(dp, 0.6, 1); say(ctx, zp > 0 ? '0' : '·', 300, -172, { font: 'sans', size: 56, weight: 800, color: zp > 0 ? RED : GRAY }); ctx.restore();
    if (zp > 0) glow(ctx, 300, -190, 70, RD, 0.25 * zp * a);
    const u = E.outCubic(seg(age, td, td + 1.6)), sway = Math.sin(age * 3) * (1 - u) * 60;   // 편지: 흔들리며 내려앉음
    if (u > 0 || age >= td) {
      const x = -120 + sway, y = M.lerp(-420, -18, u), rot = (1 - u) * Math.sin(age * 2.6) * 0.5 - 0.06;
      ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate(rot);
      ctx.fillStyle = '#e6dfcd'; ctx.fillRect(-120, -40, 240, 80); ctx.strokeStyle = '#8d877a'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-120, -40); ctx.lineTo(0, 10); ctx.lineTo(120, -40); ctx.stroke();
      say(ctx, 'Thank you', 0, 26, { font: 'serif', size: 30, weight: 700, color: '#5d584d' });
      ctx.restore();
    }
    void t;
  };
  X.SELF.nxnvb_counter = 0.01;

  // ================================================================ 먹구름 둘이 양쪽에서 다가옴, 가운데 CUDA 쪽지는 비켜남
  // (x,y) 가운데. it: come(cue|초) 다가오기 · la lb 구름 이름 · aside(cue|초) 쪽지가 아래로 비켜남
  const cloud = (ctx, x, y, R, seed, a) => {
    for (let i = 0; i < 9; i++) { const ox = (hash(i, seed) - 0.5) * R * 1.6, oy = (hash(i, seed + 1) - 0.5) * R * 0.5, r = R * (0.38 + hash(i, seed + 2) * 0.32);
      const g = ctx.createRadialGradient(x + ox, y + oy, 0, x + ox, y + oy, r); g.addColorStop(0, `rgba(86,92,108,${0.9 * a})`); g.addColorStop(0.6, `rgba(52,56,68,${0.7 * a})`); g.addColorStop(1, 'rgba(20,20,24,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x + ox, y + oy, r, 0, TAU); ctx.fill(); }
    ctx.save(); ctx.strokeStyle = `rgba(${IV},${0.8 * a})`; ctx.lineWidth = 2.6; ctx.shadowBlur = 10; ctx.shadowColor = `rgba(${IV},0.35)`;
    ctx.beginPath(); for (let i = 0; i <= 24; i++) { const an = Math.PI + i / 24 * Math.PI, rr = R * (0.85 + 0.15 * Math.sin(i * 1.7 + seed)); const px = x + Math.cos(an) * rr * 1.05, py = y + Math.sin(an) * rr * 0.55; if (i) ctx.lineTo(px, py); else ctx.moveTo(px, py); } ctx.stroke(); ctx.restore();
  };
  D.nxnvb_storm = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const tc = tt(info, it.come, 0.4), cp = E.inOutSine(seg(age, tc, tc + 2.6)), ta = tt(info, it.aside, tc + 1.4), ap = E.inOutCubic(seg(age, ta, ta + 1.0)), t = info ? info.t : age;
    const d = M.lerp(820, 300, cp), R = 230;
    ctx.save(); ctx.globalAlpha *= a;
    const nx = 0, ny = M.lerp(-40, 250, ap);                                  // CUDA 쪽지 (비켜남)
    ctx.save(); ctx.translate(nx, ny); ctx.rotate(-0.04 + ap * 0.1); ctx.fillStyle = 'rgba(232,199,90,0.16)'; ctx.fillRect(-90, -36, 180, 72);
    ctx.strokeStyle = GOLD; ctx.lineWidth = 2.5; ctx.strokeRect(-90, -36, 180, 72); say(ctx, 'CUDA', 0, 16, { font: 'sans', size: 44, weight: 800, color: GOLD }); ctx.restore();
    [[-1, it.la], [1, it.lb]].forEach(([sg, nm], j) => {
      const x = sg * d, y = -130 + Math.sin(t * 0.7 + j) * 8; cloud(ctx, x, y, R, 3 + j * 7, 1);
      for (let i = 0; i < 26; i++) { const rx = x + (hash(i, j + 20) - 0.5) * R * 1.6, ph = (t * 1.6 + hash(i, j + 30)) % 1;    // 빗줄기
        ctx.strokeStyle = `rgba(190,205,225,${0.6 * (1 - ph)})`; ctx.lineWidth = 1.8; line(ctx, [[rx - ph * 30, y + 60 + ph * 260], [rx - ph * 30 - 8, y + 90 + ph * 260]]); }
      if (nm) { ctx.save(); ctx.globalAlpha *= seg(cp, 0.5, 0.9); lab(ctx, nm, x, y - R * 0.55, 46, LIGHT); ctx.restore(); }
    });
    ctx.restore();
  };
  X.SELF.nxnvb_storm = 0.01;

  // ================================================================ 분필 노트북 + 칩에 금이 감
  // (x,y) = 노트북 바닥 가운데. it: crack(cue|초) · zoom(cue|초) 칩이 크게 떠오름
  D.nxnvb_laptop = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const dp = seg(age, 0, 1.2), tc = tt(info, it.crack, 1e9), cr = seg(age, tc, tc + 0.9), t = info ? info.t : age;
    ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 0.95, 3);
    paths(ctx, [[[-260, 0], [260, 0], [230, -24], [-230, -24], [-260, 0]], [[-200, -24], [-220, -300], [220, -300], [200, -24]]], dp);
    ctx.restore();
    const cx = 0, cy = -160, S = 130;                                          // 화면 속 칩 (확대)
    ctx.save(); ctx.globalAlpha *= a * seg(dp, 0.5, 1); chalk(ctx, 0.95, 2.6, cr > 0 ? RD : IV);
    rect(ctx, cx - S / 2, cy - S / 2, S, S); ctx.lineWidth = 1.6; rect(ctx, cx - S * 0.3, cy - S * 0.3, S * 0.6, S * 0.6);
    for (let i = 0; i < 6; i++) { const u = -S / 2 + (i + 0.5) * S / 6; line(ctx, [[u, cy - S / 2], [u, cy - S / 2 - 12]]); line(ctx, [[u, cy + S / 2], [u, cy + S / 2 + 12]]); line(ctx, [[cx - S / 2, cy + u], [cx - S / 2 - 12, cy + u]]); line(ctx, [[cx + S / 2, cy + u], [cx + S / 2 + 12, cy + u]]); }
    if (cr > 0) { ctx.strokeStyle = RED; ctx.lineWidth = 3.2; paths(ctx, [[[cx - S * 0.45, cy - S * 0.38], [cx - S * 0.12, cy - S * 0.05], [cx - S * 0.2, cy + S * 0.1], [cx + S * 0.15, cy + S * 0.22], [cx + S * 0.42, cy + S * 0.45]],
      [[cx - S * 0.12, cy - S * 0.05], [cx + S * 0.12, cy - S * 0.26]]], cr); }
    ctx.restore();
    if (cr > 0) glow(ctx, cx, cy, S, RD, 0.18 * cr * (0.7 + 0.3 * Math.sin(t * 4)));
  };
  X.SELF.nxnvb_laptop = 0.01;

  // ================================================================ 나스닥 종가 선그래프 (보는 구간이 바뀜)
  // (x,y) = 그래프 가운데. it: pts [[연도소수, 값]…] · w h · v0 [x0, x1] 처음 보는 구간 · view [cue|초, x0, x1, 길이] 바뀌는 구간 ·
  //   y0 y1 (없으면 보이는 구간에 맞춤, 아래 0) · draw [cue|초, 끝 연도, 길이] 선이 그려지는 끝 · red [[a 연도, b 연도, cue|초]] 붉은 구간 ·
  //   marks [[연도, 글, cue|초, 'gold'|'red', dx, dy, 크기]] 점 + 글 · ticks [[연도, 글]] 아래 눈금 · bars true 면 하루 막대
  D.nxnvb_price = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const P = it.pts || [], w = it.w || 1400, h = it.h || 520;
    let [x0, x1] = it.v0 || [P[0][0], P[P.length - 1][0]];
    if (it.view) { const tv = tt(info, it.view[0], 1e9), p = E.inOutCubic(seg(age, tv, tv + (it.view[3] || 2.0))); x0 = M.lerp(x0, it.view[1], p); x1 = M.lerp(x1, it.view[2], p); }
    const vis = P.filter((q) => q[0] >= x0 && q[0] <= x1), vmax = Math.max(...vis.map((q) => q[1]), 1e-9);
    const y1 = it.y1 != null ? it.y1 : vmax * 1.12, y0 = it.y0 || 0;
    const sx = (v) => -w / 2 + (v - x0) / (x1 - x0) * w, sy = (v) => h / 2 - (v - y0) / (y1 - y0) * h;
    let dEnd = x1;
    if (it.draw) { const td = tt(info, it.draw[0], 0), p = E.inOutSine(seg(age, td, td + (it.draw[2] || 1.6))); dEnd = M.lerp(it.draw[3] != null ? it.draw[3] : x0, it.draw[1], p); }
    ctx.save(); ctx.globalAlpha *= a;
    ctx.save(); ctx.strokeStyle = `rgba(${IV},0.35)`; ctx.lineWidth = 1.5; line(ctx, [[-w / 2, h / 2], [w / 2, h / 2]]); ctx.restore();
    const drawn = [];
    (it.ticks || []).forEach(([v, s, span]) => { if (v < x0 || v > x1 || (span && x1 - x0 > span)) return; const x = sx(v); if (drawn.some((d) => Math.abs(d - x) < 120)) return; drawn.push(x);
      ctx.strokeStyle = `rgba(${IV},0.35)`; line(ctx, [[x, h / 2], [x, h / 2 + 10]]); say(ctx, s, x, h / 2 + 46, { font: 'sans', size: 30, weight: 600, color: GRAY }); });
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 - 4, -h / 2 - 80, w + 8, h + 90); ctx.clip();
    if (it.bars) {
      const bw = Math.max(2, w / Math.max(1, vis.length) * 0.62);
      vis.forEach((q, i) => { if (q[0] > dEnd) return; const prev = P[P.indexOf(q) - 1], dn = prev && q[1] < prev[1] * 0.85;
        ctx.fillStyle = dn ? RED : `rgba(${IV},0.22)`; const x = sx(q[0]); ctx.fillRect(x - bw / 2, sy(q[1]), bw, h / 2 - sy(q[1])); void i; });
    }
    ctx.lineWidth = 3.2; ctx.strokeStyle = IVORY; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(239,232,216,0.4)';
    ctx.beginPath(); let st = false; P.forEach(([v, y]) => { if (v < x0 - (x1 - x0) * 0.02 || v > Math.min(dEnd, x1 + (x1 - x0) * 0.02)) return; if (!st) { ctx.moveTo(sx(v), sy(y)); st = true; } else ctx.lineTo(sx(v), sy(y)); }); ctx.stroke();
    (it.red || []).forEach(([ra, rb, cue]) => {
      const tr = tt(info, cue, 0), p = seg(age, tr, tr + 0.9); if (p <= 0) return; const e = M.lerp(ra, rb, p);
      ctx.strokeStyle = RED; ctx.lineWidth = 5; ctx.shadowColor = 'rgba(208,101,91,0.7)'; ctx.beginPath(); let s2 = false;
      P.forEach(([v, y]) => { if (v < ra || v > e) return; if (!s2) { ctx.moveTo(sx(v), sy(y)); s2 = true; } else ctx.lineTo(sx(v), sy(y)); }); ctx.stroke();
    });
    ctx.restore();
    (it.marks || []).forEach(([v, s, cue, col, dx, dy, size]) => {
      const tm = tt(info, cue, 0), p = seg(age, tm, tm + 0.5); if (p <= 0 || v < x0 || v > x1) return;
      let q = P[0]; P.forEach((r) => { if (Math.abs(r[0] - v) < Math.abs(q[0] - v)) q = r; });
      const x = sx(q[0]), y = sy(q[1]), rgb = col === 'red' ? RD : col === 'ivory' ? IV : GD;
      ctx.save(); ctx.globalAlpha *= p; glow(ctx, x, y, 26, rgb, 0.7); ctx.fillStyle = `rgb(${rgb})`; ctx.beginPath(); ctx.arc(x, y, 8, 0, TAU); ctx.fill();
      if (s) say(ctx, s, x + (dx || 0), y + (dy == null ? -30 : dy), { font: 'hand', size: size || 46, color: `rgb(${rgb})` });
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxnvb_price = 0.01;

  // ================================================================ 사람 아이콘 줄 (일부 흐려짐) + 봉투 '0'
  // (x,y) 사람 격자 가운데. it: cols rows gap · out 흐려질 사람 수 · cut(cue|초) · env [x,y](상대) · zero(cue|초)
  D.nxnvb_people = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const C = it.cols || 20, R = it.rows || 5, g = it.gap || 46, n = C * R, nout = it.cutn || 7, tc = tt(info, it.cut, 1e9), tz = tt(info, it.zero, 1e9);
    ctx.save(); ctx.globalAlpha *= a;
    for (let i = 0; i < n; i++) {
      const q = i % C, r = Math.floor(i / C), x = (q - (C - 1) / 2) * g, y = (r - (R - 1) / 2) * g * 1.25, isOut = hash(i, 17) < nout / n * 1.05 && i % 3 === 1;
      const on = seg(age, hash(i, 2) * 0.8, hash(i, 2) * 0.8 + 0.3), go = isOut ? seg(age, tc + hash(i, 5) * 0.8, tc + hash(i, 5) * 0.8 + 0.6) : 0;
      ctx.strokeStyle = go > 0 ? `rgba(${RD},${on * (1 - 0.8 * go)})` : `rgba(${IV},${0.8 * on})`; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(x, y - g * 0.25, g * 0.14, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(x, y + g * 0.18, g * 0.24, Math.PI, 0); ctx.stroke();
    }
    if (it.env) {
      const [ex, ey] = it.env, zp = seg(age, tz, tz + 0.5);
      ctx.save(); ctx.translate(ex, ey); ctx.globalAlpha *= seg(age, tz - 0.6, tz); chalk(ctx, 0.95, 3);
      rect(ctx, -130, -80, 260, 160); line(ctx, [[-130, -80], [0, 10], [130, -80]]); ctx.restore();
      if (zp > 0) { ctx.save(); ctx.translate(ex + 40, ey + 20); ctx.rotate(-0.15); ctx.scale(1 + (1 - zp) * 0.6, 1 + (1 - zp) * 0.6); ctx.globalAlpha *= zp;
        ctx.strokeStyle = RED; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, 70, 0, TAU); ctx.stroke(); say(ctx, '0', 0, 34, { font: 'serif', size: 104, weight: 800, color: RED }); ctx.restore(); }
    }
    ctx.restore();
  };
  X.SELF.nxnvb_people = 0.01;

  // ================================================================ 막대: 앞 해 ↔ 그해 (매출) + 연구개발비
  // (x,y) = 바닥 가운데. it: rev [앞, 그해] · rd [앞, 그해] (억 달러) · hmax 가장 큰 막대 높이 · rdAt(cue|초) 연구개발비 막대 · loss(cue|초) '순손실'
  //   lab [앞 해 이름, 그해 이름] · go(cue|초)
  D.nxnvb_bars = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const rev = it.rev || [41, 34.2], rd = it.rd || [6.92, 8.56], hm = it.hmax || 520, mx = Math.max(...rev), sc = hm / mx;
    const tg = tt(info, it.go, 0.3), trd = tt(info, it.rdAt, 1e9), tl = tt(info, it.loss, 1e9), names = it.lab || ['앞 해', '그해'], bw = it.bw || 150, X0 = it.gap || 330;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.save(); ctx.strokeStyle = `rgba(${IV},0.4)`; ctx.lineWidth = 2; line(ctx, [[-760, 0], [760, 0]]); ctx.restore();
    [0, 1].forEach((j) => {
      const xr = (j - 0.5) * X0 * 2 - (j ? 0 : 0) - 90, p = E.outCubic(seg(age, tg + j * 0.6, tg + j * 0.6 + 0.9)), hh = rev[j] * sc * p;
      ctx.fillStyle = j ? 'rgba(208,101,91,0.75)' : `rgba(${IV},0.5)`; ctx.fillRect(xr - bw / 2, -hh, bw, hh);
      if (p > 0.4) say(ctx, (it.rl || [`${rev[0]}억 달러`, `${rev[1]}억 달러`])[j], xr, -hh - 24, { font: 'serif', size: 46, weight: 800, color: j ? RED : LIGHT });
      say(ctx, names[j], xr + 90, 56, { font: 'sans', size: 32, weight: 600, color: GRAY });
      if (j === 1 && p > 0.6) { ctx.save(); ctx.globalAlpha *= seg(p, 0.6, 1); say(ctx, '−16%', xr, -hh - 84, { font: 'sans', size: 40, weight: 800, color: RED }); ctx.restore(); }
      const q = E.outCubic(seg(age, trd + j * 0.5, trd + j * 0.5 + 0.9)), rh = rd[j] * sc * q, xd = xr + bw + 10;
      if (q > 0) { ctx.fillStyle = 'rgba(232,199,90,0.85)'; ctx.fillRect(xd - bw * 0.35, -rh, bw * 0.7, rh);
        if (q > 0.5) say(ctx, (it.dl || [`${rd[0]}억`, `${rd[1]}억`])[j], xd + (j ? 40 : 0), -rh - 20, { font: 'serif', size: 38, weight: 800, color: GOLD }); }
    });
    const tup = it.upAt != null ? tt(info, it.upAt, 1e9) : trd + 1.2, qq = seg(age, tup, tup + 0.6);
    if (qq > 0) { ctx.save(); ctx.globalAlpha *= qq; const xd = (0.5) * X0 * 2 - 90 + bw + 10; say(ctx, '+24%', xd, -rd[1] * sc - 78, { font: 'sans', size: 44, weight: 800, color: GOLD });
      ctx.restore(); }
    const lp = seg(age, tl, tl + 0.5);
    if (lp > 0) { ctx.save(); ctx.globalAlpha *= lp; say(ctx, '순손실', X0 - 90, -rev[1] * sc * 0.5, { font: 'serif', size: 50, weight: 800, color: '#fff3e8' }); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxnvb_bars = 0.01;

  // ================================================================ 매출(평평) ↔ 연구개발비(오름) 선그래프
  // (x,y) = 그래프 가운데. it: rev [값…] · rd [값…] (억 달러, 같은 해) · w h · ymax · go(cue|초) 매출 선 · rdAt(cue|초) 연구개발비 선 ·
  //   band [lo, hi, cue|초] 매출 띠 · xl [첫 글, 끝 글] · flag(cue|초) 끝에 깃발 · q(cue|초) 물음표 · ext(cue|초) 매출 선이 오른쪽 어둠으로 이어짐 · only 'rev'
  D.nxnvb_lines = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const rev = it.rev || [], rd = it.rd || [], w = it.w || 1300, h = it.h || 520, ym = it.ymax || 60, n = rev.length;
    const sx = (i) => -w / 2 + i / (n - 1) * w, sy = (v) => h / 2 - v / ym * h, t = info ? info.t : age;
    const tg = tt(info, it.go, 0.3), trd = tt(info, it.rdAt, 1e9), gp = E.inOutSine(seg(age, tg, tg + 1.8)), rp = E.inOutSine(seg(age, trd, trd + 1.8));
    const te = tt(info, it.ext, 1e9), ep = E.inOutSine(seg(age, te, te + 1.4));
    ctx.save(); ctx.globalAlpha *= a;
    ctx.save(); ctx.strokeStyle = `rgba(${IV},0.35)`; ctx.lineWidth = 1.5; line(ctx, [[-w / 2 - 20, h / 2], [w / 2 + 20 + ep * 260, h / 2]]); ctx.restore();
    if (it.band) { const bp = seg(age, tt(info, it.band[2], 0), tt(info, it.band[2], 0) + 0.8);
      if (bp > 0) { ctx.fillStyle = `rgba(${IV},${0.08 * bp})`; ctx.fillRect(-w / 2, sy(it.band[1]), w * gp, sy(it.band[0]) - sy(it.band[1]));
        ctx.save(); ctx.globalAlpha *= bp; ctx.strokeStyle = `rgba(${IV},0.3)`; ctx.setLineDash([8, 8]); line(ctx, [[-w / 2, sy(it.band[0])], [w / 2, sy(it.band[0])]]); line(ctx, [[-w / 2, sy(it.band[1])], [w / 2, sy(it.band[1])]]); ctx.restore(); } }
    const pl = (vals, p, col, wd) => {
      ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.shadowBlur = 12; ctx.shadowColor = col; ctx.lineJoin = 'round';
      paths(ctx, [vals.map((v, i) => [sx(i), sy(v)])], p); ctx.restore();
      vals.forEach((v, i) => { if (i / (n - 1) > p + 1e-6) return; ctx.fillStyle = col; ctx.beginPath(); ctx.arc(sx(i), sy(v), 6, 0, TAU); ctx.fill(); });
    };
    if (gp > 0) pl(rev, gp, IVORY, 4);
    if (ep > 0) { ctx.save(); ctx.strokeStyle = `rgba(${IV},0.7)`; ctx.lineWidth = 3; ctx.setLineDash([10, 10]); const v = rev[n - 1]; line(ctx, [[sx(n - 1), sy(v)], [sx(n - 1) + 260 * ep, sy(v)]]); ctx.restore(); }
    if (rp > 0 && rd.length) pl(rd, rp, GOLD, 4.5);
    (it.labels || []).forEach(([i, v, s, cue, col, dx, dy, size]) => { const p = seg(age, tt(info, cue, 0), tt(info, cue, 0) + 0.5); if (p <= 0) return;
      ctx.save(); ctx.globalAlpha *= p; say(ctx, s, sx(i) + (dx || 0), sy(v) + (dy || -26), { font: 'hand', size: size || 44, color: col === 'gold' ? GOLD : col === 'red' ? RED : LIGHT }); ctx.restore(); });
    (it.xl || []).forEach((s, j) => { if (!s) return; say(ctx, s, j ? w / 2 : -w / 2, h / 2 + 46, { font: 'sans', size: 30, weight: 600, color: GRAY }); });
    if (it.flag != null) {
      const fp = E.outBack(seg(age, tt(info, it.flag, 0), tt(info, it.flag, 0) + 0.6)); const fx = sx(n - 1) + 260 * ep, fy = sy(rev[n - 1]);
      if (fp > 0) { ctx.save(); ctx.translate(fx, fy); ctx.scale(1, fp); chalk(ctx, 1, 3); line(ctx, [[0, 0], [0, -110]]);
        ctx.fillStyle = `rgba(${GD},0.85)`; const wv = Math.sin(t * 4) * 6; ctx.beginPath(); ctx.moveTo(0, -110); ctx.quadraticCurveTo(30, -100 + wv, 62, -94); ctx.lineTo(0, -74); ctx.closePath(); ctx.fill(); ctx.restore(); }
    }
    if (it.q != null) { const qp = seg(age, tt(info, it.q, 0), tt(info, it.q, 0) + 0.7);
      if (qp > 0) { const fx = sx(n - 1) + 260 * ep + 20, fy = sy(rev[n - 1]) - 200; glow(ctx, fx, fy, 110, GD, 0.25 * qp); ctx.save(); ctx.globalAlpha *= qp; say(ctx, '?', fx, fy + 50, { font: 'serif', size: 170, weight: 800, color: GOLD }); ctx.restore(); } }
    ctx.restore();
  };
  X.SELF.nxnvb_lines = 0.01;

  // ================================================================ 불 켜 둔 빈 가게 (밤, 눈)
  // (x,y) = 바닥 가운데. it: light(cue|초) 불이 켜짐 · wait(cue|초) 문 앞 빈 발자국 자리 · snow true
  D.nxnvb_shop = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const dp = E.inOutSine(seg(age, 0, 1.6)), tl = tt(info, it.light, 0.8), lp = seg(age, tl, tl + 1.0), t = info ? info.t : age, tw = tt(info, it.wait, 1e9), wp = seg(age, tw, tw + 0.8);
    ctx.save(); ctx.globalAlpha *= a;
    if (lp > 0) { const g = ctx.createLinearGradient(0, -360, 0, 60); g.addColorStop(0, `rgba(255,214,140,${0.0})`); g.addColorStop(1, `rgba(255,214,140,${0.16 * lp})`);
      ctx.fillStyle = `rgba(255,210,130,${0.22 * lp})`; ctx.fillRect(-300, -340, 600, 340);
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-160, 0); ctx.lineTo(160, 0); ctx.lineTo(320, 170); ctx.lineTo(-320, 170); ctx.closePath(); ctx.fill();
      glow(ctx, 0, -180, 380, '255,210,130', 0.18 * lp); }
    ctx.save(); chalk(ctx, 0.95, 3.2);
    paths(ctx, [[[-700, 0], [700, 0]], [[-360, 0], [-360, -420], [360, -420], [360, 0]], [[-400, -420], [0, -560], [400, -420]], [[-300, -340], [300, -340], [300, -60], [-300, -60], [-300, -340]],
      [[-80, 0], [-80, -220], [80, -220], [80, 0]], [[-230, -470], [230, -470]]], dp);
    ctx.restore();
    if (dp > 0.7) { ctx.save(); ctx.globalAlpha *= seg(dp, 0.7, 1); say(ctx, 'OPEN', 0, -480, { font: 'sans', size: 40, weight: 800, color: lp > 0 ? GOLD : GRAY }); ctx.restore(); }
    if (lp > 0) for (let i = 0; i < 3; i++) { const lx = -200 + i * 200; ctx.save(); chalk(ctx, 0.9 * lp, 2, GD); line(ctx, [[lx, -340], [lx, -300]]); ctx.restore(); glow(ctx, lx, -290, 40, '255,220,150', 0.6 * lp); }
    if (wp > 0) { ctx.save(); ctx.globalAlpha *= wp; ctx.strokeStyle = `rgba(${IV},0.5)`; ctx.setLineDash([6, 8]); ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(0, 70, 90, 20, 0, 0, TAU); ctx.stroke(); ctx.restore(); }
    if (it.snow !== false) for (let i = 0; i < 90; i++) { const x = (hash(i, 1) - 0.5) * 1800, sp = 30 + hash(i, 2) * 40, y = ((hash(i, 3) * 900 + t * sp) % 900) - 640, sw = Math.sin(t + i) * 10;
      ctx.fillStyle = `rgba(240,240,245,${0.35 + 0.4 * hash(i, 4)})`; ctx.beginPath(); ctx.arc(x + sw, y, 1.5 + hash(i, 5) * 2, 0, TAU); ctx.fill(); }
    ctx.restore();
  };
  X.SELF.nxnvb_shop = 0.01;

  // ================================================================ 휴대폰 → 되돌아 나오는 화살표 → 빈 땅의 간판 '0달러 시장' → 로봇 팔
  // (x,y) 기준(화면 가운데). it: back(cue|초) 화살표가 되돌아 나옴 · kick(cue|초) 해마다 상자가 솟았다 밀려남 · sign(cue|초) 간판 · robot(cue|초) 로봇 팔
  D.nxnvb_zero = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const t = info ? info.t : age, tb = tt(info, it.back, 1e9), tk = tt(info, it.kick, 1e9), ts = tt(info, it.sign, 1e9), tr = tt(info, it.robot, 1e9);
    const px = it.phone ? it.phone[0] : -620, py = it.phone ? it.phone[1] : 0;
    ctx.save(); ctx.globalAlpha *= a;
    const dp = seg(age, 0, 1.0);                                                // 휴대폰
    ctx.save(); chalk(ctx, 0.95, 3); paths(ctx, [[[px - 80, py - 150], [px + 80, py - 150], [px + 80, py + 150], [px - 80, py + 150], [px - 80, py - 150]], [[px - 20, py + 128], [px + 20, py + 128]]], dp); ctx.restore();
    if (dp > 0.5) { ctx.save(); ctx.globalAlpha *= seg(dp, 0.5, 1); ctx.strokeStyle = GOLD; ctx.lineWidth = 2; ctx.strokeRect(px - 30, py - 40, 60, 60); say(ctx, 'Tegra', px, py + 70, { font: 'sans', size: 24, weight: 700, color: GRAY }); ctx.restore(); }
    const bp = E.inOutCubic(seg(age, tb, tb + 1.0));                            // 들어갔다가 되돌아 나오는 화살표
    if (bp > 0) { ctx.save(); chalk(ctx, 0.95, 4, RD); const go = Math.min(1, bp * 2), back = Math.max(0, bp * 2 - 1);
      paths(ctx, [[[px - 300, py - 40], [px - 100, py - 40]]], go);
      if (back > 0) { paths(ctx, [[[px - 100, py + 40], [px - 300, py + 40]]], back); if (back >= 1) line(ctx, [[px - 280, py + 22], [px - 300, py + 40], [px - 280, py + 58]]); }
      ctx.restore(); }
    const kk = Math.max(0, age - tk), kp = it.kper || 1.0;                       // 해마다: 상자가 하나씩 솟아 늘어서고 → '1년 뒤' 모두 밀려 나감
    if (age >= tk) {
      const o = E.inCubic(seg(kk, 3 * kp + 0.9, 3 * kp + 1.6)), [kx, ky] = it.kickAt || [0, 170];
      for (let j = 0; j < 3; j++) {
        const u = E.outBack(seg(kk, j * kp, j * kp + 0.5)); if (u <= 0 || o >= 1) continue;
        ctx.save(); ctx.globalAlpha *= (1 - o) * Math.min(1, u); ctx.translate(kx + (j - 1) * 230 + o * 520, ky - u * 140 + o * 90); ctx.rotate(o * (0.5 + j * 0.2));
        chalk(ctx, 0.95, 3, GD); rect(ctx, -90, -90, 180, 180); say(ctx, ['신제품', '대성공', '큰 관심'][j], 0, 14, { font: 'hand', size: 42, color: GOLD }); ctx.restore();
      }
      const rl = seg(kk, 3 * kp + 0.3, 3 * kp + 0.8) * (1 - seg(kk, 3 * kp + 2.2, 3 * kp + 2.8));
      if (rl > 0) { ctx.save(); ctx.globalAlpha *= rl; say(ctx, '1년 뒤 밀려남', kx, ky + 30, { font: 'hand', size: 56, color: RED }); ctx.restore(); }
    }
    const sp = E.inOutSine(seg(age, ts, ts + 1.2));                              // 빈 땅 + 간판
    if (sp > 0) { const gx = it.land ? it.land[0] : 120, gy = it.land ? it.land[1] : 200;
      ctx.save(); chalk(ctx, 0.9, 3); paths(ctx, [[[gx - 380, gy], [gx + 380, gy]]], sp);
      ctx.globalAlpha *= seg(sp, 0.3, 1); line(ctx, [[gx, gy], [gx, gy - 220]]); ctx.fillStyle = 'rgba(232,199,90,0.12)'; ctx.fillRect(gx - 170, gy - 330, 340, 110); ctx.strokeStyle = GOLD; ctx.strokeRect(gx - 170, gy - 330, 340, 110);
      say(ctx, '0달러 시장', gx, gy - 258, { font: 'serif', size: 56, weight: 800, color: GOLD }); ctx.restore();
      for (let i = 0; i < 12; i++) { const wx = gx - 340 + i * 60 + Math.sin(t * 0.8 + i) * 4; ctx.strokeStyle = `rgba(${IV},${0.25 * sp})`; ctx.lineWidth = 1.5; line(ctx, [[wx, gy], [wx + 6, gy - 16]]); }
    }
    const rp = seg(age, tr, tr + 1.4);                                            // 로봇 팔
    if (rp > 0) { const rx = it.robotAt ? it.robotAt[0] : 620, ry = it.robotAt ? it.robotAt[1] : 200, sw = Math.sin(t * 1.2) * 0.25;
      ctx.save(); chalk(ctx, 0.95, 4); ctx.translate(rx, ry); ctx.scale(it.rsc || 1.4, it.rsc || 1.4);
      paths(ctx, [[[-90, 0], [90, 0]], [[-50, 0], [-50, -40], [50, -40], [50, 0]]], rp);
      if (rp > 0.4) { const e1 = -1.9 + sw, e2 = 1.2 - sw * 1.5, L1 = 170, L2 = 140; const j1 = [Math.cos(e1) * L1, -40 + Math.sin(e1) * L1], j2 = [j1[0] + Math.cos(e1 + e2) * L2, j1[1] + Math.sin(e1 + e2) * L2];
        ctx.globalAlpha *= seg(rp, 0.4, 1); line(ctx, [[0, -40], j1, j2]); ctx.beginPath(); ctx.arc(0, -40, 12, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(j1[0], j1[1], 10, 0, TAU); ctx.stroke();
        const ga = e1 + e2; line(ctx, [j2, [j2[0] + Math.cos(ga + 0.5) * 34, j2[1] + Math.sin(ga + 0.5) * 34]]); line(ctx, [j2, [j2[0] + Math.cos(ga - 0.5) * 34, j2[1] + Math.sin(ga - 0.5) * 34]]);
        glow(ctx, j2[0], j2[1], 40, GD, 0.35); }
      ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxnvb_zero = 0.01;

  // ================================================================ 실제 문서 한 쪽 (보는 곳이 옮겨 감 + 형광펜)
  // it: img · w h 틀 크기 · v0 [fx, fy, zoom] 처음 보는 곳(그림 안 비율) · view [[cue|초, fx, fy, zoom, 길이]…] · kb 천천히 다가감(기본 3%) ·
  //     hl [[u0, v0, u1, v1, cue|초, 'gold'|'red', 긋는 시간]] (그림 안 비율) · grade · feather · fin
  const bufs = new WeakMap();
  D.nxnvb_doc = (ctx, it, k, age, info) => {
    const img = X.imgs[it.img]; if (!img) return;
    const w = it.w || 1100, h = it.h || 700, a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    let [fx, fy, z] = it.v0 || [0.5, 0.5, 1];
    (it.view || []).forEach(([cue, x2, y2, z2, d]) => { const t0 = tt(info, cue, 0), p = E.inOutCubic(seg(age, t0, t0 + (d || 1.4))); fx = M.lerp(fx, x2, p); fy = M.lerp(fy, y2, p); z = M.lerp(z, z2, p); });
    z *= 1 + (it.kb == null ? 0.03 : it.kb) * E.inOutSine(seg(age, 0, 12));
    let cv = bufs.get(it);
    if (!cv || cv.width !== Math.round(w) || cv.height !== Math.round(h)) { cv = document.createElement('canvas'); cv.width = Math.round(w); cv.height = Math.round(h); bufs.set(it, cv); }
    const c = cv.getContext('2d');
    c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; c.clearRect(0, 0, w, h); c.translate(w / 2, h / 2);
    // 보는 곳: 그림 폭을 틀에 맞춘 뒤(cover 아님, 폭 기준) zoom 배 · (fx, fy) 가 틀 가운데
    const s0 = w / img.width * z, dw = img.width * s0, dh = img.height * s0;
    let ox = -fx * dw, oy = -fy * dh;
    ox = Math.min(-w / 2, Math.max(w / 2 - dw, ox)); if (dh > h) oy = Math.min(-h / 2, Math.max(h / 2 - dh, oy)); else oy = -dh / 2;
    c.filter = it.grade || 'sepia(0.3) saturate(0.55) brightness(0.72) contrast(1.15)';
    c.drawImage(img, ox, oy, dw, dh); c.filter = 'none';
    (it.hl || []).forEach(([u0, v0, u1, v1, cue, col, du]) => {
      const t0 = tt(info, cue, 1), p = E.inOutSine(seg(age, t0, t0 + (du || 0.8))); if (p <= 0) return;
      const x0 = ox + u0 * dw, x1 = ox + u1 * dw, y0 = oy + v0 * dh, y1 = oy + v1 * dh, xe = M.lerp(x0, x1, p), rgb = col === 'red' ? RD : GD;
      c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = col === 'red' ? 'rgba(236,150,140,0.95)' : 'rgba(246,214,120,0.95)'; c.fillRect(x0, y0, xe - x0, y1 - y0); c.restore();
      c.save(); c.fillStyle = `rgba(${rgb},0.14)`; c.fillRect(x0, y0, xe - x0, y1 - y0); c.strokeStyle = `rgba(${rgb},0.95)`; c.lineWidth = 3; c.shadowBlur = 12; c.shadowColor = `rgba(${rgb},0.9)`;
      c.beginPath(); c.moveTo(x0, y1 + 3); c.lineTo(xe, y1 + 3); c.stroke(); c.restore();
    });
    const fe = it.feather == null ? 0.1 : it.feather;
    c.globalCompositeOperation = 'destination-out';
    [[-w / 2, 0, -w / 2 + w * fe, 0, -w / 2, -h / 2, w * fe, h], [w / 2, 0, w / 2 - w * fe, 0, w / 2 - w * fe, -h / 2, w * fe, h],
     [0, -h / 2, 0, -h / 2 + h * fe, -w / 2, -h / 2, w, h * fe], [0, h / 2, 0, h / 2 - h * fe, -w / 2, h / 2 - h * fe, w, h * fe]].forEach((q) => {
      const g = c.createLinearGradient(q[0], q[1], q[2], q[3]); g.addColorStop(0, 'rgba(0,0,0,1)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(q[4], q[5], q[6], q[7]);
    });
    c.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.globalAlpha *= a; ctx.rotate(it.rot || 0); ctx.drawImage(cv, -w / 2, -h / 2, w, h); ctx.restore();
  };
  X.SELF.nxnvb_doc = 0.01;

  // ================================================================ 검은 판 (아래 그림을 덮음, 가장자리 흐림) — (x,y) 가운데 · w h · a · fin
  D.nxnvb_plate = (ctx, it, k, age, info) => {
    const w = it.w || 800, h = it.h || 300, a = (it.a == null ? 0.96 : it.a) * fade(age, it), f = it.feather || 40;
    if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = it.fill || '#0d0e11'; ctx.filter = `blur(${f / 2}px)`; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.filter = 'none'; ctx.restore();
  };
  X.SELF.nxnvb_plate = 0.01;

  // ================================================================ 인용 카드 (영어 원문이 쳐지고 한국어 · 출처)
  // (x,y) 가운데. it: en [줄…] 영어 · ko [줄…] 한국어 · src 출처 · w · ens kos 글 크기 · tin(cue|초) 영어가 쳐지기 시작 · cps · ko_at(cue|초) · align
  D.nxnvb_quote = (ctx, it, k, age, info) => {
    const a = fade(age, it) * outA(age, info, it); if (a <= 0) return;
    const en = it.en || [], ko = it.ko || [], ens = it.ens || 40, kos = it.kos || 58, w = it.w || 1100, al = it.align || 'center';
    const tty = tt(info, it.tin, 0.2), cps = it.cps || 34, tko = tt(info, it.ko_at, tty + 0.6);
    const hh = en.length * ens * 1.4 + ko.length * kos * 1.3 + (it.src ? 70 : 0) + 30, x0 = al === 'left' ? -w / 2 : 0;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.save(); ctx.strokeStyle = `rgba(${GD},0.7)`; ctx.lineWidth = 3; line(ctx, [[-w / 2 - 30, -hh / 2], [-w / 2 - 30, hh / 2]]); ctx.restore();
    let y = -hh / 2 + ens, left = Math.max(0, (age - tty) * cps);
    en.forEach((s) => { const show = s.slice(0, Math.floor(left)); left -= s.length; if (show) say(ctx, show, x0, y, { font: 'serif', size: ens, weight: 500, color: '#c9c2b0', align: al }); y += ens * 1.4; });
    y += 14;
    const kp = seg(age, tko, tko + 0.6);
    ko.forEach((s) => { y += kos * 0.25; if (kp > 0) say(ctx, s, x0, y + kos * 0.6, { font: 'serif', size: kos, weight: 800, color: LIGHT, alpha: kp, align: al }); y += kos * 1.05; });
    if (it.src) say(ctx, it.src, al === 'left' ? -w / 2 : 0, y + 58, { font: 'hand', size: 40, color: GRAY, alpha: kp, align: al });
    ctx.restore();
  };
  X.SELF.nxnvb_quote = 0.01;
})();
