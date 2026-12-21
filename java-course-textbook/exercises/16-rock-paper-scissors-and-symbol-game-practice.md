<a id="worksheet-16"></a>
# Chapter 16 exercises — Games that combine methods, arrays, and decisions

[← Back to this chapter](../textbook/16-rock-paper-scissors-and-symbol-game.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-16"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-16-1 -->
<a id="exercise-16-1"></a>
### 16.1 — Beginner: Draw rule

Write an outcome helper returning draw for rock versus rock.

<details>
<summary>Show a hint</summary>

**Hint:** Equality precedes win/loss rules.

</details>
<!-- END task-16-1 -->

<!-- BEGIN task-16-2 -->
<a id="exercise-16-2"></a>
### 16.2 — Beginner: Winning rule

Return win for rock versus scissors.

<details>
<summary>Show a hint</summary>

**Hint:** Enumerate all three winning pairs.

</details>
<!-- END task-16-2 -->

<!-- BEGIN task-16-3 -->
<a id="exercise-16-3"></a>
### 16.3 — Beginner: Triple payout

For a bet of 2 and three equal symbols, return gross payout 10.

<details>
<summary>Show a hint</summary>

**Hint:** Check the strongest match first.

</details>
<!-- END task-16-3 -->

[Review this chapter](../textbook/16-rock-paper-scissors-and-symbol-game.md)

<a id="intermediate-16"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-16-4 -->
<a id="exercise-16-4"></a>
### 16.4 — Intermediate: Nonadjacent pair

Return gross payout 4 for {sun,moon,sun} at bet 2.

<details>
<summary>Show a hint</summary>

**Hint:** Include positions zero and two.

</details>
<!-- END task-16-4 -->

<!-- BEGIN task-16-5 -->
<a id="exercise-16-5"></a>
### 16.5 — Intermediate: Balance transition

From balance 20, stake 5 with gross payout 10 and verify the new balance is 25.

<details>
<summary>Show a hint</summary>

**Hint:** Subtract stake before adding payout.

</details>
<!-- END task-16-5 -->

[Review this chapter](../textbook/16-rock-paper-scissors-and-symbol-game.md)

<a id="challenge-16"></a>
## When ready: the challenge

<!-- BEGIN task-16-6 -->
<a id="exercise-16-6"></a>
### 16.6 — Challenge: All game pairings

Check all nine rock-paper-scissors pairings, expecting three wins, three losses, and three draws.

<details>
<summary>Show a hint</summary>

**Hint:** Use a complete rule table, not lucky random runs.

</details>
<!-- END task-16-6 -->

<a id="discussion-16"></a>
## Discuss after practice

- With balance 20, stake 5 and gross payout 10, what is the new balance? Why not simply add ten?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student separates generation from evaluation and explains gross payout, net change and balance updates.

**[Return to this chapter →](../textbook/16-rock-paper-scissors-and-symbol-game.md)**
