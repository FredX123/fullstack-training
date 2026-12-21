<a id="worksheet-27"></a>
# Chapter 27 exercises — Threads and concurrent work

[← Back to this chapter](../textbook/27-threads-and-concurrent-work.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-27"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-27-1 -->
<a id="exercise-27-1"></a>
### 27.1 — Beginner: Runnable call

Use a Runnable to append work and call run directly; explain which thread performs it.

<details>
<summary>Show a hint</summary>

**Hint:** run alone does not start another thread.

</details>
<!-- END task-27-1 -->

<!-- BEGIN task-27-2 -->
<a id="exercise-27-2"></a>
### 27.2 — Beginner: Start and join

Start a worker setting one result, join, then verify the result.

<details>
<summary>Show a hint</summary>

**Hint:** Observe shared output after completion.

</details>
<!-- END task-27-2 -->

<!-- BEGIN task-27-3 -->
<a id="exercise-27-3"></a>
### 27.3 — Beginner: Two workers

Run two independent calculations, join both, and verify their sum.

<details>
<summary>Show a hint</summary>

**Hint:** Store each result independently.

</details>
<!-- END task-27-3 -->

[Review this chapter](../textbook/27-threads-and-concurrent-work.md)

<a id="intermediate-27"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-27-4 -->
<a id="exercise-27-4"></a>
### 27.4 — Intermediate: Safe counter

Have two threads perform 1000 synchronized increments each and assert 2000.

<details>
<summary>Show a hint</summary>

**Hint:** Protect the whole update.

</details>
<!-- END task-27-4 -->

<!-- BEGIN task-27-5 -->
<a id="exercise-27-5"></a>
### 27.5 — Intermediate: Interruption

Start a sleeping worker, interrupt it, join with a bound, and assert it is no longer alive.

<details>
<summary>Show a hint</summary>

**Hint:** Respond to InterruptedException and preserve status when appropriate.

</details>
<!-- END task-27-5 -->

[Review this chapter](../textbook/27-threads-and-concurrent-work.md)

<a id="challenge-27"></a>
## When ready: the challenge

<!-- BEGIN task-27-6 -->
<a id="exercise-27-6"></a>
### 27.6 — Challenge: Failure propagation

Have a worker capture a failure into an AtomicReference, join, and have the main thread report the failure explicitly.

<details>
<summary>Show a hint</summary>

**Hint:** A worker exception is not automatically thrown by join.

</details>
<!-- END task-27-6 -->

<a id="discussion-27"></a>
## Discuss after practice

- Why can uncoordinated count++ lose updates? Does sleep prove another thread completed?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student explains waiting for completion, protecting shared updates and cooperative cancellation without promising scheduling order.

**[Return to this chapter →](../textbook/27-threads-and-concurrent-work.md)**
