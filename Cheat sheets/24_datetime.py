"""
TOPIC: Dates and times
WHAT:  date, time, datetime, timedelta, time zones
USE:   Deadlines, settlement dates, timestamps in logs and APIs

Store and compare in UTC; convert to local time only for display.
"""
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# === 1. CREATE ===
d = date(2026, 1, 30)
dt = datetime(2026, 1, 30, 14, 5)
print(d)                             # 2026-01-30
print(dt)                            # 2026-01-30 14:05:00
# now: date.today() and datetime.now(timezone.utc)

# === 2. PARTS ===
print(d.year, d.month, d.day)        # 2026 1 30
# weekday(): Monday is 0, so 5 and 6 are the weekend
print(d.weekday())                   # 4

# === 3. FORMAT AND PARSE ===
# strftime(): date to text
print(dt.strftime("%d/%m/%Y %H:%M")) # 30/01/2026 14:05

# strptime(): text to datetime, e.g. a date shown in the UI
print(datetime.strptime("30/01/2026", "%d/%m/%Y").date())  # 2026-01-30

# isoformat() / fromisoformat(): the usual API format
print(dt.isoformat())                # 2026-01-30T14:05:00
print(date.fromisoformat("2026-01-30") == d)  # True

# === 4. ARITHMETIC ===
# timedelta is a length of time.
print(d + timedelta(days=3))         # 2026-02-02
print((date(2026, 3, 1) - d).days)   # 30

# Add business days (skips weekends, not holidays)
def add_business_days(start, days):
    while days > 0:
        start += timedelta(days=1)
        if start.weekday() < 5:
            days -= 1
    return start

print(add_business_days(d, 2))       # 2026-02-03

# === 5. TIME ZONES ===
# An "aware" datetime knows its zone; a "naive" one doesn't.
utc = datetime(2026, 1, 30, 12, 0, tzinfo=timezone.utc)
# astimezone(): same moment, another zone
print(utc.astimezone(ZoneInfo("Europe/Prague")))  # 2026-01-30 13:00:00+01:00

# timestamp(): seconds since 1970, common in APIs and logs
print(int(utc.timestamp()))          # 1769774400

# === 6. GOTCHAS ===
# Comparing naive with aware datetimes raises TypeError.
# %m is month, %M is minutes.
# On Windows, zoneinfo may need: pip install tzdata
