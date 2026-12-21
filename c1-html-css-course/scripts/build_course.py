"""Refresh lesson navigation, source listings, and public Markdown exports."""
import json
import posixpath
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(\]\()([^)]+)(\))")
HEADING = re.compile(r"^(#{1,6}) (.+)$")
VIDEO = "https://www.youtube.com/watch?v=G3e-cpL7ofc"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def write(path, text):
    destination = ROOT / path
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def records():
    return json.loads(read("source/chapters.json")), json.loads(read("source/exercises.json"))


def key(chapter):
    return f"{chapter['id']:02}-{chapter['slug']}"


def slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def lines_outside_fences(text):
    fenced = False
    for line in text.splitlines():
        if line.startswith("\x60\x60\x60"):
            fenced = not fenced
            yield line, False
        else:
            yield line, not fenced


def update_block(text, name, content):
    start = f"<!-- course:{name} -->"
    end = f"<!-- /course:{name} -->"
    block = start + "\n\n" + content.strip() + "\n\n" + end
    old = re.compile(re.escape(start) + r"(?:\n.*?" + re.escape(end) + r")?", re.S)
    updated, count = old.subn(lambda _: block, text)
    if count != 1:
        raise ValueError(f"Expected one {name} marker, found {count}")
    return updated


def stamp(seconds):
    return f"{seconds // 3600:02}:{seconds // 60 % 60:02}:{seconds % 60:02}"


def video_block(chapter):
    start, end = chapter["start"], chapter["end"]
    rows = [f"[{stamp(start)}]({VIDEO}&t={start}s)–[{stamp(end)}]({VIDEO}&t={end}s) · Source lesson {chapter['id']}."]
    if chapter["id"] == 1:
        rows.append(f"[Introduction]({VIDEO}&t=0s) · 00:00:00–00:01:02.")
    if chapter["id"] == 17:
        rows.append(f"[Outro]({VIDEO}&t=23421s) · 06:30:21–06:31:15.")
    return "<details>\n<summary>Source video</summary>\n\n" + "\n\n".join(rows) + "\n\n</details>"


def listings(chapter):
    directory = ROOT / "examples" / key(chapter)
    blocks = []
    files = sorted(directory.rglob("*.html"), key=lambda p: (p.name != "index.html", p.as_posix()))
    files += sorted(directory.rglob("*.css"))
    if not files or files[0].name != "index.html":
        raise ValueError(f"Missing index.html in {directory}")
    for path in files:
        name = path.relative_to(directory).as_posix()
        relative = "../" + path.relative_to(ROOT).as_posix()
        kind = path.suffix[1:]
        fence = "\x60" * 3
        blocks.append(f"**{name}** [Open canonical source]({relative})\n\n"
                      f"{fence}{kind}\n{path.read_text(encoding='utf-8').rstrip()}\n{fence}")
    return "\n\n".join(blocks)


def worksheet_official(chapter, inventory):
    number = chapter["id"]
    source = inventory["sources"][str(number)]
    exercises = [item for item in inventory["exercises"] if item["lesson"] == number]
    links = " · ".join(f"[Prompt resource {i}]({link})" for i, link in enumerate(source["embeds"], 1))
    heading = ("These are SuperSimpleDev exercise identifiers. The brief descriptions below guide selection. "
               "Open the prompt resources for expected visuals or exact constraints. Stages are companion author choices.\n\n")
    table = ["| Stage | ID | Task in brief |", "| --- | --- | --- |"]
    table.extend(f"| {item['stage']} | {item['id']} | {item['summary']}. |" for item in exercises)
    return heading + links + "\n\n" + "\n".join(table) + "\n\n[Publisher exercise page](" + source["readme"] + ")"


def build_chapter(chapter, inventory):
    entry = key(chapter)
    lesson = f"textbook/{entry}.md"
    worksheet = f"exercises/{entry}-practice.md"
    teaching = read(lesson)
    for name, content in {
        "classroom": "[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**",
        "video": video_block(chapter),
        "listings": listings(chapter),
        "worksheet": f"## Student worksheet\n\n**[Open the student worksheet](../{worksheet})**",
    }.items():
        teaching = update_block(teaching, name, content)
    write(lesson, teaching)
    practice = read(worksheet)
    practice = update_block(practice, "stages", f"[Return to chapter](../{lesson}) · [Beginner](#beginner-tasks) · "
                            "[Intermediate](#intermediate-tasks) · [Challenge](#challenge) · "
                            "[Official practice](#official-practice) · [Discussion](#discussion)")
    write(worksheet, update_block(practice, "official", worksheet_official(chapter, inventory)))


def in_output(path, prefix=None):
    """Rebase one teaching page while creating unique local heading links."""
    text = read(path)
    headings = {}
    for line, outside in lines_outside_fences(text):
        match = HEADING.fullmatch(line) if outside else None
        if match:
            level, title = match.groups()
            scoped = f"{prefix} {title}" if prefix and level != "#" else title
            headings[slug(title)] = (level, scoped)

    def replace(match):
        target = match[2]
        parts = urlsplit(target)
        if parts.scheme:
            return match[0]
        if parts.fragment:
            scoped = headings[parts.fragment][1]
            return f"](#{slug(scoped)})"
        absolute = posixpath.normpath(posixpath.join(posixpath.dirname(path), target))
        return "](" + posixpath.relpath(absolute, "output") + ")"

    output = []
    for line, outside in lines_outside_fences(text):
        if outside and line.startswith("<!--") and "course:" in line:
            continue
        match = HEADING.fullmatch(line) if outside else None
        if match:
            level, scoped = headings[slug(match[2])]
            if prefix:
                level = "#" + level
            line = f"{level} {scoped}"
        elif outside:
            line = LINK.sub(replace, line)
        output.append(line)
    return "\n".join(output)


def build_indexes(chapters, inventory):
    rows = ["| Chapter | Teaching page | Student worksheet |", "| --- | --- | --- |"]
    for chapter in chapters:
        entry = key(chapter)
        rows.append(f"| {chapter['id']:02} | [{chapter['title']}](textbook/{entry}.md) | "
                    f"[Open worksheet](exercises/{entry}-practice.md) |")
    write("README.md", """# HTML and CSS for beginners

Learn how a browser turns a document into a page. Start with one link and build toward an original responsive catalog. The course is in English. Use the chapter as your shared teaching page and open the worksheet in a separate tab.

[Start Chapter 1](textbook/01-html-basics.md) · [One-time setup](SETUP.md) · [Quick reference](output/HTML_CSS_Quick_Reference.md)

## Chapters and worksheets

""" + "\n".join(rows) + """

## Course material

- [Complete textbook](output/HTML_CSS_Complete_Textbook.md) for continuous reading.
- [Runnable example index](examples/README.md) and [practice index](exercises/README.md).
- [Source sequence](source/OUTLINE.md) and [official exercise inventory](source/EXERCISES.md).
- [Instructor access](solutions/README.md), [authoring guide](AUTHORING.md), [progress](PROGRESS.md) and [QA report](QA_REPORT.md).

This original companion follows SuperSimpleDev’s published sequence. [Video](https://www.youtube.com/watch?v=G3e-cpL7ofc) · [Official exercise resources](https://supersimple.dev/courses/html-css-course#exercises)
""")
    write("exercises/README.md", "# Student practice\n\n[Course index](../README.md)\n\n"
          "Open the worksheet, then choose one of its local stages. Use the return link to revisit the chapter.\n\n"
          + "\n".join(f"- [{c['id']:02} {c['title']}]({key(c)}-practice.md)" for c in chapters))
    write("examples/README.md", "# Runnable examples\n\n[Course index](../README.md)\n\n"
          "Open an example's index.html in a normal browser. Keep the course asset folder in place.\n\n"
          + "\n".join(f"- [{c['id']:02} {c['title']}]({key(c)}/index.html)" for c in chapters))
    entries = inventory["exercises"]
    source = ["# Official exercises and coverage", "",
              f"The pinned official repository verifies {len(entries)} exercise IDs across {len(chapters)} lessons. "
              "Chapter and exercise numbers follow the source. Difficulty stages are companion author choices.", "",
              "The creator's course directory advertises 107 exercises. The public repository exposes 103 identifiable "
              "lettered entries, counting 6a, 6b and 6c individually. The observed difference of four is unresolved. "
              "Without verified IDs, the companion records the discrepancy here. [Course directory](https://www.supersimple.dev/courses)", "",
              "Descriptions use the prompt when inspected, or the identifiable behavior of a published solution artifact. "
              "Some first-party MP4 prompts did not initialize in Chrome, and the third lesson 10 prompt image returned AccessDenied. "
              "The corresponding publisher artifacts remain identified below. Checked prompt links are recorded in exercises.json.", ""]
    for chapter in chapters:
        number = chapter["id"]
        entry = key(chapter)
        meta = inventory["sources"][str(number)]
        source.extend([f"## {number:02} {chapter['title']}", "",
                       f"[Chapter](../textbook/{entry}.md) · [Worksheet](../exercises/{entry}-practice.md)"
                       f" · [Official prompt source]({meta['readme']})", "",
                       "| ID | Practice focus | Publisher artifact |", "| --- | --- | --- |"])
        source.extend(f"| {item['id']} | {item['summary']} | [Source]({item['artifact']}) |"
                      for item in entries if item["lesson"] == number)
        source.append("")
    write("source/EXERCISES.md", "\n".join(source))
    if (ROOT / "instructor-private").is_dir():
        write("instructor-private/README.md", "# Private instructor index\n\n"
              "Prepare from this local index with screen sharing stopped. Each chapter key includes its runnable original "
              "practice page, and each review provides guidance for the corresponding publisher exercises.\n\n"
              "| Chapter | Original companion key | Official practice review |\n| --- | --- | --- |\n"
              + "\n".join(f"| {c['id']:02} {c['title']} | [Open key](solutions/{key(c)}-solutions.md) | "
                          f"[Open review](solutions/{key(c)}-official-review.md) |" for c in chapters))


def book_title(chapter):
    return f"{chapter['id']:02} — {chapter['title']}"


def main():
    chapters, inventory = records()
    for chapter in chapters:
        build_chapter(chapter, inventory)
    build_indexes(chapters, inventory)
    book = ["# Complete HTML and CSS textbook",
            "[Course index](../README.md) · [First-time setup](../SETUP.md) · [Quick reference](HTML_CSS_Quick_Reference.md)",
            "## Contents",
            "\n".join(f"- [{c['id']:02} {c['title']}](#{slug(book_title(c))})"
                      for c in chapters),
            *(in_output(f"textbook/{key(c)}.md", f"{c['id']:02}") for c in chapters)]
    write("output/HTML_CSS_Complete_Textbook.md", "\n\n".join(book))
    write("output/HTML_CSS_Quick_Reference.md", in_output("textbook/reference/html-css-reference.md"))
    print(f"Built {len(chapters)} chapters, worksheets, indexes and two exports.")


if __name__ == "__main__":
    main()
