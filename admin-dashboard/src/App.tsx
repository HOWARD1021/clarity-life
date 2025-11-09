import { useState } from 'react'
import { TableList } from '@/components/TableList'

function App() {
  const [selectedTable, setSelectedTable] = useState<string | null>(null)

  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">Clarity Life Admin Dashboard</h1>
        <div className="grid grid-cols-12 gap-6">
          <div className="col-span-4">
            <TableList
              selectedTable={selectedTable}
              onTableSelect={setSelectedTable}
            />
          </div>
          <div className="col-span-8">
            {selectedTable ? (
              <div className="text-lg">Selected: {selectedTable}</div>
            ) : (
              <div className="text-gray-500">Select a table to view data</div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
