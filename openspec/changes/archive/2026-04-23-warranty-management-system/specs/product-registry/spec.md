## ADDED Requirements

### Requirement: 產品基本資訊管理
系統 SHALL 允許管理員建立、編輯與查詢產品的基本資訊，包括產品名稱、型號、保固時長（月）。

#### Scenario: 成功建立產品
- **WHEN** 管理員輸入正確的產品名稱、型號與保固時長並提交
- **THEN** 系統 SHALL 將該產品存入資料庫並顯示成功訊息

#### Scenario: 查詢產品清單
- **WHEN** 管理員開啟產品管理頁面
- **THEN** 系統 SHALL 顯示所有已註冊產品的型號與名稱清單
