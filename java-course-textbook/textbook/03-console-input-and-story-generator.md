<a id="chapter-03"></a>

# Chapter 3 — Console input and a story generator

<!-- BEGIN classroom -->
[Previous: Values, types, and variables](02-values-types-and-variables.md) · [Course index](../README.md) · [Next: Arithmetic and shopping totals](04-arithmetic-and-shopping-totals.md)

[Topics](#topics-and-examples) · [Examples](#example-tokenandline) · **[Student worksheet](../exercises/03-console-input-and-story-generator-practice.md)** · [Recap](#recap-and-next-steps)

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
<!-- END classroom -->

<!-- BEGIN overview -->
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
<!-- END overview -->

<a id="teach-03"></a>

<!-- BEGIN lesson-body -->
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

<!-- BEGIN example:03-console-input-and-story-generator/TokenAndLine.java -->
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

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:03-console-input-and-story-generator/TokenAndLine.java -->

The extra `input.nextLine()` after the age deliberately discards the remaining age line. Only the following call collects the full name. This is appropriate when the input contract says the age occupies its own line. It is not a magical line you should paste after every scanner operation: unnecessary consumption can throw away real input.

An alternative, introduced fully with parsing and exceptions, is to read every answer using `nextLine()` and convert the numeric answers explicitly. That approach makes line boundaries consistent and often simplifies menu programs. For now, practice identifying whether each operation consumes a token or a line.

The `try (...)` syntax manages a resource and closes it at the end of its scope. You will learn exception and resource mechanics in Chapter 23. Here it ensures each standalone program finishes with its scanner closed. Closing a scanner around `System.in` also closes that underlying input stream, so larger applications should share one input owner and not repeatedly create and close console scanners inside helper methods.

<a id="video-4"></a>
<a id="topic-03-03"></a>
## Build the story generator in small steps

The course's Mad Libs project connects several inputs to a sentence. Our original companion creates a space-travel story. Its problem is intentionally small: collect three text answers, retain each in a clearly named variable, and compose one result. Text input avoids the additional problem of malformed numeric data while you learn the input/processing/output pattern.

<!-- BEGIN example:03-console-input-and-story-generator/SpaceStory.java -->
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

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:03-console-input-and-story-generator/SpaceStory.java -->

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
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-03"></a>
## Student practice

**[Open the student worksheet](../exercises/03-console-input-and-story-generator-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-03"></a>
## Recap and next steps

Input reading changes program state by consuming characters or tokens. The important reasoning is not merely “Scanner reads input,” but “this specific operation consumes this part of the input.” Interview questions include “Why might `nextLine()` return an empty string after `nextInt()`?” and “Does an import create a scanner?”

Check that you can preserve a full name, explain the newline fix, identify where each answer is stored, and change the story without changing its reading order accidentally. The [Scanner API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Scanner.html) documents tokenization and parsing behavior.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/03-console-input-and-story-generator-practice.md) · [Back to top](#chapter-3--console-input-and-a-story-generator) · [Next: Arithmetic and shopping totals](04-arithmetic-and-shopping-totals.md)
<!-- END navigation -->
