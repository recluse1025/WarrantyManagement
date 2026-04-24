## Why

隨著保固系統的基礎功能已經完備，我們需要進一步提升使用者體驗與管理效率。消費者端需要更完整的個人資料管理以及更順暢的介面互動（如自動重新整理）；同時，保固註冊過程需要更精確的資料收集（拆分電話與 Email、防呆機制、發票上傳）。在後台管理端，管理員需要更豐富的視覺化圖表來掌握營運狀況，並且需要能直接對「保固資料」與「消費者資料」進行完整的 CRUD 管理。

## What Changes

- **消費者端功能增強**：
  - 「我的保固」頁面增加自動重新整理與手動重新整理按鈕。
  - 保固註冊表單將「聯絡方式」拆分為 `email` 與 `phone` 兩個獨立欄位。
  - 保固註冊新增防呆機制：產品序號不得為空值。
  - 保固註冊新增選填的「發票上傳 / 發票號碼輸入」功能。
  - 新增「個人資料」頁籤，提供修改與刪除功能（為未來的完整註冊系統鋪路）。
- **管理員後台功能增強**：
  - 「產品管理」頁面新增清晰的產品列表，以利快速掌握現有產品。
  - 「統計數據」頁面新增相關視覺化圖表，豐富數據呈現。
  - 「保固總覽」升級為具備完整 CRUD 功能的管理介面，並在列表新增「保固時長」欄位。
  - 新增「消費者管理」頁籤，紀錄並提供消費者資料的 CRUD 功能。

## Capabilities

### New Capabilities
- `consumer-profile`: 消費者端的個人資料頁籤，提供修改與刪除自己帳號資料的功能。
- `admin-consumers`: 管理員後台的「消費者管理」頁籤與相關 CRUD 功能。
- `admin-warranties`: 管理員後台針對保固紀錄的完整 CRUD 管理機制。
- `invoice-management`: 保固註冊時的發票號碼輸入與上傳處理機制。

### Modified Capabilities
- `consumer-auth`: 增加切換頁籤的自動資料更新與手動重新整理機制。
- `warranty-registration`: 表單欄位拆分 (email/phone)、必填防呆檢核，以及整合發票功能。
- `admin-analytics`: 匯入視覺化圖表，豐富統計數據的呈現方式。
- `product-registry`: 增強產品管理頁面，加入更直觀的產品清單列表。

## Impact

- **資料庫 (Database)**: 
  - `Warranty` 表格需要新增 `email`, `phone` (取代原 `customer_contact`)，以及 `invoice_data` 相關欄位。
  - 需要新增 `Consumer` 表格來儲存消費者帳號資料。
- **後端 API**: 
  - 需新增 Consumer 相關 CRUD 端點。
  - 更新 Warranty 相關端點以支援發票、分開的聯絡方式與後台管理。
  - 新增圖表所需的統計數據彙整 API。
- **前端介面 (Streamlit)**: 
  - 需要引入 `st.plotly_chart` 或 `st.bar_chart` 等圖表元件。
  - 需實作檔案上傳元件 (`st.file_uploader`)。
  - 大幅擴充 `app.py` 與 `1_Admin.py` 的 UI 區塊。
