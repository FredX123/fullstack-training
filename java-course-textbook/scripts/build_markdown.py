"""Build classroom-first chapter pages, separate practice sheets, and Markdown books."""
import argparse
import json
import os
from pathlib import Path
import re
from urllib.parse import unquote

from course_paths import chapter_stem, chapter_file, exercise_file, solutions_file
from markdown_navigation import portable_links

ROOT = Path(__file__).resolve().parents[1]


def timecode(value):
    value = int(value)
    return f"{value // 3600:02}:{value % 3600 // 60:02}:{value % 60:02}"


def replace_region(text, name, content):
    pattern = rf"<!-- BEGIN {re.escape(name)} -->.*?<!-- END {re.escape(name)} -->|<!-- {re.escape(name)} -->"
    replacement = f"<!-- BEGIN {name} -->\n{content.strip()}\n<!-- END {name} -->"
    text, count = re.subn(pattern, lambda match: replacement, text, flags=re.S)
    if count != 1:
        raise ValueError(f"Expected one marker for {name}; found {count}")
    return text


def chapter_examples(chapter, manifest):
    prefix = f"examples/{chapter_stem(chapter)}/"
    return [item for item in manifest["examples"] if item["source"].startswith(prefix)]


def classroom_block(chapter, plan, manifest, text):
    n = chapter["number"]
    data = chapter["classroom"]
    practice = "../" + exercise_file(chapter)
    links = ["[Course index](../README.md)"]
    if n > 1:
        links.insert(0, f"[Previous: {plan['chapters'][n-2]['title']}]({Path(chapter_file(plan['chapters'][n-2])).name})")
    if n < len(plan["chapters"]):
        links.append(f"[Next: {plan['chapters'][n]['title']}]({Path(chapter_file(plan['chapters'][n])).name})")
    lines = [" · ".join(links), "",
             f"[Topics](#route-{n:02}) · [Examples](#examples-{n:02}) · **[Student worksheet]({practice})** · [Recap](#recap-{n:02})", "",
             f'<a id="prepare-{n:02}"></a>',
             "**Prerequisites:** " + data["prepare"][0], "", "**Prepare for this chapter:**", ""]
    examples = chapter_examples(chapter, manifest)
    for item in data["prepare"][1:]:
        for example in examples:
            name = Path(example["source"]).name
            item = item.replace(name, f"[{name}](../{example['source']})")
        item = item.replace("fixtures/tone.wav", "[tone.wav](../fixtures/tone.wav)").replace("fixtures/words.txt", "[words.txt](../fixtures/words.txt)")
        lines.append("- " + item)
    if n == 1:
        lines += ["", "[First-time environment setup and shared teaching routine](../SETUP.md)"]
    lines += ["", "**Prediction question:** “" + data["prediction"] + "”", "",
              f'<a id="route-{n:02}"></a>', "## Topics and examples", ""]
    for anchor, title in re.findall(r'<a id="(topic-\d{2}-\d{2})"></a>\n## ([^\n]+)', text):
        lines.append(f"- [{title}](#{anchor})")
    lines += ["", "| Example | Code and output on this page | Source |", "| --- | --- | --- |"]
    for item in examples:
        anchor = f"example-{n:02}-{item['class'].lower()}"
        lines.append(f"| {item['class']} | [View example](#{anchor}) | [Open source](../{item['source']}) |")
    lines += ["", "**Demonstration focus:** " + data["demonstration"], ""]
    return "\n".join(lines)


def example_block(key, manifest, chapter=None, first=False):
    item = next(e for e in manifest["examples"] if e["source"] == "examples/" + key)
    case = item["cases"][0]
    code = (ROOT / item["source"]).read_text(encoding="utf-8").rstrip()
    arguments = " ".join(a.replace("{fixtures}", "fixtures") for a in case.get("args", []))
    command = f"java -cp .java-build {item['class']}" + (" " + arguments if arguments else "")
    block = []
    if chapter:
        n = chapter["number"]
        if first:
            block += [f'<a id="examples-{n:02}"></a>', ""]
        block += [f'<a id="example-{n:02}-{item["class"].lower()}"></a>', ""]
    block += [f"### Example: {item['class']}", "", f"**Complete runnable example:** [{Path(key).name}](../examples/{key})", "", "```java", code, "```", "",
              "Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):", "", "```text",
              f"javac --release 21 -encoding UTF-8 -d .java-build examples/{key}"]
    if item["class"] == "TextFiles":
        block += ["mkdir .practice-ch23", "cd .practice-ch23", "java -cp ../.java-build TextFiles"]
    else:
        block.append(command)
    block += ["```"]
    if item["class"] == "TextFiles":
        block += ["", "Execute commands one at a time and supply the input below when prompted. Use an empty `.practice-ch23` folder; choose another empty folder if it already exists. The example writes `exhibits.txt` there. Do not use a folder containing important files."]
    if case.get("stdin"):
        block += ["", "Supply these input lines in order:", "", "```text", case["stdin"].rstrip("\n"), "```"]
    block += ["", "Expected standard output (not including terminal echoes of typed input):", "", "```text", case["stdout"].rstrip("\n"), "```"]
    if item["class"] == "TextFiles":
        block += ["", "After the program finishes and you inspect the file, run `cd ..` to return to the project directory before running other examples."]
    if chapter:
        block += ["", f"[Back to this page's teaching navigation](#route-{chapter['number']:02})"]
    return "\n".join(block)


def sync_worksheet(chapter):
    n = chapter["number"]
    path = ROOT / exercise_file(chapter)
    text = path.read_text(encoding="utf-8")
    tasks = re.findall(rf'<!-- BEGIN task-{n:02}-\d -->\n(.*?)\n<!-- END task-{n:02}-\d -->', text, re.S)
    if not tasks:
        tasks = re.findall(rf'(<a id="exercise-{n:02}-\d"></a>.*?)(?=<a id="exercise-{n:02}-\d"></a>|\Z)', text, re.S)
    if len(tasks) != 6:
        raise ValueError(f"Expected six canonical tasks in {path}")
    lesson = "../" + chapter_file(chapter)
    lines = [f'<a id="worksheet-{n:02}"></a>', f"# Chapter {n:02} exercises — {chapter['title']}", "",
             f"[← Back to this chapter]({lesson}) · [Course index](../README.md)", "",
             "Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.", "",
             f'[Three beginner tasks](#work-{n:02}) · [Two intermediate tasks](#intermediate-{n:02}) · [Challenge](#challenge-{n:02}) · [Discussion and evidence](#discussion-{n:02})', "",
             f'<a id="work-{n:02}"></a>', "## Start here: three beginner tasks", "",
             "1. Create your program in your own practice directory and keep reference examples intact.", "2. State or write the expected result before compiling and running, then compare.",
             "3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.", "",
             "**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.", ""]
    for i, task in enumerate(tasks, 1):
        if i == 4:
            lines += [f"[Review this chapter]({lesson})", "", f'<a id="intermediate-{n:02}"></a>', "## After the basics: two intermediate tasks", ""]
        elif i == 6:
            lines += [f"[Review this chapter]({lesson})", "", f'<a id="challenge-{n:02}"></a>', "## When ready: the challenge", ""]
        # Hint text remains canonical inside the task marker; only display changes.
        task = re.sub(r'^\*\*Hint([^\n]*?):\*\* (.+)$', lambda m: '<details>\n<summary>Show a hint</summary>\n\n**Hint' + m[1] + ':** ' + m[2] + '\n\n</details>', task.strip(), flags=re.M) if '<summary>Show a hint</summary>' not in task else task.strip()
        lines += [f'<!-- BEGIN task-{n:02}-{i} -->', task, f'<!-- END task-{n:02}-{i} -->', ""]
    lines += [f'<a id="discussion-{n:02}"></a>', "## Discuss after practice", "",
              "- " + chapter["classroom"]["prediction"], "- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.",
              "- " + chapter["classroom"]["exit"], "", f"**[Return to this chapter →]({lesson})**", ""]
    result = "\n".join(lines)
    path.write_text(result, encoding="utf-8")
    return result


def rebase_links(text, source, included):
    """Keep links usable when a source page is included in output/ as one book."""
    result, fenced = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if not fenced:
            def replace(match):
                target = match[1]
                if "://" in target or target.startswith("mailto:"):
                    return match[0]
                name, _, fragment = unquote(target).partition("#")
                destination = (source.parent / name).resolve() if name else source.resolve()
                if destination in included:
                    return "](#" + (fragment or included[destination]) + ")"
                if not name:
                    return match[0]
                relative = Path(os.path.relpath(destination, ROOT / "output")).as_posix()
                return "](" + relative + ("#" + fragment if fragment else "") + ")"
            line = re.sub(r"\]\(([^)]+)\)", replace, line)
        result.append(line)
    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-private", action="store_true")
    args = parser.parse_args()
    plan = json.loads((ROOT / "source/textbook_outline.json").read_text(encoding="utf-8"))
    video = json.loads((ROOT / "source/chapters.json").read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / "examples/manifest.json").read_text(encoding="utf-8"))
    included = {(ROOT / "textbook/00-preface.md").resolve(): "preface",
                (ROOT / "textbook/reference/java-reference.md").resolve(): "standalone-reference"}
    for chapter in plan["chapters"]:
        n = chapter["number"]
        included[(ROOT / chapter_file(chapter)).resolve()] = f"chapter-{n:02}"
        included[(ROOT / exercise_file(chapter)).resolve()] = f"worksheet-{n:02}"
    preface = ROOT / "textbook/00-preface.md"
    parts = ['<a id="preface"></a>', rebase_links(preface.read_text(encoding="utf-8").strip(), preface, included), "", '<a id="contents"></a>', "## Contents", ""]
    for chapter in plan["chapters"]:
        parts.append(f"- [{chapter['number']:02}. {chapter['title']}](#chapter-{chapter['number']:02})")
    parts += ["- [Standalone Java reference](#standalone-reference)", "- [Student practice appendix](#practice-appendix)", "", "## Complete video navigation", "",
              "Published boundaries from the course description. End time is the next published start; the last end is 12:00:00.", "",
              "| Video segment | Start | End | Topic | Book chapter |", "| --- | --- | --- | --- | --- |"]
    for i, item in enumerate(video, 1):
        n = next(c["number"] for c in plan["chapters"] if i in c["video_segments"])
        title = re.sub(r"^\d+\.", "", item["title"]).strip()
        parts.append(f"| {i} | [{timecode(item['start_time'])}](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t={int(item['start_time'])}s) | {timecode(item['end_time'])} | [{title}](#video-{i}) | [{n:02}](#chapter-{n:02}) |")
    worksheets = []
    for chapter in plan["chapters"]:
        n = chapter["number"]
        path = ROOT / chapter_file(chapter)
        text = path.read_text(encoding="utf-8")
        text = replace_region(text, "classroom", classroom_block(chapter, plan, manifest, text))
        ids = chapter["video_segments"]
        start, end = video[ids[0] - 1]["start_time"], video[ids[-1] - 1]["end_time"]
        overview = ["<details>", "<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>", "",
                    f"**Video:** {timecode(start)}–{timecode(end)} · **Study:** about {chapter['study_minutes']} minutes, excluding exercises.", "",
                    f"**Prerequisites:** {chapter['prerequisites']}. **Java baseline:** 21.", "", "**Learning goals:**", ""]
        overview += ["- " + section.rstrip(".") + "." for section in chapter["sections"]]
        overview += ["", "**Watch alongside:**", ""]
        for number in ids:
            item = video[number - 1]
            title = re.sub(r"^\d+\.", "", item["title"]).strip()
            overview.append(f"- [{timecode(item['start_time'])} — {title}](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t={int(item['start_time'])}s), [matching section](#video-{number}).")
        overview += ["", "Additional reference details and testing techniques are author supplements, not claimed instructor quotations.", "", "</details>"]
        text = replace_region(text, "overview", "\n".join(overview))
        keys = list(dict.fromkeys(re.findall(r"<!-- (?:BEGIN )?example:([^ >]+)", text)))
        for index, key in enumerate(keys):
            text = replace_region(text, "example:" + key, example_block(key, manifest, chapter, first=index == 0))
        worksheet = sync_worksheet(chapter)
        worksheets.append((ROOT / exercise_file(chapter), worksheet))
        practice = "../" + exercise_file(chapter)
        handoff = [f'<a id="practice-{n:02}"></a>', "## Student practice", "",
                   f"**[Open the student worksheet]({practice})**", "",
                   "The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage."]
        text = replace_region(text, "practice", "\n".join(handoff))
        links = ["[Course index](../README.md)", f"[Student worksheet]({practice})", f"[Back to top](#chapter-{n:02})"]
        if n < len(plan["chapters"]):
            links.append(f"[Next: {plan['chapters'][n]['title']}]({Path(chapter_file(plan['chapters'][n])).name})")
        text = replace_region(text, "navigation", " · ".join(links))
        path.write_text(text, encoding="utf-8")
        parts += ["", "---", "", rebase_links(text.strip(), path, included)]
    reference_path = ROOT / "textbook/reference/java-reference.md"
    reference = reference_path.read_text(encoding="utf-8")
    for key in dict.fromkeys(re.findall(r"<!-- (?:BEGIN )?example:([^ >]+)", reference)):
        block = example_block(key, manifest).replace("](../examples/", "](../../examples/")
        reference = replace_region(reference, "example:" + key, block)
    reference_path.write_text(reference, encoding="utf-8")
    parts += ["", "---", "", rebase_links(reference.strip(), reference_path, included), "", '<a id="practice-appendix"></a>', "# Student practice appendix", "",
              "Each chapter links to its worksheet, also available from the course index. This appendix preserves all 168 exercises for offline reading of the complete book.", ""]
    for chapter in plan["chapters"]:
        parts.append(f"- [{chapter['number']:02}. {chapter['title']}](#worksheet-{chapter['number']:02})")
    for path, worksheet in worksheets:
        parts += ["", "---", "", rebase_links(worksheet, path, included)]
    book = "\n".join(parts) + "\n"
    book = re.sub(r"<!-- (?:BEGIN|END) [^>]+ -->\n?", "", book)
    (ROOT / "output").mkdir(exist_ok=True)
    (ROOT / "output/Java_Course_Complete_Textbook.md").write_text(book, encoding="utf-8")
    quick_path = ROOT / "textbook/reference/quick-reference.md"
    quick = rebase_links(quick_path.read_text(encoding="utf-8"), quick_path, {})
    (ROOT / "output/Java_Quick_Reference.md").write_text(quick + "\n", encoding="utf-8")
    if args.include_private:
        private_parts = ["# Instructor solutions\n\nPrivate answer key; keep outside student distributions.\n"]
        for chapter in plan["chapters"]:
            path = ROOT / solutions_file(chapter)
            text = path.read_text(encoding="utf-8")
            text += "\n```java\n" + path.with_suffix(".java").read_text(encoding="utf-8").rstrip() + "\n```\n"
            private_parts.append(text)
        private_output = ROOT / "instructor-private/output"
        private_output.mkdir(exist_ok=True)
        (private_output / "Java_Instructor_Solutions.md").write_text("\n---\n\n".join(private_parts), encoding="utf-8")
    pages = list(ROOT.glob("*.md"))
    for directory in ["textbook", "exercises", "examples", "solutions", "output"]:
        pages += list((ROOT / directory).rglob("*.md"))
    if args.include_private:
        pages += list((ROOT / "instructor-private").rglob("*.md"))
    for page in pages:
        page.write_text(portable_links(page.read_text(encoding="utf-8-sig")), encoding="utf-8")
    print(f"Built {len(plan['chapters'])} concise chapter pages with IntelliJ-compatible file links and local heading navigation.")


if __name__ == "__main__":
    main()
