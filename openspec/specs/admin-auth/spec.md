# Admin Auth

## Purpose
提供管理員後台的簡易密碼驗證機制，防止未經授權的存取。

## Requirements

### Requirement: 後台介面身分驗證
系統 SHALL 要求使用者透過帳號與密碼進行驗證，成功後才能存取管理員後台介面。

#### Scenario: 未體驗證存取後台頁面
- **WHEN** 使用者瀏覽至管理員後台頁面且尚未驗證身分
- **THEN** 系統 SHALL 顯示帳號與密碼的輸入提示，並隱藏後台管理功能

#### Scenario: 成功驗證
- **WHEN** 使用者輸入正確的管理員帳號 (admin) 與密碼 (admin123)
- **THEN** 系統 SHALL 允許存取並顯示後台管理相關功能

#### Scenario: 驗證失敗
- **WHEN** 使用者輸入錯誤的管理員帳號或密碼
- **THEN** 系統 SHALL 顯示錯誤訊息，並繼續隱藏後台管理功能
