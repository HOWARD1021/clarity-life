import { useState, useEffect } from 'react'
import { TableList } from '@/components/TableList'
import { TableViewer } from '@/components/TableViewer'
import { supabase } from '@/lib/supabase'
import { Badge } from '@/components/ui/badge'

function App() {
  const [selectedTable, setSelectedTable] = useState<string | null>(null)
  const [connected, setConnected] = useState(false)

  useEffect(() => {
    supabase.from('config').select('count').then(({ error }) => {
      setConnected(!error)
    })
  }, [])

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white border-b shadow-sm">
        <div className="max-w-7xl mx-auto px-8 py-4">
          <div className="flex items-center justify-between">
            <h1 className="text-2xl font-bold">Clarity Life Admin Dashboard</h1>
            <Badge variant={connected ? "default" : "destructive"}>
              {connected ? '✓ Connected' : '✗ Disconnected'}
            </Badge>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto p-8">
        <div className="grid grid-cols-12 gap-6">
          <div className="col-span-4">
            <TableList
              selectedTable={selectedTable}
              onTableSelect={setSelectedTable}
            />
          </div>
          <div className="col-span-8">
            <TableViewer tableName={selectedTable} />
          </div>
        </div>
      </main>
    </div>
  )
}

export default App
