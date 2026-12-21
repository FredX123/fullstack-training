<a id="chapter-09"></a>

# Chapter 9 — Switches, calculators, and combined conditions

<!-- BEGIN classroom -->
[Previous: Conversions and conditional expressions](08-conversions-and-conditional-expressions.md) · [Course index](../README.md) · [Next: While loops and a guessing game](10-while-loops-and-guessing-game.md)

[Topics](#topics-and-examples) · [Examples](#example-calculator) · **[Student worksheet](../exercises/09-switches-calculator-and-logic-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-09"></a>
**Prerequisites:** Review if/else, Boolean conditions and conditional expressions.

**Prepare for this chapter:**

- Open [Calculator.java](../examples/09-switches-calculator-and-logic/Calculator.java); prepare four operations, zero division and an unknown operator.
- Have an AND/OR truth table and four interval boundary inputs ready.

**Prediction question:** “When right is zero, should every operation be rejected or only division?”

<a id="route-09"></a>
## Topics and examples

- [Dispatch on a discrete choice](#dispatch-on-a-discrete-choice)
- [A calculator with a clear input contract](#a-calculator-with-a-clear-input-contract)
- [Combine and negate conditions](#combine-and-negate-conditions)
- [Express ranges precisely](#express-ranges-precisely)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| Calculator | [View example](#example-calculator) | [Open source](../examples/09-switches-calculator-and-logic/Calculator.java) |

**Demonstration focus:** Demonstrate one arrow-switch branch at a time. Use a null guard or interval check to explain short-circuit evaluation.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 02:49:05–03:21:23 · **Study:** about 105 minutes, excluding exercises.

**Prerequisites:** Chapter 8. **Java baseline:** 21.

**Learning goals:**

- Arrow switch rules and traditional fall-through.
- Course project: calculator; original four-operation calculator.
- Logical AND, OR, NOT, and short-circuit evaluation.
- Division by zero, unsupported operations, and meaningful errors.

**Watch alongside:**

- [02:49:05 — enhanced switches](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=10145s), [matching section](#dispatch-on-a-discrete-choice).
- [02:57:42 — calculator program](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=10662s), [matching section](#a-calculator-with-a-clear-input-contract).
- [03:09:58 — logical operators](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=11398s), [matching section](#combine-and-negate-conditions).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-09"></a>

<!-- BEGIN lesson-body -->
<a id="video-18"></a>
<a id="topic-09-01"></a>
## Dispatch on a discrete choice

A `switch` is useful when one value selects among several named alternatives: a command, operation symbol, enum constant, or day label. An `if` chain is still useful for ranges and unrelated conditions. Choosing the construct that matches the decision makes the program easier to read and less likely to repeat the same comparison incorrectly.

Arrow rules, such as `case "+" -> result = left + right;`, execute the matching rule without falling through into the following one. Traditional colon-style switch groups can fall through unless control leaves them, often with `break`. The course calls the newer form enhanced switches and notes Java 14; the arrow and switch-expression forms used here are available in Java 21 without preview flags.

A switch **statement** performs actions. A switch **expression** produces a value, as in `double result = switch (operator) { ... };`. An expression must cover all possibilities the compiler requires. A multi-statement expression arm uses `yield` to supply its result. Do not confuse `yield` with `return`, which exits the surrounding method. For this chapter's calculator, a statement is convenient because the default arm prints a message and returns.

<a id="video-19"></a>
<a id="topic-09-02"></a>
## A calculator with a clear input contract

The calculator reads a finite left operand, an operator token, and a finite right operand. It handles four operations and reports an unknown operation. It rejects a zero divisor explicitly, because double division by zero can otherwise produce infinity rather than the exception a beginner might expect.

<!-- BEGIN example:09-switches-calculator-and-logic/Calculator.java -->
<a id="examples-09"></a>

<a id="example-09-calculator"></a>

### Example: Calculator

**Complete runnable example:** [Calculator.java](../examples/09-switches-calculator-and-logic/Calculator.java)

```java
import java.util.Locale;
import java.util.Scanner;

public class Calculator {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in).useLocale(Locale.ROOT)) {
            System.out.println("Left number, operator, right number:");
            double left = input.nextDouble();
            String operator = input.next();
            double right = input.nextDouble();
            if (!Double.isFinite(left) || !Double.isFinite(right)) {
                System.out.println("Use finite operands");
                return;
            }
            if (operator.equals("/") && right == 0) {
                System.out.println("Cannot divide by zero");
                return;
            }
            double result;
            switch (operator) {
                case "+" -> result = left + right;
                case "-" -> result = left - right;
                case "*" -> result = left * right;
                case "/" -> result = left / right;
                default -> {
                    System.out.println("Unknown operator");
                    return;
                }
            }
            System.out.printf(Locale.ROOT, "Result: %.2f%n", result);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/09-switches-calculator-and-logic/Calculator.java
java -cp .java-build Calculator
```

Supply these input lines in order:

```text
2 + 3
```

Expected standard output (not including terminal echoes of typed input):

```text
Left number, operator, right number:
Result: 5.00
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:09-switches-calculator-and-logic/Calculator.java -->

The validation happens before dispatch. The division guard combines two facts: the operator is division, and the divisor is zero. Other operations are allowed to use zero. If the operation is unknown, the default branch returns; it does not pretend that an uninitialized result is a legitimate answer. Notice that comparing a double to zero is appropriate here: the input rule is specifically about an exact zero divisor, not approximate equality between computed measurements.

The program still assumes well-formed numeric tokens. Its finite operands can overflow during multiplication or addition, so an extension could reject non-finite results as well. That improvement belongs in the arithmetic contract; formatting cannot repair it. Each operator and each rejection path has a separate expected-output test.

<a id="video-20"></a>
<a id="topic-09-03"></a>
## Combine and negate conditions

`&&` means logical AND, `||` means logical OR, and `!` negates a Boolean. AND requires both operands to be true; OR requires at least one. Negation changes true to false and false to true. These operators combine conditions, not arbitrary numbers.

| A | B | `A && B` | `A \|\| B` |
| --- | --- | --- | --- |
| false | false | false | false |
| false | true | false | true |
| true | false | false | true |
| true | true | true | true |

`&&` and `||` short-circuit from left to right. For `text != null && !text.isBlank()`, the method call is skipped when text is null. For `x < 0 || x > 100`, the right test need not run if the left test already establishes that x is outside the range. This is both a logical rule and an execution rule. Reversing a null guard can make a supposedly protective condition throw an exception.

Single `&` and `|` can also operate on booleans, but evaluate both operands. They have other uses on integer bit patterns. Use the short-circuit forms for ordinary conditional logic unless you deliberately need different evaluation behavior. Avoid using a side-effecting method merely as part of an elaborate condition; separating it often improves clarity.

<a id="topic-09-04"></a>
## Express ranges precisely

To check that a temperature is inside an inclusive range, write `temperature >= 10 && temperature <= 25`. To check that it is outside, write `temperature < 10 || temperature > 25`. Java does not support mathematical chained comparisons such as `10 <= temperature <= 25`. The first comparison would produce a Boolean, which cannot then be compared numerically with twenty-five.

Operator precedence puts `!` before `&&`, and `&&` before `||`. Parentheses can make a policy clearer even where precedence already supplies the desired grouping. For example, `(student && hasPass) || member` visually groups one way to qualify. Negating an entire condition requires parentheses: `!(a && b)` is equivalent to `!a || !b`, not `!a && !b`.

Choose boundary tests that reflect inclusive wording. If the requirement allows ten through twenty-five, test nine, ten, twenty-five, and twenty-six. For a combined policy, cover combinations of the contributing flags. A long condition that has only been tested with every flag true has barely been tested at all.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-09"></a>
## Student practice

**[Open the student worksheet](../exercises/09-switches-calculator-and-logic-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-09"></a>
## Recap and next steps

Switch dispatch fits discrete alternatives; logical operators express relationships among Boolean facts. Common mistakes include colon-switch fall-through, confusing statement and expression arms, an incorrectly grouped range, using `&&` where outside-range logic requires `||`, and evaluating an unsafe expression before its guard. Interview questions include “What is short-circuiting?” and “Why does an arrow case not need a break?”

Check that you can trace all calculator arms, explain the zero-divisor condition, and rewrite a two-branch range check with its logical equivalent. Add a modulo operation only after deciding what numeric type and zero behavior you intend it to have.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/09-switches-calculator-and-logic-practice.md) · [Back to top](#chapter-9--switches-calculators-and-combined-conditions) · [Next: While loops and a guessing game](10-while-loops-and-guessing-game.md)
<!-- END navigation -->
