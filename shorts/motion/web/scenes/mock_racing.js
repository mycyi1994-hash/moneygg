// 시안 C — 레이싱 게임: 국기 단 자동차들이 1인당 GDP 로 달리고 한국 차가 하나씩 추월 (픽셀 HUD)
'use strict';
M.scenes.mock_racing = (() => {
  const RX0 = 150, RX1 = 930, LW = (RX1 - RX0) / 4;
  const HERO_Y = 1150, S = 1100;               // 1자릿수(10배) 차이 = 1100px
  const CYAN = '#2de2ff', MAG = '#ff2bd6', YEL = '#ffd400';
  const LANES = { GHA: 0, PHL: 1, TUR: 3, MEX: 0, PRT: 3, GRC: 0, ESP: 1, SAU: 1, JPN: 3, ITA: 0 };
  let D, C;
  const usd = (v) => `$${M.fmt.comma(Math.round(v))}`;
  const laneX = (i) => RX0 + LW * i + LW / 2;

  function road(ctx, t) {
    const g = ctx.createLinearGradient(0, 0, 0, M.H);
    g.addColorStop(0, '#0b0820'); g.addColorStop(1, '#1b0f3a');
    ctx.fillStyle = g; ctx.fillRect(0, 0, M.W, M.H);
    // 바깥 네온 가로등
    for (let i = 0; i < 14; i++) {
      const y = ((i * 160 + t * 900) % (M.H + 160)) - 80;
      [70, M.W - 70].forEach((x, j) => {
        const c = j ? MAG : CYAN;
        const rg = ctx.createRadialGradient(x, y, 0, x, y, 70);
        rg.addColorStop(0, M.rgba(c, 0.55)); rg.addColorStop(1, M.rgba(c, 0));
        ctx.fillStyle = rg; ctx.fillRect(x - 70, y - 70, 140, 140);
        ctx.fillStyle = '#fff'; ctx.fillRect(x - 4, y - 4, 8, 8);
      });
    }
    // 노면
    const rg = ctx.createLinearGradient(RX0, 0, RX1, 0);
    rg.addColorStop(0, '#1d1e2b'); rg.addColorStop(0.5, '#272938'); rg.addColorStop(1, '#1d1e2b');
    ctx.fillStyle = rg; ctx.fillRect(RX0, 0, RX1 - RX0, M.H);
    // 연석 (빨강/흰색)
    for (let y = -60 + ((t * 900) % 60); y < M.H; y += 60) {
      const odd = Math.floor((y - (t * 900) % 60) / 60) % 2;
      ctx.fillStyle = odd ? '#ff3355' : '#f2f2f2';
      ctx.fillRect(RX0 - 18, y, 18, 30); ctx.fillRect(RX1, y, 18, 30);
      ctx.fillStyle = odd ? '#f2f2f2' : '#ff3355';
      ctx.fillRect(RX0 - 18, y + 30, 18, 30); ctx.fillRect(RX1, y + 30, 18, 30);
    }
    // 차선
    ctx.fillStyle = 'rgba(255,255,255,0.55)';
    for (let i = 1; i < 4; i++) {
      for (let y = -100 + ((t * 900) % 100); y < M.H; y += 100) ctx.fillRect(RX0 + LW * i - 3, y, 6, 50);
    }
    // 네온 가장자리
    ctx.save(); ctx.shadowBlur = 24;
    ctx.shadowColor = CYAN; ctx.fillStyle = CYAN; ctx.fillRect(RX0 - 22, 0, 4, M.H);
    ctx.shadowColor = MAG; ctx.fillStyle = MAG; ctx.fillRect(RX1 + 18, 0, 4, M.H);
    ctx.restore();
  }

  function car(ctx, x, y, color, flag, hero, label, a = 1) {
    if (a <= 0) return;
    const w = 96, h = 172;
    ctx.save(); ctx.globalAlpha = a;
    // 전조등 빛
    const lg = ctx.createRadialGradient(x, y - h / 2 - 60, 0, x, y - h / 2 - 60, 150);
    lg.addColorStop(0, 'rgba(255,240,180,0.35)'); lg.addColorStop(1, 'rgba(255,240,180,0)');
    ctx.fillStyle = lg; ctx.fillRect(x - 150, y - h / 2 - 210, 300, 210);
    if (hero) {
      const ag = ctx.createRadialGradient(x, y, 20, x, y, 150);
      ag.addColorStop(0, M.rgba(CYAN, 0.45)); ag.addColorStop(1, M.rgba(CYAN, 0));
      ctx.fillStyle = ag; ctx.fillRect(x - 150, y - 150, 300, 300);
    }
    // 바퀴
    ctx.fillStyle = '#0a0a0f';
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => {
      ctx.beginPath(); ctx.roundRect(x + sx * (w / 2 + 2) - 11, y + sy * h * 0.27 - 22, 22, 44, 6); ctx.fill();
    });
    // 차체
    ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 10;
    ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 30);
    const bg = ctx.createLinearGradient(x - w / 2, 0, x + w / 2, 0);
    bg.addColorStop(0, M.mixHex(color, '#000000', 0.35)); bg.addColorStop(0.5, M.mixHex(color, '#ffffff', 0.25)); bg.addColorStop(1, M.mixHex(color, '#000000', 0.35));
    ctx.fillStyle = bg; ctx.fill();
    ctx.shadowColor = 'transparent';
    if (hero) {   // 레이싱 줄무늬
      ctx.save(); ctx.clip();
      ctx.fillStyle = '#e63946'; ctx.fillRect(x - 22, y - h / 2, 14, h);
      ctx.fillStyle = '#1d4ed8'; ctx.fillRect(x + 8, y - h / 2, 14, h);
      ctx.restore();
    }
    // 앞유리 · 뒷유리
    ctx.fillStyle = 'rgba(15,20,40,0.85)';
    ctx.beginPath(); ctx.moveTo(x - 34, y - 38); ctx.lineTo(x + 34, y - 38); ctx.lineTo(x + 28, y - 62); ctx.lineTo(x - 28, y - 62); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(x - 30, y + 42); ctx.lineTo(x + 30, y + 42); ctx.lineTo(x + 26, y + 58); ctx.lineTo(x - 26, y + 58); ctx.closePath(); ctx.fill();
    // 지붕 국기
    M.flag(ctx, flag, x - 30, y - 30, 60, 45, { r: 5 });
    // 전조등/후미등
    ctx.fillStyle = '#fff6c0'; ctx.fillRect(x - 36, y - h / 2 + 4, 16, 8); ctx.fillRect(x + 20, y - h / 2 + 4, 16, 8);
    ctx.save(); ctx.shadowColor = '#ff2040'; ctx.shadowBlur = 16; ctx.fillStyle = '#ff2040';
    ctx.fillRect(x - 38, y + h / 2 - 12, 18, 8); ctx.fillRect(x + 20, y + h / 2 - 12, 18, 8);
    ctx.restore();
    ctx.restore();
    if (label) {
      M.pill(ctx, label, x, y - h / 2 - 34, { size: 22, align: 'center', bg: hero ? M.rgba(CYAN, 0.9) : 'rgba(10,8,30,0.85)', color: hero ? '#001018' : '#fff', border: hero ? null : M.rgba(color, 0.9), h: 40, padX: 12, alpha: a, weight: 800 });
    }
  }

  function hudBox(ctx, x, y, w, h, col) {
    ctx.save();
    ctx.fillStyle = 'rgba(8,6,24,0.82)'; ctx.fillRect(x, y, w, h);
    ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.shadowColor = col; ctx.shadowBlur = 14;
    ctx.strokeRect(x + 2, y + 2, w - 4, h - 4);
    ctx.restore();
  }
  const glitch = (ctx, s, x, y, size, a = 1) => {
    M.text(ctx, s, x - 5, y, { fam: 'pixel', weight: 700, size, color: MAG, align: 'center', alpha: a * 0.9 });
    M.text(ctx, s, x + 5, y, { fam: 'pixel', weight: 700, size, color: CYAN, align: 'center', alpha: a * 0.9 });
    M.text(ctx, s, x, y, { fam: 'pixel', weight: 700, size, color: '#ffffff', align: 'center', alpha: a });
  };

  function standings(k) {
    const list = [{ ...D.hero, hero: true, v: C.val(D.hero.values, k) },
      ...D.rivals.map((r) => ({ ...r, v: C.val(r.values, k) }))].filter((o) => o.v != null);
    list.sort((a, b) => b.v - a.v);
    return list;
  }

  function init(d) {
    D = d; C = M.chaseModel(d, d.timing);
    return Promise.all([M.preloadFlags(d.flags), M.preloadFlags(d.flags, '1x1')]).then(() => C.meta(true));
  }

  function frame(ctx, t) {
    const T = C.T, k = C.K(t);
    const ev = t > T.intro && t < T.end ? C.active(t, 2.4) : null;
    const [sx, sy] = ev ? M.shakeOffset(ev.age, 14, 0.5) : [0, 0];
    ctx.save(); ctx.translate(sx, sy);
    road(ctx, t);
    const kv = C.val(D.hero.values, k);
    const list = standings(k);
    const pos = list.findIndex((o) => o.hero) + 1;
    // 경쟁 차들
    D.rivals.forEach((r) => {
      const v = C.val(r.values, k);
      if (v == null) return;
      const y = HERO_Y - (Math.log10(v) - Math.log10(kv)) * S;
      if (y < -120 || y > M.H + 120) return;
      car(ctx, laneX(LANES[r.id] ?? 0), y, r.color, r.flag, false, `${r.name} ${usd(v)}`);
    });
    // 속도선 (추월 순간)
    if (ev) {
      const a = 1 - M.seg(ev.age, 0.6, 1.4);
      const r = M.rng(Math.floor(t * 30));
      ctx.fillStyle = `rgba(255,255,255,${0.35 * a})`;
      for (let i = 0; i < 26; i++) ctx.fillRect(RX0 + r() * (RX1 - RX0), r() * M.H, 3, 80 + r() * 160);
    }
    car(ctx, laneX(2), HERO_Y, '#f5f7ff', 'kr', true, `한국 ${usd(kv)}`);
    M.text(ctx, '▲ YOU', laneX(2), HERO_Y + 132, { fam: 'pixel', weight: 700, size: 28, color: CYAN, align: 'center' });
    ctx.restore();

    // ── HUD
    const ha = M.seg(t, 1.6, 2.0);
    if (ha > 0 && t < T.end + 0.4) {
      ctx.save(); ctx.globalAlpha = ha;
      hudBox(ctx, 30, 40, 320, 210, YEL);
      M.text(ctx, 'POS', 60, 92, { fam: 'pixel', weight: 700, size: 30, color: YEL });
      M.text(ctx, `${pos}/${list.length}`, 56, 210, { fam: 'pixel', weight: 700, size: 104, color: '#fff', tab: true });
      hudBox(ctx, 370, 40, 340, 210, CYAN);
      M.text(ctx, 'YEAR', 400, 92, { fam: 'pixel', weight: 700, size: 30, color: CYAN });
      M.text(ctx, C.year(k), 396, 200, { fam: 'pixel', weight: 700, size: 96, color: '#fff', tab: true });
      hudBox(ctx, 730, 40, 320, 210, MAG);
      M.text(ctx, '1인당 GDP', 760, 92, { fam: 'pixel', weight: 700, size: 28, color: MAG });
      M.text(ctx, usd(kv), 758, 178, { fam: 'pixel', weight: 700, size: 54, color: '#fff', tab: true, maxW: 270 });
      M.text(ctx, `×${Math.round(kv / D.hero.values[0])} 성장`, 760, 226, { fam: 'pixel', weight: 400, size: 26, color: '#ffc2f2' });
      // 미니맵 (오른쪽)
      const mx = 1000, my0 = 380, my1 = 1340;
      ctx.fillStyle = 'rgba(8,6,24,0.75)'; ctx.fillRect(mx - 26, my0 - 20, 52, my1 - my0 + 40);
      ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = 2; ctx.strokeRect(mx - 26, my0 - 20, 52, my1 - my0 + 40);
      const mY = (v) => my1 - ((Math.log10(v) - 2) / 2.8) * (my1 - my0);
      list.forEach((o) => {
        ctx.beginPath(); ctx.arc(mx, mY(o.v), o.hero ? 11 : 7, 0, Math.PI * 2);
        ctx.fillStyle = o.hero ? CYAN : o.color; ctx.fill();
      });
      // 진행 막대 (출발 → 결승)
      const bx0 = 170, bx1 = 910, by = 1500;
      ctx.fillStyle = 'rgba(255,255,255,0.15)'; ctx.fillRect(bx0, by - 6, bx1 - bx0, 12);
      ctx.fillStyle = CYAN; ctx.fillRect(bx0, by - 6, (bx1 - bx0) * (k / C.n), 12);
      for (let i = 0; i < 4; i++) for (let j = 0; j < 2; j++) { ctx.fillStyle = (i + j) % 2 ? '#000' : '#fff'; ctx.fillRect(bx1 + 6 + i * 9, by - 9 + j * 9, 9, 9); }
      M.text(ctx, String(D.stats.y0), bx0, by + 44, { fam: 'pixel', weight: 700, size: 24, color: '#c9c3ff' });
      M.text(ctx, String(D.stats.y1), bx1, by + 44, { fam: 'pixel', weight: 700, size: 24, color: '#c9c3ff', align: 'right' });
      ctx.restore();
    }
    // ── 추월 연출
    if (ev) {
      const a = M.seg(ev.age, 0, 0.15) * (1 - M.seg(ev.age, 2.0, 2.4));
      const pop = 1 + 0.4 * (1 - M.ease.outBack(M.seg(ev.age, 0, 0.35)));
      ctx.save(); ctx.translate(M.W / 2, 520); ctx.scale(pop, pop);
      glitch(ctx, 'OVERTAKE!', 0, 0, 118, a);
      ctx.restore();
      M.text(ctx, '+1 POS', M.W / 2, 610, { fam: 'pixel', weight: 700, size: 52, color: YEL, align: 'center', alpha: a });
      hudBox(ctx, 170, 650, 740, 120, MAG);
      ctx.save(); ctx.globalAlpha = a;
      M.flag(ctx, ev.flag, 200, 676, 88, 66, { r: 6 });
      M.text(ctx, `${ev.name} 추월!`, 310, 722, { fam: 'pixel', weight: 700, size: 48, color: '#fff' });
      M.text(ctx, `${ev.passYear}`, 880, 722, { fam: 'pixel', weight: 700, size: 40, color: YEL, align: 'right' });
      ctx.restore();
      M.flash(ctx, ev.age, 0.3, '255,255,255');
    }
    // ── 훅: 출발 대기
    const hookA = 1 - M.seg(t, 1.5, 1.9);
    if (hookA > 0) {
      ctx.save(); ctx.globalAlpha = hookA;
      ctx.fillStyle = 'rgba(5,3,18,0.55)'; ctx.fillRect(0, 0, M.W, M.H);
      // 신호등
      hudBox(ctx, M.W / 2 - 230, 150, 460, 150, '#ff3355');
      [0, 1, 2].forEach((i) => {
        const on = t > 0.2 + i * 0.3;
        ctx.beginPath(); ctx.arc(M.W / 2 - 140 + i * 140, 225, 46, 0, Math.PI * 2);
        ctx.fillStyle = on ? '#ff2a40' : '#3a1020'; ctx.shadowColor = on ? '#ff2a40' : 'transparent'; ctx.shadowBlur = on ? 40 : 0; ctx.fill();
        ctx.shadowBlur = 0;
      });
      glitch(ctx, 'READY?', M.W / 2, 470, 130, 0.6 + 0.4 * Math.abs(Math.sin(t * 6)));
      M.text(ctx, '1960년 출발선', M.W / 2, 600, { fam: 'pixel', weight: 700, size: 52, color: CYAN, align: 'center' });
      M.text(ctx, '한국, 11대 중 꼴찌 출발', M.W / 2, 690, { fam: 'pixel', weight: 700, size: 60, color: YEL, align: 'center' });
      M.text(ctx, '가나·필리핀보다 느린 차', M.W / 2, 770, { fam: 'pixel', weight: 400, size: 38, color: '#e6e1ff', align: 'center' });
      ctx.restore();
    }
    // ── 엔딩: 결승 순위표
    if (t >= T.end + 0.3) {
      const a = M.seg(t, T.end + 0.3, T.end + 0.8);
      ctx.save(); ctx.globalAlpha = a;
      ctx.fillStyle = 'rgba(5,3,18,0.86)'; ctx.fillRect(0, 0, M.W, M.H);
      for (let i = 0; i < 27; i++) for (let j = 0; j < 2; j++) { ctx.fillStyle = (i + j) % 2 ? '#000' : '#fff'; ctx.fillRect(i * 40, 120 + j * 40, 40, 40); }
      glitch(ctx, 'FINISH!', M.W / 2, 340, 130, a);
      M.text(ctx, `${D.stats.y1} 최종 순위 · 1인당 GDP`, M.W / 2, 420, { fam: 'pixel', weight: 700, size: 36, color: CYAN, align: 'center' });
      const fin = standings(C.n);
      fin.forEach((o, i) => {
        const y = 480 + i * 74, ra = M.seg(t, T.end + 0.6 + i * 0.08, T.end + 0.8 + i * 0.08);
        ctx.save(); ctx.globalAlpha *= ra;
        if (o.hero) { ctx.fillStyle = M.rgba(CYAN, 0.25 + 0.15 * Math.sin(t * 8)); ctx.fillRect(110, y - 8, 860, 66); ctx.strokeStyle = CYAN; ctx.lineWidth = 3; ctx.strokeRect(110, y - 8, 860, 66); }
        M.text(ctx, `${i + 1}`, 160, y + 42, { fam: 'pixel', weight: 700, size: 40, color: i < 3 ? YEL : '#fff', align: 'center' });
        M.flag(ctx, o.flag, 210, y + 4, 60, 45, { r: 4 });
        M.text(ctx, o.hero ? '한국 (YOU)' : o.name, 292, y + 42, { fam: 'pixel', weight: 700, size: 38, color: o.hero ? CYAN : '#fff' });
        M.text(ctx, usd(o.v), 950, y + 42, { fam: 'pixel', weight: 700, size: 36, color: '#e6e1ff', align: 'right', tab: true });
        ctx.restore();
      });
      const na = M.seg(t, T.end + 1.8, T.end + 2.2);
      hudBox(ctx, 110, 1320, 860, 110, YEL);
      M.text(ctx, '▶ NEXT STAGE: 일본 추월까지 2%', M.W / 2, 1392, { fam: 'pixel', weight: 700, size: 40, color: YEL, align: 'center', alpha: na });
      const ca = M.seg(t, T.end + 2.4, T.end + 2.8);
      ctx.save(); ctx.globalAlpha = ca;
      ctx.fillStyle = MAG; ctx.shadowColor = MAG; ctx.shadowBlur = 30; ctx.fillRect(250, 1470, 580, 96);
      ctx.restore();
      M.text(ctx, '구독 = 부스터 🔥', M.W / 2, 1534, { fam: 'pixel', weight: 700, size: 44, color: '#fff', align: 'center', alpha: ca });
      ctx.restore();
    }
  }
  return { init, frame };
})();
