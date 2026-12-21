<a id="chapter-01"></a>

# Chapter 1 — Your first Java program

<!-- BEGIN classroom -->
[Course index](../README.md) · [Next: Values, types, and variables](02-values-types-and-variables.md)

[Topics](#topics-and-examples) · [Examples](#example-welcome) · **[Student worksheet](../exercises/01-your-first-java-program-practice.md)** · [Recap](#recap-and-next-steps)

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
<!-- END classroom -->

<!-- BEGIN overview -->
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
<!-- END overview -->

<a id="teach-01"></a>

<!-- BEGIN lesson-body -->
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

<!-- BEGIN example:01-your-first-java-program/Welcome.java -->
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
<!-- END example:01-your-first-java-program/Welcome.java -->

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
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-01"></a>
## Student practice

**[Open the student worksheet](../exercises/01-your-first-java-program-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-01"></a>
## Recap and next steps

The essential chain is source → compiler → bytecode → JVM → observable behavior. Keep file names, class names, and command working directories consistent. Common interview questions are “What does the JVM execute?” and “How does a JDK differ from a JVM?” Explain each using this example rather than memorizing product names.

Before continuing, check that you can compile without the IDE, explain why the output has three lines, identify the entry point, and deliberately create and fix one syntax error. For extra practice, replace the welcome card with an original three-line announcement and predict its output first.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/01-your-first-java-program-practice.md) · [Back to top](#chapter-1--your-first-java-program) · [Next: Values, types, and variables](02-values-types-and-variables.md)
<!-- END navigation -->
