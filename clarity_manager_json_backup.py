#!/usr/bin/env python3
"""
清晰性人生 - 核心管理腳本
Clarity Life Manager - Core Management Script

基於認知覺醒的每日聚焦助手
"""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Any

# 資料目錄
DATA_DIR = Path.home() / "clarity-life"

# 檔案路徑
CONFIG_FILE = DATA_DIR / "config.json"
GOALS_FILE = DATA_DIR / "goals.json"
PROJECTS_FILE = DATA_DIR / "projects.json"
DAILY_FILE = DATA_DIR / "daily.json"
CORNER_FILE = DATA_DIR / "corner.json"
HISTORY_FILE = DATA_DIR / "history.json"


class ClarityLifeManager:
    """清晰性人生管理器"""

    def __init__(self):
        self.config = self._load_json(CONFIG_FILE)
        self.goals = self._load_json(GOALS_FILE)
        self.projects = self._load_json(PROJECTS_FILE)
        self.daily = self._load_json(DAILY_FILE)
        self.corner = self._load_json(CORNER_FILE)
        self.history = self._load_json(HISTORY_FILE)

    def _load_json(self, file_path: Path) -> Dict[str, Any]:
        """載入 JSON 檔案"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def _save_json(self, file_path: Path, data: Dict[str, Any]):
        """儲存 JSON 檔案"""
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def _get_project_name(self, project_id: str) -> str:
        """取得專案名稱"""
        for project in self.projects.get('projects', []):
            if project['id'] == project_id:
                return project['title']
        return "未知專案"

    def _get_tags_str(self, tags: List[str]) -> str:
        """格式化標籤字串"""
        return " ".join([f"#{tag}" for tag in tags])

    def show_today(self) -> str:
        """顯示今天的任務清單"""
        user_name = self.config.get('user_name', 'Howard')
        today = datetime.now().strftime('%Y-%m-%d')
        weekday = ['星期一', '星期二', '星期三', '星期四', '星期五', '星期六', '星期日'][datetime.now().weekday()]

        tasks = self.daily.get('tasks', [])
        total_tasks = len(tasks)
        completed_tasks = sum(1 for task in tasks if task.get('completed', False))
        corner_count = len(self.corner.get('tasks', []))

        # 開頭
        output = []
        output.append("=" * 50)
        output.append(f"📅 今天是 {today} {weekday}")
        output.append("=" * 50)
        output.append("")

        if not tasks:
            output.append("今天還沒有任務。要不要規劃一下今天要做什麼？")
        else:
            output.append(f"今天要做的 {total_tasks} 件事：")
            output.append("")

            for idx, task in enumerate(tasks, 1):
                status = "✅" if task.get('completed', False) else "[ ]"
                title = task.get('title', '未命名任務')
                tags = self._get_tags_str(task.get('tags', []))
                project_name = self._get_project_name(task.get('project_id', ''))

                output.append(f"{status} {idx}. {title}")
                output.append(f"       {tags} | 專案：{project_name}")
                output.append("")

        output.append("=" * 50)
        output.append(f"💡 你還有 {corner_count} 件事在角落，要不要看看？")
        output.append("=" * 50)

        return "\n".join(output)

    def complete_task(self, task_index: int) -> str:
        """完成任務"""
        tasks = self.daily.get('tasks', [])

        if task_index < 1 or task_index > len(tasks):
            return f"❌ 任務編號 {task_index} 不存在。請檢查任務清單。"

        task = tasks[task_index - 1]

        if task.get('completed', False):
            return f"這件事你已經完成了哦：{task['title']} ✅"

        # 標記為已完成
        task['completed'] = True
        task['completed_at'] = datetime.now().isoformat()

        # 儲存
        self._save_json(DAILY_FILE, self.daily)

        # 生成鼓勵訊息
        title = task.get('title', '未命名任務')
        remaining = sum(1 for t in tasks if not t.get('completed', False))

        messages = [
            f"✅ 太棒了！『{title}』已完成！",
            "",
        ]

        if remaining == 0:
            messages.append("🎉 恭喜！今天的所有任務都完成了！你真的太厲害了！")
        elif remaining == 1:
            messages.append(f"還有 {remaining} 件事要做，就快完成了！繼續加油！💪")
        else:
            messages.append(f"還有 {remaining} 件事要做，一步一步來，你可以的！😊")

        return "\n".join(messages)

    def add_task(self, title: str, project_id: str, tags: Optional[List[str]] = None) -> str:
        """新增任務到今天"""
        tasks = self.daily.get('tasks', [])
        max_tasks = self.config.get('daily_task_limit', 5)

        if len(tasks) >= max_tasks:
            return f"❌ 今天已經有 {len(tasks)} 件事了，已達到每日上限（{max_tasks} 件）。\n\n記得，我們要聚焦在真正重要的事情上。要不要先完成今天的任務，或者把不重要的移到角落？"

        # 生成新任務 ID
        task_id = f"task_{datetime.now().strftime('%Y%m%d%H%M%S')}"

        new_task = {
            "id": task_id,
            "project_id": project_id,
            "title": title,
            "tags": tags or [],
            "completed": False,
            "created_at": datetime.now().isoformat(),
            "completed_at": None
        }

        tasks.append(new_task)
        self.daily['tasks'] = tasks
        self._save_json(DAILY_FILE, self.daily)

        project_name = self._get_project_name(project_id)
        tags_str = self._get_tags_str(tags or [])

        return f"✅ 已新增任務：{title}\n   {tags_str} | 專案：{project_name}\n\n現在今天有 {len(tasks)} 件事要做了！"

    def show_corner(self) -> str:
        """顯示角落中的任務"""
        corner_tasks = self.corner.get('tasks', [])

        if not corner_tasks:
            output = []
            output.append("=" * 50)
            output.append("🗂️ 角落")
            output.append("=" * 50)
            output.append("")
            output.append("角落是空的！所有任務都處理好了 🎉")
            output.append("")
            output.append("=" * 50)
            return "\n".join(output)

        # 按拖延天數分組
        delay_3 = [t for t in corner_tasks if t['days_delayed'] <= 3]
        delay_7 = [t for t in corner_tasks if 3 < t['days_delayed'] <= 7]
        delay_14 = [t for t in corner_tasks if 7 < t['days_delayed'] < 14]
        delay_14_plus = [t for t in corner_tasks if t['days_delayed'] >= 14]

        output = []
        output.append("=" * 50)
        output.append(f"🗂️ 角落（{len(corner_tasks)} 件未完成的事）")
        output.append("=" * 50)
        output.append("")

        if delay_3:
            output.append("拖延 1-3 天：")
            for task in delay_3:
                title = task['title']
                tags = self._get_tags_str(task.get('tags', []))
                days = task['days_delayed']
                output.append(f"  • {title} {tags}")
                output.append(f"    已拖延 {days} 天")
            output.append("")

        if delay_7:
            output.append("⚠️ 拖延 4-7 天：")
            for task in delay_7:
                title = task['title']
                tags = self._get_tags_str(task.get('tags', []))
                days = task['days_delayed']
                output.append(f"  • {title} {tags}")
                output.append(f"    已拖延 {days} 天 - 這件事真的重要嗎？")
            output.append("")

        if delay_14:
            output.append("⚠️ 拖延 8-13 天：")
            for task in delay_14:
                title = task['title']
                tags = self._get_tags_str(task.get('tags', []))
                days = task['days_delayed']
                output.append(f"  • {title} {tags}")
                output.append(f"    已拖延 {days} 天 - 也許它不重要？")
            output.append("")

        if delay_14_plus:
            output.append("❌ 拖延 14 天以上（建議刪除）：")
            for task in delay_14_plus:
                title = task['title']
                tags = self._get_tags_str(task.get('tags', []))
                days = task['days_delayed']
                output.append(f"  • {title} {tags}")
                output.append(f"    已拖延 {days} 天 - 建議刪除或重新評估目標")
            output.append("")

        output.append("=" * 50)
        output.append("💬 要討論一下哪些事真的重要嗎？")
        output.append("=" * 50)

        return "\n".join(output)

    def check_effort_standard(self) -> str:
        """檢查努力標準達標情況"""
        output = []
        output.append("=" * 50)
        output.append("📊 努力標準追蹤")
        output.append("=" * 50)
        output.append("")

        # 取得本週歷史記錄（簡化版：只看最近7天）
        history_records = self.history.get('daily_records', [])
        recent_7_days = history_records[-7:] if len(history_records) >= 7 else history_records

        for goal in self.goals.get('goals', []):
            if not goal.get('active', True):
                continue

            goal_id = goal['id']
            goal_title = goal['title']
            effort = goal.get('effort_standard', {})
            standard_desc = effort.get('description', '')
            target = effort.get('target', 0)
            unit = effort.get('unit', '')
            standard_type = effort.get('type', 'daily')

            output.append(f"🎯 目標：{goal_title}")
            output.append(f"   標準：{standard_desc}")

            if standard_type == 'daily':
                # 每日標準：看最近7天的達標情況
                achieved_days = 0
                total_days = len(recent_7_days)

                for record in recent_7_days:
                    effort_data = record.get('effort_standards', {}).get(goal_id, {})
                    if effort_data.get('achieved', False):
                        achieved_days += 1

                if total_days > 0:
                    rate = (achieved_days / total_days) * 100
                    output.append(f"   本週達標：{achieved_days}/{total_days} 天 ({rate:.0f}%)")

                    if rate >= 80:
                        output.append(f"   💪 太棒了！繼續保持！")
                    elif rate >= 50:
                        output.append(f"   😊 不錯哦，還可以更好！")
                    else:
                        output.append(f"   🤔 這個標準會不會太高了？要不要調整一下？")
                else:
                    output.append(f"   還沒有記錄")

            elif standard_type == 'weekly':
                # 每週標準：看本週進度
                if recent_7_days:
                    latest_record = recent_7_days[-1]
                    effort_data = latest_record.get('effort_standards', {}).get(goal_id, {})
                    actual = effort_data.get('actual', 0)
                    achieved = effort_data.get('achieved', False)

                    output.append(f"   本週進度：{actual}/{target} {unit}")
                    if achieved:
                        output.append(f"   ✅ 已達標！")
                    else:
                        remaining = target - actual
                        output.append(f"   還差 {remaining} {unit}，繼續加油！")
                else:
                    output.append(f"   還沒有記錄")

            output.append("")

        output.append("=" * 50)
        return "\n".join(output)

    def daily_review(self) -> str:
        """每日回顧與省思"""
        user_name = self.config.get('user_name', 'Howard')
        tasks = self.daily.get('tasks', [])
        total_tasks = len(tasks)
        completed_tasks = [t for t in tasks if t.get('completed', False)]
        incomplete_tasks = [t for t in tasks if not t.get('completed', False)]
        completion_rate = len(completed_tasks) / total_tasks if total_tasks > 0 else 0

        output = []
        output.append("=" * 50)
        output.append(f"🌙 {user_name}，今天辛苦了！來回顧一下今天的進度吧")
        output.append("=" * 50)
        output.append("")

        # 顯示完成情況
        output.append(f"📊 今天你完成了 {len(completed_tasks)}/{total_tasks} 件事，完成率 {completion_rate*100:.0f}%")
        output.append("")

        if completed_tasks:
            output.append("✅ 已完成：")
            for task in completed_tasks:
                title = task['title']
                tags = self._get_tags_str(task.get('tags', []))
                output.append(f"  • {title} {tags}")
            output.append("")

        if incomplete_tasks:
            output.append("❌ 未完成（已移到角落）：")
            for task in incomplete_tasks:
                title = task['title']
                tags = self._get_tags_str(task.get('tags', []))
                output.append(f"  • {title} {tags}")
            output.append("")

        # AI 省思
        output.append("=" * 50)
        output.append("💭 AI 省思")
        output.append("=" * 50)
        output.append("")

        if completion_rate >= 0.8:
            output.append("🎉 太棒了！你今天的完成率超過 80%，你真的很努力！")
            output.append("這種狀態保持下去，你一定能達成目標！💪")
        elif completion_rate >= 0.6:
            output.append("😊 不錯哦！你今天完成了大部分的任務。")
            output.append("雖然還有一些沒完成，但已經很棒了！")
        elif completion_rate >= 0.4:
            output.append("🤔 今天完成了一半左右的任務。")
            output.append("要不要想想看，是什麼原因讓你沒完成其他任務？")
        else:
            output.append("😔 今天完成的任務不多。沒關係，這不代表你不夠努力。")
            output.append("也許是任務太多了，或者這些任務對你來說不是那麼重要？")

        output.append("")

        # 分析未完成任務
        if incomplete_tasks:
            # 檢查是否有重複未完成的任務
            corner_tasks = self.corner.get('tasks', [])
            repeated_tasks = []

            for task in incomplete_tasks:
                task_title = task['title']
                # 檢查角落中是否有類似的任務
                for corner_task in corner_tasks:
                    if corner_task.get('moved_count', 0) >= 2:
                        repeated_tasks.append(corner_task)

            if repeated_tasks:
                output.append("⚠️ 我注意到有些任務已經被拖延好幾次了：")
                for task in repeated_tasks[:3]:  # 只顯示前3個
                    title = task['title']
                    count = task.get('moved_count', 0)
                    output.append(f"  • {title}（已拖延 {count} 次）")
                output.append("")
                output.append("這些任務對你來說真的重要嗎？")
                output.append("要不要討論一下，看看是要：")
                output.append("  1. 調整任務（把它拆小一點）")
                output.append("  2. 降低優先級（也許現在不是做這件事的時候）")
                output.append("  3. 刪除任務（承認它其實不重要）")
                output.append("")

        # 移動未完成任務到角落
        if incomplete_tasks:
            output.append("=" * 50)
            output.append("正在將未完成的任務移到角落...")
            output.append("=" * 50)
            output.append("")

            self._move_to_corner(incomplete_tasks)

        output.append("=" * 50)
        output.append("明天你想做什麼呢？好好休息，明天繼續加油！😊")
        output.append("=" * 50)

        # 儲存今天的記錄到歷史
        self._save_daily_history(completion_rate)

        return "\n".join(output)

    def _move_to_corner(self, tasks: List[Dict[str, Any]]):
        """將任務移到角落"""
        corner_tasks = self.corner.get('tasks', [])
        today = datetime.now().strftime('%Y-%m-%d')

        for task in tasks:
            # 檢查角落中是否已經有這個任務（根據 title 判斷）
            existing_task = None
            for corner_task in corner_tasks:
                if corner_task['title'] == task['title']:
                    existing_task = corner_task
                    break

            if existing_task:
                # 更新拖延天數和次數
                existing_task['days_delayed'] += 1
                existing_task['moved_count'] += 1
            else:
                # 新增到角落
                corner_task = {
                    "id": task['id'],
                    "project_id": task.get('project_id', ''),
                    "title": task['title'],
                    "tags": task.get('tags', []),
                    "original_date": task.get('created_at', today),
                    "moved_to_corner_at": datetime.now().isoformat(),
                    "days_delayed": 1,
                    "moved_count": 1
                }
                corner_tasks.append(corner_task)

        self.corner['tasks'] = corner_tasks
        self._save_json(CORNER_FILE, self.corner)

        # 清空今天的任務列表（已完成的任務保留在歷史中）
        self.daily['tasks'] = []
        self.daily['date'] = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        self._save_json(DAILY_FILE, self.daily)

    def _save_daily_history(self, completion_rate: float):
        """儲存今天的記錄到歷史"""
        today = datetime.now().strftime('%Y-%m-%d')
        tasks = self.daily.get('tasks', [])
        total_tasks = len(tasks)
        completed_tasks = sum(1 for t in tasks if t.get('completed', False))

        # TODO: 實作努力標準的實際數值計算（目前使用假資料）
        effort_standards = {}
        for goal in self.goals.get('goals', []):
            goal_id = goal['id']
            effort_standards[goal_id] = {
                "target": goal.get('effort_standard', {}).get('target', 0),
                "actual": 0,  # 需要實際計算
                "achieved": False
            }

        record = {
            "date": today,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "completion_rate": completion_rate,
            "effort_standards": effort_standards
        }

        history_records = self.history.get('daily_records', [])
        history_records.append(record)
        self.history['daily_records'] = history_records
        self._save_json(HISTORY_FILE, self.history)


def main():
    """主程式"""
    manager = ClarityLifeManager()

    # 測試功能
    print("=== 清晰性人生 Demo ===\n")

    print("1. 查看今天的任務：")
    print(manager.show_today())
    print("\n")

    print("2. 完成第 1 件事：")
    print(manager.complete_task(1))
    print("\n")

    print("3. 查看角落：")
    print(manager.show_corner())


if __name__ == "__main__":
    main()
