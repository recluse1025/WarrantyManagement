## 1. 資料庫與後端更新
- [x] 1.1 更新 `backend/models.py`，在 `Product` 加入 `image_url` (String, nullable)，在 `Warranty` 加入 `owner` (String, index) 欄位。
- [x] 1.2 更新 `backend/schemas.py`，加入對應的 Pydantic 欄位與型別宣告。
- [x] 1.3 調整 `backend/main.py` 的註冊 API (`POST /warranties/`)，支援寫入 `owner` 資訊。
- [x] 1.4 在 `backend/main.py` 新增查詢 API 端點，支援依據 `owner` 取得該使用者的保固清單。

## 2. 前台 (消費者端) 實作
- [x] 2.1 在 `frontend/app.py` 實作基於 `st.session_state` 的簡易登入機制 (測試帳密：user / user123)。
- [x] 2.2 重構前台的 Tabs，登入後顯示「保固註冊」與「我的保固」功能。
- [x] 2.3 實作「我的保固」畫面，串接後端 API 取得該使用者的所有保固，並使用 `st.image` 顯示產品圖片。
- [x] 2.4 修改「保固註冊」送出邏輯，自動帶入當前登入者的帳號作為 `owner`。

## 3. 後台 (管理員端) 實作
- [x] 3.1 修改 `frontend/pages/1_Admin.py` 的驗證邏輯，升級為帳號與密碼雙欄位驗證 (測試帳密：admin / admin123)。
- [x] 3.2 使用 `st.tabs` 劃分出「📊 統計數據」、「📋 保固總覽」與「📦 產品管理」三大區塊。
- [x] 3.3 實作「統計數據」與「保固總覽」畫面，列出所有註冊紀錄包含 owner 資訊。
- [x] 3.4 優化「產品管理」UI：使用 `st.container` 包裝產品選擇器、新增 `image_url` 輸入框、調整刪除與更新按鈕位置與顏色。

## 4. 文件更新與收尾
- [x] 4.1 更新 `README.md`，在適當段落補上消費者與管理員的測試帳號密碼說明。
