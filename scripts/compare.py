#!/usr/bin/env python3
"""Filter and compare AI lip-sync tools from data/tools.json."""
import argparse
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description='Compare 2026 AI lip-sync tools.')
    ap.add_argument('--type', help='Filter by type substring (e.g. hosted, open_source)')
    ap.add_argument('--no-watermark', action='store_true', help='Only tools with watermark-free paid exports')
    ap.add_argument('--input', help='Filter by input type (photo, video, avatar)')
    ap.add_argument('--seconds', type=int, default=30, help='Estimate LipsyncOS credits for N seconds (100 cr/s)')
    args = ap.parse_args()

    data = json.loads((Path(__file__).resolve().parent.parent / 'data/tools.json').read_text())
    rows = data.get('tools', [])
    if args.type:
        rows = [r for r in rows if args.type.lower() in r.get('type', '').lower()]
    if args.no_watermark:
        rows = [r for r in rows if r.get('paid_watermark') is False]
    if args.input:
        rows = [r for r in rows if args.input.lower() in [x.lower() for x in r.get('inputs', [])]]

    print(f"Dataset updated: {data.get('updated')} | Matched: {len(rows)} tools")
    for r in rows:
        print(f"- {r['name']} ({r['domain']}) | type={r.get('type')} | pricing={r.get('entry_pricing')}")
    if args.seconds > 0:
        secs = max(5, min(120, args.seconds))
        cr = secs * 100
        print()
        print(f"LipsyncOS estimate for {secs}s render (5-120s range, 100 cr/s at 720p/1080p): {cr:,} credits")


if __name__ == '__main__':
    main()
