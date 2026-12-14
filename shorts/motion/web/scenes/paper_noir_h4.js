// 오픈AI 편 대본 v2 (2026-11-11) — 화면 h4 전용 맞춤 그림 조각 (이름은 반드시 nxh4_ 로 시작, eps/_oa_vis_h4.py 에서 I("nxh4_이름", …)).
// 공통 조각은 paper_noir.js · 구간 조각은 paper_noir_g*.js (고치지 말고 필요하면 여기로 복사해 새 이름으로). 패턴은 paper_noir_g7.js 를 참고.
// 6장 '그런데' + 결말 (k171 ~ k220)
//   nxh4_beam    위에서 한 사람에게 떨어지는 빛 한 줄기 (먼지가 떠다님)
//   nxh4_synth   합성 데이터: 신경망이 쓴 책(푸른 빛)이 쌓이고 다시 신경망으로 흘러듦 · 사람이 쓴 책 더미는 줄어듦 · 기계 책 더미 위는 안개
//   nxh4_ball    아기가 공이 떨어지는 것을 여러 번 봄 (지난 낙하는 흐린 잔상) → 금빛 '떨어진다' 화살표 · 머리에 빛
//   nxh4_scope   맡은 범위(점선 상자) 안을 떠도는 모델(빛) → 가장자리를 밀어 붉게 휨 · 커지면 상자가 버티기 어려움
//   nxh4_scale   두 셈법의 저울: 왼쪽 접시 '계단 → 가치' · 오른쪽 접시 '일반화(균형)' · 결론 없이 흔들림
//   nxh4_prompt  어두운 유리 입력창: 글이 쳐지고 금빛 커서가 깜빡임 · 아래에 추천 칸
//   nxh4_snow    내리는 눈 (화면 고정 영역)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', TEAL = '#7fb3c8', RED = '#d0655b', LIGHT = '#f3efe6';
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const glow = (ctx, x, y, r, a, rgb = '255,226,160') => {
    if (a <= 0 || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const chalk = (ctx, col = 'rgba(239,232,216,0.92)', w = 4) => { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(240,226,196,0.35)'; };
  const say = (ctx, s, x, y, o) => X.text(ctx, s, x, y, o);
  const quad = (a, c, b, u) => { const v = 1 - u; return [v * v * a[0] + 2 * v * u * c[0] + u * u * b[0], v * v * a[1] + 2 * v * u * c[1] + u * u * b[1]]; };

  // ---------------------------------------------------------------- 위에서 떨어지는 빛 한 줄기
  // it: (x,y) = 빛이 닿는 바닥 가운데 · h 높이 · w0 위 폭 · w1 아래 폭 · dx 위쪽이 옆으로 비낀 정도 · at(cue|초) 켜짐 · dur
  D.nxh4_beam = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ta = tt(info, it.at, 0), u = E.outCubic(seg(age, ta, ta + (it.dur || 1.4))); if (u <= 0) return;
    const h = it.h || 900, w0 = it.w0 || 60, w1 = it.w1 || 380, dx = it.dx || 120, fl = 0.9 + 0.1 * Math.sin(t * 1.3);
    ctx.save(); ctx.globalCompositeOperation = 'screen';
    const g = ctx.createLinearGradient(dx, -h, 0, 0); g.addColorStop(0, `rgba(255,236,200,${0.02 * u})`); g.addColorStop(0.6, `rgba(255,232,190,${0.13 * u * fl})`); g.addColorStop(1, `rgba(255,228,180,${0.26 * u * fl})`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(dx - w0 / 2, -h); ctx.lineTo(dx + w0 / 2, -h); ctx.lineTo(w1 / 2, 0); ctx.lineTo(-w1 / 2, 0); ctx.closePath(); ctx.fill();
    ctx.save(); ctx.scale(1, 0.18); glow(ctx, 0, 0, w1 * 0.75, 0.35 * u * fl, '255,232,190'); ctx.restore();
    const R = M.rng(it.seed || 21);                                     // 빛 속 먼지
    for (let i = 0; i < 46; i++) {
      const v = (R() + t * (0.02 + R() * 0.03)) % 1, s = R(), x = M.lerp(dx, 0, v) + (s - 0.5) * M.lerp(w0, w1, v) * 0.9, y = -h * (1 - v);
      ctx.fillStyle = `rgba(255,244,220,${0.55 * u * Math.sin(v * Math.PI) * (0.4 + 0.6 * R())})`; ctx.fillRect(x, y, 2.2, 2.2);
    }
    ctx.restore();
  };
  X.SELF.nxh4_beam = 0.01;

  // ---------------------------------------------------------------- 합성 데이터 (책 더미 둘 + 신경망으로 되돌아가는 고리)
  // it: (x,y) = 바닥 가운데 · hx mx (사람 책 · 기계 책 더미 x, 조각 기준) · nx ny (신경망 자리, 조각 기준) · n0 (사람 책 수) · nmax (기계 책 최대)
  //     loop(cue|초: 기계가 책을 쓰기 시작) · back(cue|초: 기계 책이 신경망으로 되돌아감) · drain(cue|초: 사람 책이 줄어듦) · grow(cue|초: 빨라짐) · fog(cue|초: 기계 책 위가 안개)
  D.nxh4_synth = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, hx = it.hx == null ? -560 : it.hx, mx = it.mx == null ? 520 : it.mx, NX = [it.nx || 0, it.ny == null ? -330 : it.ny];
    const n0 = it.n0 || 10, nmax = it.nmax || 14, bw = it.bw || 230, bh = it.bh || 30, a0 = Math.min(1, age / 0.6);
    const tl = tt(info, it.loop, 1), tb = tt(info, it.back, 99), td = tt(info, it.drain, 99), tg = tt(info, it.grow, 99), tf = tt(info, it.fog, 99);
    const R = M.rng(it.seed || 5), jit = Array.from({ length: 40 }, () => [(R() - 0.5) * 26, (R() - 0.5) * 0.06, 0.8 + R() * 0.25]);
    ctx.save(); ctx.globalAlpha *= a0;
    chalk(ctx, 'rgba(239,232,216,0.45)', 2); ctx.beginPath(); ctx.moveTo(hx - 260, 0); ctx.lineTo(mx + 260, 0); ctx.stroke(); ctx.shadowBlur = 0;
    const book = (x, y, j, col, fill, rot, alpha) => {
      ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x + jit[j][0], y - bh / 2); ctx.rotate(jit[j][1] + rot);
      const w = bw * jit[j][2]; ctx.fillStyle = fill; ctx.fillRect(-w / 2, -bh / 2, w, bh - 3);
      ctx.strokeStyle = col; ctx.lineWidth = 2.6; ctx.strokeRect(-w / 2, -bh / 2, w, bh - 3);
      ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(-w / 2 + 16, -bh / 2); ctx.lineTo(-w / 2 + 16, bh / 2 - 3); ctx.moveTo(w / 2 - 22, -4); ctx.lineTo(w / 2 - 60, -4); ctx.stroke();
      ctx.restore();
    };
    // 사람이 쓴 책 (분필) — drain 에 위에서부터 하나씩 빠져 날아감
    const left = n0 - Math.floor((n0 - 3) * E.inOutSine(seg(age, td, td + 2.2)));
    for (let i = 0; i < n0; i++) {
      const gone = i >= left, gu = gone ? seg(age, td + (n0 - 1 - i) * 0.22, td + (n0 - 1 - i) * 0.22 + 0.6) : 0;
      const ap = seg(age, 0.1 + i * 0.05, 0.4 + i * 0.05); if (ap <= 0 || gu >= 1) continue;
      book(hx - gu * 60, -i * bh - gu * 160, i, 'rgba(239,232,216,0.9)', 'rgba(24,24,28,0.92)', -gu * 0.4, ap * (1 - gu));
    }
    // 기계가 쓴 책 (푸른 빛) — 신경망에서 날아와 쌓임
    const rate = (a) => { const base = Math.max(0, a - tl) / 0.55, fast = Math.max(0, a - tg) / 0.55; return base + fast; };
    const nb = Math.min(nmax, rate(age)), fogU = seg(age, tf, tf + 1.5);
    for (let i = 0; i < Math.ceil(nb); i++) {
      const fly = Math.min(1, nb - i); if (fly <= 0) continue;
      const dst = [mx, -i * bh], src2 = [NX[0] + 60, NX[1] + 40], ctl = [(src2[0] + dst[0]) / 2 + 80, Math.min(src2[1], dst[1]) - 160];
      const p = fly < 1 ? quad(src2, ctl, dst, E.inOutSine(fly)) : dst;
      const fogA = fogU > 0 ? 1 - fogU * 0.75 * seg(i, nmax * 0.45, nmax) : 1;
      if (fly < 1) glow(ctx, p[0], p[1] - bh / 2, 40, 0.6, '127,179,200');
      book(p[0], p[1], 20 + i, 'rgba(160,210,232,0.95)', 'rgba(14,30,40,0.92)', (1 - fly) * 0.6, fogA);
      if (fly >= 1) { ctx.save(); ctx.globalAlpha *= fogA * (0.5 + 0.5 * Math.sin(t * 2 + i)); ctx.fillStyle = 'rgba(127,179,200,0.9)'; for (let q = 0; q < 4; q++) ctx.fillRect(dst[0] - 60 + q * 30, dst[1] - bh / 2 - 2, 14, 3); ctx.restore(); }
    }
    if (fogU > 0) {                                                    // 기계 책 더미 위: 안개 (얼마나 멀리 갈지 모름)
      const top = -nb * bh; ctx.save();
      for (let q = 0; q < 7; q++) { const yy = top - 40 - q * 40 + Math.sin(t * 0.6 + q) * 10, xx = mx + Math.sin(t * 0.4 + q * 1.7) * 60;
        const g = ctx.createRadialGradient(xx, yy, 0, xx, yy, 200); g.addColorStop(0, `rgba(170,190,205,${0.13 * fogU})`); g.addColorStop(1, 'rgba(170,190,205,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(xx, yy, 200, 0, TAU); ctx.fill(); }
      ctx.restore();
    }
    const bk = seg(age, tb, tb + 0.8);                                 // 기계 책 → 신경망 (되돌아가 가르침): 아래쪽 호를 따라 알갱이
    if (bk > 0) {
      const a = [mx - 120, -Math.max(1, nb) * bh * 0.5], b = [NX[0] + 40, NX[1] + 110], c = [mx - 300, NX[1] + 210];
      ctx.save(); ctx.setLineDash([10, 12]); ctx.strokeStyle = `rgba(127,179,200,${0.45 * bk})`; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo(c[0], c[1], b[0], b[1]); ctx.stroke(); ctx.restore();
      for (let i = 0; i < 26; i++) { const u = ((t * 0.32 + i / 26) % 1), p = quad(a, c, b, u); ctx.fillStyle = `rgba(190,226,240,${0.85 * bk * Math.sin(u * Math.PI)})`; ctx.beginPath(); ctx.arc(p[0], p[1], 2.6, 0, TAU); ctx.fill(); }
      const ah = quad(a, c, b, 0.97), ah2 = quad(a, c, b, 0.9), an = Math.atan2(ah[1] - ah2[1], ah[0] - ah2[0]);
      ctx.save(); ctx.translate(ah[0], ah[1]); ctx.rotate(an); ctx.strokeStyle = `rgba(160,210,232,${0.9 * bk})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-16, -10); ctx.lineTo(0, 0); ctx.lineTo(-16, 10); ctx.stroke(); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxh4_synth = 0.01;

  // ---------------------------------------------------------------- 아기와 떨어지는 공
  // it: (x,y) = 공이 떨어지는 바닥 점 · top 떨어지는 높이 · bx 아기 x(조각 기준, 음수 = 왼쪽) · drop(cue|초) 첫 낙하 · n 낙하 수 · per 간격(초) · know(cue|초) 금빛 화살표 · s 아기 크기
  D.nxh4_ball = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, top = it.top || 420, bx = it.bx == null ? -420 : it.bx, s = it.s || 1, a0 = Math.min(1, age / 0.6);
    const td = tt(info, it.drop, 0.5), n = it.n || 4, per = it.per || 0.75, tk = tt(info, it.know, 99), kn = E.outCubic(seg(age, tk, tk + 0.6));
    const fall = (u) => -top + top * u * u;                                // u 0~1: 떨어짐 (가속)
    ctx.save(); ctx.globalAlpha *= a0;
    chalk(ctx, 'rgba(239,232,216,0.55)', 2.4); ctx.beginPath(); ctx.moveTo(bx - 200, 0); ctx.lineTo(260, 0); ctx.stroke();       // 바닥
    chalk(ctx, 'rgba(239,232,216,0.9)', 3.4); ctx.beginPath(); ctx.moveTo(-110, -top - 34); ctx.lineTo(70, -top - 34); ctx.moveTo(-90, -top - 34); ctx.lineTo(-90, -top + 10); ctx.stroke();   // 공이 놓였던 탁자 끝
    let cur = null, eyeY = -top;                                           // 지금 떨어지는 공 · 지난 낙하의 잔상
    for (let i = 0; i < n; i++) {
      const st = td + i * per, raw = (age - st) / (per * 0.62); if (raw < 0) { if (i === 0) cur = [0, -top - 34 + -22, 1]; break; }
      const u = Math.min(1, raw), y = fall(u), bounce = raw > 1 ? -Math.abs(Math.sin((raw - 1) * 5)) * 26 * Math.exp(-(raw - 1) * 3) : 0;
      if (i < n - 1 && age > td + (i + 1) * per) {                           // 잔상: 떨어지는 길의 여러 점 (다중 노출)
        const fade = 0.22 * Math.exp(-(age - (td + (i + 1) * per)) * 0.35);
        for (let q = 0; q <= 6; q++) { const yy = fall(q / 6); ctx.strokeStyle = `rgba(239,232,216,${fade})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(0, yy - 22, 22, 0, TAU); ctx.stroke(); }
        continue;
      }
      cur = [0, y - 22 + bounce, 1]; eyeY = y;
      for (let q = 1; q <= 3; q++) { const uu = Math.max(0, u - q * 0.08); ctx.strokeStyle = `rgba(239,232,216,${0.18 * (4 - q) / 3})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(0, fall(uu) - 22, 22, 0, TAU); ctx.stroke(); }
    }
    if (cur) {                                                              // 공 (분필 원 + 줄무늬)
      chalk(ctx, 'rgba(239,232,216,0.98)', 3.6); ctx.beginPath(); ctx.arc(cur[0], cur[1], 22, 0, TAU); ctx.fillStyle = 'rgba(22,22,26,0.9)'; ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.arc(cur[0], cur[1], 22, -0.6, 1.2); ctx.moveTo(cur[0] - 22, cur[1]); ctx.quadraticCurveTo(cur[0], cur[1] + 12, cur[0] + 22, cur[1]); ctx.stroke(); ctx.shadowBlur = 0;
    }
    // 아기 (분필, 앉아서 공 쪽을 봄) — 눈동자가 공을 따라 내려감
    ctx.save(); ctx.translate(bx, 0); ctx.scale(s, s);
    const hy = -205, look = M.clamp((eyeY + top) / top);
    if (kn > 0) { glow(ctx, 0, hy, 140, 0.35 * kn); }
    chalk(ctx, 'rgba(243,239,230,0.96)', 4.2);
    ctx.fillStyle = 'rgba(20,20,24,0.9)';
    ctx.beginPath(); ctx.arc(0, hy, 62, 0, TAU); ctx.fill(); ctx.stroke();                       // 머리
    ctx.beginPath(); ctx.moveTo(-8, hy - 62); ctx.quadraticCurveTo(6, hy - 82, 16, hy - 66); ctx.stroke();   // 머리카락 한 올
    ctx.beginPath(); ctx.moveTo(-40, hy + 56); ctx.quadraticCurveTo(-92, -40, -70, -4); ctx.lineTo(70, -4); ctx.quadraticCurveTo(84, -60, 40, hy + 58); ctx.stroke();   // 몸
    ctx.beginPath(); ctx.moveTo(40, -110); ctx.quadraticCurveTo(80, -96, 96, -70); ctx.stroke();   // 팔 (공 쪽으로)
    ctx.beginPath(); ctx.ellipse(-30, -6, 44, 14, 0, 0, TAU); ctx.moveTo(74, -6); ctx.ellipse(40, -6, 34, 12, 0, 0, TAU); ctx.stroke();   // 다리
    ctx.shadowBlur = 0; ctx.fillStyle = LIGHT;
    const ex = 26, ey = hy - 6 + look * 14; ctx.beginPath(); ctx.arc(ex, ey, 6, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.arc(ex + 26, ey - 2, 5, 0, TAU); ctx.fill();   // 눈 (공을 따라)
    ctx.strokeStyle = 'rgba(243,239,230,0.85)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(36, hy + 26, 10, 0.2, Math.PI - 0.2); ctx.stroke();
    ctx.restore();
    if (kn > 0) {                                                           // 금빛 '떨어진다' 화살표 (공 옆)
      ctx.save(); ctx.globalAlpha *= kn; ctx.strokeStyle = GOLD; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.shadowBlur = 18; ctx.shadowColor = 'rgba(232,199,90,0.85)';
      const ax = 110, y0 = -top + 30, y1 = M.lerp(y0, -40, kn); ctx.beginPath(); ctx.moveTo(ax, y0); ctx.lineTo(ax, y1); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(ax - 24, y1 - 28); ctx.lineTo(ax, y1); ctx.lineTo(ax + 24, y1 - 28); ctx.stroke(); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxh4_ball = 0.01;

  // ---------------------------------------------------------------- 맡은 범위 (점선 상자) 안의 모델
  // it: w h · r0 r1 (모델 빛 크기) · grow(cue|초) · press(cue|초: 오른쪽 가장자리를 밀어 붉게 휨) · strain(cue|초: 상자 전체가 버티다 금) · pre(처음부터 밀고 있음)
  D.nxh4_scope = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 760, h = it.h || 460, a0 = it.pre ? 1 : Math.min(1, age / 0.6), dr = it.pre ? 1 : E.inOutSine(seg(age, 0.1, 1.3));
    const tg = tt(info, it.grow, 99), tp = it.pre ? -99 : tt(info, it.press, 99), ts = tt(info, it.strain, 99);
    const gr = E.inOutSine(seg(age, tg, tg + 2.0)), pr = E.inOutSine(seg(age, tp, tp + 1.2)), st = E.outCubic(seg(age, ts, ts + 0.8));
    const r = M.lerp(it.r0 || 46, it.r1 || 150, gr);
    const wx = Math.sin(t * 0.9) * (w / 2 - r - 30) * 0.7 * (1 - pr), wy = Math.sin(t * 1.3 + 1) * (h / 2 - r - 30) * 0.6 * (1 - pr);
    const px = M.lerp(wx, w / 2 - r * 0.55, pr), py = M.lerp(wy, 0, pr);
    const bulge = pr * (r * 0.5 + 18) + st * 40 * (1 + 0.15 * Math.sin(t * 9));
    ctx.save(); ctx.globalAlpha *= a0;
    const edge = (side) => {                                            // 상자 한 변 (오른쪽 변은 모델에 밀려 휨, strain 이면 모든 변이 바깥으로)
      const B = st * 26 * (1 + 0.2 * Math.sin(t * 7 + side));
      if (side === 0) { ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.quadraticCurveTo(0, -h / 2 - B, w / 2, -h / 2); }
      if (side === 1) { ctx.beginPath(); ctx.moveTo(w / 2, -h / 2); ctx.quadraticCurveTo(w / 2 + bulge * 2, py, w / 2, h / 2); }
      if (side === 2) { ctx.beginPath(); ctx.moveTo(w / 2, h / 2); ctx.quadraticCurveTo(0, h / 2 + B, -w / 2, h / 2); }
      if (side === 3) { ctx.beginPath(); ctx.moveTo(-w / 2, h / 2); ctx.quadraticCurveTo(-w / 2 - B, 0, -w / 2, -h / 2); }
    };
    ctx.save(); ctx.setLineDash([18, 12]); ctx.lineDashOffset = -t * 14;
    [0, 1, 2, 3].forEach((sd) => {
      const red = sd === 1 ? Math.max(pr, st) : st * 0.8, len = M.clamp(dr * 4 - sd);
      if (len <= 0) return;
      ctx.save(); ctx.globalAlpha *= len;
      ctx.strokeStyle = red > 0.02 ? `rgba(${Math.round(M.lerp(239, 208, red))},${Math.round(M.lerp(232, 101, red))},${Math.round(M.lerp(216, 91, red))},0.95)` : 'rgba(239,232,216,0.9)';
      ctx.lineWidth = 4 + 2 * red; ctx.shadowBlur = 12; ctx.shadowColor = red > 0.02 ? 'rgba(208,101,91,0.7)' : 'rgba(240,226,196,0.35)'; edge(sd); ctx.stroke(); ctx.restore();
    });
    ctx.restore();
    if (st > 0) {                                                       // 버티다 생기는 붉은 금 (모서리마다)
      ctx.save(); ctx.strokeStyle = `rgba(208,101,91,${0.9 * st})`; ctx.lineWidth = 3; ctx.shadowBlur = 10; ctx.shadowColor = 'rgba(208,101,91,0.8)';
      [[-w / 2, -h / 2, 1, 1], [w / 2, -h / 2, -1, 1], [w / 2, h / 2, -1, -1], [-w / 2, h / 2, 1, -1]].forEach(([x, y, sx, sy]) => {
        ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + sx * 26 * st, y + sy * 14 * st); ctx.lineTo(x + sx * 18 * st, y + sy * 36 * st); ctx.lineTo(x + sx * 40 * st, y + sy * 52 * st); ctx.stroke(); });
      ctx.restore();
    }
    const pul = 0.85 + 0.15 * Math.sin(t * 2.4);                         // 모델 (빛나는 덩어리 + 도는 고리)
    glow(ctx, px, py, r * 2.4, 0.32 * pul, pr > 0.5 ? '255,200,160' : '255,226,160');
    ctx.save(); ctx.translate(px, py);
    for (let i = 0; i < 3; i++) { ctx.save(); ctx.rotate(t * (0.3 + i * 0.15) * (i % 2 ? -1 : 1)); ctx.scale(1, 0.35 + i * 0.12); ctx.strokeStyle = 'rgba(232,199,90,0.45)'; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.arc(0, 0, r * (1.0 + i * 0.22), 0, TAU); ctx.stroke(); ctx.restore(); }
    const g = ctx.createRadialGradient(0, 0, 0, 0, 0, r * 0.62); g.addColorStop(0, 'rgba(255,248,226,0.98)'); g.addColorStop(1, 'rgba(232,199,90,0.35)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, r * 0.62, 0, TAU); ctx.fill();
    ctx.restore();
    ctx.restore();
  };
  X.SELF.nxh4_scope = 0.01;

  // ---------------------------------------------------------------- 두 셈법의 저울 (받침 기둥 아래는 애빌린 들판)
  // it: (x,y) = 받침점 · bl 팔 반 길이 · post 기둥 길이 · a(cue|초: 왼쪽 접시에 계단·가치) · b(cue|초: 오른쪽 접시에 균형) · c(cue|초: 결론 없이 흔들림) · la lb (접시 아래 글)
  D.nxh4_scale = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, bl = it.bl || 420, H = it.post || 380, sl = 150, pr = 130, a0 = E.outCubic(seg(age, 0, 0.9));
    const ta = tt(info, it.a, 1), tb = tt(info, it.b, 3), tc = tt(info, it.c, 99);
    const spring = (x) => (x <= 0 ? 0 : 1 - Math.exp(-x * 2.6) * (Math.cos(x * 6) + 0.43 * Math.sin(x * 6)));
    let ang = -0.16 * spring(age - ta - 0.3) + 0.27 * spring(age - tb - 0.3);
    const wob = seg(age, tc, tc + 1.0); ang = M.lerp(ang, 0.07 * Math.sin((age - tc) * 1.6), wob);
    ctx.save(); ctx.globalAlpha *= a0; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.strokeStyle = 'rgba(239,232,216,0.95)'; ctx.lineWidth = 7; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(239,232,216,0.4)';
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, H); ctx.moveTo(-90, H); ctx.lineTo(90, H); ctx.stroke();
    glow(ctx, 0, H, 160, 0.35, '255,214,140');                            // 기둥이 들판에 닿는 곳
    const ends = [-1, 1].map((sd) => [Math.cos(ang) * bl * sd, Math.sin(ang) * bl * sd]);
    ctx.beginPath(); ctx.moveTo(ends[0][0], ends[0][1]); ctx.lineTo(ends[1][0], ends[1][1]); ctx.stroke();
    const pans = ends.map(([ex, ey]) => {
      const py = ey + sl; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(ex, ey); ctx.lineTo(ex - pr * 0.8, py); ctx.moveTo(ex, ey); ctx.lineTo(ex + pr * 0.8, py); ctx.stroke();
      ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(ex, py, pr, pr * 0.22, 0, 0, Math.PI); ctx.stroke(); ctx.beginPath(); ctx.moveTo(ex - pr, py); ctx.lineTo(ex + pr, py); ctx.stroke();
      return [ex, py];
    });
    ctx.shadowBlur = 0;
    { const f = E.outCubic(seg(age, ta, ta + 0.7)), [px, py] = pans[0]; if (f > 0) {     // 왼쪽: 칩 계단 + 맨 위 금빛 '가치'
      ctx.save(); ctx.globalAlpha *= f; ctx.translate(px - 74, py); ctx.strokeStyle = 'rgba(239,232,216,0.95)'; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -30); ctx.lineTo(44, -30); ctx.lineTo(44, -60); ctx.lineTo(88, -60); ctx.lineTo(88, -90); ctx.lineTo(132, -90); ctx.lineTo(132, 0); ctx.stroke();
      const up = seg(age, ta + 0.5, ta + 1.4), cy = -118 - up * 26;
      glow(ctx, 112, cy, 70, 0.55 * up); ctx.fillStyle = GOLD; ctx.beginPath(); ctx.arc(112, cy, 18 + 6 * up, 0, TAU); ctx.fill();
      ctx.strokeStyle = 'rgba(40,30,10,0.8)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(112, cy, 11 + 4 * up, 0, TAU); ctx.stroke();
      ctx.restore(); } }
    { const f = E.outCubic(seg(age, tb, tb + 0.7)), [px, py] = pans[1]; if (f > 0) {     // 오른쪽: 균형 잡은 자전거 (일반화)
      ctx.save(); ctx.globalAlpha *= f; const sw = Math.sin(t * 2.2) * 0.12;
      if (X.I.oa_bike) X.I.oa_bike(ctx, px, py - 56, 0.62, { color: GOLD, fill: 'rgba(0,0,0,0)', width: 5 });
      ctx.translate(px, py - 30); ctx.strokeStyle = 'rgba(232,199,90,0.9)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(0, 0, 120, -Math.PI / 2 - 0.5, -Math.PI / 2 + 0.5); ctx.stroke();
      ctx.rotate(sw); ctx.beginPath(); ctx.moveTo(0, -24); ctx.lineTo(0, -118); ctx.stroke(); ctx.fillStyle = GOLD; ctx.beginPath(); ctx.arc(0, -120, 9, 0, TAU); ctx.fill();
      ctx.restore(); } }
    const lab = (s, x, y, on, col) => { if (s && on > 0) { ctx.save(); ctx.globalAlpha *= on; say(ctx, s, x, y, { font: 'hand', size: 50, color: col }); ctx.restore(); } };
    lab(it.la, pans[0][0], pans[0][1] + 84, seg(age, ta, ta + 0.5), LIGHT);
    lab(it.lb, pans[1][0], pans[1][1] + 84, seg(age, tb, tb + 0.5), LIGHT);
    ctx.fillStyle = '#fff4d6'; ctx.beginPath(); ctx.arc(0, 0, 12, 0, TAU); ctx.fill();
    ctx.restore();
  };
  X.SELF.nxh4_scale = 0.01;

  // ---------------------------------------------------------------- 어두운 유리 입력창 (휴대폰 자판의 글 칸만 크게)
  // it: w h · text · typeT(cue|초) · cps (초당 글자) · chips [[글, cue|초]…] · cw (칸 폭) · size
  D.nxh4_prompt = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.w || 760, Hh = it.h || 110, a = E.outCubic(seg(age, 0, 0.6)), fs = it.size || 50;
    const t0 = tt(info, it.typeT, 0.3), full = it.text || '', n = Math.max(0, Math.min(full.length, Math.floor((age - t0) * (it.cps || 7))));
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(0, (1 - a) * 20);
    const bar = new Path2D(); bar.roundRect(-W / 2, -Hh / 2, W, Hh, Hh * 0.28);
    ctx.fillStyle = 'rgba(10,12,17,0.86)'; ctx.fill(bar);
    const g = ctx.createLinearGradient(0, -Hh / 2, 0, Hh / 2); g.addColorStop(0, 'rgba(127,179,200,0.16)'); g.addColorStop(1, 'rgba(127,179,200,0)'); ctx.fillStyle = g; ctx.fill(bar);
    ctx.shadowBlur = 20; ctx.shadowColor = 'rgba(239,232,216,0.35)'; ctx.strokeStyle = 'rgba(239,232,216,0.8)'; ctx.lineWidth = 3; ctx.stroke(bar); ctx.shadowBlur = 0;
    const shown = full.slice(0, n), x0 = -W / 2 + 40;
    say(ctx, shown, x0, fs * 0.36, { font: 'sans', size: fs, color: LIGHT, align: 'left', weight: 700 });
    ctx.font = X.sansF ? X.sansF(700, fs) : `700 ${fs}px sans-serif`; const tw = shown ? ctx.measureText(shown).width : 0;
    if (Math.floor(t * 1.8) % 2 === 0) { ctx.fillStyle = GOLD; ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(232,199,90,0.9)'; ctx.fillRect(x0 + tw + 8, -fs * 0.52, 5, fs * 1.04); ctx.shadowBlur = 0; }
    const chips = it.chips || [], cw = it.cw || 170;
    chips.forEach(([s, c], i) => {
      const tc = tt(info, c, 99) + i * 0.22, u = E.outCubic(seg(age, tc, tc + 0.45)); if (u <= 0) return;
      const cx = (i - (chips.length - 1) / 2) * (cw + 24), cy = Hh / 2 + 70;
      ctx.save(); ctx.globalAlpha *= u; ctx.translate(cx, cy + (1 - u) * 16);
      const ch = new Path2D(); ch.roundRect(-cw / 2, -38, cw, 76, 18); ctx.fillStyle = 'rgba(10,12,17,0.86)'; ctx.fill(ch);
      ctx.strokeStyle = 'rgba(232,199,90,0.85)'; ctx.lineWidth = 2.5; ctx.shadowBlur = 14; ctx.shadowColor = 'rgba(232,199,90,0.6)'; ctx.stroke(ch); ctx.shadowBlur = 0;
      say(ctx, s, 0, 16, { font: 'sans', size: 44, color: GOLD, weight: 700 }); ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxh4_prompt = 0.01;

  // ---------------------------------------------------------------- 내리는 눈
  // it: w h (영역, 조각 가운데 기준) · n · speed · a · wind
  D.nxh4_snow = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1920, h = it.h || 880, n = it.n || 160, sp = it.speed || 60, a = (it.a == null ? 1 : it.a) * Math.min(1, age / (it.fin || 1.0));
    const R = M.rng(it.seed || 31); ctx.save();
    for (let i = 0; i < n; i++) {
      const z = 0.3 + R() * 0.7, x0 = R() * w, y0 = R() * h, ph = R() * TAU;
      const y = ((y0 + t * sp * z) % h) - h / 2, x = ((x0 + Math.sin(t * 0.7 + ph) * 26 * z + t * (it.wind || 8) * z) % w + w) % w - w / 2;
      ctx.fillStyle = `rgba(245,247,250,${a * (0.35 + 0.55 * z)})`; ctx.beginPath(); ctx.arc(x, y, 1.2 + 2.6 * z, 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxh4_snow = 0.01;
})();
