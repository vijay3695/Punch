#!/usr/bin/env python3
"""Collect public YouTube channel metadata without downloading video files.

Uses yt-dlp's public metadata extractors. Output is JSON Lines so the research
can be reviewed and merged into the Punch Days CSV after checking title and
description dates manually.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


FIELDS = (
    "id", "title", "description", "upload_date", "release_date",
    "timestamp", "view_count", "duration", "channel", "channel_id",
    "channel_url", "uploader", "uploader_id", "webpage_url", "original_url",
    "thumbnails", "live_status", "availability", "categories", "tags",
)


def run_ytdlp(args: list[str]) -> dict[str, Any]:
    proc = subprocess.run(
        ["yt-dlp", *args],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode != 0 and not proc.stdout.strip():
        raise RuntimeError(proc.stderr.strip() or f"yt-dlp exited {proc.returncode}")
    lines = [line for line in proc.stdout.splitlines() if line.strip()]
    if not lines:
        raise RuntimeError("yt-dlp returned no JSON")
    # --dump-single-json returns one object; --dump-json can return one per line.
    try:
        value = json.loads(lines[0])
        if isinstance(value, dict) and "entries" in value:
            return value
        if isinstance(value, dict):
            return value
    except json.JSONDecodeError:
        pass
    raise RuntimeError("Could not parse yt-dlp JSON output")


def compact(record: dict[str, Any], source_url: str) -> dict[str, Any]:
    out = {key: record.get(key) for key in FIELDS if key in record}
    out["source_channel_url"] = source_url
    out["video_url"] = record.get("webpage_url") or (
        f"https://www.youtube.com/watch?v={record['id']}" if record.get("id") else None
    )
    return out


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Index public video titles and metadata; never download video files."
    )
    parser.add_argument("channels", nargs="+", help="YouTube channel /videos or /shorts URLs")
    parser.add_argument("--output", default="punch-channel-research.jsonl")
    parser.add_argument("--delay", type=float, default=1.2, help="Seconds between metadata lookups")
    parser.add_argument("--limit", type=int, default=0, help="Optional per-channel-page limit (0 = all)")
    args = parser.parse_args()

    if not shutil.which("yt-dlp"):
        print("yt-dlp is not installed. Install with: python -m pip install -U yt-dlp", file=sys.stderr)
        return 2

    output = Path(args.output)
    seen: set[str] = set()
    written = 0
    with output.open("a", encoding="utf-8") as stream:
        for channel_url in args.channels:
            print(f"Reading channel page: {channel_url}", file=sys.stderr)
            try:
                page = run_ytdlp([
                    "--flat-playlist", "--dump-single-json", "--skip-download",
                    "--no-warnings", "--ignore-errors", channel_url,
                ])
            except Exception as exc:
                print(f"PAGE ERROR: {channel_url}: {exc}", file=sys.stderr)
                continue

            entries = page.get("entries") or []
            if args.limit:
                entries = entries[:args.limit]
            print(f"Found {len(entries)} entries on this page", file=sys.stderr)

            for entry in entries:
                video_id = entry.get("id")
                if not video_id or video_id in seen:
                    continue
                seen.add(video_id)
                watch_url = entry.get("url") or f"https://www.youtube.com/watch?v={video_id}"
                try:
                    detail = run_ytdlp([
                        "--dump-single-json", "--skip-download", "--no-warnings",
                        "--no-playlist", watch_url,
                    ])
                    record = compact(detail, channel_url)
                    stream.write(json.dumps(record, ensure_ascii=False) + "\n")
                    stream.flush()
                    written += 1
                    title = (detail.get("title") or "")[:100]
                    print(f"[{written}] {video_id} | {title}", file=sys.stderr)
                except Exception as exc:
                    print(f"VIDEO ERROR: {video_id}: {exc}", file=sys.stderr)
                time.sleep(max(0.0, args.delay))

    print(f"Saved {written} video metadata records to {output}", file=sys.stderr)
    print("No video/audio files were downloaded.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
