<a id="worksheet-12"></a>
# Chapter 12 exercises — Methods, overloads, and scope

[← Back to this chapter](../textbook/12-methods-overloading-and-scope.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-12"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-12-1 -->
<a id="exercise-12-1"></a>
### 12.1 — Beginner: Double value

Write int twice(int x) returning x * 2 and check three maps to six.

<details>
<summary>Show a hint</summary>

**Hint:** Return the computed value.

</details>
<!-- END task-12-1 -->

<!-- BEGIN task-12-2 -->
<a id="exercise-12-2"></a>
### 12.2 — Beginner: Void operation

Write a void method that appends one mark to a supplied StringBuilder.

<details>
<summary>Show a hint</summary>

**Hint:** Void means no result value, not no effect.

</details>
<!-- END task-12-2 -->

<!-- BEGIN task-12-3 -->
<a id="exercise-12-3"></a>
### 12.3 — Beginner: Rectangle helper

Write perimeter(width,height) and check 3,4 gives 14.

<details>
<summary>Show a hint</summary>

**Hint:** Keep console input outside the helper.

</details>
<!-- END task-12-3 -->

[Review this chapter](../textbook/12-methods-overloading-and-scope.md)

<a id="intermediate-12"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-12-4 -->
<a id="exercise-12-4"></a>
### 12.4 — Intermediate: Overload

Overload a label method for int and String and demonstrate both.

<details>
<summary>Show a hint</summary>

**Hint:** Parameter types distinguish signatures.

</details>
<!-- END task-12-4 -->

<!-- BEGIN task-12-5 -->
<a id="exercise-12-5"></a>
### 12.5 — Intermediate: Primitive passing

Write a method that assigns 9 to an int parameter; prove the caller retains 3.

<details>
<summary>Show a hint</summary>

**Hint:** The parameter is a local copy.

</details>
<!-- END task-12-5 -->

[Review this chapter](../textbook/12-methods-overloading-and-scope.md)

<a id="challenge-12"></a>
## When ready: the challenge

<!-- BEGIN task-12-6 -->
<a id="exercise-12-6"></a>
### 12.6 — Challenge: Reference passing

Mutate an array element to 9, then reassign the parameter to a new array; prove the caller sees the mutation but retains its original array.

<details>
<summary>Show a hint</summary>

**Hint:** Separate object mutation from local reference assignment.

</details>
<!-- END task-12-6 -->

<a id="discussion-12"></a>
## Discuss after practice

- Does assigning a new parameter value affect the caller in the same way as mutating an array element?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can explain parameters, returns, overloading, scope and Java pass-by-value.

**[Return to this chapter →](../textbook/12-methods-overloading-and-scope.md)**
