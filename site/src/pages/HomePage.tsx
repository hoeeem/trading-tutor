import { useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { MODULES, PHASES, padModule } from '../lib/modules'

type Props = {
  completed: string[]
  onOpenTutor: () => void
}

export function HomePage({ completed, onOpenTutor }: Props) {
  const [phase, setPhase] = useState<number | 'all'>('all')
  const [query, setQuery] = useState('')

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase()
    return MODULES.filter((mod) => {
      if (phase !== 'all' && mod.phase !== phase) return false
      if (!q) return true
      const haystack = `${padModule(mod.number)} ${mod.title} ${mod.phaseName} ${mod.blurb}`.toLowerCase()
      return haystack.includes(q)
    })
  }, [phase, query])

  const done = completed.length
  const pct = Math.round((done / MODULES.length) * 100)

  return (
    <>
      <section className="hero card">
        <p className="chip">Free • Open source • 19 modules</p>
        <h1>Free AI Trading Tutor — 19 Ordered Modules, $0</h1>
        <p className="lede">
          Read straight through Modules 01–19 here. Or clone the repo into Cursor, Claude
          Code, or Codex and get an interactive personal tutor that runs placement, teaches
          one lesson at a time, quizzes you, and remembers your weak spots.
        </p>
        <div className="hero-actions">
          <Link className="btn btn-primary" to="/module/01-risk-management/lessons">
            Start Module 01: Risk Management
          </Link>
          <button type="button" className="btn" onClick={onOpenTutor}>
            Use With AI Tutor
          </button>
        </div>
        <p className="flow-line">
          01 Risk Management &gt; 14 Entry Triggers &gt; 19 Trading Journal
        </p>
      </section>

      <section className="progress-card card" aria-label="Local progress">
        <div className="progress-meta">
          <strong>Your progress</strong>
          <span>
            {done} of {MODULES.length} modules marked complete
          </span>
        </div>
        <div className="progress-track" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100}>
          <div className="progress-fill" style={{ width: `${pct}%` }} />
        </div>
        <p className="muted">Saved in this browser only.</p>
      </section>

      <section id="roadmap" className="roadmap">
        <div className="roadmap-head">
          <h2>19-module roadmap</h2>
          <label className="search">
            <span className="sr-only">Search modules</span>
            <input
              type="search"
              placeholder="Search modules"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
            />
          </label>
        </div>
        <div className="chip-row" role="tablist" aria-label="Filter by phase">
          <button
            type="button"
            className={phase === 'all' ? 'chip chip-btn is-on' : 'chip chip-btn'}
            onClick={() => setPhase('all')}
          >
            All phases
          </button>
          {PHASES.map((item) => (
            <button
              key={item.id}
              type="button"
              className={phase === item.id ? 'chip chip-btn is-on' : 'chip chip-btn'}
              style={{ background: item.color }}
              onClick={() => setPhase(item.id)}
            >
              {item.id}. {item.name}
            </button>
          ))}
        </div>

        {PHASES.filter((item) => phase === 'all' || phase === item.id).map((item) => {
          const mods = filtered.filter((mod) => mod.phase === item.id)
          if (mods.length === 0) return null
          return (
            <div key={item.id} className="phase-block">
              <h3>
                <span className="phase-badge" style={{ background: item.color }}>
                  Phase {item.id}
                </span>
                {item.name}
              </h3>
              <div className="module-grid">
                {mods.map((mod) => {
                  const complete = completed.includes(mod.slug)
                  return (
                    <Link
                      key={mod.slug}
                      to={`/module/${mod.slug}/overview`}
                      className={complete ? 'module-card card is-complete' : 'module-card card'}
                    >
                      <div className="module-card-top">
                        <span className="module-num">{padModule(mod.number)}</span>
                        {complete ? <span className="done-pill">Complete</span> : null}
                      </div>
                      <strong>{mod.title}</strong>
                      <p>{mod.blurb}</p>
                    </Link>
                  )
                })}
              </div>
            </div>
          )
        })}
        {filtered.length === 0 ? <p className="muted">No modules match that search.</p> : null}
      </section>
    </>
  )
}
