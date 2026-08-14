from __future__ import annotations

import argparse
import re
from pathlib import Path


DEFAULT_PATTERNS = [
    "/" + r"Users/[^\\s)]+",
    r"[A-Z]:\\\\[^\\s)]+",
    r"\\b\\d{4}[-年/]\\d{1,2}[-月/]\\d{1,2}",
    r"\\b\\d{11}\\b",
    r"[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}",
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan a public skill repository for likely private details.")
    parser.add_argument("path", nargs="?", default=".", help="Repository or skill directory to scan.")
    parser.add_argument("--pattern", action="append", default=[], help="Additional regex pattern to flag.")
    args = parser.parse_args()

    root = Path(args.path)
    patterns = [re.compile(p) for p in DEFAULT_PATTERNS + args.pattern]
    allowed_suffixes = {".md", ".py", ".yaml", ".yml", ".txt", ".json"}
    hits: list[tuple[Path, int, str]] = []

    for path in root.rglob("*"):
        if not path.is_file() or path.suffix not in allowed_suffixes:
            continue
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for lineno, line in enumerate(text.splitlines(), 1):
            if any(p.search(line) for p in patterns):
                hits.append((path, lineno, line.strip()))

    for path, lineno, line in hits:
        print(f"{path}:{lineno}: {line}")
    return 1 if hits else 0


if __name__ == "__main__":
    raise SystemExit(main())
