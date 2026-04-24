## 背景與動機 (Why)

目前的系統在單一的 Streamlit 介面中使用 Tabs 將消費者 (frontend) 與管理員 (admin/backend) 角色混合在一起。這不僅會造成混淆、導致消費者的使用者體驗不佳，還會將產品管理 (Product Management) 功能暴露給一般大眾。我們需要將 UI 分離成一個專屬消費者的 Landing Page（用於保固註冊與查詢），以及一個隱藏且受密碼保護的 admin backend（用於產品管理），以確保資料完整性與專業的使用者旅程 (User Journey)。

## 變更項目 (What Changes)

- 重構 Streamlit 應用程式，改用 multi-page architecture（多頁面架構）。
- 主要的 `app.py` 將成為 Consumer Frontend，專門用於 Warranty Registration（保固註冊）與 Warranty Lookup（保固查詢）。
- 建立一個新的 `pages/admin.py` 用於 Product Management（產品管理）。
- 新增一個簡易的密碼 authentication (驗證) 機制，以保護 `pages/admin.py` 免於未經授權的存取。
- 從消費者面向的介面中移除「產品管理」Tab。

## 功能規格 (Capabilities)

### 新增功能 (New Capabilities)
- `admin-auth`: 一個簡易的密碼 authentication 機制，用於保護 admin dashboard 免於未經授權的存取。

### 修改功能 (Modified Capabilities)
- `product-registry`: product management UI 將從主應用程式的 tabs 移至受保護的 admin 頁面。

## 影響範圍 (Impact)

- `frontend/app.py`: 進行重大重構以移除 tabs，並專注於保固註冊與查詢。
- `frontend/pages/admin.py`: 建立新檔案以容納 product management UI 與密碼挑戰 (password challenge)。
- Streamlit application structure: 從 single-page tabbed layout 轉換為 multi-page application。
