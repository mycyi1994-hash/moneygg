// scenes/paper_cine.js — 실사 다큐(cine) 2편부터 같이 쓰는 그림 조각 (X.D.cine_*)
//   cine_flow       : 돈·사람 흐름도 — 상자(사람·회사·나라)가 cue 에 맞춰 나타나고, 화살표가 그려진 뒤 동전/점이 그 위를 계속 흘러감
//                     (화면이 늘 움직임 · 9점 행동강령 4). it.nodes [{id, x, y, w, h, s, sub, t, hot(초|cue), img(작은 초상)}] ·
//                     it.edges [{a, b, t, label, color, n(흐르는 동전 수, 기본 5), speed(px/초, 220), bend(휘는 정도 -1~1), kind 'coin'|'dot'|'paper', back(되돌아가는 줄)}]
//   cine_doc_ledger : 장부 한 장 — 줄마다 타자기로 찍히고 마지막에 합계가 빨갛게 (글자 화면으로 셈 · doc)
//                     it.head · it.sub · it.rows [[글, 값, 시각(cue|초), 빨강?]] · it.total [글, 값, 시각] · it.w · it.h
'use strict';
(() => {
  const X = M.PAPER;
  const seg = M.seg, eo = M.ease.outCubic;
  const WHITE = '#f1f2f4', DIM = '#9aa1ad', RED = '#e0383c', YEL = '#ffd84a', GOLD = '#d9a53f';
  const when = (info, v) => (v == null ? 0 : typeof v === 'number' ? v : info.at(v));

  function box(ctx, x, y, w, h, title, sub, hot, a, img) {
    ctx.save(); ctx.globalAlpha *= a;
    X.shadowed(ctx, () => { ctx.fillStyle = hot ? '#2a1517' : '#1b1f27'; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 16); ctx.fill(); },
      { blur: 30, lift: 8, shadow: 'rgba(0,0,0,0.6)' });
    ctx.strokeStyle = hot ? RED : '#4a515e'; ctx.lineWidth = hot ? 5 : 2.5; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 16); ctx.stroke();
    let tx = x, tw = w - 40;
    const im = img && X.imgs[img];
    if (im && im.width) {                                                     // 왼쪽에 작은 둥근 초상
      const r = Math.min(h * 0.36, 58), cx = x - w / 2 + r + 22;
      ctx.save(); ctx.beginPath(); ctx.arc(cx, y, r, 0, Math.PI * 2); ctx.clip(); ctx.translate(cx, y); X.drawImg(ctx, im, r * 2, r * 2, { fy: 0.35 }); ctx.restore();
      ctx.strokeStyle = hot ? RED : '#6a7280'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(cx, y, r, 0, Math.PI * 2); ctx.stroke();
      tx = x + r + 12; tw = w - r * 2 - 70;
    }
    X.text(ctx, title, tx, y + (sub ? -8 : 18), { font: 'serif', size: 52, color: WHITE, maxW: tw });
    if (sub) X.text(ctx, sub, tx, y + 48, { font: 'sans', size: 36, weight: 600, color: hot ? '#ff8a8c' : DIM, maxW: tw });
    ctx.restore();
  }

  // 두 상자 사이 굽은 길 (상자 테두리에서 시작·끝) → 점 함수 p(u) (u 0~1)
  function path(A, B, bend) {
    const dx = B.x - A.x, dy = B.y - A.y, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
    const cut = (N, ux, uy) => Math.min(N.w / 2 / Math.max(1e-3, Math.abs(ux)), N.h / 2 / Math.max(1e-3, Math.abs(uy))) + 14;
    const ca = cut(A, dx / L, dy / L), cb = cut(B, dx / L, dy / L);
    const x0 = A.x + dx / L * ca, y0 = A.y + dy / L * ca, x1 = B.x - dx / L * cb, y1 = B.y - dy / L * cb;
    const mx = (x0 + x1) / 2 + nx * L * 0.25 * (bend || 0), my = (y0 + y1) / 2 + ny * L * 0.25 * (bend || 0);
    const p = (u) => [(1 - u) * (1 - u) * x0 + 2 * (1 - u) * u * mx + u * u * x1, (1 - u) * (1 - u) * y0 + 2 * (1 - u) * u * my + u * u * y1];
    let len = 0, prev = p(0);
    for (let i = 1; i <= 24; i++) { const q = p(i / 24); len += Math.hypot(q[0] - prev[0], q[1] - prev[1]); prev = q; }
    return { p, len, mid: p(0.5) };
  }

  function coin(ctx, x, y, kind, color, a) {
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y);
    if (kind === 'dot') { ctx.fillStyle = color || YEL; ctx.beginPath(); ctx.arc(0, 0, 9, 0, Math.PI * 2); ctx.fill(); ctx.restore(); return; }
    if (kind === 'paper') {                                                     // 종이(채권·증서) 한 장
      ctx.fillStyle = '#ece6d6'; ctx.fillRect(-16, -11, 32, 22); ctx.strokeStyle = '#8a8478'; ctx.lineWidth = 1.5; ctx.strokeRect(-16, -11, 32, 22);
      ctx.fillStyle = color || RED; ctx.fillRect(-11, -4, 22, 2.5); ctx.fillRect(-11, 2, 14, 2.5); ctx.restore(); return;
    }
    const g = ctx.createRadialGradient(-4, -4, 2, 0, 0, 15); g.addColorStop(0, '#ffe9a8'); g.addColorStop(1, color || GOLD);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, 14, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = 'rgba(90,60,10,0.7)'; ctx.lineWidth = 2; ctx.stroke();
    ctx.fillStyle = 'rgba(90,60,10,0.85)'; ctx.font = X.sansF(900, 16); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('$', 0, 1);
    ctx.restore();
  }

  X.D.cine_flow = (ctx, it, k, age, info) => {
    const N = {};
    (it.nodes || []).forEach((n) => { N[n.id] = { w: 460, h: 160, ...n }; });
    (it.edges || []).forEach((e, i) => {                                        // 화살표 → 흐르는 동전
      const A = N[e.a], B = N[e.b];
      if (!A || !B) return;
      const a = age - when(info, e.t);
      if (a <= 0) return;
      const pth = path(A, B, e.bend), draw = eo(seg(a, 0, 0.7)), col = e.color || (e.back ? RED : YEL);
      ctx.save();
      ctx.strokeStyle = col; ctx.globalAlpha *= 0.85; ctx.lineWidth = 5; ctx.lineCap = 'round';
      if (e.dashed) ctx.setLineDash([16, 14]);
      ctx.beginPath(); const p0 = pth.p(0); ctx.moveTo(p0[0], p0[1]);
      for (let s = 1; s <= 30; s++) { const u = (s / 30) * draw; const q = pth.p(u); ctx.lineTo(q[0], q[1]); }
      ctx.stroke(); ctx.setLineDash([]);
      if (draw >= 1) {                                                          // 화살촉
        const q1 = pth.p(1), q0 = pth.p(0.96), ang = Math.atan2(q1[1] - q0[1], q1[0] - q0[0]);
        ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(q1[0] + Math.cos(ang) * 6, q1[1] + Math.sin(ang) * 6);
        ctx.lineTo(q1[0] - Math.cos(ang - 0.45) * 26, q1[1] - Math.sin(ang - 0.45) * 26); ctx.lineTo(q1[0] - Math.cos(ang + 0.45) * 26, q1[1] - Math.sin(ang + 0.45) * 26);
        ctx.closePath(); ctx.fill();
      }
      ctx.restore();
      if (e.label) X.text(ctx, e.label, pth.mid[0] + (e.lx || 0), pth.mid[1] + (e.ly == null ? -22 : e.ly), { font: 'sans', size: e.ls || 38, weight: 700, color: col, alpha: eo(seg(a, 0.4, 0.9)), stroke: 'rgba(0,0,0,0.7)' });
      if (a > 0.5) {                                                            // 동전이 길을 따라 계속 흐름 (속도 일정)
        const n = e.n == null ? 5 : e.n, sp = e.speed || 220, T = pth.len / sp;
        for (let j = 0; j < n; j++) {
          const u = (((a - 0.5) / T) + j / n) % 1, q = pth.p(u), fade = Math.min(1, u * 6, (1 - u) * 6);
          coin(ctx, q[0], q[1], e.kind || 'coin', e.coin, fade * Math.min(1, (a - 0.5) * 2));
        }
      }
    });
    Object.values(N).forEach((n) => {                                            // 상자
      const a = age - when(info, n.t);
      if (a <= 0) return;
      const e = eo(seg(a, 0, 0.45)), hot = n.hot != null && age >= when(info, n.hot);
      ctx.save(); ctx.translate(n.x, n.y); ctx.scale(0.85 + 0.15 * e, 0.85 + 0.15 * e); ctx.translate(-n.x, -n.y);
      box(ctx, n.x, n.y, n.w, n.h, n.s, n.sub, hot, e, n.img);
      ctx.restore();
    });
  };
  X.SELF.cine_flow = 0.6;

  // cine_page: 진짜 문서 지면(청문회 기록·의회 기록·법령·신문) — 그림을 w×h 로 깔고, 첫 형광펜 자리로 천천히 다가가며(zoom·kb),
  //   말하는 낱말(cue)에 맞춰 형광펜(mark)·빨간 네모(rect)·밑줄(line)이 그려짐. 진짜 자료로 셈(qa MEDIA).
  //   it.img · it.w(가로, 기본 1100) · it.h(없으면 그림 비율) · it.hl [{box:[x0,y0,x1,y1](그림 비율 0~1), t(cue|초), kind, color}] ·
  //   it.focus [x, y](그림 비율, 기본 첫 hl 가운데) · it.zoom [시작, 끝](기본 [1, 1.16]) · it.kb(초, 8) · it.paper(종이 바탕색, 기본 없음)
  X.D.cine_page = (ctx, it, k, age, info) => {
    const img = X.imgs[it.img], w = it.w || 1100, h = it.h || (img && img.width ? w * img.height / img.width : w * 1.3);
    const kb = M.ease.inOutSine(seg(age, 0, it.kb || 8)), zz = it.zoom || [1, 1.16], z = M.lerp(zz[0], zz[1], kb);
    const hl = it.hl || [], f0 = hl[0] ? hl[0].box : null;
    const f = it.focus || (f0 ? [(f0[0] + f0[2]) / 2, (f0[1] + f0[3]) / 2] : [0.5, 0.5]);
    const fx = (f[0] - 0.5) * w, fy = (f[1] - 0.5) * h;
    ctx.save();
    ctx.translate(-fx * (z - 1), -fy * (z - 1)); ctx.scale(z, z);
    X.shadowed(ctx, () => { ctx.fillStyle = it.paper || '#e9e4d6'; ctx.fillRect(-w / 2, -h / 2, w, h); }, { blur: 40, lift: 14, shadow: 'rgba(0,0,0,0.7)' });
    if (img && img.width) ctx.drawImage(img, -w / 2, -h / 2, w, h);
    hl.forEach((q) => {
      const a = age - when(info, q.t);
      if (a <= 0) return;
      const [x0, y0, x1, y1] = q.box, bx = -w / 2 + x0 * w, by = -h / 2 + y0 * h, bw = (x1 - x0) * w, bh = (y1 - y0) * h;
      const e = eo(seg(a, 0, q.dur || 0.7));
      if ((q.kind || 'mark') === 'mark') {                                     // 노란 형광펜: 왼→오로 칠해짐 (곱하기 → 글자는 그대로 보임)
        ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = q.color || 'rgba(255,214,60,0.75)';
        ctx.fillRect(bx - 6, by - 4, (bw + 12) * e, bh + 8); ctx.restore();
      } else if (q.kind === 'line') {
        ctx.fillStyle = q.color || RED; ctx.fillRect(bx, by + bh + 3, bw * e, 4);
      } else {                                                                  // 빨간 네모가 그려짐
        ctx.save(); ctx.strokeStyle = q.color || '#c4161c'; ctx.lineWidth = 5; ctx.lineJoin = 'round';
        const L = 2 * (bw + bh + 24), d = L * e; ctx.setLineDash([d, L]);
        ctx.strokeRect(bx - 12, by - 10, bw + 24, bh + 20); ctx.restore();
      }
    });
    ctx.restore();
  };
  X.SELF.cine_page = 0.6;

  X.D.cine_doc_ledger = (ctx, it, k, age, info) => {
    const w = it.w || 860, h = it.h || 700, pad = 56;
    X.shadowed(ctx, () => { ctx.fillStyle = '#ece6d6'; ctx.fillRect(-w / 2, -h / 2, w, h); }, { blur: 40, lift: 14, shadow: 'rgba(0,0,0,0.7)' });
    for (let y = -h / 2 + 150; y < h / 2 - 40; y += 58) { ctx.fillStyle = 'rgba(60,90,140,0.18)'; ctx.fillRect(-w / 2 + 20, y, w - 40, 2); }   // 장부 줄
    ctx.fillStyle = 'rgba(180,40,40,0.35)'; ctx.fillRect(w / 2 - 260, -h / 2 + 110, 2, h - 150);
    const ink = '#26231f';
    if (it.head) X.text(ctx, it.head, 0, -h / 2 + 76, { font: 'serif', size: it.hs || 44, weight: 800, color: ink, maxW: w - pad * 2 });
    if (it.sub) X.text(ctx, it.sub, 0, -h / 2 + 118, { font: 'serif', size: 26, weight: 600, color: '#4a453c', maxW: w - pad * 2 });
    let y = -h / 2 + 196;
    (it.rows || []).forEach(([l, v, t, red]) => {
      const a = age - when(info, t);
      if (a > 0) {
        const kk = Math.min(1, a / 0.9);
        X.typed(ctx, String(l), -w / 2 + pad, y, kk, { font: 'serif', size: 32, weight: 600, color: red ? '#7a1c16' : ink, align: 'left', maxW: w - 340 });
        if (v != null) X.text(ctx, String(v), w / 2 - pad, y, { font: 'serif', size: 34, weight: 800, color: red ? '#7a1c16' : ink, align: 'right', alpha: seg(a, 0.6, 0.9) });
      }
      y += 58;
    });
    if (it.total) {
      const [l, v, t] = it.total, a = age - when(info, t);
      if (a > 0) {
        ctx.fillStyle = '#26231f'; ctx.fillRect(-w / 2 + pad, h / 2 - 112, (w - pad * 2) * eo(seg(a, 0, 0.4)), 3);
        X.text(ctx, String(l), -w / 2 + pad, h / 2 - 62, { font: 'serif', size: 36, weight: 800, color: ink, align: 'left', alpha: seg(a, 0.2, 0.5) });
        const sc = 1.6 - 0.6 * M.ease.outBack(seg(a, 0.3, 0.6));
        ctx.save(); ctx.translate(w / 2 - pad, h / 2 - 62); ctx.scale(sc, sc);
        X.text(ctx, String(v), 0, 0, { font: 'serif', size: 46, weight: 900, color: '#b3121f', align: 'right', alpha: seg(a, 0.3, 0.45) });
        ctx.restore();
      }
    }
    X.text(ctx, it.note || '다시 짠 화면', w / 2 - 110, h / 2 - 20, { font: 'sans', size: 22, weight: 500, color: '#8a8478' });
  };
  X.SELF.cine_doc_ledger = 0.4;
})();
