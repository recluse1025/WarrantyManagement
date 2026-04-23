## 1. 後端 API 實作 (Backend)

- [x] 1.1 於 `backend/main.py` 實作 `DELETE /products/{product_id}`，並加入檢查該產品是否已有關聯保固的邏輯（若有則回傳 400 錯誤）。
- [x] 1.2 於 `backend/main.py` 實作 `PUT /products/{product_id}` 以便更新產品基本資訊（名稱、型號、保固時長）。

## 2. 前端介面中文化 (UI Localization)

- [x] 2.1 修改 `frontend/app.py`，將所有的標題 (st.title, st.header)、頁籤 (st.tabs) 翻譯為正體中文。
- [x] 2.2 將所有表單欄位 (text_input, number_input 等)、按鈕文字 (button) 翻譯為正體中文。
- [x] 2.3 將所有的系統提示訊息 (st.success, st.error, st.info 等) 翻譯為正體中文。

## 3. 前端產品管理功能擴充 (Frontend Product Management)

- [x] 3.1 於產品管理頁籤新增「管理現有產品」區塊，利用 `st.selectbox` 讓使用者選擇欲操作的產品。
- [x] 3.2 實作「編輯產品」表單，載入所選產品的原有資訊，提交後呼叫 `PUT` API 進行更新並顯示對應訊息。
- [x] 3.3 實作「刪除產品」按鈕，點擊後呼叫 `DELETE` API，並根據後端回應顯示成功或錯誤（如：已被保固引用）訊息。

## 4. 測試與驗證 (Testing & Validation)

- [x] 4.1 於前端確認中文化與產品操作無誤後，更新端對端測試腳本 (`e2e_test.py`)，加入編輯與刪除 API 的驗證流程。
