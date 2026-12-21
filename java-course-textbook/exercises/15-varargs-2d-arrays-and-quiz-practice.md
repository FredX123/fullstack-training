<a id="worksheet-15"></a>
# Chapter 15 exercises — Varargs, two-dimensional arrays, and quizzes

[← Back to this chapter](../textbook/15-varargs-2d-arrays-and-quiz.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-15"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-15-1 -->
<a id="exercise-15-1"></a>
### 15.1 — Beginner: Empty varargs

Write a total varargs method and check the empty call returns zero.

<details>
<summary>Show a hint</summary>

**Hint:** Use an additive accumulator.

</details>
<!-- END task-15-1 -->

<!-- BEGIN task-15-2 -->
<a id="exercise-15-2"></a>
### 15.2 — Beginner: Three scores

Use that method to total 1,0,1.

<details>
<summary>Show a hint</summary>

**Hint:** Varargs is an array inside the method.

</details>
<!-- END task-15-2 -->

<!-- BEGIN task-15-3 -->
<a id="exercise-15-3"></a>
### 15.3 — Beginner: Grid access

Read the value at row 1, column 0 of {{1,2},{3}}.

<details>
<summary>Show a hint</summary>

**Hint:** Choose the row before the element.

</details>
<!-- END task-15-3 -->

[Review this chapter](../textbook/15-varargs-2d-arrays-and-quiz.md)

<a id="intermediate-15"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-15-4 -->
<a id="exercise-15-4"></a>
### 15.4 — Intermediate: Ragged sum

Sum every entry of {{1,2},{3}} without assuming equal row lengths.

<details>
<summary>Show a hint</summary>

**Hint:** Use each row independently.

</details>
<!-- END task-15-4 -->

<!-- BEGIN task-15-5 -->
<a id="exercise-15-5"></a>
### 15.5 — Intermediate: Quiz grade

Compare guesses {1,1} to answers {1,2} and return one correct answer.

<details>
<summary>Show a hint</summary>

**Hint:** Keep the arrays aligned and equal-length.

</details>
<!-- END task-15-5 -->

[Review this chapter](../textbook/15-varargs-2d-arrays-and-quiz.md)

<a id="challenge-15"></a>
## When ready: the challenge

<!-- BEGIN task-15-6 -->
<a id="exercise-15-6"></a>
### 15.6 — Challenge: Safe percentage

Return zero percent for an empty quiz by explicit policy, otherwise calculate a double percentage; check 1 of 2 is 50.

<details>
<summary>Show a hint</summary>

**Hint:** Guard the denominator and avoid integer division.

</details>
<!-- END task-15-6 -->

<a id="discussion-15"></a>
## Discuss after practice

- Displayed choices start at one while indices start at zero. Where should that conversion happen?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can use varargs, traverse each row by its own length and preserve quiz-data consistency.

**[Return to this chapter →](../textbook/15-varargs-2d-arrays-and-quiz.md)**
