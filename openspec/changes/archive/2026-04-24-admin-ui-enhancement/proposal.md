## Why

為了提升後台管理端的管理彈性與數據洞察力。目前管理員無法針對單筆保固紀錄微調時長，且統計圖表缺乏時間維度的互動功能，產品列表也缺乏視覺化參考。

## What Changes

- **保固管理功能增強**: 
  - 在「編輯保固」功能中，新增修改「保固時長」與「購買日期」的功能。
  - **BREAKING**: 資料結構需調整以支援單筆保固的自定義時長覆蓋。
- **統計數據互動化**: 
  - 將原有的靜態圖表升級為 Plotly 互動式折線圖。
  - 支援「全部」、「年」、「月」等不同時間維度的互動切換。
- **產品列表視覺化**: 
  - 在現有產品清單表格中，利用縮圖顯示產品圖片。

## Capabilities

### New Capabilities
- 無

### Modified Capabilities
- `admin-warranties`: 新增修改單筆保固時長與日期的需求。
- `admin-analytics`: 新增互動式折線圖與多維度數據檢視需求。
- `product-registry`: 新增在清單中顯示圖片縮圖的需求。

## Impact

- **資料庫 (Database)**: `Warranty` 模型需新增欄位儲存自定義保固時長。
- **後端 API**: 
  - `PUT /warranties/{id}` 需更新。
  - `GET /analytics/warranties-by-month` 需優化以支援更彈性的數據聚合。
- **前端介面 (Streamlit)**: 
  - 需安裝並引用 `plotly` 套件。
  - 使用 `st.column_config.ImageColumn` 優化表格顯示。
  - 調整 `1_Admin.py` 的 UI 版面。
