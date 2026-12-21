<a id="worksheet-10"></a>
# Chapter 10 exercises — While loops and a guessing game

[← Back to this chapter](../textbook/10-while-loops-and-guessing-game.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-10"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-10-1 -->
<a id="exercise-10-1"></a>
### 10.1 — Beginner: Count up

Use while to produce 1, 2, 3.

<details>
<summary>Show a hint</summary>

**Hint:** Initialize, test, update.

</details>
<!-- END task-10-1 -->

<!-- BEGIN task-10-2 -->
<a id="exercise-10-2"></a>
### 10.2 — Beginner: Count down

Use while to produce 3, 2, 1.

<details>
<summary>Show a hint</summary>

**Hint:** Make progress toward a false condition.

</details>
<!-- END task-10-2 -->

<!-- BEGIN task-10-3 -->
<a id="exercise-10-3"></a>
### 10.3 — Beginner: One do-while

Demonstrate one body execution even with an initially false continuation condition.

<details>
<summary>Show a hint</summary>

**Hint:** The test comes after the body.

</details>
<!-- END task-10-3 -->

[Review this chapter](../textbook/10-while-loops-and-guessing-game.md)

<a id="intermediate-10"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-10-4 -->
<a id="exercise-10-4"></a>
### 10.4 — Intermediate: Skip invalid

Process guesses 0, 5, 1, accepting only 1..10; count valid entries.

<details>
<summary>Show a hint</summary>

**Hint:** Validate before incrementing.

</details>
<!-- END task-10-4 -->

<!-- BEGIN task-10-5 -->
<a id="exercise-10-5"></a>
### 10.5 — Intermediate: Sentinel sum

Read integers 3, 4, -1 and stop at sentinel -1, excluding it from the sum.

<details>
<summary>Show a hint</summary>

**Hint:** The sentinel controls termination, not data.

</details>
<!-- END task-10-5 -->

[Review this chapter](../textbook/10-while-loops-and-guessing-game.md)

<a id="challenge-10"></a>
## When ready: the challenge

<!-- BEGIN task-10-6 -->
<a id="exercise-10-6"></a>
### 10.6 — Challenge: Bounded guessing

For secret 4 and at most three valid guesses, process 0, 2, 4. Reject out-of-range input and report two valid attempts and success.

<details>
<summary>Show a hint</summary>

**Hint:** Track attempt count separately from the success flag.

</details>
<!-- END task-10-6 -->

<a id="discussion-10"></a>
## Discuss after practice

- Should rejecting zero increase attempts? When is the next loop condition checked?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student can explain progress and the distinct success, attempt-limit and EOF exits.

**[Return to this chapter →](../textbook/10-while-loops-and-guessing-game.md)**
