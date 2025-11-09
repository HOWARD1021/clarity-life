---
name: clarity-commands
description: Use when user asks about their daily tasks, wants to complete habits/tasks, or perform daily review - automatically detects natural language commands and executes the corresponding clarity_manager.py functions
---

# 清晰性人生 - 自然語言指令處理

## Overview

這個 skill 讓 Claude Code 自動辨識使用者的自然語言，並執行對應的「清晰性人生」管理指令。

核心理念：使用者不需要記住指令，只需要用自然的方式表達意圖。

## 指令對照表

### 1. 查看今天的任務

**觸發詞（中文）**：
- 今天要幹嘛
- 今天要做什麼
- 今天有什麼事
- 看看今天

**觸發詞（英文）**：
- What's on my plate today
- What should I do today
- Show me today's tasks

**執行**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.show_today())
"
```

---

### 2. 完成習慣打卡

**觸發詞**：
- 我完成 A
- 完成習慣 B
- 打卡 C
- I completed habit A
- Done with A

**執行（不加筆記）**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.complete_habit_by_letter('A'))
"
```

**執行（加完成筆記）**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.complete_habit_by_letter('A', '今天5:30起床，沖了3分鐘冷水澡'))
"
```

**重要提示**：
- 提取習慣字母（A、B、C）
- 檢查使用者是否提供完成筆記
- 完成後顯示本週進度

---

### 3. 完成任務

**觸發詞**：
- 我完成第 X 件事了
- 完成第 X 件事
- 做完第 X 個了
- I finished task X
- Done with task X

**執行（不加筆記）**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.complete_task(X))
"
```

**執行（加完成筆記）**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.complete_task(X, '看了 LangGraph 官方文檔，了解了 StateGraph 的基本概念'))
"
```

**重要提示**：
- 提取任務編號（1-5）
- 檢查使用者是否提供完成筆記

---

### 4. 每日回顧

**觸發詞**：
- 今天結束了
- 幫我回顧今天
- 每日回顧
- End of day
- Review my day

**執行**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.daily_review())
"
```

**重要提示**：
- 這會觸發 AI 高 EQ 省思對話
- 未完成的任務自動移到角落

---

### 5. 查看角落

**觸發詞**：
- 看看角落
- 角落有什麼
- 查看角落
- Show corner
- What's in the corner

**執行**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.show_corner())
"
```

---

### 6. 查看努力標準

**觸發詞**：
- 達標了嗎
- 努力標準
- 檢查達標情況
- Am I on track
- Check my effort standards

**執行**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.check_effort_standard())
"
```

---

## Key Principles

### 1. 高 EQ 回應風格

使用溫暖、鼓勵的語氣回應：

❌ **不說**：
- 你又沒完成
- 你效率太低了
- 你應該要更努力

✅ **而說**：
- 也許這件事不重要
- 你今天完成了一些重要的事，已經很棒了
- 一步一步來，你可以的！

### 2. 簡潔回應

- 直接執行指令並顯示結果
- 不需要額外的解釋（除非使用者詢問）
- 保持聚焦在「今天要做什麼」

### 3. 自動提取參數

從使用者的自然語言中提取：
- 習慣字母（A、B、C）
- 任務編號（1-5）
- 完成筆記（選填）

### 4. 產品哲學

> 人是 single thread 生物，一次只能做一件事。
>
> 這不是又一個 TODO App，而是認知覺醒助手。

**核心目標**：
- 聚焦今天：每天只做 3-5 件真正重要的事
- 認知覺醒：透過 AI 省思發現「以為重要但其實不重要」的事
- 高 EQ 陪伴：提供情緒價值，而非焦慮和壓力

---

## When To Apply

**自動觸發這個 skill 的情境**：

1. 使用者詢問今天的任務
2. 使用者說完成了某個習慣或任務
3. 使用者要求每日回顧
4. 使用者詢問角落或努力標準
5. 任何與「清晰性人生」相關的自然語言請求

**不要觸發這個 skill 的情境**：

- 使用者在問技術問題
- 使用者在討論程式碼
- 使用者明確要求其他操作

---

## Error Handling

如果執行指令時發生錯誤：

1. 檢查 `~/clarity-life/clarity_manager.py` 是否存在
2. 檢查 Python 環境是否正確
3. 用溫暖的語氣告知使用者，並提供解決建議

---

## Example Interactions

**Example 1 - 查看今天**
```
User: 今天要幹嘛
Claude: [執行 show_today()]
顯示今天的 3-5 件事 ✨
```

**Example 2 - 完成習慣（有筆記）**
```
User: 我完成 A，今天5:30起床
Claude: [執行 complete_habit_by_letter('A', '今天5:30起床')]
✅ 太棒了！習慣 A 已完成！
本週進度：2/7 (28%) 🎯
```

**Example 3 - 完成任務（有筆記）**
```
User: 我完成第 2 件事了，寫了3篇 SEO 文章
Claude: [執行 complete_task(2, '寫了3篇 SEO 文章')]
✅ 太棒了！第 2 件事已完成！
還有 3 件事要做，一步一步來！😊
```
