<a id="chapter-10"></a>

# Chapter 10 — While loops and a guessing game

<!-- BEGIN classroom -->
[Previous: Switches, calculators, and combined conditions](09-switches-calculator-and-logic.md) · [Course index](../README.md) · [Next: Counted loops and nested repetition](11-for-loops-and-nested-repetition.md)

[Topics](#topics-and-examples) · [Examples](#example-guessinggame) · **[Student worksheet](../exercises/10-while-loops-and-guessing-game-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-10"></a>
**Prerequisites:** Review logical operators and random bounds.

**Prepare for this chapter:**

- Open [GuessingGame.java](../examples/10-while-loops-and-guessing-game/GuessingGame.java) with its fixed seed; prepare inputs 0, 5 and 1.
- Draw separate attempts, won and secret columns; distinguish input count from valid-attempt count.

**Prediction question:** “Should rejecting zero increase attempts? When is the next loop condition checked?”

<a id="route-10"></a>
## Topics and examples

- [Repeat while a condition still holds](#repeat-while-a-condition-still-holds)
- [Model a guessing round with explicit state](#model-a-guessing-round-with-explicit-state)
- [Trace iterations as state transitions](#trace-iterations-as-state-transitions)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| GuessingGame | [View example](#example-guessinggame) | [Open source](../examples/10-while-loops-and-guessing-game/GuessingGame.java) |

**Demonstration focus:** Trace all three state values, then show a first-guess win, three misses and end-of-input. Compare while with do-while.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 03:21:23–03:43:33 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapter 9. **Java baseline:** 21.

**Learning goals:**

- Loop conditions, changing state, and termination.
- while versus do-while.
- Course project: number guessing; original bounded guessing companion.
- Attempts, feedback, and invalid choices.

**Watch alongside:**

- [03:21:23 — while loops ♾️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=12083s), [matching section](#repeat-while-a-condition-still-holds).
- [03:33:47 — number guessing game](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=12827s), [matching section](#model-a-guessing-round-with-explicit-state).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-10"></a>

<!-- BEGIN lesson-body -->
<a id="video-21"></a>
<a id="topic-10-01"></a>
## Repeat while a condition still holds

A loop repeats a body under a rule. A `while` loop tests its Boolean condition before each iteration. If the condition is false initially, the body runs zero times. After the body finishes normally, execution returns to the test. A loop is not automatically finite: the program must either make its condition false, break out, return, or otherwise terminate.

A `do`/`while` loop runs its body before checking the condition, so it runs at least once. That is useful for a menu or a prompt that must appear once even if the first answer ends the interaction. Its syntax ends with a semicolon after the condition. Choose the form that reflects whether the body is allowed to run zero times rather than using one by habit.

```mermaid
flowchart TD
    A[Initialize state] --> B{Continue condition?}
    B -->|Yes| C[Execute body]
    C --> D[Update state]
    D --> B
    B -->|No| E[Continue after loop]
```

The update is a logical responsibility, not always a separate line at the bottom. Reading a new answer can change the condition. Incrementing an attempt counter can limit repetitions. The important question is “What can make the next test different?” If nothing can, and the first test is true, you likely created an infinite loop.

Input loops have another stopping condition: no more input. `hasNextInt()` checks whether the next token is a valid integer without consuming it. If it is false, your program must decide whether to stop or consume and reject the bad token. Rechecking the same unconsumed bad token forever is a common bug. The companion chooses to end its round on malformed numeric input or EOF; later exercises can introduce recovery.

<a id="video-22"></a>
<a id="topic-10-02"></a>
## Model a guessing round with explicit state

The course builds a number guessing game. The original companion here chooses a number from one through ten, allows three valid guesses, and reports whether a guess should be higher or lower. A fixed random seed makes its documented run repeatable. Invalid out-of-range numbers are rejected without consuming a valid attempt; that rule is deliberate and should appear in your explanation.

<!-- BEGIN example:10-while-loops-and-guessing-game/GuessingGame.java -->
<a id="examples-10"></a>

<a id="example-10-guessinggame"></a>

### Example: GuessingGame

**Complete runnable example:** [GuessingGame.java](../examples/10-while-loops-and-guessing-game/GuessingGame.java)

```java
import java.util.Random;
import java.util.Scanner;

public class GuessingGame {
    public static void main(String[] args) {
        Random random = new Random(42);
        int secret = random.nextInt(1, 11);
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Guess a number from 1 to 10:");
            int attempts = 0;
            boolean won = false;
            while (attempts < 3 && !won && input.hasNextInt()) {
                int guess = input.nextInt();
                if (guess < 1 || guess > 10) {
                    System.out.println("Outside range");
                    continue;
                }
                attempts++;
                if (guess == secret) {
                    won = true;
                } else {
                    System.out.println(guess < secret ? "Higher" : "Lower");
                }
            }
            if (won) {
                System.out.println("Correct after " + attempts + " attempts");
            } else {
                System.out.println("Round ended; secret was " + secret);
            }
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/10-while-loops-and-guessing-game/GuessingGame.java
java -cp .java-build GuessingGame
```

Supply these input lines in order:

```text
1
```

Expected standard output (not including terminal echoes of typed input):

```text
Guess a number from 1 to 10:
Correct after 1 attempts
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:10-while-loops-and-guessing-game/GuessingGame.java -->

Three pieces of state answer three different questions: `secret` is the selected answer, `attempts` counts accepted guesses, and `won` records whether the round succeeded. The condition `attempts < 3 && !won && input.hasNextInt()` says a new iteration is possible only while all three conditions permit it. Because AND short-circuits, no input token is requested after the game has already ended by success or by the attempt limit.

The range check comes before `attempts++`, so a number outside one through ten does not count. Its `continue` jumps to the next condition test. A valid guess increments the counter even when it is correct. Thus the first correct guess reports one attempt, not zero. The final branch distinguishes success from all other ways of ending the round, including exhausted input.

<a id="topic-10-03"></a>
## Trace iterations as state transitions

For the seeded demonstration the secret is one. Consider guesses zero, five, then one:

| Before iteration | Input | Body action | State afterward |
| --- | --- | --- | --- |
| attempts 0, won false | 0 | Reject range; continue | attempts 0, won false |
| attempts 0, won false | 5 | Count; print Lower | attempts 1, won false |
| attempts 1, won false | 1 | Count; mark success | attempts 2, won true |

The next condition fails on `!won`, so no fourth input is read. This trace separates input, rule application, state change, and termination. If a loop seems to ignore your limit, record those four parts instead of adding arbitrary `break` statements until the output looks right.

An invariant is a fact that remains true at a chosen point in repeated execution. Here, at each condition test, the valid-attempt count is between zero and three. You do not need advanced formal methods to use an invariant; even a plain sentence like “invalid guesses leave attempts unchanged” helps test the intended behavior.

Loops can be bounded in one sense and still wait indefinitely for a person to type. Three valid attempts do not impose a wall-clock timeout, and an unlimited sequence of rejected guesses is still possible. That is acceptable for this console exercise. Automated validation supplies finite input and a process timeout to catch accidental nontermination.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-10"></a>
## Student practice

**[Open the student worksheet](../exercises/10-while-loops-and-guessing-game-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-10"></a>
## Recap and next steps

Key syntax is initialization, `while (condition)`, a state-changing body, and a clearly explained exit. Common mistakes include a semicolon immediately after `while`, never updating a controlling variable, counting rejected input accidentally, and checking EOF only after an unsafe read. Interview questions include “Can a while loop run zero times?” and “What guarantees this particular loop will stop for the supplied input?”

Check that you can trace a first-guess win, three misses, an invalid-range guess, and empty input. Change the limit to five in a named variable and update the invariant and tests together. Add retry-on-malformed-input only after deciding which token must be consumed to make progress.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/10-while-loops-and-guessing-game-practice.md) · [Back to top](#chapter-10--while-loops-and-a-guessing-game) · [Next: Counted loops and nested repetition](11-for-loops-and-nested-repetition.md)
<!-- END navigation -->
