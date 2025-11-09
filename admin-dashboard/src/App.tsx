import { useEffect, useState } from 'react'
import { supabase } from '@/lib/supabase'
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"

function App() {
  const [connected, setConnected] = useState(false)

  useEffect(() => {
    supabase.from('config').select('count').then(({ error }) => {
      setConnected(!error)
    })
  }, [])

  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <Card className="max-w-md">
        <CardHeader>
          <CardTitle>Clarity Life Admin</CardTitle>
        </CardHeader>
        <CardContent>
          <p>Connection: {connected ? '✅ Connected' : '❌ Not Connected'}</p>
        </CardContent>
      </Card>
    </div>
  )
}

export default App
