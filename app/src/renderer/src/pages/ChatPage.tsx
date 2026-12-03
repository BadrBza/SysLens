import { useEffect, useRef } from 'react'

import ChatComposer from '@/features/chat/ChatComposer'
import ChatHeader from '@/features/chat/ChatHeader'
import ChatMessage from '@/features/chat/ChatMessage'
import { useModelChat } from '@/features/chat/useModelChat'

function ChatPage() {
  const {
    messages,
    input,
    setInput,
    sendMessage,
    isLoading,
    error
  } = useModelChat()

  const messagesEndRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth', block: 'end' })
  }, [messages])

  return (
    <main className="flex h-dvh min-h-0 w-full flex-col bg-slate-50 text-slate-800">
      <ChatHeader />
      <section
        aria-label="Conversation"
        className="mx-auto flex min-h-0 w-full max-w-3xl flex-1 flex-col px-4 py-6 max-sm:py-4"
      >
        <div
          className="min-h-0 flex-1 overflow-y-auto px-1 py-4"
          aria-live="polite"
        >
          <div className="flex flex-col gap-3.5">
            {messages.map((message) => {
              if (message.role !== 'user' && message.role !== 'assistant') {
                return null
              }

              const text = message.parts
                .map((part) => (part.type === 'text' ? part.text : ''))
                .join('')

              if (!text) {
                return null
              }

              return (
                <ChatMessage key={message.id} role={message.role}>
                  {text}
                </ChatMessage>
              )
            })}

            <div ref={messagesEndRef} />
          </div>
        </div>

        {error && (
          <p className="pb-3 text-sm text-red-600" role="alert">
            Impossible d’obtenir une réponse : {error.message}
          </p>
        )}

        <ChatComposer
          value={input}
          onChange={setInput}
          onSend={sendMessage}
          isLoading={isLoading}
        />
      </section>
    </main>
  )
}

export default ChatPage
