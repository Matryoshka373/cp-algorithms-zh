#!/usr/bin/env python3
"""Check relative Markdown and HTML resource links under src/."""

from __future__ import annotations

import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "src"

INLINE_LINK_RE = re.compile(
    r"!?\\[[^\\]]*\\]\\(\\s*(?:<([^>]+)>|([^\\s)]+))"
)
REFERENCE_RE = re.compile(
    r"^\\s*\\[[^\\]]+\\]:\\s*<?([^\\s>]+)>?",
    re.MULTILINE,
)
HTML_ATTR_RE = re.compile(
    r"""\\b(?:href|src)\\s*=\\s*["']([^"']+)["']""",
    re.IGNORECASE,
)

RESOURCE_EXTENSIONS = {
    ".md", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp",
    ".ico", ".pdf", ".css", ".js", ".json", ".txt", ".woff",
    ".woff2", ".ttf", ".otf", ".mp4", ".webm",
}


def looks_like_local_path(value: str) -> bool:
    """Avoid mistaking math such as [l,r](x) for a Markdown link."""
    if value.startswith(("./", "../", "/")):
        return True
    suffix = Path(urlsplit(value).path).suffix.lower()
    return suffix in RESOURCE_EXTENSIONS


def resolve_target(source: Path, raw_url: str) -> str | None:
    parts = urlsplit(raw_url.strip())
    if parts.scheme or parts.netloc or raw_url.startswith("//"):
        return None
    if not parts.path:
        return None

    path = unquote(parts.path)
    if path.startswith("/"):
        candidate = posixpath.normpath(path.lstrip("/"))
    else:
        relative_to = source.parent.relative_to(DOCS).as_posix()
        candidate = posixpath.normpath(posixpath.join(relative_to, path))

    if candidate == ".":
        return None
    return candidate


def target_exists(candidate: str, files: set[str]) -> bool:
    if candidate in files:
        return True
    if not Path(candidate).suffix and candidate + ".md" in files:
        return True
    if candidate.rstrip("/") + "/index.md" in files:
        return True
    if candidate.rstrip("/") + "/index.html" in files:
        return True
    return False


def main() -> int:
    files = {
        p.relative_to(DOCS).as_posix()
        for p in DOCS.rglob("*")
        if p.is_file()
    }
    markdown = sorted(DOCS.rglob("*.md"))
    broken: list[tuple[str, str, str]] = []
    checked = 0
    images = 0

    for source in markdown:
        text = source.read_text(encoding="utf-8", errors="replace")
        candidates: list[tuple[str, bool]] = []

        for match in INLINE_LINK_RE.finditer(text):
            raw = match.group(1) or match.group(2) or ""
            candidates.append((raw, text[max(0, match.start() - 1):match.start()] == "!"))

        for match in REFERENCE_RE.finditer(text):
            candidates.append((match.group(1), False))

        for match in HTML_ATTR_RE.finditer(text):
            candidates.append((match.group(1), match.group(0).lower().startswith("src")))

        for raw, is_image in candidates:
            raw = raw.strip().strip("<>")
            if not raw or raw.startswith("#"):
                continue
            if not looks_like_local_path(raw):
                continue

            target = resolve_target(source, raw)
            if target is None:
                continue

            checked += 1
            if is_image:
                images += 1
            if not target_exists(target, files):
                broken.append((
                    source.relative_to(ROOT).as_posix(),
                    raw,
                    target,
                ))

    if broken:
        print(f"Found {len(broken)} broken internal/resource link(s):")
        for source, raw, target in broken:
            print(f"  {source}: {raw} -> {target}")
        return 1

    print(
        f"OK: checked {checked} local references in "
        f"{len(markdown)} Markdown files ({images} image/source references)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
