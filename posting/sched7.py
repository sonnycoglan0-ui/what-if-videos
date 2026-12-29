# Metricool scheduling helper (runs in the Composio workbench): builds TikTok + YouTube posts for each entry
import json, re
from concurrent.futures import ThreadPoolExecutor
RAW = "https://raw.githubusercontent.com/sonnycoglan0-ui/what-if-videos/main/"
def payload(post, net):
    when = post["when"] if net == "tiktok" else post["yt_when"]
    cap = post["caption"]; tags = re.findall(r"#(\w+)", cap)
    info = {"autoPublish": True, "draft": False, "descendants": [], "firstCommentText": "", "hasNotReadNotes": False,
            "media": [RAW + post["repo_path"]], "mediaAltText": [], "providers": [{"network": net}],
            "publicationDate": {"dateTime": when, "timezone": "Europe/London"}, "shortener": False,
            "smartLinkData": {"ids": []}, "text": cap}
    if net == "tiktok":
        info["tiktokData"] = {"title": cap.replace("\n\n", " "), "disableComment": False, "disableDuet": False, "disableStitch": False,
                              "privacyOption": "PUBLIC_TO_EVERYONE", "commercialContentThirdParty": False,
                              "commercialContentOwnBrand": False, "autoAddMusic": False, "isAigc": True}
    else:
        info["youtubeData"] = {"title": post["yt_title"], "type": "short", "privacy": "public", "tags": tags + ["shorts"],
                               "category": "SCIENCE_TECHNOLOGY", "madeForKids": False, "isAiGeneratedContent": True}
    return {"blogId": "9332795", "date": when + "+00:00", "info": json.dumps(info, ensure_ascii=False)}
def sched(posts, run):
    jobs = [(p, net) for p in posts for net in ("tiktok", "youtube")]
    def one(j):
        p, net = j; r, e = run("METRICOOL_MCP_CREATE_SCHEDULED_POST", payload(p, net))
        try: st = r["data"]["data"]["providers"][0]["status"]
        except Exception: st = "ERR " + str(e or r)[:200]
        return (p["n"], net[0], st)
    with ThreadPoolExecutor(4) as ex: return list(ex.map(one, jobs))
