# Consumer Profile

## Purpose
提供消費者在前台管理自己個人資料的功能。

## ADDED Requirements

### Requirement: 消費者個人資料管理
系統 SHALL 提供消費者專屬的個人資料頁籤，允許消費者檢視、修改或刪除自己的帳號資訊。

#### Scenario: 修改個人資料
- **WHEN** 登入的消費者在個人資料頁籤修改並送出新的 email 或電話
- **THEN** 系統 SHALL 更新消費者的資料庫紀錄並顯示成功訊息

#### Scenario: 刪除個人帳號
- **WHEN** 登入的消費者在個人資料頁籤點擊刪除帳號並確認
- **THEN** 系統 SHALL 刪除該消費者的帳號，自動將其登出並導回首頁
