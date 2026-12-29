#!/usr/bin/env python3
"""Prepare YouTube jobs in build/youtube/<id>/ {video.mp4, thumb.png, subs.srt, meta.json}. No YouTube access.

  python3 tools/youtube_render.py weekly [--issue 003] [--max-age-days 9]
weekly: renders unuploaded published newsletter newsreels (release asset, sha256-checked).
Fails loudly when no new video is rendered and the newest published issue is stale (> max-age-days).
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import youtube_meta

OUT = os.path.join(ROOT, "build", "youtube")
POSTED = os.path.join(ROOT, "data", "youtube_posted.json")
DEFAULT_MAX_AGE_DAYS = 9


def vtt_to_srt(vtt):
    blocks = [b for b in re.split(r"\n\s*\n", vtt.replace("\r", "").strip()) if "-->" in b]
    out = []
    for i, b in enumerate(blocks, 1):
        lines = b.split("\n")
        k = next(j for j, l in enumerate(lines) if "-->" in l)
        ts = re.sub(r"(\d\d:\d\d)\.(\d{3})", r"\1,\2", lines[k].split(" line:")[0].split(" align:")[0])
        ts = re.sub(r"(?<![\d:])(\d\d:\d\d,\d{3})", r"00:\1", ts)
        out.append(f"{i}\n{ts}\n" + "\n".join(lines[k + 1:]))
    return "\n\n".join(out) + "\n"


def _render_issue(iss):
    jid = f"weekly-{iss['id']}"
    v = iss.get("video")
    if not v:
        sys.exit(f"{jid}: issue has no video entry")
    folder = os.path.join(OUT, jid)
    os.makedirs(folder, exist_ok=True)
    mp4 = os.path.join(folder, "video.mp4")
    urllib.request.urlretrieve(v["url"], mp4)
    h = hashlib.sha256()
    with open(mp4, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    if h.hexdigest() != v["sha256"]:
        sys.exit(f"{jid}: sha256 mismatch")
    src = os.path.join(ROOT, "newsletter", "published", iss["id"])
    shutil.copy(os.path.join(src, v.get("poster", "thumbnail.png")), os.path.join(folder, "thumb.png"))
    captions = None
    if os.path.exists(os.path.join(src, v.get("subs", "subs.vtt"))):
        with open(os.path.join(src, v.get("subs", "subs.vtt")), encoding="utf-8") as sf:
            srt = vtt_to_srt(sf.read())
        with open(os.path.join(folder, "subs.srt"), "w", encoding="utf-8") as df:
            df.write(srt)
        captions = "subs.srt"
    headline = iss["title"].split(": ", 1)[-1]
    meta = youtube_meta.build("weekly", id=jid, issue=iss["id"], number=iss["number"], headline=headline,
                              summary=iss["subtitle"], read_more=f"https://nordiccrypto.no/newsletter/{iss['id']}/",
                              day=dt.date.fromisoformat(iss["date"]), hashtags=("#NordicCrypto", "#Bitcoin", "#Crypto"))
    meta["captions"] = captions
    with open(os.path.join(folder, "meta.json"), "w", encoding="utf-8") as mf:
        json.dump(meta, mf, ensure_ascii=False, indent=1)
    print(f"{jid}: {meta['title']} (publish {meta['publishAt']})")


def weekly(issue_id=None, max_age_days=DEFAULT_MAX_AGE_DAYS, today=None, issues_path=None, posted_path=None):
    issues_file = issues_path or os.path.join(ROOT, "newsletter", "published", "issues.json")
    posted_file = posted_path or POSTED
    with open(issues_file, encoding="utf-8") as f:
        issues = json.load(f)["issues"]
    posted = {}
    if os.path.exists(posted_file):
        with open(posted_file, encoding="utf-8") as pf:
            posted = json.load(pf)
    if issue_id:
        iss = next((i for i in issues if i["id"] == issue_id), None)
        if not iss:
            sys.exit(f"weekly-{issue_id}: issue not found in issues.json")
        jid = f"weekly-{iss['id']}"
        if jid in posted or iss.get("video", {}).get("youtube"):
            sys.exit(f"{jid}: already on YouTube")
        _render_issue(iss)
        return 1

    pending = [i for i in reversed(issues) if i.get("video") and f"weekly-{i['id']}" not in posted and not i["video"].get("youtube")]
    for iss in pending:
        _render_issue(iss)
    if pending:
        return len(pending)

    newest = issues[0]
    jid = f"weekly-{newest['id']}"
    now_day = today or dt.datetime.now(dt.timezone.utc).date()
    age_days = (now_day - dt.date.fromisoformat(newest["date"])).days
    if max_age_days and age_days > max_age_days:
        sys.exit(f"::error::{jid} ({newest['date']}) is {age_days} days old (>{max_age_days}d) and no newer weekly video exists")
    print(f"{jid}: already on YouTube, nothing to render (age {age_days}d)")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["weekly"])
    ap.add_argument("--issue")
    ap.add_argument("--max-age-days", type=int, default=DEFAULT_MAX_AGE_DAYS)
    a = ap.parse_args()
    weekly(a.issue, max_age_days=a.max_age_days)
