<a id="chapter-04"></a>

# Chapter 4 — Arithmetic and shopping totals

<!-- BEGIN classroom -->
[Previous: Console input and a story generator](03-console-input-and-story-generator.md) · [Course index](../README.md) · [Next: Decisions and random values](05-decisions-and-random-values.md)

[Topics](#topics-and-examples) · [Examples](#example-ticketorder) · **[Student worksheet](../exercises/04-arithmetic-and-shopping-totals-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-04"></a>
**Prerequisites:** The student can read a valid integer and print a result.

**Prepare for this chapter:**

- Open [TicketOrder.java](../examples/04-arithmetic-and-shopping-totals/TicketOrder.java) and calculate seven tickets at 1250 cents each by hand.
- Keep quantity, unit price and total units visible on paper.

**Prediction question:** “What different questions do 7 / 3, 7 % 3 and 7 / 3.0 answer?”

<a id="route-04"></a>
## Topics and examples

- [Translate a quantity relationship into code](#translate-a-quantity-relationship-into-code)
- [An original shopping calculation](#an-original-shopping-calculation)
- [Trace values and units together](#trace-values-and-units-together)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| TicketOrder | [View example](#example-ticketorder) | [Open source](../examples/04-arithmetic-and-shopping-totals/TicketOrder.java) |

**Demonstration focus:** Compare the run with the hand calculation, then use zero tickets. Change a floating-point operand to an integer and predict the difference.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 00:54:08–01:09:00 · **Study:** about 75 minutes, excluding exercises.

**Prerequisites:** Chapter 3. **Java baseline:** 21.

**Learning goals:**

- Arithmetic operators, remainder, and integer division.
- Assignment operators, increment, and evaluation order.
- Operator precedence and deliberate parentheses.
- Course project: shopping cart; original ticket-order calculator.

**Watch alongside:**

- [00:54:08 — arithmetic](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=3248s), [matching section](#translate-a-quantity-relationship-into-code).
- [01:02:29 — shopping cart program](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=3749s), [matching section](#an-original-shopping-calculation).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-04"></a>

<!-- BEGIN lesson-body -->
<a id="video-5"></a>
<a id="topic-04-01"></a>
## Translate a quantity relationship into code

Arithmetic connects stored values to a result. If every ticket costs 1,250 cents, the total for seven tickets is `quantity * priceCents`. Writing names instead of unexplained literals makes the relationship visible. When a value changes, the same expression computes a new result rather than requiring a second hand-written answer.

Java's basic arithmetic operators are `+`, `-`, `*`, `/`, and `%`. Multiplication uses `*`, not the letter x. Division's result depends on operand types. If both operands are integers, Java performs integer division and truncates toward zero. If either operand is floating point, Java performs floating-point arithmetic after numeric promotion.

| Expression | Result | Reason |
| --- | --- | --- |
| `7 / 3` | `2` | Integer quotient |
| `7 % 3` | `1` | Integer remainder |
| `7 / 3.0` | Approximately `2.3333…` | Floating-point operand |
| `(double) (7 / 3)` | `2.0` | Information was lost before conversion |
| `(double) 7 / 3` | Approximately `2.3333…` | Conversion happens before division |
| `-7 / 3` | `-2` | Truncation is toward zero |
| `-7 % 3` | `-1` | Remainder follows the dividend's sign |

The order of operations matters both mathematically and computationally. Multiplication, division, and remainder bind more tightly than addition and subtraction. Equal-precedence arithmetic operators usually group left to right: `12 / 3 * 2` is eight. Use parentheses to state the relationship you mean, especially in formulas. Java has no exponentiation operator; `^` is a bitwise operation, and powers use `Math.pow`, introduced next.

Assignment can combine with arithmetic. `total += price;` adds `price` to the current `total` and stores the result. `count++` increments a counter by one. Post-increment yields the old value within a larger expression; pre-increment yields the new value. In beginner code, prefer a standalone increment statement so the state change is easy to trace. Avoid clever expressions that change the same variable several times.

<a id="video-6"></a>
<a id="topic-04-02"></a>
## An original shopping calculation

The course builds a shopping cart from an item, price, and quantity. Our companion calculates a ticket order and groups tickets in threes. It uses integer cents so the basic cost calculation stays exact within the integer range. This introduces a representation choice without requiring a decimal-money library yet.

<!-- BEGIN example:04-arithmetic-and-shopping-totals/TicketOrder.java -->
<a id="examples-04"></a>

<a id="example-04-ticketorder"></a>

### Example: TicketOrder

**Complete runnable example:** [TicketOrder.java](../examples/04-arithmetic-and-shopping-totals/TicketOrder.java)

```java
import java.util.Scanner;

public class TicketOrder {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Ticket quantity:");
            int quantity = input.nextInt();
            int priceCents = 1250;
            int totalCents = quantity * priceCents;
            System.out.println("Total cents: " + totalCents);
            System.out.println("Complete groups of 3: " + quantity / 3);
            System.out.println("Tickets left over: " + quantity % 3);
            System.out.println("Average per group: " + quantity / 3.0);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/04-arithmetic-and-shopping-totals/TicketOrder.java
java -cp .java-build TicketOrder
```

Supply these input lines in order:

```text
7
```

Expected standard output (not including terminal echoes of typed input):

```text
Ticket quantity:
Total cents: 8750
Complete groups of 3: 2
Tickets left over: 1
Average per group: 2.3333333333333335
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:04-arithmetic-and-shopping-totals/TicketOrder.java -->

`quantity * priceCents` produces cents, so the variable name `totalCents` preserves the unit. Dividing the quantity by three answers how many complete groups fit. Remainder answers how many tickets are left over. Dividing by `3.0` asks a different question: what the numerical ratio is when fractional groups are allowed. All three results can be correct because they answer different questions.

The program's contract expects a nonnegative, modest quantity and a well-formed integer token. It deliberately has no branch yet because branching is the next chapter. A negative number currently produces a negative total; an enormous quantity can overflow the `int`. Discover these limits by testing them, then add validation when you learn the necessary control flow. A learning example's assumptions belong in its explanation, not in an exaggerated claim of robustness.

<a id="topic-04-03"></a>
## Trace values and units together

| Statement or expression | Value for seven tickets | Unit |
| --- | --- | --- |
| `quantity` | 7 | Tickets |
| `priceCents` | 1250 | Cents per ticket |
| `quantity * priceCents` | 8750 | Cents |
| `quantity / 3` | 2 | Complete three-ticket groups |
| `quantity % 3` | 1 | Tickets left over |

Keeping units consistent is a debugging technique. If a total is one hundred times too large, ask whether a value in cents was interpreted as dollars. If a temperature formula is wrong, inspect conversion order rather than changing formatting. A number's type says what representation it uses; its name and contract explain what it means.

Floating-point values such as `double` are appropriate for approximate measurements, but many decimal fractions have no exact finite binary representation. `0.1 + 0.2` need not equal the literal `0.3` exactly. Printing two decimal places changes the display, not the stored precision. For exact decimal business calculations, `BigDecimal` with an explicit rounding policy is a later reference topic; integer cents are useful only when the required scale and range fit the problem.

Integer division by zero throws an `ArithmeticException`. Floating-point division by zero can produce infinity or NaN instead of that exception. “The program did not crash” therefore does not prove a meaningful numerical answer. Later examples explicitly reject zero denominators and non-finite inputs when relevant.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-04"></a>
## Student practice

**[Open the student worksheet](../exercises/04-arithmetic-and-shopping-totals-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-04"></a>
## Recap and next steps

Arithmetic should be read as operations on typed values with units, not as punctuation to memorize. Common mistakes include putting the cast after integer division, using `^` for a power, assuming formatted output improves numerical accuracy, and mixing cents with dollars. Interview questions include “What are `7 / 3` and `7 / 3.0`?” and “How does remainder differ from division?”

Check that you can predict the seven-ticket output, explain the zero-ticket case, and distinguish a whole-number count from an approximate ratio. As a modification, change the group size and predict which result lines change. Add named constants before introducing more unexplained numbers.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/04-arithmetic-and-shopping-totals-practice.md) · [Back to top](#chapter-4--arithmetic-and-shopping-totals) · [Next: Decisions and random values](05-decisions-and-random-values.md)
<!-- END navigation -->
