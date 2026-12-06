import os, datetime, requests
from zoneinfo import ZoneInfo
from hijri_converter import Gregorian

tomorrow = datetime.datetime.now(ZoneInfo("Asia/Riyadh")).date() + datetime.timedelta(days=1)
h = Gregorian(tomorrow.year, tomorrow.month, tomorrow.day).to_hijri()

reasons = []
if tomorrow.weekday() == 0:
    reasons.append("الإثنين")
if tomorrow.weekday() == 3:
    reasons.append("الخميس")
# White days: 13, 14, 15 of the Hijri month (skip 13 Dhul Hijjah, Tashreeq)
if h.day in (13, 14, 15) and not (h.month == 12 and h.day == 13):
    reasons.append("الأيام البيض")
# Day of Arafah: 9 Dhul Hijjah
if h.month == 12 and h.day == 9:
    reasons.append("يوم عرفة")
# Tasu'a: 9 Muharram (delete these two lines if you don't want it)
if h.month == 1 and h.day == 9:
    reasons.append("تاسوعاء")
# Ashura: 10 Muharram
if h.month == 1 and h.day == 10:
    reasons.append("يوم عاشوراء")

if reasons:
    msg = f"🌙 تذكير: غداً يوم صيام ({' + '.join(reasons)}). انوِ الصيام ولا تنسَ السحور!"
    url = f"{os.environ['GREEN_URL']}/waInstance{os.environ['GREEN_ID']}/sendMessage/{os.environ['GREEN_TOKEN']}"
    r = requests.post(
        url,
        json={"chatId": os.environ["GROUP_ID"], "message": msg},
        timeout=30,
    )
    print(r.status_code, r.text)
else:
    print("Not a fasting day tomorrow, nothing sent.")
