## Why

目前系統的前端介面為英文，對本地使用者不夠友善；同時產品管理功能僅支援新增與列表，缺乏修改（更新）與刪除產品的能力，無法應付產品資訊變更或輸入錯誤的常見情況。為提升使用者體驗與系統完整性，需要進行介面中文化與補齊產品管理的基本 CRUD 功能。

## What Changes

- 將前端 Streamlit 介面所有文字（標題、表單欄位、按鈕、提示訊息等）翻譯為正體中文。
- 於產品管理頁面新增「編輯產品」功能，允許修改產品名稱、型號與保固時長。
- 於產品管理頁面新增「刪除產品」功能。
- 更新後端 API 以支援產品的 PUT (更新) 與 DELETE (刪除) 操作。

## Capabilities

### New Capabilities
- `ui-localization`: 定義系統前端介面需全面以正體中文顯示的需求。

### Modified Capabilities
- `product-registry`: 擴充產品基本資訊管理的需求，加入修改（編輯）與刪除產品的功能。

## Impact

- **前端 (Streamlit)**: `frontend/app.py` 將進行文字中文化替換，並在產品清單旁新增編輯與刪除的互動選項。
- **後端 (FastAPI)**: `backend/main.py` 將新增 `PUT /products/{product_id}` 與 `DELETE /products/{product_id}` 的路由；可能需要更新 `schemas.py` 處理更新請求。
