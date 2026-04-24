# Invoice Management

## Purpose
讓消費者在註冊保固時可以同時提供發票資訊，作為購買證明的依據。

## ADDED Requirements

### Requirement: 發票上傳與輸入
系統 SHALL 允許消費者在註冊保固時，上傳發票檔案或輸入發票號碼，此為選填項目。

#### Scenario: 成功上傳發票
- **WHEN** 消費者選擇檔案上傳發票並送出保固註冊
- **THEN** 系統 SHALL 將檔案儲存至本地伺服器，並將檔案路徑關聯至該筆保固紀錄

#### Scenario: 未提供發票註冊
- **WHEN** 消費者跳過發票上傳直接註冊保固
- **THEN** 系統 SHALL 允許成功註冊，發票關聯欄位留空
