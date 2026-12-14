// scenes/paper_crash1929.js — 종이 콜라주 '1929 대공황 (옛 신문)' 편에만 쓰는 조각 (X.D 에 'crash1929_' 이름으로 등록)
// crash1929_tape: 시세 테이프가 화면을 가로질러 흘러감 (다우 종가 ▼) · crash1929_money: 돈더미가 쪼그라듦 (통화량 감소)
'use strict';
(() => {
  const X = M.PAPER, C = X.C;
  X.SELF.crash1929_tape = 3.0;
  X.SELF.crash1929_money = 1.2;
  // 시세 테이프: 오른쪽 아래에서 나와 물결치며 왼쪽으로 (글자: 다우 381.17 ▼ 299.47 ▼ …)
  X.D.crash1929_tape = (ctx, it, k, age) => {
    if (age < 0) return;
    const vals = it.vals || [], y0 = it.ty || 1215, speed = it.speed || 520;
    const head = 1180 - age * speed;                                 // 테이프 앞머리 x
    ctx.save();
    const path = (off) => { ctx.beginPath(); for (let x = Math.max(head, -40); x <= 1120; x += 12) { const y = y0 + Math.sin(x / 70 + age * 2) * 12 + off; x === Math.max(head, -40) ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } };
    X.shadowed(ctx, () => { path(-28); for (let x = 1120; x >= Math.max(head, -40); x -= 12) ctx.lineTo(x, y0 + Math.sin(x / 70 + age * 2) * 12 + 28); ctx.closePath(); ctx.fillStyle = '#f6f1e6'; ctx.fill(); }, { blur: 10, lift: 6 });
    ctx.strokeStyle = 'rgba(35,54,94,0.35)'; ctx.lineWidth = 2; path(-28); ctx.stroke(); path(28); ctx.stroke();
    let x = head + 40;
    const str = vals.map(([v, d]) => `${d}  ${X.num(v, 2)} ▼`).join('     ');
    for (let rep = 0; rep < 3 && x < 1120; rep++) {
      ctx.font = X.serifF(700, 38);
      const tw = ctx.measureText(str).width;
      for (let i = 0, xx = x; i < str.length; i++) {
        const ch = str[i], cw = ctx.measureText(ch).width;
        if (xx > -30 && xx < 1110) { const yy = y0 + Math.sin(xx / 70 + age * 2) * 12 + 13; X.text(ctx, ch, xx, yy, { font: 'serif', size: 38, color: ch === '▼' ? C.red : C.ink, align: 'left' }); }
        xx += cw;
      }
      x += tw + 80;
    }
    ctx.restore();
  };
  // 돈더미가 쪼그라듦: 다발 9개 피라미드 → 70% 크기 + '통화량 -30% 가까이'
  X.D.crash1929_money = (ctx, it, k, age) => {
    const e = M.ease.inOutCubic(M.seg(age, 0.2, 1.4)), sc = M.lerp(it.k0 || 1, it.k1 || 0.7, e);
    ctx.save(); ctx.scale(sc, sc);
    const rows = [[-1.5, -0.5, 0.5, 1.5], [-1, 0, 1], [-0.5, 0.5]];
    rows.forEach((r, ri) => r.forEach((c, ci) => { if (M.seg(age, ri * 0.08 + ci * 0.04, ri * 0.08 + ci * 0.04 + 0.2) > 0) X.I.bundle(ctx, c * 120, 40 - ri * 70, 0.42, { n: 4, label: '$' }); }));
    ctx.restore();
    X.text(ctx, '돈의 양', 0, -150 * sc - 10, { font: 'hand', size: 44, color: C.ink, alpha: M.seg(age, 0.1, 0.4) });
    if (e > 0.3) X.slap(ctx, 150, 140, M.seg(age, 0.9, 1.15), () => X.text(ctx, '-30% 가까이', 0, 0, { font: 'serif', size: 54, color: C.red, stroke: '#fbf8f1' }), { seed: 8, from: 1.8 });
  };
})();
(() => {
  const X = M.PAPER, C = X.C;
  // 은행 20개가 툭툭 붙고 → hl 순간부터 빨간 X 가 차례로 (1930~33 은행 약 9,000곳 영업 정지)
  X.SELF.crash1929_banks = 1.0;
  X.D.crash1929_banks = (ctx, it, k, age, info) => {
    const cols = it.cols || 5, rows = it.rows || 4, gap = it.gap || 110, n = cols * rows;
    const ca = it.hl != null ? info.at(it.hl) : 0.9;
    for (let i = 0; i < n; i++) {
      const c = i % cols, r = Math.floor(i / cols), x = (c - (cols - 1) / 2) * gap, y = (r - (rows - 1) / 2) * gap * 0.95;
      const kk = M.seg(age, i * 0.03, i * 0.03 + 0.2);
      if (kk <= 0) continue;
      const shut = M.seg(age, ca + i * 0.04, ca + i * 0.04 + 0.12);
      ctx.save(); ctx.globalAlpha *= 1 - 0.35 * shut;
      X.slap(ctx, x, y, kk, () => X.I.bank(ctx, 0, 0, 0.34, {}), { from: 1.5, seed: 40 + i, amp: 0.3 });
      ctx.restore();
      if (shut > 0) {
        const e = M.ease.outBack(shut), d = 30 * e;
        ctx.save(); ctx.strokeStyle = C.red; ctx.lineWidth = 7; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(x - d, y - d); ctx.lineTo(x + d, y + d); ctx.moveTo(x + d, y - d); ctx.lineTo(x - d, y + d); ctx.stroke(); ctx.restore();
      }
    }
  };
})();
