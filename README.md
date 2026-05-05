# 雲科大課表 iCalendar 轉換工具

將課表轉換成 `.ics` 檔案，可匯入 Google Calendar、Apple Calendar、手機系統日曆。

## 📋 課表內容（114-2 學期）

| 星期 | 時間 | 課程 |
|------|------|------|
| 週一 | 10:00-12:00 | Python與人工智慧 |
| 週一 | 13:00-16:00 | 演算法 |
| 週二 | 13:00-16:00 | 離散數學 |
| 週三 | 15:00-17:00 | 共同英外語(二) |
| 週四 | 09:00-12:00 | 程式語言 |
| 週四 | 13:00-16:00 | 自然語言處理 |
| 週五 | 09:00-12:00 | 物件導向程式設計 |
| 週五 | 13:00-16:00 | 前端程式設計 |

## 🚀 使用方式

### 前置需求
- Python 3.7 以上

### 執行

```bash
python schedule_to_ical.py
```

輸出 `yuntech_1142_schedule.ics` 檔案。

### 匯入日曆

**Google Calendar**
1. 開啟 Google Calendar → 右上角「設定」
2. 匯入日曆 → 選擇 `yuntech_1142_schedule.ics`
3. 建議建立新日曾容納課表

**Apple Calendar (macOS / iOS)**
1. 開啟 Calendar → 檔案 → 匯入
2. 選取 `.ics` 檔案

**Windows (Outlook)**
1. 開啟 Outlook → 檔案 → 開啟與匯出 → 匯入/匯出
2. 選取 iCalendar (.ics)

## ⚙️ 自訂課表

修改 `schedule_to_ical.py` 中的 `COURSES` 列表：

```python
COURSES = [
    {"day": 1, "periods": "1-2", "name": "課程名稱", "location": "教室"},
    # day: 1=週一, 7=週日
    # periods: "1-2" 表示第1到第2節（可多段： "1-2,4-5"）
    # name: 課程名稱
    # location: 教室（可留空）
]
```

修改 `SEMESTER_START` 與 `SEMESTER_END` 可適用不同學期。

## 📅 學期設定

- **學期開始**：2026/02/16（第一週週一）
- **學期結束**：2026/06/28（最後週日）
- **自動排除**：春節、清明、端午等國定假日

## 📁 輸出格式

- VERSION: 2.0（iCalendar 標準）
- 時區：Asia/Taipei (UTC+8)
- 重複規則：每週重複至學期結束
- 國定假日：自動排除（EXDATE）