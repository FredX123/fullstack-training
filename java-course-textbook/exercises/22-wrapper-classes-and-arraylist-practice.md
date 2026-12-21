<a id="worksheet-22"></a>
# Chapter 22 exercises — Wrappers and resizable lists

[← Back to this chapter](../textbook/22-wrapper-classes-and-arraylist.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-22"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-22-1 -->
<a id="exercise-22-1"></a>
### 22.1 — Beginner: Parse number

Parse 12 as an int and add one.

<details>
<summary>Show a hint</summary>

**Hint:** Parsing differs from casting.

</details>
<!-- END task-22-1 -->

<!-- BEGIN task-22-2 -->
<a id="exercise-22-2"></a>
### 22.2 — Beginner: List addition

Create a mutable List<Integer>, add 2 and 3, and total them.

<details>
<summary>Show a hint</summary>

**Hint:** Generic elements use a wrapper type.

</details>
<!-- END task-22-2 -->

<!-- BEGIN task-22-3 -->
<a id="exercise-22-3"></a>
### 22.3 — Beginner: Replace

Replace index zero of [2,3] with 7.

<details>
<summary>Show a hint</summary>

**Hint:** set requires an existing position.

</details>
<!-- END task-22-3 -->

[Review this chapter](../textbook/22-wrapper-classes-and-arraylist.md)

<a id="intermediate-22"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-22-4 -->
<a id="exercise-22-4"></a>
### 22.4 — Intermediate: Remove value

From [1,2,1], remove the first value 1 rather than index one.

<details>
<summary>Show a hint</summary>

**Hint:** Choose the wrapper argument overload.

</details>
<!-- END task-22-4 -->

<!-- BEGIN task-22-5 -->
<a id="exercise-22-5"></a>
### 22.5 — Intermediate: Null unboxing

Detect a null Integer before unboxing and use a documented fallback zero.

<details>
<summary>Show a hint</summary>

**Hint:** Guard the reference first.

</details>
<!-- END task-22-5 -->

[Review this chapter](../textbook/22-wrapper-classes-and-arraylist.md)

<a id="challenge-22"></a>
## When ready: the challenge

<!-- BEGIN task-22-6 -->
<a id="exercise-22-6"></a>
### 22.6 — Challenge: Safe removal

Remove all even values from [1,2,3,4] without mutating through an enhanced-for traversal.

<details>
<summary>Show a hint</summary>

**Hint:** Use a supported removal operation such as removeIf.

</details>
<!-- END task-22-6 -->

<a id="discussion-22"></a>
## Discuss after practice

- Does remove(1) remove the value one or the element at position one? How can the intended overload be explicit?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student selects the intended removal operation and explains wrappers, size and mutation restrictions.

**[Return to this chapter →](../textbook/22-wrapper-classes-and-arraylist.md)**
