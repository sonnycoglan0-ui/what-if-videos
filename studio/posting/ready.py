"""Step 1 of posting. For every 'queued' post whose video file exists:
copies it into the public video repo (default ../what-if-videos), commits and pushes, then writes
posting/pending.json = list of {n, net, args} ready to pass to the Metricool scheduling tool.
usage: python3 posting/ready.py [path-to-what-if-videos-clone]"""
import json, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); from metricool import payload
REPO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "..", "what-if-videos"))
q = json.load(open(os.path.join(HERE, "queue.json"))); ready = []
for o in q:
    f = os.path.join(ROOT, o["file"])
    if o["status"] != "queued" or not os.path.exists(f): continue
    dst = os.path.join(REPO, o["repo_path"]); os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst): shutil.copy(f, dst)
    ready.append(o)
if ready:
    subprocess.run(["git", "-C", REPO, "add", "-A"]); subprocess.run(["git", "-C", REPO, "commit", "-qm", "Add videos"])
    r = subprocess.run(["git", "-C", REPO, "push", "-q"], capture_output=True, text=True); print("git push exit", r.returncode, r.stderr[-300:])
pend = [{"n": o["n"], "net": net, "args": payload(o, net)} for o in ready for net in ("tiktok", "youtube")]
json.dump(pend, open(os.path.join(HERE, "pending.json"), "w"), indent=1, ensure_ascii=False)
print(f"{len(ready)} videos ready, {len(pend)} posts in posting/pending.json:", [o["n"] for o in ready])
