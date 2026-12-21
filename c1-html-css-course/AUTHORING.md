# Course maintenance

[Classroom index](README.md) · [Source map](source/OUTLINE.md) · [QA report](QA_REPORT.md)

## Edit the original files

| Work | File or directory |
| --- | --- |
| Number, topic slug, title, topic range and source boundaries | `source/chapters.json` |
| Teaching prose, predictions, observations and interview questions | `textbook/NN-topic.md` |
| Original practice prompts and folded hints | `exercises/NN-topic-practice.md` |
| Exercise identity, source, short paraphrase and stage | `source/exercises.json` |
| Runnable files and their complete teaching listings | `examples/NN-topic/` |
| Answer code and teaching notes | `instructor-private/solutions/` |
| Quick reference text | `textbook/reference/html-css-reference.md` |

Edit the Markdown around the generator markers. Change runnable source first when updating an example. Build replaces generated blocks between the markers, leaves editable prose alone and refreshes the classroom and practice indexes. A slug rename is made once in the chapter map, with the matching topic files and directories moved together. Verify links immediately after a rename. Keep Markdown cross-file links plain. Use ordinary heading slugs for same-file links.

## Build from the course root

Run with Python 3.10 or later. Use `python3` on macOS if that is the installed command. The build and static validation use the standard library only.

```text
python scripts/make_art.py
python scripts/build_course.py
python scripts/check_course.py
```

The combined textbook rebases file links to `output/` and prefixes repeated topic headings for unique in-book navigation. The quick reference also has rebased file links. Publishing is done from the public course folder with the ignored private directory omitted.

## Browser verification

Run `node scripts/check_browser.mjs` from the course root with Node 22 or later and Chrome or Edge installed. Set `COURSE_CHROME` to an executable path if discovery fails. The script starts an isolated headless browser, opens each example and instructor page as local HTML, checks for resource and rendering failures, and runs layout and interaction assertions. Screenshots and machine evidence are written to `.checks/`. Prepare without exposing private solutions on the shared screen.
