# Admin Warranties

## Purpose
提供管理員在後台直接管理所有保固紀錄的功能。

## ADDED Requirements

### Requirement: 保固紀錄後台管理
系統 SHALL 在管理員後台提供完整的新增、編輯、刪除保固紀錄的功能，並能在清單中顯示保固時長。

#### Scenario: 查詢保固並顯示保固時長
- **WHEN** 管理員開啟保固管理頁面
- **THEN** 系統 SHALL 顯示保固清單，並明確標示每筆紀錄所對應的「保固時長 (月)」

#### Scenario: 手動調整保固紀錄
- **WHEN** 管理員選擇特定的保固紀錄進行編輯或刪除
- **THEN** 系統 SHALL 更新資料庫中的該筆保固紀錄並重新整理清單
