## Context

為了提升保固管理系統的實用性與管理效率，我們將進行一次全方位的升級。在先前的版本中，消費者僅透過硬編碼的帳號登入，且保固資訊的聯絡方式僅有一個簡單的字串欄位。這次升級需要導入完整的 `Consumer` 資料表來管理消費者帳戶，拆分聯絡方式欄位以提升資料精確度，並加入發票上傳功能。此外，後台將導入圖表分析與完整的保固CRUD功能，以便管理員有效追蹤營運數據。

## Goals / Non-Goals

**Goals:**
- 將聯絡方式拆分為 `email` 與 `phone` 兩個欄位。
- 建立 `Consumer` 資料表，並將現有硬編碼的消費者登入邏輯替換為資料庫查詢。
- 提供前端發票上傳 (File Upload) 功能並透過後端儲存。
- 為消費者端提供個人資料的修改與刪除功能。
- 在管理員端加入統計圖表 (Charts) 以及針對保固與消費者資料的完整 CRUD 管理。
- 在保固註冊時加入序號防呆機制。

**Non-Goals:**
- 開放給大眾自行註冊帳號的功能（目前先由後台建立，或是單純提供結構為後續註冊功能鋪路）。
- 實作真正的 Email/SMS 通知系統。
- 實作雲端發票儲存（如 S3），本次發票上傳將儲存於本地伺服器資料夾。

## Decisions

1. **消費者帳號資料庫化 (Consumer Schema)**:
   - 新增 `Consumer` SQLAlchemy 模型，包含 `username` (Primary Key / Unique), `password`, `email`, `phone`。
   - `app.py` 的登入邏輯將呼叫後端 API 驗證帳密。
2. **聯絡方式欄位拆分與關聯**:
   - `Warranty` 表單將移除 `customer_contact`，改為 `email` 與 `phone`。
   - 註冊保固時，系統預設帶入消費者的 `Consumer` 聯絡資訊，但也允許修改。
   - `serial_number` 在前端需進行空值檢核 (防呆)，未填寫不得送出 API。
3. **發票上傳處理 (Invoice Upload)**:
   - 新增 `invoice_file_path` 與 `invoice_number` 至 `Warranty` 模型。
   - 後端 FastAPI 提供一個檔案上傳端點 `POST /upload/invoice`，將檔案存入 `backend/uploads/invoices` 目錄，並回傳靜態檔案路徑。
   - 前端透過 `st.file_uploader` 讓使用者上傳，並在註冊保固時關聯該路徑。
4. **重新整理機制 (Refresh Data)**:
   - Streamlit 的 `st.tabs` 切換不會自動觸發完整頁面重整。為了確保資料是最新的，我們會在「我的保固」標題旁加入 `st.button("🔄 重新整理")`，透過觸發狀態更新來重新從後端抓取資料。
5. **後台統計圖表 (Analytics Charts)**:
   - 使用 Streamlit 內建的 `st.bar_chart` 或 `st.line_chart`。
   - 後端提供 `GET /analytics/warranties-by-month` API 來統計每個月的註冊數量，供前端繪製圖表。

## Risks / Trade-offs

- **[Risk] Schema 異動導致資料庫不相容**: 
  - *Mitigation*: 由於專案仍處於快速迭代階段，我們會建議直接刪除 `sql_app.db` 讓 SQLAlchemy 重新建立全新的資料表，省去編寫 Alembic migration script 的時間。
- **[Risk] 發票檔案儲存於本地端**: 
  - *Mitigation*: 未來部署到正式環境或容器 (Docker) 中可能會遺失檔案。現階段我們將確保 `backend/uploads/invoices` 目錄會自動建立，作為快速驗證架構的妥協。
