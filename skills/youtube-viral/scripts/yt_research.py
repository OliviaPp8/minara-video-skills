#!/usr/bin/env python3
"""Search recent high-view YouTube videos for a set of queries and tabulate them.

Read-only: uses yt-dlp's public search (no login, no API key), never uploads
or changes anything. Output goes to --out:
  results.json   every unique video with metrics + title features
  results.csv    same, spreadsheet-friendly
  summary.md     top videos, outliers, title-feature stats
  thumbs/ + thumbs_sheet.jpg   thumbnails of the top N (sheet needs ffmpeg)

Usage:
  python3 yt_research.py --out DIR --window month \
      --query "ai trading bot" --query "build trading strategy with ai" [--short]
"""
import argparse, csv, json, os, re, shutil, statistics, subprocess, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

# YouTube search "sp" filters: sort by view count + upload window (+ optional <4 min)
SP = {
    ("week", False): "CAMSAggD", ("month", False): "CAMSAggE", ("year", False): "CAMSAggF",
    ("week", True): "CAMSBAgDGAE", ("month", True): "CAMSBAgEGAE", ("year", True): "CAMSBAgFGAE",
}

def ytdlp_bin(explicit):
    b = explicit or shutil.which("yt-dlp")
    if not b:
        sys.exit("yt-dlp not found. Pass --ytdlp PATH (e.g. a venv in the scratchpad).")
    return b

def run_json(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if p.returncode != 0 or not p.stdout.strip():
        print("WARN:", " ".join(cmd[-1:]), p.stderr.strip().splitlines()[-1:] , file=sys.stderr)
        return None
    return json.loads(p.stdout)

def search(yt, query, window, short, n):
    url = "https://www.youtube.com/results?search_query=%s&sp=%s" % (
        urllib.parse.quote_plus(query), SP[(window, short)])
    d = run_json([yt, "--flat-playlist", "-J", "--playlist-end", str(n), url]) or {}
    out = []
    for e in d.get("entries") or []:
        if e.get("id") and e.get("view_count") is not None:
            e["_query"] = query
            out.append(e)
    return out

def channel_subs(yt, cid):
    d = run_json([yt, "--flat-playlist", "-J", "--playlist-end", "1",
                  "https://www.youtube.com/channel/%s/videos" % cid]) or {}
    return d.get("channel_follower_count")

def features(title):
    t = title or ""
    return {
        "chars": len(t),
        "words": len(t.split()),
        "first_person": bool(re.match(r"^(I|I'm|I've|We|My)\b", t)),
        "how_to": bool(re.search(r"\bhow (to|i)\b", t, re.I)),
        "number": bool(re.search(r"\d", t)),
        "money": bool(re.search(r"[$€£]|\b\d+k\b|\bmillion\b|\bprofit", t, re.I)),
        "year": bool(re.search(r"\b20\d\d\b", t)),
        "brackets": bool(re.search(r"[\(\[]", t)),
        "question": "?" in t,
        "colon_or_pipe": bool(re.search(r"[:|—-]", t)),
        "named_ai": bool(re.search(r"\b(chatgpt|gpt|claude|grok|gemini|deepseek|openai)\b", t, re.I)),
        "test_result": bool(re.search(r"\b(tested|test|results?|review|experiment|challenge|vs)\b", t, re.I)),
        "caps_word": bool(re.search(r"\b[A-Z]{3,}\b", t)),
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", action="append", required=True)
    ap.add_argument("--window", choices=["week", "month", "year"], default="month")
    ap.add_argument("--short", action="store_true", help="only videos under 4 minutes")
    ap.add_argument("--per-query", type=int, default=30)
    ap.add_argument("--min-views", type=int, default=5000)
    ap.add_argument("--top", type=int, default=30, help="rows in summary / thumbnail sheet")
    ap.add_argument("--out", required=True)
    ap.add_argument("--ytdlp")
    ap.add_argument("--max-duration", type=int, default=3600, help="drop longer videos (live streams, podcasts)")
    ap.add_argument("--english", action="store_true", help="drop titles that are mostly non-Latin script")
    ap.add_argument("--no-subs", action="store_true", help="skip channel subscriber lookups")
    a = ap.parse_args()
    yt = ytdlp_bin(a.ytdlp)
    os.makedirs(a.out, exist_ok=True)

    with ThreadPoolExecutor(4) as ex:
        batches = list(ex.map(lambda q: search(yt, q, a.window, a.short, a.per_query), a.query))
    vids = {}
    for b in batches:
        for e in b:
            v = vids.setdefault(e["id"], {
                "id": e["id"], "url": "https://www.youtube.com/watch?v=" + e["id"],
                "title": e.get("title"), "views": e.get("view_count"),
                "duration_s": e.get("duration"), "channel": e.get("channel"),
                "channel_id": e.get("channel_id"), "snippet": (e.get("description") or "").strip(),
                "thumb": "https://i.ytimg.com/vi/%s/mqdefault.jpg" % e["id"], "queries": []})
            v["queries"].append(e["_query"])
    def latin(t):
        letters = [c for c in t or "" if c.isalpha()]
        return not letters or sum(c.isascii() for c in letters) / len(letters) > 0.8
    rows = [v for v in vids.values() if (v["views"] or 0) >= a.min_views
            and (v["duration_s"] or 0) <= a.max_duration and (not a.english or latin(v["title"]))]
    print("found %d unique videos, %d above %d views" % (len(vids), len(rows), a.min_views), file=sys.stderr)

    if not a.no_subs:
        cids = sorted({r["channel_id"] for r in rows if r["channel_id"]})
        with ThreadPoolExecutor(4) as ex:
            subs = dict(zip(cids, ex.map(lambda c: channel_subs(yt, c), cids)))
    else:
        subs = {}
    for r in rows:
        s = subs.get(r["channel_id"])
        r["subs"] = s
        r["views_per_sub"] = round(r["views"] / s, 2) if s else None
        r["is_short"] = (r["duration_s"] or 0) <= 180
        r.update(features(r["title"]))
    rows.sort(key=lambda r: r["views"], reverse=True)

    json.dump(rows, open(os.path.join(a.out, "results.json"), "w"), ensure_ascii=False, indent=1)
    keys = ["views", "subs", "views_per_sub", "duration_s", "title", "channel", "url", "queries", "snippet"]
    with open(os.path.join(a.out, "results.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(keys)
        for r in rows:
            w.writerow([("; ".join(r[k]) if k == "queries" else r[k]) for k in keys])

    def fmt(r):
        d = r["duration_s"] or 0
        return "| %s | %s | %s | %d:%02d | %s | %s |" % (
            f"{r['views']:,}", f"{r['subs']:,}" if r["subs"] else "?",
            r["views_per_sub"] if r["views_per_sub"] is not None else "?",
            d // 60, d % 60, r["title"].replace("|", "\\|"), r["channel"])
    head = "| Views | Subs | Views/Sub | Len | Title | Channel |\n|---|---|---|---|---|---|"
    out = ["# YouTube search results", "",
           "Window: %s · short only: %s · queries: %s" % (a.window, a.short, "; ".join(a.query)),
           "Unique videos ≥ %d views: %d" % (a.min_views, len(rows)), "",
           "## Top by views", head] + [fmt(r) for r in rows[:a.top]]
    outl = sorted([r for r in rows if r["views_per_sub"]], key=lambda r: r["views_per_sub"], reverse=True)
    out += ["", "## Outliers (views ÷ subscribers — beat the channel's own reach)", head] + [fmt(r) for r in outl[:a.top]]
    if rows:
        flags = [k for k in features("").keys() if k not in ("chars", "words")]
        top = rows[:a.top]
        out += ["", "## Title features (top %d vs all)" % len(top), "| Feature | Top share | All share |", "|---|---|---|"]
        for k in flags:
            out.append("| %s | %d%% | %d%% |" % (k, 100 * sum(r[k] for r in top) / len(top), 100 * sum(r[k] for r in rows) / len(rows)))
        out += ["", "Median title length (top): %d chars / %d words" % (
            statistics.median(r["chars"] for r in top), statistics.median(r["words"] for r in top)),
            "Median duration (top): %ds · shorts (≤3 min) in top: %d" % (
            statistics.median((r["duration_s"] or 0) for r in top), sum(r["is_short"] for r in top))]
    open(os.path.join(a.out, "summary.md"), "w").write("\n".join(out) + "\n")

    # thumbnails of the top N, then a contact sheet if ffmpeg exists
    td = os.path.join(a.out, "thumbs"); os.makedirs(td, exist_ok=True)
    for i, r in enumerate(rows[:a.top], 1):
        try:
            urllib.request.urlretrieve(r["thumb"], os.path.join(td, "%02d_%s.jpg" % (i, r["id"])))
        except Exception as ex:
            print("WARN thumb", r["id"], ex, file=sys.stderr)
    if shutil.which("ffmpeg") and os.listdir(td):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-pattern_type", "glob", "-i",
                        os.path.join(td, "*.jpg"), "-vf", "scale=320:180,tile=5x6",
                        "-frames:v", "1", os.path.join(a.out, "thumbs_sheet.jpg")])
    print(os.path.join(a.out, "summary.md"))

if __name__ == "__main__":
    main()
