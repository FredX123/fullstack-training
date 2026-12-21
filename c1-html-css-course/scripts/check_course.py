"""Check public and private content, file navigation, source coverage, and repeat builds."""
import json
import re
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

from build_course import ROOT, HEADING, LINK, key, lines_outside_fences, listings, main as build, read, records, slug

LANG_RANGE = re.compile(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\u0400-\u052f\u0600-\u06ff]")


def pages():
    return sorted(p for p in ROOT.rglob("*.md")
                  if not any(part in {".git", ".checks", ".venv"} for part in p.relative_to(ROOT).parts))


def check_markdown(path):
    rel = path.relative_to(ROOT)
    public = "instructor-private" not in rel.parts
    contents = read(rel)
    assert not LANG_RANGE.search(contents), f"Unexpected script in {rel}"
    if public and (rel.parts[0] in {"textbook", "exercises", "examples", "output"} or rel.as_posix() == "README.md"):
        assert "instructor-private/" not in contents, f"Private path exposed in {rel}"
    plain = [line for line, outside in lines_outside_fences(contents) if outside]
    headings = Counter(slug(match[2]) for line in plain if (match := HEADING.fullmatch(line)))
    assert all(count == 1 for count in headings.values()), f"Duplicate Markdown headings in {rel}"
    for line in plain:
        for match in LINK.finditer(line):
            raw = match[2]
            parts = urlsplit(raw)
            if parts.scheme:
                assert parts.scheme in {"https", "http"}, (rel, raw)
                continue
            target, fragment = unquote(parts.path), unquote(parts.fragment)
            assert not (target and fragment), f"IntelliJ cross-file fragment in {rel}: {raw}"
            if fragment:
                assert fragment in headings, f"Missing local heading in {rel}: {raw}"
            if target:
                full = (path.parent / target).resolve()
                assert full.is_file() and full.is_relative_to(ROOT), f"Missing file in {rel}: {raw}"
                assert not public or "instructor-private" not in full.relative_to(ROOT).parts, (rel, raw)


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.paths = []
        self.labels = []
        self.language = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids[attrs["id"]] += 1
        if tag == "html":
            self.language = attrs.get("lang")
        if tag == "label" and "for" in attrs:
            self.labels.append(attrs["for"])
        if tag == "img":
            assert "alt" in attrs, f"Missing alternative text on {attrs.get('src')}"
        for name in {"href", "src"} & attrs.keys():
            self.paths.append(attrs[name])


def check_html(path):
    html = read(path.relative_to(ROOT))
    document = Document()
    document.feed(html)
    assert not LANG_RANGE.search(html), path
    assert html.startswith("<!doctype html>") and document.language == "en", path
    assert all(n == 1 for n in document.ids.values()), f"Duplicate IDs in {path}"
    for label in document.labels:
        assert label in document.ids, (path, label)
    for reference in document.paths:
        parts = urlsplit(reference)
        assert not parts.scheme, f"Remote dependency in {path}"
        if parts.path:
            target = (path.parent / unquote(parts.path)).resolve()
            assert target.is_file() and target.is_relative_to(ROOT), (path, reference)
        if parts.fragment and not parts.path:
            assert unquote(parts.fragment) in document.ids, (path, reference)


def snapshot():
    files = pages() + sorted((ROOT / "examples").rglob("*.html")) + sorted((ROOT / "examples").rglob("*.css"))
    return {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in files}


def main():
    chapters, inventory = records()
    ids = [item["id"] for item in inventory["exercises"]]
    assert len(set(ids)) == len(ids)
    assert [chapter["id"] for chapter in chapters] == list(range(1, 18))
    assert chapters[0]["start"] == 62 and chapters[-1]["end"] == 23421
    assert all(a["end"] == b["start"] and a["start"] < a["end"] for a, b in zip(chapters, chapters[1:]))
    assert "/instructor-private/" in read(".gitignore").splitlines()
    complete = read("output/HTML_CSS_Complete_Textbook.md")
    for chapter in chapters:
        n, entry = chapter["id"], key(chapter)
        teaching = read(f"textbook/{entry}.md")
        practice = read(f"exercises/{entry}-practice.md")
        own = [item for item in inventory["exercises"] if item["lesson"] == n]
        assert len(own) == chapter["repositoryCount"], entry
        assert f"| {n:02} " in read("README.md"), entry
        assert len(re.findall(r"^### C\d+\.\d+ ", practice, re.M)) == 3, entry
        assert practice.count("<summary>Hint</summary>") == 3, entry
        assert all(f"| {item['id']} |" in practice and item["artifact"].startswith("https://github.com/SuperSimpleDev/")
                   for item in own), entry
        assert listings(chapter) in teaching, f"Listing drift in {entry}"
        assert f"../exercises/{entry}-practice.md" in complete, entry
        assert teaching.count(f"](../exercises/{entry}-practice.md)") == 1, entry
        if (ROOT / "instructor-private").exists():
            private_review = read(f"instructor-private/solutions/{entry}-official-review.md")
            assert all(f"\n## {item['id']}\n" in private_review for item in own), entry
            private_key = read(f"instructor-private/solutions/{entry}-solutions.md")
            assert all(f"\n## C{n}.{i} " in private_key for i in range(1, 4)), entry
            assert "private runnable page" not in complete.lower()
    for path in pages():
        check_markdown(path)
    html = sorted((ROOT / "examples").rglob("*.html")) + sorted((ROOT / "instructor-private").rglob("*.html"))
    for path in html:
        check_html(path)
    first = snapshot()
    build()
    assert snapshot() == first, "Working tree differs after rebuild"
    build()
    assert snapshot() == first, "Repeat rebuild differs"
    result = {"markdown": len(pages()), "html": len(html), "official_ids": len(ids),
              "chapters": len(chapters), "repeat_build_identical": True}
    (ROOT / ".checks").mkdir(exist_ok=True)
    (ROOT / ".checks/static-results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
