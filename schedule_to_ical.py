#!/usr/bin/env python3
"""
Yuntech 114-2 Course Schedule to iCalendar (.ics) Converter

Usage:
  python schedule_to_ical.py

Output:
  yuntech_1142_schedule.ics

Semester: 114-2 (Feb 2026 - Jun 2026)
"""

from datetime import datetime, timedelta
import calendar

# ============================================================
# 課表設定（修改這裡即可產生不同學期的 .ics）
# ============================================================

# 學期開始與結束日期（第一週的週一）
SEMESTER_START = datetime(2026, 2, 16)   # 2026/02/16 週一
SEMESTER_END   = datetime(2026, 6, 28)   # 2026/06/28 週日

# 上課時間對照（時段 → 開始/結束時間）
TIME_SLOTS = {
    "1": ("08:00", "09:00"),
    "2": ("09:00", "10:00"),
    "3": ("10:00", "11:00"),
    "4": ("11:00", "12:00"),
    "5": ("12:00", "13:00"),
    "6": ("13:00", "14:00"),
    "7": ("14:00", "15:00"),
    "8": ("15:00", "16:00"),
    "9": ("16:00", "17:00"),
    "A": ("17:00", "18:00"),
    "B": ("18:30", "19:30"),
    "C": ("19:30", "20:30"),
    "D": ("20:30", "21:30"),
}

# 課程設定
# day: 星期幾（1=週一, 7=週日）
# periods: 上課時段（字串，如 "1-2" 或 "6-9"）
# name: 課程名稱
# location: 上課地點（未知請留空字串 ""）
COURSES = [
    # 週一
    {"day": 1, "periods": "1-2", "name": "Python與人工智慧", "location": ""},
    {"day": 1, "periods": "6-8", "name": "演算法",            "location": ""},

    # 週二
    {"day": 2, "periods": "6-8", "name": "離散數學",          "location": ""},

    # 週三
    {"day": 3, "periods": "8-9", "name": "共同英外語(二)",     "location": ""},

    # 週四
    {"day": 4, "periods": "1-3", "name": "程式語言",          "location": ""},
    {"day": 4, "periods": "6-8", "name": "自然語言處理",        "location": ""},

    # 週五
    {"day": 5, "periods": "1-3", "name": "物件導向程式設計",   "location": ""},
    {"day": 5, "periods": "6-8", "name": "前端程式設計",        "location": ""},
]

# 國定假日（台灣 2026 年 - 這些日期的課程不上課）
HOLIDAYS = {
    # 春節
    datetime(2026, 2, 27),
    datetime(2026, 2, 28),
    datetime(2026, 3, 1),
    datetime(2026, 3, 2),
    # 和平紀念日
    datetime(2026, 2, 27),  # 預防性設定（實際為 2/28）
    # 清明連假
    datetime(2026, 4, 3),
    datetime(2026, 4, 4),
    datetime(2026, 4, 5),
    datetime(2026, 4, 6),
    # 端午連假
    datetime(2026, 5, 29),
    datetime(2026, 5, 30),
    datetime(2026, 5, 31),
}

# ============================================================
# iCalendar 格式工廠
# ============================================================

def escape_ical_text(text: str) -> str:
    """逃逸 iCalendar 文字中的特殊字元"""
    return (
        text
        .replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
        .replace("\r", "")
    )

def format_ical_datetime(dt: datetime) -> str:
    """格式化為 iCalendar UTC 時間（YYYYMMDDTHHMMSSZ）"""
    return dt.strftime("%Y%m%dT%H%M%S")

def format_ical_date(dt: datetime) -> str:
    """格式化為 iCalendar 日期（YYYYMMDD）"""
    return dt.strftime("%Y%m%d")

def parse_periods(periods_str: str) -> list[str]:
    """解析時段字串，如 '6-8' → ['6', '7', '8']"""
    result = []
    for part in periods_str.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-")
            result.extend(str(i) for i in range(int(start), int(end) + 1))
        else:
            result.append(part)
    return result

def get_weekday_date(semester_start: datetime, week: int, day: int) -> datetime:
    """取得第 week 週、星期 day 的日期（day: 1=週一, 7=週日）"""
    days_to_add = (week - 1) * 7 + (day - 1)
    return semester_start + timedelta(days=days_to_add)

def make_ical_event(
    course_name: str,
    location: str,
    start_dt: datetime,
    end_dt: datetime,
    uid_suffix: str = "",
    description: str = "",
) -> str:
    """產生單一 VEVENT 區塊"""
    uid = f"yuntech-1142-{course_name}-{uid_suffix}@yuntech.edu.tw"
    uid = uid.replace(" ", "-")
    now = format_ical_datetime(datetime.now())

    lines = [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{now}",
        f"DTSTART:{format_ical_datetime(start_dt)}",
        f"DTEND:{format_ical_datetime(end_dt)}",
        f"SUMMARY:{escape_ical_text(course_name)}",
    ]
    if location:
        lines.append(f"LOCATION:{escape_ical_text(location)}")
    if description:
        lines.append(f"DESCRIPTION:{escape_ical_text(description)}")

    # RRULE：每週重複直到學期結束
    lines.append(
        f"RRULE:FREQ=WEEKLY;UNTIL={format_ical_date(SEMESTER_END + timedelta(days=1))}T235959Z"
    )
    # 排除國定假日
    for holiday in HOLIDAYS:
        lines.append(f"EXDATE:{format_ical_date(holiday)}T{TIME_SLOTS['1'][0].replace(':', '')}0000")

    lines.append("END:VEVENT")
    return "\r\n".join(lines)

# ============================================================
# 主程式
# ============================================================

def generate_ics() -> str:
    """產生完整的 iCalendar 檔案內容"""
    ics_lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Yuntech Schedule Tool//114-2//ZH-TW",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:雲科大 114-2 課表",
        "X-WR-TIMEZONE:Asia/Taipei",
        "X-WR-CALDESC:國立雲林科技大學 114學年度第二學期課表",
        "BEGIN:VTIMEZONE",
        "TZID:Asia/Taipei",
        "BEGIN:STANDARD",
        "TZOFFSETFROM:+0800",
        "TZOFFSETTO:+0800",
        "TZNAME:CST",
        "DTSTART:19700101T000000Z",
        "END:STANDARD",
        "END:VTIMEZONE",
    ]

    total_weeks = (SEMESTER_END - SEMESTER_START).days // 7 + 1

    for idx, course in enumerate(COURSES):
        periods = parse_periods(course["periods"])
        if not periods:
            continue

        # 找出最早和最晚時段
        first_period = min(periods, key=lambda p: int(p) if p.isdigit() else 99)
        last_period = max(periods, key=lambda p: int(p) if p.isdigit() else 0)

        # 取得上課時間（以第一週為基準）
        start_time_str = TIME_SLOTS.get(first_period, ("09:00",))[0]
        end_time_str   = TIME_SLOTS.get(last_period,  ("10:00",))[1]

        start_h, start_m = map(int, start_time_str.split(":"))
        end_h,   end_m   = map(int, end_time_str.split(":"))

        # 建立第一週的基準事件，用 UID 尾碼區分不同課程
        sample_date = get_weekday_date(SEMESTER_START, 1, course["day"])
        sample_start = sample_date.replace(hour=start_h, minute=start_m, second=0)
        sample_end   = sample_date.replace(hour=end_h,   minute=end_m,   second=0)

        # 說明欄位（可自訂）
        desc = f"授課教師：待填寫\\n上課週次：第 1-{total_weeks} 週\\n異動請留意 TronClass 公告"

        event = make_ical_event(
            course_name=course["name"],
            location=course["location"],
            start_dt=sample_start,
            end_dt=sample_end,
            uid_suffix=f"{course['day']}-{course['periods']}",
            description=desc,
        )
        ics_lines.append(event)

    ics_lines.append("END:VCALENDAR")
    return "\r\n".join(ics_lines)

def main():
    print("=" * 50)
    print("  Yuntech 114-2 課表 -> iCalendar  Tool")
    print("=" * 50)
    print(f"  學期：{SEMESTER_START.strftime('%Y/%m/%d')} ~ {SEMESTER_END.strftime('%Y/%m/%d')}")
    print(f"  課程數：{len(COURSES)} 門")
    print(f"  總週數：{(SEMESTER_END - SEMESTER_START).days // 7 + 1} 週")
    print("=" * 50)

    ics_content = generate_ics()
    output_file = "yuntech_1142_schedule.ics"

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(ics_content)

    print(f"\n[OK] 已產生：{output_file}")
    print(f"   共 {ics_content.count('BEGIN:VEVENT')} 筆記住\n")
    print("[i] 匯入方式：")
    print("  Google Calendar：設定 -> 匯入日曆 -> 選擇此檔案")
    print("  Apple Calendar：檔案 -> 匯入 -> 選擇此檔案")
    print("  手機：傳送至手機後點擊開啟")
    print()
    print("[!] 建議：匯入前先建立新日曆，確認無誤後再與主要日曆合併")

if __name__ == "__main__":
    main()