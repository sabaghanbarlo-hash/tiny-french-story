#!/usr/bin/env python3
"""Render the daily lessons listed in day-schedule.json and put them in the Reel queue (post-queue.yml posts them)."""
import datetime as dt, json, os, subprocess, sys
done = set(open("day-queued.txt").read().split()) if os.path.exists("day-queued.txt") else set()
now = dt.datetime.now(dt.timezone.utc)
for item in json.load(open("day-schedule.json")):
    name = item["file"][:-4]; stem = "lesson-fr-" + name
    when = dt.datetime.fromisoformat(item["post_at"].replace("Z", "+00:00"))
    if name in done or when - now > dt.timedelta(days=3):
        continue
    if when < now:
        print(f"::warning::{name}: its time has passed, change post_at in day-schedule.json"); continue
    subprocess.run([sys.executable, "scene-reels/lesson_reel.py", "scene-reels/scenes/day/fr/" + item["file"], "-o", "out-day"], check=True)
    for ext in ("mp4", "jpg", "caption.txt"):
        os.replace(f"out-day/{name}.{ext}", f"out-day/{stem}.{ext}")
    subprocess.run([sys.executable, "queue_tool.py", "add", "--stem", stem, "--media-dir", "out-day", "--format", "lesson", "--post-at", item["post_at"]], check=True)
    open("day-queued.txt", "a").write(name + "\n")
