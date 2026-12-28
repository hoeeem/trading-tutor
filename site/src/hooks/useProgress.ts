import { useCallback, useEffect, useState } from 'react'

const STORAGE_KEY = 'trading-tutor-complete'

function readCompleted(): string[] {
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (!raw) return []
    const parsed = JSON.parse(raw) as unknown
    return Array.isArray(parsed) ? parsed.filter((item) => typeof item === 'string') : []
  } catch {
    return []
  }
}

export function useProgress() {
  const [completed, setCompleted] = useState<string[]>(() =>
    typeof window === 'undefined' ? [] : readCompleted(),
  )

  useEffect(() => {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(completed))
  }, [completed])

  const isComplete = useCallback(
    (slug: string) => completed.includes(slug),
    [completed],
  )

  const toggleComplete = useCallback((slug: string) => {
    setCompleted((current) =>
      current.includes(slug) ? current.filter((item) => item !== slug) : [...current, slug],
    )
  }, [])

  return { completed, isComplete, toggleComplete }
}
