<a id="worksheet-23"></a>
# Chapter 23 exercises — Exceptions and text files

[← Back to this chapter](../textbook/23-exceptions-and-text-files.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-23"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-23-1 -->
<a id="exercise-23-1"></a>
### 23.1 — Beginner: Parse recovery

Catch NumberFormatException for abc and retain fallback value zero.

<details>
<summary>Show a hint</summary>

**Hint:** Catch the expected parsing failure specifically.

</details>
<!-- END task-23-1 -->

<!-- BEGIN task-23-2 -->
<a id="exercise-23-2"></a>
### 23.2 — Beginner: UTF-8 write

Write Prisms and a newline to a scratch file using explicit UTF-8.

<details>
<summary>Show a hint</summary>

**Hint:** Create the path in a temporary directory.

</details>
<!-- END task-23-2 -->

<!-- BEGIN task-23-3 -->
<a id="exercise-23-3"></a>
### 23.3 — Beginner: Read back

Read that scratch file and verify the text.

<details>
<summary>Show a hint</summary>

**Hint:** Match the encoding.

</details>
<!-- END task-23-3 -->

[Review this chapter](../textbook/23-exceptions-and-text-files.md)

<a id="intermediate-23"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-23-4 -->
<a id="exercise-23-4"></a>
### 23.4 — Intermediate: Blank line

Read a file containing a, a blank line, and b; count all three lines.

<details>
<summary>Show a hint</summary>

**Hint:** Empty is not EOF.

</details>
<!-- END task-23-4 -->

<!-- BEGIN task-23-5 -->
<a id="exercise-23-5"></a>
### 23.5 — Intermediate: Missing file

Handle an attempted read of an absent scratch path without inventing a successful result.

<details>
<summary>Show a hint</summary>

**Hint:** Catch the suitable I/O failure.

</details>
<!-- END task-23-5 -->

[Review this chapter](../textbook/23-exceptions-and-text-files.md)

<a id="challenge-23"></a>
## When ready: the challenge

<!-- BEGIN task-23-6 -->
<a id="exercise-23-6"></a>
### 23.6 — Challenge: Cleanup contract

Implement a tiny AutoCloseable that records closure; throw inside try-with-resources and prove closure still happened.

<details>
<summary>Show a hint</summary>

**Hint:** Track the close side effect independently of the thrown error.

</details>
<!-- END task-23-6 -->

<a id="discussion-23"></a>
## Discuss after practice

- Which statements are skipped after a parsing failure? Is the output path relative to the source folder or the process working directory?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student explains propagation, specific recovery, encoding, working directories and try-with-resources.

**[Return to this chapter →](../textbook/23-exceptions-and-text-files.md)**
