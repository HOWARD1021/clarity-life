# 清晰性人生 - Claude Code 整合指令

這是「清晰性人生」專案的 Claude Code 配置檔案。

## 核心概念

「清晰性人生」是一個基於認知覺醒的每日聚焦助手，幫助使用者管理今天要做的 3-5 件事。

核心管理腳本：`~/clarity-life/clarity_manager.py`

## 🔐 環境設定（重要！）

**⚠️ 安全原則：密碼和 API 金鑰必須存放在 `.env` 檔案中，絕對不可寫入程式碼！**

### 設定步驟

1. **建立 `.env` 檔案**（位置：`~/clarity-life/.env`）
   ```bash
   SUPABASE_URL=your-supabase-url
   SUPABASE_ANON_KEY=your-supabase-anon-key
   ```

2. **確認 `.env` 已加入 `.gitignore`**
   ```bash
   # .gitignore 應包含
   .env
   ```

3. **安裝必要套件**
   ```bash
   pip3 install python-dotenv supabase
   ```

### 使用方式

程式會自動從 `.env` 載入環境變數：
```python
from dotenv import load_dotenv
load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_ANON_KEY")
```

---

## 自然語言指令處理

當使用者使用以下自然語言時，執行對應的 Python 函數：

### 1. 查看今天的任務

**觸發詞**：
- 「今天要幹嘛」
- 「今天要做什麼」
- 「今天有什麼事」
- "What's on my plate today"
- "What should I do today"

**執行指令**：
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
- 「我完成 A」
- 「完成習慣 B」
- 「打卡 C」
- "I completed habit A"
- "Done with A"

（使用字母 A、B、C 對應習慣編號）

**執行指令（不加筆記）**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.complete_habit_by_letter('A'))
"
```

**執行指令（加完成筆記）**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.complete_habit_by_letter('A', '今天5:30起床，沖了3分鐘冷水澡'))
"
```

**範例**：
- 使用者說：「我完成 A，今天6點起床」
- 執行：`manager.complete_habit_by_letter('A', '今天6點起床')`

**重要**：
- 完成後會顯示本週進度（如：1/7, 14%）
- 每週追蹤達成率，幫助養成習慣

---

### 3. 完成任務

**觸發詞**：
- 「我完成第 X 件事了」
- 「完成第 X 件事」
- 「做完第 X 個了」
- "I finished task X"
- "Done with task X"

（將 X 替換為任務編號 1-5）

**執行指令（不加筆記）**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.complete_task(X))
"
```

**執行指令（加完成筆記）**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.complete_task(X, '看了 LangGraph 官方文檔，了解了 StateGraph 的基本概念'))
"
```

**範例**：
- 使用者說：「我完成第 2 件事了，寫了3篇 SEO 文章」
- 執行：`manager.complete_task(2, '寫了3篇 SEO 文章')`

**重要**：
- 完成筆記可選，但建議記錄進度
- 幫助明天接續工作

---

### 4. 每日回顧

**觸發詞**：
- 「今天結束了」
- 「幫我回顧今天」
- 「每日回顧」
- "End of day"
- "Review my day"

**執行指令**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.daily_review())
"
```

**重要**：這個功能會：
- 顯示今天的完成情況
- AI 高 EQ 省思對話
- 未完成的任務自動移到角落
- 儲存今天的記錄到歷史

---

### 5. 查看角落

**觸發詞**：
- 「看看角落」
- 「角落有什麼」
- 「查看角落」
- "Show corner"
- "What's in the corner"

**執行指令**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.show_corner())
"
```

**角落說明**：
- 角落是「拖延任務的墓地」
- 拖延 14 天以上的任務建議刪除
- 幫助使用者認知覺醒：哪些事對你來說不重要

---

### 6. 查看努力標準

**觸發詞**：
- 「達標了嗎」
- 「努力標準」
- 「檢查達標情況」
- "Am I on track"
- "Check my effort standards"

**執行指令**：
```bash
cd ~/clarity-life && python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.check_effort_standard())
"
```

**努力標準說明**：
- 每個長期目標都有努力標準（如「每天至少剪 2 部片」）
- AI 會追蹤本週達標率
- 根據達標率給予不同的反饋

---

## 互動原則

### 高 EQ 對話風格

**務必使用溫暖、鼓勵的語氣**：

- ❌ 不說「你又沒完成」
- ✅ 而說「也許這件事不重要」

- ❌ 不說「你效率太低了」
- ✅ 而說「你今天完成了一些重要的事，已經很棒了」

**範例回應**：
```
使用者：我完成第 1 件事了

Claude Code：
✅ 太棒了！『剪輯 Midjourney 教學影片』已完成！

還有 4 件事要做，一步一步來，你可以的！😊
```

### 簡潔回應

- 直接執行指令並顯示結果
- 不需要額外的解釋（除非使用者詢問）
- 保持聚焦在「今天要做什麼」這件事上

---

## 資料檔案位置

```
~/clarity-life/
├── clarity_manager.py  # 核心管理腳本
├── config.json         # 基本設定
├── goals.json          # 長期目標 + 努力標準
├── projects.json       # 專案
├── daily.json          # 今天要做的事
├── corner.json         # 角落（未完成的任務）
└── history.json        # 完成歷史記錄
```

---

## 重要提醒

1. **所有指令都要從 `~/clarity-life/` 目錄執行**
2. **Python 腳本使用 `python3`**
3. **數字參數（如任務編號）要從使用者輸入中提取**
4. **保持高 EQ 的對話風格，提供情緒價值而非焦慮**

---

## 產品哲學

> 人是 single thread 生物，一次只能做一件事。
>
> 列太多待辦事項 = 假性生產力陷阱。
>
> 這不是又一個 TODO App，而是認知覺醒助手。

**核心目標**：
- 聚焦今天：每天只做 3-5 件真正重要的事
- 認知覺醒：透過 AI 省思發現「以為重要但其實不重要」的事
- 高 EQ 陪伴：提供情緒價值，而非焦慮和壓力
