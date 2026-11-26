import { Button } from '@/components/ui/button'
import { Link } from 'react-router-dom'

function HomePage() {
  return (
    <div className="flex h-screen flex-col items-center justify-center gap-5 bg-neutral-950 text-white">
      <h1 className="text-4xl font-bold">SysLens</h1>

      <p className="text-neutral-400">AI-powered system investigator</p>
      <Link to="/chat">Go to Dashboard</Link>
      <Button variant="secondary">Start investigation</Button>
    </div>
  )
}

export default HomePage
