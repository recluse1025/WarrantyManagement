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
```

啟動後，API 將運行在 `http://127.0.0.1:8000`。
您可以前往 `http://127.0.0.1:8000/docs` 查看自動產生的 Swagger UI API 文件。

### 2. 啟動前端介面 (Streamlit)

開啟另一個終端機視窗，並在專案根目錄下執行以下指令：

```bash
streamlit run frontend/app.py
```

啟動後，瀏覽器將自動開啟 Streamlit 介面（預設為 `http://localhost:8501`）。

## 功能介紹

- **產品管理 (Product Management)**：新增可供保固的產品型號與保固時長。
- **保固註冊 (Warranty Registration)**：輸入產品序號、購買日期以及聯絡資訊，為產品註冊保固。
- **保固查詢 (Warranty Lookup)**：輸入產品序號以查詢該產品的保固狀態（保固中或已過期）與詳細資訊。

## 架構設計

- 後端：FastAPI + SQLAlchemy + Pydantic (SQLite 作為資料庫儲存)
- 前端：Streamlit
