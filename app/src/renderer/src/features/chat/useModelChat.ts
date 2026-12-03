import { useState } from 'react'
import { useChat } from '@ai-sdk/react'

import { modelChatTransport } from '@/features/chat/modelChatTransport'

export function useModelChat() {
  const [input, setInput] = useState('')
  const { messages, sendMessage: sendChatMessage, status, error } = useChat({
    transport: modelChatTransport
  })

  const isLoading = status === 'submitted' || status === 'streaming'

  function sendMessage() {
    const text = input.trim()

    if (!text || isLoading) return

    void sendChatMessage({ text })
    setInput('')
  }

  return { messages, input, setInput, sendMessage, isLoading, error }
}
