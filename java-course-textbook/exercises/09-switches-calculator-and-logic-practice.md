<a id="worksheet-09"></a>
# Chapter 09 exercises — Switches, calculators, and combined conditions

[← Back to this chapter](../textbook/09-switches-calculator-and-logic.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-09"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-09-1 -->
<a id="exercise-09-1"></a>
### 09.1 — Beginner: Arrow choice

Use an arrow switch to map command help to Help, with Unknown as the default.

<details>
<summary>Show a hint</summary>

**Hint:** Each arrow rule handles one choice.

</details>
<!-- END task-09-1 -->

<!-- BEGIN task-09-2 -->
<a id="exercise-09-2"></a>
### 09.2 — Beginner: AND range

Check that 15 lies in the inclusive range 10..20.

<details>
<summary>Show a hint</summary>

**Hint:** Both bounds must hold.

</details>
<!-- END task-09-2 -->

<!-- BEGIN task-09-3 -->
<a id="exercise-09-3"></a>
### 09.3 — Beginner: Outside range

Check that 25 is outside 10..20.

<details>
<summary>Show a hint</summary>

**Hint:** Either outside boundary is enough.

</details>
<!-- END task-09-3 -->

[Review this chapter](../textbook/09-switches-calculator-and-logic.md)

<a id="intermediate-09"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-09-4 -->
<a id="exercise-09-4"></a>
### 09.4 — Intermediate: Division guard

Reject division by zero while allowing addition of zero.

<details>
<summary>Show a hint</summary>

**Hint:** Combine operator equality with the divisor test.

</details>
<!-- END task-09-4 -->

<!-- BEGIN task-09-5 -->
<a id="exercise-09-5"></a>
### 09.5 — Intermediate: Short circuit

Safely test whether a possibly null string is nonblank; check null and ok.

<details>
<summary>Show a hint</summary>

**Hint:** Put the null guard first.

</details>
<!-- END task-09-5 -->

[Review this chapter](../textbook/09-switches-calculator-and-logic.md)

<a id="challenge-09"></a>
## When ready: the challenge

<!-- BEGIN task-09-6 -->
<a id="exercise-09-6"></a>
### 09.6 — Challenge: Complete calculator

Write an integer calculator program for +, -, *, and /, rejecting unknown operations and zero division. Check every operation. Assume small values that cannot overflow.

<details>
<summary>Show a hint</summary>

**Hint:** Use a switch and explicit preconditions; integer division is intentional.

</details>
<!-- END task-09-6 -->

<a id="discussion-09"></a>
## Discuss after practice

- When right is zero, should every operation be rejected or only division?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can cover every operation and express interval and division guards correctly.

**[Return to this chapter →](../textbook/09-switches-calculator-and-logic.md)**
