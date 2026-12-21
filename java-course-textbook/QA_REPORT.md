# Quality assurance — completed Markdown edition

Last updated: November 15, 2026. Scope: the approved 28-chapter textbook, standalone reference, quick reference, examples, exercises, and private solutions. The user's Markdown instruction supersedes PDF production, pagination, and PDF rendering checks.

## Source evidence and coverage

| Check | Result | Evidence |
| --- | --- | --- |
| Exact course | xTtL8E4LzTQ, Bro Code, Java Full Course for free | source/course_metadata.json |
| Published duration | 43,200 seconds, 12:00:00 | Retrieved metadata |
| Chapter navigation | All 71 starts match the description; contiguous intervals span the duration | source/coverage_report.json |
| Captions | English automatic track, 15,273 ordered segments; each interval has captions | Saved transcript and extraction report |
| Textbook mapping | All 71 segments map once to 28 chapters with matching section anchors | Coverage and Markdown reports |
| Project demonstrations | All 16 starred projects represented with original companion programs | Chapter plan, mapping, and examples |
| Version policy | Introduction captions report JDK 23; examples target Java 21 | Source analysis and preface |
| Supplements | Sets, lambdas/streams, testing, and additional reference details labelled | Chapters and references |

The full description, captions, approved plan, original request, and superseding format decision remain on disk. The final caption cue ends 0.596 seconds past the published duration; navigation uses 12:00:00. Each chapter end uses the next published start, not an inferred sentence boundary.

## Java compilation and execution

Executed on Windows with Python 3.13 and Oracle JDK 21.0.9. The validator rejects unlisted Java source and compiles with --release 21 -encoding UTF-8 -Xlint:all.

| Suite | Compiled sources | Cases passed | Compiler warnings |
| --- | --- | --- | --- |
| Public examples | 34 | 73 / 73 | None |
| Public examples plus private solutions | 62 | 101 / 101 | None |

The 28 private programs group six labelled exercise solutions apiece. All 168 answers therefore have runnable reference implementations. **101 is the number of manifest cases**, not the number of exercises; each private case checks the grouped solution outputs and any assertions within that program.

Checks cover ordinary output, age boundaries, calculator operations and rejections, conversion directions, empty/absent search, quiz scoring, game interactions, reference state, invariant preservation, wrapper/list behavior, actual UTF-8 file contents, word filtering and repeated guesses, empty word lists, WAV decoding and unsupported formats, countdown termination, fixed-clock dates, joined synchronized counters, interruption, alarm target rules, invalid times, silent ringing, and deterministic cancellation. Private checks add the nine rock-paper-scissors pairings, nonadjacent symbol matches, defensive-copy behavior, cleanup under failure, and worker-failure reporting.

Runs use temporary build/work directories, finite input, bounded process timeouts, and selected file-content checks. Output normalization converts CRLF to LF and ignores final newline count, but preserves internal values and spacing. Expected values are stored independently from actual run results. The tone fixture is an original generated 440 Hz signal; no copyrighted music or external Java library is used.

Commands executed from the parent workspace:

```text
python java-course-textbook/scripts/make_fixtures.py
python java-course-textbook/scripts/validate_examples.py
python java-course-textbook/scripts/validate_examples.py --include-private
```

Public results are saved in source/example_validation.json. The combined report is ignored at instructor-private/validation_report.json, keeping private details outside student outputs.

## Markdown build and navigation

The build creates both public outputs and, with --include-private, a separate ignored instructor key. The textbook contains 28 classroom-oriented chapters, a 71-row course table, all 168 exercises in a linked practice appendix, a standalone reference, 34 full runnable listings, and 16 editable Mermaid diagrams. Modular chapter files link to separate worksheets rather than duplicating the task text. The quick reference has 22 linked lookup sections.

The Markdown validator checks:

- Local file targets and internal anchors.
- Closed code fences and consistent table columns.
- Exactly one anchor for each chapter, video segment, and exercise in the combined book.
- Three beginner, two intermediate, and one challenge prompt per worksheet.
- All 71 verified YouTube start URLs and all 22 quick-reference anchors.
- Identical runnable Java listings in source, modular chapters, and combined output.
- No unexpanded include markers or private solution class listings in student outputs.

The final counts and results are recorded in source/markdown_validation.json. The latest machine report records current whitespace-separated item counts, including code and markup. These are not prose-only word counts or fixed page equivalents. Repeated per-exercise evidence instructions were consolidated into worksheet introductions to avoid unnecessary repetition.

Source synchronization and both public outputs were rebuilt and compared by SHA-256: unchanged inputs regenerated **byte for byte**. All script syntax was parsed against Python's 3.10 grammar baseline. The optional extraction environment passed pip's consistency check during setup; Markdown and Java validation use only Python's standard library.

Representative beginning, middle, and final chapter sections and quick-reference navigation were inspected as Markdown source. Boolean-operator pipes in tables are escaped so they do not split columns. Mermaid source is preserved for compatible viewers; diagrams were not rendered in every Markdown application.

## Scope and private materials

Git check-ignore confirms exclusion of private solution source and the combined private key. Local environments, caches, and .java-build are ignored. Student outputs include only public chapters, prompts, examples, and references. No commit, publication, or deployment was performed. The separate student application assignments were not implemented.

## Limitations

- Captions are automatic and can misrecognize code. Chapter excerpts and targeted passages were reviewed; the whole video was not watched end to end, every caption sentence was not audited, and visual-only code was not reconstructed.
- Explanations and examples are original. Alignment does not imply reproduction of every incidental instructor remark. Selected technical contracts were checked against official Java documentation.
- Complete Java source files compile and the listed cases pass. Labelled syntax fragments in references are not individually compiled as standalone programs.
- Early examples assume well-formed input where parsing recovery is outside the current lesson; their explanations state those assumptions.
- WAV inspection verifies decoding. Audible playback, device/volume availability, exact real-time scheduling, and operating-system wake behavior remain unverified. The alarm is a running-process demonstration with a documented time-zone policy.
- Execution was on Windows. macOS commands are documented but were not executed here.
- Mermaid display depends on the viewer. Local navigation was checked structurally; external links were not all fetched. The course source and selected primary technical references were accessed successfully.
- Instructor materials need a separate private backup because ignored answers are absent from student clones.

These limitations do not conceal unfinished chapter, exercise, solution, build, or output deliverables.

## Classroom navigation and topic filenames — revision checks

All 28 teaching pages and worksheets now use shared topic-based paths from `source/textbook_outline.json`. The same chapter stem names the example directory and private answer files; `scripts/course_paths.py` supplies paths to generators and validators. The old-to-new mapping is retained in `source/classroom_rename_map.json` as a migration record, not as a classroom index.

Validation now additionally checks preparation before optional course metadata; preparation → teaching → examples → practice handoff → recap ordering; direct basic/intermediate/challenge/discussion links; worksheet returns to teaching/examples/recap; exactly six folded hints per worksheet; and absence of generic legacy chapter/worksheet files. It checks the rebased navigation in the combined book, as well as the independent pages.

After renaming, public Java validation again passed 73/73 cases and the combined private/public suite passed 101/101 cases, with 62 sources compiled and no compiler warnings. No Java program behavior was changed. A separate `validate_markdown.py --include-private` run checks instructor answer/index links; its report is kept under ignored `instructor-private/markdown_validation.json`. The public report stays in `source/markdown_validation.json`.

The first teaching page and worksheet were inspected in source, including initial preparation, knowledge/example links, the direct practice entry, staged tasks, folded hints, and return links. File-writing preparation and commands were clarified to use an empty scratch folder. All generation remains deterministic; final regeneration evidence and counts are checked with the revised build.

## English-only learning materials

The user clarified that every learning material must be English. All 28 classroom metadata records, shared generator labels, preparation notes, chapter and worksheet navigation, hint summaries, setup/index documents and private instructor navigation have been translated into English. Rebuilding now reads English canonical sources.

Markdown validation checks the English language declaration and scans learner-facing Markdown, instructor Markdown when requested, Java source, generator scripts, hand-authored source notes and decoded chapter-plan JSON for Chinese characters. The decoded JSON check also catches escaped Chinese text. Its result and number of checked files are recorded in each report. Raw source evidence is preserved separately.

## IntelliJ preview regression and template repetition

The previous checker proved that files existed and custom anchor strings were present. That was insufficient to establish that IntelliJ IDEA Preview could follow cross-file heading links. The user confirmed the old links worked in VS Code. JetBrains [IJPL-258256](https://youtrack.jetbrains.com/issue/IJPL-258256) reports matching behavior for Preview, with file-only and same-file heading links working.

All reading documents now open other documents using file-only links. Worksheet stages and chapter sections use local Markdown-heading links. Internal HTML markers remain for source coverage bookkeeping, but reader navigation does not depend on them. The combined book resolves aliases to the correct rendered headings, including distinct repeated-heading suffixes.

The repeated generic preparation and five-step teaching routine were removed from all 28 chapters. Chapter-specific prerequisites, required inputs/resources, prediction questions and demonstration notes remain. The common routine is documented once in SETUP.md.

Five regression tests cover the four reported cross-file worksheet targets, conversion to real local headings, repeated headings in the combined book, preservation of video URLs/code examples, and idempotence. Full Markdown validation now rejects cross-file fragments even when an HTML anchor exists, and requires local fragments to match actual Markdown headings.

A Computer Use attempt to inspect the running IntelliJ IDEA 2026.1.1 project window stopped with "Computer Use app approval timed out". No successful live IDE navigation is claimed. The workaround follows the user's observed viewer difference and JetBrains' issue report; automated checks verify the saved link forms and targets.
