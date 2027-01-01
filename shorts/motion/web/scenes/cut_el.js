// 전기요금 편(elec) 전용 물건 — 물건 판(cut.js). 좌표는 물건 가운데 x,y · 크기 s(1 = 기본). 시각 표는 [[초, 값], …] (조각이 나온 뒤 초)
(() => {
  const C = M.CUT, { cl, lerp, eo, eio, e5, col, rr, shade, noSh } = C;
  const at = (c, e, f) => { c.save(); c.translate(e.x, e.y); c.scale(e.s || 1, e.s || 1); f(c); c.restore(); };
  const lin = (c, x0, y0, x1, y1, ...st) => { const g = c.createLinearGradient(x0, y0, x1, y1); st.forEach((v, i) => g.addColorStop(i / (st.length - 1), v)); return g; };
  const roll = (c, v, n, dec, x, y, w, h, ink = '#111', bg = '#f4f1e6', red = 1) => {     // 숫자 바퀴: v 를 자릿수대로 굴림 (n 자리, 끝 dec 자리는 빨간 바퀴)
    const u = v * 10 ** dec, gap = 7;
    const fr = Math.abs(u - Math.round(u)) < 0.02 ? 0 : u - Math.floor(u), U = fr ? Math.floor(u) : Math.round(u), dg = Array.from({ length: n }, (_, i) => Math.floor(U / 10 ** (n - 1 - i)) % 10), F = Array(n).fill(0); F[n - 1] = fr; for (let i = n - 2; i >= 0; i--) F[i] = dg[i + 1] === 9 ? F[i + 1] : 0;   // 아랫자리가 9→0 으로 넘어갈 때만 같이 굴림
    for (let i = 0; i < n; i++) { const f = F[i], d = dg[i], X = x + i * (w + gap), r = red && i >= n - dec;
      c.save(); rr(c, X, y, w, h, 5); c.fillStyle = r ? '#c83225' : bg; c.fill(); c.clip(); [d, (d + 1) % 10].forEach((k, j) => C.text(c, { s: String(k), x: X + w / 2, y: y + h / 2 + (j - f) * h, size: h * 0.82, al: 'c', c: r ? '#fff' : ink, sp: 0, id: 'roll' })); c.fillStyle = lin(c, 0, y, 0, y + h, 'rgba(0,0,0,0.34)', 'rgba(0,0,0,0)', 'rgba(0,0,0,0)', 'rgba(0,0,0,0.34)'); c.fillRect(X, y, w, h); c.restore(); }
  };
  C.roll = roll;
  // 전기 계량기: v=[[초, 값]], n 자리, dec 소수, lab 아래 이름표, spin 초당 바퀴 수
  C.kind('el_meter', (c, e, u, S) => at(c, e, () => {
    const W = 460, v = C.key(e.v ?? 0, u), sp = C.key(e.spin ?? 0.35, u);
    shade(c, 40, 18, 0.45); rr(c, -W / 2, -290, W, 590, 46); c.fillStyle = lin(c, -W / 2, 0, W / 2, 0, '#8f979c', '#c9ced1', '#b3babe', '#7b8388'); c.fill(); noSh(c);
    c.fillStyle = '#3b4044'; rr(c, -W / 2 + 26, 212, W - 52, 66, 10); c.fill(); [-150, -50, 50, 150].forEach((x) => { c.fillStyle = '#15181a'; c.beginPath(); c.arc(x, 245, 13, 0, 7); c.fill(); });
    c.beginPath(); c.arc(0, -40, 218, 0, 7); c.fillStyle = '#5b6267'; c.fill(); c.beginPath(); c.arc(0, -40, 204, 0, 7); c.fillStyle = '#eeebdf'; c.fill();
    C.text(c, { s: '전력량계', x: 0, y: -182, size: 34, al: 'c', c: '#3a3a36', f: 'serif' });
    const n = e.n || 5, dec = e.dec ?? 2, w = Math.min(58, 300 / n), tw = n * (w + 7) - 7; c.fillStyle = '#101214'; rr(c, -tw / 2 - 12, -142, tw + 24, 98, 8); c.fill(); roll(c, v, n, dec, -tw / 2, -134, w, 82);
    C.text(c, { s: e.unit || '원 / kWh', x: 0, y: -16, size: 30, al: 'c', c: '#5a5a52' });
    c.save(); rr(c, -150, 22, 300, 62, 8); c.fillStyle = '#26292b'; c.fill(); c.clip(); const a = S.T * sp; c.beginPath(); c.ellipse(0, 54, 142, 15, 0, 0, 7); c.fillStyle = lin(c, -142, 0, 142, 0, '#7f868a', '#f2f5f6', '#9aa1a5', '#e8ecee', '#767d81'); c.fill(); c.beginPath(); c.ellipse(0, 59, 142, 15, 0, 0, Math.PI); c.fillStyle = 'rgba(40,46,50,0.75)'; c.fill(); const m = ((a % 1) + 1) % 1; if (m < 0.5) { const X = Math.cos(Math.PI * (1 - m * 2)) * 138; c.fillStyle = '#d8281c'; c.fillRect(X - 9 * Math.sin(Math.PI * m * 2) - 3, 52, 18 * Math.sin(Math.PI * m * 2) + 6, 20); } for (let i = 0; i < 24; i++) { const q = ((a + i / 24) % 1 + 1) % 1; if (q < 0.5) { c.fillStyle = 'rgba(20,24,26,0.35)'; c.fillRect(Math.cos(Math.PI * (1 - q * 2)) * 140, 60, 2.5, 12); } } c.restore();
    C.text(c, { s: 'kWh', x: 0, y: 122, size: 40, al: 'c', c: '#3a3a36' });
    c.beginPath(); c.arc(0, -40, 204, 0, 7); c.save(); c.clip(); c.fillStyle = lin(c, -200, -240, 60, 40, 'rgba(255,255,255,0.5)', 'rgba(255,255,255,0.05)', 'rgba(255,255,255,0)'); c.beginPath(); c.ellipse(-70, -130, 190, 110, -0.6, 0, 7); c.fill(); c.restore();
    c.lineWidth = 6; c.strokeStyle = 'rgba(255,255,255,0.35)'; c.beginPath(); c.arc(0, -40, 208, 3.6, 5.2); c.stroke();
    if (e.lab) { const z = 54, lw = C.measure(e.lab, 'sans', z) + 46; shade(c, 10, 5, 0.35); c.fillStyle = col(e.lc || 'y'); c.fillRect(-lw / 2, -374, lw, 82); noSh(c); C.text(c, { s: e.lab, x: 0, y: -333, size: z, al: 'c', c: e.lk || 'k' }); }
  }), { enter: 'fade' });
  // 차단기(두꺼비집): sw=[{lab, off:[초…]|on:0|1, big}], 문이 열린 상자
  C.kind('el_breaker', (c, e, u) => at(c, e, () => {
    const L = e.sw, w = e.cw || 150, W = L.length * (w + 18) + 80, H = 470; shade(c, 40, 16, 0.45); rr(c, -W / 2, -H / 2, W, H, 22); c.fillStyle = '#e7e6e0'; c.fill(); noSh(c); rr(c, -W / 2 + 22, -H / 2 + 76, W - 44, H - 100, 12); c.fillStyle = '#4a4f53'; c.fill();
    C.text(c, { s: e.hd || '분전반', x: 0, y: -H / 2 + 40, size: 40, al: 'c', c: '#4a4a44' });
    L.forEach((q, i) => { const x = -W / 2 + 40 + i * (w + 18), y = -H / 2 + 100; rr(c, x, y, w, 260, 10); c.fillStyle = '#f6f5f0'; c.fill(); const t = q.at, k = t == null ? 0 : e5((u - t) / 0.12), on = q.on === 0 ? k : 1 - k; rr(c, x + w / 2 - 34, y + 62, 68, 136, 8); c.fillStyle = '#1b1e21'; c.fill(); const ky = lerp(y + 134, y + 70, on); rr(c, x + w / 2 - 27, ky, 54, 56, 7); c.fillStyle = col(on > 0.5 ? (q.c || 'g') : 'r'); c.fill(); c.fillStyle = 'rgba(255,255,255,0.35)'; c.fillRect(x + w / 2 - 20, ky + 8, 40, 7); C.text(c, { s: on > 0.5 ? '켬' : '끔', x: x + w / 2, y: y + 32, size: 32, al: 'c', c: on > 0.5 ? '#1f8f5c' : '#e0392b' }); if (q.v) C.text(c, { s: q.v, x: x + w / 2, y: y + 228, size: 34, al: 'c', c: 'k', maxW: w - 8 }); C.text(c, { s: q.lab, x: x + w / 2, y: y + 300, size: 38, al: 'c', c: 'w', maxW: w + 6 }); });
  }), { enter: 'fade' });
  const plug = (c, k, body) => { c.save(); c.translate(0, lerp(-190, 0, k)); c.strokeStyle = '#17191c'; c.lineWidth = 15; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, -60); c.bezierCurveTo(6, -170, 60, -210, 40, -420); c.bezierCurveTo(20, -620, 70, -760, 60, -1300); c.stroke(); c.fillStyle = '#c9a24a'; if (k < 0.97) { c.fillRect(-26, 30, 9, 36); c.fillRect(17, 30, 9, 36); } shade(c, 14, 8, 0.4); rr(c, -46, -66, 92, 100, 20); c.fillStyle = body; c.fill(); noSh(c); c.fillStyle = 'rgba(255,255,255,0.18)'; rr(c, -34, -56, 20, 76, 10); c.fill(); c.restore(); };
  // 멀티탭: n 구, plugs=[{i 몇째 구멍, t 꽂는 때, lab, c}], lamp 켜짐 [[초,0|1]]
  C.kind('el_strip', (c, e, u) => at(c, e, () => {
    const n = e.n || 5, g = 190, W = n * g + 190, x0 = -W / 2 + 180; c.strokeStyle = '#e4e1d6'; c.lineWidth = 24; c.lineCap = 'round'; c.beginPath(); c.moveTo(-W / 2 + 10, 0); c.bezierCurveTo(-W / 2 - 130, 10, -W / 2 - 120, 150, -W / 2 - 420, 130); c.stroke();
    shade(c, 34, 18, 0.45); rr(c, -W / 2, -92, W, 184, 30); c.fillStyle = lin(c, 0, -92, 0, 92, '#fdfcf7', '#eceadf', '#d8d5c8'); c.fill(); noSh(c); const on = C.key(e.lamp ?? 1, u); rr(c, -W / 2 + 30, -44, 78, 88, 10); c.fillStyle = '#2a2d30'; c.fill(); rr(c, -W / 2 + 38, -36, 62, 72, 8); c.fillStyle = on > 0.5 ? '#ff4a2e' : '#6b2a22'; if (on > 0.5) { c.shadowColor = '#ff5a30'; c.shadowBlur = 40; } c.fill(); noSh(c);
    for (let i = 0; i < n; i++) { const x = x0 + i * g + 20; c.beginPath(); c.arc(x, 0, 68, 0, 7); c.fillStyle = '#cfccbf'; c.fill(); c.beginPath(); c.arc(x, 0, 58, 0, 7); c.fillStyle = '#bbb8aa'; c.fill(); [-22, 22].forEach((d) => { c.fillStyle = '#24272a'; c.beginPath(); c.arc(x + d, 0, 8, 0, 7); c.fill(); }); }
    (e.plugs || []).forEach((p) => { const k = e5((u - p.t) / 0.22); if (u < p.t) return; c.save(); c.translate(x0 + p.i * g + 20, 0); plug(c, k, p.c ? col(p.c) : '#2e3338'); if (p.lab) { c.globalAlpha = cl((u - p.t - 0.1) / 0.15); C.text(c, { s: p.lab, x: 0, y: 138, size: p.size || 44, al: 'c', c: e.lc || 'w', o: e.o }); } c.restore(); });
  }), { enter: 'fade' });
  // 전구: lit=[[초, 0~1]] 밝기, cord 줄에 매달림
  C.kind('el_bulb', (c, e, u) => at(c, e, () => {
    const b = C.key(e.lit ?? 1, u); if (b > 0.01) { const g = c.createRadialGradient(0, 0, 10, 0, 0, 560); g.addColorStop(0, `rgba(255,214,120,${0.75 * b})`); g.addColorStop(0.35, `rgba(255,190,80,${0.25 * b})`); g.addColorStop(1, 'rgba(255,180,60,0)'); c.fillStyle = g; c.fillRect(-620, -620, 1240, 1240); }
    if (e.cord !== 0) { c.strokeStyle = '#0d0e10'; c.lineWidth = 9; c.beginPath(); c.moveTo(0, -210); c.lineTo(0, -1200); c.stroke(); } rr(c, -40, -222, 80, 92, 12); c.fillStyle = lin(c, -40, 0, 40, 0, '#24272a', '#5f666b', '#2b2f32'); c.fill(); for (let i = 0; i < 4; i++) { c.fillStyle = 'rgba(0,0,0,0.35)'; c.fillRect(-40, -204 + i * 18, 80, 5); }
    c.beginPath(); c.moveTo(-36, -132); c.bezierCurveTo(-44, -84, -112, -52, -112, 28); c.arc(0, 28, 112, Math.PI, 0, true); c.bezierCurveTo(112, -52, 44, -84, 36, -132); c.closePath(); const g2 = c.createRadialGradient(-20, 10, 10, 0, 20, 130); g2.addColorStop(0, `rgba(255,250,225,${0.35 + 0.65 * b})`); g2.addColorStop(1, `rgba(${Math.round(lerp(120, 255, b))},${Math.round(lerp(130, 200, b))},${Math.round(lerp(140, 90, b))},${0.3 + 0.6 * b})`); c.fillStyle = g2; c.fill(); c.strokeStyle = 'rgba(255,255,255,0.45)'; c.lineWidth = 4; c.stroke();
    c.strokeStyle = b > 0.05 ? '#fff6cf' : '#5b4a30'; c.lineWidth = 5; c.beginPath(); c.moveTo(-18, -130); c.lineTo(-30, 10); for (let i = 0; i <= 8; i++) c.lineTo(-30 + i * 7.5, i % 2 ? -12 : 14); c.lineTo(18, -130); c.stroke(); c.fillStyle = 'rgba(255,255,255,0.5)'; c.beginPath(); c.ellipse(-58, 4, 14, 44, 0.35, 0, 7); c.fill();
  }), { enter: 'none' });
})();
