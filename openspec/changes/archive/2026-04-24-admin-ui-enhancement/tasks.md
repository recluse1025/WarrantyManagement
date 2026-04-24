## 1. 環境與資料模型準備

- [x] 1.1 在 `requirements.txt` 中新增 `plotly`。
- [x] 1.2 修改 `backend/models.py`，在 `Warranty` 模型中新增 `warranty_months` 欄位 (Integer, nullable)。
- [x] 1.3 修改 `backend/schemas.py`，更新 `WarrantyBase` 與 `Warranty` 模型以包含 `warranty_months`。
- [x] 1.4 執行資料庫重置（刪除 `sql_app.db`）並啟動後端確認新 Schema 生效。

## 2. 後端邏輯與 API 更新

- [x] 2.1 修改 `backend/main.py` 的保固到期日計算函式，使其優先採用 `Warranty.warranty_months`。
- [x] 2.2 更新 `backend/main.py` 的 `PUT /warranties/{warranty_id}` 端點，支援修改 `purchase_date` 與 `warranty_months`。

## 3. 管理端 UI 優化 (1_Admin.py)

- [x] 3.1 在「產品管理」頁籤，配置 `st.dataframe` 的 `column_config`，將圖片網址欄位設為 `ImageColumn`。
- [x] 3.2 在「保固總覽」頁籤的編輯表單中，新增 `purchase_date` (date_input) 與 `warranty_months` (number_input) 的編輯項。
- [x] 3.3 在「統計數據」頁籤，導入 `plotly.express`，根據使用者選擇的維度（全部、年、月）繪製互動式折線圖。

## 4. 驗證與測試

- [x] 4.1 驗證自定義保固時長是否能成功覆蓋產品預設值。
- [x] 4.2 驗證 Plotly 圖表的縮放與維度切換功能。
- [x] 4.3 檢查產品清單中的縮圖是否能正常渲染。
