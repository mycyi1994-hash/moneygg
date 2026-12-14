// scenes/paper_ltcm.js — 종이 콜라주 'LTCM 노벨상 펀드 (옛 신문)' 편에만 쓰는 장면 (M.PAPER.V 에 'ltcm_' 로 시작하는 이름으로 등록)
// 공통 조각은 scenes/paper_kinds.js 의 items (photo·card·clip·text·num·stamp·chart·map …) 로 먼저 짜고, 거기 없는 연출만 여기에.
// X.I.ltcm_portrait — 사진이 없는 인물을 스케치로 (폴라로이드 틀 + 정장·넥타이 + 손글씨 이름)
// X.I.ltcm_door — 문이 열린 펀드 건물 (투자자가 나가는 장면)
// V.ltcm_offer — 버핏 쪽 인수 제안서 + 벽시계 (11시 30분 → 12시 30분 '만료'), items 위에 시계를 얹음
'use strict';
(() => {
  const X = M.PAPER, C = X.C, V = X.V;
  const seg = M.seg;

  X.I.ltcm_portrait = (ctx, x = 0, y = 0, s = 1, o = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    X.shadowed(ctx, () => { ctx.fillStyle = '#fbf8f1'; ctx.fillRect(-150, -190, 300, 380); }, { blur: 16 });
    ctx.fillStyle = o.bg || '#c9d2da'; ctx.fillRect(-130, -170, 260, 270);
    ctx.save(); ctx.beginPath(); ctx.rect(-130, -170, 260, 270); ctx.clip();
    X.ink(ctx, { width: 5 });
    ctx.fillStyle = o.suit || '#3b4a6b';                                           // 정장
    ctx.beginPath(); ctx.moveTo(-120, 110); ctx.quadraticCurveTo(-118, 10, -40, -6); ctx.lineTo(40, -6); ctx.quadraticCurveTo(118, 10, 120, 110); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#f6f1e6'; ctx.beginPath(); ctx.moveTo(-34, -6); ctx.lineTo(0, 60); ctx.lineTo(34, -6); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = o.tie || C.red; ctx.beginPath(); ctx.moveTo(-9, 0); ctx.lineTo(9, 0); ctx.lineTo(6, 44); ctx.lineTo(0, 54); ctx.lineTo(-6, 44); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#f0c6a0'; ctx.fillRect(-16, -30, 32, 30); ctx.strokeRect(-16, -30, 32, 30);    // 목
    ctx.beginPath(); ctx.ellipse(0, -72, 44, 52, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();        // 얼굴
    ctx.fillStyle = o.hair || '#5a4a3a'; ctx.beginPath(); ctx.ellipse(0, -104, 46, 24, 0, Math.PI, 0); ctx.fill();
    ctx.fillStyle = C.ink; [-16, 16].forEach((ex) => { ctx.beginPath(); ctx.arc(ex, -74, 4.5, 0, Math.PI * 2); ctx.fill(); });
    ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, -56, 12, 0.25, Math.PI - 0.25); ctx.stroke();
    if (o.glasses) { ctx.lineWidth = 3; [-16, 16].forEach((ex) => { ctx.beginPath(); ctx.arc(ex, -74, 12, 0, Math.PI * 2); ctx.stroke(); }); ctx.beginPath(); ctx.moveTo(-4, -74); ctx.lineTo(4, -74); ctx.stroke(); }
    ctx.restore();
    X.tape(ctx, 0, -188, 130, 0.05);
    if (o.label) X.text(ctx, o.label, 0, 160, { font: 'hand', size: o.size || 44, color: C.ink, maxW: 270 });
    ctx.restore();
  };

  X.I.ltcm_door = (ctx, x = 0, y = 0, s = 1, o = {}) => {        // 문이 열린 펀드 사무실 (가운데 = 문 아래 가운데)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); X.ink(ctx, { width: 5 });
    ctx.fillStyle = 'rgba(246,241,230,0.95)'; ctx.fillRect(-150, -330, 300, 330); ctx.strokeRect(-150, -330, 300, 330);
    X.text(ctx, o.label || 'LTCM', 0, -268, { font: 'serif', size: 56, color: C.ink, maxW: 260 });
    ctx.fillStyle = '#2a2a2e'; ctx.fillRect(-60, -200, 120, 200);                               // 열린 문 안쪽 (어둠)
    ctx.fillStyle = '#8a5a35'; ctx.beginPath(); ctx.moveTo(-60, -200); ctx.lineTo(-108, -186); ctx.lineTo(-108, 12); ctx.lineTo(-60, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#e3b44a'; ctx.beginPath(); ctx.arc(-96, -96, 6, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  };

  // 인수 제안서 장면: items(편지·글·도장) 위에 벽시계. 0단계 11:30 부터 천천히 → 1단계 'spin' 낱말에 12:30 까지 휙
  V.ltcm_offer = (ctx, v, gage, t, b) => {
    V.items(ctx, v, gage, t, b);
    const age = t - b.t0, at = v.at || {};
    let min = 690 + Math.min(1, age / 6) * 2;
    if (v.phase === 1) min = M.lerp(692, 750, M.ease.inOutCubic(seg(age, at.spin != null ? at.spin : 0.5, (at.spin != null ? at.spin : 0.5) + 1.3)));
    const cx = v.cx || 800, cy = v.cy || 640;
    X.slap(ctx, cx, cy, v.phase === 1 ? 1 : seg(age, 0.15, 0.45), () => {
      X.I.clock(ctx, 0, 0, 1.25, { t: min });
      const late = v.phase === 1 && min >= 749;
      X.text(ctx, late ? '12:30' : '11:30', 0, 150, { font: 'serif', size: 50, color: late ? C.red : C.ink });
    }, { seed: 71, amp: 0.4 });
  };
})();
