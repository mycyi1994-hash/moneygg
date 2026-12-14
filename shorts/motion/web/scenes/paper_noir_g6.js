// 오픈AI 편 어두운 판 — 구간 g6 전용 맞춤 그림 조각 (이름은 반드시 nxg6_ 로 시작). 공통 조각은 paper_noir.js (고치지 말고 필요하면 여기로 복사해 새 이름으로).
// 구간 g6 = 6장 뒷부분 (pos 148~174): 말이 바뀌었나 방법이 바뀌었나 → 계산을 쓰는 곳 → 수츠케버 · 사전학습의 끝 → 데이터의 벽 → 연구의 시대 → 일반화 → 전기의 벽
//   nxg6_archcine  실사(영상·사진)가 화면 가득에서 스타게이트 아치 모양으로 오므라들며 금빛 테두리 · 빛기둥 (문 부름)
//   nxg6_river     원근 들판 위 금빛 계산의 강: 갈래마다 cue 에 자라 나가고 알갱이가 흐름, 분필 둑
//   nxg6_cheap     분필 계단을 동전이 굴러 내려가며 10분의 1씩 작아지고, 아래에 쓰임의 불빛 언덕이 자람
//   nxg6_blocks    청사진 위 입체 계산 덩어리(서버 선반 결)가 솟음 · 점선 예상 · 금빛으로 채워짐
//   nxg6_stage     분필 큰 강연장: 관객 줄 · 무대 · 큰 화면 · 조명이 연사에게 떨어짐
//   nxg6_text      글 조각들이 사방에서 흘러 한 점(모델)으로 빨려 듦
//   nxg6_tubes     유리관 둘: 계산은 넘쳐 관이 위로 늘어나고, 데이터는 뚜껑에 막힘
//   nxg6_strata    땅 밑 글자 지층(데이터 = 화석 연료), 관으로 빨려 올라가 비어 감, 바닥
//   nxg6_knobs     분필 손잡이 셋: 돌고, 두 손잡이가 띠로 이어지고, 하나가 멈춤(붉게 떨림) · 책장이 빔
//   nxg6_wall      분필 벽돌 벽이 솟음 · 벽 너머로 넘는 점선 길(조심스레 깜빡임) · 벽을 타고 번개
//   nxg6_era       시간 띠가 그려지고 잘려 셋이 되고: 전구 · 칩 계단과 붉은 천장 · 천장에 그린 문과 쏟아지는 빛
//   nxg6_beacon    낱말 하나가 등대가 되어 빛을 돌리고 들판의 작은 불빛(사람)들이 그쪽으로 걸어감
//   nxg6_rails     레일 위 로봇 수레는 레일 끝에서 멈추고, 자전거 탄 사람은 그 너머로 감
//   nxg6_streets   위에서 본 골목 지도: 금빛 자전거 길이 처음 보는 골목으로 · 외운 길 깜빡임 · 균형
//   nxg6_trip      작은 분필 로봇이 걷다가 조약돌에 걸려 넘어짐
//   nxg6_fridge    분필 냉장고 문이 열리고 안쪽 불빛 · 재료 · 고른 것에 금빛 원
//   nxg6_thread    금빛 실 한 가닥이 화면을 가로질러 그려짐(빛 머리), 끝이 한 점으로 이어짐
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b';
  const E = M.ease;
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const chalk = (ctx, a = 0.92, w = 3.5, col = '239,232,216') => {
    ctx.strokeStyle = `rgba(${col},${a})`; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.shadowBlur = 10; ctx.shadowColor = `rgba(${col},0.35)`;
  };
  const glow = (ctx, x, y, R, a, rgb = '255,226,160') => {
    if (a <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, R); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, R, 0, TAU); ctx.fill();
  };
  const polyLen = (ps) => { const c = [0]; for (let i = 1; i < ps.length; i++) c.push(c[i - 1] + Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1])); return c; };
  const polyAt = (ps, cum, d) => {                                   // 길이 d 의 점과 방향
    const L = cum[cum.length - 1]; d = M.clamp(d, 0, L);
    let i = 1; while (i < ps.length - 1 && cum[i] < d) i++;
    const l = cum[i] - cum[i - 1] || 1, u = (d - cum[i - 1]) / l;
    return [M.lerp(ps[i - 1][0], ps[i][0], u), M.lerp(ps[i - 1][1], ps[i][1], u), Math.atan2(ps[i][1] - ps[i - 1][1], ps[i][0] - ps[i - 1][0])];
  };
  const strokePart = (ctx, ps, cum, d) => {                           // 길이 d 까지만 그림
    if (d <= 0 || ps.length < 2) return;
    ctx.beginPath(); ctx.moveTo(ps[0][0], ps[0][1]);
    for (let i = 1; i < ps.length; i++) {
      if (cum[i] <= d) ctx.lineTo(ps[i][0], ps[i][1]);
      else { const u = (d - cum[i - 1]) / (cum[i] - cum[i - 1]); ctx.lineTo(M.lerp(ps[i - 1][0], ps[i][0], u), M.lerp(ps[i - 1][1], ps[i][1], u)); break; }
    }
    ctx.stroke();
  };
  const font = (w, s) => (X.sansF ? X.sansF(w, s) : `${w} ${s}px sans-serif`);

  // ---------------------------------------------------------------- 실사가 아치(스타게이트 문) 모양으로 오므라듦
  // it: w h (처음 사각, 기본 화면 가득) · clip|img · zoom [a,b] · kb · fx fy · grade · letterbox · at(cue) dur · aw ah (아치 크기) ax ay (아치 바닥 가운데, 조각 기준)
  //     rim (테두리 그려짐 시작 cue|초, 기본 at+dur*0.5) · beam (빛기둥 cue|초)
  D.nxg6_archcine = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1920, h = it.h || 880, a0 = Math.min(1, age / (it.fin || 0.8));
    const ta = tt(info, it.at, 2), dur = it.dur || 1.3, u = E.inOutCubic(seg(age, ta, ta + dur));
    const aw = it.aw || 560, ah = it.ah || 700, ax = it.ax || 0, ay = it.ay == null ? h / 2 - 50 : it.ay;
    const h0 = it.letterbox ? Math.min(h, w / 2.39) : h;
    const sl = ah - aw / 2, arc = Math.PI * aw / 2, LA = 2 * sl + arc + aw, b1 = sl / LA, b2 = (sl + arc) / LA, b3 = (2 * sl + arc) / LA;
    const archPt = (s) => {
      if (s <= b1) return [ax - aw / 2, ay - (s / b1) * sl];
      if (s <= b2) { const a = Math.PI + ((s - b1) / (b2 - b1)) * Math.PI; return [ax + Math.cos(a) * aw / 2, ay - ah + aw / 2 + Math.sin(a) * aw / 2]; }
      if (s <= b3) return [ax + aw / 2, ay - sl + ((s - b2) / (b3 - b2)) * sl];
      return [ax + aw / 2 - ((s - b3) / (1 - b3)) * aw, ay];
    };
    const rectPt = (s) => {
      if (s <= b1) return [-w / 2, h0 / 2 - (s / b1) * h0];
      if (s <= b2) return [-w / 2 + ((s - b2 + (b2 - b1)) / (b2 - b1)) * w, -h0 / 2];
      if (s <= b3) return [w / 2, -h0 / 2 + ((s - b2) / (b3 - b2)) * h0];
      return [w / 2 - ((s - b3) / (1 - b3)) * w, h0 / 2];
    };
    const N = 160, path = new Path2D();
    for (let i = 0; i <= N; i++) { const s = i / N, p = rectPt(s), q = archPt(s), x = M.lerp(p[0], q[0], u), y = M.lerp(p[1], q[1], u); i ? path.lineTo(x, y) : path.moveTo(x, y); }
    path.closePath();
    const bm = it.beam != null ? seg(age, tt(info, it.beam, 99), tt(info, it.beam, 99) + 1.2) : 0;
    ctx.save(); ctx.globalAlpha *= a0;
    if (bm > 0) {                                                    // 아치 위로 솟는 빛기둥
      const gb = ctx.createLinearGradient(0, ay - ah - 420, 0, ay - ah * 0.5);
      gb.addColorStop(0, 'rgba(255,220,150,0)'); gb.addColorStop(1, `rgba(255,220,150,${0.2 * bm * (0.85 + 0.15 * Math.sin(t * 1.7))})`);
      ctx.fillStyle = gb; ctx.beginPath(); ctx.moveTo(ax - aw * 0.34, ay - ah * 0.5); ctx.lineTo(ax + aw * 0.34, ay - ah * 0.5); ctx.lineTo(ax + aw * 0.12, ay - ah - 420); ctx.lineTo(ax - aw * 0.12, ay - ah - 420); ctx.closePath(); ctx.fill();
    }
    ctx.save(); ctx.clip(path);
    const kb = E.inOutSine(seg(age, 0, it.kb || 9)), zz = it.zoom || [1, 1.06], z = M.lerp(zz[0], zz[1], kb);
    ctx.filter = it.grade || 'saturate(0.65) brightness(0.88) contrast(1.12)';
    if (it.clip) D.footage(ctx, { ...it, frame: 'none', w, h, zoom: z, tint: 0, clean: true }, k, age, info);
    else { const img = X.imgs[it.img]; if (img) X.drawImg(ctx, img, w, h, { zoom: z, fx: it.fx, fy: it.fy }); }
    ctx.filter = 'none';
    if (u > 0) {                                                     // 아치 안쪽 가장자리가 어둠으로 녹음 + 따뜻한 안쪽 빛
      ctx.save(); ctx.filter = 'blur(18px)'; ctx.strokeStyle = `rgba(10,11,14,${0.8 * u})`; ctx.lineWidth = 70; ctx.stroke(path); ctx.restore();
      if (bm > 0) { ctx.globalCompositeOperation = 'screen'; glow(ctx, ax, ay - ah * 0.45, aw * 0.9, 0.22 * bm); ctx.globalCompositeOperation = 'source-over'; }
    }
    ctx.restore();
    if (it.letterbox && u < 1) {                                     // 처음엔 영화 화면비 띠
      ctx.save(); ctx.globalAlpha *= 1 - u; const bar = (h - h0) / 2;
      if (bar > 0) { ctx.fillStyle = '#050506'; ctx.fillRect(-w / 2, -h / 2, w, bar); ctx.fillRect(-w / 2, h / 2 - bar, w, bar); }
      ctx.restore();
    }
    const tr = tt(info, it.rim, ta + dur * 0.5), r = E.inOutSine(seg(age, tr, tr + 1.3));
    if (r > 0) {                                                     // 금빛 테두리가 왼쪽 아래부터 그려짐 + 빛 머리
      const M2 = 140, n = Math.max(2, Math.round(M2 * r));
      ctx.save(); ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(255,215,140,0.8)'; ctx.lineCap = 'round';
      ctx.beginPath(); for (let i = 0; i < n; i++) { const p = archPt(Math.min(b3, (i / (M2 - 1)) * b3)); i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); } ctx.stroke();
      if (r < 1) { const p = archPt(Math.min(b3, ((n - 1) / (M2 - 1)) * b3)); glow(ctx, p[0], p[1], 46, 0.9, '255,240,205'); }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg6_archcine = 0.01;

  // ---------------------------------------------------------------- 원근 들판 위 금빛 계산의 강 (갈래마다 자라 나감)
  // it: branches [[pts(절대 좌표), cue|초, 시작 폭, 끝 폭]] · gdur 자라는 시간 · n 갈래마다 알갱이 · speed · banks 분필 둑 · wide(cue) wideX 넓어지는 배율
  D.nxg6_river = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, a0 = Math.min(1, age / 0.6);
    const wt = it.wide != null ? E.inOutSine(seg(age, tt(info, it.wide, 99), tt(info, it.wide, 99) + 1.6)) : 0, wf = 1 + ((it.wideX || 1.6) - 1) * wt;
    ctx.save(); ctx.globalAlpha *= a0; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    (it.branches || []).forEach((b, bi) => {
      const ps = b[0].map(([x, y]) => [x - ox, y - oy]), cum = polyLen(ps), L = cum[cum.length - 1];
      const t0 = tt(info, b[1], 0), p = E.inOutSine(seg(age, t0, t0 + (it.gdur || 1.6))); if (p <= 0) return;
      const w0 = (b[2] || 6) * wf, w1 = (b[3] || 30) * wf, dmax = L * p;
      const S = 40;                                                 // 폭이 변하는 띠: 짧은 마디마다 굵기를 바꿔 그림
      [[2.6, 0.08], [1.0, 0.32], [0.28, 0.9]].forEach(([mul, al], layer) => {
        ctx.strokeStyle = layer === 2 ? 'rgba(255,240,200,1)' : 'rgba(232,199,90,1)'; ctx.globalAlpha = a0 * al;
        if (layer === 1) { ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(232,199,90,0.7)'; } else ctx.shadowBlur = 0;
        for (let i = 0; i < S; i++) {
          const da = (i / S) * L, db = Math.min(((i + 1) / S) * L, dmax); if (da >= dmax) break;
          const A = polyAt(ps, cum, da), B = polyAt(ps, cum, db + 0.5);
          ctx.lineWidth = Math.max(1, M.lerp(w0, w1, (da + db) / 2 / L) * mul);
          ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.stroke();
        }
      });
      ctx.shadowBlur = 0;
      if (it.banks !== false) {                                    // 분필 둑 (강 양쪽 선)
        ctx.globalAlpha = a0 * 0.5; ctx.strokeStyle = IVORY; ctx.lineWidth = 1.6;
        [-1, 1].forEach((sd) => {
          ctx.beginPath(); let first = true;
          for (let i = 0; i <= S; i++) {
            const d = (i / S) * L; if (d > dmax) break;
            const P = polyAt(ps, cum, d), ww = M.lerp(w0, w1, d / L) * 0.75 + 6, nx = -Math.sin(P[2]) * sd * ww, ny = Math.cos(P[2]) * sd * ww;
            first ? ctx.moveTo(P[0] + nx, P[1] + ny) : ctx.lineTo(P[0] + nx, P[1] + ny); first = false;
          }
          ctx.stroke();
        });
      }
      const R = M.rng(70 + bi * 13), n = it.n || 60;              // 흐르는 알갱이
      for (let i = 0; i < n; i++) {
        const off = R(), jit = R() - 0.5, sz = 1.1 + R() * 2.2, sp = (it.speed || 0.3) * (0.8 + R() * 0.4), wc = R() < 0.8;
        const uu = (t * sp + off) % 1, d = uu * L; if (d > dmax) continue;
        const P = polyAt(ps, cum, d), ww = M.lerp(w0, w1, d / L) * 0.8, nx = -Math.sin(P[2]) * jit * ww, ny = Math.cos(P[2]) * jit * ww;
        ctx.globalAlpha = a0 * 0.95 * Math.sin(Math.min(1, uu * 1.2) * Math.PI * 0.5 + 0.2);
        ctx.fillStyle = wc ? 'rgba(255,230,170,1)' : 'rgba(255,250,235,1)';
        ctx.beginPath(); ctx.arc(P[0] + nx, P[1] + ny, sz * M.lerp(0.6, 1.5, d / L), 0, TAU); ctx.fill();
      }
      if (p < 1) { const P = polyAt(ps, cum, dmax); ctx.globalAlpha = a0; glow(ctx, P[0], P[1], 40, 0.85, '255,236,190'); }
    });
    ctx.restore();
  };
  X.SELF.nxg6_river = 0.01;

  // ---------------------------------------------------------------- 계단을 굴러 내려가며 작아지는 동전 + 자라는 불빛 언덕
  // it: sx sy (첫 단 왼쪽 위, 조각 기준) · sw sh 단 폭·높이 · drop [cue1, cue2] · vals ['1','1/10','1/100'] · rr 반지름 셋
  //     hill: [mx, my, mw, mh] · lights [[cue|초, 몇 개까지]…] · steps 단 개수(3)
  D.nxg6_cheap = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, sx = it.sx || -500, sy = it.sy || -250, sw = it.sw || 300, sh = it.sh || 170, ns = it.steps || 3;
    const pd = E.inOutSine(seg(age, 0, 1.2)), rr = it.rr || [84, 27, 9], vals = it.vals || ['1', '1/10', '1/100'];
    ctx.save();
    const st = [[sx, sy]]; for (let i = 0; i < ns; i++) { st.push([sx + (i + 1) * sw, sy + i * sh]); st.push([sx + (i + 1) * sw, sy + (i + 1) * sh]); }
    const cum = polyLen(st); chalk(ctx, 0.9, 4); strokePart(ctx, st, cum, cum[cum.length - 1] * pd);
    ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(239,232,216,0.16)'; ctx.lineWidth = 1.4;           // 단 아래 빗금 (분필 그늘)
    for (let i = 0; i < ns; i++) for (let q = 0; q < 7; q++) { const x = sx + i * sw + 30 + q * (sw - 40) / 7, y = sy + i * sh + 14; if (pd < (i + 0.6) / ns) continue; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 22, y + 30); ctx.stroke(); }
    const dr = (it.drop || []).map((c) => tt(info, c, 99));
    let stg = 0, f = 0; dr.forEach((d, i) => { if (age >= d) { stg = i + 1; f = seg(age, d, d + 0.75); } });
    const pos = (i) => [sx + i * sw + sw * 0.55, sy + i * sh - rr[i]];
    const A = pos(Math.max(0, stg - 1)), B = pos(stg), e = stg === 0 ? 1 : E.inOutSine(f);
    const cx = stg === 0 ? B[0] : M.lerp(A[0], B[0], e), cy = stg === 0 ? B[1] : M.lerp(A[1], B[1], e) - Math.sin(e * Math.PI) * 70;
    const r = stg === 0 ? rr[0] : M.lerp(rr[stg - 1], rr[stg], e), ca = seg(age, 0.6, 1.2);
    if (ca > 0) {                                                  // 금화 (테두리 · 안쪽 고리 · 빛)
      ctx.save(); ctx.globalAlpha *= ca; glow(ctx, cx, cy, r * 2.6, 0.35);
      ctx.fillStyle = 'rgba(70,56,24,0.95)'; ctx.beginPath(); ctx.arc(cx, cy, r, 0, TAU); ctx.fill();
      ctx.strokeStyle = GOLD; ctx.lineWidth = Math.max(1.5, r * 0.08); ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(232,199,90,0.8)'; ctx.stroke();
      if (r > 14) { ctx.lineWidth = Math.max(1, r * 0.035); ctx.beginPath(); ctx.arc(cx, cy, r * 0.74, 0, TAU); ctx.stroke(); }
      ctx.restore();
      const vi = stg === 0 ? 0 : e > 0.5 ? stg : stg - 1, vs = [64, 48, 40][vi];
      X.text(ctx, vals[vi], cx, cy - Math.max(r, 14) - 26, { font: 'serif', size: vs, color: '#f3efe6', weight: 800 });
    }
    if (it.hill) {                                                  // 쓰임의 불빛 언덕 (아래부터 차오름)
      const [mx, my, mw, mh] = it.hill, R = M.rng(91), N = 520, pts = [];
      for (let i = 0; i < N; i++) { const uu = R() * 2 - 1, vv = Math.pow(R(), 1.6); pts.push([mx + uu * mw, my - vv * (1 - uu * uu) * mh, vv, R(), R()]); }
      pts.sort((p, q) => p[2] - q[2]);
      let cnt = 0; (it.lights || []).forEach(([c, m]) => { const tc = tt(info, c, 99); cnt = Math.max(cnt, Math.floor(m * E.outCubic(seg(age, tc, tc + 1.6)))); });
      for (let i = 0; i < Math.min(cnt, N); i++) {
        const [x, y, , ph, cl] = pts[i], tw = 0.55 + 0.45 * Math.sin(t * (1.5 + ph * 2) + ph * 9);
        ctx.globalAlpha = 0.9 * tw; ctx.fillStyle = cl < 0.75 ? 'rgba(255,214,140,1)' : 'rgba(239,232,216,1)';
        ctx.beginPath(); ctx.arc(x, y, 1.6 + ph * 2.2, 0, TAU); ctx.fill();
        if (ph > 0.86) { ctx.globalAlpha = 0.25 * tw; ctx.beginPath(); ctx.arc(x, y, 7, 0, TAU); ctx.fill(); }
      }
      ctx.globalAlpha = 1;
    }
    ctx.restore();
  };
  X.SELF.nxg6_cheap = 0.01;

  // ---------------------------------------------------------------- 청사진 위 입체 계산 덩어리
  // it: blocks [[x(조각 기준 앞면 가운데), 높이, 솟는 cue|초, 'solid'|'ghost'|'gold', 폭]] · bw 기본 폭 · dep 깊이 · ref [블록 번호, cue] (그 높이에 점선 가로줄)
  D.nxg6_blocks = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, dep = it.dep || 110, dx = dep * 0.62, dy = -dep * 0.42;
    ctx.save(); ctx.lineJoin = 'round';
    chalk(ctx, 0.5, 2); ctx.beginPath(); ctx.moveTo(-900, 0); ctx.lineTo(900, 0); ctx.stroke(); ctx.shadowBlur = 0;   // 바닥선
    const hOf = (b) => b[1] * E.outCubic(seg(age, tt(info, b[2], 0), tt(info, b[2], 0) + (b[3] === 'ghost' ? 1.4 : 1.8)));
    if (it.ref) {
      const b = it.blocks[it.ref[0]], r = seg(age, tt(info, it.ref[1], 99), tt(info, it.ref[1], 99) + 0.8), y = -b[1];
      if (r > 0) { ctx.save(); ctx.setLineDash([12, 10]); ctx.strokeStyle = `rgba(239,232,216,${0.55 * r})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(b[0] - (b[4] || it.bw || 200) / 2, y); ctx.lineTo(b[0] - (b[4] || it.bw || 200) / 2 + 1500 * r, y); ctx.stroke(); ctx.restore(); }
    }
    (it.blocks || []).forEach((b, bi) => {
      const H = hOf(b); if (H <= 0.5) return;
      const W = b[4] || it.bw || 200, x0 = b[0] - W / 2, sty = b[3] || 'solid', ghost = sty === 'ghost', gold = sty === 'gold';
      const col = gold ? '232,199,90' : '239,232,216';
      ctx.save();
      if (gold) {                                                   // 꼭대기 위 빛기둥
        const gb = ctx.createLinearGradient(0, -H - 420, 0, -H); gb.addColorStop(0, 'rgba(255,220,150,0)'); gb.addColorStop(1, `rgba(255,220,150,${0.22 * (0.85 + 0.15 * Math.sin(t * 1.8))})`);
        ctx.fillStyle = gb; ctx.beginPath(); ctx.moveTo(x0 + 10, -H); ctx.lineTo(x0 + W + dx - 10, -H + dy); ctx.lineTo(x0 + W * 0.7 + dx, -H - 420); ctx.lineTo(x0 + W * 0.3, -H - 420); ctx.closePath(); ctx.fill();
        glow(ctx, x0 + W / 2, -H * 0.5, W * 1.4, 0.18);
      }
      if (ghost) { ctx.setLineDash([10, 8]); ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(239,232,216,0.7)'; ctx.fillStyle = 'rgba(20,30,48,0.25)'; }
      else { ctx.lineWidth = gold ? 3.4 : 2.6; ctx.strokeStyle = `rgba(${col},0.95)`; ctx.fillStyle = gold ? 'rgba(70,56,24,0.85)' : 'rgba(16,24,38,0.9)'; ctx.shadowBlur = gold ? 16 : 8; ctx.shadowColor = `rgba(${col},0.55)`; }
      const face = () => { ctx.beginPath(); ctx.rect(x0, -H, W, H); };
      ctx.beginPath(); ctx.moveTo(x0, -H); ctx.lineTo(x0 + dx, -H + dy); ctx.lineTo(x0 + W + dx, -H + dy); ctx.lineTo(x0 + W, -H); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(x0 + W, -H); ctx.lineTo(x0 + W + dx, -H + dy); ctx.lineTo(x0 + W + dx, dy); ctx.lineTo(x0 + W, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
      face(); ctx.fill(); ctx.stroke();
      if (!ghost) {                                                 // 앞면: 서버 선반 결 + 깜빡이는 불빛
        ctx.save(); face(); ctx.clip(); ctx.shadowBlur = 0; ctx.setLineDash([]);
        const R = M.rng(30 + bi * 7);
        for (let y = -10; y > -H + 6; y -= 16) {
          ctx.strokeStyle = `rgba(${col},0.16)`; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x0 + 8, y); ctx.lineTo(x0 + W - 8, y); ctx.stroke();
          const on = 0.35 + 0.65 * Math.max(0, Math.sin(t * (1.2 + R() * 2.4) + R() * 6));
          ctx.fillStyle = `rgba(${R() < 0.75 ? '255,214,140' : '127,179,200'},${0.8 * on})`; ctx.fillRect(x0 + W - 22, y - 9, 7, 3); ctx.fillRect(x0 + 12, y - 9, 18 + R() * 30, 2.5);
        }
        ctx.restore();
      }
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxg6_blocks = 0.01;

  // ---------------------------------------------------------------- 분필 강연장: 관객 줄 · 무대 · 큰 화면 · 조명
  // it: (x,y) = 화면 가운데 · sw sh 화면 크기 · stageY 무대 앞선(조각 기준) · podX 연사 자리 · spot(cue|초) · say(cue|초, 화면이 밝아짐) · rows 관객 줄 수
  D.nxg6_stage = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, sw = it.sw || 900, sh = it.sh || 380, stY = it.stageY || 330, px = it.podX == null ? -560 : it.podX;
    const pd = E.inOutSine(seg(age, 0, 1.4)), ts = tt(info, it.spot, 1.5), sp = E.outCubic(seg(age, ts, ts + 0.9)), sy2 = seg(age, tt(info, it.say, 99), tt(info, it.say, 99) + 0.8);
    ctx.save();
    const g = ctx.createRadialGradient(0, 0, 0, 0, 0, sw * 0.9);    // 큰 화면 빛
    g.addColorStop(0, `rgba(160,200,230,${0.10 + 0.12 * sy2})`); g.addColorStop(1, 'rgba(160,200,230,0)'); ctx.fillStyle = g; ctx.fillRect(-sw, -sh, sw * 2, sh * 2);
    ctx.fillStyle = `rgba(18,26,36,${0.85 * pd})`; ctx.fillRect(-sw / 2, -sh / 2, sw, sh);
    chalk(ctx, 0.85 * pd, 3); ctx.strokeRect(-sw / 2, -sh / 2, sw, sh);
    ctx.shadowBlur = 0; chalk(ctx, 0.55 * pd, 2);                                          // 무대 바닥 (원근 사다리꼴)
    ctx.beginPath(); ctx.moveTo(-sw * 0.95, stY); ctx.lineTo(sw * 0.95, stY); ctx.moveTo(-sw * 0.78, sh / 2 + 40); ctx.lineTo(sw * 0.78, sh / 2 + 40);
    ctx.moveTo(-sw * 0.78, sh / 2 + 40); ctx.lineTo(-sw * 0.95, stY); ctx.moveTo(sw * 0.78, sh / 2 + 40); ctx.lineTo(sw * 0.95, stY); ctx.stroke();
    if (sp > 0) {                                                  // 위에서 떨어지는 조명 + 먼지
      const top = [px + 260, -sh / 2 - 220], bx = px, by = stY - 6;
      ctx.save(); ctx.globalCompositeOperation = 'screen';
      const gc = ctx.createLinearGradient(top[0], top[1], bx, by); gc.addColorStop(0, `rgba(255,236,200,${0.05 * sp})`); gc.addColorStop(1, `rgba(255,236,200,${0.30 * sp})`);
      ctx.fillStyle = gc; ctx.beginPath(); ctx.moveTo(top[0] - 18, top[1]); ctx.lineTo(top[0] + 18, top[1]); ctx.lineTo(bx + 120, by); ctx.lineTo(bx - 120, by); ctx.closePath(); ctx.fill();
      ctx.fillStyle = `rgba(255,236,200,${0.22 * sp})`; ctx.beginPath(); ctx.ellipse(bx, by, 130, 22, 0, 0, TAU); ctx.fill();
      const R = M.rng(5); for (let i = 0; i < 40; i++) { const uu = (R() + t * 0.04) % 1, x = M.lerp(top[0], bx, uu) + (R() - 0.5) * 200 * uu, y = M.lerp(top[1], by, uu); ctx.fillStyle = `rgba(255,240,210,${0.5 * sp * R()})`; ctx.fillRect(x, y, 2, 2); }
      ctx.restore();
      ctx.save(); ctx.globalAlpha *= sp; chalk(ctx, 0.95, 3.4);                          // 연사 (분필 사람) + 연단
      ctx.beginPath(); ctx.arc(bx, by - 150, 17, 0, TAU); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(bx, by - 132); ctx.lineTo(bx, by - 70); ctx.moveTo(bx, by - 120); ctx.lineTo(bx + 28, by - 92); ctx.moveTo(bx, by - 120); ctx.lineTo(bx - 22, by - 88); ctx.moveTo(bx, by - 70); ctx.lineTo(bx - 14, by - 4); ctx.moveTo(bx, by - 70); ctx.lineTo(bx + 14, by - 4); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(bx + 34, by - 96); ctx.lineTo(bx + 86, by - 96); ctx.lineTo(bx + 78, by); ctx.lineTo(bx + 42, by); ctx.closePath(); ctx.stroke();
      ctx.restore();
    }
    const rows = it.rows || 4, R2 = M.rng(11);                     // 관객 머리 줄 (앞이 크고 어둡게)
    for (let r = 0; r < rows; r++) {
      const au = tt(info, it.aud, 0.2), ry = stY + 120 + r * 70, s = 0.8 + r * 0.22, n = Math.round(22 - r * 2.5), span = sw * (1.05 + r * 0.14), ra = seg(age, au + r * 0.45, au + 0.6 + r * 0.45);
      for (let i = 0; i < n; i++) {
        const x = -span / 2 + (i + 0.5) * span / n + (R2() - 0.5) * 14, y = ry + (R2() - 0.5) * 8, hr = 22 * s;
        if (ra <= 0) continue;
        ctx.save(); ctx.globalAlpha *= ra; ctx.fillStyle = 'rgba(8,9,12,0.96)';
        ctx.beginPath(); ctx.arc(x, y, hr, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(x, y + hr * 2.2, hr * 2.1, hr * 1.4, 0, Math.PI, TAU); ctx.fill();
        ctx.strokeStyle = 'rgba(239,232,216,0.32)'; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.arc(x, y, hr, Math.PI * 1.05, Math.PI * 1.95); ctx.stroke();
        ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxg6_stage = 0.01;

  // ---------------------------------------------------------------- 글 조각이 사방에서 흘러 한 점으로
  // it: (x,y) 모이는 점 · src [x0, y0, x1, y1] 시작 영역(조각 기준) · n · speed · at(cue|초) · words 목록
  const WORDS = ['오늘', '날씨', '사람', '그리고', 'the', 'of', 'and', '데이터', '메뉴', '생각', '이야기', 'is', 'to', '지도', '역사', '음악', '과학', 'in', '편지', '뉴스', '요리', '질문', '답', 'data', 'web', '책', '논문', '대화', 'what', '왜', '어떻게', '시장', '사진', '노래'];
  D.nxg6_text = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, t0 = tt(info, it.at, 0), on = seg(age, t0, t0 + 1.0); if (on <= 0) return;
    const s = it.src || [-900, -380, -500, 380], n = it.n || 110, R = M.rng(it.seed || 21), ws = it.words || WORDS;
    ctx.save(); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    for (let i = 0; i < n; i++) {
      const x0 = M.lerp(s[0], s[2], R()), y0 = M.lerp(s[1], s[3], R()), off = R(), sp = (it.speed || 0.22) * (0.7 + R() * 0.6), w = ws[Math.floor(R() * ws.length)], sz = 18 + R() * 22, bend = (R() - 0.5) * 260, gc = R() < 0.18;
      const uu = ((t - t0) * sp + off) % 1;
      const e = E.inCubic(uu), x = M.lerp(x0, 0, e), y = M.lerp(y0, 0, e) + Math.sin(uu * Math.PI) * bend * (1 - e);
      ctx.globalAlpha = on * Math.min(1, uu * 5) * (1 - Math.pow(uu, 4)) * 0.85;
      ctx.fillStyle = gc ? 'rgba(255,214,140,1)' : 'rgba(239,232,216,1)';
      ctx.font = font(600, Math.max(8, sz * (1 - 0.75 * e))); ctx.fillText(w, x, y);
    }
    ctx.restore();
  };
  X.SELF.nxg6_text = 0.01;

  // ---------------------------------------------------------------- 유리관 둘: 계산은 넘쳐 관이 늘어나고, 데이터는 뚜껑에 막힘
  // it: tubes [[x, 관 폭, 처음 관 높이, 'grow'|'cap', 채움 시작 cue|초, 색 rgb, 뚜껑 cue|초]] · (x,y) 바닥
  D.nxg6_tubes = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, a0 = E.outCubic(seg(age, 0, 0.8));
    ctx.save(); ctx.globalAlpha *= a0;
    (it.tubes || []).forEach((tb, ti) => {
      const [x, W, H0, kind, c0, rgb, capC] = tb, tf = tt(info, c0, 0), el = Math.max(0, age - tf);
      let level, Ht = H0;
      if (kind === 'grow') { level = 40 + el * (it.rate || 150); Ht = Math.max(H0, level + 50); }
      else { const tc = tt(info, capC, 99), el2 = Math.min(el, Math.max(0, tc - tf)); level = Math.min(H0 * 0.9, 40 + el2 * (it.rate || 150)); }
      if (age < tf) level = 40;
      const lv = level, top = -Ht, r = W / 2;
      if (lv > 2) {                                                // 안쪽 액체 + 거품
        ctx.save(); ctx.beginPath(); ctx.rect(x - r + 3, -lv, W - 6, lv); ctx.clip();
        const g = ctx.createLinearGradient(0, -lv, 0, 0); g.addColorStop(0, `rgba(${rgb},0.85)`); g.addColorStop(1, `rgba(${rgb},0.35)`); ctx.fillStyle = g; ctx.fillRect(x - r, -lv, W, lv);
        const R = M.rng(40 + ti * 9); for (let i = 0; i < 18; i++) { const uu = (t * (0.2 + R() * 0.3) + R()) % 1; ctx.fillStyle = 'rgba(255,250,235,0.45)'; ctx.beginPath(); ctx.arc(x - r + 10 + R() * (W - 20), -uu * lv, 1.5 + R() * 2.5, 0, TAU); ctx.fill(); }
        ctx.restore();
        ctx.fillStyle = `rgba(${rgb},0.9)`; ctx.beginPath(); ctx.ellipse(x, -lv, r - 3, 9, 0, 0, TAU); ctx.fill();
        if (kind === 'grow') glow(ctx, x, -lv, W * 1.3, 0.25, rgb);
      }
      chalk(ctx, 0.92, 3.2);                                         // 유리관 (위로 늘어나면 새 마디가 그려짐)
      ctx.beginPath(); ctx.moveTo(x - r, top); ctx.lineTo(x - r, 0); ctx.ellipse(x, 0, r, 12, 0, Math.PI, 0, true); ctx.lineTo(x + r, top); ctx.stroke();
      ctx.beginPath(); ctx.ellipse(x, top, r, 12, 0, 0, TAU); ctx.stroke();
      ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(239,232,216,0.22)'; ctx.lineWidth = 1.4;
      for (let y = -60; y > top + 20; y -= 60) { ctx.beginPath(); ctx.moveTo(x - r, y); ctx.lineTo(x - r + 16, y); ctx.stroke(); }
      ctx.beginPath(); ctx.moveTo(x - r + 8, top + 20); ctx.lineTo(x - r + 8, -20); ctx.stroke();   // 유리 반사
      if (kind === 'cap') {                                         // 뚜껑 (붉은 막힘)
        const tc = tt(info, capC, 99), cp = E.outCubic(seg(age, tc, tc + 0.5)), cy = -Math.min(H0 * 0.9, 40 + Math.max(0, tc - tf) * (it.rate || 150)) - 10;
        if (cp > 0) { ctx.save(); ctx.strokeStyle = RED; ctx.lineWidth = 7; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(208,101,91,0.8)'; ctx.globalAlpha *= cp;
          ctx.beginPath(); ctx.moveTo(x - r - 26, cy - (1 - cp) * 60); ctx.lineTo(x + r + 26, cy - (1 - cp) * 60); ctx.stroke(); ctx.restore(); }
      }
    });
    ctx.restore();
  };
  X.SELF.nxg6_tubes = 0.01;

  // ---------------------------------------------------------------- 땅 밑 글자 지층 (데이터 = 화석 연료)
  // it: (x,y) = 지층 왼쪽 위 · w h · layers 수 · wx 우물 x(조각 기준) · show(cue|초) · use(cue|초, 빨아올림) · again(cue|초, 빈 자리 점선) · drain 다 빠지는 데 걸리는 초
  const strataCache = {};
  D.nxg6_strata = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1400, h = it.h || 300, nl = it.layers || 5, wx = it.wx == null ? 200 : it.wx;
    const ts = tt(info, it.show, 0), sh = E.inOutSine(seg(age, ts, ts + 1.4)), tu = tt(info, it.use, 99), dr = it.drain || 3.2, ug = seg(age, tu, tu + dr) * (it.umax || 1), ta = tt(info, it.again, 99), ag = seg(age, ta, ta + 0.8);
    const cols = ['150,108,60', '118,92,62', '170,128,72', '98,80,58', '140,104,66', '120,96,70'];
    ctx.save();
    const lh = h / nl, key = `${it.seed || 77}:${w}:${h}:${nl}:${wx}`;
    if (!strataCache[key]) {                                        // 글자 자리는 한 번만 정함 (빠져나가도 나머지가 흔들리지 않게)
      const R = M.rng(it.seed || 77), gl = [];
      for (let L = 0; L < nl; L++) for (let r = 0; r < 2; r++) for (let c = 0; c < Math.floor(w / 78); c++) {
        const gx = c * 78 + 16 + (r % 2) * 36 + (R() - 0.5) * 10, gy = L * lh + 22 + r * (lh - 22) / 2 + (R() - 0.5) * 6, wd = WORDS[Math.floor(R() * WORDS.length)];
        const dist = Math.hypot(gx - wx, gy * 2.2) / Math.hypot(w, h * 2.2) * 0.95 + 0.04 * R(), col = R() < 0.15 ? '255,214,140' : cols[(L + c) % cols.length];
        gl.push([L, gx, gy, wd, dist, col]);
      }
      strataCache[key] = gl;
    }
    for (let L = 0; L < nl; L++) {                                  // 층마다 물결진 띠
      const y0 = L * lh, reveal = seg(sh * nl, L, L + 1); if (reveal <= 0) continue;
      ctx.save(); ctx.globalAlpha *= reveal;
      ctx.fillStyle = `rgba(${cols[L % cols.length]},0.16)`; ctx.beginPath(); ctx.moveTo(0, y0 + 6);
      for (let x = 0; x <= w; x += 40) ctx.lineTo(x, y0 + 6 + Math.sin(x * 0.006 + L) * 8); ctx.lineTo(w, y0 + lh); ctx.lineTo(0, y0 + lh); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = 'rgba(239,232,216,0.22)'; ctx.lineWidth = 1.4; ctx.beginPath(); for (let x = 0; x <= w; x += 40) { const y = y0 + 6 + Math.sin(x * 0.006 + L) * 8; x ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke();
      ctx.restore();
    }
    ctx.save(); ctx.font = font(600, 22); ctx.textBaseline = 'middle';  // 층 안에 박힌 글자 (관에 가까운 것부터 빠져나감)
    strataCache[key].forEach(([L, gx, gy, wd, dist, col]) => {
      const reveal = seg(sh * nl, L, L + 1); if (reveal <= 0) return;
      if (ug > dist) { if (ag > 0) { ctx.globalAlpha = reveal; ctx.fillStyle = `rgba(208,101,91,${0.35 * ag})`; ctx.fillRect(gx, gy - 1, 22, 2); } return; }   // 빠져나간 자리: 붉은 빈칸 (다시 차지 않음)
      ctx.globalAlpha = reveal; ctx.fillStyle = `rgba(${col},0.95)`; ctx.fillText(wd, gx, gy);
    });
    ctx.restore();
    const R = M.rng((it.seed || 77) + 1);
    const pipeY = h * 0.92;                                         // 우물 관 (땅 위에서 지층 깊이까지)
    ctx.save(); chalk(ctx, 0.9 * sh, 3); ctx.beginPath(); ctx.moveTo(wx - 5, -10); ctx.lineTo(wx - 5, pipeY * sh); ctx.moveTo(wx + 5, -10); ctx.lineTo(wx + 5, pipeY * sh); ctx.stroke(); ctx.restore();
    if (age > tu) {                                    // 빨려 올라가는 금빛 알갱이 (관을 타고 땅 위로)
      const n = 60;
      for (let i = 0; i < n; i++) {
        const sx2 = R() * w, sy2 = R() * h, off = R(), uu = ((age - tu) * (0.5 + R() * 0.4) + off) % 1, half = uu < 0.5;
        const x = half ? M.lerp(sx2, wx, uu * 2) : wx + Math.sin(i * 7.1) * 3, y = half ? M.lerp(sy2, pipeY, uu * 2) : M.lerp(pipeY, -120, (uu - 0.5) * 2);
        ctx.fillStyle = `rgba(255,214,140,${0.85 * Math.sin(uu * Math.PI)})`; ctx.beginPath(); ctx.arc(x, y, 2.2, 0, TAU); ctx.fill();
      }
    }
    ctx.restore();
  };
  X.SELF.nxg6_strata = 0.01;

  // ---------------------------------------------------------------- 분필 손잡이 셋 (크기 · 글의 양 · 계산)
  // it: gap · r · spin [[번호, cue|초, 도는 각(라디안), 걸리는 초]…] · pre [각, 각, 각] (처음 각도) · link(cue|초) · jam(cue|초, 둘째가 멈춤) · shelf(cue|초 = 책이 빠짐) · preLink
  D.nxg6_knobs = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, gap = it.gap || 440, R0 = it.r || 110, a0 = it.fresh ? E.outCubic(seg(age, 0, 0.8)) : 1;
    const ang = (it.pre || [-0.9, -0.9, -0.9]).slice();
    (it.spin || []).forEach(([i, c, da, d]) => { const tc = tt(info, c, 0); ang[i] += da * E.inOutSine(seg(age, tc, tc + (d || 1.2))); });
    const tj = tt(info, it.jam, 99), jm = seg(age, tj, tj + 0.4), shake = age > tj ? Math.exp(-(age - tj) / 0.6) * Math.sin((age - tj) * 40) * 0.06 : 0;
    const tl = it.preLink ? -99 : tt(info, it.link, 99), lk = E.inOutSine(seg(age, tl, tl + 1.0));
    ctx.save(); ctx.globalAlpha *= a0;
    if (lk > 0) {                                                   // 두 손잡이를 잇는 띠 (돌면 눈금이 흐름) — 멈추면 끊어짐
      const xa = -gap, xb = 0, rr = R0 + 18, snap = jm > 0 ? E.outCubic(seg(age, tj + 0.2, tj + 0.9)) : 0;
      ctx.save(); ctx.strokeStyle = `rgba(232,199,90,${0.85})`; ctx.lineWidth = 3; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(232,199,90,0.6)';
      ctx.setLineDash([16, 10]); ctx.lineDashOffset = -((age - tl) * 60 * (jm > 0 ? 0 : 1)) % 26;
      [-1, 1].forEach((sd) => {
        const y = sd * rr, len = (xb - xa) * lk;
        if (snap > 0) { ctx.beginPath(); ctx.moveTo(xa, y); ctx.lineTo(xa + len * 0.45, y + sd * snap * 50); ctx.moveTo(xb, y); ctx.lineTo(xb - len * 0.4, y + sd * snap * 70); ctx.stroke(); }
        else { ctx.beginPath(); ctx.moveTo(xa, y); ctx.lineTo(xa + len, y); ctx.stroke(); }
      });
      ctx.restore();
    }
    [0, 1, 2].forEach((i) => {
      const x = (i - 1) * gap, jam = i === 1 && jm > 0;
      ctx.save(); ctx.translate(x, 0); if (i === 1) ctx.rotate(shake);
      chalk(ctx, 0.95, 4, jam ? '208,101,91' : '239,232,216');
      ctx.fillStyle = jam ? `rgba(80,26,24,${0.5 * jm})` : 'rgba(14,18,16,0.6)'; ctx.beginPath(); ctx.arc(0, 0, R0, 0, TAU); ctx.fill(); ctx.stroke();
      ctx.lineWidth = 2; for (let q = 0; q <= 10; q++) { const a = -Math.PI * 1.25 + q * (Math.PI * 1.5 / 10); ctx.beginPath(); ctx.moveTo(Math.cos(a) * (R0 + 10), Math.sin(a) * (R0 + 10)); ctx.lineTo(Math.cos(a) * (R0 + (q % 5 ? 20 : 30)), Math.sin(a) * (R0 + (q % 5 ? 20 : 30))); ctx.stroke(); }
      ctx.lineWidth = 7; ctx.strokeStyle = jam ? RED : GOLD; ctx.shadowColor = jam ? 'rgba(208,101,91,0.8)' : 'rgba(232,199,90,0.8)'; ctx.shadowBlur = 14;
      const a = ang[i] - Math.PI / 2; ctx.beginPath(); ctx.moveTo(Math.cos(a) * 16, Math.sin(a) * 16); ctx.lineTo(Math.cos(a) * (R0 - 18), Math.sin(a) * (R0 - 18)); ctx.stroke();
      const a0 = (it.pre ? -0.9 : -0.9) - Math.PI / 2;                 // 돌린 만큼 금빛(멈추면 붉은) 호가 차오름
      if (a > a0 + 0.02) { ctx.lineWidth = 9; ctx.globalAlpha *= 0.75; ctx.beginPath(); ctx.arc(0, 0, R0 + 46, a0, a); ctx.stroke(); }
      ctx.restore();
    });
    if (it.shelf != null) {                                         // 둘째 손잡이 아래 책장: 책이 하나씩 빠져 빔
      const ts2 = tt(info, it.shelf, 99), bx = 0, by = R0 + 190, R = M.rng(8);
      ctx.save(); chalk(ctx, 0.8, 2.6); ctx.strokeRect(bx - 130, by - 92, 260, 100); ctx.beginPath(); ctx.moveTo(bx - 130, by - 42); ctx.lineTo(bx + 130, by - 42); ctx.stroke();
      for (let r = 0; r < 2; r++) for (let q = 0; q < 9; q++) {
        const idx = r * 9 + q, go = seg(age, ts2 + idx * 0.07, ts2 + idx * 0.07 + 0.35); if (go >= 1) continue;
        const bwid = 18 + R() * 8, hh = 34 + R() * 8, x = bx - 120 + q * 27, y = by - 44 - r * 50 + 42 + go * 120;
        ctx.globalAlpha = (1 - go); ctx.strokeStyle = 'rgba(239,232,216,0.85)'; ctx.lineWidth = 2; ctx.strokeRect(x, y - hh, bwid, hh);
      }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg6_knobs = 0.01;

  // ---------------------------------------------------------------- 분필 벽돌 벽 (솟음 · 넘는 길 · 번개)
  // it: (x,y) 벽 바닥 가운데 · w h · rise(cue|초) rdur · bw bh 벽돌 · hops [[x0, x1, 높이, cue|초, 색 rgb]] (벽 너머로 넘는 점선 길, 조각 기준)
  //     care(cue|초: 길이 깜빡임) · bolt(cue|초: 벽을 가로지르는 번개) · persp 원근(아래가 넓음 0~0.2)
  D.nxg6_wall = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1200, h = it.h || 300, bw = it.bw || 90, bh = it.bh || 42;
    const tr = tt(info, it.rise, 0), rp = it.pre ? 1 : seg(age, tr, tr + (it.rdur || 1.4)), rows = Math.ceil(h / bh);
    ctx.save();
    for (let r = 0; r < rows; r++) {                                 // 아래 줄부터 벽돌이 쌓임
      const rr = seg(rp * rows, r, r + 1); if (rr <= 0) break;
      const y = -(r + 1) * bh, off = r % 2 ? bw / 2 : 0;
      for (let x = -w / 2 - off; x < w / 2; x += bw) {
        const x0 = Math.max(-w / 2, x), x1 = Math.min(w / 2, x + bw); if (x1 - x0 < 6) continue;
        const drop = (1 - E.outCubic(rr)) * 40;
        ctx.fillStyle = 'rgba(16,18,22,0.92)'; ctx.fillRect(x0 + 2, y - drop + 2, x1 - x0 - 4, bh - 4);
        chalk(ctx, 0.82 * rr, 2.4); ctx.strokeRect(x0 + 2, y - drop + 2, x1 - x0 - 4, bh - 4); ctx.shadowBlur = 0;
      }
    }
    if (it.bolt != null) {                                          // 번개가 벽을 타고 갈라짐
      const tb = tt(info, it.bolt, 99), b = seg(age, tb, tb + 0.6); if (b > 0) {
        const R = M.rng(12), pts = [[-w / 2 + 40, -h * 0.75]]; for (let i = 1; i <= 12; i++) pts.push([-w / 2 + 40 + i * (w - 80) / 12, -h * 0.5 + (R() - 0.5) * h * 0.6]);
        const cum = polyLen(pts), fl = 0.75 + 0.25 * Math.sin(t * 31);
        ctx.save(); ctx.strokeStyle = `rgba(255,232,160,${fl})`; ctx.lineWidth = 5; ctx.shadowBlur = 26; ctx.shadowColor = 'rgba(255,214,120,0.95)'; strokePart(ctx, pts, cum, cum[cum.length - 1] * E.outCubic(b));
        ctx.lineWidth = 2; ctx.strokeStyle = '#fffbe8'; strokePart(ctx, pts, cum, cum[cum.length - 1] * E.outCubic(b)); ctx.restore();
        glow(ctx, 0, -h * 0.5, w * 0.6, 0.12 * b * fl);
      }
    }
    const tc = tt(info, it.care, 99), care = age > tc ? 0.72 + 0.28 * Math.sin((age - tc) * 7) : 1;
    if (it.sign) {                                                   // 벽 가운데 어두운 팻말 (글이 벽돌 줄에 묻히지 않게)
      const [sw2, sh2, sc] = it.sign, sp = E.outCubic(seg(age, tt(info, sc, 0), tt(info, sc, 0) + 0.5)); if (sp > 0) {
        ctx.save(); ctx.globalAlpha *= sp; ctx.fillStyle = 'rgba(12,13,16,0.94)'; ctx.fillRect(-sw2 / 2, -h / 2 - sh2 / 2, sw2, sh2);
        chalk(ctx, 0.9, 3, '208,101,91'); ctx.strokeRect(-sw2 / 2, -h / 2 - sh2 / 2, sw2, sh2); ctx.restore(); }
    }
    (it.hops || []).forEach(([x0, y0, x1, y1, top, c, rgb], hi) => {  // 벽을 넘는 점선 길: 벽 앞(아래)에서 솟아 벽 너머(위)로 (빛 머리가 넘어감)
      const th = tt(info, c, 99), p = E.inOutSine(seg(age, th, th + 1.4)); if (p <= 0) return;
      const pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40; pts.push([M.lerp(x0, x1, u), M.lerp(y0, y1, u) - Math.sin(u * Math.PI) * top]); }
      const cum = polyLen(pts), col = rgb || '232,199,90';
      ctx.save(); ctx.globalAlpha *= hi === 99 ? 1 : care; ctx.setLineDash([14, 11]); ctx.strokeStyle = `rgba(${col},0.95)`; ctx.lineWidth = 4; ctx.shadowBlur = 14; ctx.shadowColor = `rgba(${col},0.7)`;
      strokePart(ctx, pts, cum, cum[cum.length - 1] * p); ctx.setLineDash([]);
      const P = polyAt(pts, cum, cum[cum.length - 1] * p); glow(ctx, P[0], P[1], 34, 0.9, '255,240,205');
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxg6_wall = 0.01;

  // ---------------------------------------------------------------- 시간 띠: 그려지고 → 잘려 셋 → 전구 · 칩 계단과 붉은 천장 · 천장의 문
  // it: (x,y) = 띠 왼쪽 끝 · w · years [[글, 띠 위 x]…] · line(cue|초) · cut(cue|초) · cutX [x, x] · bulbs(cue) · chips(cue) · ceilY (천장 높이, 위로 -) · door(cue) · lit(cue) · pre(앞 비트에서 이미 된 단계 수)
  D.nxg6_era = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1500, pre = it.pre || 0;
    const T = (name, d) => (pre >= d ? -99 : tt(info, it[name], 99));
    const tl = T('line', 1), lp = E.inOutSine(seg(age, tl, tl + 1.3)), tc = T('cut', 2), cp = E.outCubic(seg(age, tc, tc + 0.6));
    const cx = it.cutX || [w * 0.5, w * 0.82], gapF = (x) => (x > cx[1] ? 2 : x > cx[0] ? 1 : 0) * 14 * cp - 14 * cp;
    ctx.save();
    chalk(ctx, 0.95, 5);                                            // 띠 (잘리면 사이가 벌어짐)
    const segs2 = [[0, cx[0]], [cx[0], cx[1]], [cx[1], w]];
    segs2.forEach(([a, b], i) => { const e = Math.min(b, w * lp); if (e <= a) return; const d = (i - 1) * 14 * cp; ctx.beginPath(); ctx.moveTo(a + d + (i ? 6 * cp : 0), 0); ctx.lineTo(e + d - (i < 2 ? 6 * cp : 0), 0); ctx.stroke(); });
    ctx.shadowBlur = 0;
    (it.years || []).forEach(([s, x], i) => {
      const a = seg(w * lp, x + 2, x + 40); if (a <= 0) return; const d = gapF(x + 0.1);
      ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 0.9, 3); ctx.beginPath(); ctx.moveTo(x + d, -12); ctx.lineTo(x + d, 12); ctx.stroke();
      X.text(ctx, s, x + d, 62, { font: 'hand', size: 44, color: '#d9d3c4' }); ctx.restore();
    });
    if (cp > 0) cx.forEach((x) => { ctx.save(); ctx.strokeStyle = RED; ctx.lineWidth = 5; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(208,101,91,0.8)'; ctx.globalAlpha *= Math.min(1, cp * 1.4) * (1 - 0.6 * seg(age, tc + 1.2, tc + 2));
      ctx.beginPath(); ctx.moveTo(x - 18, 34); ctx.lineTo(x + 18, -34); ctx.stroke(); ctx.restore(); });
    const tb = T('bulbs', 3), R = M.rng(5);                         // 연구의 시대: 작은 전구들이 여기저기 켜짐
    for (let i = 0; i < 9; i++) {
      const x = 40 + (i + 0.5) * (cx[0] - 80) / 9 + (R() - 0.5) * 30, y = -90 - R() * 230, st = tb + i * 0.16, b = seg(age, st, st + 0.35), rw = R(); if (b <= 0) continue;
      const tw = 0.6 + 0.4 * Math.sin(t * (2 + rw) + i);
      glow(ctx, x, y, 46, 0.45 * b * tw);
      if (X.I.lightbulb) { ctx.save(); ctx.globalAlpha *= b; X.I.lightbulb(ctx, x, y, 0.32, { color: 'rgba(239,232,216,0.95)', fill: 'rgba(0,0,0,0)', width: 5 }); ctx.restore(); }
    }
    const tch = T('chips', 4), ceil = it.ceilY || -330, st2 = [1, 1, 2, 3, 4, 5, 6], cw2 = (cx[1] - cx[0] - 40) / st2.length, cs = Math.min(cw2 * 0.78, 44);
    let top = 0, topX = cx[0];
    st2.forEach((nn, i) => {                                         // 규모의 시대: 칩 계단이 천장까지
      for (let j = 0; j < nn; j++) {
        const s0 = tch + (st2.slice(0, i).reduce((a, b) => a + b, 0) + j) * 0.05, f = E.outCubic(seg(age, s0, s0 + 0.3)); if (f <= 0) continue;
        const x = cx[0] + 20 + i * cw2 + cw2 / 2 + gapF(cx[0] + 1), y = -20 - j * (cs + 8) - cs / 2;
        if (-y + cs / 2 > top) { top = -y + cs / 2; topX = x; }
        ctx.save(); ctx.globalAlpha *= f; ctx.translate(x, y - (1 - f) * 60); chalk(ctx, 0.9, 2.4);
        ctx.fillStyle = 'rgba(30,36,40,0.9)'; ctx.fillRect(-cs / 2, -cs / 2, cs, cs); ctx.strokeRect(-cs / 2, -cs / 2, cs, cs);
        ctx.strokeStyle = 'rgba(232,199,90,0.85)'; ctx.strokeRect(-cs * 0.22, -cs * 0.22, cs * 0.44, cs * 0.44);
        ctx.lineWidth = 1.6; ctx.strokeStyle = 'rgba(239,232,216,0.7)'; for (let q = -1; q <= 1; q++) { ctx.beginPath(); ctx.moveTo(q * cs * 0.28, -cs / 2); ctx.lineTo(q * cs * 0.28, -cs / 2 - 7); ctx.moveTo(q * cs * 0.28, cs / 2); ctx.lineTo(q * cs * 0.28, cs / 2 + 7); ctx.stroke(); }
        ctx.restore();
      }
    });
    const cl = seg(age, tch + 0.6, tch + 1.4);                       // 붉은 천장
    if (cl > 0) { ctx.save(); ctx.strokeStyle = RED; ctx.lineWidth = 5; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(208,101,91,0.7)'; ctx.beginPath(); ctx.moveTo(cx[0] - 40, ceil); ctx.lineTo(M.lerp(cx[0] - 40, w + 30, cl), ceil); ctx.stroke(); ctx.restore(); }
    const lastX = cx[0] + 20 + (st2.length - 1) * cw2 + cw2 / 2, feet = -(20 + (st2[st2.length - 1] - 1) * (cs + 8) + cs), nAll = st2.reduce((a, b) => a + b, 0);
    const fig = pre >= 5 ? 1 : seg(age, tch + nAll * 0.05 + 0.3, tch + nAll * 0.05 + 0.9);
    const td = T('door', 5), dp = pre >= 5 ? 1 : E.inOutSine(seg(age, td, td + 0.9)), tli = tt(info, it.lit, td + 0.9), lt = pre >= 6 ? 1 : seg(age, tli, tli + 0.8);
    const fx = lastX, fy = feet, d0 = fx + 6, d1 = fx + 106;
    if (dp > 0 && lt > 0) {                                          // 문에서 쏟아지는 빛 (계단 위로)
      ctx.save(); ctx.globalCompositeOperation = 'screen'; const gl = ctx.createLinearGradient(0, ceil, 0, ceil + 330); gl.addColorStop(0, `rgba(255,232,170,${0.5 * lt})`); gl.addColorStop(1, 'rgba(255,232,170,0)');
      ctx.fillStyle = gl; ctx.beginPath(); ctx.moveTo(d0, ceil); ctx.lineTo(d1, ceil); ctx.lineTo(d1 + 150, ceil + 330); ctx.lineTo(d0 - 260, ceil + 330); ctx.closePath(); ctx.fill(); ctx.restore();
      glow(ctx, (d0 + d1) / 2, ceil - 66, 190, 0.8 * lt);
    }
    if (fig > 0) {                                                   // 칩 계단 꼭대기에 선 분필 사람 (문을 그릴 땐 팔을 천장까지)
      ctx.save(); ctx.globalAlpha *= fig; chalk(ctx, 0.95, 3.4);
      ctx.beginPath(); ctx.arc(fx, fy - 92, 15, 0, TAU); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(fx, fy - 77); ctx.lineTo(fx, fy - 34); ctx.lineTo(fx - 14, fy - 2); ctx.moveTo(fx, fy - 34); ctx.lineTo(fx + 14, fy - 2);
      ctx.moveTo(fx, fy - 66); ctx.lineTo(fx - 22, fy - 40); ctx.stroke();
      const reach = Math.min(1, dp * 3); ctx.beginPath(); ctx.moveTo(fx, fy - 66); ctx.lineTo(fx + 16, M.lerp(fy - 84, fy - 100, reach)); ctx.lineTo(M.lerp(fx + 24, d0 + 8, reach), M.lerp(fy - 104, ceil + 4, reach)); ctx.stroke();
      ctx.restore();
    }
    if (dp > 0) {                                                    // 천장에 그린 금빛 문
      const door = [[d0, ceil], [d0, ceil - 130], [d1, ceil - 130], [d1, ceil]], dc = polyLen(door);
      ctx.save(); ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.shadowColor = 'rgba(232,199,90,0.8)'; ctx.shadowBlur = 16; ctx.lineCap = 'round'; strokePart(ctx, door, dc, dc[dc.length - 1] * dp);
      if (dp >= 1) { ctx.beginPath(); ctx.arc(d1 - 20, ceil - 64, 4, 0, TAU); ctx.fillStyle = GOLD; ctx.fill(); }
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg6_era = 0.01;

  // ---------------------------------------------------------------- 낱말 하나가 등대가 됨 + 들판의 작은 불빛(사람)이 그쪽으로
  // it: (x,y) = 낱말 자리 · s 낱말 · s0 s1 글자 크기(처음 → 강력한) · show tell pow ppl (cue|초) · hy 지평선(절대) · n 사람 수
  D.nxg6_beacon = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, hy = (it.hy == null ? 520 : it.hy) - oy, bot = 860 - oy;
    const tsw = tt(info, it.show, 0), sw = seg(age, tsw, tsw + 0.9), ttl = tt(info, it.tell, 99), tl = E.inOutSine(seg(age, ttl, ttl + 1.2)), tpw = tt(info, it.pow, 99), pw = E.inOutSine(seg(age, tpw, tpw + 1.0));
    const tpp = tt(info, it.ppl, 99), pp = seg(age, tpp, tpp + 1.4), n = it.n || 150, R = M.rng(it.seed || 33);
    ctx.save();
    if (tl > 0) {                                                    // 도는 빛줄기 (등대)
      const a = -Math.PI / 2 + Math.sin((age - ttl) * 0.9) * 1.1, len = 1500, spread = 0.13 + 0.05 * pw;
      ctx.save(); ctx.globalCompositeOperation = 'screen';
      const g = ctx.createRadialGradient(0, 0, 0, 0, 0, len); g.addColorStop(0, `rgba(255,232,170,${0.32 * tl + 0.18 * pw})`); g.addColorStop(1, 'rgba(255,232,170,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, len, a + Math.PI - spread, a + Math.PI + spread); ctx.closePath(); ctx.fill();
      ctx.restore();
      glow(ctx, 0, 0, 220 + 160 * pw, 0.35 * tl + 0.3 * pw);
    }
    for (let i = 0; i < n; i++) {                                    // 사람 불빛: 들판에 흩어져 서성이다가, 알려 주면 낱말 쪽으로 걸어감
      const u0 = R(), v0 = 0.25 + R() * 0.75, ph = R() * TAU, sp = 0.5 + R() * 0.6, ra = R(), ap = seg(pp * 1.3, ra, ra + 0.25), gc = R() < 0.7;
      if (ap <= 0) continue;
      const wander = Math.sin(t * 0.7 + ph) * 0.02, go = tl > 0 ? Math.min(1, (age - ttl) * 0.11 * sp) : 0;
      const u = M.lerp(u0 + wander, 0.5 + (u0 - 0.5) * 0.08, E.inOutSine(go)), v = M.lerp(v0, 0.02 + v0 * 0.25, E.inOutSine(go));
      const yy = hy + (bot - hy) * Math.pow(v, 1.6), xx = (u - 0.5) * 2600 * (0.06 + 0.94 * Math.pow(v, 1.6)), sz = 1.8 + 4.4 * Math.pow(v, 1.4);
      if (sz > 3.2) { ctx.globalAlpha = ap * 0.18; ctx.fillStyle = 'rgba(255,214,140,1)'; ctx.beginPath(); ctx.arc(xx, yy, sz * 3, 0, TAU); ctx.fill(); }
      ctx.globalAlpha = ap * (0.55 + 0.45 * Math.sin(t * 2 + ph)); ctx.fillStyle = gc ? 'rgba(255,214,140,1)' : 'rgba(239,232,216,1)';
      ctx.beginPath(); ctx.arc(xx, yy, sz, 0, TAU); ctx.fill();
    }
    ctx.globalAlpha = 1;
    if (sw > 0) {                                                    // 낱말: 처음엔 작고 흰 분필 글씨 → 알려 주면 금빛 → 강력해지면 커짐
      const size = M.lerp(it.s0 || 60, it.s1 || 150, pw), col = tl > 0.5 ? GOLD : '#f3efe6';
      ctx.save(); ctx.globalAlpha *= sw; if (tl > 0) { ctx.shadowBlur = 30 * tl; ctx.shadowColor = 'rgba(255,214,140,0.9)'; }
      X.text(ctx, it.s || '스케일링', 0, size * 0.35, { font: 'serif', size, color: col, weight: 800 }); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxg6_beacon = 0.01;

  // ---------------------------------------------------------------- 레일 위 로봇 수레 vs 자전거 탄 사람
  // it: (x,y) = 왼쪽 위 레인 시작 · len 길이 · railEnd 레일이 끝나는 x · gapY 두 레인 사이 · cart(cue|초, 수레 출발) · stop(cue|초, 수레가 레일 끝에 멈춤) · bike(cue|초) · dur
  D.nxg6_rails = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, L = it.len || 1500, re = it.railEnd || 760, gy = it.gapY || 300, pd = E.inOutSine(seg(age, 0, 1.2));
    ctx.save();
    chalk(ctx, 0.9, 3);                                              // 위 레인: 레일 (침목) — 끝에서 뚝 끊김
    const rl = re * pd;
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(rl, 0); ctx.moveTo(0, 16); ctx.lineTo(rl, 16); ctx.stroke();
    ctx.lineWidth = 2.4; for (let x = 10; x < rl; x += 34) { ctx.beginPath(); ctx.moveTo(x, -6); ctx.lineTo(x - 8, 24); ctx.stroke(); }
    if (pd >= 1) { ctx.save(); ctx.setLineDash([6, 12]); ctx.strokeStyle = 'rgba(239,232,216,0.25)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(re + 30, 8); ctx.lineTo(L, 8); ctx.stroke(); ctx.restore(); }
    chalk(ctx, 0.55, 2); ctx.beginPath(); ctx.moveTo(0, gy + 22); ctx.lineTo(L * pd, gy + 22); ctx.stroke();   // 아래 레인: 그냥 땅
    ctx.shadowBlur = 0;
    const g = ctx.createLinearGradient(re + 40, 0, L, 0); g.addColorStop(0, 'rgba(10,11,14,0)'); g.addColorStop(1, 'rgba(10,11,14,0.0)');
    { const fg = ctx.createLinearGradient(re + 20, 0, re + 260, 0); fg.addColorStop(0, 'rgba(8,10,12,0)'); fg.addColorStop(1, 'rgba(8,10,12,0.55)');   // 레일 너머: 처음 보는 어둠
      ctx.fillStyle = fg; ctx.fillRect(re + 20, -260, L - re + 200, gy + 330);
      ctx.save(); ctx.font = X.serifF ? X.serifF(800, 54) : '800 54px serif'; ctx.fillStyle = 'rgba(239,232,216,0.10)'; [[re + 260, -120], [re + 520, 120], [re + 640, -60], [re + 380, 200]].forEach(([qx, qy]) => ctx.fillText('?', qx, qy)); ctx.restore(); }
    const tc = tt(info, it.cart, 0.5), ts = tt(info, it.stop, 99), cm = seg(age, tc, ts), cx = M.lerp(60, re - 60, E.inOutSine(cm));
    const jolt = age > ts ? Math.exp(-(age - ts) / 0.4) * Math.sin((age - ts) * 30) * 6 : 0;
    const vs = it.vs || 1;
    ctx.save(); ctx.translate(cx + jolt, -26); ctx.scale(vs, vs); chalk(ctx, 0.95, 3);   // 수레 + 로봇
    ctx.beginPath(); ctx.moveTo(-60, -50); ctx.lineTo(60, -50); ctx.lineTo(46, 0); ctx.lineTo(-46, 0); ctx.closePath(); ctx.stroke();
    [-30, 30].forEach((wx) => { ctx.beginPath(); ctx.arc(wx, 10, 13, 0, TAU); ctx.stroke(); });
    if (X.I.oa_robot) X.I.oa_robot(ctx, 0, -110, 0.62, { color: 'rgba(239,232,216,0.95)', fill: 'rgba(0,0,0,0)', width: 5 });
    ctx.restore();
    if (age > ts) {                                                  // 레일 끝: 붉은 멈춤 표시
      const sp = seg(age, ts, ts + 0.4); ctx.save(); ctx.strokeStyle = RED; ctx.lineWidth = 6; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(208,101,91,0.8)'; ctx.globalAlpha *= sp;
      ctx.beginPath(); ctx.moveTo(re + 16, -60); ctx.lineTo(re + 16, 50); ctx.stroke(); ctx.restore();
    }
    const tb = tt(info, it.bike, 1.0), bm = seg(age, tb, tb + (it.dur || 5.5)), bx = M.lerp(60, L - 120, E.inOutSine(bm));
    const lit = seg(bx, re - 40, re + 200);
    if (lit > 0) glow(ctx, bx, gy - 30, 200, 0.28 * lit);
    ctx.save(); ctx.translate(bx, gy - 30 * vs); ctx.scale(vs, vs);   // 자전거 + 탄 사람 (금빛)
    if (X.I.oa_bike) X.I.oa_bike(ctx, 0, 0, 1.05, { color: GOLD, fill: 'rgba(0,0,0,0)', width: 4.5 });
    chalk(ctx, 0.95, 3.4, '232,199,90'); ctx.beginPath(); ctx.arc(-4, -112, 15, 0, TAU); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-6, -96); ctx.lineTo(-14, -46); ctx.lineTo(0, 22); ctx.moveTo(-8, -82); ctx.lineTo(34, -50); ctx.stroke();
    ctx.restore();
    ctx.restore();
  };
  X.SELF.nxg6_rails = 0.01;

  // ---------------------------------------------------------------- 위에서 본 골목 지도 · 금빛 자전거 길
  // it: streets [[pts…]] (절대 좌표, 희미한 분필) · route [[pts, cue|초, 걸리는 초]] (차례로 그려지는 금빛 길, 지나간 골목이 밝아짐) · pre (이미 그려진 route 수)
  //     memo(cue|초: 모든 길이 붉은 점선으로 깜빡였다 사라짐) · bal(cue|초: 자전거 자리 균형 표시)
  D.nxg6_streets = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, pd = it.pre ? 1 : E.inOutSine(seg(age, 0, 1.2));
    const rel = (ps) => ps.map(([x, y]) => [x - ox, y - oy]);
    ctx.save();
    (it.streets || []).forEach((s0, i) => {                          // 골목 (처음 보는 곳은 점선)
      const ps = rel(s0), cum = polyLen(ps);
      ctx.save(); ctx.setLineDash([8, 10]); ctx.strokeStyle = 'rgba(170,200,230,0.32)'; ctx.lineWidth = 9; ctx.lineCap = 'round';
      strokePart(ctx, ps, cum, cum[cum.length - 1] * seg(pd * 1.4, i * 0.02, i * 0.02 + 0.6)); ctx.restore();
    });
    const tm = tt(info, it.memo, 99), mm = seg(age, tm, tm + 0.5) * (1 - seg(age, tm + 1.6, tm + 2.3));
    if (mm > 0) (it.streets || []).forEach((s0, i) => {               // 외운 길: 모든 길이 붉게 번쩍이며 그어졌다 사라짐
      const ps = rel(s0), cum = polyLen(ps), dd = cum[cum.length - 1] * seg(age, tm + i * 0.03, tm + i * 0.03 + 0.4);
      ctx.save(); ctx.strokeStyle = `rgba(208,101,91,${0.75 * mm})`; ctx.lineWidth = 4; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(208,101,91,0.7)'; strokePart(ctx, ps, cum, dd); ctx.restore();
    });
    let head = null, ang = 0;
    (it.route || []).forEach(([pts, c, d], ri) => {
      const ps = rel(pts), cum = polyLen(ps), Lr = cum[cum.length - 1], tr = ri < (it.pre || 0) ? -99 : tt(info, c, 99), p = ri < (it.pre || 0) ? 1 : E.inOutSine(seg(age, tr, tr + (d || 2.0)));
      if (p <= 0) return;
      ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.strokeStyle = 'rgba(255,240,205,0.18)'; ctx.lineWidth = 26; strokePart(ctx, ps, cum, Lr * p);       // 밝아진 골목
      ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.shadowBlur = 16; ctx.shadowColor = 'rgba(232,199,90,0.85)'; strokePart(ctx, ps, cum, Lr * p);
      ctx.restore();
      const P = polyAt(ps, cum, Lr * p); head = P; ang = P[2];
    });
    if (head) {                                                      // 자전거 (위에서 본 작은 금빛 표시) + 균형
      const tb = tt(info, it.bal, 99), bl = E.outCubic(seg(age, tb, tb + 0.8)), sway = bl > 0 ? Math.sin((age - tb) * 3.2) * 0.35 * bl : 0;
      glow(ctx, head[0], head[1], 70, 0.6);
      ctx.save(); ctx.translate(head[0], head[1]); ctx.rotate(ang);
      ctx.strokeStyle = '#fff4d6'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(-20, 0); ctx.lineTo(20, 0); ctx.moveTo(14, -10); ctx.lineTo(14, 10); ctx.stroke();
      ctx.beginPath(); ctx.arc(0, 0, 7, 0, TAU); ctx.fillStyle = GOLD; ctx.fill();
      ctx.restore();
      if (bl > 0) {                                                  // 균형: 좌우로 기울었다 돌아오는 호 + 가운데 무게중심
        const BR = it.br || 150; ctx.save(); ctx.translate(head[0], head[1] - BR); ctx.globalAlpha *= bl;
        chalk(ctx, 0.95, 5, '232,199,90'); ctx.beginPath(); ctx.arc(0, BR, BR, -Math.PI / 2 - 0.55, -Math.PI / 2 + 0.55); ctx.stroke();
        [-1, 1].forEach((sd) => { const a = -Math.PI / 2 + sd * 0.55, x = Math.cos(a) * BR, y = BR + Math.sin(a) * BR; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - sd * 16, y + 6); ctx.moveTo(x, y); ctx.lineTo(x - sd * 4, y + 18); ctx.stroke(); });
        ctx.translate(0, BR); ctx.rotate(sway); ctx.translate(0, -BR); ctx.beginPath(); ctx.moveTo(0, BR); ctx.lineTo(0, 10); ctx.stroke();
        ctx.beginPath(); ctx.arc(0, 0, 12, 0, TAU); ctx.fillStyle = GOLD; ctx.fill();
        ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxg6_streets = 0.01;

  // ---------------------------------------------------------------- 걷다가 조약돌에 걸려 넘어지는 작은 분필 로봇
  // it: walk(cue|초) · fall(cue|초) · dist 걷는 거리 · s 크기
  D.nxg6_trip = (ctx, it, k, age, info) => {
    const tw = tt(info, it.walk, 0), tf = tt(info, it.fall, 99), s = it.s || 0.7, dist = it.dist || 260, a0 = seg(age, tw - 0.2, tw + 0.4); if (a0 <= 0) return;
    const wk = Math.min(age, tf) - tw, x = Math.max(0, wk) * (dist / Math.max(0.5, tf - tw)), fl = E.outCubic(seg(age, tf, tf + 0.5)), bob = age < tf ? Math.abs(Math.sin(wk * 9)) * 6 : 0;
    ctx.save(); ctx.globalAlpha *= a0;
    chalk(ctx, 0.6, 2); ctx.beginPath(); ctx.moveTo(-60, 0); ctx.lineTo(dist + 140, 0); ctx.stroke();
    ctx.fillStyle = 'rgba(239,232,216,0.9)'; ctx.beginPath(); ctx.ellipse(dist + 40, -6, 14, 9, 0, 0, TAU); ctx.fill();   // 조약돌
    ctx.save(); ctx.translate(x + 30 * fl, -bob); ctx.rotate(fl * 1.35); ctx.translate(0, -90 * s);
    if (X.I.oa_robot) X.I.oa_robot(ctx, 0, 0, s, { color: 'rgba(239,232,216,0.95)', fill: 'rgba(0,0,0,0)', width: 5 / s });
    chalk(ctx, 0.95, 3.2); const lg = Math.sin(wk * 9) * 14 * (1 - fl); ctx.beginPath(); ctx.moveTo(-14 * s, 90 * s); ctx.lineTo(-14 * s + lg, 128 * s); ctx.moveTo(14 * s, 90 * s); ctx.lineTo(14 * s - lg, 128 * s); ctx.stroke();
    ctx.restore();
    if (fl > 0) { const R = M.rng(4); for (let i = 0; i < 10; i++) { const a = -Math.PI * R(), d = 20 + fl * 50 * R(); ctx.fillStyle = `rgba(239,232,216,${0.6 * (1 - fl)})`; ctx.beginPath(); ctx.arc(dist + 60 + Math.cos(a) * d, Math.sin(a) * d * 0.5, 3, 0, TAU); ctx.fill(); } }
    ctx.restore();
  };
  X.SELF.nxg6_trip = 0.01;

  // ---------------------------------------------------------------- 분필 냉장고: 문이 열리고 안쪽 불빛 · 재료 · 고른 것에 금빛 원
  // it: w h · open(cue|초) · pick(cue|초) · s 크기
  D.nxg6_fridge = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 340, H = it.h || 600, pd = E.inOutSine(seg(age, 0, 1.0)), to = tt(info, it.open, 99), op = E.inOutCubic(seg(age, to, to + 1.0)), tp = tt(info, it.pick, 99), pk = E.outCubic(seg(age, tp, tp + 0.6));
    const x0 = -W / 2, y0 = -H / 2, fz = H * 0.3;
    ctx.save();
    if (op > 0) {                                                    // 안쪽 빛 + 선반 + 재료
      ctx.save(); ctx.globalCompositeOperation = 'screen'; glow(ctx, 0, y0 + fz + (H - fz) * 0.45, W * 1.3, 0.35 * op); ctx.restore();
      ctx.fillStyle = `rgba(60,52,36,${0.55 * op})`; ctx.fillRect(x0 + 6, y0 + fz + 6, W - 12, H - fz - 12);
      ctx.save(); ctx.globalAlpha *= op; chalk(ctx, 0.8, 2.4);
      for (let i = 1; i <= 2; i++) { const y = y0 + fz + i * (H - fz) / 3; ctx.beginPath(); ctx.moveTo(x0 + 10, y); ctx.lineTo(x0 + W - 10, y); ctx.stroke(); }
      const s1 = y0 + fz + (H - fz) / 3, s2 = y0 + fz + 2 * (H - fz) / 3, s3 = y0 + H - 10;
      for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.ellipse(x0 + 50 + i * 30, s1 - 16, 11, 15, 0, 0, TAU); ctx.stroke(); }         // 달걀
      ctx.beginPath(); ctx.moveTo(x0 + W - 110, s1 - 6); ctx.lineTo(x0 + W - 110, s1 - 70); ctx.lineTo(x0 + W - 96, s1 - 86); ctx.lineTo(x0 + W - 82, s1 - 70); ctx.lineTo(x0 + W - 82, s1 - 6); ctx.stroke();   // 병
      const pot = [x0 + 100, s2 - 34];                               // 냄비 (김치찌개 거리)
      ctx.beginPath(); ctx.moveTo(pot[0] - 56, pot[1] - 26); ctx.lineTo(pot[0] - 50, pot[1] + 26); ctx.lineTo(pot[0] + 50, pot[1] + 26); ctx.lineTo(pot[0] + 56, pot[1] - 26); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(pot[0] - 64, pot[1] - 26); ctx.lineTo(pot[0] + 64, pot[1] - 26); ctx.moveTo(pot[0] - 56, pot[1] - 14); ctx.lineTo(pot[0] - 72, pot[1] - 14); ctx.moveTo(pot[0] + 56, pot[1] - 14); ctx.lineTo(pot[0] + 72, pot[1] - 14); ctx.stroke();
      [[x0 + W - 90, s2 - 30], [x0 + W - 60, s2 - 40]].forEach(([vx, vy]) => { ctx.beginPath(); ctx.ellipse(vx, vy, 16, 26, 0.3, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.moveTo(vx + 6, vy - 26); ctx.lineTo(vx + 12, vy - 46); ctx.stroke(); });   // 채소
      for (let i = 0; i < 3; i++) { ctx.strokeRect(x0 + 40 + i * 90, s3 - 50, 70, 40); }   // 반찬 통
      ctx.restore();
      if (pk > 0) { ctx.save(); ctx.strokeStyle = GOLD; ctx.lineWidth = 5; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(232,199,90,0.9)'; ctx.beginPath(); ctx.ellipse(pot[0], pot[1], 92, 58, -0.1, -Math.PI / 2, -Math.PI / 2 + TAU * pk); ctx.stroke(); ctx.restore(); }
    }
    chalk(ctx, 0.95, 4);                                              // 몸통 · 위 칸 문
    const body = new Path2D(); body.roundRect(x0, y0, W, H, 18); ctx.globalAlpha *= pd; ctx.stroke(body);
    ctx.beginPath(); ctx.moveTo(x0, y0 + fz); ctx.lineTo(x0 + W, y0 + fz); ctx.stroke();
    ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(x0 + W - 26, y0 + 40); ctx.lineTo(x0 + W - 26, y0 + fz - 40); ctx.stroke();
    const th = op * 1.9, cw = Math.cos(th), dw = W * cw, skew = Math.sin(th) * 46;   // 아래 칸 문 (왼쪽 경첩으로 열림)
    ctx.lineWidth = 4;
    ctx.fillStyle = cw > 0 ? 'rgba(16,18,20,0.96)' : 'rgba(26,28,30,0.96)';
    ctx.beginPath(); ctx.moveTo(x0, y0 + fz); ctx.lineTo(x0 + dw, y0 + fz - skew); ctx.lineTo(x0 + dw, y0 + H + skew); ctx.lineTo(x0, y0 + H); ctx.closePath(); ctx.fill(); ctx.stroke();
    if (cw > 0.2) { ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(x0 + dw - 26 * cw, y0 + fz + 50); ctx.lineTo(x0 + dw - 26 * cw, y0 + fz + 170); ctx.stroke(); }
    ctx.restore();
  };
  X.SELF.nxg6_fridge = 0.01;

  // ---------------------------------------------------------------- 금빛 실 한 가닥 (빛 머리가 앞서 가며 그려짐)
  // it: pts [[x,y]…] (절대 좌표) · draw 초 · at(cue|초) · sway 흔들림 · bead(cue|초: 실 끝에 빛 구슬)
  D.nxg6_thread = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, t0 = tt(info, it.at, 0), p = E.inOutSine(seg(age, t0, t0 + (it.draw || 2.4)));
    if (p <= 0) return;
    const sw = it.sway == null ? 6 : it.sway, ps = it.pts.map(([x, y], i) => [x - ox, y - oy + Math.sin(t * 1.3 + i * 0.9) * sw * Math.sin((i / (it.pts.length - 1)) * Math.PI)]);
    const sm = []; for (let i = 0; i < ps.length - 1; i++) for (let q = 0; q < 8; q++) { const u = q / 8; sm.push([M.lerp(ps[i][0], ps[i + 1][0], u), M.lerp(ps[i][1], ps[i + 1][1], u)]); }
    sm.push(ps[ps.length - 1]);
    const cum = polyLen(sm), L = cum[cum.length - 1];
    ctx.save(); ctx.strokeStyle = 'rgba(232,199,90,0.95)'; ctx.lineWidth = it.width || 2.6; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(255,215,140,0.75)'; ctx.lineCap = 'round';
    strokePart(ctx, sm, cum, L * p);
    const P = polyAt(sm, cum, L * p);
    if (p < 1) glow(ctx, P[0], P[1], 40, 0.9, '255,240,205');
    const tb = tt(info, it.bead, 99), bd = seg(age, tb, tb + 0.6); if (bd > 0) glow(ctx, P[0], P[1], 60, 0.8 * bd * (0.85 + 0.15 * Math.sin(t * 3)));
    ctx.restore();
  };
  X.SELF.nxg6_thread = 0.01;
  // ---------------------------------------------------------------- 작은 분필 휴대폰 무리 (화면에 불이 하나씩 켜짐)
  // it: pts [[x, y]…] (조각 기준) · s 크기 · step 켜지는 간격(초)
  D.nxg6_phones = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, s = it.s || 1, st = it.step || 0.12;
    (it.pts || []).forEach(([x, y], i) => {
      const a = E.outCubic(seg(age, i * st, i * st + 0.4)); if (a <= 0) return;
      const w = 34 * s, h = 62 * s, on = 0.6 + 0.4 * Math.sin(t * 2.2 + i * 1.7);
      ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y + (1 - a) * 16);
      glow(ctx, 0, 0, 46 * s, 0.22 * on);
      ctx.fillStyle = `rgba(255,224,160,${0.28 * on})`; ctx.fillRect(-w / 2 + 3 * s, -h / 2 + 7 * s, w - 6 * s, h - 16 * s);
      chalk(ctx, 0.9, 2.4); ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 6 * s); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-5 * s, h / 2 - 5 * s); ctx.lineTo(5 * s, h / 2 - 5 * s); ctx.stroke();
      ctx.restore();
    });
  };
  X.SELF.nxg6_phones = 0.01;

  // ---------------------------------------------------------------- 분필 모래시계 (금빛 모래가 흘러내림 = 답하기 전에 오래 생각)
  // it: h 높이 · flow(cue|초: 모래가 흐르기 시작) · fdur 다 흐르는 초
  D.nxg6_hourglass = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, H = it.h || 200, W = H * 0.62, a = E.outCubic(seg(age, 0, 0.6)), tf = tt(info, it.flow, 0.3), f = seg(age, tf, tf + (it.fdur || 6));
    ctx.save(); ctx.globalAlpha *= a;
    const side = (sd) => { ctx.moveTo(sd * W / 2, -H / 2); ctx.quadraticCurveTo(sd * W / 2, -H * 0.08, sd * 5, 0); ctx.quadraticCurveTo(sd * W / 2, H * 0.08, sd * W / 2, H / 2); };
    const topH = (H / 2 - 12) * (1 - f) * 0.8, botH = (H / 2 - 12) * f * 0.8;   // 위 모래는 줄고 아래는 쌓임
    ctx.fillStyle = 'rgba(232,199,90,0.85)'; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(232,199,90,0.7)';
    if (topH > 1) { ctx.beginPath(); ctx.moveTo(-W * 0.36 * (topH / (H / 2)), -12 - topH); ctx.lineTo(W * 0.36 * (topH / (H / 2)), -12 - topH); ctx.lineTo(4, -8); ctx.lineTo(-4, -8); ctx.closePath(); ctx.fill(); }
    if (botH > 1) { ctx.beginPath(); ctx.moveTo(-W * 0.42, H / 2 - 4); ctx.lineTo(W * 0.42, H / 2 - 4); ctx.lineTo(0, H / 2 - 4 - botH); ctx.closePath(); ctx.fill(); }
    if (f > 0 && f < 1) { ctx.fillRect(-1.5, -6, 3, H / 2 - botH); for (let i = 0; i < 5; i++) { const u = (t * 1.6 + i / 5) % 1; ctx.beginPath(); ctx.arc(0, -4 + u * (H / 2 - botH), 1.8, 0, TAU); ctx.fill(); } }
    ctx.shadowBlur = 0; chalk(ctx, 0.95, 3.6);
    ctx.beginPath(); side(-1); ctx.stroke(); ctx.beginPath(); side(1); ctx.stroke();
    ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-W / 2 - 14, -H / 2); ctx.lineTo(W / 2 + 14, -H / 2); ctx.moveTo(-W / 2 - 14, H / 2); ctx.lineTo(W / 2 + 14, H / 2); ctx.stroke();
    ctx.restore();
  };
  X.SELF.nxg6_hourglass = 0.01;
  // ---------------------------------------------------------------- 채점된 답안지들 (붉은 X 가 줄어듦 = 덜 틀린다) + 켜지지 않는 전구
  // it: sheets [[x, y, X 개수, cue|초]] (조각 기준) · bulb [x, y, cue|초] (깜빡이다 꺼짐)
  D.nxg6_sheets = (ctx, it, k, age, info) => {
    const t = info ? info.t : age;
    (it.sheets || []).forEach(([x, y, nx, c], i) => {
      const ts = tt(info, c, 0), a = E.outCubic(seg(age, ts, ts + 0.45)); if (a <= 0) return;
      const w = 92, h = 118;
      ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y + (1 - a) * 20); ctx.rotate((i % 2 ? 1 : -1) * 0.05);
      ctx.fillStyle = 'rgba(22,26,24,0.92)'; ctx.fillRect(-w / 2, -h / 2, w, h); chalk(ctx, 0.85, 2.4); ctx.strokeRect(-w / 2, -h / 2, w, h); ctx.shadowBlur = 0;
      ctx.lineWidth = 1.6; ctx.strokeStyle = 'rgba(239,232,216,0.4)'; for (let r = 0; r < 4; r++) { ctx.beginPath(); ctx.moveTo(-w / 2 + 12, -h / 2 + 22 + r * 24); ctx.lineTo(w / 2 - 30, -h / 2 + 22 + r * 24); ctx.stroke(); }
      ctx.strokeStyle = '#d0655b'; ctx.lineWidth = 3.4; ctx.shadowBlur = 8; ctx.shadowColor = 'rgba(208,101,91,0.7)';
      for (let r = 0; r < 4; r++) { const yy = -h / 2 + 22 + r * 24, xx = w / 2 - 18; if (r < nx) { ctx.beginPath(); ctx.moveTo(xx - 7, yy - 7); ctx.lineTo(xx + 7, yy + 7); ctx.moveTo(xx + 7, yy - 7); ctx.lineTo(xx - 7, yy + 7); ctx.stroke(); }
        else { ctx.strokeStyle = 'rgba(232,199,90,0.95)'; ctx.shadowColor = 'rgba(232,199,90,0.7)'; ctx.beginPath(); ctx.arc(xx, yy, 8, 0, TAU); ctx.stroke(); ctx.strokeStyle = '#d0655b'; ctx.shadowColor = 'rgba(208,101,91,0.7)'; } }
      ctx.restore();
    });
    if (it.bulb) {                                                   // 큰 분필 전구: 깜빡이다가 끝내 켜지지 않음
      const [bx, by, c] = it.bulb, tb = tt(info, c, 99), a = E.outCubic(seg(age, tb, tb + 0.6)); if (a > 0) {
        const fl = age - tb, on = fl < 1.6 ? Math.max(0, Math.sin(fl * 19) * Math.sin(fl * 7)) * (1 - fl / 1.6) : 0;
        if (on > 0) glow(ctx, bx, by - 30, 160, 0.55 * on);
        ctx.save(); ctx.globalAlpha *= a;
        if (X.I.lightbulb) X.I.lightbulb(ctx, bx, by, 1.15, { color: 'rgba(239,232,216,0.92)', fill: 'rgba(0,0,0,0)', width: 4 });
        ctx.restore();
      }
    }
  };
  X.SELF.nxg6_sheets = 0.01;
})();
