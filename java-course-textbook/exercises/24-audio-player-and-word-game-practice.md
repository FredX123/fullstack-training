<a id="worksheet-24"></a>
# Chapter 24 exercises — File-backed games and desktop audio

[← Back to this chapter](../textbook/24-audio-player-and-word-game.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-24"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-24-1 -->
<a id="exercise-24-1"></a>
### 24.1 — Beginner: Mask

Create the mask p____ for prism after guess p.

<details>
<summary>Show a hint</summary>

**Hint:** Render every secret position.

</details>
<!-- END task-24-1 -->

<!-- BEGIN task-24-2 -->
<a id="exercise-24-2"></a>
### 24.2 — Beginner: Repeated letters

Render all a positions in banana as _a_a_a.

<details>
<summary>Show a hint</summary>

**Hint:** Do not stop at the first matching index.

</details>
<!-- END task-24-2 -->

<!-- BEGIN task-24-3 -->
<a id="exercise-24-3"></a>
### 24.3 — Beginner: One-letter input

Accept a and reject ab under an ASCII lowercase single-letter contract.

<details>
<summary>Show a hint</summary>

**Hint:** The entire input must match the rule.

</details>
<!-- END task-24-3 -->

[Review this chapter](../textbook/24-audio-player-and-word-game.md)

<a id="intermediate-24"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-24-4 -->
<a id="exercise-24-4"></a>
### 24.4 — Intermediate: Repeated guess

Record a guessed letter only once and avoid a second miss for the same wrong letter.

<details>
<summary>Show a hint</summary>

**Hint:** Check membership before mutation.

</details>
<!-- END task-24-4 -->

<!-- BEGIN task-24-5 -->
<a id="exercise-24-5"></a>
### 24.5 — Intermediate: Word filtering

Filter blank, 123, and Prism to one normalized valid word prism.

<details>
<summary>Show a hint</summary>

**Hint:** Normalize before checking [a-z]+.

</details>
<!-- END task-24-5 -->

[Review this chapter](../textbook/24-audio-player-and-word-game.md)

<a id="challenge-24"></a>
## When ready: the challenge

<!-- BEGIN task-24-6 -->
<a id="exercise-24-6"></a>
### 24.6 — Challenge: Audio lifecycle model

Build a device-free player-state model with play, stop, reset, close; reject play after close and verify reset moves position to zero. Explain what this test cannot prove.

<details>
<summary>Show a hint</summary>

**Hint:** Test the command policy separately from actual sound hardware.

</details>
<!-- END task-24-6 -->

<a id="discussion-24"></a>
## Discuss after practice

- Should repeating the same wrong letter cost another attempt? Does successful decoding prove anyone heard sound?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student separates device-dependent behavior from pure logic and explains resource lifetime and duplicate-input rules.

**[Return to this chapter →](../textbook/24-audio-player-and-word-game.md)**
