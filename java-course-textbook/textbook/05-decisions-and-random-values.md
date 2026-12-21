<a id="chapter-05"></a>

# Chapter 5 — Decisions and random values

<!-- BEGIN classroom -->
[Previous: Arithmetic and shopping totals](04-arithmetic-and-shopping-totals.md) · [Course index](../README.md) · [Next: Math utilities, formatted output, and growth calculations](06-math-formatting-and-growth.md)

[Topics](#topics-and-examples) · [Examples](#example-admissiondraw) · **[Student worksheet](../exercises/05-decisions-and-random-values-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-05"></a>
**Prerequisites:** Review comparisons, Boolean values and Chapter 4 arithmetic.

**Prepare for this chapter:**

- Open [AdmissionDraw.java](../examples/05-decisions-and-random-values/AdmissionDraw.java) and prepare boundary inputs -1, 11, 12, 64 and 65.
- Retain Random(42) for a reproducible demonstration.

**Prediction question:** “If the else-if order changes, could a negative age be classified as a child?”

<a id="route-05"></a>
## Topics and examples

- [Choose behavior from a condition](#choose-behavior-from-a-condition)
- [Test both sides of every boundary](#test-both-sides-of-every-boundary)
- [Generate random-looking values deliberately](#generate-random-looking-values-deliberately)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| AdmissionDraw | [View example](#example-admissiondraw) | [Open source](../examples/05-decisions-and-random-values/AdmissionDraw.java) |

**Demonstration focus:** Check both sides of each threshold. Compare independent if statements with an exclusive chain, then explain the excluded random upper bound.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 01:09:00–01:27:28 · **Study:** about 75 minutes, excluding exercises.

**Prerequisites:** Chapter 4. **Java baseline:** 21.

**Learning goals:**

- Boolean conditions, comparisons, if, else if, and else.
- Exclusive branches and boundary values.
- Random values and inclusive/exclusive bounds.
- Repeatable random demonstrations (supplement).

**Watch alongside:**

- [01:09:00 — if statements](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=4140s), [matching section](#choose-behavior-from-a-condition).
- [01:22:28 — random numbers](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=4948s), [matching section](#generate-random-looking-values-deliberately).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-05"></a>

<!-- BEGIN lesson-body -->
<a id="video-7"></a>
<a id="topic-05-01"></a>
## Choose behavior from a condition

A program often needs to do different work for different inputs. An `if` statement evaluates a Boolean expression and executes its body only when that expression is true. An optional `else` body handles the false case. An `else if` chain asks the next question only if earlier conditions were false. This makes it useful for assigning exactly one category.

Comparison operators produce Boolean values: `<`, `<=`, `>`, `>=`, `==`, and `!=`. Equality uses two equals signs; a single equals sign performs assignment. Java does not treat every nonzero number as true. The condition must be Boolean. Braces make the body explicit and avoid the misleading indentation that can arise when a single-statement branch later grows.

For admission categories, handle invalid negative ages first, then children below twelve, seniors at least sixty-five, and everyone else. The ordering matters: an invalid age is also below twelve, so checking the child branch first would misclassify it. An `else` is useful when the remaining cases genuinely share the same result, rather than as a place to hide forgotten validation.

<!-- BEGIN example:05-decisions-and-random-values/AdmissionDraw.java -->
<a id="examples-05"></a>

<a id="example-05-admissiondraw"></a>

### Example: AdmissionDraw

**Complete runnable example:** [AdmissionDraw.java](../examples/05-decisions-and-random-values/AdmissionDraw.java)

```java
import java.util.Random;
import java.util.Scanner;

public class AdmissionDraw {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Age:");
            int age = input.nextInt();
            if (age < 0) {
                System.out.println("Invalid age");
            } else if (age < 12) {
                System.out.println("Child admission");
            } else if (age >= 65) {
                System.out.println("Senior admission");
            } else {
                System.out.println("Standard admission");
            }
            Random random = new Random(42); // Repeatable teaching demonstration.
            int ticket = random.nextInt(1, 7);
            System.out.println("Draw: " + ticket);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/05-decisions-and-random-values/AdmissionDraw.java
java -cp .java-build AdmissionDraw
```

Supply these input lines in order:

```text
-1
```

Expected standard output (not including terminal echoes of typed input):

```text
Age:
Invalid age
Draw: 3
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:05-decisions-and-random-values/AdmissionDraw.java -->

The chain assigns one category, but the draw runs after the chain even for an invalid age. This is an intentional observation about control flow: finishing a branch does not automatically finish the method. If a real admission policy should reject invalid ages before continuing, place `return` in that branch or put later work inside a valid-input structure. Predict the behavior before making that change.

```mermaid
flowchart TD
    A[Read age] --> B{Age below zero?}
    B -->|Yes| I[Report invalid age]
    B -->|No| C{Age below twelve?}
    C -->|Yes| K[Child category]
    C -->|No| D{Age at least sixty-five?}
    D -->|Yes| S[Senior category]
    D -->|No| N[Standard category]
    I --> R[Draw ticket]
    K --> R
    S --> R
    N --> R
```

The diagram exposes where the paths rejoin. When you cannot explain which statement runs next, draw the arrows. Separate `if` statements can all execute; an `if`/`else if` chain chooses at most one body. That distinction affects discounts, validation messages, and menu dispatch.

<a id="topic-05-02"></a>
## Test both sides of every boundary

For a threshold at twelve, test eleven and twelve. For a senior threshold at sixty-five, test sixty-four and sixty-five. Also test an ordinary interior value and an invalid value. These cases are more informative than trying many arbitrary ages. The example validation includes both sides of each classification boundary.

| Input | Expected category | What it checks |
| --- | --- | --- |
| -1 | Invalid | Rejection before ordinary classification |
| 0 and 11 | Child | Lower accepted ages and upper child boundary |
| 12 and 64 | Standard | Both edges of the standard category |
| 65 | Senior | Inclusive senior threshold |

Write conditions in the language of the requirement. “Under twelve” means `< 12`, while “twelve or younger” means `<= 12`. Do not choose the operator by trial and error without revisiting the wording. One wrong boundary can remain hidden in a program that looks correct for most inputs.

<a id="video-8"></a>
<a id="topic-05-03"></a>
## Generate random-looking values deliberately

`Random` produces a sequence of pseudorandom values. An algorithm evolves an internal state; it is not measuring a mystical source of unpredictability. `new Random(42)` uses a fixed seed, so the same calls on this generator reproduce the same sequence. That is valuable for teaching and testing. A fixed seed is not suitable when you expect a fresh unpredictable game each run.

`nextInt(1, 7)` includes one and excludes seven, so its possible results are one through six. `nextInt(6)` includes zero and excludes six. Off-by-one mistakes in random bounds can silently remove an outcome or create an impossible one. The lower bound must be less than the upper bound.

Create and reuse a generator rather than reseeding it every time you want a value. Changing the number or order of calls changes later results even with the same initial seed. For production security tokens or passwords, use an appropriate security API such as `SecureRandom`, not this teaching generator. Security is not a property supplied merely by the word “random.”

Use a Boolean random result to simulate two choices, an integer for discrete labels, and a floating-point result for a suitable approximate interval. The choice should match the model. Do not generate a double, multiply, and round carelessly when a bounded integer method already expresses your need.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-05"></a>
## Student practice

**[Open the student worksheet](../exercises/05-decisions-and-random-values-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-05"></a>
## Recap and next steps

An `if` condition controls a particular body, not every later statement. A category chain must be ordered to protect invalid cases and mutually exclusive choices. Random bounds have explicit inclusive/exclusive meanings. Common interview questions include “How do independent `if` statements differ from `else if`?” and “Why would a test use a fixed seed?”

Check that you can explain the invalid-age path, predict each boundary case, and list all possible draw values. Modify the draw to produce labels one through twenty and explain why the upper bound is twenty-one. Then remove the fixed seed for manual exploration, while retaining deterministic validation separately.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/05-decisions-and-random-values-practice.md) · [Back to top](#chapter-5--decisions-and-random-values) · [Next: Math utilities, formatted output, and growth calculations](06-math-formatting-and-growth.md)
<!-- END navigation -->
