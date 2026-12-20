export const meta = {
  name: 'econ-plan',
  description: '경제 롱폼 기획 전체: 기획팀(약속) → 조사팀 셋 동시 → 대본팀(script-room) → 연출팀(연출가 → 음악감독) → 권리 검수 → 고침 → 마지막 관문',
  whenToUse: '사용자가 주제를 고르고 PD 가 docs/편/<키>/00_주제.md (주제 문장·약칭·목표 줄)를 만든 뒤. args = {key: "편 키", short: "약칭", root: "이 저장소가 아닌 폴더에서 연 세션이면 이 저장소의 절대 경로"}',
  phases: [
    { title: '기획팀', detail: '패키저: 제목 3·썸네일 시안·첫 30초 약속' },
    { title: '조사팀', detail: '사실 조사원·자료 사냥꾼·한국 다리 조사원 동시에 → research 관문' },
    { title: '대본팀', detail: '저장된 워크플로 script-room (논지·피치·패널·개요·대본·말맛·사실)' },
    { title: '연출팀', detail: '연출가: 샷표 → 음악감독: 악보·음량·장소 소리 → shots 관문' },
    { title: '검수팀', detail: '권리 검수원 (결과물만 봄)' },
    { title: '고침', detail: '반드시 고칠 것만 맡은 역할이 고침 → 마지막 관문(따로 확인)' },
  ],
}

// 이 저장소가 아닌 폴더에서 연 세션이면 역할(.claude/agents)이 등록돼 있지 않다 → args.root 를 주면
// 역할 파일을 직접 읽게 하고 모든 경로·명령을 그 폴더 기준으로 돌린다(모델은 역할 파일 머리말대로).
const ROOT = (args && args.root) || ''
const ROLE_MODEL = { analyst: 'sonnet', 'archive-hunter': 'sonnet', 'fact-checker': 'sonnet', 'fact-researcher': 'sonnet',
  'korea-bridge': 'sonnet', 'rights-checker': 'sonnet', 'screen-inspector': 'sonnet', 'shorts-editor': 'sonnet', 'topic-scout': 'sonnet' }
function ag(prompt, opts) {
  if (!ROOT) return agent(prompt, opts)
  const { agentType, ...rest } = opts || {}
  const head = `[작업 폴더] ${ROOT} — Bash 는 늘 \`cd ${ROOT} && …\` 로 시작하고, 아래 상대 경로는 모두 ${ROOT}/ 기준이다. ` +
    `규칙이 다르면 ${ROOT}/CLAUDE.md 가 이 세션의 CLAUDE.md 보다 우선한다.\n` +
    (agentType ? `[역할] 먼저 ${ROOT}/.claude/agents/${agentType}.md 를 읽고, 머리말(---) 아래 지시를 너의 역할로 그대로 따른다.\n` : '')
  return agent(head + '\n' + prompt, { ...rest, model: rest.model || ROLE_MODEL[agentType] })
}

const KEY = args && args.key
const SHORT = args && args.short
if (!KEY || !SHORT) throw new Error('args = {key, short} 가 필요함 (docs/편/<키>/00_주제.md 먼저)')
const D = `docs/편/${KEY}`
const MAXR = 2

const DONE = {
  type: 'object',
  properties: {
    files: { type: 'array', items: { type: 'string' } },
    gate_ok: { type: 'boolean', description: '맡은 관문 명령을 마지막으로 돌린 결과가 ✗ 0 인가' },
    fails: { type: 'array', items: { type: 'string' }, description: '남은 ✗ 줄 그대로' },
    asks: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
  },
  required: ['files', 'gate_ok', 'fails', 'summary'],
}
const PROMISE = {
  type: 'object',
  properties: {
    titles: { type: 'array', items: { type: 'string' } },
    thumbs: { type: 'array', items: { type: 'object', properties: { lines: { type: 'array', items: { type: 'string' } }, photo: { type: 'string' } }, required: ['lines'] } },
    keywords: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
  },
  required: ['titles', 'thumbs', 'keywords', 'summary'],
}
const FINDINGS = {
  type: 'object',
  properties: {
    items: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          level: { type: 'string', enum: ['반드시', '권장'] },
          where: { type: 'string' },
          problem: { type: 'string' },
          fix: { type: 'string' },
          owner: { type: 'string', enum: ['archive-hunter', 'writer', 'director', 'sound-designer', 'packager'] },
        },
        required: ['level', 'where', 'problem', 'fix', 'owner'],
      },
    },
    file: { type: 'string' },
  },
  required: ['items', 'file'],
}
const GATE = {
  type: 'object',
  properties: { ok: { type: 'boolean' }, fails: { type: 'array', items: { type: 'string' } }, output: { type: 'string' } },
  required: ['ok', 'fails'],
}

const gateCmd = {
  research: `python -m shorts.motion.plan_check ${KEY} research`,
  script: `python -m shorts.motion.scriptcraft ${SHORT} && python -m shorts.motion.plan_check ${KEY} script && python -m shorts paper ${KEY} --check`,
  shots: `python -m shorts.motion.plan_check ${KEY} shots`,
}
const tail = (stage) => `\n\n끝나면 관문 명령을 직접 돌려라: \`${gateCmd[stage]}\`\n✗ 가 남으면 고치고 다시 돌린다(최대 3번). 마지막 결과의 ✗ 줄을 fails 에 그대로, ✗ 가 없으면 gate_ok=true.`

// 스스로 말한 '통과'를 믿지 않음 — ✗ 줄이 남았거나 출력에 ✗ 가 있으면 못 넘은 것(script-room 과 같음)
const passed = (r) => !!r && (r.gate_ok !== false && r.ok !== false) && !(r.fails || []).length && !/✗/.test(r.output || '')
async function make(role, phaseName, prompt, stage) {
  let r = await ag(prompt + tail(stage), { agentType: role, phase: phaseName, label: role, schema: DONE })
  for (let i = 0; r && !passed(r) && i < MAXR; i++) {
    log(`${role}: 관문 ✗ ${r.fails.length}건 → 반려 ${i + 1}`)
    r = await ag(`${prompt}\n\n[반려 ${i + 1}] 관문에서 아래가 ✗ 였다. 이것부터 고쳐라:\n- ${r.fails.join('\n- ')}` + tail(stage),
      { agentType: role, phase: phaseName, label: `${role} 반려 ${i + 1}`, schema: DONE })
  }
  return r
}

// ---------------------------------------------------------------- 기획팀
phase('기획팀')
let promise = await ag(`편 키 ${KEY} (약칭 ${SHORT}). ${D}/00_주제.md 를 읽고 ${D}/01_약속.md 를 써라.`,
  { agentType: 'packager', phase: '기획팀', label: 'packager', schema: PROMISE })
const badPromise = (p) => !p || p.thumbs.some(t => t.lines.length > 2) || !p.keywords.length || p.titles.some(t => !p.keywords.some(k => t.includes(k)))
if (badPromise(promise)) {
  promise = await ag(`${D}/01_약속.md 를 고쳐라: 썸네일 글은 2줄 이하, 제목 3개 모두 검색어(${(promise && promise.keywords || []).join(', ') || '인물·기관'}) 하나 이상.`,
    { agentType: 'packager', phase: '기획팀', label: 'packager 반려', schema: PROMISE })
}

// ---------------------------------------------------------------- 조사팀 (동시에, 서로 다른 파일)
phase('조사팀')
const RES = [
  ['fact-researcher', `${D}/02_사실표.md`],
  ['archive-hunter', `${D}/03_자료표.md`],
  ['korea-bridge', `${D}/04_한국다리.md`],
]
const research = await parallel(RES.map(([role, file]) => () =>
  make(role, '조사팀', `편 키 ${KEY} (약칭 ${SHORT}). ${D}/00_주제.md 와 01_약속.md 를 읽고 ${file} 를 써라. 다른 조사원의 파일은 건드리지 마라.`, 'research')))

// ---------------------------------------------------------------- 대본팀 = 저장된 워크플로 script-room
phase('대본팀')
const room = await workflow(ROOT ? { scriptPath: `${ROOT}/.claude/workflows/script-room.js` } : 'script-room',
  { key: KEY, short: SHORT, root: ROOT })

// ---------------------------------------------------------------- 연출팀 (샷표가 있어야 소리를 짬 → 차례로)
phase('연출팀')
const shots = await make('director', '연출팀',
  `편 키 ${KEY} (약칭 ${SHORT}). ${D}/01·03·05 와 대본 shorts/motion/eps/_${SHORT}_script.py 를 읽고 ${D}/06_샷표.md 를 써라.`, 'shots')
const sound = await make('sound-designer', '연출팀',
  `편 키 ${KEY} (약칭 ${SHORT}). ${D}/05_개요.md·06_샷표.md 와 대본을 읽고 shorts/motion/eps/_${SHORT}_sound.py 를 써라.`, 'shots')

// ---------------------------------------------------------------- 검수팀 (결과물 경로만 — 만든 사람의 설명은 주지 않음)
phase('검수팀')
const rights = await ag(`${D}/03_자료표.md, 대본 shorts/motion/eps/_${SHORT}_script.py, ${D}/06_샷표.md 를 확인하라. ${D}/07_검수_권리.md 를 써라. 항목마다 고칠 역할(owner)도.`,
  { agentType: 'rights-checker', phase: '검수팀', label: 'rights-checker', schema: FINDINGS })
const must = (rights ? rights.items : []).filter(it => it.level === '반드시')
log(`권리 검수: 반드시 ${must.length}건`)

// ---------------------------------------------------------------- 고침
phase('고침')
const STAGE_OF = { 'archive-hunter': 'research', writer: 'script', director: 'shots', 'sound-designer': 'shots', packager: 'research' }
const fixed = []
for (const role of ['packager', 'archive-hunter', 'writer', 'director', 'sound-designer']) {
  const mine = must.filter(it => it.owner === role)
  if (!mine.length) continue
  const r = await make(role, '고침', `편 키 ${KEY} (약칭 ${SHORT}). 권리 검수에서 나온 '반드시 고칠 것'만 고쳐라:\n` +
    mine.map(it => `- ${it.where}: ${it.problem} → ${it.fix}`).join('\n'), STAGE_OF[role])
  fixed.push({ role, n: mine.length, ok: passed(r) })
}
const final = await ag(`저장소 루트에서 이 명령들을 그대로 돌리고 결과를 돌려줘라(고치지 말 것): ` +
  `\`python -m shorts.motion.plan_check ${KEY} all\` 그리고 \`python -m shorts paper ${KEY} --check\`. ✗ 줄을 fails 에, 마지막 20줄을 output 에.`,
  { phase: '고침', label: '마지막 관문', schema: GATE, model: 'sonnet', effort: 'low' })

return {
  key: KEY,
  promise: promise && { titles: promise.titles, thumbs: promise.thumbs.map(t => t.lines.join(' / ')) },
  research: research.map((r, i) => ({ role: RES[i][0], ok: passed(r), fails: r ? r.fails : ['실패'], asks: r && r.asks })),
  script_room: room,
  shots: shots && { ok: passed(shots), fails: shots.fails },
  sound: sound && { ok: passed(sound), fails: sound.fails },
  rights: { must: must.length, file: rights && rights.file },
  fixed,
  final: final && { ...final, ok: passed(final) },
}
