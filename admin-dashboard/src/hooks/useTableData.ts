import { useState, useEffect } from 'react'
import { supabase } from '@/lib/supabase'

export function useTableData(tableName: string | null) {
  const [data, setData] = useState<any[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    if (!tableName) {
      setData([])
      return
    }

    async function fetchData(table: string) {
      setLoading(true)
      setError(null)

      try {
        const { data: tableData, error: fetchError } = await supabase
          .from(table)
          .select('*')
          .limit(100)

        if (fetchError) throw fetchError

        setData(tableData || [])
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to fetch data')
      } finally {
        setLoading(false)
      }
    }

    fetchData(tableName)
  }, [tableName])

  return { data, loading, error }
}
