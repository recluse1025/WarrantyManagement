## 1. 專案初始化與環境設定

- [x] 1.1 建立專案目錄結構（backend, frontend）
- [x] 1.2 建立 `requirements.txt` 並安裝必要依賴（fastapi, streamlit, sqlalchemy, uvicorn, pydantic）

## 2. 後端：資料庫模型與 Schema

- [x] 2.1 定義 SQLAlchemy 資料庫模型（Product, Warranty）
- [x] 2.2 實作資料庫初始化與 Session 管理邏輯
- [x] 2.3 定義 Pydantic 範本（Schemas）用於 API 請求與回應

## 3. 後端：API 實作

- [x] 3.1 實作產品管理（Product）的 CRUD API 路由
- [x] 3.2 實作保固註冊（Warranty Registration）的 API 路由
- [x] 3.3 實作保固查詢（Warranty Lookup）的 API 路由，包含保固到期日計算邏輯
- [x] 3.4 驗證 API 文件（Swagger UI /redoc）是否運作正常

## 4. 前端：UI 介面開發

- [x] 4.1 使用 Streamlit 實作產品管理介面（新增與列出產品）
- [x] 4.2 使用 Streamlit 實作保固註冊表單
- [x] 4.3 使用 Streamlit 實作保固查詢介面，整合 API 回傳資訊

## 5. 整合測試與優化

- [x] 5.1 進行全流程端對端（E2E）測試，確保前後端通訊正常
- [x] 5.2 最佳化 UI 回饋訊息與錯誤處理邏輯
- [x] 5.3 撰寫 `README.md` 說明如何啟動與使用系統
