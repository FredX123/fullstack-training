<a id="chapter-11"></a>

# Chapter 11 — Counted loops and nested repetition

<!-- BEGIN classroom -->
[Previous: While loops and a guessing game](10-while-loops-and-guessing-game.md) · [Course index](../README.md) · [Next: Methods, overloads, and scope](12-methods-overloading-and-scope.md)

[Topics](#topics-and-examples) · [Examples](#example-seatgrid) · **[Student worksheet](../exercises/11-for-loops-and-nested-repetition-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-11"></a>
**Prerequisites:** The student can trace a while condition and counter update.

**Prepare for this chapter:**

- Open [SeatGrid.java](../examples/11-for-loops-and-nested-repetition/SeatGrid.java) and draw a small two-by-three grid.
- Prepare to compare the scopes of continue, break and return.

**Prediction question:** “Does an inner continue skip one seat or the whole outer row?”

<a id="route-11"></a>
## Topics and examples

- [Make the counter's lifecycle visible](#make-the-counters-lifecycle-visible)
- [Stop the loop or skip the current iteration](#stop-the-loop-or-skip-the-current-iteration)
- [A loop inside another loop](#a-loop-inside-another-loop)
- [Count the work and test the empty case](#count-the-work-and-test-the-empty-case)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| SeatGrid | [View example](#example-seatgrid) | [Open source](../examples/11-for-loops-and-nested-repetition/SeatGrid.java) |

**Demonstration focus:** Predict coordinates and newlines, then change the excluded column. Trace both counters and the for update on a small grid.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 03:43:33–04:04:27 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapter 10. **Java baseline:** 21.

**Learning goals:**

- for initialization, test, and update.
- break and continue.
- Nested loops and row/column reasoning.
- Off-by-one errors and hand tracing.

**Watch alongside:**

- [03:43:33 — for loops](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=13413s), [matching section](#make-the-counters-lifecycle-visible).
- [03:53:33 — break & continue](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=14013s), [matching section](#stop-the-loop-or-skip-the-current-iteration).
- [03:55:45 — nested loops](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=14145s), [matching section](#a-loop-inside-another-loop).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-11"></a>

<!-- BEGIN lesson-body -->
<a id="video-23"></a>
<a id="topic-11-01"></a>
## Make the counter's lifecycle visible

A basic `for` loop groups initialization, a continuation condition, and an update: `for (int i = 0; i < count; i++)`. Initialization runs once, the condition is checked before every iteration, and the update runs after a normally completed body. This structure is useful when one counter describes repeated work, such as numbering seats or traversing an array.

Starting at zero and testing `< count` yields exactly `count` iterations when count is nonnegative. The sequence is zero through count minus one. Starting at one and testing `<= count` can also yield count iterations, but the values have a different meaning. Choose the version that matches the model. Array positions start at zero; human seat labels may start at one.

The variable declared in a for initializer is scoped to that loop. It is not automatically available afterward. A for loop is not inherently safer or more finite than a while loop: `for (;;) { ... }` has no condition that becomes false, and an incorrect update can prevent progress. Its advantage is making a common repeated-work pattern compact and visible.

<a id="video-24"></a>
<a id="topic-11-02"></a>
## Stop the loop or skip the current iteration

`break` exits the nearest enclosing loop. `continue` skips the rest of the current iteration. In a basic for loop, continue still leads to the update expression before the next condition test. In a while loop, continue goes directly to the condition, so a counter update placed at the bottom of the body can be skipped accidentally.

Use these statements when they simplify a genuine rule: stop searching after a match, skip an excluded item, or end a menu when requested. Excessive jumps make a small loop hard to trace. Sometimes placing the rest of the body inside a clear condition is easier than using several continues.

| Statement | Effect in a basic for loop |
| --- | --- |
| Normal end of body | Update, then test again |
| `continue` | Skip remaining body; update, then test |
| `break` | Exit nearest loop; do not perform its next update |
| `return` | Exit the entire current method |

<a id="video-25"></a>
<a id="topic-11-03"></a>
## A loop inside another loop

Nested loops are useful when each outer item requires several inner operations. A seating grid has rows, and every row has columns. For each row, the inner counter starts again at its initializer. Failing to reset it is a common bug when manually writing the same idea with while loops.

<!-- BEGIN example:11-for-loops-and-nested-repetition/SeatGrid.java -->
<a id="examples-11"></a>

<a id="example-11-seatgrid"></a>

### Example: SeatGrid

**Complete runnable example:** [SeatGrid.java](../examples/11-for-loops-and-nested-repetition/SeatGrid.java)

```java
public class SeatGrid {
    public static void main(String[] args) {
        for (int row = 1; row <= 3; row++) {
            for (int column = 1; column <= 4; column++) {
                if (column == 2) {
                    continue;
                }
                System.out.print(row + ":" + column + " ");
            }
            System.out.println();
        }
        for (int seat = 1; seat <= 10; seat++) {
            if (seat == 4) {
                break;
            }
            System.out.println("Seat " + seat);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/11-for-loops-and-nested-repetition/SeatGrid.java
java -cp .java-build SeatGrid
```

Expected standard output (not including terminal echoes of typed input):

```text
1:1 1:3 1:4 
2:1 2:3 2:4 
3:1 3:3 3:4 
Seat 1
Seat 2
Seat 3
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:11-for-loops-and-nested-repetition/SeatGrid.java -->

The outer loop chooses rows one through three. The inner loop chooses columns one through four but skips column two. `print` leaves successive seat labels on the same row; the outer body's `println()` ends that row after the inner loop finishes. A separate loop then demonstrates break by printing only seats one, two, and three.

The continue applies to the inner loop, so skipping column two does not skip the rest of its row. Likewise, an unlabelled break inside the inner loop would leave only that inner loop, not both loops. Java offers labelled jumps, but they are unnecessary for this example. Prefer a small method or a clear condition before reaching for more complicated control flow.

```text
row 1: column 1 → skip 2 → column 3 → column 4 → newline
row 2: column 1 → skip 2 → column 3 → column 4 → newline
row 3: column 1 → skip 2 → column 3 → column 4 → newline
```

<a id="topic-11-04"></a>
## Count the work and test the empty case

Without the skip, three rows times four columns would execute the inner body twelve times. With the skip, the body is still entered twelve times, but only nine seat labels are printed. Distinguishing iteration count from printed output matters when estimating work or diagnosing an unexpected counter.

For r rows and c columns, a simple full grid does r × c inner visits. If both dimensions grow with n, that can become quadratic work. You do not need to optimize a three-by-four example, but learning to count work prepares you to recognize when nested loops are expensive. A nested loop is not automatically wrong; it may express exactly the necessary work.

Test zero rows, zero columns, one row, and one column in your modifications. Empty dimensions should produce a behavior you can explain. If your loop condition accidentally uses `<= length` with a zero-based index, it will try one position too many. Write the first and final counter values on paper before executing instead of guessing which operator to change.

Debug with a tiny grid. A two-by-three trace is easier to inspect than ten thousand rows. Add temporary prints containing both row and column, or watch the counters in a debugger. Once the pattern is correct, remove diagnostic noise that no longer helps the user.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-11"></a>
## Student practice

**[Open the student worksheet](../exercises/11-for-loops-and-nested-repetition-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-11"></a>
## Recap and next steps

For loops group a counter's lifecycle, continue skips an iteration's remainder, and break exits the nearest loop. Common mistakes include an off-by-one bound, putting the newline in the wrong loop, misunderstanding which loop a jump affects, and skipping a necessary while-loop update. Interview questions include “Does continue execute a for loop's update?” and “How many times does this nested body run?”

Check that you can predict every printed coordinate and the final seat label. Modify the excluded column and compare a hand trace with the actual grid. Then write the same counted sequence with a while loop and identify which responsibilities moved out of the loop header.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/11-for-loops-and-nested-repetition-practice.md) · [Back to top](#chapter-11--counted-loops-and-nested-repetition) · [Next: Methods, overloads, and scope](12-methods-overloading-and-scope.md)
<!-- END navigation -->
