import { Link, useNavigate } from 'react-router-dom'

type Props = {
  onOpenTutor: () => void
}

export function Header({ onOpenTutor }: Props) {
  const navigate = useNavigate()

  function goRoadmap() {
    navigate('/')
    window.setTimeout(() => {
      document.getElementById('roadmap')?.scrollIntoView({ behavior: 'smooth' })
    }, 50)
  }

  return (
    <header className="site-header">
      <Link to="/" className="brand">
        <img src="./avatar-pixel-circle-256.png" alt="" width={40} height={40} />
        <span>
          <strong>Trading Tutor</strong>
          <em>by @hooeem</em>
        </span>
      </Link>
      <nav className="header-nav">
        <button type="button" className="linkish" onClick={goRoadmap}>
          Roadmap
        </button>
        <button type="button" className="btn btn-small" onClick={onOpenTutor}>
          Use With AI Tutor
        </button>
      </nav>
    </header>
  )
}
