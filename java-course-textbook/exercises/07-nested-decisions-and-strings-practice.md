<a id="worksheet-07"></a>
# Chapter 07 exercises — Nested decisions and working with text

[← Back to this chapter](../textbook/07-nested-decisions-and-strings.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-07"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-07-1 -->
<a id="exercise-07-1"></a>
### 07.1 — Beginner: Length

Print the length of Prisms.

<details>
<summary>Show a hint</summary>

**Hint:** String length is a method.

</details>
<!-- END task-07-1 -->

<!-- BEGIN task-07-2 -->
<a id="exercise-07-2"></a>
### 07.2 — Beginner: Slice

Extract Pri from Prisms using substring.

<details>
<summary>Show a hint</summary>

**Hint:** The end bound is excluded.

</details>
<!-- END task-07-2 -->

<!-- BEGIN task-07-3 -->
<a id="exercise-07-3"></a>
### 07.3 — Beginner: Equality

Compare two separately constructed strings containing quit by content.

<details>
<summary>Show a hint</summary>

**Hint:** Do not rely on reference identity.

</details>
<!-- END task-07-3 -->

[Review this chapter](../textbook/07-nested-decisions-and-strings.md)

<a id="intermediate-07"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-07-4 -->
<a id="exercise-07-4"></a>
### 07.4 — Intermediate: Delimiter absence

Search the label Mina for @ and report missing without slicing at an invalid index.

<details>
<summary>Show a hint</summary>

**Hint:** indexOf returns a sentinel for absence.

</details>
<!-- END task-07-4 -->

<!-- BEGIN task-07-5 -->
<a id="exercise-07-5"></a>
### 07.5 — Intermediate: Normalize

Strip and lowercase the command padded with spaces: LIST. Use Locale.ROOT.

<details>
<summary>Show a hint</summary>

**Hint:** Store the returned normalized string.

</details>
<!-- END task-07-5 -->

[Review this chapter](../textbook/07-nested-decisions-and-strings.md)

<a id="challenge-07"></a>
## When ready: the challenge

<!-- BEGIN task-07-6 -->
<a id="exercise-07-6"></a>
### 07.6 — Challenge: Safe split

Split name@place only if exactly one @ exists and both pieces are nonempty; reject a@@b.

<details>
<summary>Show a hint</summary>

**Hint:** Compare first and last delimiter positions as well as boundaries.

</details>
<!-- END task-07-6 -->

<a id="discussion-07"></a>
## Discuss after practice

- What does indexOf return when @ is absent? Can that result safely be used for slicing?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can check for a delimiter before slicing and use content equality correctly.

**[Return to this chapter →](../textbook/07-nested-decisions-and-strings.md)**
