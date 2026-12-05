# St Peter's Science Department homepage

Staff homepage for the St Peter's Faculty of Science: noticeboard, Junior Science, Biology, Chemistry and Physics pages, practicals, unit feedback, PLD, enrichment, and a This week / Next week calendar.

## Files

- `index.html` – the whole site (one page).
- `tools/school_calendar_sync.py` – builds the monthly calendar entries (the five public St Peter's Google Calendars plus the Staff calendar) from Google Calendar (`pip install icalendar recurring-ical-events`).

## Things to know

- Shared posts (noticeboard, events, feedback, practicals, PLD, enrichment and photos) are stored in Firebase (free Spark plan). Only Science staff on the hub's staff list can sign in; the rules are in `firebase/firestore.rules`. See [SETUP.md](SETUP.md). Until it is set up, posts are saved in each person's browser only.
- The whole site sits behind sign-in: nothing shows until a person on the staff list signs in with Google.
- Calendar events (school calendars, Staff calendar, Science meetings) are stored in Firebase, not in this repository. To refresh them, an admin uploads a new calendar file under **Staff access → Upload calendar file**.
