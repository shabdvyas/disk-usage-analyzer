#!/usr/bin/env python3
"""
Disk Usage Analyzer
-------------------
Find out what is eating your disk space. Scans a folder and reports
the total size, the largest subfolders, the biggest files, and a
breakdown by file extension — all in human-readable sizes.

Usage:
    python disk_usage_analyzer.py              # analyze current folder
    python disk_usage_analyzer.py ~/Downloads  # analyze a specific folder
    python disk_usage_analyzer.py . --top 20   # show top 20 entries
"""

import argparse
import os
import sys
from collections import defaultdict


def human_size(num_bytes: int) -> str:
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            return f"{size:.2f} {unit}" if unit != "B" else f"{int(size)} B"
        size /= 1024
    return f"{size:.2f} TB"


def scan(root: str) -> tuple[int, list[tuple[str, int]], list[tuple[str, int]], dict]:
    """Return (total_bytes, folder_sizes, file_sizes, extension_sizes)."""
    total = 0
    folder_sizes: dict[str, int] = defaultdict(int)
    file_sizes: list[tuple[str, int]] = []
    extension_sizes: dict[str, int] = defaultdict(int)
    extension_counts: dict[str, int] = defaultdict(int)

    for dirpath, _dirnames, filenames in os.walk(root):
        for name in filenames:
            path = os.path.join(dirpath, name)
            try:
                size = os.path.getsize(path)
            except OSError:
                continue
            total += size
            file_sizes.append((path, size))
            ext = os.path.splitext(name)[1].lower() or "(no extension)"
            extension_sizes[ext] += size
            extension_counts[ext] += 1
            # Attribute size to each parent folder up to the root
            current = dirpath
            while True:
                folder_sizes[current] += size
                if os.path.abspath(current) == os.path.abspath(root):
                    break
                parent = os.path.dirname(current)
                if parent == current:
                    break
                current = parent

    folders = sorted(folder_sizes.items(), key=lambda x: x[1], reverse=True)
    files = sorted(file_sizes, key=lambda x: x[1], reverse=True)
    extensions = sorted(
        ((ext, extension_sizes[ext], extension_counts[ext]) for ext in extension_sizes),
        key=lambda x: x[1], reverse=True,
    )
    return total, folders, files, extensions


def bar(size: int, total: int, width: int = 30) -> str:
    if total == 0:
        return ""
    filled = int(width * size / total)
    return "#" * filled + "-" * (width - filled)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze disk usage of a folder")
    parser.add_argument("path", nargs="?", default=".",
                        help="Folder to analyze (default: current folder)")
    parser.add_argument("--top", type=int, default=10,
                        help="How many entries to show per section (default: 10)")
    args = parser.parse_args()

    root = os.path.abspath(args.path)
    if not os.path.isdir(root):
        print(f"Error: '{args.path}' is not a folder.")
        sys.exit(1)

    print(f"Scanning {root} ...")
    total, folders, files, extensions = scan(root)
    print(f"\nTotal size: {human_size(total)}  ({len(files)} files)")

    if total == 0:
        print("This folder is empty.")
        return

    print(f"\n--- Top {args.top} folders by size ---")
    for path, size in folders[:args.top]:
        rel = os.path.relpath(path, root)
        label = "." if rel == "." else rel
        print(f"{human_size(size):>10}  [{bar(size, total)}]  {label}")

    print(f"\n--- Top {args.top} files by size ---")
    for path, size in files[:args.top]:
        print(f"{human_size(size):>10}  [{bar(size, total)}]  {os.path.relpath(path, root)}")

    print(f"\n--- Top {args.top} file types by size ---")
    for ext, size, count in extensions[:args.top]:
        print(f"{human_size(size):>10}  [{bar(size, total)}]  {ext} ({count} files)")


if __name__ == "__main__":
    main()
