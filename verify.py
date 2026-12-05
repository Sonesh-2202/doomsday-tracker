import os

# Allow running locally without DISCORD_WEBHOOK_URL set
os.environ.setdefault("DISCORD_WEBHOOK_URL", "https://example.invalid/webhook")

from tracker import scrape_district, scrape_pvr, scrape_ticketradar, time_to_minutes


def _norm(theatre: str) -> str:
    return theatre.split(":")[0].split(",")[0].split("(")[0].strip().lower()


def _index_shows(shows):
    """Map (normalized_theatre_prefix, time) -> list of show dicts."""
    idx = {}
    for s in shows:
        key = (_norm(s["theatre"])[:12], s["time"])
        idx.setdefault(key, []).append(s)
    return idx


def main():
    print("Fetching TicketRadar...")
    tr_shows, tr_err = scrape_ticketradar()
    if tr_err:
        print(f"  [!] TicketRadar error: {tr_err}")
    print(f"  -> {len(tr_shows)} shows across {len({s['theatre'] for s in tr_shows})} theatres")

    print("Fetching District.in (official)...")
    dist_shows, dist_err = scrape_district()
    if dist_err:
        print(f"  [!] District error: {dist_err}")
    print(f"  -> {len(dist_shows)} shows across {len({s['theatre'] for s in dist_shows})} theatres")

    print("Fetching PVR/INOX (official)...")
    pvr_shows, pvr_err = scrape_pvr()
    if pvr_err:
        print(f"  [!] PVR/INOX error: {pvr_err}")
    print(f"  -> {len(pvr_shows)} shows across {len({s['theatre'] for s in pvr_shows})} theatres")

    official_shows = dist_shows + pvr_shows
    official_idx = _index_shows(official_shows)
    tr_idx = _index_shows(tr_shows)

    verified_live = []
    tr_only = []
    for s in tr_shows:
        key = (_norm(s["theatre"])[:12], s["time"])
        if key in official_idx:
            verified_live.append(s)
        else:
            tr_only.append(s)

    official_only = []
    for s in official_shows:
        key = (_norm(s["theatre"])[:12], s["time"])
        if key not in tr_idx:
            official_only.append(s)

    print("\n=== VERIFICATION SUMMARY (DEC 17) ===")
    print(f"Confirmed live on BOTH TicketRadar & Official: {len(verified_live)}")
    print(f"Official-only (not on TicketRadar):            {len(official_only)}")
    print(f"TicketRadar-only (unconfirmed on official):    {len(tr_only)}")

    final_live = official_shows if official_shows else tr_shows
    print(f"\n=== FINAL VERIFIED LIVE SHOWS ({len(final_live)}) ===")
    grouped = {}
    for s in final_live:
        label = f"{s['theatre']} ({s['lang']} - {s['format']})"
        grouped.setdefault(label, []).append(s["time"])

    for label in sorted(grouped):
        times = sorted(set(grouped[label]), key=time_to_minutes)
        print(f"- {label}: {', '.join(times)}")


if __name__ == "__main__":
    main()
