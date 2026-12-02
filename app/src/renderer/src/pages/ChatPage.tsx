import { useState } from 'react'
import type { SubmitEvent } from 'react'
import ChatComposer from '@/components/Chat/ChatComposer'
import ChatHeader from '@/components/Chat/ChatHeader'
import ChatMessage from '@/components/Chat/ChatMessage'

type Message = {
  id: number
  text: string
  role: 'user' | 'assistant'
}

function ChatPage() {
  const [prompt, setPrompt] = useState('')
  const [messages, setMessages] = useState<Message[]>([])

  function handleSubmit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault()
    const text = prompt.trim()
    if (!text) return

    const id = Date.now()
    setMessages((current) => [
      ...current,
      { id, text, role: 'user' },
      {
        id: id + 1,
        text: 'Cette interface est prête, mais l’API de conversation n’est pas encore disponible.',
        role: 'assistant'
      }
    ])
    setPrompt('')
  }

  return (
    <main className="flex h-dvh min-h-0 w-full flex-col bg-slate-50 text-slate-800">
      <ChatHeader />
      <section
        aria-label="Conversation"
        className="mx-auto flex min-h-0 w-full max-w-3xl flex-1 flex-col justify-end px-4 py-6 max-sm:py-4"
      >
        {messages.length > 0 && (
          <div className="flex flex-col gap-3.5 overflow-y-auto px-1 py-4" aria-live="polite">
            {messages.map((message) => (
              <ChatMessage key={message.id} role={message.role}>
                {message.text}
              </ChatMessage>
            ))}
          </div>
        )}

        <ChatComposer value={prompt} onChange={setPrompt} onSubmit={handleSubmit} />
      </section>
    </main>
  )
}

export default ChatPage
