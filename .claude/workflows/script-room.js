export const meta = {
  name: 'script-room',
  description: '대본을 한 단계씩: 줄거리 → 기승전결 나누기 → 기(후킹 포함) → 승 → 전 → 결 → 전체 감독. 단계마다 멈춰 사용자에게 보임',
  whenToUse: '주제(00)와 기본 조사(02~04)가 끝난 편의 대본을 쓰거나 고칠 때. args = {key: "편 키", short: "약칭", step: "story" | "map" | "gi" | "seung" | "jeon" | "gyeol" | "whole", pick: 고른 줄거리 번호 1~3 (map) 또는 고른 후킹 번호 (gi 를 다시 할 때), say: "사용자가 한 말 그대로 (없으면 뺌)", root: "다른 폴더에서 연 세션이면 이 저장소의 절대 경로"}',
  phases: [
    { title: '줄거리', detail: '작가 셋이 서로 다른 줄거리 → 기둥 사실 확인 → 총 파트장 추천 → 사용자가 고름' },
    { title: '나누기', detail: '총 파트장이 지도 → 파트 책임자 넷이 따져 봄 → 모자란 조사 → 지도 확정 → 제목·썸네일' },
    { title: '후킹', detail: '후킹 담당이 0~5초 여덟 안 → 시청자 셋이 고름 → 총 파트장' },
    { title: '쓰기', detail: '그 파트 책임자' },
    { title: '다리', detail: '새 파트 책임자가 앞 끝과 새 시작을 함께 고친 세 안 → 독자 둘이 순서를 뒤집어 이어 들음 → 총 파트장이 고름' },
    { title: '감독', detail: '첫 독자가 처음부터 읽고 코드가 셈 → 총 파트장 통과·반려(최대 2번)' },
    { title: '전체', detail: '총 파트장·첫 독자·사실 검증 → 한 목소리 손질(걸린 곳도 고침) → 총 파트장·첫 독자 다시 → 대본 파일' },
  ],
}

// 다른 폴더에서 연 세션이면 역할(.claude/agents)이 등록돼 있지 않다 → args.root 를 주면 역할 파일을 직접 읽게 한다.
const ROOT = (args && args.root) || ''
const ROLE_MODEL = { 'fact-checker': 'sonnet', 'fact-researcher': 'sonnet' }
function ag(prompt, opts) {
  if (!ROOT) return agent(prompt, opts)
  const { agentType, ...rest } = opts
  return agent(`[작업 폴더] ${ROOT} — Bash 는 늘 \`cd ${ROOT} && …\` 로 시작하고, 아래 상대 경로는 모두 ${ROOT}/ 기준이다. ${ROOT}/CLAUDE.md 가 우선한다.\n` +
    `[역할] 먼저 ${ROOT}/.claude/agents/${agentType}.md 를 읽고 머리말(---) 아래 지시를 그대로 따른다.\n\n` + prompt,
    { ...rest, model: ROLE_MODEL[agentType] })
}

const { key: KEY, short: SHORT, step: STEP, pick: PICK, say: SAY } = args || {}
const PARTS = { gi: '기', seung: '승', jeon: '전', gyeol: '결' }
const ORDER = ['gi', 'seung', 'jeon', 'gyeol']
if (!KEY || !SHORT) throw new Error('args = {key, short, step} 가 필요함')
if (!['story', 'map', ...ORDER, 'whole'].includes(STEP)) throw new Error('step 은 story · map · gi · seung · jeon · gyeol · whole 가운데 하나 (한 번에 한 단계)')
if (STEP === 'map' && ![1, 2, 3].includes(Number(PICK))) throw new Error('map 은 pick(고른 줄거리 번호 1~3)이 필요함')

const D = `docs/편/${KEY}`
const MAP = `${D}/05_지도.md`
const TEXT = `${D}/05c_원고.md`
const PROOF = `${D}/05b_근거.md`
const BRIDGES = `${D}/05_다리.md`
const SCRIPT = `shorts/motion/eps/_${SHORT}_script.py`
const GATE = `python -m shorts.motion.plan_check ${KEY} script && python -m shorts paper ${KEY} --check`
const HEAD = `편 키 ${KEY} (약칭 ${SHORT}).` + (SAY ? `\n[사용자가 한 말 — 다른 어떤 지시보다 먼저]\n${SAY}\n` : '') + '\n'
const MAXR = 2          // 돌려보내기 최대 2번 — 그래도 안 되면 통과라고 하지 않고 그대로 보고
const STUCK_MAX = 3     // 상황이 그대로인 문단은 셋까지 (대본법 1.9)
const HOOK_MAX = 28     // 5초 ≈ 25음절, 조금 여유

const S = (properties, required) => ({ type: 'object', properties, required: required || Object.keys(properties) })
const str = { type: 'string' }, bool = { type: 'boolean' }, int = { type: 'integer' }
const list = (items) => ({ type: 'array', items })
const WROTE = S({ files: list(str), summary: str, changed: list(str), asks: list(str), fails: list(str) }, ['files', 'summary', 'fails'])
const READ = S({
  paras: { ...list(S({ n: int, part: { type: 'string', enum: ['기', '승', '전', '결'], description: '어느 머리글 아래인지' },
    kind: { type: 'string', enum: ['새것', '되풀이', '곁길'] }, note: { type: 'string', description: '새로 안 것 / 몇 번과 같은 말 / 왜 곁길 / 왜 튀는지' },
    moved: { type: 'boolean', description: '상황이 바뀌었나' }, jump: { type: 'boolean', description: '앞 문단 뒤에 갑자기 튀나' } })), description: '문단마다 하나, 빠짐없이 차례로' },
  swap_ok: { type: 'boolean', description: '가운데 순서를 바꿔도 이야기가 되나' }, turn: { type: 'integer', description: '믿은 것이 뒤집힌 문단 번호 (없으면 0)' },
  leave_at: { type: 'string', description: '그만 볼 문장 그대로 (끝까지 보면 빈 문자열)' }, leave_why: str, retell: str, best: list(str), dull: list(str),
  voice: { type: 'integer', description: '처음부터 끝까지 한 사람이 말하는 것처럼 들리나 (1~5)' }, voice_breaks: { ...list(int), description: '말하는 사람이 바뀐 것처럼 들리는 문단 번호 (없으면 빈 목록)' },
}, ['paras', 'swap_ok', 'turn', 'leave_at', 'retell', 'best', 'dull', 'voice', 'voice_breaks'])
const VERDICT = S({
  ok: { type: 'boolean', description: '그대로 내보내도 되면 true. 애매하면 false' }, why: str,
  fixes: list(S({ owner: { type: 'string', enum: ['현', '다리', '지도'] }, where: str, problem: str, fix: str })),
})

const w = (role, label, phase, prompt, schema = WROTE) => ag(HEAD + prompt, { agentType: role, phase, label, schema })
const need = (r, who) => { if (!r) throw new Error(`${who}: 결과가 없음 — 이 단계를 다시 돌릴 것`); return r }
const lines = (xs) => xs.map(x => '- ' + x).join('\n') || '- 없음'
// 첫 독자에게는 사용자 말·지도·근거를 주지 않는다 (HEAD 를 붙이지 않음)
const read = (phase, label = '첫 독자') => ag(`원고를 받았다. ${TEXT} 하나만 처음부터 끝까지 읽어라. 다른 파일은 열지 마라.`, { agentType: 'audience-panel', phase, label, schema: READ })

// 이야기가 나아가는지는 코드가 센다. part 를 주면 그 파트 문단만.
function story(r, part) {
  if (!r) return null
  const ps = part ? r.paras.filter(p => p.part === part) : r.paras
  const stuck = []
  let run = []
  for (const p of [...ps, { moved: true }]) {
    if (!p.moved) { run.push(p.n); continue }
    if (run.length > STUCK_MAX) stuck.push([run[0], run[run.length - 1]])
    run = []
  }
  return { n: ps.length, again: ps.filter(p => p.kind === '되풀이'), aside: ps.filter(p => p.kind === '곁길'), stuck,
    jump: ps.filter(p => p.jump), seam: ps.slice(0, 2).filter(p => p.jump), turn: ps.some(p => p.n === r.turn), swap: r.swap_ok }
}
const count = (s, r) => s && { 문단: s.n, 되풀이: s.again.length, 곁길: s.aside.length, 멈춘_구간: s.stuck.map(([a, b]) => `${a}~${b}`), 튀는_문단: s.jump.map(p => p.n), 뒤집힘: s.turn,
  ...(r && r.voice ? { 한_목소리_5점: r.voice } : {}) }
const faults = (s, part) => !s ? ['첫 독자 결과가 없음'] : [
  ...(s.n ? [] : [`원고에서 '${part}' 문단을 찾지 못함`]),
  ...s.again.map(p => `${p.n}번 문단은 되풀이 — ${p.note}`), ...s.aside.map(p => `${p.n}번 문단은 곁길 — ${p.note}`),
  ...s.stuck.map(([a, b]) => `${a}~${b}번 문단 동안 상황이 그대로`), ...s.jump.map(p => `${p.n}번 문단이 갑자기 튐 — ${p.note}`),
  ...(part === '전' && !s.turn ? ['전인데 믿은 것이 뒤집히지 않음'] : []),
]
const heard = (r) => r ? `그만 볼 곳: ${r.leave_at ? `「${r.leave_at}」 — ${r.leave_why || ''}` : '없음(끝까지)'}\n옮긴 한 줄: ${r.retell}\n지루한 문장:\n${lines(r.dull)}\n좋은 문장(남길 것):\n${lines(r.best)}` : ''

// ================================================================ 2단계 줄거리 셋
if (STEP === 'story') {
  phase('줄거리')
  const KINDS = [['사람', '한 사람(또는 한 회사)이 무언가를 원하고, 막히고, 고른 이야기로 전체를 끌고 간다.'],
    ['수수께끼', '예상과 어긋나는 사실 하나를 놓고 그 까닭을 끝까지 푼다.'],
    ['사건', '판이 뒤집힌 한순간에서 시작해, 어쩌다 그렇게 됐는지로 전체를 끌고 간다.']]
  const f = (i) => `${D}/05_줄거리_${i + 1}.md`
  const got = await parallel(KINDS.map(([name, how], i) => () => w('writer', `작가: ${name}`, '줄거리',
    `A(줄거리)를 하라. 이야기 꼴: ${name} — ${how}\n${f(i)} 를 써라. 다른 05_줄거리 파일은 읽지 마라.`)))
  const files = got.map((r, i) => r && f(i)).filter(Boolean)
  if (!files.length) throw new Error('줄거리가 하나도 나오지 않음')
  // 기둥이 틀린 줄거리를 사용자가 고르지 않게, 보여 주기 전에 확인
  const chk = await w('fact-researcher', '기둥 사실 확인', '줄거리',
    `줄거리 ${files.join(', ')} 의 '## 기둥' 을 1차 자료로 확인하라. 특히 이야기가 뒤집히는 곳의 사실. 새로 확인한 사실은 ${D}/02_사실표.md 에 이어지는 번호로 더하라. ` +
    `줄거리 파일은 고치지 마라. 자료와 다르면 broken, 자료를 못 찾으면 unknown 에 적어라.`, S({ per: list(S({ file: str, ok: list(str), broken: list(str), unknown: list(str) })) }))
  const bad = chk ? chk.per.filter(p => p.broken.length && files.includes(p.file)) : []
  await parallel(bad.map(p => () => w('writer', '작가: 기둥 고침', '줄거리', `${p.file} 의 기둥이 자료와 다르다. 사실에 맞게 줄거리를 고쳐라(사실표에 새 줄이 있다). 안 되면 '## 걸리는 점' 에 무너졌다고 적어라:\n${lines(p.broken)}`)))
  const best = await w('chief-editor', '총 파트장: 추천', '줄거리',
    `줄거리 ${files.join(', ')} 를 읽고 견줘라. 고르는 것은 사용자다. 너는 순서와 까닭, 줄거리마다 기승전결이 서는지·뒤집힘이 센지·다리가 이어질지·걸리는 점을 말한다. 파일은 고치지 마라.\n기둥 확인 결과: ${JSON.stringify(chk ? chk.per : '확인이 끝나지 않음')}`,
    S({ order: list(str), why: str, per: list(S({ file: str, strong: str, weak: str })) }))
  return { key: KEY, step: STEP, show_user: files, pillars: chk ? chk.per : '기둥 사실을 확인하지 못함 — 사용자에게 먼저 말할 것', recommend: best, next: '사용자가 번호를 고르면 step: "map", pick: 번호' }
}

// ================================================================ 3단계 기승전결 나누기
if (STEP === 'map') {
  phase('나누기')
  const src = `${D}/05_줄거리_${Number(PICK)}.md`
  need(await w('chief-editor', '총 파트장: 지도', '나누기', `지도를 그려라. 고른 줄거리: ${src}. ${MAP} 를 써라. 이미 있고 사용자가 한 말이 있으면 그 말대로 고쳐라.`), '총 파트장')
  const views = (await parallel(ORDER.map(p => () => w('part-writer', `${PARTS[p]} 책임자: 따져 봄`, '나누기',
    `너는 **${PARTS[p]}** 책임자다. 아직 쓰지 않는다. ${MAP} 를 읽고 네 파트를 이대로 쓸 수 있는지 따져라: 네 몫의 사실로 이야기가 서는가, 앞에서 넘겨받는 궁금증으로 바로 시작할 수 있는가, 다른 파트와 겹치는 것은 없는가. 파일은 고치지 마라.`,
    S({ can: bool, problems: list(str), asks: { ...list(str), description: '더 조사해야 하는 것' } }))))).map((v, i) => v && { part: PARTS[ORDER[i]], ...v }).filter(Boolean)
  const asks = views.flatMap(v => v.asks.map(a => `${v.part}: ${a}`))
  const found = asks.length ? await w('fact-researcher', '맞춤 조사', '나누기', `파트 책임자들이 모자란다고 한 것만 1차 자료로 조사해 ${D}/02_사실표.md 에 이어지는 번호로 더하라. 못 찾은 것은 asks 에 그대로 남겨라:\n${lines(asks)}`) : null
  const map = need(await w('chief-editor', '총 파트장: 지도 확정', '나누기', `파트 책임자 넷의 말을 듣고 ${MAP} 를 확정하라. 받아들이지 않은 것은 까닭을 summary 에.\n${views.map(v => `[${v.part}] ${v.can ? '쓸 수 있음' : '이대로는 못 씀'}\n${lines(v.problems)}`).join('\n')}\n조사 결과: ${found ? found.summary : asks.length ? '끝나지 않음' : '더 할 것 없음'}`), '총 파트장')
  const PROMISE = S({ titles: list(str), thumbs: list(S({ lines: list(str), photo: str }, ['lines'])), keywords: list(str), summary: str })
  let promise = await w('packager', '패키저: 제목·썸네일', '나누기', `${D}/00_주제.md 와 ${MAP} 를 읽고 ${D}/01_약속.md 를 써라. 지도에 없는 것을 약속하지 마라. 이미 사용자가 정한 제목·썸네일이 있으면 지도와 맞는지 말하라.`, PROMISE)
  const weak = (p) => !p || p.thumbs.some(t => t.lines.length > 2) || !p.keywords.length || p.titles.some(t => !p.keywords.some(k => t.includes(k)))
  if (weak(promise)) promise = await w('packager', '패키저: 고침', '나누기', `${D}/01_약속.md 를 고쳐라: 썸네일 글은 2줄 이하, 제목마다 검색어 하나 이상.`, PROMISE)
  return { key: KEY, step: STEP, show_user: [MAP], cannot: views.filter(v => !v.can).map(v => v.part), asks_left: (found && found.asks) || [], map: map.summary,
    promise: promise && { titles: promise.titles, thumbs: promise.thumbs.map(t => t.lines.join(' / ')) }, next: '사용자가 지도를 보면 step: "gi"' }
}

// ================================================================ 다리: 새 파트 책임자 → 독자 둘(순서를 뒤집어) → 총 파트장
// 2026-12-31 검증(docs/history/2026-12-31_대본조직_검증.md): 앞·현 책임자가 합친 안은 혼자 고친 안에 18표 중 4표뿐(합치다 같은 말을 두 번 함) → 한 책임자가 앞뒤를 함께 고친다.
// 둘 중 고르기는 읽은 순서를 탄다(심사 7명 중 6명이 나중에 읽은 쪽) → 독자 둘이 순서를 뒤집어 듣고, 고르는 근거는 순위가 아니라 '튀는가'.
async function bridge(prev, cur, draft, back) {
  const SPAN = S({ worry: { type: 'string', description: '앞 파트가 끝났을 때 시청자가 궁금해하는 것 한 문장' }, cannot: { type: 'string', description: '못 잇겠으면 까닭 (이을 수 있으면 빈 문자열)' },
    items: list(S({ way: { type: 'string', enum: ['결과', '궁금증', '물건·사람', '뒤집기'] }, tail: { type: 'string', description: '앞 파트 마지막 두 문단 (고친 글)' },
      link: { type: 'string', description: '잇는 문장 (없는 것이 나으면 빈 문자열)' }, head: { type: 'string', description: '새 파트 첫 두 문단 (고친 글)' }, screen: { type: 'string', description: '넘어갈 때 화면·소리 제안 한 줄' } })) })
  const b = need(await w('part-writer', `${cur} 책임자: 다리`, '다리', `너는 **${cur}** 책임자다. ${prev}→${cur} 다리를 놓는다: 앞 파트의 끝과 네 파트의 시작을 함께 고친다. ` +
    `다리 자리: ${TEXT} 의 '${prev}' 마지막 두 문단 + ${draft} 의 첫 두 문단. 지도 ${MAP} 의 다리 표와 대본법 1.11 을 따른다. ` +
    `먼저 시청자가 지금 궁금해하는 것(worry)을 적고, 서로 다른 방법으로 세 안. 같은 말을 두 번 하지 않는다. 파일은 고치지 말고 안만 내라.${back ? `\n[지난번에 돌아온 까닭]\n${back}` : ''}`, SPAN), `${cur} 책임자`)
  if (b.cannot || !b.items.length) return { map: `${prev}→${cur}: ${b.cannot || '다리 안이 하나도 나오지 않음'}` }
  const all = b.items.slice(0, 3).map((x, i) => ({ id: '가나다'[i], ...x }))
  const idOf = (x) => ((x || '').replace(/[안\s\[\]]/g, '')[0] || '')
  const heardAll = (await parallel([all, [...all].reverse()].map((xs, i) => () =>
    ag(`다리들을 받았다. 먼저 ${TEXT} 를 '${prev}' 까지만 읽어라(그 뒤에 글이 더 있어도 보지 않는다. '${prev}' 마지막 두 문단은 아래 안마다 바뀐 글로 바꿔 듣는다). 다른 파일은 열지 마라.\n\n` +
      xs.map(x => `[안 ${x.id}]\n${x.tail}\n\n${x.link ? x.link + '\n\n' : ''}${x.head}`).join('\n\n----\n\n'),
      { agentType: 'audience-panel', phase: '다리', label: `첫 독자: 다리 ${i + 1}`, schema: S({ per: list(S({ id: str, jump: bool, where: str, wonder: str })), ranking: list(str) }) })))).filter(Boolean)
  const tally = all.map(x => { const ps = heardAll.map(h => h.per.find(p => idOf(p.id) === x.id)).filter(Boolean)
    return { id: x.id, way: x.way, 튄다고_한_독자: ps.filter(p => p.jump).length, 독자: heardAll.length, 말: ps.map(p => `${p.jump ? '튐 — ' + p.where : '안 튐'} / 궁금해진 것: ${p.wonder}`) } })
  const pick = need(await w('chief-editor', `총 파트장: ${prev}→${cur} 다리`, '다리', `${prev}→${cur} 다리를 골라라. ${TEXT} 를 처음부터 읽고 ${draft} 까지 이어 본다. 안을 고르고 손볼 곳을 적거나, 셋 다 아니면 id 를 빈 문자열로. ` +
    `독자 둘이 순서를 뒤집어 이어 들었다. 둘 다 튄다고 한 안은 고르지 않는다. ` +
    `${BRIDGES} 에 '## ${prev}→${cur}' 로 고른 안·까닭·독자의 말·화면·소리 제안을 적어라(그 절이 있으면 바꿔 씀).\n안:\n${JSON.stringify(all)}\n독자:\n${JSON.stringify(heardAll.length ? tally : '결과 없음')}`, S({ id: str, why: str, edit: str })), '총 파트장')
  const chosen = all.find(x => x.id === idOf(pick.id))
  return { chosen, why: pick.why, edit: pick.edit, jumps: chosen ? (tally.find(x => x.id === chosen.id) || {}).튄다고_한_독자 : null }
}

// ================================================================ 4~7단계 기 · 승 · 전 · 결
if (ORDER.includes(STEP)) {
  const cur = PARTS[STEP], at = ORDER.indexOf(STEP), prev = at ? PARTS[ORDER[at - 1]] : ''
  const me = `너는 **${cur}** 책임자다. 설계도 ${MAP}. `
  const keep = at ? `이미 통과한 앞 파트는 '${prev}' 마지막 두 문단(다리 자리) 말고는 한 글자도 바꾸지 않는다. ` : ''
  let hooks = null, joint = null
  const mapStop = (why) => ({ key: KEY, step: STEP, passed: false, map_problem: why, show_user: [MAP], next: '문장으로 덮을 일이 아님 — 사용자에게 말하고 step: "map" 을 say 와 함께 다시' })

  if (STEP === 'gi') {
    phase('후킹')
    let hook = `${D}/05_후킹.md 에서 사용자가 고른 ${PICK}번`
    if (!PICK) {
      const made = need(await w('hook-writer', '후킹 담당', '후킹', `0~5초 후킹 여덟 안을 내라.${SAY ? ` 전에 낸 것이 ${D}/05_후킹.md 에 있으면 되풀이하지 마라.` : ''}`,
        S({ items: list(S({ text: { type: 'string', description: '소리 내 읽을 한 문장. 숫자는 한글 소리로도 25음절 안' }, kind: str, ids: str, screen: str, sound: str })) })), '후킹 담당')
      const syl = (t) => (t.match(/[가-힣0-9]/g) || []).length
      const fit = made.items.filter(x => syl(x.text) <= HOOK_MAX)
      if (fit.length < made.items.length) log(`5초를 넘는 후킹 ${made.items.length - fit.length}개 뺌`)
      if (!fit.length) throw new Error('5초 안에 들어오는 후킹이 하나도 없음 — 다시 돌릴 것')
      const WHO = ['26살 회사원, 경제는 잘 모르고 출퇴근길에 폰으로 봄', '38살, 대출이 있고 미국 주식을 조금 함', '55살 자영업자, 역사·인물 이야기를 좋아하고 과장을 싫어함']
      const votes = (await parallel(WHO.map((who, i) => () => { const k = (i * 3) % fit.length, xs = fit.map((x, n) => ({ n: n + 1, text: x.text })); const turn = [...xs.slice(k), ...xs.slice(0, k)]
        return ag(`후킹 문장들을 받았다. 너는 ${who}. 파일은 열지 마라.\n${turn.map(x => `${x.n}. ${x.text}`).join('\n')}`, { agentType: 'audience-panel', phase: '후킹', label: `시청자 ${i + 1}: 후킹`,
          schema: S({ stop: { ...list(int), description: '멈출 것 셋, 센 순서' }, per: list(S({ n: int, got_it: bool, wonder: str })) }) }) }))).filter(Boolean)
      const score = fit.map((x, i) => ({ ...x, n: i + 1, score: votes.reduce((s, v) => { const j = v.stop.slice(0, 3).indexOf(i + 1); return s + (j < 0 ? 0 : 3 - j) }, 0), lost: votes.filter(v => (v.per.find(p => p.n === i + 1) || {}).got_it === false).length }))
        .sort((a, b) => a.lost - b.lost || b.score - a.score)
      const top = need(await w('chief-editor', '총 파트장: 후킹', '후킹', `후킹을 골라라. ${MAP} 와 ${D}/01_약속.md 를 보고, 사실이고·결에서 갚을 수 있고·전을 미리 말하지 않는 것 셋을 센 순서로(번호는 아래 n). ` +
        `${D}/05_후킹.md 에 고른 셋을 1·2·3번으로 다시 매겨 문장·근거 번호·첫 화면·첫 소리·시청자 반응을 적어라. 1번을 쓴다.\n${JSON.stringify(score)}`, S({ top: list(int), why: str })), '총 파트장')
      hooks = top.top.slice(0, 3).map(n => fit[n - 1]).filter(Boolean)
      if (!hooks.length) throw new Error('총 파트장이 후킹을 고르지 않음 — 다시 돌릴 것')
      hook = `「${hooks[0].text}」 (${hooks[0].ids})`
    }
    phase('쓰기')
    need(await w('part-writer', '기 책임자', '쓰기', `${me}${TEXT} 에 '## 기' 를 써라(이미 있으면 바꿔 씀). 첫 문장은 후킹 담당이 정한 ${hook} 그대로 두고, 바로 다음 문장이 그 문장에 붙게 쓴다. 근거는 ${PROOF} 에.`), '기 책임자')
  } else {
    phase('쓰기')
    const draft = `${D}/05_초안_${cur}.md`
    need(await w('part-writer', `${cur} 책임자`, '쓰기', `${me}먼저 ${TEXT} 를 처음부터 읽고, '${cur}' 초안을 ${draft} 에 써라. ${TEXT} 에 '## ${cur}' 이 이미 있으면 그 글을 바탕으로 사용자 말대로 고쳐 초안으로 옮기고, ${TEXT} 에서는 '## ${cur}' 부터 뒤를 지운다. ${keep}근거는 ${PROOF} 에.`), `${cur} 책임자`)
    phase('다리')
    joint = await bridge(prev, cur, draft, '')
    if (!joint.map && !joint.chosen) joint = await bridge(prev, cur, draft, `총 파트장이 셋 다 돌려보냄: ${joint.why} ${joint.edit}`)
    if (joint.map) return mapStop(joint.map)
    if (!joint.chosen) return mapStop(`${prev}→${cur} 다리를 두 번 다 못 놓음: ${joint.why}`)
    need(await w('part-writer', `${cur} 책임자: 합치기`, '쓰기', `${me}${TEXT} 에 '## ${cur}' 를 더해 ${draft} 를 옮겨라. 다리는 총 파트장이 고른 안대로: '${prev}' 마지막 두 문단 → tail, 잇는 문장 → link(머리글 아래 첫 문단), 네 첫 두 문단 → head. ${keep}\n${JSON.stringify(joint.chosen)}\n손볼 곳: ${joint.edit || '없음'}`), `${cur} 책임자`)
  }

  phase('감독')
  let r, s, bad, v
  for (let i = 0; ; i++) {
    r = await read('감독', i ? `첫 독자: 다시 ${i}` : '첫 독자')
    s = story(r, cur)
    bad = faults(s, cur)
    v = await w('chief-editor', `총 파트장: ${cur} 판정${i ? ` ${i + 1}` : ''}`, '감독', `'${cur}' 를 판정하라. ${TEXT} 를 처음부터 이어 읽는다${at ? `(다리 ${prev}→${cur} 도 다시 본다)` : '(후킹에서 다음 문장으로 넘어가는 자리도 본다)'}. 파일은 고치지 마라.\n첫 독자가 짚은 곳:\n${lines(bad)}\n${heard(r)}`, VERDICT)
    if ((v && v.ok && !v.fixes.length && !bad.length) || i >= MAXR) break
    const fx = v ? v.fixes : []
    if (fx.some(f => f.owner === '지도')) return { ...mapStop(fx.filter(f => f.owner === '지도').map(f => `${f.where}: ${f.problem} → ${f.fix}`).join(' / ')), reader: r }
    log(`${cur} 돌려보냄 ${i + 1}: ${bad.length + fx.length}곳`)
    const say = (f) => `${f.where}: ${f.problem} → ${f.fix}`
    const seam = at && (s && s.seam.length || fx.some(f => f.owner === '다리'))
    if (seam) {                                                          // 다리가 걸리면 문장 하나가 아니라 앞뒤 네 문단을 다시 놓는다
      const back = [...(s ? s.seam.map(p => `${p.n}번 문단이 튐 — ${p.note}`) : []), ...fx.filter(f => f.owner === '다리').map(say)].join('\n')
      const again = await bridge(prev, cur, `${TEXT} 의 '## ${cur}'`, back)
      if (again.map) return mapStop(again.map)
      if (again.chosen) { joint = again
        await w('part-writer', `${cur} 책임자: 다리 바꿈`, '감독', `${me}${TEXT} 에서 ${prev}→${cur} 다리 자리만 고른 안으로 바꿔라(tail = '${prev}' 마지막 두 문단, link, head = '${cur}' 첫 두 문단). ${keep}\n${JSON.stringify(again.chosen)}\n손볼 곳: ${again.edit || '없음'}`) }
    }
    const mine = [...bad.filter(x => !(seam && s && s.seam.some(p => x.startsWith(`${p.n}번 문단이 갑자기`)))), ...fx.filter(f => f.owner === '현' || !at).map(say)]
    if (mine.length) await w('part-writer', `${cur} 책임자: 고침 ${i + 1}`, '감독', `${me}${TEXT} 의 '## ${cur}' 에서 아래만 고쳐라. 되풀이와 곁길은 빼고 채우지 않는다. ${keep}${PROOF} 도 맞춘다.\n${lines(mine)}\n${heard(r)}`)
  }
  const ok = !!(v && v.ok && !v.fixes.length && !bad.length)
  return { key: KEY, step: STEP, passed: ok, show_user: [TEXT], hooks, bridge: joint && joint.chosen && { from_to: `${prev}→${cur}`, way: joint.chosen.way, why: joint.why, screen: joint.chosen.screen },
    story: count(s, r), reader: r && { leave_at: r.leave_at, leave_why: r.leave_why, retell: r.retell }, left: ok ? [] : [...bad, ...(v ? v.fixes.map(f => `${f.where}: ${f.problem}`) : ['총 파트장 판정이 끝나지 않음'])],
    next: `${ok ? '' : '통과하지 못함 — 남은 것을 사용자에게 먼저 말할 것. '}사용자가 보면 step: "${at < 3 ? ORDER[at + 1] : 'whole'}"` }
}

// ================================================================ 8단계 전체 감독 → 대본 파일
phase('전체')
const [r, fc, v] = await parallel([
  () => read('전체'),
  () => ag(`원고 ${TEXT}(근거 번호는 ${PROOF})와 ${D}/01_약속.md 를 ${D}/02_사실표.md · 04_한국다리.md 와 대조하라. ${D}/07_검수_사실.md 를 쓰고 '반드시' 줄을 must 로도 돌려줘라.`,
    { agentType: 'fact-checker', phase: '전체', label: '사실 검증원', schema: S({ must: list(str), file: str }) }),
  () => w('chief-editor', '총 파트장: 전체', '전체', `전체를 판정하라. ${TEXT} 를 소리 내 읽듯 처음부터 끝까지 읽는다. 특히: 세 다리 · 네 파트가 한 사람 목소리인가 · 파트를 넘어 되풀이되는 말 · 후킹을 결에서 갚았나 · 결의 답이 기의 질문과 같은 질문인가. 파일은 고치지 마라.`, VERDICT),
])
const s = story(r)
const say = (f) => `[${f.owner}] ${f.where}: ${f.problem} → ${f.fix}`
const todo = [...((fc && fc.must) || []).map(x => `[사실] ${x}`), ...faults(s, ''), ...(s && s.swap ? ['가운데 순서를 바꿔도 이야기가 됨'] : []), ...(s && !r.turn ? ['뒤집히는 곳이 없음'] : []),
  ...(r ? (r.voice_breaks || []).map(n => `${n}번 문단은 다른 사람이 말하는 것처럼 들림`) : []), ...(v ? v.fixes.map(say) : [])]
// 네 사람이 나눠 쓴 글이라 한 목소리 손질은 걸린 곳이 없어도 한 번 한다 (검증: 한 사람 목소리 5점에 나눠 쓴 쪽 3점 · 한 작가 4점)
const fx = need(await w('writer', '작가: 한 목소리 손질', '전체', `C(한 목소리 손질)를 하라: ${TEXT}. 아래 걸린 곳도 함께 고친다. ${PROOF} 도 맞춘다. 고친 문장은 changed 에 '전 → 후' 로.\n${lines(todo)}\n${heard(r)}`), '작가')
const changed = fx.changed || []
// 손질이 새 되풀이·튐을 만들지 않았는지 다시 센다 (앞 결과는 주지 않음)
const [last, r2] = await parallel([
  () => w('chief-editor', '총 파트장: 마지막 확인', '전체', `손질한 원고 ${TEXT} 를 처음부터 다시 읽고 전체를 판정하라. 파일은 고치지 마라. 고친 문장:\n${lines(changed)}`, VERDICT),
  () => read('전체', '첫 독자: 마지막'),
])
const s2 = story(r2)
const bad2 = [...faults(s2, ''), ...(s2 && s2.swap ? ['가운데 순서를 바꿔도 이야기가 됨'] : []), ...(s2 && !r2.turn ? ['뒤집히는 곳이 없음'] : [])]
let done = need(await w('writer', '작가: 대본 파일', '전체', `B(대본 파일)를 하라: ${TEXT} → ${SCRIPT}.\n끝나면 \`${GATE}\` 를 돌리고 남은 ✗ 줄을 fails 에 그대로 옮겨라.`), '작가')
if (done.fails.length) {
  log(`검사 ✗ ${done.fails.length}건 → 한 번 더`)
  done = (await w('writer', '작가: 검사 고침', '전체', `${SCRIPT} 와 ${TEXT} 에서 아래 ✗ 만 고쳐라(둘의 말이 같아야 함):\n${lines(done.fails)}\n끝나면 \`${GATE}\` 를 다시 돌리고 남은 ✗ 줄을 fails 에 그대로 옮겨라.`)) || done
}
const ok = !!(last && last.ok && !last.fixes.length && !bad2.length && fc && !done.fails.length)
return { key: KEY, step: STEP, passed: ok, show_user: [TEXT], story: { before: count(s, r), after: count(s2, r2) }, reader: r2 && { leave_at: r2.leave_at, retell: r2.retell }, facts: fc ? fc.must : '사실 검증이 끝나지 않음 — 다시 돌릴 것',
  changed: [...changed, ...(done.changed || [])], fails: done.fails, left: [...bad2, ...(last ? last.fixes.map(f => `${f.where}: ${f.problem}`) : ['총 파트장 마지막 확인이 끝나지 않음'])],
  next: ok ? '사용자가 원고 전체를 확인하면 econ-plan step: "stage"' : '통과하지 못함 — 남은 것을 사용자에게 먼저 말할 것' }
