# Warranty Management System (保固管理系統) V2

這是一個功能完整的產品保固管理系統，提供消費者註冊與管理個人保固，以及管理員進行全站維運的現代化介面。系統採用 FastAPI 作為後端 API，並搭配 Streamlit 與 Plotly 建置具備深度互動性的前端 UI。

## 系統需求

- Python 3.8+
- （相關依賴已列於 `requirements.txt`，包含 FastAPI, Streamlit, Plotly, SQLAlchemy, python-multipart 等）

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
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

啟動後，API 將運行在 `http://127.0.0.1:8000`。
您可以前往 `http://127.0.0.1:8000/docs` 查看自動產生的 Swagger UI API 文件。

### 2. 啟動前端介面 (Streamlit)

開啟另一個終端機視窗，執行以下指令：

```bash
python -m streamlit run frontend/app.py
```

啟動後，瀏覽器將自動開啟介面（預設為 `http://localhost:8501`）。

## 角色說明與測試方式

由於系統採用資料庫管理，**初始資料庫為空**。請遵循以下步驟體驗功能：

### 1. 管理員端 (Admin Dashboard)
- **進入方式**：從側邊欄選擇 `Admin`。
- **預設帳密**：`admin` / `admin123` (密碼可透過環境變數 `ADMIN_PASSWORD` 變更)。
- **核心功能**：
    - **📊 統計數據**：使用 **Plotly 互動式折線圖**，可切換「全部、年、月」維度檢視註冊趨勢。
    - **📋 保固總覽**：管理全站保固紀錄，支援修改購買日期與**自定義保固時長 (Override)**。
    - **📦 產品管理**：管理產品型號與保固預設值，表格內建**產品圖片縮圖預覽**。
    - **👥 消費者管理**：建立與管理消費者帳號。

### 2. 消費者端 (Consumer Portal)
- **登入方式**：請先由管理員於後台建立一個消費者帳號後，於首頁登入。
- **核心功能**：
    - **我的保固**：檢視個人保固清單、產品圖與到期狀態，具備自動/手動重新整理機制。
    - **保固註冊**：註冊新保固，支援**發票號碼輸入與發票圖檔上傳**，具備序號防呆檢核。
    - **個人資料**：消費者可自行修改 Email、電話、密碼，或進行帳號註冊/刪除。

## 關鍵技術規格

- **後端架構**：FastAPI + SQLAlchemy + Pydantic (SQLite 存儲)。
- **前端工具**：Streamlit + Plotly (互動式數據分析)。
- **檔案處理**：支援發票附件上傳至 `backend/uploads/invoices` 並透過靜態路徑存取。
- **邏輯設計**：支援靈活的保固期計算（優先採用保固紀錄的自定義月數，其次採用產品預設值）。

---
*本系統為保固管理優化版本，旨在提供更精確的資料追蹤與更友善的管理體驗。*
