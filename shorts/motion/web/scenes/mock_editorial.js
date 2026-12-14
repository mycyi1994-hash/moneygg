// 시안 A — 에디토리얼: 신문·경제 매거진 인포그래픽 (종이 질감 · 명조 제목 · 빨간 도장)
'use strict';
M.scenes.mock_editorial = (() => {
  const INK = '#171512', RED = '#c8102e', GRAY = '#8b8478', RULE = '#cbbda6', PAPER = '#f3ede1';
  const L = 70, R = 1010;                          // 좌우 여백
  const X0 = 170, X1 = 880, Y0 = 760, Y1 = 1300;   // 그래프
  let D, C;

  const lx = (k) => X0 + ((X1 - X0) * k) / C.n;
  const ly = (v) => Y1 - ((Math.log10(v) - 2) / 3) * (Y1 - Y0);   // $100 ~ $100,000 로그축
  const usd = (v) => `$${M.fmt.comma(Math.round(v))}`;

  function paper(ctx) {
    const img = M.cached('ed-paper', M.W, M.H, (c) => {
      c.fillStyle = PAPER; c.fillRect(0, 0, M.W, M.H);
      const g = c.createRadialGradient(M.W / 2, M.H * 0.45, 200, M.W / 2, M.H / 2, M.H * 0.8);
      g.addColorStop(0, 'rgba(255,252,244,0.7)'); g.addColorStop(1, 'rgba(160,135,100,0.28)');
      c.fillStyle = g; c.fillRect(0, 0, M.W, M.H);
      const im = c.getImageData(0, 0, M.W, M.H), r = M.rng(21);
      for (let i = 0; i < im.data.length; i += 4) {
        const n = (r() - 0.5) * 16;
        im.data[i] += n; im.data[i + 1] += n; im.data[i + 2] += n * 0.9;
      }
      c.putImageData(im, 0, 0);
      c.strokeStyle = 'rgba(120,100,70,0.06)'; c.lineWidth = 1;
      for (let i = 0; i < 260; i++) {           // 종이 섬유
        const x = r() * M.W, y = r() * M.H, a = r() * Math.PI;
        c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * 30, y + Math.sin(a) * 30); c.stroke();
      }
      c.fillStyle = 'rgba(120,100,70,0.05)'; c.fillRect(M.W / 2 - 1, 0, 2, M.H);   // 접힌 자국
    });
    ctx.drawImage(img, 0, 0);
  }
  const rule = (ctx, y, w = 2, col = INK) => { ctx.fillStyle = col; ctx.fillRect(L, y, R - L, w); };

  function masthead(ctx, a = 1) {
    ctx.save(); ctx.globalAlpha = a;
    rule(ctx, 92, 4); rule(ctx, 101, 1.5);
    M.text(ctx, '경제 타임랩스 · INFOGRAPHIC', L, 138, { size: 22, weight: 700, color: INK, ls: 3 });
    M.text(ctx, '제 8 호 · 2026년 10월', R, 138, { size: 22, weight: 600, color: GRAY, align: 'right', ls: 1 });
    rule(ctx, 156, 1.5);
    ctx.restore();
  }

  function stamp(ctx, text, sub, x, y, rot, a, flag) {
    if (a <= 0) return;
    ctx.save();
    ctx.translate(x, y); ctx.rotate(rot);
    const sc = 1 + 0.6 * (1 - M.ease.outBack(Math.min(1, a * 1.4)));
    ctx.scale(sc, sc);
    ctx.globalAlpha = Math.min(1, a * 1.5) * 0.92;
    ctx.strokeStyle = RED; ctx.lineWidth = 7;
    ctx.beginPath(); ctx.roundRect(-190, -78, 380, 156, 14); ctx.stroke();
    ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.roundRect(-178, -66, 356, 132, 10); ctx.stroke();
    if (flag) M.flag(ctx, flag, -160, -36, 72, 54, { r: 4 });
    M.text(ctx, text, flag ? 30 : 0, 6, { fam: 'serif', weight: 800, size: 64, color: RED, align: 'center' });
    M.text(ctx, sub, flag ? 30 : 0, 50, { size: 24, weight: 700, color: RED, align: 'center', ls: 2 });
    // 잉크가 덜 묻은 자국
    ctx.globalCompositeOperation = 'destination-out';
    const r = M.rng(7);
    for (let i = 0; i < 90; i++) { ctx.fillStyle = `rgba(0,0,0,${0.25 + r() * 0.5})`; ctx.fillRect(-190 + r() * 380, -78 + r() * 156, 2 + r() * 7, 1 + r() * 3); }
    ctx.restore();
  }

  function chart(ctx, t, k) {
    // 축
    ctx.save();
    [100, 1000, 10000, 100000].forEach((v) => {
      const y = ly(v);
      ctx.strokeStyle = 'rgba(80,60,30,0.18)'; ctx.setLineDash([2, 6]); ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(X0, y); ctx.lineTo(X1 + 40, y); ctx.stroke();
      M.text(ctx, usd(v), X0 - 14, y + 8, { fam: 'serif', weight: 700, size: 22, color: GRAY, align: 'right' });
    });
    ctx.setLineDash([]);
    [1960, 1980, 2000, 2020].forEach((yy) => {
      const x = lx(yy - D.years[0]);
      ctx.fillStyle = INK; ctx.fillRect(x - 1, Y1, 2, 10);
      M.text(ctx, yy, x, Y1 + 40, { fam: 'serif', weight: 700, size: 24, color: INK, align: 'center' });
    });
    ctx.fillStyle = INK; ctx.fillRect(X0, Y1, X1 - X0 + 40, 2);
    ctx.restore();
    // 현재 연도 세로선
    const cx = lx(k);
    ctx.save();
    ctx.strokeStyle = 'rgba(23,21,18,0.35)'; ctx.setLineDash([8, 6]); ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx, Y0 - 40); ctx.lineTo(cx, Y1); ctx.stroke();
    ctx.restore();
    M.text(ctx, C.year(k), Math.min(cx + 14, X1 - 60), Y0 - 22, { fam: 'serif', weight: 800, size: 46, color: INK });
    // 경쟁국 선 (회색) + 라벨
    const labels = [];
    D.rivals.forEach((r) => {
      ctx.save();
      ctx.beginPath();
      let started = false;
      for (let i = 0; i <= Math.floor(k); i++) {
        if (r.values[i] == null) continue;
        const x = lx(i), y = ly(r.values[i]);
        started ? ctx.lineTo(x, y) : ctx.moveTo(x, y); started = true;
      }
      const v = C.val(r.values, k);
      if (v != null) ctx.lineTo(cx, ly(v));
      const passed = r.passYear && C.year(k) >= r.passYear;
      ctx.strokeStyle = passed ? 'rgba(139,132,120,0.55)' : 'rgba(40,36,30,0.75)';
      ctx.lineWidth = 2.2;
      ctx.stroke();
      ctx.restore();
      if (v != null) labels.push({ r, y: ly(v), passed, v });
    });
    labels.sort((a, b) => a.y - b.y);
    for (let i = 1; i < labels.length; i++) labels[i].y = Math.max(labels[i].y, labels[i - 1].y + 30);
    labels.forEach((o) => {
      const x = Math.min(cx + 12, X1 + 4);
      M.flag(ctx, o.r.flag, x, o.y - 11, 26, 19, { r: 3, alpha: o.passed ? 0.55 : 1 });
      const w = M.text(ctx, o.r.name, x + 34, o.y + 7, { size: 21, weight: 700, color: o.passed ? GRAY : INK });
      if (o.passed) { ctx.fillStyle = RED; ctx.fillRect(x + 32, o.y - 1, w + 6, 2.5); }
    });
    // 한국 (굵은 빨간 선)
    const hv = D.hero.values;
    ctx.save();
    ctx.beginPath();
    for (let i = 0; i <= Math.floor(k); i++) (i ? ctx.lineTo : ctx.moveTo).call(ctx, lx(i), ly(hv[i]));
    const kv = C.val(hv, k);
    ctx.lineTo(cx, ly(kv));
    ctx.strokeStyle = RED; ctx.lineWidth = 6; ctx.lineJoin = 'round';
    ctx.shadowColor = 'rgba(200,16,46,0.25)'; ctx.shadowBlur = 8;
    ctx.stroke();
    ctx.restore();
    // 추월 지점 표시
    C.passes.forEach((p, j) => {
      if (C.year(k) < p.passYear) return;
      const x = lx(p.k), y = ly(hv[p.k]);
      ctx.beginPath(); ctx.arc(x, y, 9, 0, Math.PI * 2);
      ctx.fillStyle = PAPER; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = RED; ctx.stroke();
      M.text(ctx, j + 1, x, y + 1, { size: 13, weight: 900, color: RED, align: 'center', base: 'middle' });
    });
    ctx.beginPath(); ctx.arc(cx, ly(kv), 11, 0, Math.PI * 2); ctx.fillStyle = RED; ctx.fill();
    // 한국 라벨 (종이 박스)
    const tx = Math.max(X0 + 10, cx - 250), ty = ly(kv) - 44;
    ctx.save(); ctx.fillStyle = 'rgba(243,237,225,0.92)'; ctx.fillRect(tx - 8, ty - 34, 236, 46); ctx.restore();
    M.text(ctx, `한국 ${usd(kv)}`, tx, ty, { fam: 'serif', weight: 800, size: 32, color: RED });
    return kv;
  }

  function init(d) {
    D = d; C = M.chaseModel(d, d.timing);
    return Promise.all([M.preloadFlags(d.flags), M.preloadFlags(d.flags, '1x1')]).then(() => C.meta(true));
  }

  function frame(ctx, t) {
    const T = C.T, k = C.K(t);
    paper(ctx);
    // ── 훅: 1면 머리기사
    const hookA = 1 - M.seg(t, 1.5, 1.9);
    if (hookA > 0) {
      masthead(ctx, M.seg(t, 0, 0.3));
      ctx.save(); ctx.globalAlpha = hookA * M.seg(t, 0.05, 0.4);
      M.text(ctx, '■ 1인당 GDP 63년 기획', L, 420, { size: 30, weight: 800, color: RED, ls: 1 });
      M.text(ctx, '1960년, 한국은', L, 560, { fam: 'serif', weight: 800, size: 104, color: INK });
      const hl = M.ease.outCubic(M.seg(t, 0.35, 0.9));
      ctx.fillStyle = 'rgba(200,16,46,0.16)'; ctx.fillRect(L - 6, 618, 590 * hl, 64);
      M.text(ctx, '가나보다', L, 690, { fam: 'serif', weight: 800, size: 120, color: RED });
      M.text(ctx, '가난했다', L, 830, { fam: 'serif', weight: 800, size: 120, color: INK });
      rule(ctx, 900, 2);
      M.text(ctx, '1인당 158달러 — 가나 176달러, 필리핀 270달러보다 적었다.', L, 960, { size: 30, weight: 500, color: '#3d3830' });
      M.text(ctx, '그로부터 63년, 한국은 몇 나라를 따라잡았을까.', L, 1006, { size: 30, weight: 500, color: '#3d3830' });
      ctx.restore();
      ctx.save(); ctx.globalAlpha = hookA * M.seg(t, 0.2, 0.7);
      M.text(ctx, '$158', R + 10, 1420, { fam: 'serif', weight: 800, size: 300, align: 'right', color: 'rgba(200,16,46,0)', stroke: { color: 'rgba(200,16,46,0.35)', width: 3 } });
      M.text(ctx, '1960년 한국인 1명의 1년 소득 (달러)', R, 1480, { size: 24, weight: 700, color: GRAY, align: 'right' });
      ctx.restore();
      stamp(ctx, '최빈국', '1960 · WORLD BANK', 270, 1170, -0.12, M.seg(t, 0.7, 1.0) * hookA);
    }
    if (t > 1.5 && t < T.end + 0.6) {
      const a = M.seg(t, 1.6, 2.1);
      ctx.save(); ctx.globalAlpha = a;
      masthead(ctx);
      M.text(ctx, '■ 1인당 GDP 63년 기획', L, 222, { size: 26, weight: 800, color: RED, ls: 1 });
      M.text(ctx, '가나보다 가난했던 한국,', L, 318, { fam: 'serif', weight: 800, size: 74, color: INK });
      M.text(ctx, '일본 턱밑까지 왔다', L, 410, { fam: 'serif', weight: 800, size: 74, color: RED });
      M.text(ctx, '1960년 1인당 158달러. 63년간 8개국을 차례로 추월했다.', L, 476, { size: 28, weight: 500, color: '#3d3830' });
      M.text(ctx, '글·그래픽 경제 타임랩스  |  ' + D.source.replace('자료: ', '자료 '), L, 520, { size: 20, weight: 600, color: GRAY });
      rule(ctx, 548, 1.5);
      M.text(ctx, '1인당 GDP (명목 달러, 로그 눈금)', L, 600, { size: 22, weight: 700, color: GRAY });
      const kv = chart(ctx, t, k);
      // 하단 숫자 3칸
      rule(ctx, 1370, 1.5);
      const cols = [['1960년', usd(D.hero.values[0])], [`${C.year(k)}년`, usd(kv)], ['몇 배?', `×${Math.round(kv / D.hero.values[0])}`]];
      cols.forEach(([lab, val], i) => {
        const x = L + i * ((R - L) / 3);
        if (i) { ctx.fillStyle = RULE; ctx.fillRect(x - 12, 1392, 1.5, 130); }
        M.text(ctx, lab, x + 6, 1420, { size: 22, weight: 700, color: GRAY });
        M.text(ctx, val, x + 6, 1494, { fam: 'serif', weight: 800, size: 56, color: i === 2 ? RED : INK, tab: true, maxW: (R - L) / 3 - 30 });
      });
      rule(ctx, 1548, 1.5);
      M.text(ctx, '— 8 —', M.W / 2, 1590, { fam: 'serif', weight: 700, size: 22, color: GRAY, align: 'center' });
      ctx.restore();
      const ev = C.active(t);
      if (ev) {
        const left = lx(k) > 560;
        stamp(ctx, `${ev.name} 추월`, `${ev.passYear} · No.${ev.idx + 1}`, left ? 390 : 790, 880, left ? -0.1 : 0.08,
          M.seg(ev.age, 0, 0.35) * (1 - M.seg(ev.age, 2.2, 2.6)), ev.flag);
      }
    }
    // ── 엔딩: 추월 연대표
    if (t >= T.end + 0.3) {
      const a = M.seg(t, T.end + 0.3, T.end + 0.8);
      ctx.save(); ctx.globalAlpha = a;
      paper(ctx);
      masthead(ctx);
      M.text(ctx, '■ 정리', L, 230, { size: 28, weight: 800, color: RED });
      M.text(ctx, '추월 연대표', L, 330, { fam: 'serif', weight: 800, size: 96, color: INK });
      M.text(ctx, `${D.stats.y0}–${D.stats.y1} · 1인당 GDP 기준`, L, 386, { size: 26, weight: 600, color: GRAY });
      rule(ctx, 420, 3);
      const rows = [...C.passes.map((p) => [p.passYear, p.flag, p.name, '추월', INK]),
        ...D.rivals.filter((r) => !r.passYear).map((r) => ['다음', r.flag, r.name, `${Math.round(r.ratio * 100)}% 따라옴`, RED])];
      rows.forEach(([y, fl, nm, st, col], i) => {
        const yy = 490 + i * 84, ra = M.seg(t, T.end + 0.6 + i * 0.12, T.end + 0.9 + i * 0.12);
        ctx.save(); ctx.globalAlpha *= ra;
        M.text(ctx, y, L, yy, { fam: 'serif', weight: 800, size: 40, color: col === RED ? RED : INK, tab: true });
        M.flag(ctx, fl, L + 150, yy - 32, 52, 39, { r: 4 });
        M.text(ctx, nm, L + 222, yy, { fam: 'serif', weight: 700, size: 40, color: INK });
        ctx.strokeStyle = 'rgba(80,60,30,0.35)'; ctx.setLineDash([2, 7]); ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(L + 470, yy - 10); ctx.lineTo(R - 230, yy - 10); ctx.stroke(); ctx.setLineDash([]);
        M.text(ctx, st, R, yy, { size: 32, weight: 800, color: col, align: 'right' });
        rule(ctx, yy + 26, 1, RULE);
        ctx.restore();
      });
      ctx.restore();
      stamp(ctx, '구독', '다음 호도 받아보기', 760, 1460, -0.08, M.seg(t, T.end + 2.0, T.end + 2.4));
      M.text(ctx, `×${D.stats.mult}`, L, 1500, { fam: 'serif', weight: 800, size: 110, color: RED, alpha: M.seg(t, T.end + 1.6, T.end + 2.0) });
      M.text(ctx, '1인당 소득 63년 성장', L, 1550, { size: 26, weight: 700, color: GRAY, alpha: M.seg(t, T.end + 1.6, T.end + 2.0) });
    }
  }
  return { init, frame };
})();
