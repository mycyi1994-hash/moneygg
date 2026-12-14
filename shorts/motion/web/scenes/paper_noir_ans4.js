// 앤트로픽 편 쇼츠 4 (an_s4 '안전을 앞세운 AI 회사의 해적판 책 700만 부') 전용 맞춤 그림 조각 — 이름은 반드시 nxans4_ 로 시작. 세로 1080×1920, 화면 절대 좌표.
// ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. cue 시각은 info.at('이름') (조각 시작 기준 초). 본편 조각(nxanb_… 등)은 고치지 않고 이름 그대로 부름.
// 번쩍임 없음: 큰 덩어리는 0.3초 넘게 서서히, 빛 알갱이는 천천히 흩어짐.
//   nxans4_erase  붉은 분필 책 더미(n권)가 놓여 있다가 go 에 위 칸부터 한 권씩 빛 알갱이로 풀려 위로 흩어지고(dur 초), 바닥에 빈 자리 점선만 남음
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, E = M.ease;
  const RD = '208,101,91', IV = '239,232,216', GD = '232,199,90';
  const tt = (info, v, d = 0) => (v == null ? d : typeof v === 'string' ? (info && info.at ? info.at(v) : d) : +v);
  const hash = (i, s = 1) => { const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };
  const glow = (ctx, x, y, r, rgb, a) => {
    if (!(a > 0) || r <= 0) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  };

  // it: n 권 수 · go(cue|초) 풀리기 시작 · dur 다 풀리는 시간 · (0,0) = 더미 바닥 가운데
  D.nxans4_erase = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, n = it.n || 14, tg = tt(info, it.go, 1.5), dur = it.dur || 2.4, ap = E.outCubic(seg(age, 0, 0.7));
    if (ap <= 0) return;
    ctx.save(); ctx.globalAlpha *= ap;
    ctx.save(); ctx.strokeStyle = `rgba(${IV},0.55)`; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-360, 6); ctx.lineTo(360, 6); ctx.stroke(); ctx.restore();
    const gone = seg(age, tg + dur, tg + dur + 0.8);
    if (gone > 0) {                                                   // 빈 자리 점선
      ctx.save(); ctx.globalAlpha *= gone * 0.6; ctx.strokeStyle = `rgba(${IV},0.8)`; ctx.setLineDash([8, 10]); ctx.lineWidth = 2;
      ctx.strokeRect(-110, -n * 30, 220, n * 30); ctx.restore();
    }
    for (let i = 0; i < n; i++) {
      const j = n - 1 - i;                                            // 위 칸부터 풀림
      const t0 = tg + (j / n) * dur * 0.8, u = seg(age, t0, t0 + 0.9);
      const bw = 180 + hash(i, 3) * 60, bh = 24 + hash(i, 4) * 6, dx = (hash(i, 5) - 0.5) * 26, y = -i * 30 - 16;
      if (u < 1) {
        ctx.save(); ctx.globalAlpha *= 1 - E.inCubic(u);
        ctx.fillStyle = 'rgba(30,22,22,0.95)'; ctx.fillRect(dx - bw / 2, y - bh / 2, bw, bh);
        ctx.strokeStyle = `rgba(${RD},0.92)`; ctx.lineWidth = 2.6; ctx.shadowBlur = 8; ctx.shadowColor = `rgba(${RD},0.5)`;
        ctx.strokeRect(dx - bw / 2, y - bh / 2, bw, bh); ctx.beginPath(); ctx.moveTo(dx - bw / 2 + 14, y - bh / 2); ctx.lineTo(dx - bw / 2 + 14, y + bh / 2); ctx.stroke();
        ctx.restore();
      }
      if (u > 0) for (let q = 0; q < 14; q++) {                       // 빛 알갱이 (위로 천천히 흩어지며 사라짐)
        const v = seg(age, t0 + q * 0.03, t0 + 1.8 + q * 0.03); if (v <= 0 || v >= 1) continue;
        const px = dx + (hash(q, i) - 0.5) * bw + (hash(q, i + 9) - 0.5) * 160 * v, py = y - E.outCubic(v) * (120 + hash(q, i + 3) * 200);
        glow(ctx, px, py, 7 + 4 * (1 - v), q % 3 ? IV : GD, 0.7 * (1 - v));
      }
    }
    ctx.restore();
  };
  X.SELF.nxans4_erase = 0.01;
})();
