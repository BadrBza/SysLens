type ChatMessageProps = {
  role: 'user' | 'assistant'
  children: string
}

function ChatMessage({ role, children }: ChatMessageProps) {
  const isUser = role === 'user'

  return (
    <article
      className={`max-w-[82%] whitespace-pre-wrap break-words rounded-2xl px-4 py-3 text-sm leading-relaxed ${
        isUser
          ? 'self-end rounded-br-[5px] bg-indigo-600 text-white'
          : 'self-start rounded-bl-[5px] border border-slate-200 bg-white text-slate-600'
      }`}
    >
      {children}
    </article>
  )
}

export default ChatMessage
