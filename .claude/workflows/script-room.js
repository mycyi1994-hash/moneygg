export const meta = {
  name: 'script-room',
  description: '대본을 세 토막(인트로 / 중반부 핵심 / 끝맺음)으로 씀. 한 번에 한 토막만 쓰고 멈춤 — 사용자가 본 뒤 다음 토막',
  whenToUse: '조사(02~04)와 약속(01)이 끝난 편의 대본을 쓰거나 고칠 때. args = {key: "편 키", short: "약칭", part: "intro" | "middle" | "end", pick: 고른 인트로 번호 1~3 (middle 에서만), say: "사용자가 한 말 그대로 (없으면 뺌)", root: "다른 폴더에서 연 세션이면 이 저장소의 절대 경로"}',
  phases: [
    { title: '인트로', detail: '작가 셋이 서로 다른 이야기로 인트로를 하나씩 → 사용자가 고름' },
    { title: '중반부 핵심', detail: '작가가 핵심 세 덩어리를 씀 → 첫 독자 → 한 번 고침' },
    { title: '끝맺음', detail: '작가가 끝을 씀 → 첫 독자(전체)와 사실 검증 동시에 → 한 번 고치고 대본 파일로 나눔' },
  ],
}

// 다른 폴더에서 연 세션이면 역할(.claude/agents)이 등록돼 있지 않다 → args.root 를 주면 역할 파일을 직접 읽게 한다.
const ROOT = (args && args.root) || ''
const ROLE_MODEL = { 'fact-checker': 'sonnet' }
function ag(prompt, opts) {
  if (!ROOT) return agent(prompt, opts)
  const { agentType, ...rest } = opts
  return agent(`[작업 폴더] ${ROOT} — Bash 는 늘 \`cd ${ROOT} && …\` 로 시작하고, 아래 상대 경로는 모두 ${ROOT}/ 기준이다. ${ROOT}/CLAUDE.md 가 우선한다.\n` +
    `[역할] 먼저 ${ROOT}/.claude/agents/${agentType}.md 를 읽고 머리말(---) 아래 지시를 그대로 따른다.\n\n` + prompt,
    { ...rest, model: ROLE_MODEL[agentType] })
}

const { key: KEY, short: SHORT, part: PART, pick: PICK, say: SAY } = args || {}
if (!KEY || !SHORT) throw new Error('args = {key, short, part} 가 필요함')
if (!['intro', 'middle', 'end'].includes(PART)) throw new Error('part 는 intro · middle · end 가운데 하나 (한 번에 한 토막)')
if (PART === 'middle' && ![1, 2, 3].includes(Number(PICK))) throw new Error('middle 은 pick(고른 인트로 번호 1~3)이 필요함')

const D = `docs/편/${KEY}`
const TEXT = `${D}/05c_원고.md`
const SCRIPT = `shorts/motion/eps/_${SHORT}_script.py`
const GATE = `python -m shorts.motion.plan_check ${KEY} script && python -m shorts paper ${KEY} --check`
const HEAD = `편 키 ${KEY} (약칭 ${SHORT}).` + (SAY ? `\n[사용자가 한 말 — 다른 어떤 지시보다 먼저]\n${SAY}\n` : '') + '\n'

const WROTE = {
  type: 'object',
  properties: {
    files: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string', description: '무엇을 썼나(고쳤나) 두세 문장' },
    changed: { type: 'array', items: { type: 'string' }, description: '고친 문장: 전 → 후' },
    asks: { type: 'array', items: { type: 'string' }, description: '사실표에 없어서 못 쓴 것' },
    fails: { type: 'array', items: { type: 'string' }, description: '검사를 돌렸다면 남은 ✗ 줄 그대로' },
  },
  required: ['files', 'summary', 'fails'],
}
const READ = {
  type: 'object',
  properties: {
    leave_at: { type: 'string', description: '그만 볼 곳의 문장 그대로 (끝까지 보면 빈 문자열)' },
    leave_why: { type: 'string' },
    retell: { type: 'string', description: '친구에게 옮길 한 줄 (모르겠으면 "모르겠다")' },
    best: { type: 'array', items: { type: 'string' } },
    dull: { type: 'array', items: { type: 'string' }, description: '지루하거나 AI 같은 문장 그대로 — 까닭' },
  },
  required: ['leave_at', 'retell', 'best', 'dull'],
}
const FACTS = {
  type: 'object',
  properties: { must: { type: 'array', items: { type: 'string' } }, file: { type: 'string' } },
  required: ['must', 'file'],
}

const write = (label, phase, prompt) => ag(HEAD + prompt, { agentType: 'writer', phase, label, schema: WROTE })
const need = (r, who) => { if (!r) throw new Error(`${who}: 결과가 없음 — 이 토막을 다시 돌릴 것`); return r }
// 첫 독자는 원고(말만 있는 글)만 받는다. 논지·대본 파일·만든 사람 설명은 경로도 주지 않는다.
const read = (phase) => ag(`${TEXT} 하나만 처음부터 끝까지 읽어라. 다른 파일은 열지 마라.`,
  { agentType: 'audience-panel', phase, label: '첫 독자', schema: READ })
const notes = (r) => r ? `첫 독자: ${r.leave_at ? `「${r.leave_at}」에서 나감 — ${r.leave_why || ''}` : '끝까지 봄'}\n옮긴 한 줄: ${r.retell}\n` +
  `지루한 문장:\n${r.dull.map(x => '- ' + x).join('\n') || '- 없음'}\n좋은 문장(남길 것):\n${r.best.map(x => '- ' + x).join('\n') || '- 없음'}` : '첫 독자: 결과 없음'

// ---------------------------------------------------------------- 1 인트로: 이야기 셋 → 사용자가 고름
if (PART === 'intro') {
  phase('인트로')
  const STORIES = [
    ['사람', '한 사람(또는 한 회사)이 무언가를 원하고, 막히고, 고른 이야기로 영상 전체를 끌고 간다.'],
    ['수수께끼', '예상과 어긋나는 사실 하나를 놓고, 그 까닭을 영상 끝까지 푼다.'],
    ['사건', '한순간에 판이 뒤집힌 사건 하나를 한가운데서 시작해, 어쩌다 그렇게 됐는지로 영상 전체를 끌고 간다.'],
  ]
  const got = await parallel(STORIES.map(([name, how], i) => () => write(`작가: ${name}`, '인트로',
    `A(인트로)를 하라. 이야기 꼴: ${name} — ${how}\n${D}/05_인트로_${i + 1}.md 를 써라. 다른 05_인트로 파일은 읽지 마라.`)))
  const files = got.map((r, i) => r && `${D}/05_인트로_${i + 1}.md`).filter(Boolean)
  if (!files.length) throw new Error('인트로가 하나도 나오지 않음')
  if (files.length < 3) log(`인트로 ${files.length}개만 나옴`)
  return { key: KEY, part: PART, show_user: files, next: '사용자가 번호를 고르면 part: "middle", pick: 번호' }
}

// ---------------------------------------------------------------- 2 중반부 핵심
if (PART === 'middle') {
  phase('중반부 핵심')
  const first = need(await write('작가: 중반부', '중반부 핵심',
    `B(중반부 핵심)를 하라. 고른 인트로: ${D}/05_인트로_${Number(PICK)}.md. ${TEXT} 에 '## 인트로'와 '## 중반'을 쓰고, 근거는 ${D}/05a_논지.md 에 적어라. ` +
    `'## 중반'이 이미 있고 사용자가 한 말이 있으면 그 말대로 고쳐라.`), '작가')
  const r = await read('중반부 핵심')
  const fixed = await write('작가: 고침', '중반부 핵심',
    `${TEXT} 의 인트로와 중반을 아래 의견으로 한 번만 고쳐라. 걸린 곳만 고치고 나머지 문장은 그대로 둔다. ${D}/05a_논지.md 의 근거도 맞춘다.\n${notes(r)}`)
  if (!fixed) log('고침 단계가 끝나지 않음 — 첫 원고가 그대로 남아 있음')
  return { key: KEY, part: PART, show_user: [TEXT], reader: r, fixed: !!fixed, changed: (fixed && fixed.changed) || [],
    asks: [...(first.asks || []), ...((fixed && fixed.asks) || [])], next: '사용자가 보면 part: "end" (고칠 말이 있으면 say 를 넣어 middle 을 다시)' }
}

// ---------------------------------------------------------------- 3 끝맺음 → 대본 파일
phase('끝맺음')
const last = need(await write('작가: 끝맺음', '끝맺음',
  `C(끝맺음)를 하라. ${TEXT} 의 인트로와 중반을 읽고 '## 끝'을 써라. 근거는 ${D}/05a_논지.md 에 더한다. '## 끝'이 이미 있고 사용자가 한 말이 있으면 그 말대로 고쳐라.`), '작가')
const [r, fc] = await parallel([
  () => read('끝맺음'),
  () => ag(`원고 ${TEXT}(문장마다 근거 번호는 ${D}/05a_논지.md 의 근거 표)와 ${D}/01_약속.md 를 ${D}/02_사실표.md · 04_한국다리.md 와 대조하라. ` +
    `${D}/07_검수_사실.md 를 쓰고 '반드시' 줄을 must 로도 돌려줘라.`, { agentType: 'fact-checker', phase: '끝맺음', label: '사실 검증원', schema: FACTS }),
])
const must = (fc && fc.must) || []
let done = need(await write('작가: 고침 · 대본 파일', '끝맺음',
  `D(대본 파일)를 하라. 먼저 ${TEXT} 를 아래로 한 번만 고치고(걸린 곳만), 그 원고를 그대로 비트로 나눠 ${SCRIPT} 를 써라.\n` +
  `[사실 — 반드시]\n${must.map(x => '- ' + x).join('\n') || '- 없음'}\n[읽는 사람]\n${notes(r)}\n` +
  `끝나면 \`${GATE}\` 를 돌리고 남은 ✗ 줄을 fails 에 그대로 옮겨라.`), '작가')
if (done.fails.length) {
  log(`검사 ✗ ${done.fails.length}건 → 한 번 더`)
  done = (await write('작가: 검사 고침', '끝맺음', `${SCRIPT} 와 ${TEXT} 에서 아래 ✗ 만 고쳐라(둘의 말이 같아야 함):\n${done.fails.map(x => '- ' + x).join('\n')}\n` +
    `끝나면 \`${GATE}\` 를 다시 돌리고 남은 ✗ 줄을 fails 에 그대로 옮겨라.`)) || done
}
return { key: KEY, part: PART, show_user: [TEXT], reader: r, facts: fc ? { must, file: fc.file } : '사실 검증이 끝나지 않음 — 다시 돌릴 것',
  changed: done.changed || [], fails: done.fails, asks: [...(last.asks || []), ...(done.asks || [])],
  next: done.fails.length ? '남은 ✗ 를 사용자에게 먼저 말할 것' : '사용자가 원고를 확인하면 econ-plan step: "stage"' }
