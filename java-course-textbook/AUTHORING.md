# Authoring and maintenance guide

[Course index](README.md)

Use a chapter page for everyday teaching. This guide covers editing, building and verification; students do not need to run these maintenance steps first.

## Canonical editing locations

| Content | Edit here |
| --- | --- |
| Chapter title, topic filename, learning goals, preparation, prompts and demonstration plan | The chapter's slug, classroom and other fields in source/textbook_outline.json |
| Explanations, diagrams and recap text | Topic-named files under textbook/ |
| Student tasks and hints | Individual task markers in the matching exercises/*-practice.md file |
| Complete Java code and expected behavior | Matching examples/ directory and examples/manifest.json |
| Standalone and quick references | textbook/reference/ |
| Private answer explanations and code | Ignored instructor-private/solutions/*-solutions.md and .java files |

All authored learning content and navigation must be English. The validator checks for Chinese characters in Markdown and authoring sources to catch accidental language regressions.

The course_paths.py helper derives paths from chapter number and slug. When renaming, move matching files/directories and update manifests together.

## Build and validate

From the project directory, using python3 on macOS when needed:

```text
python scripts/analyze_course.py
python scripts/validate_examples.py
python scripts/build_markdown.py
python scripts/validate_markdown.py
```

These commands need Python 3.10+ and JDK 21+, without third-party Python or Java packages. Recreate original fixtures with `python scripts/make_fixtures.py` when needed.

The builder refreshes concise chapter-specific notes and navigation, folded video metadata, source/output examples, practice links, and previous/next navigation. It also refreshes worksheet grouping and return links. Explanations inside lesson-body and tasks inside individual task markers remain editable canonical text. Change actual Java sources rather than only a generated listing or output file.

The combined book keeps local navigation and collects worksheets in an appendix. Links within that book target its own Markdown headings; independent chapter pages use file-only worksheet links. Both reading paths must remain usable.

Private validation and answer assembly:

```text
python scripts/validate_examples.py --include-private
python scripts/build_markdown.py --include-private
python scripts/validate_markdown.py --include-private
```

The ignored combined key is instructor-private/output/Java_Instructor_Solutions.md. Keep a separate private backup.

## Optional source refresh

Saved course sources need no repeated download. Only refreshing them requires the extraction packages pinned in requirements.lock.txt. Install those in a project virtual environment, run scripts/extract_transcript.py, then rerun analysis. The original request is archived at source/request.md, with the later Markdown decision at source/FORMAT_DECISION.md.

Windows example:

```text
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.lock.txt
.venv/Scripts/python.exe scripts/extract_transcript.py
```

On macOS use python3 and .venv/bin/python. Extraction keeps TLS verification enabled, downloads no video/audio, reads no browser cookies and bypasses no access restrictions. Check retrieval status and timestamps; failure does not mean older saved sources are a new successful snapshot.

## Validation boundaries

The [QA report](QA_REPORT.md) and machine reports record actual results. Java checks use isolated temporary working directories, finite input and timeouts. Audio decoding does not prove audible playback. Execution here used Windows; macOS commands are documented. Mermaid display depends on the reader.

## Navigation compatibility rule

Use plain relative file links between documents. Use heading-based anchors only within the current file. The builder normalizes authored links with markdown_navigation.py and resolves stable internal bookkeeping aliases to rendered heading IDs, including repeated headings in the combined book.

Do not add file.md#heading links: IntelliJ IDEA Preview can fail to follow them even when the file and anchor exist. Shared environment and teaching instructions belong in SETUP.md. Chapter pages keep prerequisites, required inputs/resources, a topic/example index and a specific demonstration plan; do not restore a generic five-step teaching routine in every chapter.

Run the regression suite as well as full link validation:

```text
python -m unittest discover -s scripts -p test_markdown_navigation.py
python scripts/validate_markdown.py
```
