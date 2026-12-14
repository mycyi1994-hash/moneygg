// fx_demo.js — 효과 팩 점검용 장면 (훅 3스타일 · 마스코트 표정 · 댓글 질문 엔딩)
'use strict';
M.scenes.fx_demo = (() => {
  let D, hook;
  const bgOf = (st) => (st === 'comic' ? (c, t) => M.CMX.bg(c, t, { color: M.CMX.YEL })
    : st === 'arcade' ? (c, t) => { M.ARC.bg(c, t); } : (c) => M.APP.bg(c));
  function init(d) {
    D = d;
    const st = d.style || 'comic';
    hook = {
      style: st, fast: d.fast !== false, pre: d.pre || '가발 팔던 나라가', big: d.big || '반도체 1위', post: d.post || '수출 50년 대역전',
      accent: st === 'comic' ? M.CMX.RED : st === 'arcade' ? M.ARC.MAG : M.APP.BLUE, bg: bgOf(st),
      burst: st === 'comic' ? { kind: 'star', colors: ['#ffd600', '#ff2e3a', '#29c6ff', '#fff'] }
        : st === 'arcade' ? { kind: 'spark', colors: ['#2de2ff', '#ff2bd6', '#ffd400'] } : { kind: 'confetti' },
      mascot: { mood: 'shock', x: 190, y: 1460, s: 0.95, t0: 0.3 },
      art: (c, t, cy) => { M.flag(c, 'kr', 380, cy - 520, 320, 240, { alpha: 0.95 }); },
    };
    return M.preloadFlags(['kr', 'us', 'jp'], '4x3').then(() => ({
      duration: 12, intro: 1.7, animEnd: 9, cues: [], sfx: M.FX.hookSfx(hook),
      intensityAt: (s) => (s < 1.7 ? 0 : 0.7),
    }));
  }
  function main(ctx, t) {
    const st = hook.style;
    hook.bg(ctx, t);
    if (t < 6) {
      const moods = ['idle', 'happy', 'shock', 'sad', 'proud', 'think', 'point'];
      moods.forEach((m, i) => {
        const x = 170 + (i % 4) * 250, y = 760 + Math.floor(i / 4) * 620;
        M.MASCOT.draw(ctx, x, y, 0.7, m, t + i);
        M.text(ctx, m, x, y + 60, { size: 34, weight: 900, color: st === 'arcade' ? '#fff' : '#111', align: 'center' });
      });
      return;
    }
    M.FX.askOutro(ctx, t, 6, {
      style: st, recap: ['수출 50년 대역전', '1970년 가발 → 2024년 반도체 1,419억 달러', '수출 1위 품목만 7번 바뀜'],
      question: '다음 수출 1위는?', a: '반도체\n계속 1위', b: '배터리·\n방산 역전', source: '자료: 한국무역협회 (1970~2024)', mascot: 'point',
    });
  }
  function frame(ctx, t) { M.FX.withHook(ctx, t, hook, main); }
  return { init, frame };
})();
