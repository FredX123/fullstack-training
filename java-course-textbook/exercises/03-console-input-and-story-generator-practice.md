<a id="worksheet-03"></a>
# Chapter 03 exercises — Console input and a story generator

[← Back to this chapter](../textbook/03-console-input-and-story-generator.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-03"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-03-1 -->
<a id="exercise-03-1"></a>
### 03.1 — Beginner: Full name

Read Mina Chen as one full line and print it unchanged.

<details>
<summary>Show a hint</summary>

**Hint:** Choose a line method, not a token method.

</details>
<!-- END task-03-1 -->

<!-- BEGIN task-03-2 -->
<a id="exercise-03-2"></a>
### 03.2 — Beginner: Two answers

Read a city line and an animal line; print city:animal.

<details>
<summary>Show a hint</summary>

**Hint:** Store each answer in a separate variable.

</details>
<!-- END task-03-2 -->

<!-- BEGIN task-03-3 -->
<a id="exercise-03-3"></a>
### 03.3 — Beginner: Age token

Read integer 19 and print 20. Assume a valid token.

<details>
<summary>Show a hint</summary>

**Hint:** Use nextInt, then arithmetic.

</details>
<!-- END task-03-3 -->

[Review this chapter](../textbook/03-console-input-and-story-generator.md)

<a id="intermediate-03"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-03-4 -->
<a id="exercise-03-4"></a>
### 03.4 — Intermediate: Token then line

Read age 19 on one line and Mina Chen on the next; preserve the full name.

<details>
<summary>Show a hint</summary>

**Hint:** Consume the remainder of the age line deliberately.

</details>
<!-- END task-03-4 -->

<!-- BEGIN task-03-5 -->
<a id="exercise-03-5"></a>
### 03.5 — Intermediate: Story order

Read noun robot and adjective tiny on separate lines; print tiny robot.

<details>
<summary>Show a hint</summary>

**Hint:** Reading order and output order can differ.

</details>
<!-- END task-03-5 -->

[Review this chapter](../textbook/03-console-input-and-story-generator.md)

<a id="challenge-03"></a>
## When ready: the challenge

<!-- BEGIN task-03-6 -->
<a id="exercise-03-6"></a>
### 03.6 — Challenge: Input contract

Using input 19 followed by Enter, demonstrate that nextLine immediately after nextInt returns an empty remainder; then explain a correction.

<details>
<summary>Show a hint</summary>

**Hint:** The integer token and its line ending are different pieces of input.

</details>
<!-- END task-03-6 -->

<a id="discussion-03"></a>
## Discuss after practice

- Immediately after nextInt, does nextLine read the name or the remainder of the previous line?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can read full lines and explain the different input consumed by token and line methods.

**[Return to this chapter →](../textbook/03-console-input-and-story-generator.md)**
