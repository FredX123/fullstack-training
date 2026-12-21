# Progress — Markdown edition

Last updated: November 15, 2026 (America/Toronto).

**Status: completed.** The approved course companion is delivered as Markdown, following the user's format change. No PDF deliverables or PDF-specific checks are required.

## Phase 1 — Source analysis and approval

- [x] Retrieve title, channel, description, publication date, twelve-hour duration, and 71 published intervals.
- [x] Retrieve English auto-captions: 15,273 timed segments.
- [x] Review chapter-level excerpts and targeted technical passages; preserve source evidence and limitations.
- [x] Identify the caption-reported JDK 23 and retain Java 21 as the companion baseline.
- [x] Map all 71 segments and all 16 starred demonstrations to the 28-chapter outline.
- [x] Obtain explicit outline approval and record the superseding Markdown-format decision.

## Phase 2 — Reproducible Markdown setup

- [x] Preserve the project-local extraction environment and pinned dependencies for optional source refresh.
- [x] Create standard-library-only Markdown build, validation, fixture, and Java-validation scripts.
- [x] Synchronize code/output and exercise regions from their canonical files.
- [x] Add linked contents, course navigation, stable explicit anchors, tables, and editable Mermaid diagrams.
- [x] Ignore local class builds, environment files, caches, and all instructor-private materials.

## Phase 3 — Authoring

**Completed chapters: 28 of 28.** Each opens with classroom preparation and local teaching/example navigation. Detailed explanations and runnable listings remain in the chapter; its six exercises are reached through a separate worksheet, with return links. The combined book preserves all worksheets in an appendix.

| Chapter | Status | Source |
| --- | --- | --- |
| 01 | Complete | [Your first Java program](textbook/01-your-first-java-program.md) |
| 02 | Complete | [Values, types, and variables](textbook/02-values-types-and-variables.md) |
| 03 | Complete | [Console input and a story generator](textbook/03-console-input-and-story-generator.md) |
| 04 | Complete | [Arithmetic and shopping totals](textbook/04-arithmetic-and-shopping-totals.md) |
| 05 | Complete | [Decisions and random values](textbook/05-decisions-and-random-values.md) |
| 06 | Complete | [Math utilities, formatted output, and growth calculations](textbook/06-math-formatting-and-growth.md) |
| 07 | Complete | [Nested decisions and working with text](textbook/07-nested-decisions-and-strings.md) |
| 08 | Complete | [Conversions and conditional expressions](textbook/08-conversions-and-conditional-expressions.md) |
| 09 | Complete | [Switches, calculators, and combined conditions](textbook/09-switches-calculator-and-logic.md) |
| 10 | Complete | [While loops and a guessing game](textbook/10-while-loops-and-guessing-game.md) |
| 11 | Complete | [Counted loops and nested repetition](textbook/11-for-loops-and-nested-repetition.md) |
| 12 | Complete | [Methods, overloads, and scope](textbook/12-methods-overloading-and-scope.md) |
| 13 | Complete | [Building programs from smaller methods](textbook/13-balance-menu-and-dice-roller.md) |
| 14 | Complete | [Arrays, input, and linear search](textbook/14-arrays-input-and-linear-search.md) |
| 15 | Complete | [Varargs, two-dimensional arrays, and quizzes](textbook/15-varargs-2d-arrays-and-quiz.md) |
| 16 | Complete | [Games that combine methods, arrays, and decisions](textbook/16-rock-paper-scissors-and-symbol-game.md) |
| 17 | Complete | [Classes, objects, and construction](textbook/17-classes-objects-and-constructors.md) |
| 18 | Complete | [Object arrays and class-wide state](textbook/18-object-arrays-and-static-members.md) |
| 19 | Complete | [Inheritance, super, overriding, and toString](textbook/19-inheritance-super-and-overriding.md) |
| 20 | Complete | [Abstract classes, interfaces, and polymorphism](textbook/20-abstraction-interfaces-and-polymorphism.md) |
| 21 | Complete | [Encapsulation and object relationships](textbook/21-encapsulation-aggregation-and-composition.md) |
| 22 | Complete | [Wrappers and resizable lists](textbook/22-wrapper-classes-and-arraylist.md) |
| 23 | Complete | [Exceptions and text files](textbook/23-exceptions-and-text-files.md) |
| 24 | Complete | [File-backed games and desktop audio](textbook/24-audio-player-and-word-game.md) |
| 25 | Complete | [Dates, anonymous classes, and scheduled tasks](textbook/25-dates-anonymous-classes-and-timers.md) |
| 26 | Complete | [Generic types, maps, and enums](textbook/26-generics-maps-and-enums.md) |
| 27 | Complete | [Threads and concurrent work](textbook/27-threads-and-concurrent-work.md) |
| 28 | Complete | [Final project: a small alarm clock](textbook/28-alarm-clock-project.md) |

- [x] Preface, attribution, version policy, setup, and independent/video study guidance.
- [x] All 16 project demonstrations represented with original companion programs.
- [x] Standalone reference, terminology tables, troubleshooting, and clearly identified supplements.
- [x] Quick reference with 22 linked lookup sections.
- [x] 168 exercises in 28 independent worksheets: 84 beginner, 56 intermediate, 28 challenge.
- [x] 28 private explanation files and 28 runnable solution programs covering all exercises.

## Phase 4 — Final Markdown assembly

- [x] [Complete textbook](output/Java_Course_Complete_Textbook.md).
- [x] [Quick reference](output/Java_Quick_Reference.md).
- [x] Separate ignored instructor answer key under instructor-private/output.
- [x] Byte-for-byte regeneration verified for source synchronization and both public outputs.

## Phase 5 — Validation

- [x] All 71 source starts match the description, all intervals are contiguous, and all have captions.
- [x] Compile all 34 public Java sources with Java 21 release targeting and full compiler lint.
- [x] Pass all 73 public output/behavior/file cases.
- [x] Compile all 62 public/private sources; pass all 101 combined cases.
- [x] Confirm all 34 runnable listings match source files in both modular and combined Markdown.
- [x] Validate local links and anchors, code fences, table columns, all exercise/topic anchors, and 22 quick-reference anchors.
- [x] Check all 71 verified YouTube timestamp URLs are present in the book.
- [x] Inspect representative beginning/middle/end source sections and output navigation.
- [x] Confirm Git ignores private answer keys and generated local environments.
- [x] Update README, format decision, coverage, progress, and QA records.

## Known limits, not hidden completion claims

English captions are automatic. The entire video has not been watched or manually audited line by line. Published chapter timestamps are verified against the description, not against exact frame-level transitions. All complete Java programs compile and the listed checks pass, but small reference fragments are not individually standalone programs. Audible playback, real-time timing guarantees, and macOS execution are unverified. Mermaid rendering depends on the reader; its source and surrounding Markdown were structurally checked rather than rendered in every viewer. External links are not all fetched. See QA_REPORT.md for details.

## Future editing / resume

No current approval or source-access blocker remains. To revise the edition, read README.md and source/FORMAT_DECISION.md, edit prose/Java/worksheets in their canonical locations, update justified expected outputs, then rerun the documented build and checks. Keep solutions inside ignored instructor-private/. The original source request remains archival and its PDF requirements are superseded.

## Classroom organization revision — complete

- [x] Rename all 28 chapters, 28 worksheets, 28 example folders and 56 private answer files using chapter number and topic.
- [x] Put chapter-specific preparation, goals and navigation first, including required inputs, tools, resources and demonstration reminders.
- [x] Add local explanation/example links, prediction prompts, demonstration plans, direct worksheet links and recap navigation.
- [x] Group practice into beginner, intermediate and challenge stages with folded hints and return links.
- [x] Give the course index, setup guide, authoring guide, example index and private answer index clear roles.
- [x] Update path/build/validation logic and rebase combined-book practice links to the appendix.
- [x] After renaming, compile 62 Java sources and pass all 101 combined cases; the 73 public cases also pass.
- [x] Validate classroom order, separate worksheets and two-way links for all 28 chapters; check private links separately.

The revision reorganizes teaching entry points, paths and navigation. No new student assignment was solved. Actual counts are in the latest machine reports.

## English-only material requirement

The user clarified that all learning materials must be English. Classroom metadata, generator labels, chapter/worksheet navigation, hints, preparation documents and instructor indexes are now authored in English. The same classroom structure and topic filenames remain in use. A language regression check is part of Markdown validation.

## IntelliJ preview and repetition revision — November 15, 2026

- [x] Replace cross-file heading-fragment links with plain file links across the reading materials.
- [x] Use normal heading links for local worksheet stages and chapter topics/examples/recap.
- [x] Remove the repeated Before you start / Teaching sequence blocks and generic five-step routine from all 28 chapters.
- [x] Keep chapter-specific prerequisites, preparation, prediction questions, topic/example indexes and demonstration notes.
- [x] Consolidate the common teaching routine and preview guidance in SETUP.md.
- [x] Add five regression tests, including the exact reported worksheet-link pattern and repeated-heading handling in the combined book.
- [x] Extend validation to reject cross-file fragments and links relying only on custom HTML anchors.

The user reports that the old links work in VS Code but not IntelliJ IDEA Ultimate Preview. A matching JetBrains issue is linked in SETUP.md. A live IDE verification attempt could not complete because Computer Use app access approval timed out; automated results do not claim a successful UI click test.
