## ADDED Requirements

### Requirement: 消費者測試登入驗證
系統 SHALL 要求消費者在前台首頁登入後才能檢視專屬的保固清單。

#### Scenario: 成功登入
- **WHEN** 使用者輸入正確的測試帳號 (user) 與密碼 (user123)
- **THEN** 系統 SHALL 允許登入並顯示後續功能

#### Scenario: 檢視我的保固清單
- **WHEN** 登入的消費者切換至「我的保固」功能
- **THEN** 系統 SHALL 列出所有擁有者 (owner) 為該使用者的保固紀錄，並顯示對應的產品圖片
