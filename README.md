# 🎟️ Doomsday Tracker

> **Status:** Archived ✅ — **Mission Accomplished (12:00 AM FDFS tickets secured!)**  
> All scheduled runs and Discord alerts have been disabled.

An automated movie ticket tracker built to monitor **Avengers: Doomsday** (Chennai) showtimes and send instant Discord alerts when First Day First Show (FDFS), morning, or new theatre listings went live.

---

## 🏗️ Architecture (For Future Reuse)

This project uses a **serverless, zero-cost polling architecture** powered by GitHub Actions + a JSON state file committed back to the repository:

```
┌──────────────────────┐
│  GitHub Actions      │  (Previously triggered every 15 mins via cron / repository_dispatch)
│  track.yml           │  (Now archived: manual workflow_dispatch only)
└──────────┬───────────┘
           │ runs
           ▼
┌──────────────────────┐
│  tracker.py          │
│  1. Load state       │◄── seen_shows.json
│  2. Scrape sources   │───► TicketRadar, Justdial, District
│  3. Classify slots   │───► FDFS (< 8:00 AM) | MORNING (8:00–10:30 AM) | OTHER
│  4. Diff against     │
│     seen_shows.json  │
│  5. Send Discord     │───► Discord Webhook (urgent alerts + 30-min heartbeat)
│  6. Save state       │───► seen_shows.json
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Git Commit & Push   │  Commits updated seen_shows.json with [skip ci]
└──────────────────────┘
```

### How Each Piece Works

1. **Scheduler (`.github/workflows/track.yml`)**
   - Originally triggered by both GitHub's `schedule` cron (at off-beat minutes `7,22,37,52` to avoid peak drops) and `repository_dispatch` (for external cron services like cron-job.org).
   - Uses `concurrency` (`cancel-in-progress: true`) so overlapping runs never collide on `git push`.
   - **Archived:** Automatic triggers are removed; only `workflow_dispatch` remains.

2. **Scraper & Parser (`tracker.py`)**
   - Fetches showtime pages from multiple aggregators (**TicketRadar**, **Justdial**, **District**) using `curl_cffi` / `requests` and `BeautifulSoup`.
   - Extracts showtimes (`TIME_PATTERN`) and theatre names (`THEATRE_SPLIT`), then classifies each showtime into `FDFS`, `MORNING`, or `OTHER`.

3. **State Persistence (`seen_shows.json`)**
   - Acts as a lightweight database committed directly to the repo.
   - Stores `seen` show keys, `known_theatres`, and `last_heartbeat` so every run only alerts on **newly appeared** shows/theatres.

4. **Alerting (`send_discord`)**
   - Formats urgent embeds with direct **Tap to Book** links (BookMyShow Main, BookMyShow 3D, District, PVR/INOX) and chunks long messages to stay within Discord's 4096-character embed limit.
   - Sends a periodic heartbeat every ~30 minutes (`HEARTBEAT_INTERVAL`) to confirm the tracker is alive.

---

## 📁 Project Files

- `tracker.py` — Main scraper, showtime classifier, state manager, and Discord notifier.
- `seen_shows.json` — Persisted state of seen shows, known theatres, and last heartbeat timestamp.
- `verify.py` — Helper/verification script for checking state and parsing.
- `requirements.txt` — Python dependencies (`curl_cffi`, `beautifulsoup4`, `requests`).
- `.github/workflows/track.yml` — GitHub Actions workflow (archived; automatic triggers disabled).
