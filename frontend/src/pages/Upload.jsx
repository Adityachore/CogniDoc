import { useState, useRef } from 'react'
import axios from 'axios'

export default function Upload({ onSuccess }) {
  const [file, setFile] = useState(null)
  const [status, setStatus] = useState('idle') // idle | uploading | done | error
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const inputRef = useRef()

  const handleUpload = async () => {
    if (!file) return
    setStatus('uploading')
    setError('')
    const form = new FormData()
    form.append('file', file)
    try {
      const { data } = await axios.post('/ingest/', form)
      setResult(data)
      setStatus('done')
      setTimeout(onSuccess, 1800)
    } catch (e) {
      setStatus('error')
      setError(e.response?.data?.detail || 'Upload failed. Check your API keys in .env')
    }
  }

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-white mb-1">Upload a Document</h2>
        <p className="text-gray-400 text-sm">PDF, Word (.docx), or Image (JPG / PNG)</p>
      </div>

      <div
        onClick={() => inputRef.current.click()}
        className="border-2 border-dashed border-gray-700 hover:border-indigo-500
          rounded-xl p-12 text-center cursor-pointer transition-colors"
      >
        <div className="text-5xl mb-3">{file ? '📄' : '☁️'}</div>
        <p className="text-gray-300 font-medium text-sm">
          {file ? file.name : 'Click to choose a file'}
        </p>
        {file && (
          <p className="text-gray-500 text-xs mt-1">{(file.size / 1024).toFixed(1)} KB</p>
        )}
        <input
          ref={inputRef}
          type="file"
          accept=".pdf,.docx,image/jpeg,image/png"
          className="hidden"
          onChange={e => { setFile(e.target.files[0]); setStatus('idle') }}
        />
      </div>

      <button
        onClick={handleUpload}
        disabled={!file || status === 'uploading'}
        className="w-full py-3 bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40
          rounded-xl font-semibold text-white transition-all text-sm"
      >
        {status === 'uploading' ? '⏳ Extracting, simplifying & indexing…' : 'Upload & Process'}
      </button>

      {status === 'uploading' && (
        <div className="text-xs text-gray-500 text-center animate-pulse">
          Running text extraction → LLM simplification → Pinecone indexing…
        </div>
      )}

      {status === 'done' && result && (
        <div className="bg-green-900/30 border border-green-700 rounded-xl p-4 text-sm text-green-300">
          ✅ <strong>{result.filename}</strong> ready — <strong>{result.chunks}</strong> chunks indexed.
          Switching to Query…
        </div>
      )}

      {status === 'error' && (
        <div className="bg-red-900/30 border border-red-700 rounded-xl p-4 text-sm text-red-300">
          ❌ {error}
        </div>
      )}
    </div>
  )
}
