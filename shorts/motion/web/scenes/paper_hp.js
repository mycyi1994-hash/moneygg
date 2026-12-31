// 집값 편(housing) 전용 조각: hp_win(밤 아파트 벽, 창 25개 = 서울 25개 구, '내 집' = 셋째 줄 가운데 칸) · hp_lit(진짜 사진 위 빛과 어둠).
// 설계 = docs/편/housing/06_샷표.md 3절. 파이썬 쪽 = eps/_hp_parts.py (win·win_more·win_near·lit …, 값은 거기서 CSV 로 읽어 넘김).
//
// 시각: 파라미터 속 시각은 cue 이름 또는 초(그 조각을 넣은 그림 비트의 시작부터). 모르는 이름이면 console.error → 검사기가 멈춤.
// 이어 그리기: 같은 그림판(gs)에 hp_win 이 여럿이면(붙들기·돌아오기로 뒤 비트가 더 얹은 것) 모두의 할 일을 절대 시각으로 한 줄에 모아
//   벽은 한 번만 그림 → 비트 경계에서 튀지 않음. hp_lit 의 dim 도 같은 자리(rect)끼리 한 줄로 모음.
(() => {
  const X = M.PAPER, D = X.D;
  // 이 편의 바탕·자막 띠: 지폐 초록 띠·명조 대신 밤 벽 색 띠에 고딕 (비트 vis.theme = housing.py 가 모든 비트에 닮)
  X.THEMES.hpnight = { paper: '#0f151f', ink: '#f4ecd8', ink2: '#cfd6de', ochre: '#ffc93c', tint: '#6f7f94', pa: '#18212e', pb: '#0a0f17', dark: 1, band: '8,12,20',
    capBox: 'rgba(9,14,23,0.84)', capText: '#ffffff', capFont: 'sans', capSize: 56, capMid: 1014, capWeight: 700 };
  X.RAWC = X.RAWC || new Set();
  const RAW = (name, fn, self) => { D[name] = fn; X.RAWC.add(name); if (self != null) X.SELF[name] = self; };
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = (a, b, k) => a + (b - a) * k;
  const seg = (t, a, b) => (b <= a ? (t >= a ? 1 : 0) : clamp((t - a) / (b - a)));
  const io = (k) => (k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2), eo = (k) => 1 - Math.pow(1 - k, 3);
  const TAU = Math.PI * 2;

  // ================================================================ 시각·이어 그리기 공통
  const bad = new Set();
  function when(bj, v, who) {                                         // 초 | cue 이름 | 'cue+0.3' | [cue, 0.3] → 절대 시각
    if (v == null) return bj.t0;
    if (v === 'end') return bj.t1;                                    // 엔진(_continuity)이 붙이는 '이 그림 끝까지'
    if (typeof v === 'number') return bj.t0 + v;
    const A = bj.vis.at || {}; let d = 0;
    if (Array.isArray(v)) { d = v[1] || 0; v = v[0]; if (typeof v === 'number') return bj.t0 + v + d; }
    if (A[v] == null) { const m = /^(.*?)([+-]\d*\.?\d+)$/.exec(v); if (m && A[m[1]] != null) { v = m[1]; d += +m[2]; } }
    if (A[v] == null) { if (!bad.has(v)) { bad.add(v); console.error(`${who}: cue '${v}' 가 이 비트의 cue={…} 에 없음`); } return bj.t0; }
    return bj.t0 + A[v] + d;
  }
  let OWN = null, OWNB = null;
  function ownerOf(it) {                                              // 이 조각이 적힌 비트
    if (OWNB !== X.S.B) { OWNB = X.S.B; OWN = new Map(); (OWNB || []).forEach((b) => (b.vis.items || []).forEach((q) => OWN.set(q, b))); PLAN.clear(); DPLAN.clear(); }
    return OWN.get(it);
  }
  const PLAN = new Map(), DPLAN = new Map();
  const mates = (bj, type) => X.S.B.filter((b) => b.gs === bj.gs).flatMap((b) => (b.vis.items || []).filter((q) => q.type === type).map((q) => [q, b]));
  const drawn = {};                                                   // 한 장면 안에서 두 번 그리지 않게 (X.SCREENS 는 장면을 그릴 때마다 새 배열)
  function once(key, ctx) {
    const tok = X.SCREENS, d = drawn[key];
    if (d && d.tok === tok) return false;
    if (ctx.globalAlpha > 0.995) drawn[key] = { tok };
    return true;
  }

  // ================================================================ hp_win: 자리·창마다 다른 살림
  const GU = ['은평구', '강북구', '도봉구', '노원구', '중랑구', '서대문구', '종로구', '성북구', '동대문구', '광진구', '강서구', '마포구', '중구', '성동구', '강동구',
    '양천구', '영등포구', '용산구', '강남구', '송파구', '구로구', '금천구', '관악구', '동작구', '서초구'];
  const HOMEI = 12, HOMES = ['내 집', '1층'];                         // 드나드는 창 = 셋째 줄 가운데 칸 (2026-12-28: 반지하처럼 보이던 맨 아래 26번째 창은 없앰. '1층' 은 옛 이름)
  const CX = [620, 860, 1100, 1340, 1580], CY = [150, 276, 402, 528, 654], WW = 200, WH = 92, X0 = -160, Y0 = -170, GW = 2260, GH = 1220;                           // 카메라가 1.25배로 오른쪽 끝(2008)까지 가도 가장자리가 안 보이게 넉넉히
  const POS = GU.map((_, i) => [CX[i % 5], CY[Math.floor(i / 5)]]), ROOF = 36;
  const cell = (c) => { const i = typeof c === 'number' ? c : HOMES.includes(c) ? HOMEI : GU.indexOf(String(c)); if (i < 0 && !bad.has(c)) { bad.add(c); console.error(`hp_win: 창 이름 '${c}' 없음`); } return i; };
  // 불빛 색 세 가지: 0 따뜻한 노랑 · 1 짙은 주황(백열등) · 2 조금 흰 노랑
  const TONE = [['#fffaf0', '#ffe4ae', '#ffbe68', '#a8571f'], ['#fff2d2', '#ffcb80', '#f09a48', '#86401a'], ['#fffdf6', '#fff0d2', '#f6cc8c', '#a86c34']];
  // p 창짝 수 · lamp 천장등 자리 · tone · mid 방 안(흐리게) · fro 창가(또렷하게) · cur 커튼 [종류, 시작, 끝, 색] · rail 화분대 · tv 푸른 빛
  const DES = [
    { p: 4, lamp: 0.55, tone: 0, mid: [['shelf', 18, 36, 46], ['pic', 92, 30, 22, 16]], fro: [['fern', 158, 1]], cur: [['drape', 0, 0.16, 0], ['drape', 0.88, 1, 0]] },
    { p: 2, lamp: 0.4, tone: 1, mid: [['robe', 120, 50], ['clock', 92, 34]], fro: [], cur: [['sheer', 0.5, 1, 0]], rail: 1 },
    { p: 4, lamp: 0.5, tone: 0, mid: [['fridge', 24], ['pic', 120, 32, 18, 20]], fro: [['pot', 60, 0.8], ['snake', 78, 0.9]], cur: [['sheer', 0.62, 1, 0]] },
    { p: 3, lamp: 0.35, tone: 2, mid: [['shelf', 128, 44, 50]], fro: [['wash', 24, 104]], cur: [['drape', 0.9, 1, 3]] },
    { p: 2, lamp: 0.6, tone: 1, mid: [['boxes', 30]], fro: [], cur: [['blind', 0, 1, 0.62]] },
    { p: 4, lamp: 0.3, tone: 0, mid: [['aircon', 150], ['pic', 88, 32, 26, 18]], fro: [['bush', 40, 1]], cur: [['drape', 0, 0.12, 2], ['sheer', 0.74, 1, 0]] },
    { p: 3, lamp: 0.5, tone: 1, mid: [['robe', 22, 44], ['pend', 104, 26]], fro: [['fern', 172, 0.9]], cur: [['roller', 0.66, 1, 0.55]] },
    { p: 4, lamp: 0.62, tone: 0, mid: [['shelf', 26, 60, 40], ['stand', 176]], fro: [], cur: [['sheer', 0, 0.5, 0], ['drape', 0.92, 1, 1]] },
    { p: 2, lamp: 0.45, tone: 2, mid: [['pic', 60, 34, 34, 18], ['fridge', 160]], fro: [['pot', 30, 1], ['pot', 46, 0.7]], cur: [['drape', 0, 0.1, 0]], rail: 1 },
    { p: 4, lamp: 0.5, tone: 0, mid: [['tvset', 70], ['aircon', 26]], fro: [], cur: [['drape', 0, 0.09, 3], ['drape', 0.82, 1, 3]], tv: 1 },
    { p: 3, lamp: 0.55, tone: 1, mid: [['boxes', 136], ['clock', 60, 32]], fro: [['bush', 36, 0.9], ['snake', 60, 0.8]], cur: [['sheer', 0.34, 0.68, 0]] },
    { p: 4, lamp: 0.4, tone: 0, mid: [['shelf', 116, 60, 52]], fro: [['fern', 24, 1.1]], cur: [['drape', 0.9, 1, 2]] },
    { p: 2, lamp: 0.5, tone: 2, mid: [], fro: [['pot', 150, 0.8]], cur: [['blind', 0, 0.5, 0.9], ['blind', 0.5, 1, 0.42]] },
    { p: 4, lamp: 0.6, tone: 0, mid: [['pic', 40, 30, 26, 20], ['pic', 72, 34, 14, 18], ['stand', 28]], fro: [['bush', 170, 1.1]], cur: [['sheer', 0.5, 0.78, 0]] },
    { p: 3, lamp: 0.5, tone: 1, mid: [['robe', 134, 46]], fro: [['wash', 20, 112]], cur: [['drape', 0, 0.08, 1]] },
    { p: 2, lamp: 0.35, tone: 0, mid: [['fridge', 34], ['pend', 128, 30]], fro: [], cur: [['roller', 0, 0.5, 0.4], ['drape', 0.88, 1, 0]], rail: 1 },
    { p: 4, lamp: 0.55, tone: 0, mid: [['aircon', 170], ['clock', 124, 30], ['shelf', 60, 34, 38]], fro: [['snake', 24, 1.1]], cur: [['sheer', 0, 0.24, 0]] },
    { p: 3, lamp: 0.5, tone: 1, mid: [['pic', 90, 34, 24, 16]], fro: [['pot', 34, 0.9], ['fern', 166, 0.9]], cur: [['drape', 0, 0.12, 2], ['drape', 0.66, 0.78, 2]] },
    { p: 4, lamp: 0.62, tone: 2, mid: [['shelf', 128, 54, 46], ['stand', 24]], fro: [], cur: [['sheer', 0.02, 0.4, 0], ['drape', 0.93, 1, 0]] },
    { p: 4, lamp: 0.46, tone: 0, mid: [['pic', 116, 30, 34, 20], ['stand', 176], ['shelf', 20, 40, 34]], fro: [['bush', 78, 0.8]], cur: [['drape', 0, 0.09, 0], ['drape', 0.94, 1, 0]] },
    { p: 2, lamp: 0.5, tone: 1, mid: [['boxes', 150]], fro: [['wash', 14, 92]], cur: [['sheer', 0.56, 1, 0]] },
    { p: 3, lamp: 0.6, tone: 0, mid: [['robe', 26, 48], ['aircon', 160]], fro: [], cur: [['roller', 0.34, 0.67, 0.7], ['sheer', 0.67, 0.86, 0]], rail: 1 },
    { p: 4, lamp: 0.4, tone: 2, mid: [['shelf', 88, 90, 44]], fro: [['pot', 24, 1], ['snake', 180, 0.8]], cur: [['drape', 0, 0.08, 3]] },
    { p: 4, lamp: 0.52, tone: 0, mid: [['tvset', 116], ['clock', 60, 30]], fro: [['fern', 30, 0.9]], cur: [['drape', 0.86, 1, 1]], tv: 1 },
    { p: 3, lamp: 0.45, tone: 1, mid: [['pic', 74, 32, 22, 18], ['pend', 130, 26]], fro: [['bush', 176, 1]], cur: [['sheer', 0, 0.3, 0], ['drape', 0.92, 1, 2]] },
  ];
  const FAB = [['#e9d2a6', '#b98a52'], ['#b8794a', '#6d3d22'], ['#a9a878', '#5d5a38'], ['#9c7f86', '#4d3a45']];   // 커튼 천 [밝은 주름, 골]

  const cv = (w, h) => { const c = document.createElement('canvas'); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; };
  const R = (n) => M.rng(n);

  // ---------------------------------------------------------------- 살림살이 (창 좌표: 0~W, 0~H · 1 = 벽에서 1px)
  function leaf(g, x, y, len, a, w, col) {
    g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = col; g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(len * 0.5, -w, len, 0); g.quadraticCurveTo(len * 0.5, w, 0, 0); g.fill(); g.restore();
  }
  function pot(g, x, y, w, h, c1, c2) {
    const gr = g.createLinearGradient(x - w / 2, 0, x + w / 2, 0); gr.addColorStop(0, c2); gr.addColorStop(0.35, c1); gr.addColorStop(1, c2);
    g.fillStyle = gr; g.beginPath(); g.moveTo(x - w / 2, y - h); g.lineTo(x + w / 2, y - h); g.lineTo(x + w * 0.38, y); g.lineTo(x - w * 0.38, y); g.closePath(); g.fill();
    g.fillStyle = 'rgba(255,220,160,0.25)'; g.fillRect(x - w * 0.54, y - h - 1.2, w * 1.08, 2);
  }
  const FURN = {
    shelf(g, H, r, x, w, h) {                                         // 책장: 칸마다 책등
      const y = H - h; g.fillStyle = 'rgba(96,52,22,0.88)'; g.fillRect(x, y, w, h + 4);
      const n = Math.max(2, Math.round(h / 15)), ch = h / n;
      for (let i = 0; i < n; i++) {
        g.fillStyle = 'rgba(58,28,10,0.75)'; g.fillRect(x + 1.6, y + i * ch + 1.4, w - 3.2, ch - 2.2);
        let bx = x + 2.4; while (bx < x + w - 4) { const bw = 1.4 + r() * 2.4, bh = (ch - 3.4) * (0.62 + r() * 0.36); if (r() < 0.86) { g.fillStyle = ['#d9a35c', '#8d3f28', '#e8cf9e', '#5f6a4a', '#b5713a', '#40506a'][Math.floor(r() * 6)]; g.fillRect(bx, y + (i + 1) * ch - 0.8 - bh, bw - 0.35, bh); } bx += bw; }
      }
      g.fillStyle = 'rgba(255,222,160,0.5)'; g.fillRect(x, y - 0.6, w, 1.2);
    },
    robe(g, H, r, x, w) { const h = H * 0.74, y = H - h; const gr = g.createLinearGradient(x, 0, x + w, 0); gr.addColorStop(0, '#d8a666'); gr.addColorStop(1, '#a56c38'); g.fillStyle = gr; g.fillRect(x, y, w, h + 4);
      g.fillStyle = 'rgba(70,34,12,0.6)'; g.fillRect(x + w / 2 - 0.4, y + 1, 0.8, h); g.fillRect(x + w / 2 - 3.4, y + h * 0.45, 1, 9); g.fillRect(x + w / 2 + 2.4, y + h * 0.45, 1, 9); g.fillStyle = 'rgba(255,235,190,0.5)'; g.fillRect(x, y, w, 1); },
    fridge(g, H, r, x) { const w = 26, h = H * 0.7, y = H - h; const gr = g.createLinearGradient(x, 0, x + w, 0); gr.addColorStop(0, '#fff0d2'); gr.addColorStop(0.7, '#e5c28a'); gr.addColorStop(1, '#a87a48'); g.fillStyle = gr; g.fillRect(x, y, w, h + 4);
      g.fillStyle = 'rgba(90,50,20,0.55)'; g.fillRect(x, y + h * 0.36, w, 0.8); g.fillRect(x + 3, y + h * 0.2, 1, 8); g.fillRect(x + 3, y + h * 0.42, 1, 12);
      [['#c9543a', 14, 8], ['#4c6a8a', 18, 11], ['#e0b040', 13, 13]].forEach(([c, a, b]) => { g.fillStyle = c; g.fillRect(x + a, y + b, 3, 2.4); }); },
    aircon(g, H, r, x) { const w = 13, h = H * 0.72, y = H - h; const gr = g.createLinearGradient(x, 0, x + w, 0); gr.addColorStop(0, '#d9ac72'); gr.addColorStop(0.4, '#fff2da'); gr.addColorStop(1, '#b58a58'); g.fillStyle = gr; g.beginPath(); g.roundRect(x, y, w, h + 6, 3); g.fill();
      g.fillStyle = 'rgba(90,60,30,0.5)'; for (let i = 0; i < 4; i++) g.fillRect(x + 2, y + 4 + i * 2.2, w - 4, 0.8); },
    pic(g, H, r, x, y, w, h) { g.fillStyle = 'rgba(80,42,16,0.35)'; g.fillRect(x + 1, y - h / 2 + 1.4, w, h); g.fillStyle = '#6b3d1c'; g.fillRect(x, y - h / 2, w, h); g.fillStyle = '#f6e2ba'; g.fillRect(x + 1.4, y - h / 2 + 1.4, w - 2.8, h - 2.8);
      g.save(); g.beginPath(); g.rect(x + 3, y - h / 2 + 3, w - 6, h - 6); g.clip(); g.fillStyle = ['#b98a5a', '#8fa08a', '#a9826a'][Math.floor(r() * 3)]; g.fillRect(x, y - h, w, h * 2); g.fillStyle = 'rgba(70,60,40,0.5)'; g.beginPath(); g.moveTo(x, y + h); g.lineTo(x, y + 2); g.lineTo(x + w * 0.4, y - 3); g.lineTo(x + w * 0.7, y + 2); g.lineTo(x + w, y - 1); g.lineTo(x + w, y + h); g.fill(); g.restore(); },
    clock(g, H, r, x, y) { g.fillStyle = '#7a4a24'; g.beginPath(); g.arc(x, y, 5.6, 0, TAU); g.fill(); g.fillStyle = '#fff4dc'; g.beginPath(); g.arc(x, y, 4.6, 0, TAU); g.fill(); g.strokeStyle = '#4a2c14'; g.lineWidth = 0.8; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 2.6, y - 1.2); g.moveTo(x, y); g.lineTo(x - 0.6, y - 3.4); g.stroke(); },
    boxes(g, H, r, x) { [[0, 0, 26, 18], [4, -16, 20, 15], [24, -2, 18, 13]].forEach(([a, b, w, h], i) => { const y = H - h + b; g.fillStyle = ['#c08a4e', '#d29c5e', '#a97440'][i]; g.fillRect(x + a, y, w, h + 3); g.fillStyle = 'rgba(255,235,200,0.55)'; g.fillRect(x + a + w * 0.42, y, w * 0.16, h); g.fillStyle = 'rgba(70,36,14,0.4)'; g.fillRect(x + a, y, w, 0.7); }); },
    pend(g, H, r, x, y) { g.strokeStyle = 'rgba(70,36,14,0.8)'; g.lineWidth = 0.7; g.beginPath(); g.moveTo(x, 0); g.lineTo(x, y); g.stroke(); g.fillStyle = '#8a4a22'; g.beginPath(); g.moveTo(x - 3, y); g.lineTo(x + 3, y); g.lineTo(x + 10, y + 9); g.lineTo(x - 10, y + 9); g.closePath(); g.fill();
      g.save(); g.shadowColor = '#fff0c4'; g.shadowBlur = 24; g.fillStyle = '#fffbe8'; g.beginPath(); g.ellipse(x, y + 9.4, 8.6, 2.2, 0, 0, TAU); g.fill(); g.fill(); g.restore(); },
    stand(g, H, r, x) { const y = H * 0.46; g.fillStyle = 'rgba(66,34,14,0.85)'; g.fillRect(x - 0.6, y + 10, 1.2, H); g.save(); g.shadowColor = '#fff0c4'; g.shadowBlur = 30; const gr = g.createLinearGradient(0, y - 2, 0, y + 13); gr.addColorStop(0, '#ffd894'); gr.addColorStop(1, '#fffbe6'); g.fillStyle = gr; g.beginPath(); g.moveTo(x - 6, y - 2); g.lineTo(x + 6, y - 2); g.lineTo(x + 9.5, y + 12); g.lineTo(x - 9.5, y + 12); g.closePath(); g.fill(); g.fill(); g.restore(); },
    tvset(g, H, r, x) { g.fillStyle = '#2a1a12'; g.fillRect(x, H * 0.36, 46, 26); const gr = g.createLinearGradient(x, 0, x + 46, 30); gr.addColorStop(0, '#cfe6ff'); gr.addColorStop(1, '#6fa3d8'); g.fillStyle = gr; g.fillRect(x + 1.4, H * 0.36 + 1.4, 43.2, 23.2); g.fillStyle = '#7a4826'; g.fillRect(x - 8, H * 0.36 + 34, 62, 20); },
  };
  const FRONT = {                                                     // 창가: 뒤에서 빛을 받아 거의 그림자 (가장자리만 밝음)
    fern(g, H, r, x, s, dark) { const y = H - 9 * s; for (let i = 0; i < 13; i++) { const a = -Math.PI / 2 + (i - 6) * 0.27 + (r() - 0.5) * 0.12, L = (17 + r() * 9) * s; leaf(g, x, y, L, a, 2.1 * s, i % 3 ? dark[0] : dark[1]); } pot(g, x, H + 1, 13 * s, 10 * s, '#a2603a', '#4c2614'); },
    bush(g, H, r, x, s, dark) { const y = H - 14 * s; for (let i = 0; i < 26; i++) { const a = r() * TAU, d = Math.sqrt(r()) * 13 * s; leaf(g, x + Math.cos(a) * d - 2, y - 4 * s + Math.sin(a) * d * 0.8, (5 + r() * 4) * s, r() * TAU, 2 * s, r() < 0.62 ? dark[0] : dark[1]); } pot(g, x, H + 1, 14 * s, 9 * s, '#d8c8aa', '#6e5a40'); },
    snake(g, H, r, x, s, dark) { for (let i = 0; i < 7; i++) leaf(g, x + (i - 3) * 1.7 * s, H - 8 * s, (24 + r() * 12) * s, -Math.PI / 2 + (i - 3) * 0.085, 1.9 * s, i % 2 ? dark[0] : dark[1]); pot(g, x, H + 1, 12 * s, 9 * s, '#e6dcc6', '#75634a'); },
    pot(g, H, r, x, s, dark) { for (let i = 0; i < 9; i++) leaf(g, x, H - 9 * s, (8 + r() * 6) * s, -Math.PI / 2 + (i - 4) * 0.32, 2 * s, i % 2 ? dark[0] : dark[1]); pot(g, x, H + 1, 11 * s, 9 * s, '#b06a42', '#512a18'); },
    wash(g, H, r, x0, x1) {                                           // 빨래 건조대: 뒤에서 빛이 비치는 천
      const y = H * 0.36; g.strokeStyle = 'rgba(60,34,18,0.85)'; g.lineWidth = 0.7; g.beginPath(); g.moveTo(x0 - 4, y); g.lineTo(x1 + 4, y); g.moveTo(x0 - 4, y); g.lineTo(x0 - 4, y - H); g.moveTo(x1 + 4, y); g.lineTo(x1 + 4, y - H); g.stroke();
      const C = [['#f3d6a4', '#c99a5e'], ['#ab6a44', '#74402a'], ['#efe2c8', '#b8a07a'], ['#82918c', '#4d5a57'], ['#dfab84', '#a06c46']]; let x = x0, i = Math.floor(r() * 5);
      while (x < x1 - 10) {
        const kind = i % 3, w = kind === 0 ? 21 : kind === 1 ? 13 : 16, h = kind === 0 ? 25 : kind === 1 ? 34 : 18, [a, b] = C[i % 5], yt = y + (kind === 1 ? -0.6 : 1.6), P = new Path2D();
        if (kind === 1) { P.moveTo(x, yt); P.lineTo(x + w, yt); P.quadraticCurveTo(x + w - 0.8, yt + h * 0.5, x + w + 0.3, yt + h); P.quadraticCurveTo(x + w * 0.5, yt + h + 1, x + 0.2, yt + h - 0.6); P.closePath(); }
        else { const s = w * 0.27; P.moveTo(x + s, yt); P.quadraticCurveTo(x + w / 2, yt + 4.4, x + w - s, yt); P.quadraticCurveTo(x + w - s * 0.4, yt + 1, x + w, yt + h * 0.34); P.lineTo(x + w - s * 0.72, yt + h * 0.43); P.quadraticCurveTo(x + w - s * 1.02, yt + h * 0.36, x + w - s * 0.92, yt + h); P.quadraticCurveTo(x + w / 2, yt + h + 1.4, x + s * 0.92, yt + h - 0.4); P.quadraticCurveTo(x + s * 1.02, yt + h * 0.36, x + s * 0.72, yt + h * 0.43); P.lineTo(x, yt + h * 0.34); P.quadraticCurveTo(x + s * 0.4, yt + 1, x + s, yt); P.closePath(); }
        const gr = g.createLinearGradient(0, yt, 0, yt + h); gr.addColorStop(0, a); gr.addColorStop(1, b); g.fillStyle = gr; g.fill(P); g.save(); g.clip(P);
        for (let q = 0; q < 7; q++) { const fx = x + r() * w, fw = 1.2 + r() * 2.6, k = g.createLinearGradient(fx - fw, 0, fx + fw, 0), dk = r() < 0.6; k.addColorStop(0, 'rgba(0,0,0,0)'); k.addColorStop(0.5, dk ? 'rgba(70,34,14,0.3)' : 'rgba(255,240,206,0.34)'); k.addColorStop(1, 'rgba(0,0,0,0)'); g.save(); g.translate(fx, yt); g.transform(1, 0, (r() - 0.5) * 0.22, 1, 0, 0); g.translate(-fx, -yt); g.fillStyle = k; g.fillRect(fx - fw, yt + r() * h * 0.3, fw * 2, h); g.restore(); }   // 늘어진 주름
        if (kind !== 1) { g.strokeStyle = 'rgba(80,42,20,0.45)'; g.lineWidth = 0.45; g.beginPath(); g.moveTo(x + w * 0.27, yt); g.quadraticCurveTo(x + w / 2, yt + 5.6, x + w * 0.73, yt); g.moveTo(x + w * 0.05, yt + h * 0.31); g.lineTo(x + w * 0.21, yt + h * 0.4); g.moveTo(x + w * 0.95, yt + h * 0.31); g.lineTo(x + w * 0.79, yt + h * 0.4); g.moveTo(x, yt + h - 1.6); g.lineTo(x + w, yt + h - 1.4); g.stroke(); }
        else { g.fillStyle = 'rgba(255,240,210,0.4)'; g.fillRect(x, yt + h * 0.82, w, 1.1); g.fillRect(x, yt + h * 0.87, w, 0.5); }
        g.restore(); g.fillStyle = '#d6543c'; [0.3, 0.7].forEach((q, n) => { g.fillStyle = n ? '#4f7f9a' : '#c9583c'; g.fillRect(x + w * q - 0.5, y - 1.6, 1, 3.6); });
        x += w + 2.8; i += 2;
      }
    },
  };

  function roomOn(d, W, H, S, seed) {                                 // 불 켜진 방 (커튼·창틀 빼고)
    const c = cv(W * S, H * S), g = c.getContext('2d'), T = TONE[d.tone], r = R(seed), lx = d.lamp * W, u = W / 200; g.scale(S, S);
    const back = cv(W * S, H * S), b = back.getContext('2d'); b.scale(S, S);
    const gr = b.createRadialGradient(lx, H * 0.06, 2, lx, H * 0.2, W * 0.78);
    gr.addColorStop(0, T[0]); gr.addColorStop(0.2, T[1]); gr.addColorStop(0.55, T[2]); gr.addColorStop(1, T[3]); b.fillStyle = gr; b.fillRect(0, 0, W, H);
    const cv0 = H * 0.17, sx = W * 0.05;                              // 아래에서 올려다본 방: 천장과 옆벽이 조금 보임
    b.fillStyle = 'rgba(255,246,222,0.55)'; b.beginPath(); b.moveTo(0, 0); b.lineTo(W, 0); b.lineTo(W - sx, cv0); b.lineTo(sx, cv0); b.closePath(); b.fill();
    b.fillStyle = 'rgba(110,56,18,0.26)'; b.beginPath(); b.moveTo(0, 0); b.lineTo(sx, cv0); b.lineTo(sx, H); b.lineTo(0, H); b.closePath(); b.fill();
    b.beginPath(); b.moveTo(W, 0); b.lineTo(W - sx, cv0); b.lineTo(W - sx, H); b.lineTo(W, H); b.closePath(); b.fill();
    b.fillStyle = 'rgba(120,62,22,0.35)'; b.fillRect(sx, cv0 - 0.3, W - 2 * sx, 0.9);
    const low = b.createLinearGradient(0, H * 0.45, 0, H); low.addColorStop(0, 'rgba(120,58,16,0)'); low.addColorStop(1, 'rgba(98,40,10,0.55)'); b.fillStyle = low; b.fillRect(0, 0, W, H);
    b.save(); b.scale(u, u); const h0 = H / u;
    d.mid.forEach(([k, ...a]) => FURN[k](b, h0, r, ...a)); b.restore();
    b.save(); b.shadowColor = '#fff4d2'; b.shadowBlur = 26 * S * 0.5; b.fillStyle = '#fffdf2'; b.beginPath(); b.roundRect(lx - 17 * u, H * 0.055, 34 * u, H * 0.05, 2 * u); b.fill(); b.fill(); b.restore();   // 천장등
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.filter = `blur(${(d.soft == null ? 0.7 : d.soft) * S}px)`; g.drawImage(back, 0, 0); g.drawImage(back, 0, 0); g.restore();
    g.save(); g.scale(u, u); d.fro.forEach(([k, ...a]) => FRONT[k](g, H / u, r, ...a, ['#3b3a1c', '#6d5f2a'])); g.restore();
    const v = g.createRadialGradient(lx, H * 0.3, H * 0.4, lx, H * 0.4, W * 0.85); v.addColorStop(0, 'rgba(90,36,8,0)'); v.addColorStop(1, 'rgba(62,22,6,0.5)'); g.fillStyle = v; g.fillRect(0, 0, W, H);
    return c;
  }
  function roomOff(on, W, H, S, seed) {                               // 꺼진 방: 같은 살림이 어슴푸레, 유리에 하늘빛
    const c = cv(W * S, H * S), g = c.getContext('2d'), r = R(seed + 500);
    g.filter = 'grayscale(1) brightness(0.17) contrast(1.05)'; g.drawImage(on, 0, 0); g.filter = 'none';
    g.scale(S, S); g.globalCompositeOperation = 'multiply'; g.fillStyle = '#7f9cc6'; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'screen';
    const sky = g.createLinearGradient(0, 0, W * 0.12, H); sky.addColorStop(0, 'rgba(70,98,138,0.44)'); sky.addColorStop(0.42, 'rgba(48,70,104,0.26)'); sky.addColorStop(0.62, 'rgba(24,34,52,0.1)'); sky.addColorStop(1, 'rgba(10,14,22,0)');
    g.fillStyle = sky; g.fillRect(0, 0, W, H);
    g.globalCompositeOperation = 'source-over'; let x = -6; g.fillStyle = 'rgba(9,13,21,0.5)';            // 유리에 비친 건너편 지붕선
    while (x < W) { const w = 14 + r() * 34, h = H * (0.28 + r() * 0.26); g.fillRect(x, H - h, w, h); x += w + r() * 7; }
    g.fillStyle = 'rgba(160,190,230,0.05)'; g.beginPath(); const a = W * (0.12 + r() * 0.5); g.moveTo(a, 0); g.lineTo(a + W * 0.16, 0); g.lineTo(a + W * 0.02, H); g.lineTo(a - W * 0.14, H); g.closePath(); g.fill();
    return c;
  }
  // 커튼 한 폭: on·off 두 그림. 위쪽 레일에 매달려 흔들림
  function curtain(k, W, H, S, seed, on) {
    const [kind, a, b, col] = k, w = (b - a) * W, u = W / 200, hang = kind === 'drape' || kind === 'sheer', c = cv((w + 4) * S, H * S), g = c.getContext('2d'), r = R(seed + 40); g.scale(S, S); g.translate(2, 0);
    if (kind === 'blind') {
      const h = H * col, st = 4.6 * u; for (let y = 2; y < h; y += st) { const gr = g.createLinearGradient(0, y, 0, y + st); if (on) { gr.addColorStop(0, '#fff0cc'); gr.addColorStop(0.55, '#f0bd78'); gr.addColorStop(0.8, '#9c5f2c'); } else { gr.addColorStop(0, '#2c3a50'); gr.addColorStop(0.7, '#1a2434'); gr.addColorStop(1, '#0c121c'); }
        g.fillStyle = gr; g.fillRect(0.8, y, w - 1.6, st * 0.84); }
      g.fillStyle = on ? '#8a5226' : '#1c2738'; g.fillRect(0.8, h, w - 1.6, 2.2 * u); g.fillStyle = on ? 'rgba(120,66,26,0.7)' : 'rgba(10,14,22,0.7)'; [0.2, 0.8].forEach((q) => g.fillRect(w * q, 0, 0.7 * u, h));
    } else if (kind === 'roller') {
      const h = H * col, gr = g.createLinearGradient(0, 0, 0, h); if (on) { gr.addColorStop(0, '#ffe7b8'); gr.addColorStop(1, '#f0b86c'); } else { gr.addColorStop(0, '#2b384c'); gr.addColorStop(1, '#1b2534'); }
      g.fillStyle = gr; g.fillRect(0.6, 0, w - 1.2, h); g.fillStyle = on ? 'rgba(140,80,30,0.8)' : 'rgba(9,13,20,0.8)'; g.fillRect(0.6, h - 1.6 * u, w - 1.2, 1.6 * u);
      for (let i = 0; i < 26; i++) { g.fillStyle = `rgba(120,70,30,${on ? 0.05 : 0.02})`; g.fillRect(0.6, r() * h, w - 1.2, 0.5); }
    } else {
      const sheer = kind === 'sheer', F = FAB[col || 0], n = Math.max(3, Math.round(w / u / (sheer ? 5.2 : 4))); let x = 0;
      for (let i = 0; i < n; i++) {                                   // 주름마다 밝은 등·어두운 골 (너비가 조금씩 다름)
        const fw = (w / n) * (0.75 + r() * 0.5), x1 = i === n - 1 ? w : Math.min(w, x + fw), gr = g.createLinearGradient(x, 0, x1, 0);
        if (on) { if (sheer) { gr.addColorStop(0, 'rgba(214,150,84,0.62)'); gr.addColorStop(0.45, 'rgba(255,238,204,0.74)'); gr.addColorStop(1, 'rgba(226,166,98,0.6)'); } else { gr.addColorStop(0, F[1]); gr.addColorStop(0.45, F[0]); gr.addColorStop(1, F[1]); } }
        else { const o = sheer ? 0.62 : 0.94; gr.addColorStop(0, `rgba(12,17,26,${o})`); gr.addColorStop(0.45, `rgba(36,47,66,${o})`); gr.addColorStop(1, `rgba(14,20,30,${o})`); }
        g.fillStyle = gr; g.fillRect(x, 0, x1 - x + 0.3, H); x = x1; if (x >= w) break;
      }
      if (on) { const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, 'rgba(255,236,190,0.3)'); gr.addColorStop(0.5, 'rgba(255,200,120,0.04)'); gr.addColorStop(1, 'rgba(80,34,10,0.42)'); g.globalCompositeOperation = 'source-atop'; g.fillStyle = gr; g.fillRect(-2, 0, w + 4, H); }
    }
    return { c, x: a * W, w, hang, side: a < 0.02 ? -1 : b > 0.98 ? 1 : 0 };
  }
  function frameOf(d, W, H, S, on) {                                  // 알루미늄 창틀 (켜지면 안쪽 모서리에 빛)
    const c = cv(W * S, H * S), g = c.getContext('2d'), u = W / 200, t = 3.4 * u, n = d.p; g.scale(S, S);
    const bar = (x, y, w, h) => { if (!on) { const v = h > w, gr = v ? g.createLinearGradient(x, 0, x + w, 0) : g.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, '#3a4656'); gr.addColorStop(0.3, '#232c38'); gr.addColorStop(1, '#0d1219'); g.fillStyle = gr; g.fillRect(x, y, w, h); }
      else { g.fillStyle = 'rgba(255,196,116,0.5)'; const e = 0.55 * u, a = t * 0.9, z = H - t * 1.15; if (h > w) { if (x > 1) g.fillRect(x, a, e, z - a); if (x + w < W - 1) g.fillRect(x + w - e, a, e, z - a); } else if (y > 1 || h > t) g.fillRect(t, y > H / 2 ? y : y + h - e, W - 2 * t, e); } };
    bar(0, 0, W, t * 0.9); bar(0, H - t * 1.15, W, t * 1.15); bar(0, 0, t * 0.9, H); bar(W - t * 0.9, 0, t * 0.9, H);
    for (let i = 1; i < n; i++) { const wd = (n === 4 && i === 2 ? 5.4 : 3.4) * u; bar(W * i / n - wd / 2, 0, wd, H); }
    if (d.rail || n === 2) bar(0, H * 0.74, W, 2.2 * u);
    return c;
  }
  function railOf(W, H, S, seed) {                                    // 창 밖 화분대: 쇠창살 + 화분
    const c = cv((W + 12) * S, 60 * S * W / 200), g = c.getContext('2d'), u = W / 200, r = R(seed + 90); g.scale(S * u, S * u); g.translate(6, 0);
    const dk = ['#141b16', '#263022']; [[26, 0.8], [50, 0.6], [142, 0.9], [168, 0.7]].forEach(([x, s], i) => (i % 2 ? FRONT.pot : FRONT.bush)(g, 46, r, x, s * 0.9, dk));
    g.save(); g.globalCompositeOperation = 'source-atop'; g.fillStyle = 'rgba(8,12,20,0.72)'; g.fillRect(-8, 0, 220, 60); g.restore();
    g.fillStyle = '#080c12'; g.fillRect(-4, 20, 208, 1.8); g.fillRect(-4, 47, 208, 2.4); for (let x = -3; x < 204; x += 7.4) g.fillRect(x, 20, 1.1, 28);
    g.fillStyle = 'rgba(120,146,184,0.28)'; g.fillRect(-4, 20, 208, 0.6); g.fillRect(-4, 47, 208, 0.6);
    return c;
  }
  const SPR = {};
  function sprites(i, W, H, S) {
    const k = `${i}|${W}x${H}@${S}`; if (SPR[k]) return SPR[k];
    const d = typeof i === 'string' ? NEARD[i] : DES[i], seed = 101 + (typeof i === 'string' ? (i === 'L' ? 61 : 73) : i * 13), on = roomOn(d, W, H, S, seed), off = roomOff(on, W, H, S, seed);
    const ember = (src, w, dx, k) => { const c = cv(src.width, src.height), g = c.getContext('2d'); g.drawImage(src, 0, 0); g.globalCompositeOperation = 'source-atop'; g.save(); g.scale(S, S);     // 약한 불: 등 하나만 켜진 방 — 등 둘레만 호박색, 구석은 어두움
      g.globalCompositeOperation = 'multiply'; const lx = d.lamp * W - dx, q = g.createRadialGradient(lx, H * 0.12, 2, lx, H * 0.3, W * 0.62); q.addColorStop(0, '#d98a48'); q.addColorStop(0.3, '#8f4c22'); q.addColorStop(0.7, '#4b2410'); q.addColorStop(1, '#2a1409'); g.fillStyle = q; g.fillRect(0, 0, w, H); g.restore();
      if (k) { g.globalCompositeOperation = 'destination-in'; g.drawImage(src, 0, 0); } return c; };
    const lowc = ember(on, W, 0, false);
    const o = { d, W, H, on, low: lowc, off, cOn: d.cur.map((q, j) => curtain(q, W, H, S, seed + j * 7, true)), cOff: d.cur.map((q, j) => curtain(q, W, H, S, seed + j * 7, false)), cLow: null, fOff: frameOf(d, W, H, S, false), fOn: frameOf(d, W, H, S, true) };
    o.cLow = o.cOn.map((q) => ember(q.c, q.w + 4, q.x - 2, true));
    if (d.rail) o.rail = railOf(W, H, S, seed);
    const pad = 46 * W / 200, bs = Math.min(1, 1.2 * 200 / W), bl = cv((W + 2 * pad) * bs, (H + 2 * pad) * bs), g = bl.getContext('2d');   // 밝은 창에서 렌즈로 번지는 빛
    g.filter = `blur(${11 * bs * W / 200}px)`; g.drawImage(on, pad * bs, pad * bs, W * bs, H * bs); o.bloom = bl; o.pad = pad;
    return (SPR[k] = o);
  }
  // 창 하나를 지금 밝기로 (0,0 = 창 왼쪽 위). sw = 커튼이 흔들리는 세기
  function windowAt(ctx, o, b, t, i, sw, breeze, bare) {
    const { W, H } = o, a0 = ctx.globalAlpha, ph = i * 2.37, u = W / 200, on = Math.min(1, b);
    ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.clip();
    const aLow = on < 0.004 || on >= 0.8 ? 0 : Math.min(1, on / 0.3), aOn = Math.pow(clamp((on - 0.16) / 0.64), 1.15);   // 꺼짐 → 약한 호박색 → 환한 방
    const mix3 = (offI, lowI, onI, x, w) => { if (aLow < 1 && aOn < 1) ctx.drawImage(offI, x, 0, w, H); if (aLow > 0) { ctx.globalAlpha = a0 * aLow; ctx.drawImage(lowI, x, 0, w, H); } if (aOn > 0) { ctx.globalAlpha = a0 * aOn; ctx.drawImage(onI, x, 0, w, H); } ctx.globalAlpha = a0; };
    mix3(o.off, o.low, o.on, 0, W);
    if (o.d.tv && on > 0.1) {                                         // 텔레비전 빛이 벽에 어른거림
      const f = 0.5 + 0.28 * Math.sin(t * 3.1 + ph) * Math.sin(t * 1.27) + 0.22 * Math.sin(t * 7.3 + ph); const tx = W * 0.5, gr = ctx.createRadialGradient(tx, H * 0.5, 6 * u, tx, H * 0.5, 80 * u);
      gr.addColorStop(0, `rgba(120,180,255,${0.4 * f * on})`); gr.addColorStop(1, 'rgba(120,180,255,0)'); ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over';
    }
    o.cOff.forEach((q, j) => {
      const amp = q.hang ? (breeze ? 0.13 : 0.018) * sw : 0, s = amp * (Math.sin(t * (breeze ? 1.5 : 0.8 + (i % 5) * 0.09) + ph + j) + 0.45 * Math.sin(t * 2.3 + ph * 1.7)) + (breeze ? -0.1 * sw * (0.6 + 0.4 * Math.sin(t * 0.9)) * (q.side || 1) : 0);
      const piv = q.side < 0 ? 0 : q.side > 0 ? q.w : q.w / 2, z = 1 + (q.hang ? 0.012 * sw * Math.sin(t * 0.63 + ph + j) : 0);
      ctx.save(); ctx.translate(q.x + piv, 0); ctx.transform(z, 0, s, 1, 0, 0); ctx.translate(-piv - 2, 0);
      if (breeze && q.hang) {                                         // 바람이 든 창: 천이 물결치며 부풂
        const n = 14, c = q.c, sh = c.height / n; for (let m = 0; m < n; m++) { const e = m / n, dx = e * e * 7 * u * sw * Math.sin(t * 2.1 - e * 3.4 + ph), wz = 1 + 0.07 * e * sw * Math.sin(t * 1.7 - e * 2.6); ctx.drawImage(c, 0, m * sh, c.width, sh + 1, dx, m * H / n, (q.w + 4) * wz, H / n + 0.6); }
      } else {
        mix3(q.c, o.cLow[j], o.cOn[j].c, 0, q.w + 4);
      }
      ctx.restore();
    });
    ctx.drawImage(o.fOff, 0, 0, W, H);
    if (on > 0.004) { ctx.globalAlpha = a0 * on; ctx.drawImage(o.fOn, 0, 0, W, H); ctx.globalAlpha = a0; }
    ctx.restore(); if (!bare) glowAt(ctx, o, b);
  }
  function glowAt(ctx, o, b) {                                        // 밝은 창에서 번지는 빛 + 창 밖 화분대 (창을 두 겹으로 그릴 때도 한 번만)
    const { W, H } = o, u = W / 200, a0 = ctx.globalAlpha;
    if (b > 0.3) { ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = a0 * Math.min(1, (b - 0.3) * 0.75); ctx.drawImage(o.bloom, -o.pad, -o.pad, W + 2 * o.pad, H + 2 * o.pad); ctx.restore(); }
    if (o.rail) ctx.drawImage(o.rail, -6 * u, H - 34 * u, W + 12 * u, 60 * u);
  }

  // ---------------------------------------------------------------- 벽 (한 번 그려 둠). 재질(제 빛깔) → 밤빛을 곱한 것 + 창빛을 곱한 조각
  const SW = 1.3;
  function noise(g, W, H, seed, cellPx, a, mode, ox = 0, oy = 0) {
    const n = 128, c = cv(n, n), x = c.getContext('2d'), im = x.createImageData(n, n), r = R(seed); for (let i = 0; i < n * n; i++) { const v = 128 + (r() - 0.5) * 220; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; } x.putImageData(im, 0, 0);
    g.save(); g.globalCompositeOperation = mode || 'overlay'; g.globalAlpha = a; g.imageSmoothingQuality = 'high'; const s = n * cellPx; for (let y = oy; y < oy + H; y += s) for (let q = ox; q < ox + W; q += s) g.drawImage(c, q, y, s, s); g.restore();
  }
  function tiles(g, x0, y0, x1, y1, tw, th, seed) {                   // 낡은 타일 결: 장마다 밝기가 조금씩, 줄눈
    const r = R(seed); g.fillStyle = '#6f6a64'; g.fillRect(x0, y0, x1 - x0, y1 - y0);
    for (let y = y0, j = 0; y < y1; y += th, j++) for (let x = x0 - (j % 2 ? tw / 2 : 0); x < x1; x += tw) {
      const v = r(), l = 128 + (v - 0.5) * 22 + (r() < 0.05 ? (r() - 0.6) * 44 : 0); g.fillStyle = `rgb(${l + 8},${l + 2},${l - 6})`; const a = Math.max(x0, x + 0.6), b = Math.min(x1, x + tw - 0.6); if (b > a) g.fillRect(a, y + 0.6, b - a, th - 1.2);
      g.fillStyle = 'rgba(255,255,255,0.10)'; if (b > a) g.fillRect(a, y + 0.6, b - a, 0.8);
    }
  }
  function acUnit(g, x, y, w) {                                       // 실외기 + 받침 + 배관
    const h = w * 0.76; g.fillStyle = 'rgba(0,0,0,0.42)'; g.fillRect(x + 5, y + 7, w + 3, h + 4);
    const gr = g.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, '#d4d1c8'); gr.addColorStop(1, '#a29e94'); g.fillStyle = gr; g.beginPath(); g.roundRect(x, y, w, h, 2.4); g.fill();
    const cx = x + w * 0.4, cy = y + h * 0.5, R0 = h * 0.4; g.fillStyle = '#3f3e3b'; g.beginPath(); g.arc(cx, cy, R0, 0, TAU); g.fill(); g.strokeStyle = 'rgba(190,186,176,0.75)'; g.lineWidth = 1; for (let q = 1; q < 5; q++) { g.beginPath(); g.arc(cx, cy, R0 * q / 4.6, 0, TAU); g.stroke(); } for (let q = 0; q < 8; q++) { g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(q * TAU / 8) * R0, cy + Math.sin(q * TAU / 8) * R0); g.stroke(); }
    g.fillStyle = 'rgba(60,58,54,0.7)'; for (let q = 0; q < 7; q++) g.fillRect(x + w * 0.8, y + h * 0.16 + q * h * 0.1, w * 0.14, 1.2);
    g.strokeStyle = '#4a4742'; g.lineWidth = 2.4; g.beginPath(); g.moveTo(x - 3, y + h + 1.5); g.lineTo(x + w + 3, y + h + 1.5); g.moveTo(x + 5, y + h); g.lineTo(x + 5, y + h + 13); g.moveTo(x + w - 5, y + h); g.lineTo(x + w - 5, y + h + 13); g.stroke();
  }
  function pipe(g, x, y0, y1, w) { const sh = g.createLinearGradient(x + w * 0.3, 0, x + w * 2.1, 0); sh.addColorStop(0, 'rgba(0,0,0,0.5)'); sh.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = sh; g.fillRect(x + w * 0.3, y0, w * 1.8, y1 - y0); const gr = g.createLinearGradient(x - w / 2, 0, x + w / 2, 0); gr.addColorStop(0, '#6c6862'); gr.addColorStop(0.32, '#bdb8ae'); gr.addColorStop(1, '#5a5650'); g.fillStyle = gr; g.fillRect(x - w / 2, y0, w, y1 - y0);
    for (let y = y0 + 40; y < y1; y += 126) { g.fillStyle = '#5e5a54'; g.fillRect(x - w / 2 - 3, y, w + 6, 5); g.fillStyle = 'rgba(255,255,255,0.2)'; g.fillRect(x - w / 2 - 3, y, w + 6, 1); } }
  const BE = 1846;                                                    // 건물 오른쪽 끝 (그 너머 = 밤하늘과 먼 동네 그림자)
  function albedo() { return M.cached('hpw-alb', GW * SW, GH * SW, (g) => { g.scale(SW, SW); g.translate(-X0, -Y0); paintAlbedo(g); }); }
  function paintAlbedo(g) {                                           // 벽의 제 빛깔 (빛 없이). g 는 이미 벽 좌표 → 어떤 배율로도 같은 벽을 그림 (paintNight 의 또렷한 타일)
      const r = R(2611); g.fillStyle = '#8a857d'; g.fillRect(X0, Y0, GW, GH);
      tiles(g, X0, 44, BE, 716, 30, 9.6, 7);
      tiles(g, X0, 716, BE, 868, 74, 30, 9);                          // 1층은 큰 돌판
      g.fillStyle = 'rgba(30,26,22,0.3)'; g.fillRect(X0, 716, GW, 152);
      // 계단실: 안으로 들어간 세로 띠 + 반 층씩 어긋난 작은 창
      g.fillStyle = '#7b7770'; g.fillRect(150, 44, 176, 824); let gr = g.createLinearGradient(150, 0, 190, 0); gr.addColorStop(0, 'rgba(0,0,0,0.6)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(150, 44, 40, 824); g.fillStyle = 'rgba(255,255,255,0.28)'; g.fillRect(324, 44, 3, 824); g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(327, 44, 5, 824);
      
      [87, 213, 339, 465, 591].forEach((y) => { g.fillStyle = '#4d4a46'; g.fillRect(196, y - 36, 88, 66); g.fillStyle = '#33343a'; g.fillRect(201, y - 31, 38, 56); g.fillRect(242, y - 31, 38, 56); g.fillStyle = 'rgba(200,214,236,0.16)'; g.fillRect(201, y - 31, 38, 20); g.fillRect(242, y - 31, 38, 14); g.fillStyle = '#a7a297'; g.fillRect(190, y + 30, 100, 5); });
      // 층마다 튀어나온 콘크리트 띠
      [87, 213, 339, 465, 591, 717].forEach((y) => { const s = g.createLinearGradient(0, y + 7, 0, y + 34); s.addColorStop(0, 'rgba(0,0,0,0.46)'); s.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = s; g.fillRect(332, y + 7, BE - 332, 27);
        const c = g.createLinearGradient(0, y - 7, 0, y + 8); c.addColorStop(0, '#c4beb2'); c.addColorStop(0.25, '#a39d92'); c.addColorStop(1, '#7c776f'); g.fillStyle = c; g.fillRect(332, y - 7, BE - 332, 15); for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(40,34,28,${0.05 + r() * 0.1})`; g.fillRect(332 + r() * 1500, y - 7, 2 + r() * 26, 15); } });
      // 창 둘레 테와 창턱
      POS.forEach(([cx, cy]) => { const x = cx - WW / 2, y = cy - WH / 2; g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(x - 5, y - 4, WW + 12, WH + 10); g.fillStyle = '#a8a296'; g.fillRect(x - 7, y - 7, WW + 14, WH + 13); g.fillStyle = '#5c5852'; g.fillRect(x - 3, y - 3, WW + 6, WH + 5);
        const s = g.createLinearGradient(0, y + WH + 1, 0, y + WH + 9); s.addColorStop(0, '#d0cabd'); s.addColorStop(1, '#8f897e'); g.fillStyle = s; g.fillRect(x - 10, y + WH + 1, WW + 20, 7);
        for (let i = 0; i < 9; i++) { const sx = x - 8 + r() * (WW + 14), h = 14 + r() * 44, q = g.createLinearGradient(0, y + WH + 8, 0, y + WH + 8 + h); q.addColorStop(0, `rgba(28,22,16,${0.16 + r() * 0.2})`); q.addColorStop(1, 'rgba(28,22,16,0)'); g.fillStyle = q; g.fillRect(sx, y + WH + 8, 1.5 + r() * 5, h); } });
      // 금 간 자리를 메운 자국 (낡은 아파트)
      [[372, 96, 7], [1712, 330, 8], [1468, 90, 4], [432, 520, 6]].forEach(([x, y, n]) => { g.strokeStyle = 'rgba(196,190,178,0.42)'; g.lineWidth = 4.4; g.lineJoin = 'round'; g.beginPath(); g.moveTo(x, y); for (let i = 0; i < n; i++) { x += (r() - 0.5) * 34; y += 14 + r() * 30; g.lineTo(x, y); } g.stroke(); });
      pipe(g, 492, 44, 868, 11); pipe(g, 980, 94, 716, 9); pipe(g, 1702, 44, 868, 11);
      g.strokeStyle = '#9a8748'; g.lineWidth = 3.4; g.beginPath(); g.moveTo(470, 868); g.lineTo(470, 44); [122, 248, 374, 500, 626].forEach((y) => { g.moveTo(470, y); g.lineTo(512, y); }); g.stroke();   // 가스관
      [[388, 128], [388, 380], [388, 506], [1738, 254], [1738, 380], [1738, 632]].forEach(([x, y]) => { acUnit(g, x, y, 58); g.strokeStyle = 'rgba(214,208,196,0.8)'; g.lineWidth = 3.4; g.beginPath(); g.moveTo(x + 50, y + 8); g.bezierCurveTo(x + 66, y - 8, x + 74, y - 18, x < 900 ? 510 : 1690, y - 20); g.stroke(); });
      // 1층: 공동 현관 (불 꺼짐)
      g.fillStyle = '#5b5751'; g.fillRect(606, 738, 250, 130); g.fillStyle = '#23262b'; g.fillRect(622, 752, 218, 116); g.fillStyle = '#6a675f'; [622, 692, 728, 766, 836].forEach((x) => g.fillRect(x, 752, 4, 116)); g.fillRect(622, 780, 218, 3); g.fillStyle = '#b4aea2'; g.fillRect(584, 728, 294, 13); g.fillStyle = 'rgba(0,0,0,0.5)'; g.fillRect(596, 741, 270, 14);
      for (let i = 0; i < 12; i++) { g.fillStyle = '#8f8a80'; g.fillRect(890 + (i % 6) * 15, 772 + Math.floor(i / 6) * 22, 13, 19); g.fillStyle = 'rgba(20,20,20,0.6)'; g.fillRect(892 + (i % 6) * 15, 776 + Math.floor(i / 6) * 22, 9, 1.6); }   // 우편함
      // 옥상 난간
      g.fillStyle = '#b7b1a5'; g.fillRect(X0, 36, BE - X0 + 8, 12); g.fillStyle = 'rgba(0,0,0,0.4)'; g.fillRect(X0, 48, BE - X0, 8);
      noise(g, GW, GH, 31, 26, 0.22, null, X0, Y0); noise(g, GW, GH, 37, 7, 0.16, null, X0, Y0); noise(g, GW, GH, 41, 110, 0.24, null, X0, Y0);
      for (let i = 0; i < 90; i++) { const x = 340 + r() * 1480, y = 60 + r() * 640, h = 40 + r() * 130, q = g.createLinearGradient(0, y, 0, y + h); q.addColorStop(0, `rgba(24,20,16,${0.05 + r() * 0.09})`); q.addColorStop(1, 'rgba(24,20,16,0)'); g.fillStyle = q; g.fillRect(x, y, 3 + r() * 16, h); }   // 빗물 자국
  }
  function nightWall() { return M.cached('hpw-night', GW * SW, GH * SW, (g) => { g.drawImage(albedo(), 0, 0); g.scale(SW, SW); g.translate(-X0, -Y0); paintNight(g); }); }
  function paintNight(g) {                                            // 밤빛을 곱한 벽 + 하늘·먼 동네 (g 에 paintAlbedo 가 그려져 있어야 함)
      g.globalCompositeOperation = 'multiply'; let q = g.createLinearGradient(0, 20, 0, 880); q.addColorStop(0, '#465a80'); q.addColorStop(0.4, '#384964'); q.addColorStop(1, '#263347'); g.fillStyle = q; g.fillRect(X0, Y0, GW, GH);
      q = g.createRadialGradient(1120, 380, 240, 1120, 420, 1250); q.addColorStop(0, '#ffffff'); q.addColorStop(0.55, '#d2d8e2'); q.addColorStop(1, '#8e98a8'); g.fillStyle = q; g.fillRect(X0, Y0, GW, GH);
      g.globalCompositeOperation = 'source-over';
      const sky = (y0, h, x, w) => { const s = g.createLinearGradient(0, Y0, 0, 880); s.addColorStop(0, '#0a1120'); s.addColorStop(0.2, '#101b30'); s.addColorStop(0.75, '#1b2a44'); s.addColorStop(1, '#24334c'); g.fillStyle = s; g.fillRect(x, y0, w, h); };
      sky(Y0, 36 - Y0, X0, GW); sky(Y0, GH, BE + 8, X0 + GW - BE);
      // 구름은 따로 (clouds): 벽 위를 천천히 흘러감
      const r = R(77); g.fillStyle = '#0b111c'; let x = BE + 8; [[0, 60, 470], [44, 58, 560], [92, 70, 420]].forEach(([dx, w, y]) => g.fillRect(x + dx, y, w, 900)); g.fillStyle = '#0e1624'; g.fillRect(x, 640, 200, 400);   // 먼 동네 (불빛 없음)
      g.fillStyle = 'rgba(0,0,0,0.5)'; g.fillRect(BE, 44, 8, 830);
      antenna(g);
      g.fillStyle = '#070b11'; g.fillRect(X0, 868, GW, 200);
  }
  function antenna(g) { g.strokeStyle = '#070b12'; g.lineWidth = 3; g.beginPath(); g.moveTo(1716, 36); g.lineTo(1716, -90); g.moveTo(1688, -40); g.lineTo(1744, -40); g.moveTo(1694, -58); g.lineTo(1738, -58); g.moveTo(1700, -24); g.lineTo(1732, -24); g.stroke(); }   // 안테나 (하늘 글 legend 자리를 비켜 오른쪽 끝에)
  // 밤구름: 도시 불빛을 받은 옅은 구름 결 (양 끝이 이어지는 긴 띠). 지붕 위 하늘에서 벽보다 조금 빠르게 옆으로 흐름
  const CLV = 13;                                                     // 벽에 대해 흐르는 빠르기 px/초
  function cloudBand() {
    return M.cached('hpw-clouds', GW, ROOF - Y0, (g) => { const r = R(58); g.filter = 'blur(5px)'; for (let i = 0; i < 54; i++) { const cx = r() * GW, cy = r() * (24 - Y0), L = 90 + r() * 200, up = r() < 0.6; for (let j = 0; j < 9; j++) { const u = (r() + r()) / 2 - 0.5, w = 26 + r() * 52, y = cy + (r() - 0.5) * 22, h = w * (0.2 + r() * 0.22), a = (r() - 0.5) * 0.3; g.fillStyle = up ? `rgba(92,114,150,${0.03 + r() * 0.05})` : `rgba(5,9,18,${0.05 + r() * 0.08})`;
      [-GW, 0, GW].forEach((d) => { const x = cx + u * L * 2 + d; if (x < -320 || x > GW + 320) return; g.beginPath(); g.ellipse(x, y, w, h, a, 0, TAU); g.fill(); }); } } g.filter = 'none'; });
  }
  function clouds(ctx, t, moon, left) {                               // left = 하늘이 이어지는 왼쪽 끝 (건물을 오른쪽으로 민 화면은 더 멀리)
    const a0 = ctx.globalAlpha, c = cloudBand(), h = ROOF - Y0, off = ((t * CLV) % GW + GW) % GW; ctx.save(); ctx.beginPath(); ctx.rect(left, Y0, X0 + GW - left, h); ctx.clip();
    [1, moon > 0.01 ? MOON * moon : 0].forEach((al, n) => { if (al <= 0) return; if (n) ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = a0 * al; for (let x = X0 + off - GW * 2; x < X0 + GW; x += GW) if (x + GW > left) ctx.drawImage(c, x, Y0, GW, h); });
    ctx.restore(); antenna(ctx);
  }
  // 카메라가 1.25배 넘게 다가가면 같은 벽을 2.2배로 다시 그린 조각(4 × 2 칸)으로 바꿈 → 2배로 다가가도 창틀·타일이 또렷함. 보이는 칸만 만듦
  const HS = 2.2, HNX = 4, HNY = 2, HW = GW / HNX, HH = GH / HNY, HP = 3;
  function hiTile(i, j) { return M.cached(`hpw-hi-${i}-${j}`, (HW + 2 * HP) * HS, (HH + 2 * HP) * HS, (g) => { g.scale(HS, HS); g.translate(-(X0 + i * HW - HP), -(Y0 + j * HH - HP)); paintAlbedo(g); paintNight(g); }); }
  function wall(ctx, hk, view, add) {                                 // hk 0~1 = 또렷한 조각을 섞는 만큼, view = 지금 보이는 벽 좌표 상자, add = 빛을 더하는 겹(칸이 겹치는 가장자리가 두 번 더해지지 않게 꼭 맞게 자름)
    const a = ctx.globalAlpha; if (hk < 1) ctx.drawImage(nightWall(), X0, Y0, GW, GH); if (hk <= 0) return;
    ctx.save(); ctx.globalAlpha = a * hk; for (let j = 0; j < HNY; j++) for (let i = 0; i < HNX; i++) { const x = X0 + i * HW, y = Y0 + j * HH; if (x > view[2] || x + HW < view[0] || y > view[3] || y + HH < view[1]) continue; if (add) ctx.drawImage(hiTile(i, j), HP * HS, HP * HS, HW * HS, HH * HS, x, y, HW, HH); else ctx.drawImage(hiTile(i, j), x - HP, y - HP, HW + 2 * HP, HH + 2 * HP); } ctx.restore();
  }
  // 불이 거의 다 꺼지면 눈이 어둠에 익듯 벽이 조금 밝아지고 층 띠·창틀·난간 윤곽이 드러남 (불은 꺼진 채, 폰에서도 '창 스물다섯 칸'으로 보이게). m 0~1
  const MOON = 0.45;                                                  // 다 꺼졌을 때 벽 전체에 더하는 밝기 (0.45 = 45%)
  function moonWall(ctx, m, B) {                                      // 빛은 왼쪽 위(하늘)에서: 윗모서리·창턱이 밝고 세로는 약하게
    if (m < 0.01) return; const a0 = ctx.globalAlpha; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const c = (v) => `rgba(140,160,190,${(v * m).toFixed(3)})`, box = (v, x, y, w, h) => { ctx.fillStyle = c(v); ctx.fillRect(x, y, w, h); };
    box(0.26, X0 - 460, ROOF, BE - X0 + 468, 2.6); box(0.1, X0 - 460, ROOF + 2.6, BE - X0 + 468, 9);
    [87, 213, 339, 465, 591, 717].forEach((y) => { box(0.24, 332, y - 7, BE - 332, 2.2); box(0.09, 332, y - 4.8, BE - 332, 10); });
    box(0.12, BE - 3, 48, 3, 820); box(0.12, 324, 48, 2.6, 820);
    POS.forEach(([cx, cy], i) => {
      const k = 1 - Math.min(1, B[i] * 2.2), x = cx - WW / 2, y = cy - WH / 2, n = DES[i].p; if (k <= 0) return; ctx.globalAlpha = a0 * k;
      box(0.24, x - 7, y - 7, WW + 14, 2.4); box(0.2, x - 7, y - 4.6, 3.6, WH + 7); box(0.13, x + WW + 3.4, y - 4.6, 3.6, WH + 7);      // 창 둘레 테: 위 · 왼쪽 · 오른쪽
      box(0.3, x - 10, y + WH + 1, WW + 20, 2.6); box(0.1, x - 10, y + WH + 3.6, WW + 20, 4.4);                                       // 창턱
      box(0.17, x + 0.8, y + 1, WW - 1.6, 1.6); box(0.17, x + 0.8, y + 2.6, 1.7, WH - 5.6); box(0.1, x + WW - 2.5, y + 2.6, 1.7, WH - 5.6); box(0.17, x + 0.8, y + WH - 3, WW - 1.6, 1.4);   // 알루미늄 창틀
      for (let q = 1; q < n; q++) box(0.24, x + WW * q / n - 1.7, y + 3, 2.1, WH - 6);
    });
    ctx.restore();
  }
  function lawn() {                                                   // 앞마당 키 작은 나무들 (초점 밖)
    return M.cached('hpw-lawn', GW * 0.8, 260 * 0.8, (g) => { const r = R(83); g.scale(0.8, 0.8); g.filter = 'blur(3px)';
      for (let i = 0; i < 1500; i++) { const x = r() * GW, top = 62 + 26 * Math.sin(x * 0.011) + 16 * Math.sin(x * 0.037 + 2), y = top + Math.pow(r(), 0.7) * 170; g.fillStyle = r() < 0.75 ? '#060a0d' : y < top + 26 ? '#141d22' : '#0b1114'; g.beginPath(); g.ellipse(x, y, 9 + r() * 16, 5 + r() * 9, r() * 3, 0, TAU); g.fill(); } });
  }
  function branch() {                                                 // 오른쪽 끝 겨울 나뭇가지 (초점 밖, 살짝 흔들림)
    return M.cached('hpw-branch', 760, 900, (g) => { const r = R(91); g.filter = 'blur(2.6px)'; g.strokeStyle = '#04070b'; g.lineCap = 'round';
      const go = (x, y, a, l, w) => { if (l < 14 || w < 0.7) return; const x1 = x + Math.cos(a) * l, y1 = y + Math.sin(a) * l; g.lineWidth = w; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a + 0.2) * l * 0.5, y + Math.sin(a + 0.2) * l * 0.5, x1, y1); g.stroke(); const n = 2 + (r() < 0.45 ? 1 : 0); for (let i = 0; i < n; i++) go(x1, y1, a + (r() - 0.5) * 1.25, l * (0.66 + r() * 0.2), w * 0.66); };
      go(640, 900, -Math.PI / 2 + 0.12, 190, 17); go(652, 720, -Math.PI / 2 - 0.2, 96, 8); g.filter = 'none'; g.globalCompositeOperation = 'destination-out'; const q = g.createLinearGradient(380, 0, 520, 0); q.addColorStop(0, '#000'); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(0, 0, 520, 900); });
  }
  const GLOW = {};
  function spill(i) {                                                 // 창 하나가 벽에 흘리는 빛 = 벽 재질 × 따뜻한 빛 × 번짐
    if (GLOW[i]) return GLOW[i];
    const [cx, cy] = POS[i], pw = 150, ph = 104, w = WW + 2 * pw, h = WH + 2 * ph, S = 1, x = cx - WW / 2 - pw, y = cy - WH / 2 - ph, c = cv(w * S, h * S), g = c.getContext('2d');
    g.drawImage(albedo(), (x - X0) * SW, (y - Y0) * SW, w * SW, h * SW, 0, 0, w, h);
    g.globalCompositeOperation = 'multiply'; g.fillStyle = TONE[DES[i].tone][2]; g.fillRect(0, 0, w, h);
    const m = cv(w, h), k = m.getContext('2d'); const soft = (bl, a, ex, dy) => { k.save(); k.shadowColor = `rgba(0,0,0,${a})`; k.shadowBlur = bl; k.shadowOffsetX = 3000; k.fillStyle = '#000'; k.fillRect(pw - ex - 3000, ph - ex + dy, WW + 2 * ex, WH + 2 * ex); k.restore(); };
    soft(26, 0.5, 2, 3); soft(80, 0.34, 0, 8); soft(170, 0.3, -6, 10);
    k.globalCompositeOperation = 'destination-in'; const e = k.createRadialGradient(w / 2, h / 2, h * 0.3, w / 2, h / 2, w * 0.5); e.addColorStop(0, '#000'); e.addColorStop(1, 'rgba(0,0,0,0)'); k.save(); k.translate(0, h / 2); k.scale(1, h / w * 1.02); k.translate(0, -h / 2); k.fillStyle = e; k.fillRect(0, -h, w, h * 3); k.restore();
    g.globalCompositeOperation = 'destination-in'; g.drawImage(m, 0, 0);
    return (GLOW[i] = { c, x, y, w, h });
  }

  // ---------------------------------------------------------------- 할 일 → 창마다 밝기 시간표
  // 흐름: 벽이 늘 한결같은 속도로 옆으로 흐름 (카메라가 왼쪽으로 천천히 지나가는 것처럼 벽·창·테·구 이름이 함께 오른쪽으로). 연도·안내 글·왼쪽 글은 화면에 고정.
  // 재 봄: 초당 8px 이면 불 켜진 벽도 다 꺼진 벽도 완성 영상 눈금(0.25초)에서 1.7 을 넘음 → 조금 넉넉히 10. 이 그림판의 한가운데(last 가 있으면 그 창을 끄는 때)에 제자리.
  const FLOW = 10;
  function plan(bj, it) {
    const key = bj.gs; if (PLAN.has(key)) return PLAN.get(key);
    const P = { ev: GU.map(() => []), lab: [], show: [], dim: [], foc: [], quiet: [], breeze: [], sweep: [], hop: [], ring: [], solo: [], leg: [], tag: [], near: null, flow: FLOW, flow0: null, size: 44, lx: 240, ly: 208, swap: 0, homeT: Infinity, moon: null, k: 1, ox: 0, t0: Infinity };
    let vals = null, year = null; const who = 'hp_win';
    const bright = (y, floor) => { const v = vals[y]; if (!v) { console.error(`hp_win: ${y} 값이 없음`); return GU.map(() => 0); } const up = v.filter((q) => q >= 0), lo = Math.min(...up), hi = Math.max(...up); return v.map((q) => (q < 0 ? 0 : floor + (1 - floor) * (hi > lo ? (q - lo) / (hi - lo) : 1))); };
    mates(bj, 'hp_win').forEach(([q, b]) => {
      const T = (v) => when(b, v, who), s0 = T(q.t) + (q.dt || 0), first = P.t0 === Infinity, r = R(q.seed || 5); if (first) P.t0 = s0;
      if (q.vals) vals = q.vals; const fl = q.floor == null ? 0.15 : q.floor;
      if (q.near) P.near = q.near; if (q.size) P.size = q.size; if (q.lx != null) P.lx = q.lx; if (q.ly != null) P.ly = q.ly; if (q.swap != null) P.swap = q.swap; if (q.moon != null) P.moon = q.moon; if (q.flow != null) { P.flow = Array.isArray(q.flow) ? q.flow[0] : +q.flow; if (Array.isArray(q.flow) && q.flow[1] != null) { P.flow0 = T(q.flow[1]); P.flowSet = 1; } }
      if (q.firstX != null) { P.k = Math.min(1, (1800 - q.firstX) / (POS[24][0] - POS[0][0] + WW)); P.ox = q.firstX - (POS[0][0] - WW / 2) * P.k; }   // 첫 창 줄이 x = firstX 에서 시작하고 마지막 줄이 1800 에서 끝나게 (넘치면 건물을 그만큼 작게)
      const ys = q.year == null ? [] : Array.isArray(q.year) ? q.year.map(([a, y]) => [T(a), y]) : [[s0, q.year]];
      ys.forEach(([a, y], j) => {
        year = y; if (!q.month) P.lab.push({ t: a, s: `${y}년` }); const B = bright(y, fl), start = first && j === 0;
        if (q.off && B.every((v) => v === 0)) return;                                        // 끄는 차례(off)가 따로 있음
        for (let i = 0; i < 25; i++) {
          if (start && q.on) {                                                               // 하나씩 켜짐: 시작 창에서 옆으로 번짐
            const [a0, a1, from] = q.on, p0 = POS[cell(from == null ? '송파구' : from)], ds = POS.slice(0, 25).map((p, n) => Math.hypot((p[0] - p0[0]) / 240, (p[1] - p0[1]) / 126) + R(n * 7 + 3)() * 1.3), ord = ds.map((d, n) => [d, n]).sort((m, n) => m[0] - n[0]).findIndex((m) => m[1] === i);
            P.ev[i].push({ t: s0 - 1, b: 0, d: 0 }); P.ev[i].push({ t: lerp(T(a0), T(a1), 1 - Math.pow(1 - ord / 24, 1.5)), b: B[i], d: 0.12 }); continue;
          }
          P.ev[i].push(start && a <= s0 + 0.02 ? { t: a - 1, b: B[i], d: 0 } : { t: a + r() * (q.spread == null ? 0.32 : q.spread), b: B[i], d: 0.16 });
        }
      });
      if (q.off) {                                                                           // 많이 내린 구부터 하나씩, 점점 느려짐
        const held = [...(q.mark || []).map((m) => cell(m[1])), ...(q.last ? [cell(q.last[1])] : [])];   // 말에 맞춰 따로 끄는 창 (mark·last)은 이 차례에서 뺌 — 나머지 차례는 그대로
        const [a, z, p] = q.off, v = vals[year], t0 = T(a), t1 = T(z), o = v.map((x, i) => [x, i]).filter((x) => x[0] < 0 && !held.includes(x[1])).sort((x, y) => x[0] - y[0]);
        o.forEach(([, i], k) => P.ev[i].push({ t: lerp(t0, t1, Math.pow(k / (o.length - 1), p || 2)), b: 0, d: 0.14 }));
      }
      if (q.month) {                                                                         // 달마다 전달보다 내린 구가 꺼짐
        const B = bright(q.base, fl); if (first) { for (let i = 0; i < 25; i++) P.ev[i].push({ t: s0 - 1, b: B[i], d: 0 }); P.lab.push({ t: s0 - 1, s: q.month0 || '2026년' }); }
        q.month.forEach(([a, m]) => { const t = T(a), dn = q.downs[m]; if (!dn) { console.error(`hp_win: ${m} 달 값이 없음`); return; } const [y, mo] = m.split('-'); P.lab.push({ t, s: `${y}년 ${+mo}월` });
          for (let i = 0; i < 25; i++) P.ev[i].push({ t: t + 0.05 + (dn.indexOf(GU[i]) >= 0 ? 0.13 * dn.indexOf(GU[i]) : 0), b: dn.indexOf(GU[i]) >= 0 ? 0 : B[i], d: 0.14, keep: 1 }); });
      }
      (q.mark || []).forEach(([a, c, dly, out]) => {                                         // 말에 맞춰: 금색 테 → 곧바로 불이 꺼지고 → 테도 사라짐
        const t = T(a), i = cell(c), off = t + (dly == null ? 0.3 : dly); if (i < 0) return; P.ev[i].push({ t: off, b: 0, d: 0.12 }); P.ring.push({ t, end: off + (out == null ? 0.38 : out), c: i, mark: 1 }); });
      if (q.last && cell(q.last[1]) >= 0) { P.ev[cell(q.last[1])].push({ t: T(q.last[0]), b: 0, d: 0.12 }); if (!P.flowSet) P.flow0 = T(q.last[0]); }
      (q.ring || []).forEach(([a, z, c]) => { if (cell(c) >= 0) P.ring.push({ t: T(a), end: z == null ? 1e9 : T(z), c: cell(c) }); });
      (q.tag || []).forEach(([a, z, c, str, where, size]) => { if (cell(c) >= 0) P.tag.push({ t: T(a) <= s0 + 0.02 && first ? T(a) - 9 : T(a), end: z == null ? 1e9 : T(z), c: cell(c), s: str || c, where: where || 'in', size }); });
      (q.solo || []).forEach(([a, c, up, dn, rest]) => P.solo.push({ t: T(a) <= s0 + 0.02 && first ? T(a) - 9 : T(a), cs: c == null ? [] : [].concat(c).map(cell), bare: HOMES.includes(c), up, dn, rest: rest == null ? 0.3 : rest }));
      if (q.legend === false) P.leg.forEach((l) => { l.end = Math.min(l.end, s0); }); else (q.legend || []).forEach(([a, z, str, size]) => P.leg.push({ t: T(a) <= s0 + 0.02 && first ? T(a) - 9 : T(a), end: z == null ? 1e9 : T(z), s: str, size: size || 48 }));
      (q.lit || []).forEach(([a, c, b2, d]) => { const i = cell(c); if (i < 0) return; const at0 = T(a) <= s0 + 0.02 && first; if (HOMES.includes(c)) P.homeT = Math.min(P.homeT, at0 ? T(a) - 9 : T(a)); P.ev[i].push({ t: at0 ? s0 - 0.5 : T(a), b: b2, d: at0 ? 0 : d == null ? 0.16 : d }); });
      (q.dim || []).forEach(([a, v, d], n) => P.dim.push({ t: n === 0 && first && T(a) <= s0 + 0.02 ? T(a) - 9 : T(a), v, d: d == null ? 0.9 : d }));
      (q.focus || []).forEach(([a, c, n, na, end, col]) => P.foc.push({ t: T(a), nt: na == null ? T(a) : T(na), c: cell(c), name: c, num: n, end: end == null ? null : T(end), col }));
      (q.quiet || []).forEach(([a, z, box, m]) => P.quiet.push({ t: T(a), end: z == null ? 1e9 : T(z), box: box || 'left', m: m == null ? 0.25 : m }));
      if (q.breeze) P.breeze.push({ t: s0, c: cell(q.breeze) });
      (q.sweep || []).forEach(([a, d, al, dir]) => P.sweep.push({ t: T(a), d: d || 3.2, a: al == null ? 0.42 : al, dir: dir || 1 }));
      if (q.hop) { const h = q.hop.map((v) => (typeof v === 'string' && GU.includes(v) ? v : T(v))); P.hop.push(h); }
      if (q.label === false) P.show.push({ t: s0, v: 0, d: 0.3 }); else if (Array.isArray(q.label)) { if (q.label[0] != null) { if (!first) P.show.push({ t: s0, v: 0, d: 0.3 }); P.show.push({ t: T(q.label[0]), v: 1, d: 0.3 }); } else if (first) P.show.push({ t: s0 - 1, v: 1, d: 0.3 }); if (q.label[1] != null) P.show.push({ t: T(q.label[1]), v: 0, d: 0.3 }); } else if (first) P.show.push({ t: s0 - 1, v: 1, d: 0.3 });
    });
    P.ev.forEach((e) => e.sort((a, b) => a.t - b.t)); ['lab', 'show', 'dim', 'foc', 'hop', 'ring', 'solo', 'leg'].forEach((k) => P[k].sort((a, b) => a.t - b.t));
    P.foc.forEach((f, i) => { const n = P.foc[i + 1]; if (n && (f.end == null || f.end > n.t)) f.end = n.t; });
    P.ring.forEach((g, i) => { const n = P.ring[i + 1]; if (g.mark && n && n.mark && g.end > n.t + 0.04) g.end = n.t + 0.04; });   // 다음 구를 짚으면 앞 테는 바로 내림
    P.solo.forEach((q, i) => { q.end = P.solo[i + 1] ? P.solo[i + 1].t : 1e9; });
    if (P.flow0 == null) P.flow0 = (bj.gs + (bj.ge || bj.t1)) / 2;
    PLAN.set(key, P); return P;
  }
  // 창마다 지금 밝기: 시간표 × 벽 전체 밝기(dim) → 한 칸만 남기는 때(solo)에는 나머지가 rest(0.3)로 가라앉고 그 창만 환함
  function brights(P, t) {
    const dimv = track(P.dim, t, 1); let B = P.ev.map((e, i) => track(e, t, 0) * (i === HOMEI ? lerp(dimv, 1, seg(t, P.homeT, P.homeT + 0.2)) : dimv));
    if (P.solo.length) B = B.map((b, i) => { let mul = 1, up = 0; for (const q of P.solo) { if (t < q.t) break; mul = lerp(mul, !q.cs.length ? 1 : q.rest, io(seg(t, q.t, q.t + 0.3))); up = lerp(up, q.cs.includes(i) ? 1 : 0, io(seg(t, q.t, q.t + 0.14))); } return lerp(b * mul, 1.06, up); });
    return { B, dimv };
  }
  function track(ev, t, v0, f = io) { let v = v0; for (const e of ev) { if (t < e.t) break; const v1 = e.b == null ? e.v : e.b; v = lerp(v, v1, e.d ? f(seg(t, e.t, e.t + e.d)) : 1); } return v; }

  let SWP = null;
  function sweep(ctx, t, q) {                                         // 골목을 도는 차의 전조등이 벽을 훑고 지나감 (꺼진 벽이 멈춰 보이지 않게)
    const k = (t - q.t) / q.d; if (k <= 0 || k >= 1) return; const w = 1150, h = 880, S = 0.5, e = lerp(k, io(k), 0.35), cx = q.dir < 0 ? lerp(2350, -250, e) : lerp(-250, 2350, e), cy = 620 - 150 * Math.sin(k * Math.PI), a = Math.sin(k * Math.PI) * q.a;
    if (!SWP) SWP = cv(w * S, h * S); const g = SWP.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'copy'; g.drawImage(albedo(), (cx - w / 2 - X0) * SW, (cy - h / 2 - Y0) * SW, w * SW, h * SW, 0, 0, w * S, h * S); g.globalCompositeOperation = 'multiply'; g.fillStyle = '#ffe6bd'; g.fillRect(0, 0, w * S, h * S);
    g.globalCompositeOperation = 'destination-in'; g.setTransform(S, 0, -0.16 * S, S, w * S / 2 , h * S / 2); g.scale(1, h / w); const m = g.createRadialGradient(0, 0, 20, 0, 0, w * 0.48); m.addColorStop(0, 'rgba(0,0,0,1)'); m.addColorStop(0.4, 'rgba(0,0,0,0.55)'); m.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = m; g.fillRect(-w, -w, w * 2, w * 2);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha *= a; ctx.drawImage(SWP, cx - w / 2, cy - h / 2, w, h); ctx.restore();
  }

  // ---------------------------------------------------------------- 글자 (화면에 고정)
  const TXT = { font: 'sans', weight: 800, color: '#ffffff', soft: true, align: 'left' };
  function label(ctx, P, t, mute) {                                   // 연·월: 바뀐 글자만 그 자리에서 바로 바뀜 (굴리지 않음 — 반쯤 잘린 숫자 금지). swap = 겹쳐 흐려지는 초(0~0.15)
    let i = -1; P.lab.forEach((l, j) => { if (t >= l.t) i = j; }); if (i < 0) return;
    const a = track(P.show, t, 0) * ctx.globalAlpha * (1 - (mute || 0)); if (a < 0.01) return;
    const wide = P.size * (0.56 * Math.max(...P.lab.map((l) => l.s.length)) + 0.7); hush(ctx, [P.lx - 26, P.ly - P.size * 1.15, P.lx + wide, P.ly + P.size * 0.5], 0.4, a);   // 불 켜진 창 위에서도 읽히게 글자 뒤만 가라앉힘
    const cur = P.lab[i], old = i ? P.lab[i - 1] : null, d = Math.min(0.15, P.swap), k = old && d > 0 ? seg(t, cur.t, cur.t + d) : 1, s = P.size, o = { ...TXT, size: s }; ctx.save(); ctx.globalAlpha = a;
    if (k >= 1 || old.s === cur.s) { X.text(ctx, cur.s, P.lx, P.ly, o); ctx.restore(); return; }
    let n = 0; while (n < cur.s.length && cur.s[n] === old.s[n]) n++;
    ctx.font = `800 ${s}px "Pretendard", sans-serif`; const w = ctx.measureText(cur.s.slice(0, n)).width; if (n) X.text(ctx, cur.s.slice(0, n), P.lx, P.ly, o);
    ctx.fillStyle = '#ffffff'; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 8;
    ctx.globalAlpha = a * (1 - k); ctx.fillText(old.s.slice(n), P.lx + w, P.ly); ctx.globalAlpha = a * k; ctx.fillText(cur.s.slice(n), P.lx + w, P.ly); ctx.restore();
  }
  let WP = { k: 1, ox: 0 };                                            // 지금 벽을 옮긴 만큼 (firstX + 흐름): 벽 좌표 → 그림칸 좌표
  const scr = (x0, y0) => { const c = X.S.cam || { x: 960, y: 440, z: 1 }, x = WP.ox + x0 * WP.k, y = 440 + (y0 - 440) * WP.k; return [960 + (x - c.x) * c.z, 440 + (y - c.y) * c.z, c.z * WP.k]; };
  // 금색 테 (벽 좌표 안에서 그림): 폰에서도 보이게 굵기는 화면 기준 7px 안팎, 바깥에 어두운 받침 한 겹. pop 1→0 = 나타날 때 살짝 컸다가 제 크기로
  function goldRing(ctx, c, a, z, pop) {
    if (a < 0.01) return; const [cx, cy] = POS[c], lw = 7 / Math.pow(z, 0.55), g = 10 + lw * 0.5 + 10 * pop; ctx.save(); ctx.globalAlpha *= a; const box = () => { ctx.beginPath(); ctx.roundRect(cx - WW / 2 - g, cy - WH / 2 - g, WW + 2 * g, WH + 2 * g, 5); };
    ctx.strokeStyle = 'rgba(5,7,12,0.55)'; ctx.lineWidth = lw * 2.1; box(); ctx.stroke(); ctx.strokeStyle = '#ffc93c'; ctx.lineWidth = lw; ctx.shadowColor = 'rgba(255,190,60,0.85)'; ctx.shadowBlur = 20; box(); ctx.stroke(); ctx.restore();
  }
  function legend(ctx, l, t) {                                        // 지붕 위 하늘의 안내 글: 하늘 가운데 높이에 맞춰 놓임. 카메라가 가까워 하늘이 모자란 동안은 나오지 않음 (창·지붕과 겹치지 않음)
    const top = -100, roof = scr(0, ROOF)[1], h = l.size, need = h * 1.25 + 24, y = (top + roof) / 2 + h * 0.36, a = eo(seg(t, l.t, l.t + 0.3)) * (1 - seg(t, l.end - 0.2, l.end)) * seg(roof - top, need, need + 16);
    if (t > l.t + 2 && t < l.end - 0.3 && roof - top < need && !bad.has('leg' + l.s)) { bad.add('leg' + l.s); console.error(`hp_win legend: 지붕 위 하늘이 모자라 '${l.s}' 가 2초 넘게 못 나옴 (남은 높이 ${Math.round(roof - top)}px) — 비트 cam 을 (y - 36) × 배율 ≤ ${Math.round(540 - need - 16)} 이 되게 위로`); }
    if (a < 0.01) return; ctx.save(); ctx.globalAlpha *= a; X.text(ctx, l.s, 240, y, { ...TXT, size: h, weight: 700 }); ctx.restore();
  }
  function tagText(ctx, l, t) {                                       // 창에 붙는 이름표: 벽을 따라다니고 글자 크기는 창에 맞춤. in = 창 한가운데 · above = 창 바로 위 · below = 창 바로 아래
    const a = eo(seg(t, l.t, l.t + 0.12)) * (1 - seg(t, l.end - 0.15, l.end)); if (a < 0.01) return; const [x, y, z] = scr(...POS[l.c]), h = l.size || clamp(50 * z, 44, 72), up = WH / 2 * z; ctx.save(); ctx.globalAlpha *= a;
    X.text(ctx, l.s, x, l.where === 'above' ? y - up - 22 : l.where === 'below' ? y + up + 18 + h * 0.8 : y + h * 0.36, { ...TXT, size: h, align: 'center', stroke: 'rgba(5,7,12,0.92)', sw: 0.16 }); ctx.restore();
  }
  function soloText(ctx, q, t) {                                      // 한 칸만 남길 때 왼쪽 두 줄 (때 · 누구)
    if (!q.up && !q.dn) return; const a = eo(seg(t, q.t, q.t + 0.25)) * (1 - seg(t, q.end - 0.18, q.end)); if (a < 0.01) return; ctx.save(); ctx.globalAlpha *= a;
    if (q.up) X.text(ctx, q.up, 240, 400, { ...TXT, size: 64 }); if (q.dn) X.text(ctx, q.dn, 240, 506, { ...TXT, size: 80, weight: 900, color: '#ffc93c' }); ctx.restore();
  }
  function focusText(ctx, f, t) {
    const a = eo(seg(t, f.t, f.t + 0.3)) * (f.end == null ? 1 : 1 - seg(t, f.end - 0.22, f.end)); if (a < 0.01) return;
    const [sx, sy, z] = scr(...POS[f.c]), up = 16 * (1 - eo(seg(t, f.t, f.t + 0.4))), a0 = ctx.globalAlpha; ctx.save(); ctx.globalAlpha = a0 * a;
    X.text(ctx, f.name, 240, 452 + up, { ...TXT, size: 56 });
    const na = eo(seg(t, f.nt, f.nt + 0.26)); if (na > 0.01) { ctx.save(); ctx.globalAlpha = a0 * a * na; X.text(ctx, f.num, 232, 630 + 14 * (1 - na), { ...TXT, size: 180, weight: 900, color: f.col || '#ffc93c', stroke: 'rgba(5,7,12,0.92)', sw: 0.05 }); ctx.restore(); }
    const k = eo(seg(t, f.t + 0.05, f.t + 0.55)), y0 = 480, x1 = sx - (WW / 2 + 9) * z, up2 = sy - 63 * z, dn2 = sy + 63 * z, lane = Math.abs(up2 - y0) < Math.abs(dn2 - y0) ? up2 : dn2;   // 이름 밑에서 창까지 가는 금: 창을 가리지 않게 층 사이 콘크리트 띠를 따라감
    const far = x1 > 1130, pts = far ? [[240, y0], [900, y0], [950, lane], [x1 - 16, lane], [x1, lane < sy ? sy - 46 * z : sy + 46 * z]] : [[240, y0], [Math.min(900, x1 - 60), y0], [x1, sy]];
    ctx.strokeStyle = 'rgba(255,240,206,0.92)'; ctx.lineWidth = 3; ctx.lineJoin = 'round'; ctx.shadowColor = 'rgba(0,0,0,0.7)'; ctx.shadowBlur = 6; const L = pts.slice(1).map((q, i) => Math.hypot(q[0] - pts[i][0], q[1] - pts[i][1])); let left = L.reduce((a, b) => a + b, 0) * k;
    ctx.beginPath(); ctx.moveTo(...pts[0]); L.forEach((l, i) => { if (left <= 0) return; const q = Math.min(1, left / l); ctx.lineTo(lerp(pts[i][0], pts[i + 1][0], q), lerp(pts[i][1], pts[i + 1][1], q)); left -= l; }); ctx.stroke(); ctx.restore();
  }
  function hush(ctx, box, m, k) {                                     // 글이 놓일 자리만 조용히 어두워짐 (화면 고정, 벽 결은 남음)
    const v = Math.round(255 * lerp(1, m, k)); if (v > 252) return; const col = `rgb(${v},${Math.min(255, v + 2)},${Math.min(255, v + 8)})`; ctx.save(); ctx.globalCompositeOperation = 'multiply';
    if (box === 'left' || typeof box === 'number') { const e = typeof box === 'number' ? box * 1920 : WP.k < 1 ? scr(POS[0][0] - WW / 2, 0)[0] - 20 : 0, g = e ? ctx.createLinearGradient(e - 260, 0, e + 20, 0) : ctx.createLinearGradient(700, 0, 1060, 0); g.addColorStop(0, col); g.addColorStop(1, '#ffffff'); ctx.fillStyle = g; ctx.fillRect(-20, -140, 1960, 1160); }
    else { const [x0, y0, x1, y1] = box, w = x1 - x0, h = y1 - y0, key = `hpw-hush-${Math.round(w)}x${Math.round(h)}`, pad = 90, c = M.cached(key, (w + 2 * pad) / 2, (h + 2 * pad) / 2, (g) => { g.filter = 'blur(20px)'; g.fillStyle = '#000'; g.beginPath(); g.roundRect(pad / 2, pad / 2, w / 2, h / 2, 20); g.fill(); });
      ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha *= (1 - m) * k; ctx.drawImage(c, x0 - pad, y0 - pad, w + 2 * pad, h + 2 * pad); }
    ctx.restore();
  }

  // ---------------------------------------------------------------- 가까이: 창 둘이 화면 가득 (같은 건물 같은 창, 살림이 자세히)
  const NW = 800, NH = 440, NL = [100, 78], NR = [1012, 78], NS = 1.12;
  const NEARD = {
    L: { p: 4, lamp: 0.56, tone: 0, soft: 0.34, mid: [['shelf', 21, 27, 60], ['clock', 76, 28], ['pic', 113, 33, 27, 17], ['aircon', 166], ['stand', 127]], fro: [['wash', 55, 107], ['bush', 28, 0.9], ['pot', 60, 0.7]], cur: [['drape', 0, 0.1, 0], ['sheer', 0.1, 0.2, 0], ['drape', 0.91, 1, 0]] },
    R: { p: 4, lamp: 0.42, tone: 1, soft: 0.34, mid: [['boxes', 24], ['stand', 72], ['pic', 108, 40, 24, 17], ['robe', 146, 36]], fro: [['snake', 128, 0.9]], cur: [['sheer', 0.02, 0.22, 0], ['drape', 0.9, 1, 2]] },
  };
  const LAMPL = [NL[0] + 127 * 4, NL[1] + NH * 0.52], LAMPR = [NR[0] + 72 * 4, NR[1] + NH * 0.52];   // 두 방의 작은 스탠드 자리
  function nearAlb() {
    return M.cached('hpw-nalb', GW * NS, GH * NS, (g) => { const r = R(907); g.scale(NS, NS); g.translate(-X0, -Y0);
      tiles(g, X0, Y0, 1980, 1030, 118, 38, 17);
      [-6, 610].forEach((y) => { const s = g.createLinearGradient(0, y + 26, 0, y + 120); s.addColorStop(0, 'rgba(0,0,0,0.5)'); s.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = s; g.fillRect(X0, y + 26, GW, 94); const c = g.createLinearGradient(0, y - 28, 0, y + 28); c.addColorStop(0, '#cbc5b8'); c.addColorStop(0.16, '#a7a196'); c.addColorStop(1, '#7a756c'); g.fillStyle = c; g.fillRect(X0, y - 28, GW, 56); g.fillStyle = 'rgba(0,0,0,0.3)'; g.fillRect(X0, y + 22, GW, 5); });
      [NL, NR].forEach(([x, y]) => { g.fillStyle = 'rgba(0,0,0,0.4)'; g.fillRect(x - 16, y - 12, NW + 40, NH + 36); g.fillStyle = '#aaa498'; g.fillRect(x - 26, y - 26, NW + 52, NH + 46); const q = g.createLinearGradient(0, y - 26, 0, y - 6); q.addColorStop(0, 'rgba(255,255,255,0.22)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(x - 26, y - 26, NW + 52, 20); g.fillStyle = '#4f4b46'; g.fillRect(x - 10, y - 10, NW + 20, NH + 18);
        const s = g.createLinearGradient(0, y + NH + 4, 0, y + NH + 34); s.addColorStop(0, '#dad4c6'); s.addColorStop(0.5, '#b3ad9f'); s.addColorStop(1, '#827d73'); g.fillStyle = s; g.fillRect(x - 38, y + NH + 4, NW + 76, 28);
        for (let i = 0; i < 16; i++) { const sx = x - 30 + r() * (NW + 50), h = 20 + r() * 50, k = g.createLinearGradient(0, y + NH + 32, 0, y + NH + 32 + h); k.addColorStop(0, `rgba(28,22,16,${0.2 + r() * 0.2})`); k.addColorStop(1, 'rgba(28,22,16,0)'); g.fillStyle = k; g.fillRect(sx, y + NH + 32, 4 + r() * 16, h); } });
      pipe(g, 956, Y0, 1030, 30);
      acUnit(g, 60, 690, 196); acUnit(g, 1640, 700, 196);
      g.strokeStyle = 'rgba(200,194,182,0.4)'; g.lineWidth = 13; g.lineJoin = 'round'; let x = 1420, y = 650; g.beginPath(); g.moveTo(x, y); for (let i = 0; i < 7; i++) { x += (r() - 0.4) * 80; y += 30 + r() * 50; g.lineTo(x, y); } g.stroke();
      noise(g, GW, GH, 131, 60, 0.36); noise(g, GW, GH, 137, 9, 0.2); noise(g, GW, GH, 139, 3, 0.12); });
  }
  function nearNight() {
    return M.cached('hpw-nnight', GW * NS, GH * NS, (g) => { g.drawImage(nearAlb(), 0, 0); g.scale(NS, NS); g.translate(-X0, -Y0); g.globalCompositeOperation = 'multiply'; const q = g.createLinearGradient(0, -100, 0, 900); q.addColorStop(0, '#33445f'); q.addColorStop(0.5, '#27354b'); q.addColorStop(1, '#192230'); g.fillStyle = q; g.fillRect(X0, Y0, GW, GH); });
  }
  function nearSpill(side) {
    return M.cached('hpw-nsp-' + side, GW * 0.6, GH * 0.6, (g, c) => { const [x, y] = side === 'L' ? NL : NR, w = c.width, h = c.height; g.drawImage(nearAlb(), 0, 0, w, h); g.globalCompositeOperation = 'multiply'; g.fillStyle = side === 'L' ? '#ffb869' : '#f7a457'; g.fillRect(0, 0, w, h);
      const m = cv(w, h), k = m.getContext('2d'); k.scale(0.6, 0.6); k.translate(-X0, -Y0); [[60, 0.55, 14], [200, 0.42, 0], [420, 0.4, -20]].forEach(([bl, a, ex]) => { k.save(); k.shadowColor = `rgba(0,0,0,${a})`; k.shadowBlur = bl * 0.6; k.shadowOffsetX = 5000 * 0.6; k.fillStyle = '#000'; k.fillRect(x - ex - 5000, y - ex + 10, NW + 2 * ex, NH + 2 * ex); k.restore(); });
      g.globalCompositeOperation = 'destination-in'; g.drawImage(m, 0, 0); });
  }
  let ORB = null;
  function near(ctx, P, t) {
    const [ca, cb] = P.near.map(cell), bL = track(P.ev[ca], t, 0), bR = track(P.ev[cb], t, 0), sway = 1.15;
    ctx.drawImage(nearNight(), X0, Y0, GW, GH); const a0 = ctx.globalAlpha;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; [['L', bL], ['R', bR]].forEach(([s, b]) => { if (b > 0.01) { ctx.globalAlpha = a0 * b * 0.85; ctx.drawImage(nearSpill(s), X0, Y0, GW, GH); } }); ctx.restore();
    const h = P.hop[0]; let orb = null, inR = 0;
    if (h) {                                                          // 불빛 하나: 왼쪽 스탠드에서 떨어져 → 벽을 건너 → 오른쪽 방 스탠드에 앉음
      const t0 = h[0], tm = h.length > 2 ? h[1] : lerp(h[0], h[1], 0.4), t1 = h[h.length - 1] - 0.06, e1 = io(seg(t, t0, tm)), e2 = io(seg(t, tm, t1)), mid = [(LAMPL[0] + LAMPR[0]) / 2 - 60, 250];
      if (t >= t0) { const p1 = [LAMPL[0] + 60, LAMPL[1] - 74]; const q = e2 <= 0 ? [lerp(LAMPL[0], p1[0], e1), lerp(LAMPL[1], p1[1], e1)] : (() => { const u = e2, a = p1, c = LAMPR, m = [mid[0] + 40, mid[1] - 20]; return [(1 - u) * (1 - u) * a[0] + 2 * u * (1 - u) * m[0] + u * u * c[0], (1 - u) * (1 - u) * a[1] + 2 * u * (1 - u) * m[1] + u * u * c[1]]; })(); orb = [q[0], q[1] + Math.sin(t * 5) * 3 * (1 - e2)]; inR = seg(t, t1 - 0.12, t1); }
    }
    const S = 4 * 1.1; [[sprites('L', NW, NH, S / 4), NL, bL, 1], [sprites('R', NW, NH, S / 4), NR, Math.max(bR, 0), 2]].forEach(([o, [x, y], b, i]) => { ctx.save(); ctx.translate(x, y); windowAt(ctx, o, b, t, i, sway); ctx.restore(); });
    if (orb) {
      const [ox, oy] = orb, r0 = 330; if (!ORB) ORB = cv(r0 * 2, r0 * 2); const g = ORB.getContext('2d'), al = nearAlb(), k = 0.9 + 0.1 * Math.sin(t * 9);
      const fade = 1 - seg(t, h[h.length - 1] + 0.1, h[h.length - 1] + 0.6);
      if (fade > 0) {
        g.save(); g.globalCompositeOperation = 'copy'; g.drawImage(al, (ox - r0 - X0) * NS, (oy - r0 - Y0) * NS, r0 * 2 * NS, r0 * 2 * NS, 0, 0, r0 * 2, r0 * 2); g.globalCompositeOperation = 'multiply'; g.fillStyle = '#ffba6a'; g.fillRect(0, 0, r0 * 2, r0 * 2); g.globalCompositeOperation = 'destination-in'; const q = g.createRadialGradient(r0, r0, 10, r0, r0, r0); q.addColorStop(0, 'rgba(0,0,0,0.95)'); q.addColorStop(0.35, 'rgba(0,0,0,0.45)'); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(0, 0, r0 * 2, r0 * 2); g.restore();
        ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = a0 * k * fade * (1 - 0.4 * inR); ctx.beginPath(); ctx.rect(X0, Y0, GW, GH); [NL, NR].forEach(([x, y]) => { ctx.rect(x + NW, y, -NW, NH); }); ctx.clip('evenodd'); ctx.drawImage(ORB, ox - r0, oy - r0); ctx.restore();   // 벽에만 비침 (창 속은 제 불빛)
        ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = a0 * fade; [[150, 'rgba(255,190,104,0.55)'], [58, 'rgba(255,222,160,0.9)'], [22, 'rgba(255,250,232,1)']].forEach(([rr, c]) => { const q = ctx.createRadialGradient(ox, oy, 0, ox, oy, rr * k); q.addColorStop(0, c); q.addColorStop(1, 'rgba(255,190,110,0)'); ctx.fillStyle = q; ctx.fillRect(ox - rr, oy - rr, rr * 2, rr * 2); }); ctx.restore();
      }
    }
  }

  // ================================================================ hp_win
  RAW('hp_win', (ctx, it, k, age, info) => {
    const bj = ownerOf(it); if (!bj) return;
    if (!once('win' + bj.gs, ctx)) return;
    const P = plan(bj, it), t = info.t, a0 = ctx.globalAlpha; ctx.save(); ctx.translate(-(it.x == null ? 960 : it.x), -(it.y == null ? 440 : it.y)); ctx.imageSmoothingQuality = 'medium';
    if (P.near) { near(ctx, P, t); ctx.restore(); return; }
    const ox = P.ox + P.flow * (t - P.flow0); WP = { k: P.k, ox };        // 흐름만큼 벽 전체를 옆으로
    const { B, dimv } = brights(P, t), sum = B.reduce((a, b) => a + b, 0) / 25, still = clamp(0.25 + sum * 3), br = P.breeze.filter((b) => t >= b.t - 0.01).pop(), c0 = X.S.cam || { x: 960, y: 440, z: 1 }, z = c0.z * P.k, hk = io(seg(z, 1.22, 1.45));
    const inv = (x, y) => [((c0.x + (x - 960) / c0.z) - ox) / P.k, 440 + ((c0.y + (y - 440) / c0.z) - 440) / P.k], v0 = inv(-20, -120), v1 = inv(1940, 1000), view = [...v0, ...v1], moon = P.moon == null ? io(clamp(1 - sum / 0.2)) : P.moon;
    ctx.save();
    if (P.k < 1) {                                                    // 건물을 오른쪽으로 민 화면: 왼쪽은 같은 벽을 거울처럼 이어 붙이고 위·아래 끝은 하늘·땅 색
      ctx.fillStyle = '#0a1120'; ctx.fillRect(-200, -240, 2320, 400); ctx.fillStyle = '#070b11'; ctx.fillRect(-200, 800, 2320, 400); ctx.translate(ox, 440 * (1 - P.k)); ctx.scale(P.k, P.k);
      const nw = nightWall(); ctx.save(); ctx.translate(2 * X0, 0); ctx.scale(-1, 1); [1, MOON * moon].forEach((al, n) => { if (al > 0.01) { ctx.save(); if (n) { ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = a0 * al; } ctx.drawImage(nw, 0, 0, 460 * SW, nw.height, X0 - 1, Y0, 460, GH); ctx.restore(); } }); ctx.restore();
    } else ctx.translate(ox, 0);
    wall(ctx, hk, view);
    if (moon > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = a0 * MOON * moon; wall(ctx, hk >= 1 ? 1 : 0, view, true); ctx.restore(); }
    clouds(ctx, t, moon, P.k < 1 ? X0 - 460 : X0);
    if (dimv < 0.995) { ctx.fillStyle = `rgba(3,5,10,${0.62 * (1 - dimv)})`; ctx.fillRect(X0 - 460, Y0, GW + 460, GH); }
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; B.forEach((b, i) => { if (b > 0.03) { const s = spill(i); ctx.globalAlpha = a0 * Math.min(1, b * 1.05); ctx.drawImage(s.c, s.x, s.y, s.w, s.h); } }); ctx.restore(); ctx.globalAlpha = a0;
    P.sweep.forEach((q) => sweep(ctx, t, q));
    B.forEach((b, i) => {
      const [cx, cy] = POS[i], sw = br && br.c === i ? eo(seg(t, br.t, br.t + 1.2)) : 0.4 + 0.6 * still, bz = br && br.c === i; if (cx + 160 < view[0] || cx - 160 > view[2] || cy + 110 < view[1] || cy - 110 > view[3]) return;
      ctx.save(); ctx.translate(cx - WW / 2, cy - WH / 2); const lo = sprites(i, WW, WH, 2); if (hk < 1) windowAt(ctx, lo, b, t, i, sw, bz, true);
      if (hk > 0) { ctx.save(); ctx.globalAlpha = a0 * hk; windowAt(ctx, sprites(i, WW, WH, 4), b, t, i, sw, bz, true); ctx.restore(); } glowAt(ctx, lo, b); ctx.restore();
    });
    if (dimv < 0.995) { /* 꺼진 창 유리도 같이 어두워짐 */ ctx.save(); ctx.globalCompositeOperation = 'multiply'; const v = Math.round(255 * lerp(0.62, 1, dimv)); ctx.fillStyle = `rgb(${v},${v},${v})`; ctx.beginPath(); ctx.rect(X0 - 460, Y0, GW + 460, 868 - Y0 - 146); ctx.fill(); ctx.restore(); }
    moonWall(ctx, moon * lerp(0.5, 1, dimv), B);
    P.sweep.forEach((q) => sweep(ctx, t, { ...q, a: q.a * 0.22 }));   // 유리에는 아주 옅게만
    const f1 = POS[HOMEI]; X.screen(ctx, f1[0] - WW / 2, f1[1] - WH / 2, f1[0] + WW / 2, f1[1] + WH / 2);   // portal·unportal = '내 집' 창 (셋째 줄 가운데)
    if (P.k < 1) ctx.drawImage(lawn(), X0 - 1400, 800 + Math.sin(t * 0.5) * 0.8, GW, 260);
    ctx.drawImage(lawn(), X0, 800 + Math.sin(t * 0.5) * 0.8, GW, 260);
    ctx.save(); ctx.translate(1985, 1000); ctx.rotate((Math.sin(t * 0.7) * 0.006 + Math.sin(t * 1.33 + 1) * 0.003)); ctx.drawImage(branch(), -640, -900, 760, 900); ctx.restore();
    ctx.restore();
    X.layer(ctx, 0, () => {                                           // 글은 화면에 고정
      const q = [...P.quiet, ...P.solo.filter((f) => f.up || f.dn).map((f) => ({ t: f.t, end: f.end, box: 'left', m: 0.35 })), ...P.foc.map((f, i) => ({ t: f.t - 0.1, end: P.foc[i + 1] && P.foc[i + 1].t <= f.end + 0.3 ? 1e9 : f.end == null ? 1e9 : f.end, box: 'left', m: 0.25, foc: 1 }))]; const lf = q.filter((z) => z.box === 'left').reduce((m, z) => Math.max(m, eo(seg(t, z.t, z.t + 0.5)) * (1 - seg(t, z.end, z.end + 0.4)) * (1 - z.m)), 0); if (lf > 0.01) hush(ctx, 'left', 1 - lf, 1);
      q.filter((z) => z.box !== 'left').forEach((z) => hush(ctx, z.box, z.m, eo(seg(t, z.t, z.t + 0.5)) * (1 - seg(t, z.end, z.end + 0.4))));
      P.leg.forEach((l) => legend(ctx, l, t)); P.tag.forEach((l) => tagText(ctx, l, t)); P.foc.forEach((f) => focusText(ctx, f, t)); P.solo.forEach((f) => soloText(ctx, f, t));
      label(ctx, P, t, P.solo.reduce((m, f) => (f.up ? Math.max(m, seg(t, f.t, f.t + 0.2) * (1 - seg(t, f.end, f.end + 0.2))) : m), 0));
    });
    ctx.save(); ctx.translate(ox, 440 * (1 - P.k)); ctx.scale(P.k, P.k);
    const inOut = (g) => eo(seg(t, g.t, g.t + (g.mark ? 0.1 : 0.22))) * (g.end == null ? 1 : 1 - seg(t, g.end - 0.2, g.end)), popOf = (g) => 1 - eo(seg(t, g.t, g.t + (g.mark ? 0.14 : 0.28)));
    P.foc.forEach((f) => goldRing(ctx, f.c, inOut(f), z, popOf(f))); P.ring.forEach((g) => goldRing(ctx, g.c, inOut(g), z, popOf(g))); P.solo.forEach((q) => { if (!q.bare) q.cs.forEach((c) => goldRing(ctx, c, inOut(q), z, popOf(q))); });
    ctx.restore(); ctx.restore();
  }, 0.01);

  // ================================================================ hp_lit: 진짜 사진 위에 얹는 빛과 어둠 (글자 없음)
  const TMP = {};
  const tmp = (k, w, h) => { let c = TMP[k]; if (!c || c.width !== w || c.height !== h) c = TMP[k] = cv(w, h); return c; };
  const raw = (ctx, fn) => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); fn(ctx.canvas.width, ctx.canvas.height); ctx.restore(); };   // 카메라 없이 화면 점 그대로
  function dims(bj, rect) {                                           // 같은 그림판의 dim 을 한 줄로 → 붙들기 비트가 이어서 더해도 튀지 않음
    const key = bj.gs + '|' + (rect || ''); if (DPLAN.has(key)) return DPLAN.get(key); const ev = []; let first = true;
    mates(bj, 'hp_lit').forEach(([q, b]) => { if (!q.dim || (q.rect || '') !== (rect || '')) return; const s0 = when(b, q.t, 'hp_lit'); q.dim.forEach(([a, v, d], n) => { const t = when(b, a, 'hp_lit'); ev.push({ t: n === 0 && first && t <= s0 + 0.02 ? t - 9 : t, v, d: d == null ? 0.8 : d }); }); first = false; });
    ev.sort((a, b) => a.t - b.t); DPLAN.set(key, ev); return ev;
  }
  function noiseTw(i) {                                               // 반짝임 얼룩 세 장 (작은 점마다 따로 밝아졌다 어두워짐)
    return M.cached('hpl-tw' + i, 480, 270, (g) => { const im = g.createImageData(480, 270), r = R(300 + i * 17); for (let q = 0; q < 480 * 270; q++) { const v = Math.pow(r(), 2.6) * 255; im.data[q * 4] = im.data[q * 4 + 1] = im.data[q * 4 + 2] = v; im.data[q * 4 + 3] = 255; } g.putImageData(im, 0, 0); });
  }
  function twinkle(ctx, t, amp) {                                     // 사진 속 밝은 점만 골라 그 자리에서 숨 쉬듯 깜박임 → 진짜 불빛과 어긋날 수 없음
    raw(ctx, (W, H) => {
      const w = W / 2, h = H / 2, a = tmp('twA', w, h), b = tmp('twB', w, h), g = a.getContext('2d'), n = b.getContext('2d');
      g.globalCompositeOperation = 'copy'; g.drawImage(ctx.canvas, 0, 0, w, h); g.globalCompositeOperation = 'multiply'; g.drawImage(a, 0, 0);
      n.globalCompositeOperation = 'copy'; n.fillStyle = '#000'; n.fillRect(0, 0, w, h); n.globalCompositeOperation = 'lighter'; n.imageSmoothingEnabled = true;
      for (let i = 0; i < 3; i++) { n.globalAlpha = Math.pow(0.5 + 0.5 * Math.sin(t * (1.9 + i * 0.37) + i * 2.09), 1.6); n.drawImage(noiseTw(i), 0, 0, w, h); } n.globalAlpha = 1;
      g.drawImage(b, 0, 0); g.globalCompositeOperation = 'source-over';
      ctx.globalAlpha *= clamp(amp); ctx.globalCompositeOperation = 'lighter'; ctx.drawImage(a, 0, 0, W, H); ctx.filter = 'blur(5px)'; ctx.globalAlpha *= 0.8; ctx.drawImage(a, 0, 0, W, H);
    });
  }
  function one(ctx, o, t, a) {                                        // 불빛 하나 (한 집)
    const r = (o.r || 26) * (1 + 0.05 * Math.sin(t * 2.3) + 0.03 * Math.sin(t * 5.1)); ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha *= a;
    [[r * 5.2, 'rgba(255,170,84,0.34)'], [r * 2.1, 'rgba(255,200,122,0.55)'], [r * 0.8, 'rgba(255,240,206,1)'], [r * 0.4, 'rgba(255,253,244,1)']].forEach(([q, c]) => { const g = ctx.createRadialGradient(o.x, o.y, 0, o.x, o.y, q); g.addColorStop(0, c); g.addColorStop(0.35, c.replace(/[\d.]+\)$/, (m) => (parseFloat(m) * 0.45).toFixed(3) + ')')); g.addColorStop(1, 'rgba(255,170,84,0)'); ctx.fillStyle = g; ctx.fillRect(o.x - q, o.y - q, q * 2, q * 2); });
    ctx.restore();
  }
  const CAR = 156, NCAR = 5;                                           // 창 묶음 간격(78px)이 한 프레임에 가는 거리(약 32px)의 두 배를 넘어야 거꾸로 가는 것처럼 보이지 않음
  function train() {                                                  // 멀리서 본 밤 전철: 칸마다 불 켜진 창 묶음 둘, 칸 사이 어두운 틈 + 달리는 만큼 옆으로 번짐
    return M.cached('hpl-train', (CAR * NCAR + 60) * 2, 60 * 2, (g, c) => { const W = CAR * NCAR + 60, a = cv(W * 2, 120), q = a.getContext('2d'), r = R(641); q.scale(2, 2);
      for (let i = 0; i < NCAR; i++) { const x = 30 + i * CAR; q.fillStyle = '#12171f'; q.fillRect(x + 2, 20.5, CAR - 4, 13); q.fillStyle = 'rgba(150,186,206,0.5)'; q.fillRect(x + 2, 20, CAR - 4, 0.9); q.fillStyle = 'rgba(66,170,110,0.55)'; q.fillRect(x + 2, 31.4, CAR - 4, 1.3);
        for (let k = 0; k < 2; k++) { const wx = x + 9 + k * 78, l = q.createLinearGradient(0, 22.6, 0, 30); l.addColorStop(0, '#fffaf0'); l.addColorStop(0.55, '#ffe9bd'); l.addColorStop(1, '#c79b62'); q.fillStyle = l; q.fillRect(wx, 22.8, 60, 6.8); for (let n = 0; n < 5; n++) { q.fillStyle = `rgba(52,40,28,${0.3 + r() * 0.4})`; q.fillRect(wx + 3 + r() * 52, 25.4, 2.4 + r() * 4, 4.2); } } }
      const hx = 30 + NCAR * CAR; q.shadowColor = '#fff6dc'; q.shadowBlur = 18; q.fillStyle = '#fffdf2'; q.fillRect(hx - 5, 28, 5, 3.4); q.fillRect(hx - 5, 28, 5, 3.4); q.shadowColor = '#ff4a30'; q.fillStyle = '#ff6a50'; q.fillRect(31, 28.4, 3, 2.6);
      const n = 9; g.globalCompositeOperation = 'lighter'; for (let k = 0; k < n; k++) { g.globalAlpha = 1 / n; g.drawImage(a, (k - (n - 1) / 2) * 3.4, 0); } });
  }
  function pass(ctx, p, t, T) {                                       // 다리 위로 불 켜진 전철이 지나감 (사진과 함께 움직임)
    const t0 = T(p.at), k = (t - t0) / (p.dur || 3); if (k <= 0 || k >= 1) return; const s = p.s || 1, L = (CAR * NCAR + 60) * s, dir = p.dir < 0 ? -1 : 1, x = dir > 0 ? lerp(p.x0 - L, p.x1, k) : lerp(p.x1, p.x0 - L, k), fd = p.fade == null ? 90 : p.fade;
    const w = Math.ceil(p.x1 - p.x0), h = 190, c = tmp('pass', w, h), g = c.getContext('2d'), y = 60, jig = Math.sin(t * 23) * 0.5; g.globalCompositeOperation = 'copy'; g.fillStyle = 'rgba(0,0,0,0)'; g.fillRect(0, 0, w, h); g.globalCompositeOperation = 'source-over';
    const dr = (dy, sy, al, fl) => { g.save(); g.globalAlpha = al; if (fl) g.filter = fl; g.translate(x - p.x0 + (dir < 0 ? L : 0), y + dy); g.scale(dir * s, sy * s); g.drawImage(train(), 0, -27, CAR * NCAR + 60, 60); g.restore(); };
    g.globalCompositeOperation = 'lighter'; dr(jig, 1, 0.8, 'blur(10px)'); g.globalCompositeOperation = 'source-over'; dr(jig, 1, 1);
    if (p.water !== false) { const wy = p.water || 58; g.globalCompositeOperation = 'lighter'; dr(wy + 14, 2.6, 0.2, 'blur(7px)'); }   // 물에 비친 불빛
    g.globalCompositeOperation = 'destination-in'; const m = g.createLinearGradient(0, 0, w, 0), q = clamp(fd / w, 0, 0.45); m.addColorStop(0, q ? 'rgba(0,0,0,0)' : '#000'); m.addColorStop(q, '#000'); m.addColorStop(1 - q, '#000'); m.addColorStop(1, q ? 'rgba(0,0,0,0)' : '#000'); g.fillStyle = m; g.fillRect(0, 0, w, h);
    ctx.drawImage(c, p.x0, p.y - y);
  }
  function softBand(ctx, it, t, T) {                                  // 초점 옮기기: 띠 위(뒤) 또는 아래(앞)만 흐림
    const px = { 앞: 0, 뒤: 0 }; ['앞', '뒤'].forEach((w) => { const ev = it.soft.filter((e) => e[1] === w).map((e, n) => ({ t: n === 0 && T(e[0]) <= T(it.t) + 0.02 ? -1e9 : T(e[0]), v: e[2], d: e[3] == null ? 1.4 : e[3] })).sort((a, b) => a.t - b.t); px[w] = track(ev, t, 0); });
    if (px.앞 < 0.15 && px.뒤 < 0.15) return; const [b0, b1] = it.band || [430, 520], mx = ctx.getTransform(), y0 = mx.d * b0 + mx.f, y1 = mx.d * b1 + mx.f;   // 띠 자리는 사진과 함께 움직임
    raw(ctx, (W, H) => { const w = W / 2, h = H / 2, a = tmp('sfA', w, h), g = a.getContext('2d'); g.globalCompositeOperation = 'copy'; g.drawImage(ctx.canvas, 0, 0, w, h);
      ['앞', '뒤'].forEach((k) => { const q = px[k]; if (q < 0.15) return; const c = tmp('sfB', w, h), n = c.getContext('2d'); n.globalCompositeOperation = 'source-over'; n.filter = 'none'; n.drawImage(a, -w * 0.02, -h * 0.02, w * 1.04, h * 1.04); n.filter = `blur(${q / 2}px)`; n.drawImage(a, 0, 0); n.filter = 'none';
        n.globalCompositeOperation = 'destination-in'; const m = n.createLinearGradient(0, y0 / 2, 0, y1 / 2); m.addColorStop(0, k === '뒤' ? '#000' : 'rgba(0,0,0,0)'); m.addColorStop(1, k === '뒤' ? 'rgba(0,0,0,0)' : '#000'); n.fillStyle = m; n.fillRect(0, 0, w, h); ctx.save(); ctx.globalAlpha *= clamp(q / 1.5); ctx.drawImage(c, 0, 0, W, H); ctx.restore(); }); });
  }
  RAW('hp_lit', (ctx, it, k, age, info) => {
    const bj = ownerOf(it); if (!bj) return; const t = info.t, T = (v) => when(bj, v, 'hp_lit'), out = it.out == null ? 1 : 1 - seg(t, T(it.out), T(it.out) + 0.4); ctx.save(); ctx.globalAlpha *= out; ctx.translate(-(it.x == null ? 960 : it.x), -(it.y == null ? 440 : it.y));
    if (it.soft) softBand(ctx, it, t, T);
    if (it.twinkle) twinkle(ctx, t, it.twinkle === true ? 0.8 : it.twinkle);
    if (it.dim && once('lit' + bj.gs + (it.rect || ''), ctx)) {
      const a = track(dims(bj, it.rect), t, 0); if (a > 0.004) raw(ctx, (W, H) => { ctx.fillStyle = `rgba(3,5,10,${a.toFixed(4)})`; const b = it.rect === 'screen' ? (X.SCREENS || []).slice(-1)[0] : null; if (it.rect === 'screen' && !b) { if (!bad.has('box')) { bad.add('box'); console.error("hp_lit: rect:'screen' 인데 앞에 창 상자(X.screen)가 없음 — 세트 조각 뒤에 놓을 것"); } return; } if (b) { const g = ctx.createLinearGradient(b[0], 0, b[2], 0), z = 'rgba(3,5,10,0)'; g.addColorStop(0, z); g.addColorStop(0.09, ctx.fillStyle); g.addColorStop(0.91, ctx.fillStyle); g.addColorStop(1, z); ctx.fillStyle = g; ctx.fillRect(b[0], b[1], b[2] - b[0], b[3] - b[1]); } else ctx.fillRect(0, 0, W, H); });
    }
    if (it.pass) pass(ctx, it.pass, t, T);
    if (it.one) { const o = it.one, a = eo(seg(t, T(o.at == null ? it.t : o.at), T(o.at == null ? it.t : o.at) + (o.d == null ? 0.7 : o.d))); if (a > 0) { if (o.stick) one(ctx, o, t, a); else X.layer(ctx, 0, () => one(ctx, o, t, a)); } }
    ctx.restore();
  }, 0.01);
})();
