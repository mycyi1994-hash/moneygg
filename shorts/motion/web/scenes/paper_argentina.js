// scenes/paper_argentina.js — 종이 콜라주 롱폼 '아르헨티나' 편 그림
// 조각 종류: arg_years (해마다 한 칸 — 뒷걸음질한 해는 빨간 칸, 하나씩 채워짐) ·
//           arg_zeros (1 뒤에 0 열세 개 — 화폐를 바꿀 때마다 0 묶음에 빨간 줄이 그어지며 지워짐)
'use strict';
(() => {
  const X = M.PAPER, C = X.C;

  // 해마다 한 칸: it.years [[연도, 줄었나(1/0)]…] · it.cols · it.cw/ch 칸 크기 · it.dur 다 채우는 시간 · 빨간 칸 수가 오른쪽 위에서 촤라락
  X.D.arg_years = (ctx, it, k, age, info) => {
    const ys = it.years || [], cols = it.cols || 12, cw = it.cw || 96, ch = it.ch || 62, gap = 8;
    const rows = Math.ceil(ys.length / cols), W = cols * (cw + gap) - gap, H = rows * (ch + gap) - gap;
    const dur = it.dur || 2.4, shown = Math.min(ys.length, Math.floor(ys.length * M.clamp(age / dur)) + (age > 0 ? 1 : 0));
    let red = 0;
    for (let i = 0; i < shown; i++) {
      const [yr, down] = ys[i], x = -W / 2 + (i % cols) * (cw + gap), y = -H / 2 + Math.floor(i / cols) * (ch + gap);
      const a = M.clamp((age - i * dur / ys.length) / 0.18);
      ctx.save(); ctx.globalAlpha *= a;
      ctx.fillStyle = down ? 'rgba(224,56,60,0.85)' : 'rgba(35,54,94,0.10)';
      ctx.fillRect(x, y, cw, ch); X.ink(ctx, { width: 2.5, color: down ? '#9e1f22' : 'rgba(35,54,94,0.45)' }); ctx.strokeRect(x, y, cw, ch);
      X.text(ctx, String(yr), x + cw / 2, y + ch * 0.68, { font: 'serif', size: it.ts || 30, color: down ? '#ffffff' : C.ink });
      ctx.restore();
      if (down) red++;
    }
    if (it.label) X.text(ctx, it.label, -W / 2, -H / 2 - 34, { font: 'hand', size: 44, color: C.ink, align: 'left' });
    if (it.count !== false) X.text(ctx, `${red}`, W / 2, -H / 2 - 30, { font: 'serif', size: 64, color: C.red, align: 'right' });
  };
  X.SELF.arg_years = 2.4;

  // 1 뒤에 0 열세 개: it.groups [[0 개수, 연도 글, 시각(cue|초)]…] — 그 시각에 그 묶음에 빨간 줄 + 연도 꼬리표
  X.D.arg_zeros = (ctx, it, k, age, info) => {
    const size = it.size || 120, groups = it.groups || [[13, '', 0]];
    const n = groups.reduce((a, g) => a + g[0], 0), dw = size * 0.62, W = dw * (n + 1);
    let x = -W / 2;
    X.text(ctx, '1', x + dw / 2, size * 0.35, { font: 'serif', size, color: C.ink });
    x += dw;
    groups.forEach(([cnt, lab, tm], gi) => {
      const ga = age - info.at(tm), gk = M.clamp(ga / 0.45), x0 = x;
      for (let j = 0; j < cnt; j++) {
        X.text(ctx, '0', x + dw / 2, size * 0.35, { font: 'serif', size, color: gk >= 1 ? 'rgba(35,54,94,0.35)' : C.ink });
        x += dw;
      }
      if (ga > 0) {
        ctx.save(); X.ink(ctx, { color: C.red, width: size * 0.09 });
        ctx.beginPath(); ctx.moveTo(x0 + 6, -size * 0.02); ctx.lineTo(x0 + 6 + (x - x0 - 12) * M.ease.outCubic(gk), -size * 0.02 - 6); ctx.stroke(); ctx.restore();
        if (lab) X.slap(ctx, (x0 + x) / 2, gi % 2 ? size * 1.05 : -size * 0.85, M.clamp((ga - 0.2) / 0.25),
          () => X.text(ctx, lab, 0, 0, { font: 'hand', size: it.ls || 46, color: C.red, stroke: 'rgba(251,248,241,0.92)' }), { seed: 40 + gi, from: 1.6 });
      }
    });
  };
  X.SELF.arg_zeros = 0.4;
})();
