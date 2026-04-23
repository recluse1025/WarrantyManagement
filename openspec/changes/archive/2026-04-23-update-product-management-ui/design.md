## Context

目前系統的前端 Streamlit 介面皆使用英文撰寫，在地化不足。同時產品管理功能只提供新增與列表，若使用者打錯資料或想要下架產品，缺乏對應的操作方式。因此，我們需要在後端擴增 FastAPI 的路由（支援 `PUT` 與 `DELETE`），並在 Streamlit 前端實作相對應的互動元件，同時將所有的文字轉換為正體中文。

## Goals / Non-Goals

**Goals:**
- 前端所有靜態與提示文字全面轉換為正體中文。
- 後端 API 新增 `PUT /products/{product_id}` 以便更新產品資料。
- 後端 API 新增 `DELETE /products/{product_id}` 以便刪除產品。
- 前端 UI 提供對應的介面來觸發更新與刪除操作。

**Non-Goals:**
- 不涉及多國語系 (i18n) 動態切換機制的實作，目前僅固定顯示為正體中文。
- 不修改目前資料庫的 Schema 結構（依然使用原先的欄位設定），僅修改 API 層的互動與資料庫讀寫。
- 不處理刪除產品時若該產品已有保固紀錄的複雜 Cascade 刪除邏輯。

## Decisions

- **UI 翻譯**：直接修改 `frontend/app.py` 內的字串。因為沒有動態切換語系的需求，直接替換字串最為輕量且直接。
- **編輯與刪除的 UI 呈現**：在 Streamlit 中，為每一個列出的產品新增「編輯」與「刪除」按鈕。為了避免頁面重新載入造成狀態混亂，可以利用 `st.selectbox` 讓使用者選擇要操作的產品後，顯示編輯表單與刪除按鈕。
- **外鍵約束處理**：當刪除一個產品時，若該產品已有相關的保固註冊 (`Warranty`)，可能會發生 SQLite 外鍵約束錯誤。
  - **Decision**: 在 `DELETE /products/{product_id}` API 中，先檢查是否有關聯的保固。如果有，回傳 400 錯誤並提示「無法刪除已有保固紀錄的產品」，而不是進行級聯 (Cascade) 刪除，以防止誤刪使用者保固紀錄。

## Risks / Trade-offs

- **[Risk] 刪除產品時發生 SQLite 外鍵錯誤** ➔ **Mitigation**: 在刪除 API 中手動檢查是否有關聯的保固資料，並返回友善的 HTTP 400 錯誤提示。
- **[Trade-off] Streamlit 狀態管理** ➔ Streamlit 每次按鈕點擊都會重新執行整個腳本，這可能導致 Inline Table Edit 非常難以實作。 ➔ **Mitigation**: 編輯與刪除功能將設計為獨立的選單與表單區塊，而不是直接在表格中編輯。
