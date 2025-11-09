import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { CLARITY_TABLES } from "@/types/database"
import { useTableCounts } from "@/hooks/useTableCounts"

interface TableListProps {
  onTableSelect: (tableName: string) => void
  selectedTable: string | null
}

export function TableList({ onTableSelect, selectedTable }: TableListProps) {
  const { counts, loading } = useTableCounts()

  return (
    <Card>
      <CardHeader>
        <CardTitle>Database Tables</CardTitle>
      </CardHeader>
      <CardContent className="space-y-2">
        {CLARITY_TABLES.map((table) => (
          <button
            key={table.name}
            onClick={() => onTableSelect(table.name)}
            className={`w-full text-left p-3 rounded-lg border transition-colors ${
              selectedTable === table.name
                ? 'bg-blue-50 border-blue-300'
                : 'hover:bg-gray-50 border-gray-200'
            }`}
          >
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <span className="text-xl">{table.icon}</span>
                <div>
                  <div className="font-medium">{table.displayName}</div>
                  <div className="text-xs text-gray-500">{table.name}</div>
                </div>
              </div>
              <Badge variant="secondary">
                {loading ? '...' : counts[table.name] || 0}
              </Badge>
            </div>
          </button>
        ))}
      </CardContent>
    </Card>
  )
}
