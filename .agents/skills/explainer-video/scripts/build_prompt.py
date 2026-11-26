#!/usr/bin/env python3
"""Assemble a configured explainer-video prompt from the 20 style templates."""

import argparse
import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLES_PATH = os.path.join(BASE_DIR, "references", "styles.json")


def dur_text(n: int) -> str:
    m, s = divmod(n, 60)
    if not m:
        return f"{s} seconds"
    parts = f"{m} minute{'s' if m > 1 else ''}"
    if s:
        parts += f" {s} second{'s' if s > 1 else ''}"
    return f"{parts} ({n} seconds)"


def find_style(styles, query: str):
    q = query.strip().lower()
    if q.isdigit():
        idx = int(q)
        for st in styles:
            if st["index"] == idx:
                return st
    for st in styles:
        if st["slug"] == q or st["name"].lower() == q:
            return st
    for st in styles:
        if q in st["slug"] or q in st["name"].lower():
            return st
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Build an explainer video prompt.")
    parser.add_argument("--style", required=True, help="Style index (1-20), slug, or name")
    parser.add_argument("--topic", required=True, help="Topic or prompt description")
    parser.add_argument("--duration", type=int, default=30, help="Duration in seconds (5-600, ignored if --voiceover)")
    parser.add_argument("--storyboard", action="store_true", help="Enable Stage 1 storyboard approval gate")
    parser.add_argument("--voiceover", action="store_true", help="Enable attached MP3 voiceover mode")
    parser.add_argument("--script", default="", help="Optional voiceover transcript text")
    parser.add_argument("--subtitles", action="store_true", help="Generate SRT + optional on-screen subtitles (requires --voiceover)")
    parser.add_argument("--vertical", action="store_true", help="Use 9:16 (1080x1920) instead of 16:9 (1920x1080)")
    parser.add_argument("--no-music", action="store_true", help="Disable Web Audio background music")
    parser.add_argument("--no-sfx", action="store_true", help="Disable Web Audio sound effects")
    parser.add_argument("--out", help="Optional output file path (defaults to stdout)")
    args = parser.parse_args()

    with open(STYLES_PATH, "r", encoding="utf-8") as f:
        styles = json.load(f)

    st = find_style(styles, args.style)
    if not st:
        print(f"Unknown style: {args.style}", file=sys.stderr)
        return 1

    if not args.voiceover and not (5 <= args.duration <= 600):
        print("Duration must be between 5 and 600 seconds.", file=sys.stderr)
        return 1

    template_path = os.path.join(BASE_DIR, st["file"])
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    clean_script = re.sub(r"\s+", " ", args.script.strip()).replace('"', "'")
    mapping = {
        "TOPIC": args.topic.strip(),
        "STORYBOARD": "Enabled" if args.storyboard else "Disabled",
        "VOICEOVER": "Enabled — attached MP3" if args.voiceover else "Disabled",
        "TRANSCRIPT": f'"{clean_script}"' if (args.voiceover and clean_script) else '""',
        "SUBTITLES": "Generate SRT, with optional on-screen display" if (args.voiceover and args.subtitles) else "Disabled",
        "DURATION": "Not used — the runtime follows the attached voiceover's actual decoded length" if args.voiceover else dur_text(args.duration),
        "FORMAT": "Vertical, 9:16" if args.vertical else "Horizontal, 16:9",
        "RESOLUTION": "1080 × 1920" if args.vertical else "1920 × 1080",
        "SFX": "Disabled" if args.no_sfx else "Enabled",
        "MUSIC": "Disabled" if args.no_music else "Enabled",
    }

    rendered = re.sub(r"\{\{(\w+)\}\}", lambda m: mapping.get(m.group(1), m.group(0)), template)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(rendered)
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
