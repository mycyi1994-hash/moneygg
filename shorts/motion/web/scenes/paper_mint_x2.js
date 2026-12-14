// scenes/paper_mint_x2.js — 버핏 편 3단계 도우미 2 조각 (2026-11-14): 봉투 · 전광판 막대 · 빛 웅덩이
//   mint_envelope 옛 편지 봉투(덮개 선·우표·소인·받는 이 손글씨) · mint_ledbar 전광판 점 막대(자라며 켜짐) · mint_spot 어둠 속 빛 웅덩이(금고 장면 조명)
'use strict';
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2;
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const PEN = '"NanumPen", "Gaegu", cursive', HAHM = '"Hahmlet", serif', MONO = '"Coding", monospace';
  const txt = (ctx, s, x, y, o) => X.text(ctx, s, x, y, { paper: true, ...o });

  RAW('mint_envelope', (ctx, it) => {
    const w = it.w || 520, h = it.h || 300, col = it.color || '#eadcc0';
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 28; ctx.shadowOffsetX = 8; ctx.shadowOffsetY = 16;
    ctx.fillStyle = col; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.restore();
    ctx.strokeStyle = 'rgba(120,95,60,0.45)'; ctx.lineWidth = 2;                // 뒤 덮개 선 (V)
    ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.lineTo(0, h * 0.06); ctx.lineTo(w / 2, -h / 2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-w / 2, h / 2); ctx.lineTo(-w * 0.12, -h * 0.02); ctx.moveTo(w / 2, h / 2); ctx.lineTo(w * 0.12, -h * 0.02); ctx.stroke();
    const sx = w / 2 - 70, sy = -h / 2 + 62;                          // 우표 (톱니 테) + 빨간 소인
    ctx.fillStyle = '#f6efe0'; ctx.fillRect(sx - 40, sy - 48, 80, 96);
    ctx.fillStyle = col; for (let i = 0; i <= 8; i++) { [[sx - 40 + i * 10, sy - 48], [sx - 40 + i * 10, sy + 48]].forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 3.2, 0, TAU); ctx.fill(); }); }
    ctx.fillStyle = it.stampColor || '#2f5a40'; ctx.fillRect(sx - 30, sy - 38, 60, 76);
    ctx.strokeStyle = 'rgba(176,54,42,0.75)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(sx - 52, sy + 10, 34, 0, TAU); ctx.stroke();
    ctx.lineWidth = 2; for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.moveTo(sx - 20, sy - 6 + k * 12); ctx.bezierCurveTo(sx + 10, sy - 14 + k * 12, sx + 30, sy + 2 + k * 12, sx + 60, sy - 6 + k * 12); ctx.stroke(); }
    if (it.post) { ctx.save(); ctx.translate(sx - 52, sy + 10); ctx.font = `700 15px ${MONO}`; ctx.fillStyle = 'rgba(176,54,42,0.85)'; ctx.textAlign = 'center'; ctx.fillText(it.post, 0, 5); ctx.restore(); }
    txt(ctx, it.to || '', -w / 2 + 40, h * 0.18, { css: PEN, weight: 400, size: it.size || 56, color: '#1d2a4a', align: 'left' });
    if (it.sub) txt(ctx, it.sub, -w / 2 + 42, h * 0.18 + 52, { css: HAHM, weight: 600, size: 26, color: '#5a4a30', align: 'left' });
  }, 0.01);

  RAW('mint_ledbar', (ctx, it, k, age, info) => {                    // 점 막대: (x, y) = 막대 칸 전체의 가운데, val = 켜질 비율
    const w = it.w || 1000, h = it.h || 40, pitch = it.pitch || 10, r = pitch * 0.34, col = it.color || '#5cff7a';
    const ga = it.g != null ? age - info.at(it.g) : age, grow = ga < 0 ? 0 : M.ease.outCubic(seg(ga, 0, it.grow || 1.2));
    const on = Math.floor((w / pitch) * (it.val || 1) * grow), cols = Math.floor(w / pitch), rows = Math.max(1, Math.floor(h / pitch));
    ctx.save();
    for (let cI = 0; cI < cols; cI++) for (let rI = 0; rI < rows; rI++) {
      const x = -w / 2 + cI * pitch + pitch / 2, y = -h / 2 + rI * pitch + pitch / 2;
      if (cI < on) { ctx.fillStyle = col; ctx.shadowColor = it.glow || 'rgba(80,255,120,0.7)'; ctx.shadowBlur = 8; }
      else { ctx.fillStyle = 'rgba(255,180,60,0.07)'; ctx.shadowBlur = 0; }
      ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
    }
    ctx.restore();
  }, 0.01);

  RAW('mint_spot', (ctx, it, k, age) => {                            // 어둠 속 빛 웅덩이 (금고 장면마다 빛 방향을 다르게)
    const R = it.r || 700, a = (it.a || 0.22) * (it.fin ? seg(age, 0, it.fin) : 1) * (1 + 0.12 * Math.sin(age * 0.9)), col = it.color || '255,214,150';
    const sx = (it.sway == null ? 70 : it.sway) * Math.sin(age * 0.55), sy0 = 0.35 * (it.sway == null ? 70 : it.sway) * Math.cos(age * 0.43);
    ctx.translate(sx, sy0);                                           // 빛 웅덩이가 천천히 흔들림 (어두운 장면이 멈춰 보이지 않게)
    const g = ctx.createRadialGradient(0, 0, 0, 0, 0, R); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(0.55, `rgba(${col},${a * 0.35})`); g.addColorStop(1, `rgba(${col},0)`);
    ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.scale(1, it.sy || 1); ctx.fillStyle = g; ctx.fillRect(-R, -R, R * 2, R * 2); ctx.restore();
    if (it.beam) {                                                    // 위에서 내려오는 빛줄기
      const bw = it.beam, gb = ctx.createLinearGradient(0, -900, 0, 0);
      gb.addColorStop(0, `rgba(${col},0)`); gb.addColorStop(1, `rgba(${col},${a * 0.6})`);
      ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = gb;
      ctx.translate(-sx * 0.6, -900); ctx.rotate(0.05 * Math.sin(age * 0.55)); ctx.translate(sx * 0.6, 900);
      ctx.beginPath(); ctx.moveTo(-bw * 0.3, -900); ctx.lineTo(bw * 0.3, -900); ctx.lineTo(bw, 0); ctx.lineTo(-bw, 0); ctx.closePath(); ctx.fill(); ctx.restore();
    }
  }, 0.01);
})();
