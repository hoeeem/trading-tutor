import { useEffect, useState } from 'react'
import { Link, Navigate, useParams } from 'react-router-dom'
import { MarkdownView } from '../components/MarkdownView'
import {
  PHASES,
  getAdjacent,
  getModule,
  loadMarkdown,
  padModule,
  type TabId,
} from '../lib/modules'

type Props = {
  isComplete: (slug: string) => boolean
  toggleComplete: (slug: string) => void
}

export function ModulePage({ isComplete, toggleComplete }: Props) {
  const { slug = '', tab = 'overview' } = useParams()
  const courseModule = getModule(slug)
  const [markdown, setMarkdown] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(true)

  const activeTab = courseModule?.tabs.find((item) => item.id === tab)

  useEffect(() => {
    if (!courseModule || !activeTab) return
    let cancelled = false
    setLoading(true)
    setError('')
    loadMarkdown(courseModule.slug, activeTab.file)
      .then((text) => {
        if (!cancelled) {
          setMarkdown(text)
          setLoading(false)
        }
      })
      .catch((err: unknown) => {
        if (!cancelled) {
          setError(err instanceof Error ? err.message : 'Could not load this file.')
          setLoading(false)
        }
      })
    return () => {
      cancelled = true
    }
  }, [courseModule, activeTab])

  useEffect(() => {
    window.scrollTo(0, 0)
  }, [slug, tab])

  if (!courseModule) {
    return <Navigate to="/" replace />
  }

  if (!activeTab) {
    return <Navigate to={`/module/${courseModule.slug}/overview`} replace />
  }

  const phase = PHASES.find((item) => item.id === courseModule.phase)
  const { prev, next } = getAdjacent(courseModule.slug)
  const complete = isComplete(courseModule.slug)

  return (
    <article className="reader">
      <p className="crumb">
        <Link to="/">Roadmap</Link>
        <span> &gt; </span>
        Module {padModule(courseModule.number)}
      </p>
      <header className="reader-head card">
        <div className="reader-kicker">
          <span className="phase-badge" style={{ background: phase?.color }}>
            Phase {courseModule.phase}
          </span>
          <span className="muted">{courseModule.phaseName}</span>
        </div>
        <h1>
          {padModule(courseModule.number)} {courseModule.title}
        </h1>
        <p>{courseModule.blurb}</p>
        {courseModule.number < 19 ? (
          <p className="muted">Chart prices in the lessons are examples from past markets.</p>
        ) : null}
        <button
          type="button"
          className={complete ? 'btn btn-primary' : 'btn'}
          onClick={() => toggleComplete(courseModule.slug)}
        >
          {complete ? 'Module complete' : 'Mark module complete'}
        </button>
      </header>

      <div className="tab-row" role="tablist" aria-label="Module files">
        {courseModule.tabs.map((item) => (
          <Link
            key={item.id}
            role="tab"
            aria-selected={item.id === (tab as TabId)}
            className={item.id === tab ? 'tab is-on' : 'tab'}
            to={`/module/${courseModule.slug}/${item.id}`}
          >
            {item.label}
          </Link>
        ))}
      </div>

      <section className="reader-body card">
        {loading ? <p>Loading…</p> : null}
        {error ? <p>{error}</p> : null}
        {!loading && !error ? <MarkdownView markdown={markdown} module={courseModule} /> : null}
      </section>

      <nav className="reader-nav">
        {prev ? (
          <Link className="btn" to={`/module/${prev.slug}/overview`}>
            Previous: {padModule(prev.number)} {prev.title}
          </Link>
        ) : (
          <span />
        )}
        {next ? (
          <Link className="btn btn-primary" to={`/module/${next.slug}/overview`}>
            Next: {padModule(next.number)} {next.title}
          </Link>
        ) : (
          <Link className="btn" to="/">
            Back to roadmap
          </Link>
        )}
      </nav>
    </article>
  )
}
