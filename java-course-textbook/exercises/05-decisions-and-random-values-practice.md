<a id="worksheet-05"></a>
# Chapter 05 exercises — Decisions and random values

[← Back to this chapter](../textbook/05-decisions-and-random-values.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-05"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-05-1 -->
<a id="exercise-05-1"></a>
### 05.1 — Beginner: Adult check

For age 18, print adult when age is at least 18, otherwise minor.

<details>
<summary>Show a hint</summary>

**Hint:** Boundary wording determines the comparison.

</details>
<!-- END task-05-1 -->

<!-- BEGIN task-05-2 -->
<a id="exercise-05-2"></a>
### 05.2 — Beginner: Negative check

For -1, print invalid; for zero or larger, print valid.

<details>
<summary>Show a hint</summary>

**Hint:** Reject the negative range explicitly.

</details>
<!-- END task-05-2 -->

<!-- BEGIN task-05-3 -->
<a id="exercise-05-3"></a>
### 05.3 — Beginner: Fixed draw

Generate a seeded Random(42) integer from one through six.

<details>
<summary>Show a hint</summary>

**Hint:** The upper bound is exclusive.

</details>
<!-- END task-05-3 -->

[Review this chapter](../textbook/05-decisions-and-random-values.md)

<a id="intermediate-05"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-05-4 -->
<a id="exercise-05-4"></a>
### 05.4 — Intermediate: Category boundary

Classify 11 and 12 as child if below 12, otherwise standard.

<details>
<summary>Show a hint</summary>

**Hint:** Check both sides of the threshold.

</details>
<!-- END task-05-4 -->

<!-- BEGIN task-05-5 -->
<a id="exercise-05-5"></a>
### 05.5 — Intermediate: Separate decisions

With student=true and member=true, start at 100 and independently subtract 10 and 5.

<details>
<summary>Show a hint</summary>

**Hint:** Independent discounts should not use an exclusive else-if chain.

</details>
<!-- END task-05-5 -->

[Review this chapter](../textbook/05-decisions-and-random-values.md)

<a id="challenge-05"></a>
## When ready: the challenge

<!-- BEGIN task-05-6 -->
<a id="exercise-05-6"></a>
### 05.6 — Challenge: Exhaustive categories

Implement category logic for negative, below 12, 12 through 64, and at least 65; check -1, 11, 12, 64, and 65.

<details>
<summary>Show a hint</summary>

**Hint:** Order rejection before ordinary categories.

</details>
<!-- END task-05-6 -->

<a id="discussion-05"></a>
## Discuss after practice

- If the else-if order changes, could a negative age be classified as a child?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can choose boundary checks and explain random ranges and fixed seeds.

**[Return to this chapter →](../textbook/05-decisions-and-random-values.md)**
