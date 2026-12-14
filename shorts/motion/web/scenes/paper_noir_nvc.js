// 엔비디아 편 화면 담당 c 전용 조각: 이름은 반드시 nxnvc_ 로 시작 (eps/_nv_vis_c.py 에서 I("nxnvc_이름", …)).
// 5장 고양이와 그래픽카드 두 장 · 6장 코인과 바닥. 공통 조각은 paper_noir.js · 오픈AI 편 조각(paper_noir_g*.js · _h*.js)도 이름 그대로 불러 씀.
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초). 번쩍임 없음 — 빛은 천천히 번짐.
//   nxnvc_cat    흐릿한 영상 프레임들이 신경망으로 흘러들고, 빛 알갱이가 고양이 얼굴 윤곽으로 모임 (k77)
//   nxnvc_neuron 분필 신경세포 → 곱셈(×)과 덧셈(+)의 계산 단위로 바뀜 (k78)
//   nxnvc_cpus   CPU 2,000개 격자가 물결처럼 깔림 (k78)
//   nxnvc_bal    그 격자가 저울 왼쪽 접시로 쏟아지고, 오른쪽에 GPU 12개가 내려앉아 수평 (k79)
//   nxnvc_pix    3장의 점 그림(모나리자, 같은 그림 색)이 한꺼번에 켜짐 → 같은 점이 곱셈 칸으로 바뀌어 동시에 계산 (k80)
//   nxnvc_split  카드 한 장에 다 안 들어가는 신경망 → 반으로 갈라 두 장에, 한쪽은 색 · 한쪽은 모양 (k82)
//   nxnvc_tiles  작은 사진 칸이 끝없이 늘어나는 사진 벽 (k200)
//   nxnvc_bars   틀린 비율 두 기둥 (낮을수록 좋음) + 1위 리본 (k83)
//   nxnvc_fit    퍼즐 조각(데이터 + 모델)이 GPU 홈에 꼭 맞고, 빛 줄기가 빠르게 흐름 (k84)
//   nxnvc_door   게임 카드 두 장이 문짝이 되어 열리고, 길이 그 문으로 꺾임 (k85)
//   nxnvc_stack  칩 · 회로판 · 시스템 · 소프트웨어 층이 차례로 새로 쌓임 (k86)
//   nxnvc_dgx    상자에 GPU 8장이 끼워지고, 서버 250대가 그 상자로 빨려 듦 (k87)
//   nxnvc_walk   상자를 안고 걷는 분필 사람 (k89)
//   nxnvc_road   밤길 위 빛나는 칩, 앞길이 안개 속에서 휘어짐 (k91)
//   nxnvc_shelf  매장 선반의 그래픽카드 상자가 날개를 달고 날아감 (k92)
//   nxnvc_rig    채굴 선반: 팬이 돌고 문제를 풀면 동전이 떨어짐 · stop 에 얼어붙음 · off 에 불이 한꺼번에 꺼짐 (k93 · k94 · k102)
//   nxnvc_line   실제 주가 선 (나스닥 일별 종가) · 골짜기 땅 · 표시 (k95 · k103 · k104 · k109)
//   nxnvc_tear   계약서가 둘로 찢어져 떨어짐 (k100)
//   nxnvc_boxes  창고에 팔리지 않은 상자가 쌓임 (k101)
//   nxnvc_link   GPU 두 개: 더 빠른 칩 · 큰 메모리 · 굵어지는 연결 (k105)
//   nxnvc_mesh   수천 개의 GPU 점이 빛나는 선으로 이어져 한 몸처럼 맥박 (k107)
//   nxnvc_die    칩 다이 속 금빛 텐서코어 칸 → 확대하면 켜고 끄는 스위치 (k108)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', RED = '#d0655b', LIGHT = '#f3efe6', GRAY = '#a7a296', TEAL = '#7fb3c8';
  const CH = 'rgba(239,232,216,0.92)';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const chalk = (ctx, col, w, blur) => { ctx.strokeStyle = col || CH; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = blur == null ? 9 : blur; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const glow = (ctx, x, y, r, a, rgb) => {
    if (a <= 0 || r <= 0) return;
    const c = rgb || '255,226,160', g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${c},${a})`); g.addColorStop(1, `rgba(${c},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const plen = (ps) => { let l = 0; for (let i = 1; i < ps.length; i++) l += Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]); return l; };
  function paths(ctx, list, p) {                                         // 여러 꺾은선을 길이 따라 p(0~1) 만큼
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
  function sample(list, n) {                                              // 꺾은선들 위에 고르게 n 점
    const tot = list.reduce((a, ps) => a + plen(ps), 0), out = [];
    for (let i = 0; i < n; i++) {
      let d = (i + 0.5) / n * tot;
      for (const ps of list) {
        const L = plen(ps); if (d > L) { d -= L; continue; }
        for (let j = 1; j < ps.length; j++) {
          const l = Math.hypot(ps[j][0] - ps[j - 1][0], ps[j][1] - ps[j - 1][1]);
          if (d <= l) { const u = d / Math.max(1e-6, l); out.push([M.lerp(ps[j - 1][0], ps[j][0], u), M.lerp(ps[j - 1][1], ps[j][1], u)]); break; }
          d -= l;
        }
        break;
      }
    }
    return out;
  }
  const txt = (ctx, s, x, y, o) => X.text(ctx, s, x, y, Object.assign({ font: 'hand', size: 40, color: LIGHT }, o || {}));
  const cache = {};
  // 분필 그래픽카드 (가운데 기준 w×h): 테두리 · 팬 두 개(spin 각도) · 아래 금빛 단자 · lit 0~1 금빛
  function gcard(ctx, w, h, o) {
    o = o || {}; const lit = o.lit || 0, a = o.a == null ? 1 : o.a;
    ctx.save(); ctx.globalAlpha *= a;
    ctx.fillStyle = `rgba(16,18,22,${0.85})`; ctx.fillRect(-w / 2, -h / 2, w, h);
    if (lit > 0) { ctx.fillStyle = `rgba(232,199,90,${0.16 * lit})`; ctx.fillRect(-w / 2, -h / 2, w, h); }
    chalk(ctx, lit > 0.5 ? GOLD : CH, o.lw || Math.max(1.6, h * 0.05), lit > 0 ? 6 + 10 * lit : 6);
    if (lit > 0) ctx.shadowColor = 'rgba(255,212,130,0.8)';
    ctx.strokeRect(-w / 2, -h / 2, w, h);
    const r = Math.min(h * 0.34, w * 0.16);
    [-w * 0.24, w * 0.18].forEach((fx) => {
      ctx.beginPath(); ctx.arc(fx, -h * 0.04, r, 0, TAU); ctx.stroke();
      if (r > 5) for (let b = 0; b < 3; b++) { const an = (o.spin || 0) + b * TAU / 3; ctx.beginPath(); ctx.moveTo(fx, -h * 0.04); ctx.lineTo(fx + Math.cos(an) * r * 0.85, -h * 0.04 + Math.sin(an) * r * 0.85); ctx.stroke(); }
    });
    ctx.shadowBlur = 0; ctx.fillStyle = `rgba(232,199,90,${0.55 + 0.4 * lit})`; ctx.fillRect(-w * 0.3, h / 2, w * 0.42, Math.max(2, h * 0.08));
    ctx.restore();
  }
  // 분필 칩 (가운데 기준 s 크기 정사각): 핀 · 안쪽 네모 · lit
  function chip(ctx, s, o) {
    o = o || {}; const lit = o.lit || 0;
    ctx.save(); ctx.fillStyle = 'rgba(14,16,20,0.9)'; ctx.fillRect(-s / 2, -s / 2, s, s);
    if (lit > 0) { ctx.fillStyle = `rgba(232,199,90,${0.2 * lit})`; ctx.fillRect(-s / 2, -s / 2, s, s); }
    chalk(ctx, lit > 0.5 ? GOLD : CH, Math.max(1.5, s * 0.03), 6 + 12 * lit); if (lit > 0) ctx.shadowColor = 'rgba(255,212,130,0.85)';
    ctx.strokeRect(-s / 2, -s / 2, s, s); ctx.strokeRect(-s * 0.3, -s * 0.3, s * 0.6, s * 0.6);
    const n = 5; ctx.lineWidth = Math.max(1.2, s * 0.022);
    for (let i = 0; i < n; i++) { const u = -s / 2 + s * (i + 0.5) / n;
      ctx.beginPath(); ctx.moveTo(u, -s / 2); ctx.lineTo(u, -s / 2 - s * 0.1); ctx.moveTo(u, s / 2); ctx.lineTo(u, s / 2 + s * 0.1);
      ctx.moveTo(-s / 2, u); ctx.lineTo(-s / 2 - s * 0.1, u); ctx.moveTo(s / 2, u); ctx.lineTo(s / 2 + s * 0.1, u); ctx.stroke(); }
    if (o.label) { ctx.shadowBlur = 0; txt(ctx, o.label, 0, s * 0.1, { font: 'sans', weight: 800, size: s * 0.2, color: lit > 0.5 ? GOLD : IVORY }); }
    ctx.restore();
  }
  // 작은 분필 동전 (r): 테두리 · 안쪽 고리 · ₿ 대신 가운데 금빛 마름모
  function coin(ctx, r, a, edge) {
    ctx.save(); ctx.globalAlpha *= a == null ? 1 : a;
    ctx.fillStyle = 'rgba(232,199,90,0.9)'; ctx.beginPath(); ctx.ellipse(0, 0, r * (edge == null ? 1 : edge), r, 0, 0, TAU); ctx.fill();
    ctx.strokeStyle = 'rgba(120,90,30,0.9)'; ctx.lineWidth = Math.max(1, r * 0.14); ctx.beginPath(); ctx.ellipse(0, 0, r * 0.66 * (edge == null ? 1 : edge), r * 0.66, 0, 0, TAU); ctx.stroke();
    ctx.restore();
  }

  // ================================================================ k77 고양이: 영상 프레임 → 신경망 → 고양이 얼굴
  // it (절대 좌표, 조각은 x=0 y=0): fx0 프레임이 들어오는 왼쪽 x · inp [x,y] 신경망 입구 · cat [cx, cy, R] · strip(cue|초) 프레임 흐름 시작
  //     form(cue|초) 알갱이가 고양이로 모임 · fdur · n 알갱이 수
  const CAT = (() => {
    const head = [[-0.95, 0.15], [-0.86, -0.45], [-0.78, -1.05], [-0.4, -0.62], [0, -0.68], [0.4, -0.62], [0.78, -1.05], [0.86, -0.45], [0.95, 0.15],
      [0.72, 0.6], [0.32, 0.84], [0, 0.88], [-0.32, 0.84], [-0.72, 0.6], [-0.95, 0.15]];
    const eye = (s) => [[s * 0.56, -0.12], [s * 0.38, -0.26], [s * 0.18, -0.12], [s * 0.38, -0.01], [s * 0.56, -0.12]];
    const out = [head, eye(-1), eye(1), [[-0.38, -0.22], [-0.38, -0.05]], [[0.38, -0.22], [0.38, -0.05]],
      [[-0.09, 0.18], [0.09, 0.18], [0, 0.29], [-0.09, 0.18]], [[0, 0.29], [-0.13, 0.42]], [[0, 0.29], [0.13, 0.42]]];
    [[0.3, 0.18], [0.36, 0.4], [0.42, 0.62]].forEach(([y0, y1], i) => { out.push([[-0.24, y0 + 0.02], [-1.22, y1 - 0.24 + i * 0.03]]); out.push([[0.24, y0 + 0.02], [1.22, y1 - 0.24 + i * 0.03]]); });
    return out;
  })();
  D.nxnvc_cat = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ts = tt(info, it.strip, 0), tf = tt(info, it.form, 3), fd = it.fdur || 2.4;
    const [cx, cy, R] = it.cat || [1480, 420, 220], inp = it.inp || [760, 420], fx0 = it.fx0 == null ? 60 : it.fx0;
    const ap = E.outCubic(seg(age, 0, 0.8));
    ctx.save(); ctx.globalAlpha *= ap;
    // 흐릿한 영상 프레임들 (필름 띠처럼 줄지어 신경망 입구로 흘러감)
    const nF = 6, gap = 235, fw = 190, fh = 122, sp = 80, span = inp[0] - fx0;
    for (let i = 0; i < nF + 1; i++) {
      const raw = (age - ts) * sp + i * gap; if (raw < 0) continue;
      const u = (raw % (span + gap)) / span; if (u > 1) continue;
      const x = fx0 + u * span, y = inp[1] + Math.sin(i * 1.7 + t * 0.6) * 14, f = 1 - seg(u, 0.72, 1), sc = M.lerp(1, 0.25, seg(u, 0.7, 1));
      if (f <= 0) continue;
      ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.globalAlpha *= f * Math.min(1, raw / 60);
      ctx.fillStyle = 'rgba(10,11,14,0.95)'; ctx.fillRect(-fw / 2 - 10, -fh / 2 - 16, fw + 20, fh + 32);
      ctx.fillStyle = 'rgba(239,232,216,0.35)'; for (let q = 0; q < 9; q++) { ctx.fillRect(-fw / 2 + q * 22, -fh / 2 - 12, 9, 6); ctx.fillRect(-fw / 2 + q * 23, fh / 2 + 6, 9, 6); }
      ctx.save(); ctx.beginPath(); ctx.rect(-fw / 2, -fh / 2, fw, fh); ctx.clip();
      const rr = M.rng(31 + ((Math.floor(raw / (span + gap)) * 7 + i) % 13)), bg = ctx.createLinearGradient(0, -fh / 2, 0, fh / 2);
      bg.addColorStop(0, `rgba(${60 + rr() * 50},${60 + rr() * 40},${70 + rr() * 50},1)`); bg.addColorStop(1, `rgba(${30 + rr() * 30},${28 + rr() * 30},${26 + rr() * 30},1)`);
      ctx.fillStyle = bg; ctx.fillRect(-fw / 2, -fh / 2, fw, fh);
      ctx.filter = 'blur(6px)';
      for (let b = 0; b < 3; b++) { const bx = (rr() - 0.5) * fw * 0.8 + Math.sin(t * 1.3 + b) * 6, by = (rr() - 0.3) * fh * 0.6, br = 14 + rr() * 26;
        ctx.fillStyle = `rgba(${150 + rr() * 90},${130 + rr() * 80},${100 + rr() * 80},0.85)`; ctx.beginPath(); ctx.ellipse(bx, by, br * 1.3, br, 0, 0, TAU); ctx.fill(); }
      ctx.filter = 'none'; ctx.restore();
      chalk(ctx, 'rgba(239,232,216,0.5)', 2, 0); ctx.strokeRect(-fw / 2, -fh / 2, fw, fh);
      ctx.restore();
    }
    // 빛 알갱이: 고양이 자리 둘레에 흩어진 잡음 → form 에 윤곽으로 모임
    const n = it.n || 300, key = `cat${n}`, P = cache[key] || (cache[key] = (() => {
      const tg = sample(CAT, n), r = M.rng(77);
      return tg.map((q) => ({ tx: q[0], ty: q[1], nx: (r() - 0.5) * 2.8, ny: (r() - 0.5) * 2.3, ph: r() * TAU, d: r() * 0.5 }));
    })());
    const pin = seg(age, ts + 1.0, ts + 2.5);
    if (pin > 0) {
      ctx.shadowBlur = 0;
      P.forEach((p) => {
        const u = E.inOutCubic(seg(age, tf + p.d * fd * 0.5, tf + p.d * fd * 0.5 + fd * 0.6));
        const jx = Math.sin(t * 1.1 + p.ph) * 0.06 * (1 - u), jy = Math.cos(t * 0.9 + p.ph) * 0.06 * (1 - u);
        const x = cx + R * M.lerp(p.nx + jx, p.tx, u), y = cy + R * M.lerp(p.ny + jy, p.ty, u);
        const tw = 0.6 + 0.4 * Math.sin(t * 3 + p.ph);
        ctx.fillStyle = u > 0.5 ? `rgba(255,222,150,${(0.55 + 0.45 * tw) * pin})` : `rgba(220,226,232,${(0.25 + 0.3 * tw) * pin})`;
        ctx.beginPath(); ctx.arc(x, y, 2.2 + 1.6 * u, 0, TAU); ctx.fill();
      });
      const lp = seg(age, tf + fd * 0.8, tf + fd * 1.4);                 // 모인 뒤 윤곽선이 옅게 이어짐
      if (lp > 0) {
        ctx.save(); ctx.translate(cx, cy); chalk(ctx, `rgba(232,199,90,${0.55 * lp})`, 2.2 / 1, 14); ctx.shadowColor = 'rgba(255,212,130,0.8)';
        paths(ctx, CAT.map((ps) => ps.map(([a, b]) => [a * R, b * R])), lp); ctx.restore();
        glow(ctx, cx, cy, R * 1.5, 0.12 * lp);
      }
    }
    ctx.restore();
  };
  X.SELF.nxnvc_cat = 0.01;

  // ================================================================ k78 신경세포 → 곱셈과 덧셈
  // it: (크기는 엔진의 s 배율) · draw 그려지는 시간 · morph(cue|초) 계산 단위로 바뀜 · mul(cue) 곱셈(×) 금빛 · add(cue) 덧셈(+) 금빛
  const NEU = (() => {
    const den = [[[-46, -10], [-120, -60], [-190, -150]], [[-120, -60], [-170, -40]], [[-190, -150], [-250, -170]], [[-190, -150], [-210, -220]],
      [[-40, 20], [-130, 70], [-210, 150]], [[-130, 70], [-200, 60]], [[-210, 150], [-260, 140]], [[-210, 150], [-230, 210]],
      [[-20, -42], [-40, -130], [-20, -200]], [[-40, -130], [-90, -170]], [[-14, 44], [-30, 130], [-10, 200]], [[-30, 130], [-80, 175]]];
    const axon = [[[46, 0], [330, 0]]], term = [[[330, 0], [390, -50]], [[330, 0], [400, 0]], [[330, 0], [390, 50]]];
    return { den, axon, term };
  })();
  D.nxnvc_neuron = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, s = 1, dp = E.inOutSine(seg(age, 0, it.draw || 1.6));
    const tm = tt(info, it.morph, 99), m = E.inOutCubic(seg(age, tm, tm + 1.2)), tmu = tt(info, it.mul, 99), tad = tt(info, it.add, 99);
    const pmu = seg(age, tmu, tmu + 0.6), pad = seg(age, tad, tad + 0.6);
    ctx.save(); ctx.scale(s, s);
    // 생물 신경세포 (분필)
    ctx.save(); ctx.globalAlpha *= 1 - 0.8 * m; chalk(ctx, CH, 4);
    ctx.beginPath(); ctx.arc(0, 0, 46 * Math.min(1, dp * 3), 0, TAU); ctx.stroke();
    ctx.fillStyle = 'rgba(239,232,216,0.1)'; ctx.fill();
    paths(ctx, NEU.den, seg(dp, 0.1, 0.7)); paths(ctx, NEU.axon, seg(dp, 0.5, 0.9)); paths(ctx, NEU.term, seg(dp, 0.85, 1));
    for (let i = 0; i < 5; i++) { const x = 80 + i * 52, f = seg(dp, 0.55 + i * 0.06, 0.62 + i * 0.06); if (f <= 0) continue; ctx.beginPath(); ctx.ellipse(x + 18, 0, 20 * f, 9, 0, 0, TAU); ctx.stroke(); }
    ctx.restore();
    // 계산 단위: 입력 넷 × 무게 → Σ → 출력
    if (m > 0) {
      const ins = [[-300, -170], [-330, -60], [-330, 60], [-300, 170]];
      ctx.save(); ctx.globalAlpha *= m; chalk(ctx, CH, 3.5);
      ins.forEach(([x, y], i) => {
        const an = Math.atan2(y, x), ex = 52 * Math.cos(an), ey = 52 * Math.sin(an);
        ctx.beginPath(); ctx.moveTo(x + 22 * Math.cos(an + Math.PI), y + 22 * Math.sin(an + Math.PI)); ctx.lineTo(ex, ey); ctx.stroke();
        ctx.beginPath(); ctx.arc(x, y, 22, 0, TAU); ctx.stroke();
        const mx = (x + ex) / 2, my = (y + ey) / 2, on = seg(pmu, i * 0.12, i * 0.12 + 0.4);
        ctx.save(); ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(8,9,12,0.92)'; ctx.fillRect(mx - 30, my - 24, 60, 44);
        chalk(ctx, on > 0 ? GOLD : 'rgba(239,232,216,0.7)', 2.4, on > 0 ? 14 : 4); if (on > 0) ctx.shadowColor = 'rgba(255,212,130,0.85)'; ctx.strokeRect(mx - 30, my - 24, 60, 44);
        ctx.shadowBlur = 0; txt(ctx, '×', mx, my + 13, { font: 'sans', weight: 800, size: 40, color: on > 0 ? GOLD : IVORY }); ctx.restore();
        if (pmu >= 1 && pad > 0 && pad < 1) { const u = pad, px = M.lerp(x + 22, 0, u), py = M.lerp(y, 0, u); glow(ctx, px, py, 18, 0.9); }
      });
      ctx.beginPath(); ctx.moveTo(52, 0); ctx.lineTo(300, 0); ctx.stroke(); ctx.beginPath(); ctx.moveTo(280, -16); ctx.lineTo(300, 0); ctx.lineTo(280, 16); ctx.stroke();
      chalk(ctx, pad > 0 ? GOLD : CH, 4.5, pad > 0 ? 18 : 8); if (pad > 0) ctx.shadowColor = 'rgba(255,212,130,0.85)';
      ctx.fillStyle = 'rgba(10,11,14,0.95)'; ctx.beginPath(); ctx.arc(0, 0, 52, 0, TAU); ctx.fill(); ctx.stroke();
      ctx.shadowBlur = 0; txt(ctx, '+', 0, 20, { font: 'sans', weight: 800, size: 64, color: pad > 0 ? GOLD : IVORY });
      if (pad > 0) glow(ctx, 0, 0, 90, 0.25 * pad * (0.8 + 0.2 * Math.sin(t * 4)));
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnvc_neuron = 0.01;

  // ================================================================ k78 CPU 격자 · k79 저울
  function cpuCell(ctx, x, y, s, a, t, i, dim) {
    ctx.globalAlpha = a; ctx.fillStyle = 'rgba(22,24,30,0.95)'; ctx.fillRect(x - s / 2, y - s / 2, s, s);
    ctx.strokeStyle = `rgba(239,232,216,${0.62 * (1 - 0.5 * (dim || 0))})`; ctx.lineWidth = 1.2; ctx.strokeRect(x - s / 2, y - s / 2, s, s);
    const on = 0.3 + 0.7 * Math.max(0, Math.sin(t * (1.3 + (i % 7) * 0.31) + i * 0.77));
    ctx.fillStyle = `rgba(150,196,214,${0.7 * on * (1 - (dim || 0))})`; ctx.fillRect(x + s * 0.12, y - s * 0.3, s * 0.2, s * 0.2);
  }
  // it: cols rows cs (칸 간격) · fill(cue|초) 깔리기 시작 · dur 퍼지는 시간 · done 처음부터 다 깔림 · dim(cue) 흐려짐
  D.nxnvc_cpus = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, C = it.cols || 50, R = it.rows || 40, cs = it.cs || 18, s = cs * 0.66;
    const tf = it.done ? -99 : tt(info, it.fill, 0), du = it.dur || 2.2, td = tt(info, it.dim, 99), dm = 0.7 * seg(age, td, td + 0.6);
    const ga = ctx.globalAlpha; ctx.save(); ctx.shadowBlur = 0;
    for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
      const i = r * C + c, d = (c + r) / (C + R - 2), f = it.done ? 1 : E.outCubic(seg(age, tf + d * du, tf + d * du + 0.35)); if (f <= 0) continue;
      cpuCell(ctx, (c - (C - 1) / 2) * cs, (r - (R - 1) / 2) * cs, s * (0.6 + 0.4 * f), ga * f, t, i, dm);
    }
    ctx.restore();
  };
  X.SELF.nxnvc_cpus = 0.01;

  // it: cols rows cs (= nxnvc_cpus 와 같게, 조각 위치 = 격자 가운데) · piv [x, y] 받침점(조각 기준) · L 팔 길이 · go(cue) 격자가 왼쪽 접시로 쏟아짐
  //     gpu(cue) GPU 12개가 오른쪽 접시에 내려앉음 · eq(cue) 받침점 위 ≈ 가 빛남
  D.nxnvc_bal = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, C = it.cols || 50, R = it.rows || 40, cs = it.cs || 18, N = C * R, s = cs * 0.66;
    const [px, py] = it.piv || [0, 0], L = it.L || 420, tg = tt(info, it.go, 1), tgp = tt(info, it.gpu, 3), te = tt(info, it.eq, 99), fly = it.flyT || 1.6;
    const bp = E.inOutSine(seg(age, tg - 0.4, tg + 0.6));
    // 무더기 자리 (왼쪽 접시 위, 사다리꼴) — 접시 바닥 기준 상대
    const key = `bal${N}`, HEAP = cache[key] || (cache[key] = (() => { const o = []; let row = 0; while (o.length < N) { const n = 84 - row; for (let j = 0; j < n && o.length < N; j++) o.push([(j - (n - 1) / 2) * 4.6, -4 - row * 4.6]); row++; } return o; })());
    const landed = (i) => tg + (i / N) * fly + 0.55;
    const nLand = Math.max(0, Math.min(N, Math.floor(((age - tg - 0.55) / fly) * N)));
    const fC = nLand / N, gL = (j) => tgp + j * 0.13 + 0.45, nG = Math.max(0, Math.min(12, Math.floor((age - tgp - 0.45) / 0.13) + 1));
    const sg = age - (tgp + 12 * 0.13 + 0.45), osc = sg > 0 ? 0.06 * Math.exp(-2.6 * sg) * Math.sin(sg * 7) : 0;
    const nGc = Math.max(0, Math.min(12, (age - tgp - 0.45) / 0.13 + 1)) * Math.min(1, Math.max(0, (age - tgp) / 0.45));   // 기울기는 이어지게 (정수 nG 로 쓰면 카드가 앉을 때마다 저울이 한 프레임에 툭 — 엔비디아 11:49)
    const th = -(it.tilt || 0.2) * fC * (1 - nGc / 12) + osc;
    const end = (sx) => [px + sx * L * Math.cos(th), py + sx * L * Math.sin(th)];
    const [lx, ly] = end(-1), [rx, ry] = end(1), hang = 120, panW = 440;
    const panL = [lx, ly + hang], panR = [rx, ry + hang];
    ctx.save();
    if (bp > 0) {                                                            // 저울
      ctx.save(); ctx.globalAlpha *= bp; chalk(ctx, CH, 5);
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, py + 400); ctx.moveTo(px - 120, py + 400); ctx.lineTo(px + 120, py + 400); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(lx, ly); ctx.lineTo(rx, ry); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(px - 22, py + 26); ctx.lineTo(px, py - 6); ctx.lineTo(px + 22, py + 26); ctx.stroke();
      [panL, panR].forEach(([x, y], j) => {
        const [ex, ey] = j ? [rx, ry] : [lx, ly];
        ctx.beginPath(); ctx.moveTo(ex, ey); ctx.lineTo(x - panW / 2 + 20, y); ctx.moveTo(ex, ey); ctx.lineTo(x + panW / 2 - 20, y); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(x - panW / 2, y); ctx.quadraticCurveTo(x, y + 60, x + panW / 2, y); ctx.stroke();
      });
      ctx.restore();
    }
    ctx.shadowBlur = 0;
    const ga = ctx.globalAlpha;
    for (let i = 0; i < N; i++) {                                            // 격자 → 왼쪽 접시 무더기
      const c = i % C, r = Math.floor(i / C), gx = (c - (C - 1) / 2) * cs, gy = (r - (R - 1) / 2) * cs;
      const st = tg + (i / N) * fly, u = E.inOutCubic(seg(age, st, st + 0.55));
      if (u <= 0) { cpuCell(ctx, gx, gy, s, ga, t, i); continue; }
      const hx = panL[0] + HEAP[i][0], hy = panL[1] + 26 + HEAP[i][1];
      const x = M.lerp(gx, hx, u), y = M.lerp(gy, hy, u) - Math.sin(u * Math.PI) * 120, sz = M.lerp(s, 3.8, u);
      ctx.globalAlpha = ga; ctx.fillStyle = u >= 1 ? 'rgba(170,200,214,0.85)' : 'rgba(210,222,230,0.9)'; ctx.fillRect(x - sz / 2, y - sz / 2, sz, sz);
    }
    for (let j = 0; j < 12; j++) {                                            // GPU 12개
      const f = seg(age, gL(j) - 0.45, gL(j)); if (f <= 0) continue;
      const cx = (j % 3 - 1) * 128, cy = -30 - Math.floor(j / 3) * 52, x = panR[0] + cx, y = panR[1] + 8 + cy, yy = y - (1 - E.outBack(f)) * 260;
      ctx.save(); ctx.globalAlpha = ga * f; ctx.translate(x, yy); gcard(ctx, 116, 42, { lit: 0.6 + 0.4 * Math.sin(t * 2 + j), spin: t * 5 + j, lw: 2 }); ctx.restore();
      if (f >= 1) glow(ctx, x, y, 60, 0.12);
    }
    const pe = seg(age, te, te + 0.6);
    if (pe > 0) { ctx.globalAlpha = ga * pe; glow(ctx, px, py - 70, 90, 0.25); txt(ctx, '≈', px, py - 44, { font: 'serif', size: 110, color: GOLD, weight: 800 }); }
    ctx.restore();
  };
  X.SELF.nxnvc_bal = 0.01;

  // ================================================================ k80 점 그림(초상) → 곱셈 칸
  // it: cols rows cs · grid [문자열 행…] ('0'~'9' 밝기, 없으면 초상 윤곽) · on(cue|초) 한꺼번에 켜짐 · morph(cue) 곱셈 칸으로 · mul(cue) 동시에 곱함 · ms 곱셈 칸 간격
  const hash2 = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  function colorsOf(img, key, C, R) {                                     // 그림을 C×R 칸 평균 색으로 (3장 nxnvb_canvas 와 같은 방식 · 한 번만)
    const ck = `pix:${key}:${C}x${R}`; if (cache[ck]) return cache[ck];
    if (!img) return null;
    const [sx, sy, sw, sh] = X.imgRect(img, C * 10, R * 10, {});
    let src = img, w = sw, h = sh, ox = sx, oy = sy;
    while (w / 2 > C * 2) { const c = document.createElement('canvas'); c.width = Math.round(w / 2); c.height = Math.round(h / 2);
      c.getContext('2d').drawImage(src, ox, oy, w, h, 0, 0, c.width, c.height); src = c; ox = 0; oy = 0; w = c.width; h = c.height; }
    const c = document.createElement('canvas'); c.width = C; c.height = R; const g = c.getContext('2d', { willReadFrequently: true });
    g.drawImage(src, ox, oy, w, h, 0, 0, C, R); const d = g.getImageData(0, 0, C, R).data, out = [];
    for (let i = 0; i < C * R; i++) out.push([d[i * 4], d[i * 4 + 1], d[i * 4 + 2]]);
    return (cache[ck] = out);
  }
  // it: img (3장의 그림 이름, 예 'nvb_mona') · cols rows cs · on(cue|초) 한꺼번에 켜짐 · morph(cue) 곱셈 칸으로 · mul(cue) 동시에 곱함 · ms 곱셈 칸 간격 · step 몇 칸마다 하나 남김
  D.nxnvc_pix = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, C = it.cols || 20, Rw = it.rows || 30, cs = it.cs || 20, W = C * cs, H = Rw * cs, sc = it.step || 2;
    const ton = tt(info, it.on, 0.6), tm = tt(info, it.morph, 99), tmu = tt(info, it.mul, 99);
    const ap = E.outCubic(seg(age, 0, 0.6)), km = E.inOutCubic(seg(age, tm, tm + 1.4)), ms = it.ms || 46;
    const G = colorsOf(X.imgs[it.img], it.img, C, Rw);
    const nc = Math.ceil(C / sc), nr0 = Math.ceil(Rw / sc), mc = it.mc || nc, nr = Math.ceil(nc * nr0 / mc), mx0 = (it.mx || 0) - (mc - 1) * ms / 2, my0 = (it.my || 0) - (nr - 1) * ms / 2;
    ctx.save(); ctx.globalAlpha *= ap; ctx.shadowBlur = 0;
    const fa = 1 - km;
    if (fa > 0 && it.frame !== false) { ctx.save(); ctx.globalAlpha *= fa; ctx.fillStyle = 'rgba(255,248,230,0.035)'; ctx.fillRect(-W / 2 - 12, -H / 2 - 12, W + 24, H + 24);
      chalk(ctx, 'rgba(239,232,216,0.45)', 2, 0); ctx.strokeRect(-W / 2 - 12, -H / 2 - 12, W + 24, H + 24); ctx.restore(); }
    const pm = seg(age, tmu, tmu + 0.5);
    for (let r = 0; r < Rw; r++) for (let c = 0; c < C; c++) {
      const i = r * C + c, keep = c % sc === 0 && r % sc === 0;
      let x = -W / 2 + (c + 0.5) * cs, y = -H / 2 + (r + 0.5) * cs, al = 1;
      if (km > 0) { if (keep) { const j = (r / sc) * nc + c / sc, kk = E.inOutCubic(seg(km, hash2(j) * 0.3, hash2(j) * 0.3 + 0.7));
        x = M.lerp(x, mx0 + (j % mc) * ms, kk); y = M.lerp(y, my0 + Math.floor(j / mc) * ms, kk); } else al = 1 - km; }
      if (al <= 0) continue;
      const w = seg(age, ton + hash2(i) * 0.25, ton + hash2(i) * 0.25 + 0.2);       // 한꺼번에 (0.25초 안에 모두)
      ctx.globalAlpha = ap * al;
      if (km < 0.95) {
        if (w < 1) { ctx.strokeStyle = `rgba(239,232,216,${0.2 * (1 - w) * (1 - km)})`; ctx.lineWidth = 1; ctx.beginPath(); ctx.arc(x, y, cs * 0.36, 0, TAU); ctx.stroke(); }
        if (w > 0) { const [cr, cg, cb] = G ? G[i] : [200, 180, 140]; ctx.fillStyle = `rgba(${cr},${cg},${cb},${w * (1 - km)})`; ctx.beginPath(); ctx.arc(x, y, cs * 0.42, 0, TAU); ctx.fill(); }
      }
      if (keep && km > 0.4) {                                              // 곱셈 칸: 작은 상자 + ×
        const q = seg(km, 0.4, 1), hot = pm > 0 ? 0.6 + 0.4 * Math.sin(t * 5 + c * 0.9 + r * 1.3) : 0;
        ctx.globalAlpha = ap * q; ctx.fillStyle = 'rgba(12,13,17,0.92)'; ctx.fillRect(x - ms * 0.36, y - ms * 0.36, ms * 0.72, ms * 0.72);
        ctx.strokeStyle = pm > 0 ? `rgba(232,199,90,${0.6 + 0.4 * hot})` : 'rgba(239,232,216,0.55)'; ctx.lineWidth = 1.8; ctx.strokeRect(x - ms * 0.36, y - ms * 0.36, ms * 0.72, ms * 0.72);
        if (pm > 0) { ctx.fillStyle = `rgba(232,199,90,${0.22 * pm * hot})`; ctx.fillRect(x - ms * 0.36, y - ms * 0.36, ms * 0.72, ms * 0.72); }
        ctx.strokeStyle = pm > 0 ? GOLD : 'rgba(239,232,216,0.8)'; ctx.lineWidth = 2.2; const z = ms * 0.14;
        ctx.beginPath(); ctx.moveTo(x - z, y - z); ctx.lineTo(x + z, y + z); ctx.moveTo(x + z, y - z); ctx.lineTo(x - z, y + z); ctx.stroke();
      }
    }
    ctx.globalAlpha = ap;
    if (pm > 0) glow(ctx, mx0 + (mc - 1) * ms / 2, my0 + (nr - 1) * ms / 2, Math.max(mc, nr) * ms * 0.7, 0.10 * pm);
    ctx.restore();
  };
  X.SELF.nxnvc_pix = 0.01;

  // ================================================================ k82 카드 한 장엔 다 안 들어감 → 반으로 갈라 두 장 · 색 / 모양
  // it: short(cue) 넘쳐 붉게 · cut(cue) 가운데가 갈라짐 · col(cue) 위 카드 옆에 색 얼룩 칸 · shape(cue) 아래 카드 옆에 줄무늬 칸
  D.nxnvc_split = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ts = tt(info, it.short, 99), tc = tt(info, it.cut, 99), tcol = tt(info, it.col, 99), tsh = tt(info, it.shape, 99);
    const dp = E.inOutSine(seg(age, 0, 1.4)), ov = seg(age, ts, ts + 0.6) * (1 - seg(age, tc, tc + 0.6)), sp = E.inOutCubic(seg(age, tc, tc + 1.3));
    const NW = 760, NH = 380, L = [3, 6, 8, 8, 6, 4, 2], r = M.rng(9);
    const nodes = L.map((n, i) => Array.from({ length: n }, (_, j) => [-NW / 2 + NW * i / (L.length - 1), -NH / 2 + NH * (j + 0.5) / n + (r() - 0.5) * 12]));
    const off = (y) => (y < 0 ? -1 : 1) * sp * 150;                          // 위 절반은 위로, 아래 절반은 아래로
    const cx = -260 * sp;
    ctx.save(); ctx.translate(cx, 0);
    // 카드 틀: 처음엔 하나(작음, 3GB) → 갈라진 뒤 두 장
    const cardBox = (y, w, h, lab, lit) => { ctx.save(); chalk(ctx, lit ? GOLD : 'rgba(239,232,216,0.8)', 3.5, lit ? 14 : 6); if (lit) ctx.shadowColor = 'rgba(255,212,130,0.7)';
      ctx.setLineDash([14, 9]); ctx.strokeRect(-w / 2, y - h / 2, w, h); ctx.setLineDash([]); ctx.shadowBlur = 0;
      txt(ctx, lab, -w / 2 + 14, y - h / 2 - 16, { font: 'sans', weight: 700, size: 30, color: lit ? GOLD : GRAY, align: 'left' }); ctx.restore(); };
    if (sp < 1) { ctx.save(); ctx.globalAlpha *= 1 - sp; cardBox(0, 520, 300, 'GPU 1장 · 3GB', false); ctx.restore(); }
    if (sp > 0) { ctx.save(); ctx.globalAlpha *= sp; cardBox(-150 - NH / 4 - 6, NW + 70, NH / 2 + 40, 'GPU 1 · 3GB', true); cardBox(150 + NH / 4 + 6, NW + 70, NH / 2 + 40, 'GPU 2 · 3GB', true); ctx.restore(); }
    // 신경망
    const gr = dp, col = (y) => (ov > 0 && (Math.abs(y) > 150) ? `rgba(208,101,91,${0.5 + 0.4 * ov})` : `rgba(150,196,214,${0.4 * gr})`);
    ctx.lineWidth = 1.4; ctx.shadowBlur = 0;
    for (let i = 0; i < L.length - 1; i++) nodes[i].forEach((p) => nodes[i + 1].forEach((q) => {
      const cross = (p[1] < 0) !== (q[1] < 0); if (cross && sp > 0.05) return;
      const pv = seg(gr, i / (L.length - 1), (i + 1) / (L.length - 1)); if (pv <= 0) return;
      ctx.strokeStyle = col((p[1] + q[1]) / 2); ctx.beginPath(); ctx.moveTo(p[0], p[1] + off(p[1])); ctx.lineTo(M.lerp(p[0], q[0], pv), M.lerp(p[1] + off(p[1]), q[1] + off(q[1]), pv)); ctx.stroke();
    }));
    nodes.forEach((cl, i) => cl.forEach(([x, y]) => { if (seg(gr, i / L.length, (i + 1) / L.length) <= 0) return;
      const red = ov > 0 && Math.abs(y) > 150; glow(ctx, x, y + off(y), 20, red ? 0.5 * ov : 0.35, red ? '208,101,91' : '239,232,216');
      ctx.fillStyle = red ? RED : IVORY; ctx.beginPath(); ctx.arc(x, y + off(y), 6.5, 0, TAU); ctx.fill(); }));
    if (tc < 90 && age > tc - 0.1 && sp < 1) {                                 // 가르는 금빛 점선
      const u = seg(age, tc - 0.1, tc + 0.5); ctx.save(); chalk(ctx, GOLD, 4, 16); ctx.shadowColor = 'rgba(255,212,130,0.9)'; ctx.setLineDash([16, 10]);
      ctx.beginPath(); ctx.moveTo(-NW / 2 - 60, 0); ctx.lineTo(-NW / 2 - 60 + (NW + 120) * u, 0); ctx.stroke(); ctx.restore();
    }
    ctx.restore();
    // 특징 칸: 위 = 색 얼룩, 아래 = 흑백 줄무늬
    const tiles = (y0, tm, kind) => {
      const n = 8, sz = 74, x0 = cx + NW / 2 + 110;
      for (let i = 0; i < n; i++) {
        const f = E.outCubic(seg(age, tm + i * 0.1, tm + i * 0.1 + 0.4)); if (f <= 0) continue;
        const x = x0 + (i % 4) * (sz + 12), y = y0 + Math.floor(i / 4) * (sz + 12) - (sz + 12) / 2;
        ctx.save(); ctx.globalAlpha *= f; ctx.translate(x, y); ctx.beginPath(); ctx.rect(-sz / 2, -sz / 2, sz, sz); ctx.clip();
        if (kind === 'col') {
          const rr = M.rng(40 + i), hues = [[196, 92, 74], [86, 150, 98], [76, 112, 186], [212, 176, 72], [160, 92, 160], [70, 160, 170]];
          ctx.fillStyle = '#1a1b20'; ctx.fillRect(-sz / 2, -sz / 2, sz, sz);
          for (let b = 0; b < 2; b++) { const h = hues[Math.floor(rr() * hues.length)], g = ctx.createRadialGradient((rr() - 0.5) * sz * 0.6, (rr() - 0.5) * sz * 0.6, 0, 0, 0, sz * 0.7);
            g.addColorStop(0, `rgba(${h[0]},${h[1]},${h[2]},0.95)`); g.addColorStop(1, `rgba(${h[0]},${h[1]},${h[2]},0)`); ctx.fillStyle = g; ctx.fillRect(-sz / 2, -sz / 2, sz, sz); }
        } else {
          ctx.fillStyle = '#6d6a64'; ctx.fillRect(-sz / 2, -sz / 2, sz, sz); ctx.rotate(i * 0.41 + 0.2);
          const per = 9 + (i % 3) * 4; for (let q = -sz; q < sz; q += per) { ctx.fillStyle = 'rgba(236,233,226,0.95)'; ctx.fillRect(q, -sz, per * 0.45, sz * 2); ctx.fillStyle = 'rgba(20,20,22,0.95)'; ctx.fillRect(q + per * 0.5, -sz, per * 0.4, sz * 2); }
        }
        ctx.restore(); ctx.save(); ctx.globalAlpha *= f; chalk(ctx, 'rgba(239,232,216,0.7)', 2, 0); ctx.strokeRect(x - sz / 2, y - sz / 2, sz, sz); ctx.restore();
      }
    };
    tiles(-150 - NH / 4 - 6, tcol, 'col'); tiles(150 + NH / 4 + 6, tsh, 'shape');
  };
  X.SELF.nxnvc_split = 0.01;

  // ================================================================ k200 사진 벽: 큰 사진 몇 장 → 칸이 끝없이 늘어남
  function tileAtlas() {
    if (cache.atlas) return cache.atlas;
    const cw = 32, chh = 24, C = 60, R = 40, c = document.createElement('canvas'); c.width = cw * C; c.height = chh * R; const g = c.getContext('2d'), r = M.rng(120);
    for (let j = 0; j < R; j++) for (let i = 0; i < C; i++) {
      const x = i * cw, y = j * chh, sky = g.createLinearGradient(0, y, 0, y + chh), h = r();
      const top = h < 0.33 ? [70, 96, 130] : h < 0.66 ? [120, 110, 92] : [60, 72, 64];
      sky.addColorStop(0, `rgb(${top[0] + r() * 50},${top[1] + r() * 50},${top[2] + r() * 50})`); sky.addColorStop(1, `rgb(${30 + r() * 40},${30 + r() * 40},${28 + r() * 30})`);
      g.fillStyle = sky; g.fillRect(x + 1, y + 1, cw - 2, chh - 2);
      g.fillStyle = `rgba(${40 + r() * 60},${36 + r() * 50},${30 + r() * 40},0.95)`; g.fillRect(x + 1, y + chh * (0.55 + r() * 0.2), cw - 2, chh * 0.4);
      const s = r(); g.fillStyle = `rgba(${170 + r() * 80},${140 + r() * 80},${100 + r() * 90},0.9)`;
      if (s < 0.35) { g.beginPath(); g.arc(x + cw * (0.3 + r() * 0.4), y + chh * 0.5, chh * (0.18 + r() * 0.12), 0, TAU); g.fill(); }
      else if (s < 0.65) { g.beginPath(); g.moveTo(x + cw * 0.3, y + chh * 0.78); g.lineTo(x + cw * 0.5, y + chh * 0.3); g.lineTo(x + cw * 0.7, y + chh * 0.78); g.fill(); }
      else { g.fillRect(x + cw * 0.32, y + chh * 0.4, cw * 0.36, chh * 0.38); }
      g.fillStyle = 'rgba(8,9,12,1)'; g.fillRect(x, y, cw, 1); g.fillRect(x, y, 1, chh);
    }
    return (cache.atlas = c);
  }
  // it: w h · at(cue|초) 늘기 시작 · dur · n0 처음 가로 칸 수 · n1 끝 가로 칸 수
  D.nxnvc_tiles = (ctx, it, k, age, info) => {
    const w = it.w || 1500, h = it.h || 640, ta = tt(info, it.at, 0.4), u = E.inOutCubic(seg(age, ta, ta + (it.dur || 3.2))), ap = E.outCubic(seg(age, 0, 0.6));
    const n = Math.exp(M.lerp(Math.log(it.n0 || 2.4), Math.log(it.n1 || 220), u)), sc = w / (n * 32), A = tileAtlas();
    const pk = 'pat', pat = cache[pk] || (cache[pk] = ctx.createPattern(A, 'repeat'));
    ctx.save(); ctx.globalAlpha *= ap; ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    const m = new DOMMatrix([sc, 0, 0, sc, -w / 2 + 16 * sc - 17 * 32 * sc, -h / 2 - 9 * 24 * sc]);
    pat.setTransform(m); ctx.filter = 'saturate(0.75) brightness(0.9)'; ctx.fillStyle = pat; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.filter = 'none';
    const fe = 0.16, bd = '14,15,18';
    [[[-w / 2, 0, -w / 2 + w * fe, 0], [-w / 2, -h / 2, w * fe, h]], [[w / 2, 0, w / 2 - w * fe, 0], [w / 2 - w * fe, -h / 2, w * fe, h]],
     [[0, -h / 2, 0, -h / 2 + h * fe], [-w / 2, -h / 2, w, h * fe]], [[0, h / 2, 0, h / 2 - h * fe], [-w / 2, h / 2 - h * fe, w, h * fe]]].forEach(([g4, rc]) => {
      const g = ctx.createLinearGradient(...g4); g.addColorStop(0, `rgba(${bd},1)`); g.addColorStop(1, `rgba(${bd},0)`); ctx.fillStyle = g; ctx.fillRect(...rc);
    });
    ctx.restore();
  };
  X.SELF.nxnvc_tiles = 0.01;

  // ================================================================ k83 틀린 비율 두 기둥 (낮을수록 좋음)
  // it: bars [[글, 값, 'gold'|'red', cue|초]] · max · H 기둥 높이 · bw 폭 · gap · win(cue) 첫 기둥에 금빛 '1위'
  D.nxnvc_bars = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, B = it.bars || [], mx = it.max || 30, H = it.H || 460, bw = it.bw || 190, gap = it.gap || 360, tw = tt(info, it.win, 99);
    const ap = E.outCubic(seg(age, 0, 0.6));
    ctx.save(); ctx.globalAlpha *= ap;
    chalk(ctx, 'rgba(239,232,216,0.6)', 3); ctx.beginPath(); ctx.moveTo(-gap / 2 - bw, 0); ctx.lineTo(gap / 2 + bw, 0); ctx.stroke();
    for (let v = 10; v <= mx; v += 10) { const y = -H * v / mx; ctx.save(); ctx.setLineDash([6, 10]); chalk(ctx, 'rgba(239,232,216,0.22)', 1.5, 0); ctx.beginPath(); ctx.moveTo(-gap / 2 - bw, y); ctx.lineTo(gap / 2 + bw, y); ctx.stroke(); ctx.restore();
      txt(ctx, `${v}%`, -gap / 2 - bw - 20, y + 10, { font: 'sans', weight: 600, size: 26, color: GRAY, align: 'right' }); }
    B.forEach(([lab, v, c, cue], i) => {
      const x = (i - (B.length - 1) / 2) * gap, f = E.outCubic(seg(age, tt(info, cue, 0.5), tt(info, cue, 0.5) + 1.1)), hh = H * v / mx * f;
      const rgb = c === 'gold' ? '232,199,90' : '208,101,91';
      ctx.save(); chalk(ctx, 'rgba(239,232,216,0.55)', 2.5, 0); ctx.strokeRect(x - bw / 2, -H, bw, H);
      const g = ctx.createLinearGradient(0, 0, 0, -hh); g.addColorStop(0, `rgba(${rgb},0.75)`); g.addColorStop(1, `rgba(${rgb},0.35)`);
      ctx.fillStyle = g; ctx.fillRect(x - bw / 2 + 4, -hh, bw - 8, hh);
      ctx.strokeStyle = `rgba(${rgb},0.95)`; ctx.lineWidth = 4; ctx.shadowBlur = 14; ctx.shadowColor = `rgba(${rgb},0.6)`; ctx.beginPath(); ctx.moveTo(x - bw / 2 + 4, -hh); ctx.lineTo(x + bw / 2 - 4, -hh); ctx.stroke();
      ctx.restore();
      if (f > 0) txt(ctx, lab, x, 56, { size: 44, color: LIGHT });
    });
    const pw = seg(age, tw, tw + 0.7);
    if (pw > 0 && B.length) { const x = -(B.length - 1) / 2 * gap, y = -H * B[0][1] / mx - (it.cy || 150); ctx.globalAlpha *= pw; glow(ctx, x, y, 90, 0.25);
      chalk(ctx, GOLD, 4, 16); ctx.shadowColor = 'rgba(255,212,130,0.9)'; ctx.beginPath(); ctx.moveTo(x - 46, y + 26); ctx.lineTo(x - 46, y - 18); ctx.lineTo(x - 22, y + 2); ctx.lineTo(x, y - 30); ctx.lineTo(x + 22, y + 2); ctx.lineTo(x + 46, y - 18); ctx.lineTo(x + 46, y + 26); ctx.closePath(); ctx.stroke(); }
    ctx.restore();
  };
  X.SELF.nxnvc_bars = 0.01;

  // ================================================================ k84 꼭 맞음: 퍼즐 조각(데이터 + 모델)이 GPU 홈에 끼워지고, 빛 줄기가 빠르게
  // it: cs 칩 크기 (s 는 엔진이 배율로 씀) · fit(cue) 끼워짐 · fast(cue) 빛 줄기 · lab 조각 글
  D.nxnvc_fit = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, s = it.cs || 240, tf = tt(info, it.fit, 1), tfa = tt(info, it.fast, 99), u = E.inOutCubic(seg(age, tf - 1.0, tf)), lit = seg(age, tf, tf + 0.5);
    const ap = E.outCubic(seg(age, 0, 0.6)), pf = seg(age, tfa, tfa + 0.6);
    ctx.save(); ctx.globalAlpha *= ap;
    if (pf > 0) { const r = M.rng(3); ctx.save(); ctx.shadowBlur = 0;               // 빠른 빛 줄기 (오른쪽으로)
      for (let i = 0; i < 40; i++) { const y = (r() - 0.5) * s * 1.1, sp = 600 + r() * 700, ph = r(), x = s * 0.5 + ((t * sp + ph * 900) % 900), l = 60 + r() * 120;
        const g = ctx.createLinearGradient(x - l, 0, x, 0); g.addColorStop(0, 'rgba(255,214,140,0)'); g.addColorStop(1, `rgba(255,224,160,${0.75 * pf})`);
        ctx.strokeStyle = g; ctx.lineWidth = 2 + r() * 2; ctx.beginPath(); ctx.moveTo(x - l, y); ctx.lineTo(x, y); ctx.stroke(); } ctx.restore(); }
    chip(ctx, s, { lit, label: 'GPU' });
    const pw = s * 0.62, ph = s * 0.34, x0 = -s * 1.55, x = M.lerp(x0, -s * 0.5 - pw / 2 + 6, u), y = -s * 0.05;   // 조각
    ctx.save(); ctx.translate(x, y); ctx.fillStyle = 'rgba(24,26,32,0.95)';
    const shape = () => { ctx.beginPath(); ctx.moveTo(-pw / 2, -ph / 2); ctx.lineTo(pw / 2, -ph / 2); ctx.lineTo(pw / 2, -ph * 0.18); ctx.arc(pw / 2 + ph * 0.16, 0, ph * 0.2, Math.PI * 1.1, Math.PI * 0.9, false);
      ctx.lineTo(pw / 2, ph / 2); ctx.lineTo(-pw / 2, ph / 2); ctx.closePath(); };
    shape(); ctx.fill(); chalk(ctx, lit > 0 ? GOLD : CH, 3.5, lit > 0 ? 16 : 8); if (lit > 0) ctx.shadowColor = 'rgba(255,212,130,0.85)'; shape(); ctx.stroke();
    ctx.shadowBlur = 0; txt(ctx, it.lab || '데이터 + 모델', -6, 10, { font: 'hand', size: Math.round(s * 0.13), color: lit > 0 ? GOLD : LIGHT });
    ctx.restore();
    if (lit > 0) glow(ctx, 0, 0, s * 1.1, 0.18 * lit);
    ctx.restore();
  };
  X.SELF.nxnvc_fit = 0.01;

  // ================================================================ k85 게임 카드 두 장이 문짝: open 에 열리며 빛, turn 에 길이 그 문으로 꺾임
  // it: cw ch 문짝(카드) 크기 · open(cue) · turn(cue) · hy 바닥 y(조각 기준) · old 옛 길 끝 [x, y]
  D.nxnvc_door = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, cw = it.cw || 150, chh = it.ch || 330, to = tt(info, it.open, 1), tu = tt(info, it.turn, 99), hy = it.hy || 0;
    const ap = E.outCubic(seg(age, 0, 0.8)), op = E.inOutCubic(seg(age, to, to + 1.6)), pt = E.inOutSine(seg(age, tu, tu + 1.4));
    ctx.save(); ctx.globalAlpha *= ap;
    // 문 안쪽 빛
    if (op > 0) { const g = ctx.createLinearGradient(0, hy - chh, 0, hy); g.addColorStop(0, `rgba(255,236,190,${0.55 * op})`); g.addColorStop(1, `rgba(255,214,140,${0.85 * op})`);
      ctx.fillStyle = g; ctx.fillRect(-cw, hy - chh, cw * 2, chh); glow(ctx, 0, hy - chh * 0.45, chh * 1.3, 0.35 * op);
      ctx.save(); ctx.globalCompositeOperation = 'screen'; const sp = ctx.createLinearGradient(0, hy, 0, hy + 360); sp.addColorStop(0, `rgba(255,220,150,${0.35 * op})`); sp.addColorStop(1, 'rgba(255,220,150,0)');
        ctx.fillStyle = sp; ctx.beginPath(); ctx.moveTo(-cw, hy); ctx.lineTo(cw, hy); ctx.lineTo(cw * 2.6, hy + 360); ctx.lineTo(-cw * 2.6, hy + 360); ctx.closePath(); ctx.fill(); ctx.restore(); }
    chalk(ctx, CH, 4); ctx.strokeRect(-cw - 10, hy - chh - 10, cw * 2 + 20, chh + 10);                // 문틀
    [-1, 1].forEach((sd) => {                                                 // 문짝 = 세운 그래픽카드 (경첩 = 바깥쪽)
      const sx = Math.cos(op * 1.25), hx = sd * cw;
      ctx.save(); ctx.translate(hx, hy - chh / 2); ctx.scale(sx, 1); ctx.translate(-sd * cw / 2, 0);
      ctx.rotate(Math.PI / 2); gcard(ctx, chh, cw, { lit: 0.3 + 0.5 * op, spin: t * 3 * sd, lw: 3 }); ctx.restore();
    });
    // 길: 옛 길(왼쪽 위, 흐린 점선) · 새 길(문으로, 금빛)
    const old = it.old || [-620, hy - 120];
    ctx.save(); ctx.setLineDash([10, 14]); chalk(ctx, `rgba(239,232,216,${0.45 * (1 - 0.6 * pt)})`, 3, 0);
    ctx.beginPath(); ctx.moveTo(-120, hy + 420); ctx.quadraticCurveTo(-260, hy + 120, old[0], old[1]); ctx.stroke(); ctx.restore();
    if (pt > 0) { ctx.save(); chalk(ctx, GOLD, 6, 18); ctx.shadowColor = 'rgba(255,212,130,0.9)';
      const A = [-120, hy + 420], Cc = [-40, hy + 160], B = [0, hy + 6], N = 40; ctx.beginPath(); ctx.moveTo(A[0], A[1]);
      for (let q = 1; q <= N * pt; q++) { const u = q / N; ctx.lineTo((1 - u) * (1 - u) * A[0] + 2 * (1 - u) * u * Cc[0] + u * u * B[0], (1 - u) * (1 - u) * A[1] + 2 * (1 - u) * u * Cc[1] + u * u * B[1]); }
      ctx.stroke(); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxnvc_door = 0.01;

  // ================================================================ k86 층이 차례로 새로 쌓임 (칩 → 회로판 → 시스템 → 소프트웨어)
  // it: layers [[글, cue|초]] 아래부터 · w 판 폭 · d 깊이 · th 두께 · gap
  D.nxnvc_stack = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, Ls = it.layers || [], W = it.w || 560, Dd = it.d || 200, th = it.th || 34, gp = it.gap || 92;
    ctx.save();
    Ls.forEach(([lab, cue], i) => {
      const t0 = tt(info, cue, i * 0.8) + (Ls[i][2] || 0), f = E.outCubic(seg(age, t0, t0 + 0.8)); if (f <= 0) return;
      const y = -i * gp - (1 - f) * 160, a = f;
      const dx = Dd * 0.75, dy = -Dd * 0.42;
      const top = [[-W / 2, y], [W / 2, y], [W / 2 + dx, y + dy], [-W / 2 + dx, y + dy]];
      ctx.save(); ctx.globalAlpha *= a;
      ctx.fillStyle = 'rgba(16,18,24,0.94)'; ctx.beginPath(); top.forEach(([x, yy], j) => (j ? ctx.lineTo(x, yy) : ctx.moveTo(x, yy))); ctx.closePath(); ctx.fill();
      ctx.fillRect(-W / 2, y, W, th);
      const hot = i === Ls.length - 1 || seg(age, t0, t0 + 1.4) < 1 ? 1 : 0.45;
      chalk(ctx, hot > 0.9 ? GOLD : CH, 3, hot > 0.9 ? 14 : 6); if (hot > 0.9) ctx.shadowColor = 'rgba(255,212,130,0.8)';
      ctx.beginPath(); top.forEach(([x, yy], j) => (j ? ctx.lineTo(x, yy) : ctx.moveTo(x, yy))); ctx.closePath(); ctx.stroke();
      ctx.strokeRect(-W / 2, y, W, th); ctx.beginPath(); ctx.moveTo(W / 2, y + th); ctx.lineTo(W / 2 + dx, y + dy + th); ctx.lineTo(W / 2 + dx, y + dy); ctx.stroke();
      ctx.shadowBlur = 0;                                                     // 윗면 무늬
      ctx.save(); ctx.beginPath(); top.forEach(([x, yy], j) => (j ? ctx.lineTo(x, yy) : ctx.moveTo(x, yy))); ctx.closePath(); ctx.clip();
      ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 1.4;
      const P = (u, v) => [-W / 2 + W * u + dx * v, y + dy * v];
      if (i === 0) { for (let a2 = 1; a2 < 8; a2++) { const [x1, y1] = P(a2 / 8, 0), [x2, y2] = P(a2 / 8, 1); ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); }
        for (let b2 = 1; b2 < 4; b2++) { const [x1, y1] = P(0, b2 / 4), [x2, y2] = P(1, b2 / 4); ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); } }
      else if (i === 1) { const r = M.rng(5); for (let q = 0; q < 14; q++) { const v = r(), u0 = r() * 0.5; ctx.beginPath(); let [x1, y1] = P(u0, v); ctx.moveTo(x1, y1); [x1, y1] = P(u0 + 0.2, v); ctx.lineTo(x1, y1); [x1, y1] = P(u0 + 0.28, Math.min(1, v + 0.15)); ctx.lineTo(x1, y1); [x1, y1] = P(u0 + 0.48, Math.min(1, v + 0.15)); ctx.lineTo(x1, y1); ctx.stroke(); } }
      else if (i === 2) { for (let q = 0; q < 6; q++) { const [x1, y1] = P(0.08 + q * 0.15, 0.15); ctx.strokeRect(x1, y1 - 2, W * 0.1, -Dd * 0.2); for (let l = 0; l < 3; l++) { ctx.fillStyle = `rgba(255,214,140,${0.6 * Math.max(0, Math.sin(t * 2 + q + l))})`; ctx.fillRect(x1 + 6, y1 - 12 - l * 18, 8, 4); } } }
      else { const r = M.rng(11); for (let q = 0; q < 5; q++) { const [x1, y1] = P(0.06 + 0.04 * (q % 2), 0.15 + q * 0.17); ctx.fillStyle = 'rgba(239,232,216,0.4)'; ctx.fillRect(x1, y1 - 3, W * (0.2 + r() * 0.4), 5); } }
      ctx.restore();
      txt(ctx, lab, -W / 2 - 40, y + th * 0.9, { size: 44, color: hot > 0.9 ? GOLD : LIGHT, align: 'right' });
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxnvc_stack = 0.01;

  // ================================================================ k87 DGX-1: 상자에 GPU 8장 · 서버 250대가 빨려 듦
  // it: w h 상자 · gpu(cue) 카드가 하나씩 · cpu(cue) 서버 250대가 오른쪽에 · suck(cue) 상자로 빨려 듦 · rx ry 서버 무리 가운데(조각 기준)
  D.nxnvc_dgx = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 560, h = it.h || 220, tgp = tt(info, it.gpu, 1), tc = tt(info, it.cpu, 99), tsk = tt(info, it.suck, 99);
    const dp = E.inOutSine(seg(age, 0, 1.2)), rx = it.rx || 760, ry = it.ry || 0;
    ctx.save();
    // 서버 250대 (25 × 10)
    const pc = seg(age, tc, tc + 1.0);
    if (pc > 0) { const C = 25, R = 10, sw = 22, sh = 46, gx = 30, gy = 58;
      for (let i = 0; i < C * R; i++) {
        const c = i % C, r = Math.floor(i / C), d = (c + r * 2.5) / (C + R * 2.5), f = seg(pc, d * 0.7, d * 0.7 + 0.3); if (f <= 0) continue;
        const st = tsk + (1 - (c / C)) * 0.9 + r * 0.02, u = E.inOutCubic(seg(age, st, st + 0.7));
        const x0 = rx + (c - (C - 1) / 2) * gx, y0 = ry + (r - (R - 1) / 2) * gy, x = M.lerp(x0, 0, u), y = M.lerp(y0, 0, u), s = M.lerp(1, 0.08, u);
        if (u >= 1) continue;
        ctx.save(); ctx.globalAlpha *= f * (1 - 0.5 * u); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = 'rgba(18,20,26,0.9)'; ctx.fillRect(-sw / 2, -sh / 2, sw, sh);
        ctx.strokeStyle = 'rgba(150,196,214,0.7)'; ctx.lineWidth = 1.3; ctx.strokeRect(-sw / 2, -sh / 2, sw, sh);
        for (let l = 0; l < 4; l++) { ctx.fillStyle = `rgba(150,196,214,${0.35 + 0.4 * Math.max(0, Math.sin(t * 2 + i + l))})`; ctx.fillRect(-sw / 2 + 4, -sh / 2 + 6 + l * 10, sw - 8, 2); }
        ctx.restore();
      }
    }
    const ps = seg(age, tsk + 0.4, tsk + 1.8);
    // 상자
    ctx.save(); ctx.globalAlpha *= dp; ctx.fillStyle = 'rgba(14,16,20,0.95)'; ctx.fillRect(-w / 2, -h / 2, w, h);
    chalk(ctx, ps > 0 ? GOLD : CH, 4.5, ps > 0 ? 18 : 8); if (ps > 0) ctx.shadowColor = 'rgba(255,212,130,0.9)'; ctx.strokeRect(-w / 2, -h / 2, w, h);
    ctx.beginPath(); ctx.moveTo(-w / 2 + 14, -h / 2 + 14); ctx.lineTo(w / 2 - 14, -h / 2 + 14); ctx.stroke(); ctx.restore();
    for (let j = 0; j < 8; j++) {                                             // 카드 여덟 장이 세로로 꽂힘
      const f = E.outCubic(seg(age, tgp + j * 0.22, tgp + j * 0.22 + 0.5)); if (f <= 0) continue;
      const x = -w / 2 + 50 + j * ((w - 100) / 7), y = 12 - (1 - f) * 240;
      ctx.save(); ctx.globalAlpha *= f; ctx.translate(x, y); ctx.rotate(Math.PI / 2); gcard(ctx, h - 70, 46, { lit: 0.5 + 0.5 * f, spin: t * 4 + j, lw: 2 }); ctx.restore();
    }
    if (ps > 0) glow(ctx, 0, 0, w * 0.9, 0.22 * ps * (0.85 + 0.15 * Math.sin(t * 3)));
    ctx.restore();
  };
  X.SELF.nxnvc_dgx = 0.01;

  // ================================================================ k89 상자를 안고 걷는 분필 사람
  // it: pts [[x,y]…] 절대 좌표 길 · t0(cue|초) · dur · hgt 키(가까이) · h1 키(멀리) · color
  function along(pts, u) {
    const L = plen(pts); let d = u * L;
    for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); if (d <= l) { const v = d / Math.max(1e-6, l); return [M.lerp(pts[i - 1][0], pts[i][0], v), M.lerp(pts[i - 1][1], pts[i][1], v)]; } d -= l; }
    return pts[pts.length - 1];
  }
  D.nxnvc_walk = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, t0 = tt(info, it.t0, 0), du = it.dur || 6, pts = it.pts || [[0, 0], [100, 0]];
    const raw = (age - t0) / du; if (raw <= 0) return;
    const u = Math.min(1, raw), [x, y] = along(pts, u), h = M.lerp(it.hgt || 200, it.h1 || it.hgt || 200, u), ap = Math.min(1, raw * 6);
    const ph = u < 1 ? t * 6.5 : 0, sw = Math.sin(ph) * 0.42;
    ctx.save(); ctx.globalAlpha *= ap; ctx.translate(x - (it.x || 0), y - (it.y || 0));
    glow(ctx, 0, -h * 0.55, h * 0.9, 0.12);
    chalk(ctx, it.color || CH, Math.max(2.5, h * 0.03), 10);
    const hip = [0, -h * 0.46], sh = [0, -h * 0.8], head = [h * 0.02, -h * 0.9];
    ctx.beginPath(); ctx.arc(head[0], head[1], h * 0.075, 0, TAU); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(sh[0], sh[1]); ctx.lineTo(hip[0], hip[1]); ctx.stroke();
    [sw, -sw].forEach((a) => { const kx = hip[0] + Math.sin(a) * h * 0.24, ky = hip[1] + Math.cos(a) * h * 0.24, fx = kx + Math.sin(a * 0.6 - 0.15) * h * 0.24, fy = ky + Math.cos(a * 0.6) * h * 0.22;
      ctx.beginPath(); ctx.moveTo(hip[0], hip[1]); ctx.lineTo(kx, ky); ctx.lineTo(fx, fy); ctx.stroke(); });
    const bx = h * 0.2, by = -h * 0.6, bw = h * 0.3, bh = h * 0.22;            // 안은 상자 (금빛)
    ctx.beginPath(); ctx.moveTo(sh[0], sh[1] + h * 0.04); ctx.lineTo(bx - bw * 0.3, by + bh * 0.1); ctx.moveTo(sh[0], sh[1] + h * 0.06); ctx.lineTo(bx + bw * 0.1, by + bh * 0.4); ctx.stroke();
    ctx.save(); chalk(ctx, GOLD, Math.max(2.5, h * 0.025), 16); ctx.shadowColor = 'rgba(255,212,130,0.9)'; ctx.fillStyle = 'rgba(30,26,16,0.9)';
    ctx.fillRect(bx - bw / 2, by - bh / 2, bw, bh); ctx.strokeRect(bx - bw / 2, by - bh / 2, bw, bh);
    ctx.beginPath(); ctx.moveTo(bx - bw / 2 + 4, by - bh / 2 + 6); ctx.lineTo(bx + bw / 2 - 4, by - bh / 2 + 6); ctx.stroke(); ctx.restore();
    glow(ctx, bx, by, bw * 1.2, 0.3 + 0.08 * Math.sin(t * 3));
    ctx.restore();
  };
  X.SELF.nxnvc_walk = 0.01;

  // ================================================================ k91 밤길: 빛나는 칩, 앞길이 안개 속에서 휘어짐 (조각 위치 = 패널 원점 0,0)
  // it: hy 지평선 · vx 소실점 · bend(cue|초) 휘어짐 · amt 휘는 정도 · chipY 칩 y
  D.nxnvc_road = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, hy = it.hy || 400, vx = it.vx || 960, tb = tt(info, it.bend, 99), bd = E.inOutSine(seg(age, tb, tb + 1.8)) * (it.amt || 1);
    const ap = E.outCubic(seg(age, 0, 1.0));
    ctx.save(); ctx.globalAlpha *= ap;
    const N = 60, edge = (sd, v) => { const z = v, x = vx + sd * (1 - z) * 760 + bd * Math.pow(z, 2.2) * 520, y = hy + (1 - z) * (880 - hy); return [x, y]; };   // v 0 = 가까이, 1 = 지평선
    chalk(ctx, 'rgba(239,232,216,0.8)', 3.5, 8);
    [-1, 1].forEach((sd) => { ctx.beginPath(); for (let q = 0; q <= N; q++) { const [x, y] = edge(sd, q / N * 0.96); q ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); });
    ctx.shadowBlur = 0;
    for (let q = 0; q < 14; q++) {                                         // 가운데 점선 (다가옴)
      const v0 = ((q / 14) + (t * 0.06) % (1 / 14)) % 1, v1 = v0 + 0.025; if (v1 > 0.95) continue;
      const [a1, b1] = edge(0, v0), [a2, b2] = edge(0, v1); ctx.strokeStyle = `rgba(232,199,90,${0.7 * (1 - v0)})`; ctx.lineWidth = 6 * (1 - v0) + 1; ctx.beginPath(); ctx.moveTo(a1, b1); ctx.lineTo(a2, b2); ctx.stroke();
    }
    const fg = ctx.createLinearGradient(0, hy - 120, 0, hy + 200); fg.addColorStop(0, 'rgba(120,130,140,0)'); fg.addColorStop(0.45, `rgba(150,158,166,${0.32 + 0.2 * bd})`); fg.addColorStop(1, 'rgba(120,130,140,0)');
    ctx.fillStyle = fg; ctx.fillRect(0, hy - 120, 1920, 320);
    for (let q = 0; q < 5; q++) { const x = ((t * (10 + q * 4) + q * 420) % 2400) - 240, y = hy - 40 + q * 22; glow(ctx, x, y, 260, 0.06, '190,198,206'); }
    const [cxp, cyp] = edge(0, it.chipV == null ? 0.36 : it.chipV);
    glow(ctx, cxp, cyp - 40, 220, 0.28 + 0.06 * Math.sin(t * 2.2));
    ctx.save(); ctx.translate(cxp, cyp - 40); ctx.scale(1, 0.62); chip(ctx, 110, { lit: 1, label: 'GPU' }); ctx.restore();
    ctx.restore();
  };
  X.SELF.nxnvc_road = 0.01;

  // ================================================================ k92 매장 선반: 그래픽카드 상자가 날개를 달고 날아감
  // it: sell(cue|초) 날기 시작 · rate 초당 상자 수(점점 빨라짐) · w 선반 폭
  D.nxnvc_shelf = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ts = tt(info, it.sell, 1), W = it.w || 860, rows = 3, cols = 7, bw = 96, bh = 72, ap = E.outCubic(seg(age, 0, 0.8));
    ctx.save(); ctx.globalAlpha *= ap;
    chalk(ctx, CH, 4); ctx.strokeRect(-W / 2, -rows * 130 + 20, W, rows * 130);
    for (let r = 0; r < rows; r++) { const y = 20 - r * 130; ctx.beginPath(); ctx.moveTo(-W / 2, y); ctx.lineTo(W / 2, y); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(-W / 2 + 20, 20); ctx.lineTo(-W / 2 + 20, 70); ctx.moveTo(W / 2 - 20, 20); ctx.lineTo(W / 2 - 20, 70); ctx.stroke();
    ctx.shadowBlur = 0;
    const N = rows * cols, rate = it.rate || 2.2, el = Math.max(0, age - ts), gone = (i) => { const ord = (i * 7) % N; return ts + Math.pow(ord / rate, 0.85) * 0.9; };
    for (let i = 0; i < N; i++) {
      const c = i % cols, r = Math.floor(i / cols), x0 = -W / 2 + 60 + c * ((W - 120) / (cols - 1)), y0 = 20 - r * 130 - bh / 2 - 4;
      const tg = gone(i), f = seg(age, tg, tg + 2.2), back = (age - tg) > 2.6 ? seg(age, tg + 2.6, tg + 3.0) * (1 - seg(age, tg + 3.4, tg + 5.6)) : 0;
      const draw = (x, y, s, a, wing) => {
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.globalAlpha *= a;
        ctx.fillStyle = 'rgba(20,22,28,0.95)'; ctx.fillRect(-bw / 2, -bh / 2, bw, bh); ctx.strokeStyle = 'rgba(239,232,216,0.85)'; ctx.lineWidth = 2.4; ctx.strokeRect(-bw / 2, -bh / 2, bw, bh);
        ctx.beginPath(); ctx.arc(-bw * 0.16, 0, bh * 0.24, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(bw * 0.2, 0, bh * 0.24, 0, TAU); ctx.stroke();
        ctx.fillStyle = 'rgba(232,199,90,0.85)'; ctx.fillRect(-bw / 2, bh / 2 - 8, bw, 6);
        if (wing > 0) { const fl = Math.sin(t * 16 + i) * 0.5 + 0.5; ctx.strokeStyle = `rgba(232,199,90,${0.95 * wing})`; ctx.lineWidth = 3; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(255,212,130,0.8)';
          [-1, 1].forEach((sd) => { ctx.beginPath(); ctx.moveTo(sd * bw * 0.1, -bh / 2); ctx.quadraticCurveTo(sd * bw * 0.6, -bh / 2 - 40 - 30 * fl, sd * bw * 0.85, -bh / 2 - 6 + 30 * fl); ctx.quadraticCurveTo(sd * bw * 0.5, -bh / 2 - 6, sd * bw * 0.1, -bh / 2); ctx.stroke(); }); }
        ctx.restore();
      };
      if (f <= 0) { draw(x0, y0, 1, 1, 0); continue; }
      if (f < 1) { const u = E.inOutSine(f), x = x0 + u * (900 + c * 40), y = y0 - u * (620 + r * 40) - Math.sin(u * 3) * 40; draw(x, y, 1 - 0.45 * u, 1 - seg(f, 0.75, 1), 1); }
      if (back > 0) draw(x0, y0, 1, back, 0);
    }
    ctx.restore();
  };
  X.SELF.nxnvc_shelf = 0.01;

  // ================================================================ k93 · k94 · k102 채굴 선반
  // it: n 카드 수(한 줄) · tiers 줄 수 · done 처음부터 다 그려짐 · solve(cue|초) 문제를 풀고 동전이 떨어지기 시작 · stop(cue) 얼어붙음(팬 멈춤, 동전 공중에 멈춤, 푸르게)
  //     off(cue) 불이 한꺼번에 꺼짐 · fade(cue) 흐려지며 사라짐 · pile [x,y] 동전 무더기 자리(조각 기준)
  D.nxnvc_rig = (ctx, it, k, age, info) => {
    const tg = info ? info.t : age, n = it.n || 6, tiers = it.tiers || 2, cw = 70, chh = 190, gx = 92, W = n * gx + 40, TH = chh + 60;
    const dp = it.done ? 1 : E.inOutSine(seg(age, 0, 1.4)), tsv = it.done ? (it.solve != null ? tt(info, it.solve, -10) : -10) : tt(info, it.solve, 1.5), tst = tt(info, it.stop, 99), tof = tt(info, it.off, 99), tfd = tt(info, it.fade, 99);
    const frz = seg(age, tst, tst + 1.4), off = seg(age, tof, tof + 0.35), fd = 1 - 0.75 * seg(age, tfd, tfd + 1.2);
    const tEff = age < tst ? age : tst + (1 - Math.exp(-(age - tst) * 1.6)) / 1.6;   // 멈출 때 시간이 느려짐 (얼어붙음)
    const spin = (tEff) * 9 * (1 - off);
    ctx.save(); ctx.globalAlpha *= fd;
    const col = frz > 0 ? `rgba(${Math.round(M.lerp(239, 190, frz))},${Math.round(M.lerp(232, 214, frz))},${Math.round(M.lerp(216, 236, frz))},0.9)` : CH;
    chalk(ctx, col, 4);
    paths(ctx, [[[-W / 2, -tiers * TH], [-W / 2, 20]], [[W / 2, -tiers * TH], [W / 2, 20]], ...Array.from({ length: tiers + 1 }, (_, r) => [[-W / 2, -r * TH], [W / 2, -r * TH]])], dp);
    ctx.shadowBlur = 0;
    for (let r = 0; r < tiers; r++) for (let j = 0; j < n; j++) {
      const f = it.done ? 1 : seg(dp, 0.4 + (r * n + j) / (tiers * n) * 0.5, 0.5 + (r * n + j) / (tiers * n) * 0.5); if (f <= 0) continue;
      const x = -W / 2 + 20 + gx / 2 + j * gx, y = -r * TH - chh / 2 - 12;
      ctx.save(); ctx.globalAlpha *= f; ctx.translate(x, y); ctx.rotate(Math.PI / 2);
      gcard(ctx, chh, cw, { lit: (1 - frz) * (1 - off) * (0.35 + 0.25 * Math.sin(tg * 3 + j + r)), spin: spin + j, lw: 2.2 }); ctx.restore();
      const led = (1 - off) * (0.4 + 0.6 * Math.max(0, Math.sin(tEff * 6 + j * 1.7 + r)));
      ctx.fillStyle = frz > 0.5 ? `rgba(150,196,230,${0.8 * led})` : `rgba(120,230,150,${0.85 * led})`; ctx.beginPath(); ctx.arc(x, -r * TH - 8, 4, 0, TAU); ctx.fill();
      if (led > 0.2) glow(ctx, x, -r * TH - 8, 14, 0.4 * led, frz > 0.5 ? '150,196,230' : '120,230,150');
    }
    // 위: 계산 문제 상자 (16진수가 흘러가다 풀리면 금빛)
    const by = -tiers * TH - 80, ps = seg(age, tsv, tsv + 0.6);
    if (dp > 0.6) { ctx.save(); ctx.globalAlpha *= seg(dp, 0.6, 1) * (1 - off * 0.6);
      ctx.fillStyle = 'rgba(10,11,14,0.95)'; ctx.fillRect(-240, by - 36, 480, 64); chalk(ctx, ps > 0 && frz < 0.5 ? GOLD : 'rgba(239,232,216,0.7)', 2.5, ps > 0 ? 12 : 0); ctx.strokeRect(-240, by - 36, 480, 64);
      ctx.shadowBlur = 0; const hx = '0123456789abcdef', r = M.rng(Math.floor(tEff * 8) + 3); let s = ''; for (let q = 0; q < 16; q++) s += hx[Math.floor(r() * 16)];
      txt(ctx, frz > 0.6 ? '0000 0000 0000 0000' : s.replace(/(.{4})/g, '$1 ').trim(), 0, by + 10, { font: 'sans', weight: 700, size: 30, color: ps > 0 && frz < 0.5 ? GOLD : GRAY }); ctx.restore(); }
    // 동전: 문제 상자에서 하나씩 튀어나와 무더기로 (stop 뒤엔 공중에 멈춤)
    const pile = it.pile || [W / 2 + 200, 10];
    if (age > tsv) {
      const period = 0.55, nC = Math.floor((tEff - tsv) / period);
      for (let q = Math.max(0, nC - 8); q <= nC; q++) {
        const born = tsv + q * period, u = Math.min(1, (tEff - born) / 1.3); if (u < 0) continue;
        const x0 = 200 + (q % 3) * 14, y0 = by, x = M.lerp(x0, pile[0] + ((q * 37) % 60) - 30, u), y = M.lerp(y0, pile[1] - 14, u * u) - Math.sin(u * Math.PI) * 120;
        if (u < 1) { ctx.save(); ctx.translate(x, y); coin(ctx, 22, (1 - off) * (frz > 0 ? 1 - 0.3 * frz : 1), Math.abs(Math.cos(tEff * 6 + q))); ctx.restore(); }
      }
      const heap = Math.min(it.heap || 18, Math.floor((tEff - tsv) / period * 0.9));                                  // 무더기
      for (let q = 0; q < heap; q++) { const rr = Math.floor(Math.sqrt(q * 2)), x = pile[0] + ((q * 41) % 90) - 45 + rr * 2, y = pile[1] - 4 - rr * 7;
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.45); coin(ctx, 24, 0.95 * (1 - 0.6 * off) * (1 - 0.35 * frz)); ctx.restore(); }
    }
    ctx.restore();
  };
  X.SELF.nxnvc_rig = 0.01;

  // ================================================================ 실제 주가 선 (나스닥 일별 종가, 분할 반영) · 골짜기 땅
  // it: v [값…] · w h · lo hi (세로 범위, 없으면 자동) · draw(cue|초) · dur 그려지는 시간 · fill 아래를 어두운 땅으로 · color
  //     marks [[번호, 글, cue|초, 색, dy, 크기, 사라지는 cue]] · drop [i0, i1, cue] 붉게 · bot [번호, cue] 바닥 점이 빛남 · done 처음부터 다 그려짐 · dim 0~1
  D.nxnvc_line = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, V = it.v || [0, 1], w = it.w || 1500, h = it.h || 560, n = V.length;
    const lo = it.lo == null ? Math.min(...V) : it.lo, hi = it.hi == null ? Math.max(...V) : it.hi;
    const P = (i) => [-w / 2 + w * i / (n - 1), h / 2 - h * (V[i] - lo) / (hi - lo)];
    const td = it.done ? -99 : tt(info, it.draw, 0), p = it.done ? 1 : E.inOutSine(seg(age, td, td + (it.dur || 2.4))), m = Math.max(1, Math.floor(p * (n - 1)));
    ctx.save(); ctx.globalAlpha *= (1 - (it.dim || 0));
    if (it.fill) {                                                        // 골짜기 땅: 선 아래를 어둡게 채우고 위로 안개
      ctx.beginPath(); ctx.moveTo(P(0)[0], h / 2 + 400); for (let i = 0; i <= m; i++) ctx.lineTo(...P(i)); ctx.lineTo(P(m)[0], h / 2 + 400); ctx.closePath();
      const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2 + 300); g.addColorStop(0, 'rgba(40,36,30,0.95)'); g.addColorStop(1, 'rgba(8,8,10,1)'); ctx.fillStyle = g; ctx.fill();
    }
    chalk(ctx, it.color || 'rgba(239,232,216,0.95)', it.lw || 4, 12);
    ctx.beginPath(); for (let i = 0; i <= m; i++) { const [x, y] = P(i); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke();
    if (it.drop) { const [i0, i1, c] = it.drop, f = seg(age, tt(info, c, 0), tt(info, c, 0) + 0.6); if (f > 0 && m >= i1) {
      ctx.save(); chalk(ctx, RED, 7, 18); ctx.shadowColor = 'rgba(208,101,91,0.9)'; ctx.beginPath(); const [a, b] = P(i0), [c2, d2] = P(i1); ctx.moveTo(a, b); ctx.lineTo(M.lerp(a, c2, f), M.lerp(b, d2, f)); ctx.stroke(); ctx.restore(); } }
    if (m < n - 1) { const [x, y] = P(m); glow(ctx, x, y, 40, 0.7); }
    if (it.bot) { const [bi, bc] = it.bot, f = seg(age, tt(info, bc, 0), tt(info, bc, 0) + 0.9); if (f > 0) { const [x, y] = P(bi);
      glow(ctx, x, y, 140, 0.28 * f * (0.8 + 0.2 * Math.sin(t * 2))); ctx.fillStyle = `rgba(232,199,90,${f})`; ctx.beginPath(); ctx.arc(x, y, 10, 0, TAU); ctx.fill(); } }
    ctx.shadowBlur = 0;
    (it.marks || []).forEach(([i, s, c, colr, dy, sz, oc]) => { const f = seg(age, tt(info, c, 0), tt(info, c, 0) + 0.5) * (oc == null ? 1 : 1 - seg(age, tt(info, oc, 99), tt(info, oc, 99) + 0.4)); if (f <= 0) return; const [x, y] = P(i);
      ctx.save(); ctx.globalAlpha *= f; ctx.fillStyle = colr || LIGHT; ctx.beginPath(); ctx.arc(x, y, 7, 0, TAU); ctx.fill();
      ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 1.5; ctx.setLineDash([5, 7]); ctx.beginPath(); ctx.moveTo(x, y + (dy < 0 ? -12 : 12)); ctx.lineTo(x, y + (dy || -60) * 0.7); ctx.stroke(); ctx.setLineDash([]);
      txt(ctx, s, x, y + (dy || -60), { size: sz || 38, color: colr || LIGHT }); ctx.restore(); });
    ctx.restore();
  };
  X.SELF.nxnvc_line = 0.01;

  // ================================================================ k100 계약서가 둘로 찢어짐
  // it: w h · tear(cue) · title 맨 위 글
  D.nxnvc_tear = (ctx, it, k, age, info) => {
    const w = it.w || 420, h = it.h || 560, tr = tt(info, it.tear, 2), u = E.inOutCubic(seg(age, tr, tr + 1.4)), ap = E.outCubic(seg(age, 0, 0.6));
    const r = M.rng(4), jag = []; for (let q = 0; q <= 14; q++) jag.push([(r() - 0.5) * 34, -h / 2 + h * q / 14]);
    ctx.save(); ctx.globalAlpha *= ap * (1 - seg(u, 0.75, 1) * 0.6);
    [-1, 1].forEach((sd) => {
      ctx.save(); ctx.translate(sd * u * 120, u * u * 160); ctx.rotate(sd * u * 0.22);
      ctx.beginPath(); ctx.moveTo(sd * w / 2, -h / 2); jag.forEach(([x, y]) => ctx.lineTo(x, y)); ctx.lineTo(sd * w / 2, h / 2); ctx.closePath();
      ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.fillStyle = '#ddd5c2'; ctx.fill(); ctx.restore();
      ctx.save(); ctx.clip(); ctx.fillStyle = 'rgba(60,55,45,0.28)';
      for (let q = 0; q < 16; q++) { const y = -h / 2 + 120 + q * 22; if (y > h / 2 - 110) break; ctx.fillRect(-w / 2 + 40, y, (w - 80) * (q % 5 === 4 ? 0.6 : 1), 7); }
      ctx.strokeStyle = 'rgba(40,36,30,0.75)'; ctx.lineWidth = 2; [-w * 0.25, w * 0.25].forEach((sx) => { ctx.beginPath(); ctx.moveTo(sx - 80, h / 2 - 70); ctx.lineTo(sx + 80, h / 2 - 70); ctx.stroke(); });
      ctx.strokeStyle = 'rgba(40,60,110,0.8)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(-w * 0.25 - 60, h / 2 - 80); ctx.bezierCurveTo(-w * 0.25 - 20, h / 2 - 120, -w * 0.25 + 10, h / 2 - 60, -w * 0.25 + 60, h / 2 - 92); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(w * 0.25 - 60, h / 2 - 84); ctx.bezierCurveTo(w * 0.25 - 30, h / 2 - 110, w * 0.25, h / 2 - 66, w * 0.25 + 56, h / 2 - 96); ctx.stroke();
      X.text(ctx, it.title || 'AGREEMENT', 0, -h / 2 + 70, { font: 'serif', size: 34, color: '#2b2822', weight: 800 });
      ctx.restore(); ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxnvc_tear = 0.01;

  // ================================================================ k101 창고에 상자가 쌓임
  // it: w h 창고 · pile(cue|초) 쌓이기 시작 · n 상자 수 · rate
  D.nxnvc_boxes = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 760, H = it.h || 420, tp = tt(info, it.pile, 1), n = it.n || 34, dp = E.inOutSine(seg(age, 0, 1.2));
    ctx.save(); chalk(ctx, CH, 4);
    paths(ctx, [[[-W / 2 - 40, 0], [W / 2 + 40, 0]], [[-W / 2, 0], [-W / 2, -H], [0, -H - 120], [W / 2, -H], [W / 2, 0]], [[-W * 0.12, 0], [-W * 0.12, -H * 0.45], [W * 0.12, -H * 0.45], [W * 0.12, 0]]], dp);
    ctx.shadowBlur = 0;
    const bw = 84, bh = 62, per = Math.floor((W - 70) / bw);
    for (let i = 0; i < n; i++) {
      const st = tp + i * (it.rate || 0.11), f = seg(age, st, st + 0.5); if (f <= 0) continue;
      const c = i % per, r = Math.floor(i / per), x = -W / 2 + 20 + bw / 2 + c * bw + (r % 2) * 18, y = -bh / 2 - r * bh, yy = y - (1 - E.outBack(f)) * 300;
      ctx.save(); ctx.translate(x, yy); ctx.fillStyle = 'rgba(30,28,24,0.96)'; ctx.fillRect(-bw / 2 + 3, -bh / 2, bw - 6, bh);
      ctx.strokeStyle = 'rgba(239,232,216,0.8)'; ctx.lineWidth = 2.2; ctx.strokeRect(-bw / 2 + 3, -bh / 2, bw - 6, bh);
      ctx.beginPath(); ctx.arc(-10, 2, 14, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(18, 2, 14, 0, TAU); ctx.stroke();
      ctx.fillStyle = 'rgba(208,101,91,0.7)'; ctx.fillRect(-bw / 2 + 3, -bh / 2, bw - 6, 7); ctx.restore();
      if (f > 0.9 && f < 1) { ctx.fillStyle = 'rgba(200,190,170,0.25)'; ctx.beginPath(); ctx.ellipse(x, y + bh / 2, 60, 10, 0, 0, TAU); ctx.fill(); }
    }
    ctx.restore();
  };
  X.SELF.nxnvc_boxes = 0.01;

  // ================================================================ k105 GPU 두 개: 빠른 칩 · 큰 메모리 · 굵어지는 연결
  // it: d 칩 사이 거리 · gpu(cue) 칩이 커지며 빛남 · mem(cue) 옆에 메모리 탑이 솟음 · link(cue) 연결 · fast(cue) 연결이 굵어지고 빛 알갱이가 많아짐
  D.nxnvc_link = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, d = it.d || 760, tg = tt(info, it.gpu, 0.5), tm = tt(info, it.mem, 99), tl = tt(info, it.link, 99), tf = tt(info, it.fast, 99);
    const pg = E.outBack(seg(age, tg, tg + 0.7)), pm = E.outCubic(seg(age, tm, tm + 0.9)), pl = E.inOutSine(seg(age, tl, tl + 0.8)), pf = E.inOutSine(seg(age, tf, tf + 1.2));
    const ap = E.outCubic(seg(age, 0, 0.6));
    ctx.save(); ctx.globalAlpha *= ap;
    const xs = [-d / 2, d / 2], s = 170 * (1 + 0.15 * pg);
    if (pl > 0) {                                                          // 연결 (점선 → 굵은 금빛 다발)
      const x0 = xs[0] + s / 2 + 14, x1 = xs[1] - s / 2 - 14, xe = M.lerp(x0, x1, pl);
      ctx.save(); if (pf <= 0) ctx.setLineDash([8, 10]); chalk(ctx, pf > 0 ? GOLD : CH, 3 + 22 * pf, 8 + 22 * pf); if (pf > 0) ctx.shadowColor = 'rgba(255,212,130,0.9)';
      ctx.beginPath(); ctx.moveTo(x0, 0); ctx.lineTo(xe, 0); ctx.stroke(); ctx.restore();
      const np = Math.round(6 + 60 * pf), r = M.rng(8); ctx.shadowBlur = 0;
      for (let q = 0; q < np; q++) { const u = (t * (0.3 + 1.2 * pf) + r()) % 1, sd = r() < 0.5 ? 1 : -1, x = sd > 0 ? M.lerp(x0, x1, u) : M.lerp(x1, x0, u), y = (r() - 0.5) * (6 + 22 * pf);
        if ((sd > 0 ? x : x) > xe && sd > 0) continue; ctx.fillStyle = `rgba(255,236,190,${0.9 * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(x, y, 2.5 + 1.5 * pf, 0, TAU); ctx.fill(); }
    }
    xs.forEach((x, j) => {
      ctx.save(); ctx.translate(x, 0); chip(ctx, s, { lit: 0.4 + 0.6 * pg, label: 'GPU' }); ctx.restore();
      if (pm > 0) for (let q = 0; q < 4; q++) {                                // 메모리 탑 (칩 둘레 넷)
        const mx = x + (q < 2 ? -1 : 1) * (s / 2 + 46), my = (q % 2 ? 1 : -1) * 60, hh = 90 * pm;
        ctx.save(); ctx.fillStyle = 'rgba(20,22,28,0.95)'; ctx.fillRect(mx - 22, my - hh / 2, 44, hh); chalk(ctx, TEAL, 2.5, 8); ctx.strokeRect(mx - 22, my - hh / 2, 44, hh);
        for (let l = 1; l < 6; l++) { ctx.beginPath(); ctx.moveTo(mx - 22, my - hh / 2 + hh * l / 6); ctx.lineTo(mx + 22, my - hh / 2 + hh * l / 6); ctx.stroke(); } ctx.restore();
      }
    });
    ctx.restore();
  };
  X.SELF.nxnvc_link = 0.01;

  // ================================================================ k107 수천 개의 GPU 점이 한 몸처럼
  // it: w h · n 점 수 · link(cue) 선이 이어짐 · beat(cue) 한 몸처럼 맥박 · dim(cue) 흐려짐
  D.nxnvc_mesh = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1500, h = it.h || 640, n = it.n || 900, tl = tt(info, it.link, 1), tb = tt(info, it.beat, 99), tdm = tt(info, it.dim, 99);
    const key = `mesh${n}${w}${h}`, G = cache[key] || (cache[key] = (() => {
      const r = M.rng(17), cols = Math.round(Math.sqrt(n * w / h)), rows = Math.ceil(n / cols), pts = [];
      for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) { if (pts.length >= n) break; pts.push([(-0.5 + (i + 0.5 + (r() - 0.5) * 0.7) / cols) * w, (-0.5 + (j + 0.5 + (r() - 0.5) * 0.7) / rows) * h, r()]); }
      const edges = []; pts.forEach((p, a) => { const i = a % cols, j = Math.floor(a / cols); [[1, 0], [0, 1], [1, 1]].forEach(([di, dj]) => { const b = (j + dj) * cols + i + di; if (i + di < cols && b < pts.length) edges.push([a, b]); }); });
      return { pts, edges, cols };
    })());
    const ap = E.outCubic(seg(age, 0, 0.8)), dm = 1 - 0.75 * seg(age, tdm, tdm + 0.8);
    ctx.save(); ctx.globalAlpha *= ap * dm; ctx.shadowBlur = 0;
    const lp = seg(age, tl, tl + 2.2), bt = seg(age, tb, tb + 0.5);
    if (lp > 0) {
      ctx.lineWidth = 1.2;
      G.edges.forEach(([a, b]) => { const p = G.pts[a], q = G.pts[b], d = (Math.hypot(p[0], p[1]) / (w * 0.6)); const f = seg(lp, d * 0.7, d * 0.7 + 0.3); if (f <= 0) return;
        const pulse = bt > 0 ? 0.5 + 0.5 * Math.sin(t * 4 - Math.hypot(p[0], p[1]) * 0.004) : 0;
        ctx.strokeStyle = `rgba(232,199,90,${(0.22 + 0.35 * pulse * bt) * f})`; ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(M.lerp(p[0], q[0], f), M.lerp(p[1], q[1], f)); ctx.stroke(); });
    }
    G.pts.forEach(([x, y, r]) => { const pulse = bt > 0 ? 0.5 + 0.5 * Math.sin(t * 4 - Math.hypot(x, y) * 0.004) : 0.5 + 0.5 * Math.sin(t * (1 + r * 2) + r * 9);
      const lit = lp > 0 ? 0.55 + 0.45 * lp : 0.5;
      ctx.fillStyle = `rgba(${lp > 0.5 ? '255,226,160' : '200,214,224'},${(0.35 + 0.65 * pulse) * lit})`; ctx.fillRect(x - 2.4, y - 2.4, 4.8, 4.8); });
    if (bt > 0) glow(ctx, 0, 0, Math.max(w, h) * 0.55, 0.10 * bt * (0.8 + 0.2 * Math.sin(t * 4)));
    ctx.restore();
  };
  X.SELF.nxnvc_mesh = 0.01;

  // ================================================================ k108 칩 다이: 금빛 텐서코어 칸 → 확대하면 스위치
  // it: dsz 다이 크기 (s 는 엔진 배율) · tc(cue) 텐서코어 칸이 켜짐 · sw(cue) 확대 자리의 스위치가 켜고 꺼짐 · sx sy 스위치 자리(조각 기준) · ss 스위치 크기
  D.nxnvc_die = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, S = it.dsz || 620, ttc = tt(info, it.tc, 99), tsw = tt(info, it.sw, 99), dp = E.inOutSine(seg(age, 0, 1.4));
    const ptc = seg(age, ttc, ttc + 1.4), psw = seg(age, tsw - 0.4, tsw + 0.6), C = 8, R = 6, gx = S / C, gy = S * 0.8 / R;
    ctx.save();
    ctx.fillStyle = 'rgba(14,16,22,0.96)'; ctx.fillRect(-S / 2 - 30, -S * 0.4 - 30, S + 60, S * 0.8 + 60);
    chalk(ctx, CH, 4); paths(ctx, [[[-S / 2 - 30, -S * 0.4 - 30], [S / 2 + 30, -S * 0.4 - 30], [S / 2 + 30, S * 0.4 + 30], [-S / 2 - 30, S * 0.4 + 30], [-S / 2 - 30, -S * 0.4 - 30]]], dp);
    ctx.shadowBlur = 0;
    for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {                  // 계산 묶음 (SM): 작은 칸들 + 텐서코어 4칸
      const f = seg(dp, 0.3 + (r * C + c) / (R * C) * 0.6, 0.4 + (r * C + c) / (R * C) * 0.6); if (f <= 0) continue;
      const x = -S / 2 + c * gx + 6, y = -S * 0.4 + r * gy + 6, ww = gx - 12, hh = gy - 12;
      ctx.globalAlpha = f; ctx.strokeStyle = 'rgba(239,232,216,0.5)'; ctx.lineWidth = 1.4; ctx.strokeRect(x, y, ww, hh);
      ctx.fillStyle = 'rgba(150,196,214,0.25)'; for (let q = 0; q < 8; q++) ctx.fillRect(x + 6 + (q % 4) * (ww - 12) / 4, y + 6 + Math.floor(q / 4) * 12, (ww - 12) / 4 - 4, 8);
      const on = seg(ptc, (r * C + c) / (R * C) * 0.5, (r * C + c) / (R * C) * 0.5 + 0.3);
      for (let q = 0; q < 4; q++) { const tx = x + 6 + (q % 2) * (ww - 12) / 2, ty = y + hh * 0.48 + Math.floor(q / 2) * (hh * 0.25), tw = (ww - 12) / 2 - 5, th = hh * 0.2;
        ctx.fillStyle = on > 0 ? `rgba(232,199,90,${0.35 + 0.5 * on * (0.75 + 0.25 * Math.sin(t * 4 + q + c))})` : 'rgba(239,232,216,0.12)'; ctx.fillRect(tx, ty, tw, th);
        if (on > 0.5) { ctx.strokeStyle = `rgba(20,16,8,${0.8 * on})`; ctx.lineWidth = 1.4; const cx2 = tx + tw / 2, cy2 = ty + th / 2, z = Math.min(tw, th) * 0.25;
          ctx.beginPath(); ctx.moveTo(cx2 - z, cy2 - z); ctx.lineTo(cx2 + z, cy2 + z); ctx.moveTo(cx2 + z, cy2 - z); ctx.lineTo(cx2 - z, cy2 + z); ctx.stroke(); } }
      ctx.globalAlpha = 1;
    }
    if (ptc > 0) glow(ctx, 0, 0, S * 0.7, 0.08 * ptc);
    if (psw > 0) {                                                           // 확대 자리: 켜고 끄는 스위치 (작게 그려 두고 카메라가 다가감)
      const sx = it.sx || 0, sy = it.sy || 0, ss = it.ss || 40, onv = E.inOutSine(M.clamp(0.5 + 1.6 * Math.sin((age - tsw) * 2.4))), onoff = onv > 0.5 ? 1 : 0;
      ctx.save(); ctx.translate(sx, sy); ctx.globalAlpha *= psw;
      ctx.fillStyle = 'rgba(8,9,12,0.97)'; ctx.fillRect(-ss * 1.4, -ss, ss * 2.8, ss * 2);
      chalk(ctx, CH, ss * 0.06, 6); ctx.strokeRect(-ss * 1.4, -ss, ss * 2.8, ss * 2);
      ctx.beginPath(); ctx.moveTo(-ss * 1.2, ss * 0.3); ctx.lineTo(-ss * 0.5, ss * 0.3); ctx.moveTo(ss * 0.5, ss * 0.3); ctx.lineTo(ss * 1.2, ss * 0.3); ctx.stroke();
      ctx.beginPath(); ctx.arc(-ss * 0.5, ss * 0.3, ss * 0.08, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(ss * 0.5, ss * 0.3, ss * 0.08, 0, TAU); ctx.stroke();
      const an = -0.55 * (1 - onv); ctx.save(); chalk(ctx, onoff ? GOLD : CH, ss * 0.07, 4 + 8 * onv); if (onoff) ctx.shadowColor = 'rgba(255,212,130,0.9)';
      ctx.beginPath(); ctx.moveTo(-ss * 0.5, ss * 0.3); ctx.lineTo(-ss * 0.5 + Math.cos(an) * ss, ss * 0.3 + Math.sin(an) * ss); ctx.stroke(); ctx.restore();
      ctx.shadowBlur = 0; txt(ctx, onoff ? '켜짐 1' : '꺼짐 0', 0, -ss * 0.45, { font: 'sans', weight: 700, size: ss * 0.32, color: onoff ? GOLD : GRAY });
      glow(ctx, ss * 0.5, ss * 0.3, ss * 0.5, 0.5 * onv);
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxnvc_die = 0.01;
  // ================================================================ k85 빅뱅: 가운데서 빛 알갱이가 사방으로 터져 나가고, 핵이 천천히 가라앉음 (번쩍임 없이 서서히)
  // it: at(cue|초) · n · R 퍼지는 반지름
  D.nxnvc_bang = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.at, 0.5), n = it.n || 320, R = it.R || 900, el = age - ta; if (el <= 0) return;
    const key = `bang${n}`, P = cache[key] || (cache[key] = (() => { const r = M.rng(85); return Array.from({ length: n }, () => ({ a: r() * TAU, v: 0.25 + r() * 0.75, s: 1 + r() * 2.6, c: r(), ph: r() * TAU })); })());
    const core = seg(el, 0, 0.9) * (1 - 0.55 * seg(el, 1.2, 4));
    ctx.save(); ctx.globalCompositeOperation = 'screen';
    glow(ctx, 0, 0, 140 + 260 * E.outCubic(seg(el, 0, 2.5)), 0.5 * core); glow(ctx, 0, 0, 60, 0.8 * core, '255,246,224');
    ctx.shadowBlur = 0;
    P.forEach((p) => {
      const d = R * p.v * (1 - Math.exp(-el * 0.9)) + el * 6 * p.v, x = Math.cos(p.a) * d, y = Math.sin(p.a) * d * 0.72, f = Math.min(1, el * 3) * (1 - 0.6 * seg(d, R * 0.5, R));
      const tw = 0.6 + 0.4 * Math.sin(t * 3 + p.ph); ctx.fillStyle = p.c < 0.6 ? `rgba(255,222,150,${0.85 * f * tw})` : `rgba(220,232,255,${0.7 * f * tw})`;
      const tl = Math.min(26, 30 * Math.exp(-el * 0.8) * p.v); ctx.strokeStyle = ctx.fillStyle; ctx.lineWidth = p.s; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - Math.cos(p.a) * tl, y - Math.sin(p.a) * tl * 0.72); ctx.stroke();
    });
    ctx.restore();
  };
  X.SELF.nxnvc_bang = 0.01;

  // ================================================================ k101 · k107 가로 막대 (전망 점선 ↔ 실제 · 따라잡아 넘어섬)
  // it: rows [[이름, 최댓값 기준 값, 'gold'|'gray'|'ghost', [[cue|초, 값]…], 값 글]] · max · w 막대 최대 길이 · rh 줄 간격 · bh 굵기 · gap [위 줄, 아래 줄, cue] 붉은 모자람 표시
  D.nxnvc_race = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, Rr = it.rows || [], mx = it.max || 100, W = it.w || 900, rh = it.rh || 150, bh = it.bh || 70, ap = E.outCubic(seg(age, 0, 0.6));
    const valAt = (st) => { let v = 0; st.forEach(([c, val], i) => { const t0 = tt(info, c, 0), u = E.inOutCubic(seg(age, t0, t0 + 1.1)); const prev = i ? st[i - 1][1] : 0; if (u > 0) v = M.lerp(prev, val, u); }); return v; };
    ctx.save(); ctx.globalAlpha *= ap;
    chalk(ctx, 'rgba(239,232,216,0.6)', 3, 0); ctx.beginPath(); ctx.moveTo(0, -rh * 0.4 - bh); ctx.lineTo(0, (Rr.length - 1) * rh + bh); ctx.stroke();
    const ends = [];
    Rr.forEach(([lab, , sty, st, vs], i) => {
      const y = i * rh, v = valAt(st), L = W * v / mx; ends.push([L, y]);
      txt(ctx, lab, -24, y + 16, { size: it.ls || 54, color: sty === 'gold' ? GOLD : LIGHT, align: 'right' });
      if (L <= 1) return;
      ctx.save();
      if (sty === 'ghost') { ctx.setLineDash([12, 9]); chalk(ctx, 'rgba(239,232,216,0.7)', 3, 0); ctx.strokeRect(0, y - bh / 2, L, bh); }
      else { const rgb = sty === 'gold' ? '232,199,90' : '170,166,156', g = ctx.createLinearGradient(0, 0, L, 0); g.addColorStop(0, `rgba(${rgb},0.35)`); g.addColorStop(1, `rgba(${rgb},0.85)`);
        ctx.fillStyle = g; ctx.fillRect(0, y - bh / 2, L, bh); ctx.strokeStyle = `rgba(${rgb},1)`; ctx.lineWidth = 3; ctx.shadowBlur = sty === 'gold' ? 16 : 0; ctx.shadowColor = 'rgba(255,212,130,0.7)'; ctx.strokeRect(0, y - bh / 2, L, bh); }
      ctx.restore();
      if (vs && v > 0) txt(ctx, vs, L + 22, y + 16, { size: it.vs || 48, color: sty === 'gold' ? GOLD : GRAY, align: 'left', alpha: seg(v, 0.95 * st[st.length - 1][1], st[st.length - 1][1]) });
    });
    if (it.gap) { const [a, b, c] = it.gap, f = seg(age, tt(info, c, 0), tt(info, c, 0) + 0.6); if (f > 0 && ends[a] && ends[b]) {
      const x0 = Math.min(ends[a][0], ends[b][0]), x1 = Math.max(ends[a][0], ends[b][0]), y = (ends[a][1] + ends[b][1]) / 2;
      ctx.save(); ctx.globalAlpha *= f; chalk(ctx, RED, 4, 12); ctx.shadowColor = 'rgba(208,101,91,0.8)'; ctx.setLineDash([8, 8]);
      ctx.beginPath(); ctx.moveTo(x0, ends[1][1] - bh / 2 - 10); ctx.lineTo(x1, ends[1][1] - bh / 2 - 10); ctx.stroke(); ctx.setLineDash([]);
      ctx.beginPath(); ctx.moveTo(x1, ends[0][1] + bh / 2); ctx.lineTo(x1, ends[1][1] + bh / 2); ctx.stroke(); ctx.restore(); void y; } }
    ctx.restore(); void t;
  };
  X.SELF.nxnvc_race = 0.01;
})();
