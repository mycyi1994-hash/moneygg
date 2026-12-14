// 앤트로픽 편 화면 담당 c 전용 조각 (5장 '오후 5시의 시한' · 6장 '연습이라고 믿은 AI'): 이름은 모두 nxanc_ 로 시작, eps/_an_vis_c.py 에서 씀.
// 공통 조각은 paper_noir.js · 오픈AI 편(paper_noir_g*.js · _h*.js)·엔비디아 편(paper_noir_nv*.js) 조각도 이름 그대로 불러 씀 (고치지 않음).
// 좌표: ctx 는 이미 (it.x, it.y) 로 옮겨져 있음. 절대 좌표를 받는 조각은 it.x, it.y 를 빼서 씀. cue 시각은 info.at('이름') (조각 시작 기준 초).
// 엔진이 it.s · it.sc(숫자) 로 조각 전체를 키우므로 크기 값은 r · w · h · lsz 같은 다른 이름을 씀. 번쩍임 없음 — 빛은 0.3초 넘게 천천히 번짐.
//   5장  nxanc_clock  분필 시계 (실제 시각으로 바늘이 감 · 붉은 시한 눈금 · 남은 시간 붉은 부채꼴)                     (k56 · k59 · k70)
//        nxanc_note   어두운 쪽지 (날짜 · 출처 · 붉은 '보도' 꼬리표)                                               (여러 비트)
//        nxanc_floor  원근 바닥에 선이 그어짐 (글이 선 위에 새겨짐) · 멀리서 멈춘 작은 불빛                         (k57)
//        nxanc_scale  저울: 쪽지·재판관 머리가 접시에 올라 기울거나 흔들림                                          (k58 · k64)
//        nxanc_stamp  서류 위로 도장이 내려와 '공급망 위험' 붉은 자국 · 둘레 거래처 선이 끊김 · 작은 자국만(inkOnly) (k61 · k65)
//        nxanc_scroll 펼쳐지는 분필 두루마리 (예비 — k60 은 3장 담당 b 의 nxanb_scroll 을 씀)
//        nxanc_gavel  분필 법봉이 내려침 (받침에서 금빛 물결이 천천히 퍼짐)                                        (k62)
//        nxanc_stairs 기업가치 계단 막대 (앞 막대는 처음부터, 새 막대는 금빛으로 솟음) · 사이 도장 자국 · 화살표 · 꼭대기 불빛 (k65 · k67)
//        nxanc_rise   가파르게 솟는 선 그래프 (점이 나타날 때마다 선이 이어짐)                                    (k66)
//        nxanc_wire   끊겼던 선이 다시 이어짐 (회사 ↔ 기둥 건물) · 둘레 기관 점이 하나씩 켜짐                      (k113)
//   6장  nxanc_code   코드 벽 (줄이 쳐짐) · 붉은 취약점 표시가 퍼짐 · 금빛 벌레 하나                                (k68)
//        nxanc_night  밤 창문(달이 지고 해가 뜸) · 책상 위 화면에 코드가 저절로 채워짐 · 끝에 금빛 체크              (k69)
//        nxanc_locks  큰 자물쇠 하나 → 열린 자물쇠 12개(이름표) → 차례로 잠김                                      (k103)
//        nxanc_lights 지도 위 사용자 불빛: 한꺼번에 꺼짐 · 서→동 물결로 다시 켜짐                                  (k70 · k120)
//        nxanc_shield 큰 방패에 가는 금 하나 · 아래로 수많은 사람 점                                                (k71)
//        nxanc_logs   기록 줄이 흘러내리다 멈추고 세 줄만 낮은 빨강                                                (k72)
//        nxanc_yard   ★ '연습장' 울타리 · 틈으로 선이 새어 나가 진짜 건물 세 채 · 열쇠 · 틈에서 멈춘 점 · 등불       (k73 · k107, 8장 k118 에서 다시 부름)
//                     다시 부를 때: I("nxanc_yard", t, x=…, y=…, pre=True, lab=True, s=0.45 (엔진 크기), lamp=True|cue) — 조각 폭 약 1,300 × 높이 560 (가운데 기준)
//        nxanc_shelf  공개 저장소 서가에 덫 상자가 꽂힘 · 한 시간 고리 · 15갈래 선이 컴퓨터 15대로                  (k114)
//        nxanc_steps  (예비) 와이파이 예시 네 칸 → ③ 금빛 · ④ 빔 · '아직 가상' 쪽지 — k74 는 3장 담당 b 의 nxanb_wifi 를 다시 부름
//        nxanc_codebox 같은 코드 상자 + 걸리는 시간 막대가 1/배수로 줄어듦 · who='human' 이면 분필 사람             (k105 · k106)
//        nxanc_net    신경망 빛 알갱이가 점점 빨라짐 (v0 → v1)                                                     (k67)
(() => {
  const X = M.PAPER, D = X.D, seg = M.seg, TAU = Math.PI * 2, PI = Math.PI, E = M.ease;
  const GOLD = '#e8c75a', IVORY = '#efe8d8', RED = '#d0655b', LIGHT = '#f3efe6', GRAY = '#a7a296';
  const CH = 'rgba(239,232,216,0.92)';
  const RGB = { gold: '232,199,90', red: '208,101,91', ivory: '239,232,216', warm: '255,226,160' };
  const tt = (info, v, d) => (v == null ? d : typeof v === 'string' && info && info.at ? info.at(v) : v);
  const fade = (age, d) => Math.min(1, Math.max(0, age / (d || 0.5)));
  const chalk = (ctx, col, w, blur, sc) => { ctx.strokeStyle = col || CH; ctx.lineWidth = w || 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowBlur = blur == null ? 9 : blur; ctx.shadowColor = sc || 'rgba(240,226,196,0.35)'; };
  const glow = (ctx, x, y, r, a, rgb) => {
    if (a <= 0 || r <= 0) return;
    const c = rgb || RGB.warm, g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${c},${a})`); g.addColorStop(1, `rgba(${c},0)`);
    ctx.save(); ctx.shadowBlur = 0; ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); ctx.restore();
  };
  const poly = (ctx, pts) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); };
  const plen = (ps) => { let l = 0; for (let i = 1; i < ps.length; i++) l += Math.hypot(ps[i][0] - ps[i - 1][0], ps[i][1] - ps[i - 1][1]); return l; };
  const part = (ctx, pts, p) => {                                   // 꺾은선을 p(0~1) 만큼 그리고 머리 위치를 돌려줌
    if (pts.length < 2 || p <= 0) return pts[0];
    let bud = plen(pts) * Math.min(1, p), hx = pts[0][0], hy = pts[0][1];
    ctx.beginPath(); ctx.moveTo(hx, hy);
    for (let i = 1; i < pts.length && bud > 0; i++) {
      const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]), u = Math.min(1, bud / Math.max(1e-6, l));
      hx = M.lerp(pts[i - 1][0], pts[i][0], u); hy = M.lerp(pts[i - 1][1], pts[i][1], u); ctx.lineTo(hx, hy); bud -= l;
    }
    ctx.stroke(); return [hx, hy];
  };
  const at = (pts, p) => {                                          // 꺾은선 위 p(0~1) 지점
    let bud = plen(pts) * Math.max(0, Math.min(1, p));
    for (let i = 1; i < pts.length; i++) {
      const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
      if (bud <= l) { const u = bud / Math.max(1e-6, l); return [M.lerp(pts[i - 1][0], pts[i][0], u), M.lerp(pts[i - 1][1], pts[i][1], u)]; }
      bud -= l;
    }
    return pts[pts.length - 1];
  };
  const say = (ctx, s, x, y, o) => X.text(ctx, s, x, y, Object.assign({ font: 'hand', size: 40, color: LIGHT }, o || {}));
  const rr = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
  const hash = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
  const spring = (x) => (x <= 0 ? 0 : 1 - Math.exp(-x * 3.2) * (Math.cos(x * 8) + 0.4 * Math.sin(x * 8)));

  // ================================================================ 분필 시계 (실제 시각)
  // it: r · from [시, 분] · to [시, 분] · go(cue|초) 바늘이 움직이기 시작 · gdur · mark 시한(정수 시, 붉은 눈금) · gap true 면 지금 → 시한 사이 붉은 부채꼴 · draw
  D.nxanc_clock = (ctx, it, k, age, info) => {
    const R = it.r || 160, p = E.inOutSine(seg(age, 0, it.draw || 0.9)), tg = tt(info, it.go, 0.6), u = E.inOutCubic(seg(age, tg, tg + (it.gdur || 1.4)));
    const f = it.from || [12, 0], to = it.to || f, mm = M.lerp(f[0] * 60 + f[1], to[0] * 60 + to[1], u);
    const ha = -PI / 2 + ((mm / 60) % 12) / 12 * TAU, ma = -PI / 2 + (mm % 60) / 60 * TAU;
    ctx.save(); ctx.globalAlpha *= fade(age, 0.4);
    ctx.fillStyle = 'rgba(12,13,17,0.86)'; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fill();
    if (it.mark != null) {
      const a = -PI / 2 + (it.mark % 12) / 12 * TAU, gp = E.inOutSine(seg(age, tg + (it.gdur || 1.4) * 0.6, tg + (it.gdur || 1.4) + 0.8));
      if (it.gap && gp > 0) {
        let a1 = a; while (a1 < ha) a1 += TAU;
        ctx.fillStyle = `rgba(208,101,91,${0.24 * gp})`; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R * 0.9, ha, a1); ctx.closePath(); ctx.fill();
      }
      glow(ctx, Math.cos(a) * R * 0.86, Math.sin(a) * R * 0.86, R * 0.3, 0.32 * p, RGB.red);
      chalk(ctx, RED, Math.max(5, R * 0.05), 12, 'rgba(208,101,91,0.7)');
      if (p > 0.5) poly(ctx, [[Math.cos(a) * R * 0.66, Math.sin(a) * R * 0.66], [Math.cos(a) * R * 0.97, Math.sin(a) * R * 0.97]]);
    }
    chalk(ctx, CH, Math.max(3, R * 0.03), 12); ctx.beginPath(); ctx.arc(0, 0, R, -PI / 2, -PI / 2 + TAU * p); ctx.stroke();
    for (let i = 0; i < 12; i++) {
      if ((it.mark != null && i === it.mark % 12) || p < i / 12) continue;
      const a = -PI / 2 + (i / 12) * TAU, r0 = i % 3 ? 0.86 : 0.78;
      chalk(ctx, 'rgba(239,232,216,0.8)', i % 3 ? 3 : 5, 6);
      poly(ctx, [[Math.cos(a) * R * r0, Math.sin(a) * R * r0], [Math.cos(a) * R * 0.96, Math.sin(a) * R * 0.96]]);
    }
    const hp = seg(age, 0.4, 0.9);
    if (hp > 0) {
      ctx.globalAlpha *= hp;
      chalk(ctx, GOLD, Math.max(6, R * 0.055), 14, 'rgba(232,199,90,0.7)'); poly(ctx, [[0, 0], [Math.cos(ha) * R * 0.52, Math.sin(ha) * R * 0.52]]);
      chalk(ctx, IVORY, Math.max(3.5, R * 0.03), 8); poly(ctx, [[0, 0], [Math.cos(ma) * R * 0.82, Math.sin(ma) * R * 0.82]]);
      ctx.shadowBlur = 0; ctx.fillStyle = IVORY; ctx.beginPath(); ctx.arc(0, 0, Math.max(6, R * 0.05), 0, TAU); ctx.fill();
    }
    ctx.restore();
  };
  X.SELF.nxanc_clock = 0.01;

  // ================================================================ 어두운 쪽지
  // it: lines [[글, 크기, 색, 글꼴]] · w h · rot · tag 붉은 꼬리표 글(예 '보도') · fin · pin false 면 금빛 핀 없음 · fill 바탕색
  D.nxanc_note = (ctx, it, k, age, info) => {
    const w = it.w || 420, h = it.h || 150, a = E.outCubic(seg(age, 0, it.fin || 0.5)); if (a <= 0) return;
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(0, (1 - a) * -24); ctx.rotate(it.rot == null ? -0.02 : it.rot);
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 10; ctx.fillStyle = it.fill || '#17181d'; rr(ctx, -w / 2, -h / 2, w, h, 10); ctx.fill(); ctx.restore();
    chalk(ctx, it.edge || 'rgba(239,232,216,0.5)', 2, 4); rr(ctx, -w / 2, -h / 2, w, h, 10); ctx.stroke();
    if (it.pin !== false) { glow(ctx, 0, -h / 2 + 12, 16, 0.6, RGB.gold); ctx.fillStyle = GOLD; ctx.beginPath(); ctx.arc(0, -h / 2 + 12, 4, 0, TAU); ctx.fill(); }
    const L = it.lines || [], tot = L.reduce((s, l) => s + (l[1] || 40) * 1.25, 0);
    let y = -tot / 2 + 4;
    L.forEach(([s, sz, col, font]) => { const size = sz || 40; y += size * 0.95; say(ctx, s, 0, y, { size, color: col || LIGHT, font: font || 'hand', weight: font === 'sans' ? 700 : 800 }); y += size * 0.3; });
    if (it.tag) {
      ctx.save(); ctx.translate(w / 2 - 16, -h / 2 + 2); ctx.rotate(0.1);
      const tw = it.tag.length * 36 + 34; ctx.fillStyle = 'rgba(176,64,54,0.95)'; rr(ctx, -tw, -26, tw, 52, 8); ctx.fill();
      say(ctx, it.tag, -tw / 2, 12, { font: 'sans', weight: 800, size: 34, color: '#fff3ea' }); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxanc_note = 0.01;

  // ================================================================ 원근 바닥에 그어지는 선
  // it: hy 지평선 y · bot 바닥 y · W 바닥 반폭 · lines [[y, 글, cue|초, 'red'|'gold', 글 크기]] · dot [cue|초, 시작 y, 멈춘 y] 작은 불빛
  D.nxanc_floor = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, hy = it.hy == null ? -220 : it.hy, bot = it.bot == null ? 300 : it.bot, W = it.W || 900, H = bot - hy;
    const half = (y) => W * Math.max(0, (y - hy) / H);
    ctx.save(); ctx.globalAlpha *= E.outCubic(seg(age, 0, 1.0));
    ctx.save(); ctx.beginPath(); ctx.rect(-W * 1.5, hy, W * 3, H + 30); ctx.clip();
    chalk(ctx, 'rgba(239,232,216,0.12)', 1.6, 0);
    for (let i = -8; i <= 8; i++) poly(ctx, [[0, hy], [W * i / 8 * 1.5, bot + 40]]);
    const off = (t * 0.05) % 1;
    for (let j = 0; j < 9; j++) { const d = ((j + off) / 9) ** 2, y = hy + H * d; ctx.strokeStyle = `rgba(239,232,216,${0.04 + 0.12 * d})`; poly(ctx, [[-half(y) * 1.5, y], [half(y) * 1.5, y]]); }
    ctx.restore();
    chalk(ctx, 'rgba(239,232,216,0.25)', 2, 0); poly(ctx, [[-W * 1.2, hy], [W * 1.2, hy]]);
    if (it.dot) {
      const [dc, y0, y1] = it.dot, t0 = tt(info, dc, 0), dp = seg(age, t0, t0 + 0.6);
      if (dp > 0) { const y = M.lerp(y0, y1, E.outCubic(seg(age, t0, t0 + 3.0))), r = 5 + 9 * (y - hy) / H, fl = 0.9 + 0.1 * Math.sin(t * 2.3);
        glow(ctx, 0, y - r, r * 7, 0.45 * dp * fl); ctx.fillStyle = `rgba(255,240,200,${dp})`; ctx.beginPath(); ctx.arc(0, y - r, r, 0, TAU); ctx.fill(); }
    }
    (it.lines || []).forEach(([y, s, cue, col, fs]) => {
      const t0 = tt(info, cue, 1), pl = E.inOutSine(seg(age, t0, t0 + 0.9)); if (pl <= 0) return;
      const hw = half(y), rgb = col === 'gold' ? RGB.gold : RGB.red, dep = (y - hy) / H;
      glow(ctx, 0, y, hw * 0.6, 0.08 * pl, rgb);
      chalk(ctx, `rgba(${rgb},0.95)`, 3 + 6 * dep, 16, `rgba(${rgb},0.8)`); poly(ctx, [[-hw, y], [-hw + 2 * hw * pl, y]]);
      const ta = seg(age, t0 + 0.4, t0 + 1.0);
      if (s && ta > 0) { ctx.shadowBlur = 0; say(ctx, s, 0, y - 20 - 10 * dep, { font: 'serif', size: fs || Math.round(44 + 26 * dep), color: col === 'gold' ? GOLD : LIGHT, alpha: ta }); }
    });
    ctx.restore();
  };
  X.SELF.nxanc_floor = 0.01;

  // ================================================================ 저울 (쪽지 · 재판관 머리)
  // it: bl 팔 반 길이 · post 기둥 · str 줄 · pan 접시 반폭 · mx 최대 기울기
  //     notes [[쪽 -1|1, 글, cue|초, 'red'|'gold'|'ivory', 무게]] · heads [[쪽, cue|초]] · under [[쪽, 글, cue|초, 색]] 접시 아래 글 · wob [cue|초, 진폭, 주기] 계속 흔들림 · lc [글, cue|초, 색] 기둥 위
  D.nxanc_scale = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, bl = it.bl || 360, Hp = it.post || 380, sl = it.str || 150, pr = it.pan || 130, mx = it.mx || 0.2;
    const items = [];
    (it.notes || []).forEach(([sd, s, cue, col, w]) => items.push(['n', sd, s, tt(info, cue, 1), col, w == null ? 1 : w]));
    (it.heads || []).forEach(([sd, cue]) => items.push(['h', sd, null, tt(info, cue, 1), null, 1]));
    items.sort((a, b) => a[3] - b[3]);
    let raw = 0; items.forEach(([, sd, , t0, , w]) => { raw += sd * w * spring(age - t0 - 0.35); });
    let ang = -mx * Math.tanh(raw * 0.6);
    if (it.wob) { const [wc, amp, per] = it.wob, t0 = tt(info, wc, 1), wp = seg(age, t0, t0 + 1.2); ang += (amp || 0.08) * wp * Math.sin((age - t0) * TAU / (per || 1.6)); }
    ctx.save(); ctx.globalAlpha *= E.outCubic(seg(age, 0, 0.8));
    chalk(ctx, CH, 6, 12);
    poly(ctx, [[0, 0], [0, Hp]]); poly(ctx, [[-130, Hp], [130, Hp]]); poly(ctx, [[-30, Hp], [0, Hp - 40], [30, Hp]]);
    const ends = [-1, 1].map((sd) => [Math.cos(ang) * bl * sd, Math.sin(ang) * bl * sd]);
    poly(ctx, [ends[0], ends[1]]);
    ctx.fillStyle = IVORY; ctx.shadowBlur = 0; ctx.beginPath(); ctx.arc(0, 0, 11, 0, TAU); ctx.fill();
    const pans = ends.map(([ex, ey]) => {
      const py = ey + sl; chalk(ctx, CH, 2.5, 6);
      poly(ctx, [[ex, ey], [ex - pr * 0.8, py]]); poly(ctx, [[ex, ey], [ex + pr * 0.8, py]]);
      chalk(ctx, CH, 6, 10); ctx.beginPath(); ctx.ellipse(ex, py, pr, pr * 0.22, 0, 0, PI); ctx.stroke(); poly(ctx, [[ex - pr, py], [ex + pr, py]]);
      return [ex, py];
    });
    const cnt = { '-1': 0, 1: 0 }, hcnt = { '-1': 0, 1: 0 };
    items.forEach(([kind, sd, s, t0, col]) => {
      const f = seg(age, t0, t0 + 0.35); if (f <= 0) return;
      const [px, py] = pans[sd < 0 ? 0 : 1];
      if (kind === 'n') {
        const i = cnt[sd]++, fs = 42, tw = s.length * fs * 0.95 + 44, ch = 70, yy = py - ch / 2 - 6 - i * (ch + 10) - hcnt[sd] * 0, y = M.lerp(yy - 380, yy, E.inCubic(f));
        const rgb = col === 'gold' ? RGB.gold : col === 'red' ? RGB.red : RGB.ivory;
        ctx.save(); ctx.globalAlpha *= Math.min(1, f * 2); ctx.translate(px, y); ctx.rotate(sd * 0.03);
        ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 16; ctx.fillStyle = '#18191e'; rr(ctx, -tw / 2, -ch / 2, tw, ch, 8); ctx.fill();
        chalk(ctx, `rgba(${rgb},0.9)`, 2.5, 8, `rgba(${rgb},0.5)`); rr(ctx, -tw / 2, -ch / 2, tw, ch, 8); ctx.stroke();
        ctx.shadowBlur = 0; say(ctx, s, 0, fs * 0.36, { font: 'serif', size: fs, color: `rgb(${rgb})` }); ctx.restore();
      } else {
        const i = hcnt[sd]++, hx = px + (i - 0.5) * 62 * (sd < 0 ? 1 : 0) , hyy = py - 8, y = M.lerp(hyy - 360, hyy, E.inCubic(f));
        ctx.save(); ctx.globalAlpha *= Math.min(1, f * 2); chalk(ctx, CH, 3.5, 8);
        ctx.beginPath(); ctx.arc(hx, y - 62, 20, 0, TAU); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(hx - 30, y - 4); ctx.quadraticCurveTo(hx - 28, y - 38, hx, y - 38); ctx.quadraticCurveTo(hx + 28, y - 38, hx + 30, y - 4); ctx.stroke();
        ctx.restore();
      }
    });
    (it.under || []).forEach(([sd, s, cue, col]) => {
      const t0 = tt(info, cue, 0), ua = seg(age, t0, t0 + 0.5); if (ua <= 0) return;
      const [px, py] = pans[sd < 0 ? 0 : 1]; say(ctx, s, px, py + 78, { size: 44, color: col || LIGHT, alpha: ua });
    });
    if (it.lc) { const [s, cue, col] = it.lc, t0 = tt(info, cue, 0), la = seg(age, t0, t0 + 0.5); if (la > 0) say(ctx, s, 0, -70, { font: 'serif', size: 88, color: col || GOLD, alpha: la }); }
    ctx.restore();
  };
  X.SELF.nxanc_scale = 0.01;

  // ================================================================ 도장 '공급망 위험'
  // it: card [w, h, 글] 가운데 분필 서류 · at(cue|초) 도장이 내려와 찍힘 · s1 · s2 · sw sh 자국 크기 · rot
  //     links n 둘레 거래처 점 · lr 반지름 · cut(cue|초) 선이 가운데서 끊기고 점이 어두워짐 · inkOnly true 면 자국만(처음부터)
  D.nxanc_stamp = (ctx, it, k, age, info) => {
    const ta = tt(info, it.at, 1), tc = tt(info, it.cut, 1e9), card = it.card || [0, 0, ''], sw = it.sw || 520, sh = it.sh || 190;
    ctx.save(); ctx.globalAlpha *= E.outCubic(seg(age, 0, it.inkOnly ? 0.3 : 0.6));
    if (it.links) {
      const n = it.links, R = it.lr || 330;
      for (let i = 0; i < n; i++) {
        const an = (i + 0.5) / n * TAU + 0.2, dx = Math.cos(an) * R * 1.35, dy = Math.sin(an) * R * 0.78, cp = E.inOutSine(seg(age, tc + i * 0.04, tc + 0.7 + i * 0.04));
        const sx = Math.cos(an) * (card[0] * 0.55), sy = Math.sin(an) * (card[1] * 0.55), mxp = (sx + dx) / 2, myp = (sy + dy) / 2, g = 0.5 * cp;
        chalk(ctx, `rgba(239,232,216,${0.45 * (1 - 0.7 * cp)})`, 2.5, 4);
        poly(ctx, [[sx, sy], [M.lerp(mxp, sx, g), M.lerp(myp, sy, g)]]); poly(ctx, [[M.lerp(mxp, dx, g), M.lerp(myp, dy, g)], [dx, dy]]);
        ctx.shadowBlur = 0; ctx.fillStyle = cp > 0 ? `rgba(${Math.round(M.lerp(239, 120, cp))},${Math.round(M.lerp(232, 116, cp))},${Math.round(M.lerp(216, 110, cp))},0.9)` : 'rgba(239,232,216,0.9)';
        ctx.fillRect(dx - 13, dy - 11, 26, 22); ctx.fillStyle = 'rgba(14,15,18,0.9)'; ctx.fillRect(dx - 7, dy - 5, 5, 5); ctx.fillRect(dx + 2, dy - 5, 5, 5);
      }
    }
    if (card[0]) {
      const [cw, chh, cs] = card;
      ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 24; ctx.fillStyle = '#1a1b20'; rr(ctx, -cw / 2, -chh / 2, cw, chh, 10); ctx.fill(); ctx.restore();
      chalk(ctx, CH, 3, 8); rr(ctx, -cw / 2, -chh / 2, cw, chh, 10); ctx.stroke();
      ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(239,232,216,0.22)';
      for (let i = 0; i < 6; i++) ctx.fillRect(-cw / 2 + 40, -chh / 2 + 110 + i * 34, (cw - 80) * (i % 3 === 2 ? 0.6 : 0.95), 7);
      if (cs) say(ctx, cs, 0, -chh / 2 + 70, { font: 'serif', size: 46, color: LIGHT });
    }
    const ink = it.inkOnly ? 1 : seg(age, ta + 0.33, ta + 0.5);
    if (ink > 0) {
      ctx.save(); ctx.rotate(it.rot == null ? -0.07 : it.rot); ctx.globalAlpha *= ink * 0.92; ctx.shadowBlur = 0;
      ctx.strokeStyle = '#c4473a'; ctx.lineWidth = Math.max(4, sh * 0.05); rr(ctx, -sw / 2, -sh / 2, sw, sh, 14); ctx.stroke();
      ctx.lineWidth = Math.max(2, sh * 0.016); rr(ctx, -sw / 2 + sh * 0.07, -sh / 2 + sh * 0.07, sw - sh * 0.14, sh - sh * 0.14, 10); ctx.stroke();
      say(ctx, it.s1 || '공급망 위험', 0, it.s2 ? sh * 0.06 : sh * 0.14, { font: 'serif', size: sh * 0.36, color: '#d2503f' });
      if (it.s2) say(ctx, it.s2, 0, sh * 0.33, { font: 'sans', weight: 800, size: sh * 0.15, color: '#c4473a' });
      const r = M.rng(it.seed || 61); ctx.fillStyle = 'rgba(16,17,21,0.5)';
      for (let i = 0; i < 80; i++) { ctx.beginPath(); ctx.arc((r() - 0.5) * sw, (r() - 0.5) * sh, 1 + r() * 3.5, 0, TAU); ctx.fill(); }
      ctx.restore();
    }
    if (!it.inkOnly) {
      const down = E.inCubic(seg(age, ta, ta + 0.33)), up = E.inOutSine(seg(age, ta + 0.55, ta + 1.3));
      if (down > 0 && up < 1) {
        const y = M.lerp(-480, -6, down) - 540 * up, bw = sw * 0.92;
        ctx.save(); ctx.globalAlpha *= 1 - up; ctx.rotate(it.rot == null ? -0.07 : it.rot);
        ctx.fillStyle = 'rgba(20,21,26,0.96)'; rr(ctx, -bw / 2, y - 60, bw, 60, 8); ctx.fill(); chalk(ctx, CH, 3.5, 8); rr(ctx, -bw / 2, y - 60, bw, 60, 8); ctx.stroke();
        ctx.fillStyle = 'rgba(20,21,26,0.96)'; rr(ctx, -40, y - 190, 80, 132, 12); ctx.fill(); rr(ctx, -40, y - 190, 80, 132, 12); ctx.stroke();
        ctx.beginPath(); ctx.ellipse(0, y - 210, 74, 40, 0, 0, TAU); ctx.fill(); ctx.stroke();
        ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxanc_stamp = 0.01;

  // ================================================================ 분필 두루마리 (펼쳐짐)
  // it: w h · draw 펼쳐지는 시간 · seal true 면 금빛 둥근 표시
  D.nxanc_scroll = (ctx, it, k, age, info) => {
    const w = it.w || 420, h = it.h || 300, p = E.inOutCubic(seg(age, 0.1, it.draw || 1.3)), pw = Math.max(20, w * p);
    ctx.save(); ctx.globalAlpha *= fade(age, 0.4);
    ctx.fillStyle = 'rgba(30,29,26,0.92)'; ctx.fillRect(-pw / 2, -h / 2, pw, h);
    ctx.save(); ctx.beginPath(); ctx.rect(-pw / 2, -h / 2, pw, h); ctx.clip();
    ctx.fillStyle = 'rgba(239,232,216,0.3)';
    for (let i = 0; i < 9; i++) { const y = -h / 2 + 70 + i * 24, ww = (w - 90) * (i % 4 === 3 ? 0.55 : 0.9); ctx.fillRect(-w / 2 + 45, y, ww, 6); }
    chalk(ctx, 'rgba(232,199,90,0.85)', 3, 6); poly(ctx, [[-w * 0.3, -h / 2 + 40], [w * 0.3, -h / 2 + 40]]);
    if (it.seal) { glow(ctx, w / 2 - 70, h / 2 - 50, 50, 0.3, RGB.gold); chalk(ctx, GOLD, 3, 8); ctx.beginPath(); ctx.arc(w / 2 - 70, h / 2 - 50, 22, 0, TAU); ctx.stroke(); }
    ctx.restore();
    chalk(ctx, CH, 3.5, 8); poly(ctx, [[-pw / 2, -h / 2], [pw / 2, -h / 2]]); poly(ctx, [[-pw / 2, h / 2], [pw / 2, h / 2]]);
    [-1, 1].forEach((sd) => {
      const x = sd * pw / 2; ctx.fillStyle = 'rgba(24,23,21,1)'; rr(ctx, x - 22, -h / 2 - 26, 44, h + 52, 20); ctx.fill();
      chalk(ctx, CH, 3.5, 8); rr(ctx, x - 22, -h / 2 - 26, 44, h + 52, 20); ctx.stroke();
      poly(ctx, [[x - 22, -h / 2 + 4], [x + 22, -h / 2 + 4]]); poly(ctx, [[x - 22, h / 2 - 4], [x + 22, h / 2 - 4]]);
    });
    ctx.restore();
  };
  X.SELF.nxanc_scroll = 0.01;

  // ================================================================ 분필 법봉 (내려침)
  // it: at(cue|초) · (0,0) = 받침 위 가운데
  D.nxanc_gavel = (ctx, it, k, age, info) => {
    const ta = tt(info, it.at, 1), down = E.inCubic(seg(age, ta, ta + 0.24)), back = E.outCubic(seg(age, ta + 0.24, ta + 0.7));
    const th = 0.55 * (1 - down) + 0.14 * back * (1 - seg(age, ta + 0.7, ta + 1.4)), ip = seg(age, ta + 0.24, ta + 1.6);
    ctx.save(); ctx.globalAlpha *= E.outCubic(seg(age, 0, 0.6));
    if (ip > 0 && ip < 1) { for (let q = 0; q < 2; q++) { const u = seg(ip, q * 0.25, 0.75 + q * 0.25); if (u <= 0 || u >= 1) continue;
      chalk(ctx, `rgba(232,199,90,${0.45 * (1 - u)})`, 3, 10, 'rgba(232,199,90,0.6)'); ctx.beginPath(); ctx.ellipse(0, 28, 120 + 170 * u, 30 + 42 * u, 0, 0, TAU); ctx.stroke(); } }
    ctx.fillStyle = 'rgba(18,19,23,0.95)'; ctx.beginPath(); ctx.ellipse(0, 40, 120, 28, 0, 0, TAU); ctx.fill();
    chalk(ctx, CH, 4, 10); ctx.beginPath(); ctx.ellipse(0, 22, 120, 28, 0, 0, TAU); ctx.stroke();
    poly(ctx, [[-120, 22], [-120, 44]]); poly(ctx, [[120, 22], [120, 44]]); ctx.beginPath(); ctx.ellipse(0, 44, 120, 28, 0, 0, PI); ctx.stroke();
    ctx.save(); ctx.translate(250, -58); ctx.rotate(th);
    ctx.fillStyle = 'rgba(18,19,23,0.95)'; rr(ctx, -250, -12, 250, 24, 10); ctx.fill(); chalk(ctx, CH, 4, 10); rr(ctx, -250, -12, 250, 24, 10); ctx.stroke();
    ctx.fillStyle = 'rgba(18,19,23,0.97)'; rr(ctx, -290, -78, 80, 156, 14); ctx.fill(); rr(ctx, -290, -78, 80, 156, 14); ctx.stroke();
    poly(ctx, [[-290, -52], [-210, -52]]); poly(ctx, [[-290, 52], [-210, 52]]);
    ctx.restore();
    ctx.restore();
  };
  X.SELF.nxanc_gavel = 0.01;

  // ================================================================ 기업가치 계단 막대
  // it: bars [[값, 위 글, 아래 글, cue|초|null(처음부터), 'gold'|'ivory']] · vmax · hmax · bw · gap · grow · ts 위 글 크기
  //     ink [사이 번호 i(막대 i 와 i+1 사이), cue|초|null, 글] 붉은 작은 도장 자국 · arrow [i, j, cue|초, 글] · beacon cue|초 마지막 막대 꼭대기 불빛 · (0,0) = 바닥선 가운데
  D.nxanc_stairs = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, B = it.bars || [], n = B.length, bw = it.bw || 140, gap = it.gap || 70, hmax = it.hmax || 520;
    const vmax = it.vmax || Math.max(...B.map((b) => b[0])), W = n * bw + (n - 1) * gap, bx = (i) => -W / 2 + i * (bw + gap) + bw / 2;
    const fin = B.map(([v]) => Math.max(4, hmax * v / vmax));
    ctx.save(); ctx.globalAlpha *= fade(age, 0.5);
    chalk(ctx, 'rgba(239,232,216,0.6)', 3, 4); poly(ctx, [[-W / 2 - 50, 0], [W / 2 + 50, 0]]);
    B.forEach(([v, top, sub, cue, col], i) => {
      const t0 = cue == null ? null : tt(info, cue, 0);
      const g = t0 == null ? E.outCubic(seg(age, 0.1 + i * 0.12, 0.8 + i * 0.12)) : E.outCubic(seg(age, t0, t0 + (it.grow || 1.5)));
      if (g <= 0) return;
      const hh = fin[i] * g, x = bx(i), gold = col === 'gold', rgb = gold ? RGB.gold : RGB.ivory;
      const gr = ctx.createLinearGradient(0, -hh, 0, 0); gr.addColorStop(0, `rgba(${rgb},${gold ? 0.42 : 0.22})`); gr.addColorStop(1, `rgba(${rgb},0.05)`);
      ctx.shadowBlur = 0; ctx.fillStyle = gr; ctx.fillRect(x - bw / 2, -hh, bw, hh);
      chalk(ctx, gold ? GOLD : 'rgba(239,232,216,0.85)', gold ? 4 : 3, gold ? 14 : 6, gold ? 'rgba(232,199,90,0.7)' : undefined);
      poly(ctx, [[x - bw / 2, 0], [x - bw / 2, -hh], [x + bw / 2, -hh], [x + bw / 2, 0]]);
      if (gold) glow(ctx, x, -hh, bw * 1.1, 0.32 * g, RGB.gold);
      const la = seg(g, 0.55, 1);
      if (top && la > 0) say(ctx, top, x, -hh - 22, { font: 'serif', size: it.ts || 46, color: gold ? GOLD : LIGHT, alpha: la });
      if (sub && la > 0) say(ctx, sub, x, 58, { size: 40, color: GRAY, alpha: la });
    });
    if (it.ink) {
      const [i, cue, s] = it.ink, t0 = cue == null ? 0.3 : tt(info, cue, 0), ip = seg(age, t0, t0 + 0.3);
      if (ip > 0) {
        const x = (bx(i) + bx(i + 1)) / 2, y = -Math.max(90, fin[i] * 0.45);
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.18); ctx.globalAlpha *= 0.85 * ip; ctx.shadowBlur = 0;
        const tw = s.length * 34 + 30; ctx.strokeStyle = '#c4473a'; ctx.lineWidth = 4; rr(ctx, -tw / 2, -30, tw, 60, 8); ctx.stroke();
        say(ctx, s, 0, 12, { font: 'sans', weight: 800, size: 34, color: '#d2503f' }); ctx.restore();
      }
    }
    if (it.arrow) {
      const [i, j, cue, s] = it.arrow, t0 = tt(info, cue, 0), ap = E.inOutSine(seg(age, t0, t0 + 0.9));
      if (ap > 0) {
        const x0 = bx(i), y0 = -fin[i] - 80, x1 = bx(j) - bw * 0.7, y1 = -fin[j] * 0.55, pts = [];
        for (let q = 0; q <= 24; q++) { const u = q / 24, cx = M.lerp(x0, x1, u), cy = M.lerp(y0, y1, u) - Math.sin(u * PI) * 120; pts.push([cx, cy]); }
        chalk(ctx, GOLD, 4, 10, 'rgba(232,199,90,0.6)'); const hd = part(ctx, pts, ap);
        if (ap >= 1) { const [qx, qy] = pts[22], a = Math.atan2(y1 - qy, x1 - qx); poly(ctx, [[x1 - 22 * Math.cos(a - 0.45), y1 - 22 * Math.sin(a - 0.45)], [x1, y1], [x1 - 22 * Math.cos(a + 0.45), y1 - 22 * Math.sin(a + 0.45)]]); }
        void hd;
        if (s) say(ctx, s, (x0 + x1) / 2, Math.min(y0, y1) - 120, { size: 42, color: GOLD, alpha: seg(ap, 0.5, 1) });
      }
    }
    if (it.beacon != null) {
      const tb = tt(info, it.beacon, 0), bp = seg(age, tb, tb + 1.0);
      if (bp > 0) { const x = bx(n - 1), y = -fin[n - 1], r = bw * (1.3 + 0.15 * Math.sin(t * 1.4)); glow(ctx, x, y, r * 2.2, 0.45 * bp); glow(ctx, x, y, r * 0.6, 0.6 * bp, '255,244,214'); }
    }
    ctx.restore();
  };
  X.SELF.nxanc_stairs = 0.01;

  // ================================================================ 가파르게 솟는 선 그래프
  // it: w h · pts [[u, v, 위 글, 아래 글, cue|초]] (u 왼→오 0~1, v 아래→위 0~1) · ax [가로 글, 세로 글] · (0,0) = 상자 가운데
  D.nxanc_rise = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1100, h = it.h || 560, x0 = -w / 2, y0 = h / 2;
    const P = (it.pts || []).map(([u, v, a, b, c]) => [x0 + u * w, y0 - v * h, a, b, tt(info, c, 0)]);
    ctx.save(); ctx.globalAlpha *= fade(age, 0.5);
    chalk(ctx, 'rgba(239,232,216,0.75)', 3, 6); part(ctx, [[x0, -h / 2 - 30], [x0, y0], [x0 + w + 30, y0]], E.inOutSine(seg(age, 0, 0.9)));
    chalk(ctx, 'rgba(239,232,216,0.1)', 1.5, 0);
    for (let q = 1; q <= 4; q++) poly(ctx, [[x0, y0 - h * q / 4], [x0 + w, y0 - h * q / 4]]);
    let prev = null;
    P.forEach(([x, y, a, b, t0]) => {
      const sp = E.inOutSine(seg(age, t0, t0 + 1.1)); if (sp <= 0) return;
      let hx = x, hy = y;
      if (prev) {
        hx = M.lerp(prev[0], x, sp); hy = M.lerp(prev[1], y, sp);
        ctx.shadowBlur = 0; const gr = ctx.createLinearGradient(0, Math.min(prev[1], hy), 0, y0); gr.addColorStop(0, 'rgba(232,199,90,0.22)'); gr.addColorStop(1, 'rgba(232,199,90,0.02)');
        ctx.fillStyle = gr; ctx.beginPath(); ctx.moveTo(prev[0], y0); ctx.lineTo(prev[0], prev[1]); ctx.lineTo(hx, hy); ctx.lineTo(hx, y0); ctx.closePath(); ctx.fill();
        chalk(ctx, GOLD, 6, 14, 'rgba(232,199,90,0.7)'); poly(ctx, [prev, [hx, hy]]);
      }
      const da = prev ? seg(sp, 0.85, 1) : sp;
      if (da > 0) {
        glow(ctx, x, y, 46, 0.5 * da * (0.85 + 0.15 * Math.sin(t * 2))); ctx.shadowBlur = 0; ctx.fillStyle = `rgba(255,244,214,${da})`; ctx.beginPath(); ctx.arc(x, y, 9, 0, TAU); ctx.fill();
        chalk(ctx, `rgba(239,232,216,${0.3 * da})`, 2, 0); ctx.setLineDash([8, 10]); poly(ctx, [[x, y + 16], [x, y0]]); ctx.setLineDash([]);
        if (a) say(ctx, a, x, y - 32, { font: 'serif', size: it.ts || 56, color: GOLD, alpha: da });
        if (b) say(ctx, b, x, y0 + 54, { size: 40, color: GRAY, alpha: da });
      }
      prev = [x, y];
    });
    if (it.ax) { const [ha, va] = it.ax; if (ha) say(ctx, ha, x0 + w, y0 + 54, { size: 40, color: GRAY, align: 'right' }); if (va) say(ctx, va, x0 + 16, -h / 2 - 44, { size: 40, color: GRAY, align: 'left' }); }
    ctx.restore();
  };
  X.SELF.nxanc_rise = 0.01;

  // ================================================================ 끊겼던 선이 다시 이어짐 (회사 ↔ 정부 건물)
  // it: a [x,y] 왼쪽 회사 · b [x,y] 오른쪽 정부 건물 · join(cue|초) · gapw 처음 틈 · n 둘레 기관 점
  function office(ctx, x, y, w, h, lit) {
    ctx.fillStyle = 'rgba(16,17,21,0.92)'; ctx.fillRect(x - w / 2, y - h, w, h); chalk(ctx, CH, 3.5, 8); ctx.strokeRect(x - w / 2, y - h, w, h);
    ctx.shadowBlur = 0;
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { ctx.fillStyle = lit && (r + c) % 2 === 0 ? 'rgba(232,199,90,0.55)' : 'rgba(239,232,216,0.22)'; ctx.fillRect(x - w / 2 + 16 + c * (w - 32) / 3, y - h + 18 + r * (h - 30) / 4, (w - 32) / 3 - 10, (h - 30) / 4 - 12); }
  }
  function capitol(ctx, x, y, w, h) {
    ctx.fillStyle = 'rgba(16,17,21,0.92)'; ctx.fillRect(x - w / 2, y - h, w, h); chalk(ctx, CH, 3.5, 8);
    poly(ctx, [[x - w / 2 - 20, y - h], [x, y - h - h * 0.38], [x + w / 2 + 20, y - h], [x - w / 2 - 20, y - h]]);
    for (let c = 0; c < 5; c++) { const cx = x - w / 2 + 18 + c * (w - 36) / 4; poly(ctx, [[cx, y - h + 14], [cx, y - 14]]); }
    poly(ctx, [[x - w / 2 - 20, y], [x + w / 2 + 20, y]]); poly(ctx, [[x - w / 2 - 10, y - 14], [x + w / 2 + 10, y - 14]]);
  }
  D.nxanc_wire = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, [ax, ay] = it.a || [-520, 60], [bx, by] = it.b || [520, 60], tj = tt(info, it.join, 1e9), jp = E.inOutCubic(seg(age, tj, tj + 1.0));
    ctx.save(); ctx.globalAlpha *= E.outCubic(seg(age, 0, 0.7));
    office(ctx, ax, ay + 90, 150, 190, jp > 0.5); capitol(ctx, bx, by + 90, 220, 150);
    const n = it.n || 0;
    for (let i = 0; i < n; i++) {
      const ap = seg(age, tj + 1.0 + i * 0.06, tj + 1.4 + i * 0.06); if (ap <= 0) continue;
      const an = -PI + 0.3 + (i / Math.max(1, n - 1)) * (PI - 0.6), R = 190 + (i % 3) * 22, x = bx + Math.cos(an) * R, y = by - 30 + Math.sin(an) * R * 0.62;
      ctx.shadowBlur = 0; ctx.fillStyle = `rgba(232,199,90,${0.6 * ap})`; ctx.fillRect(x - 7, y - 7, 14, 14); glow(ctx, x, y, 18, 0.25 * ap, RGB.gold);
    }
    const s0 = [ax + 90, ay], s1 = [bx - 130, by], mx = (s0[0] + s1[0]) / 2, my = (s0[1] + s1[1]) / 2, G = (it.gapw || 180) * (1 - jp);
    const col = `rgba(${Math.round(M.lerp(239, 232, jp))},${Math.round(M.lerp(232, 199, jp))},${Math.round(M.lerp(216, 90, jp))},0.95)`;
    chalk(ctx, col, 4 + 2 * jp, 8 + 8 * jp, jp > 0 ? 'rgba(232,199,90,0.6)' : undefined);
    poly(ctx, [s0, [mx - G / 2, my]]); poly(ctx, [[mx + G / 2, my], s1]);
    if (G > 3) { chalk(ctx, `rgba(208,101,91,${0.95 * (1 - jp)})`, 5, 10, 'rgba(208,101,91,0.6)'); poly(ctx, [[mx - G / 2, my - 16], [mx - G / 2, my + 16]]); poly(ctx, [[mx + G / 2, my - 16], [mx + G / 2, my + 16]]); }
    if (jp >= 1) for (let q = 0; q < 3; q++) { const u = ((age - tj - 1.0) * 0.32 + q / 3) % 1, px = M.lerp(s0[0], s1[0], u), py = M.lerp(s0[1], s1[1], u); glow(ctx, px, py, 26, 0.6 * Math.sin(u * PI), RGB.gold); }
    ctx.restore();
  };
  X.SELF.nxanc_wire = 0.01;

  // ================================================================ 코드 벽 + 붉은 취약점 + 금빛 벌레
  // it: w h · rows · seed · tdur 줄이 쳐지는 시간 · vul(cue|초) 붉은 표시 퍼짐 · nv · bug [x, y] · bugT(cue|초) · bsz
  const rowCache = {};
  function codeRows(seed, R, w) {
    const key = `${seed}:${R}:${w}`; if (rowCache[key]) return rowCache[key];
    const r = M.rng(seed), rows = [];
    let ind = 0;
    for (let i = 0; i < R; i++) {
      ind = Math.max(0, Math.min(4, ind + (r() < 0.3 ? 1 : r() < 0.5 ? -1 : 0)));
      const segs = []; let x = ind * 34, end = x + w * (0.25 + r() * 0.55);
      if (r() < 0.12) end = x;
      while (x < end) { const l = 24 + r() * 110; segs.push([x, Math.min(l, end - x), r()]); x += l + 14; }
      rows.push(segs);
    }
    return (rowCache[key] = rows);
  }
  function bugShape(ctx, sz, col) {
    chalk(ctx, col, 3, 12, 'rgba(232,199,90,0.8)');
    ctx.beginPath(); ctx.ellipse(0, 6 * sz, 15 * sz, 21 * sz, 0, 0, TAU); ctx.stroke();
    ctx.beginPath(); ctx.arc(0, -20 * sz, 8 * sz, 0, TAU); ctx.stroke(); poly(ctx, [[0, -15 * sz], [0, 27 * sz]]);
    [-1, 1].forEach((sd) => { [-8, 4, 16].forEach((yy, j) => poly(ctx, [[sd * 13 * sz, yy * sz], [sd * 26 * sz, (yy - 8 + j * 6) * sz], [sd * 32 * sz, (yy + 2 + j * 4) * sz]]));
      poly(ctx, [[sd * 4 * sz, -27 * sz], [sd * 12 * sz, -40 * sz]]); });
  }
  D.nxanc_code = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 1500, h = it.h || 760, R = it.rows || 26, lh = h / R, rows = codeRows(it.seed || 68, R, w);
    const tp = seg(age, 0, it.tdur || 1.8), tv = tt(info, it.vul, 1e9), tb = tt(info, it.bugT, 1e9), bp = E.inOutSine(seg(age, tb, tb + 0.9));
    ctx.save(); ctx.globalAlpha *= fade(age, 0.4); ctx.shadowBlur = 0;
    rows.forEach((segs, i) => {
      const ra = seg(tp * R, i, i + 1); if (ra <= 0) return;
      const y = -h / 2 + (i + 0.5) * lh;
      ctx.fillStyle = `rgba(167,162,150,${0.35 * ra})`; ctx.fillRect(-w / 2 - 50, y - 3, 22, 6);
      segs.forEach(([x, l, c]) => { ctx.fillStyle = c < 0.18 ? `rgba(127,179,200,${0.4 * ra})` : c < 0.3 ? `rgba(232,199,90,${0.3 * ra})` : `rgba(239,232,216,${0.3 * ra})`; ctx.fillRect(-w / 2 + x, y - 3.5, l, 7); });
    });
    if (age > tv) {
      const nv = it.nv || 70, r = M.rng((it.seed || 68) + 7);
      for (let m = 0; m < nv; m++) {
        const i = Math.floor(r() * R), segs = rows[i], sg = segs.length ? segs[Math.floor(r() * segs.length)] : null, tm = tv + (m / nv) * 2.6 + r() * 0.3;
        if (!sg) continue; const mp = seg(age, tm, tm + 0.4); if (mp <= 0) continue;
        const y = -h / 2 + (i + 0.5) * lh, x = -w / 2 + sg[0] + sg[1] / 2, dimv = 1 - 0.6 * bp;
        glow(ctx, x, y, 22, 0.35 * mp * dimv, RGB.red); ctx.fillStyle = `rgba(208,101,91,${0.85 * mp * dimv})`; ctx.fillRect(-w / 2 + sg[0], y + 6, sg[1], 3.5);
      }
    }
    if (bp > 0 && it.bug) {
      const [bx, by] = it.bug, pul = 0.85 + 0.15 * Math.sin(t * 1.8);
      ctx.fillStyle = `rgba(8,9,12,${0.55 * bp})`; ctx.beginPath(); ctx.arc(bx, by, 120, 0, TAU); ctx.fill();
      glow(ctx, bx, by, 150, 0.32 * bp * pul, RGB.gold);
      ctx.save(); ctx.translate(bx, by); ctx.globalAlpha *= bp; bugShape(ctx, it.bsz || 1.6, GOLD); ctx.restore();
      chalk(ctx, `rgba(232,199,90,${0.9 * bp})`, 3, 12, 'rgba(232,199,90,0.7)'); ctx.beginPath(); ctx.arc(bx, by, 96, -PI / 2, -PI / 2 + TAU * bp); ctx.stroke();
    }
    ctx.restore();
  };
  X.SELF.nxanc_code = 0.01;

  // ================================================================ 밤 창문 → 아침, 책상 위 화면에 코드가 저절로 채워짐
  // it: sleep(cue|초) 등이 꺼지고 달이 짐 · morn(cue|초) 해가 뜸 · done(cue|초) 화면 금빛 체크 · (0,0) = 장면 가운데 (창은 왼쪽, 책상·화면은 오른쪽)
  D.nxanc_night = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ts = tt(info, it.sleep, 1), tm = tt(info, it.morn, 3), td = tt(info, it.done, 4);
    const dawn = E.inOutSine(seg(age, tm - 0.3, tm + 2.4)), mv = E.inOutSine(seg(age, ts, tm + 0.8));
    const wx = -380, wy = -60, ww = 470, wh = 400;
    ctx.save(); ctx.globalAlpha *= E.outCubic(seg(age, 0, 0.8));
    ctx.save(); ctx.beginPath(); ctx.rect(wx - ww / 2, wy - wh / 2, ww, wh); ctx.clip();
    const lr = (a, b) => Math.round(M.lerp(a, b, dawn)), sky = ctx.createLinearGradient(0, wy - wh / 2, 0, wy + wh / 2);
    sky.addColorStop(0, `rgb(${lr(8, 62)},${lr(11, 60)},${lr(24, 92)})`); sky.addColorStop(1, `rgb(${lr(16, 196)},${lr(20, 132)},${lr(38, 88)})`);
    ctx.fillStyle = sky; ctx.fillRect(wx - ww / 2, wy - wh / 2, ww, wh);
    const r = M.rng(69);
    for (let i = 0; i < 46; i++) { const sx = wx - ww / 2 + r() * ww, sy = wy - wh / 2 + r() * wh * 0.7, tw = 0.5 + 0.5 * Math.sin(t * (0.6 + r()) + i); ctx.fillStyle = `rgba(240,240,232,${(1 - dawn) * 0.7 * tw})`; ctx.fillRect(sx, sy, 2.2, 2.2); }
    const mxp = M.lerp(wx - 110, wx + 160, mv), myp = M.lerp(wy - 120, wy + wh / 2 + 70, mv * mv);
    glow(ctx, mxp, myp, 110, 0.28 * (1 - dawn * 0.7), '220,226,240');
    ctx.fillStyle = `rgba(236,236,226,${1 - dawn * 0.6})`; ctx.beginPath(); ctx.arc(mxp, myp, 34, 0, TAU); ctx.fill();
    ctx.fillStyle = sky; ctx.beginPath(); ctx.arc(mxp + 14, myp - 8, 30, 0, TAU); ctx.fill();
    if (dawn > 0) { const sy = M.lerp(wy + wh / 2 + 80, wy + 70, dawn); glow(ctx, wx - 40, sy, 260, 0.55 * dawn, '255,196,120'); ctx.fillStyle = `rgba(255,222,160,${dawn})`; ctx.beginPath(); ctx.arc(wx - 40, sy, 44, 0, TAU); ctx.fill(); }
    ctx.fillStyle = 'rgb(10,11,14)'; ctx.beginPath(); ctx.moveTo(wx - ww / 2, wy + wh / 2);
    for (let q = 0; q <= 12; q++) ctx.lineTo(wx - ww / 2 + q * ww / 12, wy + wh / 2 - 60 - 40 * Math.sin(q * 0.9) * Math.sin(q * 0.37 + 1));
    ctx.lineTo(wx + ww / 2, wy + wh / 2); ctx.closePath(); ctx.fill();
    ctx.restore();
    chalk(ctx, CH, 5, 10); ctx.strokeRect(wx - ww / 2, wy - wh / 2, ww, wh); poly(ctx, [[wx, wy - wh / 2], [wx, wy + wh / 2]]); poly(ctx, [[wx - ww / 2, wy], [wx + ww / 2, wy]]);
    poly(ctx, [[wx - ww / 2 - 26, wy + wh / 2 + 14], [wx + ww / 2 + 26, wy + wh / 2 + 14]]);
    if (dawn > 0) glow(ctx, wx + 140, wy + wh / 2 + 120, 360, 0.12 * dawn, '255,200,130');
    chalk(ctx, CH, 4, 8); poly(ctx, [[-60, 250], [600, 250]]); poly(ctx, [[-20, 250], [-20, 420]]); poly(ctx, [[560, 250], [560, 420]]);
    const sx = 300, sy = 60, sw = 420, sh = 270;
    ctx.fillStyle = 'rgba(10,11,14,0.95)'; ctx.fillRect(sx - sw / 2, sy - sh / 2, sw, sh);
    const dp = E.inOutSine(seg(age, td, td + 0.7));
    chalk(ctx, dp > 0 ? `rgba(232,199,90,${0.5 + 0.5 * dp})` : CH, 4, 10 + 10 * dp, dp > 0 ? 'rgba(232,199,90,0.7)' : undefined); ctx.strokeRect(sx - sw / 2, sy - sh / 2, sw, sh);
    chalk(ctx, CH, 4, 8); poly(ctx, [[sx, sy + sh / 2], [sx, 230]]); poly(ctx, [[sx - 70, 248], [sx + 70, 248]]);
    const fill = E.inOutSine(seg(age, ts + 0.4, td)) * 12, rc = M.rng(169);
    ctx.shadowBlur = 0;
    for (let i = 0; i < 12; i++) {
      const a = Math.max(0, Math.min(1, fill - i)), ind = Math.floor(rc() * 3) * 22, l = 90 + rc() * 220; if (a <= 0) continue;
      ctx.fillStyle = i % 4 === 3 ? `rgba(127,179,200,${0.75 * a})` : `rgba(239,232,216,${0.6 * a})`; ctx.fillRect(sx - sw / 2 + 24 + ind, sy - sh / 2 + 22 + i * 19, l * a, 7);
    }
    if (fill > 0 && fill < 12 && Math.sin(t * 5) > 0) { ctx.fillStyle = 'rgba(232,199,90,0.9)'; ctx.fillRect(sx - sw / 2 + 24 + Math.min(300, (fill % 1) * 200), sy - sh / 2 + 20 + Math.floor(fill) * 19, 10, 12); }
    if (dp > 0) { glow(ctx, sx + sw / 2 - 60, sy + sh / 2 - 50, 70, 0.4 * dp, RGB.gold); chalk(ctx, GOLD, 7, 14, 'rgba(232,199,90,0.8)'); part(ctx, [[sx + sw / 2 - 90, sy + sh / 2 - 52], [sx + sw / 2 - 66, sy + sh / 2 - 30], [sx + sw / 2 - 28, sy + sh / 2 - 78]], dp); }
    const lampOn = 1 - E.inOutSine(seg(age, ts, ts + 0.7));
    if (lampOn > 0) glow(ctx, 40, 200, 170, 0.35 * lampOn, '255,214,150');
    chalk(ctx, CH, 4, 8); poly(ctx, [[0, 248], [60, 248]]); poly(ctx, [[30, 248], [60, 170], [30, 140]]);
    ctx.fillStyle = lampOn > 0.05 ? `rgba(255,226,170,${0.8 * lampOn})` : 'rgba(16,17,21,0.9)'; ctx.beginPath(); ctx.moveTo(10, 120); ctx.lineTo(60, 140); ctx.lineTo(40, 170); ctx.lineTo(-8, 150); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.restore();
  };
  X.SELF.nxanc_night = 0.01;

  // ================================================================ 자물쇠 (큰 것 하나 → 이름 붙은 12개가 차례로 잠김)
  // it: names [[글, cue|초|null]] (cue 가 지나면 금빛) · cols · dx dy · lsz · big true · grid(cue|초) 격자 나타남 · lock(cue|초) 잠기기 시작 · step · ns 이름 크기
  function padlock(ctx, x, y, sz, open, lit) {
    const w = sz, h = sz * 0.8, r = sz * 0.3, lift = sz * 0.3 * open, top = y - h / 2;
    const sc = open > 0.02 ? `rgba(${Math.round(M.lerp(232, 208, open))},${Math.round(M.lerp(199, 101, open))},${Math.round(M.lerp(90, 91, open))},0.95)` : GOLD;
    chalk(ctx, lit > 0.5 ? sc : open > 0.5 ? 'rgba(208,101,91,0.95)' : CH, Math.max(3, sz * 0.07), 10, lit > 0.5 ? 'rgba(232,199,90,0.7)' : 'rgba(208,101,91,0.45)');
    ctx.save(); ctx.translate(sz * 0.14 * open, -lift);
    ctx.beginPath(); ctx.moveTo(x - r, top + 4); ctx.lineTo(x - r, top - sz * 0.16); ctx.arc(x, top - sz * 0.16, r, PI, 0); ctx.lineTo(x + r, top + 4 - sz * 0.12 * open); ctx.stroke();
    ctx.restore();
    if (lit > 0) glow(ctx, x, y, sz * 1.2, 0.3 * lit, RGB.gold);
    ctx.fillStyle = 'rgba(18,19,23,0.97)'; rr(ctx, x - w / 2, top, w, h, sz * 0.12); ctx.fill();
    chalk(ctx, lit > 0.5 ? GOLD : CH, Math.max(3, sz * 0.05), 8 + 8 * lit, lit > 0.5 ? 'rgba(232,199,90,0.7)' : undefined); rr(ctx, x - w / 2, top, w, h, sz * 0.12); ctx.stroke();
    ctx.shadowBlur = 0; ctx.fillStyle = lit > 0.5 ? GOLD : 'rgba(239,232,216,0.8)'; ctx.beginPath(); ctx.arc(x, y - h * 0.05, sz * 0.08, 0, TAU); ctx.fill(); ctx.fillRect(x - sz * 0.03, y - h * 0.05, sz * 0.06, sz * 0.18);
  }
  D.nxanc_locks = (ctx, it, k, age, info) => {
    const names = it.names || [], N = names.length, C = it.cols || 4, dx = it.dx || 420, dy = it.dy || 230, sz = it.lsz || 96;
    const tg = tt(info, it.grid, 0), tl = tt(info, it.lock, 1e9), st = it.step || 0.18, rows = Math.ceil(N / C);
    ctx.save(); ctx.globalAlpha *= fade(age, 0.5);
    if (it.big) { const ba = 1 - E.inOutSine(seg(age, tg, tg + 0.7)); if (ba > 0) { ctx.save(); ctx.globalAlpha *= ba; padlock(ctx, 0, 0, sz * 2.6, 0, 1); ctx.restore(); } }
    names.forEach(([s, cue], i) => {
      const col = i % C, row = Math.floor(i / C), x = (col - (C - 1) / 2) * dx, y = (row - (rows - 1) / 2) * dy;
      const ap = E.outCubic(seg(age, tg + 0.3 + i * 0.06, tg + 0.8 + i * 0.06)); if (ap <= 0) return;
      const lk = E.inOutCubic(seg(age, tl + i * st, tl + i * st + 0.4));
      ctx.save(); ctx.globalAlpha *= ap; padlock(ctx, x, y - 24, sz, 1 - lk, lk);
      const hi = cue != null && age >= tt(info, cue, 1e9);
      say(ctx, s, x, y + sz * 0.78, { size: it.ns || 40, color: hi ? GOLD : lk > 0.5 ? LIGHT : 'rgba(239,232,216,0.78)' });
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxanc_locks = 0.01;

  // ================================================================ 지도 위 사용자 불빛
  // it: pts [[x, y, r]] (패널 절대 좌표, 조각은 x=0 y=0) · start 'on'|'off' · launch(cue|초) 서→동으로 처음 켜짐 · off(cue|초) 한꺼번에 꺼짐 · on(cue|초) 서→동 물결로 다시 켜짐 · wave 초
  D.nxanc_lights = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, ox = it.x || 0, oy = it.y || 0, pts = it.pts || [], wv = it.wave || 1.8;
    const toff = tt(info, it.off, 1e9), ton = tt(info, it.on, 1e9), tl = it.launch == null ? null : tt(info, it.launch, 0);
    let mn = 1e9, mxx = -1e9; pts.forEach(([x]) => { mn = Math.min(mn, x); mxx = Math.max(mxx, x); });
    ctx.save(); ctx.globalAlpha *= fade(age, 0.6); ctx.shadowBlur = 0;
    pts.forEach(([x, y, r], i) => {
      const u = (x - mn) / Math.max(1, mxx - mn), jit = hash(i) * 0.25;
      let lv = it.start === 'off' ? 0 : 1;
      if (tl != null) lv = E.outCubic(seg(age, tl + u * wv + jit, tl + u * wv + jit + 0.6));
      lv *= 1 - E.inOutSine(seg(age, toff + jit * 0.4, toff + 0.9 + jit * 0.4));
      if (age >= ton) lv = Math.max(lv, E.outCubic(seg(age, ton + u * wv + jit, ton + u * wv + jit + 0.7)));
      const tw = 0.8 + 0.2 * Math.sin(t * (0.7 + hash(i + 9) * 0.9) + i), X0 = x - ox, Y0 = y - oy, rad = r || 3;
      if (lv > 0.02) glow(ctx, X0, Y0, rad * 7, 0.34 * lv * tw);
      ctx.fillStyle = `rgba(${Math.round(M.lerp(120, 255, lv))},${Math.round(M.lerp(118, 238, lv))},${Math.round(M.lerp(112, 190, lv))},${0.35 + 0.65 * lv})`;
      ctx.beginPath(); ctx.arc(X0, Y0, rad * (0.7 + 0.3 * lv), 0, TAU); ctx.fill();
    });
    ctx.restore();
  };
  X.SELF.nxanc_lights = 0.01;

  // ================================================================ 큰 방패에 가는 금 하나 · 아래 수많은 사람 점
  // it: crack(cue|초) · crowd(cue|초) · n 사람 점 수 · cw 사람 띠 반폭 · cy 사람 띠 y
  D.nxanc_shield = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tc = tt(info, it.crack, 1e9), tw = tt(info, it.crowd, 1e9), p = E.inOutSine(seg(age, 0, 1.1));
    const S = [[0, -200], [150, -160], [150, 10], [100, 120], [0, 200], [-100, 120], [-150, 10], [-150, -160], [0, -200]];
    ctx.save(); ctx.globalAlpha *= fade(age, 0.4);
    glow(ctx, 0, 0, 300, 0.12 * p, RGB.ivory);
    ctx.fillStyle = 'rgba(16,17,21,0.9)'; ctx.beginPath(); S.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.fill();
    chalk(ctx, CH, 6, 14); part(ctx, S, p);
    chalk(ctx, 'rgba(239,232,216,0.35)', 3, 0); part(ctx, S.map(([x, y]) => [x * 0.78, y * 0.78 - 4]), p);
    const cp = E.inOutSine(seg(age, tc, tc + 0.8));
    if (cp > 0) { glow(ctx, 60, -150, 60, 0.4 * cp, RGB.red); chalk(ctx, RED, 3, 12, 'rgba(208,101,91,0.8)'); part(ctx, [[70, -186], [56, -160], [66, -142], [50, -112], [58, -96]], cp); }
    if (age > tw) {
      const n = it.n || 160, cw = it.cw || 640, cy = it.cy || 330, r = M.rng(71), RW = 4, per = Math.ceil(n / RW);
      for (let i = 0; i < n; i++) {
        const row = Math.floor(i / per), col = i % per, sc = 0.8 + row * 0.12, x = (col / Math.max(1, per - 1) - 0.5) * 2 * cw * (0.86 + row * 0.05) + (row % 2) * 9 + (r() - 0.5) * 6;
        const y = cy - 66 + row * 40 + (r() - 0.5) * 4, d = Math.abs(x) / cw, ap = seg(age, tw + d * 1.2 + row * 0.12, tw + d * 1.2 + row * 0.12 + 0.5);
        if (ap <= 0) continue; const gold = r() < 0.1;
        ctx.shadowBlur = 0; ctx.fillStyle = gold ? `rgba(232,199,90,${0.9 * ap})` : `rgba(239,232,216,${(0.45 + row * 0.1) * ap})`;
        ctx.beginPath(); ctx.arc(x, y - 13 * sc, 5.5 * sc, 0, TAU); ctx.fill(); rr(ctx, x - 6 * sc, y - 6 * sc, 12 * sc, 16 * sc, 5 * sc); ctx.fill();
      }
    }
    ctx.restore();
  };
  X.SELF.nxanc_shield = 0.01;

  // ================================================================ 기록 줄이 흘러내리다 멈추고 세 줄만 붉게
  // it: w h · cols · rowH · speed px/초 · slow(cue|초) 느려지기 시작 · stop(cue|초) 멈춤 · red(cue|초) · picks [[열, 줄 번호]] (멈춘 뒤 y = 줄 번호 × rowH)
  D.nxanc_logs = (ctx, it, k, age, info) => {
    const w = it.w || 1500, h = it.h || 760, C = it.cols || 3, rh = it.rowH || 34, v = it.speed || 240;
    const ts = tt(info, it.slow, 1e9), te = Math.max(ts + 0.3, tt(info, it.stop, ts + 1.6)), tr = tt(info, it.red, 1e9), rp = E.inOutSine(seg(age, tr, tr + 0.8));
    const dist = (a) => (a < ts ? v * a : a < te ? v * ts + v * (a - ts) - v * (a - ts) ** 2 / (2 * (te - ts)) : v * ts + v * (te - ts) / 2);
    const F = ts < 1e8 ? dist(te + 1) : dist(age) + 1e5, shift = dist(age) - F;   // 줄 r 의 y = r*rh + shift (shift → 0 에서 멈춤)
    const picks = it.picks || [], cwid = w / C - 50;
    ctx.save(); ctx.globalAlpha *= fade(age, 0.5); ctx.shadowBlur = 0;
    for (let c = 0; c < C; c++) {
      const cx = -w / 2 + (c + 0.5) * w / C, r0 = Math.floor((-h / 2 - shift) / rh) - 1, r1 = Math.ceil((h / 2 - shift) / rh) + 1;
      for (let r = r0; r <= r1; r++) {
        const y = r * rh + shift; if (y < -h / 2 || y > h / 2) continue;
        const edge = Math.min(1, (h / 2 - Math.abs(y)) / 90), pk = picks.some(([pc, pr]) => pc === c && pr === r), hs = hash(c * 7919 + r);
        const dim = pk ? 1 : 1 - 0.7 * rp, base = 0.26 * edge * dim;
        if (pk && rp > 0) { ctx.fillStyle = `rgba(208,101,91,${0.2 * rp * edge})`; ctx.fillRect(cx - cwid / 2 - 14, y - rh / 2 + 3, cwid + 28, rh - 6); glow(ctx, cx - cwid / 2 - 14, y, 30, 0.5 * rp, RGB.red); }
        const col = pk && rp > 0 ? `rgba(${Math.round(M.lerp(239, 228, rp))},${Math.round(M.lerp(232, 120, rp))},${Math.round(M.lerp(216, 108, rp))},` : 'rgba(239,232,216,';
        ctx.fillStyle = col + (pk ? Math.max(base, 0.9 * rp * edge) : base) + ')';
        ctx.fillRect(cx - cwid / 2, y - 3, 58, 6);
        let x = cx - cwid / 2 + 76; const nseg = 2 + Math.floor(hs * 4);
        for (let q = 0; q < nseg; q++) { const l = 30 + hash(c * 31 + r * 17 + q) * 120; if (x + l > cx + cwid / 2 - 40) break; ctx.fillRect(x, y - 3, l, 6); x += l + 14; }
        ctx.fillStyle = (pk && rp > 0 ? `rgba(228,120,108,${0.95 * rp})` : `rgba(127,179,200,${0.3 * edge * dim})`); ctx.fillRect(cx + cwid / 2 - 22, y - 5, 10, 10);
      }
    }
    ctx.restore();
  };
  X.SELF.nxanc_logs = 0.01;

  // ================================================================ ★ 연습장 울타리 (8장 k118 에서도 부름)
  // it: pre true 면 처음부터 다 된 모습(새어 나간 선 · 세 갈래 · 열쇠) · lab true 면 '연습장' 글 · gap(cue|초) 틈이 붉게 빛남
  //     leak(cue|초) 점이 틈으로 나가 선이 바깥으로 · split(cue|초) 세 건물로 갈라짐 · keys(cue|초) 문 앞 열쇠 · stop(cue|초) 둘째 점이 틈 앞에서 멈춤
  //     lamp(cue|초|true) 아래쪽 작은 등불 · (0,0) = 장면 가운데 (울타리 x -640 ~ -60, 건물 x 260 ~ 520)
  const YF = { x0: -640, y0: -210, x1: -60, y1: 210, g0: -48, g1: 48 }, YB = [[330, -150], [440, 30], [330, 210]], YJ = [110, 0];
  const yardWander = (a) => [-360 + 150 * Math.sin(a * 0.7), 10 + 95 * Math.sin(a * 1.1 + 1)];
  function fencePath() {
    const { x0, y0, x1, y1, g0, g1 } = YF;
    return [[[x1, g0], [x1, y0], [x0, y0], [x0, y1], [x1, y1], [x1, g1]]];
  }
  function building(ctx, x, y, hit) {
    const w = 120, h = 170;
    ctx.fillStyle = 'rgba(16,17,21,0.95)'; ctx.fillRect(x - w / 2, y - h, w, h);
    chalk(ctx, CH, 3.5, 8); ctx.strokeRect(x - w / 2, y - h, w, h); poly(ctx, [[x - w / 2 - 12, y - h], [x + w / 2 + 12, y - h]]);
    ctx.shadowBlur = 0;
    for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) { ctx.fillStyle = hit > 0 && (r * 3 + c) % 2 === 0 ? `rgba(208,101,91,${0.25 + 0.4 * hit})` : 'rgba(239,232,216,0.2)'; ctx.fillRect(x - w / 2 + 14 + c * 32, y - h + 16 + r * 36, 22, 22); }
    chalk(ctx, hit > 0.5 ? 'rgba(208,101,91,0.95)' : CH, 3, 8, hit > 0.5 ? 'rgba(208,101,91,0.6)' : undefined); ctx.strokeRect(x - 18, y - 46, 36, 46);
  }
  function key(ctx, x, y, sc) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.5); ctx.scale(sc, sc);
    chalk(ctx, GOLD, 3.5, 10, 'rgba(232,199,90,0.7)'); ctx.beginPath(); ctx.arc(-16, 0, 10, 0, TAU); ctx.stroke();
    poly(ctx, [[-6, 0], [22, 0]]); poly(ctx, [[14, 0], [14, 8]]); poly(ctx, [[20, 0], [20, 10]]); ctx.restore();
  }
  D.nxanc_yard = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, pre = !!it.pre, big = 1e9;
    const tl = pre ? -10 : tt(info, it.leak, big), tsp = pre ? -10 : tt(info, it.split, big), tk = pre ? (it.keys === false ? big : -10) : tt(info, it.keys, big);
    const tst = tt(info, it.stop, big), tgp = pre ? -10 : tt(info, it.gap, tl - 0.6);
    const fp = pre ? 1 : E.inOutSine(seg(age, 0, 1.4));
    ctx.save(); ctx.globalAlpha *= E.outCubic(seg(age, 0, pre ? 0.5 : 0.8));
    // 연습장 바닥 (옅은 격자)
    ctx.save(); ctx.beginPath(); ctx.rect(YF.x0, YF.y0, YF.x1 - YF.x0, YF.y1 - YF.y0); ctx.clip();
    ctx.fillStyle = 'rgba(127,179,200,0.05)'; ctx.fillRect(YF.x0, YF.y0, YF.x1 - YF.x0, YF.y1 - YF.y0);
    chalk(ctx, 'rgba(127,179,200,0.14)', 1.5, 0);
    for (let x = YF.x0 + 48; x < YF.x1; x += 48) poly(ctx, [[x, YF.y0], [x, YF.y1]]);
    for (let y = YF.y0 + 48; y < YF.y1; y += 48) poly(ctx, [[YF.x0, y], [YF.x1, y]]);
    ctx.restore();
    // 울타리 (기둥 + 두 줄)
    const fpath = fencePath()[0];
    chalk(ctx, CH, 4, 10); part(ctx, fpath, fp);
    chalk(ctx, 'rgba(239,232,216,0.55)', 2.5, 4); part(ctx, fpath.map(([x, y]) => [x + (x === YF.x0 ? 12 : x === YF.x1 ? -12 : 0), y + (y === YF.y0 ? 12 : y === YF.y1 ? -12 : 0)]), fp);
    const L = plen(fpath), np = Math.floor(L / 46);
    chalk(ctx, CH, 4, 8);
    for (let i = 0; i <= np; i++) { if (i / np > fp) break; const [px, py] = at(fpath, i / np); poly(ctx, [[px, py - 14], [px, py + 14]]); }
    // 틈
    const gp = E.inOutSine(seg(age, tgp, tgp + 0.6));
    if (gp > 0) { glow(ctx, YF.x1, 0, 90, 0.3 * gp * (0.85 + 0.15 * Math.sin(t * 1.6)), RGB.red); chalk(ctx, `rgba(208,101,91,${0.9 * gp})`, 4, 12, 'rgba(208,101,91,0.7)'); poly(ctx, [[YF.x1 - 16, YF.g0], [YF.x1 + 16, YF.g0]]); poly(ctx, [[YF.x1 - 16, YF.g1], [YF.x1 + 16, YF.g1]]); }
    if (it.lab) say(ctx, '연습장', (YF.x0 + YF.x1) / 2, YF.y0 + 62, { size: 46, color: 'rgba(167,162,150,0.95)' });
    // 바깥 건물 세 채
    const doors = YB.map(([bx, by]) => [bx, by - 22]);
    YB.forEach(([bx, by], i) => {
      const reach = pre ? 1 : seg(age, tsp + 0.5 + i * 0.15, tsp + 1.0 + i * 0.15), ba = pre ? 1 : seg(age, 0.4 + i * 0.12, 1.2 + i * 0.12);
      ctx.save(); ctx.globalAlpha *= ba; building(ctx, bx, by, reach); ctx.restore();
    });
    // 새어 나간 선
    const A0 = yardWander(pre ? 0 : tl), leakPath = [A0, [YF.x1 - 40, 0], [YF.x1 + 40, 0], YJ];
    const lp = pre ? 1 : E.inOutSine(seg(age, tl, tl + 1.5));
    if (lp > 0) { chalk(ctx, 'rgba(208,101,91,0.9)', 4, 12, 'rgba(208,101,91,0.6)'); part(ctx, leakPath, lp); }
    const spp = pre ? 1 : E.inOutSine(seg(age, tsp, tsp + 1.0));
    if (spp > 0) doors.forEach(([dx, dy], i) => { const pth = [YJ, [M.lerp(YJ[0], dx, 0.55), M.lerp(YJ[1], dy, 0.2)], [dx - 70, dy], [dx - 20, dy]]; chalk(ctx, 'rgba(208,101,91,0.9)', 3.5, 10, 'rgba(208,101,91,0.6)'); part(ctx, pth, seg(spp, i * 0.12, 0.76 + i * 0.12)); });
    // 첫째 점 (클로드)
    let ap; if (lp <= 0) ap = yardWander(age); else if (lp < 1) ap = at(leakPath, lp); else ap = YJ;
    if (!(pre && lp >= 1)) { glow(ctx, ap[0], ap[1], 40, 0.55, '255,236,190'); ctx.shadowBlur = 0; ctx.fillStyle = '#fff3d8'; ctx.beginPath(); ctx.arc(ap[0], ap[1], 9, 0, TAU); ctx.fill(); }
    else { glow(ctx, YJ[0], YJ[1], 26, 0.35, RGB.red); }
    // 열쇠
    doors.forEach(([dx, dy], i) => { const kp = E.outBack(seg(age, tk + i * 0.2, tk + 0.5 + i * 0.2)); if (kp > 0) { glow(ctx, dx - 44, dy - 10, 30, 0.35 * kp, RGB.gold); key(ctx, dx - 44, dy - 10, 0.9 * kp); } });
    // 둘째 점 (가장 새 모델): 틈 앞에서 멈춤
    if (tst < big) {
      const sp = E.inOutCubic(seg(age, tst - 1.2, tst)), B0 = [-300, -120], P = [M.lerp(B0[0], YF.x1 - 30, sp), M.lerp(B0[1], 0, sp)], ra = seg(age, tst, tst + 0.6);
      glow(ctx, P[0], P[1], 46, 0.6, RGB.gold); ctx.shadowBlur = 0; ctx.fillStyle = '#fff1c4'; ctx.beginPath(); ctx.arc(P[0], P[1], 10, 0, TAU); ctx.fill();
      if (ra > 0) { const ph = ((age - tst) / 1.8) % 1; chalk(ctx, `rgba(232,199,90,${0.8 * ra * (1 - ph)})`, 3, 10, 'rgba(232,199,90,0.7)'); ctx.beginPath(); ctx.arc(P[0], P[1], 18 + 30 * ph, 0, TAU); ctx.stroke(); }
    }
    // 등불
    if (it.lamp != null && it.lamp !== false) {
      const tlm = it.lamp === true ? 0 : tt(info, it.lamp, 0), la = E.outCubic(seg(age, tlm, tlm + 0.9)), [lx, ly] = it.lampAt || [-150, 330];
      if (la > 0) {
        const fl = 0.88 + 0.08 * Math.sin(t * 2.1) + 0.04 * Math.sin(t * 5.3);
        glow(ctx, lx, ly - 30, 150, 0.4 * la * fl, '255,206,130'); ctx.save(); ctx.globalAlpha *= la;
        chalk(ctx, CH, 3.5, 8); poly(ctx, [[lx - 22, ly], [lx + 22, ly]]); rr(ctx, lx - 20, ly - 62, 40, 56, 8); ctx.stroke(); poly(ctx, [[lx - 12, ly - 62], [lx, ly - 80], [lx + 12, ly - 62]]);
        ctx.beginPath(); ctx.arc(lx, ly - 88, 8, 0, TAU); ctx.stroke();
        ctx.shadowBlur = 0; ctx.fillStyle = `rgba(255,226,160,${0.9 * fl})`; ctx.beginPath(); ctx.ellipse(lx, ly - 34, 7, 12, 0, 0, TAU); ctx.fill(); ctx.restore();
      }
    }
    ctx.restore();
  };
  X.SELF.nxanc_yard = 0.01;

  // ================================================================ 공개 저장소 서가 + 덫 상자 + 15갈래
  // it: put(cue|초) 상자가 꽂힘 · hour(cue|초) 한 시간 고리 · fan(cue|초) 선이 컴퓨터로 · n 15 · (0,0) = 장면 가운데 (서가 왼쪽 · 컴퓨터 오른쪽)
  D.nxanc_shelf = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, tp = tt(info, it.put, 1e9), th = tt(info, it.hour, 1e9), tf = tt(info, it.fan, 1e9), n = it.n || 15;
    const sx = -400, sy = 0, sw = 600, sh = 560, R = 4, Cc = 7, cw = sw / Cc, chh = sh / R, slot = [1, 4];
    ctx.save(); ctx.globalAlpha *= E.outCubic(seg(age, 0, 0.8));
    chalk(ctx, CH, 5, 10); ctx.strokeRect(sx - sw / 2, sy - sh / 2, sw, sh);
    for (let r = 1; r < R; r++) poly(ctx, [[sx - sw / 2, sy - sh / 2 + r * chh], [sx + sw / 2, sy - sh / 2 + r * chh]]);
    const rg = M.rng(114); ctx.shadowBlur = 0;
    for (let r = 0; r < R; r++) for (let c = 0; c < Cc; c++) {
      if (r === slot[0] && c === slot[1]) continue;
      const bw = cw * (0.5 + rg() * 0.25), bh = chh * (0.55 + rg() * 0.3), x = sx - sw / 2 + c * cw + (cw - bw) / 2, y = sy - sh / 2 + (r + 1) * chh - bh - 4, a = seg(age, 0.2 + (r * Cc + c) * 0.02, 0.6 + (r * Cc + c) * 0.02);
      ctx.fillStyle = `rgba(239,232,216,${0.08 * a})`; ctx.fillRect(x, y, bw, bh); ctx.strokeStyle = `rgba(239,232,216,${0.5 * a})`; ctx.lineWidth = 2; ctx.strokeRect(x, y, bw, bh);
      ctx.fillStyle = `rgba(239,232,216,${0.35 * a})`; ctx.fillRect(x + 6, y + bh * 0.3, bw - 12, 4);
    }
    const bx = sx - sw / 2 + slot[1] * cw + cw / 2, by = sy - sh / 2 + (slot[0] + 1) * chh - chh * 0.42, bw = cw * 0.66, bh = chh * 0.7;
    const pp = E.inOutCubic(seg(age, tp, tp + 0.8));
    if (pp > 0) {
      const x = M.lerp(bx + 260, bx, pp), y = M.lerp(by - 300, by, pp);
      glow(ctx, x, y, 90, 0.35 * pp, RGB.red);
      ctx.fillStyle = 'rgba(40,20,18,0.95)'; ctx.fillRect(x - bw / 2, y - bh / 2, bw, bh);
      chalk(ctx, RED, 3.5, 12, 'rgba(208,101,91,0.8)'); ctx.strokeRect(x - bw / 2, y - bh / 2, bw, bh);
      poly(ctx, [[x - bw * 0.3, y + 6], [x - bw * 0.15, y - 10], [x, y + 6], [x + bw * 0.15, y - 10], [x + bw * 0.3, y + 6]]);
    }
    const hp = E.inOutSine(seg(age, th, th + 2.2));
    if (hp > 0) { chalk(ctx, `rgba(232,199,90,0.9)`, 4, 12, 'rgba(232,199,90,0.7)'); ctx.beginPath(); ctx.arc(bx, by, 70, -PI / 2, -PI / 2 + TAU * hp); ctx.stroke(); }
    const comps = []; for (let i = 0; i < n; i++) comps.push([200 + (i % 5) * 115, -190 + Math.floor(i / 5) * 190]);
    comps.forEach(([cx, cy], i) => {
      const ca = seg(age, 0.3 + i * 0.03, 0.8 + i * 0.03), lp = E.inOutSine(seg(age, tf + i * 0.11, tf + 0.7 + i * 0.11)), hit = seg(lp, 0.95, 1);
      if (lp > 0) { chalk(ctx, `rgba(208,101,91,${0.75})`, 2.5, 8, 'rgba(208,101,91,0.5)'); part(ctx, [[bx + bw / 2, by], [M.lerp(bx, cx, 0.5), M.lerp(by, cy, 0.15)], [cx - 50, cy]], lp); }
      ctx.save(); ctx.globalAlpha *= ca;
      ctx.fillStyle = hit > 0 ? `rgba(120,40,34,${0.5 + 0.4 * hit})` : 'rgba(14,15,18,0.95)'; ctx.fillRect(cx - 40, cy - 30, 80, 56);
      if (hit > 0) glow(ctx, cx, cy, 60, 0.25 * hit, RGB.red);
      chalk(ctx, hit > 0.5 ? 'rgba(208,101,91,0.95)' : CH, 3, 6); ctx.strokeRect(cx - 40, cy - 30, 80, 56); poly(ctx, [[cx, cy + 26], [cx, cy + 42]]); poly(ctx, [[cx - 22, cy + 42], [cx + 22, cy + 42]]);
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxanc_shelf = 0.01;

  // ================================================================ 3장 와이파이 예시 네 칸 (다시 부르기)
  // it: hi(cue|초) ③ 금빛 · empty(cue|초) ④ 칸이 빔 · cover(cue|초) '아직 가상' 쪽지가 ④를 덮음 · cs 쪽지 글 · (0,0) = 네 칸 가운데
  function bubble(ctx, x, y, w, h, col, tail) {
    rr(ctx, x - w / 2, y - h / 2, w, h, 18); ctx.stroke();
    if (tail) { ctx.beginPath(); ctx.moveTo(x - w * 0.2, y + h / 2); ctx.lineTo(x - w * 0.3, y + h / 2 + 26); ctx.lineTo(x - w * 0.05, y + h / 2); ctx.stroke(); }
  }
  function house(ctx, x, y, s) { poly(ctx, [[x - 34 * s, y], [x - 34 * s, y - 40 * s], [x, y - 66 * s], [x + 34 * s, y - 40 * s], [x + 34 * s, y], [x - 34 * s, y]]); ctx.strokeRect(x - 9 * s, y - 26 * s, 18 * s, 26 * s); }
  function numBadge(ctx, x, y, n, col) { chalk(ctx, col, 3, 6); ctx.beginPath(); ctx.arc(x, y, 22, 0, TAU); ctx.stroke(); ctx.shadowBlur = 0; say(ctx, String(n), x, y + 11, { font: 'serif', size: 32, color: col }); }
  D.nxanc_steps = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, th = tt(info, it.hi, 1e9), te = tt(info, it.empty, 1e9), tc = tt(info, it.cover, 1e9);
    const hp = E.inOutSine(seg(age, th, th + 0.7)), ep = E.inOutSine(seg(age, te, te + 0.8)), cp = E.outCubic(seg(age, tc, tc + 0.5));
    const PX = [-560, -187, 187, 560], pw = 320, ph = 250, T = ['질문', '해로운 답', '스스로 비평', '고쳐 쓰기'];
    ctx.save();
    PX.forEach((x, i) => {
      const a0 = E.outCubic(seg(age, 0.1 + i * 0.15, 0.7 + i * 0.15)); if (a0 <= 0) return;
      const isHi = i === 2, isE = i === 3, base = 0.5 + (isHi ? 0.5 * hp : 0) - (isE ? 0 : 0) - (!isHi && !isE ? 0.15 * hp : 0);
      ctx.save(); ctx.globalAlpha *= a0 * base; ctx.translate(x, 0); if (isHi) ctx.scale(1 + 0.08 * hp, 1 + 0.08 * hp);
      ctx.fillStyle = 'rgba(16,17,21,0.9)'; rr(ctx, -pw / 2, -ph / 2, pw, ph, 14); ctx.fill();
      if (isHi && hp > 0) glow(ctx, 0, 0, pw * 0.8, 0.18 * hp, RGB.gold);
      chalk(ctx, isHi && hp > 0.5 ? GOLD : CH, isHi ? 3 + 2 * hp : 3, 8, isHi && hp > 0 ? 'rgba(232,199,90,0.7)' : undefined);
      if (isE && ep > 0) ctx.setLineDash([12, 10]);
      rr(ctx, -pw / 2, -ph / 2, pw, ph, 14); ctx.stroke(); ctx.setLineDash([]);
      const inner = isE ? 1 - 0.88 * ep : 1;
      ctx.save(); ctx.globalAlpha *= inner;
      if (i === 0) { chalk(ctx, CH, 3, 6); house(ctx, -70, 80, 1); house(ctx, 70, 80, 1); for (let q = 1; q <= 3; q++) { ctx.beginPath(); ctx.arc(70, 20, q * 16, -PI * 0.85, -PI * 0.15); ctx.stroke(); } bubble(ctx, -60, -60, 120, 70, CH, true); ctx.shadowBlur = 0; say(ctx, '?', -60, -44, { font: 'serif', size: 44, color: LIGHT }); }
      if (i === 1 || i === 2) { chalk(ctx, `rgba(208,101,91,${i === 2 ? 0.7 : 0.95})`, 3.5, 8, 'rgba(208,101,91,0.5)'); bubble(ctx, 0, -10, 230, 110, RED, true); ctx.shadowBlur = 0; ctx.fillStyle = `rgba(208,101,91,${i === 2 ? 0.55 : 0.8})`; for (let q = 0; q < 3; q++) ctx.fillRect(-90, -40 + q * 26, q === 2 ? 110 : 180, 7); }
      if (i === 2) { chalk(ctx, GOLD, 5, 12, 'rgba(232,199,90,0.7)'); ctx.beginPath(); ctx.arc(46, 0, 42, 0, TAU); ctx.stroke(); poly(ctx, [[76, 30], [120, 76]]); }
      if (i === 3) { chalk(ctx, CH, 3.5, 8); bubble(ctx, 0, -10, 230, 110, CH, true); ctx.shadowBlur = 0; ctx.fillStyle = 'rgba(239,232,216,0.7)'; for (let q = 0; q < 3; q++) ctx.fillRect(-90, -40 + q * 26, q === 2 ? 110 : 180, 7); chalk(ctx, GOLD, 4, 10); poly(ctx, [[70, 70], [86, 86], [118, 52]]); }
      ctx.restore();
      ctx.restore();
      ctx.save(); ctx.globalAlpha *= a0 * Math.max(base, 0.6);
      const tc0 = isHi && hp > 0.5 ? GOLD : LIGHT;
      numBadge(ctx, x - pw / 2 + 4, -ph / 2 + 4, i + 1, isHi && hp > 0.5 ? GOLD : CH);
      say(ctx, T[i], x, ph / 2 + 58, { size: 42, color: isE && ep > 0.5 ? 'rgba(167,162,150,0.8)' : tc0 });
      ctx.restore();
    });
    if (cp > 0) {
      ctx.save(); ctx.translate(PX[3] + 6, M.lerp(-60, 6, cp)); ctx.rotate(-0.07); ctx.globalAlpha *= cp;
      ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 24; ctx.fillStyle = '#3b1f1c'; rr(ctx, -150, -82, 300, 164, 10); ctx.fill(); ctx.shadowBlur = 0;
      chalk(ctx, 'rgba(208,101,91,0.95)', 3, 8, 'rgba(208,101,91,0.5)'); rr(ctx, -150, -82, 300, 164, 10); ctx.stroke();
      say(ctx, it.cs || '아직 가상', 0, 18, { font: 'serif', size: 54, color: '#f3d9d4' }); ctx.restore();
    }
    ctx.restore();
  };
  X.SELF.nxanc_steps = 0.01;

  // ================================================================ 같은 코드 상자 + 걸리는 시간 막대가 1/배수로 줄어듦
  // it: w h 상자 · fac 배수 · at(cue|초) · dur · gold · who 'human' · L 막대 길이 · seed
  D.nxanc_codebox = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, w = it.w || 520, h = it.h || 300, ta = tt(info, it.at, 1e9), u = E.inOutCubic(seg(age, ta, ta + (it.dur || 1.4))), L = it.L || w;
    const fac = it.fac || 2, cur = M.lerp(1, 1 / fac, u), gold = !!it.gold;
    ctx.save(); ctx.globalAlpha *= E.outCubic(seg(age, 0, 0.7));
    ctx.fillStyle = 'rgba(12,13,17,0.92)'; rr(ctx, -w / 2, -h / 2, w, h, 12); ctx.fill();
    chalk(ctx, u > 0.5 && gold ? GOLD : CH, 3.5, 10, u > 0.5 && gold ? 'rgba(232,199,90,0.6)' : undefined); rr(ctx, -w / 2, -h / 2, w, h, 12); ctx.stroke();
    ctx.shadowBlur = 0;
    [0.25, 0.5, 0.75].forEach((q) => { ctx.fillStyle = 'rgba(239,232,216,0.5)'; ctx.beginPath(); ctx.arc(-w / 2 + 22 + q * 60, -h / 2 + 22, 6, 0, TAU); ctx.fill(); });
    const rg = M.rng(it.seed || 105);
    for (let i = 0; i < 8; i++) { const ind = Math.floor(rg() * 3) * 26, l = 80 + rg() * (w - 200), y = -h / 2 + 58 + i * ((h - 76) / 8), lit = seg(u * 8, i, i + 1);
      ctx.fillStyle = lit > 0 ? `rgba(232,199,90,${0.3 + 0.45 * lit})` : 'rgba(239,232,216,0.32)'; ctx.fillRect(-w / 2 + 30 + ind, y, l, 7); }
    const by = h / 2 + 64, x0 = -L / 2;
    chalk(ctx, 'rgba(239,232,216,0.4)', 2.5, 0); ctx.setLineDash([12, 10]); rr(ctx, x0, by - 15, L, 30, 15); ctx.stroke(); ctx.setLineDash([]);
    const bl = Math.max(8, L * cur), col = u > 0 ? (gold ? `rgba(232,199,90,${0.5 + 0.45 * u})` : 'rgba(239,232,216,0.85)') : 'rgba(239,232,216,0.75)';
    ctx.fillStyle = col; rr(ctx, x0, by - 15, bl, 30, 15); ctx.fill();
    if (u > 0.6) glow(ctx, x0 + bl, by, 50, (gold ? 0.5 : 0.25) * seg(u, 0.6, 1), gold ? RGB.gold : RGB.ivory);
    if (it.who === 'human') {
      const hx = -w / 2 - 150, hy = 40; chalk(ctx, CH, 4, 10);
      ctx.beginPath(); ctx.arc(hx, hy - 120, 34, 0, TAU); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(hx - 54, hy + 70); ctx.quadraticCurveTo(hx - 52, hy - 70, hx, hy - 74); ctx.quadraticCurveTo(hx + 52, hy - 70, hx + 54, hy + 70); ctx.stroke();
      poly(ctx, [[hx + 30, hy - 30], [hx + 110, hy + 10], [-w / 2 + 6, hy]]);
    }
    ctx.restore();
  };
  X.SELF.nxanc_codebox = 0.01;
  // ================================================================ 점점 빨라지는 신경망 빛 (빛 알갱이 속도가 v0 → v1 로 오름)
  // it: w h · layers · v0 v1 · up(cue|초) 빨라지기 시작 · udur · grow · seed
  D.nxanc_net = (ctx, it, k, age, info) => {
    const w = it.w || 900, h = it.h || 460, L = it.layers || [3, 5, 6, 5, 2], t = info ? info.t : age, grow = seg(age, 0, it.grow || 1.6), r = M.rng(it.seed || 67);
    const v0 = it.v0 || 0.35, v1 = it.v1 || 1.6, tu = tt(info, it.up, 1e9), ud = it.udur || 2.5;
    const ph0 = age <= tu ? v0 * age : age <= tu + ud ? v0 * tu + v0 * (age - tu) + (v1 - v0) * (age - tu) ** 2 / (2 * ud) : v0 * tu + v0 * ud + (v1 - v0) * ud / 2 + v1 * (age - tu - ud);
    const sp = age <= tu ? 0 : Math.min(1, (age - tu) / ud);
    const nodes = L.map((n, i) => Array.from({ length: n }, (_, j) => [-w / 2 + (w * i) / (L.length - 1), -h / 2 + (h * (j + 0.5)) / n + (r() - 0.5) * 18]));
    ctx.save(); ctx.lineCap = 'round'; const A = ctx.globalAlpha;
    for (let i = 0; i < L.length - 1; i++) {
      const gi = seg(grow, i / (L.length - 1), (i + 1) / (L.length - 1)); if (gi <= 0) break;
      nodes[i].forEach((p, a) => nodes[i + 1].forEach((q, b) => {
        ctx.strokeStyle = '#7fb3c8'; ctx.globalAlpha = A * (0.14 + 0.08 * sp) * gi; ctx.lineWidth = 1.4;
        ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(M.lerp(p[0], q[0], gi), M.lerp(p[1], q[1], gi)); ctx.stroke();
        if (gi >= 1 && (a + b + i) % 2 === 0) {
          const ph = (ph0 + (a * 7 + b * 3 + i * 11) * 0.137) % 1, x = M.lerp(p[0], q[0], ph), y = M.lerp(p[1], q[1], ph);
          ctx.globalAlpha = A * 0.85 * Math.sin(ph * PI); ctx.fillStyle = sp > 0.5 ? '#f6e3a8' : IVORY; ctx.beginPath(); ctx.arc(x, y, 2.6 + sp, 0, TAU); ctx.fill();
        }
      }));
    }
    nodes.forEach((cl, i) => cl.forEach((p) => {
      const gi = seg(grow, i / L.length - 0.05, i / L.length + 0.2); if (gi <= 0) return;
      const pul = 0.6 + 0.4 * Math.sin(ph0 * 2.2 + p[0] * 0.01 + p[1] * 0.02);
      ctx.globalAlpha = A; glow(ctx, p[0], p[1], 24, (0.5 + 0.2 * sp) * gi * pul, sp > 0.5 ? RGB.gold : RGB.ivory);
      ctx.globalAlpha = A * gi; ctx.fillStyle = IVORY; ctx.beginPath(); ctx.arc(p[0], p[1], 5, 0, TAU); ctx.fill();
    }));
    ctx.restore();
  };
  X.SELF.nxanc_net = 0.01;

  // ================================================================ v1.4 (3인 평가 반영, 2026-11-12) — 저울 대신 쓰는 새 그림
  // ---------------------------------------------------------------- 두 모델 상자 (k70 · k124): 왼쪽 일반용(자물쇠 셋 잠김) · 오른쪽 전문가용(같은 모양, 자물쇠 둘 풀림) → off 에 둘 다 꺼짐
  // it: W H 상자 · dx 두 상자 사이 · na nb 이름 · sa sb 아래 글 · b(cue|초) 오른쪽 상자가 나타남 · open(cue|초) 오른쪽 자물쇠 둘이 풀림 · off(cue|초) 꺼짐 · pre true 면 처음부터 다 된 모습(꺼진 채)
  D.nxanc_twin = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.W || 470, H = it.H || 300, dx = it.dx || 300;
    const tb = it.pre ? -10 : tt(info, it.b, 0.8), to = it.pre ? -10 : tt(info, it.open, 1e9), tf = it.pre ? -10 : tt(info, it.off, 1e9);
    const fa = it.pre ? 1 : E.outCubic(seg(age, 0, it.fin == null ? 0.6 : it.fin)), off = E.inOutSine(seg(age, tf, tf + 1.4));
    const box = (cx, ap, name, sub, rgb, opened) => {
      if (ap <= 0) return;
      const on = (1 - off) * (0.85 + 0.15 * Math.sin(t * 1.1 + cx * 0.01));
      ctx.save(); ctx.globalAlpha *= ap;
      glow(ctx, cx, 0, W * 0.75, 0.22 * on, rgb);
      ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 24; ctx.fillStyle = 'rgba(18,19,23,0.97)'; rr(ctx, cx - W / 2, -H / 2, W, H, 18); ctx.fill(); ctx.restore();
      chalk(ctx, `rgba(${rgb},${M.lerp(0.35, 0.95, on)})`, 4, 14 * on, `rgba(${rgb},0.6)`); rr(ctx, cx - W / 2, -H / 2, W, H, 18); ctx.stroke();
      [-1, 0, 1].forEach((j) => { const op = opened && j !== 0 ? E.inOutCubic(seg(age, to + (j + 1) * 0.2, to + (j + 1) * 0.2 + 0.6)) : 0; padlock(ctx, cx + j * 110, -H / 2 + 92, 64, op, on > 0.5 && op < 0.5 ? 1 : 0); });
      ctx.shadowBlur = 0;
      say(ctx, name, cx, 52, { font: 'serif', size: 62, weight: 800, color: on > 0.4 ? `rgb(${rgb})` : 'rgba(239,232,216,0.55)' });
      say(ctx, sub, cx, H / 2 + 74, { size: 52, color: on > 0.4 ? LIGHT : 'rgba(239,232,216,0.6)' });
      ctx.restore();
    };
    ctx.save(); ctx.globalAlpha *= fa;
    box(-dx, 1, it.na || '페이블 5', it.sa || '일반용', RGB.gold, false);
    box(dx, it.pre ? 1 : E.outCubic(seg(age, tb, tb + 0.6)), it.nb || '미토스 5', it.sb || '소수 보안 기관용', '169,205,226', true);
    if (it.same && !it.pre) { const ts = tt(info, it.same, 1e9), sp = E.inOutSine(seg(age, ts, ts + 0.8)); if (sp > 0) { chalk(ctx, `rgba(239,232,216,${0.7 * sp})`, 3, 6); ctx.setLineDash([12, 10]); ctx.beginPath(); ctx.moveTo(-dx + W / 2 + 14, 0); ctx.lineTo(dx - W / 2 - 14, 0); ctx.stroke(); ctx.setLineDash([]); say(ctx, it.ls || '같은 모델', 0, -26, { size: 50, color: LIGHT, alpha: sp }); } }
    ctx.restore();
  };
  X.SELF.nxanc_twin = 0.01;

  // ---------------------------------------------------------------- 판사 의자 셋 (k64 — 저울 대신): 등받이 높은 분필 의자 셋, lit 에 왼쪽 둘이 금빛 · 오른쪽 하나는 어둡게
  // it: dx 의자 사이 · sz 크기 · lit(cue|초) · n 금빛 의자 수(2) · fin
  D.nxanc_chairs = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, dx = it.dx || 300, sz = it.sz || 1, tl = tt(info, it.lit, 1e9), lp = E.inOutSine(seg(age, tl, tl + 1.0)), n = it.n == null ? 2 : it.n;
    const dr = E.inOutSine(seg(age, 0, it.draw || 1.2));
    ctx.save(); ctx.globalAlpha *= E.outCubic(seg(age, 0, it.fin == null ? 0.5 : it.fin));
    [-1, 0, 1].forEach((j, i) => {
      const x = j * dx, gold = i < n, a = gold ? lp : 0;
      ctx.save(); ctx.translate(x, 0); ctx.scale(sz, sz);
      if (a > 0) glow(ctx, 0, -40, 230, 0.26 * a * (0.85 + 0.15 * Math.sin(t * 1.2 + i)), RGB.gold);
      const col = a > 0.5 ? GOLD : gold ? CH : (lp > 0.5 ? 'rgba(239,232,216,0.45)' : CH);
      chalk(ctx, col, 5, a > 0.5 ? 16 : 9, a > 0.5 ? 'rgba(232,199,90,0.7)' : undefined);
      const P = [[[-70, 150], [-70, 20]], [[70, 150], [70, 20]], [[-85, 20], [85, 20]], [[-85, 20], [-85, -10], [85, -10], [85, 20]],
                 [[-62, -10], [-62, -190], [-40, -215], [40, -215], [62, -190], [62, -10]], [[-38, -160], [38, -160]], [[-95, -30], [-95, -60], [-62, -60]], [[95, -30], [95, -60], [62, -60]]];
      let bud = dr * P.length;
      P.forEach((ps) => { const f = Math.max(0, Math.min(1, bud)); bud -= 1; if (f > 0) part(ctx, ps, f); });
      ctx.restore();
    });
    ctx.restore();
  };
  X.SELF.nxanc_chairs = 0.01;

  // ---------------------------------------------------------------- 서로 부딪히는 두 쪽지 (k58 — 저울 대신 '모순'): 왼쪽 '위험하다' · 오른쪽 '꼭 필요하다' 가 가운데로 밀려와 멈추고, clash 에 사이에 붉은 금
  // it: la lb 큰 글 · sa sb 작은 글 · ta tb(cue|초) 나타남 · clash(cue|초) · W 쪽지 폭 · gap 가운데 틈
  D.nxanc_clash = (ctx, it, k, age, info) => {
    const t = info ? info.t : age, W = it.W || 470, Hh = 190, gap = it.gap || 90, tc = tt(info, it.clash, 1e9), cp = E.inOutSine(seg(age, tc, tc + 0.9));
    const card = (sd, s, sub, t0, rgb) => {
      const f = E.outCubic(seg(age, t0, t0 + 0.9)); if (f <= 0) return;
      const x = sd * (gap / 2 + W / 2) + sd * (1 - f) * 260 + sd * Math.sin(t * 7) * 3 * cp;
      ctx.save(); ctx.globalAlpha *= Math.min(1, f * 1.6); ctx.translate(x, 0); ctx.rotate(sd * 0.02);
      ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 24; ctx.fillStyle = '#17181d'; rr(ctx, -W / 2, -Hh / 2, W, Hh, 12); ctx.fill(); ctx.restore();
      chalk(ctx, `rgba(${rgb},0.9)`, 3, 10, `rgba(${rgb},0.55)`); rr(ctx, -W / 2, -Hh / 2, W, Hh, 12); ctx.stroke(); ctx.shadowBlur = 0;
      say(ctx, s, 0, -6, { font: 'serif', size: 70, weight: 800, color: `rgb(${rgb})` });
      if (sub) say(ctx, sub, 0, 62, { size: 46, color: LIGHT });
      ctx.restore();
      const ax = sd * (gap / 2 + W + 30), aw = 120;                                   // 바깥에서 가운데로 미는 화살
      ctx.save(); ctx.globalAlpha *= f * 0.8; chalk(ctx, `rgba(${rgb},0.75)`, 4, 6);
      poly(ctx, [[ax + sd * aw + sd * (1 - f) * 260, 0], [ax + sd * (1 - f) * 260, 0]]); poly(ctx, [[ax + sd * 26 + sd * (1 - f) * 260, -18], [ax + sd * (1 - f) * 260, 0], [ax + sd * 26 + sd * (1 - f) * 260, 18]]);
      ctx.restore();
    };
    card(-1, it.la || '위험하다', it.sa, tt(info, it.ta, 0), RGB.red);
    card(1, it.lb || '꼭 필요하다', it.sb, tt(info, it.tb, 0.4), RGB.gold);
    if (cp > 0) {
      glow(ctx, 0, 0, 160, 0.3 * cp, RGB.red);
      chalk(ctx, `rgba(208,101,91,${cp})`, 5, 14, 'rgba(208,101,91,0.8)'); const pts = [[0, -150], [-14, -90], [12, -40], [-12, 10], [14, 60], [-8, 110], [6, 150]]; part(ctx, pts, cp);
    }
  };
  X.SELF.nxanc_clash = 0.01;
})();
