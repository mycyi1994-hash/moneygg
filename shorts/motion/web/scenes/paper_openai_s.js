// scenes/paper_openai_s.js — only-AI 1편 홍보 쇼츠(세로) 전용 그림
// X.I 아이콘: oa_s_tower(원자로 냉각탑 + 김)
// 조각 종류: oa_s_law(로그 눈금 직선: 축·직선 → 작은 모델 점들 → 점선 연장 끝 큰 별 'GPT-4')
'use strict';
(() => {
  const X = M.PAPER, C = X.C, I = X.I, PI2 = Math.PI * 2;
  const def = (name, fn) => {
    I[name] = (ctx, x = 0, y = 0, s = 1, o = {}) => {
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { color: o.color || C.ink, width: o.width || 5 }); fn(ctx, o); ctx.restore();
    };
  };
  const RED = '#8a373a', NAVY = '#284161', GRAY = '#7b7466';
  const at = (info, v, d = 0) => (v == null ? d : info.at(v));
  const eo = M.ease.outCubic;

  // ---------------------------------------------------------------- 냉각탑 (원자로) + 위로 피어오르는 김
  def('oa_s_tower', (c, o) => {
    c.fillStyle = o.fill || '#e9e3d6';
    c.beginPath(); c.moveTo(-70, -90); c.quadraticCurveTo(-40, 0, -95, 100); c.lineTo(95, 100); c.quadraticCurveTo(40, 0, 70, -90); c.closePath(); c.fill(); c.stroke();
    c.beginPath(); c.ellipse(0, -90, 70, 14, 0, 0, PI2); c.fillStyle = '#cfc6b4'; c.fill(); c.stroke();
    c.strokeStyle = 'rgba(35,54,94,0.35)'; c.lineWidth = 3;
    [-40, 10, 55].forEach((y) => { c.beginPath(); c.moveTo(-60 - (y > 20 ? 14 : 0), y); c.lineTo(60 + (y > 20 ? 14 : 0), y); c.stroke(); });
    const t = X.S.t || 0;
    c.fillStyle = 'rgba(255,255,255,0.85)'; c.strokeStyle = 'rgba(123,116,102,0.6)'; c.lineWidth = 3;
    for (let i = 0; i < 4; i++) {
      const ph = (t * 0.35 + i / 4) % 1, r = 26 + ph * 40;
      c.globalAlpha = 1 - ph; c.beginPath(); c.arc(Math.sin(i * 2.1 + t) * 14, -110 - ph * 150, r, 0, PI2); c.fill(); c.stroke();
    }
    c.globalAlpha = 1;
  });

  // ---------------------------------------------------------------- 스케일링 법칙 직선 (로그·로그 눈금)
  // it.w·it.h 틀 · it.axes 축 그림 · it.line 직선 그리기 시작(cue|초) · it.dots 작은 모델 점(cue|초) · it.star GPT-4 별(cue|초)
  // it.xl 아래 글 · it.yl 위 글 · it.dl 점 설명 · it.sl 별 이름
  X.D.oa_s_law = (ctx, it, k, age, info) => {
    const w = it.w || 820, h = it.h || 480, x0 = -w / 2, y0 = -h / 2;
    const ink = info.dark ? C.chalk : C.ink;
    const P0 = [x0 + 60, y0 + 60], P1 = [x0 + w - 70, y0 + h - 70];
    const pt = (u) => [P0[0] + (P1[0] - P0[0]) * u, P0[1] + (P1[1] - P0[1]) * u];
    if (it.axes) {
      const e = eo(Math.min(1, age / 0.5));
      ctx.save(); X.ink(ctx, { color: ink, width: 5 });
      ctx.beginPath(); ctx.moveTo(x0, y0 - 10 + (1 - e) * h); ctx.lineTo(x0, y0 + h); ctx.lineTo(x0 + w * e, y0 + h); ctx.stroke(); ctx.restore();
      if (it.yl) X.text(ctx, it.yl, x0 + 10, y0 - 34, { font: 'hand', size: it.ls || 44, color: info.dark ? C.chalk : GRAY, align: 'left', alpha: e });
      if (it.xl) X.text(ctx, it.xl, 0, y0 + h + 60, { font: 'hand', size: it.ls || 44, color: info.dark ? C.chalk : GRAY, alpha: e, maxW: w });
    }
    if (it.line != null) {
      const a = age - at(info, it.line, 0.4);
      if (a > 0) {
        const e = eo(Math.min(1, a / 1.4)), end = it.solid || 1, q = pt(end * e);
        ctx.save(); X.ink(ctx, { color: NAVY, width: 9 }); ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(P0[0], P0[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); ctx.restore();
      }
    }
    if (it.dots != null) {
      const a = age - at(info, it.dots, 0.3), us = [0.06, 0.13, 0.2, 0.27, 0.34, 0.41], jit = [10, -8, 6, -12, 7, -5];
      us.forEach((u, i) => {
        const e = M.clamp((a - i * 0.12) / 0.25); if (e <= 0) return;
        const [x, y] = pt(u);
        ctx.save(); ctx.fillStyle = NAVY; ctx.strokeStyle = '#fbf8f1'; ctx.lineWidth = 4;
        ctx.beginPath(); ctx.arc(x + jit[i] * 0.6, y + jit[i], 15 * M.ease.outBack(e), 0, PI2); ctx.fill(); ctx.stroke(); ctx.restore();
      });
      if (it.dl && a > 0.6) { const [x, y] = pt(0.15); X.text(ctx, it.dl, x, y + 150, { font: 'hand', size: 46, color: NAVY, align: 'left', alpha: M.clamp((a - 0.6) / 0.3) }); }
      const ea = M.clamp((a - 0.9) / 1.0);                           // 점들이 그린 선을 점선으로 이어 감
      if (ea > 0) {
        const s = pt(0.41), q = pt(0.41 + (0.92 - 0.41) * eo(ea));
        ctx.save(); ctx.setLineDash([18, 14]); X.ink(ctx, { color: RED, width: 6 });
        ctx.beginPath(); ctx.moveTo(s[0], s[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); ctx.restore();
      }
    }
    if (it.star != null) {
      const a = age - at(info, it.star, 1.5); if (a <= 0) return;
      const [x, y] = pt(0.92), e = M.ease.outBack(M.clamp(a / 0.3)), r = 46 * e;
      ctx.save(); ctx.translate(x, y); ctx.rotate(-0.1 + 0.1 * e);
      ctx.beginPath();
      for (let i = 0; i < 10; i++) { const rr = i % 2 ? r * 0.45 : r, th = -Math.PI / 2 + i * Math.PI / 5; ctx.lineTo(Math.cos(th) * rr, Math.sin(th) * rr); }
      ctx.closePath(); ctx.fillStyle = '#e0383c'; ctx.fill(); ctx.strokeStyle = '#fbf8f1'; ctx.lineWidth = 5; ctx.stroke(); ctx.restore();
      if (it.sl) X.text(ctx, it.sl, x - 70, y + 45, { font: 'serif', size: 60, color: '#e0383c', alpha: M.clamp(a / 0.3), align: 'right' });
    }
  };
  X.SELF.oa_s_law = 0.5;

  // 어두운 판(noir): 제 바탕이 밝은 기술 그림(이사회 명패·달력 칸)은 낮 잉크(검정 글)로 그림 — 미색 글이 밝은 칸 위에서 사라지지 않게
  const day = (name) => (ctx, it, k, age, info) => {
    if (X.dayInk) X.dayInk(true);
    try { (X.D[name] || (() => {}))(ctx, it, k, age, info); } finally { if (X.dayInk) X.dayInk(false); }
  };
  X.D.oa_s_dayboard = day('oa_c_board'); X.SELF.oa_s_dayboard = 0.6;
  X.D.oa_s_daycal = day('oa_c_cal'); X.SELF.oa_s_daycal = 1.0;
})();
