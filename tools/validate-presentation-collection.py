#!/usr/bin/env python3
"""Validate the pages and local links of a file-per-lesson collection."""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.lang = None
        self.main_count = 0
        self.slides = 0
        self.links = []
        self.lessons = []
        self.assets = []
        self.scripts = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang")
        if tag == "main":
            self.main_count += 1
        if tag == "section" and "data-slide" in attrs:
            self.slides += 1
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
            if "data-lesson" in attrs:
                self.lessons.append(attrs["href"])
        if tag == "link" and attrs.get("href"):
            self.assets.append(attrs["href"])
        if attrs.get("src"):
            self.assets.append(attrs["src"])
            if tag == "script":
                self.scripts.append(attrs["src"])


def check_collection(directory):
    index = directory / "index.html"
    members = set(directory.glob("*.html")) - {index}
    repository = directory.parents[1]
    failures = []

    def resolve(path, ref, *, asset=False):
        url = urlsplit(ref)
        if url.scheme or url.netloc:
            if asset:
                failures.append(f"{path}: remote runtime asset {ref}")
            return None
        if not url.path:
            return None
        target = (path.parent / unquote(url.path)).resolve()
        if url.path.startswith("/") or not target.is_relative_to(repository) or not target.is_file():
            failures.append(f"{path}: missing or non-portable path {ref}")
            return None
        return target

    index_page = Page(index)
    lessons = {resolve(index, ref) for ref in index_page.lessons}
    if not lessons or not lessons <= members:
        failures.append(f"{index}: mark lesson links with data-lesson and keep them in this collection")

    for path in sorted(members | {index}):
        page = index_page if path == index else Page(path)
        if not page.lang or page.main_count != 1:
            failures.append(f"{path}: expected a language and exactly one main element")
        links = {resolve(path, ref) for ref in page.links}
        assets = {ref: resolve(path, ref, asset=True) for ref in page.assets}
        if path == index:
            for missing in sorted(members - links):
                failures.append(f"{index}: missing link to {missing.name}")
            if directory / "sources.md" not in links:
                failures.append(f"{index}: missing link to sources.md")
        elif index not in links:
            failures.append(f"{path}: missing link to the collection index")
        if path in lessons:
            if page.slides != 1:
                failures.append(f"{path}: expected one section with a data-slide marker")
            scripts = (assets[ref] for ref in page.scripts)
            if not any(
                script and re.search(r"\bkey(?:down|up)\b", script.read_text(encoding="utf-8"))
                for script in scripts
            ):
                failures.append(f"{path}: missing local keyboard navigation")
    return failures


if __name__ == "__main__":
    problems = check_collection(Path(sys.argv[1]).resolve())
    for problem in problems:
        print(problem, file=sys.stderr)
    sys.exit(bool(problems))
