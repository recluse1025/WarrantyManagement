## Context

此專案旨在建立一個輕量級的產品保固管理系統。目前尚無既有系統，需從零開始建構。系統需包含前端 UI、後端 API 以及資料持久化層。

## Goals / Non-Goals

**Goals:**
- 提供直覺的 Web 介面供使用者操作。
- 建立穩定且具備自動化文件（Swagger）的後端 API。
- 使用 SQLite 作為資料庫以降低部署複雜度。
- 實作產品管理、保固註冊與查詢的核心邏輯。

**Non-Goals:**
- 不包含複雜的使用者權限控管（RBAC），初期以單一管理員/通用使用者為主。
- 不包含圖片上傳功能（如發票照片）。
- 不處理多國語系，初期以繁體中文為主。

## Decisions

- **架構模式**：採用前後端分離架構。
  - **前端**：Streamlit，因其能快速將 Python 腳本轉化為互動式 Web 應用。
  - **後端**：FastAPI，利用其非同步特性與 Pydantic 驗證，並自動生成 API 文件。
  - **資料庫**：SQLite，適合輕量級應用，且檔案型資料庫易於備份與轉移。
- **ORM 框架**：SQLAlchemy，提供資料庫抽象層，便於未來若需切換至 PostgreSQL 等資料庫。
- **資料驗證**：Pydantic，用於 API 請求與回應的資料驗證。
- **目錄結構**：
  - `backend/`: 存放 FastAPI 程式碼、資料庫模型與邏輯。
  - `frontend/`: 存放 Streamlit UI 程式碼。
  - `requirements.txt`: 統一管理依賴套件。

## Risks / Trade-offs

- **[Risk] SQLite 並行寫入限制** ➔ **Mitigation**: 對於保固管理系統，寫入頻率通常不高，SQLite 的檔案鎖定機制足以應付。
- **[Risk] Streamlit 的自訂性有限** ➔ **Mitigation**: 針對內部管理系統，Streamlit 提供的標準元件已足夠使用，開發效率優於傳統 React/Vue 方案。
- **[Trade-off] 單機部署 vs 容器化** ➔ 選擇先以單機 `requirements.txt` 部署，未來可視需求加入 `Dockerfile`。
