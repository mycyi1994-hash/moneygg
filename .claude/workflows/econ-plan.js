export const meta = {
  name: 'econ-plan',
  description: '대본 앞뒤 기획. step "prep" = 기본 조사 셋 동시, step "look" = 판·장면 표만(사용자에게 보임), step "stage" = 샷표 → 소리 → 권리 검수. 대본은 prep 과 look 사이에 script-room',
  whenToUse: '새 편을 준비할 때(prep: 00_주제.md 를 만든 뒤)와, 사용자가 대본을 확인한 뒤(look → 사용자가 판·장면을 본 뒤 stage). args = {key: "편 키", short: "약칭", step: "prep" | "look" | "stage", root: "이 저장소가 아닌 폴더에서 연 세션이면 이 저장소의 절대 경로"}',
  phases: [
    { title: '조사팀', detail: 'prep — 사실 조사원·자료 사냥꾼·한국 다리 조사원 동시에 → research 관문' },
    { title: '판·장면', detail: 'look — 연출가: 판(바탕 둘·색 셋)과 장면 표만 → 멈춰서 사용자에게 보임' },
    { title: '연출팀', detail: 'stage — 연출가: 샷표 → 음악감독: 악보·음량·장소 소리 → shots 관문' },
    { title: '검수팀', detail: 'stage — 권리 검수원 (결과물만 봄) → 반드시 고칠 것만 고침 → 마지막 관문' },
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
const STEP = args.step
if (!['prep', 'look', 'stage'].includes(STEP)) throw new Error('step 은 prep(기본 조사) · look(판·장면 표 — 사용자가 대본을 확인한 뒤) · stage(샷표·소리·권리 — 사용자가 판·장면을 본 뒤)')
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
  facts: `python -m shorts.motion.plan_check ${KEY} facts`, archive: `python -m shorts.motion.plan_check ${KEY} archive`, bridge: `python -m shorts.motion.plan_check ${KEY} bridge`,
  script: `python -m shorts.motion.plan_check ${KEY} script && python -m shorts paper ${KEY} --check`,
  shots: `python -m shorts.motion.plan_check ${KEY} shots`,
  scenes: `python -m shorts.motion.plan_check ${KEY} scenes`,
}
const tail = (stage) => `\n\n끝나면 관문 명령을 직접 돌려라: \`${gateCmd[stage]}\`\n✗ 가 남으면 고치고 다시 돌린다(최대 3번). 마지막 결과의 ✗ 줄을 fails 에 그대로, ✗ 가 없으면 gate_ok=true.`

// 스스로 말한 '통과'를 믿지 않음 — ✗ 줄이 남았거나 출력에 ✗ 가 있으면 못 넘은 것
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

if (STEP === 'prep') {
// ---------------------------------------------------------------- 조사팀 (동시에, 서로 다른 파일)
phase('조사팀')
const RES = [
  ['fact-researcher', `${D}/02_사실표.md`],
  ['archive-hunter', `${D}/03_자료표.md`],
  ['korea-bridge', `${D}/04_한국다리.md`],
]
const research = await parallel(RES.map(([role, file]) => () =>
  make(role, '조사팀', `편 키 ${KEY} (약칭 ${SHORT}). ${D}/00_주제.md 를 읽고 ${file} 를 써라. 다른 조사원의 파일은 건드리지 마라.`, { 'fact-researcher': 'facts', 'archive-hunter': 'archive', 'korea-bridge': 'bridge' }[role])))

return {
  key: KEY, step: STEP,
  research: research.map((r, i) => ({ role: RES[i][0], ok: passed(r), fails: r ? r.fails : ['실패'], asks: r && r.asks })),
  next: 'script-room step: "story"',
}
}

// ---------------------------------------------------------------- 판·장면 (한 단계씩: 소리·권리를 돌리기 전에 사용자가 판을 봄 — 2026-12-31)
if (STEP === 'look') {
phase('판·장면')
const plan = await make('director', '판·장면',
  `편 키 ${KEY} (약칭 ${SHORT}). docs/편집법.md(화면 기준서)를 먼저 읽고, ${D}/01_약속.md · 03_자료표.md · 05_지도.md · 05_후킹.md · 05_다리.md 와 대본 shorts/motion/eps/_${SHORT}_script.py 를 읽어라. ` +
  `${D}/06_샷표.md 에 **'## 색'(노랑·빨강·파랑이 이 편에서 뜻하는 것)과 '## 물건' 표만** 써라. 물건 표 머리글: | 물건 | 말하는 것 | 움직임 | 파트 | 쓰는 비트 | — 8가지 이상, 이 편의 세계에서 고른 생활 물건이 숫자를 말하게(편집법 1·2절). 장면 표는 아직 쓰지 않는다. ` +
  `summary 에는 사용자가 읽을 말로: 이 편의 판 한 줄, 파트(기·승·전·결)마다 장소와 장면 수, 첫 화면, 뒤집히는 순간의 그림.`, 'scenes')
return {
  key: KEY, step: STEP,
  look: plan && { ok: passed(plan), fails: plan.fails, summary: plan.summary },
  show_user: `${D}/06_샷표.md 의 '## 판' · '## 장면'`,
  next: '사용자가 판과 장면을 보면 step: "stage"',
}
}

// ---------------------------------------------------------------- 연출팀 (샷표가 있어야 소리를 짬 → 차례로)
phase('연출팀')
const shots = await make('director', '연출팀',
  `편 키 ${KEY} (약칭 ${SHORT}). docs/편집법.md(화면 기준서)를 먼저 읽고, ${D}/01_약속.md · 03_자료표.md · 05_지도.md · 05_후킹.md · 05_다리.md 와 대본 shorts/motion/eps/_${SHORT}_script.py 를 읽고 ${D}/06_샷표.md 를 마저 써라. 맨 위의 '## 색'·'## 물건'(look 단계)은 그대로 두고 그 아래 '## 장면' 표를 쓴다. 머리글: | 비트 | 시작 | 바탕 | 낱말마다 나오는 것 | 넘김 | 소리 | 출처 | — 한 줄 = 한 장면(5~6초), 한 비트가 여러 줄이면 시작 칸에 그 낱말. '낱말마다 나오는 것'은 「낱말」 → 무엇 · 「낱말」 → 무엇 꼴로 둘 이상(2초마다 하나). 바탕은 사진·영상이면 자료 번호(A..), 아니면 질감 이름(회벽·나무·코르크·콘크리트·쇠판·종이·점무늬·남색·설계도…).`, 'shots')
const sound = await make('sound-designer', '연출팀',
  `편 키 ${KEY} (약칭 ${SHORT}). ${D}/06_샷표.md 와 대본을 읽고 shorts/motion/eps/_${SHORT}_sound.py 를 써라.`, 'shots')

// ---------------------------------------------------------------- 검수팀 (결과물 경로만 — 만든 사람의 설명은 주지 않음)
phase('검수팀')
const rights = await ag(`${D}/03_자료표.md, 대본 shorts/motion/eps/_${SHORT}_script.py, ${D}/06_샷표.md 를 확인하라. ${D}/07_검수_권리.md 를 써라. 항목마다 고칠 역할(owner)도.`,
  { agentType: 'rights-checker', phase: '검수팀', label: 'rights-checker', schema: FINDINGS })
const must = (rights ? rights.items : []).filter(it => it.level === '반드시')
log(`권리 검수: 반드시 ${must.length}건`)

// ---------------------------------------------------------------- 고침
const STAGE_OF = { 'archive-hunter': 'research', writer: 'script', director: 'shots', 'sound-designer': 'shots', packager: 'research' }
const fixed = []
for (const role of ['packager', 'archive-hunter', 'writer', 'director', 'sound-designer']) {
  const mine = must.filter(it => it.owner === role)
  if (!mine.length) continue
  const r = await make(role, '검수팀', `편 키 ${KEY} (약칭 ${SHORT}). 권리 검수에서 나온 '반드시 고칠 것'만 고쳐라:\n` +
    mine.map(it => `- ${it.where}: ${it.problem} → ${it.fix}`).join('\n'), STAGE_OF[role])
  fixed.push({ role, n: mine.length, ok: passed(r) })
}
const final = await ag(`저장소 루트에서 이 명령들을 그대로 돌리고 결과를 돌려줘라(고치지 말 것): ` +
  `\`python -m shorts.motion.plan_check ${KEY} all\` 그리고 \`python -m shorts paper ${KEY} --check\`. ✗ 줄을 fails 에, 마지막 20줄을 output 에.`,
  { phase: '검수팀', label: '마지막 관문', schema: GATE, model: 'sonnet', effort: 'low' })

return {
  key: KEY, step: STEP,
  shots: shots && { ok: passed(shots), fails: shots.fails },
  sound: sound && { ok: passed(sound), fails: sound.fails },
  rights: { must: must.length, file: rights && rights.file },
  fixed,
  final: final && { ...final, ok: passed(final) },
  next: '사용자에게 샷표·소리 요약과 권리 검수를 보인 뒤 제작(기 파트부터)',
}
