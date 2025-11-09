import { useState } from "react"
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Input } from "@/components/ui/input"
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table"
import { useTableData } from "@/hooks/useTableData"
import { CLARITY_TABLES } from "@/types/database"

interface TableViewerProps {
  tableName: string | null
}

export function TableViewer({ tableName }: TableViewerProps) {
  const { data, loading, error } = useTableData(tableName)
  const [searchTerm, setSearchTerm] = useState("")

  if (!tableName) {
    return (
      <Card>
        <CardContent className="p-12 text-center text-gray-500">
          👈 Select a table from the list to view data
        </CardContent>
      </Card>
    )
  }

  const tableInfo = CLARITY_TABLES.find(t => t.name === tableName)

  if (loading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <span>{tableInfo?.icon}</span>
            {tableInfo?.displayName}
          </CardTitle>
        </CardHeader>
        <CardContent>
          <p>Loading...</p>
        </CardContent>
      </Card>
    )
  }

  if (error) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <span>{tableInfo?.icon}</span>
            {tableInfo?.displayName}
          </CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-red-600">Error: {error}</p>
        </CardContent>
      </Card>
    )
  }

  if (data.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <span>{tableInfo?.icon}</span>
            {tableInfo?.displayName}
            <Badge>{data.length} rows</Badge>
          </CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-gray-500">No data in this table</p>
        </CardContent>
      </Card>
    )
  }

  const columns = Object.keys(data[0])

  // Filter data based on search term
  const filteredData = data.filter(row => {
    if (!searchTerm) return true

    return columns.some(col => {
      const value = formatCellValue(row[col]).toLowerCase()
      return value.includes(searchTerm.toLowerCase())
    })
  })

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center justify-between">
          <CardTitle className="flex items-center gap-2">
            <span>{tableInfo?.icon}</span>
            {tableInfo?.displayName}
            <Badge>{filteredData.length} / {data.length} rows</Badge>
          </CardTitle>
        </div>
        <div className="mt-4">
          <Input
            placeholder="Search in table..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="max-w-sm"
          />
        </div>
      </CardHeader>
      <CardContent>
        <div className="rounded-md border overflow-x-auto">
          <Table>
            <TableHeader>
              <TableRow>
                {columns.map((col) => (
                  <TableHead key={col} className="font-semibold">
                    {col}
                  </TableHead>
                ))}
              </TableRow>
            </TableHeader>
            <TableBody>
              {filteredData.length === 0 ? (
                <TableRow>
                  <TableCell colSpan={columns.length} className="text-center text-gray-500">
                    No results found
                  </TableCell>
                </TableRow>
              ) : (
                filteredData.map((row, idx) => (
                  <TableRow key={idx}>
                    {columns.map((col) => (
                      <TableCell key={col} className="max-w-xs truncate">
                        {formatCellValue(row[col])}
                      </TableCell>
                    ))}
                  </TableRow>
                ))
              )}
            </TableBody>
          </Table>
        </div>
      </CardContent>
    </Card>
  )
}

function formatCellValue(value: any): string {
  if (value === null || value === undefined) return '-'
  if (typeof value === 'boolean') return value ? '✓' : '✗'
  if (typeof value === 'object') return JSON.stringify(value)
  return String(value)
}
