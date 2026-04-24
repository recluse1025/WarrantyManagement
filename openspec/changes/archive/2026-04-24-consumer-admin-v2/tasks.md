## 1. 環境與資料庫更新

- [x] 1.1 在 `backend/main.py` 啟動區塊確保建立 `backend/uploads/invoices` 目錄，並透過 `StaticFiles` 掛載路由以便前端讀取發票檔案。
- [x] 1.2 更新 `backend/models.py`，新增 `Consumer` 資料表 (包含 username, password, email, phone)。
- [x] 1.3 更新 `backend/models.py` 的 `Warranty` 模型：移除 `customer_contact`，並新增 `email`、`phone`、`invoice_file_path` 與 `invoice_number` 欄位。
- [x] 1.4 更新 `backend/schemas.py`，加入 Consumer 對應的 Pydantic 模型，並更新 Warranty 的欄位。

## 2. 後端 API 實作

- [x] 2.1 在 `backend/main.py` 新增 Consumer 相關的 CRUD 端點，以及供登入驗證的 API。
- [x] 2.2 在 `backend/main.py` 更新保固註冊 (`POST /warranties/`) API 以支援拆分的聯絡方式與發票資訊。
- [x] 2.3 在 `backend/main.py` 新增發票上傳的 API 端點 (`POST /upload/invoice`)。
- [x] 2.4 在 `backend/main.py` 新增提供後台圖表使用的統計數據 API 端點。
- [x] 2.5 在 `backend/main.py` 擴充 Warranty 端點，支援後台修改與刪除特定保固紀錄。

## 3. 前台 (消費者端) UI 實作

- [x] 3.1 在 `frontend/app.py` 將硬編碼登入替換為呼叫 API 驗證 `Consumer` 資料表中的帳號與密碼。
- [x] 3.2 在 `frontend/app.py` 的「保固註冊」表單中，拆分 Email 與電話欄位，加入序號不可為空的防呆檢核，並加入發票號碼輸入與檔案上傳 (`st.file_uploader`) 功能。
- [x] 3.3 在 `frontend/app.py` 的「我的保固」頁籤上方加入「🔄 重新整理」按鈕，以確保資料為最新狀態。
- [x] 3.4 在 `frontend/app.py` 新增「個人資料」頁籤，提供消費者修改 Email/電話以及刪除帳號的功能。

## 4. 後台 (管理員端) UI 實作

- [x] 4.1 在 `frontend/pages/1_Admin.py` 的「產品管理」頁籤底部，重新排版並呈現清晰直觀的產品清單列表。
- [x] 4.2 在 `frontend/pages/1_Admin.py` 的「統計數據」頁籤中，使用 `st.bar_chart` 實作保固註冊數量的視覺化圖表。
- [x] 4.3 在 `frontend/pages/1_Admin.py` 更新「保固總覽」頁籤，在資料表中增加「保固時長」欄位，並實作保固紀錄的編輯與刪除功能 (比照產品管理模式)。
- [x] 4.4 在 `frontend/pages/1_Admin.py` 新增「消費者管理」頁籤，提供管理員對所有消費者帳號的新增、編輯、刪除與總覽功能。

## 5. 測試與收尾

- [x] 5.1 由於大幅修改 Schema，於實作前刪除舊的 `sql_app.db` 以利 SQLAlchemy 自動建立最新架構。
- [x] 5.2 執行 E2E 測試流程，包含：新增消費者、登入註冊保固 (含發票)、修改個資，以及管理員後台的各項 CRUD 操作是否正常。
