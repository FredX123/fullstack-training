<a id="worksheet-21"></a>
# Chapter 21 exercises — Encapsulation and object relationships

[← Back to this chapter](../textbook/21-encapsulation-aggregation-and-composition.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-21"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-21-1 -->
<a id="exercise-21-1"></a>
### 21.1 — Beginner: Positive invariant

Create a Capacity object rejecting zero and accepting two.

<details>
<summary>Show a hint</summary>

**Hint:** Validate in the constructor.

</details>
<!-- END task-21-1 -->

<!-- BEGIN task-21-2 -->
<a id="exercise-21-2"></a>
### 21.2 — Beginner: Read-only label

Expose a label getter without a setter.

<details>
<summary>Show a hint</summary>

**Hint:** Keep the field private and final.

</details>
<!-- END task-21-2 -->

<!-- BEGIN task-21-3 -->
<a id="exercise-21-3"></a>
### 21.3 — Beginner: Rejected mutation

Reject setting a capacity of zero and prove the old value remains two.

<details>
<summary>Show a hint</summary>

**Hint:** Validate before assignment.

</details>
<!-- END task-21-3 -->

[Review this chapter](../textbook/21-encapsulation-aggregation-and-composition.md)

<a id="intermediate-21"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-21-4 -->
<a id="exercise-21-4"></a>
### 21.4 — Intermediate: Shallow copy

Clone an input array in a container; prove replacing the original slot does not change membership.

<details>
<summary>Show a hint</summary>

**Hint:** Copy the array structure.

</details>
<!-- END task-21-4 -->

<!-- BEGIN task-21-5 -->
<a id="exercise-21-5"></a>
### 21.5 — Intermediate: Shared element

After a shallow array copy, mutate an element object and show both arrays see it.

<details>
<summary>Show a hint</summary>

**Hint:** References inside the copy are still shared.

</details>
<!-- END task-21-5 -->

[Review this chapter](../textbook/21-encapsulation-aggregation-and-composition.md)

<a id="challenge-21"></a>
## When ready: the challenge

<!-- BEGIN task-21-6 -->
<a id="exercise-21-6"></a>
### 21.6 — Challenge: Composition boundary

Create an owned private part inside an owner and expose only an action returning on; do not return the part reference.

<details>
<summary>Show a hint</summary>

**Hint:** Construction and visibility express the ownership intent.

</details>
<!-- END task-21-6 -->

<a id="discussion-21"></a>
## Discuss after practice

- After cloning an array, how does replacing an original slot differ from mutating a shared element?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student protects state with controlled operations and accurately explains shallow copies and object relationships.

**[Return to this chapter →](../textbook/21-encapsulation-aggregation-and-composition.md)**
