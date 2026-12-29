"""Adds finished-or-upcoming videos to the posting queue with the next free time slots.
usage: python3 posting/add.py v76 "Short funny hook 🌋" "#volcano #earth #science #learnontiktok #whatif"
Slots (UK time), 3 a day: TikTok 10:00/18:00/23:00, YouTube 12:00/16:00/22:00 (paired)."""
import json, os, sys, re, datetime as D
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
Q = os.path.join(HERE, "queue.json"); q = json.load(open(Q))
v, hook, tags = sys.argv[1], sys.argv[2], sys.argv[3]
title = open(os.path.join(ROOT, "videos", v, "title.txt")).read().strip()
TT = [10, 18, 23]; YT = {10: 12, 18: 16, 23: 22}
last = D.datetime.fromisoformat(max(o["when"] for o in q)); now = D.datetime.now()
base = max(last, now)
day, h = base.date(), base.hour
nxt = [t for t in TT if t > h] if base == last else [t for t in TT if t > h + 1]
if nxt: h = nxt[0]
else: day += D.timedelta(days=1); h = TT[0]
n = max(o["n"] for o in q) + 1
slug = re.sub(r"[^a-z0-9]+", "-", title.lower().replace("what if ", "")).strip("-")
q.append(dict(n=n, file=f"videos/{v}/{title}.mp4", caption=f"{title}? {hook}\n\n{tags}", status="queued",
              when=f"{day}T{h:02d}:00:00", yt_when=f"{day}T{YT[h]:02d}:00:00", yt_title=f"{title}? #shorts",
              repo_path=f"videos/{n}-{slug}.mp4"))
json.dump(q, open(Q, "w"), indent=1, ensure_ascii=False); print("added post", n, title, q[-1]["when"])
