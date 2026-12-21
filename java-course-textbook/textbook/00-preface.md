# Java Course Complete Textbook

**An original beginner textbook and companion to Bro Code's Java course**

Java baseline: **21**, without preview features. Format: **Markdown**. Edition date: November 14, 2026.

## Attribution and source boundary

This book follows the sequence of [Java Full Course for free ☕ by Bro Code](https://www.youtube.com/watch?v=xTtL8E4LzTQ), published January 2, 2025. The retrieved video duration is twelve hours, with 71 published chapter intervals. The course is an organizational and learning reference; the explanations and Java programs in this book are newly written companion material, not transcripts or reproductions of the creator's program listings. The creator retains rights to the original video.

The English auto-generated captions and published description were retrieved for research. Captions can misrecognize code and technical terms. Chapter boundaries were checked against the description; the whole video has not been visually audited. When the companion adds a correction, a test technique, or material outside the published topics, it is an author supplement. No exact instructor statement or visual action should be inferred from an original example here.

The introduction's captions report JDK 23. This edition uses Java 21 to match the associated beginner training workspace. All complete `.java` examples are compiled with `javac --release 21`. Terminal compilation, primitive ranges, some resource-safety details, sets, lambda/stream material, and testing discussion include supplements. The small snippets in reference tables are syntax fragments, not separately executable programs.

## How to study with the video

Choose a chapter from the contents or a topic from the full navigation table. Its overview gives the verified video range, individual timestamp links, prerequisites, and learning goals. Watch one concept, pause, and predict a small program's behavior before running it. The original companion example may use different names and data than the instructor's demonstration; compare the concepts rather than expecting identical console text.

Read an important example in this order: the problem and contract, the code, a prediction, the supplied sample input/output, and the explanation. The displayed output is standard output only; terminals may additionally echo what you type. If your result differs, first compare inputs, working directory, JDK, and whether you recompiled. Then inspect the earliest statement whose state differs from your prediction.

Learning times are rough reading/coding estimates, excluding the full exercise set and often excluding video time. A beginner may need longer, particularly for references, nested loops, and objects. Treat an unclear prerequisite as a reason to return to an earlier small example, not as a reason to copy a larger solution without understanding it.

## How to use the book independently

The chapters explain the underlying model and include full runnable source. You can read in sequence without watching the video, or use the standalone reference after finishing the foundations. The separate quick reference concentrates on syntax and choices; it assumes you can already explain the terms. Use the longer chapters when a lookup line raises a conceptual question.

Each chapter links to its separate worksheet containing three beginner exercises, two intermediate exercises, and one challenge. The combined book collects those worksheets in a practice appendix. Hints offer a starting point without code. Work independently, record a prediction, run a check, and describe one debugging observation. Instructor answer keys are separate and ignored by Git. They are not embedded in student Markdown outputs. The chapter examples demonstrate concepts and do not implement the training repository's separate student projects.

## Run the examples

Use a terminal in the `java-course-textbook` directory. Verify `java -version` and `javac -version`. The example commands compile into `.java-build`, keeping class files out of source folders:

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/01-your-first-java-program/Welcome.java
java -cp .java-build Welcome
```

These commands work in Windows PowerShell and a macOS terminal with the selected JDK on PATH. Quote any file path containing spaces. Source paths use forward slashes, which these Java tools accept on both systems. Each program has its own public top-level class and conventional main method. Do not compile a source using a newer language feature merely because a newer local JDK accepts it; `--release 21` enforces this edition's language/API target.

File-writing examples create files relative to the process working directory. Run them in a scratch folder or use the supplied validator, which creates temporary working directories. The audio example accepts a WAV path; the fixture generator produces an original short tone and small word lists. Never point a writing example at important files merely to test whether it works.

To run all public checks and rebuild the Markdown edition:

```text
python scripts/make_fixtures.py
python scripts/validate_examples.py
python scripts/build_markdown.py
python scripts/validate_markdown.py
```

On macOS use `python3` if that is the available command. The authoring/build/validation scripts use the Python standard library. Only refreshing YouTube sources requires the separately pinned extraction dependencies. For classroom teaching, begin at the current topic-named chapter: preparation, teaching/examples, linked student practice, then recap. Worksheets link back to that chapter. The build reads editable pages and synchronizes classroom navigation and source/output blocks, then assembles the book with a separate practice appendix and stable anchors. Edit Java files and manifest expectations together when changing a behavior; regenerate rather than hand-editing a duplicated code listing.

## Limits of the demonstrations

Early console examples assume well-formed input to keep the current concept visible. Each chapter states the relevant assumptions and later introduces validation and recovery. Educational monetary examples use small cents or play tokens; the growth model is numerical practice. Audio depends on devices, provider support, and user settings. Timer/thread demonstrations are bounded but do not promise precise real-time scheduling. The alarm requires a running process and uses an explicit local-time policy.

Automated checks verify compilation, selected outputs and state properties, file contents, scheduling termination, and source navigation. They do not prove every possible behavior, audible playback, or identical behavior on untested operating systems. See the project's QA report for the checks actually executed and the remaining limitations.

The aim is practical confidence: build a small feature, explain its state changes, test its boundaries, and know where to look when it fails. Keep your own experiments beside the examples so your changes remain distinct from the validated reference files.
