"""Builds the exact arguments for the Metricool 'create scheduled post' tool (METRICOOL_MCP_CREATE_SCHEDULED_POST
via Composio, or Metricool's own MCP). One call per network. Brand blogId 9332795, timezone Europe/London."""
import json, re
BLOG_ID = "9332795"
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
    # Note: dates are UK local time written with +00:00 (fine in winter; in BST use +01:00)
    return {"blogId": BLOG_ID, "date": when + "+00:00", "info": json.dumps(info, ensure_ascii=False)}
