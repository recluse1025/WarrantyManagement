## ADDED Requirements

### Requirement: 後台統計與總覽
系統 SHALL 在管理員後台提供總覽資訊與所有消費者的保固紀錄。

#### Scenario: 檢視統計數據
- **WHEN** 管理員登入後台並切換至「統計數據」頁籤
- **THEN** 系統 SHALL 顯示系統目前的註冊總數等統計資訊

#### Scenario: 檢視保固總覽
- **WHEN** 管理員登入後台並切換至「保固總覽」頁籤
- **THEN** 系統 SHALL 以列表方式顯示所有保固，包含序號、產品與所屬的消費者帳號
