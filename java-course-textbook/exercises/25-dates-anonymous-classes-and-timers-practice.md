<a id="worksheet-25"></a>
# Chapter 25 exercises — Dates, anonymous classes, and scheduled tasks

[← Back to this chapter](../textbook/25-dates-anonymous-classes-and-timers.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-25"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-25-1 -->
<a id="exercise-25-1"></a>
### 25.1 — Beginner: Tomorrow

Add one day to 2026-11-14.

<details>
<summary>Show a hint</summary>

**Hint:** Date objects are immutable.

</details>
<!-- END task-25-1 -->

<!-- BEGIN task-25-2 -->
<a id="exercise-25-2"></a>
### 25.2 — Beginner: Pattern

Format 2026-11-14 15:30 as 2026/11/14 15:30.

<details>
<summary>Show a hint</summary>

**Hint:** Distinguish MM and mm.

</details>
<!-- END task-25-2 -->

<!-- BEGIN task-25-3 -->
<a id="exercise-25-3"></a>
### 25.3 — Beginner: Fixed now

Use a fixed UTC Clock at 2026-11-14T15:30:00Z and verify LocalTime 15:30.

<details>
<summary>Show a hint</summary>

**Hint:** Supply the clock to now.

</details>
<!-- END task-25-3 -->

[Review this chapter](../textbook/25-dates-anonymous-classes-and-timers.md)

<a id="intermediate-25"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-25-4 -->
<a id="exercise-25-4"></a>
### 25.4 — Intermediate: Anonymous behavior

Create an anonymous Runnable that appends ready to a StringBuilder and invoke it directly.

<details>
<summary>Show a hint</summary>

**Hint:** Direct run is an ordinary call, not a new thread.

</details>
<!-- END task-25-4 -->

<!-- BEGIN task-25-5 -->
<a id="exercise-25-5"></a>
### 25.5 — Intermediate: Finite sequence

Produce countdown text 3 2 1 Done with a state counter and explain the timer cancellation point.

<details>
<summary>Show a hint</summary>

**Hint:** Separate sequence logic from actual callback timing.

</details>
<!-- END task-25-5 -->

[Review this chapter](../textbook/25-dates-anonymous-classes-and-timers.md)

<a id="challenge-25"></a>
## When ready: the challenge

<!-- BEGIN task-25-6 -->
<a id="exercise-25-6"></a>
### 25.6 — Challenge: Cancel scheduled work

Schedule a task, wait for one recorded execution with a latch, cancel the timer in finally, and assert the task ran within a generous bound.

<details>
<summary>Show a hint</summary>

**Hint (supplement):** A CountDownLatch initialized to one is signalled by countDown(); await(timeout, unit) waits for that signal. Use it to observe completion rather than expecting an exact sleep duration. The java.util.concurrent package supplies it.

</details>
<!-- END task-25-6 -->

<a id="discussion-25"></a>
## Discuss after practice

- Why can Timer keep printing after main returns? What happens without cancel?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student chooses time types and explains anonymous-class state and explicit timer shutdown.

**[Return to this chapter →](../textbook/25-dates-anonymous-classes-and-timers.md)**
