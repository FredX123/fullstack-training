<a id="chapter-02"></a>

# Chapter 2 — Values, types, and variables

<!-- BEGIN classroom -->
[Previous: Your first Java program](01-your-first-java-program.md) · [Course index](../README.md) · [Next: Console input and a story generator](03-console-input-and-story-generator.md)

[Topics](#topics-and-examples) · [Examples](#example-registration) · **[Student worksheet](../exercises/02-values-types-and-variables-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-02"></a>
**Prerequisites:** The student can run the Chapter 1 program.

**Prepare for this chapter:**

- Open [Registration.java](../examples/02-values-types-and-variables/Registration.java) and draw separate boxes for guests and copiedGuests.
- Have one int, double, char, boolean and String value ready; defer a full object model.

**Prediction question:** “When guests changes to 4, will copiedGuests change too?”

<a id="route-02"></a>
## Topics and examples

- [A name for a changing value](#a-name-for-a-changing-value)
- [Choose a type that describes the data](#choose-a-type-that-describes-the-data)
- [Values and references](#values-and-references)
- [Conversions and expressions](#conversions-and-expressions)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| Registration | [View example](#example-registration) | [Open source](../examples/02-values-types-and-variables/Registration.java) |

**Demonstration focus:** Trace assignments, then change a type or quotation mark and inspect the compiler message. Compare string concatenation with and without arithmetic parentheses.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 00:10:58–00:31:30 · **Study:** about 75 minutes, excluding exercises.

**Prerequisites:** Chapter 1. **Java baseline:** 21.

**Learning goals:**

- Declaration, initialization, assignment, and naming.
- int, double, char, boolean, and String.
- Primitive values and references.
- All eight primitive types and conversions (supplement).

**Watch alongside:**

- [00:10:58 — variables](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=658s), [matching section](#a-name-for-a-changing-value).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-02"></a>

<!-- BEGIN lesson-body -->
<a id="video-2"></a>
<a id="topic-02-01"></a>
## A name for a changing value

A variable is a named place in a program's state. Its **type** determines which values it can hold and which operations are meaningful. `int guests = 3;` declares an integer variable, gives it the name `guests`, and initializes it to three. The name lets later statements refer to the value without repeating an unexplained number. Types make assumptions visible and allow the compiler to reject many mistakes before execution.

Declaration introduces a variable; initialization supplies its first value; assignment changes its current value. The assignment operator `=` means “evaluate the right side and store the result on the left.” It does not express an algebraic equation that remains true forever. After `int earlier = guests;`, changing `guests` does not retroactively change `earlier`. Each primitive variable holds its own value.

<!-- BEGIN example:02-values-types-and-variables/Registration.java -->
<a id="examples-02"></a>

<a id="example-02-registration"></a>

### Example: Registration

**Complete runnable example:** [Registration.java](../examples/02-values-types-and-variables/Registration.java)

```java
public class Registration {
    public static void main(String[] args) {
        String name = "Mina";
        int guests = 3;
        double hours = 1.5;
        char room = 'B';
        boolean confirmed = true;
        int copiedGuests = guests;
        guests = 4;
        System.out.println(name + ": room " + room);
        System.out.println("Guests: " + guests + ", earlier: " + copiedGuests);
        System.out.println("Hours: " + hours);
        System.out.println("Confirmed: " + confirmed);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/02-values-types-and-variables/Registration.java
java -cp .java-build Registration
```

Expected standard output (not including terminal echoes of typed input):

```text
Mina: room B
Guests: 4, earlier: 3
Hours: 1.5
Confirmed: true
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:02-values-types-and-variables/Registration.java -->

The `copiedGuests` variable records the value at the moment of initialization. Reassigning `guests` to four changes only that variable, so the output preserves the earlier count. This small trace is the foundation for understanding loops, method arguments, and object references. Write the value of every variable after each assignment when a program surprises you.

<a id="topic-02-02"></a>
## Choose a type that describes the data

Use `int` for ordinary whole-number counts, `double` for approximate measurements, `boolean` for a true/false condition, and `char` for a single UTF-16 code unit. `String` represents text and is a reference type. A `char` literal uses single quotes, as in `'B'`; a string uses double quotes, as in `"Mina"`. A Boolean is `true` or `false`, not the text `"true"` and not the integer one.

The eight primitive types are a small fixed part of Java's type system. The course introduces the commonly used ones; this table supplements it with the complete set.

| Type | Size or meaning | Typical use |
| --- | --- | --- |
| `byte` | Signed 8-bit integer | Binary data |
| `short` | Signed 16-bit integer | Specialized compact numeric storage |
| `int` | Signed 32-bit integer | Counts and array indices |
| `long` | Signed 64-bit integer | Larger counts; write `3000000000L` |
| `float` | IEEE 754 binary32 | Approximate values; write `1.5f` |
| `double` | IEEE 754 binary64 | General approximate measurements |
| `char` | Unsigned 16-bit UTF-16 code unit | Text processing at code-unit level |
| `boolean` | Exactly two logical values | Conditions and flags |

A Java `char` is not guaranteed to represent a complete human-perceived character: some Unicode characters use two UTF-16 code units, and visible symbols can combine multiple characters. The ASCII letters in the early exercises avoid that complexity; the distinction matters when handling arbitrary text.

Integers have finite ranges. An `int` cannot store 3 billion. A `long` literal normally needs `L` when its value does not fit an `int`. Ordinary integer overflow wraps rather than automatically reporting an error. For example, adding one to the largest `int` produces the smallest `int`. Choose a suitable range and validate external data; later, `Math.addExact` is useful when overflow must be detected.

<a id="topic-02-03"></a>
## Values and references

Primitive variables hold primitive values. A reference variable holds a reference to an object, or the special value `null`. It is helpful to draw an arrow from a `String` variable to a string object, but do not treat the arrow as a numeric address you can manipulate in Java.

```mermaid
flowchart LR
    G[guests: 4]
    P[copiedGuests: 3]
    N[name reference] --> S[String object: Mina]
```

The diagram distinguishes independent integer values from a reference to text. Assigning a reference copies the reference, not a deep copy of the object. Strings are immutable, so string operations produce a result rather than changing existing string contents. Mutable objects in Chapter 17 will make shared references more visible.

A local variable must be definitely assigned before you read it. `int count;` alone does not make reading `count` safe. Object fields and array elements have default values, but local variables do not receive an automatically usable default. Relying on a rule from a different context is a common source of beginner confusion.

<a id="topic-02-04"></a>
## Conversions and expressions

Java permits many widening numeric conversions, such as `int` to `double`. A narrowing conversion often needs a cast: `(int) 3.9` produces three by discarding the fractional part toward zero. A cast expresses a conversion; it does not round to the nearest integer or validate whether losing information was appropriate. Even a widening conversion such as `long` to `double` can lose precision for sufficiently large values.

String concatenation uses `+`. Evaluation groups left to right: `"Total: " + 2 + 3` gives `Total: 23`, while `"Total: " + (2 + 3)` gives `Total: 5`. Parentheses make the intended calculation explicit. Java does not automatically parse a numeric string simply because you assign it to a numeric variable; parsing is a separate operation introduced later.

Use `final` when a variable should not be reassigned after initialization. `final int rooms = 4;` protects that binding. A final reference does not automatically make its object immutable. Give variables descriptive lower-camel-case names such as `guestCount`, and give classes upper-camel-case names such as `Registration`. Prefer a name that explains a value's role over one that merely repeats its type.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-02"></a>
## Student practice

**[Open the student worksheet](../exercises/02-values-types-and-variables-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-02"></a>
## Recap and next steps

Key syntax includes `type name = value;`, assignment, string/character literals, and explicit casts. Common mistakes are confusing `=` with equality, using the wrong quote style, reading an uninitialized local, expecting assignment to create a permanent relationship, and assuming all numbers are exact. Interview questions include “What is the difference between a primitive and a reference?” and “Does a cast round a decimal?”

Check that you can predict both guest counts in the example, choose types for a room label and a confirmation flag, and explain why `String` is not a primitive. Change one variable at a time and observe which output lines depend on it. See the [Java 21 type rules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html) for the formal definitions.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/02-values-types-and-variables-practice.md) · [Back to top](#chapter-2--values-types-and-variables) · [Next: Console input and a story generator](03-console-input-and-story-generator.md)
<!-- END navigation -->
