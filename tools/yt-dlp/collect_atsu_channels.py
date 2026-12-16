#!/usr/bin/env python3
"""Metadata-only collector for both Atsu channels and their Punch playlists."""
from __future__ import annotations
import argparse, json, re, shutil, subprocess, sys, time
from pathlib import Path
from typing import Any

CHANNELS = {
    "atsu_main": {
        "name": "あつの気ままLIFE",
        "url": "https://www.youtube.com/@life_is_success",
        "tabs": ("videos", "shorts", "streams", "playlists"),
    },
    "atsu_animals": {
        "name": "あつの動物バンザイ",
        "url": "https://www.youtube.com/@あつの動物バンザイ",
        "tabs": ("videos", "shorts", "streams", "playlists"),
    },
}
SEED_IDS = ("6uXRCSn2W_Y",)
PUNCH_WORDS = re.compile(r"パンチ|punch", re.IGNORECASE)
FIELDS = (
    "id", "title", "description", "upload_date", "release_date", "timestamp",
    "view_count", "duration", "channel", "channel_id", "channel_url",
    "uploader", "uploader_id", "webpage_url", "original_url", "thumbnails",
    "live_status", "availability", "categories", "tags", "playlist",
    "playlist_id", "playlist_title", "playlist_index",
)

def ytdlp_json(url: str, flat: bool = False) -> dict[str, Any]:
    cmd = ["yt-dlp", "--dump-single-json", "--skip-download", "--no-warnings", "--ignore-errors"]
    if flat:
        cmd.append("--flat-playlist")
    cmd.append(url)
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", check=False)
    if not proc.stdout.strip():
        raise RuntimeError(proc.stderr.strip() or f"yt-dlp exited {proc.returncode}")
    data = json.loads(proc.stdout)
    if not isinstance(data, dict):
        raise RuntimeError(f"Unexpected yt-dlp response for {url}")
    return data

def get_id(entry: dict[str, Any]) -> str | None:
    value = entry.get("id")
    if value:
        return str(value)
    url = str(entry.get("url") or entry.get("webpage_url") or "")
    match = re.search(r"(?:v=|youtu\.be/|shorts/)([A-Za-z0-9_-]{11})", url)
    return match.group(1) if match else None

def read_jsonl(path: Path) -> dict[str, dict[str, Any]]:
    records = {}
    if not path.exists():
        return records
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
            if item.get("id"):
                records[str(item["id"])] = item
        except json.JSONDecodeError:
            print(f"WARNING: malformed existing line {line_no}", file=sys.stderr)
    return records

def save_jsonl(path: Path, records: dict[str, dict[str, Any]]) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="\n") as stream:
        for key in sorted(records):
            stream.write(json.dumps(records[key], ensure_ascii=False) + "\n")
    tmp.replace(path)

def add_source(record: dict[str, Any], source: str) -> None:
    sources = record.setdefault("discovered_from", [])
    if source not in sources:
        sources.append(source)

def main() -> int:
    parser = argparse.ArgumentParser(description="Collect metadata from both Atsu channels; never download media.")
    parser.add_argument("--output", default="archive/research/atsu-ytdlp-candidates.jsonl")
    parser.add_argument("--delay", type=float, default=1.2)
    parser.add_argument("--all-videos", action="store_true",
                        help="Fetch metadata for every channel upload, not only Punch-title matches and Punch playlists.")
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--limit-per-tab", type=int, default=0,
                        help="Test limit per tab; 0 means all.")
    parser.add_argument("--no-seeds", action="store_true")
    args = parser.parse_args()
    if not shutil.which("yt-dlp"):
        print("Install yt-dlp with: python -m pip install -U yt-dlp", file=sys.stderr)
        return 2

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    records = read_jsonl(output)
    discovered: dict[str, dict[str, Any]] = {}
    playlists: dict[str, str] = {}
    failures: list[str] = []

    for channel in CHANNELS.values():
        for tab in channel["tabs"]:
            page_url = f"{channel['url'].rstrip('/')}/{tab}"
            print(f"Enumerating {channel['name']} / {tab}", file=sys.stderr)
            try:
                page = ytdlp_json(page_url, flat=True)
            except Exception as exc:
                failures.append(f"{page_url}: {exc}")
                print(f"PAGE ERROR: {page_url}: {exc}", file=sys.stderr)
                continue
            entries = page.get("entries") or []
            if args.limit_per_tab:
                entries = entries[:args.limit_per_tab]
            print(f"  {len(entries)} entries", file=sys.stderr)
            if tab == "playlists":
                for item in entries:
                    title, pid = str(item.get("title") or ""), item.get("id")
                    if pid and PUNCH_WORDS.search(title):
                        playlists[str(pid)] = f"https://www.youtube.com/playlist?list={pid}"
                        print(f"  Punch playlist: {title} ({pid})", file=sys.stderr)
                continue
            for item in entries:
                vid = get_id(item)
                if not vid:
                    continue
                title = str(item.get("title") or "")
                if args.all_videos or PUNCH_WORDS.search(title):
                    lead = discovered.setdefault(vid, {
                        "id": vid, "flat_title": title,
                        "flat_upload_date": item.get("upload_date"),
                        "discovered_from": [],
                    })
                    add_source(lead, page_url)

    for pid, playlist_url in playlists.items():
        print(f"Enumerating Punch playlist {pid}", file=sys.stderr)
        try:
            playlist = ytdlp_json(playlist_url, flat=True)
            title = str(playlist.get("title") or pid)
            for item in playlist.get("entries") or []:
                vid = get_id(item)
                if not vid:
                    continue
                lead = discovered.setdefault(vid, {
                    "id": vid, "flat_title": str(item.get("title") or ""),
                    "flat_upload_date": item.get("upload_date"),
                    "discovered_from": [],
                })
                add_source(lead, f"playlist:{title}:{playlist_url}")
        except Exception as exc:
            failures.append(f"{playlist_url}: {exc}")
            print(f"PLAYLIST ERROR: {playlist_url}: {exc}", file=sys.stderr)

    if not args.no_seeds:
        for vid in SEED_IDS:
            lead = discovered.setdefault(vid, {
                "id": vid, "flat_title": "", "flat_upload_date": None,
                "discovered_from": [],
            })
            add_source(lead, "user-supplied-video")

    print(f"Unique IDs discovered: {len(discovered)}", file=sys.stderr)
    fetched = 0
    for index, (vid, lead) in enumerate(discovered.items(), 1):
        if vid in records and not args.refresh:
            for source in lead["discovered_from"]:
                add_source(records[vid], source)
            continue
        url = f"https://www.youtube.com/watch?v={vid}"
        try:
            detail = ytdlp_json(url)
            record = {field: detail.get(field) for field in FIELDS if field in detail}
            record.update({
                "id": vid,
                "video_url": detail.get("webpage_url") or url,
                "flat_title": lead.get("flat_title"),
                "flat_upload_date": lead.get("flat_upload_date"),
                "discovered_from": list(lead.get("discovered_from", [])),
            })
            records[vid] = record
            fetched += 1
            print(f"[{index}/{len(discovered)}] {vid} | {str(detail.get('title') or '')[:100]}", file=sys.stderr)
        except Exception as exc:
            failures.append(f"{vid}: {exc}")
            print(f"VIDEO ERROR: {vid}: {exc}", file=sys.stderr)
        if args.delay > 0:
            time.sleep(args.delay)
        save_jsonl(output, records)

    save_jsonl(output, records)
    output.with_suffix(".failures.txt").write_text(
        "\n".join(failures) + ("\n" if failures else ""), encoding="utf-8"
    )
    print(f"Saved {len(records)} unique records; fetched {fetched}; failures {len(failures)}.", file=sys.stderr)
    print("No video/audio media downloaded.", file=sys.stderr)
    return 0 if not failures else 1

if __name__ == "__main__":
    raise SystemExit(main())
