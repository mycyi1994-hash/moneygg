// scenes/paper_openai_d.js — 오픈AI 편 화면 담당 D (5장) 가 더한 그림
// 조각 종류: oa_d_meter (위험 단계 반원 눈금 — 바늘이 단계를 따라 올라감) · oa_d_lock (자물쇠 — break 순간 깨짐) · oa_d_fog (위쪽 안개 띠) ·
//            oa_d_cal (한 달 달력 — 사건 날짜에 빨간 동그라미) · oa_d_term (에이전트 작업 창 — 줄이 차례로 타자) ·
//            oa_d_medal (메달 — 금·회색)
'use strict';
(() => {
  const X = M.PAPER, C = X.C, PI2 = Math.PI * 2;
  const RED = '#8a373a', NAVY = '#284161', PAPER = '#fbf8f1';
  const at = (info, v, d = 0) => (v == null ? d : info.at(v));
  const eo = (x) => 1 - Math.pow(1 - M.clamp(x), 3);

  // ---------------------------------------------------------------- 위험 단계 반원 눈금
  // it.labels [단계 글…] · it.r 반지름 · it.steps [[단계 번호, 시각]…] 바늘이 그 시각에 그 단계로 · it.title 아래 글
  X.D.oa_d_meter = (ctx, it, k, age, info) => {
    const labs = it.labels || ['낮음', '중간', '높음', '임계'], n = labs.length, r = it.r || 300;
    const cols = it.colors || ['#9fb3c8', '#c9a45c', '#c46a4a', '#8a373a'];
    labs.forEach((lab, i) => {
      const a0 = Math.PI + (i / n) * Math.PI, a1 = Math.PI + ((i + 1) / n) * Math.PI, e = eo((age - i * 0.12) / 0.35);
      if (e <= 0) return;
      ctx.save(); ctx.lineWidth = 64; ctx.strokeStyle = cols[i % cols.length]; ctx.globalAlpha = e;
      ctx.beginPath(); ctx.arc(0, 0, r, a0 + 0.02, a0 + 0.02 + (a1 - a0 - 0.04) * e); ctx.stroke(); ctx.restore();
      const am = (a0 + a1) / 2;
      X.text(ctx, lab, Math.cos(am) * (r + 92), Math.sin(am) * (r + 92) + 18, { font: 'serif', size: 50, color: i === n - 1 ? RED : C.ink, alpha: e });
    });
    let pos = 0;
    (it.steps || [[0, 0]]).forEach(([s, tm]) => { const a = age - at(info, tm, 0); if (a >= 0) pos = s + Math.min(0, -(1 - eo(a / 0.6))); });
    const st = (it.steps || [[0, 0]]).filter(([, tm]) => age >= at(info, tm, 0));
    let ang = Math.PI + (0.5 / n) * Math.PI;
    if (st.length) {
      const [s1, t1] = st[st.length - 1], prev = st.length > 1 ? st[st.length - 2][0] : 0, e = eo((age - at(info, t1, 0)) / 0.7);
      const p = prev + (s1 - prev) * e; ang = Math.PI + ((p + 0.5) / n) * Math.PI;
    }
    ctx.save(); ctx.rotate(ang); ctx.fillStyle = C.ink; ctx.beginPath(); ctx.moveTo(0, -10); ctx.lineTo(r - 40, 0); ctx.lineTo(0, 10); ctx.closePath(); ctx.fill(); ctx.restore();
    ctx.fillStyle = PAPER; ctx.beginPath(); ctx.arc(0, 0, 26, 0, PI2); ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = C.ink; ctx.stroke();
    if (it.title) X.text(ctx, it.title, 0, 96, { font: 'hand', size: 48, color: C.ink });
  };
  X.SELF.oa_d_meter = 0.6;

  // ---------------------------------------------------------------- 자물쇠 (break 순간 고리가 튀고 몸통에 금)
  // it.break 깨지는 시각(cue|초) · it.size 배율은 s
  X.D.oa_d_lock = (ctx, it, k, age, info) => {
    const b = it.break == null ? 1e9 : info.at(it.break), e = eo((age - b) / 0.35), broken = age >= b;
    const sh = broken ? -36 * e : 0, rot = broken ? -0.5 * e : 0;
    ctx.save(); X.ink(ctx, { width: 9, color: C.ink });
    ctx.save(); ctx.translate(-50, -40 + sh); ctx.rotate(rot); ctx.translate(50, 0);
    ctx.beginPath(); ctx.moveTo(-50, 0); ctx.lineTo(-50, -50); ctx.arc(0, -50, 50, Math.PI, 0); ctx.lineTo(50, broken ? -20 : 0); ctx.stroke(); ctx.restore();
    ctx.fillStyle = broken ? '#d9b9b4' : '#c9a45c'; ctx.beginPath(); ctx.roundRect(-80, -40, 160, 130, 16); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(0, 14, 13, 0, PI2); ctx.fill(); ctx.fillRect(-5, 14, 10, 34);
    if (broken) {
      ctx.strokeStyle = RED; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-20, -40); ctx.lineTo(4 * e, 0); ctx.lineTo(-18, 34 * e); ctx.lineTo(10, 88 * e); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.oa_d_lock = 0.4;

  // ---------------------------------------------------------------- 위쪽 안개 띠 (패널 위쪽이 흐려짐, 천천히 흐름)
  // it.h 띠 높이 · it.a 진하기 (0.8) — 화면 고정으로 쓰는 게 좋음 (depth 0, x 960, y 0)
  X.D.oa_d_fog = (ctx, it, k, age) => {
    const w = it.w || 1920, h = it.h || 360, a = (it.a || 0.8) * eo(k);
    const g = ctx.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, `rgba(247,244,236,${a})`); g.addColorStop(0.6, `rgba(247,244,236,${a * 0.55})`); g.addColorStop(1, 'rgba(247,244,236,0)');
    ctx.fillStyle = g; ctx.fillRect(-w / 2, 0, w, h);
    ctx.save(); ctx.globalAlpha = a * 0.5;
    for (let i = 0; i < 7; i++) {
      const x = -w / 2 + ((i * 310 + age * 30) % (w + 400)) - 200, y = 60 + (i % 3) * 70;
      const rg = ctx.createRadialGradient(x, y, 0, x, y, 220); rg.addColorStop(0, 'rgba(255,255,255,0.8)'); rg.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = rg; ctx.fillRect(x - 220, y - 220, 440, 440);
    }
    ctx.restore();
  };
  X.SELF.oa_d_fog = 1.0;

  // ---------------------------------------------------------------- 한 달 달력 (칸이 차례로 깔리고, 사건 날짜에 빨간 동그라미 + 짧은 글)
  // it.first 1일의 요일(0=일) · it.days 날 수 · it.cw/ch 칸 크기 · it.ev [[날, 글, 시각(cue|초)]…] · it.title 위 글 · it.mark 마지막 '?' 날들을 흔듦(시각)
  X.D.oa_d_cal = (ctx, it, k, age, info) => {
    const first = it.first || 0, days = it.days || 30, cw = it.cw || 190, ch = it.ch || 104, rows = Math.ceil((first + days) / 7);
    const W = cw * 7, H = ch * rows, x0 = -W / 2, y0 = -H / 2 + 40, dark = info.dark;
    const ink = dark ? '#efece3' : C.ink, sub = dark ? 'rgba(239,236,227,0.55)' : C.gray, line = dark ? 'rgba(239,236,227,0.28)' : 'rgba(35,54,94,0.35)';
    ['일', '월', '화', '수', '목', '금', '토'].forEach((d, i) => X.text(ctx, d, x0 + cw * (i + 0.5), y0 - 34, { font: 'hand', size: 40, color: i === 0 ? '#ff6b6b' : sub, alpha: eo(age / 0.4) }));
    for (let d = 1; d <= days; d++) {
      const c = (first + d - 1) % 7, r = Math.floor((first + d - 1) / 7), e = eo((age - 0.015 * d) / 0.3);
      if (e <= 0) continue;
      const cx = x0 + cw * c, cy = y0 + ch * r;
      ctx.save(); ctx.globalAlpha *= e; ctx.strokeStyle = line; ctx.lineWidth = 2; ctx.strokeRect(cx + 4, cy + 4, cw - 8, ch - 8);
      ctx.restore();
      X.text(ctx, String(d), cx + 34, cy + 36, { font: 'serif', size: 40, color: c === 0 ? '#ff6b6b' : ink, alpha: e });
    }
    (it.ev || []).forEach(([d, lab, tm], j) => {
      const a = age - at(info, tm, 0); if (a < 0) return;
      const c = (first + d - 1) % 7, r = Math.floor((first + d - 1) / 7), cx = x0 + cw * c, cy = y0 + ch * r, e = eo(a / 0.35);
      ctx.save(); ctx.strokeStyle = '#e0383c'; ctx.lineWidth = 7; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.ellipse(cx + 34, cy + 38, 30, 30, 0, -1.4, -1.4 + PI2 * e); ctx.stroke(); ctx.restore();
      if (lab) {
        const q = lab === '?', wob = q && it.mark != null && age >= at(info, it.mark, 1e9) ? Math.sin((age - at(info, it.mark, 0)) * 9 + j) * 0.12 : 0;
        X.text(ctx, lab, cx + cw / 2 + (q ? 30 : 12), cy + ch - 26, { font: 'hand', size: q ? 56 : 40, color: q ? '#ff6b6b' : '#f6e27c', alpha: e, rot: wob, maxW: cw - 16 });
      }
    });
    if (it.title) X.text(ctx, it.title, 0, y0 - 100, { font: 'serif', size: 86, color: ink, alpha: eo(age / 0.4) });
  };
  X.SELF.oa_d_cal = 0.8;

  // ---------------------------------------------------------------- 에이전트 작업 창 (어두운 창, 제목 줄 + 줄마다 타자, 끝에 깜빡이는 커서)
  // it.w/h 창 크기 · it.title 제목 줄 글 · it.lines [[글, 시각(cue|초), 색?]…] · it.size 글자 크기(44) · it.cps 타자 속도(초당 글자)
  X.D.oa_d_term = (ctx, it, k, age, info) => {
    const w = it.w || 640, h = it.h || 380, sz = it.size || 44, cps = it.cps || 22, e = eo(age / 0.35);
    ctx.save(); ctx.globalAlpha *= e;
    X.shadowed(ctx, () => { ctx.fillStyle = '#1d2129'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 18); ctx.fill(); }, { blur: 16, lift: 8 });
    ctx.fillStyle = '#2d333d'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, 62, [18, 18, 0, 0]); ctx.fill();
    ['#e0605a', '#e0b24a', '#5fb35f'].forEach((c, i) => { ctx.fillStyle = c; ctx.beginPath(); ctx.arc(-w / 2 + 34 + i * 30, -h / 2 + 31, 9, 0, PI2); ctx.fill(); });
    if (it.title) X.text(ctx, it.title, 0, -h / 2 + 44, { font: 'sans', size: 36, color: '#c7ccd6' });
    let last = null;
    (it.lines || []).forEach(([s, tm, col], i) => {
      const a = age - at(info, tm, 0.3 + i * 0.6); if (a < 0) return;
      const n = Math.min(Array.from(s).length, Math.floor(a * cps) + 1), part = Array.from(s).slice(0, n).join('');
      const y = -h / 2 + 62 + sz * 1.0 + i * sz * 1.45;
      const tw = X.text(ctx, part, -w / 2 + 34, y, { font: 'sans', size: sz, color: col || '#9be29b', align: 'left', maxW: w - 90 });
      last = [tw, y];
    });
    if (last && Math.floor(age * 2) % 2 === 0) { ctx.fillStyle = '#9be29b'; ctx.fillRect(-w / 2 + 42 + last[0], last[1] - sz * 0.75, sz * 0.45, sz * 0.85); }
    ctx.restore();
  };
  X.SELF.oa_d_term = 0.4;

  // ---------------------------------------------------------------- 메달 (리본 두 갈래 + 둥근 메달, it.gray = 회색(놓친 메달), it.label 가운데 글)
  X.D.oa_d_medal = (ctx, it, k, age) => {
    const g = !it.gray, r = it.r || 110;
    ctx.save();
    [[-1, g ? '#8a373a' : '#8c8c8c'], [1, g ? '#284161' : '#a8a8a8']].forEach(([sd, c]) => {
      ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(sd * 18, -r * 0.7); ctx.lineTo(sd * 70, -r * 2.1); ctx.lineTo(sd * 140, -r * 2.1); ctx.lineTo(sd * 70, -r * 0.6); ctx.closePath(); ctx.fill();
    });
    X.shadowed(ctx, () => {
      const gr = ctx.createRadialGradient(-r * 0.3, -r * 0.3, r * 0.1, 0, 0, r);
      gr.addColorStop(0, g ? '#fff1a8' : '#efefef'); gr.addColorStop(0.55, g ? '#e1b43c' : '#b9b9b9'); gr.addColorStop(1, g ? '#a8781c' : '#7d7d7d');
      ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(0, 0, r, 0, PI2); ctx.fill();
    }, { blur: 14, lift: 6 });
    ctx.lineWidth = 6; ctx.strokeStyle = g ? '#8a6414' : '#6a6a6a'; ctx.beginPath(); ctx.arc(0, 0, r * 0.78, 0, PI2); ctx.stroke();
    if (it.label) X.text(ctx, it.label, 0, r * 0.2, { font: 'serif', size: it.ls || 72, color: g ? '#5a3d05' : '#4a4a4a' });
    if (g) {                                                   // 반짝임 한 번 지나감
      const sh = ((age * 0.6) % 1.6) - 0.3;
      if (sh > 0 && sh < 1) { ctx.save(); ctx.beginPath(); ctx.arc(0, 0, r, 0, PI2); ctx.clip(); ctx.globalAlpha = 0.45;
        ctx.fillStyle = '#ffffff'; ctx.rotate(-0.5); ctx.fillRect(-r * 1.4 + sh * r * 2.8, -r * 1.5, r * 0.28, r * 3); ctx.restore(); }
    }
    ctx.restore();
  };
})();
