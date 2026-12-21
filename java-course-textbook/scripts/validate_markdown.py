"""Check Markdown structure, navigation, source synchronization, and course coverage."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import unquote

from course_paths import chapter_stem, chapter_file, exercise_file
from markdown_navigation import heading_index, preview_link_error

ROOT = Path(__file__).resolve().parents[1]


def outside_fences(text):
    output, fenced = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced:
            output.append(line)
    if fenced:
        raise ValueError("Unclosed code fence")
    return "\n".join(output)


def anchors(text):
    return heading_index(text)[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-private", action="store_true", help="Also check ignored instructor Markdown links")
    args = parser.parse_args()
    errors = []
    plan = json.loads((ROOT / "source/textbook_outline.json").read_text(encoding="utf-8"))
    video = json.loads((ROOT / "source/chapters.json").read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / "examples/manifest.json").read_text(encoding="utf-8"))
    paths = [ROOT / n for n in ["README.md", "SETUP.md", "AUTHORING.md", "OUTLINE.md", "PROGRESS.md", "QA_REPORT.md", "source/README.md", "examples/README.md", "solutions/README.md"]]
    paths += list((ROOT / "textbook").rglob("*.md")) + list((ROOT / "exercises").glob("*.md")) + list((ROOT / "output").glob("*.md"))
    if args.include_private:
        paths += list((ROOT / "instructor-private").rglob("*.md"))
    paths = sorted(set(paths))
    language_paths = set(paths) | set((ROOT / "scripts").glob("*.py")) | set((ROOT / "source").glob("*.md"))
    language_paths |= {ROOT / "source/textbook_outline.json"}
    language_paths |= set((ROOT / "examples").rglob("*.java"))
    if args.include_private:
        language_paths |= set((ROOT / "instructor-private/solutions").glob("*.java"))
    if plan.get("material_language") != "English":
        errors.append("The chapter plan must declare English as the material language")
    chinese = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
    for path in sorted(language_paths):
        content = path.read_text(encoding="utf-8-sig")
        if path.suffix == ".json":
            content = json.dumps(json.loads(content), ensure_ascii=False)
        if chinese.search(content):
            errors.append(f"{path.relative_to(ROOT)}: Chinese text found in English-only materials or authoring sources")
    link_count = 0
    for path in paths:
        text = path.read_text(encoding="utf-8")
        try:
            visible = outside_fences(text)
            ids = re.findall(r'<a id="([^"]+)"></a>', visible)
            if len(ids) != len(set(ids)):
                errors.append(f"{path.relative_to(ROOT)}: duplicate explicit anchors")
        except ValueError as error:
            errors.append(f"{path.relative_to(ROOT)}: {error}")
            continue
        previous_columns = None
        for line in visible.splitlines():
            if line.startswith("|"):
                columns = len(re.findall(r"(?<!\\)\|", line))
                if previous_columns is not None and columns != previous_columns:
                    errors.append(f"{path.relative_to(ROOT)}: inconsistent table columns: {line[:100]}")
                previous_columns = columns
            else:
                previous_columns = None
        for target in re.findall(r"\]\(([^)]+)\)", visible):
            link_count += 1
            if "://" in target or target.startswith("mailto:"):
                continue
            problem = preview_link_error(target, anchors(text))
            if problem:
                errors.append(f"{path.relative_to(ROOT)}: {problem}: {target}")
            file_name, _, fragment = unquote(target).partition("#")
            destination = (path.parent / file_name).resolve() if file_name else path
            if not destination.is_file():
                errors.append(f"{path.relative_to(ROOT)}: missing target {target}")
            elif fragment and fragment not in anchors(destination.read_text(encoding="utf-8")):
                errors.append(f"{path.relative_to(ROOT)}: missing anchor {target}")
    for chapter in plan["chapters"]:
        n = chapter["number"]
        text = (ROOT / chapter_file(chapter)).read_text(encoding="utf-8")
        worksheet = (ROOT / exercise_file(chapter)).read_text(encoding="utf-8")
        if len(re.findall(r"^### \d+\.\d+ — Beginner:", worksheet, re.M)) != 3:
            errors.append(f"Chapter {n}: expected three beginner exercises")
        if len(re.findall(r"^### \d+\.\d+ — Intermediate:", worksheet, re.M)) != 2:
            errors.append(f"Chapter {n}: expected two intermediate exercises")
        if len(re.findall(r"^### \d+\.\d+ — Challenge:", worksheet, re.M)) != 1:
            errors.append(f"Chapter {n}: expected one challenge")
        for number in chapter["video_segments"]:
            if f'<a id="video-{number}"></a>' not in text:
                errors.append(f"Chapter {n}: missing mapped video anchor {number}")
        if any(marker in text for marker in ["<!-- overview -->", "<!-- classroom -->", "<!-- practice -->"]):
            errors.append(f"Chapter {n}: unexpanded content marker")
        if "## Recap and next steps" not in text or "```mermaid" not in text and "| ---" not in text and "```text" not in text:
            errors.append(f"Chapter {n}: missing review or visual/comparison")
        positions = [text.find(f'<a id="{key}-{n:02}"></a>') for key in ["prepare", "teach", "examples", "practice", "recap"]]
        if min(positions) < 0 or positions != sorted(positions):
            errors.append(f"Chapter {n}: classroom order must be preparation, teaching, examples, practice, recap")
        if text.find(f'<a id="prepare-{n:02}"></a>') > text.find("<!-- BEGIN overview -->"):
            errors.append(f"Chapter {n}: preparation must appear before optional source metadata")
        if re.search(r'<a id="exercise-\d{2}-\d"></a>', text):
            errors.append(f"Chapter {n}: exercise tasks should be on the separate worksheet")
        if f'](../{exercise_file(chapter)})' not in text:
            errors.append(f"Chapter {n}: missing file-only worksheet link")
        if f'](../{chapter_file(chapter)})' not in worksheet:
            errors.append(f"Chapter {n}: worksheet missing file-only return link")
        if "## Before you start: preparation" in text or "## Teaching sequence and page navigation" in text:
            errors.append(f"Chapter {n}: repeated generic teaching sections must stay in SETUP.md")
        if "**Prepare for this chapter:**" not in text:
            errors.append(f"Chapter {n}: missing chapter-specific preparation")
        if worksheet.count('<summary>Show a hint</summary>') != 6:
            errors.append(f"Chapter {n}: expected six collapsed hints")
    if list((ROOT / "textbook").glob("[0-9][0-9]-chapter.md")) or list((ROOT / "exercises").glob("chapter[0-9][0-9].md")):
        errors.append("Legacy generic chapter/worksheet filenames remain")
    book = (ROOT / "output/Java_Course_Complete_Textbook.md").read_text(encoding="utf-8")
    quick = (ROOT / "output/Java_Quick_Reference.md").read_text(encoding="utf-8")
    if len(re.findall(r'<a id="chapter-\d{2}"></a>', book)) != 28:
        errors.append("Combined book must have 28 chapter anchors")
    if sorted(map(int, re.findall(r'<a id="video-(\d+)"></a>', book))) != list(range(1, len(video) + 1)):
        errors.append("Combined book must contain all 71 video anchors exactly once")
    expected_exercises = [f"{n:02}-{i}" for n in range(1, 29) for i in range(1, 7)]
    actual_exercises = re.findall(r'<a id="exercise-(\d{2}-\d)"></a>', book)
    if sorted(actual_exercises) != sorted(expected_exercises):
        errors.append("Combined book must contain all 168 exercises exactly once")
    if len(re.findall(r'<a id="q\d{2}"></a>', quick)) != 22:
        errors.append("Quick reference must have 22 lookup sections")
    for item in video:
        url = f"https://www.youtube.com/watch?v=xTtL8E4LzTQ&t={int(item['start_time'])}s"
        if url not in book:
            errors.append(f"Missing verified timestamp link: {item['start_time']}")
    for item in manifest["examples"]:
        key = item["source"][len("examples/"):]
        owner = next((chapter for chapter in plan["chapters"] if key.startswith(chapter_stem(chapter) + "/")), None)
        page = ROOT / (chapter_file(owner) if owner else "textbook/reference/java-reference.md")
        content = page.read_text(encoding="utf-8")
        listing = re.search(rf"<!-- BEGIN example:{re.escape(key)} -->.*?```java\n(.*?)\n```", content, re.S)
        actual = (ROOT / item["source"]).read_text(encoding="utf-8").strip()
        if not listing or listing[1].strip() != actual:
            errors.append(f"Source listing drift: {key}")
        if actual not in book:
            errors.append(f"Combined book missing runnable source: {key}")
    if any(f"class Chapter{n:02}Solutions" in book + quick for n in range(1, 29)) or "Private instructor solutions" in book:
        errors.append("Private solution content leaked into student book")
    if "<!-- example:" in book or "<!-- exercises:" in book:
        errors.append("Unexpanded marker in combined output")
    report = {"status": "passed" if not errors else "failed", "errors": errors, "markdown_files_checked": len(paths),
              "links_checked": link_count, "chapters": 28, "video_segments": len(video), "exercise_count": len(actual_exercises),
              "runnable_listings": len(manifest["examples"]), "mermaid_diagrams": book.count("```mermaid"),
              "textbook_whitespace_tokens": len(book.split()), "quick_reference_whitespace_tokens": len(quick.split()),
              "limitations": ["External links are structurally checked, not all fetched.",
                              "Mermaid source is preserved; rendering depends on the Markdown viewer.",
                              "These counts include code/markup and are not prose-only word counts."]}
    report["classroom_flow_checked"] = 28
    report["separate_worksheets_checked"] = 28
    report["include_private"] = args.include_private
    report["material_language"] = "English"
    report["english_only_files_checked"] = len(language_paths)
    report["preview_navigation_policy"] = "File-only links between documents; Markdown heading links within each document"
    destination = ROOT / ("instructor-private/markdown_validation.json" if args.include_private else "source/markdown_validation.json")
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
