import { Sparkles } from 'lucide-react'

function ChatHeader() {
  return (
    <header className="flex shrink-0 items-center gap-2.5 px-7 py-5 text-[15px] font-semibold tracking-tight text-slate-700 max-sm:px-4 max-sm:py-3">
      <span className="grid size-[30px] place-items-center rounded-[10px] bg-indigo-600 text-white">
        <Sparkles size={17} strokeWidth={2} aria-hidden="true" />
      </span>
      <span>SysLens</span>
    </header>
  )
}

export default ChatHeader
