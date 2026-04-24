## Context

目前的保固系統在管理端已具備基礎功能，但對於特定保固紀錄的微調（如延長保固）缺乏彈性，且統計數據呈現過於單一，產品清單也缺乏直觀的圖片預覽。

## Goals / Non-Goals

**Goals:**
- 支援單筆保固紀錄的自定義購買日期與保固時長修改。
- 提升統計圖表的互動性，支援不同時間維度的折線圖切換。
- 在產品列表中實現圖片縮圖顯示。

**Non-Goals:**
- 不涉及消費者端介面的重大調整。
- 不實作複雜的 OLAP 數據分析。

## Decisions

1. **保固模型欄位擴充 (Override Pattern)**:
   - 在 `Warranty` 模型中新增 `warranty_months` 欄位 (Integer, nullable)。
   - **邏輯調整**: 保固到期日計算邏輯將改為：若 `Warranty.warranty_months` 有值則優先使用，否則使用 `Product.warranty_months`。
   - Rationale: 這允許管理員在不修改產品預設值的情況下，為特定消費者延長保固。

2. **引進 Plotly 繪圖庫**:
   - 在 `requirements.txt` 中新增 `plotly`。
   - 使用 `plotly.express.line` 替換 `st.bar_chart`。
   - Rationale: Plotly 提供原生的縮放、懸停顯示與時間軸互動功能。

3. **Streamlit 表格配置化 (Column Config)**:
   - 使用 `st.dataframe` 的 `column_config` 參數。
   - 將 `image_url` 欄位配置為 `st.column_config.ImageColumn(label="產品圖片")`。
   - Rationale: 這是 Streamlit 提供的原生方式，效能最佳且開發量小。

4. **數據聚合邏輯**:
   - 擴充後端 `/analytics/warranties-by-month` 端點，使其能支援更細緻的原始數據回傳，由前端利用 Pandas 進行動態的時間聚合（全部、年、月）。

## Risks / Trade-offs

- **[Risk] 資料庫 Schema 異動**: 
  - *Mitigation*: 需再次提醒使用者刪除 `sql_app.db` 以利重新建立架構，或執行 ALTER TABLE。
- **[Risk] 前端計算壓力**: 
  - *Mitigation*: 目前保固數量預期在千筆以內，前端 Pandas 聚合效能無虞。
