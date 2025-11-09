# Clarity Life - Supabase 遷移總結

## ✅ 完成項目

### 1. 資料庫架構設計 (Schema Design)

成功建立了優化的 Supabase 資料庫架構，包含：

#### 核心表 (Core Tables)
- **config** - 系統設定（單例模式）
- **goals** - 長期目標與努力標準
- **projects** - 專案（關聯到目標）
- **tasks** - 任務（核心表，統一管理 today/corner/completed 狀態）
- **tags** - 標籤系統

#### 關聯表 (Relationship Tables)
- **task_tags** - 任務-標籤多對多關聯
- **project_tags** - 專案-標籤多對多關聯

#### 追蹤表 (Tracking Tables)
- **task_milestones** - 任務關鍵事件記錄（created, first_cornered, completed, deleted）
- **effort_tracking** - 努力標準追蹤記錄

#### 視圖 (Views)
- **tags_with_usage** (VIEW) - 自動計算標籤使用次數
- **daily_summaries** (MATERIALIZED VIEW) - 每日任務完成統計

### 2. 資料庫優化設計決策

✅ **單一任務表 + 狀態欄位** - 避免跨表查詢複雜度
✅ **關鍵 Milestone 追蹤** - 輕量級事件記錄，不記錄每次狀態變更
✅ **Tags 多對多關聯 + 不區分大小寫** - 避免重複標籤
✅ **VIEW 自動計算** - 避免手動維護 usage_count 的一致性問題
✅ **Soft Delete + 定期清理** - 使用者刪除可恢復，角落超過 14 天真刪除
✅ **任務排序支援** - `display_order` 欄位支援今天任務的排序

### 3. 資料庫函數 (Database Functions)

建立了 5 個 Postgres 函數簡化常用操作：

1. **get_today_tasks()** - 獲取今天的任務（含標籤，按順序排列）
2. **complete_task(p_task_id)** - 完成任務並記錄 milestone
3. **move_task_to_corner(p_task_id)** - 移動任務到角落（自動記錄第一次時間）
4. **cleanup_old_corner_tasks()** - 清理超過 14 天的角落任務
5. **refresh_daily_summaries()** - 刷新 materialized view

### 4. 自動化觸發器 (Triggers)

- **auto_update_timestamp** - 自動更新 `updated_at` 欄位
- **log_task_creation** - 任務創建時自動記錄 milestone
- **refresh_summaries_on_task_change** - 任務狀態變更時自動刷新 daily_summaries

### 5. 資料遷移 (Data Migration)

成功遷移所有 JSON 資料到 Supabase：

- ✅ 3 個 Goals
- ✅ 4 個 Projects
- ✅ 5 個 Daily Tasks (1 completed, 4 today)
- ✅ 3 個 Corner Tasks
- ✅ 2 天的 Effort Tracking 記錄
- ✅ 10 個預設 Tags

遷移腳本：[migrate_to_supabase.py](./migrate_to_supabase.py)

### 6. Python 管理器更新

建立了新的 Supabase 版本管理器：

**檔案：** [clarity_manager.py](./clarity_manager.py)

**支援的功能：**
- ✅ `show_today()` - 顯示今天的任務
- ✅ `complete_task(n)` - 完成第 N 個任務
- ✅ `daily_review()` - 每日回顧（自動移動未完成任務到角落）
- ✅ `show_corner()` - 查看角落的任務
- ✅ `check_effort_standard()` - 檢查努力標準達標情況
- ✅ `add_task()` - 新增今天的任務

**舊版本備份：** [clarity_manager_json_backup.py](./clarity_manager_json_backup.py)

---

## 📊 資料庫架構摘要

### 關鍵數據流

```
Goals (長期目標)
  ↓
Projects (專案)
  ↓
Tasks (任務) ──→ Today / Corner / Completed
  ↓
Task Milestones (關鍵事件)
  ↓
Daily Summaries (每日統計)
```

### ENUM 類型

- **task_status**: `today | corner | completed`
- **effort_standard_type**: `daily | weekly`
- **milestone_type**: `created | first_cornered | completed | deleted`
- **deleted_reason**: `user_deleted | auto_cleanup`

---

## 🔧 環境設定

### Supabase 連線資訊

```bash
export SUPABASE_URL="https://wraykmxzkmyczxgkkhtr.supabase.co"
export SUPABASE_ANON_KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

### Python 依賴

```bash
pip3 install supabase
```

---

## 📝 使用範例

### 1. 查看今天的任務

```bash
cd ~/clarity-life
python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.show_today())
"
```

### 2. 完成第 1 件事

```bash
python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.complete_task(1))
"
```

### 3. 查看角落

```bash
python3 -c "
from clarity_manager import ClarityLifeManager
manager = ClarityLifeManager()
print(manager.show_corner())
"
```

---

## 🚀 未來擴展建議

### 1. 定期任務 (Cron Jobs)

建議在 Supabase 中設定 Cron Jobs：

```sql
-- 每天凌晨 00:01 清理角落任務
SELECT cron.schedule(
  'cleanup-old-tasks',
  '1 0 * * *',
  'SELECT cleanup_old_corner_tasks()'
);

-- 每天凌晨 00:05 刷新 materialized view
SELECT cron.schedule(
  'refresh-summaries',
  '5 0 * * *',
  'REFRESH MATERIALIZED VIEW daily_summaries'
);
```

### 2. Row Level Security (RLS)

目前為單一使用者系統，未啟用 RLS。

未來多使用者時需要：
1. 每個表加 `user_id` 欄位
2. 啟用 RLS policies
3. 使用 `auth.uid()` 過濾資料

### 3. 前端開發

已生成 TypeScript 類型定義，可用於：
- Next.js / React 前端
- 使用 `@supabase/supabase-js` 客戶端
- 完整的類型安全

### 4. 實時訂閱 (Realtime)

Supabase 支援實時訂閱，可用於：
- 任務狀態變更即時通知
- 多裝置同步
- 團隊協作（未來功能）

---

## 📦 檔案清單

| 檔案 | 說明 |
|------|------|
| `clarity_manager.py` | 新版 Supabase 管理器 |
| `clarity_manager_json_backup.py` | 舊版 JSON 管理器（備份） |
| `migrate_to_supabase.py` | 資料遷移腳本 |
| `SUPABASE_MIGRATION_SUMMARY.md` | 本文件 |
| `*.json` | 原始 JSON 資料（已備份，可刪除） |

---

## ✨ 總結

成功將「清晰性人生」從 JSON 檔案系統遷移到 Supabase，實現：

✅ **更強大的查詢能力** - 使用 SQL 進行複雜查詢
✅ **更好的資料一致性** - 使用約束和觸發器確保資料正確
✅ **更高的擴展性** - 支援未來的多使用者、前端整合
✅ **更簡潔的程式碼** - 使用 Database Functions 簡化邏輯
✅ **保持高 EQ 對話風格** - 所有功能都保持原有的情緒價值

**下一步：** 開始使用新的 Supabase 版本，享受更強大的功能！🎉
