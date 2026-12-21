<a id="worksheet-26"></a>
# Chapter 26 exercises — Generic types, maps, and enums

[← Back to this chapter](../textbook/26-generics-maps-and-enums.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-26"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-26-1 -->
<a id="exercise-26-1"></a>
### 26.1 — Beginner: Typed box

Create Box<String> holding light and retrieve it without a cast.

<details>
<summary>Show a hint</summary>

**Hint:** Return the type parameter.

</details>
<!-- END task-26-1 -->

<!-- BEGIN task-26-2 -->
<a id="exercise-26-2"></a>
### 26.2 — Beginner: Key replacement

Put x=1 then x=2 into a map and verify size one, value two.

<details>
<summary>Show a hint</summary>

**Hint:** Equal keys replace mappings.

</details>
<!-- END task-26-2 -->

<!-- BEGIN task-26-3 -->
<a id="exercise-26-3"></a>
### 26.3 — Beginner: Unique set

Add light twice and sound once to a set; verify two distinct values.

<details>
<summary>Show a hint</summary>

**Hint:** Sets represent uniqueness.

</details>
<!-- END task-26-3 -->

[Review this chapter](../textbook/26-generics-maps-and-enums.md)

<a id="intermediate-26"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-26-4 -->
<a id="exercise-26-4"></a>
### 26.4 — Intermediate: Frequency

Count a,b,a into a map and check a=2 and b=1.

<details>
<summary>Show a hint</summary>

**Hint:** Read default zero then increment.

</details>
<!-- END task-26-4 -->

<!-- BEGIN task-26-5 -->
<a id="exercise-26-5"></a>
### 26.5 — Intermediate: Enum action

Declare OPEN and CLOSED; switch to admit or decline.

<details>
<summary>Show a hint</summary>

**Hint:** Use constants rather than free-form strings.

</details>
<!-- END task-26-5 -->

[Review this chapter](../textbook/26-generics-maps-and-enums.md)

<a id="challenge-26"></a>
## When ready: the challenge

<!-- BEGIN task-26-6 -->
<a id="exercise-26-6"></a>
### 26.6 — Challenge: Stable display

Produce a sorted textual frequency report regardless of HashMap iteration order.

<details>
<summary>Show a hint</summary>

**Hint:** Sort keys separately or choose an ordered map deliberately.

</details>
<!-- END task-26-6 -->

<a id="discussion-26"></a>
## Discuss after practice

- Does putting an existing key increase map size? Why does sorted display not prove HashMap has sorted storage?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student chooses structures for ordering, uniqueness and keyed lookup and explains generics and enums.

**[Return to this chapter →](../textbook/26-generics-maps-and-enums.md)**
