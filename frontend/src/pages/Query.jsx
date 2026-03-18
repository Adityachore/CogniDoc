import { useState } from 'react'
import axios from 'axios'

export default function Query() {
  const [question, setQuestion] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [feedbackSent, setFeedbackSent] = useState(false)

  const ask = async () => {
    if (!question.trim() || loading) return
    setLoading(true)
    setResult(null)
    setFeedbackSent(false)
    try {
      const { data } = await axios.post('/query/', { question })
      setResult(data)
    } catch {
      setResult({ answer: '❌ Query failed. Make sure a document is uploaded first.', sources: [] })
    }
    setLoading(false)
  }

  const sendFeedback = async (rating) => {
    if (!result?.query_id) { setFeedbackSent(true); return }
    try {
      await axios.post('/feedback/', { query_id: result.query_id, rating })
    } catch {}
    setFeedbackSent(true)
  }

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-white mb-1">Ask Your Document</h2>
        <p className="text-gray-400 text-sm">Answers are grounded in your uploaded files via RAG</p>
      </div>

      <div className="flex gap-2">
        <input
          value={question}
          onChange={e => setQuestion(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && ask()}
          placeholder="What is this document about?"
          className="flex-1 bg-gray-900 border border-gray-700 rounded-xl px-4 py-3
            text-white placeholder-gray-500 focus:outline-none focus:border-indigo-500 text-sm"
        />
        <button
          onClick={ask}
          disabled={loading || !question.trim()}
          className="px-5 py-3 bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40
            rounded-xl font-semibold text-white transition-all text-sm"
        >
          {loading ? '⏳' : 'Ask'}
        </button>
      </div>

      {result && (
        <div className="space-y-4">
          {/* Answer */}
          <div className="bg-gray-900 border border-gray-700 rounded-xl p-5">
            <p className="text-xs text-gray-500 mb-2 font-mono uppercase tracking-wider">Answer</p>
            <p className="text-gray-100 leading-relaxed text-sm whitespace-pre-wrap">{result.answer}</p>
          </div>

          {/* Sources */}
          {result.sources?.length > 0 && (
            <details className="bg-gray-900 border border-gray-800 rounded-xl p-4">
              <summary className="text-xs text-gray-500 cursor-pointer font-mono uppercase tracking-wider select-none">
                {result.sources.length} source chunks used
              </summary>
              <div className="mt-3 space-y-2">
                {result.sources.map((s, i) => (
                  <div key={i} className="text-xs text-gray-400 bg-gray-800 rounded-lg p-3 leading-relaxed">
                    <span className="text-indigo-400 font-mono mr-2">[{i + 1}]</span>
                    <span className="text-gray-500 mr-2">{(s.score * 100).toFixed(0)}% match</span>
                    {s.text}
                  </div>
                ))}
              </div>
            </details>
          )}

          {/* Feedback */}
          {!feedbackSent ? (
            <div className="flex items-center gap-3">
              <span className="text-xs text-gray-500">Was this helpful?</span>
              <button
                onClick={() => sendFeedback(1)}
                className="px-3 py-1.5 bg-gray-800 hover:bg-gray-700 rounded-lg text-sm transition-all"
              >👍</button>
              <button
                onClick={() => sendFeedback(-1)}
                className="px-3 py-1.5 bg-gray-800 hover:bg-gray-700 rounded-lg text-sm transition-all"
              >👎</button>
            </div>
          ) : (
            <p className="text-xs text-gray-500">✅ Feedback logged — thanks!</p>
          )}
        </div>
      )}
    </div>
  )
}
