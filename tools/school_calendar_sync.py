"""Fetch St Peter's public Google Calendars (ICS) and write one JSON file per month
for the Science Hub's `schoolEvents` db collection.

Usage: python3 -I school_calendar_sync.py OUT_DIR [STAFF_JSON]
Needs: pip install icalendar recurring-ical-events
Writes OUT_DIR/YYYY-MM.json for last month through 13 months ahead.
STAFF_JSON (optional): a JSON list of Staff calendar rows already in hub form
  {"t": title, "s": "YYYY-MM-DD", "tm": "8:15am–9:00am" (timed only), "e": "YYYY-MM-DD" (multi-day only), "loc": place}
  read from the private Staff calendar through the Google Calendar connector.
"""
import datetime as dt, json, os, re, sys, urllib.parse, urllib.request
from zoneinfo import ZoneInfo
import icalendar, recurring_ical_events

TZ = ZoneInfo("Pacific/Auckland")
CALS = {
    "terms": "c_e61ek7tc2c0h3nu60ekl1tehtg@group.calendar.google.com",
    "core": "stpeters.school.nz_oo1e1npaa9819f7r0q54k5vlg4@group.calendar.google.com",
    "curriculum": "stpeters.school.nz_i2vr68smkl0dufgaa4plfbjcp0@group.calendar.google.com",
    "cultural": "stpeters.school.nz_vn0edlsbdm1hf1p70ssj7eathk@group.calendar.google.com",
    "sports": "stpeters.school.nz_v2i1t2742pdprimr4o4nj50urk@group.calendar.google.com",
}

def fmt_time(t):
    h = t.hour % 12 or 12
    return f"{h}:{t.minute:02d}{'am' if t.hour < 12 else 'pm'}"

def main(out, staff_path=None):
    os.makedirs(out, exist_ok=True)
    today = dt.datetime.now(TZ).date()
    start = (today.replace(day=1) - dt.timedelta(days=1)).replace(day=1)
    y, m = start.year, start.month + 14
    end = dt.date(y + (m - 1) // 12, (m - 1) % 12 + 1, 1)
    months, failed = {}, []
    for key, cid in CALS.items():
        url = f"https://calendar.google.com/calendar/ical/{urllib.parse.quote(cid)}/public/basic.ics"
        try:
            raw = urllib.request.urlopen(url, timeout=60).read()
            cal = icalendar.Calendar.from_ical(raw)
        except Exception as e:  # keep going so one broken calendar doesn't blank the rest
            failed.append(f"{key}: {e}"); continue
        for ev in recurring_ical_events.of(cal).between(start, end):
            title = str(ev.get("SUMMARY") or "").strip()
            if not title: continue
            s, e = ev["DTSTART"].dt, ev.get("DTEND").dt if ev.get("DTEND") else None
            row = {"t": title[:160], "c": key}
            if isinstance(s, dt.datetime):
                s = s.astimezone(TZ) if s.tzinfo else s.replace(tzinfo=TZ)
                row["s"] = s.date().isoformat()
                tm = fmt_time(s)
                if isinstance(e, dt.datetime):
                    e = e.astimezone(TZ) if e.tzinfo else e.replace(tzinfo=TZ)
                    if e.date() == s.date() and e > s: tm += "–" + fmt_time(e)
                    elif e.date() > s.date(): row["e"] = e.date().isoformat()
                row["tm"] = tm
            else:
                row["s"] = s.isoformat()
                if isinstance(e, dt.date) and (e - s).days > 1:
                    row["e"] = (e - dt.timedelta(days=1)).isoformat()  # ICS all-day end is exclusive
            loc = str(ev.get("LOCATION") or "").strip()
            if loc: row["loc"] = re.split(r",", loc)[0][:80]
            months.setdefault(row["s"][:7], []).append(row)
    if staff_path:
        try:
            for r in json.load(open(staff_path)):
                if isinstance(r, dict) and isinstance(r.get("t"), str) and re.match(r"^\d{4}-\d{2}-\d{2}$", str(r.get("s", ""))):
                    row = {k: str(r[k])[:160] for k in ("t", "s", "e", "tm", "loc") if r.get(k)}
                    row["c"] = "staff"
                    months.setdefault(row["s"][:7], []).append(row)
        except Exception as e:
            failed.append(f"staff: {e}")
    stamp = int(dt.datetime.now(dt.timezone.utc).timestamp() * 1000)
    d = start
    while d < end:
        k = f"{d.year}-{d.month:02d}"
        evs = sorted(months.get(k, []), key=lambda r: (r["s"], r.get("tm") is not None, r.get("tm", ""), r["t"]))
        json.dump({"month": k, "updatedAt": stamp, "events": evs, "failed": failed},
                  open(os.path.join(out, k + ".json"), "w"), ensure_ascii=False)
        d = dt.date(d.year + d.month // 12, d.month % 12 + 1, 1)
    print("months", sorted(os.listdir(out)), "failed", failed)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
