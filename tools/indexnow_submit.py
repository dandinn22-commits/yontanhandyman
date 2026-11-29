"""
שליחת כל דפי yonatanhandyman.com ל-IndexNow (Bing, Yandex, Seznam, Naver ועוד).
הרצה: python indexnow_submit.py
דורש: קובץ המפתח מועלה לשורש האתר (public_html).
"""
import json
import re
import urllib.request

HOST = "yonatanhandyman.com"
KEY = "bca92624f6073ec375d94fb0dc5ec5fc"
SITEMAP = f"https://{HOST}/sitemap.xml"

# 1. שליפת כל הכתובות מהמפה
xml = urllib.request.urlopen(SITEMAP, timeout=30).read().decode("utf-8")
urls = re.findall(r"<loc>(.*?)</loc>", xml)
print(f"נמצאו {len(urls)} כתובות במפה")

# 2. שליחה ל-IndexNow
payload = {
    "host": HOST,
    "key": KEY,
    "keyLocation": f"https://{HOST}/{KEY}.txt",
    "urlList": urls,
}
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json; charset=utf-8"},
    method="POST",
)
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print("סטטוס:", r.status, "(200/202 = הצלחה)")
except urllib.error.HTTPError as e:
    print("שגיאה:", e.code, e.read().decode("utf-8", "ignore"))
    print("403 = קובץ המפתח לא נמצא באתר | 422 = כתובת לא שייכת לדומיין")
