<a id="worksheet-28"></a>
# Chapter 28 exercises — Final project: a small alarm clock

[← Back to this chapter](../textbook/28-alarm-clock-project.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-28"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-28-1 -->
<a id="exercise-28-1"></a>
### 28.1 — Beginner: Strict time

Parse 15:30:00 and reject 25:00:00.

<details>
<summary>Show a hint</summary>

**Hint:** Use a strict DateTimeFormatter.

</details>
<!-- END task-28-1 -->

<!-- BEGIN task-28-2 -->
<a id="exercise-28-2"></a>
### 28.2 — Beginner: Future target

With fixed UTC now 15:30:00 on 2026-11-14, calculate five seconds until 15:30:05.

<details>
<summary>Show a hint</summary>

**Hint:** Connect a local request to a date and zone.

</details>
<!-- END task-28-2 -->

<!-- BEGIN task-28-3 -->
<a id="exercise-28-3"></a>
### 28.3 — Beginner: Next day

Under the same clock, choose tomorrow for requested time 15:29:00.

<details>
<summary>Show a hint</summary>

**Hint:** Compare full instants, not just the minute field.

</details>
<!-- END task-28-3 -->

[Review this chapter](../textbook/28-alarm-clock-project.md)

<a id="intermediate-28"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-28-4 -->
<a id="exercise-28-4"></a>
### 28.4 — Intermediate: Equal time

Define equal requested time as tomorrow and verify 86400 seconds in UTC.

<details>
<summary>Show a hint</summary>

**Hint:** Use an explicit equality policy.

</details>
<!-- END task-28-4 -->

<!-- BEGIN task-28-5 -->
<a id="exercise-28-5"></a>
### 28.5 — Intermediate: Cancellation boundary

Represent waiting and cancelled states and prove cancellation prevents a later ring transition.

<details>
<summary>Show a hint</summary>

**Hint:** Check cancellation before changing to ringing.

</details>
<!-- END task-28-5 -->

[Review this chapter](../textbook/28-alarm-clock-project.md)

<a id="challenge-28"></a>
## When ready: the challenge

<!-- BEGIN task-28-6 -->
<a id="exercise-28-6"></a>
### 28.6 — Challenge: Resource-safe alarm core

Implement a device-free AutoCloseable alarm output; open it, signal once, cancel/close, and prove closure even when the signal throws. State which manual audio checks remain.

<details>
<summary>Show a hint</summary>

**Hint:** Separate clock, state, and resource responsibilities.

</details>
<!-- END task-28-6 -->

<a id="discussion-28"></a>
## Discuss after practice

- If the requested time equals now, should it ring immediately or tomorrow? Who requests cancellation and who closes resources?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student explains parse → target → wait → ring/cancel → close and states the time-zone and device limits.

**[Return to this chapter →](../textbook/28-alarm-clock-project.md)**
