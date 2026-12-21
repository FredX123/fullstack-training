<a id="chapter-06"></a>

# Chapter 6 — Math utilities, formatted output, and growth calculations

<!-- BEGIN classroom -->
[Previous: Decisions and random values](05-decisions-and-random-values.md) · [Course index](../README.md) · [Next: Nested decisions and working with text](07-nested-decisions-and-strings.md)

[Topics](#topics-and-examples) · [Examples](#example-growthreport) · **[Student worksheet](../exercises/06-math-formatting-and-growth-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-06"></a>
**Prerequisites:** Review floating-point arithmetic, conditions and valid numeric input.

**Prepare for this chapter:**

- Open [GrowthReport.java](../examples/06-math-formatting-and-growth/GrowthReport.java); prepare 1000 5 1 2 and an invalid compounding count of zero.
- Write the meanings and units of P, r, n and t. Use a decimal point for input.

**Prediction question:** “If the input 5 means five percent, what value should r have in the formula?”

<a id="route-06"></a>
## Topics and examples

- [Reuse numerical tools with known meanings](#reuse-numerical-tools-with-known-meanings)
- [Separate stored values from displayed values](#separate-stored-values-from-displayed-values)
- [Model compound growth one input at a time](#model-compound-growth-one-input-at-a-time)
- [Explain the output instead of memorizing it](#explain-the-output-instead-of-memorizing-it)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| GrowthReport | [View example](#example-growthreport) | [Open source](../examples/06-math-formatting-and-growth/GrowthReport.java) |

**Demonstration focus:** Calculate annual growth by hand, then run the formatted report. Try zero rate and reject n=0 before calculation.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 01:27:28–02:03:47 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 5. **Java baseline:** 21.

**Learning goals:**

- Math constants and numerical methods.
- printf placeholders, precision, width, and alignment.
- Course project: compound interest; original savings-growth model.
- Floating-point limits, explicit locale, and educational money examples (supplement).

**Watch alongside:**

- [01:27:28 — math class](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=5248s), [matching section](#reuse-numerical-tools-with-known-meanings).
- [01:42:37 — printf 🖨️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=6157s), [matching section](#separate-stored-values-from-displayed-values).
- [01:56:14 — compound interest calculator](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=6974s), [matching section](#model-compound-growth-one-input-at-a-time).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-06"></a>

<!-- BEGIN lesson-body -->
<a id="video-9"></a>
<a id="topic-06-01"></a>
## Reuse numerical tools with known meanings

The `Math` class supplies standard numerical constants and operations. You call its static members through the class, as in `Math.PI` or `Math.sqrt(25)`, without creating a Math object. These operations express mathematical intent more clearly than a handwritten approximation scattered through a program.

Common choices include `abs` for magnitude, `min` and `max` for bounds, `sqrt` for square roots, `pow` for powers, and `ceil`, `floor`, and `round` for distinct rounding operations. `Math.hypot(a, b)` computes a right triangle's hypotenuse while avoiding some overflow/underflow problems of a naive `sqrt(a*a + b*b)` expression. These methods still obey floating-point rules; they are not arbitrary-precision mathematics.

| Expression | Meaning | Example result |
| --- | --- | --- |
| `Math.abs(-4)` | Magnitude | `4` |
| `Math.pow(2, 3)` | Two raised to the third power | `8.0` |
| `Math.floor(-1.2)` | Greatest integer-valued double no larger than input | `-2.0` |
| `Math.ceil(-1.2)` | Smallest integer-valued double no smaller than input | `-1.0` |
| `Math.round(2.6)` | Nearest whole value under that method's rule | `3` as a `long` |
| `Math.sqrt(-1)` | No real double result | NaN |

Check domain restrictions before trusting a result. A square root of a negative number produces NaN in double arithmetic; it does not throw an exception simply because the input is mathematically inappropriate for real-valued measurement. `Double.isFinite` rejects both infinities and NaN when your model requires an ordinary finite number.

<a id="video-10"></a>
<a id="topic-06-02"></a>
## Separate stored values from displayed values

`printf` formats values using a format string and matching arguments. `%s` inserts text, `%d` an integer, `%f` a floating-point value, and `%n` the platform's line separator. `%.2f` displays two digits after the decimal point. Width and alignment let you make readable columns: `%10.2f` reserves a minimum width of ten, while `%-12s` left-aligns text in a minimum width of twelve.

Width is a minimum, not a truncation instruction. A long value can exceed the requested width. The number and type of arguments must agree with the placeholders. Passing a string to `%d` does not parse it; it can cause a formatting exception. Use `%%` for a literal percent sign, and prefer `%n` inside format strings when you want a normal platform line ending.

Locale affects decimal separators and other formatting details. The examples explicitly use `Locale.ROOT` to make documented inputs and outputs reproducible with a decimal point. A user-facing application may instead choose a user's locale deliberately. Silently depending on whatever happens to be configured on the test machine makes examples harder to compare.

<a id="video-11"></a>
<a id="topic-06-03"></a>
## Model compound growth one input at a time

The course's compound-interest project applies a formula. Our companion accepts a principal, an annual percentage, a positive compounding count per year, and a nonnegative duration. It also prints two geometry calculations to demonstrate Math and formatting in one complete program. This is a programming model with simplifying assumptions, not financial advice or a bank accounting implementation.

<!-- BEGIN example:06-math-formatting-and-growth/GrowthReport.java -->
<a id="examples-06"></a>

<a id="example-06-growthreport"></a>

### Example: GrowthReport

**Complete runnable example:** [GrowthReport.java](../examples/06-math-formatting-and-growth/GrowthReport.java)

```java
import java.util.Locale;
import java.util.Scanner;

public class GrowthReport {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in).useLocale(Locale.ROOT)) {
            System.out.println("Principal, annual percent, compounds/year, years:");
            double principal = input.nextDouble();
            double annualPercent = input.nextDouble();
            int compoundsPerYear = input.nextInt();
            double years = input.nextDouble();
            if (!Double.isFinite(principal) || !Double.isFinite(annualPercent)
                    || !Double.isFinite(years) || principal < 0 || annualPercent < 0
                    || compoundsPerYear <= 0 || years < 0) {
                System.out.println("Invalid growth inputs");
                return;
            }
            double rate = annualPercent / 100.0;
            double amount = principal * Math.pow(1 + rate / compoundsPerYear,
                    compoundsPerYear * years);
            if (!Double.isFinite(amount)) {
                System.out.println("Result exceeds numeric range");
                return;
            }
            System.out.printf(Locale.ROOT, "%-12s %10.2f%n", "Final amount", amount);
            System.out.printf(Locale.ROOT, "Ramp length: %.1f%n", Math.hypot(3, 4));
            System.out.printf(Locale.ROOT, "Circle area: %.2f%n", Math.PI * 2 * 2);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/06-math-formatting-and-growth/GrowthReport.java
java -cp .java-build GrowthReport
```

Supply these input lines in order:

```text
1000 5 1 2
```

Expected standard output (not including terminal echoes of typed input):

```text
Principal, annual percent, compounds/year, years:
Final amount    1102.50
Ramp length: 5.0
Circle area: 12.57
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:06-math-formatting-and-growth/GrowthReport.java -->

The model is `A = P * (1 + r/n)^(n*t)`. `P` is the starting amount, `r` is the annual rate expressed as a fraction, `n` is periods per year, and `t` is years. The input `5` means five percent, so `annualPercent / 100.0` converts it to `0.05`. Skipping that conversion would model five hundred percent. Parentheses keep the sum inside the power, and `Math.pow` supplies exponentiation.

The validation precedes the calculation. A compounding count of zero would make the model undefined, so it is rejected rather than left to floating-point infinity. Negative rates can be meaningful in other models, but this deliberately restricted exercise rejects them. A restriction is a contract choice; describe it instead of calling every excluded input universally invalid.

The finite-input and finite-result checks are supplemental defensive practice. Finite inputs can still generate an infinite result when the exponent is too large. Checking only the input is therefore insufficient for a program that promises an ordinary displayed result. We catch malformed text later; the numeric-token assumption still applies here.

<a id="topic-06-04"></a>
## Explain the output instead of memorizing it

For a principal of 1,000, a five-percent annual rate, annual compounding, and two years, the result is `1000 * 1.05 * 1.05 = 1102.5`. Formatting shows `1102.50`. This hand calculation gives an independent way to check the code. A zero rate should preserve the principal, and zero years should also preserve it. Those are useful properties even when a result cannot easily be calculated by hand.

Formatting does not convert the internal number into exact decimal currency. A double stores an approximation. For exact decimal calculations, the reference introduces `BigDecimal` constructed from strings and explicit rounding decisions. Even that API cannot choose a financial model or rounding policy for you.

When a numerical result is wrong, inspect the raw inputs, the percent conversion, the formula's grouping, and integer-versus-floating-point division before changing the output format. A beautifully aligned incorrect answer remains incorrect. Add intermediate prints temporarily or inspect variables in a debugger to find the first divergence from your hand trace.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-06"></a>
## Student practice

**[Open the student worksheet](../exercises/06-math-formatting-and-growth-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-06"></a>
## Recap and next steps

Know which Math operation expresses your need, and distinguish a formula's variables from its display. Key syntax includes `Math.pow(base, exponent)`, `System.out.printf(Locale.ROOT, format, values)`, and finite-value checks. Interview questions include “Does `%.2f` make a double exact?” and “How do floor and casting differ for negative numbers?”

Check that you can map each input to the growth formula, explain why the compounding count must be positive, predict the zero-rate case, and describe every placeholder in the report. Modify the report to show interest earned as a separate line, then verify it against the final amount minus the principal.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/06-math-formatting-and-growth-practice.md) · [Back to top](#chapter-6--math-utilities-formatted-output-and-growth-calculations) · [Next: Nested decisions and working with text](07-nested-decisions-and-strings.md)
<!-- END navigation -->
