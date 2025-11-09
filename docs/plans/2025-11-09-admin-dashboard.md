# Admin Dashboard Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a read-only admin dashboard using React + Vite + Shadcn UI to view all Supabase tables

**Architecture:** Single-page React application with Vite build tool, using Shadcn UI components for the interface. Direct connection to Supabase using the JS client library. Table list view with drill-down to individual table data views.

**Tech Stack:** React 18, Vite 5, Shadcn UI, TailwindCSS, Supabase JS Client, TypeScript

---

## Task 1: Initialize Vite + React + TypeScript Project

**Files:**
- Create: `admin-dashboard/` (new directory)
- Create: `admin-dashboard/package.json`
- Create: `admin-dashboard/vite.config.ts`
- Create: `admin-dashboard/tsconfig.json`

**Step 1: Create new Vite project**

```bash
cd /Users/howard/clarity-life
npm create vite@latest admin-dashboard -- --template react-ts
cd admin-dashboard
npm install
```

Expected output: "Scaffolding project in /Users/howard/clarity-life/admin-dashboard..."

**Step 2: Verify project runs**

```bash
npm run dev
```

Expected: Dev server starts at http://localhost:5173

**Step 3: Stop dev server and commit**

```bash
# Press Ctrl+C to stop server
git add .
git commit -m "feat: initialize vite react typescript project"
```

---

## Task 2: Install and Configure TailwindCSS

**Files:**
- Modify: `admin-dashboard/package.json`
- Create: `admin-dashboard/tailwind.config.js`
- Create: `admin-dashboard/postcss.config.js`
- Modify: `admin-dashboard/src/index.css`

**Step 1: Install TailwindCSS dependencies**

```bash
cd /Users/howard/clarity-life/admin-dashboard
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

Expected: Creates `tailwind.config.js` and `postcss.config.js`

**Step 2: Configure Tailwind content paths**

Edit `admin-dashboard/tailwind.config.js`:

```javascript
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

**Step 3: Add Tailwind directives to CSS**

Edit `admin-dashboard/src/index.css`:

```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

**Step 4: Verify Tailwind works**

Edit `admin-dashboard/src/App.tsx`:

```tsx
function App() {
  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <h1 className="text-3xl font-bold text-blue-600">Clarity Life Admin</h1>
    </div>
  )
}

export default App
```

Run: `npm run dev`
Expected: Blue heading on gray background

**Step 5: Commit**

```bash
git add .
git commit -m "feat: configure tailwindcss"
```

---

## Task 3: Install and Initialize Shadcn UI

**Files:**
- Modify: `admin-dashboard/package.json`
- Create: `admin-dashboard/components.json`
- Modify: `admin-dashboard/tsconfig.json`
- Modify: `admin-dashboard/vite.config.ts`

**Step 1: Install Shadcn UI dependencies**

```bash
cd /Users/howard/clarity-life/admin-dashboard
npm install class-variance-authority clsx tailwind-merge
npm install lucide-react
```

**Step 2: Initialize Shadcn UI**

```bash
npx shadcn-ui@latest init
```

When prompted, select:
- TypeScript: Yes
- Style: Default
- Base color: Slate
- CSS variables: Yes
- React Server Components: No
- Write configuration: Yes

Expected: Creates `components.json` and updates config files

**Step 3: Install required Shadcn components**

```bash
npx shadcn-ui@latest add button
npx shadcn-ui@latest add card
npx shadcn-ui@latest add table
npx shadcn-ui@latest add badge
```

Expected: Creates `admin-dashboard/src/components/ui/` directory with components

**Step 4: Verify Shadcn components work**

Edit `admin-dashboard/src/App.tsx`:

```tsx
import { Button } from "@/components/ui/button"
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"

function App() {
  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <Card className="max-w-md">
        <CardHeader>
          <CardTitle>Clarity Life Admin</CardTitle>
        </CardHeader>
        <CardContent>
          <Button>Test Button</Button>
        </CardContent>
      </Card>
    </div>
  )
}

export default App
```

Run: `npm run dev`
Expected: Card with button renders correctly

**Step 5: Commit**

```bash
git add .
git commit -m "feat: initialize shadcn ui components"
```

---

## Task 4: Install and Configure Supabase Client

**Files:**
- Modify: `admin-dashboard/package.json`
- Create: `admin-dashboard/.env.local`
- Create: `admin-dashboard/src/lib/supabase.ts`
- Modify: `admin-dashboard/.gitignore`

**Step 1: Install Supabase JS client**

```bash
cd /Users/howard/clarity-life/admin-dashboard
npm install @supabase/supabase-js
```

**Step 2: Create environment variables file**

Create `admin-dashboard/.env.local`:

```bash
VITE_SUPABASE_URL=https://wraykmxzkmyczxgkkhtr.supabase.co
VITE_SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6IndyYXlrbXh6a215Y3p4Z2traHRyIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjI2NTg0OTYsImV4cCI6MjA3ODIzNDQ5Nn0.CtF2V_ycIOj8PQ7oT0eSzoQbjjan1Dtdg1g1BuIGZK0
```

**Step 3: Update .gitignore to exclude env file**

Edit `admin-dashboard/.gitignore`, add:

```
.env.local
.env
```

**Step 4: Create Supabase client instance**

Create `admin-dashboard/src/lib/supabase.ts`:

```typescript
import { createClient } from '@supabase/supabase-js'

const supabaseUrl = import.meta.env.VITE_SUPABASE_URL
const supabaseAnonKey = import.meta.env.VITE_SUPABASE_ANON_KEY

if (!supabaseUrl || !supabaseAnonKey) {
  throw new Error('Missing Supabase environment variables')
}

export const supabase = createClient(supabaseUrl, supabaseAnonKey)
```

**Step 5: Test Supabase connection**

Edit `admin-dashboard/src/App.tsx`:

```tsx
import { useEffect, useState } from 'react'
import { supabase } from '@/lib/supabase'
import { Button } from "@/components/ui/button"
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
```

Run: `npm run dev`
Expected: Shows "✅ Connected"

**Step 6: Commit**

```bash
git add .
git commit -m "feat: configure supabase client connection"
```

---

## Task 5: Create Table List View Component

**Files:**
- Create: `admin-dashboard/src/components/TableList.tsx`
- Create: `admin-dashboard/src/types/database.ts`
- Modify: `admin-dashboard/src/App.tsx`

**Step 1: Define database types**

Create `admin-dashboard/src/types/database.ts`:

```typescript
export interface TableInfo {
  name: string
  displayName: string
  icon: string
  rowCount?: number
}

export const CLARITY_TABLES: TableInfo[] = [
  { name: 'config', displayName: 'Configuration', icon: '⚙️' },
  { name: 'goals', displayName: 'Goals', icon: '🎯' },
  { name: 'projects', displayName: 'Projects', icon: '📁' },
  { name: 'tasks', displayName: 'Tasks', icon: '✅' },
  { name: 'habits', displayName: 'Habits', icon: '🔄' },
  { name: 'habit_completions', displayName: 'Habit Completions', icon: '✓' },
  { name: 'effort_tracking', displayName: 'Effort Tracking', icon: '📊' },
  { name: 'tags', displayName: 'Tags', icon: '🏷️' },
  { name: 'task_tags', displayName: 'Task Tags', icon: '🔗' },
  { name: 'project_tags', displayName: 'Project Tags', icon: '🔗' },
  { name: 'task_milestones', displayName: 'Task Milestones', icon: '🚩' },
  { name: 'task_notes', displayName: 'Task Notes', icon: '📝' },
]
```

**Step 2: Create TableList component**

Create `admin-dashboard/src/components/TableList.tsx`:

```tsx
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { CLARITY_TABLES, TableInfo } from "@/types/database"

interface TableListProps {
  onTableSelect: (tableName: string) => void
  selectedTable: string | null
}

export function TableList({ onTableSelect, selectedTable }: TableListProps) {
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
                <span className="font-medium">{table.displayName}</span>
              </div>
              <Badge variant="secondary">{table.name}</Badge>
            </div>
          </button>
        ))}
      </CardContent>
    </Card>
  )
}
```

**Step 3: Update App.tsx to use TableList**

Edit `admin-dashboard/src/App.tsx`:

```tsx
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
```

Run: `npm run dev`
Expected: Shows table list on left, can click to select

**Step 4: Commit**

```bash
git add .
git commit -m "feat: create table list view component"
```

---

## Task 6: Create Table Data Viewer Component

**Files:**
- Create: `admin-dashboard/src/components/TableViewer.tsx`
- Create: `admin-dashboard/src/hooks/useTableData.ts`
- Modify: `admin-dashboard/src/App.tsx`

**Step 1: Create custom hook for fetching table data**

Create `admin-dashboard/src/hooks/useTableData.ts`:

```typescript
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

    async function fetchData() {
      setLoading(true)
      setError(null)

      try {
        const { data: tableData, error: fetchError } = await supabase
          .from(tableName)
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

    fetchData()
  }, [tableName])

  return { data, loading, error }
}
```

**Step 2: Create TableViewer component**

Create `admin-dashboard/src/components/TableViewer.tsx`:

```tsx
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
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
              {data.map((row, idx) => (
                <TableRow key={idx}>
                  {columns.map((col) => (
                    <TableCell key={col} className="max-w-xs truncate">
                      {formatCellValue(row[col])}
                    </TableCell>
                  ))}
                </TableRow>
              ))}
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
```

**Step 3: Update App.tsx to use TableViewer**

Edit `admin-dashboard/src/App.tsx`:

```tsx
import { useState } from 'react'
import { TableList } from '@/components/TableList'
import { TableViewer } from '@/components/TableViewer'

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
            <TableViewer tableName={selectedTable} />
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
```

Run: `npm run dev`
Expected: Can click table and see data in table format

**Step 4: Commit**

```bash
git add .
git commit -m "feat: create table data viewer component"
```

---

## Task 7: Add Row Count to Table List

**Files:**
- Modify: `admin-dashboard/src/components/TableList.tsx`
- Create: `admin-dashboard/src/hooks/useTableCounts.ts`

**Step 1: Create hook to fetch row counts**

Create `admin-dashboard/src/hooks/useTableCounts.ts`:

```typescript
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
```

**Step 2: Update TableList to show counts**

Edit `admin-dashboard/src/components/TableList.tsx`:

```tsx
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
```

Run: `npm run dev`
Expected: Table list shows row counts next to each table

**Step 3: Commit**

```bash
git add .
git commit -m "feat: add row counts to table list"
```

---

## Task 8: Add Search and Filter to Table Viewer

**Files:**
- Modify: `admin-dashboard/src/components/TableViewer.tsx`
- Install: `admin-dashboard/package.json` (add input component)

**Step 1: Install input component**

```bash
cd /Users/howard/clarity-life/admin-dashboard
npx shadcn-ui@latest add input
```

**Step 2: Add search functionality to TableViewer**

Edit `admin-dashboard/src/components/TableViewer.tsx`:

```tsx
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
```

Run: `npm run dev`
Expected: Can search/filter table data

**Step 3: Commit**

```bash
git add .
git commit -m "feat: add search and filter to table viewer"
```

---

## Task 9: Create README and Documentation

**Files:**
- Create: `admin-dashboard/README.md`
- Modify: `admin-dashboard/.env.example`

**Step 1: Create example env file**

Create `admin-dashboard/.env.example`:

```
VITE_SUPABASE_URL=your-supabase-url
VITE_SUPABASE_ANON_KEY=your-supabase-anon-key
```

**Step 2: Create README**

Create `admin-dashboard/README.md`:

```markdown
# Clarity Life Admin Dashboard

A read-only admin dashboard for viewing Supabase database tables.

## Tech Stack

- **React 18** - UI library
- **Vite 5** - Build tool
- **TypeScript** - Type safety
- **Shadcn UI** - Component library
- **TailwindCSS** - Styling
- **Supabase** - Database

## Features

- 📊 View all database tables
- 🔍 Search and filter table data
- 📱 Responsive design
- 🎨 Beautiful UI with Shadcn components
- 👀 Read-only mode (no editing)

## Setup

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Configure environment variables:**
   ```bash
   cp .env.example .env.local
   ```

   Edit `.env.local` and add your Supabase credentials:
   ```
   VITE_SUPABASE_URL=https://your-project.supabase.co
   VITE_SUPABASE_ANON_KEY=your-anon-key
   ```

3. **Run development server:**
   ```bash
   npm run dev
   ```

4. **Open browser:**
   Navigate to http://localhost:5173

## Available Tables

- ⚙️ Configuration
- 🎯 Goals
- 📁 Projects
- ✅ Tasks
- 🔄 Habits
- ✓ Habit Completions
- 📊 Effort Tracking
- 🏷️ Tags
- 🔗 Task Tags
- 🔗 Project Tags
- 🚩 Task Milestones
- 📝 Task Notes

## Security

⚠️ **Important:** This dashboard uses the Supabase anonymous key and is intended for **local development only**. Do not deploy to production without proper authentication.

## Building for Production

```bash
npm run build
npm run preview
```

## License

Private - Part of Clarity Life project
```

**Step 3: Commit**

```bash
git add .
git commit -m "docs: add README and env example"
```

---

## Task 10: Final Testing and Polish

**Files:**
- Modify: `admin-dashboard/src/App.tsx`
- Test all features

**Step 1: Add header with connection status**

Edit `admin-dashboard/src/App.tsx`:

```tsx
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
```

**Step 2: Test all features**

Run: `npm run dev`

Manual testing checklist:
- [ ] Dashboard loads without errors
- [ ] Connection status shows "✓ Connected"
- [ ] All 12 tables appear in the list
- [ ] Row counts display correctly
- [ ] Clicking a table shows its data
- [ ] Search functionality works
- [ ] Responsive layout works on mobile (resize browser)
- [ ] No console errors

**Step 3: Build for production**

```bash
npm run build
```

Expected: Build completes successfully in `dist/` folder

**Step 4: Test production build**

```bash
npm run preview
```

Expected: Production build runs correctly

**Step 5: Final commit**

```bash
git add .
git commit -m "feat: add connection status and final polish"
```

---

## Success Criteria

✅ Admin dashboard runs locally on http://localhost:5173
✅ All 12 Supabase tables visible in left sidebar
✅ Row counts display for each table
✅ Clicking table loads and displays data
✅ Search/filter functionality works
✅ No editing capabilities (read-only)
✅ Responsive design works on mobile
✅ Environment variables properly configured
✅ README documentation complete

---

## Next Steps (Future Enhancements)

After completing this plan, consider:

1. **Add authentication** - Protect with Supabase Auth
2. **Add CRUD operations** - Enable editing (Task 2)
3. **Add data visualization** - Charts for effort tracking
4. **Deploy to Vercel** - Make accessible from anywhere
5. **Add export functionality** - Download tables as CSV/JSON

---

## Troubleshooting

**"Module not found" errors:**
- Run `npm install` again
- Check `tsconfig.json` has correct path aliases

**Supabase connection fails:**
- Verify `.env.local` has correct credentials
- Check VITE_ prefix on environment variables
- Restart dev server after changing .env

**Shadcn components not found:**
- Run `npx shadcn-ui@latest add [component-name]`
- Check `components.json` exists
