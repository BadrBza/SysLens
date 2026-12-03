import { TextStreamChatTransport } from 'ai'

const apiUrl = `${import.meta.env.VITE_API_BASE_URL}/api/model`

export const modelChatTransport = new TextStreamChatTransport({
  api: apiUrl,
  prepareSendMessagesRequest: ({ messages }) => {
    const lastUserMessage = [...messages].reverse().find((message) => message.role === 'user')

    const message =
      lastUserMessage?.parts.map((part) => (part.type === 'text' ? part.text : '')).join('') ?? ''

    return { body: { message } }
  },
  fetch: async (input, init) => {
    const response = await globalThis.fetch(input, init)

    if (!response.ok) {
      return response
    }

    const result = (await response.json()) as { response: string }

    // The backend returns JSON; this transport expects plain text.
    return new Response(result.response, {
      status: response.status,
      headers: { 'Content-Type': 'text/plain; charset=utf-8' }
    })
  }
})
