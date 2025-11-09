#!/usr/bin/env python3
"""
清晰性人生 - 核心管理腳本 (Supabase 版本)
Clarity Life Manager - Core Management Script (Supabase Version)

基於認知覺醒的每日聚焦助手
"""

import os
from datetime import datetime, date, timedelta
from typing import List, Dict, Any, Optional
from supabase import create_client, Client
from dotenv import load_dotenv

# 載入 .env 檔案
load_dotenv()

# Supabase 設定（從環境變數讀取）
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_ANON_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError(
        "請設定 SUPABASE_URL 和 SUPABASE_ANON_KEY 環境變數\n"
        "可以在 .env 檔案中設定，或使用：\n"
        "  export SUPABASE_URL='your-url'\n"
        "  export SUPABASE_ANON_KEY='your-key'"
    )


class ClarityLifeManager:
    """清晰性人生管理器 (Supabase 版本)"""

    def __init__(self):
        """初始化 Supabase 連線"""
        self.supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """載入設定"""
        result = self.supabase.table('config').select('*').limit(1).execute()
        if result.data:
            return result.data[0]
        return {}

    def show_today(self) -> str:
        """顯示今天要做的事（包含任務和習慣）"""
        # 獲取今天的任務
        tasks_result = self.supabase.rpc('get_today_tasks').execute()
        tasks = tasks_result.data

        # 獲取今天的習慣
        habits_result = self.supabase.rpc('get_today_habits').execute()
        habits = habits_result.data

        if not tasks and not habits:
            return "🎉 今天沒有任務和習慣！享受你的自由時光吧！"

        output = ["\n📋 今天要做的事：\n"]

        # 顯示習慣（使用 A, B, C 編號）
        if habits:
            output.append("💪 習慣打卡：")
            for idx, habit in enumerate(habits):
                letter = chr(65 + idx)  # A, B, C...
                status_emoji = "✅" if habit['completed_today'] else "⬜"
                week_rate = f"{habit['week_completions']}/{habit['week_target']}"
                completion_pct = habit['completion_rate']

                output.append(f"{letter}. {status_emoji} {habit['title']}")

                context_parts = []
                if habit.get('goal_title'):
                    context_parts.append(f"🎯 {habit['goal_title']}")
                context_parts.append(f"本週 {week_rate} ({completion_pct:.0f}%)")

                output.append(f"   {' | '.join(context_parts)}")

            output.append("")

        # 顯示任務（使用 1, 2, 3 編號）
        if tasks:
            output.append("📝 今日任務：")
            for idx, task in enumerate(tasks, 1):
                tags_str = " ".join([f"#{tag}" for tag in task.get('tags', [])])

                # 顯示任務標題
                output.append(f"{idx}. ⬜ {task['title']}")

                # 顯示 project 和 goal
                context_parts = []
                if task.get('project_title'):
                    context_parts.append(f"📂 {task['project_title']}")
                if task.get('goal_title'):
                    context_parts.append(f"🎯 {task['goal_title']}")

                if context_parts:
                    output.append(f"   {' | '.join(context_parts)}")

                # 顯示 tags
                if tags_str:
                    output.append(f"   {tags_str}")

        total_count = len(tasks) + len([h for h in habits if not h['completed_today']])
        output.append(f"\n💡 聚焦在這 {total_count} 件事上，其他的都不重要。")

        return "\n".join(output)

    def complete_task(self, task_number: int, completion_note: Optional[str] = None) -> str:
        """完成第 N 個任務（可選擇性加完成筆記）"""
        # 獲取今天的任務列表
        result = self.supabase.rpc('get_today_tasks').execute()
        tasks = result.data

        if not tasks:
            return "❌ 今天沒有任務"

        if task_number < 1 or task_number > len(tasks):
            return f"❌ 任務編號錯誤，請輸入 1-{len(tasks)}"

        # 獲取要完成的任務
        task = tasks[task_number - 1]
        task_id = task['id']

        # 使用 Supabase function 完成任務
        result = self.supabase.rpc('complete_task', {'p_task_id': task_id}).execute()
        response = result.data

        if not response or not response.get('success'):
            return "❌ 完成任務失敗"

        # 如果有 completion_note，更新到資料庫
        if completion_note:
            self.supabase.table('tasks').update({
                'completion_note': completion_note
            }).eq('id', task_id).execute()

        # 計算剩餘任務數
        remaining = len(tasks) - 1

        # 高 EQ 回應
        output = [f"\n✅ 太棒了！『{task['title']}』已完成！"]

        if completion_note:
            output.append(f"💭 完成筆記：{completion_note}")

        output.append("")

        if remaining > 0:
            output.append(f"還有 {remaining} 件事要做，一步一步來，你可以的！😊")
        else:
            output.append("🎉 今天的任務全部完成！你真棒！")

        return "\n".join(output)

    def complete_habit_by_letter(self, letter: str, note: Optional[str] = None) -> str:
        """完成習慣打卡（使用字母編號 A, B, C...）"""
        # 獲取今天的習慣列表
        result = self.supabase.rpc('get_today_habits').execute()
        habits = result.data

        if not habits:
            return "❌ 今天沒有習慣"

        # 將字母轉為索引（A=0, B=1, C=2...）
        letter = letter.upper()
        idx = ord(letter) - 65

        if idx < 0 or idx >= len(habits):
            max_letter = chr(65 + len(habits) - 1)
            return f"❌ 習慣編號錯誤，請輸入 A-{max_letter}"

        # 獲取要完成的習慣
        habit = habits[idx]
        habit_id = habit['id']

        # 檢查是否已完成
        if habit['completed_today']:
            return f"⚠️  『{habit['title']}』今天已經打卡過了！"

        # 完成習慣
        complete_result = self.supabase.rpc('complete_habit', {
            'p_habit_id': habit_id,
            'p_note': note
        }).execute()

        response = complete_result.data

        if not response or not response.get('success'):
            message = response.get('message', '打卡失敗') if response else '打卡失敗'
            return f"❌ {message}"

        # 重新獲取更新後的數據以顯示本週進度
        updated_habits = self.supabase.rpc('get_today_habits').execute().data
        updated_habit = next((h for h in updated_habits if h['id'] == habit_id), None)

        output = [f"\n✅ 太棒了！『{habit['title']}』已打卡！"]

        if note:
            output.append(f"💭 {note}")

        if updated_habit:
            week_rate = f"{updated_habit['week_completions']}/{updated_habit['week_target']}"
            completion_pct = updated_habit['completion_rate']
            output.append(f"📊 本週進度：{week_rate} ({completion_pct:.0f}%)")

        output.append("\n繼續保持！💪")

        return "\n".join(output)

    def daily_review(self) -> str:
        """每日回顧"""
        # 獲取今天的任務
        today_str = date.today().isoformat()

        result = self.supabase.table('tasks') \
            .select('id, title, status, completed_at') \
            .eq('original_date', today_str) \
            .is_('deleted_at', 'null') \
            .execute()

        tasks = result.data

        if not tasks:
            return "今天沒有設定任務"

        # 統計完成情況
        total = len(tasks)
        completed = sum(1 for t in tasks if t['status'] == 'completed')
        completion_rate = completed / total if total > 0 else 0

        # 高 EQ 省思對話
        output = ["\n📊 今天的回顧\n"]
        output.append(f"完成：{completed}/{total} 件事 ({completion_rate:.0%})\n")

        if completion_rate == 1.0:
            output.append("🎉 太棒了！你完成了今天所有的任務！")
            output.append("繼續保持這個節奏，你會越來越好！")
        elif completion_rate >= 0.6:
            output.append("👍 做得不錯！你完成了大部分任務。")
            output.append("也許有些事沒那麼重要，不用太苛求自己。")
        else:
            output.append("💭 沒關係，不是每天都能完美。")
            output.append("也許這些未完成的事，對你來說不是那麼重要？")

        # 將未完成的任務移到角落
        uncompleted_tasks = [t for t in tasks if t['status'] != 'completed']

        if uncompleted_tasks:
            output.append(f"\n📦 將 {len(uncompleted_tasks)} 件未完成的事移到角落...")

            for task in uncompleted_tasks:
                self.supabase.rpc('move_task_to_corner', {'p_task_id': task['id']}).execute()

            output.append("（它們會在角落待著，如果 14 天後還沒做，就自動刪除）")

        return "\n".join(output)

    def show_corner(self) -> str:
        """查看角落的任務"""
        result = self.supabase.table('tasks') \
            .select('id, title, moved_to_corner_at, moved_to_corner_count') \
            .eq('status', 'corner') \
            .is_('deleted_at', 'null') \
            .order('moved_to_corner_at', desc=False) \
            .execute()

        tasks = result.data

        if not tasks:
            return "🎉 角落是空的！你沒有拖延的任務！"

        # 格式化輸出
        output = [f"\n🗄️  角落裡有 {len(tasks)} 件事：\n"]

        for idx, task in enumerate(tasks, 1):
            moved_at = datetime.fromisoformat(task['moved_to_corner_at'].replace('Z', '+00:00'))
            days_delayed = (datetime.now(moved_at.tzinfo) - moved_at).days

            output.append(f"{idx}. {task['title']}")
            output.append(f"   已拖延 {days_delayed} 天 (移到角落 {task['moved_to_corner_count']} 次)")

            if days_delayed >= 14:
                output.append(f"   ⚠️  即將被自動刪除")

        output.append("\n💡 認知覺醒：")
        output.append("這些任務拖了這麼久，也許它們對你來說不重要？")
        output.append("考慮刪除它們，讓自己聚焦在真正重要的事上。")

        return "\n".join(output)

    def check_effort_standard(self) -> str:
        """檢查努力標準達標情況"""
        # 獲取所有 active 的 goals
        goals_result = self.supabase.table('goals') \
            .select('*') \
            .eq('active', True) \
            .execute()

        goals = goals_result.data

        if not goals:
            return "沒有設定長期目標"

        # 獲取本週的 effort tracking
        today = date.today()
        week_start = today - timedelta(days=today.weekday())

        tracking_result = self.supabase.table('effort_tracking') \
            .select('*') \
            .gte('date', week_start.isoformat()) \
            .execute()

        tracking_data = {t['goal_id']: t for t in tracking_result.data}

        # 格式化輸出
        output = ["\n📊 努力標準檢查\n"]

        for goal in goals:
            goal_id = goal['id']
            title = goal['title']
            es_desc = goal.get('effort_standard_description', '無設定')

            output.append(f"目標：{title}")
            output.append(f"標準：{es_desc}")

            if goal_id in tracking_data:
                tracking = tracking_data[goal_id]
                achieved = tracking['achieved']

                if achieved:
                    output.append("✅ 本週已達標！繼續保持！")
                else:
                    output.append(f"📈 進度：{tracking['actual']}/{tracking['target']}")
                    output.append("加油，你可以的！")
            else:
                output.append("⚠️  本週尚未記錄")

            output.append("")

        return "\n".join(output)

    def add_task(self, title: str, project_id: Optional[str] = None, tags: Optional[List[str]] = None) -> str:
        """新增今天的任務"""
        # 獲取今天已有的任務數量
        today_str = date.today().isoformat()

        result = self.supabase.table('tasks') \
            .select('id', count='exact') \
            .eq('status', 'today') \
            .eq('original_date', today_str) \
            .is_('deleted_at', 'null') \
            .execute()

        current_count = result.count or 0
        daily_limit = self.config.get('daily_task_limit', 5)

        if current_count >= daily_limit:
            return f"❌ 今天的任務已達上限 ({daily_limit} 件)。\n記住：聚焦才是關鍵，不要貪多。"

        # 建立新任務
        new_task = {
            'title': title,
            'status': 'today',
            'original_date': today_str,
            'display_order': current_count + 1
        }

        if project_id:
            new_task['project_id'] = project_id

        task_result = self.supabase.table('tasks').insert(new_task).execute()
        task_id = task_result.data[0]['id']

        # 新增 tags
        if tags:
            for tag_name in tags:
                # 獲取或建立 tag
                tag_result = self.supabase.table('tags') \
                    .select('id') \
                    .ilike('name', tag_name) \
                    .execute()

                if tag_result.data:
                    tag_id = tag_result.data[0]['id']
                else:
                    new_tag = self.supabase.table('tags').insert({'name': tag_name}).execute()
                    tag_id = new_tag.data[0]['id']

                # 建立關聯
                self.supabase.table('task_tags').insert({
                    'task_id': task_id,
                    'tag_id': tag_id
                }).execute()

        return f"✅ 任務已新增：{title}"

    def show_habits(self) -> str:
        """顯示今天的習慣列表（含本週達成率）"""
        result = self.supabase.rpc('get_today_habits').execute()
        habits = result.data

        if not habits:
            return "沒有設定習慣"

        output = ["\n💪 今天的習慣打卡：\n"]

        for habit in habits:
            status_emoji = "✅" if habit['completed_today'] else "⬜"
            week_rate = f"{habit['week_completions']}/{habit['week_target']}"
            completion_pct = habit['completion_rate']

            output.append(f"{status_emoji} {habit['title']}")

            if habit.get('goal_title'):
                output.append(f"   🎯 {habit['goal_title']}")

            output.append(f"   本週：{week_rate} ({completion_pct:.0f}%)")

            if habit.get('description'):
                output.append(f"   📝 {habit['description']}")

            output.append("")

        return "\n".join(output)

    def complete_habit(self, habit_id: str, note: Optional[str] = None) -> str:
        """完成習慣打卡"""
        result = self.supabase.rpc('complete_habit', {
            'p_habit_id': habit_id,
            'p_note': note
        }).execute()

        response = result.data

        if not response or not response.get('success'):
            message = response.get('message', '打卡失敗') if response else '打卡失敗'
            return f"❌ {message}"

        return f"✅ 『{response['habit_title']}』已打卡！"

    def weekly_summary(self) -> str:
        """本週總結"""
        result = self.supabase.rpc('get_weekly_summary').execute()
        summary_data = result.data

        if not summary_data:
            return "本週還沒有完成任何任務"

        output = ["\n📊 本週總結\n"]
        output.append("=" * 50)

        for goal_summary in summary_data:
            goal_title = goal_summary['goal_title'] or "未分類"
            completed_count = goal_summary['completed_count']
            tasks = goal_summary['tasks_detail']

            output.append(f"\n🎯 {goal_title} ({completed_count} 個任務)")
            output.append("-" * 50)

            for task in tasks:
                date_str = task['date']
                title = task['title']
                project = task.get('project', '未分類')

                output.append(f"\n📅 {date_str}")
                output.append(f"   ✅ {title}")
                output.append(f"   📂 {project}")

                if task.get('description'):
                    output.append(f"   📝 說明：{task['description']}")

                if task.get('completion_note'):
                    output.append(f"   💭 完成筆記：{task['completion_note']}")

        output.append("\n" + "=" * 50)

        # 加上習慣統計
        habits_result = self.supabase.rpc('get_today_habits').execute()
        habits = habits_result.data

        if habits:
            output.append("\n💪 本週習慣達成率：\n")
            for habit in habits:
                week_rate = f"{habit['week_completions']}/{habit['week_target']}"
                completion_pct = habit['completion_rate']
                output.append(f"   {habit['title']}: {week_rate} ({completion_pct:.0f}%)")

        return "\n".join(output)

    def add_task_note(self, task_id: str, content: str, note_type: str = 'progress') -> str:
        """新增任務筆記"""
        self.supabase.table('task_notes').insert({
            'task_id': task_id,
            'content': content,
            'note_type': note_type
        }).execute()

        return f"✅ 筆記已新增"

    def daily_reset(self) -> str:
        """每日自動重置（由 GitHub Actions 在午夜觸發）"""
        # 1. 先執行每日回顧，將未完成的任務移到角落
        review_result = self.daily_review()

        # 2. 清理超過 14 天的角落任務
        cleanup_result = self.supabase.rpc('cleanup_old_corner_tasks').execute()

        # 3. 記錄執行時間
        now = datetime.now().isoformat()

        output = [f"\n🌙 每日重置完成 ({now})\n"]
        output.append(review_result)
        output.append("\n🗑️  已清理超過 14 天的角落任務")

        return "\n".join(output)


def main():
    """測試用主程式"""
    import sys

    manager = ClarityLifeManager()

    # 支援命令列參數
    if len(sys.argv) > 1:
        command = sys.argv[1]

        if command == "--daily-reset":
            print(manager.daily_reset())
            return
        elif command == "--show-today":
            print(manager.show_today())
            return
        elif command == "--daily-review":
            print(manager.daily_review())
            return
        else:
            print(f"未知指令：{command}")
            print("可用指令：--daily-reset, --show-today, --daily-review")
            return

    # 預設顯示今天的任務
    print("=" * 60)
    print("清晰性人生管理器 (Supabase 版本)")
    print("=" * 60)
    print(manager.show_today())


if __name__ == "__main__":
    main()
