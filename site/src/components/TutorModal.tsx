import { useEffect } from 'react'
import { CLONE_COMMAND, STARTER_PROMPT } from '../lib/modules'
import { CopyButton } from './CopyButton'

type Props = {
  open: boolean
  onClose: () => void
}

export function TutorModal({ open, onClose }: Props) {
  useEffect(() => {
    if (!open) return
    const onKey = (event: KeyboardEvent) => {
      if (event.key === 'Escape') onClose()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [open, onClose])

  if (!open) return null

  return (
    <div className="modal-backdrop" onClick={onClose} role="presentation">
      <div
        className="modal card"
        role="dialog"
        aria-modal="true"
        aria-labelledby="tutor-modal-title"
        onClick={(event) => event.stopPropagation()}
      >
        <div className="modal-head">
          <h2 id="tutor-modal-title">Use with an AI tutor</h2>
          <button type="button" className="btn btn-small" onClick={onClose}>
            Close
          </button>
        </div>
        <p>
          Clone the repo, open it in Cursor, Claude Code, or Codex, then paste the starter
          prompt. The tutor runs placement, teaches one lesson at a time, quizzes you, and
          keeps your weak spots in a local progress file.
        </p>
        <ol className="step-list">
          <li>Clone the repository</li>
          <li>Open the folder in Cursor, Claude Code, or Codex</li>
          <li>Paste the starter prompt</li>
        </ol>
        <div className="copy-block">
          <div className="copy-label">Clone</div>
          <pre>{CLONE_COMMAND}</pre>
          <CopyButton text={CLONE_COMMAND} label="Copy clone command" />
        </div>
        <div className="copy-block">
          <div className="copy-label">Starter prompt</div>
          <pre>{STARTER_PROMPT}</pre>
          <CopyButton text={STARTER_PROMPT} label="Copy starter prompt" />
        </div>
      </div>
    </div>
  )
}
