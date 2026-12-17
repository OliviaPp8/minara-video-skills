#!/usr/bin/env python3
"""Pull reviewable stills out of a screen recording so feature facts can be checked against the real UI.

One still per settled screen: ffmpeg scene detection finds changes, bursts closer than --gap seconds
(animations, typing, scrolling) collapse to their LAST frame, i.e. the screen once it has settled.
Recordings that barely change fall back to one frame every --every seconds.

Writes into <out_dir>: fNN_<t>s.png, contact.png (numbered overview grid), index.tsv (file, seconds).
Read-only on the recording.

Usage: extract_frames.py <recording> <out_dir> [--threshold 0.05] [--gap 1.0] [--every 2]
"""
import argparse, re, shutil, subprocess, sys
from pathlib import Path


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def contact_sheet(out, rows, cols=4, w=480):
    """Numbered overview grid. Pillow if present (labels), else a plain ffmpeg tile."""
    if not rows:
        return
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        r = (len(rows) + cols - 1) // cols
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-pattern_type", "glob", "-i",
             str(out / "f*_*s.png"), "-vf", f"scale={w}:-2,tile={cols}x{r}:padding=6:color=white",
             "-frames:v", "1", str(out / "contact.png")])
        return
    thumbs = []
    for i, (n, t) in enumerate(rows, 1):
        im = Image.open(out / n).convert("RGB")
        im = im.resize((w, max(1, round(im.height * w / im.width))))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 120, 30], fill=(0, 0, 0))
        d.text((8, 8), f"{i:02d}  {t:.1f}s", fill=(255, 255, 255))
        thumbs.append(im)
    h = max(t.height for t in thumbs); pad = 6
    r = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + pad) + pad, r * (h + pad) + pad), "white")
    for i, t in enumerate(thumbs):
        sheet.paste(t, (pad + (i % cols) * (w + pad), pad + (i // cols) * (h + pad)))
    sheet.save(out / "contact.png")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("recording"); ap.add_argument("out_dir")
    ap.add_argument("--threshold", type=float, default=0.05, help="scene score that counts as a change")
    ap.add_argument("--gap", type=float, default=1.0, help="changes closer than this merge into one")
    ap.add_argument("--every", type=float, default=2.0, help="fallback sampling interval")
    a = ap.parse_args()
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"{tool} is required")
    src, out = Path(a.recording).expanduser(), Path(a.out_dir).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)]).stdout)

    # scene-change timestamps
    log = run(["ffmpeg", "-hide_banner", "-i", str(src), "-vf",
               f"select='gt(scene,{a.threshold})',showinfo", "-f", "null", "-"]).stderr
    changes = [float(t) for t in re.findall(r"pts_time:([0-9.]+)", log)]
    # cluster bursts, keep the settled (last) frame of each; nudge a little past it so the change is complete
    picks, cluster = [0.0], []
    for t in changes:
        if cluster and t - cluster[-1] > a.gap:
            picks.append(min(cluster[-1] + 0.3, dur - 0.05)); cluster = []
        cluster.append(t)
    if cluster:
        picks.append(min(cluster[-1] + 0.3, dur - 0.05))
    picks.append(max(dur - 0.1, 0))  # final state
    picks = sorted({round(p, 2) for p in picks})
    picks = [p for i, p in enumerate(picks) if i == 0 or p - picks[i - 1] >= 0.5]
    if len(picks) < 3:
        n = int(dur // a.every) + 1
        picks = [round(i * a.every, 2) for i in range(n)]

    for old in out.glob("f*_*s.png"):
        old.unlink()
    rows = []
    for i, t in enumerate(picks, 1):
        name = f"f{i:02d}_{t:06.2f}s.png"
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{t}", "-i", str(src),
             "-frames:v", "1", str(out / name)])
        if (out / name).exists():
            rows.append((name, t))
    (out / "index.tsv").write_text("".join(f"{n}\t{t:.2f}\n" for n, t in rows))

    contact_sheet(out, rows)
    print(f"{dur:.1f}s recording -> {len(rows)} stills in {out} (index.tsv, contact.png)")


if __name__ == "__main__":
    main()
