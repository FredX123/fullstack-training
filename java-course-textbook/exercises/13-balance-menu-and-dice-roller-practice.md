<a id="worksheet-13"></a>
# Chapter 13 exercises — Building programs from smaller methods

[← Back to this chapter](../textbook/13-balance-menu-and-dice-roller.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-13"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-13-1 -->
<a id="exercise-13-1"></a>
### 13.1 — Beginner: Deposit

Write a pure deposit helper and check 100 plus 25 gives 125.

<details>
<summary>Show a hint</summary>

**Hint:** Return the new balance.

</details>
<!-- END task-13-1 -->

<!-- BEGIN task-13-2 -->
<a id="exercise-13-2"></a>
### 13.2 — Beginner: Withdraw

Write a pure withdrawal helper for already validated inputs and check 100 minus 40.

<details>
<summary>Show a hint</summary>

**Hint:** Keep the precondition explicit.

</details>
<!-- END task-13-2 -->

<!-- BEGIN task-13-3 -->
<a id="exercise-13-3"></a>
### 13.3 — Beginner: Die bounds

Roll twenty seeded six-sided dice and check every result is in 1..6.

<details>
<summary>Show a hint</summary>

**Hint:** Bounds are more general than one sample sequence.

</details>
<!-- END task-13-3 -->

[Review this chapter](../textbook/13-balance-menu-and-dice-roller.md)

<a id="intermediate-13"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-13-4 -->
<a id="exercise-13-4"></a>
### 13.4 — Intermediate: Preserve balance

Implement an operation that rejects withdrawal of 101 from 100 and preserves 100.

<details>
<summary>Show a hint</summary>

**Hint:** Check before subtracting.

</details>
<!-- END task-13-4 -->

<!-- BEGIN task-13-5 -->
<a id="exercise-13-5"></a>
### 13.5 — Intermediate: Overflow guard

Reject adding Integer.MAX_VALUE to balance 100 without overflowing.

<details>
<summary>Show a hint</summary>

**Hint:** Compare against max minus current balance.

</details>
<!-- END task-13-5 -->

[Review this chapter](../textbook/13-balance-menu-and-dice-roller.md)

<a id="challenge-13"></a>
## When ready: the challenge

<!-- BEGIN task-13-6 -->
<a id="exercise-13-6"></a>
### 13.6 — Challenge: Command sequence

Process deposit 25, withdraw 40, and invalid withdraw 999 from balance 100; verify final balance 85 and two accepted operations.

<details>
<summary>Show a hint</summary>

**Hint:** Validate each transition and count only accepted changes.

</details>
<!-- END task-13-6 -->

<a id="discussion-13"></a>
## Discuss after practice

- Should a rejected withdrawal of 999 change the balance?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student validates before mutation and separates coordination, calculation and display.

**[Return to this chapter →](../textbook/13-balance-menu-and-dice-roller.md)**
