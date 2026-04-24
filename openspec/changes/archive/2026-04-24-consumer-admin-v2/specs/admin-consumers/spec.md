# Admin Consumers

## Purpose
提供管理員在後台管理所有消費者帳號的功能。

## ADDED Requirements

### Requirement: 消費者後台管理
系統 SHALL 在管理員後台新增「消費者管理」頁籤，提供完整的新增、讀取、更新、刪除 (CRUD) 消費者資料功能。

#### Scenario: 查詢消費者清單
- **WHEN** 管理員開啟消費者管理頁籤
- **THEN** 系統 SHALL 顯示所有已註冊的消費者清單，包含帳號、email 與電話

#### Scenario: 新增與編輯消費者
- **WHEN** 管理員輸入消費者資料並提交新增或編輯
- **THEN** 系統 SHALL 將該變更存入資料庫並顯示成功訊息

#### Scenario: 刪除消費者
- **WHEN** 管理員選擇刪除某位消費者
- **THEN** 系統 SHALL 刪除該消費者，並一併處理相關保固紀錄 (例如解除綁定或阻擋刪除，依系統設定而定)
