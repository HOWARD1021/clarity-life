#!/usr/bin/env python3
"""
Clarity Life - 資料遷移腳本
將 JSON 檔案的資料遷移到 Supabase
"""

import json
import os
from datetime import datetime
from supabase import create_client, Client

# Supabase 設定（需要從環境變數取得）
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_ANON_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("❌ 錯誤：請設定 SUPABASE_URL 和 SUPABASE_ANON_KEY 環境變數")
    print("\n範例：")
    print("export SUPABASE_URL='https://your-project.supabase.co'")
    print("export SUPABASE_ANON_KEY='your-anon-key'")
    exit(1)

# 初始化 Supabase client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# JSON 檔案路徑
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GOALS_FILE = os.path.join(BASE_DIR, "goals.json")
PROJECTS_FILE = os.path.join(BASE_DIR, "projects.json")
DAILY_FILE = os.path.join(BASE_DIR, "daily.json")
CORNER_FILE = os.path.join(BASE_DIR, "corner.json")
HISTORY_FILE = os.path.join(BASE_DIR, "history.json")


def load_json(file_path):
    """讀取 JSON 檔案"""
    if not os.path.exists(file_path):
        print(f"⚠️  警告：檔案不存在 {file_path}")
        return None

    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def get_or_create_tag(tag_name):
    """獲取或建立 tag，返回 tag_id"""
    # 嘗試查找現有 tag（不區分大小寫）
    result = supabase.table('tags').select('id').ilike('name', tag_name).execute()

    if result.data:
        return result.data[0]['id']

    # 建立新 tag
    result = supabase.table('tags').insert({'name': tag_name}).execute()
    return result.data[0]['id']


def migrate_goals():
    """遷移 goals"""
    print("\n📋 遷移 Goals...")

    data = load_json(GOALS_FILE)
    if not data or 'goals' not in data:
        print("⚠️  沒有 goals 資料可遷移")
        return {}

    goal_id_map = {}  # 舊 ID -> 新 ID 的映射

    for goal in data['goals']:
        # 準備插入資料
        goal_data = {
            'title': goal['title'],
            'description': goal.get('description'),
            'active': goal.get('active', True),
            'created_at': goal.get('created_at')
        }

        # 處理 effort_standard
        if 'effort_standard' in goal:
            es = goal['effort_standard']
            goal_data['effort_standard_description'] = es.get('description')
            goal_data['effort_standard_type'] = es.get('type')
            goal_data['effort_standard_target'] = es.get('target')
            goal_data['effort_standard_unit'] = es.get('unit')

        # 插入 goal
        result = supabase.table('goals').insert(goal_data).execute()
        new_id = result.data[0]['id']
        goal_id_map[goal['id']] = new_id

        print(f"  ✅ {goal['title']} (ID: {goal['id']} -> {new_id})")

    return goal_id_map


def migrate_projects(goal_id_map):
    """遷移 projects"""
    print("\n📂 遷移 Projects...")

    data = load_json(PROJECTS_FILE)
    if not data or 'projects' not in data:
        print("⚠️  沒有 projects 資料可遷移")
        return {}

    project_id_map = {}  # 舊 ID -> 新 ID 的映射

    for project in data['projects']:
        # 準備插入資料
        project_data = {
            'title': project['title'],
            'description': project.get('description'),
            'active': project.get('active', True),
            'created_at': project.get('created_at')
        }

        # 映射 goal_id
        if 'goal_id' in project and project['goal_id'] in goal_id_map:
            project_data['goal_id'] = goal_id_map[project['goal_id']]

        # 插入 project
        result = supabase.table('projects').insert(project_data).execute()
        new_id = result.data[0]['id']
        project_id_map[project['id']] = new_id

        # 處理 tags
        if 'tags' in project:
            for tag_name in project['tags']:
                tag_id = get_or_create_tag(tag_name)
                supabase.table('project_tags').insert({
                    'project_id': new_id,
                    'tag_id': tag_id
                }).execute()

        print(f"  ✅ {project['title']} (ID: {project['id']} -> {new_id})")

    return project_id_map


def migrate_tasks(project_id_map, status='today', source_file=None):
    """遷移 tasks（可用於 daily.json 和 corner.json）"""
    if source_file == DAILY_FILE:
        print("\n✅ 遷移 Daily Tasks...")
        data = load_json(DAILY_FILE)
        tasks_key = 'tasks'
    elif source_file == CORNER_FILE:
        print("\n🗄️  遷移 Corner Tasks...")
        data = load_json(CORNER_FILE)
        tasks_key = 'tasks'
        status = 'corner'
    else:
        print("⚠️  未指定來源檔案")
        return {}

    if not data or tasks_key not in data:
        print(f"⚠️  沒有 {tasks_key} 資料可遷移")
        return {}

    task_id_map = {}

    for idx, task in enumerate(data[tasks_key], 1):
        # 準備插入資料
        original_date = task.get('original_date') or data.get('date') or datetime.now().date().isoformat()

        task_data = {
            'title': task['title'],
            'status': task.get('status') if 'completed' in task and task['completed'] else status,
            'display_order': idx,
            'original_date': original_date,
            # 如果沒有 created_at，使用 original_date
            'created_at': task.get('created_at') or original_date
        }

        # 映射 project_id
        if 'project_id' in task and task['project_id'] in project_id_map:
            task_data['project_id'] = project_id_map[task['project_id']]

        # 處理完成狀態
        if task.get('completed'):
            task_data['status'] = 'completed'
            task_data['completed_at'] = task.get('completed_at')

        # 處理角落任務的特殊欄位
        if status == 'corner':
            task_data['moved_to_corner_at'] = task.get('moved_to_corner_at')
            task_data['moved_to_corner_count'] = task.get('moved_count', 1)

        # 插入 task
        result = supabase.table('tasks').insert(task_data).execute()
        new_id = result.data[0]['id']
        task_id_map[task['id']] = new_id

        # 處理 tags
        if 'tags' in task:
            for tag_name in task['tags']:
                tag_id = get_or_create_tag(tag_name)
                supabase.table('task_tags').insert({
                    'task_id': new_id,
                    'tag_id': tag_id
                }).execute()

        status_emoji = "✅" if task.get('completed') else ("🗄️" if status == 'corner' else "📌")
        print(f"  {status_emoji} {task['title']} (ID: {task['id']} -> {new_id})")

    return task_id_map


def migrate_effort_tracking(goal_id_map):
    """遷移 effort tracking 資料"""
    print("\n📊 遷移 Effort Tracking...")

    data = load_json(HISTORY_FILE)
    if not data or 'daily_records' not in data:
        print("⚠️  沒有 history 資料可遷移")
        return

    for record in data['daily_records']:
        date = record['date']

        # 處理每個 goal 的 effort standard
        if 'effort_standards' in record:
            for old_goal_id, effort in record['effort_standards'].items():
                # 映射 goal_id
                if old_goal_id not in goal_id_map:
                    print(f"  ⚠️  找不到 goal_id: {old_goal_id}")
                    continue

                new_goal_id = goal_id_map[old_goal_id]

                # 插入 effort tracking
                tracking_data = {
                    'goal_id': new_goal_id,
                    'date': date,
                    'target': effort['target'],
                    'actual': effort['actual'],
                    'achieved': effort['achieved'],
                    'note': effort.get('note')
                }

                supabase.table('effort_tracking').insert(tracking_data).execute()

        print(f"  ✅ {date}")


def refresh_materialized_view():
    """刷新 materialized view"""
    print("\n🔄 刷新 Daily Summaries...")
    supabase.rpc('refresh_daily_summaries').execute()
    print("  ✅ 完成")


def main():
    """主遷移流程"""
    print("=" * 60)
    print("🚀 Clarity Life - 資料遷移開始")
    print("=" * 60)

    try:
        # 1. 遷移 Goals
        goal_id_map = migrate_goals()

        # 2. 遷移 Projects
        project_id_map = migrate_projects(goal_id_map)

        # 3. 遷移 Daily Tasks
        daily_task_map = migrate_tasks(project_id_map, 'today', DAILY_FILE)

        # 4. 遷移 Corner Tasks
        corner_task_map = migrate_tasks(project_id_map, 'corner', CORNER_FILE)

        # 5. 遷移 Effort Tracking
        migrate_effort_tracking(goal_id_map)

        # 6. 刷新 Materialized View
        refresh_materialized_view()

        print("\n" + "=" * 60)
        print("✨ 遷移完成！")
        print("=" * 60)

        print(f"\n📊 統計：")
        print(f"  - Goals: {len(goal_id_map)}")
        print(f"  - Projects: {len(project_id_map)}")
        print(f"  - Daily Tasks: {len(daily_task_map)}")
        print(f"  - Corner Tasks: {len(corner_task_map)}")

        print("\n💡 提示：")
        print("  - 原始 JSON 檔案已保留，可以作為備份")
        print("  - 請測試 clarity_manager.py 的所有功能")
        print("  - 確認資料正確後，可以刪除或封存 JSON 檔案")

    except Exception as e:
        print(f"\n❌ 遷移失敗：{e}")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    main()
