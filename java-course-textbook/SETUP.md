# Environment and screen-sharing preparation

[Course index](README.md) · [Start Chapter 1](textbook/01-your-first-java-program.md)

<a id="java21"></a>
## One-time setup: Java 21, an editor and a terminal

- [ ] Install JDK 21 and select Java 21 as the editor/IDE project SDK and language level.
- [ ] Have an editor that saves `.java` files and a terminal ready. The course demonstrates IntelliJ IDEA; an editor you already know is also suitable.
- [ ] Run both commands below and confirm that the intended JDK and its compiler are available.

```text
java -version
javac -version
```

Examples compile with `--release 21`; both tools in the verified environment report 21. If java works but javac does not, check that a complete JDK is installed and PATH selects the same toolchain. Open a new terminal after changing the environment, then check again.

In Windows PowerShell, use `Get-Command java,javac` to inspect executable paths. On macOS, use `which java`, `which javac` and `/usr/libexec/java_home -V`. Change one setting at a time and recheck.

The standalone Java examples need the JDK. Maven, Spring, Angular and a database are not prerequisites for these lessons. Python is used by the instructor to rebuild materials or refresh source evidence; those commands are in the [authoring guide](AUTHORING.md).

<a id="workspace"></a>
## Confirm the working directory and run one example

Example commands start in the `java-course-textbook` project directory, containing README.md, textbook/, examples/ and exercises/. Open a terminal there and try:

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/01-your-first-java-program/Welcome.java
java -cp .java-build Welcome
```

Expect three welcome lines. The ignored `.java-build` directory holds compiled output. Recompile after editing a source copy: saving a `.java` file does not update an existing `.class` file.

Quote paths that contain spaces. PowerShell and macOS terminals accept these Java commands and forward-slash paths. A run of an old class after a failed compilation is not evidence that the new broken source compiled successfully.

<a id="screen"></a>
## Open the shared-screen lesson in this order

1. Open the current chapter, such as [Chapter 1](textbook/01-your-first-java-program.md), at its chapter-specific prerequisites and preparation notes.
2. Follow **Student worksheet** to open the worksheet in a second tab, then choose a stage using its local section links.
3. Open the linked example source beside a terminal. Use a disposable copy for demonstration edits and deliberate errors.
4. Navigate among the chapter's explanations, code and expected output. Ask for a prediction before execution.
5. Switch to the worksheet and let the student operate. Use its chapter return link for discussion, then the chapter's local Topics or Examples links. Resume the task afterward.

Students save programs in their own practice directory. For each task, retain a prediction, an actual result and a short explanation. Hints are folded; expand one after an independent attempt when helpful.

<a id="special"></a>
## Extra preparation for selected chapters

| Chapter | Check before teaching |
| --- | --- |
| [23 — Exceptions and text files](textbook/23-exceptions-and-text-files.md) | Use an empty `.practice-ch23` folder. The example writes exhibits.txt there; choose a different empty folder if it already exists. |
| [24 — Audio and word games](textbook/24-audio-player-and-word-game.md) | Check [tone.wav](fixtures/tone.wav) and [words.txt](fixtures/words.txt). Start with --inspect; check devices, volume and stop controls before audible playback. |
| [25 — Dates and timers](textbook/25-dates-anonymous-classes-and-timers.md) | Use a short period first and confirm that the process exits after Done. Do not grade exact millisecond timing. |
| [27 — Threads](textbook/27-threads-and-concurrent-work.md) | Check final state and termination; explain that scheduling order is not fixed. |
| [28 — Alarm clock](textbook/28-alarm-clock-project.md) | Start with --check, --demo and --cancel-demo. Interactive mode requires a running process and Enter to close. |

Each chapter's opening notes add its own prerequisites, inputs, resources and demonstration focus. Prepare for the current chapter rather than setting up every later feature at once.

## IntelliJ IDEA Markdown preview links

Links between documents open the target file without a #fragment. Once there, use the local topic, task-stage or recap links, which target ordinary Markdown headings. This reading path also works in VS Code.

JetBrains tracks the same cross-file-heading preview failure in [IJPL-258256](https://youtrack.jetbrains.com/issue/IJPL-258256). Its reported behavior is that file-only links and same-file heading links work, while cross-file heading links can do nothing in Preview. Source-editor Ctrl+Click can behave differently. No IDE upgrade or setting change is required by the textbook's workaround.
