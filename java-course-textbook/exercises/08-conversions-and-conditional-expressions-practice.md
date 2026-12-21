<a id="worksheet-08"></a>
# Chapter 08 exercises — Conversions and conditional expressions

[← Back to this chapter](../textbook/08-conversions-and-conditional-expressions.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-08"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-08-1 -->
<a id="exercise-08-1"></a>
### 08.1 — Beginner: Celsius

Convert zero Celsius to Fahrenheit.

<details>
<summary>Show a hint</summary>

**Hint:** Include the offset.

</details>
<!-- END task-08-1 -->

<!-- BEGIN task-08-2 -->
<a id="exercise-08-2"></a>
### 08.2 — Beginner: Fahrenheit

Convert 212 Fahrenheit to Celsius.

<details>
<summary>Show a hint</summary>

**Hint:** Subtract before scaling and avoid integer division.

</details>
<!-- END task-08-2 -->

<!-- BEGIN task-08-3 -->
<a id="exercise-08-3"></a>
### 08.3 — Beginner: Miles

Convert one mile to kilometres using 1.609344.

<details>
<summary>Show a hint</summary>

**Hint:** Name the direction.

</details>
<!-- END task-08-3 -->

[Review this chapter](../textbook/08-conversions-and-conditional-expressions.md)

<a id="intermediate-08"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-08-4 -->
<a id="exercise-08-4"></a>
### 08.4 — Intermediate: Ternary label

Choose warm for 20 or above, otherwise cool; check 19 and 20.

<details>
<summary>Show a hint</summary>

**Hint:** The operator produces a selected value.

</details>
<!-- END task-08-4 -->

<!-- BEGIN task-08-5 -->
<a id="exercise-08-5"></a>
### 08.5 — Intermediate: Round trip

Convert 80 kilograms to pounds and back; verify a difference below 1e-9.

<details>
<summary>Show a hint</summary>

**Hint:** Use one factor and its inverse before display rounding.

</details>
<!-- END task-08-5 -->

[Review this chapter](../textbook/08-conversions-and-conditional-expressions.md)

<a id="challenge-08"></a>
## When ready: the challenge

<!-- BEGIN task-08-6 -->
<a id="exercise-08-6"></a>
### 08.6 — Challenge: Guard direction

Write a km/mi converter that rejects unknown modes and non-finite values; verify one accepted and two rejected cases.

<details>
<summary>Show a hint</summary>

**Hint:** Validate the mode and value before selecting a formula.

</details>
<!-- END task-08-6 -->

<a id="discussion-08"></a>
## Discuss after practice

- How does removing the parentheses from (f - 32) * 5.0 / 9.0 change its meaning?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can explain direction, offsets and unit labels, and distinguish expressions from statements.

**[Return to this chapter →](../textbook/08-conversions-and-conditional-expressions.md)**
