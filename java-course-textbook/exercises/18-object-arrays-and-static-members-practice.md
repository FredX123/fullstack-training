<a id="worksheet-18"></a>
# Chapter 18 exercises — Object arrays and class-wide state

[← Back to this chapter](../textbook/18-object-arrays-and-static-members.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-18"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-18-1 -->
<a id="exercise-18-1"></a>
### 18.1 — Beginner: Null slots

Create a three-slot object array and verify all slots initially null.

<details>
<summary>Show a hint</summary>

**Hint:** Array creation does not call element constructors.

</details>
<!-- END task-18-1 -->

<!-- BEGIN task-18-2 -->
<a id="exercise-18-2"></a>
### 18.2 — Beginner: Populate slot

Create one object and place it at index one; count non-null slots.

<details>
<summary>Show a hint</summary>

**Hint:** Initialize an element explicitly.

</details>
<!-- END task-18-2 -->

<!-- BEGIN task-18-3 -->
<a id="exercise-18-3"></a>
### 18.3 — Beginner: Static count

Count two constructor calls using a static field.

<details>
<summary>Show a hint</summary>

**Hint:** Increment in the constructor.

</details>
<!-- END task-18-3 -->

[Review this chapter](../textbook/18-object-arrays-and-static-members.md)

<a id="intermediate-18"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-18-4 -->
<a id="exercise-18-4"></a>
### 18.4 — Intermediate: Instance state

Give two objects separate visit fields and update only one.

<details>
<summary>Show a hint</summary>

**Hint:** Static and instance fields have different owners.

</details>
<!-- END task-18-4 -->

<!-- BEGIN task-18-5 -->
<a id="exercise-18-5"></a>
### 18.5 — Intermediate: Duplicate reference

Put the same object in two array positions and show a mutation visible through both.

<details>
<summary>Show a hint</summary>

**Hint:** Positions need not identify distinct objects.

</details>
<!-- END task-18-5 -->

[Review this chapter](../textbook/18-object-arrays-and-static-members.md)

<a id="challenge-18"></a>
## When ready: the challenge

<!-- BEGIN task-18-6 -->
<a id="exercise-18-6"></a>
### 18.6 — Challenge: Slot replacement

Replace each null element using an indexed loop; explain why reassigning an enhanced-for local would fail.

<details>
<summary>Show a hint</summary>

**Hint:** Assign to array[index], not only to the iteration variable.

</details>
<!-- END task-18-6 -->

<a id="discussion-18"></a>
## Discuss after practice

- Does new Badge[3] already call the Badge constructor three times?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student distinguishes capacity from existing objects and explains static versus instance ownership.

**[Return to this chapter →](../textbook/18-object-arrays-and-static-members.md)**
