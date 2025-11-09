# GitHub Actions 每日自動重置設定指南

## 🎯 功能說明

已為「清晰性人生」專案建立 GitHub Actions 自動化工作流程，每天台北時間 00:00（午夜）自動執行以下任務：

1. ✅ 執行每日回顧（`daily_review()`）
2. ✅ 將未完成的任務移到角落
3. ✅ 清理超過 14 天的角落任務

---

## 📋 設定步驟

### 步驟 1：推送程式碼到 GitHub

確保您的專案已推送到 GitHub（公開或私有 repo 皆可）：

```bash
cd ~/clarity-life
git add .
git commit -m "feat: add GitHub Actions daily reset workflow"
git push origin main
```

---

### 步驟 2：設定 GitHub Secrets

1. **前往 GitHub Repository**
   - 打開您的 `clarity-life` repository 頁面

2. **進入 Settings**
   - 點擊右上角的 **Settings** 標籤

3. **找到 Secrets and variables**
   - 左側選單點擊：**Secrets and variables** → **Actions**

4. **新增第一個 Secret**
   - 點擊右上角的 **New repository secret** 按鈕
   - Name: `SUPABASE_URL`
   - Secret: 貼上您的 Supabase URL（從 `.env` 檔案複製）
   - 點擊 **Add secret**

5. **新增第二個 Secret**
   - 再次點擊 **New repository secret**
   - Name: `SUPABASE_ANON_KEY`
   - Secret: 貼上您的 Supabase Anon Key（從 `.env` 檔案複製）
   - 點擊 **Add secret**

---

### 步驟 3：手動測試工作流程

在設定完 Secrets 後，建議先手動測試一次：

1. **前往 Actions 頁面**
   - 點擊 GitHub repo 頂部的 **Actions** 標籤

2. **選擇工作流程**
   - 左側選單點擊：**Daily Reset at Midnight**

3. **手動觸發**
   - 點擊右上角的 **Run workflow** 下拉選單
   - 點擊綠色的 **Run workflow** 按鈕

4. **查看執行結果**
   - 稍等幾秒後，頁面會出現一個新的工作流程執行
   - 點擊進入查看詳細日誌
   - 確認所有步驟都成功執行（綠色勾勾）

---

## ⏰ 自動執行時間

工作流程已設定為：
- **每天 UTC 16:00** = **台北時間 00:00（午夜）**
- 使用 cron 表達式：`0 16 * * *`

---

## 🧪 本地測試

您也可以在本地測試每日重置功能：

```bash
cd ~/clarity-life
python3 clarity_manager.py --daily-reset
```

其他可用指令：
```bash
# 顯示今天的任務
python3 clarity_manager.py --show-today

# 執行每日回顧（不清理角落任務）
python3 clarity_manager.py --daily-review
```

---

## 📂 相關檔案

1. **GitHub Actions 工作流程**
   - 位置：`.github/workflows/daily-reset.yml`
   - 定義自動化執行邏輯

2. **核心腳本**
   - 位置：`clarity_manager.py`
   - 新增了 `daily_reset()` 方法和命令列參數支援

3. **環境變數（本地）**
   - 位置：`.env`
   - 包含 Supabase 連線資訊（已加入 `.gitignore`，不會上傳到 GitHub）

---

## ⚠️  注意事項

1. **Secrets 安全性**
   - GitHub Secrets 是加密儲存的，安全無虞
   - 不要在程式碼中直接寫入 API 金鑰

2. **工作流程延遲**
   - GitHub Actions 的 cron 排程可能會延遲數分鐘（高峰時段）
   - 這是正常現象，不影響功能

3. **免費額度**
   - GitHub Actions 對公開和私有 repo 都是免費的
   - 私有 repo 每月有 2000 分鐘的免費額度
   - 這個工作流程每次執行約 1 分鐘，綽綽有餘

---

## 🔧 故障排除

### 如果工作流程失敗

1. **檢查 Secrets 設定**
   - 確認 `SUPABASE_URL` 和 `SUPABASE_ANON_KEY` 都已正確設定
   - 注意不要有多餘的空格或換行

2. **查看錯誤日誌**
   - 前往 **Actions** 頁面
   - 點擊失敗的工作流程執行
   - 展開 **Run daily reset** 步驟查看詳細錯誤訊息

3. **本地測試**
   - 先在本地執行 `python3 clarity_manager.py --daily-reset`
   - 確認本地可以正常運作後，再檢查 GitHub Actions

---

## 📊 監控工作流程

建議定期檢查 GitHub Actions 的執行狀況：
- 每週查看一次 **Actions** 頁面
- 確認每日重置都有成功執行
- 如有失敗，及時修正

---

## 🎉 完成！

設定完成後，您的「清晰性人生」系統會每天午夜自動重置，無需手動介入！

如有任何問題，請查看 GitHub Actions 的執行日誌或本地測試輸出。
