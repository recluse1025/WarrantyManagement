## 系統脈絡 (Context)

系統已經初步完成了消費者與管理員的介面分離。為了進一步提升服務體驗，我們需要讓消費者能夠檢視自己專屬的保固清單，並且在產品展示上支援圖片。同時，管理員需要更宏觀的統計視角與消費者資料總覽。為求快速驗證概念，我們選擇在前端寫死測試帳號，並將資料庫的欄位進行對應的擴充。

## 目標與非目標 (Goals / Non-Goals)

**目標 (Goals):**
- 實作前台 (app.py) 的消費者登入機制（硬編碼帳密 `user` / `user123`）。
- 實作後台 (pages/1_Admin.py) 的雙重驗證登入（硬編碼帳密 `admin` / `admin123`）。
- 資料庫 `Product` 新增 `image_url` 欄位；`Warranty` 新增 `owner` 欄位。
- 後台新增統計數據與保固清單總覽功能。
- 優化後台產品管理的 UI 排版與按鈕視覺。

**非目標 (Non-Goals):**
- 不實作真實的註冊與密碼雜湊系統 (Dynamic User Registration)。
- 不實作真實的圖床與檔案上傳 (File Upload)，僅使用 URL 字串。
- 不修改 Streamlit 原生的 Sidebar 英文檔名（維持 `app` 與 `1_Admin`）。

## 架構決策 (Decisions)

1. **硬編碼登入驗證 (Hardcoded Authentication):**
   - *Rationale (基本理由):* 在初期探索階段，引入完整的 JWT/Session 後端驗證過於龐大。
   - *Implementation (實作方式):* 在 `app.py` 與 `1_Admin.py` 頂端透過 Streamlit `st.session_state` 進行簡單的字串比對驗證。驗證通過後才渲染主要內容。

2. **資料庫欄位擴充 (Schema Expansion):**
   - *Rationale (基本理由):* 需要追蹤保固的歸屬以及顯示產品圖片。
   - *Implementation (實作方式):* 
     - 在 `models.Product` 新增 `image_url = Column(String, nullable=True)`。
     - 在 `models.Warranty` 新增 `owner = Column(String, index=True)`。
     - 更新對應的 `schemas.py` 讓 Pydantic 可以接收與返回這些新欄位。

3. **後台介面重構 (Admin UI Refactoring):**
   - *Rationale (基本理由):* 現有的產品管理介面過於擁擠且不平衡。
   - *Implementation (實作方式):* 
     - 使用 `st.tabs(["📊 統計數據", "📋 保固總覽", "📦 產品管理"])` 來組織後台功能。
     - 在產品管理中使用 `st.container(border=True)` 將編輯表單包覆起來。

## 風險與權衡 (Risks / Trade-offs)

- **Risk (風險):** 資料庫 Schema 變更會導致既有的 SQLite 資料庫報錯 (Missing columns)。
  - *Mitigation (緩解措施):* 由於系統尚未正式上線，可以在開發環境直接刪除 `test.db` (或對應的 SQLite 檔案) 讓 SQLAlchemy 重新生成；或是準備一個簡單的 ALTER TABLE SQL 指令作為遷移準備。
