#!/usr/bin/env python3
"""Sort files in a folder into subfolders by type. Dry run by default.

Usage: python file_organizer.py FOLDER [--apply]
"""
import shutil
import sys
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg", ".heic"},
    "Videos": {".mp4", ".mov", ".mkv", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".m4a", ".ogg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".rtf"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".html", ".css", ".json", ".java", ".c", ".cpp"},
}


def category(path):
    ext = path.suffix.lower()
    for name, exts in CATEGORIES.items():
        if ext in exts:
            return name
    return "Other"


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = Path(sys.argv[1])
    apply = "--apply" in sys.argv
    if not root.is_dir():
        sys.exit(f"Not a folder: {root}")
    for f in sorted(p for p in root.iterdir() if p.is_file()):
        dest = root / category(f) / f.name
        n = 1
        while dest.exists():
            dest = dest.with_name(f"{f.stem}_{n}{f.suffix}")
            n += 1
        print(f"{f.name} -> {dest.relative_to(root)}")
        if apply:
            dest.parent.mkdir(exist_ok=True)
            shutil.move(str(f), str(dest))
    if not apply:
        print("\nDry run only. Re-run with --apply to move files.")


if __name__ == "__main__":
    main()
