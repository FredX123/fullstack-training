<a id="chapter-23"></a>

# Chapter 23 — Exceptions and text files

<!-- BEGIN classroom -->
[Previous: Wrappers and resizable lists](22-wrapper-classes-and-arraylist.md) · [Course index](../README.md) · [Next: File-backed games and desktop audio](24-audio-player-and-word-game.md)

[Topics](#topics-and-examples) · [Examples](#example-textfiles) · **[Student worksheet](../exercises/23-exceptions-and-text-files-practice.md)** · [Recap](#recap-and-next-steps)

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
<!-- END classroom -->

<!-- BEGIN overview -->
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
<!-- END overview -->

<a id="teach-23"></a>

<!-- BEGIN lesson-body -->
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

<!-- BEGIN example:23-exceptions-and-text-files/TextFiles.java -->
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

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:23-exceptions-and-text-files/TextFiles.java -->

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
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-23"></a>
## Student practice

**[Open the student worksheet](../exercises/23-exceptions-and-text-files-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-23"></a>
## Recap and next steps

Exceptions alter execution flow, while closeable resources have explicit lifetimes. Common mistakes include catch-all suppression, parsing outside the intended try block, assuming relative paths are source-relative, confusing empty lines with EOF, and relying on garbage collection to close files. Interview questions include “What does throws do?” and “Why use try-with-resources rather than only finally?”

Check that you can trace both valid and malformed capacity input, identify which file is written, and explain its encoding and overwrite behavior. The [Files API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html) is the reference for supplemental file operations. Modify the example to preserve an existing file rather than overwrite it, with a clear error path and a scratch-directory test.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/23-exceptions-and-text-files-practice.md) · [Back to top](#chapter-23--exceptions-and-text-files) · [Next: File-backed games and desktop audio](24-audio-player-and-word-game.md)
<!-- END navigation -->
