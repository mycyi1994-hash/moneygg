export const meta = {
  name: 'script-room',
  description: '대본팀(작가실): 논지 → 각도 다른 피치 셋 → 시청자 패널 블라인드 순위 → 개요 → 원고·대본 → 말맛 손질 → 패널 완독·요지 대조 → 고침 → 사실 검증',
  whenToUse: '조사(02~04)와 약속(01)이 끝난 편의 대본을 쓸 때, 또는 이미 있는 대본을 다시 쓸 때. args = {key: "편 키", short: "약칭", root: "이 저장소가 아닌 폴더에서 연 세션이면 이 저장소의 절대 경로"}',
  phases: [
    { title: '논지', detail: '수석 작가: 주제 문장·논지·장 뼈대·고리 후보 → thesis 관문' },
    { title: '피치', detail: '작가 셋이 각도를 달리해 콜드 오픈·끝을 씀 → 패널 셋이 블라인드로 순위' },
    { title: '개요', detail: '수석 작가가 이긴 피치에 좋은 줄을 붙임 → 스토리 설계자 → outline 관문' },
    { title: '대본', detail: '작가: 원고(이어지는 말) → 비트 대본 → 말맛 편집자 → script 관문' },
    { title: '패널', detail: '시청자 셋이 처음부터 읽음 → 판정원이 요지를 논지와 대조 → panel 관문, 못 넘으면 고침(최대 2바퀴 — 같은 까닭으로 나가면 뼈대부터)' },
    { title: '사실', detail: '사실 검증원 → 반드시 고칠 것만 작가가 고침' },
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
if (!KEY || !SHORT) throw new Error('args = {key, short} 가 필요함')
const D = `docs/편/${KEY}`
const SCRIPT = `shorts/motion/eps/_${SHORT}_script.py`
const MAXR = 2

const DONE = {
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
const PITCH_READ = {
  type: 'object',
  properties: {
    ranking: { type: 'array', items: { type: 'string' }, description: '끝까지 보고 싶은 순서의 피치 파일 경로' },
    per: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          file: { type: 'string' },
          stay15: { type: 'boolean' }, stay30: { type: 'boolean' }, stay60: { type: 'boolean' },
          why: { type: 'string' },
          retell: { type: 'string', description: '친구에게 옮길 한 줄 요지 (모르겠으면 "모르겠다")' },
          best_lines: { type: 'array', items: { type: 'string' } },
          ai_lines: { type: 'array', items: { type: 'string' } },
        },
        required: ['file', 'stay15', 'stay30', 'stay60', 'retell'],
      },
    },
  },
  required: ['ranking', 'per'],
}
const FULL_READ = {
  type: 'object',
  properties: {
    stay_end: { type: 'boolean' },
    leave_at: { type: 'string', description: '나갔을 시각 m:ss (끝까지 봤으면 빈 문자열)' },
    leave_beat: { type: 'string' },
    leave_why: { type: 'string' },
    retell: { type: 'string' },
    best_lines: { type: 'array', items: { type: 'string' } },
    boring: { type: 'array', items: { type: 'object', properties: { beat: { type: 'string' }, why: { type: 'string' } }, required: ['beat', 'why'] } },
    ai_lines: { type: 'array', items: { type: 'string' } },
  },
  required: ['stay_end', 'retell', 'boring'],
}
const GATE = {
  type: 'object',
  properties: { ok: { type: 'boolean' }, fails: { type: 'array', items: { type: 'string' } }, output: { type: 'string' } },
  required: ['ok', 'fails'],
}
const FIXES = {
  type: 'object',
  properties: {
    level: { type: 'string', enum: ['line', 'outline'] },
    why_level: { type: 'string' },
    must: { type: 'array', items: { type: 'object', properties: { beat: { type: 'string' }, problem: { type: 'string' }, fix: { type: 'string' } }, required: ['beat', 'problem', 'fix'] } },
    outline_changes: { type: 'string' },
    summary: { type: 'string' },
  },
  required: ['level', 'must', 'summary'],
}

const GATES = {
  thesis: `python -m shorts.motion.plan_check ${KEY} thesis`,
  outline: `python -m shorts.motion.plan_check ${KEY} outline`,
  script: `python -m shorts.motion.scriptcraft ${SHORT} && python -m shorts.motion.plan_check ${KEY} script && python -m shorts paper ${KEY} --check`,
}
const tail = (st) => `\n\n끝나면 관문 명령을 직접 돌려라: \`${GATES[st]}\`\n✗ 가 남으면 고치고 다시 돌린다(최대 3번). 마지막 결과의 ✗ 줄을 fails 에 그대로, ✗ 가 없으면 gate_ok=true.`

// 스스로 말한 '통과'를 믿지 않음 — ✗ 줄이 하나라도 남았거나 출력에 ✗ 가 있으면 못 넘은 것
// (2026-12-20 시총 1위 첫 시험: 판정원이 '끝까지 본 패널 1/3 ✗' 를 적고도 ok=true 를 돌려 고침 단계가 건너뛰어짐)
const passed = (r) => !!r && (r.gate_ok !== false && r.ok !== false) && !(r.fails || []).length && !/✗/.test(r.output || '')
async function make(role, ph, prompt, st, label) {
  let r = await ag(prompt + tail(st), { agentType: role, phase: ph, label: label || role, schema: DONE })
  for (let i = 0; r && !passed(r) && i < MAXR; i++) {
    log(`${label || role}: 관문 ✗ ${r.fails.length}건 → 반려 ${i + 1}`)
    r = await ag(`${prompt}\n\n[반려 ${i + 1}] 관문에서 아래가 ✗ 였다. 이것부터 고쳐라:\n- ${r.fails.join('\n- ')}` + tail(st),
      { agentType: role, phase: ph, label: `${label || role} 반려 ${i + 1}`, schema: DONE })
  }
  return r
}

const PERSONAS = [
  ['가', '26살 회사원, 경제는 잘 모르고 출퇴근길에 폰으로 봄'],
  ['나', '38살, 주택담보대출이 있고 미국 주식을 조금 함'],
  ['다', '55살 자영업자, 역사·인물 이야기를 좋아하고 반복·설교를 싫어함'],
]

// ---------------------------------------------------------------- 1 논지
phase('논지')
const thesis = await make('head-writer', '논지',
  `편 키 ${KEY} (약칭 ${SHORT}). 1절(논지 카드)을 하라: ${D}/00~04 를 읽고 ${D}/05a_논지.md 를 써라.`, 'thesis', '수석 작가: 논지')

// ---------------------------------------------------------------- 2 피치 셋 + 패널 블라인드 순위
phase('피치')
const ANGLES = [
  ['사건', '사건형 — 가장 센 장면의 한가운데서 시작한다(무슨 일이 벌어지는 중인가).'],
  ['수수께끼', '수수께끼형 — 시청자의 예상과 어긋나는 사실 하나로 시작한다(왜 그런지는 뒤로).'],
  ['사람', '사람형 — 무언가를 원하는 사람과 그것을 막는 것에서 시작한다.'],
]
const pitches = (await parallel(ANGLES.map(([name, how]) => () =>
  ag(`편 키 ${KEY} (약칭 ${SHORT}). A(피치)를 하라. 각도: ${how}\n${D}/05a_논지.md·02_사실표.md·03_자료표.md 만 보고 ${D}/05p_${name}.md 를 써라. 다른 피치 파일은 읽지 마라.`,
    { agentType: 'writer', phase: '피치', label: `작가: 피치 ${name}`, schema: DONE })))).map((r, i) => r && `${D}/05p_${ANGLES[i][0]}.md`).filter(Boolean)
if (!pitches.length) throw new Error('피치가 하나도 나오지 않음')

// 패널마다 피치 순서를 돌려서 보여 줌(앞에 놓인 피치가 유리하지 않게)
const rot = (xs, k) => xs.slice(k % xs.length).concat(xs.slice(0, k % xs.length))
const reads = (await parallel(PERSONAS.map(([id, who], i) => () =>
  ag(`너는 시청자 '${id}'(${who})다. ${D}/01_약속.md(클릭한 까닭)를 먼저 읽고, 아래 피치들을 이 순서로 읽어라:\n${rot(pitches, i).join('\n')}\n` +
    `다른 파일(논지·개요·사실표)은 읽지 마라. 피치마다 15·30·60초에 계속 볼지, 한 줄 요지, 가장 좋은 줄, AI 같은 문장을 적고 끝까지 보고 싶은 순서로 순위를 매겨라.`,
    { agentType: 'audience-panel', phase: '피치', label: `패널 ${id}: 피치`, schema: PITCH_READ })))).filter(Boolean)
const score = Object.fromEntries(pitches.map(f => [f, 0]))
for (const r of reads) r.ranking.forEach((f, j) => { if (f in score) score[f] += pitches.length - j })
const winner = Object.keys(score).sort((a, b) => score[b] - score[a])[0]
const grafts = reads.flatMap(r => r.per.filter(p => p.file !== winner).flatMap(p => p.best_lines || []))
const pitchNotes = reads.flatMap((r, i) => r.per.map(p => `시청자 ${PERSONAS[i][0]} · ${p.file}: 15초 ${p.stay15 ? '봄' : '나감'} / 30초 ${p.stay30 ? '봄' : '나감'} / 60초 ${p.stay60 ? '봄' : '나감'} — 요지 「${p.retell}」${(p.ai_lines || []).length ? ' · AI 같은 줄: ' + p.ai_lines.join(' / ') : ''}`))
log(`피치 점수 ${JSON.stringify(score)} → ${winner}`)

// ---------------------------------------------------------------- 3 붙이기 + 개요
phase('개요')
await make('head-writer', '개요',
  `편 키 ${KEY} (약칭 ${SHORT}). 2절(피치 고르기와 붙이기)을 하라. 패널 순위로 이긴 피치: ${winner}.\n` +
  `진 피치에서 패널이 꼽은 좋은 줄: ${grafts.join(' / ') || '(없음)'}\n패널 기록:\n${pitchNotes.join('\n')}\n` +
  `요지가 '모르겠다'거나 논지와 다른 피치가 이겼다면 논지 문장을 그 피치의 힘에 맞게 다듬어도 된다. ${D}/05a_논지.md 에 '## 고른 피치' 를 적어라.`,
  'thesis', '수석 작가: 붙이기')
const outline = await make('story-architect', '개요',
  `편 키 ${KEY} (약칭 ${SHORT}). ${D}/05a_논지.md(고른 피치 포함)와 ${winner}, 02~04 를 읽고 ${D}/05_개요.md 를 써라.`, 'outline')

// ---------------------------------------------------------------- 4 원고 → 대본 → 말맛
phase('대본')
let script = await make('writer', '대본',
  `편 키 ${KEY} (약칭 ${SHORT}). B(대본)를 하라: ${D}/05_개요.md 를 ${D}/05c_원고.md(이어지는 말) 로 먼저 쓰고, 비트로 나눠 ${SCRIPT} 를 만들어라. ` +
  `콜드 오픈과 끝은 ${winner} 의 문장을 살려라.`, 'script', '작가: 원고·대본')
await make('line-editor', '대본', `편 키 ${KEY} (약칭 ${SHORT}). ${SCRIPT} 를 다듬어라.`, 'script', '말맛 편집자')

// ---------------------------------------------------------------- 5 패널 완독 → 판정 → 고침 (최대 2바퀴)
async function fullPanel(round) {
  const rs = await parallel(PERSONAS.map(([id, who]) => () =>
    ag(`너는 시청자 '${id}'(${who})다. ${D}/01_약속.md 를 먼저 읽고, 대본 ${SCRIPT} 의 자막(각 b(...) 의 첫 칸)만 처음부터 시간 순서대로 읽어라. ` +
      `메모 칸·머리말 docstring·다른 파일은 읽지 마라. 끝까지 볼지, 나갔을 시각과 비트, 한 줄 요지, 좋은 줄, 지루한 곳 3곳, AI 같은 문장을 적어라.`,
      { agentType: 'audience-panel', phase: '패널', label: `패널 ${id}: 완독 ${round}`, schema: FULL_READ })))
  const rows = rs.map((r, i) => r && { who: PERSONAS[i][0], ...r }).filter(Boolean)
  const judged = await ag(
    `판정원이다(대본팀 밖, 중립). ${D}/05a_논지.md 의 '논지:' 줄만 읽어라. 아래 시청자들의 한 줄 요지가 논지와 같은 말인지 판정하고(낱말이 아니라 뜻), ` +
    `${D}/07_패널.md 를 이 표로 써라(덮어씀):\n| 시청자 | 끝까지 | 나간 시각 | 한 줄 요지 | 논지 일치 | 가장 좋은 줄 | 가장 지루한 곳 |\n` +
    `끝까지·논지 일치 칸은 ✓ 또는 ✗. 시청자 결과:\n${JSON.stringify(rows)}\n` +
    `쓴 뒤 \`python -m shorts.motion.plan_check ${KEY} panel\` 을 돌려 결과를 돌려줘라(고치지 말 것).`,
    { phase: '패널', label: `판정원 ${round}`, schema: GATE, model: 'sonnet', effort: 'low' })
  return { rows, judged }
}
// 고침의 높이: 줄 고침(line)은 문장만 바꾼다. 시청자가 '같은 말 반복·왜가 없음·순서 헷갈림·나와 상관없음'으로 나가면
// 뼈대(outline)부터 — 논지 카드(까닭·장 뼈대) → 개요 → 원고 전체. 줄 고침 한 바퀴로 안 되면 다음 바퀴는 반드시 뼈대부터.
// (2026-12-20 시총 1위 시험: 줄 고침 두 바퀴에도 끝까지 본 패널 1/3 그대로, 세 바퀴 모두 같은 까닭)
const leaveLine = (r) => `${r.who}: ${r.stay_end ? '끝까지' : `${r.leave_at || '?'} ${r.leave_beat || ''} 나감 — ${r.leave_why || ''}`}`
const hist = []
let pan = await fullPanel(1)
for (let i = 0; pan.judged && !passed(pan.judged) && i < MAXR; i++) {
  hist.push(pan.rows.map(leaveLine).join('\n'))
  log(`패널 관문 ✗ ${pan.judged.fails.length}건 → 고침 ${i + 1}`)
  const fx = await ag(`편 키 ${KEY} (약칭 ${SHORT}). 3절(패널 결과로 고칠 곳)을 하라. 관문 ✗: ${pan.judged.fails.join(' / ')}\n` +
    `패널 결과: ${JSON.stringify(pan.rows)}\n바퀴마다 나간 기록:\n${hist.map((h, j) => `[${j + 1}바퀴]\n${h}`).join('\n')}\n` +
    `${D}/07_패널.md 도 읽어라. \`${GATES.script}\` 도 돌려 ✗ 줄(길이·논지 되풀이 등)을 고칠 곳에 넣어라 — 길이가 넘으면 어느 비트를 빼거나 줄일지까지.\n` +
    `먼저 고침의 높이(level)를 정하라. 둘 이상이 같은 까닭(같은 결론 되풀이·'왜'가 없음·시대가 튐·나와 상관없음·약속과 다름)으로 나갔거나 ` +
    `지난 바퀴와 같은 까닭이 또 나왔으면 level='outline' — 문장을 고쳐서는 안 고쳐진다(대본법 1.9). 이때 outline_changes 에 논지 카드(까닭·장 뼈대·논지 낱말)와 ` +
    `개요에서 무엇을 바꿀지(뺄 장·합칠 장·장마다 새로 더할 까닭·지금 다리 자리)를 쓰고, 패널이 좋다고 꼽은 줄 중 살릴 것을 must 에 적어라. ` +
    `한두 곳만 걸리면 level='line', 작가에게 줄 반드시 고칠 곳만 must 로.`,
    { agentType: 'head-writer', phase: '패널', label: `수석 작가: 고칠 곳 ${i + 1}`, schema: FIXES })
  if (!fx || (!fx.must.length && fx.level !== 'outline')) break
  const deep = fx.level === 'outline' || i >= 1
  if (deep) {
    log(`고침 ${i + 1}: 뼈대부터 — ${fx.level === 'outline' ? (fx.why_level || '수석 작가 판단') : '줄 고침 한 바퀴로 안 됨'}`)
    const plan = `${fx.outline_changes || fx.summary}\n살릴 줄·고칠 곳:\n` + fx.must.map(m => `- ${m.beat}: ${m.problem} → ${m.fix}`).join('\n')
    await make('head-writer', '패널', `편 키 ${KEY} (약칭 ${SHORT}). 패널이 뼈대 문제로 나갔다. ${D}/05a_논지.md 를 고쳐라(논지·까닭·논지 낱말·장 뼈대). ` +
      `주제 문장은 사용자 말 그대로 둔다. 바꿀 것:\n${plan}\n바꾼 까닭을 05a 맨 아래 '## 패널 뒤 고침 ${i + 1}' 에 적어라.`, 'thesis', `수석 작가: 뼈대 ${i + 1}`)
    await make('story-architect', '패널', `편 키 ${KEY} (약칭 ${SHORT}). 고친 ${D}/05a_논지.md 에 맞춰 ${D}/05_개요.md 를 다시 짜라. ` +
      `시청자들이 나간 기록:\n${hist[hist.length - 1]}\n장마다 새 까닭(대본법 1.9) — 같은 결론으로 장을 닫지 마라.`, 'outline', `스토리 설계자: 다시 ${i + 1}`)
    script = await make('writer', '패널', `편 키 ${KEY} (약칭 ${SHORT}). 새 ${D}/05_개요.md 로 ${D}/05c_원고.md 와 ${SCRIPT} 를 처음부터 다시 써라. ` +
      `지난 대본에서 패널이 좋다고 꼽은 줄은 개요에 맞으면 살려라:\n${pan.rows.flatMap(r => r.best_lines || []).map(x => '- ' + x).join('\n')}`,
      'script', `작가: 다시 쓰기 ${i + 1}`)
    await make('line-editor', '패널', `편 키 ${KEY} (약칭 ${SHORT}). ${SCRIPT} 를 다듬어라.`, 'script', `말맛 편집자 ${i + 1}`)
  } else {
    script = await make('writer', '패널', `편 키 ${KEY} (약칭 ${SHORT}). ${SCRIPT} 에서 아래만 고쳐라(${D}/05c_원고.md 도 같이):\n` +
      fx.must.map(m => `- ${m.beat}: ${m.problem} → ${m.fix}`).join('\n'), 'script', `작가: 고침 ${i + 1}`)
    await make('line-editor', '패널', `편 키 ${KEY} (약칭 ${SHORT}). ${SCRIPT} 에서 방금 고친 비트만 다듬어라: ${fx.must.map(m => m.beat).join(', ')}`, 'script', `말맛 편집자 ${i + 1}`)
  }
  pan = await fullPanel(i + 2)
}
hist.push(pan.rows.map(leaveLine).join('\n'))

// ---------------------------------------------------------------- 6 사실 검증 → 반드시만 고침
phase('사실')
const FC = { type: 'object', properties: { must: { type: 'array', items: { type: 'string' } }, file: { type: 'string' } }, required: ['must', 'file'] }
const fc = await ag(`대본 ${SCRIPT}, ${D}/01_약속.md, ${D}/02_사실표.md, ${D}/04_한국다리.md 를 대조하라. ${D}/07_검수_사실.md 를 쓰고, '반드시' 줄을 must 로도 돌려줘라.`,
  { agentType: 'fact-checker', phase: '사실', label: '사실 검증원', schema: FC })
if (fc && fc.must.length) {
  script = await make('writer', '사실', `편 키 ${KEY} (약칭 ${SHORT}). 사실 검증에서 나온 것만 고쳐라:\n- ${fc.must.join('\n- ')}`, 'script', '작가: 사실 고침')
}

return {
  key: KEY,
  thesis: thesis && { ok: passed(thesis), fails: thesis.fails },
  pitch: { score, winner, grafts: grafts.length },
  outline: outline && { ok: passed(outline), fails: outline.fails },
  script: script && { ok: passed(script), fails: script.fails, asks: script.asks },
  panel: pan && { ok: passed(pan.judged), fails: pan.judged && pan.judged.fails, retells: pan.rows.map(r => `${r.who}: ${r.retell}`),
    stayed: pan.rows.filter(r => r.stay_end).length, rounds: hist },
  facts: fc ? { must: fc.must.length, file: fc.file } : null,
  read_for_user: `${D}/05c_원고.md`,
}
