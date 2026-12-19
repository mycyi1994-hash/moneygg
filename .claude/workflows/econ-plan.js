export const meta = {
  name: 'econ-plan',
  description: '경제 롱폼 기획: 약속 → 조사 3명 → 개요 → 대본 → 연출 → 검수 3명(서로 모르게) → 고침, 단계마다 plan_check 관문',
  whenToUse: '사용자가 주제를 고르고 PD 가 docs/편/<키>/00_주제.md (약칭·목표 줄 포함)를 만든 뒤. args = {key: "편 키", short: "약칭"}',
  phases: [
    { title: '약속', detail: '패키저: 제목 3·썸네일 시안·첫 30초 약속' },
    { title: '조사', detail: '사실 조사원·자료 사냥꾼·한국 다리 조사원 동시에 → research 관문' },
    { title: '개요', detail: '스토리 설계자 → outline 관문' },
    { title: '대본', detail: '작가 → script 관문 + paper --check' },
    { title: '연출', detail: '연출가: 샷표 + 소리 데이터 → shots 관문' },
    { title: '검수', detail: '첫 시청자·사실 검증원·권리 검수원 (결과물만 봄)' },
    { title: '고침', detail: '반드시 고칠 것만 맡은 역할이 고침 → 마지막 관문(따로 확인)' },
  ],
}

const KEY = args && args.key
const SHORT = args && args.short
if (!KEY || !SHORT) throw new Error('args = {key, short} 가 필요함 (docs/편/<키>/00_주제.md 먼저)')
const D = `docs/편/${KEY}`
const MAXR = 2                                                     // 관문 반려 최대 바퀴

const DONE = {                                                     // 만드는 역할이 돌려주는 것 (관문 결과 포함)
  type: 'object',
  properties: {
    files: { type: 'array', items: { type: 'string' } },
    gate_ok: { type: 'boolean', description: '맡은 관문 명령을 마지막으로 돌린 결과가 ✗ 0 인가' },
    fails: { type: 'array', items: { type: 'string' }, description: '남은 ✗ 줄 그대로' },
    asks: { type: 'array', items: { type: 'string' }, description: '다른 역할에게 필요한 것 (예: 사실표에 없는 숫자)' },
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
          owner: { type: 'string', enum: ['story-architect', 'writer', 'director', 'archive-hunter', 'fact-researcher', 'korea-bridge', 'packager'] },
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
  outline: `python -m shorts.motion.plan_check ${KEY} outline`,
  script: `python -m shorts.motion.plan_check ${KEY} script && python -m shorts paper ${KEY} --check`,
  shots: `python -m shorts.motion.plan_check ${KEY} shots`,
}
const tail = (stage) => `\n\n끝나면 관문 명령을 직접 돌려라: \`${gateCmd[stage]}\`\n✗ 가 남으면 고치고 다시 돌린다(최대 3번). 마지막 결과의 ✗ 줄을 fails 에 그대로, ✗ 가 없으면 gate_ok=true.`

// 만드는 역할 한 번 + 관문이 ✗ 이면 그 목록만 주고 반려 (최대 MAXR 바퀴)
async function make(role, phaseName, prompt, stage) {
  let r = await agent(prompt + tail(stage), { agentType: role, phase: phaseName, label: role, schema: DONE })
  for (let i = 0; r && !r.gate_ok && i < MAXR; i++) {
    log(`${role}: 관문 ✗ ${r.fails.length}건 → 반려 ${i + 1}`)
    r = await agent(`${prompt}\n\n[반려 ${i + 1}] 관문에서 아래가 ✗ 였다. 이것부터 고쳐라:\n- ${r.fails.join('\n- ')}` + tail(stage),
      { agentType: role, phase: phaseName, label: `${role} 반려 ${i + 1}`, schema: DONE })
  }
  return r
}

// ---------------------------------------------------------------- 1 약속
phase('약속')
let promise = await agent(`편 키 ${KEY} (약칭 ${SHORT}). ${D}/00_주제.md 를 읽고 ${D}/01_약속.md 를 써라.`,
  { agentType: 'packager', phase: '약속', label: 'packager', schema: PROMISE })
const badThumb = (p) => !p || p.thumbs.some(t => t.lines.length > 2) || !p.keywords.length || p.titles.some(t => !p.keywords.some(k => t.includes(k)))
if (badThumb(promise)) {
  promise = await agent(`${D}/01_약속.md 를 고쳐라: 썸네일 글은 2줄 이하, 제목 3개 모두 검색어(${(promise && promise.keywords || []).join(', ') || '인물·기관'}) 하나 이상.`,
    { agentType: 'packager', phase: '약속', label: 'packager 반려', schema: PROMISE })
}

// ---------------------------------------------------------------- 2 조사 (동시에, 서로 다른 파일)
phase('조사')
const RES = [
  ['fact-researcher', `${D}/02_사실표.md`],
  ['archive-hunter', `${D}/03_자료표.md`],
  ['korea-bridge', `${D}/04_한국다리.md`],
]
const research = await parallel(RES.map(([role, file]) => () =>
  make(role, '조사', `편 키 ${KEY} (약칭 ${SHORT}). ${D}/00_주제.md 와 01_약속.md 를 읽고 ${file} 를 써라. 다른 조사원의 파일은 건드리지 마라.`, 'research')))

// ---------------------------------------------------------------- 3 개요
phase('개요')
const outline = await make('story-architect', '개요', `편 키 ${KEY} (약칭 ${SHORT}). ${D}/00~04 를 읽고 ${D}/05_개요.md 를 써라.`, 'outline')

// ---------------------------------------------------------------- 4 대본
phase('대본')
const script = await make('writer', '대본',
  `편 키 ${KEY} (약칭 ${SHORT}). ${D}/00~05 를 읽고 shorts/motion/eps/_${SHORT}_script.py 를 써라. 에피소드 모듈 shorts/motion/eps/${KEY}.py 가 없으면 ` +
  `volcker.py 처럼 EPISODE = {"${KEY}": 함수} 뼈대를 만들어 paper --check 가 돌게 하라(화면은 임시 판, look "mint", series "econ", bar "4.1").`, 'script')

// ---------------------------------------------------------------- 5 연출
phase('연출')
const shots = await make('director', '연출',
  `편 키 ${KEY} (약칭 ${SHORT}). ${D}/01·03·05 와 대본 shorts/motion/eps/_${SHORT}_script.py 를 읽고 ${D}/06_샷표.md 와 shorts/motion/eps/_${SHORT}_sound.py 를 써라.`, 'shots')

// ---------------------------------------------------------------- 6 검수 (결과물 경로만 — 만든 사람의 설명·요약은 주지 않음)
phase('검수')
const files = `${D}/01_약속.md, ${D}/05_개요.md, shorts/motion/eps/_${SHORT}_script.py, ${D}/06_샷표.md`
const REV = [
  ['first-viewer', `이 파일들만 읽어라: ${files}. ${D}/07_검수_첫시청자.md 를 써라.`],
  ['fact-checker', `대본 shorts/motion/eps/_${SHORT}_script.py, ${D}/01_약속.md, ${D}/02_사실표.md, ${D}/04_한국다리.md 를 대조하라. ${D}/07_검수_사실.md 를 써라.`],
  ['rights-checker', `${D}/03_자료표.md, 대본 shorts/motion/eps/_${SHORT}_script.py 를 확인하라. ${D}/07_검수_권리.md 를 써라.`],
]
const reviews = (await parallel(REV.map(([role, p]) => () =>
  agent(p + ' 항목마다 고칠 역할(owner)을 정해 items 로도 돌려줘라.', { agentType: role, phase: '검수', label: role, schema: FINDINGS })))).filter(Boolean)
const must = reviews.flatMap(r => r.items).filter(it => it.level === '반드시')
log(`검수: 반드시 고칠 것 ${must.length}건 · 권장 ${reviews.flatMap(r => r.items).length - must.length}건`)

// ---------------------------------------------------------------- 7 고침 (앞 단계부터: 개요 → 대본 → 연출 → 자료)
phase('고침')
const ORDER = ['packager', 'fact-researcher', 'korea-bridge', 'archive-hunter', 'story-architect', 'writer', 'director']
const STAGE_OF = { 'story-architect': 'outline', writer: 'script', director: 'shots', 'archive-hunter': 'research', 'fact-researcher': 'research', 'korea-bridge': 'research', packager: 'research' }
const fixed = []
for (const role of ORDER) {
  const mine = must.filter(it => it.owner === role)
  if (!mine.length) continue
  const r = await make(role, '고침', `편 키 ${KEY} (약칭 ${SHORT}). 검수에서 나온 '반드시 고칠 것'만 고쳐라 (다른 곳은 건드리지 마라):\n` +
    mine.map(it => `- ${it.where}: ${it.problem} → ${it.fix}`).join('\n'), STAGE_OF[role])
  fixed.push({ role, n: mine.length, ok: r && r.gate_ok })
}
// 마지막 관문은 만든 역할이 아닌 따로 돌림 (자기 검수 금지)
const final = await agent(`저장소 루트에서 이 명령들을 그대로 돌리고 결과를 돌려줘라(고치지 말 것): ` +
  `\`python -m shorts.motion.plan_check ${KEY} all\` 그리고 \`python -m shorts paper ${KEY} --check\`. ✗ 줄을 fails 에, 마지막 20줄을 output 에.`,
  { phase: '고침', label: '마지막 관문', schema: GATE, model: 'sonnet', effort: 'low' })

return {
  key: KEY,
  promise: promise && { titles: promise.titles, thumbs: promise.thumbs.map(t => t.lines.join(' / ')) },
  research: research.map((r, i) => ({ role: RES[i][0], ok: !!(r && r.gate_ok), fails: r ? r.fails : ['실패'], asks: r && r.asks })),
  outline: outline && { ok: outline.gate_ok, fails: outline.fails },
  script: script && { ok: script.gate_ok, fails: script.fails, asks: script.asks },
  shots: shots && { ok: shots.gate_ok, fails: shots.fails },
  review: { must: must.length, all: reviews.flatMap(r => r.items).length, files: reviews.map(r => r.file) },
  fixed,
  final,
}
