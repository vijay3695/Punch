#!/usr/bin/env python3
"""Collect regular YouTube Videos-tab metadata for HinaLeyi and Atsu.

Metadata only: never downloads video/audio. Shorts tabs are deliberately not
enumerated. Results are staging data and must not be merged into the master CSV
until the filming date and footage eligibility have been reviewed.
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

CHANNELS = [
    {"key": "hinaleyi", "name": "HinaLeyi Official",
     "url": "https://www.youtube.com/channel/UCfsywdnkFhmw-4cb9YZlkkg"},
    {"key": "atsu_main", "name": "あつの気ままLIFE",
     "url": "https://www.youtube.com/channel/UCu5SGJdoj43ATImndDQp4Wg"},
    {"key": "atsu_animals", "name": "あつの動物バンザイ",
     "url": "https://www.youtube.com/channel/UCJlMM8_Ss2Fun58FQsGKzzw"},
]
FIELDS = (
    "id", "title", "description", "upload_date", "release_date", "timestamp",
    "duration", "view_count", "channel", "channel_id", "channel_url",
    "uploader", "uploader_id", "webpage_url", "availability", "live_status",
    "categories", "tags", "thumbnails",
)


def run_ytdlp(url: str, *, flat: bool, timeout: int, retries: int) -> dict[str, Any]:
    command = [
        "yt-dlp", "--dump-single-json", "--skip-download", "--no-warnings",
        "--ignore-errors", "--socket-timeout", "20",
    ]
    if flat:
        command += ["--flat-playlist", "--extractor-retries", str(retries)]
    else:
        command += ["--extractor-retries", str(retries), "--retries", str(retries)]
    command.append(url)
    last_error = ""
    for attempt in range(retries + 1):
        try:
            result = subprocess.run(
                command, capture_output=True, text=True, encoding="utf-8",
                errors="replace", timeout=timeout, check=False,
            )
            if result.stdout.strip():
                value = json.loads(result.stdout)
                if isinstance(value, dict):
                    return value
            last_error = result.stderr.strip() or f"yt-dlp exit {result.returncode}"
        except (subprocess.TimeoutExpired, json.JSONDecodeError, OSError) as exc:
            last_error = str(exc)
        if attempt < retries:
            time.sleep(min(2 ** attempt, 8))
    raise RuntimeError(last_error)


def load_jsonl(path: Path) -> dict[str, dict[str, Any]]:
    data: dict[str, dict[str, Any]] = {}
    if path.exists():
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                item = json.loads(line)
                if item.get("id"):
                    data[str(item["id"])] = item
            except json.JSONDecodeError:
                print(f"WARNING: ignored malformed line {number}", file=sys.stderr)
    return data


def save_jsonl(path: Path, data: dict[str, dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8", newline="\n") as stream:
        for video_id in sorted(data):
            stream.write(json.dumps(data[video_id], ensure_ascii=False) + "\n")
    temporary.replace(path)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="archive/research/phase1_regular_video_metadata.jsonl")
    parser.add_argument("--delay", type=float, default=0.8)
    parser.add_argument("--limit-per-channel", type=int, default=0,
                        help="Small test only; zero means all Videos-tab uploads.")
    parser.add_argument("--timeout", type=int, default=90)
    parser.add_argument("--retries", type=int, default=2)
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()

    if not shutil.which("yt-dlp"):
        print("Install/update yt-dlp: python -m pip install -U yt-dlp", file=sys.stderr)
        return 2

    output = Path(args.output)
    records = load_jsonl(output)
    failures: list[str] = []
    discovered: dict[str, list[dict[str, str]]] = {}

    # Only the Videos tab is enumerated. The Shorts tab is intentionally omitted.
    for channel in CHANNELS:
        tab_url = channel["url"].rstrip("/") + "/videos"
        print(f"Enumerating Videos tab: {channel['name']}", file=sys.stderr)
        try:
            page = run_ytdlp(tab_url, flat=True, timeout=args.timeout, retries=args.retries)
            entries = page.get("entries") or []
            if args.limit_per_channel:
                entries = entries[:args.limit_per_channel]
            print(f"  {len(entries)} Videos-tab entries", file=sys.stderr)
            for entry in entries:
                video_id = str(entry.get("id") or "")
                if len(video_id) != 11:
                    continue
                source = {"channel_key": channel["key"], "channel_name": channel["name"],
                          "channel_url": channel["url"], "tab_url": tab_url}
                discovered.setdefault(video_id, [])
                if source not in discovered[video_id]:
                    discovered[video_id].append(source)
        except Exception as exc:
            failures.append(f"CHANNEL {channel['key']} {tab_url}: {exc}")
            print(f"  PAGE ERROR: {exc}", file=sys.stderr)

    print(f"Unique Videos-tab IDs: {len(discovered)}", file=sys.stderr)
    for number, (video_id, sources) in enumerate(discovered.items(), 1):
        if video_id in records and not args.refresh and records[video_id].get("duration") is not None:
            records[video_id]["discovered_from"] = sources
            continue
        watch_url = f"https://www.youtube.com/watch?v={video_id}"
        try:
            detail = run_ytdlp(watch_url, flat=False, timeout=args.timeout, retries=args.retries)
            record = {field: detail.get(field) for field in FIELDS if field in detail}
            duration = detail.get("duration")
            record.update({
                "id": video_id,
                "video_url": detail.get("webpage_url") or watch_url,
                "discovered_from": sources,
                "source_tab": "Videos",
                "duration_seconds": duration,
                "duration_class": (
                    "under-or-equal-180s-check-tab-membership"
                    if isinstance(duration, (int, float)) and duration <= 180
                    else "over-180s"
                    if isinstance(duration, (int, float))
                    else "duration-unavailable"
                ),
                "archive_stage": "metadata-collected-date-review-pending",
                "shorts_tab_collected": False,
            })
            records[video_id] = record
            print(f"[{number}/{len(discovered)}] {video_id} | {duration}s | "
                  f"{str(detail.get('title') or '')[:100]}", file=sys.stderr)
        except Exception as exc:
            failures.append(f"VIDEO {video_id} {watch_url}: {exc}")
            print(f"[{number}/{len(discovered)}] ERROR {video_id}: {exc}", file=sys.stderr)
        save_jsonl(output, records)
        if args.delay > 0:
            time.sleep(args.delay)

    save_jsonl(output, records)
    output.with_suffix(".failures.txt").write_text(
        "\n".join(failures) + ("\n" if failures else ""), encoding="utf-8"
    )
    print(f"Saved {len(records)} unique IDs; failures: {len(failures)}.", file=sys.stderr)
    print("No media downloaded. Master archive CSV was not modified.", file=sys.stderr)
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
