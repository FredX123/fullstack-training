<a id="chapter-07"></a>

# Chapter 7 — Nested decisions and working with text

<!-- BEGIN classroom -->
[Previous: Math utilities, formatted output, and growth calculations](06-math-formatting-and-growth.md) · [Course index](../README.md) · [Next: Conversions and conditional expressions](08-conversions-and-conditional-expressions.md)

[Topics](#topics-and-examples) · [Examples](#example-contactlabel) · **[Student worksheet](../exercises/07-nested-decisions-and-strings-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-07"></a>
**Prerequisites:** Review nested conditions, string variables and comparisons.

**Prepare for this chapter:**

- Open [ContactLabel.java](../examples/07-nested-decisions-and-strings/ContactLabel.java); prepare Mina@MUSEUM, Mina@ and @museum.
- Draw string indices and mark the delimiter and substring boundaries.

**Prediction question:** “What does indexOf return when @ is absent? Can that result safely be used for slicing?”

<a id="route-07"></a>
## Topics and examples

- [A question inside another question](#a-question-inside-another-question)
- [Strings are objects with useful operations](#strings-are-objects-with-useful-operations)
- [Extract a part only after finding its boundaries](#extract-a-part-only-after-finding-its-boundaries)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| ContactLabel | [View example](#example-contactlabel) | [Open source](../examples/07-nested-decisions-and-strings/ContactLabel.java) |

**Demonstration focus:** Predict all three paths. Compare equals with ==, then inspect the returned results of strip and case conversion.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 02:03:47–02:27:00 · **Study:** about 105 minutes, excluding exercises.

**Prerequisites:** Chapter 6. **Java baseline:** 21.

**Learning goals:**

- Nested conditions and readable alternatives.
- String length, characters, case conversion, trimming, and equality.
- Finding text and taking substrings.
- Index boundaries, immutable strings, and missing delimiters.

**Watch alongside:**

- [02:03:47 — nested if statements 🎟️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=7427s), [matching section](#a-question-inside-another-question).
- [02:10:20 — string methods](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=7820s), [matching section](#strings-are-objects-with-useful-operations).
- [02:18:55 — substrings](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=8335s), [matching section](#extract-a-part-only-after-finding-its-boundaries).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-07"></a>

<!-- BEGIN lesson-body -->
<a id="video-12"></a>
<a id="topic-07-01"></a>
## A question inside another question

A nested `if` is an `if` inside another branch. It is useful when the second question makes sense only after the first condition is satisfied. For example, after checking whether a visitor has a pass, you might check whether that pass permits a special event. The outer condition controls whether the inner decision is reached at all.

Nested branches can also represent independent adjustments, such as applying a student reduction and then a separate membership reduction. Before coding, decide whether the rules are exclusive or cumulative. Replacing two independent conditions with `else if` can accidentally prevent a person who qualifies for both from receiving both. Nesting itself does not determine the policy; the structure you write does.

As nesting grows, tracing becomes harder. Give conditions meaningful names, use braces, and avoid adding an `else` whose matching `if` is visually unclear. Java associates an `else` with the nearest unmatched `if`, not with whichever indentation looks convincing. Chapter 9 introduces logical operators that can combine conditions; Chapter 12 introduces methods that can give a complex decision a clear name.

<a id="video-13"></a>
<a id="topic-07-02"></a>
## Strings are objects with useful operations

A `String` is immutable text. Its methods let you inspect or derive text without changing the existing string's contents. `length()` returns a count of UTF-16 code units, `charAt(index)` reads one code unit, and `indexOf` searches for a character or substring. `strip()` removes leading and trailing whitespace according to its documented Unicode-aware whitespace definition; `trim()` uses an older, narrower character rule. Neither removes spaces in the middle.

`toLowerCase` and `toUpperCase` return converted strings. For program commands and reproducible examples, explicitly choose `Locale.ROOT`. Human-language casing may require an appropriate user locale. Ignoring the returned value is a common error: calling `name.strip();` by itself does not update the variable. Assign the result when you want to use it later.

Text equality uses `equals`, or `equalsIgnoreCase` when that rule matches the problem. `==` compares references. It can appear to work for certain string literals because literals can share an interned object; that does not make it a content-comparison operation. Test with actual typed input or separately constructed strings to expose the difference. Null references require a guard before calling an instance method, or a deliberate null-safe comparison such as `"quit".equals(command)`.

| Operation on `"Prisms"` | Result | Boundary to remember |
| --- | --- | --- |
| `length()` | 6 | Last valid index is five |
| `charAt(0)` | `'P'` | Index zero is the first position |
| `indexOf('s')` | 3 | Returns the first match |
| `indexOf('@')` | -1 | Absence is not index zero |
| `substring(0, 3)` | `"Pri"` | End index is excluded |

<a id="video-14"></a>
<a id="topic-07-03"></a>
## Extract a part only after finding its boundaries

The companion program splits a simple label of the form `name@place`. Its purpose is to teach delimiter search and substrings, not to validate Internet email addresses. Real email syntax and identity verification are different problems. State that boundary so a small string example does not turn into a misleading validator.

<!-- BEGIN example:07-nested-decisions-and-strings/ContactLabel.java -->
<a id="examples-07"></a>

<a id="example-07-contactlabel"></a>

### Example: ContactLabel

**Complete runnable example:** [ContactLabel.java](../examples/07-nested-decisions-and-strings/ContactLabel.java)

```java
import java.util.Locale;
import java.util.Scanner;

public class ContactLabel {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Contact label (name@place):");
            String label = input.nextLine().strip();
            int separator = label.indexOf('@');
            if (separator > 0) {
                if (separator < label.length() - 1) {
                    String name = label.substring(0, separator);
                    String place = label.substring(separator + 1);
                    System.out.println("Name: " + name);
                    System.out.println("Place: " + place.toLowerCase(Locale.ROOT));
                    System.out.println("Is admin: " + name.equalsIgnoreCase("admin"));
                } else {
                    System.out.println("Missing place");
                }
            } else {
                System.out.println("Missing name or separator");
            }
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/07-nested-decisions-and-strings/ContactLabel.java
java -cp .java-build ContactLabel
```

Supply these input lines in order:

```text
  Mina@MUSEUM  
```

Expected standard output (not including terminal echoes of typed input):

```text
Contact label (name@place):
Name: Mina
Place: museum
Is admin: false
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:07-nested-decisions-and-strings/ContactLabel.java -->

`indexOf('@')` returns the delimiter's index or minus one. The first condition requires at least one character before it. The nested condition requires a character after it. Only then does the program call `substring(0, separator)` and `substring(separator + 1)`. The delimiter is excluded from both pieces because the first end index stops before it and the second start index skips it.

```text
M i n a @ M U S E U M
0 1 2 3 4 5 6 7 8 9 10
        ^ delimiter
substring(0, 4) -> Mina
substring(5)    -> MUSEUM
```

Start indices are inclusive; end indices are exclusive. Valid substring bounds satisfy `0 <= start <= end <= length`. Empty substrings are allowed when start equals end. A missing delimiter must be handled before treating its minus-one result as a useful index. Otherwise a simple absent input can become an indexing exception.

The input is stripped once, then derived pieces are stored in separate variables. Lowercasing the place for display does not mutate `label` or `place`. An input such as `Mina@@Museum` is accepted by this deliberately simple splitter; if you require exactly one delimiter, add that rule explicitly and test it. It is better to document a small contract than to imply a comprehensive one.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-07"></a>
## Student practice

**[Open the student worksheet](../exercises/07-nested-decisions-and-strings-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-07"></a>
## Recap and next steps

Nested conditions express dependent questions, and string methods express operations on immutable text. Common mistakes are an unguarded `indexOf` result, confusing length with the last index, using `==` for content, and forgetting to retain a returned string. Interview questions include “Why can `==` sometimes appear to work?” and “Why does substring exclude its end index?” The latter convention makes a slice's length `end - start` and supports adjacent non-overlapping slices.

Check that you can trace the missing-name and missing-place paths, explain both substring boundaries, and identify which operations create derived text. Modify the splitter to report the original place as well as its normalized form. Predict both lines before executing.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/07-nested-decisions-and-strings-practice.md) · [Back to top](#chapter-7--nested-decisions-and-working-with-text) · [Next: Conversions and conditional expressions](08-conversions-and-conditional-expressions.md)
<!-- END navigation -->
