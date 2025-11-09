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
