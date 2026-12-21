<a id="worksheet-14"></a>
# Chapter 14 exercises — Arrays, input, and linear search

[← Back to this chapter](../textbook/14-arrays-input-and-linear-search.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-14"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-14-1 -->
<a id="exercise-14-1"></a>
### 14.1 — Beginner: Array total

Sum int array {2,3,5}.

<details>
<summary>Show a hint</summary>

**Hint:** Traverse every valid position.

</details>
<!-- END task-14-1 -->

<!-- BEGIN task-14-2 -->
<a id="exercise-14-2"></a>
### 14.2 — Beginner: First element

Read the first element of {7,8}, guarding an empty array separately.

<details>
<summary>Show a hint</summary>

**Hint:** Length zero has no index zero.

</details>
<!-- END task-14-2 -->

<!-- BEGIN task-14-3 -->
<a id="exercise-14-3"></a>
### 14.3 — Beginner: Copy behavior

Assign one int-array reference to another and demonstrate a shared element change.

<details>
<summary>Show a hint</summary>

**Hint:** Reference assignment does not copy elements.

</details>
<!-- END task-14-3 -->

[Review this chapter](../textbook/14-arrays-input-and-linear-search.md)

<a id="intermediate-14"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-14-4 -->
<a id="exercise-14-4"></a>
### 14.4 — Intermediate: Find first

Return the first index of target 3 in {3,1,3}.

<details>
<summary>Show a hint</summary>

**Hint:** Return as soon as a match is found.

</details>
<!-- END task-14-4 -->

<!-- BEGIN task-14-5 -->
<a id="exercise-14-5"></a>
### 14.5 — Intermediate: Absent empty

Return -1 for a search of an empty array and an absent target.

<details>
<summary>Show a hint</summary>

**Hint:** Place the absence return after traversal.

</details>
<!-- END task-14-5 -->

[Review this chapter](../textbook/14-arrays-input-and-linear-search.md)

<a id="challenge-14"></a>
## When ready: the challenge

<!-- BEGIN task-14-6 -->
<a id="exercise-14-6"></a>
### 14.6 — Challenge: Find last

Return the final index of 3 in {3,1,3}, and -1 when absent.

<details>
<summary>Show a hint</summary>

**Hint:** Record a match but continue searching.

</details>
<!-- END task-14-6 -->

<a id="discussion-14"></a>
## Discuss after practice

- How many search-body executions occur for an empty array? May an absent result be used directly as an index?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can fill an array, handle empty and absent cases, and distinguish position from identity.

**[Return to this chapter →](../textbook/14-arrays-input-and-linear-search.md)**
