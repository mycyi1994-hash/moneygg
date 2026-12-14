// scenes/paper_noir_bf.js — 경제 롱폼 1편 '버핏의 플로트' 전용 조각 (손그림 판, 2026-11-13)
//   bf_tank  플로트 통의 '내용물': 금빛 동전 물이 차오르고(level) · 위에서 동전 줄기가 쏟아지고(srcs) · 아래 꼭지로 조금씩 새고(tap) ·
//            금이 가면(crack) 물방울이 샘. 통 테두리는 분필 선(_bf_kit.tank → ch)으로 따로 그려 손그림 느낌을 살림.
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const tt = (info, v, d) => (v == null ? d : typeof v === 'number' ? v : info && info.at ? info.at(v) : d);

  // it: w h (통 안쪽 크기, item x,y = 통 가운데) · level [시작, 끝] (0~1) · lt [시작 cue|초, 끝 cue|초] ·
  //     srcs [[x, y, 시작 cue|초]…] (item 기준 상대 좌표: 동전이 떨어지기 시작하는 곳) · rate 줄기 굵기(알갱이 수) ·
  //     tap [x, y, 시작 cue|초] 꼭지 끝 (상대 좌표) · crack [x, y, cue|초] 금 간 곳(통 벽 위, 상대) · glow 통 안 빛
  D.bf_tank = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 420, h = it.h || 360, a = Math.min(1, age / (it.fin || 0.6));
    const lv = it.level || [0.6, 0.6], lt = it.lt || [0, 3];
    const t0 = tt(info, lt[0], 0), t1 = tt(info, lt[1], t0 + 3);
    let L = M.lerp(lv[0], lv[1], E.inOutSine(seg(age, t0, t1)));
    const ck = it.crack ? tt(info, it.crack[2], 99) : 99;
    if (age > ck && it.drain) L -= it.drain * E.inOutSine(seg(age, ck, ck + 3));
    const top = -h / 2 + 12, bot = h / 2 - 2, sy = bot - L * (bot - top);
    const mint = !!(X.L && X.L.mint);                                 // 지폐 판: 황토 잉크 판화 물 (빗금) + 짙은 동전 테
    const WA = mint ? ['rgba(154,94,16,0.26)', 'rgba(110,64,10,0.34)'] : ['rgba(232,199,90,0.55)', 'rgba(150,110,40,0.32)'];
    const COIN = mint ? '#7a4a0c' : '#f6dc8a', SURF = mint ? 'rgba(122,74,12,0.9)' : 'rgba(255,240,200,0.85)', DROP = mint ? ['#9a5e10', '#c08a2a'] : ['#e8c75a', '#fff1c4'];
    ctx.save(); ctx.globalAlpha *= a;
    // 안쪽 빛 + 금빛 물
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 + 4, top - 400, w - 8, bot - top + 400); ctx.clip();
    const g = ctx.createLinearGradient(0, sy, 0, bot);
    g.addColorStop(0, WA[0]); g.addColorStop(1, WA[1]);
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-w / 2, bot);
    for (let x = -w / 2; x <= w / 2; x += 12) ctx.lineTo(x, sy + Math.sin(x * 0.03 + t * 2.2) * 4 + Math.sin(x * 0.011 - t * 1.3) * 3);
    ctx.lineTo(w / 2, bot); ctx.closePath(); ctx.fill();
    if (mint) { ctx.save(); ctx.clip(); ctx.strokeStyle = 'rgba(110,64,10,0.35)'; ctx.lineWidth = 1.2;      // 판화 빗금
      for (let d = -w / 2 - h; d < w / 2; d += 8) { ctx.beginPath(); ctx.moveTo(d, bot); ctx.lineTo(d + h, bot - h); ctx.stroke(); } ctx.restore(); }
    const r = M.rng(it.seed || 11);                                    // 물속 동전 (반짝)
    for (let i = 0; i < Math.floor(w * h / 2600); i++) {
      const cx = -w / 2 + 14 + r() * (w - 28), cy = sy + 10 + r() * Math.max(0, bot - sy - 16), ph = r() * TAU;
      if (cy > bot - 6 || cy < sy + 6) continue;
      const tw = 0.35 + 0.35 * Math.sin(t * 1.6 + ph);
      ctx.globalAlpha = a * tw; ctx.strokeStyle = COIN; ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.ellipse(cx, cy, 7, 3.2, 0, 0, TAU); ctx.stroke();
      const gl = Math.sin(t * 1.3 + ph * 3.1);                        // 지폐 판: 동전이 가끔 반짝 (네 갈래 빛)
      if (mint && i % 4 === 0 && gl > 0.86) {
        const q = (gl - 0.86) / 0.14, L2 = 4 + 11 * q;
        ctx.globalAlpha = a * q; ctx.strokeStyle = 'rgba(255,246,222,0.95)'; ctx.lineWidth = 1.6;
        ctx.beginPath(); ctx.moveTo(cx - L2, cy); ctx.lineTo(cx + L2, cy); ctx.moveTo(cx, cy - L2); ctx.lineTo(cx, cy + L2); ctx.stroke();
        ctx.fillStyle = 'rgba(255,250,235,1)'; ctx.beginPath(); ctx.arc(cx, cy, 1.8 + q, 0, TAU); ctx.fill();
      }
    }
    ctx.globalAlpha = a; ctx.strokeStyle = SURF; ctx.lineWidth = 2.4; ctx.beginPath();   // 물 표면 선
    for (let x = -w / 2 + 6; x <= w / 2 - 6; x += 12) { const y = sy + Math.sin(x * 0.03 + t * 2.2) * 4 + Math.sin(x * 0.011 - t * 1.3) * 3; x === -w / 2 + 6 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); }
    ctx.stroke(); ctx.restore();
    // 위에서 쏟아지는 동전 줄기
    (it.srcs || []).forEach(([sx, sy0, st], si) => {
      const s0 = tt(info, st, 0); if (age < s0) return;
      const n = it.rate || 26, rr = M.rng(31 + si * 7), on = Math.min(1, (age - s0) / 0.4);
      for (let i = 0; i < n; i++) {
        const off = rr(), sp = 0.55 + rr() * 0.35, jx = (rr() - 0.5) * 16, u = ((t * sp + off) % 1);
        const tx = Math.max(-w / 2 + 20, Math.min(w / 2 - 20, (sx * 0.15) + jx * 2)), x = M.lerp(sx, tx, u) + jx * (1 - u), y = M.lerp(sy0, sy, u * u);
        if (age - s0 < u * 1.2) continue;
        ctx.globalAlpha = a * on * (u < 0.95 ? 0.95 : (1 - u) * 19); ctx.fillStyle = i % 3 ? DROP[0] : DROP[1];
        ctx.beginPath(); ctx.ellipse(x, y, 5.5, 2.6 + 2 * Math.abs(Math.sin(t * 9 + i)), 0, 0, TAU); ctx.fill();
      }
      if (mint) {                                                     // 지폐 판: 떨어진 곳에 잔물결 (잉크 선 두 겹이 퍼짐)
        const tx0 = Math.max(-w / 2 + 30, Math.min(w / 2 - 30, sx * 0.15));
        for (let q = 0; q < 3; q++) {
          const u = ((age - s0) * 1.6 + q / 3) % 1, rw = 12 + u * 70;
          ctx.globalAlpha = a * on * 0.55 * (1 - u); ctx.strokeStyle = 'rgba(110,64,10,0.9)'; ctx.lineWidth = 1.4;
          ctx.beginPath(); ctx.ellipse(tx0, sy + 2, rw, rw * 0.18, 0, Math.PI * 1.05, Math.PI * 1.95); ctx.stroke();
        }
        return;
      }
      ctx.globalAlpha = a * on * 0.18; const gg = ctx.createRadialGradient(0, sy, 0, 0, sy, w * 0.5);   // 떨어지는 곳 빛
      gg.addColorStop(0, 'rgba(255,225,160,1)'); gg.addColorStop(1, 'rgba(255,225,160,0)'); ctx.fillStyle = gg;
      ctx.beginPath(); ctx.ellipse(0, sy, w * 0.5, 30, 0, 0, TAU); ctx.fill();
    });
    // 꼭지로 조금씩 새는 동전
    if (it.tap) {
      const [tx, ty, ts] = it.tap, s0 = tt(info, ts, 0);
      if (age > s0) { const rr = M.rng(77), on = Math.min(1, (age - s0) / 0.5);
        for (let i = 0; i < 7; i++) { const u = ((t * 0.7 + rr()) % 1); ctx.globalAlpha = a * on * (1 - u);
          ctx.fillStyle = DROP[0]; ctx.beginPath(); ctx.ellipse(tx + (rr() - 0.5) * 6, ty + u * u * 160, 5, 2.4, 0, 0, TAU); ctx.fill(); } }
    }
    // 금 + 새는 물방울
    if (it.crack && age > ck) {
      const [cx, cy] = it.crack, p = E.outCubic(seg(age, ck, ck + 0.6));
      ctx.globalAlpha = a; ctx.strokeStyle = '#d0655b'; ctx.lineWidth = 3; ctx.lineCap = 'round'; ctx.beginPath();
      const pts = [[0, 0], [10, 18], [-6, 34], [8, 52], [-2, 70]];
      pts.forEach((q, i) => { if (i / (pts.length - 1) > p) return; i ? ctx.lineTo(cx + q[0], cy - 35 + q[1]) : ctx.moveTo(cx + q[0], cy - 35 + q[1]); }); ctx.stroke();
      const rr = M.rng(91);
      for (let i = 0; i < 10; i++) { const u = ((t * 0.9 + rr()) % 1); ctx.globalAlpha = a * p * (1 - u) * 0.9; ctx.fillStyle = DROP[0];
        ctx.beginPath(); ctx.arc(cx - 8 - u * 60 * (0.5 + rr()), cy + u * u * 220, 3.4, 0, TAU); ctx.fill(); }
    }
    ctx.restore();
  };
  X.SELF.bf_tank = 0.01;
})();
