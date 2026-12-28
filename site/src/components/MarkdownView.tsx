import { Link } from 'react-router-dom'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { MODULES, type CourseModule, type TabId } from '../lib/modules'

const FILE_TO_TAB: Record<string, TabId> = {
  'README.md': 'overview',
  'getting-started.md': 'start',
  'course.md': 'lessons',
  'quiz.md': 'quiz',
  'tutor-playbook.md': 'playbook',
  'onboarding.md': 'onboarding',
  'capture-import.md': 'capture',
  'assess-review.md': 'review',
  'spec.md': 'spec',
  'helper.md': 'helper',
}

function resolveHref(href: string, current: CourseModule): string | null {
  if (!href || href.startsWith('http') || href.startsWith('mailto:')) return href
  if (href.startsWith('#')) return href

  const clean = href.split('#')[0]
  const hash = href.includes('#') ? href.slice(href.indexOf('#')) : ''

  if (clean === '../../README.md' || clean === '../../README.md#curriculum-roadmap') {
    return `/${hash}`
  }

  const sibling = clean.match(/^\.\.\/([^/]+)\/README\.md$/)
  if (sibling) {
    return `/module/${sibling[1]}/overview`
  }

  const local = clean.replace(/^\.\//, '')
  if (FILE_TO_TAB[local]) {
    return `/module/${current.slug}/${FILE_TO_TAB[local]}${hash}`
  }

  const other = MODULES.find((mod) => clean.includes(mod.slug))
  if (other && clean.endsWith('.md')) {
    const file = clean.split('/').pop() ?? 'README.md'
    const tab = FILE_TO_TAB[file] ?? 'overview'
    return `/module/${other.slug}/${tab}`
  }

  return href
}

type Props = {
  markdown: string
  module: CourseModule
}

export function MarkdownView({ markdown, module }: Props) {
  return (
    <div className="markdown">
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          a: ({ href, children }) => {
            const resolved = href ? resolveHref(href, module) : href
            if (resolved && resolved.startsWith('/')) {
              return <Link to={resolved}>{children}</Link>
            }
            return (
              <a href={resolved ?? href} target="_blank" rel="noreferrer">
                {children}
              </a>
            )
          },
          table: ({ children }) => (
            <div className="table-wrap">
              <table>{children}</table>
            </div>
          ),
        }}
      >
        {markdown}
      </ReactMarkdown>
    </div>
  )
}
