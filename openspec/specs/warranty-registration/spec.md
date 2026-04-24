# Warranty Registration

## Purpose
TBD

## Requirements

### Requirement: 保固註冊功能
系統 SHALL 允許已登入的使用者完成產品保固註冊。系統 SHALL 要求使用者提供不為空的產品序號，並將聯絡方式拆分為獨立的 Email 與電話欄位。此外，系統 SHALL 允許選填上傳發票。註冊成功後，紀錄將綁定至當下登入的帳號。

#### Scenario: 成功註冊保固
- **WHEN** 登入使用者選擇產品型號，輸入不為空的唯一產品序號、購買日期、獨立的 Email 與電話，並提交
- **THEN** 系統 SHALL 儲存註冊資訊與計算到期日，並將 owner 綁定為該使用者

#### Scenario: 產品序號防呆檢核
- **WHEN** 使用者未輸入產品序號（空值）即嘗試送出表單
- **THEN** 系統 SHALL 阻擋表單送出，並顯示錯誤訊息提示產品序號不可為空

#### Scenario: 序號重複註冊錯誤
- **WHEN** 使用者輸入一個已經註冊過的產品序號
- **THEN** 系統 SHALL 顯示錯誤訊息提示該產品已註冊過保固
