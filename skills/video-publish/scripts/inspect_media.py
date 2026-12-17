#!/usr/bin/env python3
"""Read local media metadata with ffprobe; never upload, re-encode or modify files."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess
import sys

IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".heic", ".tif", ".tiff"}
VIDEOS = {".mp4", ".mov", ".m4v", ".mkv", ".webm", ".avi"}


def rational(value):
    try:
        return round(float(Fraction(value)), 6)
    except (ValueError, ZeroDivisionError, TypeError):
        return None


def inspect(path, ffprobe):
    result = {
        "path": str(path),
        "kind": "image" if path.suffix.lower() in IMAGES else "video",
        "bytes": path.stat().st_size,
    }
    command = [
        ffprobe, "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate,"
        "r_frame_rate,sample_aspect_ratio,display_aspect_ratio:stream_side_data=rotation",
        "-of", "json", str(path),
    ]
    probe = subprocess.run(command, capture_output=True, text=True, timeout=30)
    if probe.returncode:
        raise ValueError(probe.stderr.strip()[-1000:] or "ffprobe failed")
    raw = json.loads(probe.stdout)
    visual = next((s for s in raw.get("streams", []) if s.get("codec_type") == "video"), None)
    if visual is None:
        raise ValueError("No image/video stream found")
    width, height = visual.get("width", 0), visual.get("height", 0)
    if not width or not height:
        raise ValueError("Missing dimensions")
    ratio = Fraction(width, height)
    result.update({
        "width": width, "height": height,
        "pixel_ratio": f"{ratio.numerator}:{ratio.denominator}",
        "codec": visual.get("codec_name"),
    })
    rotation = next((s["rotation"] for s in visual.get("side_data_list", []) if "rotation" in s), 0)
    if rotation:
        result["rotation_degrees"] = rotation
        result["note"] = "Dimensions above are encoded dimensions; inspect rotated display orientation."
    if result["kind"] == "video":
        result.update({
            "duration_seconds": rational(raw.get("format", {}).get("duration")),
            "avg_fps": rational(visual.get("avg_frame_rate")),
            "nominal_fps": rational(visual.get("r_frame_rate")),
            "sample_aspect_ratio": visual.get("sample_aspect_ratio"),
            "display_aspect_ratio": visual.get("display_aspect_ratio"),
            "audio_codecs": [s.get("codec_name") for s in raw.get("streams", []) if s.get("codec_type") == "audio"],
        })
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", help="Media files or directories (direct children only)")
    args = parser.parse_args()
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        parser.exit(2, "ffprobe is required; no software was installed and no files were modified.\n")
    report = {"files": [], "errors": []}
    candidates = set()
    for given in args.paths:
        path = Path(given).expanduser().resolve()
        try:
            if path.is_dir():
                matched = [p.resolve() for p in path.iterdir() if p.is_file() and p.suffix.lower() in IMAGES | VIDEOS]
                if not matched:
                    raise ValueError("No supported media files in directory (not recursive)")
                candidates.update(matched)
            elif path.is_file() and path.suffix.lower() in IMAGES | VIDEOS:
                candidates.add(path)
            else:
                raise ValueError("Missing file or unsupported file extension")
        except (OSError, ValueError) as exc:
            report["errors"].append({"path": str(path), "error": str(exc)})
    for path in sorted(candidates):
        try:
            report["files"].append(inspect(path, ffprobe))
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            report["errors"].append({"path": str(path), "error": str(exc)})
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
