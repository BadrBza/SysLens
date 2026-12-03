import type { SubmitEvent } from 'react'
import { ArrowUp } from 'lucide-react'

import { Button } from '@/components/ui/button'

type ChatComposerProps = {
  value: string
  onChange: (value: string) => void
  onSend: () => void
  isLoading: boolean
}

function ChatComposer({ value, onChange, onSend, isLoading }: ChatComposerProps) {
  function handleSubmit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault()
    onSend()
  }

  return (
    <form
      className="flex min-h-[62px] w-full items-center gap-2.5 rounded-[18px] border border-slate-200 bg-white py-2 pr-2 pl-5 shadow-sm shadow-slate-900/[0.04] transition focus-within:border-indigo-300 focus-within:ring-4 focus-within:ring-indigo-600/10 max-sm:min-h-[56px] max-sm:rounded-2xl max-sm:pl-3"
      onSubmit={handleSubmit}
    >
      <label className="sr-only" htmlFor="chat-prompt">
        Votre message
      </label>
      <input
        id="chat-prompt"
        value={value}
        onChange={(event) => onChange(event.target.value)}
        placeholder={isLoading ? 'SysLens répond…' : 'Écrivez votre message…'}
        autoComplete="off"
        disabled={isLoading}
        className="min-w-0 flex-1 border-0 bg-transparent text-[15px] text-slate-800 outline-none placeholder:text-slate-400 disabled:opacity-60"
      />
      <Button
        type="submit"
        size="icon"
        disabled={!value.trim() || isLoading}
        aria-label="Envoyer le message"
        className="size-[42px] rounded-[13px] bg-indigo-600 text-white hover:bg-indigo-700 disabled:bg-slate-100 disabled:text-slate-400"
      >
        <ArrowUp size={19} strokeWidth={2.2} />
      </Button>
    </form>
  )
}

export default ChatComposer
