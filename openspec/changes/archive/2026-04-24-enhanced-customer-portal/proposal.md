## 背景與動機 (Why)

為了提供更完整的保固服務平台體驗，我們需要讓消費者能夠登入並檢視自己擁有的所有保固紀錄，並透過產品圖片提升視覺體驗。同時，管理員後台也需要能看見各項保固的擁有者與統計數據，並優化現有的產品管理介面以達到視覺平衡與更好的操作體驗。

## 變更項目 (What Changes)

- 增加消費者登入機制（使用寫死的測試帳密 `user` / `user123`）。
- 將後台登入機制升級為帳號與密碼雙重驗證（使用寫死的 `admin` / `admin123`）。
- 在前台新增「我的保固」列表，顯示登入使用者擁有的所有保固紀錄與對應的產品圖片。
- 在後台新增「統計數據 (Analytics)」與「保固總覽」頁籤，方便管理員掌握全域狀況。
- 優化後台「產品管理」介面，使用容器包裝表單以平衡左右版面，調整按鈕位置與顏色。
- **BREAKING**: 資料庫 Schema 變更。`Product` 新增 `image_url` 欄位；`Warranty` 新增 `owner` 欄位以追蹤註冊者。
- 在 `README.md` 中補充測試用的帳號與密碼說明。

## 功能規格 (Capabilities)

### 新增功能 (New Capabilities)
- `consumer-auth`: 提供消費者測試帳號登入功能，並能檢視專屬的「我的保固」清單。
- `admin-analytics`: 後台新增統計數據與所有消費者保固總覽清單的功能。

### 修改功能 (Modified Capabilities)
- `admin-auth`: 從單純密碼驗證升級為帳號與密碼雙重驗證。
- `product-registry`: 產品模型新增圖片網址 (image URL) 支援，並優化後台產品管理的 UI 佈局。
- `warranty-registration`: 註冊保固時，系統自動將該筆保固與當下登入的消費者帳號 (owner) 進行綁定。

## 影響範圍 (Impact)

- `README.md`: 更新系統測試帳密指南。
- `backend/models.py` & `backend/schemas.py`: 更新資料表定義，支援 `image_url` 與 `owner`。
- `backend/main.py`: 修改保固註冊 API 邏輯，並可能新增依 `owner` 查詢保固的端點。
- `frontend/app.py`: 新增前台登入畫面與「我的保固」動線。
- `frontend/pages/1_Admin.py`: 實作帳號密碼登入，新增統計與總覽頁籤，並重構產品管理介面。
