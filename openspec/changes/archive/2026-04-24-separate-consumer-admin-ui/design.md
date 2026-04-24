## 系統脈絡 (Context)

目前，保固管理系統 (Warranty Management System) 的 frontend 是一個單一的 Streamlit script (`frontend/app.py`)，它使用 `st.tabs` 來顯示「產品管理」、「保固註冊」以及「保固查詢」。這種架構將管理員功能暴露給一般消費者，並強加了一個令人混淆的 UI 佈局，讓消費者看到他們不應該存取的 tabs。

## 目標與非目標 (Goals / Non-Goals)

**目標 (Goals):**
- 將消費者與內部管理員 (admins) 的 user interfaces 分離。
- 確保預設的 landing page (`app.py`) 專門用於消費者功能（Registration 與 Lookup）。
- 將管理員功能（Product Management）搬移至一個獨立、隱藏的區塊。
- 實作一個基礎的 authentication 機制，以防止未經授權存取 admin 區塊。

**非目標 (Non-Goals):**
- 我們不會實作完整的基於角色的存取控制 (RBAC) 系統或消費者登入帳號。
- 我們在此次迭代中不會更改 backend API 架構或 database schema。

## 架構決策 (Decisions)

1. **Streamlit Multi-page Application Architecture:**
   - *Rationale (基本理由):* 與其在單一檔案內使用複雜的 session state 技巧，Streamlit 原生的 multi-page 功能提供了一個乾淨的基於檔案的 routing 機制。
   - *Implementation (實作方式):* `frontend/app.py` 將僅包含 Consumer 邏輯。我們將建立一個新的目錄 `frontend/pages/`，其中包含用於管理員邏輯的 `1_Admin.py`。Streamlit 會自動將其對應至 `/Admin` route。

2. **Admin Authentication 機制:**
   - *Rationale (基本理由):* 由於這是一個簡單的內部工具，使用完整的 authentication service 太過殺雞用牛刀。我們將使用透過 Streamlit 渲染的簡易密碼提示 (password prompt)。
   - *Implementation (實作方式):* `pages/1_Admin.py` script 將檢查 `st.session_state` 中是否有登入旗標 (logged-in flag)。如果沒有，它將顯示一個 `st.text_input(type="password")`。只有在輸入正確的密碼（可以 hardcoded 或透過 environment variable 載入）後，才會渲染 product management UI。

3. **Consumer UI 佈局:**
   - *Rationale (基本理由):* 移除 tabs 後，consumer UI 可以使用標準的 `st.columns` 或依序排列的區塊來處理 Registration 與 Lookup，或者保留 tabs 但僅用於 Consumer 功能。我們將在 `app.py` 中保留「保固註冊」與「保固查詢」的 tabs，以保持佈局井然有序。

## 風險與權衡 (Risks / Trade-offs)

- **Risk (風險):** Hardcoded admin 密碼可能會被簽入 version control (版本控制)。
  - *Mitigation (緩解措施):* 確保預設的 implementation 依賴於 environment variable，但如果需要，可以為 local development 提供一個 fallback。
- **Risk (風險):** Multi-page sidebar 可見性。Streamlit 會自動顯示帶有其他頁面連結的 sidebar。消費者會看到「Admin」連結。
  - *Mitigation (緩解措施):* Admin 頁面內部的密碼保護確保了安全性。如有需要，我們可以選擇以程式化 (programmatically) 的方式隱藏 sidebar，但密碼保護是主要的防禦機制。
