<a id="worksheet-06"></a>
# Chapter 06 exercises — Math utilities, formatted output, and growth calculations

[← Back to this chapter](../textbook/06-math-formatting-and-growth.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-06"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-06-1 -->
<a id="exercise-06-1"></a>
### 06.1 — Beginner: Square root

Compute and print the square root of 81.

<details>
<summary>Show a hint</summary>

**Hint:** Math methods are static.

</details>
<!-- END task-06-1 -->

<!-- BEGIN task-06-2 -->
<a id="exercise-06-2"></a>
### 06.2 — Beginner: Precision

Format 2.5 with exactly two decimal places and a newline, using Locale.ROOT.

<details>
<summary>Show a hint</summary>

**Hint:** A precision specifier affects display.

</details>
<!-- END task-06-2 -->

<!-- BEGIN task-06-3 -->
<a id="exercise-06-3"></a>
### 06.3 — Beginner: Rounding

Compare floor and ceil for -1.2.

<details>
<summary>Show a hint</summary>

**Hint:** Think about the adjacent integers on the number line.

</details>
<!-- END task-06-3 -->

[Review this chapter](../textbook/06-math-formatting-and-growth.md)

<a id="intermediate-06"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-06-4 -->
<a id="exercise-06-4"></a>
### 06.4 — Intermediate: Annual growth

Calculate 1000 growing at 5 percent annually for two years and format two decimals.

<details>
<summary>Show a hint</summary>

**Hint:** Convert percentage to fractional rate.

</details>
<!-- END task-06-4 -->

<!-- BEGIN task-06-5 -->
<a id="exercise-06-5"></a>
### 06.5 — Intermediate: Reject period

Write a guard that rejects a compounding count of zero without calculating the formula.

<details>
<summary>Show a hint</summary>

**Hint:** Validate the denominator first.

</details>
<!-- END task-06-5 -->

[Review this chapter](../textbook/06-math-formatting-and-growth.md)

<a id="challenge-06"></a>
## When ready: the challenge

<!-- BEGIN task-06-6 -->
<a id="exercise-06-6"></a>
### 06.6 — Challenge: Zero-rate property

Calculate growth at zero rate for principal 1200 and five years, and check that the result equals the principal.

<details>
<summary>Show a hint</summary>

**Hint:** A base of one raised to a finite power remains one.

</details>
<!-- END task-06-6 -->

<a id="discussion-06"></a>
## Discuss after practice

- If the input 5 means five percent, what value should r have in the formula?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can map a formula to code and distinguish displayed precision from numerical representation.

**[Return to this chapter →](../textbook/06-math-formatting-and-growth.md)**
