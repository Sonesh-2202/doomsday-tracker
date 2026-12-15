# 🎟️ Doomsday Tracker

> **Mission Accomplished!** 🎉  
> **Status:** Completed / Archived — **Got FDFS tickets for the 12:00 AM show!**

An automated ticket tracker built to monitor **Avengers: Doomsday** (Chennai) movie showtimes and send instant Discord alerts when First Day First Show (FDFS), morning, or new theatre listings go live.

---

## 🎯 Outcome

The tracker successfully did its job: **12:00 AM FDFS tickets were secured!**  
Since the goal is complete, this project is now concluded and archived.

---

## 🛠️ What We Built (In Simple Terms)

Instead of manually refreshing booking apps every few minutes, this project automated the whole process:

1. **Checked Multiple Ticket Sources Automatically**  
   `tracker.py` scrapes showtime and theatre listings from:
   - **TicketRadar** (`ticketradar.in`)
   - **Justdial** (`justdial.com`)
   - **District** (`district.in`)
   - *(Plus quick-book links for BookMyShow Main, BookMyShow 3D, District, and PVR/INOX included in every alert.)*

2. **Categorized Showtimes by Priority**  
   Every detected showtime is classified into slots:
   - **FDFS:** Shows before 8:00 AM (including midnight 12:00 AM shows)
   - **MORNING:** Shows between 8:00 AM and 10:30 AM
   - **OTHER:** All remaining showtimes

3. **Tracked What Was Already Seen (`seen_shows.json`)**  
   Saves previously discovered shows and theatres in `seen_shows.json` so we only get alerted on **new** listings—no duplicate spam.

4. **Sent Instant Discord Alerts**  
   Whenever new shows or theatres appear, it sends a formatted Discord webhook message with direct **Tap to Book** links. It also sends a periodic heartbeat (~every 30 minutes) so we know the tracker is still alive.

5. **Ran Automatically on GitHub Actions (`.github/workflows/track.yml`)**  
   A scheduled GitHub Actions workflow runs `tracker.py` on a cron schedule, commits any updates to `seen_shows.json` with `[skip ci]`, and keeps everything running 24/7 without needing a local machine.

---

## 📁 Project Files

- `tracker.py` — Main scraper, showtime classifier, state manager, and Discord notifier.
- `seen_shows.json` — Persisted state of seen shows, known theatres, and last heartbeat timestamp.
- `verify.py` — Helper/verification script for checking state and parsing.
- `requirements.txt` — Python dependencies (`curl_cffi`, `beautifulsoup4`, `requests`).
- `.github/workflows/track.yml` — GitHub Actions workflow for automated scheduled runs.
