import { useState } from 'react'
import Upload from './pages/Upload'
import Query from './pages/Query'

export default function App() {
  const [tab, setTab] = useState('upload')

  return (
    <div className="min-h-screen bg-gray-950">
      <header className="border-b border-gray-800 px-6 py-4 flex items-center gap-6">
        <h1 className="text-lg font-bold tracking-tight text-white">
          ⚡ AI Doc Intelligence
        </h1>
        <nav className="flex gap-1">
          {[
            { id: 'upload', label: '📥 Upload' },
            { id: 'query',  label: '🔍 Query'  },
          ].map(t => (
            <button
              key={t.id}
              onClick={() => setTab(t.id)}
              className={`px-4 py-1.5 rounded-lg text-sm font-medium transition-all
                ${tab === t.id
                  ? 'bg-indigo-600 text-white'
                  : 'text-gray-400 hover:text-white'}`}
            >
              {t.label}
            </button>
          ))}
        </nav>
      </header>

      <main className="max-w-2xl mx-auto px-6 py-10">
        {tab === 'upload'
          ? <Upload onSuccess={() => setTab('query')} />
          : <Query />}
      </main>
    </div>
  )
}
