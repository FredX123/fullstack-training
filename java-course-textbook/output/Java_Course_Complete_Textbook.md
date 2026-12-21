<a id="preface"></a>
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

<a id="contents"></a>
## Contents

- [01. Your first Java program](#chapter-1--your-first-java-program)
- [02. Values, types, and variables](#chapter-2--values-types-and-variables)
- [03. Console input and a story generator](#chapter-3--console-input-and-a-story-generator)
- [04. Arithmetic and shopping totals](#chapter-4--arithmetic-and-shopping-totals)
- [05. Decisions and random values](#chapter-5--decisions-and-random-values)
- [06. Math utilities, formatted output, and growth calculations](#chapter-6--math-utilities-formatted-output-and-growth-calculations)
- [07. Nested decisions and working with text](#chapter-7--nested-decisions-and-working-with-text)
- [08. Conversions and conditional expressions](#chapter-8--conversions-and-conditional-expressions)
- [09. Switches, calculators, and combined conditions](#chapter-9--switches-calculators-and-combined-conditions)
- [10. While loops and a guessing game](#chapter-10--while-loops-and-a-guessing-game)
- [11. Counted loops and nested repetition](#chapter-11--counted-loops-and-nested-repetition)
- [12. Methods, overloads, and scope](#chapter-12--methods-overloads-and-scope)
- [13. Building programs from smaller methods](#chapter-13--building-programs-from-smaller-methods)
- [14. Arrays, input, and linear search](#chapter-14--arrays-input-and-linear-search)
- [15. Varargs, two-dimensional arrays, and quizzes](#chapter-15--varargs-two-dimensional-arrays-and-quizzes)
- [16. Games that combine methods, arrays, and decisions](#chapter-16--games-that-combine-methods-arrays-and-decisions)
- [17. Classes, objects, and construction](#chapter-17--classes-objects-and-construction)
- [18. Object arrays and class-wide state](#chapter-18--object-arrays-and-class-wide-state)
- [19. Inheritance, super, overriding, and toString](#chapter-19--inheritance-super-overriding-and-tostring)
- [20. Abstract classes, interfaces, and polymorphism](#chapter-20--abstract-classes-interfaces-and-polymorphism)
- [21. Encapsulation and object relationships](#chapter-21--encapsulation-and-object-relationships)
- [22. Wrappers and resizable lists](#chapter-22--wrappers-and-resizable-lists)
- [23. Exceptions and text files](#chapter-23--exceptions-and-text-files)
- [24. File-backed games and desktop audio](#chapter-24--file-backed-games-and-desktop-audio)
- [25. Dates, anonymous classes, and scheduled tasks](#chapter-25--dates-anonymous-classes-and-scheduled-tasks)
- [26. Generic types, maps, and enums](#chapter-26--generic-types-maps-and-enums)
- [27. Threads and concurrent work](#chapter-27--threads-and-concurrent-work)
- [28. Final project: a small alarm clock](#chapter-28--final-project-a-small-alarm-clock)
- [Standalone Java reference](#standalone-java-reference)
- [Student practice appendix](#student-practice-appendix)

## Complete video navigation

Published boundaries from the course description. End time is the next published start; the last end is 12:00:00.

| Video segment | Start | End | Topic | Book chapter |
| --- | --- | --- | --- | --- |
| 1 | [00:00:00](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=0s) | 00:10:58 | [introduction to java](#from-a-question-to-a-running-program) | [01](#chapter-1--your-first-java-program) |
| 2 | [00:10:58](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=658s) | 00:31:30 | [variables](#a-name-for-a-changing-value) | [02](#chapter-2--values-types-and-variables) |
| 3 | [00:31:30](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=1890s) | 00:47:25 | [user input ⌨️](#programs-need-information-from-outside) | [03](#chapter-3--console-input-and-a-story-generator) |
| 4 | [00:47:25](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=2845s) | 00:54:08 | [mad libs game](#build-the-story-generator-in-small-steps) | [03](#chapter-3--console-input-and-a-story-generator) |
| 5 | [00:54:08](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=3248s) | 01:02:29 | [arithmetic](#translate-a-quantity-relationship-into-code) | [04](#chapter-4--arithmetic-and-shopping-totals) |
| 6 | [01:02:29](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=3749s) | 01:09:00 | [shopping cart program](#an-original-shopping-calculation) | [04](#chapter-4--arithmetic-and-shopping-totals) |
| 7 | [01:09:00](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=4140s) | 01:22:28 | [if statements](#choose-behavior-from-a-condition) | [05](#chapter-5--decisions-and-random-values) |
| 8 | [01:22:28](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=4948s) | 01:27:28 | [random numbers](#generate-random-looking-values-deliberately) | [05](#chapter-5--decisions-and-random-values) |
| 9 | [01:27:28](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=5248s) | 01:42:37 | [math class](#reuse-numerical-tools-with-known-meanings) | [06](#chapter-6--math-utilities-formatted-output-and-growth-calculations) |
| 10 | [01:42:37](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=6157s) | 01:56:14 | [printf 🖨️](#separate-stored-values-from-displayed-values) | [06](#chapter-6--math-utilities-formatted-output-and-growth-calculations) |
| 11 | [01:56:14](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=6974s) | 02:03:47 | [compound interest calculator](#model-compound-growth-one-input-at-a-time) | [06](#chapter-6--math-utilities-formatted-output-and-growth-calculations) |
| 12 | [02:03:47](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=7427s) | 02:10:20 | [nested if statements 🎟️](#a-question-inside-another-question) | [07](#chapter-7--nested-decisions-and-working-with-text) |
| 13 | [02:10:20](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=7820s) | 02:18:55 | [string methods](#strings-are-objects-with-useful-operations) | [07](#chapter-7--nested-decisions-and-working-with-text) |
| 14 | [02:18:55](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=8335s) | 02:27:00 | [substrings](#extract-a-part-only-after-finding-its-boundaries) | [07](#chapter-7--nested-decisions-and-working-with-text) |
| 15 | [02:27:00](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=8820s) | 02:35:19 | [weight converter 🏋️](#a-conversion-is-a-directional-relationship) | [08](#chapter-8--conversions-and-conditional-expressions) |
| 16 | [02:35:19](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=9319s) | 02:41:10 | [ternary operator](#select-a-value-with-the-conditional-operator) | [08](#chapter-8--conversions-and-conditional-expressions) |
| 17 | [02:41:10](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=9670s) | 02:49:05 | [temperature converter 🌡️](#temperature-includes-an-offset) | [08](#chapter-8--conversions-and-conditional-expressions) |
| 18 | [02:49:05](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=10145s) | 02:57:42 | [enhanced switches](#dispatch-on-a-discrete-choice) | [09](#chapter-9--switches-calculators-and-combined-conditions) |
| 19 | [02:57:42](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=10662s) | 03:09:58 | [calculator program](#a-calculator-with-a-clear-input-contract) | [09](#chapter-9--switches-calculators-and-combined-conditions) |
| 20 | [03:09:58](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=11398s) | 03:21:23 | [logical operators](#combine-and-negate-conditions) | [09](#chapter-9--switches-calculators-and-combined-conditions) |
| 21 | [03:21:23](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=12083s) | 03:33:47 | [while loops ♾️](#repeat-while-a-condition-still-holds) | [10](#chapter-10--while-loops-and-a-guessing-game) |
| 22 | [03:33:47](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=12827s) | 03:43:33 | [number guessing game](#model-a-guessing-round-with-explicit-state) | [10](#chapter-10--while-loops-and-a-guessing-game) |
| 23 | [03:43:33](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=13413s) | 03:53:33 | [for loops](#make-the-counters-lifecycle-visible) | [11](#chapter-11--counted-loops-and-nested-repetition) |
| 24 | [03:53:33](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=14013s) | 03:55:45 | [break & continue](#stop-the-loop-or-skip-the-current-iteration) | [11](#chapter-11--counted-loops-and-nested-repetition) |
| 25 | [03:55:45](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=14145s) | 04:04:27 | [nested loops](#a-loop-inside-another-loop) | [11](#chapter-11--counted-loops-and-nested-repetition) |
| 26 | [04:04:27](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=14667s) | 04:19:51 | [methods](#give-a-reusable-operation-a-name) | [12](#chapter-12--methods-overloads-and-scope) |
| 27 | [04:19:51](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=15591s) | 04:25:59 | [overloaded methods](#share-a-name-when-parameter-lists-differ) | [12](#chapter-12--methods-overloads-and-scope) |
| 28 | [04:25:59](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=15959s) | 04:30:57 | [variable scope](#understand-scope-and-value-passing) | [12](#chapter-12--methods-overloads-and-scope) |
| 29 | [04:30:57](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=16257s) | 04:51:26 | [banking program](#plan-behavior-before-writing-a-menu) | [13](#chapter-13--building-programs-from-smaller-methods) |
| 30 | [04:51:26](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=17486s) | 05:03:26 | [dice roller program](#separate-random-generation-from-presentation) | [13](#chapter-13--building-programs-from-smaller-methods) |
| 31 | [05:03:26](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=18206s) | 05:12:35 | [arrays](#store-a-fixed-size-sequence) | [14](#chapter-14--arrays-input-and-linear-search) |
| 32 | [05:12:35](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=18755s) | 05:20:38 | [enter user input into an array ➡️](#allocate-before-filling) | [14](#chapter-14--arrays-input-and-linear-search) |
| 33 | [05:20:38](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=19238s) | 05:28:07 | [search an array](#search-in-a-predictable-order) | [14](#chapter-14--arrays-input-and-linear-search) |
| 34 | [05:28:07](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=19687s) | 05:34:36 | [varargs](#accept-a-variable-number-of-arguments) | [15](#chapter-15--varargs-two-dimensional-arrays-and-quizzes) |
| 35 | [05:34:36](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=20076s) | 05:44:13 | [2d arrays](#two-dimensions-are-arrays-containing-arrays) | [15](#chapter-15--varargs-two-dimensional-arrays-and-quizzes) |
| 36 | [05:44:13](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=20653s) | 05:59:14 | [quiz game](#keep-a-quizs-related-data-aligned) | [15](#chapter-15--varargs-two-dimensional-arrays-and-quizzes) |
| 37 | [05:59:14](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=21554s) | 06:15:02 | [rock paper scissors](#separate-a-games-rules-from-its-random-choices) | [16](#chapter-16--games-that-combine-methods-arrays-and-decisions) |
| 38 | [06:15:02](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=22502s) | 06:41:47 | [slot machine](#track-a-symbol-games-balance-explicitly) | [16](#chapter-16--games-that-combine-methods-arrays-and-decisions) |
| 39 | [06:41:47](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=24107s) | 06:51:38 | [object-oriented programming](#group-related-state-and-behavior) | [17](#chapter-17--classes-objects-and-construction) |
| 40 | [06:51:38](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=24698s) | 07:01:45 | [constructors](#a-constructor-establishes-the-initial-state) | [17](#chapter-17--classes-objects-and-construction) |
| 41 | [07:01:45](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=25305s) | 07:08:22 | [overloaded constructors 🛠️](#offer-alternative-construction-without-duplicating-rules) | [17](#chapter-17--classes-objects-and-construction) |
| 42 | [07:08:22](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=25702s) | 07:14:07 | [array of objects 🗃️](#an-array-of-references-does-not-create-its-elements) | [18](#chapter-18--object-arrays-and-class-wide-state) |
| 43 | [07:14:07](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=26047s) | 07:22:04 | [static](#static-members-belong-to-the-class) | [18](#chapter-18--object-arrays-and-class-wide-state) |
| 44 | [07:22:04](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=26524s) | 07:31:09 | [inheritance 👨‍👧‍](#model-a-genuine-is-a-relationship) | [19](#chapter-19--inheritance-super-overriding-and-tostring) |
| 45 | [07:31:09](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=27069s) | 07:41:37 | [super](#initialize-the-parent-part-with-super) | [19](#chapter-19--inheritance-super-overriding-and-tostring) |
| 46 | [07:41:37](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=27697s) | 07:46:08 | [method overriding ♻️](#override-behavior-without-changing-the-call-contract) | [19](#chapter-19--inheritance-super-overriding-and-tostring) |
| 47 | [07:46:08](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=27968s) | 07:51:58 | [tostring method](#give-objects-a-useful-text-representation) | [19](#chapter-19--inheritance-super-overriding-and-tostring) |
| 48 | [07:51:58](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=28318s) | 08:01:30 | [abstraction 🌫️](#abstraction-exposes-what-a-caller-needs) | [20](#chapter-20--abstract-classes-interfaces-and-polymorphism) |
| 49 | [08:01:30](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=28890s) | 08:07:44 | [interfaces](#interfaces-define-capabilities) | [20](#chapter-20--abstract-classes-interfaces-and-polymorphism) |
| 50 | [08:07:44](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=29264s) | 08:14:27 | [polymorphism](#one-reference-type-several-actual-types) | [20](#chapter-20--abstract-classes-interfaces-and-polymorphism) |
| 51 | [08:14:27](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=29667s) | 08:19:35 | [runtime polymorphism 🤷‍♂️](#select-behavior-after-the-program-starts) | [20](#chapter-20--abstract-classes-interfaces-and-polymorphism) |
| 52 | [08:19:35](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=29975s) | 08:29:39 | [getters and setters](#protect-meaningful-state-not-just-field-syntax) | [21](#chapter-21--encapsulation-and-object-relationships) |
| 53 | [08:29:39](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=30579s) | 08:39:02 | [aggregation](#aggregation-shares-independently-meaningful-objects) | [21](#chapter-21--encapsulation-and-object-relationships) |
| 54 | [08:39:02](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=31142s) | 08:45:17 | [composition ⚙️](#composition-models-an-owned-part) | [21](#chapter-21--encapsulation-and-object-relationships) |
| 55 | [08:45:17](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=31517s) | 08:55:51 | [wrapper classes](#use-primitive-values-where-objects-are-required) | [22](#chapter-22--wrappers-and-resizable-lists) |
| 56 | [08:55:51](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=32151s) | 09:05:29 | [arraylists](#let-a-list-manage-a-changing-element-count) | [22](#chapter-22--wrappers-and-resizable-lists) |
| 57 | [09:05:29](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=32729s) | 09:13:28 | [exception handling ⚠️](#exceptional-flow-is-different-from-a-normal-return) | [23](#chapter-23--exceptions-and-text-files) |
| 58 | [09:13:28](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=33208s) | 09:21:58 | [write files](#write-text-with-an-explicit-path-and-encoding) | [23](#chapter-23--exceptions-and-text-files) |
| 59 | [09:21:58](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=33718s) | 09:28:50 | [read files](#read-until-the-api-signals-end-of-file) | [23](#chapter-23--exceptions-and-text-files) |
| 60 | [09:28:50](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=34130s) | 09:43:10 | [music player](#treat-audio-as-a-resource-with-state) | [24](#chapter-24--file-backed-games-and-desktop-audio) |
| 61 | [09:43:10](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=34990s) | 10:11:42 | [hangman game](#load-a-word-list-into-a-game-model) | [24](#chapter-24--file-backed-games-and-desktop-audio) |
| 62 | [10:11:42](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=36702s) | 10:20:24 | [dates & times](#choose-a-time-type-with-the-right-meaning) | [25](#chapter-25--dates-anonymous-classes-and-scheduled-tasks) |
| 63 | [10:20:24](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=37224s) | 10:25:23 | [anonymous classes 🕵️‍♂️](#supply-one-off-behavior-with-an-anonymous-class) | [25](#chapter-25--dates-anonymous-classes-and-scheduled-tasks) |
| 64 | [10:25:23](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=37523s) | 10:31:45 | [timertasks ⏲️](#a-timer-owns-a-scheduling-thread) | [25](#chapter-25--dates-anonymous-classes-and-scheduled-tasks) |
| 65 | [10:31:45](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=37905s) | 10:38:16 | [countdown timer](#build-a-finite-countdown) | [25](#chapter-25--dates-anonymous-classes-and-scheduled-tasks) |
| 66 | [10:38:16](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=38296s) | 10:52:09 | [generics](#reuse-a-type-without-abandoning-type-checking) | [26](#chapter-26--generic-types-maps-and-enums) |
| 67 | [10:52:09](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=39129s) | 11:02:38 | [hashmaps 🗺️](#associate-unique-keys-with-values) | [26](#chapter-26--generic-types-maps-and-enums) |
| 68 | [11:02:38](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=39758s) | 11:12:45 | [enums](#represent-a-closed-vocabulary-with-an-enum) | [26](#chapter-26--generic-types-maps-and-enums) |
| 69 | [11:12:45](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=40365s) | 11:23:04 | [threading](#separate-a-unit-of-work-from-a-thread-that-executes-it) | [27](#chapter-27--threads-and-concurrent-work) |
| 70 | [11:23:04](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=40984s) | 11:31:02 | [multithreading](#coordinate-completion-explicitly) | [27](#chapter-27--threads-and-concurrent-work) |
| 71 | [11:31:02](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=41462s) | 12:00:00 | [alarm clock](#integrate-a-small-set-of-explicit-responsibilities) | [28](#chapter-28--final-project-a-small-alarm-clock) |

---

<a id="chapter-01"></a>

# Chapter 1 — Your first Java program

[Course index](../README.md) · [Next: Values, types, and variables](#chapter-2--values-types-and-variables)

[Topics](#topics-and-examples) · [Examples](#example-welcome) · **[Student worksheet](#chapter-01-exercises--your-first-java-program)** · [Recap](#recap-and-next-steps)

<a id="prepare-01"></a>
**Prerequisites:** JDK 21, an editor and a terminal; the student should know how to save a file.

**Prepare for this chapter:**

- Run java -version and javac -version. Resolve missing tools before the lesson.
- Open [Welcome.java](../examples/01-your-first-java-program/Welcome.java) beside the terminal and prepare a disposable copy for demonstration edits.

[First-time environment setup and shared teaching routine](../SETUP.md)

**Prediction question:** “Before running: how many lines will these three println calls display, and in what order?”

<a id="route-01"></a>
## Topics and examples

- [From a question to a running program](#from-a-question-to-a-running-program)
- [Install and verify the tools](#install-and-verify-the-tools)
- [Read the program from the outside inward](#read-the-program-from-the-outside-inward)
- [Run, change, and diagnose](#run-change-and-diagnose)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| Welcome | [View example](#example-welcome) | [Open source](../examples/01-your-first-java-program/Welcome.java) |

**Demonstration focus:** Change one message in the copy. Save and run the old class before recompiling, then rebuild and run. Finally remove and repair one semicolon.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 00:00:00–00:10:58 · **Study:** about 60 minutes, excluding exercises.

**Prerequisites:** Basic file and folder use. **Java baseline:** 21.

**Learning goals:**

- What source code, bytecode, the JVM, and the JDK do.
- Installing a JDK and using IntelliJ IDEA.
- The class, main method, statements, comments, and printing.
- Compiling and running from Windows and macOS terminals (supplement).

**Watch alongside:**

- [00:00:00 — introduction to java](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=0s), [matching section](#from-a-question-to-a-running-program).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-01"></a>

<a id="video-1"></a>
<a id="topic-01-01"></a>
## From a question to a running program

A program is a set of instructions precise enough for a computer to execute. If you want to welcome a visitor, a person understands “say hello.” A computer needs a particular operation, its input, and an agreed language. Java supplies that language. Your first goal is to make a small, visible result and understand how your text becomes that result.

You write **source code** in a file ending in `.java`. The Java compiler, `javac`, checks that code and translates it into **bytecode**, usually stored in `.class` files. The `java` launcher starts a Java Virtual Machine (JVM), which loads and executes bytecode. The JVM may interpret instructions and compile frequently executed code into machine instructions as the program runs. “Java is compiled” and “the JVM executes Java bytecode” describe different stages of the same process.

The **JDK** is the development kit: it includes the compiler, launcher, runtime components, and other developer tools. The **runtime environment** is what a program needs to execute, including a JVM and libraries. The term **JRE** historically also referred to a separately distributed runtime product. For this book, install a JDK; do not assume you need a second JRE download. “Write once, run anywhere” depends on a compatible runtime and on avoiding machine-specific assumptions such as hard-coded Windows paths.

```mermaid
flowchart LR
    S[Welcome.java source] --> C[javac compiler in JDK]
    C --> B[Welcome.class bytecode]
    B --> J[JVM plus standard libraries]
    J --> O[Console output]
```

The diagram shows a logical pipeline, not four applications you must open manually. An IDE can invoke these tools for you, but learning the terminal commands helps you distinguish a code error from an IDE configuration error.

<a id="topic-01-02"></a>
## Install and verify the tools

Use a Java 21 JDK and any editor you can operate comfortably. The course demonstrates IntelliJ IDEA and reports JDK 23 in its introduction. The examples here deliberately use Java 21, without preview features. If your editor creates a project, select JDK 21 as both its project SDK and language level. Merely installing a JDK does not ensure the IDE selected it.

In PowerShell or a macOS terminal, run `java -version` and `javac -version`. Both commands should identify a usable JDK; this book's checks compile with `--release 21`. If `java` exists but `javac` does not, inspect the installed JDK and `PATH`. On macOS you can inspect registered JDKs with `/usr/libexec/java_home -V`. On Windows, `Get-Command java,javac` shows which commands PowerShell finds. Avoid changing multiple settings at once: make a change, open a new terminal if needed, and repeat the version check.

Create a folder for practice. Save the following example as `Welcome.java`, respecting capitalization. A public top-level class named `Welcome` belongs in `Welcome.java`. A file named `Welcome.java.txt` is a text file with the wrong extension, even if the operating system hides `.txt`.

<a id="examples-01"></a>

<a id="example-01-welcome"></a>

### Example: Welcome

**Complete runnable example:** [Welcome.java](../examples/01-your-first-java-program/Welcome.java)

```java
public class Welcome {
    public static void main(String[] args) {
        System.out.println("Welcome to the discovery room.");
        System.out.println("Try one idea at a time.");
        System.out.println("Ask questions and keep experimenting.");
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/01-your-first-java-program/Welcome.java
java -cp .java-build Welcome
```

Expected standard output (not including terminal echoes of typed input):

```text
Welcome to the discovery room.
Try one idea at a time.
Ask questions and keep experimenting.
```

[Back to this page's teaching navigation](#topics-and-examples)

<a id="topic-01-03"></a>
## Read the program from the outside inward

`public class Welcome` declares the class containing this program. Braces mark its body. A class is a named unit that can group data and behavior; later chapters build objects from classes. For now, keep this wrapper and concentrate on the instructions inside `main`.

`public static void main(String[] args)` is the conventional Java 21 entry point used throughout the book. `public` makes it accessible to the launcher. `static` allows the launcher to call it without first creating a `Welcome` object. `void` means it returns no value. `String[] args` receives command-line text arguments. You do not need to master arrays to use this entry point correctly.

`System.out.println(...)` writes a value to standard output and then ends the line. Text literals use straight double quotation marks. The semicolon ends the statement; it does not end the class or method. Java is case-sensitive: `System`, `String`, and `Welcome` are different names from their lowercase spellings. Comments beginning with `//` extend to the end of a line and do not execute.

The three `println` calls run in order. `print` would leave the cursor on the same line, so a following print operation could continue that line. Console output is a useful first observation tool: it exposes which statement ran and which value it used. Later you will also inspect state with a debugger rather than scattering prints everywhere.

<a id="topic-01-04"></a>
## Run, change, and diagnose

The commands beside the example compile into `.java-build`, then launch the class by name. The launcher uses `Welcome`, not `Welcome.java` or `Welcome.class`, in classpath mode. The `-cp` option tells Java where to find compiled classes. Recompile after editing the source; otherwise you can accidentally run an older `.class` file and think your change had no effect.

Java also supports launching a single source file directly with `java Welcome.java`. That is convenient for exploration, but this book uses separate compile and run commands so that the two stages remain visible. Keep your working directory in mind. A correct command can fail if it names a file in a different folder.

| Observation | Likely stage | First investigation |
| --- | --- | --- |
| `javac` is not recognized | Tool setup | Check the selected JDK and `PATH` |
| `';' expected` | Compilation | Inspect the first reported line and the line before it |
| `Could not find or load main class` | Launching | Check class spelling and classpath |
| Old message appears | Execution of old build | Recompile the edited file |
| Output appears on one line | Program behavior | Compare `print` with `println` |

A compiler error is information, not evidence that you cannot program. Read the earliest error first; one missing quote can produce several later messages. Predict a small change before running it. For example, removing the middle `println` should remove exactly one output line. If something else happens, use that difference to guide your investigation.

<a id="practice-01"></a>
## Student practice

**[Open the student worksheet](#chapter-01-exercises--your-first-java-program)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-01"></a>
## Recap and next steps

The essential chain is source → compiler → bytecode → JVM → observable behavior. Keep file names, class names, and command working directories consistent. Common interview questions are “What does the JVM execute?” and “How does a JDK differ from a JVM?” Explain each using this example rather than memorizing product names.

Before continuing, check that you can compile without the IDE, explain why the output has three lines, identify the entry point, and deliberately create and fix one syntax error. For extra practice, replace the welcome card with an original three-line announcement and predict its output first.

[Course index](../README.md) · [Student worksheet](#chapter-01-exercises--your-first-java-program) · [Back to top](#chapter-1--your-first-java-program) · [Next: Values, types, and variables](#chapter-2--values-types-and-variables)

---

<a id="chapter-02"></a>

# Chapter 2 — Values, types, and variables

[Previous: Your first Java program](#chapter-1--your-first-java-program) · [Course index](../README.md) · [Next: Console input and a story generator](#chapter-3--console-input-and-a-story-generator)

[Topics](#topics-and-examples-1) · [Examples](#example-registration) · **[Student worksheet](#chapter-02-exercises--values-types-and-variables)** · [Recap](#recap-and-next-steps-1)

<a id="prepare-02"></a>
**Prerequisites:** The student can run the Chapter 1 program.

**Prepare for this chapter:**

- Open [Registration.java](../examples/02-values-types-and-variables/Registration.java) and draw separate boxes for guests and copiedGuests.
- Have one int, double, char, boolean and String value ready; defer a full object model.

**Prediction question:** “When guests changes to 4, will copiedGuests change too?”

<a id="route-02"></a>
## Topics and examples

- [A name for a changing value](#a-name-for-a-changing-value)
- [Choose a type that describes the data](#choose-a-type-that-describes-the-data)
- [Values and references](#values-and-references)
- [Conversions and expressions](#conversions-and-expressions)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| Registration | [View example](#example-registration) | [Open source](../examples/02-values-types-and-variables/Registration.java) |

**Demonstration focus:** Trace assignments, then change a type or quotation mark and inspect the compiler message. Compare string concatenation with and without arithmetic parentheses.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 00:10:58–00:31:30 · **Study:** about 75 minutes, excluding exercises.

**Prerequisites:** Chapter 1. **Java baseline:** 21.

**Learning goals:**

- Declaration, initialization, assignment, and naming.
- int, double, char, boolean, and String.
- Primitive values and references.
- All eight primitive types and conversions (supplement).

**Watch alongside:**

- [00:10:58 — variables](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=658s), [matching section](#a-name-for-a-changing-value).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-02"></a>

<a id="video-2"></a>
<a id="topic-02-01"></a>
## A name for a changing value

A variable is a named place in a program's state. Its **type** determines which values it can hold and which operations are meaningful. `int guests = 3;` declares an integer variable, gives it the name `guests`, and initializes it to three. The name lets later statements refer to the value without repeating an unexplained number. Types make assumptions visible and allow the compiler to reject many mistakes before execution.

Declaration introduces a variable; initialization supplies its first value; assignment changes its current value. The assignment operator `=` means “evaluate the right side and store the result on the left.” It does not express an algebraic equation that remains true forever. After `int earlier = guests;`, changing `guests` does not retroactively change `earlier`. Each primitive variable holds its own value.

<a id="examples-02"></a>

<a id="example-02-registration"></a>

### Example: Registration

**Complete runnable example:** [Registration.java](../examples/02-values-types-and-variables/Registration.java)

```java
public class Registration {
    public static void main(String[] args) {
        String name = "Mina";
        int guests = 3;
        double hours = 1.5;
        char room = 'B';
        boolean confirmed = true;
        int copiedGuests = guests;
        guests = 4;
        System.out.println(name + ": room " + room);
        System.out.println("Guests: " + guests + ", earlier: " + copiedGuests);
        System.out.println("Hours: " + hours);
        System.out.println("Confirmed: " + confirmed);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/02-values-types-and-variables/Registration.java
java -cp .java-build Registration
```

Expected standard output (not including terminal echoes of typed input):

```text
Mina: room B
Guests: 4, earlier: 3
Hours: 1.5
Confirmed: true
```

[Back to this page's teaching navigation](#topics-and-examples-1)

The `copiedGuests` variable records the value at the moment of initialization. Reassigning `guests` to four changes only that variable, so the output preserves the earlier count. This small trace is the foundation for understanding loops, method arguments, and object references. Write the value of every variable after each assignment when a program surprises you.

<a id="topic-02-02"></a>
## Choose a type that describes the data

Use `int` for ordinary whole-number counts, `double` for approximate measurements, `boolean` for a true/false condition, and `char` for a single UTF-16 code unit. `String` represents text and is a reference type. A `char` literal uses single quotes, as in `'B'`; a string uses double quotes, as in `"Mina"`. A Boolean is `true` or `false`, not the text `"true"` and not the integer one.

The eight primitive types are a small fixed part of Java's type system. The course introduces the commonly used ones; this table supplements it with the complete set.

| Type | Size or meaning | Typical use |
| --- | --- | --- |
| `byte` | Signed 8-bit integer | Binary data |
| `short` | Signed 16-bit integer | Specialized compact numeric storage |
| `int` | Signed 32-bit integer | Counts and array indices |
| `long` | Signed 64-bit integer | Larger counts; write `3000000000L` |
| `float` | IEEE 754 binary32 | Approximate values; write `1.5f` |
| `double` | IEEE 754 binary64 | General approximate measurements |
| `char` | Unsigned 16-bit UTF-16 code unit | Text processing at code-unit level |
| `boolean` | Exactly two logical values | Conditions and flags |

A Java `char` is not guaranteed to represent a complete human-perceived character: some Unicode characters use two UTF-16 code units, and visible symbols can combine multiple characters. The ASCII letters in the early exercises avoid that complexity; the distinction matters when handling arbitrary text.

Integers have finite ranges. An `int` cannot store 3 billion. A `long` literal normally needs `L` when its value does not fit an `int`. Ordinary integer overflow wraps rather than automatically reporting an error. For example, adding one to the largest `int` produces the smallest `int`. Choose a suitable range and validate external data; later, `Math.addExact` is useful when overflow must be detected.

<a id="topic-02-03"></a>
## Values and references

Primitive variables hold primitive values. A reference variable holds a reference to an object, or the special value `null`. It is helpful to draw an arrow from a `String` variable to a string object, but do not treat the arrow as a numeric address you can manipulate in Java.

```mermaid
flowchart LR
    G[guests: 4]
    P[copiedGuests: 3]
    N[name reference] --> S[String object: Mina]
```

The diagram distinguishes independent integer values from a reference to text. Assigning a reference copies the reference, not a deep copy of the object. Strings are immutable, so string operations produce a result rather than changing existing string contents. Mutable objects in Chapter 17 will make shared references more visible.

A local variable must be definitely assigned before you read it. `int count;` alone does not make reading `count` safe. Object fields and array elements have default values, but local variables do not receive an automatically usable default. Relying on a rule from a different context is a common source of beginner confusion.

<a id="topic-02-04"></a>
## Conversions and expressions

Java permits many widening numeric conversions, such as `int` to `double`. A narrowing conversion often needs a cast: `(int) 3.9` produces three by discarding the fractional part toward zero. A cast expresses a conversion; it does not round to the nearest integer or validate whether losing information was appropriate. Even a widening conversion such as `long` to `double` can lose precision for sufficiently large values.

String concatenation uses `+`. Evaluation groups left to right: `"Total: " + 2 + 3` gives `Total: 23`, while `"Total: " + (2 + 3)` gives `Total: 5`. Parentheses make the intended calculation explicit. Java does not automatically parse a numeric string simply because you assign it to a numeric variable; parsing is a separate operation introduced later.

Use `final` when a variable should not be reassigned after initialization. `final int rooms = 4;` protects that binding. A final reference does not automatically make its object immutable. Give variables descriptive lower-camel-case names such as `guestCount`, and give classes upper-camel-case names such as `Registration`. Prefer a name that explains a value's role over one that merely repeats its type.

<a id="practice-02"></a>
## Student practice

**[Open the student worksheet](#chapter-02-exercises--values-types-and-variables)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-02"></a>
## Recap and next steps

Key syntax includes `type name = value;`, assignment, string/character literals, and explicit casts. Common mistakes are confusing `=` with equality, using the wrong quote style, reading an uninitialized local, expecting assignment to create a permanent relationship, and assuming all numbers are exact. Interview questions include “What is the difference between a primitive and a reference?” and “Does a cast round a decimal?”

Check that you can predict both guest counts in the example, choose types for a room label and a confirmation flag, and explain why `String` is not a primitive. Change one variable at a time and observe which output lines depend on it. See the [Java 21 type rules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html) for the formal definitions.

[Course index](../README.md) · [Student worksheet](#chapter-02-exercises--values-types-and-variables) · [Back to top](#chapter-2--values-types-and-variables) · [Next: Console input and a story generator](#chapter-3--console-input-and-a-story-generator)

---

<a id="chapter-03"></a>

# Chapter 3 — Console input and a story generator

[Previous: Values, types, and variables](#chapter-2--values-types-and-variables) · [Course index](../README.md) · [Next: Arithmetic and shopping totals](#chapter-4--arithmetic-and-shopping-totals)

[Topics](#topics-and-examples-2) · [Examples](#example-tokenandline) · **[Student worksheet](#chapter-03-exercises--console-input-and-a-story-generator)** · [Recap](#recap-and-next-steps-2)

<a id="prepare-03"></a>
**Prerequisites:** Review variables, assignment and string concatenation.

**Prepare for this chapter:**

- Open [TokenAndLine.java](../examples/03-console-input-and-story-generator/TokenAndLine.java) and [SpaceStory.java](../examples/03-console-input-and-story-generator/SpaceStory.java) with an interactive terminal.
- Prepare age 19 followed by Mina Chen on separate lines, and the multiword planet New Earth.

**Prediction question:** “Immediately after nextInt, does nextLine read the name or the remainder of the previous line?”

<a id="route-03"></a>
## Topics and examples

- [Programs need information from outside](#programs-need-information-from-outside)
- [Understand the newline trap](#understand-the-newline-trap)
- [Build the story generator in small steps](#build-the-story-generator-in-small-steps)
- [Test the input contract](#test-the-input-contract)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| SpaceStory | [View example](#example-spacestory) | [Open source](../examples/03-console-input-and-story-generator/SpaceStory.java) |
| TokenAndLine | [View example](#example-tokenandline) | [Open source](../examples/03-console-input-and-story-generator/TokenAndLine.java) |

**Demonstration focus:** Preserve a full name first. In a copy, remove the line-remainder read; ask the student to describe the symptom before identifying its cause.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 00:31:30–00:54:08 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapters 1–2. **Java baseline:** 21.

**Learning goals:**

- Importing and creating a Scanner.
- Tokens, whole lines, and the newline trap.
- Planning a small interactive program.
- Course project: Mad Libs; original story generator companion.

**Watch alongside:**

- [00:31:30 — user input ⌨️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=1890s), [matching section](#programs-need-information-from-outside).
- [00:47:25 — mad libs game](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=2845s), [matching section](#build-the-story-generator-in-small-steps).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-03"></a>

<a id="video-3"></a>
<a id="topic-03-01"></a>
## Programs need information from outside

Hard-coded values are useful for a first trace, but an interactive program needs to read information while it runs. `Scanner` is a standard-library class that can read and parse text. An `import java.util.Scanner;` declaration lets you use its short name. An import does not download a dependency, create an object, or read any input; it affects how the compiler resolves names.

`new Scanner(System.in)` creates a scanner connected to standard input. The variable holding it lets several statements use that same input reader. A prompt printed before reading tells the person what the program expects. Without a prompt, a program waiting for input may look as though it has frozen.

`nextLine()` returns the remainder of a line without its line separator. It is suitable for names and phrases containing spaces. `next()` returns a token, and methods such as `nextInt()` parse the next token as a particular type. Tokens are separated by whitespace by default. These are different ways to consume the same input, not interchangeable spellings of “read.”

| Method | Reads | Important consequence |
| --- | --- | --- |
| `next()` | Next whitespace-delimited token | `Mina Chen` requires two tokens |
| `nextInt()` | Next integer token | Malformed input can cause an exception |
| `nextDouble()` | Next floating-point token | Parsing follows the scanner's locale |
| `nextLine()` | Remainder of current line | Can return an empty string |
| `hasNextInt()` | Checks the next token | Does not consume that token |

<a id="topic-03-02"></a>
## Understand the newline trap

Suppose a user enters an age followed by Enter. `nextInt()` consumes the numeric token, but it does not consume the remainder of that line in the way a whole-line read would. The next `nextLine()` therefore sees the rest of the age line, often just an empty remainder. It may look as though the program skipped the full-name question.

<a id="examples-03"></a>

<a id="example-03-tokenandline"></a>

### Example: TokenAndLine

**Complete runnable example:** [TokenAndLine.java](../examples/03-console-input-and-story-generator/TokenAndLine.java)

```java
import java.util.Scanner;

public class TokenAndLine {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Age:");
            int age = input.nextInt();
            input.nextLine(); // Consume the remainder of the age line.
            System.out.println("Full name:");
            String name = input.nextLine();
            System.out.println(name + " is " + age + ".");
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/03-console-input-and-story-generator/TokenAndLine.java
java -cp .java-build TokenAndLine
```

Supply these input lines in order:

```text
19
Mina Chen
```

Expected standard output (not including terminal echoes of typed input):

```text
Age:
Full name:
Mina Chen is 19.
```

[Back to this page's teaching navigation](#topics-and-examples-2)

The extra `input.nextLine()` after the age deliberately discards the remaining age line. Only the following call collects the full name. This is appropriate when the input contract says the age occupies its own line. It is not a magical line you should paste after every scanner operation: unnecessary consumption can throw away real input.

An alternative, introduced fully with parsing and exceptions, is to read every answer using `nextLine()` and convert the numeric answers explicitly. That approach makes line boundaries consistent and often simplifies menu programs. For now, practice identifying whether each operation consumes a token or a line.

The `try (...)` syntax manages a resource and closes it at the end of its scope. You will learn exception and resource mechanics in Chapter 23. Here it ensures each standalone program finishes with its scanner closed. Closing a scanner around `System.in` also closes that underlying input stream, so larger applications should share one input owner and not repeatedly create and close console scanners inside helper methods.

<a id="video-4"></a>
<a id="topic-03-03"></a>
## Build the story generator in small steps

The course's Mad Libs project connects several inputs to a sentence. Our original companion creates a space-travel story. Its problem is intentionally small: collect three text answers, retain each in a clearly named variable, and compose one result. Text input avoids the additional problem of malformed numeric data while you learn the input/processing/output pattern.

<a id="example-03-spacestory"></a>

### Example: SpaceStory

**Complete runnable example:** [SpaceStory.java](../examples/03-console-input-and-story-generator/SpaceStory.java)

```java
import java.util.Scanner;

public class SpaceStory {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Explorer name:");
            String explorer = input.nextLine();
            System.out.println("A describing word:");
            String adjective = input.nextLine();
            System.out.println("A planet:");
            String planet = input.nextLine();
            System.out.println(explorer + " found a " + adjective + " robot on " + planet + ".");
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/03-console-input-and-story-generator/SpaceStory.java
java -cp .java-build SpaceStory
```

Supply these input lines in order:

```text
Mina
curious
New Earth
```

Expected standard output (not including terminal echoes of typed input):

```text
Explorer name:
A describing word:
A planet:
Mina found a curious robot on New Earth.
```

[Back to this page's teaching navigation](#topics-and-examples-2)

The prompts and variable names form a simple contract. `explorer` represents a person's supplied name, `adjective` represents a describing word, and `planet` can contain multiple words because it is read with `nextLine()`. Concatenation combines those values with punctuation and fixed text. Java does not insert missing spaces for you: spaces inside the literals determine whether the result is readable.

```mermaid
flowchart LR
    P[Print a prompt] --> R[Read a line]
    R --> S[Store in a named variable]
    S --> N{More answers needed?}
    N -->|Yes| P
    N -->|No| O[Compose and print story]
```

This flow is a planning diagram, not a claim that the source already contains a loop. Each prompt/read pair is written explicitly. Learning to describe repeated structure prepares you to replace repetition with loops later.

<a id="topic-03-04"></a>
## Test the input contract

Before running, choose three answers and write the exact expected sentence, including spaces and punctuation. Then run the program with those answers. The automated example input uses a two-word planet to verify that the whole line is retained. Try an empty answer, a name with a space, and text containing an apostrophe. These cases reveal what the program accepts without adding new architecture.

The early examples assume the required input exists and, for token readers, that numeric tokens are well formed. End-of-input and malformed input are real cases, but handling all of them immediately would obscure the input model. Chapter 10 starts using availability checks; Chapter 23 explains exceptions. A documented assumption is better than claiming a simple demonstration is a production input system.

Debugging this program should be concrete. If the story loses part of a name, check whether you used `next()` instead of `nextLine()`. If the result is blank after a numeric prompt, trace the scanner's position. If two prompts run together, inspect `print` versus `println`. If a variable cannot be found, compare its spelling and scope rather than changing unrelated imports.

<a id="practice-03"></a>
## Student practice

**[Open the student worksheet](#chapter-03-exercises--console-input-and-a-story-generator)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-03"></a>
## Recap and next steps

Input reading changes program state by consuming characters or tokens. The important reasoning is not merely “Scanner reads input,” but “this specific operation consumes this part of the input.” Interview questions include “Why might `nextLine()` return an empty string after `nextInt()`?” and “Does an import create a scanner?”

Check that you can preserve a full name, explain the newline fix, identify where each answer is stored, and change the story without changing its reading order accidentally. The [Scanner API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Scanner.html) documents tokenization and parsing behavior.

[Course index](../README.md) · [Student worksheet](#chapter-03-exercises--console-input-and-a-story-generator) · [Back to top](#chapter-3--console-input-and-a-story-generator) · [Next: Arithmetic and shopping totals](#chapter-4--arithmetic-and-shopping-totals)

---

<a id="chapter-04"></a>

# Chapter 4 — Arithmetic and shopping totals

[Previous: Console input and a story generator](#chapter-3--console-input-and-a-story-generator) · [Course index](../README.md) · [Next: Decisions and random values](#chapter-5--decisions-and-random-values)

[Topics](#topics-and-examples-3) · [Examples](#example-ticketorder) · **[Student worksheet](#chapter-04-exercises--arithmetic-and-shopping-totals)** · [Recap](#recap-and-next-steps-3)

<a id="prepare-04"></a>
**Prerequisites:** The student can read a valid integer and print a result.

**Prepare for this chapter:**

- Open [TicketOrder.java](../examples/04-arithmetic-and-shopping-totals/TicketOrder.java) and calculate seven tickets at 1250 cents each by hand.
- Keep quantity, unit price and total units visible on paper.

**Prediction question:** “What different questions do 7 / 3, 7 % 3 and 7 / 3.0 answer?”

<a id="route-04"></a>
## Topics and examples

- [Translate a quantity relationship into code](#translate-a-quantity-relationship-into-code)
- [An original shopping calculation](#an-original-shopping-calculation)
- [Trace values and units together](#trace-values-and-units-together)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| TicketOrder | [View example](#example-ticketorder) | [Open source](../examples/04-arithmetic-and-shopping-totals/TicketOrder.java) |

**Demonstration focus:** Compare the run with the hand calculation, then use zero tickets. Change a floating-point operand to an integer and predict the difference.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 00:54:08–01:09:00 · **Study:** about 75 minutes, excluding exercises.

**Prerequisites:** Chapter 3. **Java baseline:** 21.

**Learning goals:**

- Arithmetic operators, remainder, and integer division.
- Assignment operators, increment, and evaluation order.
- Operator precedence and deliberate parentheses.
- Course project: shopping cart; original ticket-order calculator.

**Watch alongside:**

- [00:54:08 — arithmetic](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=3248s), [matching section](#translate-a-quantity-relationship-into-code).
- [01:02:29 — shopping cart program](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=3749s), [matching section](#an-original-shopping-calculation).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-04"></a>

<a id="video-5"></a>
<a id="topic-04-01"></a>
## Translate a quantity relationship into code

Arithmetic connects stored values to a result. If every ticket costs 1,250 cents, the total for seven tickets is `quantity * priceCents`. Writing names instead of unexplained literals makes the relationship visible. When a value changes, the same expression computes a new result rather than requiring a second hand-written answer.

Java's basic arithmetic operators are `+`, `-`, `*`, `/`, and `%`. Multiplication uses `*`, not the letter x. Division's result depends on operand types. If both operands are integers, Java performs integer division and truncates toward zero. If either operand is floating point, Java performs floating-point arithmetic after numeric promotion.

| Expression | Result | Reason |
| --- | --- | --- |
| `7 / 3` | `2` | Integer quotient |
| `7 % 3` | `1` | Integer remainder |
| `7 / 3.0` | Approximately `2.3333…` | Floating-point operand |
| `(double) (7 / 3)` | `2.0` | Information was lost before conversion |
| `(double) 7 / 3` | Approximately `2.3333…` | Conversion happens before division |
| `-7 / 3` | `-2` | Truncation is toward zero |
| `-7 % 3` | `-1` | Remainder follows the dividend's sign |

The order of operations matters both mathematically and computationally. Multiplication, division, and remainder bind more tightly than addition and subtraction. Equal-precedence arithmetic operators usually group left to right: `12 / 3 * 2` is eight. Use parentheses to state the relationship you mean, especially in formulas. Java has no exponentiation operator; `^` is a bitwise operation, and powers use `Math.pow`, introduced next.

Assignment can combine with arithmetic. `total += price;` adds `price` to the current `total` and stores the result. `count++` increments a counter by one. Post-increment yields the old value within a larger expression; pre-increment yields the new value. In beginner code, prefer a standalone increment statement so the state change is easy to trace. Avoid clever expressions that change the same variable several times.

<a id="video-6"></a>
<a id="topic-04-02"></a>
## An original shopping calculation

The course builds a shopping cart from an item, price, and quantity. Our companion calculates a ticket order and groups tickets in threes. It uses integer cents so the basic cost calculation stays exact within the integer range. This introduces a representation choice without requiring a decimal-money library yet.

<a id="examples-04"></a>

<a id="example-04-ticketorder"></a>

### Example: TicketOrder

**Complete runnable example:** [TicketOrder.java](../examples/04-arithmetic-and-shopping-totals/TicketOrder.java)

```java
import java.util.Scanner;

public class TicketOrder {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Ticket quantity:");
            int quantity = input.nextInt();
            int priceCents = 1250;
            int totalCents = quantity * priceCents;
            System.out.println("Total cents: " + totalCents);
            System.out.println("Complete groups of 3: " + quantity / 3);
            System.out.println("Tickets left over: " + quantity % 3);
            System.out.println("Average per group: " + quantity / 3.0);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/04-arithmetic-and-shopping-totals/TicketOrder.java
java -cp .java-build TicketOrder
```

Supply these input lines in order:

```text
7
```

Expected standard output (not including terminal echoes of typed input):

```text
Ticket quantity:
Total cents: 8750
Complete groups of 3: 2
Tickets left over: 1
Average per group: 2.3333333333333335
```

[Back to this page's teaching navigation](#topics-and-examples-3)

`quantity * priceCents` produces cents, so the variable name `totalCents` preserves the unit. Dividing the quantity by three answers how many complete groups fit. Remainder answers how many tickets are left over. Dividing by `3.0` asks a different question: what the numerical ratio is when fractional groups are allowed. All three results can be correct because they answer different questions.

The program's contract expects a nonnegative, modest quantity and a well-formed integer token. It deliberately has no branch yet because branching is the next chapter. A negative number currently produces a negative total; an enormous quantity can overflow the `int`. Discover these limits by testing them, then add validation when you learn the necessary control flow. A learning example's assumptions belong in its explanation, not in an exaggerated claim of robustness.

<a id="topic-04-03"></a>
## Trace values and units together

| Statement or expression | Value for seven tickets | Unit |
| --- | --- | --- |
| `quantity` | 7 | Tickets |
| `priceCents` | 1250 | Cents per ticket |
| `quantity * priceCents` | 8750 | Cents |
| `quantity / 3` | 2 | Complete three-ticket groups |
| `quantity % 3` | 1 | Tickets left over |

Keeping units consistent is a debugging technique. If a total is one hundred times too large, ask whether a value in cents was interpreted as dollars. If a temperature formula is wrong, inspect conversion order rather than changing formatting. A number's type says what representation it uses; its name and contract explain what it means.

Floating-point values such as `double` are appropriate for approximate measurements, but many decimal fractions have no exact finite binary representation. `0.1 + 0.2` need not equal the literal `0.3` exactly. Printing two decimal places changes the display, not the stored precision. For exact decimal business calculations, `BigDecimal` with an explicit rounding policy is a later reference topic; integer cents are useful only when the required scale and range fit the problem.

Integer division by zero throws an `ArithmeticException`. Floating-point division by zero can produce infinity or NaN instead of that exception. “The program did not crash” therefore does not prove a meaningful numerical answer. Later examples explicitly reject zero denominators and non-finite inputs when relevant.

<a id="practice-04"></a>
## Student practice

**[Open the student worksheet](#chapter-04-exercises--arithmetic-and-shopping-totals)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-04"></a>
## Recap and next steps

Arithmetic should be read as operations on typed values with units, not as punctuation to memorize. Common mistakes include putting the cast after integer division, using `^` for a power, assuming formatted output improves numerical accuracy, and mixing cents with dollars. Interview questions include “What are `7 / 3` and `7 / 3.0`?” and “How does remainder differ from division?”

Check that you can predict the seven-ticket output, explain the zero-ticket case, and distinguish a whole-number count from an approximate ratio. As a modification, change the group size and predict which result lines change. Add named constants before introducing more unexplained numbers.

[Course index](../README.md) · [Student worksheet](#chapter-04-exercises--arithmetic-and-shopping-totals) · [Back to top](#chapter-4--arithmetic-and-shopping-totals) · [Next: Decisions and random values](#chapter-5--decisions-and-random-values)

---

<a id="chapter-05"></a>

# Chapter 5 — Decisions and random values

[Previous: Arithmetic and shopping totals](#chapter-4--arithmetic-and-shopping-totals) · [Course index](../README.md) · [Next: Math utilities, formatted output, and growth calculations](#chapter-6--math-utilities-formatted-output-and-growth-calculations)

[Topics](#topics-and-examples-4) · [Examples](#example-admissiondraw) · **[Student worksheet](#chapter-05-exercises--decisions-and-random-values)** · [Recap](#recap-and-next-steps-4)

<a id="prepare-05"></a>
**Prerequisites:** Review comparisons, Boolean values and Chapter 4 arithmetic.

**Prepare for this chapter:**

- Open [AdmissionDraw.java](../examples/05-decisions-and-random-values/AdmissionDraw.java) and prepare boundary inputs -1, 11, 12, 64 and 65.
- Retain Random(42) for a reproducible demonstration.

**Prediction question:** “If the else-if order changes, could a negative age be classified as a child?”

<a id="route-05"></a>
## Topics and examples

- [Choose behavior from a condition](#choose-behavior-from-a-condition)
- [Test both sides of every boundary](#test-both-sides-of-every-boundary)
- [Generate random-looking values deliberately](#generate-random-looking-values-deliberately)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| AdmissionDraw | [View example](#example-admissiondraw) | [Open source](../examples/05-decisions-and-random-values/AdmissionDraw.java) |

**Demonstration focus:** Check both sides of each threshold. Compare independent if statements with an exclusive chain, then explain the excluded random upper bound.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 01:09:00–01:27:28 · **Study:** about 75 minutes, excluding exercises.

**Prerequisites:** Chapter 4. **Java baseline:** 21.

**Learning goals:**

- Boolean conditions, comparisons, if, else if, and else.
- Exclusive branches and boundary values.
- Random values and inclusive/exclusive bounds.
- Repeatable random demonstrations (supplement).

**Watch alongside:**

- [01:09:00 — if statements](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=4140s), [matching section](#choose-behavior-from-a-condition).
- [01:22:28 — random numbers](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=4948s), [matching section](#generate-random-looking-values-deliberately).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-05"></a>

<a id="video-7"></a>
<a id="topic-05-01"></a>
## Choose behavior from a condition

A program often needs to do different work for different inputs. An `if` statement evaluates a Boolean expression and executes its body only when that expression is true. An optional `else` body handles the false case. An `else if` chain asks the next question only if earlier conditions were false. This makes it useful for assigning exactly one category.

Comparison operators produce Boolean values: `<`, `<=`, `>`, `>=`, `==`, and `!=`. Equality uses two equals signs; a single equals sign performs assignment. Java does not treat every nonzero number as true. The condition must be Boolean. Braces make the body explicit and avoid the misleading indentation that can arise when a single-statement branch later grows.

For admission categories, handle invalid negative ages first, then children below twelve, seniors at least sixty-five, and everyone else. The ordering matters: an invalid age is also below twelve, so checking the child branch first would misclassify it. An `else` is useful when the remaining cases genuinely share the same result, rather than as a place to hide forgotten validation.

<a id="examples-05"></a>

<a id="example-05-admissiondraw"></a>

### Example: AdmissionDraw

**Complete runnable example:** [AdmissionDraw.java](../examples/05-decisions-and-random-values/AdmissionDraw.java)

```java
import java.util.Random;
import java.util.Scanner;

public class AdmissionDraw {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Age:");
            int age = input.nextInt();
            if (age < 0) {
                System.out.println("Invalid age");
            } else if (age < 12) {
                System.out.println("Child admission");
            } else if (age >= 65) {
                System.out.println("Senior admission");
            } else {
                System.out.println("Standard admission");
            }
            Random random = new Random(42); // Repeatable teaching demonstration.
            int ticket = random.nextInt(1, 7);
            System.out.println("Draw: " + ticket);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/05-decisions-and-random-values/AdmissionDraw.java
java -cp .java-build AdmissionDraw
```

Supply these input lines in order:

```text
-1
```

Expected standard output (not including terminal echoes of typed input):

```text
Age:
Invalid age
Draw: 3
```

[Back to this page's teaching navigation](#topics-and-examples-4)

The chain assigns one category, but the draw runs after the chain even for an invalid age. This is an intentional observation about control flow: finishing a branch does not automatically finish the method. If a real admission policy should reject invalid ages before continuing, place `return` in that branch or put later work inside a valid-input structure. Predict the behavior before making that change.

```mermaid
flowchart TD
    A[Read age] --> B{Age below zero?}
    B -->|Yes| I[Report invalid age]
    B -->|No| C{Age below twelve?}
    C -->|Yes| K[Child category]
    C -->|No| D{Age at least sixty-five?}
    D -->|Yes| S[Senior category]
    D -->|No| N[Standard category]
    I --> R[Draw ticket]
    K --> R
    S --> R
    N --> R
```

The diagram exposes where the paths rejoin. When you cannot explain which statement runs next, draw the arrows. Separate `if` statements can all execute; an `if`/`else if` chain chooses at most one body. That distinction affects discounts, validation messages, and menu dispatch.

<a id="topic-05-02"></a>
## Test both sides of every boundary

For a threshold at twelve, test eleven and twelve. For a senior threshold at sixty-five, test sixty-four and sixty-five. Also test an ordinary interior value and an invalid value. These cases are more informative than trying many arbitrary ages. The example validation includes both sides of each classification boundary.

| Input | Expected category | What it checks |
| --- | --- | --- |
| -1 | Invalid | Rejection before ordinary classification |
| 0 and 11 | Child | Lower accepted ages and upper child boundary |
| 12 and 64 | Standard | Both edges of the standard category |
| 65 | Senior | Inclusive senior threshold |

Write conditions in the language of the requirement. “Under twelve” means `< 12`, while “twelve or younger” means `<= 12`. Do not choose the operator by trial and error without revisiting the wording. One wrong boundary can remain hidden in a program that looks correct for most inputs.

<a id="video-8"></a>
<a id="topic-05-03"></a>
## Generate random-looking values deliberately

`Random` produces a sequence of pseudorandom values. An algorithm evolves an internal state; it is not measuring a mystical source of unpredictability. `new Random(42)` uses a fixed seed, so the same calls on this generator reproduce the same sequence. That is valuable for teaching and testing. A fixed seed is not suitable when you expect a fresh unpredictable game each run.

`nextInt(1, 7)` includes one and excludes seven, so its possible results are one through six. `nextInt(6)` includes zero and excludes six. Off-by-one mistakes in random bounds can silently remove an outcome or create an impossible one. The lower bound must be less than the upper bound.

Create and reuse a generator rather than reseeding it every time you want a value. Changing the number or order of calls changes later results even with the same initial seed. For production security tokens or passwords, use an appropriate security API such as `SecureRandom`, not this teaching generator. Security is not a property supplied merely by the word “random.”

Use a Boolean random result to simulate two choices, an integer for discrete labels, and a floating-point result for a suitable approximate interval. The choice should match the model. Do not generate a double, multiply, and round carelessly when a bounded integer method already expresses your need.

<a id="practice-05"></a>
## Student practice

**[Open the student worksheet](#chapter-05-exercises--decisions-and-random-values)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-05"></a>
## Recap and next steps

An `if` condition controls a particular body, not every later statement. A category chain must be ordered to protect invalid cases and mutually exclusive choices. Random bounds have explicit inclusive/exclusive meanings. Common interview questions include “How do independent `if` statements differ from `else if`?” and “Why would a test use a fixed seed?”

Check that you can explain the invalid-age path, predict each boundary case, and list all possible draw values. Modify the draw to produce labels one through twenty and explain why the upper bound is twenty-one. Then remove the fixed seed for manual exploration, while retaining deterministic validation separately.

[Course index](../README.md) · [Student worksheet](#chapter-05-exercises--decisions-and-random-values) · [Back to top](#chapter-5--decisions-and-random-values) · [Next: Math utilities, formatted output, and growth calculations](#chapter-6--math-utilities-formatted-output-and-growth-calculations)

---

<a id="chapter-06"></a>

# Chapter 6 — Math utilities, formatted output, and growth calculations

[Previous: Decisions and random values](#chapter-5--decisions-and-random-values) · [Course index](../README.md) · [Next: Nested decisions and working with text](#chapter-7--nested-decisions-and-working-with-text)

[Topics](#topics-and-examples-5) · [Examples](#example-growthreport) · **[Student worksheet](#chapter-06-exercises--math-utilities-formatted-output-and-growth-calculations)** · [Recap](#recap-and-next-steps-5)

<a id="prepare-06"></a>
**Prerequisites:** Review floating-point arithmetic, conditions and valid numeric input.

**Prepare for this chapter:**

- Open [GrowthReport.java](../examples/06-math-formatting-and-growth/GrowthReport.java); prepare 1000 5 1 2 and an invalid compounding count of zero.
- Write the meanings and units of P, r, n and t. Use a decimal point for input.

**Prediction question:** “If the input 5 means five percent, what value should r have in the formula?”

<a id="route-06"></a>
## Topics and examples

- [Reuse numerical tools with known meanings](#reuse-numerical-tools-with-known-meanings)
- [Separate stored values from displayed values](#separate-stored-values-from-displayed-values)
- [Model compound growth one input at a time](#model-compound-growth-one-input-at-a-time)
- [Explain the output instead of memorizing it](#explain-the-output-instead-of-memorizing-it)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| GrowthReport | [View example](#example-growthreport) | [Open source](../examples/06-math-formatting-and-growth/GrowthReport.java) |

**Demonstration focus:** Calculate annual growth by hand, then run the formatted report. Try zero rate and reject n=0 before calculation.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 01:27:28–02:03:47 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 5. **Java baseline:** 21.

**Learning goals:**

- Math constants and numerical methods.
- printf placeholders, precision, width, and alignment.
- Course project: compound interest; original savings-growth model.
- Floating-point limits, explicit locale, and educational money examples (supplement).

**Watch alongside:**

- [01:27:28 — math class](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=5248s), [matching section](#reuse-numerical-tools-with-known-meanings).
- [01:42:37 — printf 🖨️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=6157s), [matching section](#separate-stored-values-from-displayed-values).
- [01:56:14 — compound interest calculator](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=6974s), [matching section](#model-compound-growth-one-input-at-a-time).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-06"></a>

<a id="video-9"></a>
<a id="topic-06-01"></a>
## Reuse numerical tools with known meanings

The `Math` class supplies standard numerical constants and operations. You call its static members through the class, as in `Math.PI` or `Math.sqrt(25)`, without creating a Math object. These operations express mathematical intent more clearly than a handwritten approximation scattered through a program.

Common choices include `abs` for magnitude, `min` and `max` for bounds, `sqrt` for square roots, `pow` for powers, and `ceil`, `floor`, and `round` for distinct rounding operations. `Math.hypot(a, b)` computes a right triangle's hypotenuse while avoiding some overflow/underflow problems of a naive `sqrt(a*a + b*b)` expression. These methods still obey floating-point rules; they are not arbitrary-precision mathematics.

| Expression | Meaning | Example result |
| --- | --- | --- |
| `Math.abs(-4)` | Magnitude | `4` |
| `Math.pow(2, 3)` | Two raised to the third power | `8.0` |
| `Math.floor(-1.2)` | Greatest integer-valued double no larger than input | `-2.0` |
| `Math.ceil(-1.2)` | Smallest integer-valued double no smaller than input | `-1.0` |
| `Math.round(2.6)` | Nearest whole value under that method's rule | `3` as a `long` |
| `Math.sqrt(-1)` | No real double result | NaN |

Check domain restrictions before trusting a result. A square root of a negative number produces NaN in double arithmetic; it does not throw an exception simply because the input is mathematically inappropriate for real-valued measurement. `Double.isFinite` rejects both infinities and NaN when your model requires an ordinary finite number.

<a id="video-10"></a>
<a id="topic-06-02"></a>
## Separate stored values from displayed values

`printf` formats values using a format string and matching arguments. `%s` inserts text, `%d` an integer, `%f` a floating-point value, and `%n` the platform's line separator. `%.2f` displays two digits after the decimal point. Width and alignment let you make readable columns: `%10.2f` reserves a minimum width of ten, while `%-12s` left-aligns text in a minimum width of twelve.

Width is a minimum, not a truncation instruction. A long value can exceed the requested width. The number and type of arguments must agree with the placeholders. Passing a string to `%d` does not parse it; it can cause a formatting exception. Use `%%` for a literal percent sign, and prefer `%n` inside format strings when you want a normal platform line ending.

Locale affects decimal separators and other formatting details. The examples explicitly use `Locale.ROOT` to make documented inputs and outputs reproducible with a decimal point. A user-facing application may instead choose a user's locale deliberately. Silently depending on whatever happens to be configured on the test machine makes examples harder to compare.

<a id="video-11"></a>
<a id="topic-06-03"></a>
## Model compound growth one input at a time

The course's compound-interest project applies a formula. Our companion accepts a principal, an annual percentage, a positive compounding count per year, and a nonnegative duration. It also prints two geometry calculations to demonstrate Math and formatting in one complete program. This is a programming model with simplifying assumptions, not financial advice or a bank accounting implementation.

<a id="examples-06"></a>

<a id="example-06-growthreport"></a>

### Example: GrowthReport

**Complete runnable example:** [GrowthReport.java](../examples/06-math-formatting-and-growth/GrowthReport.java)

```java
import java.util.Locale;
import java.util.Scanner;

public class GrowthReport {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in).useLocale(Locale.ROOT)) {
            System.out.println("Principal, annual percent, compounds/year, years:");
            double principal = input.nextDouble();
            double annualPercent = input.nextDouble();
            int compoundsPerYear = input.nextInt();
            double years = input.nextDouble();
            if (!Double.isFinite(principal) || !Double.isFinite(annualPercent)
                    || !Double.isFinite(years) || principal < 0 || annualPercent < 0
                    || compoundsPerYear <= 0 || years < 0) {
                System.out.println("Invalid growth inputs");
                return;
            }
            double rate = annualPercent / 100.0;
            double amount = principal * Math.pow(1 + rate / compoundsPerYear,
                    compoundsPerYear * years);
            if (!Double.isFinite(amount)) {
                System.out.println("Result exceeds numeric range");
                return;
            }
            System.out.printf(Locale.ROOT, "%-12s %10.2f%n", "Final amount", amount);
            System.out.printf(Locale.ROOT, "Ramp length: %.1f%n", Math.hypot(3, 4));
            System.out.printf(Locale.ROOT, "Circle area: %.2f%n", Math.PI * 2 * 2);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/06-math-formatting-and-growth/GrowthReport.java
java -cp .java-build GrowthReport
```

Supply these input lines in order:

```text
1000 5 1 2
```

Expected standard output (not including terminal echoes of typed input):

```text
Principal, annual percent, compounds/year, years:
Final amount    1102.50
Ramp length: 5.0
Circle area: 12.57
```

[Back to this page's teaching navigation](#topics-and-examples-5)

The model is `A = P * (1 + r/n)^(n*t)`. `P` is the starting amount, `r` is the annual rate expressed as a fraction, `n` is periods per year, and `t` is years. The input `5` means five percent, so `annualPercent / 100.0` converts it to `0.05`. Skipping that conversion would model five hundred percent. Parentheses keep the sum inside the power, and `Math.pow` supplies exponentiation.

The validation precedes the calculation. A compounding count of zero would make the model undefined, so it is rejected rather than left to floating-point infinity. Negative rates can be meaningful in other models, but this deliberately restricted exercise rejects them. A restriction is a contract choice; describe it instead of calling every excluded input universally invalid.

The finite-input and finite-result checks are supplemental defensive practice. Finite inputs can still generate an infinite result when the exponent is too large. Checking only the input is therefore insufficient for a program that promises an ordinary displayed result. We catch malformed text later; the numeric-token assumption still applies here.

<a id="topic-06-04"></a>
## Explain the output instead of memorizing it

For a principal of 1,000, a five-percent annual rate, annual compounding, and two years, the result is `1000 * 1.05 * 1.05 = 1102.5`. Formatting shows `1102.50`. This hand calculation gives an independent way to check the code. A zero rate should preserve the principal, and zero years should also preserve it. Those are useful properties even when a result cannot easily be calculated by hand.

Formatting does not convert the internal number into exact decimal currency. A double stores an approximation. For exact decimal calculations, the reference introduces `BigDecimal` constructed from strings and explicit rounding decisions. Even that API cannot choose a financial model or rounding policy for you.

When a numerical result is wrong, inspect the raw inputs, the percent conversion, the formula's grouping, and integer-versus-floating-point division before changing the output format. A beautifully aligned incorrect answer remains incorrect. Add intermediate prints temporarily or inspect variables in a debugger to find the first divergence from your hand trace.

<a id="practice-06"></a>
## Student practice

**[Open the student worksheet](#chapter-06-exercises--math-utilities-formatted-output-and-growth-calculations)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-06"></a>
## Recap and next steps

Know which Math operation expresses your need, and distinguish a formula's variables from its display. Key syntax includes `Math.pow(base, exponent)`, `System.out.printf(Locale.ROOT, format, values)`, and finite-value checks. Interview questions include “Does `%.2f` make a double exact?” and “How do floor and casting differ for negative numbers?”

Check that you can map each input to the growth formula, explain why the compounding count must be positive, predict the zero-rate case, and describe every placeholder in the report. Modify the report to show interest earned as a separate line, then verify it against the final amount minus the principal.

[Course index](../README.md) · [Student worksheet](#chapter-06-exercises--math-utilities-formatted-output-and-growth-calculations) · [Back to top](#chapter-6--math-utilities-formatted-output-and-growth-calculations) · [Next: Nested decisions and working with text](#chapter-7--nested-decisions-and-working-with-text)

---

<a id="chapter-07"></a>

# Chapter 7 — Nested decisions and working with text

[Previous: Math utilities, formatted output, and growth calculations](#chapter-6--math-utilities-formatted-output-and-growth-calculations) · [Course index](../README.md) · [Next: Conversions and conditional expressions](#chapter-8--conversions-and-conditional-expressions)

[Topics](#topics-and-examples-6) · [Examples](#example-contactlabel) · **[Student worksheet](#chapter-07-exercises--nested-decisions-and-working-with-text)** · [Recap](#recap-and-next-steps-6)

<a id="prepare-07"></a>
**Prerequisites:** Review nested conditions, string variables and comparisons.

**Prepare for this chapter:**

- Open [ContactLabel.java](../examples/07-nested-decisions-and-strings/ContactLabel.java); prepare Mina@MUSEUM, Mina@ and @museum.
- Draw string indices and mark the delimiter and substring boundaries.

**Prediction question:** “What does indexOf return when @ is absent? Can that result safely be used for slicing?”

<a id="route-07"></a>
## Topics and examples

- [A question inside another question](#a-question-inside-another-question)
- [Strings are objects with useful operations](#strings-are-objects-with-useful-operations)
- [Extract a part only after finding its boundaries](#extract-a-part-only-after-finding-its-boundaries)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| ContactLabel | [View example](#example-contactlabel) | [Open source](../examples/07-nested-decisions-and-strings/ContactLabel.java) |

**Demonstration focus:** Predict all three paths. Compare equals with ==, then inspect the returned results of strip and case conversion.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 02:03:47–02:27:00 · **Study:** about 105 minutes, excluding exercises.

**Prerequisites:** Chapter 6. **Java baseline:** 21.

**Learning goals:**

- Nested conditions and readable alternatives.
- String length, characters, case conversion, trimming, and equality.
- Finding text and taking substrings.
- Index boundaries, immutable strings, and missing delimiters.

**Watch alongside:**

- [02:03:47 — nested if statements 🎟️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=7427s), [matching section](#a-question-inside-another-question).
- [02:10:20 — string methods](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=7820s), [matching section](#strings-are-objects-with-useful-operations).
- [02:18:55 — substrings](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=8335s), [matching section](#extract-a-part-only-after-finding-its-boundaries).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-07"></a>

<a id="video-12"></a>
<a id="topic-07-01"></a>
## A question inside another question

A nested `if` is an `if` inside another branch. It is useful when the second question makes sense only after the first condition is satisfied. For example, after checking whether a visitor has a pass, you might check whether that pass permits a special event. The outer condition controls whether the inner decision is reached at all.

Nested branches can also represent independent adjustments, such as applying a student reduction and then a separate membership reduction. Before coding, decide whether the rules are exclusive or cumulative. Replacing two independent conditions with `else if` can accidentally prevent a person who qualifies for both from receiving both. Nesting itself does not determine the policy; the structure you write does.

As nesting grows, tracing becomes harder. Give conditions meaningful names, use braces, and avoid adding an `else` whose matching `if` is visually unclear. Java associates an `else` with the nearest unmatched `if`, not with whichever indentation looks convincing. Chapter 9 introduces logical operators that can combine conditions; Chapter 12 introduces methods that can give a complex decision a clear name.

<a id="video-13"></a>
<a id="topic-07-02"></a>
## Strings are objects with useful operations

A `String` is immutable text. Its methods let you inspect or derive text without changing the existing string's contents. `length()` returns a count of UTF-16 code units, `charAt(index)` reads one code unit, and `indexOf` searches for a character or substring. `strip()` removes leading and trailing whitespace according to its documented Unicode-aware whitespace definition; `trim()` uses an older, narrower character rule. Neither removes spaces in the middle.

`toLowerCase` and `toUpperCase` return converted strings. For program commands and reproducible examples, explicitly choose `Locale.ROOT`. Human-language casing may require an appropriate user locale. Ignoring the returned value is a common error: calling `name.strip();` by itself does not update the variable. Assign the result when you want to use it later.

Text equality uses `equals`, or `equalsIgnoreCase` when that rule matches the problem. `==` compares references. It can appear to work for certain string literals because literals can share an interned object; that does not make it a content-comparison operation. Test with actual typed input or separately constructed strings to expose the difference. Null references require a guard before calling an instance method, or a deliberate null-safe comparison such as `"quit".equals(command)`.

| Operation on `"Prisms"` | Result | Boundary to remember |
| --- | --- | --- |
| `length()` | 6 | Last valid index is five |
| `charAt(0)` | `'P'` | Index zero is the first position |
| `indexOf('s')` | 3 | Returns the first match |
| `indexOf('@')` | -1 | Absence is not index zero |
| `substring(0, 3)` | `"Pri"` | End index is excluded |

<a id="video-14"></a>
<a id="topic-07-03"></a>
## Extract a part only after finding its boundaries

The companion program splits a simple label of the form `name@place`. Its purpose is to teach delimiter search and substrings, not to validate Internet email addresses. Real email syntax and identity verification are different problems. State that boundary so a small string example does not turn into a misleading validator.

<a id="examples-07"></a>

<a id="example-07-contactlabel"></a>

### Example: ContactLabel

**Complete runnable example:** [ContactLabel.java](../examples/07-nested-decisions-and-strings/ContactLabel.java)

```java
import java.util.Locale;
import java.util.Scanner;

public class ContactLabel {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Contact label (name@place):");
            String label = input.nextLine().strip();
            int separator = label.indexOf('@');
            if (separator > 0) {
                if (separator < label.length() - 1) {
                    String name = label.substring(0, separator);
                    String place = label.substring(separator + 1);
                    System.out.println("Name: " + name);
                    System.out.println("Place: " + place.toLowerCase(Locale.ROOT));
                    System.out.println("Is admin: " + name.equalsIgnoreCase("admin"));
                } else {
                    System.out.println("Missing place");
                }
            } else {
                System.out.println("Missing name or separator");
            }
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/07-nested-decisions-and-strings/ContactLabel.java
java -cp .java-build ContactLabel
```

Supply these input lines in order:

```text
  Mina@MUSEUM  
```

Expected standard output (not including terminal echoes of typed input):

```text
Contact label (name@place):
Name: Mina
Place: museum
Is admin: false
```

[Back to this page's teaching navigation](#topics-and-examples-6)

`indexOf('@')` returns the delimiter's index or minus one. The first condition requires at least one character before it. The nested condition requires a character after it. Only then does the program call `substring(0, separator)` and `substring(separator + 1)`. The delimiter is excluded from both pieces because the first end index stops before it and the second start index skips it.

```text
M i n a @ M U S E U M
0 1 2 3 4 5 6 7 8 9 10
        ^ delimiter
substring(0, 4) -> Mina
substring(5)    -> MUSEUM
```

Start indices are inclusive; end indices are exclusive. Valid substring bounds satisfy `0 <= start <= end <= length`. Empty substrings are allowed when start equals end. A missing delimiter must be handled before treating its minus-one result as a useful index. Otherwise a simple absent input can become an indexing exception.

The input is stripped once, then derived pieces are stored in separate variables. Lowercasing the place for display does not mutate `label` or `place`. An input such as `Mina@@Museum` is accepted by this deliberately simple splitter; if you require exactly one delimiter, add that rule explicitly and test it. It is better to document a small contract than to imply a comprehensive one.

<a id="practice-07"></a>
## Student practice

**[Open the student worksheet](#chapter-07-exercises--nested-decisions-and-working-with-text)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-07"></a>
## Recap and next steps

Nested conditions express dependent questions, and string methods express operations on immutable text. Common mistakes are an unguarded `indexOf` result, confusing length with the last index, using `==` for content, and forgetting to retain a returned string. Interview questions include “Why can `==` sometimes appear to work?” and “Why does substring exclude its end index?” The latter convention makes a slice's length `end - start` and supports adjacent non-overlapping slices.

Check that you can trace the missing-name and missing-place paths, explain both substring boundaries, and identify which operations create derived text. Modify the splitter to report the original place as well as its normalized form. Predict both lines before executing.

[Course index](../README.md) · [Student worksheet](#chapter-07-exercises--nested-decisions-and-working-with-text) · [Back to top](#chapter-7--nested-decisions-and-working-with-text) · [Next: Conversions and conditional expressions](#chapter-8--conversions-and-conditional-expressions)

---

<a id="chapter-08"></a>

# Chapter 8 — Conversions and conditional expressions

[Previous: Nested decisions and working with text](#chapter-7--nested-decisions-and-working-with-text) · [Course index](../README.md) · [Next: Switches, calculators, and combined conditions](#chapter-9--switches-calculators-and-combined-conditions)

[Topics](#topics-and-examples-7) · [Examples](#example-unitconverter) · **[Student worksheet](#chapter-08-exercises--conversions-and-conditional-expressions)** · [Recap](#recap-and-next-steps-7)

<a id="prepare-08"></a>
**Prerequisites:** Review conditions, floating-point division and formula grouping.

**Prepare for this chapter:**

- Open [UnitConverter.java](../examples/08-conversions-and-conditional-expressions/UnitConverter.java); prepare c-f 0, f-c 212 and kg-lb 1.
- Keep input unit, target unit and conversion direction beside the formulas.

**Prediction question:** “How does removing the parentheses from (f - 32) * 5.0 / 9.0 change its meaning?”

<a id="route-08"></a>
## Topics and examples

- [A conversion is a directional relationship](#a-conversion-is-a-directional-relationship)
- [Select a value with the conditional operator](#select-a-value-with-the-conditional-operator)
- [Temperature includes an offset](#temperature-includes-an-offset)
- [Use properties as well as examples](#use-properties-as-well-as-examples)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| UnitConverter | [View example](#example-unitconverter) | [Open source](../examples/08-conversions-and-conditional-expressions/UnitConverter.java) |

**Demonstration focus:** Check two known temperature points, then a round trip. Compare a simple conditional expression with an if statement for readability.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 02:27:00–02:49:05 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapter 7. **Java baseline:** 21.

**Learning goals:**

- Course project: weight converter; original distance converter companion.
- The conditional operator as an expression.
- Course project: temperature converter; original unit-conversion companion.
- Formula direction, validation, and boundary checks.

**Watch alongside:**

- [02:27:00 — weight converter 🏋️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=8820s), [matching section](#a-conversion-is-a-directional-relationship).
- [02:35:19 — ternary operator](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=9319s), [matching section](#select-a-value-with-the-conditional-operator).
- [02:41:10 — temperature converter 🌡️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=9670s), [matching section](#temperature-includes-an-offset).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-08"></a>

<a id="video-15"></a>
<a id="topic-08-01"></a>
## A conversion is a directional relationship

The course's weight converter applies a formula selected by a user. A conversion program needs three separate decisions: what unit the input uses, what formula transforms it, and what unit labels the result. If any one is wrong, even a plausible numerical answer becomes misleading. Keep the direction visible in the mode name instead of using a bare “option 1” throughout the calculation.

The companion below supports weight, distance, and temperature conversions. It groups related modes so that each branch clearly defines both a result and its unit. Weight conversion uses an approximate factor of 2.2046226218 pounds per kilogram. Distance uses the exact defined relationship of 1.609344 kilometres per mile, represented approximately as a double. The distinction between a definition and its stored approximation matters when explaining precision.

Multiplying converts in one direction; dividing by the same nonzero factor converts back. Do not multiply in both directions simply because both outputs look reasonable. A useful property check is a round trip: converting from A to B and back should recover approximately the starting measurement, within floating-point error.

<a id="video-16"></a>
<a id="topic-08-02"></a>
## Select a value with the conditional operator

The conditional operator has the form `condition ? valueWhenTrue : valueWhenFalse`. It is an **expression**, so it produces a value that can be assigned, returned, or passed to another operation. An `if` statement controls execution of statements. You can often express the same simple choice either way, but the two constructs play different grammatical roles.

Only the selected second or third operand is evaluated. This allows a conditional expression to avoid an operation in the unchosen branch, although ordinary readable validation is often clearer than packing safeguards into a large expression. Both value alternatives must have compatible types under Java's rules. Do not use a ternary as an excuse for nested puzzles or side effects.

| Requirement | Suitable form |
| --- | --- |
| Select a short unit label | Conditional expression |
| Choose between two simple formulas | Conditional expression, if readable |
| Print a message and exit on invalid data | `if` statement |
| Perform several distinct steps per branch | Usually `if`/`else` or a method |

In the code, `mode.equals("kg-lb") ? ... : ...` chooses between the two known directions after the outer branch has established that the mode is one of them. That outer guarantee is important: a ternary's false alternative is not automatically “invalid input.” It merely means its condition is false.

<a id="video-17"></a>
<a id="topic-08-03"></a>
## Temperature includes an offset

Temperature conversion differs from pure scaling because Celsius and Fahrenheit have different zero points. Celsius to Fahrenheit is `c * 9.0 / 5.0 + 32`; Fahrenheit to Celsius is `(f - 32) * 5.0 / 9.0`. Parentheses keep the offset subtraction before scaling in the inverse formula. Floating-point operands prevent an integer ratio such as `5 / 9` from becoming zero.

<a id="examples-08"></a>

<a id="example-08-unitconverter"></a>

### Example: UnitConverter

**Complete runnable example:** [UnitConverter.java](../examples/08-conversions-and-conditional-expressions/UnitConverter.java)

```java
import java.util.Locale;
import java.util.Scanner;

public class UnitConverter {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in).useLocale(Locale.ROOT)) {
            System.out.println("Mode (kg-lb/lb-kg/km-mi/mi-km/c-f/f-c), then value:");
            String mode = input.next();
            double value = input.nextDouble();
            if (!Double.isFinite(value)) {
                System.out.println("Use a finite value");
                return;
            }
            double result;
            String unit;
            if (mode.equals("kg-lb") || mode.equals("lb-kg")) {
                result = mode.equals("kg-lb") ? value * 2.2046226218 : value / 2.2046226218;
                unit = mode.equals("kg-lb") ? "lb" : "kg";
            } else if (mode.equals("km-mi") || mode.equals("mi-km")) {
                result = mode.equals("km-mi") ? value / 1.609344 : value * 1.609344;
                unit = mode.equals("km-mi") ? "mi" : "km";
            } else if (mode.equals("c-f") || mode.equals("f-c")) {
                result = mode.equals("c-f") ? value * 9.0 / 5.0 + 32 : (value - 32) * 5.0 / 9.0;
                unit = mode.equals("c-f") ? "F" : "C";
            } else {
                System.out.println("Unknown conversion");
                return;
            }
            System.out.printf(Locale.ROOT, "%.2f %s%n", result, unit);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/08-conversions-and-conditional-expressions/UnitConverter.java
java -cp .java-build UnitConverter
```

Supply these input lines in order:

```text
kg-lb 1
```

Expected standard output (not including terminal echoes of typed input):

```text
Mode (kg-lb/lb-kg/km-mi/mi-km/c-f/f-c), then value:
2.20 lb
```

[Back to this page's teaching navigation](#topics-and-examples-7)

The scanner reads one mode token and one numeric value. It uses an explicit locale so a decimal point has a reproducible meaning. A finite-value check prevents NaN or infinity from silently entering the example's model. The code does not ban negative temperatures, because they are meaningful. Negative masses are outside a usual physical model but are currently accepted as arithmetic inputs; tightening that rule should be a deliberate mode-specific validation change.

The assignment of `unit` occurs in the same branch as `result`, which reduces the chance of displaying a correct value with the wrong label. The unknown-mode branch returns before either value is printed. Java's definite-assignment checks help ensure those variables are initialized on every continuing path.

<a id="topic-08-04"></a>
## Use properties as well as examples

| Check | Expected relationship |
| --- | --- |
| `0 c-f` | 32 Fahrenheit |
| `212 f-c` | 100 Celsius |
| `1.609344 km-mi` | Approximately one mile |
| `1 kg-lb`, then convert back | Approximately one kilogram |
| Unknown mode | Clear message rather than a guessed formula |

Known reference points can reveal swapped operations quickly. An arbitrary value may produce a believable but wrong result. Round-trip tests are helpful but not sufficient alone: two mutually wrong formulas could undo each other. Combine independent known points with properties and explicit input validation.

Formatting to two decimals makes the output concise. It also loses visible information, so do not feed the rounded display back into a high-precision round-trip check and expect exact recovery. Compare numerical results with an appropriate tolerance, or explain that your exercise promises only a display rounded to a chosen precision.

<a id="practice-08"></a>
## Student practice

**[Open the student worksheet](#chapter-08-exercises--conversions-and-conditional-expressions)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-08"></a>
## Recap and next steps

The conditional operator selects one value, and a conversion requires direction, arithmetic, and units. Common mistakes include reversing the factor, forgetting the Fahrenheit offset, writing `5 / 9` as integer division, and treating every false ternary condition as invalid. Interview questions include “How does an expression differ from a statement?” and “Are both ternary alternatives evaluated?”

Check that you can derive the inverse of a scale factor, trace the program's unknown mode, explain why the temperature formulas use doubles, and choose a known boundary to test. Add a centimetres/metres pair and retain the same separation between mode, calculation, and unit label.

[Course index](../README.md) · [Student worksheet](#chapter-08-exercises--conversions-and-conditional-expressions) · [Back to top](#chapter-8--conversions-and-conditional-expressions) · [Next: Switches, calculators, and combined conditions](#chapter-9--switches-calculators-and-combined-conditions)

---

<a id="chapter-09"></a>

# Chapter 9 — Switches, calculators, and combined conditions

[Previous: Conversions and conditional expressions](#chapter-8--conversions-and-conditional-expressions) · [Course index](../README.md) · [Next: While loops and a guessing game](#chapter-10--while-loops-and-a-guessing-game)

[Topics](#topics-and-examples-8) · [Examples](#example-calculator) · **[Student worksheet](#chapter-09-exercises--switches-calculators-and-combined-conditions)** · [Recap](#recap-and-next-steps-8)

<a id="prepare-09"></a>
**Prerequisites:** Review if/else, Boolean conditions and conditional expressions.

**Prepare for this chapter:**

- Open [Calculator.java](../examples/09-switches-calculator-and-logic/Calculator.java); prepare four operations, zero division and an unknown operator.
- Have an AND/OR truth table and four interval boundary inputs ready.

**Prediction question:** “When right is zero, should every operation be rejected or only division?”

<a id="route-09"></a>
## Topics and examples

- [Dispatch on a discrete choice](#dispatch-on-a-discrete-choice)
- [A calculator with a clear input contract](#a-calculator-with-a-clear-input-contract)
- [Combine and negate conditions](#combine-and-negate-conditions)
- [Express ranges precisely](#express-ranges-precisely)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| Calculator | [View example](#example-calculator) | [Open source](../examples/09-switches-calculator-and-logic/Calculator.java) |

**Demonstration focus:** Demonstrate one arrow-switch branch at a time. Use a null guard or interval check to explain short-circuit evaluation.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 02:49:05–03:21:23 · **Study:** about 105 minutes, excluding exercises.

**Prerequisites:** Chapter 8. **Java baseline:** 21.

**Learning goals:**

- Arrow switch rules and traditional fall-through.
- Course project: calculator; original four-operation calculator.
- Logical AND, OR, NOT, and short-circuit evaluation.
- Division by zero, unsupported operations, and meaningful errors.

**Watch alongside:**

- [02:49:05 — enhanced switches](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=10145s), [matching section](#dispatch-on-a-discrete-choice).
- [02:57:42 — calculator program](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=10662s), [matching section](#a-calculator-with-a-clear-input-contract).
- [03:09:58 — logical operators](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=11398s), [matching section](#combine-and-negate-conditions).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-09"></a>

<a id="video-18"></a>
<a id="topic-09-01"></a>
## Dispatch on a discrete choice

A `switch` is useful when one value selects among several named alternatives: a command, operation symbol, enum constant, or day label. An `if` chain is still useful for ranges and unrelated conditions. Choosing the construct that matches the decision makes the program easier to read and less likely to repeat the same comparison incorrectly.

Arrow rules, such as `case "+" -> result = left + right;`, execute the matching rule without falling through into the following one. Traditional colon-style switch groups can fall through unless control leaves them, often with `break`. The course calls the newer form enhanced switches and notes Java 14; the arrow and switch-expression forms used here are available in Java 21 without preview flags.

A switch **statement** performs actions. A switch **expression** produces a value, as in `double result = switch (operator) { ... };`. An expression must cover all possibilities the compiler requires. A multi-statement expression arm uses `yield` to supply its result. Do not confuse `yield` with `return`, which exits the surrounding method. For this chapter's calculator, a statement is convenient because the default arm prints a message and returns.

<a id="video-19"></a>
<a id="topic-09-02"></a>
## A calculator with a clear input contract

The calculator reads a finite left operand, an operator token, and a finite right operand. It handles four operations and reports an unknown operation. It rejects a zero divisor explicitly, because double division by zero can otherwise produce infinity rather than the exception a beginner might expect.

<a id="examples-09"></a>

<a id="example-09-calculator"></a>

### Example: Calculator

**Complete runnable example:** [Calculator.java](../examples/09-switches-calculator-and-logic/Calculator.java)

```java
import java.util.Locale;
import java.util.Scanner;

public class Calculator {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in).useLocale(Locale.ROOT)) {
            System.out.println("Left number, operator, right number:");
            double left = input.nextDouble();
            String operator = input.next();
            double right = input.nextDouble();
            if (!Double.isFinite(left) || !Double.isFinite(right)) {
                System.out.println("Use finite operands");
                return;
            }
            if (operator.equals("/") && right == 0) {
                System.out.println("Cannot divide by zero");
                return;
            }
            double result;
            switch (operator) {
                case "+" -> result = left + right;
                case "-" -> result = left - right;
                case "*" -> result = left * right;
                case "/" -> result = left / right;
                default -> {
                    System.out.println("Unknown operator");
                    return;
                }
            }
            System.out.printf(Locale.ROOT, "Result: %.2f%n", result);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/09-switches-calculator-and-logic/Calculator.java
java -cp .java-build Calculator
```

Supply these input lines in order:

```text
2 + 3
```

Expected standard output (not including terminal echoes of typed input):

```text
Left number, operator, right number:
Result: 5.00
```

[Back to this page's teaching navigation](#topics-and-examples-8)

The validation happens before dispatch. The division guard combines two facts: the operator is division, and the divisor is zero. Other operations are allowed to use zero. If the operation is unknown, the default branch returns; it does not pretend that an uninitialized result is a legitimate answer. Notice that comparing a double to zero is appropriate here: the input rule is specifically about an exact zero divisor, not approximate equality between computed measurements.

The program still assumes well-formed numeric tokens. Its finite operands can overflow during multiplication or addition, so an extension could reject non-finite results as well. That improvement belongs in the arithmetic contract; formatting cannot repair it. Each operator and each rejection path has a separate expected-output test.

<a id="video-20"></a>
<a id="topic-09-03"></a>
## Combine and negate conditions

`&&` means logical AND, `||` means logical OR, and `!` negates a Boolean. AND requires both operands to be true; OR requires at least one. Negation changes true to false and false to true. These operators combine conditions, not arbitrary numbers.

| A | B | `A && B` | `A \|\| B` |
| --- | --- | --- | --- |
| false | false | false | false |
| false | true | false | true |
| true | false | false | true |
| true | true | true | true |

`&&` and `||` short-circuit from left to right. For `text != null && !text.isBlank()`, the method call is skipped when text is null. For `x < 0 || x > 100`, the right test need not run if the left test already establishes that x is outside the range. This is both a logical rule and an execution rule. Reversing a null guard can make a supposedly protective condition throw an exception.

Single `&` and `|` can also operate on booleans, but evaluate both operands. They have other uses on integer bit patterns. Use the short-circuit forms for ordinary conditional logic unless you deliberately need different evaluation behavior. Avoid using a side-effecting method merely as part of an elaborate condition; separating it often improves clarity.

<a id="topic-09-04"></a>
## Express ranges precisely

To check that a temperature is inside an inclusive range, write `temperature >= 10 && temperature <= 25`. To check that it is outside, write `temperature < 10 || temperature > 25`. Java does not support mathematical chained comparisons such as `10 <= temperature <= 25`. The first comparison would produce a Boolean, which cannot then be compared numerically with twenty-five.

Operator precedence puts `!` before `&&`, and `&&` before `||`. Parentheses can make a policy clearer even where precedence already supplies the desired grouping. For example, `(student && hasPass) || member` visually groups one way to qualify. Negating an entire condition requires parentheses: `!(a && b)` is equivalent to `!a || !b`, not `!a && !b`.

Choose boundary tests that reflect inclusive wording. If the requirement allows ten through twenty-five, test nine, ten, twenty-five, and twenty-six. For a combined policy, cover combinations of the contributing flags. A long condition that has only been tested with every flag true has barely been tested at all.

<a id="practice-09"></a>
## Student practice

**[Open the student worksheet](#chapter-09-exercises--switches-calculators-and-combined-conditions)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-09"></a>
## Recap and next steps

Switch dispatch fits discrete alternatives; logical operators express relationships among Boolean facts. Common mistakes include colon-switch fall-through, confusing statement and expression arms, an incorrectly grouped range, using `&&` where outside-range logic requires `||`, and evaluating an unsafe expression before its guard. Interview questions include “What is short-circuiting?” and “Why does an arrow case not need a break?”

Check that you can trace all calculator arms, explain the zero-divisor condition, and rewrite a two-branch range check with its logical equivalent. Add a modulo operation only after deciding what numeric type and zero behavior you intend it to have.

[Course index](../README.md) · [Student worksheet](#chapter-09-exercises--switches-calculators-and-combined-conditions) · [Back to top](#chapter-9--switches-calculators-and-combined-conditions) · [Next: While loops and a guessing game](#chapter-10--while-loops-and-a-guessing-game)

---

<a id="chapter-10"></a>

# Chapter 10 — While loops and a guessing game

[Previous: Switches, calculators, and combined conditions](#chapter-9--switches-calculators-and-combined-conditions) · [Course index](../README.md) · [Next: Counted loops and nested repetition](#chapter-11--counted-loops-and-nested-repetition)

[Topics](#topics-and-examples-9) · [Examples](#example-guessinggame) · **[Student worksheet](#chapter-10-exercises--while-loops-and-a-guessing-game)** · [Recap](#recap-and-next-steps-9)

<a id="prepare-10"></a>
**Prerequisites:** Review logical operators and random bounds.

**Prepare for this chapter:**

- Open [GuessingGame.java](../examples/10-while-loops-and-guessing-game/GuessingGame.java) with its fixed seed; prepare inputs 0, 5 and 1.
- Draw separate attempts, won and secret columns; distinguish input count from valid-attempt count.

**Prediction question:** “Should rejecting zero increase attempts? When is the next loop condition checked?”

<a id="route-10"></a>
## Topics and examples

- [Repeat while a condition still holds](#repeat-while-a-condition-still-holds)
- [Model a guessing round with explicit state](#model-a-guessing-round-with-explicit-state)
- [Trace iterations as state transitions](#trace-iterations-as-state-transitions)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| GuessingGame | [View example](#example-guessinggame) | [Open source](../examples/10-while-loops-and-guessing-game/GuessingGame.java) |

**Demonstration focus:** Trace all three state values, then show a first-guess win, three misses and end-of-input. Compare while with do-while.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 03:21:23–03:43:33 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapter 9. **Java baseline:** 21.

**Learning goals:**

- Loop conditions, changing state, and termination.
- while versus do-while.
- Course project: number guessing; original bounded guessing companion.
- Attempts, feedback, and invalid choices.

**Watch alongside:**

- [03:21:23 — while loops ♾️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=12083s), [matching section](#repeat-while-a-condition-still-holds).
- [03:33:47 — number guessing game](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=12827s), [matching section](#model-a-guessing-round-with-explicit-state).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-10"></a>

<a id="video-21"></a>
<a id="topic-10-01"></a>
## Repeat while a condition still holds

A loop repeats a body under a rule. A `while` loop tests its Boolean condition before each iteration. If the condition is false initially, the body runs zero times. After the body finishes normally, execution returns to the test. A loop is not automatically finite: the program must either make its condition false, break out, return, or otherwise terminate.

A `do`/`while` loop runs its body before checking the condition, so it runs at least once. That is useful for a menu or a prompt that must appear once even if the first answer ends the interaction. Its syntax ends with a semicolon after the condition. Choose the form that reflects whether the body is allowed to run zero times rather than using one by habit.

```mermaid
flowchart TD
    A[Initialize state] --> B{Continue condition?}
    B -->|Yes| C[Execute body]
    C --> D[Update state]
    D --> B
    B -->|No| E[Continue after loop]
```

The update is a logical responsibility, not always a separate line at the bottom. Reading a new answer can change the condition. Incrementing an attempt counter can limit repetitions. The important question is “What can make the next test different?” If nothing can, and the first test is true, you likely created an infinite loop.

Input loops have another stopping condition: no more input. `hasNextInt()` checks whether the next token is a valid integer without consuming it. If it is false, your program must decide whether to stop or consume and reject the bad token. Rechecking the same unconsumed bad token forever is a common bug. The companion chooses to end its round on malformed numeric input or EOF; later exercises can introduce recovery.

<a id="video-22"></a>
<a id="topic-10-02"></a>
## Model a guessing round with explicit state

The course builds a number guessing game. The original companion here chooses a number from one through ten, allows three valid guesses, and reports whether a guess should be higher or lower. A fixed random seed makes its documented run repeatable. Invalid out-of-range numbers are rejected without consuming a valid attempt; that rule is deliberate and should appear in your explanation.

<a id="examples-10"></a>

<a id="example-10-guessinggame"></a>

### Example: GuessingGame

**Complete runnable example:** [GuessingGame.java](../examples/10-while-loops-and-guessing-game/GuessingGame.java)

```java
import java.util.Random;
import java.util.Scanner;

public class GuessingGame {
    public static void main(String[] args) {
        Random random = new Random(42);
        int secret = random.nextInt(1, 11);
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Guess a number from 1 to 10:");
            int attempts = 0;
            boolean won = false;
            while (attempts < 3 && !won && input.hasNextInt()) {
                int guess = input.nextInt();
                if (guess < 1 || guess > 10) {
                    System.out.println("Outside range");
                    continue;
                }
                attempts++;
                if (guess == secret) {
                    won = true;
                } else {
                    System.out.println(guess < secret ? "Higher" : "Lower");
                }
            }
            if (won) {
                System.out.println("Correct after " + attempts + " attempts");
            } else {
                System.out.println("Round ended; secret was " + secret);
            }
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/10-while-loops-and-guessing-game/GuessingGame.java
java -cp .java-build GuessingGame
```

Supply these input lines in order:

```text
1
```

Expected standard output (not including terminal echoes of typed input):

```text
Guess a number from 1 to 10:
Correct after 1 attempts
```

[Back to this page's teaching navigation](#topics-and-examples-9)

Three pieces of state answer three different questions: `secret` is the selected answer, `attempts` counts accepted guesses, and `won` records whether the round succeeded. The condition `attempts < 3 && !won && input.hasNextInt()` says a new iteration is possible only while all three conditions permit it. Because AND short-circuits, no input token is requested after the game has already ended by success or by the attempt limit.

The range check comes before `attempts++`, so a number outside one through ten does not count. Its `continue` jumps to the next condition test. A valid guess increments the counter even when it is correct. Thus the first correct guess reports one attempt, not zero. The final branch distinguishes success from all other ways of ending the round, including exhausted input.

<a id="topic-10-03"></a>
## Trace iterations as state transitions

For the seeded demonstration the secret is one. Consider guesses zero, five, then one:

| Before iteration | Input | Body action | State afterward |
| --- | --- | --- | --- |
| attempts 0, won false | 0 | Reject range; continue | attempts 0, won false |
| attempts 0, won false | 5 | Count; print Lower | attempts 1, won false |
| attempts 1, won false | 1 | Count; mark success | attempts 2, won true |

The next condition fails on `!won`, so no fourth input is read. This trace separates input, rule application, state change, and termination. If a loop seems to ignore your limit, record those four parts instead of adding arbitrary `break` statements until the output looks right.

An invariant is a fact that remains true at a chosen point in repeated execution. Here, at each condition test, the valid-attempt count is between zero and three. You do not need advanced formal methods to use an invariant; even a plain sentence like “invalid guesses leave attempts unchanged” helps test the intended behavior.

Loops can be bounded in one sense and still wait indefinitely for a person to type. Three valid attempts do not impose a wall-clock timeout, and an unlimited sequence of rejected guesses is still possible. That is acceptable for this console exercise. Automated validation supplies finite input and a process timeout to catch accidental nontermination.

<a id="practice-10"></a>
## Student practice

**[Open the student worksheet](#chapter-10-exercises--while-loops-and-a-guessing-game)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-10"></a>
## Recap and next steps

Key syntax is initialization, `while (condition)`, a state-changing body, and a clearly explained exit. Common mistakes include a semicolon immediately after `while`, never updating a controlling variable, counting rejected input accidentally, and checking EOF only after an unsafe read. Interview questions include “Can a while loop run zero times?” and “What guarantees this particular loop will stop for the supplied input?”

Check that you can trace a first-guess win, three misses, an invalid-range guess, and empty input. Change the limit to five in a named variable and update the invariant and tests together. Add retry-on-malformed-input only after deciding which token must be consumed to make progress.

[Course index](../README.md) · [Student worksheet](#chapter-10-exercises--while-loops-and-a-guessing-game) · [Back to top](#chapter-10--while-loops-and-a-guessing-game) · [Next: Counted loops and nested repetition](#chapter-11--counted-loops-and-nested-repetition)

---

<a id="chapter-11"></a>

# Chapter 11 — Counted loops and nested repetition

[Previous: While loops and a guessing game](#chapter-10--while-loops-and-a-guessing-game) · [Course index](../README.md) · [Next: Methods, overloads, and scope](#chapter-12--methods-overloads-and-scope)

[Topics](#topics-and-examples-10) · [Examples](#example-seatgrid) · **[Student worksheet](#chapter-11-exercises--counted-loops-and-nested-repetition)** · [Recap](#recap-and-next-steps-10)

<a id="prepare-11"></a>
**Prerequisites:** The student can trace a while condition and counter update.

**Prepare for this chapter:**

- Open [SeatGrid.java](../examples/11-for-loops-and-nested-repetition/SeatGrid.java) and draw a small two-by-three grid.
- Prepare to compare the scopes of continue, break and return.

**Prediction question:** “Does an inner continue skip one seat or the whole outer row?”

<a id="route-11"></a>
## Topics and examples

- [Make the counter's lifecycle visible](#make-the-counters-lifecycle-visible)
- [Stop the loop or skip the current iteration](#stop-the-loop-or-skip-the-current-iteration)
- [A loop inside another loop](#a-loop-inside-another-loop)
- [Count the work and test the empty case](#count-the-work-and-test-the-empty-case)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| SeatGrid | [View example](#example-seatgrid) | [Open source](../examples/11-for-loops-and-nested-repetition/SeatGrid.java) |

**Demonstration focus:** Predict coordinates and newlines, then change the excluded column. Trace both counters and the for update on a small grid.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 03:43:33–04:04:27 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapter 10. **Java baseline:** 21.

**Learning goals:**

- for initialization, test, and update.
- break and continue.
- Nested loops and row/column reasoning.
- Off-by-one errors and hand tracing.

**Watch alongside:**

- [03:43:33 — for loops](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=13413s), [matching section](#make-the-counters-lifecycle-visible).
- [03:53:33 — break & continue](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=14013s), [matching section](#stop-the-loop-or-skip-the-current-iteration).
- [03:55:45 — nested loops](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=14145s), [matching section](#a-loop-inside-another-loop).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-11"></a>

<a id="video-23"></a>
<a id="topic-11-01"></a>
## Make the counter's lifecycle visible

A basic `for` loop groups initialization, a continuation condition, and an update: `for (int i = 0; i < count; i++)`. Initialization runs once, the condition is checked before every iteration, and the update runs after a normally completed body. This structure is useful when one counter describes repeated work, such as numbering seats or traversing an array.

Starting at zero and testing `< count` yields exactly `count` iterations when count is nonnegative. The sequence is zero through count minus one. Starting at one and testing `<= count` can also yield count iterations, but the values have a different meaning. Choose the version that matches the model. Array positions start at zero; human seat labels may start at one.

The variable declared in a for initializer is scoped to that loop. It is not automatically available afterward. A for loop is not inherently safer or more finite than a while loop: `for (;;) { ... }` has no condition that becomes false, and an incorrect update can prevent progress. Its advantage is making a common repeated-work pattern compact and visible.

<a id="video-24"></a>
<a id="topic-11-02"></a>
## Stop the loop or skip the current iteration

`break` exits the nearest enclosing loop. `continue` skips the rest of the current iteration. In a basic for loop, continue still leads to the update expression before the next condition test. In a while loop, continue goes directly to the condition, so a counter update placed at the bottom of the body can be skipped accidentally.

Use these statements when they simplify a genuine rule: stop searching after a match, skip an excluded item, or end a menu when requested. Excessive jumps make a small loop hard to trace. Sometimes placing the rest of the body inside a clear condition is easier than using several continues.

| Statement | Effect in a basic for loop |
| --- | --- |
| Normal end of body | Update, then test again |
| `continue` | Skip remaining body; update, then test |
| `break` | Exit nearest loop; do not perform its next update |
| `return` | Exit the entire current method |

<a id="video-25"></a>
<a id="topic-11-03"></a>
## A loop inside another loop

Nested loops are useful when each outer item requires several inner operations. A seating grid has rows, and every row has columns. For each row, the inner counter starts again at its initializer. Failing to reset it is a common bug when manually writing the same idea with while loops.

<a id="examples-11"></a>

<a id="example-11-seatgrid"></a>

### Example: SeatGrid

**Complete runnable example:** [SeatGrid.java](../examples/11-for-loops-and-nested-repetition/SeatGrid.java)

```java
public class SeatGrid {
    public static void main(String[] args) {
        for (int row = 1; row <= 3; row++) {
            for (int column = 1; column <= 4; column++) {
                if (column == 2) {
                    continue;
                }
                System.out.print(row + ":" + column + " ");
            }
            System.out.println();
        }
        for (int seat = 1; seat <= 10; seat++) {
            if (seat == 4) {
                break;
            }
            System.out.println("Seat " + seat);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/11-for-loops-and-nested-repetition/SeatGrid.java
java -cp .java-build SeatGrid
```

Expected standard output (not including terminal echoes of typed input):

```text
1:1 1:3 1:4 
2:1 2:3 2:4 
3:1 3:3 3:4 
Seat 1
Seat 2
Seat 3
```

[Back to this page's teaching navigation](#topics-and-examples-10)

The outer loop chooses rows one through three. The inner loop chooses columns one through four but skips column two. `print` leaves successive seat labels on the same row; the outer body's `println()` ends that row after the inner loop finishes. A separate loop then demonstrates break by printing only seats one, two, and three.

The continue applies to the inner loop, so skipping column two does not skip the rest of its row. Likewise, an unlabelled break inside the inner loop would leave only that inner loop, not both loops. Java offers labelled jumps, but they are unnecessary for this example. Prefer a small method or a clear condition before reaching for more complicated control flow.

```text
row 1: column 1 → skip 2 → column 3 → column 4 → newline
row 2: column 1 → skip 2 → column 3 → column 4 → newline
row 3: column 1 → skip 2 → column 3 → column 4 → newline
```

<a id="topic-11-04"></a>
## Count the work and test the empty case

Without the skip, three rows times four columns would execute the inner body twelve times. With the skip, the body is still entered twelve times, but only nine seat labels are printed. Distinguishing iteration count from printed output matters when estimating work or diagnosing an unexpected counter.

For r rows and c columns, a simple full grid does r × c inner visits. If both dimensions grow with n, that can become quadratic work. You do not need to optimize a three-by-four example, but learning to count work prepares you to recognize when nested loops are expensive. A nested loop is not automatically wrong; it may express exactly the necessary work.

Test zero rows, zero columns, one row, and one column in your modifications. Empty dimensions should produce a behavior you can explain. If your loop condition accidentally uses `<= length` with a zero-based index, it will try one position too many. Write the first and final counter values on paper before executing instead of guessing which operator to change.

Debug with a tiny grid. A two-by-three trace is easier to inspect than ten thousand rows. Add temporary prints containing both row and column, or watch the counters in a debugger. Once the pattern is correct, remove diagnostic noise that no longer helps the user.

<a id="practice-11"></a>
## Student practice

**[Open the student worksheet](#chapter-11-exercises--counted-loops-and-nested-repetition)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-11"></a>
## Recap and next steps

For loops group a counter's lifecycle, continue skips an iteration's remainder, and break exits the nearest loop. Common mistakes include an off-by-one bound, putting the newline in the wrong loop, misunderstanding which loop a jump affects, and skipping a necessary while-loop update. Interview questions include “Does continue execute a for loop's update?” and “How many times does this nested body run?”

Check that you can predict every printed coordinate and the final seat label. Modify the excluded column and compare a hand trace with the actual grid. Then write the same counted sequence with a while loop and identify which responsibilities moved out of the loop header.

[Course index](../README.md) · [Student worksheet](#chapter-11-exercises--counted-loops-and-nested-repetition) · [Back to top](#chapter-11--counted-loops-and-nested-repetition) · [Next: Methods, overloads, and scope](#chapter-12--methods-overloads-and-scope)

---

<a id="chapter-12"></a>

# Chapter 12 — Methods, overloads, and scope

[Previous: Counted loops and nested repetition](#chapter-11--counted-loops-and-nested-repetition) · [Course index](../README.md) · [Next: Building programs from smaller methods](#chapter-13--building-programs-from-smaller-methods)

[Topics](#topics-and-examples-11) · [Examples](#example-methodworkshop) · **[Student worksheet](#chapter-12-exercises--methods-overloads-and-scope)** · [Recap](#recap-and-next-steps-11)

<a id="prepare-12"></a>
**Prerequisites:** Review variables, call order and an array as a mutable box.

**Prepare for this chapter:**

- Open [MethodWorkshop.java](../examples/12-methods-overloading-and-scope/MethodWorkshop.java) with a before/after state table.
- Draw the width value, readings reference and array element separately.

**Prediction question:** “Does assigning a new parameter value affect the caller in the same way as mutating an array element?”

<a id="route-12"></a>
## Topics and examples

- [Give a reusable operation a name](#give-a-reusable-operation-a-name)
- [Share a name when parameter lists differ](#share-a-name-when-parameter-lists-differ)
- [Understand scope and value passing](#understand-scope-and-value-passing)
- [Design a small contract](#design-a-small-contract)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| MethodWorkshop | [View example](#example-methodworkshop) | [Open source](../examples/12-methods-overloading-and-scope/MethodWorkshop.java) |

**Demonstration focus:** Run both overloads, then trace change line by line. Discuss explicit method inputs and results instead of global variables.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 04:04:27–04:30:57 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 11. **Java baseline:** 21.

**Learning goals:**

- Parameters, arguments, return values, and void.
- Method signatures and overload selection.
- Local, block, instance, and static scope.
- Pass-by-value and method contracts (supplement).

**Watch alongside:**

- [04:04:27 — methods](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=14667s), [matching section](#give-a-reusable-operation-a-name).
- [04:19:51 — overloaded methods](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=15591s), [matching section](#share-a-name-when-parameter-lists-differ).
- [04:25:59 — variable scope](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=15959s), [matching section](#understand-scope-and-value-passing).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-12"></a>

<a id="video-26"></a>
<a id="topic-12-01"></a>
## Give a reusable operation a name

A method groups instructions behind a name and a parameter list. A caller supplies arguments, the method does its work, and it may return a result. Methods let you describe a program as meaningful operations instead of one long sequence of low-level statements. Reuse is valuable, but so are clear responsibility and the ability to test a calculation independently from console input.

A declaration such as `static int perimeter(int width, int height)` says that callers provide two integers and receive an integer. `return` supplies that result and ends the method. A `void` method supplies no result value, although it can still print, mutate objects, or perform other work. Printing a result and returning it are different decisions: a returned value can be used in another calculation without producing console output.

Parameters are local names in the called method. Arguments are the caller's supplied expressions. The caller does not need variables with the same names as the parameters. A call such as `perimeter(3, 4)` works because the argument values are copied into the parameter variables. Parentheses invoke a method; merely writing its name does not perform the calculation.

<a id="examples-12"></a>

<a id="example-12-methodworkshop"></a>

### Example: MethodWorkshop

**Complete runnable example:** [MethodWorkshop.java](../examples/12-methods-overloading-and-scope/MethodWorkshop.java)

```java
public class MethodWorkshop {
    static int perimeter(int width, int height) {
        return 2 * (width + height);
    }

    static double perimeter(double radius) {
        return 2 * Math.PI * radius;
    }

    static void change(int value, int[] readings) {
        value = 99;
        readings[0] = 99;
        readings = new int[] {0};
    }

    public static void main(String[] args) {
        int width = 3;
        int[] readings = {5};
        System.out.println("Rectangle: " + perimeter(width, 4));
        System.out.printf(java.util.Locale.ROOT, "Circle: %.2f%n", perimeter(2.0));
        change(width, readings);
        System.out.println("Width: " + width + ", first reading: " + readings[0]);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/12-methods-overloading-and-scope/MethodWorkshop.java
java -cp .java-build MethodWorkshop
```

Expected standard output (not including terminal echoes of typed input):

```text
Rectangle: 14
Circle: 12.57
Width: 3, first reading: 99
```

[Back to this page's teaching navigation](#topics-and-examples-11)

The rectangle method returns a result without reading input or printing. That small contract makes it easy to check zero dimensions, different sizes, and any chosen validation policy. The main method coordinates demonstration output. This separation is enough for a beginner; it does not require a framework or a layered enterprise architecture.

<a id="video-27"></a>
<a id="topic-12-02"></a>
## Share a name when parameter lists differ

Overloaded methods have the same name but different parameter lists. This example has a two-int rectangle calculation and a one-double circle calculation. The compiler chooses an applicable overload from the argument types and count at the call site. Return type alone cannot distinguish two overloads with otherwise identical signatures.

Use overloading when callers are asking the same conceptual operation with different inputs. Avoid using it to conceal unrelated work behind a convenient name. Numeric conversions can make an overload applicable even if a literal's type is not an exact match, but surprising overload sets can be hard to reason about. Prefer a small, unambiguous API for beginner programs.

`perimeter(width, 4)` selects the two-int version. `perimeter(2.0)` selects the one-double version. You cannot select the rectangle version merely because you assign a call's result to an int; overload selection does not work backward from a hoped-for return type in that way. Later, overriding will describe subclass behavior with an inherited signature; it is a different mechanism.

<a id="video-28"></a>
<a id="topic-12-03"></a>
## Understand scope and value passing

Scope determines where a name can be used. A local declared in a method belongs to that method's scope, and a block can introduce a narrower scope. Two unrelated methods can each have a local named `width`; those names do not create shared storage. A field belongs to an object or, if static, to a class. Do not turn a local calculation into global mutable state merely to avoid learning parameters and returns.

Java always passes arguments by value. For an int argument, the copied value is an integer. For an array or other object argument, the copied value is a reference. The method can use that copied reference to mutate the shared object, but assigning a different object to the parameter does not replace the caller's reference.

```mermaid
flowchart LR
    CW[caller width: 3] -. copy .-> PV[parameter value: 3 then 99]
    CR[caller readings reference] --> A[array element: 5 then 99]
    PR[parameter readings reference] --> A
    PR -. reassignment .-> B[new array element: 0]
```

In `change`, `value = 99` changes only the local parameter. `readings[0] = 99` mutates the array reached by both references. `readings = new int[] {0}` then changes only the parameter reference. The caller still sees its original array, now containing ninety-nine. This is pass-by-value of a reference, not pass-by-reference.

The array syntax is a small preview before Chapter 14. You can understand the argument-passing rule by treating the array as a mutable box. Do not infer that arrays have magical parameter rules; any mutable object reference follows the same copy principle.

<a id="topic-12-04"></a>
## Design a small contract

A useful method name says what result or action it provides. Document assumptions such as “dimensions are nonnegative.” Choose whether invalid arguments should be rejected, returned as an explicit absence, or handled elsewhere. The early perimeter method assumes valid small dimensions; a later version can validate and use a wider result type. Keeping the contract visible avoids treating every short example as a complete geometry library.

When debugging a method call, inspect the arguments just before the call, the parameter values just after entry, and the returned value before the caller uses it. A stack frame records a particular method invocation's execution state. Recursion and detailed JVM layout are outside this course; the conceptual call-frame model is enough to understand why separate calls have separate local variables.

<a id="practice-12"></a>
## Student practice

**[Open the student worksheet](#chapter-12-exercises--methods-overloads-and-scope)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-12"></a>
## Recap and next steps

Methods express operations with inputs and optional outputs. Overloading differs by parameters, scope limits name visibility, and Java passes values even when those values are references. Common mistakes include forgetting to use a returned value, confusing print with return, declaring an unnecessary static field, and thinking parameter reassignment replaces the caller's object.

Interview questions include “Can return type alone overload a method?” and “Why can a method change an array element but not replace the caller's array variable?” Check that you can answer both using the actual code, predict its final line, and extract another pure calculation without moving console reads into it.

[Course index](../README.md) · [Student worksheet](#chapter-12-exercises--methods-overloads-and-scope) · [Back to top](#chapter-12--methods-overloads-and-scope) · [Next: Building programs from smaller methods](#chapter-13--building-programs-from-smaller-methods)

---

<a id="chapter-13"></a>

# Chapter 13 — Building programs from smaller methods

[Previous: Methods, overloads, and scope](#chapter-12--methods-overloads-and-scope) · [Course index](../README.md) · [Next: Arrays, input, and linear search](#chapter-14--arrays-input-and-linear-search)

[Topics](#topics-and-examples-12) · [Examples](#example-balancemenu) · **[Student worksheet](#chapter-13-exercises--building-programs-from-smaller-methods)** · [Recap](#recap-and-next-steps-12)

<a id="prepare-13"></a>
**Prerequisites:** The student can define and call small methods with returned results.

**Prepare for this chapter:**

- Open [BalanceMenu.java](../examples/13-balance-menu-and-dice-roller/BalanceMenu.java) and [DiceReport.java](../examples/13-balance-menu-and-dice-roller/DiceReport.java); prepare show, deposit 25, withdraw 40, withdraw 999 and quit.
- Keep a balance trace. Use integer play tokens rather than designing a real banking system.

**Prediction question:** “Should a rejected withdrawal of 999 change the balance?”

<a id="route-13"></a>
## Topics and examples

- [Plan behavior before writing a menu](#plan-behavior-before-writing-a-menu)
- [Assign a responsibility to each method](#assign-a-responsibility-to-each-method)
- [Separate random generation from presentation](#separate-random-generation-from-presentation)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| BalanceMenu | [View example](#example-balancemenu) | [Open source](../examples/13-balance-menu-and-dice-roller/BalanceMenu.java) |
| DiceReport | [View example](#example-dicereport) | [Open source](../examples/13-balance-menu-and-dice-roller/DiceReport.java) |

**Demonstration focus:** Predict each menu transition. Discuss random generation, picture formatting and summation separately; test an invalid dice count.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 04:30:57–05:03:26 · **Study:** about 150 minutes, excluding exercises.

**Prerequisites:** Chapter 12. **Java baseline:** 21.

**Learning goals:**

- Course project: banking; original educational balance-menu companion.
- Separating input, calculations, and display.
- Course project: dice roller; original dice-report companion.
- Tracing state changes and testing deterministic logic.

**Watch alongside:**

- [04:30:57 — banking program](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=16257s), [matching section](#plan-behavior-before-writing-a-menu).
- [04:51:26 — dice roller program](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=17486s), [matching section](#separate-random-generation-from-presentation).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-13"></a>

<a id="video-29"></a>
<a id="topic-13-01"></a>
## Plan behavior before writing a menu

The course's banking program combines input, conditions, loops, and methods. Our original companion manages whole play tokens. It is an educational balance model, with no accounts, persistence, security, interest, or currency rounding. That smaller domain lets you focus on state transitions without presenting a classroom menu as a banking system.

Write the supported actions first: show the balance, deposit a positive amount, withdraw an available positive amount, and quit. Then decide what each action may change. Showing a balance must not modify it. A rejected withdrawal must leave it unchanged. Quitting should end the loop. These statements are testable requirements, not merely a list of features.

<a id="examples-13"></a>

<a id="example-13-balancemenu"></a>

### Example: BalanceMenu

**Complete runnable example:** [BalanceMenu.java](../examples/13-balance-menu-and-dice-roller/BalanceMenu.java)

```java
import java.util.Scanner;

public class BalanceMenu {
    static int deposit(int balance, int amount) {
        return balance + amount;
    }

    static int withdraw(int balance, int amount) {
        return balance - amount;
    }

    public static void main(String[] args) {
        int balance = 100;
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Commands: show, deposit N, withdraw N, quit");
            boolean running = true;
            while (running && input.hasNext()) {
                String command = input.next();
                switch (command) {
                    case "show" -> System.out.println("Balance: " + balance);
                    case "deposit", "withdraw" -> {
                        if (!input.hasNextInt()) {
                            System.out.println("Amount must be an integer");
                            if (input.hasNextLine()) {
                                input.nextLine();
                            }
                            continue;
                        }
                        int amount = input.nextInt();
                        if (amount <= 0) {
                            System.out.println("Amount must be positive");
                        } else if (command.equals("withdraw") && amount > balance) {
                            System.out.println("Insufficient tokens");
                        } else if (command.equals("deposit") && amount > Integer.MAX_VALUE - balance) {
                            System.out.println("Balance limit reached");
                        } else {
                            balance = command.equals("deposit")
                                    ? deposit(balance, amount) : withdraw(balance, amount);
                            System.out.println("Balance: " + balance);
                        }
                    }
                    case "quit" -> running = false;
                    default -> System.out.println("Unknown command");
                }
            }
            System.out.println("Goodbye");
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/13-balance-menu-and-dice-roller/BalanceMenu.java
java -cp .java-build BalanceMenu
```

Supply these input lines in order:

```text
show
deposit 25
withdraw 40
withdraw 999
deposit -2
deposit abc
show
quit
```

Expected standard output (not including terminal echoes of typed input):

```text
Commands: show, deposit N, withdraw N, quit
Balance: 100
Balance: 125
Balance: 85
Insufficient tokens
Amount must be positive
Amount must be an integer
Balance: 85
Goodbye
```

[Back to this page's teaching navigation](#topics-and-examples-12)

`main` owns the scanner, current balance, and menu loop. `deposit` and `withdraw` express the arithmetic after validation has established their preconditions. Because an int is passed by value, calling `deposit(balance, amount)` alone would not update the caller. The returned value must be assigned back to `balance`.

The loop checks `input.hasNext()` so EOF ends normally. For amount commands, `hasNextInt()` avoids blindly reading malformed numeric input. If a bad token is present, `nextLine()` consumes the rest of that command line before retrying. This is a recovery policy: commands containing an invalid amount do not partially execute. Unknown words report an unknown command. The simple token-based interface does not enforce one command per line for otherwise valid tokens; a stricter line parser is a useful later variation.

Validation protects the state before mutation. A positive withdrawal larger than the balance is rejected. A deposit larger than `Integer.MAX_VALUE - balance` is rejected before adding, avoiding integer overflow in this nonnegative-balance model. Checking `balance + amount > Integer.MAX_VALUE` after adding would be too late because the addition itself could overflow.

```mermaid
flowchart TD
    R[Read command] --> Q{quit?}
    Q -->|Yes| E[Exit]
    Q -->|No| V[Validate command and amount]
    V --> A{Accepted?}
    A -->|No| M[Report reason; preserve balance]
    A -->|Yes| U[Compute and assign new balance]
    M --> R
    U --> R
```

The automated demonstration includes successful actions followed by insufficient funds, a negative amount, malformed text, and a final show. That final show verifies that rejection did not corrupt the earlier valid balance. Testing only the printed error message would miss a program that reports rejection but changes state anyway.

<a id="topic-13-02"></a>
## Assign a responsibility to each method

| Responsibility | Where it belongs here | Reason |
| --- | --- | --- |
| Read a command | Main/menu coordinator | Owns the input resource |
| Decide whether amount is acceptable | Explicit branch before mutation | Keeps the state transition visible |
| Calculate new balance | Small arithmetic method | Easy to predict and test |
| Display feedback | Main/menu coordinator | Calculation does not depend on console formatting |

For a larger program, validation could live inside a balance object or service so no caller can bypass it. That refinement belongs after learning encapsulation. Do not add classes merely because a diagram of a large application has them; use the simplest structure that enforces the current contract.

<a id="video-30"></a>
<a id="topic-13-03"></a>
## Separate random generation from presentation

The dice roller practices the same decomposition with a different problem. A user requests a bounded count of dice, each die produces a value one through six, a picture represents that value, and the total sums the results. These are separate operations, so a picture-formatting change should not alter the random bounds.

<a id="example-13-dicereport"></a>

### Example: DiceReport

**Complete runnable example:** [DiceReport.java](../examples/13-balance-menu-and-dice-roller/DiceReport.java)

```java
import java.util.Random;
import java.util.Scanner;

public class DiceReport {
    static int roll(Random random) {
        return random.nextInt(1, 7);
    }

    static String picture(int face) {
        return switch (face) {
            case 1 -> "[ . ]";
            case 2 -> "[ : ]";
            case 3 -> "[: .]";
            case 4 -> "[:: ]";
            case 5 -> "[::.]";
            case 6 -> "[:::]";
            default -> "[ ? ]";
        };
    }

    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Number of dice (1..20):");
            int count = input.nextInt();
            if (count < 1 || count > 20) {
                System.out.println("Invalid dice count");
                return;
            }
            Random random = new Random(42);
            int total = 0;
            for (int i = 0; i < count; i++) {
                int face = roll(random);
                total += face;
                System.out.println(face + " " + picture(face));
            }
            System.out.println("Total: " + total);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/13-balance-menu-and-dice-roller/DiceReport.java
java -cp .java-build DiceReport
```

Supply these input lines in order:

```text
3
```

Expected standard output (not including terminal echoes of typed input):

```text
Number of dice (1..20):
3 [: .]
4 [:: ]
1 [ . ]
Total: 8
```

[Back to this page's teaching navigation](#topics-and-examples-12)

`roll(Random random)` uses a caller-supplied generator, which makes ownership clear and avoids resetting the sequence on every roll. `picture(int face)` is deterministic: a face has the same picture every time. The loop coordinates them and accumulates the total. The ASCII pictures are intentionally simple; interpreting them as pips is a display convention rather than another random operation.

The count is limited to one through twenty to keep the demonstration readable. Its valid total lies between count and six times count. That property provides a check independent of any seeded sequence. A fixed seed supplies a reproducible sample, while the range property checks the model more generally. Neither proves a generator is suitable for security or gambling applications.

<a id="practice-13"></a>
## Student practice

**[Open the student worksheet](#chapter-13-exercises--building-programs-from-smaller-methods)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-13"></a>
## Recap and next steps

Small programs become manageable when each operation has a clear role and each mutation follows validation. Common mistakes include failing to assign a returned balance, changing state before rejecting an action, reading a bad token repeatedly, and creating a new seeded generator inside every roll.

Interview questions include “Why is printing separate from calculation?” and “How would you test that an invalid withdrawal preserves state?” Check that you can explain each method's inputs and outputs, trace a full menu session, and change the dice picture without affecting totals. Add a transaction count only after defining whether rejected commands should count.

[Course index](../README.md) · [Student worksheet](#chapter-13-exercises--building-programs-from-smaller-methods) · [Back to top](#chapter-13--building-programs-from-smaller-methods) · [Next: Arrays, input, and linear search](#chapter-14--arrays-input-and-linear-search)

---

<a id="chapter-14"></a>

# Chapter 14 — Arrays, input, and linear search

[Previous: Building programs from smaller methods](#chapter-13--building-programs-from-smaller-methods) · [Course index](../README.md) · [Next: Varargs, two-dimensional arrays, and quizzes](#chapter-15--varargs-two-dimensional-arrays-and-quizzes)

[Topics](#topics-and-examples-13) · [Examples](#example-workshopsearch) · **[Student worksheet](#chapter-14-exercises--arrays-input-and-linear-search)** · [Recap](#recap-and-next-steps-13)

<a id="prepare-14"></a>
**Prerequisites:** Review for loops, method arguments and string content comparison.

**Prepare for this chapter:**

- Open [WorkshopSearch.java](../examples/14-arrays-input-and-linear-search/WorkshopSearch.java); prepare zero names, two names and an absent target.
- Draw indices zero through length minus one, with -1 reserved for absence.

**Prediction question:** “How many search-body executions occur for an empty array? May an absent result be used directly as an index?”

<a id="route-14"></a>
## Topics and examples

- [Store a fixed-size sequence](#store-a-fixed-size-sequence)
- [Allocate before filling](#allocate-before-filling)
- [Search in a predictable order](#search-in-a-predictable-order)
- [Preserve the distinction between position and identity](#preserve-the-distinction-between-position-and-identity)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| WorkshopSearch | [View example](#example-workshopsearch) | [Open source](../examples/14-arrays-input-and-linear-search/WorkshopSearch.java) |

**Demonstration focus:** Demonstrate filling, first match and absence. Change < to <= in a copy and explain why absence often exposes that defect.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 05:03:26–05:28:07 · **Study:** about 105 minutes, excluding exercises.

**Prerequisites:** Chapter 13. **Java baseline:** 21.

**Learning goals:**

- Creating fixed-size arrays and reading length.
- Indexed and enhanced-for traversal.
- Filling arrays from input.
- Linear search, absent values, and empty arrays.

**Watch alongside:**

- [05:03:26 — arrays](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=18206s), [matching section](#store-a-fixed-size-sequence).
- [05:12:35 — enter user input into an array ➡️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=18755s), [matching section](#allocate-before-filling).
- [05:20:38 — search an array](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=19238s), [matching section](#search-in-a-predictable-order).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-14"></a>

<a id="video-31"></a>
<a id="topic-14-01"></a>
## Store a fixed-size sequence

An array stores a fixed number of elements of one component type. `new String[3]` creates an array with three reference slots. `new int[3]` creates three integer slots initialized to zero. The array length is fixed after creation, but its elements can be replaced. To change the number of slots, create another array or use a collection such as ArrayList later.

Indices run from zero through `length - 1`. The length is accessed as `array.length`, without parentheses. A string's length is obtained by the method `text.length()`. Keeping this syntax distinction clear avoids a surprisingly common beginner compiler error. An empty array has length zero and no valid element index.

The type of a `String[]` variable is an array reference type. Assigning it to a second variable copies the reference, so both can reach the same array. Each element in that array is itself a string reference. This is one reason arrays are a useful bridge between simple values and general objects.

```text
names reference → [ 0: reference → "Prisms" ]
                  [ 1: reference → "Echoes" ]
length = 2; valid indices = 0 and 1
```

An enhanced-for loop, `for (String name : names)`, is convenient when you need each value but not its position. Use an indexed loop when assigning elements or reporting an index. Reassigning the enhanced-for local variable does not replace an array element; mutating an object reached by that variable is a different operation.

<a id="video-32"></a>
<a id="topic-14-02"></a>
## Allocate before filling

The companion asks for a count, validates a small allowed range, creates an array of that size, and reads one workshop name per slot. A count of zero is accepted so the empty case is part of the model rather than an accidental crash. The count line is read as a line and parsed explicitly; this avoids mixing token and line consumption for workshop names.

<a id="examples-14"></a>

<a id="example-14-workshopsearch"></a>

### Example: WorkshopSearch

**Complete runnable example:** [WorkshopSearch.java](../examples/14-arrays-input-and-linear-search/WorkshopSearch.java)

```java
import java.util.Scanner;

public class WorkshopSearch {
    static int find(String[] names, String target) {
        for (int i = 0; i < names.length; i++) {
            if (names[i].equalsIgnoreCase(target)) {
                return i;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Number of workshops (0..10):");
            int count = Integer.parseInt(input.nextLine());
            if (count < 0 || count > 10) {
                System.out.println("Invalid count");
                return;
            }
            String[] names = new String[count];
            for (int i = 0; i < names.length; i++) {
                names[i] = input.nextLine();
            }
            System.out.println("Search for:");
            String target = input.nextLine();
            int index = find(names, target);
            System.out.println(index >= 0 ? "Found at index " + index : "Not found");
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/14-arrays-input-and-linear-search/WorkshopSearch.java
java -cp .java-build WorkshopSearch
```

Supply these input lines in order:

```text
2
Prisms
Echoes
echoes
```

Expected standard output (not including terminal echoes of typed input):

```text
Number of workshops (0..10):
Search for:
Found at index 1
```

[Back to this page's teaching navigation](#topics-and-examples-13)

The filling loop uses `i < names.length`. At each iteration, `i` identifies one allocated slot. Every slot is assigned before the search runs, so the search can safely call an instance string method on it. If a caller supplies an arbitrary array containing nulls, the helper's current contract is not satisfied; a reusable general-purpose version should decide how null entries are handled.

The count parser assumes a well-formed integer line. The program reports an out-of-range numeric count but does not yet recover from nonnumeric text. Distinguish those cases when testing: numeric range validation and parsing errors are separate responsibilities. Chapter 23 explains how to catch `NumberFormatException` specifically.

<a id="video-33"></a>
<a id="topic-14-03"></a>
## Search in a predictable order

Linear search checks entries one at a time until it finds a match or reaches the end. The helper returns the first matching index, or minus one for absence. Minus one is useful because it is outside the valid index range, including for an empty array. The caller must check the result before using it to index the array.

The search uses `equalsIgnoreCase`, so its contract treats `Echoes` and `echoes` as matching. That choice is appropriate for this small label example; it is not automatically the right equality rule for every identifier. Decide whether leading/trailing spaces, duplicate names, and case differences matter before writing a more general search.

| Input arrangement | Work before result | Returned value |
| --- | --- | --- |
| Match first | One comparison | 0 |
| Match last in n entries | n comparisons | n - 1 |
| No match | n comparisons | -1 |
| Empty array | Zero comparisons | -1 |

For n elements, worst-case linear-search work grows in proportion to n, often written O(n). The notation describes growth, not an exact elapsed time. There is no need to replace a two-item array with a sophisticated index; understanding the cost helps you choose when a different structure becomes worthwhile.

<a id="topic-14-04"></a>
## Preserve the distinction between position and identity

An index is a position, not a permanent identifier. If you later move elements, index one can describe a different workshop. A stable identifier belongs to the data model rather than its current array ordering. This course companion does not implement the training repository's task-manager assignment; the general distinction is still important for interviews and future applications.

Test a first match, a later match, no match, duplicate matches, and empty input. A loop using `<= names.length` may seem to work whenever it returns early, then fail only when the item is absent. That makes the absent case especially valuable. Use a debugger to inspect the final index and condition instead of deleting the last element to silence the exception.

<a id="practice-14"></a>
## Student practice

**[Open the student worksheet](#chapter-14-exercises--arrays-input-and-linear-search)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-14"></a>
## Recap and next steps

Arrays provide fixed-size indexed storage; allocation and filling are separate steps; linear search needs an explicit absence contract. Common mistakes include `<= length`, confusing string and array length syntax, assuming reference slots start as empty strings, and indexing with minus one. Interview questions include “Why does an empty array search return immediately?” and “Does assigning one array variable to another copy its elements?”

Check that you can draw both levels of references in a string array, explain why all slots are filled before searching, and predict the result for duplicate workshop names. Modify the helper to return the last matching index and compare its stopping behavior with the original.

[Course index](../README.md) · [Student worksheet](#chapter-14-exercises--arrays-input-and-linear-search) · [Back to top](#chapter-14--arrays-input-and-linear-search) · [Next: Varargs, two-dimensional arrays, and quizzes](#chapter-15--varargs-two-dimensional-arrays-and-quizzes)

---

<a id="chapter-15"></a>

# Chapter 15 — Varargs, two-dimensional arrays, and quizzes

[Previous: Arrays, input, and linear search](#chapter-14--arrays-input-and-linear-search) · [Course index](../README.md) · [Next: Games that combine methods, arrays, and decisions](#chapter-16--games-that-combine-methods-arrays-and-decisions)

[Topics](#topics-and-examples-14) · [Examples](#example-sciencequiz) · **[Student worksheet](#chapter-15-exercises--varargs-two-dimensional-arrays-and-quizzes)** · [Recap](#recap-and-next-steps-14)

<a id="prepare-15"></a>
**Prerequisites:** Review array traversal, methods and basic scoring.

**Prepare for this chapter:**

- Open [ScienceQuiz.java](../examples/15-varargs-2d-arrays-and-quiz/ScienceQuiz.java); prepare all-correct inputs 1/2 and all-wrong inputs 2/1.
- Draw aligned questions, choices and answers, then a separate ragged array.

**Prediction question:** “Displayed choices start at one while indices start at zero. Where should that conversion happen?”

<a id="route-15"></a>
## Topics and examples

- [Accept a variable number of arguments](#accept-a-variable-number-of-arguments)
- [Two dimensions are arrays containing arrays](#two-dimensions-are-arrays-containing-arrays)
- [Keep a quiz's related data aligned](#keep-a-quizs-related-data-aligned)
- [Decide how a wrong answer differs from invalid input](#decide-how-a-wrong-answer-differs-from-invalid-input)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| ScienceQuiz | [View example](#example-sciencequiz) | [Open source](../examples/15-varargs-2d-arrays-and-quiz/ScienceQuiz.java) |

**Demonstration focus:** Explain an empty varargs sum, then trace questions and options. After changing a question, check parallel-array alignment.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 05:28:07–05:59:14 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 14. **Java baseline:** 21.

**Learning goals:**

- Variable-length arguments and array-backed parameters.
- Arrays of arrays and rectangular or ragged data.
- Course project: quiz; original short science quiz.
- Keeping questions, options, and answers consistent.

**Watch alongside:**

- [05:28:07 — varargs](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=19687s), [matching section](#accept-a-variable-number-of-arguments).
- [05:34:36 — 2d arrays](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=20076s), [matching section](#two-dimensions-are-arrays-containing-arrays).
- [05:44:13 — quiz game](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=20653s), [matching section](#keep-a-quizs-related-data-aligned).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-15"></a>

<a id="video-34"></a>
<a id="topic-15-01"></a>
## Accept a variable number of arguments

A varargs parameter lets callers supply zero or more arguments of one component type. `static int total(int... scores)` accepts calls such as `total()`, `total(1)`, and `total(1, 0, 1)`. Inside the method, `scores` is an int array. A caller can also pass an existing int array directly.

Varargs is call-site convenience, not an unlimited new data structure. A method can have at most one varargs parameter, and it must be the final parameter. You cannot declare both `total(int[])` and `total(int...)` as distinct overloads because they have the same relevant array parameter type. Keep overloads unambiguous when combining varargs with other signatures.

The sum loop returns zero for an empty array because zero is the additive identity. An average has no equally obvious result for zero readings, so it needs a different empty-input contract. Decide whether to reject that case or represent absence rather than accidentally dividing by zero. General sum methods can also overflow; the small quiz scores stay within a deliberately tiny range.

<a id="video-35"></a>
<a id="topic-15-02"></a>
## Two dimensions are arrays containing arrays

`String[][] choices` is an array whose elements refer to string arrays. A rectangular two-by-two arrangement is one possible shape, not a requirement. Java permits rows of different lengths and null row references. When traversing a potentially ragged array, use each row's own length rather than assuming every row matches row zero.

```mermaid
flowchart LR
    C[choices array] --> R0[row 0 array]
    C --> R1[row 1 array]
    R0 --> A[1. Sun]
    R0 --> B[2. Moon]
    R1 --> D[1. Oxygen]
    R1 --> E[2. Water]
```

The diagram shows separate row objects, not a single guaranteed contiguous rectangle. Accessing `choices[1][0]` first selects row one, then element zero of that row. The two bounds must both be valid. An exception can therefore result from the outer index, the inner index, or a null row; inspect which assumption failed.

<a id="video-36"></a>
<a id="topic-15-03"></a>
## Keep a quiz's related data aligned

The course demonstrates a quiz with questions, choices, and correct answers. Our original companion contains two short science questions. One array stores question text, a two-dimensional array stores each question's options, and a third array stores the correct displayed answer number. The same outer index links these arrays.

<a id="examples-15"></a>

<a id="example-15-sciencequiz"></a>

### Example: ScienceQuiz

**Complete runnable example:** [ScienceQuiz.java](../examples/15-varargs-2d-arrays-and-quiz/ScienceQuiz.java)

```java
import java.util.Scanner;

public class ScienceQuiz {
    static int total(int... scores) {
        int sum = 0;
        for (int score : scores) {
            sum += score;
        }
        return sum;
    }

    public static void main(String[] args) {
        String[] questions = {"Which is a star?", "What freezes at 0 C (at standard pressure)?"};
        String[][] choices = {{"1. Sun", "2. Moon"}, {"1. Oxygen", "2. Water"}};
        int[] answers = {1, 2};
        int[] scores = new int[questions.length];
        try (Scanner input = new Scanner(System.in)) {
            for (int i = 0; i < questions.length; i++) {
                System.out.println(questions[i]);
                for (String choice : choices[i]) {
                    System.out.println(choice);
                }
                int guess = input.nextInt();
                scores[i] = guess == answers[i] ? 1 : 0;
            }
        }
        System.out.println("Score: " + total(scores) + "/" + questions.length);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/15-varargs-2d-arrays-and-quiz/ScienceQuiz.java
java -cp .java-build ScienceQuiz
```

Supply these input lines in order:

```text
1
2
```

Expected standard output (not including terminal echoes of typed input):

```text
Which is a star?
1. Sun
2. Moon
What freezes at 0 C (at standard pressure)?
1. Oxygen
2. Water
Score: 2/2
```

[Back to this page's teaching navigation](#topics-and-examples-14)

For each question, the outer loop prints its text. An enhanced-for loop prints that question's choices without needing their indices. The program reads a numeric guess and stores either one or zero in the corresponding score slot. `total(scores)` then demonstrates passing an existing array to a varargs method.

Displayed choices start at one for a person, while Java array indices start at zero. The answer array deliberately stores displayed numbers, so the code compares the guess directly with `answers[i]`; it does not subtract one and accidentally mix conventions. If you instead stored correct option indices, you would need to convert the user's answer at a well-defined boundary.

Parallel arrays work for this small example but have an important invariant: the question, row of choices, correct answer, and score must all refer to the same question at each index. Adding a question to only one array breaks that relationship. After learning classes, a `Question` object containing its own text, choices, and answer can make the relationship harder to violate. Do not make that refactor before understanding the simpler representation.

<a id="topic-15-04"></a>
## Decide how a wrong answer differs from invalid input

Currently any well-formed integer other than the correct answer scores zero. That includes a choice outside the displayed range. An extension could reject out-of-range answers and ask again rather than counting them as wrong. Those are different policies; neither should emerge accidentally from the code. Nonnumeric input still violates this demonstration's numeric-token assumption.

Test all correct, all wrong, and a mix. Also check a ragged set of choices if you modify the questions. A quiz with no questions needs a defined summary, especially if you add a percentage calculation. `score / questions.length` is integer division if both values are ints, and division by an empty count is invalid. Use a guarded double calculation when a percentage is required.

A useful debugging habit is to inspect the shared outer index and the three associated values together. If the printed question is correct but grading is wrong, compare its answer entry and numbering convention before changing the scoring formula. A program can compile perfectly while its related data is misaligned.

<a id="practice-15"></a>
## Student practice

**[Open the student worksheet](#chapter-15-exercises--varargs-two-dimensional-arrays-and-quizzes)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-15"></a>
## Recap and next steps

Varargs exposes an array through convenient calling syntax, and a 2D Java array contains row references. Common mistakes include assuming every row has equal length, using the outer length for inner traversal, confusing displayed choice numbers with indices, and adding inconsistent parallel-array entries. Interview questions include “What type is a varargs parameter inside its method?” and “Can a Java two-dimensional array be ragged?”

Check that you can trace both loop levels, explain how the score array is populated, and predict the empty sum. Add a third original question and verify both the all-correct and all-wrong cases without changing the scoring algorithm.

[Course index](../README.md) · [Student worksheet](#chapter-15-exercises--varargs-two-dimensional-arrays-and-quizzes) · [Back to top](#chapter-15--varargs-two-dimensional-arrays-and-quizzes) · [Next: Games that combine methods, arrays, and decisions](#chapter-16--games-that-combine-methods-arrays-and-decisions)

---

<a id="chapter-16"></a>

# Chapter 16 — Games that combine methods, arrays, and decisions

[Previous: Varargs, two-dimensional arrays, and quizzes](#chapter-15--varargs-two-dimensional-arrays-and-quizzes) · [Course index](../README.md) · [Next: Classes, objects, and construction](#chapter-17--classes-objects-and-construction)

[Topics](#topics-and-examples-15) · [Examples](#example-rockpaperscissors) · **[Student worksheet](#chapter-16-exercises--games-that-combine-methods-arrays-and-decisions)** · [Recap](#recap-and-next-steps-15)

<a id="prepare-16"></a>
**Prerequisites:** Review arrays, decisions, methods, loops and seeded randomness.

**Prepare for this chapter:**

- Open [RockPaperScissors.java](../examples/16-rock-paper-scissors-and-symbol-game/RockPaperScissors.java) and [SymbolGame.java](../examples/16-rock-paper-scissors-and-symbol-game/SymbolGame.java) with the complete nine-pair outcome table.
- Use fictional tokens. Prepare triple, adjacent-pair, nonadjacent-pair and all-distinct symbol rows.

**Prediction question:** “With balance 20, stake 5 and gross payout 10, what is the new balance? Why not simply add ten?”

<a id="route-16"></a>
## Topics and examples

- [Separate a game's rules from its random choices](#separate-a-games-rules-from-its-random-choices)
- [Track a symbol game's balance explicitly](#track-a-symbol-games-balance-explicitly)
- [Test transitions rather than lucky runs](#test-transitions-rather-than-lucky-runs)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| RockPaperScissors | [View example](#example-rockpaperscissors) | [Open source](../examples/16-rock-paper-scissors-and-symbol-game/RockPaperScissors.java) |
| SymbolGame | [View example](#example-symbolgame) | [Open source](../examples/16-rock-paper-scissors-and-symbol-game/SymbolGame.java) |

**Demonstration focus:** Check deterministic rules before random choices. Use a nonadjacent pair to expose incomplete matching logic.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 05:59:14–06:41:47 · **Study:** about 150 minutes, excluding exercises.

**Prerequisites:** Chapter 15. **Java baseline:** 21.

**Learning goals:**

- Course project: rock-paper-scissors; original companion game.
- Course project: slot machine; original symbol-match simulation.
- Representing state and writing a complete rule table.
- Separating random generation from outcome evaluation (supplement).

**Watch alongside:**

- [05:59:14 — rock paper scissors](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=21554s), [matching section](#separate-a-games-rules-from-its-random-choices).
- [06:15:02 — slot machine](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=22502s), [matching section](#track-a-symbol-games-balance-explicitly).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-16"></a>

<a id="video-37"></a>
<a id="topic-16-01"></a>
## Separate a game's rules from its random choices

A game combines several familiar ideas: represent allowed values, accept a choice, generate another choice, evaluate rules, and decide whether to continue. Randomness can make manual exploration enjoyable, but it can also hide rule bugs. A strong design keeps outcome evaluation deterministic so every possible pairing can be checked directly.

For rock-paper-scissors there are only nine player/computer pairs. Three are draws, three are player wins, and three are player losses. Writing this table before the code prevents an incomplete chain of conditions from quietly omitting a case.

| Player \ Computer | Rock | Paper | Scissors |
| --- | --- | --- | --- |
| Rock | Draw | Loss | Win |
| Paper | Win | Draw | Loss |
| Scissors | Loss | Win | Draw |

<a id="examples-16"></a>

<a id="example-16-rockpaperscissors"></a>

### Example: RockPaperScissors

**Complete runnable example:** [RockPaperScissors.java](../examples/16-rock-paper-scissors-and-symbol-game/RockPaperScissors.java)

```java
import java.util.Locale;
import java.util.Random;
import java.util.Scanner;

public class RockPaperScissors {
    static boolean valid(String choice) {
        return choice.equals("rock") || choice.equals("paper") || choice.equals("scissors");
    }

    static String outcome(String player, String computer) {
        if (player.equals(computer)) {
            return "Draw";
        }
        boolean wins = player.equals("rock") && computer.equals("scissors")
                || player.equals("paper") && computer.equals("rock")
                || player.equals("scissors") && computer.equals("paper");
        return wins ? "Win" : "Loss";
    }

    public static void main(String[] args) {
        String[] choices = {"rock", "paper", "scissors"};
        Random random = new Random(42);
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("rock/paper/scissors, or quit:");
            while (input.hasNextLine()) {
                String player = input.nextLine().strip().toLowerCase(Locale.ROOT);
                if (player.equals("quit")) {
                    break;
                }
                if (!valid(player)) {
                    System.out.println("Invalid choice");
                    continue;
                }
                String computer = choices[random.nextInt(choices.length)];
                System.out.println("Computer: " + computer + "; " + outcome(player, computer));
            }
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/16-rock-paper-scissors-and-symbol-game/RockPaperScissors.java
java -cp .java-build RockPaperScissors
```

Supply these input lines in order:

```text
rock
quit
```

Expected standard output (not including terminal echoes of typed input):

```text
rock/paper/scissors, or quit:
Computer: scissors; Win
```

[Back to this page's teaching navigation](#topics-and-examples-15)

The input is stripped and normalized with an explicit locale. `valid` recognizes only the three game choices; `quit` is handled before that validation. The `outcome` helper first recognizes a draw, then computes the three winning relationships, and otherwise returns loss. Its contract assumes both choices are valid. The coordinator checks the human choice and selects the computer choice from a known valid array.

The order of random calls is controlled: invalid human input does not consume a computer selection. That makes retries easier to reason about, though a different policy could be valid if documented. The loop stops on quit or EOF. A fixed seed supports the documented transcript; replacing it with a normally seeded generator changes the sequence, not the win rules.

To test the rules independently, call `outcome` for all nine valid combinations. To test the interaction, supply an invalid line followed by a valid line and quit. Those checks answer different questions: a correct rule function can still be called incorrectly by a broken input loop.

<a id="video-38"></a>
<a id="topic-16-02"></a>
## Track a symbol game's balance explicitly

The course's slot-machine demonstration combines arrays, random values, methods, and a balance. Our original companion uses text symbols and fictional play tokens. The simplified payout rule is three equal symbols → five times the bet; any pair → twice the bet; no matches → zero. The rule is a teaching choice, not a model of real machine odds or financial returns.

<a id="example-16-symbolgame"></a>

### Example: SymbolGame

**Complete runnable example:** [SymbolGame.java](../examples/16-rock-paper-scissors-and-symbol-game/SymbolGame.java)

```java
import java.util.Random;
import java.util.Scanner;

public class SymbolGame {
    static int payout(String[] row, int bet) {
        if (row[0].equals(row[1]) && row[1].equals(row[2])) {
            return bet * 5;
        }
        if (row[0].equals(row[1]) || row[1].equals(row[2]) || row[0].equals(row[2])) {
            return bet * 2;
        }
        return 0;
    }

    public static void main(String[] args) {
        String[] symbols = {"sun", "moon", "star"};
        Random random = new Random(42);
        int balance = 20;
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Play-token bet (1..20), or 0 to stop:");
            while (balance > 0 && input.hasNextInt()) {
                int bet = input.nextInt();
                if (bet == 0) {
                    break;
                }
                if (bet < 1 || bet > balance || bet > 20) {
                    System.out.println("Invalid bet");
                    continue;
                }
                String[] row = new String[3];
                for (int i = 0; i < row.length; i++) {
                    row[i] = symbols[random.nextInt(symbols.length)];
                }
                balance = balance - bet + payout(row, bet);
                System.out.println(String.join(" | ", row));
                System.out.println("Balance: " + balance);
            }
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/16-rock-paper-scissors-and-symbol-game/SymbolGame.java
java -cp .java-build SymbolGame
```

Supply these input lines in order:

```text
5
0
```

Expected standard output (not including terminal echoes of typed input):

```text
Play-token bet (1..20), or 0 to stop:
star | sun | sun
Balance: 25
```

[Back to this page's teaching navigation](#topics-and-examples-15)

Each accepted round subtracts the stake and then adds the gross payout. If a five-token bet earns a two-times payout, the change is minus five plus ten, a net gain of five. Distinguish **payout** from **profit**; adding the payout without subtracting the stake would inflate the balance.

The payout method checks three-of-a-kind first because that row also contains pairs. Reversing those branches would award the smaller result to a triple. The pair condition includes positions zero and two as well as adjacent positions, so `sun, moon, sun` still qualifies. An omitted nonadjacent comparison is a classic hidden case.

| Row shape | Gross payout for bet b | Net balance change |
| --- | --- | --- |
| All three equal | 5b | +4b |
| Exactly one pair | 2b | +b |
| All distinct | 0 | -b |

The bet must be positive, no larger than the balance, and no larger than twenty. Zero is a stop command and is checked separately. Because the bet and symbols are tightly bounded, a small round's arithmetic is easy to reason about. This is not a general unbounded ledger; a long-running extension should define balance limits and overflow behavior.

<a id="topic-16-03"></a>
## Test transitions rather than lucky runs

A random sample may never generate the row that exposes your bug. Feed fixed rows to the payout method: one triple, each of the three pair arrangements, and all distinct. Test zero/negative/too-large bets through the interaction. Verify that a rejected bet leaves both the balance and the random sequence unchanged under the chosen policy.

Keep display methods from mutating the model. `String.join` formats the selected row; it should not generate another row. Calling the random generator once to decide a payout and again to display symbols would show a different game from the one scored. The general lesson applies beyond games: compute a result once, then render that result.

<a id="practice-16"></a>
## Student practice

**[Open the student worksheet](#chapter-16-exercises--games-that-combine-methods-arrays-and-decisions)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-16"></a>
## Recap and next steps

Small games are integration exercises in state, validation, and complete rule coverage. Common mistakes include an incomplete win table, treating invalid input as a loss, counting gross payout as profit, and matching a pair before checking a triple. Interview questions include “How would you test random behavior reproducibly?” and “Why separate generation from evaluation?”

Check that you can derive every rock-paper-scissors result, explain the symbol balance equation, and identify all pair positions. Modify the display without changing the evaluator, then add a new payout rule only after writing its precedence and acceptance cases on paper.

[Course index](../README.md) · [Student worksheet](#chapter-16-exercises--games-that-combine-methods-arrays-and-decisions) · [Back to top](#chapter-16--games-that-combine-methods-arrays-and-decisions) · [Next: Classes, objects, and construction](#chapter-17--classes-objects-and-construction)

---

<a id="chapter-17"></a>

# Chapter 17 — Classes, objects, and construction

[Previous: Games that combine methods, arrays, and decisions](#chapter-16--games-that-combine-methods-arrays-and-decisions) · [Course index](../README.md) · [Next: Object arrays and class-wide state](#chapter-18--object-arrays-and-class-wide-state)

[Topics](#topics-and-examples-16) · [Examples](#example-exhibitdemo) · **[Student worksheet](#chapter-17-exercises--classes-objects-and-construction)** · [Recap](#recap-and-next-steps-16)

<a id="prepare-17"></a>
**Prerequisites:** Review methods, copied references and Chapter 12 pass-by-value.

**Prepare for this chapter:**

- Open [ExhibitDemo.java](../examples/17-classes-objects-and-constructors/ExhibitDemo.java) and draw first, second and alias references.
- Contrast two new expressions with one reference assignment before introducing inheritance.

**Prediction question:** “After alias refers to first, how many objects change when alias.admit is called?”

<a id="route-17"></a>
## Topics and examples

- [Group related state and behavior](#group-related-state-and-behavior)
- [A constructor establishes the initial state](#a-constructor-establishes-the-initial-state)
- [Offer alternative construction without duplicating rules](#offer-alternative-construction-without-duplicating-rules)
- [References explain aliasing](#references-explain-aliasing)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| ExhibitDemo | [View example](#example-exhibitdemo) | [Open source](../examples/17-classes-objects-and-constructors/ExhibitDemo.java) |

**Demonstration focus:** Trace both constructions, then explain this and constructor delegation. Change one exhibit and inspect the independent second exhibit.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 06:41:47–07:08:22 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 16. **Java baseline:** 21.

**Learning goals:**

- Classes, fields, methods, and individual object state.
- Constructors and this.
- Overloaded constructors and consistent initialization.
- References, aliases, and null (supplement).

**Watch alongside:**

- [06:41:47 — object-oriented programming](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=24107s), [matching section](#group-related-state-and-behavior).
- [06:51:38 — constructors](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=24698s), [matching section](#a-constructor-establishes-the-initial-state).
- [07:01:45 — overloaded constructors 🛠️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=25305s), [matching section](#offer-alternative-construction-without-duplicating-rules).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-17"></a>

<a id="video-39"></a>
<a id="topic-17-01"></a>
## Group related state and behavior

A class defines a kind of object: the fields it can hold and methods it can perform. An object is a particular instance created from that definition. An exhibit class can describe a title and a visitor count; two exhibit objects can hold different values. This helps keep related data together instead of synchronizing separate arrays for every property.

An instance field belongs to an individual object. An instance method acts through a particular object, normally using its fields. Calling `first.admit()` tells that object to update its own visitor count. It does not automatically affect another exhibit simply because both were built from the same class.

<a id="examples-17"></a>

<a id="example-17-exhibitdemo"></a>

### Example: ExhibitDemo

**Complete runnable example:** [ExhibitDemo.java](../examples/17-classes-objects-and-constructors/ExhibitDemo.java)

```java
public class ExhibitDemo {
    static class Exhibit {
        String title;
        int visitors;

        Exhibit(String title) {
            this(title, 0);
        }

        Exhibit(String title, int visitors) {
            this.title = title;
            this.visitors = visitors;
        }

        void admit() {
            visitors++;
        }
    }

    public static void main(String[] args) {
        Exhibit first = new Exhibit("Light");
        Exhibit second = new Exhibit("Sound", 4);
        Exhibit alias = first;
        alias.admit();
        System.out.println(first.title + ": " + first.visitors);
        System.out.println(second.title + ": " + second.visitors);
        System.out.println("Same object: " + (alias == first));
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/17-classes-objects-and-constructors/ExhibitDemo.java
java -cp .java-build ExhibitDemo
```

Expected standard output (not including terminal echoes of typed input):

```text
Light: 1
Sound: 4
Same object: true
```

[Back to this page's teaching navigation](#topics-and-examples-16)

For a compact one-file demonstration, `Exhibit` is a static nested class inside `ExhibitDemo`. The `static` modifier here avoids requiring an enclosing demo object; it does not make exhibit fields shared. In an ordinary project you could move it to `Exhibit.java` as a top-level class. Java permits multiple non-public classes in a file, but keeping one public top-level class per corresponding file is a clear default.

The fields are deliberately easy to inspect at this first OOP step. Chapter 21 introduces private state and validation so callers cannot bypass an object's rules. Start by understanding separate instances, then strengthen the boundary. Encapsulation is a design responsibility, not merely a requirement to generate accessor methods automatically.

<a id="video-40"></a>
<a id="topic-17-02"></a>
## A constructor establishes the initial state

A constructor has the class's name and no return type. It initializes a newly created instance. `new Exhibit("Light")` creates an object and invokes an applicable constructor. Constructors resemble methods in syntax, but are distinct declarations; adding `void` would declare a method rather than the intended constructor.

The `this` expression refers to the current instance. In `this.title = title`, the left side is the object's field, while the right side is the constructor parameter. The names may match because `this.` makes the distinction explicit. Writing `title = title` would only assign the parameter to itself and leave the field unchanged.

If a class declares no constructors, Java may provide a default no-argument constructor. Once you declare a constructor, do not assume a no-argument one still exists. Decide which creation forms make sense for your model. A useful constructor ensures a newly returned object is ready to use rather than requiring callers to remember an undocumented series of setup calls.

<a id="video-41"></a>
<a id="topic-17-03"></a>
## Offer alternative construction without duplicating rules

The one-argument constructor calls `this(title, 0)`, delegating to the two-argument constructor. This centralizes initialization and makes the default visitor count explicit. In Java 21, an explicit `this(...)` or `super(...)` constructor invocation must be the first statement of its constructor body. No newer flexible-constructor feature is used in this book.

Overloaded constructors follow the same parameter-list distinction you learned for methods. They are useful when several input forms describe valid states, such as an exhibit with zero visitors or an imported exhibit with an existing count. Optional inputs do not justify allowing inconsistent states; later, all construction paths should enforce the same invariants.

<a id="topic-17-04"></a>
## References explain aliasing

`Exhibit first` holds a reference, not the object embedded inside the variable. `Exhibit alias = first` copies that reference. Both names then reach the same object. Calling `alias.admit()` changes the object observed through `first`. By contrast, `second` was created with a separate `new` expression and retains its own visitor count.

```mermaid
flowchart LR
    F[first reference] --> L[Exhibit: Light, visitors 1]
    A[alias reference] --> L
    S[second reference] --> E[Exhibit: Sound, visitors 4]
```

This is a conceptual reference diagram, not a promise about exact physical JVM memory placement. A useful stack/heap model puts method-local reference variables in call frames and objects in managed object memory. JVM implementations can optimize physical allocation, so use the model to reason about identity and reachability rather than assert that every source variable occupies a particular hardware location.

The special reference value `null` means no object is referenced. Calling an instance method through null causes a `NullPointerException`. It is not an empty object or a zero-visitor exhibit. When absence is allowed, define how the caller detects it. When absence is invalid, reject it at a suitable boundary.

<a id="practice-17"></a>
## Student practice

**[Open the student worksheet](#chapter-17-exercises--classes-objects-and-construction)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-17"></a>
## Recap and next steps

Classes define objects, constructors establish state, and references can alias the same instance. Common mistakes include giving a constructor a return type, expecting a default constructor after declaring another, confusing `this.title` with a parameter, and expecting reference assignment to clone an object. Interview questions include “What distinguishes a class from an object?” and “How many objects do these three reference variables reach?”

Check that you can draw the two objects, explain the alias mutation, and trace both constructor forms. Add a second behavior that changes only one instance, then predict the other instance's state before running. Keep changes small enough that the object relationship remains visible.

[Course index](../README.md) · [Student worksheet](#chapter-17-exercises--classes-objects-and-construction) · [Back to top](#chapter-17--classes-objects-and-construction) · [Next: Object arrays and class-wide state](#chapter-18--object-arrays-and-class-wide-state)

---

<a id="chapter-18"></a>

# Chapter 18 — Object arrays and class-wide state

[Previous: Classes, objects, and construction](#chapter-17--classes-objects-and-construction) · [Course index](../README.md) · [Next: Inheritance, super, overriding, and toString](#chapter-19--inheritance-super-overriding-and-tostring)

[Topics](#topics-and-examples-17) · [Examples](#example-badgedemo) · **[Student worksheet](#chapter-18-exercises--object-arrays-and-class-wide-state)** · [Recap](#recap-and-next-steps-17)

<a id="prepare-18"></a>
**Prerequisites:** The student can construct objects and call instance behavior.

**Prepare for this chapter:**

- Open [BadgeDemo.java](../examples/18-object-arrays-and-static-members/BadgeDemo.java); draw three null slots before adding two objects.
- Distinguish array length, occupied slots, distinct objects and cumulative construction count.

**Prediction question:** “Does new Badge[3] already call the Badge constructor three times?”

<a id="route-18"></a>
## Topics and examples

- [An array of references does not create its elements](#an-array-of-references-does-not-create-its-elements)
- [Static members belong to the class](#static-members-belong-to-the-class)
- [Shared state needs a clear purpose](#shared-state-needs-a-clear-purpose)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| BadgeDemo | [View example](#example-badgedemo) | [Open source](../examples/18-object-arrays-and-static-members/BadgeDemo.java) |

**Demonstration focus:** Show null guards, instance visits and static created. Put the same object in two slots and inspect shared state.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 07:08:22–07:22:04 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapter 17. **Java baseline:** 21.

**Learning goals:**

- Arrays containing references to objects.
- Traversing and modifying object state.
- Static fields and methods versus instance members.
- Null elements and the limits of shared mutable state.

**Watch alongside:**

- [07:08:22 — array of objects 🗃️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=25702s), [matching section](#an-array-of-references-does-not-create-its-elements).
- [07:14:07 — static](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=26047s), [matching section](#static-members-belong-to-the-class).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-18"></a>

<a id="video-42"></a>
<a id="topic-18-01"></a>
## An array of references does not create its elements

`new Badge[3]` creates an array with three reference slots. It does not create three Badge objects. Initially those slots contain null. Each `new Badge(...)` creates an element object separately, and assigning its reference to a slot connects the array to that object. This distinction explains many early null-pointer errors in OOP programs.

<a id="examples-18"></a>

<a id="example-18-badgedemo"></a>

### Example: BadgeDemo

**Complete runnable example:** [BadgeDemo.java](../examples/18-object-arrays-and-static-members/BadgeDemo.java)

```java
public class BadgeDemo {
    static class Badge {
        static int created;
        final String name;
        int visits;

        Badge(String name) {
            this.name = name;
            created++;
        }
    }

    public static void main(String[] args) {
        Badge[] badges = new Badge[3];
        badges[0] = new Badge("Mina");
        badges[1] = new Badge("Leo");
        for (Badge badge : badges) {
            if (badge != null) {
                badge.visits++;
                System.out.println(badge.name + ": " + badge.visits);
            }
        }
        System.out.println("Created: " + Badge.created);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/18-object-arrays-and-static-members/BadgeDemo.java
java -cp .java-build BadgeDemo
```

Expected standard output (not including terminal echoes of typed input):

```text
Mina: 1
Leo: 1
Created: 2
```

[Back to this page's teaching navigation](#topics-and-examples-17)

The example allocates three slots but constructs only two badges. The traversal checks `badge != null` before touching fields. This makes the unfilled slot harmless. A different design could prohibit nulls by constructing every element before traversal; the important point is to choose and enforce the representation rather than assuming a slot is already an object.

An enhanced-for variable receives each element's reference. Updating `badge.visits` changes that referenced object. Reassigning `badge = new Badge(...)` would only change the local iteration variable and would not replace the array slot. To replace a slot, use an indexed assignment such as `badges[i] = ...`.

```text
badges → [0] → Badge(name=Mina, visits=1)
         [1] → Badge(name=Leo, visits=1)
         [2] → null

Badge.created → 2   (one shared class field)
```

Array length and object count need not be equal. Two slots could also refer to the same badge, so even counting non-null slots does not always count distinct objects. Be clear whether a requirement asks for capacity, occupied positions, or unique identities.

<a id="video-43"></a>
<a id="topic-18-02"></a>
## Static members belong to the class

`static int created` is class-wide state, shared by all Badge instances associated with that class. Each constructor increments it. `visits` is an instance field, so each badge keeps its own count. The example prints `Badge.created` through the class name to communicate its ownership clearly.

A static method is also called without an instance. It can use static members directly, but it has no implicit current object or `this`. To access an instance field it needs an explicit object reference. That is why a small pure utility method can be static, while `admit()` naturally belongs to a particular exhibit.

| Member | Ownership | Typical access | Available without an instance? |
| --- | --- | --- | --- |
| Instance field | One object | `badge.visits` | No |
| Instance method | Behavior through an object | `exhibit.admit()` | No |
| Static field | Class-wide state | `Badge.created` | Yes |
| Static method | Class operation | `Math.sqrt(9)` | Yes |

Static does not mean constant. `created` changes whenever construction occurs. Use `static final` for a class-wide binding that should not be reassigned, such as a named numeric constant. Even then, a final reference to a mutable list does not freeze the list's contents.

<a id="topic-18-03"></a>
## Shared state needs a clear purpose

A creation counter is a helpful demonstration, but it is not necessarily the number of currently live badges. It is not decremented when a reference disappears, and garbage collection does not automatically call a custom counter update. An identifier generator based on a static counter has further requirements: persistence across restarts, collision handling, and thread safety may matter. Do not infer those properties from a classroom count.

Static fields can also make tests influence one another in a shared JVM. If a test constructs two badges and another expects the initial count to be zero, execution order can change the result. The example validator launches each case in its own process, so class state starts fresh. In a real application, design explicit state ownership rather than relying on process isolation to hide it.

The array and object examples are single-threaded. An increment such as `created++` is not automatically safe when constructors run concurrently. Chapter 27 explains why a compound read/modify/write can lose updates and demonstrates a small synchronized boundary. Avoid introducing concurrent construction until you can state the counter's required behavior.

<a id="practice-18"></a>
## Student practice

**[Open the student worksheet](#chapter-18-exercises--object-arrays-and-class-wide-state)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-18"></a>
## Recap and next steps

Object arrays contain references, and static members have class-wide ownership. Common mistakes include expecting an object in every new array slot, replacing only the enhanced-for variable, confusing a final reference with immutable state, and treating a construction count as a live-instance count. Interview questions include “Does `new Badge[3]` call the Badge constructor?” and “Why can a static method not use `this`?”

Check that you can explain why the example prints two names and a created count of two despite an array length of three. Fill the third slot, predict the new count, and then deliberately place the same badge in two positions to investigate slot count versus object identity.

[Course index](../README.md) · [Student worksheet](#chapter-18-exercises--object-arrays-and-class-wide-state) · [Back to top](#chapter-18--object-arrays-and-class-wide-state) · [Next: Inheritance, super, overriding, and toString](#chapter-19--inheritance-super-overriding-and-tostring)

---

<a id="chapter-19"></a>

# Chapter 19 — Inheritance, super, overriding, and toString

[Previous: Object arrays and class-wide state](#chapter-18--object-arrays-and-class-wide-state) · [Course index](../README.md) · [Next: Abstract classes, interfaces, and polymorphism](#chapter-20--abstract-classes-interfaces-and-polymorphism)

[Topics](#topics-and-examples-18) · [Examples](#example-notificationdemo) · **[Student worksheet](#chapter-19-exercises--inheritance-super-overriding-and-tostring)** · [Recap](#recap-and-next-steps-18)

<a id="prepare-19"></a>
**Prerequisites:** Review constructors, instance methods, private state and references.

**Prepare for this chapter:**

- Open [NotificationDemo.java](../examples/19-inheritance-super-and-overriding/NotificationDemo.java) and draw the superclass/subclass relationship.
- Keep the roles of super(...), super.render(), @Override and toString separate.

**Prediction question:** “Why can render execute subclass behavior when the variable is declared as Notification?”

<a id="route-19"></a>
## Topics and examples

- [Model a genuine is-a relationship](#model-a-genuine-is-a-relationship)
- [Initialize the parent part with super](#initialize-the-parent-part-with-super)
- [Override behavior without changing the call contract](#override-behavior-without-changing-the-call-contract)
- [Give objects a useful text representation](#give-objects-a-useful-text-representation)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| NotificationDemo | [View example](#example-notificationdemo) | [Open source](../examples/19-inheritance-super-and-overriding/NotificationDemo.java) |

**Demonstration focus:** Trace parent initialization, then compare overriding, overloading and inherited toString. Keep @Override so the compiler checks the intent.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 07:22:04–07:51:58 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 18. **Java baseline:** 21.

**Learning goals:**

- Is-a relationships and inherited behavior.
- Superclass construction with super.
- Overriding instance methods and using @Override.
- Object.toString and useful object descriptions.
- Inheritance versus composition trade-offs (supplement).

**Watch alongside:**

- [07:22:04 — inheritance 👨‍👧‍](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=26524s), [matching section](#model-a-genuine-is-a-relationship).
- [07:31:09 — super](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=27069s), [matching section](#initialize-the-parent-part-with-super).
- [07:41:37 — method overriding ♻️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=27697s), [matching section](#override-behavior-without-changing-the-call-contract).
- [07:46:08 — tostring method](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=27968s), [matching section](#give-objects-a-useful-text-representation).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-19"></a>

<a id="video-44"></a>
<a id="topic-19-01"></a>
## Model a genuine is-a relationship

Inheritance lets a subclass build on a superclass. `ScreenNotification extends Notification` says a screen notification is a kind of notification. A reference typed as Notification can therefore hold a ScreenNotification object. This relationship is useful when callers should be able to use a shared contract while specific types provide appropriate behavior.

Do not choose inheritance only because two classes have some similar fields. A projector has a lamp; it is not a lamp. That relationship is composition, addressed in Chapter 21. A subclass should remain usable where its superclass is expected, respecting the superclass's behavioral promises. If it routinely rejects ordinary parent operations or requires callers to inspect its type first, revisit the relationship.

<a id="examples-19"></a>

<a id="example-19-notificationdemo"></a>

### Example: NotificationDemo

**Complete runnable example:** [NotificationDemo.java](../examples/19-inheritance-super-and-overriding/NotificationDemo.java)

```java
public class NotificationDemo {
    static class Notification {
        private final String text;

        Notification(String text) {
            this.text = text;
        }

        String render() {
            return text;
        }

        @Override
        public String toString() {
            return "Notification[" + text + "]";
        }
    }

    static class ScreenNotification extends Notification {
        ScreenNotification(String text) {
            super(text);
        }

        @Override
        String render() {
            return "SCREEN: " + super.render();
        }
    }

    public static void main(String[] args) {
        Notification note = new ScreenNotification("Room open");
        System.out.println(note.render());
        System.out.println(note);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/19-inheritance-super-and-overriding/NotificationDemo.java
java -cp .java-build NotificationDemo
```

Expected standard output (not including terminal echoes of typed input):

```text
SCREEN: Room open
Notification[Room open]
```

[Back to this page's teaching navigation](#topics-and-examples-18)

The superclass keeps its text private. The subclass cannot directly access that field, but it can use inherited accessible behavior. Private state remains protected by the class that owns it; inheritance does not mean every implementation detail becomes public to descendants. Access modifiers determine which members are accessible from a particular location.

<a id="video-45"></a>
<a id="topic-19-02"></a>
## Initialize the parent part with super

`super(text)` invokes the parent constructor. In Java 21 it must appear first in the subclass constructor body if explicitly used. When no explicit `this(...)` or `super(...)` invocation is present, an implicit no-argument parent constructor call is attempted where applicable. If the parent lacks an accessible no-argument constructor, the subclass must choose an available constructor explicitly.

Constructors are not inherited or overridden. Each class defines how its own instances are initialized, and the constructor chain initializes parent state before the subclass body continues. A superclass constructor should avoid calling an overridable method that depends on subclass fields not yet initialized. That subtle case is beyond this first example, but the rule follows from construction order.

<a id="video-46"></a>
<a id="topic-19-03"></a>
## Override behavior without changing the call contract

`ScreenNotification.render()` overrides the accessible instance method with the same signature. `@Override` asks the compiler to check that intention. A misspelled name or incompatible parameter list then becomes a visible error instead of silently declaring an unrelated method. Use the annotation whenever implementing or overriding behavior.

The subclass calls `super.render()` to reuse the superclass implementation and prefixes the result. `super` here selects parent behavior for the current object; it does not refer to a separate parent object stored beside it. The expression `note.render()` uses the actual object's overridden method even though `note` is declared as Notification. Dynamic dispatch is developed further in Chapter 20.

| Feature | Overloading | Overriding |
| --- | --- | --- |
| Relationship | Same name, different parameter list | Subclass supplies inherited instance behavior |
| Main selection point | Compile-time applicability | Runtime actual object type |
| Return type alone enough? | No | Return must be compatible; signature rules apply |
| Helpful annotation | None required | `@Override` |

An override cannot narrow accessibility relative to the inherited method. Static methods are hidden rather than dynamically overridden. Fields are not dynamically dispatched like overridden instance methods. Keep these distinctions separate instead of treating every repeated name as polymorphism.

<a id="video-47"></a>
<a id="topic-19-04"></a>
## Give objects a useful text representation

`toString()` is inherited from Object. Printing an object through `println` uses its text representation. The default Object implementation includes the runtime class name, an `@`, and a hexadecimal hash value; it is not a guaranteed unique identifier or a reliable memory address. Different unequal objects may have the same hash code.

The example overrides `toString` in Notification to return a concise description containing its text. ScreenNotification inherits that implementation. Consequently, the rendering line uses subclass behavior while the next line uses the inherited descriptive representation. A meaningful string is useful for logs and debugging, but should not be treated as a stable serialization format unless you deliberately design and version such a contract.

Avoid placing secrets or excessive object graphs in `toString`. A description should help a developer understand state without unexpectedly reading files, mutating data, or recursing forever through circular relationships. Equality and hashing are separate responsibilities; overriding `toString` does not make two objects equal by their displayed text.

```mermaid
classDiagram
    Notification <|-- ScreenNotification
    Notification : -String text
    Notification : render() String
    Notification : toString() String
    ScreenNotification : render() String
```

<a id="practice-19"></a>
## Student practice

**[Open the student worksheet](#chapter-19-exercises--inheritance-super-overriding-and-tostring)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-19"></a>
## Recap and next steps

Inheritance expresses an is-a relationship, super supports parent construction and behavior, and overriding customizes an instance method. Common mistakes include calling an ordinary method a constructor override, omitting `@Override`, assuming private fields become accessible, and treating default object text as a unique identity. Interview questions include “Are constructors inherited?” and “How does overloading differ from overriding?”

Check that you can trace the constructor chain and explain both output lines. Consult [Object's Java 21 contract](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Object.html) for text and hash behavior. Add a second notification subtype and preserve the shared behavior promised by the superclass.

[Course index](../README.md) · [Student worksheet](#chapter-19-exercises--inheritance-super-overriding-and-tostring) · [Back to top](#chapter-19--inheritance-super-overriding-and-tostring) · [Next: Abstract classes, interfaces, and polymorphism](#chapter-20--abstract-classes-interfaces-and-polymorphism)

---

<a id="chapter-20"></a>

# Chapter 20 — Abstract classes, interfaces, and polymorphism

[Previous: Inheritance, super, overriding, and toString](#chapter-19--inheritance-super-overriding-and-tostring) · [Course index](../README.md) · [Next: Encapsulation and object relationships](#chapter-21--encapsulation-and-object-relationships)

[Topics](#topics-and-examples-19) · [Examples](#example-dispatchdemo) · **[Student worksheet](#chapter-20-exercises--abstract-classes-interfaces-and-polymorphism)** · [Recap](#recap-and-next-steps-19)

<a id="prepare-20"></a>
**Prerequisites:** Complete Chapter 19 inheritance and overriding; distinguish declared reference type from actual object type.

**Prepare for this chapter:**

- Open [DispatchDemo.java](../examples/20-abstraction-interfaces-and-polymorphism/DispatchDemo.java); prepare square, circle and an unknown name.
- Draw Shape and Drawable references to the same concrete object.

**Prediction question:** “Why can a Drawable reference call draw but not directly call area on that same object?”

<a id="route-20"></a>
## Topics and examples

- [Abstraction exposes what a caller needs](#abstraction-exposes-what-a-caller-needs)
- [Interfaces define capabilities](#interfaces-define-capabilities)
- [One reference type, several actual types](#one-reference-type-several-actual-types)
- [Select behavior after the program starts](#select-behavior-after-the-program-starts)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| DispatchDemo | [View example](#example-dispatchdemo) | [Open source](../examples/20-abstraction-interfaces-and-polymorphism/DispatchDemo.java) |

**Demonstration focus:** Explain abstract-class and interface contracts, then let input select an object. Separate selection from shared display code.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 07:51:58–08:19:35 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 19. **Java baseline:** 21.

**Learning goals:**

- Abstraction and abstract classes.
- Interface contracts and implementations.
- Reference types versus actual object types.
- Dynamic dispatch and runtime-selected behavior.
- Overloading versus overriding revisited.

**Watch alongside:**

- [07:51:58 — abstraction 🌫️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=28318s), [matching section](#abstraction-exposes-what-a-caller-needs).
- [08:01:30 — interfaces](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=28890s), [matching section](#interfaces-define-capabilities).
- [08:07:44 — polymorphism](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=29264s), [matching section](#one-reference-type-several-actual-types).
- [08:14:27 — runtime polymorphism 🤷‍♂️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=29667s), [matching section](#select-behavior-after-the-program-starts).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-20"></a>

<a id="video-48"></a>
<a id="topic-20-01"></a>
## Abstraction exposes what a caller needs

Abstraction means presenting an essential contract while hiding details that callers do not need. A shape can provide an area without forcing the caller to know every formula. An abstract class can share state and implemented behavior while declaring some operations that subclasses must provide. You cannot instantiate an abstract class directly, but its constructor and concrete methods can support subclass instances.

The companion uses an abstract Shape with an abstract `area()` operation. Concrete Square and Circle classes implement their formulas. Calling code can store either in a Shape variable and ask for area. The reference type controls which operations the compiler permits; the actual object determines which overridden instance implementation runs.

<a id="video-49"></a>
<a id="topic-20-02"></a>
## Interfaces define capabilities

An interface describes a contract that implementing classes support. `Drawable` declares `draw()`, and Shape implements that interface. The concrete shapes supply public implementations, because an ordinary abstract interface method is public. A class can extend one direct superclass while implementing multiple interfaces, which allows it to participate in several capability contracts.

Interfaces in Java 21 can also have default, static, and private methods; they are not restricted to abstract declarations. Their fields are implicitly public static final. They do not provide ordinary per-instance mutable fields like a superclass can. Begin with a small abstract-method contract, then learn richer features when a real design needs them.

| Question | Abstract class | Interface |
| --- | --- | --- |
| Can be instantiated directly? | No | No |
| Instance fields and constructors? | Yes | No ordinary instance state or constructors |
| Share implemented behavior? | Yes | Default methods can share behavior |
| Multiple direct choices for one class? | One direct superclass | Multiple implemented interfaces |

An interface should say something meaningful about its implementations. Adding a separate interface for every tiny class is not automatically better design. Use one when callers benefit from depending on a capability rather than a particular implementation, or when several different types genuinely support that contract.

<a id="video-50"></a>
<a id="topic-20-03"></a>
## One reference type, several actual types

Polymorphism allows a caller to use a common type while different objects respond appropriately. The operation is not chosen by searching the variable's name or by copying an object into a generic shape. The original concrete object remains a Square or Circle; only the reference through which it is used changes.

<a id="examples-20"></a>

<a id="example-20-dispatchdemo"></a>

### Example: DispatchDemo

**Complete runnable example:** [DispatchDemo.java](../examples/20-abstraction-interfaces-and-polymorphism/DispatchDemo.java)

```java
import java.util.Locale;
import java.util.Scanner;

public class DispatchDemo {
    interface Drawable {
        String draw();
    }

    abstract static class Shape implements Drawable {
        abstract double area();
    }

    static class Square extends Shape {
        final double side;
        Square(double side) { this.side = side; }
        @Override double area() { return side * side; }
        @Override public String draw() { return "square"; }
    }

    static class Circle extends Shape {
        final double radius;
        Circle(double radius) { this.radius = radius; }
        @Override double area() { return Math.PI * radius * radius; }
        @Override public String draw() { return "circle"; }
    }

    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Shape (square/circle):");
            String choice = input.nextLine();
            Shape selected;
            if (choice.equals("square")) {
                selected = new Square(3);
            } else if (choice.equals("circle")) {
                selected = new Circle(2);
            } else {
                System.out.println("Unknown shape");
                return;
            }
            Drawable drawing = selected;
            System.out.printf(Locale.ROOT, "%s area: %.2f%n", drawing.draw(), selected.area());
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/20-abstraction-interfaces-and-polymorphism/DispatchDemo.java
java -cp .java-build DispatchDemo
```

Supply these input lines in order:

```text
square
```

Expected standard output (not including terminal echoes of typed input):

```text
Shape (square/circle):
square area: 9.00
```

[Back to this page's teaching navigation](#topics-and-examples-19)

`Shape selected` can hold either concrete object. `Drawable drawing = selected` copies the same object's reference into a variable exposing the Drawable contract. `drawing.draw()` is allowed because Drawable declares that operation. `drawing.area()` would not compile because Drawable does not declare area, even though the actual object also supports it through Shape. The compiler checks the reference's accessible contract before runtime dispatch occurs.

The static nested classes again keep one example file runnable. Square and Circle constructors assign their dimensions; this small demonstration assumes positive hard-coded dimensions. A reusable geometry API should enforce suitable numeric invariants. Polymorphism does not remove the need for validation.

<a id="video-51"></a>
<a id="topic-20-04"></a>
## Select behavior after the program starts

The scanner reads `square` or `circle` at runtime. The branch constructs the selected object once, after which shared code prints the drawing label and area. This is the course's runtime-polymorphism idea in an original shape example. Input selection and virtual method dispatch are separate events: the branch chooses an object, and later calls dispatch through that object's actual type.

```mermaid
flowchart LR
    I[User chooses square or circle] --> C[Construct concrete shape]
    C --> R[Shape / Drawable references]
    R --> D[Runtime dispatch]
    D --> S[Square implementation]
    D --> O[Circle implementation]
```

Avoid replacing polymorphism with a growing sequence of `instanceof` checks just to call the behavior each type already implements. Such checks can be appropriate at specific boundaries, but needing them everywhere often means the shared contract is missing an operation. Conversely, do not add an elaborate hierarchy when a small condition already expresses the whole problem clearly.

<a id="practice-20"></a>
## Student practice

**[Open the student worksheet](#chapter-20-exercises--abstract-classes-interfaces-and-polymorphism)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-20"></a>
## Recap and next steps

Abstraction defines the caller's view, interfaces model capabilities, and runtime dispatch selects overridden instance behavior from the actual object. Common mistakes include trying to construct an abstract class, implementing an interface method with weaker visibility, confusing a reference's compile-time type with its object's identity, and calling overloading “runtime overriding.”

Interview questions include “Why does `drawing.area()` fail to compile?” and “What can an abstract class hold that a simple interface cannot?” Check that you can draw both references to the same object, predict both accepted inputs, and explain the unknown-input branch. Add a new concrete shape without changing the shared display line, then inspect what selection logic still needs updating.

[Course index](../README.md) · [Student worksheet](#chapter-20-exercises--abstract-classes-interfaces-and-polymorphism) · [Back to top](#chapter-20--abstract-classes-interfaces-and-polymorphism) · [Next: Encapsulation and object relationships](#chapter-21--encapsulation-and-object-relationships)

---

<a id="chapter-21"></a>

# Chapter 21 — Encapsulation and object relationships

[Previous: Abstract classes, interfaces, and polymorphism](#chapter-20--abstract-classes-interfaces-and-polymorphism) · [Course index](../README.md) · [Next: Wrappers and resizable lists](#chapter-22--wrappers-and-resizable-lists)

[Topics](#topics-and-examples-20) · [Examples](#example-ownershipdemo) · **[Student worksheet](#chapter-21-exercises--encapsulation-and-object-relationships)** · [Recap](#recap-and-next-steps-20)

<a id="prepare-21"></a>
**Prerequisites:** Review constructors, private state, rejection through exceptions and object references.

**Prepare for this chapter:**

- Open [OwnershipDemo.java](../examples/21-encapsulation-aggregation-and-composition/OwnershipDemo.java); prepare a failed change from capacity ten to zero.
- Draw original and cloned arrays sharing one exhibit, then the internal Projector Lamp.

**Prediction question:** “After cloning an array, how does replacing an original slot differ from mutating a shared element?”

<a id="route-21"></a>
## Topics and examples

- [Protect meaningful state, not just field syntax](#protect-meaningful-state-not-just-field-syntax)
- [Aggregation shares independently meaningful objects](#aggregation-shares-independently-meaningful-objects)
- [Composition models an owned part](#composition-models-an-owned-part)
- [Pick a relationship that preserves flexibility](#pick-a-relationship-that-preserves-flexibility)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| OwnershipDemo | [View example](#example-ownershipdemo) | [Open source](../examples/21-encapsulation-aggregation-and-composition/OwnershipDemo.java) |

**Demonstration focus:** Show preserved state after invariant rejection. Compare shallow copying, aggregation and composition; distinguish reachability from design ownership.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 08:19:35–08:45:17 · **Study:** about 105 minutes, excluding exercises.

**Prerequisites:** Chapter 20. **Java baseline:** 21.

**Learning goals:**

- Private state and controlled operations.
- Getters, setters, validation, and invariants.
- Aggregation through independently created objects.
- Composition and ownership by design.
- Java reachability versus conceptual lifetime (supplement).

**Watch alongside:**

- [08:19:35 — getters and setters](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=29975s), [matching section](#protect-meaningful-state-not-just-field-syntax).
- [08:29:39 — aggregation](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=30579s), [matching section](#aggregation-shares-independently-meaningful-objects).
- [08:39:02 — composition ⚙️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=31142s), [matching section](#composition-models-an-owned-part).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-21"></a>

<a id="video-52"></a>
<a id="topic-21-01"></a>
## Protect meaningful state, not just field syntax

Encapsulation keeps an object's representation behind operations that preserve its rules. An exhibit's capacity must be positive. If the field is public, any caller can set it to zero and bypass validation. Making it private limits direct access, but the public or accessible methods still need to enforce the rule consistently.

A getter returns information. A setter requests a change. Neither is mandatory for every field. An immutable title may need a getter but no setter, while a capacity change may have a meaningful operation name such as `resize`. Generating every possible getter and setter can simply recreate public mutable fields with longer syntax.

<a id="examples-21"></a>

<a id="example-21-ownershipdemo"></a>

### Example: OwnershipDemo

**Complete runnable example:** [OwnershipDemo.java](../examples/21-encapsulation-aggregation-and-composition/OwnershipDemo.java)

```java
public class OwnershipDemo {
    static class Exhibit {
        private final String title;
        private int capacity;

        Exhibit(String title, int capacity) {
            if (title == null || title.isBlank()) {
                throw new IllegalArgumentException("Title required");
            }
            this.title = title;
            setCapacity(capacity);
        }

        void setCapacity(int capacity) {
            if (capacity < 1) {
                throw new IllegalArgumentException("Capacity must be positive");
            }
            this.capacity = capacity;
        }

        int getCapacity() { return capacity; }
        String getTitle() { return title; }
    }

    static class Catalogue {
        private final Exhibit[] exhibits;
        Catalogue(Exhibit[] exhibits) { this.exhibits = exhibits.clone(); }
        String firstTitle() { return exhibits[0].getTitle(); }
    }

    static class Projector {
        private final Lamp lamp = new Lamp();
        private static class Lamp {
            String light() { return "light on"; }
        }
        String start() { return lamp.light(); }
    }

    public static void main(String[] args) {
        Exhibit exhibit = new Exhibit("Prisms", 10);
        Catalogue catalogue = new Catalogue(new Exhibit[] {exhibit});
        System.out.println(catalogue.firstTitle() + ": " + exhibit.getCapacity());
        try {
            exhibit.setCapacity(0);
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
        System.out.println("Still: " + exhibit.getCapacity());
        System.out.println(new Projector().start());
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/21-encapsulation-aggregation-and-composition/OwnershipDemo.java
java -cp .java-build OwnershipDemo
```

Expected standard output (not including terminal echoes of typed input):

```text
Prisms: 10
Capacity must be positive
Still: 10
light on
```

[Back to this page's teaching navigation](#topics-and-examples-20)

The constructor validates the title and delegates capacity validation to `setCapacity`. This ensures both initial construction and later changes obey the same positive-capacity rule. The setter checks before assigning, so a failed attempt leaves the previous capacity intact. The example catches the specific expected argument error to demonstrate that unchanged state.

An invariant is a condition that all valid externally observable object states satisfy. Here it includes a nonblank title and a capacity greater than zero. A constructor that returns an invalid object violates that invariant before any later method call occurs. Validate at the state boundary rather than trusting every caller to remember a separate helper.

The constructor's call to a non-final setter is safe in this closed demonstration because no subclass overrides it. In an extensible class, calling overridable methods during construction can run subclass behavior too early. A private validation helper or final method is a useful refinement when designing for inheritance.

<a id="video-53"></a>
<a id="topic-21-02"></a>
## Aggregation shares independently meaningful objects

Aggregation is a design relationship in which one object groups references to objects that also make sense independently. A catalogue groups exhibits that were created separately. Removing a catalogue does not conceptually remove the exhibits from the museum. Java implements this with ordinary references; there is no `aggregation` keyword.

The Catalogue constructor clones the incoming array so a caller cannot replace an array slot and unexpectedly change the catalogue's membership. This is a **shallow copy**: it creates a new array of references, not new exhibit objects. The exhibits are still shared, so changing an exhibit's capacity through an allowed operation is visible to any holder of that exhibit reference.

Returning an internal mutable collection or array directly would expose a similar representation leak. Depending on the contract, return a defensive copy or an appropriately unmodifiable view. Neither automatically deep-copies the elements. Decide whether callers should share element state; do not assume the word “copy” settles every level of mutability.

<a id="video-54"></a>
<a id="topic-21-03"></a>
## Composition models an owned part

Composition is a stronger conceptual ownership relationship. The Projector creates a private Lamp internally and exposes only a `start` operation. Callers do not provide a lamp or obtain a reference to it. The lamp is a detail of the projector implementation, so the projector can change that detail without rewriting callers.

```mermaid
classDiagram
    Catalogue o-- Exhibit : groups existing exhibits
    Projector *-- Lamp : owns private part
    Exhibit : -String title
    Exhibit : -int capacity
    Exhibit : setCapacity(int)
```

The hollow and filled diamonds communicate design intent. They are not separate Java allocation mechanisms. Garbage collection depends on reachability, not UML labels. If a supposedly composed part is leaked and another live object retains it, that reference can keep it reachable even after the owner becomes unreachable. Avoid saying a part is automatically destroyed at the exact instant its owner disappears.

Ownership also does not automatically close external resources. A projector-like object that owns an audio line or file may need a close operation or try-with-resources contract. Garbage collection is not a prompt file/resource cleanup policy. Chapter 23 separates memory reachability from explicit resource lifetime.

<a id="topic-21-04"></a>
## Pick a relationship that preserves flexibility

Use aggregation when callers intentionally share independently created objects. Use composition when an internal part belongs to one implementation boundary and should not be controlled directly by outsiders. Use inheritance for a genuine substitutable is-a relationship. These ideas are complementary tools, not a contest in which one should replace every other relationship.

Test encapsulation by trying invalid construction and invalid mutation. Then inspect both the exception and the retained valid state. Test defensive copying by replacing an element in the original input array after constructing a catalogue: membership should remain as promised. Separately test that shared element mutation is still shared, because shallow copying deliberately does not isolate it.

<a id="practice-21"></a>
## Student practice

**[Open the student worksheet](#chapter-21-exercises--encapsulation-and-object-relationships)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-21"></a>
## Recap and next steps

Private state and validated operations preserve invariants. Aggregation groups shared objects; composition hides an owned part. Common mistakes include an unchecked constructor, a setter that assigns before validating, claiming a shallow array copy duplicates objects, and equating composition with immediate garbage collection. Interview questions include “Does a private field guarantee encapsulation?” and “How does aggregation differ from composition in Java code?”

Check that you can explain why rejected capacity zero leaves ten intact, draw the shallow copy, and describe the projector's boundary. Add a meaningful operation that changes state while preserving the same invariant, without introducing a public field.

[Course index](../README.md) · [Student worksheet](#chapter-21-exercises--encapsulation-and-object-relationships) · [Back to top](#chapter-21--encapsulation-and-object-relationships) · [Next: Wrappers and resizable lists](#chapter-22--wrappers-and-resizable-lists)

---

<a id="chapter-22"></a>

# Chapter 22 — Wrappers and resizable lists

[Previous: Encapsulation and object relationships](#chapter-21--encapsulation-and-object-relationships) · [Course index](../README.md) · [Next: Exceptions and text files](#chapter-23--exceptions-and-text-files)

[Topics](#topics-and-examples-21) · [Examples](#example-attendancelist) · **[Student worksheet](#chapter-22-exercises--wrappers-and-resizable-lists)** · [Recap](#recap-and-next-steps-21)

<a id="prepare-22"></a>
**Prerequisites:** Review arrays, primitive/reference distinctions and the purpose of generic angle brackets.

**Prepare for this chapter:**

- Open [AttendanceList.java](../examples/22-wrapper-classes-and-arraylist/AttendanceList.java); prepare a removal comparison using [1,2,1].
- Explain Integer boxing/unboxing and the difference between a mutable list and List.of.

**Prediction question:** “Does remove(1) remove the value one or the element at position one? How can the intended overload be explicit?”

<a id="route-22"></a>
## Topics and examples

- [Use primitive values where objects are required](#use-primitive-values-where-objects-are-required)
- [Let a list manage a changing element count](#let-a-list-manage-a-changing-element-count)
- [Beware the remove overloads](#beware-the-remove-overloads)
- [Compare arrays and lists by requirements](#compare-arrays-and-lists-by-requirements)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| AttendanceList | [View example](#example-attendancelist) | [Open source](../examples/22-wrapper-classes-and-arraylist/AttendanceList.java) |

**Demonstration focus:** Trace add, set and remove before/after state, then discuss null unboxing and safe removal.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 08:45:17–09:05:29 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapter 21. **Java baseline:** 21.

**Learning goals:**

- Wrapper classes, boxing, unboxing, and parsing.
- ArrayList element types and resizing.
- Adding, replacing, finding, iterating, and removing.
- Arrays versus lists; null unboxing and removal overloads.

**Watch alongside:**

- [08:45:17 — wrapper classes](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=31517s), [matching section](#use-primitive-values-where-objects-are-required).
- [08:55:51 — arraylists](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=32151s), [matching section](#let-a-list-manage-a-changing-element-count).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-22"></a>

<a id="video-55"></a>
<a id="topic-22-01"></a>
## Use primitive values where objects are required

Java provides wrapper classes such as Integer, Double, Character, and Boolean for primitive values. Generic collections hold reference types, so `List<int>` is invalid while `List<Integer>` is valid. Boxing converts a primitive value to a corresponding wrapper reference; unboxing extracts the primitive value. Autoboxing and auto-unboxing let the compiler insert these conversions in many common contexts.

`counts.add(10)` boxes ten into an Integer. An enhanced-for variable declared as int unboxes each element. A null Integer cannot be unboxed: `int n = maybeNull;` throws a NullPointerException when the wrapper reference is null. Wrapper availability does not turn null into numeric zero.

Wrapper classes also provide utility methods. `Integer.parseInt("12")` returns an int parsed from text; `Integer.valueOf("12")` returns an Integer. Invalid input can throw NumberFormatException. Parsing is separate from casting: `(int)` cannot convert arbitrary text into a number. Compare wrapper content using `equals` or deliberate primitive values, not reference identity with `==`. Caching can make identity comparisons appear to work for some values and fail for others.

<a id="video-56"></a>
<a id="topic-22-02"></a>
## Let a list manage a changing element count

An ArrayList is a resizable indexed list. Its size is the number of stored elements, while its internal capacity is an implementation detail related to allocated storage. Adding an element increases size; you do not manually allocate a second array for each edit. It preserves list order and permits duplicates and null entries.

<a id="examples-22"></a>

<a id="example-22-attendancelist"></a>

### Example: AttendanceList

**Complete runnable example:** [AttendanceList.java](../examples/22-wrapper-classes-and-arraylist/AttendanceList.java)

```java
import java.util.ArrayList;
import java.util.List;

public class AttendanceList {
    public static void main(String[] args) {
        List<Integer> counts = new ArrayList<>();
        counts.add(10);
        counts.add(Integer.parseInt("12"));
        counts.add(10);
        counts.set(1, 14);
        counts.remove(Integer.valueOf(10));
        int total = 0;
        for (int count : counts) {
            total += count;
        }
        System.out.println(counts);
        System.out.println("Total: " + total);
        System.out.println("First: " + counts.get(0));
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/22-wrapper-classes-and-arraylist/AttendanceList.java
java -cp .java-build AttendanceList
```

Expected standard output (not including terminal echoes of typed input):

```text
[14, 10]
Total: 24
First: 14
```

[Back to this page's teaching navigation](#topics-and-examples-21)

The variable is declared as `List<Integer>` and constructed as `new ArrayList<>()`. Depending on the List interface keeps ordinary calling code focused on supported list operations. The diamond lets the compiler infer the constructor's type arguments from context; it does not remove compile-time type checking.

`add` appends, `set` replaces an existing position, `get` retrieves, and `size()` counts elements. A set operation requires an existing index; it does not fill unallocated positions. The initial list `[10, 12, 10]` becomes `[10, 14, 10]` after replacement. Removing the first matching value ten leaves `[14, 10]`, so the final total is twenty-four.

<a id="topic-22-03"></a>
## Beware the remove overloads

For a List of Integers, `remove(1)` means remove the element at index one. `remove(Integer.valueOf(10))` means remove the first element equal to the value ten. The literal argument's type changes which overload is selected. This is not an arbitrary quirk; List supports both position-based and value-based removal, and int happens to be both an element-related value and an index type.

| Operation | Meaning | Bounds or result |
| --- | --- | --- |
| `add(value)` | Append | Size grows |
| `get(i)` | Read position i | `0 <= i < size()` |
| `set(i, value)` | Replace position i | Same valid positions as get |
| `remove(i)` | Remove by position | Later indices shift left |
| `remove(object)` | Remove first equal value | Returns whether something was removed |
| `contains(object)` | Test membership | Uses equality, not your custom search text policy |

Removing while traversing with an enhanced-for loop can invalidate its iterator and cause ConcurrentModificationException. The “concurrent” name does not require multiple threads; modifying through the wrong path in a single thread can trigger it. Use an iterator's supported removal, a suitable `removeIf`, or a carefully reasoned indexed strategy when that operation is required.

<a id="topic-22-04"></a>
## Compare arrays and lists by requirements

Arrays have fixed length and can store primitives directly. Lists provide a changing size and collection operations but generic element types must be reference types. Neither choice automatically validates your data or gives permanent identity to an index. ArrayList random indexed access is constant-time; a search is linear, and inserting/removing in the middle requires shifting elements. Amortized append is constant-time, though an occasional growth operation costs more.

`List.of(...)` creates an unmodifiable list and rejects null elements. Calling add on it fails; it is not just shorthand for a new mutable ArrayList. To make a mutable copy, use `new ArrayList<>(List.of(...))`. An unmodifiable list also does not make mutable objects stored inside it immutable.

Test duplicates, empty lists, absent values, and both removal overloads. If a list result surprises you, inspect its contents before and after every mutation and note whether you used an index or a value. A printed list is a debugging aid, not a substitute for a defined storage contract.

<a id="practice-22"></a>
## Student practice

**[Open the student worksheet](#chapter-22-exercises--wrappers-and-resizable-lists)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-22"></a>
## Recap and next steps

Wrappers bridge primitive values and object-based APIs; lists manage dynamic indexed storage. Common mistakes include `List<int>`, null unboxing, wrapper identity comparison, confusing capacity with size, and accidentally removing by index. Interview questions include “Why use Integer in a generic list?” and “What does `remove(1)` do on a List of Integers?”

Check that you can trace all mutations and explain the total without running the program. Add a second duplicate and remove only one occurrence, then compare that rule with removing all matching values. Preserve the distinction between value equality and list position.

[Course index](../README.md) · [Student worksheet](#chapter-22-exercises--wrappers-and-resizable-lists) · [Back to top](#chapter-22--wrappers-and-resizable-lists) · [Next: Exceptions and text files](#chapter-23--exceptions-and-text-files)

---

<a id="chapter-23"></a>

# Chapter 23 — Exceptions and text files

[Previous: Wrappers and resizable lists](#chapter-22--wrappers-and-resizable-lists) · [Course index](../README.md) · [Next: File-backed games and desktop audio](#chapter-24--file-backed-games-and-desktop-audio)

[Topics](#topics-and-examples-22) · [Examples](#example-textfiles) · **[Student worksheet](#chapter-23-exercises--exceptions-and-text-files)** · [Recap](#recap-and-next-steps-22)

<a id="prepare-23"></a>
**Prerequisites:** Review calls, loops, objects and basic exception signals.

**Prepare for this chapter:**

- Open [TextFiles.java](../examples/23-exceptions-and-text-files/TextFiles.java) in an empty demonstration working directory; it writes exhibits.txt.
- Identify the process working directory. Prepare valid 12, malformed abc and UTF-8 text.

**Prediction question:** “Which statements are skipped after a parsing failure? Is the output path relative to the source folder or the process working directory?”

<a id="route-23"></a>
## Topics and examples

- [Exceptional flow is different from a normal return](#exceptional-flow-is-different-from-a-normal-return)
- [Write text with an explicit path and encoding](#write-text-with-an-explicit-path-and-encoding)
- [Read until the API signals end-of-file](#read-until-the-api-signals-end-of-file)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| TextFiles | [View example](#example-textfiles) | [Open source](../examples/23-exceptions-and-text-files/TextFiles.java) |

**Demonstration focus:** Show a specific catch and continuation, then inspect actual file contents. Distinguish blank lines from EOF and trace resource closure.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 09:05:29–09:28:50 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 22. **Java baseline:** 21.

**Learning goals:**

- Exception flow, specific catches, and finally.
- Checked and unchecked exceptions (supplement).
- Writing text and reading it line by line.
- Try-with-resources, paths, and explicit character encoding.
- Files and Path alternatives (supplement).

**Watch alongside:**

- [09:05:29 — exception handling ⚠️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=32729s), [matching section](#exceptional-flow-is-different-from-a-normal-return).
- [09:13:28 — write files](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=33208s), [matching section](#write-text-with-an-explicit-path-and-encoding).
- [09:21:58 — read files](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=33718s), [matching section](#read-until-the-api-signals-end-of-file).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-23"></a>

<a id="video-57"></a>
<a id="topic-23-01"></a>
## Exceptional flow is different from a normal return

An exception signals that an operation could not complete normally. A parsing failure, missing file, or invalid argument can interrupt the current sequence of statements. Java looks for a compatible catch handler in the current try structure and, if necessary, through callers as the call stack unwinds. Code after the failing operation in that try body is skipped.

Catch a specific exception when you know how to respond meaningfully. A malformed capacity can produce a friendly input message; a programming defect should not disappear behind a broad `catch (Exception)` that pretends everything succeeded. A method can declare `throws IOException` when it leaves an I/O failure to its caller. Declaring throws is not handling the error; it documents and passes the responsibility.

Checked exceptions generally require handling or declaration. IOException is checked. RuntimeException subclasses, such as NumberFormatException, are unchecked, as are Error subclasses. “Unchecked” means the compiler does not enforce catch-or-declare in the same way; it does not mean the failure is harmless or impossible.

```mermaid
flowchart TD
    A[Try operation] --> B{Completes normally?}
    B -->|Yes| C[Next statement in try]
    B -->|No| D[Find compatible catch or unwind caller]
    C --> E[Resource cleanup / finally]
    D --> E
    E --> F[Continue if failure handled; otherwise propagate]
```

A finally block is useful for cleanup that must run when normal or exceptional control leaves its try structure, subject to limitations such as abrupt JVM termination. Avoid returning from finally: it can replace a result or hide a pending failure. For closeable resources, try-with-resources expresses ownership more safely and closes resources in reverse declaration order.

<a id="video-58"></a>
<a id="topic-23-02"></a>
## Write text with an explicit path and encoding

The companion first demonstrates specific parsing recovery, then writes two original exhibit names to a file. A relative path is resolved against the process working directory, not automatically against the folder containing the `.java` source. Run file-writing examples in a practice folder if you want to keep generated data separate.

<a id="examples-23"></a>

<a id="example-23-textfiles"></a>

### Example: TextFiles

**Complete runnable example:** [TextFiles.java](../examples/23-exceptions-and-text-files/TextFiles.java)

```java
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.Scanner;

public class TextFiles {
    public static void main(String[] args) throws IOException {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Capacity:");
            try {
                int capacity = Integer.parseInt(input.nextLine());
                System.out.println("Read: " + capacity);
            } catch (NumberFormatException error) {
                System.out.println("Capacity must be an integer");
            }
        }
        Path path = Path.of("exhibits.txt");
        try (FileWriter writer = new FileWriter(path.toFile(), StandardCharsets.UTF_8)) {
            writer.write("Prisms\nEchoes\n");
        }
        try (BufferedReader reader = new BufferedReader(
                new FileReader(path.toFile(), StandardCharsets.UTF_8))) {
            String line;
            while ((line = reader.readLine()) != null) {
                System.out.println("Exhibit: " + line);
            }
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/23-exceptions-and-text-files/TextFiles.java
mkdir .practice-ch23
cd .practice-ch23
java -cp ../.java-build TextFiles
```

Execute commands one at a time and supply the input below when prompted. Use an empty `.practice-ch23` folder; choose another empty folder if it already exists. The example writes `exhibits.txt` there. Do not use a folder containing important files.

Supply these input lines in order:

```text
12
```

Expected standard output (not including terminal echoes of typed input):

```text
Capacity:
Read: 12
Exhibit: Prisms
Exhibit: Echoes
```

After the program finishes and you inspect the file, run `cd ..` to return to the project directory before running other examples.

[Back to this page's teaching navigation](#topics-and-examples-22)

`Path.of("exhibits.txt")` names a file in the current working directory. FileWriter opens it for writing; this constructor replaces existing contents rather than appending. The explicit UTF-8 charset makes the byte/text conversion predictable across systems. The validation runner executes this program in a temporary directory and checks the actual file contents, preventing an example run from overwriting a user file in the project.

The scanner closes before file work begins because this standalone program no longer needs console input. The narrow catch handles only the numeric parse. Even after malformed input, the example continues to its independent file demonstration. An IOException during file work propagates from main so the failure is visible, rather than printing a success message for an operation that did not succeed.

<a id="video-59"></a>
<a id="topic-23-03"></a>
## Read until the API signals end-of-file

BufferedReader adds efficient text buffering and line-oriented reading around FileReader. `readLine()` returns a line without its separator, or null at EOF. An empty line is the empty string, not EOF. The loop must compare to null rather than stop on `isEmpty()`, otherwise a blank line prematurely ends the file.

The assignment inside `while ((line = reader.readLine()) != null)` stores each newly read line before testing it. Parentheses make the evaluation order explicit. Both the writer and reader are managed with try-with-resources, so normal completion or an exception closes the relevant stream. Closing the buffered reader also closes its underlying reader.

For small files, the supplemental NIO convenience methods can be simpler: `Files.writeString`, `Files.readString`, or `Files.readAllLines` with UTF-8. Reading an entire large file into memory may be inappropriate; a buffered loop processes one line at a time. A stream returned by `Files.lines` also owns a resource and must be closed.

| Need | Suitable starting API | Caution |
| --- | --- | --- |
| Small whole text | `Files.readString` / `writeString` | Memory use and overwrite policy |
| Line-by-line text | BufferedReader | EOF is null; close the reader |
| Binary data | InputStream / OutputStream | Bytes are not automatically characters |
| Append text | Explicit append option or writer constructor | Do not assume append is the default |

<a id="practice-23"></a>
## Student practice

**[Open the student worksheet](#chapter-23-exercises--exceptions-and-text-files)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-23"></a>
## Recap and next steps

Exceptions alter execution flow, while closeable resources have explicit lifetimes. Common mistakes include catch-all suppression, parsing outside the intended try block, assuming relative paths are source-relative, confusing empty lines with EOF, and relying on garbage collection to close files. Interview questions include “What does throws do?” and “Why use try-with-resources rather than only finally?”

Check that you can trace both valid and malformed capacity input, identify which file is written, and explain its encoding and overwrite behavior. The [Files API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html) is the reference for supplemental file operations. Modify the example to preserve an existing file rather than overwrite it, with a clear error path and a scratch-directory test.

[Course index](../README.md) · [Student worksheet](#chapter-23-exercises--exceptions-and-text-files) · [Back to top](#chapter-23--exceptions-and-text-files) · [Next: File-backed games and desktop audio](#chapter-24--file-backed-games-and-desktop-audio)

---

<a id="chapter-24"></a>

# Chapter 24 — File-backed games and desktop audio

[Previous: Exceptions and text files](#chapter-23--exceptions-and-text-files) · [Course index](../README.md) · [Next: Dates, anonymous classes, and scheduled tasks](#chapter-25--dates-anonymous-classes-and-scheduled-tasks)

[Topics](#topics-and-examples-23) · [Examples](#example-wavplayer) · **[Student worksheet](#chapter-24-exercises--file-backed-games-and-desktop-audio)** · [Recap](#recap-and-next-steps-23)

<a id="prepare-24"></a>
**Prerequisites:** Complete Chapter 23 I/O and resource cleanup.

**Prepare for this chapter:**

- Open [WavPlayer.java](../examples/24-audio-player-and-word-game/WavPlayer.java) and [WordGame.java](../examples/24-audio-player-and-word-game/WordGame.java); check [tone.wav](../fixtures/tone.wav) and [words.txt](../fixtures/words.txt) exist.
- Use --inspect without an output device first. Check devices and volume before playback; prepare duplicate guesses, invalid input and an empty word list.

**Prediction question:** “Should repeating the same wrong letter cost another attempt? Does successful decoding prove anyone heard sound?”

<a id="route-24"></a>
## Topics and examples

- [Treat audio as a resource with state](#treat-audio-as-a-resource-with-state)
- [Load a word list into a game model](#load-a-word-list-into-a-game-model)
- [Make each input category explicit](#make-each-input-category-explicit)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| WavPlayer | [View example](#example-wavplayer) | [Open source](../examples/24-audio-player-and-word-game/WavPlayer.java) |
| WordGame | [View example](#example-wordgame) | [Open source](../examples/24-audio-player-and-word-game/WordGame.java) |

**Demonstration focus:** Inspect audio information before optional play/stop/reset controls. Trace guesses, masks and game exits through explicit state.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 09:28:50–10:11:42 · **Study:** about 150 minutes, excluding exercises.

**Prerequisites:** Chapter 23. **Java baseline:** 21.

**Learning goals:**

- Course project: music player; original WAV-control companion.
- Audio resources, Clip lifecycle, and environment requirements.
- Course project: hangman; original word-guessing companion.
- Reading a word list, tracking guesses, and ending a game.

**Watch alongside:**

- [09:28:50 — music player](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=34130s), [matching section](#treat-audio-as-a-resource-with-state).
- [09:43:10 — hangman game](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=34990s), [matching section](#load-a-word-list-into-a-game-model).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-24"></a>

<a id="video-60"></a>
<a id="topic-24-01"></a>
## Treat audio as a resource with state

The course's music player introduces the sampled-audio API. A small WAV file can be decoded into an AudioInputStream, loaded into a Clip, and controlled with start, stop, and position changes. Standard providers support particular encodings and devices; a filename ending in `.wav` alone does not guarantee a supported format. MP3 playback is not promised by this example.

The fixtures include a short original generated tone, so no copyrighted music is distributed. Regenerate it with `python scripts/make_fixtures.py`. Its PCM data has 2,000 mono frames at 8,000 frames per second, lasting one quarter of a second. The inspect mode reads its format without requesting an output device, which makes it suitable for automated checks.

<a id="examples-24"></a>

<a id="example-24-wavplayer"></a>

### Example: WavPlayer

**Complete runnable example:** [WavPlayer.java](../examples/24-audio-player-and-word-game/WavPlayer.java)

```java
import java.io.IOException;
import java.nio.file.Path;
import java.util.Locale;
import java.util.Scanner;
import javax.sound.sampled.AudioInputStream;
import javax.sound.sampled.AudioSystem;
import javax.sound.sampled.Clip;
import javax.sound.sampled.LineUnavailableException;
import javax.sound.sampled.UnsupportedAudioFileException;

public class WavPlayer {
    public static void main(String[] args) {
        if (args.length == 0) {
            System.out.println("Usage: WavPlayer path-to-wav [--inspect]");
            return;
        }
        try (AudioInputStream audio = AudioSystem.getAudioInputStream(Path.of(args[0]).toFile())) {
            if (args.length > 1 && args[1].equals("--inspect")) {
                System.out.println("Frames: " + audio.getFrameLength());
                System.out.printf(Locale.ROOT, "Sample rate: %.0f%n", audio.getFormat().getSampleRate());
                return;
            }
            try (Clip clip = AudioSystem.getClip(); Scanner input = new Scanner(System.in)) {
                clip.open(audio);
                System.out.println("Commands: play, stop, reset, quit");
                while (input.hasNextLine()) {
                    switch (input.nextLine().strip()) {
                        case "play" -> clip.start();
                        case "stop" -> clip.stop();
                        case "reset" -> { clip.stop(); clip.setFramePosition(0); }
                        case "quit" -> { return; }
                        default -> System.out.println("Unknown command");
                    }
                }
            }
        } catch (UnsupportedAudioFileException | IOException | LineUnavailableException error) {
            System.out.println("Audio unavailable: " + error.getClass().getSimpleName());
        } catch (IllegalArgumentException error) {
            System.out.println("No compatible audio line");
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/24-audio-player-and-word-game/WavPlayer.java
java -cp .java-build WavPlayer fixtures/tone.wav --inspect
```

Expected standard output (not including terminal echoes of typed input):

```text
Frames: 2000
Sample rate: 8000
```

[Back to this page's teaching navigation](#topics-and-examples-23)

Run without `--inspect` to use the manual command loop. `play` starts or resumes from the current position, `stop` pauses progression, and `reset` stops and moves to frame zero. After playback reaches the end, reset before starting again. The program loads audio once; it does not reread the file for every command.

Both AudioInputStream and Clip support AutoCloseable. Clip inherits that contract through DataLine and Line. The caption discussion implies otherwise at one point; this companion follows the [Java 21 Clip API](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/sound/sampled/Clip.html). Try-with-resources closes the clip on quit, EOF, or failure. A `return` inside the try body still triggers that cleanup.

```mermaid
stateDiagram-v2
    [*] --> Loaded
    Loaded --> Playing: play
    Playing --> Stopped: stop or end
    Stopped --> Playing: play
    Playing --> Loaded: reset
    Stopped --> Loaded: reset
    Loaded --> Closed: quit / EOF
    Playing --> Closed: quit / EOF
    Stopped --> Closed: quit / EOF
```

The command and file logic can be compiled and decoded automatically, but audible playback depends on an available compatible mixer and device. A test that parses the WAV header does not prove you heard a sound. Keep that limitation explicit. Catch expected format, I/O, and line failures; report them rather than silently claiming playback succeeded.

<a id="video-61"></a>
<a id="topic-24-02"></a>
## Load a word list into a game model

The original word-game companion reads candidate words, selects one, tracks guesses, and ends when all letters are revealed, six distinct wrong letters are used, or input ends. The fixture word list contains an original example word, `prism`, so the documented run is predictable. A larger list can be supplied without changing the selection algorithm.

<a id="example-24-wordgame"></a>

### Example: WordGame

**Complete runnable example:** [WordGame.java](../examples/24-audio-player-and-word-game/WordGame.java)

```java
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Random;
import java.util.Scanner;

public class WordGame {
    static String hidden(String secret, String guesses) {
        StringBuilder display = new StringBuilder();
        for (int i = 0; i < secret.length(); i++) {
            char letter = secret.charAt(i);
            display.append(guesses.indexOf(letter) >= 0 ? letter : '_');
        }
        return display.toString();
    }

    public static void main(String[] args) throws IOException {
        if (args.length == 0) {
            System.out.println("Usage: WordGame word-list-path");
            return;
        }
        List<String> words = new ArrayList<>();
        for (String line : Files.readAllLines(Path.of(args[0]), StandardCharsets.UTF_8)) {
            String word = line.strip().toLowerCase(Locale.ROOT);
            if (word.matches("[a-z]+")) {
                words.add(word);
            }
        }
        if (words.isEmpty()) {
            System.out.println("Word list has no valid words");
            return;
        }
        String secret = words.get(new Random(42).nextInt(words.size()));
        String guesses = "";
        int misses = 0;
        try (Scanner input = new Scanner(System.in)) {
            while (misses < 6 && hidden(secret, guesses).contains("_") && input.hasNextLine()) {
                System.out.println(hidden(secret, guesses));
                String guess = input.nextLine().strip().toLowerCase(Locale.ROOT);
                if (!guess.matches("[a-z]")) {
                    System.out.println("Enter one letter a-z");
                    continue;
                }
                char letter = guess.charAt(0);
                if (guesses.indexOf(letter) >= 0) {
                    System.out.println("Already guessed");
                    continue;
                }
                guesses += letter;
                if (secret.indexOf(letter) < 0) {
                    misses++;
                }
            }
        }
        String result = hidden(secret, guesses).contains("_") ? "Round ended" : "You win";
        System.out.println(result + ": " + secret + "; misses=" + misses);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/24-audio-player-and-word-game/WordGame.java
java -cp .java-build WordGame fixtures/words.txt
```

Supply these input lines in order:

```text
p
r
i
s
m
```

Expected standard output (not including terminal echoes of typed input):

```text
_____
p____
pr___
pri__
pris_
You win: prism; misses=0
```

[Back to this page's teaching navigation](#topics-and-examples-23)

The program strips and lowercases lines, accepting only nonempty ASCII words that match `[a-z]+`. This limited alphabet is a deliberate contract that keeps a char-based demonstration understandable. It is not a complete multilingual word game. Blank and numeric lines are excluded, and an empty valid-word list is rejected before calling `nextInt(words.size())`, whose bound must be positive.

`hidden` is a pure rendering helper: it derives visible letters and underscores from the secret and the guessed letters. It uses StringBuilder to accumulate characters without repeatedly concatenating an expanding string inside the loop. The actual game state is the secret, accumulated unique guesses, and miss count, not the displayed mask alone.

<a id="topic-24-03"></a>
## Make each input category explicit

An invalid line is rejected before changing state. A repeated letter is reported without consuming another miss. A new correct letter can reveal several positions at once. A new wrong letter increments misses. These distinctions prevent common defects such as penalizing a duplicate, revealing only the first matching position, or letting invalid strings count as multiple guesses.

The while condition checks both the miss limit and whether underscores remain. It also checks availability of a next line. Because that availability test can fail before the body begins, the program does not print an extra mask after EOF. The final result says “Round ended” rather than “You lost” when input simply ends early; the text reflects what the program actually knows.

Test a complete win, six distinct misses, repeated input, multi-character input, an empty list, and EOF. Tests of `hidden` should include repeated letters in the secret, because a word with all unique letters cannot reveal a bug that updates only one position. The public output cases verify key interactions; the private exercises add focused state checks.

<a id="practice-24"></a>
## Student practice

**[Open the student worksheet](#chapter-24-exercises--file-backed-games-and-desktop-audio)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-24"></a>
## Recap and next steps

Audio and files introduce environmental dependencies, while a game introduces state transitions. Separate deterministic logic from device behavior. Common mistakes include assuming a file extension proves an encoding, forgetting Clip cleanup, selecting from an empty word list, counting repeated guesses twice, and confusing EOF with an incorrect guess. Interview questions include “What can an audio inspect test prove?” and “Which method can be tested without input or randomness?”

Check that you can explain both resource lifetimes and every word-game state variable. Modify the included word list, predict a fixed-seed selection, and add a mask test using a word with repeated letters. Manual audio verification remains a separate task from automated decoding.

[Course index](../README.md) · [Student worksheet](#chapter-24-exercises--file-backed-games-and-desktop-audio) · [Back to top](#chapter-24--file-backed-games-and-desktop-audio) · [Next: Dates, anonymous classes, and scheduled tasks](#chapter-25--dates-anonymous-classes-and-scheduled-tasks)

---

<a id="chapter-25"></a>

# Chapter 25 — Dates, anonymous classes, and scheduled tasks

[Previous: File-backed games and desktop audio](#chapter-24--file-backed-games-and-desktop-audio) · [Course index](../README.md) · [Next: Generic types, maps, and enums](#chapter-26--generic-types-maps-and-enums)

[Topics](#topics-and-examples-24) · [Examples](#example-datereport) · **[Student worksheet](#chapter-25-exercises--dates-anonymous-classes-and-scheduled-tasks)** · [Recap](#recap-and-next-steps-24)

<a id="prepare-25"></a>
**Prerequisites:** Review interfaces, local behavior and the need to end tasks explicitly.

**Prepare for this chapter:**

- Open [DateReport.java](../examples/25-dates-anonymous-classes-and-timers/DateReport.java) and [Countdown.java](../examples/25-dates-anonymous-classes-and-timers/Countdown.java) with the fixed UTC Clock.
- Try countdown argument 10 first and confirm the process exits after Done; use the default seconds only when useful.

**Prediction question:** “Why can Timer keep printing after main returns? What happens without cancel?”

<a id="route-25"></a>
## Topics and examples

- [Choose a time type with the right meaning](#choose-a-time-type-with-the-right-meaning)
- [Supply one-off behavior with an anonymous class](#supply-one-off-behavior-with-an-anonymous-class)
- [A Timer owns a scheduling thread](#a-timer-owns-a-scheduling-thread)
- [Build a finite countdown](#build-a-finite-countdown)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| DateReport | [View example](#example-datereport) | [Open source](../examples/25-dates-anonymous-classes-and-timers/DateReport.java) |
| Countdown | [View example](#example-countdown) | [Open source](../examples/25-dates-anonymous-classes-and-timers/Countdown.java) |

**Demonstration focus:** Compare local date/time with Instant, then inspect the anonymous task counter and cancellation point. Do not grade exact millisecond timing.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 10:11:42–10:38:16 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 24. **Java baseline:** 21.

**Learning goals:**

- LocalDate, LocalTime, LocalDateTime, Instant, and formatting.
- Anonymous subclasses and one-off behavior.
- Timer and TimerTask scheduling and cancellation.
- Course project: countdown timer; original short countdown companion.
- Clock control for repeatable examples (supplement).

**Watch alongside:**

- [10:11:42 — dates & times](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=36702s), [matching section](#choose-a-time-type-with-the-right-meaning).
- [10:20:24 — anonymous classes 🕵️‍♂️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=37224s), [matching section](#supply-one-off-behavior-with-an-anonymous-class).
- [10:25:23 — timertasks ⏲️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=37523s), [matching section](#a-timer-owns-a-scheduling-thread).
- [10:31:45 — countdown timer](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=37905s), [matching section](#build-a-finite-countdown).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-25"></a>

<a id="video-62"></a>
<a id="topic-25-01"></a>
## Choose a time type with the right meaning

A date, a local clock reading, and a moment on a global timeline are different kinds of information. LocalDate represents a calendar date without a time or zone. LocalTime represents a time of day. LocalDateTime combines date and time but still lacks a zone. Instant represents a point on the timeline. ZonedDateTime connects local calendar information to a named time zone and offset rules.

Use LocalDate for a birthday or an exhibition date, not Instant merely because it sounds more precise. Use an instant for an event recorded globally. A local alarm needs a rule connecting the requested local time to a date and zone before it becomes an instant. Simply appending a `Z` to a local time string does not perform that conversion.

<a id="examples-25"></a>

<a id="example-25-datereport"></a>

### Example: DateReport

**Complete runnable example:** [DateReport.java](../examples/25-dates-anonymous-classes-and-timers/DateReport.java)

```java
import java.time.Clock;
import java.time.Instant;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.time.ZoneOffset;
import java.time.format.DateTimeFormatter;

public class DateReport {
    public static void main(String[] args) {
        Clock clock = Clock.fixed(Instant.parse("2026-11-14T15:30:00Z"), ZoneOffset.UTC);
        LocalDate date = LocalDate.now(clock);
        LocalTime time = LocalTime.now(clock);
        LocalDateTime opening = date.plusDays(1).atTime(10, 0);
        System.out.println("Date: " + date);
        System.out.println("Time: " + time);
        System.out.println("Opening: " + opening.format(DateTimeFormatter.ofPattern("uuuu-MM-dd HH:mm")));
        System.out.println("Instant: " + clock.instant());
        System.out.println("Tomorrow follows today: " + opening.toLocalDate().isAfter(date));
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/25-dates-anonymous-classes-and-timers/DateReport.java
java -cp .java-build DateReport
```

Expected standard output (not including terminal echoes of typed input):

```text
Date: 2026-11-14
Time: 15:30
Opening: 2026-11-15 10:00
Instant: 2026-11-14T15:30:00Z
Tomorrow follows today: true
```

[Back to this page's teaching navigation](#topics-and-examples-24)

The fixed Clock is a supplemental testing technique. Without it, calls to now would change with the machine's date, time, and zone. Passing a clock lets the example use the same instant and UTC zone every run. The ordinary interactive application can use `Clock.systemDefaultZone()` instead. Injection here is only an argument to an API; no framework is required.

Java time objects used here are immutable. `date.plusDays(1)` returns a new date; it does not modify the original. DateTimeFormatter separates representation from the temporal value. The pattern uses `uuuu` for a proleptic year and `HH` for a 24-hour clock. Case matters: `MM` is month and `mm` is minute. Prefer ISO forms when custom formatting is unnecessary.

| Type | Contains date? | Contains time? | Identifies a timeline moment by itself? |
| --- | --- | --- | --- |
| LocalDate | Yes | No | No |
| LocalTime | No | Yes | No |
| LocalDateTime | Yes | Yes | No |
| Instant | Timeline-based | Timeline-based | Yes |
| ZonedDateTime | Yes | Yes | Yes, with resolved zone rules |

<a id="video-63"></a>
<a id="topic-25-02"></a>
## Supply one-off behavior with an anonymous class

An anonymous class expression creates an instance of a subclass or implementation without naming that new class in a separate declaration. `new TimerTask() { ... }` both provides the required run implementation and creates the task object. It is convenient when a particular behavior has one local use and a separate reusable type would add little clarity.

The anonymous countdown task below has its own `remaining` field. A captured local variable from the enclosing method must be final or effectively final; it cannot be reassigned after capture. The `timer` local is effectively final because its reference is never reassigned, even though calling `timer.cancel()` changes the timer's state.

An anonymous class is not the same as a lambda. A lambda implements a functional interface's function, while an anonymous class can subclass an abstract class such as TimerTask and declare fields and methods. Lambda examples are supplemental because the mapped course does not contain a dedicated lambda lesson.

<a id="video-64"></a>
<a id="topic-25-03"></a>
## A Timer owns a scheduling thread

Timer schedules TimerTask objects for later or repeated execution. Tasks on a given Timer run sequentially on its one task thread, so a long-running task delays other tasks on the same timer. Scheduling is not a real-time guarantee. A requested period is a scheduling instruction, not proof that every callback begins at an exact physical instant.

A default Timer uses a non-daemon thread, which can keep the JVM alive after main returns. Cancel it when finished. Cancelling one task is different from shutting down the whole timer. TimerTask instances are single-use scheduling objects; create a new task rather than trying to reschedule one that has completed or been cancelled.

<a id="video-65"></a>
<a id="topic-25-04"></a>
## Build a finite countdown

<a id="example-25-countdown"></a>

### Example: Countdown

**Complete runnable example:** [Countdown.java](../examples/25-dates-anonymous-classes-and-timers/Countdown.java)

```java
import java.util.Timer;
import java.util.TimerTask;

public class Countdown {
    public static void main(String[] args) {
        long period = args.length == 0 ? 1000 : Long.parseLong(args[0]);
        if (period < 10 || period > 1000) {
            System.out.println("Period must be 10..1000 ms");
            return;
        }
        Timer timer = new Timer("countdown");
        TimerTask task = new TimerTask() {
            private int remaining = 3;
            @Override
            public void run() {
                if (remaining == 0) {
                    System.out.println("Done");
                    timer.cancel();
                } else {
                    System.out.println(remaining);
                    remaining--;
                }
            }
        };
        timer.schedule(task, 0, period);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/25-dates-anonymous-classes-and-timers/Countdown.java
java -cp .java-build Countdown 10
```

Expected standard output (not including terminal echoes of typed input):

```text
3
2
1
Done
```

[Back to this page's teaching navigation](#topics-and-examples-24)

The task prints three, two, and one on successive runs, then prints Done and cancels the timer. The first scheduled execution has zero delay. Subsequent scheduling uses the supplied period, defaulting to one second. Automated checks use ten milliseconds to keep validation quick, but verify order and shutdown rather than precise elapsed timing.

`remaining--` belongs to the task's repeated state. Only that task thread changes it in this example, so no second thread reads an unsynchronized counter. The main method returns after scheduling, and the timer's non-daemon thread carries out the remaining work. The final cancellation makes the process terminate. Removing cancellation is an instructive defect because it can leave a seemingly finished console program alive.

For new application designs needing multiple workers or more robust scheduling policies, ScheduledExecutorService is a supplemental alternative. The course's Timer example remains useful for understanding a scheduled callback and its lifecycle. Do not introduce executor architecture merely to print four lines.

<a id="practice-25"></a>
## Student practice

**[Open the student worksheet](#chapter-25-exercises--dates-anonymous-classes-and-scheduled-tasks)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-25"></a>
## Recap and next steps

Time types encode different meanings, a Clock makes now testable, anonymous classes supply local behavior, and scheduled tasks need explicit shutdown. Common mistakes include treating LocalDateTime as a globally unambiguous instant, ignoring immutable return values, mixing month/minute patterns, and leaving a Timer alive. Interview questions include “What does LocalTime omit?” and “Why does main returning not necessarily end this program?”

Check that you can explain the fixed output, trace all four callbacks, and identify which object owns the repeated counter. The [Timer API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Timer.html) documents its single-thread and cancellation behavior. Modify the start count while preserving a finite shutdown path.

[Course index](../README.md) · [Student worksheet](#chapter-25-exercises--dates-anonymous-classes-and-scheduled-tasks) · [Back to top](#chapter-25--dates-anonymous-classes-and-scheduled-tasks) · [Next: Generic types, maps, and enums](#chapter-26--generic-types-maps-and-enums)

---

<a id="chapter-26"></a>

# Chapter 26 — Generic types, maps, and enums

[Previous: Dates, anonymous classes, and scheduled tasks](#chapter-25--dates-anonymous-classes-and-scheduled-tasks) · [Course index](../README.md) · [Next: Threads and concurrent work](#chapter-27--threads-and-concurrent-work)

[Topics](#topics-and-examples-25) · [Examples](#example-typesandmaps) · **[Student worksheet](#chapter-26-exercises--generic-types-maps-and-enums)** · [Recap](#recap-and-next-steps-25)

<a id="prepare-26"></a>
**Prerequisites:** Review wrappers, lists, interfaces and object equality.

**Prepare for this chapter:**

- Open [TypesAndMaps.java](../examples/26-generics-maps-and-enums/TypesAndMaps.java); prepare labels light, sound and light.
- Have a List/Set/Map comparison ready; identify sets and sorted display as author supplements.

**Prediction question:** “Does putting an existing key increase map size? Why does sorted display not prove HashMap has sorted storage?”

<a id="route-26"></a>
## Topics and examples

- [Reuse a type without abandoning type checking](#reuse-a-type-without-abandoning-type-checking)
- [Associate unique keys with values](#associate-unique-keys-with-values)
- [Supplemental: distinguish list, set, and map](#supplemental-distinguish-list-set-and-map)
- [Represent a closed vocabulary with an enum](#represent-a-closed-vocabulary-with-an-enum)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| TypesAndMaps | [View example](#example-typesandmaps) | [Open source](../examples/26-generics-maps-and-enums/TypesAndMaps.java) |

**Demonstration focus:** Trace Box<String> return typing, frequencies, uniqueness and enum switching. Separate storage order from display order.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 10:38:16–11:12:45 · **Study:** about 135 minutes, excluding exercises.

**Prerequisites:** Chapter 25. **Java baseline:** 21.

**Learning goals:**

- Type parameters, arguments, and reusable typed containers.
- HashMap keys, values, replacement, and traversal.
- Absent entries, iteration order, and equality contracts.
- Enum constants, fields, methods, and switches.
- List, Set, and Map comparison; Set examples (supplement).

**Watch alongside:**

- [10:38:16 — generics](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=38296s), [matching section](#reuse-a-type-without-abandoning-type-checking).
- [10:52:09 — hashmaps 🗺️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=39129s), [matching section](#associate-unique-keys-with-values).
- [11:02:38 — enums](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=39758s), [matching section](#represent-a-closed-vocabulary-with-an-enum).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-26"></a>

<a id="video-66"></a>
<a id="topic-26-01"></a>
## Reuse a type without abandoning type checking

Generics let a class, interface, or method work with a family of reference types while retaining compile-time relationships. `Box<T>` declares a type parameter. `Box<String>` supplies a type argument, so its get method returns String to that caller. The compiler can reject an attempt to treat that result as an unrelated type without relying on a runtime cast.

`T` is a conventional parameter name, not a special keyword. You can use descriptive names when several roles would otherwise become confusing. Generics accept reference types, so use Box<Integer> rather than Box<int>. A raw `Box` discards useful checks and can introduce warnings and delayed failures; avoid raw types in new code.

The generic Box in the companion stores one value and returns it. It does not know or care whether that value is a label or another object. The reusable relationship is “get returns the same declared type this box holds.” Generic code is not automatically a deep copier, immutable object graph, or dynamically checked container for arbitrary mixed types.

<a id="video-67"></a>
<a id="topic-26-02"></a>
## Associate unique keys with values

A Map associates each key with at most one value. A HashMap uses hashing and equality to locate entries. Putting another value under an equal key replaces that key's mapping; values need not be unique. A frequency table is a natural example: a category is the key, and its count is the value.

<a id="examples-26"></a>

<a id="example-26-typesandmaps"></a>

### Example: TypesAndMaps

**Complete runnable example:** [TypesAndMaps.java](../examples/26-generics-maps-and-enums/TypesAndMaps.java)

```java
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.TreeSet;

public class TypesAndMaps {
    static class Box<T> {
        private final T item;
        Box(T item) { this.item = item; }
        T get() { return item; }
    }

    enum ReservationState {
        PENDING("Awaiting review"), CONFIRMED("Ready"), CANCELLED("Closed");
        private final String label;
        ReservationState(String label) { this.label = label; }
        String label() { return label; }
    }

    public static void main(String[] args) {
        Box<String> box = new Box<>("Prisms");
        String[] categories = {"light", "sound", "light"};
        Map<String, Integer> counts = new HashMap<>();
        Set<String> distinct = new HashSet<>();
        for (String category : categories) {
            counts.put(category, counts.getOrDefault(category, 0) + 1);
            distinct.add(category);
        }
        System.out.println("Box: " + box.get());
        for (String key : new TreeSet<>(counts.keySet())) {
            System.out.println(key + ": " + counts.get(key));
        }
        System.out.println("Distinct: " + distinct.size());
        ReservationState state = ReservationState.CONFIRMED;
        String action = switch (state) {
            case PENDING -> "Review";
            case CONFIRMED -> "Admit";
            case CANCELLED -> "Decline";
        };
        System.out.println(state + ": " + state.label() + "; " + action);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/26-generics-maps-and-enums/TypesAndMaps.java
java -cp .java-build TypesAndMaps
```

Expected standard output (not including terminal echoes of typed input):

```text
Box: Prisms
light: 2
sound: 1
Distinct: 2
CONFIRMED: Ready; Admit
```

[Back to this page's teaching navigation](#topics-and-examples-25)

`getOrDefault(category, 0)` returns the existing count or zero when absent, and put stores the incremented result. The map never needs a separate entry for each occurrence. HashMap does not promise iteration order, so the example sorts the keys with a TreeSet solely for reproducible output. A sorted display should not be mistaken for HashMap's storage-order guarantee.

For ordinary well-distributed keys, basic HashMap lookup/update has expected constant-time behavior. This is not a guarantee that every operation is always O(1), nor proof that a map is always more memory-efficient than every other structure. Choose a map because the key-to-value relationship matches the requirement, then consider costs relevant to the actual data size.

Keys must obey the equals/hashCode contract. Equal keys need equal hash codes; unequal keys can collide. Changing fields that contribute to a mutable key's equality/hash while it is stored can make lookup behave unexpectedly. Prefer stable keys such as immutable identifiers and strings for beginner programs.

<a id="topic-26-03"></a>
## Supplemental: distinguish list, set, and map

A Set represents uniqueness. `HashSet.add` returns whether a new element was inserted, which is useful for duplicate detection. The companion uses a set to count distinct categories. Sets are supplemental here; there is no dedicated source-video Set segment. TreeSet supplies sorted uniqueness and has its own comparison requirements.

| Requirement | Starting choice | Important property |
| --- | --- | --- |
| Ordered items with duplicates | ArrayList / List | Positional access; duplicates allowed |
| Unique values, no order requirement | HashSet / Set | Equality-based membership |
| Lookup a value by key | HashMap / Map | One mapping per equal key |
| Predictable insertion order | LinkedHashSet or LinkedHashMap | Order is part of that implementation's contract |
| Sorted keys or values | TreeMap or TreeSet | Comparison-based ordering |

Map is not a subtype of Collection, even though it is discussed within Java's collections framework. Its keySet, values, and entrySet provide views. Do not assume that removing from a backed view is independent of the original map; consult the operation's contract before mutating it.

<a id="video-68"></a>
<a id="topic-26-04"></a>
## Represent a closed vocabulary with an enum

An enum defines a fixed set of named instances, such as PENDING, CONFIRMED, and CANCELLED. The compiler can then restrict values to that vocabulary rather than permitting any misspelled string. Enums can have fields, methods, and constructors, as the label field demonstrates. Callers use the declared constants; they do not create arbitrary new enum instances.

Switching over an enum makes supported states visible. The switch expression in the companion covers every declared constant. Enum identity comparison with `==` is appropriate because the constants are the specific enum instances. Avoid persisting ordinal numbers as permanent business identifiers: reordering constants can change ordinals while the names retain their conceptual meaning.

<a id="practice-26"></a>
## Student practice

**[Open the student worksheet](#chapter-26-exercises--generic-types-maps-and-enums)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-26"></a>
## Recap and next steps

Generics preserve type relationships, maps model keyed association, sets model uniqueness, and enums model a closed vocabulary. Common mistakes include raw types, List<int>, assuming HashMap iteration order, changing a key's hash-relevant state, and using ordinal as a permanent external code. Interview questions include “What happens when you put an existing key?” and “Why can unequal objects share a hash code?”

Check that you can trace both category counts, explain the sorted output separately from storage order, and state why a string box needs no cast at get. Add one category and one reservation state, then observe which contracts and switches need corresponding changes.

[Course index](../README.md) · [Student worksheet](#chapter-26-exercises--generic-types-maps-and-enums) · [Back to top](#chapter-26--generic-types-maps-and-enums) · [Next: Threads and concurrent work](#chapter-27--threads-and-concurrent-work)

---

<a id="chapter-27"></a>

# Chapter 27 — Threads and concurrent work

[Previous: Generic types, maps, and enums](#chapter-26--generic-types-maps-and-enums) · [Course index](../README.md) · [Next: Final project: a small alarm clock](#chapter-28--final-project-a-small-alarm-clock)

[Topics](#topics-and-examples-26) · [Examples](#example-workerdemo) · **[Student worksheet](#chapter-27-exercises--threads-and-concurrent-work)** · [Recap](#recap-and-next-steps-26)

<a id="prepare-27"></a>
**Prerequisites:** Review Runnable/interfaces, shared objects and Chapter 25 task lifetimes.

**Prepare for this chapter:**

- Open [WorkerDemo.java](../examples/27-threads-and-concurrent-work/WorkerDemo.java) and draw main, two counters and sleeper on a timeline.
- Confirm finite termination; do not use one thread-print order as a guaranteed result.

**Prediction question:** “Why can uncoordinated count++ lose updates? Does sleep prove another thread completed?”

<a id="route-27"></a>
## Topics and examples

- [Separate a unit of work from a thread that executes it](#separate-a-unit-of-work-from-a-thread-that-executes-it)
- [Coordinate completion explicitly](#coordinate-completion-explicitly)
- [Supplemental: protect a shared invariant](#supplemental-protect-a-shared-invariant)
- [Interruption is a cooperative request](#interruption-is-a-cooperative-request)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| WorkerDemo | [View example](#example-workerdemo) | [Open source](../examples/27-threads-and-concurrent-work/WorkerDemo.java) |

**Demonstration focus:** Compare direct run with start, then assign responsibilities to start, join, synchronized updates and interrupt. Discuss the invariant before interleavings.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 11:12:45–11:31:02 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 26. **Java baseline:** 21.

**Learning goals:**

- Thread and Runnable.
- Starting, sleeping, joining, and interruption.
- Concurrent work and nondeterministic output.
- Shared state, visibility, and a small safe example (supplement).
- Concurrency versus parallel execution.

**Watch alongside:**

- [11:12:45 — threading](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=40365s), [matching section](#separate-a-unit-of-work-from-a-thread-that-executes-it).
- [11:23:04 — multithreading](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=40984s), [matching section](#coordinate-completion-explicitly).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-27"></a>

<a id="video-69"></a>
<a id="topic-27-01"></a>
## Separate a unit of work from a thread that executes it

A thread is a path of execution in a program. Multiple threads can make progress concurrently, but this does not guarantee they run on different processors at exactly the same moment. Concurrency is overlapping progress; parallel execution is simultaneous execution on suitable resources. A single-core scheduler can interleave concurrent tasks.

Runnable describes work through a `run()` method. A Thread can execute that work when you call start. Calling run directly is an ordinary method call on the current thread; it does not create a new execution path. A Thread object can be started only once. For another execution, create another thread or use an appropriate reusable execution facility.

The course presents extending Thread and implementing Runnable. Prefer separating work with Runnable when inheritance from Thread provides no particular benefit. This lets the work remain independent of one execution mechanism and avoids spending the class's single superclass relationship on a scheduling detail.

<a id="video-70"></a>
<a id="topic-27-02"></a>
## Coordinate completion explicitly

<a id="examples-27"></a>

<a id="example-27-workerdemo"></a>

### Example: WorkerDemo

**Complete runnable example:** [WorkerDemo.java](../examples/27-threads-and-concurrent-work/WorkerDemo.java)

```java
public class WorkerDemo {
    static class Counter {
        private int count;
        synchronized void increment() { count++; }
        synchronized int value() { return count; }
    }

    static class CountWork implements Runnable {
        private final Counter counter;
        CountWork(Counter counter) { this.counter = counter; }
        @Override
        public void run() {
            for (int i = 0; i < 1000; i++) {
                if (Thread.currentThread().isInterrupted()) {
                    return;
                }
                counter.increment();
            }
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Counter counter = new Counter();
        Thread first = new Thread(new CountWork(counter), "first");
        Thread second = new Thread(new CountWork(counter), "second");
        first.start();
        second.start();
        first.join();
        second.join();
        System.out.println("Completed: " + counter.value());
        Thread sleeper = new Thread(() -> {
            try {
                Thread.sleep(5000);
            } catch (InterruptedException error) {
                Thread.currentThread().interrupt();
            }
        }, "sleeper");
        sleeper.start();
        sleeper.interrupt();
        sleeper.join();
        System.out.println("Sleeper stopped: " + !sleeper.isAlive());
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/27-threads-and-concurrent-work/WorkerDemo.java
java -cp .java-build WorkerDemo
```

Expected standard output (not including terminal echoes of typed input):

```text
Completed: 2000
Sleeper stopped: true
```

[Back to this page's teaching navigation](#topics-and-examples-26)

The first two threads each request one thousand increments. The main thread starts both before joining either, allowing their work to overlap. `join()` waits for the selected thread to finish and establishes visibility of that thread's completed actions to the joining thread. Printing a shared result before joining could observe unfinished work.

```mermaid
sequenceDiagram
    participant M as main
    participant A as first worker
    participant B as second worker
    M->>A: start
    M->>B: start
    A->>A: increment under lock
    B->>B: increment under lock
    M->>A: join
    M->>B: join
    M->>M: print completed total
```

Thread scheduling does not promise a particular interleaving of individual increments. The program therefore prints only after both workers have finished, producing a stable final total instead of claiming an exact interleaving. A console trace with one observed order is an example, not proof that all runs use that order.

<a id="topic-27-03"></a>
## Supplemental: protect a shared invariant

`count++` is a compound read/modify/write operation. Without coordination, two threads can read the same old value and both write the same incremented value, losing an update. Making the field volatile would address some visibility concerns but would not make the whole increment atomic.

The small Counter uses synchronized methods. Calls on the same Counter object acquire the same monitor, preventing increments from overlapping in a way that violates the count invariant. The synchronized read also uses that monitor. This is a deliberately small introduction; synchronized does not magically make every combination of separately synchronized operations into one atomic transaction.

Race defects can be nondeterministic. Removing synchronization and observing two thousand once does not prove the unsafe version is correct. Reason from possible interleavings, then use repeated or targeted tests as supporting evidence. Do not write a test that expects a race to fail on every run; correct scheduling can accidentally conceal it.

<a id="topic-27-04"></a>
## Interruption is a cooperative request

The sleeper demonstrates cancellation. `interrupt()` requests that a thread stop or otherwise react according to its contract. It does not forcibly kill arbitrary Java code. A sleeping thread responds by throwing InterruptedException; code running a computational loop can check the interrupted status. The count worker checks it each iteration.

The catch restores the interrupted flag with `Thread.currentThread().interrupt()` and then returns from the lambda body. Restoring is useful when a method cannot propagate InterruptedException and callers or surrounding code may need the signal. Do not catch the exception and continue sleeping forever as though cancellation never happened.

The interrupt may arrive before the sleeper begins sleeping or while it is asleep. Either way, this task's contract leads to termination, and join confirms it stopped. By contrast, sleep is not a reliable coordination mechanism for proving another thread completed. Use join or a suitable synchronization primitive for that fact.

<a id="practice-27"></a>
## Student practice

**[Open the student worksheet](#chapter-27-exercises--threads-and-concurrent-work)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-27"></a>
## Recap and next steps

Threads execute work, start creates a new execution path, join waits for completion, and interruption requests cooperation. Shared compound updates need a clear synchronization policy. Common mistakes include calling run instead of start, assuming print order, relying on sleep for correctness, treating volatile increment as atomic, and swallowing interruption. Interview questions include “Why can count++ lose updates?” and “What does join establish beyond waiting?”

Check that you can explain why the final count is stable without predicting worker order, and why the sleeper can be interrupted immediately after start. The [Thread API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Thread.html) documents these lifecycle operations. Modify the work size while preserving bounded execution and a single clear state owner.

[Course index](../README.md) · [Student worksheet](#chapter-27-exercises--threads-and-concurrent-work) · [Back to top](#chapter-27--threads-and-concurrent-work) · [Next: Final project: a small alarm clock](#chapter-28--final-project-a-small-alarm-clock)

---

<a id="chapter-28"></a>

# Chapter 28 — Final project: a small alarm clock

[Previous: Threads and concurrent work](#chapter-27--threads-and-concurrent-work) · [Course index](../README.md)

[Topics](#topics-and-examples-27) · [Examples](#example-alarmclock) · **[Student worksheet](#chapter-28-exercises--final-project-a-small-alarm-clock)** · [Recap](#recap-and-next-steps-27)

<a id="prepare-28"></a>
**Prerequisites:** Review Chapters 23–27: parsing failures, time and thread termination.

**Prepare for this chapter:**

- Open [AlarmClock.java](../examples/28-alarm-clock-project/AlarmClock.java); run --check, --demo and --cancel-demo as bounded silent demonstrations.
- Verify [tone.wav](../fixtures/tone.wav) before optional playback. Explain that the process must stay running and Enter closes it; it is not an operating-system alarm service.

**Prediction question:** “If the requested time equals now, should it ring immediately or tomorrow? Who requests cancellation and who closes resources?”

<a id="route-28"></a>
## Topics and examples

- [Integrate a small set of explicit responsibilities](#integrate-a-small-set-of-explicit-responsibilities)
- [Parse a time without guessing](#parse-a-time-without-guessing)
- [Convert a local request to a timeline target](#convert-a-local-request-to-a-timeline-target)
- [Wait without an endless busy loop](#wait-without-an-endless-busy-loop)
- [Own resources until cancellation finishes](#own-resources-until-cancellation-finishes)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| AlarmClock | [View example](#example-alarmclock) | [Open source](../examples/28-alarm-clock-project/AlarmClock.java) |

**Demonstration focus:** Check target calculation with a fixed clock, then silent ringing and cancellation. Add optional audio last and inspect time, thread and resource boundaries separately.

<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 11:31:02–12:00:00 · **Study:** about 150 minutes, excluding exercises.

**Prerequisites:** Chapters 23–27. **Java baseline:** 21.

**Learning goals:**

- Course project: alarm clock; original companion implementation.
- Parse and validate a target time.
- Coordinate waiting, user control, and audio.
- Release resources and handle interruption.
- Deterministic time checks and manual audio verification (supplement).

**Watch alongside:**

- [11:31:02 — alarm clock](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=41462s), [matching section](#integrate-a-small-set-of-explicit-responsibilities).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>

<a id="teach-28"></a>

<a id="video-71"></a>
<a id="topic-28-01"></a>
## Integrate a small set of explicit responsibilities

The course ends with an alarm clock that plays audio. This original companion combines input parsing, date/time modeling, a worker thread, cancellation, and optional WAV playback. Its scope is one alarm in a running desktop process. It is not an operating-system alarm service, a persistent scheduler, or a guarantee that a sleeping computer will wake to ring.

Define behavior before integrating APIs. The user supplies `HH:mm:ss`. The next occurrence in the system's current zone is selected; an equal or earlier local time means the next calendar day. A worker waits until the target instant. Pressing Enter cancels waiting or stops playback, and cleanup finishes before the application exits. Automated modes test time calculation and a short silent ring without requiring speakers.

<a id="examples-28"></a>

<a id="example-28-alarmclock"></a>

### Example: AlarmClock

**Complete runnable example:** [AlarmClock.java](../examples/28-alarm-clock-project/AlarmClock.java)

```java
import java.io.IOException;
import java.nio.file.Path;
import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.time.LocalTime;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;
import java.time.format.ResolverStyle;
import java.util.Scanner;
import javax.sound.sampled.AudioInputStream;
import javax.sound.sampled.AudioSystem;
import javax.sound.sampled.Clip;
import javax.sound.sampled.LineUnavailableException;
import javax.sound.sampled.UnsupportedAudioFileException;

public class AlarmClock {
    static Instant nextAlarm(LocalTime time, Clock clock) {
        ZonedDateTime now = ZonedDateTime.now(clock);
        ZonedDateTime candidate = now.toLocalDate().atTime(time).atZone(clock.getZone());
        if (!candidate.toInstant().isAfter(now.toInstant())) {
            candidate = now.toLocalDate().plusDays(1).atTime(time).atZone(clock.getZone());
        }
        return candidate.toInstant();
    }

    static LocalTime parseTime(String text) {
        DateTimeFormatter format = DateTimeFormatter.ofPattern("HH:mm:ss")
                .withResolverStyle(ResolverStyle.STRICT);
        return LocalTime.parse(text, format);
    }

    static void waitAndRing(Instant target, Clock clock, Path audioFile) {
        try {
            while (Instant.now(clock).isBefore(target)) {
                long millis = Duration.between(Instant.now(clock), target).toMillis();
                Thread.sleep(Math.max(1, Math.min(100, millis)));
            }
            if (Thread.currentThread().isInterrupted()) {
                return;
            }
            if (audioFile == null) {
                System.out.println("Ringing (audio disabled).");
                return;
            }
            try (AudioInputStream audio = AudioSystem.getAudioInputStream(audioFile.toFile());
                    Clip clip = AudioSystem.getClip()) {
                clip.open(audio);
                clip.loop(Clip.LOOP_CONTINUOUSLY);
                System.out.println("Ringing; press Enter to stop.");
                while (!Thread.currentThread().isInterrupted()) {
                    Thread.sleep(100);
                }
            }
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
        } catch (IOException | UnsupportedAudioFileException | LineUnavailableException error) {
            System.out.println("Audio unavailable: " + error.getClass().getSimpleName());
        } catch (IllegalArgumentException error) {
            System.out.println("No compatible audio line");
        }
    }

    public static void main(String[] args) throws InterruptedException {
        if (args.length > 0 && args[0].equals("--check")) {
            Clock fixed = Clock.fixed(Instant.parse("2026-11-14T15:30:00Z"), ZoneId.of("UTC"));
            System.out.println("Wait seconds: " + Duration.between(fixed.instant(),
                    nextAlarm(parseTime("15:30:05"), fixed)).toSeconds());
            System.out.println("Equal time waits: " + Duration.between(fixed.instant(),
                    nextAlarm(parseTime("15:30:00"), fixed)).toSeconds());
            try {
                parseTime("25:00:00");
            } catch (DateTimeParseException error) {
                System.out.println("Invalid time rejected");
            }
            return;
        }
        Clock clock = Clock.systemDefaultZone();
        if (args.length > 0 && args[0].equals("--cancel-demo")) {
            Instant target = clock.instant().plusSeconds(60);
            Thread worker = new Thread(() -> waitAndRing(target, clock, null));
            worker.start();
            worker.interrupt();
            worker.join();
            System.out.println("Cancelled before ringing.");
            return;
        }
        if (args.length > 0 && args[0].equals("--demo")) {
            Thread worker = new Thread(() -> waitAndRing(clock.instant().plusMillis(50), clock, null));
            worker.start();
            worker.join();
            return;
        }
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Alarm time HH:mm:ss:");
            LocalTime time;
            try {
                time = parseTime(input.nextLine());
            } catch (DateTimeParseException error) {
                System.out.println("Invalid time");
                return;
            }
            Instant target = nextAlarm(time, clock);
            Path file = args.length == 0 ? null : Path.of(args[0]);
            Thread worker = new Thread(() -> waitAndRing(target, clock, file), "alarm");
            worker.start();
            System.out.println("Press Enter to cancel or close the alarm.");
            if (input.hasNextLine()) {
                input.nextLine();
            }
            worker.interrupt();
            worker.join();
            System.out.println("Alarm closed.");
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/28-alarm-clock-project/AlarmClock.java
java -cp .java-build AlarmClock --check
```

Expected standard output (not including terminal echoes of typed input):

```text
Wait seconds: 5
Equal time waits: 86400
Invalid time rejected
```

[Back to this page's teaching navigation](#topics-and-examples-27)

<a id="topic-28-02"></a>
## Parse a time without guessing

`parseTime` uses an explicit pattern and strict resolver style. Inputs such as `25:00:00` are rejected. This avoids silently accepting an out-of-range clock time under a lenient interpretation. A fixed pattern also communicates that the program expects seconds rather than attempting to guess several input conventions.

The narrow DateTimeParseException catch reports invalid input and returns before starting a worker. EOF before the first answer is outside this interactive example's initial-input assumption; an extension can check availability before reading. Keep that case distinct from a supplied but invalid time. The later cancellation read does check availability, so EOF after scheduling acts like cancellation.

<a id="topic-28-03"></a>
## Convert a local request to a timeline target

`nextAlarm` gets a ZonedDateTime from the supplied Clock, combines today's local date with the requested LocalTime, and resolves it in the clock's zone. If the resulting instant is not after now, it chooses the next date. Using an explicit clock makes the rule testable: `--check` fixes now at 15:30 UTC and verifies both a five-second wait and the equal-time next-day rule.

Daylight-saving transitions can create nonexistent or repeated local times. `atZone` uses Java's documented default resolution: a gap is adjusted forward, and an overlap normally selects the earlier offset. This small program accepts that policy. A production appointment system should expose an explicit ambiguity policy and test transition dates. A calendar day in a local zone is not always exactly 86,400 seconds; the equal-time check uses UTC, where that particular expected interval applies.

<a id="topic-28-04"></a>
## Wait without an endless busy loop

The worker compares the current instant to its target and sleeps for a bounded interval, at most one hundred milliseconds per iteration. The lower bound of one millisecond avoids a zero-millisecond spin when the remaining duration rounds down. Rechecking the wall clock allows it to notice clock changes, but those changes can still affect when the alarm rings. This is an educational wall-clock alarm, not a precision timing instrument.

Interruption exits the wait through InterruptedException or the explicit status check before ringing. Restoring the interrupted flag retains the cancellation signal. The worker's Clock is a real advancing system clock in interactive and demo modes; the fixed clock is used only for pure target calculations. A fixed clock in the wait loop would never advance to a later target.

```mermaid
stateDiagram-v2
    [*] --> Parsing
    Parsing --> Closed: invalid input
    Parsing --> Waiting: valid target
    Waiting --> Ringing: target reached
    Waiting --> Closed: cancel / EOF
    Ringing --> Closed: Enter / EOF
    Ringing --> Closed: audio unavailable
```

<a id="topic-28-05"></a>
## Own resources until cancellation finishes

When a WAV path is supplied, the worker opens AudioInputStream and Clip in try-with-resources, loads the data, and loops playback. Enter interrupts the worker; its sleep responds, and the resource scope closes both audio objects. The main thread joins the worker before printing the final closed message. This ordering makes “closed” describe completed cleanup rather than merely a request sent to another thread.

Without an audio path the alarm prints a silent ring message. `--demo` schedules a short silent run and joins automatically. Manual playback can use `fixtures/tone.wav`, or a compatible user-provided WAV. Audio errors report the unavailable capability; the program does not claim that sound played. Audible playback and user timing still require a manual device check.

<a id="practice-28"></a>
## Student practice

**[Open the student worksheet](#chapter-28-exercises--final-project-a-small-alarm-clock)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.

<a id="recap-28"></a>
## Recap and next steps

Test parsing separately from scheduling, scheduling separately from waiting, and waiting separately from audio. The automated cases cover fixed target calculations, rejected time, bounded silent ringing, and immediate cancellation. Device-dependent playback remains explicitly unverified. A successful compile proves type and syntax consistency, not punctual ringing under every operating-system condition.

Common mistakes include comparing only hour/minute fields, spinning without sleep, passing a nonadvancing test clock to a real wait, interrupting without joining, and leaving a clip open. Interview questions include “Why does the target become an Instant?” and “What behavior does the fixed clock make testable?”

Check that you can describe every transition, explain why cancellation releases audio, and identify the project's limits without inventing guarantees. As a final independent variation, add a display-only remaining-time calculation while keeping the clock conversion, cancellation, and resource ownership rules intact.

[Course index](../README.md) · [Student worksheet](#chapter-28-exercises--final-project-a-small-alarm-clock) · [Back to top](#chapter-28--final-project-a-small-alarm-clock)

---

<a id="standalone-reference"></a>
# Standalone Java reference

This reference can be read without the video. It consolidates the course-aligned concepts and explicitly supplements them with complete primitive ranges, precedence, pass-by-value details, sets, lambdas/streams, decimal arithmetic, and testing guidance. Short code fences below are **fragments** to place inside a suitable class/method with the stated imports. The stream program is a complete runnable exception, included from the validated source.

## Primitive types and literals

| Type | Range or representation | Literal example |
| --- | --- | --- |
| byte | -128 to 127 | `byte n = 12;` |
| short | -32,768 to 32,767 | `short n = 1200;` |
| int | -2,147,483,648 to 2,147,483,647 | `int n = 120000;` |
| long | -9,223,372,036,854,775,808 to 9,223,372,036,854,775,807 | `long n = 3000000000L;` |
| float | IEEE 754 binary32; about 6–7 decimal significant digits | `float x = 1.25f;` |
| double | IEEE 754 binary64; about 15–16 decimal significant digits | `double x = 1.25;` |
| char | UTF-16 code unit, 0 to 65,535 | `char c = 'A';` |
| boolean | true or false; language specifies no ordinary numeric size | `boolean ready = true;` |

Floating-point types include signed zeros, infinities, and NaN. Float's largest finite magnitude is about 3.4 × 10^38 and double's about 1.8 × 10^308; their smallest positive subnormal values are about 1.4 × 10^-45 and 4.9 × 10^-324 respectively. These are binary approximations, not decimal currencies. `Double.isFinite(x)` is useful for models that forbid NaN/infinity. NaN does not compare equal to itself; use `Double.isNaN` rather than `x == Double.NaN`.

Integer literals are int unless a suffix or context rule applies; use uppercase L for long readability. Use underscores between digits for grouping, such as `1_000_000`. Binary and hexadecimal forms begin with `0b` and `0x`. A leading zero can introduce an octal integer literal, so do not add leading zeros casually. Escape sequences include `\n`, `\t`, `\"`, and `\\` inside strings.

Numeric promotion can occur before assignment. `double ratio = 7 / 2;` stores 3.0 because the int division already happened. Convert an operand first. A cast to int truncates toward zero and can discard information. Ordinary integer addition/multiplication can overflow silently; `Math.addExact` and related methods detect overflow with ArithmeticException when that is the desired contract.

## Operator precedence and evaluation

The following table lists the main beginner-relevant groups from tighter to looser binding. Parentheses can make intent explicit regardless of the default grouping. Associativity is not a license to reorder side effects: Java evaluates operands according to its execution rules, normally left to right.

| Binding group | Operators or forms | Notes |
| --- | --- | --- |
| Access/call/postfix | `a[i]`, `obj.field`, `method(...)`, `x++`, `x--` | Access/calls bind tightly |
| Unary and casts | `++x`, `--x`, `+x`, `-x`, `!x`, `~x`, `(Type) x` | Unary nesting generally groups right to left |
| Multiplicative | `*`, `/`, `%` | Integer versus floating-point rules matter |
| Additive | `+`, `-` | Plus can concatenate strings |
| Shift | `<<`, `>>`, `>>>` | Integer bit operations; supplemental |
| Relational | `<`, `<=`, `>`, `>=`, `instanceof` | Do not chain mathematical comparisons |
| Equality | `==`, `!=` | Reference identity for reference operands |
| Bitwise AND | `&` | Also non-short-circuit Boolean AND |
| Bitwise XOR | `^` | Not exponentiation |
| Bitwise OR | `\|` | Also non-short-circuit Boolean OR |
| Logical AND | `&&` | Short-circuit |
| Logical OR | `\|\|` | Short-circuit |
| Conditional | `condition ? a : b` | Only selected alternative evaluated |
| Assignment | `=`, `+=`, `-=`, `*=`, `/=`, etc. | Groups right to left |

Compound assignment includes conversion behavior that a plain assignment expression may not permit. For example, a byte can be incremented with `b += 1` even when `b = b + 1` needs a cast because the latter arithmetic promotes to int. Prefer readable separate statements over expressions with multiple increments or assignments.

## Control flow patterns

An if chain selects actions by Boolean conditions. Independent if statements permit multiple actions; else-if makes its branches exclusive. Range logic uses AND for an inside interval and OR for the complementary outside interval. Guard clauses report or reject invalid conditions before ordinary work.

```java
if (age < 0) {
    throw new IllegalArgumentException("Age must be nonnegative");
}
String group = age < 12 ? "child" : "standard";
boolean within = age >= 12 && age <= 64;
```

Arrow switch rules do not fall through. A switch expression returns a value and must be sufficiently exhaustive; a block arm uses yield. Ordinary switch selectors such as a nullable String still need a null policy. Java 21 has additional pattern-switch features, but this beginner book does not require them.

```java
int days = switch (kind) { // kind is a non-null String
    case "week" -> 7;
    case "fortnight" -> 14;
    default -> throw new IllegalArgumentException("Unknown interval");
};
```

Use while when continuing depends naturally on changing state; do-while when one execution is required; for when the counter lifecycle is useful in the header; enhanced-for when values are enough. Break exits the nearest loop, continue advances to its next iteration, and return exits the current method. A for-loop continue still executes its update. Always identify what changes and what can stop the repetition.

## Strings and arrays

String is immutable. `substring`, `strip`, and case conversion return results rather than changing the old text. `equals` compares content; `==` compares references. `indexOf` returns -1 for absence. Substring uses an inclusive start and exclusive end. Text indices and length are UTF-16 code-unit positions, so a char-based exercise is not automatically a complete Unicode text algorithm.

| API | Use | Pitfall |
| --- | --- | --- |
| `text.length()` | Code-unit count | Not last index |
| `text.charAt(i)` | Read one code unit | Requires `0 <= i < length()` |
| `text.substring(a, b)` | Extract a slice | End excluded; validate absence before slicing |
| `text.strip()` | Remove edge whitespace | Does not remove internal spaces |
| `text.equals(other)` | Content comparison | Calling through null fails |
| `text.split(regex)` | Regex-based splitting | A dot is a regex wildcard unless escaped |
| `String.join(delimiter, values)` | Join text values | Separator appears between elements |
| `StringBuilder.append` | Efficient incremental construction | Builder is mutable |

An array has a fixed length, mutable elements, and zero-based positions. A new primitive array has zero-like defaults; a new reference array has null entries. Clone and `Arrays.copyOf` make shallow array copies. A 2D array holds row references, and rows can differ in length. Compare array contents with `Arrays.equals` or `Arrays.deepEquals` as appropriate; an array's inherited equals does not perform element-wise comparison.

```java
int[] readings = {2, 3, 5};
int total = 0;
for (int value : readings) {
    total += value;
}
int[] independent = readings.clone();
```

The first matching index in a linear search is an appropriate result only if callers know -1 means absent. Never use an unchecked absent result as an index. A sorted-array binary search requires sorted data under the appropriate ordering; it is a supplement, not a replacement to paste over an unsorted linear search.

## Methods, scope, and pass-by-value

A method signature for overload purposes depends on its name and parameter types, not only its return type. Parameters receive copies of argument values. A copied primitive is independent; a copied reference can still reach the same mutable object. Reassigning the parameter does not replace the caller's variable. Scope determines which name declarations are visible; object lifetime is a different question.

Write small method contracts: accepted inputs, returned result, side effects, absence behavior, and possible exceptions. Pure calculations are easy to test because output depends on inputs rather than a hidden scanner or global state. Void means no returned value, not necessarily no side effects. Varargs is an array parameter with convenient invocation syntax; it must be last.

## OOP terminology and comparisons

| Term | Practical meaning |
| --- | --- |
| Class | Definition of fields, constructors, and behavior |
| Object | Particular instance with identity and state |
| Reference | Value identifying an object or null |
| Constructor | Initializes a new instance; has no return type |
| Encapsulation | Boundary preserving valid state and hiding representation |
| Invariant | Rule every valid observable state must satisfy |
| Inheritance | Subtype relationship, normally a substitutable is-a |
| Overriding | Subclass implementation of inherited instance behavior |
| Overloading | Same name with a distinct parameter list |
| Polymorphism | Use a shared type while actual instances supply behavior |
| Abstract class | Non-instantiable base with possible state and implementation |
| Interface | Capability contract that multiple classes can implement |
| Aggregation | Grouping independently meaningful shared objects |
| Composition | Conceptual ownership of an implementation part |

In Java 21, explicit constructor delegation with this(...) or super(...) goes first. Constructors are not inherited and not overridden. Overridden methods should carry @Override; interface implementations must satisfy required visibility. A class extends one direct superclass and can implement multiple interfaces. Static methods do not participate in instance-method dynamic dispatch.

Use final for a binding that cannot be reassigned; it does not recursively freeze an object. Private fields protect direct access but a getter that returns a mutable internal array can still leak representation. A defensive shallow copy protects the outer structure while sharing element references. Composition diagrams express intent; garbage collection follows reachability rather than diagram labels.

Object's default equals is reference equality. If you define value equality, implement the matching hashCode contract: equal objects must have equal hash codes. Unequal objects can share a hash. Do not use a default toString hash suffix as a unique identifier, or mutate a hash-map key's equality-relevant state while it remains stored.

## Exceptions and resource ownership

Throw reports a failure; throws declares responsibility passed to the caller; try/catch handles selected failures; finally supports cleanup; try-with-resources closes AutoCloseable resources in reverse order. Checked exceptions generally require handling/declaration, while RuntimeException and Error families are unchecked. Never equate unchecked with safe to ignore.

```java
try {
    int count = Integer.parseInt(line); // line is supplied text
    if (count < 0) {
        throw new IllegalArgumentException("Negative count");
    }
} catch (NumberFormatException error) {
    System.out.println("Enter a whole number");
}
```

Catch the most specific useful failures first. A broad superclass catch before a subclass catch can make the latter unreachable. Do not put a return in finally that hides a failure. With try-with-resources, a close failure may be recorded as a suppressed exception if another exception is already primary. Read cause and suppressed information when diagnosing resource failures.

## Collections and generics

| Structure | Relationship | Order | Common cost model |
| --- | --- | --- | --- |
| ArrayList | Indexed sequence with duplicates | List order | O(1) indexed access; O(n) search/middle shifts; amortized O(1) append |
| HashSet | Unique elements | Unspecified | Expected O(1) basic membership |
| LinkedHashSet | Unique elements | Defined encounter order | Expected O(1) basic membership with ordering overhead |
| HashMap | Key to value | Unspecified | Expected O(1) basic lookup/update with suitable hashing |
| LinkedHashMap | Key to value | Defined encounter order; configuration can affect it | Expected O(1) basic lookup/update |
| TreeSet / TreeMap | Sorted uniqueness / keyed association | Sorted comparison order | O(log n) basic membership/lookup |

The table states typical API/data-structure models, not a promise of exact runtime or memory ranking. Map is not itself a Collection subtype. Generics use reference types; wrappers allow primitive values in these APIs. Box<T>, List<String>, and Map<String,Integer> communicate distinct type roles. Avoid raw types and unchecked casts. `List<Child>` is not a subtype of `List<Parent>`; a bounded wildcard such as `List<? extends Parent>` can describe a producer when a more general API is needed. Wildcard API design is supplemental and not required by the beginner examples.

`get` can return null for an absent map key, and some maps also permit explicit null values. `containsKey` distinguishes those situations where necessary. `getOrDefault` returns the mapped value even if it is explicitly null. A frequency example that never stores null can use it safely with an integer default. `entrySet` is useful when you need keys and values together.

`List.of`, `Set.of`, and `Map.of` provide unmodifiable factories with null restrictions; Set/Map factories also reject duplicate elements/keys as applicable. Unmodifiable is not deep immutable. ArrayList's two remove overloads differ by position versus object value. Structural modification through the wrong path during iteration can fail even on one thread; use supported iterator/removeIf operations or a deliberate alternate traversal.

## File I/O and common environment failures

Path represents a filesystem path; Files performs operations. Relative paths use the process working directory. Construct paths with Path.of or resolve rather than assembling operating-system separators manually. Use explicit UTF-8 when text interchange matters. Character readers decode bytes, while binary streams preserve bytes; choosing a Reader does not make arbitrary binary data meaningful text.

```java
java.nio.file.Path path = java.nio.file.Path.of("scratch", "notes.txt");
java.nio.file.Files.createDirectories(path.getParent());
java.nio.file.Files.writeString(path, "Prisms\n", java.nio.charset.StandardCharsets.UTF_8);
String text = java.nio.file.Files.readString(path, java.nio.charset.StandardCharsets.UTF_8);
```

This fragment can overwrite the named scratch file. Choose explicit create/append/replace policy for real data. Read small files wholly only when their size is appropriate. BufferedReader reads line by line and returns null at EOF; a blank line returns empty text. Close Files.lines streams and other resource-backed streams. Permission, missing parent directory, and malformed encoding failures require different diagnoses; printing “file saved” in every catch is misleading.

## Date/time and concurrent work

Choose LocalDate for dates, LocalTime for wall-clock readings, LocalDateTime for unzoned local combinations, Instant for a timeline moment, and ZonedDateTime when local rules and zone resolution matter. Duration measures time-based amounts; Period measures calendar-based amounts. A local day crossing a daylight-saving transition may differ from twenty-four elapsed hours. Clock makes now an explicit dependency that can be fixed in tests.

Runnable defines work; Thread.start schedules a new execution path; direct run stays on the caller. Join waits for completion and gives visibility of completed actions. Interrupt is cooperative; code must respond to interruption or check status. Sleep is not proof that another operation completed. Synchronized protects a monitor boundary, while volatile alone does not make a compound increment atomic. Timer runs its tasks sequentially on one thread and needs cancellation; ScheduledExecutorService is an alternative for broader scheduling requirements.

## Supplemental: lambdas, method references, and streams

A functional interface has one abstract method in the relevant functional contract. A lambda supplies its implementation, such as `x -> x * 2` or `() -> work()`. Parameters can be inferred from the target type. Local variables captured by a lambda must be final or effectively final. `String::length` is a method reference suitable where a function from String to length is expected; it does not execute length at the point of declaration.

A collection stream describes a computation pipeline, not a resizable storage container or an I/O byte stream. Intermediate operations such as filter, map, and sorted are generally lazy until a terminal operation runs. A stream is intended for one pipeline consumption; create another stream for a second computation. Avoid interfering with its source or using hidden mutable state in lambdas.

### Example: StreamReport

**Complete runnable example:** [StreamReport.java](../examples/supplement/StreamReport.java)

```java
import java.util.List;
import java.util.Locale;

public class StreamReport {
    public static void main(String[] args) {
        List<String> titles = List.of("prisms", "echoes", "light");
        List<String> result = titles.stream()
                .filter(title -> title.length() > 5)
                .map(title -> title.toUpperCase(Locale.ROOT))
                .sorted()
                .toList();
        System.out.println(result);
        int letters = titles.stream().mapToInt(String::length).sum();
        System.out.println("Letters: " + letters);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/supplement/StreamReport.java
java -cp .java-build StreamReport
```

Expected standard output (not including terminal echoes of typed input):

```text
[ECHOES, PRISMS]
Letters: 17
```

In the complete example, filter keeps titles longer than five code units, map derives uppercase strings, sorted orders them, and toList collects them. The original list is unchanged. Stream.toList returns an unmodifiable list in Java 21; it does not promise deep immutability of arbitrary element objects. The second pipeline uses mapToInt and sum, avoiding wrapper arithmetic for the total. Explicit locale keeps case conversion reproducible.

Parallel streams are not automatically faster and introduce additional execution and side-effect concerns. Start with a clear loop when that is easier to read or debug. Streams are a useful way to state a transformation, not a requirement to replace every loop. Resource-backed streams such as Files.lines need closing even though a list's in-memory stream usually owns no external file resource. See the [Stream contract](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Stream.html).

## Supplemental: exact decimal arithmetic

Use BigDecimal when exact decimal representation and explicit rounding are part of the requirement. Construct from a decimal string such as `new BigDecimal("0.10")`; constructing directly from a double captures that double's binary approximation. Values are immutable, so retain the returned result of add/multiply/divide. Nonterminating decimal division needs a rounding policy or another suitable exact contract.

```java
java.math.BigDecimal price = new java.math.BigDecimal("12.50");
java.math.BigDecimal total = price.multiply(java.math.BigDecimal.valueOf(3));
java.math.BigDecimal third = total.divide(java.math.BigDecimal.valueOf(3), 2,
        java.math.RoundingMode.HALF_EVEN);
```

`equals` considers scale as well as value, so `1.0` and `1.00` differ by equals; `compareTo` can compare their numeric ordering as equal. Choose deliberately when using decimals as keys or asserting results. Arbitrary precision does not remove the need for a defined rounding model or validated inputs. The [BigDecimal API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/math/BigDecimal.html) documents those contracts.

## Supplemental: debugging and a small testing vocabulary

A useful debugging sequence is reproduce → minimize → inspect state → form one hypothesis → change one thing → rerun. Read the first relevant compiler error. For a runtime stack trace, locate the exception type, message, and the first relevant frame in your code. Set a breakpoint before the unexpected state transition; step over library code when its contract is already known. Compare actual state with a written prediction rather than changing unrelated lines.

A test has an arrangement of inputs/state, an action, and an assertion about an observable result. Good boundary cases include empty input, minimum/maximum accepted values, an absent search target, invalid data, and repeated operations. A property such as “rejected mutation preserves the old capacity” checks more than a printed error. Expected output should come from the requirement or an independent calculation, not be blindly copied from the program under test.

This project uses a dependency-free Java compilation/output harness so the course examples need no Java libraries beyond the JDK. JUnit is a standard test framework used in many Java projects. Its Jupiter programming model provides `@Test` methods and assertions such as assertEquals and assertThrows. Those require a configured test dependency and runner; they are not built into javac. Maven conventionally separates `src/main/java` from `src/test/java`, with test dependencies declared in pom.xml. No Maven project is needed just to run this book's standalone examples. Consult the [official JUnit guide](https://docs.junit.org/6.1.3/overview.html) when adding that next tool.

## Coding conventions and interview self-check

Use UpperCamelCase classes, lowerCamelCase methods/variables, and meaningful uppercase underscore names for constants. Prefer four-space indentation, braces, clear units in names, specific exception handling, and small operations with obvious responsibilities. Keep input/output at a clear boundary, validate before mutating, and document deliberate limits. Avoid swallowing failures or adding architecture the problem does not need.

Be ready to explain a concrete example for each of these: source versus bytecode; primitive versus reference; equality versus identity; array versus list; overloading versus overriding; interface versus abstract class; checked versus unchecked exceptions; aggregation versus composition; list/set/map; start versus run; and concurrency versus parallel execution. If you can predict, modify, and debug the relevant program, your answer will be more useful than a memorized definition.

<a id="practice-appendix"></a>
# Student practice appendix

Each chapter links to its worksheet, also available from the course index. This appendix preserves all 168 exercises for offline reading of the complete book.

- [01. Your first Java program](#chapter-01-exercises--your-first-java-program)
- [02. Values, types, and variables](#chapter-02-exercises--values-types-and-variables)
- [03. Console input and a story generator](#chapter-03-exercises--console-input-and-a-story-generator)
- [04. Arithmetic and shopping totals](#chapter-04-exercises--arithmetic-and-shopping-totals)
- [05. Decisions and random values](#chapter-05-exercises--decisions-and-random-values)
- [06. Math utilities, formatted output, and growth calculations](#chapter-06-exercises--math-utilities-formatted-output-and-growth-calculations)
- [07. Nested decisions and working with text](#chapter-07-exercises--nested-decisions-and-working-with-text)
- [08. Conversions and conditional expressions](#chapter-08-exercises--conversions-and-conditional-expressions)
- [09. Switches, calculators, and combined conditions](#chapter-09-exercises--switches-calculators-and-combined-conditions)
- [10. While loops and a guessing game](#chapter-10-exercises--while-loops-and-a-guessing-game)
- [11. Counted loops and nested repetition](#chapter-11-exercises--counted-loops-and-nested-repetition)
- [12. Methods, overloads, and scope](#chapter-12-exercises--methods-overloads-and-scope)
- [13. Building programs from smaller methods](#chapter-13-exercises--building-programs-from-smaller-methods)
- [14. Arrays, input, and linear search](#chapter-14-exercises--arrays-input-and-linear-search)
- [15. Varargs, two-dimensional arrays, and quizzes](#chapter-15-exercises--varargs-two-dimensional-arrays-and-quizzes)
- [16. Games that combine methods, arrays, and decisions](#chapter-16-exercises--games-that-combine-methods-arrays-and-decisions)
- [17. Classes, objects, and construction](#chapter-17-exercises--classes-objects-and-construction)
- [18. Object arrays and class-wide state](#chapter-18-exercises--object-arrays-and-class-wide-state)
- [19. Inheritance, super, overriding, and toString](#chapter-19-exercises--inheritance-super-overriding-and-tostring)
- [20. Abstract classes, interfaces, and polymorphism](#chapter-20-exercises--abstract-classes-interfaces-and-polymorphism)
- [21. Encapsulation and object relationships](#chapter-21-exercises--encapsulation-and-object-relationships)
- [22. Wrappers and resizable lists](#chapter-22-exercises--wrappers-and-resizable-lists)
- [23. Exceptions and text files](#chapter-23-exercises--exceptions-and-text-files)
- [24. File-backed games and desktop audio](#chapter-24-exercises--file-backed-games-and-desktop-audio)
- [25. Dates, anonymous classes, and scheduled tasks](#chapter-25-exercises--dates-anonymous-classes-and-scheduled-tasks)
- [26. Generic types, maps, and enums](#chapter-26-exercises--generic-types-maps-and-enums)
- [27. Threads and concurrent work](#chapter-27-exercises--threads-and-concurrent-work)
- [28. Final project: a small alarm clock](#chapter-28-exercises--final-project-a-small-alarm-clock)

---

<a id="worksheet-01"></a>
# Chapter 01 exercises — Your first Java program

[← Back to this chapter](#chapter-1--your-first-java-program) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-01"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-01-1"></a>
### 01.1 — Beginner: Two lines

Write a complete program that prints Hello and Java on separate lines.

<details>
<summary>Show a hint</summary>

**Hint:** Keep the class and main wrapper; use two println calls.

</details>

<a id="exercise-01-2"></a>
### 01.2 — Beginner: Same line

Print A and B on one line as AB, ending with one newline.

<details>
<summary>Show a hint</summary>

**Hint:** Compare print and println.

</details>

<a id="exercise-01-3"></a>
### 01.3 — Beginner: Comment

Add a comment to a program printing Ready. Predict whether the comment appears.

<details>
<summary>Show a hint</summary>

**Hint:** Comments describe source; they are not output statements.

</details>

[Review this chapter](#chapter-1--your-first-java-program)

<a id="intermediate-01"></a>
## After the basics: two intermediate tasks

<a id="exercise-01-4"></a>
### 01.4 — Intermediate: Escape

Print a quotation mark around the word Java and a backslash before home.

<details>
<summary>Show a hint</summary>

**Hint:** Look up the escape sequences for quote and backslash.

</details>

<a id="exercise-01-5"></a>
### 01.5 — Intermediate: Repair syntax

Diagnose this intended statement: System.out.println("Ready") . Repair it inside a full program.

<details>
<summary>Show a hint</summary>

**Hint:** Check the statement terminator.

</details>

[Review this chapter](#chapter-1--your-first-java-program)

<a id="challenge-01"></a>
## When ready: the challenge

<a id="exercise-01-6"></a>
### 01.6 — Challenge: Explain the pipeline

Print three labels in source-to-result order: source, bytecode, output. Explain which tool performs each transition.

<details>
<summary>Show a hint</summary>

**Hint:** Keep the compiler distinct from the JVM.

</details>

<a id="discussion-01"></a>
## Discuss after practice

- Before running: how many lines will these three println calls display, and in what order?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can independently save, compile and run a two-line program, and distinguish source, class files and output.

**[Return to this chapter →](#chapter-1--your-first-java-program)**

---

<a id="worksheet-02"></a>
# Chapter 02 exercises — Values, types, and variables

[← Back to this chapter](#chapter-2--values-types-and-variables) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-1) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-1) · [Challenge](#when-ready-the-challenge-1) · [Discussion and evidence](#discuss-after-practice-1)

<a id="work-02"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-02-1"></a>
### 02.1 — Beginner: Typed count

Declare an int count of four and print it.

<details>
<summary>Show a hint</summary>

**Hint:** A declaration contains a type, name, and initial value.

</details>

<a id="exercise-02-2"></a>
### 02.2 — Beginner: Boolean flag

Declare a boolean confirmed as false and print it.

<details>
<summary>Show a hint</summary>

**Hint:** Use a Boolean literal rather than a quoted word.

</details>

<a id="exercise-02-3"></a>
### 02.3 — Beginner: Character

Store room C as a char and print it.

<details>
<summary>Show a hint</summary>

**Hint:** Use single quotation marks.

</details>

[Review this chapter](#chapter-2--values-types-and-variables)

<a id="intermediate-02"></a>
## After the basics: two intermediate tasks

<a id="exercise-02-4"></a>
### 02.4 — Intermediate: Copy trace

Assign count 4 to earlier, change count to 9, and print both values. Predict first.

<details>
<summary>Show a hint</summary>

**Hint:** Primitive assignment copies the current value.

</details>

<a id="exercise-02-5"></a>
### 02.5 — Intermediate: Concatenation

Print Total: 5 by adding integers 2 and 3 within a message.

<details>
<summary>Show a hint</summary>

**Hint:** Parenthesize the arithmetic before concatenation.

</details>

[Review this chapter](#chapter-2--values-types-and-variables)

<a id="challenge-02"></a>
## When ready: the challenge

<a id="exercise-02-6"></a>
### 02.6 — Challenge: Conversion trace

Convert -3.9 to int and explain the result; also store 3000000000 as a long.

<details>
<summary>Show a hint</summary>

**Hint:** A narrowing cast truncates toward zero; a long literal may need a suffix.

</details>

<a id="discussion-02"></a>
## Discuss after practice

- When guests changes to 4, will copiedGuests change too?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can choose types for a count, duration, room letter and confirmation flag, and explain primitive value copying.

**[Return to this chapter →](#chapter-2--values-types-and-variables)**

---

<a id="worksheet-03"></a>
# Chapter 03 exercises — Console input and a story generator

[← Back to this chapter](#chapter-3--console-input-and-a-story-generator) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-2) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-2) · [Challenge](#when-ready-the-challenge-2) · [Discussion and evidence](#discuss-after-practice-2)

<a id="work-03"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-03-1"></a>
### 03.1 — Beginner: Full name

Read Mina Chen as one full line and print it unchanged.

<details>
<summary>Show a hint</summary>

**Hint:** Choose a line method, not a token method.

</details>

<a id="exercise-03-2"></a>
### 03.2 — Beginner: Two answers

Read a city line and an animal line; print city:animal.

<details>
<summary>Show a hint</summary>

**Hint:** Store each answer in a separate variable.

</details>

<a id="exercise-03-3"></a>
### 03.3 — Beginner: Age token

Read integer 19 and print 20. Assume a valid token.

<details>
<summary>Show a hint</summary>

**Hint:** Use nextInt, then arithmetic.

</details>

[Review this chapter](#chapter-3--console-input-and-a-story-generator)

<a id="intermediate-03"></a>
## After the basics: two intermediate tasks

<a id="exercise-03-4"></a>
### 03.4 — Intermediate: Token then line

Read age 19 on one line and Mina Chen on the next; preserve the full name.

<details>
<summary>Show a hint</summary>

**Hint:** Consume the remainder of the age line deliberately.

</details>

<a id="exercise-03-5"></a>
### 03.5 — Intermediate: Story order

Read noun robot and adjective tiny on separate lines; print tiny robot.

<details>
<summary>Show a hint</summary>

**Hint:** Reading order and output order can differ.

</details>

[Review this chapter](#chapter-3--console-input-and-a-story-generator)

<a id="challenge-03"></a>
## When ready: the challenge

<a id="exercise-03-6"></a>
### 03.6 — Challenge: Input contract

Using input 19 followed by Enter, demonstrate that nextLine immediately after nextInt returns an empty remainder; then explain a correction.

<details>
<summary>Show a hint</summary>

**Hint:** The integer token and its line ending are different pieces of input.

</details>

<a id="discussion-03"></a>
## Discuss after practice

- Immediately after nextInt, does nextLine read the name or the remainder of the previous line?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can read full lines and explain the different input consumed by token and line methods.

**[Return to this chapter →](#chapter-3--console-input-and-a-story-generator)**

---

<a id="worksheet-04"></a>
# Chapter 04 exercises — Arithmetic and shopping totals

[← Back to this chapter](#chapter-4--arithmetic-and-shopping-totals) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-3) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-3) · [Challenge](#when-ready-the-challenge-3) · [Discussion and evidence](#discuss-after-practice-3)

<a id="work-04"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-04-1"></a>
### 04.1 — Beginner: Product

Calculate the cost in cents of three items priced at 250 cents.

<details>
<summary>Show a hint</summary>

**Hint:** Multiply count by unit price.

</details>

<a id="exercise-04-2"></a>
### 04.2 — Beginner: Quotient

Find complete groups of four in 17 items.

<details>
<summary>Show a hint</summary>

**Hint:** Use integer division.

</details>

<a id="exercise-04-3"></a>
### 04.3 — Beginner: Remainder

Find leftovers after grouping 17 items in fours.

<details>
<summary>Show a hint</summary>

**Hint:** Use remainder.

</details>

[Review this chapter](#chapter-4--arithmetic-and-shopping-totals)

<a id="intermediate-04"></a>
## After the basics: two intermediate tasks

<a id="exercise-04-4"></a>
### 04.4 — Intermediate: Fraction

Calculate the floating-point result of seven divided by two.

<details>
<summary>Show a hint</summary>

**Hint:** Convert an operand before division.

</details>

<a id="exercise-04-5"></a>
### 04.5 — Intermediate: Precedence

Evaluate (2 + 3) * 4 and explain how it differs from 2 + 3 * 4.

<details>
<summary>Show a hint</summary>

**Hint:** Parentheses change grouping.

</details>

[Review this chapter](#chapter-4--arithmetic-and-shopping-totals)

<a id="challenge-04"></a>
## When ready: the challenge

<a id="exercise-04-6"></a>
### 04.6 — Challenge: Cart accounting

For 17 tickets at 250 cents, compute cost, complete groups of four, and leftovers. State the units of all results.

<details>
<summary>Show a hint</summary>

**Hint:** Reuse named quantities; do not mix money and item counts.

</details>

<a id="discussion-04"></a>
## Discuss after practice

- What different questions do 7 / 3, 7 % 3 and 7 / 3.0 answer?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can distinguish integer division, remainder and floating-point division while keeping units consistent.

**[Return to this chapter →](#chapter-4--arithmetic-and-shopping-totals)**

---

<a id="worksheet-05"></a>
# Chapter 05 exercises — Decisions and random values

[← Back to this chapter](#chapter-5--decisions-and-random-values) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-4) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-4) · [Challenge](#when-ready-the-challenge-4) · [Discussion and evidence](#discuss-after-practice-4)

<a id="work-05"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-05-1"></a>
### 05.1 — Beginner: Adult check

For age 18, print adult when age is at least 18, otherwise minor.

<details>
<summary>Show a hint</summary>

**Hint:** Boundary wording determines the comparison.

</details>

<a id="exercise-05-2"></a>
### 05.2 — Beginner: Negative check

For -1, print invalid; for zero or larger, print valid.

<details>
<summary>Show a hint</summary>

**Hint:** Reject the negative range explicitly.

</details>

<a id="exercise-05-3"></a>
### 05.3 — Beginner: Fixed draw

Generate a seeded Random(42) integer from one through six.

<details>
<summary>Show a hint</summary>

**Hint:** The upper bound is exclusive.

</details>

[Review this chapter](#chapter-5--decisions-and-random-values)

<a id="intermediate-05"></a>
## After the basics: two intermediate tasks

<a id="exercise-05-4"></a>
### 05.4 — Intermediate: Category boundary

Classify 11 and 12 as child if below 12, otherwise standard.

<details>
<summary>Show a hint</summary>

**Hint:** Check both sides of the threshold.

</details>

<a id="exercise-05-5"></a>
### 05.5 — Intermediate: Separate decisions

With student=true and member=true, start at 100 and independently subtract 10 and 5.

<details>
<summary>Show a hint</summary>

**Hint:** Independent discounts should not use an exclusive else-if chain.

</details>

[Review this chapter](#chapter-5--decisions-and-random-values)

<a id="challenge-05"></a>
## When ready: the challenge

<a id="exercise-05-6"></a>
### 05.6 — Challenge: Exhaustive categories

Implement category logic for negative, below 12, 12 through 64, and at least 65; check -1, 11, 12, 64, and 65.

<details>
<summary>Show a hint</summary>

**Hint:** Order rejection before ordinary categories.

</details>

<a id="discussion-05"></a>
## Discuss after practice

- If the else-if order changes, could a negative age be classified as a child?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can choose boundary checks and explain random ranges and fixed seeds.

**[Return to this chapter →](#chapter-5--decisions-and-random-values)**

---

<a id="worksheet-06"></a>
# Chapter 06 exercises — Math utilities, formatted output, and growth calculations

[← Back to this chapter](#chapter-6--math-utilities-formatted-output-and-growth-calculations) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-5) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-5) · [Challenge](#when-ready-the-challenge-5) · [Discussion and evidence](#discuss-after-practice-5)

<a id="work-06"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-06-1"></a>
### 06.1 — Beginner: Square root

Compute and print the square root of 81.

<details>
<summary>Show a hint</summary>

**Hint:** Math methods are static.

</details>

<a id="exercise-06-2"></a>
### 06.2 — Beginner: Precision

Format 2.5 with exactly two decimal places and a newline, using Locale.ROOT.

<details>
<summary>Show a hint</summary>

**Hint:** A precision specifier affects display.

</details>

<a id="exercise-06-3"></a>
### 06.3 — Beginner: Rounding

Compare floor and ceil for -1.2.

<details>
<summary>Show a hint</summary>

**Hint:** Think about the adjacent integers on the number line.

</details>

[Review this chapter](#chapter-6--math-utilities-formatted-output-and-growth-calculations)

<a id="intermediate-06"></a>
## After the basics: two intermediate tasks

<a id="exercise-06-4"></a>
### 06.4 — Intermediate: Annual growth

Calculate 1000 growing at 5 percent annually for two years and format two decimals.

<details>
<summary>Show a hint</summary>

**Hint:** Convert percentage to fractional rate.

</details>

<a id="exercise-06-5"></a>
### 06.5 — Intermediate: Reject period

Write a guard that rejects a compounding count of zero without calculating the formula.

<details>
<summary>Show a hint</summary>

**Hint:** Validate the denominator first.

</details>

[Review this chapter](#chapter-6--math-utilities-formatted-output-and-growth-calculations)

<a id="challenge-06"></a>
## When ready: the challenge

<a id="exercise-06-6"></a>
### 06.6 — Challenge: Zero-rate property

Calculate growth at zero rate for principal 1200 and five years, and check that the result equals the principal.

<details>
<summary>Show a hint</summary>

**Hint:** A base of one raised to a finite power remains one.

</details>

<a id="discussion-06"></a>
## Discuss after practice

- If the input 5 means five percent, what value should r have in the formula?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can map a formula to code and distinguish displayed precision from numerical representation.

**[Return to this chapter →](#chapter-6--math-utilities-formatted-output-and-growth-calculations)**

---

<a id="worksheet-07"></a>
# Chapter 07 exercises — Nested decisions and working with text

[← Back to this chapter](#chapter-7--nested-decisions-and-working-with-text) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-6) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-6) · [Challenge](#when-ready-the-challenge-6) · [Discussion and evidence](#discuss-after-practice-6)

<a id="work-07"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-07-1"></a>
### 07.1 — Beginner: Length

Print the length of Prisms.

<details>
<summary>Show a hint</summary>

**Hint:** String length is a method.

</details>

<a id="exercise-07-2"></a>
### 07.2 — Beginner: Slice

Extract Pri from Prisms using substring.

<details>
<summary>Show a hint</summary>

**Hint:** The end bound is excluded.

</details>

<a id="exercise-07-3"></a>
### 07.3 — Beginner: Equality

Compare two separately constructed strings containing quit by content.

<details>
<summary>Show a hint</summary>

**Hint:** Do not rely on reference identity.

</details>

[Review this chapter](#chapter-7--nested-decisions-and-working-with-text)

<a id="intermediate-07"></a>
## After the basics: two intermediate tasks

<a id="exercise-07-4"></a>
### 07.4 — Intermediate: Delimiter absence

Search the label Mina for @ and report missing without slicing at an invalid index.

<details>
<summary>Show a hint</summary>

**Hint:** indexOf returns a sentinel for absence.

</details>

<a id="exercise-07-5"></a>
### 07.5 — Intermediate: Normalize

Strip and lowercase the command padded with spaces: LIST. Use Locale.ROOT.

<details>
<summary>Show a hint</summary>

**Hint:** Store the returned normalized string.

</details>

[Review this chapter](#chapter-7--nested-decisions-and-working-with-text)

<a id="challenge-07"></a>
## When ready: the challenge

<a id="exercise-07-6"></a>
### 07.6 — Challenge: Safe split

Split name@place only if exactly one @ exists and both pieces are nonempty; reject a@@b.

<details>
<summary>Show a hint</summary>

**Hint:** Compare first and last delimiter positions as well as boundaries.

</details>

<a id="discussion-07"></a>
## Discuss after practice

- What does indexOf return when @ is absent? Can that result safely be used for slicing?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can check for a delimiter before slicing and use content equality correctly.

**[Return to this chapter →](#chapter-7--nested-decisions-and-working-with-text)**

---

<a id="worksheet-08"></a>
# Chapter 08 exercises — Conversions and conditional expressions

[← Back to this chapter](#chapter-8--conversions-and-conditional-expressions) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-7) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-7) · [Challenge](#when-ready-the-challenge-7) · [Discussion and evidence](#discuss-after-practice-7)

<a id="work-08"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-08-1"></a>
### 08.1 — Beginner: Celsius

Convert zero Celsius to Fahrenheit.

<details>
<summary>Show a hint</summary>

**Hint:** Include the offset.

</details>

<a id="exercise-08-2"></a>
### 08.2 — Beginner: Fahrenheit

Convert 212 Fahrenheit to Celsius.

<details>
<summary>Show a hint</summary>

**Hint:** Subtract before scaling and avoid integer division.

</details>

<a id="exercise-08-3"></a>
### 08.3 — Beginner: Miles

Convert one mile to kilometres using 1.609344.

<details>
<summary>Show a hint</summary>

**Hint:** Name the direction.

</details>

[Review this chapter](#chapter-8--conversions-and-conditional-expressions)

<a id="intermediate-08"></a>
## After the basics: two intermediate tasks

<a id="exercise-08-4"></a>
### 08.4 — Intermediate: Ternary label

Choose warm for 20 or above, otherwise cool; check 19 and 20.

<details>
<summary>Show a hint</summary>

**Hint:** The operator produces a selected value.

</details>

<a id="exercise-08-5"></a>
### 08.5 — Intermediate: Round trip

Convert 80 kilograms to pounds and back; verify a difference below 1e-9.

<details>
<summary>Show a hint</summary>

**Hint:** Use one factor and its inverse before display rounding.

</details>

[Review this chapter](#chapter-8--conversions-and-conditional-expressions)

<a id="challenge-08"></a>
## When ready: the challenge

<a id="exercise-08-6"></a>
### 08.6 — Challenge: Guard direction

Write a km/mi converter that rejects unknown modes and non-finite values; verify one accepted and two rejected cases.

<details>
<summary>Show a hint</summary>

**Hint:** Validate the mode and value before selecting a formula.

</details>

<a id="discussion-08"></a>
## Discuss after practice

- How does removing the parentheses from (f - 32) * 5.0 / 9.0 change its meaning?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can explain direction, offsets and unit labels, and distinguish expressions from statements.

**[Return to this chapter →](#chapter-8--conversions-and-conditional-expressions)**

---

<a id="worksheet-09"></a>
# Chapter 09 exercises — Switches, calculators, and combined conditions

[← Back to this chapter](#chapter-9--switches-calculators-and-combined-conditions) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-8) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-8) · [Challenge](#when-ready-the-challenge-8) · [Discussion and evidence](#discuss-after-practice-8)

<a id="work-09"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-09-1"></a>
### 09.1 — Beginner: Arrow choice

Use an arrow switch to map command help to Help, with Unknown as the default.

<details>
<summary>Show a hint</summary>

**Hint:** Each arrow rule handles one choice.

</details>

<a id="exercise-09-2"></a>
### 09.2 — Beginner: AND range

Check that 15 lies in the inclusive range 10..20.

<details>
<summary>Show a hint</summary>

**Hint:** Both bounds must hold.

</details>

<a id="exercise-09-3"></a>
### 09.3 — Beginner: Outside range

Check that 25 is outside 10..20.

<details>
<summary>Show a hint</summary>

**Hint:** Either outside boundary is enough.

</details>

[Review this chapter](#chapter-9--switches-calculators-and-combined-conditions)

<a id="intermediate-09"></a>
## After the basics: two intermediate tasks

<a id="exercise-09-4"></a>
### 09.4 — Intermediate: Division guard

Reject division by zero while allowing addition of zero.

<details>
<summary>Show a hint</summary>

**Hint:** Combine operator equality with the divisor test.

</details>

<a id="exercise-09-5"></a>
### 09.5 — Intermediate: Short circuit

Safely test whether a possibly null string is nonblank; check null and ok.

<details>
<summary>Show a hint</summary>

**Hint:** Put the null guard first.

</details>

[Review this chapter](#chapter-9--switches-calculators-and-combined-conditions)

<a id="challenge-09"></a>
## When ready: the challenge

<a id="exercise-09-6"></a>
### 09.6 — Challenge: Complete calculator

Write an integer calculator program for +, -, *, and /, rejecting unknown operations and zero division. Check every operation. Assume small values that cannot overflow.

<details>
<summary>Show a hint</summary>

**Hint:** Use a switch and explicit preconditions; integer division is intentional.

</details>

<a id="discussion-09"></a>
## Discuss after practice

- When right is zero, should every operation be rejected or only division?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can cover every operation and express interval and division guards correctly.

**[Return to this chapter →](#chapter-9--switches-calculators-and-combined-conditions)**

---

<a id="worksheet-10"></a>
# Chapter 10 exercises — While loops and a guessing game

[← Back to this chapter](#chapter-10--while-loops-and-a-guessing-game) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-9) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-9) · [Challenge](#when-ready-the-challenge-9) · [Discussion and evidence](#discuss-after-practice-9)

<a id="work-10"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-10-1"></a>
### 10.1 — Beginner: Count up

Use while to produce 1, 2, 3.

<details>
<summary>Show a hint</summary>

**Hint:** Initialize, test, update.

</details>

<a id="exercise-10-2"></a>
### 10.2 — Beginner: Count down

Use while to produce 3, 2, 1.

<details>
<summary>Show a hint</summary>

**Hint:** Make progress toward a false condition.

</details>

<a id="exercise-10-3"></a>
### 10.3 — Beginner: One do-while

Demonstrate one body execution even with an initially false continuation condition.

<details>
<summary>Show a hint</summary>

**Hint:** The test comes after the body.

</details>

[Review this chapter](#chapter-10--while-loops-and-a-guessing-game)

<a id="intermediate-10"></a>
## After the basics: two intermediate tasks

<a id="exercise-10-4"></a>
### 10.4 — Intermediate: Skip invalid

Process guesses 0, 5, 1, accepting only 1..10; count valid entries.

<details>
<summary>Show a hint</summary>

**Hint:** Validate before incrementing.

</details>

<a id="exercise-10-5"></a>
### 10.5 — Intermediate: Sentinel sum

Read integers 3, 4, -1 and stop at sentinel -1, excluding it from the sum.

<details>
<summary>Show a hint</summary>

**Hint:** The sentinel controls termination, not data.

</details>

[Review this chapter](#chapter-10--while-loops-and-a-guessing-game)

<a id="challenge-10"></a>
## When ready: the challenge

<a id="exercise-10-6"></a>
### 10.6 — Challenge: Bounded guessing

For secret 4 and at most three valid guesses, process 0, 2, 4. Reject out-of-range input and report two valid attempts and success.

<details>
<summary>Show a hint</summary>

**Hint:** Track attempt count separately from the success flag.

</details>

<a id="discussion-10"></a>
## Discuss after practice

- Should rejecting zero increase attempts? When is the next loop condition checked?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can explain progress and the distinct success, attempt-limit and EOF exits.

**[Return to this chapter →](#chapter-10--while-loops-and-a-guessing-game)**

---

<a id="worksheet-11"></a>
# Chapter 11 exercises — Counted loops and nested repetition

[← Back to this chapter](#chapter-11--counted-loops-and-nested-repetition) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-10) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-10) · [Challenge](#when-ready-the-challenge-10) · [Discussion and evidence](#discuss-after-practice-10)

<a id="work-11"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-11-1"></a>
### 11.1 — Beginner: Three seats

Use for to print seats 1 through 3.

<details>
<summary>Show a hint</summary>

**Hint:** Choose an inclusive human label bound.

</details>

<a id="exercise-11-2"></a>
### 11.2 — Beginner: Even values

Produce 2, 4, 6 with a counted loop.

<details>
<summary>Show a hint</summary>

**Hint:** An update can add two.

</details>

<a id="exercise-11-3"></a>
### 11.3 — Beginner: Skip one

Produce 1, 3 by skipping 2 with continue.

<details>
<summary>Show a hint</summary>

**Hint:** In a for loop, update still occurs.

</details>

[Review this chapter](#chapter-11--counted-loops-and-nested-repetition)

<a id="intermediate-11"></a>
## After the basics: two intermediate tasks

<a id="exercise-11-4"></a>
### 11.4 — Intermediate: Break early

Loop toward 10 but stop before printing 4.

<details>
<summary>Show a hint</summary>

**Hint:** Check the stop condition before output.

</details>

<a id="exercise-11-5"></a>
### 11.5 — Intermediate: Rectangle

Create two rows of three # characters.

<details>
<summary>Show a hint</summary>

**Hint:** The outer loop chooses rows.

</details>

[Review this chapter](#chapter-11--counted-loops-and-nested-repetition)

<a id="challenge-11"></a>
## When ready: the challenge

<a id="exercise-11-6"></a>
### 11.6 — Challenge: Triangular pattern

Create rows *, **, and *** using nested loops, without hard-coding complete row strings.

<details>
<summary>Show a hint</summary>

**Hint:** Let the row number set the inner bound.

</details>

<a id="discussion-11"></a>
## Discuss after practice

- Does an inner continue skip one seat or the whole outer row?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can set correct bounds and newline placement and identify the loop affected by a jump.

**[Return to this chapter →](#chapter-11--counted-loops-and-nested-repetition)**

---

<a id="worksheet-12"></a>
# Chapter 12 exercises — Methods, overloads, and scope

[← Back to this chapter](#chapter-12--methods-overloads-and-scope) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-11) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-11) · [Challenge](#when-ready-the-challenge-11) · [Discussion and evidence](#discuss-after-practice-11)

<a id="work-12"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-12-1"></a>
### 12.1 — Beginner: Double value

Write int twice(int x) returning x * 2 and check three maps to six.

<details>
<summary>Show a hint</summary>

**Hint:** Return the computed value.

</details>

<a id="exercise-12-2"></a>
### 12.2 — Beginner: Void operation

Write a void method that appends one mark to a supplied StringBuilder.

<details>
<summary>Show a hint</summary>

**Hint:** Void means no result value, not no effect.

</details>

<a id="exercise-12-3"></a>
### 12.3 — Beginner: Rectangle helper

Write perimeter(width,height) and check 3,4 gives 14.

<details>
<summary>Show a hint</summary>

**Hint:** Keep console input outside the helper.

</details>

[Review this chapter](#chapter-12--methods-overloads-and-scope)

<a id="intermediate-12"></a>
## After the basics: two intermediate tasks

<a id="exercise-12-4"></a>
### 12.4 — Intermediate: Overload

Overload a label method for int and String and demonstrate both.

<details>
<summary>Show a hint</summary>

**Hint:** Parameter types distinguish signatures.

</details>

<a id="exercise-12-5"></a>
### 12.5 — Intermediate: Primitive passing

Write a method that assigns 9 to an int parameter; prove the caller retains 3.

<details>
<summary>Show a hint</summary>

**Hint:** The parameter is a local copy.

</details>

[Review this chapter](#chapter-12--methods-overloads-and-scope)

<a id="challenge-12"></a>
## When ready: the challenge

<a id="exercise-12-6"></a>
### 12.6 — Challenge: Reference passing

Mutate an array element to 9, then reassign the parameter to a new array; prove the caller sees the mutation but retains its original array.

<details>
<summary>Show a hint</summary>

**Hint:** Separate object mutation from local reference assignment.

</details>

<a id="discussion-12"></a>
## Discuss after practice

- Does assigning a new parameter value affect the caller in the same way as mutating an array element?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can explain parameters, returns, overloading, scope and Java pass-by-value.

**[Return to this chapter →](#chapter-12--methods-overloads-and-scope)**

---

<a id="worksheet-13"></a>
# Chapter 13 exercises — Building programs from smaller methods

[← Back to this chapter](#chapter-13--building-programs-from-smaller-methods) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-12) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-12) · [Challenge](#when-ready-the-challenge-12) · [Discussion and evidence](#discuss-after-practice-12)

<a id="work-13"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-13-1"></a>
### 13.1 — Beginner: Deposit

Write a pure deposit helper and check 100 plus 25 gives 125.

<details>
<summary>Show a hint</summary>

**Hint:** Return the new balance.

</details>

<a id="exercise-13-2"></a>
### 13.2 — Beginner: Withdraw

Write a pure withdrawal helper for already validated inputs and check 100 minus 40.

<details>
<summary>Show a hint</summary>

**Hint:** Keep the precondition explicit.

</details>

<a id="exercise-13-3"></a>
### 13.3 — Beginner: Die bounds

Roll twenty seeded six-sided dice and check every result is in 1..6.

<details>
<summary>Show a hint</summary>

**Hint:** Bounds are more general than one sample sequence.

</details>

[Review this chapter](#chapter-13--building-programs-from-smaller-methods)

<a id="intermediate-13"></a>
## After the basics: two intermediate tasks

<a id="exercise-13-4"></a>
### 13.4 — Intermediate: Preserve balance

Implement an operation that rejects withdrawal of 101 from 100 and preserves 100.

<details>
<summary>Show a hint</summary>

**Hint:** Check before subtracting.

</details>

<a id="exercise-13-5"></a>
### 13.5 — Intermediate: Overflow guard

Reject adding Integer.MAX_VALUE to balance 100 without overflowing.

<details>
<summary>Show a hint</summary>

**Hint:** Compare against max minus current balance.

</details>

[Review this chapter](#chapter-13--building-programs-from-smaller-methods)

<a id="challenge-13"></a>
## When ready: the challenge

<a id="exercise-13-6"></a>
### 13.6 — Challenge: Command sequence

Process deposit 25, withdraw 40, and invalid withdraw 999 from balance 100; verify final balance 85 and two accepted operations.

<details>
<summary>Show a hint</summary>

**Hint:** Validate each transition and count only accepted changes.

</details>

<a id="discussion-13"></a>
## Discuss after practice

- Should a rejected withdrawal of 999 change the balance?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student validates before mutation and separates coordination, calculation and display.

**[Return to this chapter →](#chapter-13--building-programs-from-smaller-methods)**

---

<a id="worksheet-14"></a>
# Chapter 14 exercises — Arrays, input, and linear search

[← Back to this chapter](#chapter-14--arrays-input-and-linear-search) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-13) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-13) · [Challenge](#when-ready-the-challenge-13) · [Discussion and evidence](#discuss-after-practice-13)

<a id="work-14"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-14-1"></a>
### 14.1 — Beginner: Array total

Sum int array {2,3,5}.

<details>
<summary>Show a hint</summary>

**Hint:** Traverse every valid position.

</details>

<a id="exercise-14-2"></a>
### 14.2 — Beginner: First element

Read the first element of {7,8}, guarding an empty array separately.

<details>
<summary>Show a hint</summary>

**Hint:** Length zero has no index zero.

</details>

<a id="exercise-14-3"></a>
### 14.3 — Beginner: Copy behavior

Assign one int-array reference to another and demonstrate a shared element change.

<details>
<summary>Show a hint</summary>

**Hint:** Reference assignment does not copy elements.

</details>

[Review this chapter](#chapter-14--arrays-input-and-linear-search)

<a id="intermediate-14"></a>
## After the basics: two intermediate tasks

<a id="exercise-14-4"></a>
### 14.4 — Intermediate: Find first

Return the first index of target 3 in {3,1,3}.

<details>
<summary>Show a hint</summary>

**Hint:** Return as soon as a match is found.

</details>

<a id="exercise-14-5"></a>
### 14.5 — Intermediate: Absent empty

Return -1 for a search of an empty array and an absent target.

<details>
<summary>Show a hint</summary>

**Hint:** Place the absence return after traversal.

</details>

[Review this chapter](#chapter-14--arrays-input-and-linear-search)

<a id="challenge-14"></a>
## When ready: the challenge

<a id="exercise-14-6"></a>
### 14.6 — Challenge: Find last

Return the final index of 3 in {3,1,3}, and -1 when absent.

<details>
<summary>Show a hint</summary>

**Hint:** Record a match but continue searching.

</details>

<a id="discussion-14"></a>
## Discuss after practice

- How many search-body executions occur for an empty array? May an absent result be used directly as an index?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can fill an array, handle empty and absent cases, and distinguish position from identity.

**[Return to this chapter →](#chapter-14--arrays-input-and-linear-search)**

---

<a id="worksheet-15"></a>
# Chapter 15 exercises — Varargs, two-dimensional arrays, and quizzes

[← Back to this chapter](#chapter-15--varargs-two-dimensional-arrays-and-quizzes) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-14) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-14) · [Challenge](#when-ready-the-challenge-14) · [Discussion and evidence](#discuss-after-practice-14)

<a id="work-15"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-15-1"></a>
### 15.1 — Beginner: Empty varargs

Write a total varargs method and check the empty call returns zero.

<details>
<summary>Show a hint</summary>

**Hint:** Use an additive accumulator.

</details>

<a id="exercise-15-2"></a>
### 15.2 — Beginner: Three scores

Use that method to total 1,0,1.

<details>
<summary>Show a hint</summary>

**Hint:** Varargs is an array inside the method.

</details>

<a id="exercise-15-3"></a>
### 15.3 — Beginner: Grid access

Read the value at row 1, column 0 of {{1,2},{3}}.

<details>
<summary>Show a hint</summary>

**Hint:** Choose the row before the element.

</details>

[Review this chapter](#chapter-15--varargs-two-dimensional-arrays-and-quizzes)

<a id="intermediate-15"></a>
## After the basics: two intermediate tasks

<a id="exercise-15-4"></a>
### 15.4 — Intermediate: Ragged sum

Sum every entry of {{1,2},{3}} without assuming equal row lengths.

<details>
<summary>Show a hint</summary>

**Hint:** Use each row independently.

</details>

<a id="exercise-15-5"></a>
### 15.5 — Intermediate: Quiz grade

Compare guesses {1,1} to answers {1,2} and return one correct answer.

<details>
<summary>Show a hint</summary>

**Hint:** Keep the arrays aligned and equal-length.

</details>

[Review this chapter](#chapter-15--varargs-two-dimensional-arrays-and-quizzes)

<a id="challenge-15"></a>
## When ready: the challenge

<a id="exercise-15-6"></a>
### 15.6 — Challenge: Safe percentage

Return zero percent for an empty quiz by explicit policy, otherwise calculate a double percentage; check 1 of 2 is 50.

<details>
<summary>Show a hint</summary>

**Hint:** Guard the denominator and avoid integer division.

</details>

<a id="discussion-15"></a>
## Discuss after practice

- Displayed choices start at one while indices start at zero. Where should that conversion happen?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can use varargs, traverse each row by its own length and preserve quiz-data consistency.

**[Return to this chapter →](#chapter-15--varargs-two-dimensional-arrays-and-quizzes)**

---

<a id="worksheet-16"></a>
# Chapter 16 exercises — Games that combine methods, arrays, and decisions

[← Back to this chapter](#chapter-16--games-that-combine-methods-arrays-and-decisions) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-15) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-15) · [Challenge](#when-ready-the-challenge-15) · [Discussion and evidence](#discuss-after-practice-15)

<a id="work-16"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-16-1"></a>
### 16.1 — Beginner: Draw rule

Write an outcome helper returning draw for rock versus rock.

<details>
<summary>Show a hint</summary>

**Hint:** Equality precedes win/loss rules.

</details>

<a id="exercise-16-2"></a>
### 16.2 — Beginner: Winning rule

Return win for rock versus scissors.

<details>
<summary>Show a hint</summary>

**Hint:** Enumerate all three winning pairs.

</details>

<a id="exercise-16-3"></a>
### 16.3 — Beginner: Triple payout

For a bet of 2 and three equal symbols, return gross payout 10.

<details>
<summary>Show a hint</summary>

**Hint:** Check the strongest match first.

</details>

[Review this chapter](#chapter-16--games-that-combine-methods-arrays-and-decisions)

<a id="intermediate-16"></a>
## After the basics: two intermediate tasks

<a id="exercise-16-4"></a>
### 16.4 — Intermediate: Nonadjacent pair

Return gross payout 4 for {sun,moon,sun} at bet 2.

<details>
<summary>Show a hint</summary>

**Hint:** Include positions zero and two.

</details>

<a id="exercise-16-5"></a>
### 16.5 — Intermediate: Balance transition

From balance 20, stake 5 with gross payout 10 and verify the new balance is 25.

<details>
<summary>Show a hint</summary>

**Hint:** Subtract stake before adding payout.

</details>

[Review this chapter](#chapter-16--games-that-combine-methods-arrays-and-decisions)

<a id="challenge-16"></a>
## When ready: the challenge

<a id="exercise-16-6"></a>
### 16.6 — Challenge: All game pairings

Check all nine rock-paper-scissors pairings, expecting three wins, three losses, and three draws.

<details>
<summary>Show a hint</summary>

**Hint:** Use a complete rule table, not lucky random runs.

</details>

<a id="discussion-16"></a>
## Discuss after practice

- With balance 20, stake 5 and gross payout 10, what is the new balance? Why not simply add ten?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student separates generation from evaluation and explains gross payout, net change and balance updates.

**[Return to this chapter →](#chapter-16--games-that-combine-methods-arrays-and-decisions)**

---

<a id="worksheet-17"></a>
# Chapter 17 exercises — Classes, objects, and construction

[← Back to this chapter](#chapter-17--classes-objects-and-construction) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-16) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-16) · [Challenge](#when-ready-the-challenge-16) · [Discussion and evidence](#discuss-after-practice-16)

<a id="work-17"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-17-1"></a>
### 17.1 — Beginner: Construct object

Create a counter object with initial value zero.

<details>
<summary>Show a hint</summary>

**Hint:** A field belongs to an instance.

</details>

<a id="exercise-17-2"></a>
### 17.2 — Beginner: Constructor input

Construct a labelled object with title Light and retrieve that title.

<details>
<summary>Show a hint</summary>

**Hint:** Use this to distinguish a field and parameter.

</details>

<a id="exercise-17-3"></a>
### 17.3 — Beginner: Method mutation

Call an increment method and verify one.

<details>
<summary>Show a hint</summary>

**Hint:** Update the current instance field.

</details>

[Review this chapter](#chapter-17--classes-objects-and-construction)

<a id="intermediate-17"></a>
## After the basics: two intermediate tasks

<a id="exercise-17-4"></a>
### 17.4 — Intermediate: Independent objects

Increment one of two counter objects and verify the other remains zero.

<details>
<summary>Show a hint</summary>

**Hint:** Use two new expressions.

</details>

<a id="exercise-17-5"></a>
### 17.5 — Intermediate: Alias

Copy a counter reference, increment through the alias, and verify the original reference sees the change.

<details>
<summary>Show a hint</summary>

**Hint:** Both names can reach one object.

</details>

[Review this chapter](#chapter-17--classes-objects-and-construction)

<a id="challenge-17"></a>
## When ready: the challenge

<a id="exercise-17-6"></a>
### 17.6 — Challenge: Constructor delegation

Provide no-argument and int constructors sharing initialization; check default zero and explicit five.

<details>
<summary>Show a hint</summary>

**Hint:** Delegate with this(...) as the first statement in Java 21.

</details>

<a id="discussion-17"></a>
## Discuss after practice

- After alias refers to first, how many objects change when alias.admit is called?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student distinguishes class, object, reference and alias, and explains constructor initialization.

**[Return to this chapter →](#chapter-17--classes-objects-and-construction)**

---

<a id="worksheet-18"></a>
# Chapter 18 exercises — Object arrays and class-wide state

[← Back to this chapter](#chapter-18--object-arrays-and-class-wide-state) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-17) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-17) · [Challenge](#when-ready-the-challenge-17) · [Discussion and evidence](#discuss-after-practice-17)

<a id="work-18"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-18-1"></a>
### 18.1 — Beginner: Null slots

Create a three-slot object array and verify all slots initially null.

<details>
<summary>Show a hint</summary>

**Hint:** Array creation does not call element constructors.

</details>

<a id="exercise-18-2"></a>
### 18.2 — Beginner: Populate slot

Create one object and place it at index one; count non-null slots.

<details>
<summary>Show a hint</summary>

**Hint:** Initialize an element explicitly.

</details>

<a id="exercise-18-3"></a>
### 18.3 — Beginner: Static count

Count two constructor calls using a static field.

<details>
<summary>Show a hint</summary>

**Hint:** Increment in the constructor.

</details>

[Review this chapter](#chapter-18--object-arrays-and-class-wide-state)

<a id="intermediate-18"></a>
## After the basics: two intermediate tasks

<a id="exercise-18-4"></a>
### 18.4 — Intermediate: Instance state

Give two objects separate visit fields and update only one.

<details>
<summary>Show a hint</summary>

**Hint:** Static and instance fields have different owners.

</details>

<a id="exercise-18-5"></a>
### 18.5 — Intermediate: Duplicate reference

Put the same object in two array positions and show a mutation visible through both.

<details>
<summary>Show a hint</summary>

**Hint:** Positions need not identify distinct objects.

</details>

[Review this chapter](#chapter-18--object-arrays-and-class-wide-state)

<a id="challenge-18"></a>
## When ready: the challenge

<a id="exercise-18-6"></a>
### 18.6 — Challenge: Slot replacement

Replace each null element using an indexed loop; explain why reassigning an enhanced-for local would fail.

<details>
<summary>Show a hint</summary>

**Hint:** Assign to array[index], not only to the iteration variable.

</details>

<a id="discussion-18"></a>
## Discuss after practice

- Does new Badge[3] already call the Badge constructor three times?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student distinguishes capacity from existing objects and explains static versus instance ownership.

**[Return to this chapter →](#chapter-18--object-arrays-and-class-wide-state)**

---

<a id="worksheet-19"></a>
# Chapter 19 exercises — Inheritance, super, overriding, and toString

[← Back to this chapter](#chapter-19--inheritance-super-overriding-and-tostring) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-18) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-18) · [Challenge](#when-ready-the-challenge-18) · [Discussion and evidence](#discuss-after-practice-18)

<a id="work-19"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-19-1"></a>
### 19.1 — Beginner: Subclass

Create a child extending a base with a method returning base; inherit and call that method.

<details>
<summary>Show a hint</summary>

**Hint:** Inheritance can reuse accessible behavior.

</details>

<a id="exercise-19-2"></a>
### 19.2 — Beginner: Super constructor

Pass a label from a child constructor to a base constructor.

<details>
<summary>Show a hint</summary>

**Hint:** Use super(...) first.

</details>

<a id="exercise-19-3"></a>
### 19.3 — Beginner: Override

Override a message method to return child, using @Override.

<details>
<summary>Show a hint</summary>

**Hint:** Keep the inherited signature.

</details>

[Review this chapter](#chapter-19--inheritance-super-overriding-and-tostring)

<a id="intermediate-19"></a>
## After the basics: two intermediate tasks

<a id="exercise-19-4"></a>
### 19.4 — Intermediate: Parent behavior

Prefix a parent method result with screen: using super.

<details>
<summary>Show a hint</summary>

**Hint:** Do not recursively call the override itself.

</details>

<a id="exercise-19-5"></a>
### 19.5 — Intermediate: Description

Override toString to return Note[hello].

<details>
<summary>Show a hint</summary>

**Hint:** Return text; do not print from toString.

</details>

[Review this chapter](#chapter-19--inheritance-super-overriding-and-tostring)

<a id="challenge-19"></a>
## When ready: the challenge

<a id="exercise-19-6"></a>
### 19.6 — Challenge: Dispatch contrast

Call an overridden method through a base reference and contrast it with an overload selected by a declared argument type.

<details>
<summary>Show a hint</summary>

**Hint:** Runtime object selection and compile-time overload selection are separate.

</details>

<a id="discussion-19"></a>
## Discuss after practice

- Why can render execute subclass behavior when the variable is declared as Notification?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student explains is-a, parent construction and dynamic overriding without treating a hash as a unique ID.

**[Return to this chapter →](#chapter-19--inheritance-super-overriding-and-tostring)**

---

<a id="worksheet-20"></a>
# Chapter 20 exercises — Abstract classes, interfaces, and polymorphism

[← Back to this chapter](#chapter-20--abstract-classes-interfaces-and-polymorphism) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-19) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-19) · [Challenge](#when-ready-the-challenge-19) · [Discussion and evidence](#discuss-after-practice-19)

<a id="work-20"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-20-1"></a>
### 20.1 — Beginner: Interface

Define Named with name(), implement it, and call through a Named reference.

<details>
<summary>Show a hint</summary>

**Hint:** Implementation visibility must satisfy the interface.

</details>

<a id="exercise-20-2"></a>
### 20.2 — Beginner: Abstract base

Define an abstract value() and implement it returning seven.

<details>
<summary>Show a hint</summary>

**Hint:** Instantiate only the concrete child.

</details>

<a id="exercise-20-3"></a>
### 20.3 — Beginner: Shared type

Place two implementations in an interface array and collect their outputs.

<details>
<summary>Show a hint</summary>

**Hint:** The reference type exposes common operations.

</details>

[Review this chapter](#chapter-20--abstract-classes-interfaces-and-polymorphism)

<a id="intermediate-20"></a>
## After the basics: two intermediate tasks

<a id="exercise-20-4"></a>
### 20.4 — Intermediate: Runtime choice

Choose one of two implementations from a supplied Boolean and call shared behavior.

<details>
<summary>Show a hint</summary>

**Hint:** Select an object, then dispatch normally.

</details>

<a id="exercise-20-5"></a>
### 20.5 — Intermediate: Two interfaces

Implement Named and Sized in one class and call through both contracts.

<details>
<summary>Show a hint</summary>

**Hint:** One class can implement multiple interfaces.

</details>

[Review this chapter](#chapter-20--abstract-classes-interfaces-and-polymorphism)

<a id="challenge-20"></a>
## When ready: the challenge

<a id="exercise-20-6"></a>
### 20.6 — Challenge: Extensible sum

Define an abstract shape area and concrete square/rectangle classes; total areas through Shape[] without instanceof.

<details>
<summary>Show a hint</summary>

**Hint:** Put each formula behind the shared operation.

</details>

<a id="discussion-20"></a>
## Discuss after practice

- Why can a Drawable reference call draw but not directly call area on that same object?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student calls different implementations through a common type and explains interface and abstract-class capabilities.

**[Return to this chapter →](#chapter-20--abstract-classes-interfaces-and-polymorphism)**

---

<a id="worksheet-21"></a>
# Chapter 21 exercises — Encapsulation and object relationships

[← Back to this chapter](#chapter-21--encapsulation-and-object-relationships) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-20) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-20) · [Challenge](#when-ready-the-challenge-20) · [Discussion and evidence](#discuss-after-practice-20)

<a id="work-21"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-21-1"></a>
### 21.1 — Beginner: Positive invariant

Create a Capacity object rejecting zero and accepting two.

<details>
<summary>Show a hint</summary>

**Hint:** Validate in the constructor.

</details>

<a id="exercise-21-2"></a>
### 21.2 — Beginner: Read-only label

Expose a label getter without a setter.

<details>
<summary>Show a hint</summary>

**Hint:** Keep the field private and final.

</details>

<a id="exercise-21-3"></a>
### 21.3 — Beginner: Rejected mutation

Reject setting a capacity of zero and prove the old value remains two.

<details>
<summary>Show a hint</summary>

**Hint:** Validate before assignment.

</details>

[Review this chapter](#chapter-21--encapsulation-and-object-relationships)

<a id="intermediate-21"></a>
## After the basics: two intermediate tasks

<a id="exercise-21-4"></a>
### 21.4 — Intermediate: Shallow copy

Clone an input array in a container; prove replacing the original slot does not change membership.

<details>
<summary>Show a hint</summary>

**Hint:** Copy the array structure.

</details>

<a id="exercise-21-5"></a>
### 21.5 — Intermediate: Shared element

After a shallow array copy, mutate an element object and show both arrays see it.

<details>
<summary>Show a hint</summary>

**Hint:** References inside the copy are still shared.

</details>

[Review this chapter](#chapter-21--encapsulation-and-object-relationships)

<a id="challenge-21"></a>
## When ready: the challenge

<a id="exercise-21-6"></a>
### 21.6 — Challenge: Composition boundary

Create an owned private part inside an owner and expose only an action returning on; do not return the part reference.

<details>
<summary>Show a hint</summary>

**Hint:** Construction and visibility express the ownership intent.

</details>

<a id="discussion-21"></a>
## Discuss after practice

- After cloning an array, how does replacing an original slot differ from mutating a shared element?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student protects state with controlled operations and accurately explains shallow copies and object relationships.

**[Return to this chapter →](#chapter-21--encapsulation-and-object-relationships)**

---

<a id="worksheet-22"></a>
# Chapter 22 exercises — Wrappers and resizable lists

[← Back to this chapter](#chapter-22--wrappers-and-resizable-lists) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-21) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-21) · [Challenge](#when-ready-the-challenge-21) · [Discussion and evidence](#discuss-after-practice-21)

<a id="work-22"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-22-1"></a>
### 22.1 — Beginner: Parse number

Parse 12 as an int and add one.

<details>
<summary>Show a hint</summary>

**Hint:** Parsing differs from casting.

</details>

<a id="exercise-22-2"></a>
### 22.2 — Beginner: List addition

Create a mutable List<Integer>, add 2 and 3, and total them.

<details>
<summary>Show a hint</summary>

**Hint:** Generic elements use a wrapper type.

</details>

<a id="exercise-22-3"></a>
### 22.3 — Beginner: Replace

Replace index zero of [2,3] with 7.

<details>
<summary>Show a hint</summary>

**Hint:** set requires an existing position.

</details>

[Review this chapter](#chapter-22--wrappers-and-resizable-lists)

<a id="intermediate-22"></a>
## After the basics: two intermediate tasks

<a id="exercise-22-4"></a>
### 22.4 — Intermediate: Remove value

From [1,2,1], remove the first value 1 rather than index one.

<details>
<summary>Show a hint</summary>

**Hint:** Choose the wrapper argument overload.

</details>

<a id="exercise-22-5"></a>
### 22.5 — Intermediate: Null unboxing

Detect a null Integer before unboxing and use a documented fallback zero.

<details>
<summary>Show a hint</summary>

**Hint:** Guard the reference first.

</details>

[Review this chapter](#chapter-22--wrappers-and-resizable-lists)

<a id="challenge-22"></a>
## When ready: the challenge

<a id="exercise-22-6"></a>
### 22.6 — Challenge: Safe removal

Remove all even values from [1,2,3,4] without mutating through an enhanced-for traversal.

<details>
<summary>Show a hint</summary>

**Hint:** Use a supported removal operation such as removeIf.

</details>

<a id="discussion-22"></a>
## Discuss after practice

- Does remove(1) remove the value one or the element at position one? How can the intended overload be explicit?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student selects the intended removal operation and explains wrappers, size and mutation restrictions.

**[Return to this chapter →](#chapter-22--wrappers-and-resizable-lists)**

---

<a id="worksheet-23"></a>
# Chapter 23 exercises — Exceptions and text files

[← Back to this chapter](#chapter-23--exceptions-and-text-files) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-22) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-22) · [Challenge](#when-ready-the-challenge-22) · [Discussion and evidence](#discuss-after-practice-22)

<a id="work-23"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-23-1"></a>
### 23.1 — Beginner: Parse recovery

Catch NumberFormatException for abc and retain fallback value zero.

<details>
<summary>Show a hint</summary>

**Hint:** Catch the expected parsing failure specifically.

</details>

<a id="exercise-23-2"></a>
### 23.2 — Beginner: UTF-8 write

Write Prisms and a newline to a scratch file using explicit UTF-8.

<details>
<summary>Show a hint</summary>

**Hint:** Create the path in a temporary directory.

</details>

<a id="exercise-23-3"></a>
### 23.3 — Beginner: Read back

Read that scratch file and verify the text.

<details>
<summary>Show a hint</summary>

**Hint:** Match the encoding.

</details>

[Review this chapter](#chapter-23--exceptions-and-text-files)

<a id="intermediate-23"></a>
## After the basics: two intermediate tasks

<a id="exercise-23-4"></a>
### 23.4 — Intermediate: Blank line

Read a file containing a, a blank line, and b; count all three lines.

<details>
<summary>Show a hint</summary>

**Hint:** Empty is not EOF.

</details>

<a id="exercise-23-5"></a>
### 23.5 — Intermediate: Missing file

Handle an attempted read of an absent scratch path without inventing a successful result.

<details>
<summary>Show a hint</summary>

**Hint:** Catch the suitable I/O failure.

</details>

[Review this chapter](#chapter-23--exceptions-and-text-files)

<a id="challenge-23"></a>
## When ready: the challenge

<a id="exercise-23-6"></a>
### 23.6 — Challenge: Cleanup contract

Implement a tiny AutoCloseable that records closure; throw inside try-with-resources and prove closure still happened.

<details>
<summary>Show a hint</summary>

**Hint:** Track the close side effect independently of the thrown error.

</details>

<a id="discussion-23"></a>
## Discuss after practice

- Which statements are skipped after a parsing failure? Is the output path relative to the source folder or the process working directory?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student explains propagation, specific recovery, encoding, working directories and try-with-resources.

**[Return to this chapter →](#chapter-23--exceptions-and-text-files)**

---

<a id="worksheet-24"></a>
# Chapter 24 exercises — File-backed games and desktop audio

[← Back to this chapter](#chapter-24--file-backed-games-and-desktop-audio) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-23) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-23) · [Challenge](#when-ready-the-challenge-23) · [Discussion and evidence](#discuss-after-practice-23)

<a id="work-24"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-24-1"></a>
### 24.1 — Beginner: Mask

Create the mask p____ for prism after guess p.

<details>
<summary>Show a hint</summary>

**Hint:** Render every secret position.

</details>

<a id="exercise-24-2"></a>
### 24.2 — Beginner: Repeated letters

Render all a positions in banana as _a_a_a.

<details>
<summary>Show a hint</summary>

**Hint:** Do not stop at the first matching index.

</details>

<a id="exercise-24-3"></a>
### 24.3 — Beginner: One-letter input

Accept a and reject ab under an ASCII lowercase single-letter contract.

<details>
<summary>Show a hint</summary>

**Hint:** The entire input must match the rule.

</details>

[Review this chapter](#chapter-24--file-backed-games-and-desktop-audio)

<a id="intermediate-24"></a>
## After the basics: two intermediate tasks

<a id="exercise-24-4"></a>
### 24.4 — Intermediate: Repeated guess

Record a guessed letter only once and avoid a second miss for the same wrong letter.

<details>
<summary>Show a hint</summary>

**Hint:** Check membership before mutation.

</details>

<a id="exercise-24-5"></a>
### 24.5 — Intermediate: Word filtering

Filter blank, 123, and Prism to one normalized valid word prism.

<details>
<summary>Show a hint</summary>

**Hint:** Normalize before checking [a-z]+.

</details>

[Review this chapter](#chapter-24--file-backed-games-and-desktop-audio)

<a id="challenge-24"></a>
## When ready: the challenge

<a id="exercise-24-6"></a>
### 24.6 — Challenge: Audio lifecycle model

Build a device-free player-state model with play, stop, reset, close; reject play after close and verify reset moves position to zero. Explain what this test cannot prove.

<details>
<summary>Show a hint</summary>

**Hint:** Test the command policy separately from actual sound hardware.

</details>

<a id="discussion-24"></a>
## Discuss after practice

- Should repeating the same wrong letter cost another attempt? Does successful decoding prove anyone heard sound?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student separates device-dependent behavior from pure logic and explains resource lifetime and duplicate-input rules.

**[Return to this chapter →](#chapter-24--file-backed-games-and-desktop-audio)**

---

<a id="worksheet-25"></a>
# Chapter 25 exercises — Dates, anonymous classes, and scheduled tasks

[← Back to this chapter](#chapter-25--dates-anonymous-classes-and-scheduled-tasks) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-24) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-24) · [Challenge](#when-ready-the-challenge-24) · [Discussion and evidence](#discuss-after-practice-24)

<a id="work-25"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-25-1"></a>
### 25.1 — Beginner: Tomorrow

Add one day to 2026-11-14.

<details>
<summary>Show a hint</summary>

**Hint:** Date objects are immutable.

</details>

<a id="exercise-25-2"></a>
### 25.2 — Beginner: Pattern

Format 2026-11-14 15:30 as 2026/11/14 15:30.

<details>
<summary>Show a hint</summary>

**Hint:** Distinguish MM and mm.

</details>

<a id="exercise-25-3"></a>
### 25.3 — Beginner: Fixed now

Use a fixed UTC Clock at 2026-11-14T15:30:00Z and verify LocalTime 15:30.

<details>
<summary>Show a hint</summary>

**Hint:** Supply the clock to now.

</details>

[Review this chapter](#chapter-25--dates-anonymous-classes-and-scheduled-tasks)

<a id="intermediate-25"></a>
## After the basics: two intermediate tasks

<a id="exercise-25-4"></a>
### 25.4 — Intermediate: Anonymous behavior

Create an anonymous Runnable that appends ready to a StringBuilder and invoke it directly.

<details>
<summary>Show a hint</summary>

**Hint:** Direct run is an ordinary call, not a new thread.

</details>

<a id="exercise-25-5"></a>
### 25.5 — Intermediate: Finite sequence

Produce countdown text 3 2 1 Done with a state counter and explain the timer cancellation point.

<details>
<summary>Show a hint</summary>

**Hint:** Separate sequence logic from actual callback timing.

</details>

[Review this chapter](#chapter-25--dates-anonymous-classes-and-scheduled-tasks)

<a id="challenge-25"></a>
## When ready: the challenge

<a id="exercise-25-6"></a>
### 25.6 — Challenge: Cancel scheduled work

Schedule a task, wait for one recorded execution with a latch, cancel the timer in finally, and assert the task ran within a generous bound.

<details>
<summary>Show a hint</summary>

**Hint (supplement):** A CountDownLatch initialized to one is signalled by countDown(); await(timeout, unit) waits for that signal. Use it to observe completion rather than expecting an exact sleep duration. The java.util.concurrent package supplies it.

</details>

<a id="discussion-25"></a>
## Discuss after practice

- Why can Timer keep printing after main returns? What happens without cancel?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student chooses time types and explains anonymous-class state and explicit timer shutdown.

**[Return to this chapter →](#chapter-25--dates-anonymous-classes-and-scheduled-tasks)**

---

<a id="worksheet-26"></a>
# Chapter 26 exercises — Generic types, maps, and enums

[← Back to this chapter](#chapter-26--generic-types-maps-and-enums) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-25) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-25) · [Challenge](#when-ready-the-challenge-25) · [Discussion and evidence](#discuss-after-practice-25)

<a id="work-26"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-26-1"></a>
### 26.1 — Beginner: Typed box

Create Box<String> holding light and retrieve it without a cast.

<details>
<summary>Show a hint</summary>

**Hint:** Return the type parameter.

</details>

<a id="exercise-26-2"></a>
### 26.2 — Beginner: Key replacement

Put x=1 then x=2 into a map and verify size one, value two.

<details>
<summary>Show a hint</summary>

**Hint:** Equal keys replace mappings.

</details>

<a id="exercise-26-3"></a>
### 26.3 — Beginner: Unique set

Add light twice and sound once to a set; verify two distinct values.

<details>
<summary>Show a hint</summary>

**Hint:** Sets represent uniqueness.

</details>

[Review this chapter](#chapter-26--generic-types-maps-and-enums)

<a id="intermediate-26"></a>
## After the basics: two intermediate tasks

<a id="exercise-26-4"></a>
### 26.4 — Intermediate: Frequency

Count a,b,a into a map and check a=2 and b=1.

<details>
<summary>Show a hint</summary>

**Hint:** Read default zero then increment.

</details>

<a id="exercise-26-5"></a>
### 26.5 — Intermediate: Enum action

Declare OPEN and CLOSED; switch to admit or decline.

<details>
<summary>Show a hint</summary>

**Hint:** Use constants rather than free-form strings.

</details>

[Review this chapter](#chapter-26--generic-types-maps-and-enums)

<a id="challenge-26"></a>
## When ready: the challenge

<a id="exercise-26-6"></a>
### 26.6 — Challenge: Stable display

Produce a sorted textual frequency report regardless of HashMap iteration order.

<details>
<summary>Show a hint</summary>

**Hint:** Sort keys separately or choose an ordered map deliberately.

</details>

<a id="discussion-26"></a>
## Discuss after practice

- Does putting an existing key increase map size? Why does sorted display not prove HashMap has sorted storage?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student chooses structures for ordering, uniqueness and keyed lookup and explains generics and enums.

**[Return to this chapter →](#chapter-26--generic-types-maps-and-enums)**

---

<a id="worksheet-27"></a>
# Chapter 27 exercises — Threads and concurrent work

[← Back to this chapter](#chapter-27--threads-and-concurrent-work) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-26) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-26) · [Challenge](#when-ready-the-challenge-26) · [Discussion and evidence](#discuss-after-practice-26)

<a id="work-27"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-27-1"></a>
### 27.1 — Beginner: Runnable call

Use a Runnable to append work and call run directly; explain which thread performs it.

<details>
<summary>Show a hint</summary>

**Hint:** run alone does not start another thread.

</details>

<a id="exercise-27-2"></a>
### 27.2 — Beginner: Start and join

Start a worker setting one result, join, then verify the result.

<details>
<summary>Show a hint</summary>

**Hint:** Observe shared output after completion.

</details>

<a id="exercise-27-3"></a>
### 27.3 — Beginner: Two workers

Run two independent calculations, join both, and verify their sum.

<details>
<summary>Show a hint</summary>

**Hint:** Store each result independently.

</details>

[Review this chapter](#chapter-27--threads-and-concurrent-work)

<a id="intermediate-27"></a>
## After the basics: two intermediate tasks

<a id="exercise-27-4"></a>
### 27.4 — Intermediate: Safe counter

Have two threads perform 1000 synchronized increments each and assert 2000.

<details>
<summary>Show a hint</summary>

**Hint:** Protect the whole update.

</details>

<a id="exercise-27-5"></a>
### 27.5 — Intermediate: Interruption

Start a sleeping worker, interrupt it, join with a bound, and assert it is no longer alive.

<details>
<summary>Show a hint</summary>

**Hint:** Respond to InterruptedException and preserve status when appropriate.

</details>

[Review this chapter](#chapter-27--threads-and-concurrent-work)

<a id="challenge-27"></a>
## When ready: the challenge

<a id="exercise-27-6"></a>
### 27.6 — Challenge: Failure propagation

Have a worker capture a failure into an AtomicReference, join, and have the main thread report the failure explicitly.

<details>
<summary>Show a hint</summary>

**Hint:** A worker exception is not automatically thrown by join.

</details>

<a id="discussion-27"></a>
## Discuss after practice

- Why can uncoordinated count++ lose updates? Does sleep prove another thread completed?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student explains waiting for completion, protecting shared updates and cooperative cancellation without promising scheduling order.

**[Return to this chapter →](#chapter-27--threads-and-concurrent-work)**

---

<a id="worksheet-28"></a>
# Chapter 28 exercises — Final project: a small alarm clock

[← Back to this chapter](#chapter-28--final-project-a-small-alarm-clock) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks-27) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks-27) · [Challenge](#when-ready-the-challenge-27) · [Discussion and evidence](#discuss-after-practice-27)

<a id="work-28"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<a id="exercise-28-1"></a>
### 28.1 — Beginner: Strict time

Parse 15:30:00 and reject 25:00:00.

<details>
<summary>Show a hint</summary>

**Hint:** Use a strict DateTimeFormatter.

</details>

<a id="exercise-28-2"></a>
### 28.2 — Beginner: Future target

With fixed UTC now 15:30:00 on 2026-11-14, calculate five seconds until 15:30:05.

<details>
<summary>Show a hint</summary>

**Hint:** Connect a local request to a date and zone.

</details>

<a id="exercise-28-3"></a>
### 28.3 — Beginner: Next day

Under the same clock, choose tomorrow for requested time 15:29:00.

<details>
<summary>Show a hint</summary>

**Hint:** Compare full instants, not just the minute field.

</details>

[Review this chapter](#chapter-28--final-project-a-small-alarm-clock)

<a id="intermediate-28"></a>
## After the basics: two intermediate tasks

<a id="exercise-28-4"></a>
### 28.4 — Intermediate: Equal time

Define equal requested time as tomorrow and verify 86400 seconds in UTC.

<details>
<summary>Show a hint</summary>

**Hint:** Use an explicit equality policy.

</details>

<a id="exercise-28-5"></a>
### 28.5 — Intermediate: Cancellation boundary

Represent waiting and cancelled states and prove cancellation prevents a later ring transition.

<details>
<summary>Show a hint</summary>

**Hint:** Check cancellation before changing to ringing.

</details>

[Review this chapter](#chapter-28--final-project-a-small-alarm-clock)

<a id="challenge-28"></a>
## When ready: the challenge

<a id="exercise-28-6"></a>
### 28.6 — Challenge: Resource-safe alarm core

Implement a device-free AutoCloseable alarm output; open it, signal once, cancel/close, and prove closure even when the signal throws. State which manual audio checks remain.

<details>
<summary>Show a hint</summary>

**Hint:** Separate clock, state, and resource responsibilities.

</details>

<a id="discussion-28"></a>
## Discuss after practice

- If the requested time equals now, should it ring immediately or tomorrow? Who requests cancellation and who closes resources?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student explains parse → target → wait → ring/cancel → close and states the time-zone and device limits.

**[Return to this chapter →](#chapter-28--final-project-a-small-alarm-clock)**
