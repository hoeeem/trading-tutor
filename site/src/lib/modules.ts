export type TabId =
  | 'overview'
  | 'start'
  | 'lessons'
  | 'quiz'
  | 'playbook'
  | 'onboarding'
  | 'capture'
  | 'review'
  | 'spec'
  | 'helper'

export type ModuleTab = {
  id: TabId
  label: string
  file: string
}

export type CourseModule = {
  number: number
  slug: string
  title: string
  phase: number
  phaseName: string
  blurb: string
  tabs: ModuleTab[]
}

export const PHASES = [
  { id: 1, name: 'Survival and Foundations', color: '#FFB3B3' },
  { id: 2, name: 'Key Levels and Price Action', color: '#FFE08A' },
  { id: 3, name: 'Patterns, Failures and Traps', color: '#BFE0FF' },
  { id: 4, name: 'Entries and Trade Management', color: '#E6D3FF' },
  { id: 5, name: 'Indicators and Complete Strategies', color: '#B9E4A8' },
  { id: 6, name: 'Journaling and Review', color: '#BFE0FF' },
] as const

const CHART_TABS: ModuleTab[] = [
  { id: 'overview', label: 'Overview', file: 'README.md' },
  { id: 'start', label: 'Getting Started', file: 'getting-started.md' },
  { id: 'lessons', label: 'Lessons', file: 'course.md' },
  { id: 'quiz', label: 'Quiz', file: 'quiz.md' },
  { id: 'playbook', label: 'Tutor Playbook', file: 'tutor-playbook.md' },
]

const JOURNAL_TABS: ModuleTab[] = [
  { id: 'overview', label: 'Overview', file: 'README.md' },
  { id: 'start', label: 'Getting Started', file: 'getting-started.md' },
  { id: 'onboarding', label: 'Onboarding', file: 'onboarding.md' },
  { id: 'capture', label: 'Capture', file: 'capture-import.md' },
  { id: 'review', label: 'Review', file: 'assess-review.md' },
  { id: 'spec', label: 'Spec', file: 'spec.md' },
  { id: 'helper', label: 'Helper', file: 'helper.md' },
]

const MODULE_SLUGS = [
  '01-risk-management',
  '02-candlestick-charts',
  '03-market-structure',
  '04-multi-timeframe-analysis',
  '05-top-down-approach',
  '06-horizontal-support-resistance',
  '07-diagonal-trendlines',
  '08-breakouts-vs-retests',
  '09-candlestick-retests-sfp',
  '10-market-microstructure',
  '11-pattern-failure',
  '12-overthrow-stop-losses',
  '13-first-trouble-area',
  '14-entry-triggers',
  '15-trade-management',
  '16-rsi',
  '17-ichimoku-cloud',
  '18-daily-open-strategy',
  '19-trading-journal',
] as const

const readmeFiles = import.meta.glob('../../../curriculum/*/README.md', {
  query: '?raw',
  import: 'default',
  eager: true,
}) as Record<string, string>

const markdownLoaders = import.meta.glob(
  ['../../../curriculum/**/*.md', '!../../../curriculum/**/README.md'],
  {
    query: '?raw',
    import: 'default',
  },
) as Record<string, () => Promise<string>>

function parseReadme(markdown: string, slug: string): Omit<CourseModule, 'tabs'> {
  const titleMatch = markdown.match(/^# Module (\d+):\s+(.+)$/m)
  const phaseMatch = markdown.match(/^Phase (\d+):\s+(.+)$/m)
  const lines = markdown.split('\n')
  const phaseIndex = lines.findIndex((line) => /^Phase \d+:/.test(line))
  let blurb = ''
  if (phaseIndex >= 0) {
    for (let i = phaseIndex + 1; i < lines.length; i += 1) {
      const line = lines[i].trim()
      if (!line) continue
      if (line.startsWith('#')) break
      blurb = line
      break
    }
  }

  const number = titleMatch ? Number(titleMatch[1]) : Number(slug.slice(0, 2))
  return {
    number,
    slug,
    title: titleMatch?.[2] ?? slug,
    phase: phaseMatch ? Number(phaseMatch[1]) : 1,
    phaseName: phaseMatch?.[2] ?? '',
    blurb,
  }
}

function readmeFor(slug: string): string {
  const key = Object.keys(readmeFiles).find((path) => path.includes(`/${slug}/README.md`))
  if (!key) {
    throw new Error(`Missing README for ${slug}`)
  }
  return readmeFiles[key]
}

export const MODULES: CourseModule[] = MODULE_SLUGS.map((slug) => {
  const parsed = parseReadme(readmeFor(slug), slug)
  return {
    ...parsed,
    tabs: slug === '19-trading-journal' ? JOURNAL_TABS : CHART_TABS,
  }
})

export function getModule(slug: string): CourseModule | undefined {
  return MODULES.find((mod) => mod.slug === slug)
}

export function getAdjacent(slug: string): {
  prev: CourseModule | undefined
  next: CourseModule | undefined
} {
  const index = MODULES.findIndex((mod) => mod.slug === slug)
  return {
    prev: index > 0 ? MODULES[index - 1] : undefined,
    next: index >= 0 && index < MODULES.length - 1 ? MODULES[index + 1] : undefined,
  }
}

export async function loadMarkdown(slug: string, file: string): Promise<string> {
  if (file === 'README.md') {
    return readmeFor(slug)
  }
  const key = Object.keys(markdownLoaders).find((path) =>
    path.endsWith(`/curriculum/${slug}/${file}`),
  )
  if (!key) {
    throw new Error(`Missing ${slug}/${file}`)
  }
  return markdownLoaders[key]()
}

export function padModule(number: number): string {
  return String(number).padStart(2, '0')
}

export const CLONE_COMMAND = 'git clone https://github.com/hoeeem/trading-tutor.git'
export const STARTER_PROMPT =
  'Start the trading course. I am a beginner. Teach me one lesson at a time and quiz me.'
