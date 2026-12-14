// 앤트로픽 편 쇼츠 3 (an_s3 '출시 사흘 만에 꺼진 AI') 전용 맞춤 그림 조각 — 이름은 반드시 nxans3_ 로 시작. 세로 1080×1920, 화면 절대 좌표.
// ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초). 본편 조각(nxanc_… 등)은 고치지 않고 이름 그대로 부름.
// 번쩍임 없음: 빛은 0.3초 넘게 천천히 번지고, 큰 덩어리는 서서히 나타남.
//   nxans3_tally  같은 시험의 두 칸(점선 테두리): a 에 왼쪽 '앞선 모델' 칸에 금빛 점 n1(2)개, b 에 오른쪽 '미토스 프리뷰' 칸에 금빛 점 n2(181)개가 줄줄이 켜짐
//                 (칸 수·시도 횟수는 그리지 않음 — 원문은 '수백 번'이라고만 밝힘) · 아래 이름과 횟수
//   nxans3_twin   방패를 두른 AI 빛(페이블 5): core 에 방패 안쪽 붉은 코드 빛(막아 둔 솜씨)이 차오르고 방패에 금이 감 →
//                 same 에 방패째 왼쪽으로 가고 오른쪽에 방패 없는 같은 빛(미토스 5)이 나타나 아래 금빛 괄호로 이어짐
//   nxans3_off    빛나는 AI 하나와 둘레의 사용자 불빛 고리(ring 개): 처음부터 켜져 있다가 off 에 고리를 따라 한 바퀴 물결로 꺼지고(0.9초)
//                 AI 빛도 흐린 테두리만 남음 (it: r 빛 반지름 · rx ry 고리 크기 · n 불빛 수 · lab 빛 아래 이름)
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const GD = '232,199,90', IV = '239,232,216', RD = '208,101,91';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
  const hash = (i, s = 1) => { const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };
  const glow = (ctx, x, y, r, rgb, a) => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };
  const chalk = (ctx, a, w, col) => { ctx.strokeStyle = `rgba(${col || IV},${0.92 * a})`; ctx.lineWidth = w || 3; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = 9; ctx.shadowColor = `rgba(${col || IV},0.35)`; };

  // ---------------------------------------------------------------- 두 칸 점 세기: it: a b (cue|초) · n1 n2 · cols · cell 점 간격 · fw fh 칸 크기 · gap 칸 사이(가운데 기준 반)
  D.nxans3_tally = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, fw = it.fw || 380, fh = it.fh || 340, gx = it.gap || fw / 2 + 30, C = it.cols || 14, cs = it.cell || 22;
    const ap = it.now ? 1 : E.outCubic(seg(age, 0, 0.6)); if (ap <= 0) return;
    const ta = tt(info, it.a, 1), tb = tt(info, it.b, 2), n1 = it.n1 || 2, n2 = it.n2 || 181;
    ctx.save(); ctx.globalAlpha *= ap;
    const field = (cx, n, t0, dur, lit, name, cnt, gold) => {
      ctx.save(); chalk(ctx, 0.5, 2, IV); ctx.setLineDash([8, 9]); ctx.strokeRect(cx - fw / 2, -fh / 2, fw, fh); ctx.restore();
      const rows = Math.ceil(n2 / C), x0 = cx - (C - 1) * cs / 2, y0 = -fh / 2 + (fh - (rows - 1) * cs) / 2;
      for (let i = 0; i < n; i++) {
        const u = it.now ? 1 : seg(age, t0 + (i / Math.max(1, n)) * dur, t0 + (i / Math.max(1, n)) * dur + 0.35); if (u <= 0) continue;
        const x = x0 + (i % C) * cs, y = y0 + Math.floor(i / C) * cs, pul = 0.85 + 0.15 * Math.sin(t * 2 + i);
        glow(ctx, x, y, cs * 0.9, GD, 0.25 * u * pul);
        ctx.fillStyle = `rgba(${GD},${0.95 * u})`; ctx.beginPath(); ctx.arc(x, y, cs * 0.3, 0, TAU); ctx.fill();
      }
      const la = it.now ? 1 : seg(age, t0, t0 + 0.5);
      if (it.now) { const pu = Math.sin(Math.PI * seg(age, t0, t0 + 0.9)); if (pu > 0) glow(ctx, cx, 0, fw * 0.75, GD, 0.22 * pu); }   // cue 에 그 칸이 한 번 숨 쉼
      X.text(ctx, name, cx, fh / 2 + 62, { font: 'hand', size: 50, color: '#f3efe6', alpha: 0.6 + 0.4 * la });
      X.text(ctx, cnt, cx, fh / 2 + 130, { font: 'serif', size: 64, weight: 800, color: gold ? '#e8c75a' : '#d9d3c4', alpha: la });
    };
    field(-gx, n1, ta, 0.4, 1, it.la || '앞선 모델', `${n1}번`, false);
    field(gx, n2, tb, 2.2, 1, it.lb || '미토스 프리뷰', `${n2}번`, true);
    ctx.restore();
  };
  X.SELF.nxans3_tally = 0.01;

  // ---------------------------------------------------------------- 같은 모델 둘: it: r 빛 반지름 · gap 둘 사이(반) · core(cue|초) 안쪽 붉은 빛 · same(cue|초) 둘로 나뉨
  function core(ctx, x, y, r, heat, t, a) {                            // AI 빛 + 속의 붉은 코드 빛(솜씨)
    glow(ctx, x, y, r * 2.8, GD, 0.2 * a); glow(ctx, x, y, r * 2.2, RD, 0.35 * heat * a);
    ctx.save(); ctx.globalAlpha *= a;
    const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, 0, x, y, r); g.addColorStop(0, '#fff6dc'); g.addColorStop(0.6, '#e9cf7c'); g.addColorStop(1, 'rgba(160,120,40,0.9)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
    ctx.restore();
    if (heat > 0) {                                                    // 둘레를 도는 붉은 코드 줄 (솜씨)
      ctx.save(); ctx.globalAlpha *= a * heat; ctx.shadowBlur = 0;
      for (let i = 0; i < 18; i++) {
        const an = t * 0.5 + i * TAU / 18, rr = r * (1.25 + 0.35 * hash(i, 2)), l = 14 + 22 * hash(i, 3);
        ctx.save(); ctx.translate(x + Math.cos(an) * rr, y + Math.sin(an) * rr); ctx.rotate(an + Math.PI / 2);
        ctx.fillStyle = `rgba(${i % 4 ? RD : GD},${0.75})`; ctx.fillRect(-l / 2, -2.5, l, 5); ctx.restore();
      }
      ctx.restore();
    }
  }
  function shield(ctx, x, y, s, a, crack) {
    const S = [[0, -1], [0.75, -0.8], [0.75, 0.05], [0.5, 0.6], [0, 1], [-0.5, 0.6], [-0.75, 0.05], [-0.75, -0.8], [0, -1]].map(([u, v]) => [x + u * s, y + v * s]);
    ctx.save(); ctx.globalAlpha *= a; chalk(ctx, 1, 6, IV); ctx.shadowBlur = 14;
    ctx.beginPath(); S.forEach(([px, py], i) => (i ? ctx.lineTo(px, py) : ctx.moveTo(px, py))); ctx.stroke();
    if (crack > 0) {
      const C = [[0.3, -0.92], [0.22, -0.7], [0.32, -0.55], [0.2, -0.3], [0.27, -0.12]].map(([u, v]) => [x + u * s, y + v * s]);
      chalk(ctx, 1, 3.4, RD); ctx.shadowBlur = 12; ctx.beginPath();
      const n = Math.max(1, Math.floor(crack * (C.length - 1)));
      C.slice(0, n + 1).forEach(([px, py], i) => (i ? ctx.lineTo(px, py) : ctx.moveTo(px, py))); ctx.stroke();
    }
    ctx.restore();
  }
  D.nxans3_twin = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, r = it.r || 70, gp = it.gap || 230, tc = tt(info, it.core, 0.8), ts = tt(info, it.same, 3);
    const ap = E.outCubic(seg(age, 0, it.fin == null ? 0.7 : Math.max(0.01, it.fin))); if (ap <= 0) return;
    const heat = E.inOutSine(seg(age, tc, tc + 1.2)), sp = E.inOutCubic(seg(age, ts, ts + 1.0)), br = E.inOutSine(seg(age, ts + 0.8, ts + 1.6));
    ctx.save(); ctx.globalAlpha *= ap;
    const xl = -gp * sp, xr = gp * sp;
    core(ctx, xl, 0, r, heat, t, 1);
    shield(ctx, xl, 0, r * 2.4, 1, 0.6 + 0.4 * heat);
    if (sp > 0) core(ctx, xr, 0, r, Math.max(heat, 0.9), t + 1.7, sp);
    const ly = r * 2.4 + 70;
    X.text(ctx, '페이블 5', xl, ly, { font: 'hand', size: 52, color: '#f3efe6', alpha: 0.4 + 0.6 * sp });
    X.text(ctx, '안전장치 있음', xl, ly + 58, { font: 'hand', size: 40, color: '#a7a296', alpha: sp });
    if (sp > 0) { X.text(ctx, '미토스 5', xr, ly, { font: 'hand', size: 52, color: '#e8c75a', alpha: sp }); X.text(ctx, '일부 풀림', xr, ly + 58, { font: 'hand', size: 40, color: '#a7a296', alpha: sp }); }
    if (br > 0) {                                                      // 아래 금빛 괄호 (같은 모델)
      const by = ly + 100;
      ctx.save(); chalk(ctx, br, 4, GD); ctx.shadowBlur = 12;
      ctx.beginPath(); ctx.moveTo(-gp, by - 14); ctx.lineTo(-gp, by); ctx.lineTo(gp * (2 * br - 1), by); if (br >= 1) ctx.lineTo(gp, by - 14); ctx.stroke();
      ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxans3_twin = 0.01;
  // ---------------------------------------------------------------- 꺼지는 모델: it: off(cue|초) · r · rx ry · n · lab · fin
  D.nxans3_off = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, r = it.r || 80, rx = it.rx || 400, ry = it.ry || 150, n = it.n || 64, to = tt(info, it.off, 2);
    const ap = E.outCubic(seg(age, 0, it.fin == null ? 0.4 : Math.max(0.01, it.fin))); if (ap <= 0) return;
    const dim = E.inOutSine(seg(age, to + 0.3, to + 1.3));
    ctx.save(); ctx.globalAlpha *= ap;
    ctx.save(); chalk(ctx, 0.25, 1.6, IV); ctx.setLineDash([4, 10]); ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, 0, TAU); ctx.stroke(); ctx.restore();
    for (let i = 0; i < n; i++) {                                       // 사용자 불빛 (고리 위 + 조금 흩어짐)
      const an = i * TAU / n + hash(i, 2) * 0.08, rr = 1 + (hash(i, 5) - 0.5) * 0.22, x = Math.cos(an) * rx * rr, y = Math.sin(an) * ry * rr;
      const ord = ((an + Math.PI / 2) % TAU + TAU) % TAU / TAU, u = seg(age, to + ord * 0.9, to + ord * 0.9 + 0.4), on = 1 - E.inCubic(u);
      const tw = 0.8 + 0.2 * Math.sin(t * 2.3 + i * 1.7);
      if (on > 0) { glow(ctx, x, y, 16, GD, 0.45 * on * tw); ctx.fillStyle = `rgba(255,236,190,${0.95 * on})`; ctx.beginPath(); ctx.arc(x, y, 3.6, 0, TAU); ctx.fill(); }
      if (u > 0) { ctx.fillStyle = `rgba(${IV},${0.18 * u})`; ctx.beginPath(); ctx.arc(x, y, 2.6, 0, TAU); ctx.fill(); }
    }
    core(ctx, 0, 0, r, 0, t, 1 - 0.85 * dim);                          // AI 빛 → 흐려짐
    if (dim > 0) { ctx.save(); chalk(ctx, 0.55 * dim, 2.4, IV); ctx.setLineDash([6, 8]); ctx.beginPath(); ctx.arc(0, 0, r, 0, TAU); ctx.stroke(); ctx.restore(); }
    if (it.lab) X.text(ctx, it.lab, 0, r + 70, { font: 'hand', size: 54, color: dim > 0.5 ? '#a7a296' : '#e8c75a' });
    ctx.restore();
  };
  X.SELF.nxans3_off = 0.01;
})();
