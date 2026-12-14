// 오픈AI 편 대본 v2 (2026-11-11) — 화면 h2 전용 맞춤 그림 조각 (이름은 반드시 nxh2_ 로 시작, eps/_oa_vis_h2.py 에서 I("nxh2_이름", …)).
// 2장 믿음의 시작 · 3장 크기의 법칙. 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초).
//   nxh2_paper  논문 첫 쪽 · 블로그 글을 직접 조판한 인화지 (제목·저자·날짜·실제 문장, 형광펜이 cue 에 맞춰 지나감)
//   nxh2_pix    화면의 점 격자가 한꺼번에 켜짐 → 같은 격자가 신경망 곱셈 격자로 바뀌고 모든 칸이 동시에 곱해짐
//   nxh2_slide  2014년 발표 분필 판: [큰 데이터] + [아주 큰 신경망] → [성공] (6장 k172 에서 done=true 로 다시 띄움)
//   nxh2_core   빛나는 핵(AGI)이 사람보다 커지고 붉어짐 (앞 비트의 swarm 위에 겹침)
//   nxh2_ruler  보통 자의 1 · 10 · 100 · 1,000 이 10배 눈금으로 펴지고, 점들이 반듯한 줄로 섬
//   nxh2_fit    작은 모델들이 손실 점을 찍고 → 직선 → 큰 모델 쪽으로 점선 · 과녁 · GPT-4 착지
//   nxh2_ship   물통 속 작은 모형 배 → 같은 비율의 큰 배 윤곽 (닮은꼴 투영선)
//   nxh2_pig    작은 분필 저금통 (동전 몇 개가 들어감)
//   nxh2_value  계단 위로 솟는 '가치' 곡선 (비용은 10배씩, 가치는 그보다 가파르게) · 사이 '이익' 빛
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', RED = '#d0655b', LIGHT = '#f3efe6', GRAY = '#a7a296', INK = '#1d1c1a';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const glow = (ctx, x, y, r, a, rgb = '255,226,160') => {
    if (a <= 0 || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const chalk = (ctx, col = 'rgba(239,232,216,0.92)', w = 4, blur = 10) => {
    ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = blur; ctx.shadowColor = 'rgba(240,226,196,0.35)';
  };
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
  const say = (ctx, s, x, y, o) => X.text(ctx, s, x, y, o);
  const measure = (ctx, s, o) => X.text(ctx, s, 0, -99999, Object.assign({}, o, { alpha: 0 }));

  // ================================================================ 논문 첫 쪽 · 블로그 글 (직접 조판한 인화지)
  // it: w h · kind 'arxiv'(왼쪽 세로 arXiv 글) | 'conf'(학회 논문) | 'web'(블로그·발표 글) · title [줄] · ts 제목 크기 · authors [줄] · as 저자 크기
  //     aff 소속 · stamp 왼쪽 세로 글 · venue 아래 글 · site 맨 위 작은 글 · date · abs [줄] 초록 실제 문장 · body [줄] 본문 실제 문장 · bs 글 크기
//     bars 흐린 글줄 수(초록 뒤) · sec 둘째 제목(예: '1  Introduction') · bars2 본문 뒤 흐린 글줄 · asz 저자 크기
  //     hl [[줄 이름, cue|초, 'gold'|'red', 부분 글]] (줄 이름 't0' 제목 · 'a0' 저자 · 'x0' 초록 · 'b0' 본문 · 'aff' · 'd' 날짜) · fin · rot · dim [cue|초, 정도]
  D.nxh2_paper = (ctx, it, k, age, info) => {
    const w = it.w || 760, h = it.h || 980, kind = it.kind || 'arxiv', a = E.outCubic(seg(age, 0, it.fin || 0.6));
    if (a <= 0) return;
    const cur = X.CUR; X.CUR = null;                                   // 인화된 문서 속 글은 화면 끝 검사에서 뺌 (사진처럼 잘려도 됨)
    ctx.save(); ctx.globalAlpha *= a; ctx.rotate(it.rot || 0);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.65)'; ctx.shadowBlur = 46; ctx.shadowOffsetY = 16;
    ctx.fillStyle = '#e6dfcd'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.restore();
    const g = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.addColorStop(0, 'rgba(255,250,236,0.35)'); g.addColorStop(1, 'rgba(90,80,60,0.22)');
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    const L = {}, ink = it.ink || INK;
    const put = (name, s, x, y, o) => {
      const oo = Object.assign({ color: ink, font: 'serif', weight: 400 }, o);
      const ww = say(ctx, s, x, y, oo), al = oo.align || 'center';
      L[name] = { s, x0: al === 'left' ? x : al === 'right' ? x - ww : x - ww / 2, y, w: ww, o: oo };
    };
    const top = -h / 2, lm = -w / 2 + (kind === 'arxiv' ? 92 : 64), rm = w / 2 - 64;
    let y = top + (it.top || 96);
    if (kind === 'arxiv' && it.stamp) {
      ctx.save(); ctx.translate(-w / 2 + 40, h * 0.08); ctx.rotate(-Math.PI / 2);
      say(ctx, it.stamp, 0, 0, { font: 'serif', size: it.ss || 24, color: '#8d877a', weight: 400 }); ctx.restore();
    }
    if (kind === 'web') {
      if (it.site) { put('site', it.site, lm, y - 30, { font: 'sans', size: 22, weight: 700, color: '#6a655a', align: 'left' }); }
      ctx.fillStyle = 'rgba(60,55,45,0.35)'; ctx.fillRect(lm, y - 12, rm - lm, 2);
      y += 50;
      (it.title || []).forEach((s, i) => { put('t' + i, s, lm, y, { size: it.ts || 46, weight: 800, align: 'left' }); y += (it.ts || 46) * 1.22; });
      if (it.date) { put('d', it.date, lm, y + 6, { font: 'sans', size: 22, weight: 600, color: '#7a756a', align: 'left' }); y += 56; }
      if (it.authors) { it.authors.forEach((s, i) => { put('a' + i, s, lm, y, { font: 'sans', size: it.asz || 21, weight: 500, color: '#5d584d', align: 'left' }); y += (it.asz || 21) * 1.5; }); y += 18; }
      y += 22;
      (it.body || []).forEach((s, i) => { put('b' + i, s, lm, y, { size: it.bs || 26, align: 'left', weight: 500 }); y += (it.bs || 26) * 1.55; });
    } else {
      (it.title || []).forEach((s, i) => { put('t' + i, s, 0, y, { size: it.ts || 36, weight: 700 }); y += (it.ts || 36) * 1.28; });
      y += 26;
      (it.authors || []).forEach((s, i) => { put('a' + i, s, 0, y, { size: it.asz || 21, weight: 500 }); y += (it.asz || 21) * 1.5; });
      if (it.aff) { put('aff', it.aff, 0, y + 4, { size: 19, weight: 400, color: '#4d483f' }); y += 40; }
      y += 30;
      put('abs', 'Abstract', 0, y, { size: 23, weight: 700 }); y += 34;
      (it.abs || []).forEach((s, i) => { put('x' + i, s, 0, y, { size: it.bs || 19, weight: 400 }); y += (it.bs || 19) * 1.45; });
    }
    const R = M.rng(it.seed || 5), bx0 = kind === 'web' ? lm : -w / 2 + 110, bx1 = kind === 'web' ? rm : w / 2 - 110;
    const bars = (nb) => {
      ctx.fillStyle = 'rgba(60,55,45,0.22)';
      for (let i = 0; i < nb; i++) {
        if (y > h / 2 - 90) break;
        const full = i % 6 === 5 ? 0.55 : 0.92 + R() * 0.08; let x = bx0; const end = bx0 + (bx1 - bx0) * full;
        while (x < end) { const wl = 26 + R() * 70, x2 = Math.min(end, x + wl); ctx.fillRect(x, y - 7, x2 - x, 7); x = x2 + 9; }
        y += 22;
      }
    };
    bars(it.bars == null ? 9 : it.bars);
    if (kind !== 'web') {
      if (it.sec) { y += 22; put('sec', it.sec, bx0, y, { size: 22, weight: 700, align: 'left' }); y += 36; }
      (it.body || []).forEach((s, i) => { put('b' + i, s, bx0, y, { size: it.bs || 19, weight: 400, align: 'left' }); y += (it.bs || 19) * 1.45; });
      bars(it.bars2 || 0);
    }
    if (it.venue) put('v', it.venue, 0, h / 2 - 46, { font: 'serif', size: 19, color: '#6a655a' });
    (it.hl || []).forEach(([name, cue, col, sub]) => {                // 형광펜 (곱하기: 글자 뒤로 비침) · 붉은 밑줄
      const q = L[name]; if (!q) return;
      const t0 = tt(info, cue, 0), p = E.inOutSine(seg(age, t0, t0 + 0.55)); if (p <= 0) return;
      let x0 = q.x0, ww = q.w;
      if (sub) { const i = q.s.indexOf(sub); if (i >= 0) { x0 = q.x0 + measure(ctx, q.s.slice(0, i), q.o); ww = measure(ctx, sub, q.o); } }
      const sz = q.o.size || 24;
      ctx.save();
      if (col === 'red') { ctx.strokeStyle = 'rgba(190,70,60,0.95)'; ctx.lineWidth = Math.max(3, sz * 0.14); ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(x0 - 4, q.y + sz * 0.22); ctx.lineTo(x0 - 4 + (ww + 8) * p, q.y + sz * 0.22); ctx.stroke(); }
      else { ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(236,196,80,0.92)'; ctx.fillRect(x0 - 6, q.y - sz * 0.86, (ww + 12) * p, sz * 1.12); }
      ctx.restore();
    });
    if (it.dim) { const t0 = tt(info, it.dim[0], 99), d = seg(age, t0, t0 + 0.6) * (it.dim[1] == null ? 0.55 : it.dim[1]);
      if (d > 0) { ctx.fillStyle = `rgba(10,11,14,${d})`; ctx.fillRect(-w / 2, -h / 2, w, h); } }
    ctx.restore(); X.CUR = cur;
  };
  X.SELF.nxh2_paper = 0.01;

  // ================================================================ 415 화면의 점 → 신경망의 곱셈
  // it: cols rows cs · one 한 점씩 켜지기 시작(초) · on 한꺼번에(cue) · morph 곱셈 격자로(cue) · mul 곱셈이 동시에(cue) · sum 더해져 출력으로(cue|초)
  //     ms 곱셈 격자 칸 · frame 화면 틀
  D.nxh2_pix = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, C = it.cols || 48, Rw = it.rows || 27, cs = it.cs || 26, W = C * cs, H = Rw * cs;
    const t1 = tt(info, it.one, 0.5), ton = tt(info, it.on, 2), tm = tt(info, it.morph, 99), tmu = tt(info, it.mul, 99), tsu = tt(info, it.sum, tmu + 1.1);
    const ap = E.outCubic(seg(age, 0, 0.6)), km = E.inOutCubic(seg(age, tm, tm + 1.5)), ms = it.ms || 60, sc = 3;
    const img = (c, r) => {                                            // 점으로 그린 그림: 달 · 돛배 · 물결
      const u = c / (C - 1), v = r / (Rw - 1), ar = W / H;
      if (Math.hypot((u - 0.8) * ar, v - 0.24) < 0.13) return 1.0;
      if (v > 0.74) return 0.32 + 0.22 * Math.sin(u * 26 + v * 9);
      if (v > 0.6 && v <= 0.74 && u > 0.26 + (v - 0.6) * 0.9 && u < 0.7 - (v - 0.6) * 0.9) return 0.92;
      if (u > 0.47 && u < 0.5 && v > 0.16 && v <= 0.6) return 0.85;
      if (v > 0.2 && v < 0.58 && u > 0.5 && u < 0.5 + (v - 0.2) * 0.42) return 0.72;
      if (v > 0.26 && v < 0.58 && u < 0.46 && u > 0.46 - (v - 0.26) * 0.34) return 0.6;
      return 0.06 + 0.1 * (1 - v);
    };
    ctx.save(); ctx.globalAlpha *= ap;
    const fa = 1 - km;                                                 // 화면 틀 (곱셈 격자로 바뀌며 사라짐)
    if (fa > 0 && it.frame !== false) {
      ctx.save(); ctx.globalAlpha *= fa; chalk(ctx, 'rgba(239,232,216,0.8)', 4);
      ctx.beginPath(); ctx.roundRect(-W / 2 - 34, -H / 2 - 34, W + 68, H + 68, 18); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-60, H / 2 + 34); ctx.lineTo(-90, H / 2 + 90); ctx.moveTo(60, H / 2 + 34); ctx.lineTo(90, H / 2 + 90); ctx.moveTo(-150, H / 2 + 92); ctx.lineTo(150, H / 2 + 92); ctx.stroke();
      ctx.restore();
    }
    const nOne = Math.max(0, Math.floor((age - t1) * 26)), on = seg(age, ton, ton + 0.3), mx0 = -(C / sc - 1) * ms / 2, my0 = -(Rw / sc - 1) * ms / 2;
    ctx.shadowBlur = 0;
    for (let r = 0; r < Rw; r++) for (let c = 0; c < C; c++) {
      const keep = c % sc === 1 && r % sc === 1, idx = r * C + c, b = img(c, r);
      let x = -W / 2 + (c + 0.5) * cs, y = -H / 2 + (r + 0.5) * cs, al = 1;
      if (km > 0) { if (keep) { const i = (c - 1) / sc, j = (r - 1) / sc; x = M.lerp(x, mx0 + i * ms, km); y = M.lerp(y, my0 + j * ms, km); } else al = 1 - km; }
      if (al <= 0) continue;
      const lit = Math.max(on, idx < nOne ? 1 : 0) * (1 - km * 0.85), lv = b * lit;
      ctx.globalAlpha = ap * al;
      if (lv > 0.02) { const gg = Math.round(M.lerp(232, 246, lv)), bb = Math.round(M.lerp(216, 120, lv * 0.9));
        ctx.fillStyle = `rgba(${gg},${Math.round(M.lerp(226, 206, lv))},${bb},${0.25 + 0.75 * lv})`; ctx.beginPath(); ctx.arc(x, y, cs * (0.18 + 0.16 * lv), 0, TAU); ctx.fill(); }
      else { ctx.fillStyle = 'rgba(239,232,216,0.16)'; ctx.beginPath(); ctx.arc(x, y, cs * 0.12, 0, TAU); ctx.fill(); }
      if (keep && km > 0.6) {                                        // 곱셈 칸: × 표시
        const q = seg(km, 0.6, 1); ctx.strokeStyle = `rgba(239,232,216,${0.75 * q})`; ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.moveTo(x - 7, y - 7); ctx.lineTo(x + 7, y + 7); ctx.moveTo(x + 7, y - 7); ctx.lineTo(x - 7, y + 7); ctx.stroke();
      }
    }
    ctx.globalAlpha = ap;
    if (idx0(age, t1, ton)) { const n = Math.min(nOne, C * Rw - 1), c = n % C, r = Math.floor(n / C); glow(ctx, -W / 2 + (c + 0.5) * cs, -H / 2 + (r + 0.5) * cs, 30, 0.9); }
    if (km > 0.5) {                                                   // 입력(위) · 출력(오른쪽) 뉴런, 연결선
      const q = seg(km, 0.5, 1), nc = C / sc, nr = Rw / sc, yIn = my0 - 92, xOut = mx0 + (nc - 1) * ms + 110;
      ctx.globalAlpha = ap * q;
      ctx.strokeStyle = 'rgba(239,232,216,0.18)'; ctx.lineWidth = 1.4;
      for (let i = 0; i < nc; i++) { const x = mx0 + i * ms; ctx.beginPath(); ctx.moveTo(x, yIn + 14); ctx.lineTo(x, my0 + (nr - 1) * ms); ctx.stroke(); }
      for (let j = 0; j < nr; j++) { const yy = my0 + j * ms; ctx.beginPath(); ctx.moveTo(mx0, yy); ctx.lineTo(xOut - 16, yy); ctx.stroke(); }
      const pm = seg(age, tmu, tmu + 0.9), ps = seg(age, tsu, tsu + 0.8);
      for (let i = 0; i < nc; i++) { const x = mx0 + i * ms; chalk(ctx, pm > 0 ? GOLD : 'rgba(239,232,216,0.85)', 3, 6); ctx.beginPath(); ctx.arc(x, yIn, 13, 0, TAU); ctx.stroke(); if (pm > 0) glow(ctx, x, yIn, 26, 0.5 * (1 - ps)); }
      for (let j = 0; j < nr; j++) { const yy = my0 + j * ms; chalk(ctx, ps > 0.6 ? GOLD : 'rgba(239,232,216,0.85)', 3, 6); ctx.beginPath(); ctx.arc(xOut, yy, 14, 0, TAU); ctx.stroke();
        if (ps > 0) { glow(ctx, xOut, yy, 40, 0.8 * ps); ctx.fillStyle = `rgba(232,199,90,${ps})`; ctx.beginPath(); ctx.arc(xOut, yy, 9, 0, TAU); ctx.fill(); } }
      ctx.shadowBlur = 0;
      if (pm > 0 && pm < 1) {                                         // 모든 열에 동시에 금빛 펄스가 내려감
        const yy = M.lerp(yIn, my0 + (nr - 1) * ms + 20, pm);
        for (let i = 0; i < nc; i++) glow(ctx, mx0 + i * ms, yy, 22, 0.9);
      }
      if (pm >= 1) for (let j = 0; j < nr; j++) for (let i = 0; i < nc; i++) {   // 곱해진 칸은 금빛으로 남음
        const x = mx0 + i * ms, yy = my0 + j * ms, f = 0.55 + 0.45 * Math.sin(t * 3 + i * 0.7 + j * 1.3);
        ctx.fillStyle = `rgba(232,199,90,${0.55 * f * (1 - 0.5 * ps)})`; ctx.beginPath(); ctx.arc(x, yy, 6, 0, TAU); ctx.fill();
      }
      if (ps > 0 && ps < 1) for (let j = 0; j < nr; j++) glow(ctx, M.lerp(mx0, xOut, ps), my0 + j * ms, 20, 0.9);
    }
    ctx.restore();
  };
  const idx0 = (age, t1, ton) => age > t1 && age < ton;
  X.SELF.nxh2_pix = 0.01;

  // ================================================================ 406 · 172 2014년 발표 분필 판 — [큰 데이터] + [아주 큰 신경망] → [성공]
  // it: w h · on 판이 그려짐(cue|초) · yr '2014'(cue) · data · net · win (cue) · done true 면 처음부터 다 그려진 판 · old 0~1 바랜 정도(다시 띄울 때)
  //     tag 판 위 작은 글 (기본 '수츠케버의 발표 · 요지')
  D.nxh2_slide = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1180, h = it.h || 640, dn = !!it.done;
    const T = (v, d) => (dn ? -99 : tt(info, v, d));
    const ton = T(it.on, 0), pf = E.inOutSine(seg(age, ton, ton + 1.0)), py = seg(age, T(it.yr, 99), T(it.yr, 99) + 0.5);
    const pd = E.inOutSine(seg(age, T(it.data, 99), T(it.data, 99) + 0.9)), pn = E.inOutSine(seg(age, T(it.net, 99), T(it.net, 99) + 1.1)), pw = seg(age, T(it.win, 99), T(it.win, 99) + 0.8);
    const old = it.old || 0, ap = E.outCubic(seg(age, dn ? 0 : ton, (dn ? 0 : ton) + (it.fin || 0.5)));
    ctx.save(); ctx.globalAlpha *= ap * (1 - 0.3 * old);
    const bg = ctx.createLinearGradient(0, -h / 2 - 260, 0, h / 2);   // 위에서 비치는 빛 (영사기)
    bg.addColorStop(0, `rgba(255,236,200,${0.0})`); bg.addColorStop(0.45, `rgba(255,236,200,${0.07 * pf})`); bg.addColorStop(1, 'rgba(255,236,200,0)');
    ctx.fillStyle = bg; ctx.beginPath(); ctx.moveTo(-90, -h / 2 - 260); ctx.lineTo(90, -h / 2 - 260); ctx.lineTo(w / 2 + 40, h / 2); ctx.lineTo(-w / 2 - 40, h / 2); ctx.closePath(); ctx.fill();
    ctx.fillStyle = `rgba(8,10,13,${0.55 * pf})`; ctx.fillRect(-w / 2, -h / 2, w, h);
    chalk(ctx, 'rgba(239,232,216,0.9)', 4);
    paths(ctx, [[[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2], [-w / 2, -h / 2]]], pf);
    ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(239,232,216,0.45)';
    paths(ctx, [[[-w / 2 + 16, -h / 2 + 16], [w / 2 - 16, -h / 2 + 16], [w / 2 - 16, h / 2 - 16], [-w / 2 + 16, h / 2 - 16], [-w / 2 + 16, -h / 2 + 16]]], pf);
    ctx.shadowBlur = 0;
    if (py > 0) { say(ctx, '2014', -w / 2 + 70, -h / 2 + 96, { font: 'serif', size: 66, color: GOLD, align: 'left', alpha: py });
      say(ctx, it.tag || '수츠케버의 발표 · 요지', -w / 2 + 268, -h / 2 + 90, { font: 'hand', size: 40, color: GRAY, align: 'left', alpha: py }); }
    const cy = 40, xd = -w * 0.32, xn = w * 0.0, xw = w * 0.33;
    if (pd > 0) {                                                       // 큰 데이터: 원통 더미 (아래부터 쌓임)
      const n = 5, cw = 150, chh = 34;
      for (let i = 0; i < n; i++) {
        const f = seg(pd, i / n, (i + 1) / n); if (f <= 0) continue;
        const y = cy + 110 - i * (chh + 10);
        ctx.save(); ctx.globalAlpha *= f; chalk(ctx, 'rgba(239,232,216,0.9)', 3.5, 8);
        ctx.beginPath(); ctx.ellipse(xd, y - chh, cw / 2, 13, 0, 0, TAU); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(xd - cw / 2, y - chh); ctx.lineTo(xd - cw / 2, y); ctx.ellipse(xd, y, cw / 2, 13, 0, Math.PI, 0, true); ctx.lineTo(xd + cw / 2, y - chh); ctx.stroke();
        ctx.restore();
      }
      say(ctx, '큰 데이터', xd, cy + 210, { font: 'hand', size: 50, color: LIGHT, alpha: seg(pd, 0.5, 1) });
      say(ctx, '+', (xd + xn) / 2 - 20, cy + 30, { font: 'serif', size: 80, color: LIGHT, alpha: seg(pd, 0.8, 1) });
    }
    if (pn > 0) {                                                       // 아주 큰 신경망
      const Ls = [5, 8, 9, 8, 5], nw = 330, nh = 300, pts = Ls.map((n, i) => Array.from({ length: n }, (_, j) => [xn - nw / 2 + (i * nw) / (Ls.length - 1), cy + 30 - nh / 2 + ((j + 0.5) * nh) / n]));
      ctx.save(); ctx.lineWidth = 1.1;
      for (let i = 0; i < pts.length - 1; i++) { const f = seg(pn, i / Ls.length, (i + 1.5) / Ls.length); if (f <= 0) continue;
        ctx.strokeStyle = `rgba(239,232,216,${0.22 * f})`; pts[i].forEach((p) => pts[i + 1].forEach((q) => { ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); })); }
      pts.forEach((col, i) => { const f = seg(pn, i / Ls.length, (i + 1) / Ls.length); if (f <= 0) return;
        col.forEach(([x, y]) => { ctx.fillStyle = `rgba(239,232,216,${0.9 * f})`; ctx.beginPath(); ctx.arc(x, y, 7, 0, TAU); ctx.fill(); }); });
      if (pw > 0) { const R = M.rng(4); for (let q = 0; q < 22; q++) { const u = (t * 0.5 + R()) % 1, li = Math.floor(R() * 4), p = pts[li][Math.floor(R() * pts[li].length)], o = pts[li + 1][Math.floor(R() * pts[li + 1].length)];
        glow(ctx, M.lerp(p[0], o[0], u), M.lerp(p[1], o[1], u), 9, 0.9 * pw); } }
      ctx.restore();
      say(ctx, '아주 큰 신경망', xn, cy + 210, { font: 'hand', size: 50, color: LIGHT, alpha: seg(pn, 0.5, 1) });
      ctx.save(); chalk(ctx, 'rgba(239,232,216,0.9)', 5, 8); paths(ctx, [[[xn + 210, cy + 30], [xw - 110, cy + 30]], [[xw - 136, cy + 8], [xw - 110, cy + 30], [xw - 136, cy + 52]]], seg(pn, 0.7, 1)); ctx.restore();
      const qa = seg(pn, 0.8, 1) * (1 - pw);
      if (qa > 0) say(ctx, '?', xw, cy + 70, { font: 'serif', size: 130, color: GOLD, alpha: qa });
    }
    if (pw > 0) {                                                       // 성공: 금빛 별 + 글
      const pul = 1 + 0.05 * Math.sin(t * 3);
      glow(ctx, xw, cy + 20, 190 * pul, 0.5 * pw);
      ctx.save(); ctx.translate(xw, cy + 20); ctx.rotate(t * 0.15); chalk(ctx, GOLD, 4, 14); ctx.shadowColor = 'rgba(255,214,140,0.8)';
      for (let i = 0; i < 12; i++) { const an = (i / 12) * TAU, r0 = 104, r1 = r0 + (i % 2 ? 34 : 64) * E.outBack(pw); ctx.beginPath(); ctx.moveTo(Math.cos(an) * r0, Math.sin(an) * r0); ctx.lineTo(Math.cos(an) * r1, Math.sin(an) * r1); ctx.stroke(); }
      ctx.restore();
      say(ctx, '성공', xw, cy + 46, { font: 'serif', size: 74, color: GOLD, alpha: pw });
      say(ctx, '보장', xw, cy + 210, { font: 'hand', size: 50, color: GOLD, alpha: seg(pw, 0.4, 1) });
    }
    if (old > 0) { ctx.fillStyle = `rgba(20,18,14,${0.25 * old})`; ctx.fillRect(-w / 2, -h / 2, w, h); }
    ctx.restore();
  };
  X.SELF.nxh2_slide = 0.01;

  // ================================================================ 38 빛나는 핵 (AGI): grow 에 사람보다 커지고 red 에 붉어짐 — 앞 비트 swarm 의 핵 위에 겹침
  // it: r 처음 반지름 · k1 커지는 배수 · grow red (cue)
  D.nxh2_core = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, r = it.r || 72, tg = tt(info, it.grow, 99), tr = tt(info, it.red, 99);
    const gr = E.inOutSine(seg(age, tg, tg + 1.8)), rd = seg(age, tr, tr + 1.2), a = seg(age, tg - 0.2, tg + 0.3);
    if (a <= 0) return;
    const Rr = r * (1 + ((it.k1 || 2.6) - 1) * gr), pul = 0.92 + 0.08 * Math.sin(t * 2.4);
    const c1 = `255,${Math.round(M.lerp(236, 150, rd))},${Math.round(M.lerp(190, 130, rd))}`, c2 = `${Math.round(M.lerp(232, 208, rd))},${Math.round(M.lerp(199, 101, rd))},${Math.round(M.lerp(90, 91, rd))}`;
    ctx.save(); ctx.globalAlpha *= a;
    const g = ctx.createRadialGradient(0, 0, 0, 0, 0, Rr * 3); g.addColorStop(0, `rgba(${c1},${0.85 * pul})`); g.addColorStop(0.3, `rgba(${c2},${0.38 * pul})`); g.addColorStop(1, `rgba(${c2},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, Rr * 3, 0, TAU); ctx.fill();
    for (let q = 0; q < 3; q++) { ctx.save(); ctx.rotate(t * (0.15 + q * 0.07) * (q % 2 ? -1 : 1)); ctx.scale(1, 0.3 + q * 0.12); ctx.strokeStyle = `rgba(${c2},0.45)`; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.arc(0, 0, Rr * (1.2 + q * 0.3), 0, TAU); ctx.stroke(); ctx.restore(); }
    ctx.fillStyle = `rgba(255,246,222,0.95)`; ctx.beginPath(); ctx.arc(0, 0, Rr * 0.3, 0, TAU); ctx.fill();
    ctx.restore();
  };
  X.SELF.nxh2_core = 0.01;

  // ================================================================ 434 보통 자 → 10배 눈금: 1 · 10 · 100 · 1,000 이 같은 간격으로 펴지고 점들이 한 줄로
  // it(절대 좌표, x=y=0): x0 x1 yb 자 · log 펴지기(cue) · cell '한 칸' 괄호(cue) · pts 점이 찍힘(cue) · ratio 같은 비율 화살표(cue) · line 반듯한 줄(cue)
  //     py [4개] 점의 높이 (패널 y)
  D.nxh2_ruler = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, x0 = it.x0 || 330, x1 = it.x1 || 1590, yb = it.yb || 790, V = [1, 10, 100, 1000], NAME = ['1', '10', '100', '1,000'];
    const tl = tt(info, it.log, 1.5), tc = tt(info, it.cell, 99), tp = tt(info, it.pts, 99), trt = tt(info, it.ratio, 99), tln = tt(info, it.line, 99);
    const ap = E.outCubic(seg(age, 0, 0.6)), lg = E.inOutCubic(seg(age, tl, tl + 1.4));
    const X1 = (v) => M.lerp(x0 + (v / 1000) * (x1 - x0), x0 + (Math.log10(v) / 3) * (x1 - x0), lg);
    ctx.save(); ctx.globalAlpha *= ap;
    chalk(ctx, 'rgba(239,232,216,0.85)', 4); ctx.beginPath(); ctx.moveTo(x0 - 40, yb); ctx.lineTo(x1 + 40, yb); ctx.stroke(); ctx.shadowBlur = 0;
    for (let i = 0; i <= 50; i++) {                                     // 잔눈금: 처음엔 고르게, 펴지면 10배 칸 안에서 촘촘해짐
      const lin = x0 + (i / 50) * (x1 - x0), d = Math.floor(i / 17), f = (i % 17) / 17, lgx = x0 + ((Math.min(2.999, d + Math.log10(1 + 9 * f))) / 3) * (x1 - x0);
      const x = M.lerp(lin, lgx, lg); ctx.strokeStyle = 'rgba(239,232,216,0.35)'; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(x, yb); ctx.lineTo(x, yb - 12); ctx.stroke();
    }
    V.forEach((v, i) => {
      const x = X1(v); chalk(ctx, i === 0 ? GOLD : 'rgba(239,232,216,0.95)', 4, 8); ctx.beginPath(); ctx.moveTo(x, yb + 4); ctx.lineTo(x, yb - 34); ctx.stroke(); ctx.shadowBlur = 0;
      const crowd = (1 - lg) * (i < 2 ? 1 : 0);
      say(ctx, NAME[i], x + (i === 1 ? 22 * crowd : 0), yb + 58 + (i === 1 ? 40 * crowd : 0), { font: 'sans', size: 44, weight: 700, color: i === 0 ? GOLD : LIGHT });
    });
    const pc = seg(age, tc, tc + 0.5), pc2 = seg(age, tc + 0.5, tc + 1.0);
    [[pc, 0], [pc2, 1]].forEach(([p, j]) => { if (p <= 0) return;
      const a0 = X1(V[j]) + 8, b0 = X1(V[j + 1]) - 8, yy = yb + 96;
      chalk(ctx, GOLD, 4, 12); ctx.shadowColor = 'rgba(255,214,140,0.7)'; paths(ctx, [[[a0, yy - 14], [a0, yy], [b0, yy], [b0, yy - 14]]], p); ctx.shadowBlur = 0;
      say(ctx, '한 칸', (a0 + b0) / 2, yy + 52, { font: 'hand', size: 46, color: GOLD, alpha: p });
    });
    const PY = it.py || [250, 370, 490, 610];
    const pp = (i) => seg(age, tp + i * 0.32, tp + i * 0.32 + 0.4);
    if (age > tp) {
      ctx.save(); ctx.strokeStyle = 'rgba(239,232,216,0.16)'; ctx.setLineDash([6, 9]); ctx.lineWidth = 2;
      V.forEach((v, i) => { const f = pp(i); if (f <= 0) return; ctx.beginPath(); ctx.moveTo(X1(v), yb - 40); ctx.lineTo(X1(v), M.lerp(yb - 40, PY[i], f)); ctx.stroke(); });
      ctx.restore();
      const pr = seg(age, trt, trt + 0.9);
      for (let i = 0; i < 3 && pr > 0; i++) {                         // 오른쪽으로 한 칸(×10) · 아래로 같은 만큼
        const f = seg(pr, i / 3, (i + 1) / 3), xa = X1(V[i]), xb = X1(V[i + 1]); if (f <= 0) continue;
        chalk(ctx, 'rgba(239,232,216,0.7)', 3, 6); ctx.setLineDash([10, 8]); paths(ctx, [[[xa + 14, PY[i]], [xb, PY[i]], [xb, PY[i + 1] - 16]]], f); ctx.setLineDash([]); ctx.shadowBlur = 0;
        if (f > 0.6) { say(ctx, '×10', (xa + xb) / 2, PY[i] - 18, { font: 'sans', size: 34, weight: 700, color: LIGHT, alpha: seg(f, 0.6, 1) });
          say(ctx, '같은 비율', xb + 18, (PY[i] + PY[i + 1]) / 2 + 12, { font: 'hand', size: 34, color: GRAY, align: 'left', alpha: seg(f, 0.6, 1) }); }
      }
      const pl = E.inOutSine(seg(age, tln, tln + 1.0));
      if (pl > 0) { chalk(ctx, GOLD, 7, 16); ctx.shadowColor = 'rgba(255,214,140,0.7)';
        const ax = X1(1) - 60, ay = PY[0] - 60 * (PY[1] - PY[0]) / (X1(10) - X1(1)), bx = X1(1000) + 60, by = PY[3] + 60 * (PY[3] - PY[2]) / (X1(1000) - X1(100));
        paths(ctx, [[[ax, ay], [bx, by]]], pl); ctx.shadowBlur = 0; }
      V.forEach((v, i) => { const f = E.outBack(pp(i)); if (f <= 0) return; const x = X1(v), y = PY[i];
        glow(ctx, x, y, 34, 0.5 * f); ctx.fillStyle = pl > 0.5 ? GOLD : IVORY; ctx.beginPath(); ctx.arc(x, y, 13 * f, 0, TAU); ctx.fill(); });
    }
    ctx.restore();
  };
  X.SELF.nxh2_ruler = 0.01;

  // ================================================================ 407 · 72 작은 실험으로 큰 실험을 내다봄 (10배 눈금 그래프)
  // it(절대): box [x0,y0,x1,y1] · D 가로 자릿수 · kn 잰 끝 자릿수 · ks [작은 모델 자릿수…] · models 작은 모델이 그려짐 · dots 점이 찍힘 · join 직선 · ext 점선으로 늘임 · big 과녁(큰 모델)
  //     land GPT-4 착지 · br ×1,000 괄호 (모두 cue|초, 음수면 이미 됨) · xl yl 축 이름 · tag 과녁 이름
  D.nxh2_fit = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, [x0, y0, x1, y1] = it.box || [380, 210, 1560, 690], Dd = it.D || 7, kn = it.kn || 4, ks = it.ks || [0.6, 1.4, 2.2, 3.0, 3.8];
    const XX = (e) => x0 + 40 + (e / Dd) * (x1 - x0 - 80), YY = (e) => M.lerp(y0 + 50, y1 - 60, e / Dd);
    const tm = tt(info, it.models, 99), td = tt(info, it.dots, 99), tj = tt(info, it.join, 99), te = tt(info, it.ext, 99), tb = tt(info, it.big, 99), tl = tt(info, it.land, 99), tbr = tt(info, it.br, 99);
    const ax = seg(age, 0, 0.5);
    ctx.save(); ctx.globalAlpha *= ax;
    chalk(ctx, 'rgba(214,226,236,0.85)', 3); ctx.beginPath(); ctx.moveTo(x0, y0 - 20); ctx.lineTo(x0, y1); ctx.lineTo(x1 + 30, y1); ctx.stroke(); ctx.shadowBlur = 0;
    for (let e = 0; e <= Dd; e++) { const x = XX(e); ctx.strokeStyle = 'rgba(214,226,236,0.7)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x, y1 + 12); ctx.stroke(); }
    if (it.yl) say(ctx, it.yl, x0 + 22, y0 + 4, { font: 'hand', size: 44, color: GRAY, align: 'left' });
    if (it.xl) say(ctx, it.xl, x1 + 20, y1 + 62, { font: 'hand', size: 44, color: GRAY, align: 'right' });
    const fx = XX(kn + 0.35), tg = seg(age, tb, tb + 1.0);                 // 안개: 아직 아무도 가 보지 않은 큰 쪽
    const fg = ctx.createLinearGradient(fx - 40, 0, fx + 220, 0); fg.addColorStop(0, 'rgba(10,22,36,0)'); fg.addColorStop(1, `rgba(10,22,36,${0.8 - 0.35 * tg})`);
    ctx.fillStyle = fg; ctx.fillRect(fx - 40, y0 - 30, x1 - fx + 110, y1 - y0 + 30);
    ctx.save(); ctx.beginPath(); ctx.rect(fx, y0 - 30, x1 - fx + 70, y1 - y0 + 30); ctx.clip();
    ctx.strokeStyle = 'rgba(214,226,236,0.1)'; ctx.lineWidth = 2; for (let x = fx - 600; x < x1 + 100; x += 28) { ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x + 480, y0 - 30); ctx.stroke(); }
    ctx.restore();
    ks.forEach((e, i) => {                                                // 작은 모델 (아래) → 점 (그래프 위)
      const fm = E.outCubic(seg(age, tm + i * 0.2, tm + i * 0.2 + 0.4)), x = XX(e), y = YY(e), s = 0.5 + 0.18 * i;
      if (fm > 0) { ctx.save(); ctx.globalAlpha *= fm * (1 - 0.6 * seg(age, td + i * 0.25 + 0.4, td + i * 0.25 + 0.9)); ctx.translate(x, y1 + 92);
        ctx.strokeStyle = 'rgba(239,232,216,0.6)'; ctx.lineWidth = 1.5; const Ln = [2, 3, 2], nw = 70 * s, nh = 56 * s;
        const P = Ln.map((n, a) => Array.from({ length: n }, (_, b) => [-nw / 2 + (a * nw) / 2, -nh / 2 + ((b + 0.5) * nh) / n]));
        for (let a = 0; a < 2; a++) P[a].forEach((p) => P[a + 1].forEach((q) => { ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); }));
        P.flat().forEach(([px, py]) => { ctx.fillStyle = IVORY; ctx.beginPath(); ctx.arc(px, py, 4 * s + 1.5, 0, TAU); ctx.fill(); });
        ctx.restore(); }
      const fd = seg(age, td + i * 0.25, td + i * 0.25 + 0.5); if (fd <= 0) return;
      const e2 = E.inOutCubic(fd), yy = M.lerp(y1 + 92, y, e2), rr = 6 + 2.5 * i;
      glow(ctx, x, yy, rr * 3.2, 0.45, '239,232,216'); ctx.fillStyle = IVORY; ctx.beginPath(); ctx.arc(x, yy, rr, 0, TAU); ctx.fill();
    });
    const pj = E.inOutSine(seg(age, tj, tj + 1.0));
    if (pj > 0) { chalk(ctx, GOLD, 6, 14); ctx.shadowColor = 'rgba(255,214,140,0.6)'; paths(ctx, [[[XX(ks[0] - 0.4), YY(ks[0] - 0.4)], [XX(kn), YY(kn)]]], pj); ctx.shadowBlur = 0; }
    const pe = E.inOutSine(seg(age, te, te + 1.4));
    if (pe > 0) { const xb = XX(M.lerp(kn, Dd, pe)), yb2 = YY(M.lerp(kn, Dd, pe));
      ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.setLineDash([18, 14]); ctx.beginPath(); ctx.moveTo(XX(kn), YY(kn)); ctx.lineTo(xb, yb2); ctx.stroke(); ctx.setLineDash([]);
      if (pe < 1) glow(ctx, xb, yb2, 40, 0.9, '255,236,190'); }
    if (tg > 0) {                                                         // 과녁 (큰 모델)
      const xt = XX(Dd), yt = YY(Dd), pu = 1 + 0.06 * Math.sin(t * 4), tf = E.outCubic(tg);
      ctx.save(); ctx.globalAlpha *= tf; ctx.strokeStyle = GOLD; ctx.lineWidth = 4; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(255,214,140,0.8)'; ctx.setLineDash([10, 8]);
      [54, 34].forEach((rr) => { ctx.beginPath(); ctx.arc(xt, yt, rr * pu * M.lerp(1.8, 1, tf), 0, TAU); ctx.stroke(); }); ctx.setLineDash([]);
      ctx.beginPath(); [[-74, 0, -44, 0], [74, 0, 44, 0], [0, -74, 0, -44], [0, 74, 0, 44]].forEach(([a, b, c, d]) => { ctx.moveTo(xt + a, yt + b); ctx.lineTo(xt + c, yt + d); }); ctx.stroke(); ctx.shadowBlur = 0;
      if (it.tag) say(ctx, it.tag, xt, yt - 96, { font: 'hand', size: 44, color: GOLD });
      ctx.restore();
    }
    const bf = E.outCubic(seg(age, tbr, tbr + 0.7));
    if (bf > 0) { const xa = XX(ks[ks.length - 1]), xb = M.lerp(xa, XX(Dd), bf), yy = y1 + 40;
      ctx.strokeStyle = GOLD; ctx.lineWidth = 3.5; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(255,214,140,0.7)';
      ctx.beginPath(); ctx.moveTo(xa, yy - 14); ctx.lineTo(xa, yy); ctx.lineTo(xb, yy); ctx.lineTo(xb, yy - 14); ctx.stroke(); ctx.shadowBlur = 0; }
    const lf = seg(age, tl - 0.9, tl);
    if (lf > 0) { const xt = XX(Dd), yt = YY(Dd), e = E.inCubic(lf), yy = M.lerp(y0 - 300, yt, e), R0 = 40;
      glow(ctx, xt, yy, R0 * 3, 0.55); ctx.fillStyle = 'rgba(255,236,190,0.95)'; ctx.beginPath(); ctx.arc(xt, yy, R0 * M.lerp(0.6, 1, e), 0, TAU); ctx.fill();
      const fl = age >= tl ? Math.exp(-(age - tl) * 2.5) : 0;
      if (fl > 0.02) { glow(ctx, xt, yt, 170, 0.3 * fl, '255,244,214'); ctx.strokeStyle = `rgba(255,236,190,${fl})`; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(xt, yt, 60 + (1 - fl) * 150, 0, TAU); ctx.stroke(); } }
    ctx.restore();
  };
  X.SELF.nxh2_fit = 0.01;

  // ================================================================ 430 물통 속 작은 모형 배 → 같은 비율의 큰 배 (닮은꼴 투영선)
  // it(절대): sm [x, 물 높이 y, 길이] 작은 배 · bg [x, 물 높이 y, 길이] 큰 배 · small 작은 배(cue) · big 큰 배(cue) · tank 물통 테
  const HULL = [[-0.5, -0.06], [-0.46, 0.08], [0.36, 0.08], [0.5, -0.1], [-0.5, -0.06]];
  const DECK = [[[-0.36, -0.06], [-0.36, -0.17], [-0.12, -0.17], [-0.12, -0.27], [0.06, -0.27], [0.06, -0.06]], [[-0.04, -0.27], [-0.04, -0.37], [0.0, -0.37], [0.0, -0.27]], [[0.16, -0.08], [0.16, -0.14], [0.3, -0.14], [0.3, -0.09]]];
  const shipPaths = (x, y, L) => [HULL.map(([u, v]) => [x + u * L, y + v * L]), ...DECK.map((ps) => ps.map(([u, v]) => [x + u * L, y + v * L]))];
  D.nxh2_ship = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, [sx, sy, sl] = it.sm || [430, 430, 300], [bx, by, bl] = it.bg || [1180, 640, 1180];
    const ts = tt(info, it.small, 0), tb = tt(info, it.big, 99), ps = E.inOutSine(seg(age, ts, ts + 1.0)), pb = E.inOutSine(seg(age, tb, tb + 1.6));
    ctx.save(); ctx.translate(-ox, -oy);
    if (ps > 0) {
      if (it.tank !== false) { chalk(ctx, 'rgba(214,226,236,0.7)', 3, 6); paths(ctx, [[[sx - sl * 0.85, sy - sl * 0.42], [sx - sl * 0.85, sy + sl * 0.3], [sx + sl * 0.85, sy + sl * 0.3], [sx + sl * 0.85, sy - sl * 0.42]]], ps); }
      ctx.save(); ctx.beginPath(); ctx.rect(sx - sl * 0.85, sy - 2, sl * 1.7, sl * 0.32); ctx.clip(); ctx.fillStyle = `rgba(120,170,200,${0.14 * ps})`; ctx.fillRect(sx - sl, sy, sl * 2, sl); ctx.restore();
      const bob = Math.sin(t * 1.6) * 4;
      chalk(ctx, 'rgba(239,232,216,0.95)', 3.5, 8); ctx.save(); ctx.translate(0, bob); paths(ctx, shipPaths(sx, sy, sl), ps); ctx.restore();
      ctx.strokeStyle = `rgba(160,200,225,${0.6 * ps})`; ctx.lineWidth = 2; ctx.shadowBlur = 0;
      for (let q = 0; q < 2; q++) { ctx.beginPath(); for (let x = sx - sl * 0.8; x <= sx + sl * 0.8; x += 8) { const yy = sy + 6 + q * 14 + Math.sin(x * 0.05 + t * 2 + q) * 3; x === sx - sl * 0.8 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); } ctx.stroke(); }
    }
    if (pb > 0) {
      const ray = seg(pb, 0, 0.45), body = seg(pb, 0.3, 1);
      ctx.save(); ctx.strokeStyle = `rgba(232,199,90,${0.55})`; ctx.lineWidth = 2.5; ctx.setLineDash([10, 9]);
      [[-0.5, -0.06], [0.5, -0.1], [-0.02, -0.37]].forEach(([u, v]) => { const a = [sx + u * sl, sy + v * sl], b = [bx + u * bl, by + v * bl];
        ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(M.lerp(a[0], b[0], ray), M.lerp(a[1], b[1], ray)); ctx.stroke(); });
      ctx.restore();
      if (body > 0) { ctx.strokeStyle = 'rgba(30,60,80,0)'; chalk(ctx, GOLD, 5, 16); ctx.shadowColor = 'rgba(255,214,140,0.6)'; paths(ctx, shipPaths(bx, by, bl), body); ctx.shadowBlur = 0;
        ctx.strokeStyle = `rgba(160,200,225,${0.5 * body})`; ctx.lineWidth = 2.5;
        for (let q = 0; q < 3; q++) { ctx.beginPath(); for (let x = bx - bl * 0.62; x <= bx + bl * 0.62; x += 12) { const yy = by + 10 + q * 20 + Math.sin(x * 0.02 + t * 1.6 + q) * 5; x === bx - bl * 0.62 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); } ctx.stroke(); } }
    }
    ctx.restore();
  };
  X.SELF.nxh2_ship = 0.01;

  // ================================================================ 52 작은 분필 저금통 (동전 몇 개가 들어감). (0,0) = 바닥 가운데
  // it: s 크기 · coin 동전이 떨어짐(cue|초) · n 동전 수 · draw 그리는 시간
  D.nxh2_pig = (ctx, it, k, age, info) => {
    const s = it.s || 1, p = E.inOutSine(seg(age, 0, it.draw || 0.9)), tc = tt(info, it.coin, 99), n = it.n || 3;
    ctx.save(); ctx.scale(s, s);
    if (p > 0) { const sh = ctx.createRadialGradient(0, -80, 0, 0, -80, 200); sh.addColorStop(0, `rgba(6,8,12,${0.9 * p})`); sh.addColorStop(1, 'rgba(6,8,12,0)'); ctx.fillStyle = sh; ctx.beginPath(); ctx.arc(0, -80, 200, 0, TAU); ctx.fill(); }
    const body = []; for (let i = 0; i <= 40; i++) { const a = (i / 40) * TAU; body.push([Math.cos(a) * 100, -78 + Math.sin(a) * 66]); }
    chalk(ctx, 'rgba(239,232,216,0.95)', 4 / s, 9);
    ctx.fillStyle = `rgba(16,18,24,${0.85 * p})`; ctx.beginPath(); ctx.ellipse(0, -78, 100, 66, 0, 0, TAU); ctx.fill();
    paths(ctx, [body, [[-60, -22], [-62, 0]], [[-20, -14], [-20, 0]], [[30, -14], [30, 0]], [[64, -24], [66, 0]],
      [[96, -100], [128, -96], [128, -64], [98, -60]], [[-70, -128], [-58, -160], [-38, -136]], [[-20, -146], [24, -146]], [[-102, -82], [-122, -92], [-112, -70], [-130, -64]]], p);
    ctx.shadowBlur = 0; ctx.fillStyle = `rgba(239,232,216,${p})`; ctx.beginPath(); ctx.arc(70, -96, 4.5, 0, TAU); ctx.fill();
    for (let i = 0; i < n; i++) { const f = seg(age, tc + i * 0.35, tc + i * 0.35 + 0.45); if (f <= 0 || f >= 1) continue;
      const y = M.lerp(-330, -146, E.inCubic(f)); ctx.save(); ctx.translate(2, y); ctx.scale(1, 0.4 + 0.6 * Math.abs(Math.cos(f * 7))); ctx.strokeStyle = GOLD; ctx.lineWidth = 3.5 / s; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(255,214,140,0.8)';
        ctx.beginPath(); ctx.arc(0, 0, 18, 0, TAU); ctx.stroke(); ctx.restore(); }
    ctx.restore();
  };
  X.SELF.nxh2_pig = 0.01;

  // ================================================================ 416 · 417 '가치' 곡선: 계단 꼭짓점에서 출발해 칸이 오를수록 더 가파르게 솟음 · gain 에 비용 선과의 사이가 금빛으로
  // it(절대): pts [[x,y]…] 곡선 · draw(cue) · dur · col · dash 점선 · line false 면 선 없이 · gain(cue) · base [[x,y]…] 비용 쪽 선(사이를 칠할 때)
  D.nxh2_value = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, td = tt(info, it.draw, 0), pd = E.inOutSine(seg(age, td, td + (it.dur || 1.6))), tg = tt(info, it.gain, 99), pg = seg(age, tg, tg + 0.8);
    const P = it.pts || []; if (P.length < 2) return;
    ctx.save(); ctx.translate(-ox, -oy);
    if (pg > 0 && it.base) {
      ctx.save(); ctx.beginPath(); P.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); it.base.slice().reverse().forEach(([x, y]) => ctx.lineTo(x, y)); ctx.closePath();
      const g = ctx.createLinearGradient(0, P[P.length - 1][1], 0, P[0][1]); g.addColorStop(0, `rgba(232,199,90,${0.34 * pg})`); g.addColorStop(1, `rgba(232,199,90,${0.06 * pg})`);
      ctx.fillStyle = g; ctx.fill(); ctx.restore();
    }
    if (it.line !== false) { chalk(ctx, it.col || RED, it.dash ? 4 : 6, 16); ctx.shadowColor = it.col === GOLD ? 'rgba(255,214,140,0.7)' : 'rgba(208,101,91,0.7)'; if (it.dash) ctx.setLineDash([14, 12]); paths(ctx, [P], pd); ctx.setLineDash([]); ctx.shadowBlur = 0; }
    if (it.line !== false && pd > 0 && pd < 1) { const L = plen(P) * pd; let acc = 0; for (let i = 1; i < P.length; i++) { const l = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]);
      if (acc + l >= L) { const u = (L - acc) / l; glow(ctx, M.lerp(P[i - 1][0], P[i][0], u), M.lerp(P[i - 1][1], P[i][1], u), 36, 0.9, '255,200,170'); break; } acc += l; } }
    if (it.line !== false && pd >= 1) { const q = P[P.length - 1]; glow(ctx, q[0], q[1], 46 + 6 * Math.sin(t * 3), 0.6, '255,200,170'); }
    ctx.restore();
  };
  X.SELF.nxh2_value = 0.01;
})();
