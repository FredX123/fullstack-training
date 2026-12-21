# Course analysis — November 14, 2026

**Current edition note:** The outline was approved and the user changed the final format to Markdown. The analysis below records the Phase 1 source evidence. See `../PROGRESS.md` for current completion and `FORMAT_DECISION.md` for the superseding output decision.

## Retrieved primary sources

The selected course is [Java Full Course for free ☕](https://www.youtube.com/watch?v=xTtL8E4LzTQ), published by **Bro Code** on **January 2, 2025**. The retrieved duration is **43,200 seconds (12:00:00)**. This is the supplied video ID, not the earlier course linked in its description.

`course_metadata.json` records the title, channel identifiers, publication date, duration, full description, chapter boundaries, source URL, and retrieval time. `description.txt` is the unmodified extracted description. `chapters.json` contains the 71 published chapter intervals. Metadata was retrieved directly from YouTube using yt-dlp on November 14, 2026, at 16:16:10 UTC.

`transcript/available_tracks.json` lists the one retrieved caption track: **English (auto-generated)**. `transcript/en.json` retains all **15,273 timed segments**, totaling **95,874 whitespace-delimited words**. The first segment begins at 0.199 seconds; the final cue ends at 43,200.596 seconds, 0.596 seconds beyond the published duration. This small caption-cue overrun does not change the final chapter boundary.

The complete description and captions are local research sources. The textbook will use original explanations and original examples; it will attribute the course rather than reproduce extensive transcript passages or the creator's program listings.

## Analysis method and confidence

All 71 published topics were indexed, mapped to proposed textbook chapters, and matched to their timed caption ranges. Opening and closing caption excerpts were inspected for each segment to identify the conceptual progression and demonstrations. Targeted searches inspected version references, possible supplemental topics, object terminology, resource cleanup, and threading. The full transcript is saved and available for deeper review during chapter authoring.

This is an outline-level analysis. It does **not** claim that every sentence has been manually audited, that the full video has been watched, or that visual-only code has been extracted. Caption text contains obvious recognition errors in Java names and terminology. During authoring, technical claims must be checked against Java 21 documentation and compilable original examples; exact visual claims require viewing the relevant video passage.

All 71 start timestamps match the chapter timestamps in the retrieved description. The chapter intervals are contiguous, start at zero, and end at the published duration. Each has caption segments. These checks establish alignment with the published navigation, not frame-level verification of the first spoken word of a topic. The next published start supplies each preceding end time.

## Java version and tools

The introduction captions report **JDK 23** at approximately **00:01:17–00:01:25**, and again near **00:03:48** during project creation. This is caption-supported instructor version information, not a visual inspection of the installed JDK. The course uses IntelliJ IDEA and links Oracle's JDK downloads.

The proposed companion examples use **Java 21**, matching the training repository's stated standard. The course's arrow-style switch discussion explicitly references Java 14; that syntax is available in Java 21. Compatibility of the entire forthcoming example set remains to be tested using `javac --release 21`. No preview features are planned.

## Course progression

The 28-chapter proposal in `../OUTLINE.md` keeps every published segment in order:

- Segments 1–6 introduce setup, values, console input, arithmetic, and two small programs.
- Segments 7–20 develop branching, random numbers, Math, formatting, text, conversions, switches, and logical conditions.
- Segments 21–30 develop repetition, method extraction, overloading, scope, and menu-driven programs.
- Segments 31–38 develop arrays, searches, varargs, 2D data, quizzes, and games.
- Segments 39–54 develop objects, constructors, static state, inheritance, overriding, abstraction, interfaces, dispatch, encapsulation, and object relationships.
- Segments 55–61 develop wrappers, lists, exception handling, file I/O, audio, and file-backed word games.
- Segments 62–71 develop date/time APIs, anonymous classes, scheduled tasks, generic types, maps, enums, threads, and the alarm-clock project.

The description explicitly marks **16 project demonstrations**: Mad Libs, shopping cart, compound interest, weight converter, temperature converter, calculator, number guessing, banking, dice roller, quiz, rock-paper-scissors, slot machine, music player, hangman, countdown timer, and alarm clock. The introduction's approximate count of fifteen is not used as a coverage target. Every marked project is retained in the proposal.

The companion's new examples solve comparable problems with original names, data, structure, and explanations. They will not be represented as exact transcriptions of the instructor's programs.

## Supplement boundaries

No dedicated chapter for sets, lambdas, collection streams, Maven, or JUnit appears in the source navigation. Targeted transcript searches found no lambda or collection-stream lesson; the stream references found concern file/audio I/O. This is a search finding, not a claim that no related word could occur elsewhere in the video.

Standalone coverage of primitive ranges, conversions, operator precedence, pass-by-value, Set usage, equality contracts, safer resource handling, debugging, a small testing introduction, and lambdas/streams will be explicitly marked **supplemental**. Such sections will not be assigned invented course timestamps. No Spring Boot, Angular, database, or future application milestone is planned.

## Technical accuracy notes for authoring

These points arose in caption review and need precise explanations in the companion. They are paraphrases of issues to address, not direct transcript quotations:

| Caption location | Point to clarify | Primary technical reference |
| --- | --- | --- |
| About 06:51:43 | Constructors initialize instances and resemble methods, but are distinct declarations and cannot be called as ordinary methods. | [Java Language Specification 21, constructor declarations](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.8) |
| About 07:46:32–07:48:26 | Default `Object.toString()` includes the class name and a hexadecimal hash value; it is not a guaranteed unique object identifier. Unequal objects may have the same hash code. | [Java 21 Object API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Object.html#toString()) |
| About 09:38:52–09:39:04 | `Clip` inherits `AutoCloseable` through `DataLine` and `Line`, so it can participate in try-with-resources. Audio line lifetime still needs explicit explanation. | [Java 21 Line API](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/sound/sampled/Line.html) |

The three official references above were checked during Phase 1. Other authoring checks will cover short-circuiting, floating-point arithmetic, Java's reference model, aggregation/composition versus garbage collection, and concurrency versus guaranteed parallel execution. These are planned review items, not completed example validation.

## Access and extraction history

The web reader returned the course title but did not expose its description or captions. A project-local Python environment was created. Initial `ensurepip` hit a sandbox device-path permission error; the existing host pip installed packages into the project environment instead. The first unsandboxed metadata/caption attempt failed certificate validation. Installing `truststore` and using the Windows certificate authorities resolved the certificate-chain problem while leaving HTTPS verification enabled. Subsequent metadata and caption retrieval succeeded.

yt-dlp warned that no supported JavaScript runtime was available, which can affect media format extraction. Video/audio downloads were not requested; metadata, all chapter records, and captions were retrieved successfully. No cookies, authenticated sessions, rotating proxies, certificate-verification bypasses, or other access workarounds were used.

Source access succeeded. Outline approval subsequently arrived; authoring status is tracked separately in PROGRESS.md.
