import { useState, useEffect } from 'react'
import { supabase } from '@/lib/supabase'
import { CLARITY_TABLES } from '@/types/database'

export function useTableCounts() {
  const [counts, setCounts] = useState<Record<string, number>>({})
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function fetchCounts() {
      const countPromises = CLARITY_TABLES.map(async (table) => {
        const { count, error } = await supabase
          .from(table.name)
          .select('*', { count: 'exact', head: true })

        return { name: table.name, count: error ? 0 : (count || 0) }
      })

      const results = await Promise.all(countPromises)
      const countsMap = results.reduce((acc, { name, count }) => {
        acc[name] = count
        return acc
      }, {} as Record<string, number>)

      setCounts(countsMap)
      setLoading(false)
    }

    fetchCounts()
  }, [])

  return { counts, loading }
}
