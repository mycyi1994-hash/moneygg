// scenes/paper_openai_c.js — 오픈AI 편 화면 담당 C (4장 정점·닷새·영리 전환)
// oa_c_pie  : 지분 원그래프 — it.slices [[이름, 값(%), 색, 시각]…] · it.r · 조각 안 큰 퍼센트 + 오른쪽 범례(이름 + 값)
// oa_c_court: 법정 선 그림(지금은 안 씀 — 2차 평가 뒤 실제 소장 + 배심원 실루엣으로 바꿈) — 판사석 · 배심원석 의자 it.n 개(it.fillT 에 차례로 채워짐, it.boxT 에 배심원석이 노랗게) ·
//             증인석(it.witness 이름표, it.witT)
// oa_c_board: 긴 탁자 이사회 — 위·아래 두 줄 의자 + 명패(44px), 자리마다 빨강 강조 시각 (사람 아바타 없음)
// oa_c_cal  : 닷새 달력 — 한국 달력 색(일요일 빨강·토요일 파랑·평일 검정), 강조할 날은 노란 칸 (it.days [[월, 일, 요일, 시각, 강조 시각]…])
'use strict';
(() => {
  const X = M.PAPER, C = X.C, PI2 = Math.PI * 2;
  const at = (info, v, d = 0) => (v == null ? d : info.at(v));
  const on = (info, age, v) => v === true || ((typeof v === 'string' || typeof v === 'number') && age >= at(info, v, 0));
  const NAVY = '#284161', RED = '#8a373a', GRAY = '#7b7466', PAPER = '#fbf8f1', YEL = '#f6e27c';

  X.D.oa_c_pie = (ctx, it, k, age, info) => {
    const r = it.r || 250, sl = it.slices || [];
    let a0 = -Math.PI / 2;
    ctx.save(); ctx.fillStyle = '#ece6d8'; ctx.beginPath(); ctx.arc(0, 0, r, 0, PI2); ctx.fill(); ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.stroke(); ctx.restore();
    sl.forEach(([lab, v, col, tm], i) => {
      const a = age - at(info, tm, i * 0.5);
      const span = (v / 100) * PI2, e = M.clamp(a / 0.6);
      if (e > 0) {
        ctx.save(); ctx.fillStyle = col || NAVY; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r, a0, a0 + span * M.ease.outCubic(e)); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.stroke(); ctx.restore();
      }
      if (e >= 1) {
        const mid = a0 + span / 2, dark = (col || NAVY) !== '#cfc6b4';                      // 조각 안 큰 퍼센트
        X.slap(ctx, Math.cos(mid) * r * 0.58, Math.sin(mid) * r * 0.58, M.clamp((a - 0.6) / 0.25),
          () => X.text(ctx, `${v}%`, 0, 24, { font: 'serif', size: 66, color: dark ? '#ffffff' : C.ink }), { seed: 70 + i });
        const ly = -r * 0.45 + i * 130;
        ctx.fillStyle = col || NAVY; ctx.fillRect(r + 70, ly - 34, 46, 46); ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.strokeRect(r + 70, ly - 34, 46, 46);
        X.text(ctx, lab, r + 136, ly, { font: 'serif', size: 50, color: C.ink, align: 'left' });
        X.text(ctx, `약 ${v}%`, r + 136, ly + 58, { font: 'serif', size: 54, color: RED, align: 'left' });
      }
      a0 += span;
    });
  };
  X.SELF.oa_c_pie = 0.6;

  X.D.oa_c_court = (ctx, it, k, age, info) => {
    const n = it.n || 9, ft = at(info, it.fillT, 0.6), box = it.boxT != null && age >= at(info, it.boxT, 0);
    ctx.save(); X.ink(ctx, { width: 6 });
    ctx.fillStyle = '#e4d6b8'; ctx.fillRect(-300, -300, 600, 110); ctx.strokeRect(-300, -300, 600, 110);             // 판사석
    ctx.fillRect(-120, -360, 240, 60); ctx.strokeRect(-120, -360, 240, 60);
    X.text(ctx, '판사석', 0, -228, { font: 'sans', size: 46, weight: 700, color: '#5d574c' });
    ctx.fillStyle = box ? YEL : '#efe6d2'; ctx.fillRect(330, -150, 420, 330); ctx.strokeRect(330, -150, 420, 330);   // 배심원석
    X.text(ctx, '배심원', 540, 232, { font: 'sans', size: 46, weight: 700, color: '#5d574c' });
    for (let i = 0; i < n; i++) {
      const cx = 400 + (i % 3) * 140, cy = -90 + Math.floor(i / 3) * 100, filled = age >= ft + i * 0.12;
      ctx.fillStyle = filled ? NAVY : PAPER; ctx.beginPath(); ctx.arc(cx, cy, 30, 0, PI2); ctx.fill(); ctx.stroke();
    }
    ctx.fillStyle = '#efe6d2'; ctx.fillRect(-700, -40, 300, 200); ctx.strokeRect(-700, -40, 300, 200);             // 증인석
    X.text(ctx, '증인석', -550, 212, { font: 'sans', size: 46, weight: 700, color: '#5d574c' });
    if (it.witness && age >= at(info, it.witT, 0.4)) {
      X.I.person(ctx, -550, -60, 0.55, { fill: 'rgba(40,65,97,0.25)' });
      X.text(ctx, it.witness, -550, -150, { font: 'serif', size: 46, color: C.ink });
    }
    ctx.restore();
  };
  X.SELF.oa_c_court = 0.6;

  // 긴 탁자 이사회: 위 줄 it.top 명(기본 절반 올림) · 아래 줄 나머지. seats [[이름, 시각, 빨강(true·false 또는 그 시각)]…]
  // it.w 탁자 너비 · it.h 탁자 높이 · it.center 탁자 위 글 · it.ns 이름 크기. 자리 = 나무 의자 + 종이 명패 (원형 oa_board 는 여섯 자리에서 이름이 겹침)
  X.D.oa_c_board = (ctx, it, k, age, info) => {
    const seats = it.seats || [], n = seats.length, tw = it.w || 1000, th = it.h || 110;
    const top = it.top == null ? Math.ceil(n / 2) : it.top, bot = n - top;
    ctx.save(); ctx.fillStyle = '#9c7650'; ctx.beginPath(); ctx.roundRect(-tw / 2, -th / 2, tw, th, 24); ctx.fill();
    ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.stroke();
    ctx.strokeStyle = 'rgba(255,240,215,0.25)'; ctx.lineWidth = 3;                                  // 나뭇결
    [-0.2, 0.15].forEach((f) => { ctx.beginPath(); ctx.moveTo(-tw / 2 + 30, th * f); ctx.bezierCurveTo(-tw / 6, th * f - 10, tw / 6, th * f + 10, tw / 2 - 30, th * f); ctx.stroke(); });
    ctx.restore();
    if (it.center) X.text(ctx, it.center, 0, 18, { font: 'serif', size: it.cs || 50, color: '#fff7e6', maxW: tw - 60 });
    seats.forEach(([name, tm, hot], i) => {
      const a = age - at(info, tm, i * 0.15); if (a < 0) return;
      const row = i < top ? 0 : 1, j = row ? i - top : i, m = row ? bot : top, gap = tw / Math.max(1, m);
      const co = it.co || 62, x = (j - (m - 1) / 2) * gap, y = row ? th / 2 + co : -th / 2 - co, hl = on(info, age, hot);
      X.slap(ctx, x, y, M.clamp(a / 0.25), () => {
        ctx.save(); ctx.scale(1.3, 1.3); ctx.lineWidth = 4.5; ctx.strokeStyle = hl ? RED : C.ink; ctx.fillStyle = hl ? '#e7a79e' : '#c9a57a';
        ctx.beginPath(); ctx.roundRect(-34, -42, 68, 58, 12); ctx.fill(); ctx.stroke();                 // 등받이
        ctx.beginPath(); ctx.roundRect(-42, 14, 84, 16, 6); ctx.fill(); ctx.stroke();                   // 앉는 판
        ctx.beginPath(); ctx.moveTo(-32, 30); ctx.lineTo(-32, 44); ctx.moveTo(32, 30); ctx.lineTo(32, 44); ctx.stroke();
        ctx.restore();
        if (!name) return;
        const ny = row ? (it.po || 98) : -(it.po || 98) + 6, size = it.ns || 48;
        ctx.save(); ctx.font = X.sansF(700, size); const w = Math.min(gap - 20, ctx.measureText(name).width + 34); ctx.restore();
        X.shadowed(ctx, () => { ctx.fillStyle = hl ? '#f6e27c' : PAPER; ctx.fillRect(-w / 2, ny - size * 0.78, w, size * 1.32); }, { blur: 8, lift: 3 });
        ctx.save(); ctx.strokeStyle = hl ? RED : 'rgba(27,27,31,0.55)'; ctx.lineWidth = hl ? 4 : 2; ctx.strokeRect(-w / 2, ny - size * 0.78, w, size * 1.32); ctx.restore();
        X.text(ctx, name, 0, ny + size * 0.2, { font: 'sans', size, color: hl ? RED : C.ink, maxW: w - 20 });
      }, { seed: 100 + i });
    });
  };
  X.SELF.oa_c_board = 0.6;

  // 닷새 달력: 날마다 종이가 붙고(시각), 강조 시각에 노란 칸 + 빨간 테두리. 숫자 색은 요일로 (일 빨강 · 토 파랑 · 평일 검정)
  X.D.oa_c_cal = (ctx, it, k, age, info) => {
    const days = it.days || [], cw = it.cw || 230, ch = it.ch || 190, gap = it.gap == null ? 26 : it.gap;
    const W = days.length * (cw + gap) - gap;
    days.forEach(([mon, d, wd, tm, hot], i) => {
      const a = age - at(info, tm, i * 0.18); if (a < 0) return;
      const x = -W / 2 + i * (cw + gap) + cw / 2, hl = on(info, age, hot);
      const dc = /^일/.test(wd || '') ? '#c0392b' : /^토/.test(wd || '') ? '#2457a6' : C.ink;
      X.slap(ctx, x, 0, M.clamp(a / 0.35), () => {
        X.shadowed(ctx, () => { ctx.fillStyle = hl ? YEL : PAPER; ctx.fillRect(-cw / 2, -ch / 2, cw, ch); }, { blur: 14, lift: 6 });
        ctx.fillStyle = '#3b3a3f'; ctx.fillRect(-cw / 2, -ch / 2, cw, 50);
        ctx.fillStyle = '#c9c2b2'; [-cw / 4, cw / 4].forEach((rx) => { ctx.beginPath(); ctx.arc(rx, -ch / 2, 10, 0, PI2); ctx.fill(); });
        if (!mon) return;                                                          // 빈 칸 (아직 오지 않은 날)
        X.text(ctx, mon, 0, -ch / 2 + 37, { font: 'sans', size: 30, color: '#ffffff' });
        X.text(ctx, String(d), 0, 40, { font: 'serif', size: 100, color: dc });
        X.text(ctx, wd, 0, ch / 2 - 14, { font: 'hand', size: 40, color: dc === C.ink ? GRAY : dc });
        if (hl) { ctx.save(); ctx.strokeStyle = '#c0392b'; ctx.lineWidth = 7; ctx.strokeRect(-cw / 2 + 4, -ch / 2 + 4, cw - 8, ch - 8); ctx.restore(); }
      }, { seed: 50 + i, rot: i % 2 ? 0.025 : -0.02 });
    });
  };
  X.SELF.oa_c_cal = 1.0;
})();
