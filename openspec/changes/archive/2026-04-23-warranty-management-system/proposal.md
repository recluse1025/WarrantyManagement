## Why

目前缺乏一個集中且易於使用的系統來管理產品的保固資訊。透過建立此系統，可以讓管理員與使用者輕鬆註冊、查詢並追蹤產品的保固狀態，減少紙本作業並提高管理效率。使用 Streamlit + FastAPI + SQLite 的組合可以快速開發出兼具美觀前端與強大後端的原型。

## What Changes

- **建立 FastAPI 後端 API**：負責處理產品與保固資料的 CRUD 操作，並與 SQLite 資料庫互動。
- **建立 Streamlit 前端介面**：提供直覺的操作介面供使用者註冊保固與查詢。
- **整合 SQLite 資料庫**：持久化存儲產品資訊、保固紀錄。
- **實作保固狀態邏輯**：自動計算保固到期日並判斷當前狀態。

## Capabilities

### New Capabilities
- `product-registry`: 建立與維護產品的基本型號、名稱等資訊。
- `warranty-registration`: 供使用者輸入產品序號、購買日期等資訊以完成保固註冊。
- `warranty-lookup`: 提供依據產品序號或使用者資訊查詢保固期限與剩餘天數的功能。

### Modified Capabilities
- 無

## Impact

- **新增系統架構**：引進 FastAPI 作為 API 層，Streamlit 作為展示層。
- **資料庫設計**：需定義 SQLite Schema 以支援產品與保固的關聯。
- **環境依賴**：需安裝 `fastapi`, `uvicorn`, `streamlit`, `sqlalchemy` 等 Python 套件。
