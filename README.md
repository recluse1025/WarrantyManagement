# Warranty Management System (保固管理系統)

這是一個簡單且輕量級的產品保固管理系統，提供管理員與使用者註冊與查詢產品保固的介面。系統包含使用 FastAPI 建置的後端 API 以及使用 Streamlit 建置的前端介面。

## 系統需求

- Python 3.8+
- （相關依賴已列於 `requirements.txt`）

## 安裝步驟

1. 複製此專案到本地端。
2. 安裝必要的 Python 套件：
   ```bash
   pip install -r requirements.txt
   ```

## 啟動系統

本系統分為後端 API 與前端 UI，需要分別啟動：

### 1. 啟動後端 API (FastAPI)

在專案根目錄下執行以下指令啟動後端伺服器：

```bash
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
or
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

啟動後，API 將運行在 `http://127.0.0.1:8000`。
您可以前往 `http://127.0.0.1:8000/docs` 查看自動產生的 Swagger UI API 文件。

### 2. 啟動前端介面 (Streamlit)

開啟另一個終端機視窗，並在專案根目錄下執行以下指令：

```bash
streamlit run frontend/app.py
or
python -m streamlit run frontend/app.py
```

啟動後，瀏覽器將自動開啟 Streamlit 介面（預設為 `http://localhost:8501`）。

## 測試帳號與密碼

為方便快速體驗完整功能，系統內建以下兩組測試帳密：

1. **消費者端 (Consumer Portal)**
   - 帳號：`user`
   - 密碼：`user123`
   - 功能：註冊產品保固、檢視專屬的「我的保固」清單與產品圖片。

2. **管理員端 (Admin Dashboard)**
   - 帳號：`admin`
   - 密碼：`admin123` (預設值，可透過環境變數 `ADMIN_PASSWORD` 覆寫)
   - 進入方式：從左側側邊欄選擇 `1_Admin`。
   - 功能：檢視全站統計數據、所有消費者保固總覽、以及新增/編輯產品與圖片。

## 功能介紹

- **消費者服務 (Consumer Portal)**：專屬登入畫面，可註冊新保固並檢視自己的保固清單與產品圖片。
- **後台管理 (Admin Dashboard)**：帳密雙重驗證保護，提供系統註冊統計數據與所有消費者保固總覽。
- **產品管理 (Product Management)**：管理員可建立、編輯（包含產品圖片支援）、查詢與刪除產品型號及保固時長。

## 架構設計

- 後端：FastAPI + SQLAlchemy + Pydantic (SQLite 作為資料庫儲存)
- 前端：Streamlit
