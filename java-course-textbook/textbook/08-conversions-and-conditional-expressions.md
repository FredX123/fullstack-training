<a id="chapter-08"></a>

# Chapter 8 — Conversions and conditional expressions

<!-- BEGIN classroom -->
[Previous: Nested decisions and working with text](07-nested-decisions-and-strings.md) · [Course index](../README.md) · [Next: Switches, calculators, and combined conditions](09-switches-calculator-and-logic.md)

[Topics](#topics-and-examples) · [Examples](#example-unitconverter) · **[Student worksheet](../exercises/08-conversions-and-conditional-expressions-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-08"></a>
**Prerequisites:** Review conditions, floating-point division and formula grouping.

**Prepare for this chapter:**

- Open [UnitConverter.java](../examples/08-conversions-and-conditional-expressions/UnitConverter.java); prepare c-f 0, f-c 212 and kg-lb 1.
- Keep input unit, target unit and conversion direction beside the formulas.

**Prediction question:** “How does removing the parentheses from (f - 32) * 5.0 / 9.0 change its meaning?”

<a id="route-08"></a>
## Topics and examples

- [A conversion is a directional relationship](#a-conversion-is-a-directional-relationship)
- [Select a value with the conditional operator](#select-a-value-with-the-conditional-operator)
- [Temperature includes an offset](#temperature-includes-an-offset)
- [Use properties as well as examples](#use-properties-as-well-as-examples)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| UnitConverter | [View example](#example-unitconverter) | [Open source](../examples/08-conversions-and-conditional-expressions/UnitConverter.java) |

**Demonstration focus:** Check two known temperature points, then a round trip. Compare a simple conditional expression with an if statement for readability.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 02:27:00–02:49:05 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapter 7. **Java baseline:** 21.

**Learning goals:**

- Course project: weight converter; original distance converter companion.
- The conditional operator as an expression.
- Course project: temperature converter; original unit-conversion companion.
- Formula direction, validation, and boundary checks.

**Watch alongside:**

- [02:27:00 — weight converter 🏋️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=8820s), [matching section](#a-conversion-is-a-directional-relationship).
- [02:35:19 — ternary operator](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=9319s), [matching section](#select-a-value-with-the-conditional-operator).
- [02:41:10 — temperature converter 🌡️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=9670s), [matching section](#temperature-includes-an-offset).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-08"></a>

<!-- BEGIN lesson-body -->
<a id="video-15"></a>
<a id="topic-08-01"></a>
## A conversion is a directional relationship

The course's weight converter applies a formula selected by a user. A conversion program needs three separate decisions: what unit the input uses, what formula transforms it, and what unit labels the result. If any one is wrong, even a plausible numerical answer becomes misleading. Keep the direction visible in the mode name instead of using a bare “option 1” throughout the calculation.

The companion below supports weight, distance, and temperature conversions. It groups related modes so that each branch clearly defines both a result and its unit. Weight conversion uses an approximate factor of 2.2046226218 pounds per kilogram. Distance uses the exact defined relationship of 1.609344 kilometres per mile, represented approximately as a double. The distinction between a definition and its stored approximation matters when explaining precision.

Multiplying converts in one direction; dividing by the same nonzero factor converts back. Do not multiply in both directions simply because both outputs look reasonable. A useful property check is a round trip: converting from A to B and back should recover approximately the starting measurement, within floating-point error.

<a id="video-16"></a>
<a id="topic-08-02"></a>
## Select a value with the conditional operator

The conditional operator has the form `condition ? valueWhenTrue : valueWhenFalse`. It is an **expression**, so it produces a value that can be assigned, returned, or passed to another operation. An `if` statement controls execution of statements. You can often express the same simple choice either way, but the two constructs play different grammatical roles.

Only the selected second or third operand is evaluated. This allows a conditional expression to avoid an operation in the unchosen branch, although ordinary readable validation is often clearer than packing safeguards into a large expression. Both value alternatives must have compatible types under Java's rules. Do not use a ternary as an excuse for nested puzzles or side effects.

| Requirement | Suitable form |
| --- | --- |
| Select a short unit label | Conditional expression |
| Choose between two simple formulas | Conditional expression, if readable |
| Print a message and exit on invalid data | `if` statement |
| Perform several distinct steps per branch | Usually `if`/`else` or a method |

In the code, `mode.equals("kg-lb") ? ... : ...` chooses between the two known directions after the outer branch has established that the mode is one of them. That outer guarantee is important: a ternary's false alternative is not automatically “invalid input.” It merely means its condition is false.

<a id="video-17"></a>
<a id="topic-08-03"></a>
## Temperature includes an offset

Temperature conversion differs from pure scaling because Celsius and Fahrenheit have different zero points. Celsius to Fahrenheit is `c * 9.0 / 5.0 + 32`; Fahrenheit to Celsius is `(f - 32) * 5.0 / 9.0`. Parentheses keep the offset subtraction before scaling in the inverse formula. Floating-point operands prevent an integer ratio such as `5 / 9` from becoming zero.

<!-- BEGIN example:08-conversions-and-conditional-expressions/UnitConverter.java -->
<a id="examples-08"></a>

<a id="example-08-unitconverter"></a>

### Example: UnitConverter

**Complete runnable example:** [UnitConverter.java](../examples/08-conversions-and-conditional-expressions/UnitConverter.java)

```java
import java.util.Locale;
import java.util.Scanner;

public class UnitConverter {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in).useLocale(Locale.ROOT)) {
            System.out.println("Mode (kg-lb/lb-kg/km-mi/mi-km/c-f/f-c), then value:");
            String mode = input.next();
            double value = input.nextDouble();
            if (!Double.isFinite(value)) {
                System.out.println("Use a finite value");
                return;
            }
            double result;
            String unit;
            if (mode.equals("kg-lb") || mode.equals("lb-kg")) {
                result = mode.equals("kg-lb") ? value * 2.2046226218 : value / 2.2046226218;
                unit = mode.equals("kg-lb") ? "lb" : "kg";
            } else if (mode.equals("km-mi") || mode.equals("mi-km")) {
                result = mode.equals("km-mi") ? value / 1.609344 : value * 1.609344;
                unit = mode.equals("km-mi") ? "mi" : "km";
            } else if (mode.equals("c-f") || mode.equals("f-c")) {
                result = mode.equals("c-f") ? value * 9.0 / 5.0 + 32 : (value - 32) * 5.0 / 9.0;
                unit = mode.equals("c-f") ? "F" : "C";
            } else {
                System.out.println("Unknown conversion");
                return;
            }
            System.out.printf(Locale.ROOT, "%.2f %s%n", result, unit);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/08-conversions-and-conditional-expressions/UnitConverter.java
java -cp .java-build UnitConverter
```

Supply these input lines in order:

```text
kg-lb 1
```

Expected standard output (not including terminal echoes of typed input):

```text
Mode (kg-lb/lb-kg/km-mi/mi-km/c-f/f-c), then value:
2.20 lb
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:08-conversions-and-conditional-expressions/UnitConverter.java -->

The scanner reads one mode token and one numeric value. It uses an explicit locale so a decimal point has a reproducible meaning. A finite-value check prevents NaN or infinity from silently entering the example's model. The code does not ban negative temperatures, because they are meaningful. Negative masses are outside a usual physical model but are currently accepted as arithmetic inputs; tightening that rule should be a deliberate mode-specific validation change.

The assignment of `unit` occurs in the same branch as `result`, which reduces the chance of displaying a correct value with the wrong label. The unknown-mode branch returns before either value is printed. Java's definite-assignment checks help ensure those variables are initialized on every continuing path.

<a id="topic-08-04"></a>
## Use properties as well as examples

| Check | Expected relationship |
| --- | --- |
| `0 c-f` | 32 Fahrenheit |
| `212 f-c` | 100 Celsius |
| `1.609344 km-mi` | Approximately one mile |
| `1 kg-lb`, then convert back | Approximately one kilogram |
| Unknown mode | Clear message rather than a guessed formula |

Known reference points can reveal swapped operations quickly. An arbitrary value may produce a believable but wrong result. Round-trip tests are helpful but not sufficient alone: two mutually wrong formulas could undo each other. Combine independent known points with properties and explicit input validation.

Formatting to two decimals makes the output concise. It also loses visible information, so do not feed the rounded display back into a high-precision round-trip check and expect exact recovery. Compare numerical results with an appropriate tolerance, or explain that your exercise promises only a display rounded to a chosen precision.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-08"></a>
## Student practice

**[Open the student worksheet](../exercises/08-conversions-and-conditional-expressions-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-08"></a>
## Recap and next steps

The conditional operator selects one value, and a conversion requires direction, arithmetic, and units. Common mistakes include reversing the factor, forgetting the Fahrenheit offset, writing `5 / 9` as integer division, and treating every false ternary condition as invalid. Interview questions include “How does an expression differ from a statement?” and “Are both ternary alternatives evaluated?”

Check that you can derive the inverse of a scale factor, trace the program's unknown mode, explain why the temperature formulas use doubles, and choose a known boundary to test. Add a centimetres/metres pair and retain the same separation between mode, calculation, and unit label.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/08-conversions-and-conditional-expressions-practice.md) · [Back to top](#chapter-8--conversions-and-conditional-expressions) · [Next: Switches, calculators, and combined conditions](09-switches-calculator-and-logic.md)
<!-- END navigation -->
