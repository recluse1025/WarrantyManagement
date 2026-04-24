## 1. 架構調整與建立後台
- [x] 1.1 建立 `frontend/pages/` 資料夾
- [x] 1.2 在 `frontend/pages/` 建立後台檔案 `1_Admin.py`（名稱可依 Streamlit 路由慣例自訂，如 `1_產品管理.py`）

## 2. 重構前台 (app.py)
- [x] 2.1 從 `app.py` 中移除「產品管理」的相關 UI 與 API 呼叫邏輯
- [x] 2.2 調整 `app.py` 的 Tabs，只保留「保固註冊」與「保固查詢」，作為純消費者的登入頁面

## 3. 實作後台邏輯 (pages/1_Admin.py)
- [x] 3.1 在 `1_Admin.py` 實作簡易的密碼驗證邏輯（使用 `st.session_state` 與 `st.text_input(type="password")`）
- [x] 3.2 建立密碼設定機制（例如讀取環境變數或寫死一組預設密碼用於內部展示）
- [x] 3.3 將原本 `app.py` 裡的「產品管理」UI 邏輯（新增、修改、刪除、清單顯示）完整搬移到 `1_Admin.py` 中
- [x] 3.4 確保只有在密碼驗證成功後，才會渲染出「產品管理」的介面
