<a id="chapter-12"></a>

# Chapter 12 — Methods, overloads, and scope

<!-- BEGIN classroom -->
[Previous: Counted loops and nested repetition](11-for-loops-and-nested-repetition.md) · [Course index](../README.md) · [Next: Building programs from smaller methods](13-balance-menu-and-dice-roller.md)

[Topics](#topics-and-examples) · [Examples](#example-methodworkshop) · **[Student worksheet](../exercises/12-methods-overloading-and-scope-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-12"></a>
**Prerequisites:** Review variables, call order and an array as a mutable box.

**Prepare for this chapter:**

- Open [MethodWorkshop.java](../examples/12-methods-overloading-and-scope/MethodWorkshop.java) with a before/after state table.
- Draw the width value, readings reference and array element separately.

**Prediction question:** “Does assigning a new parameter value affect the caller in the same way as mutating an array element?”

<a id="route-12"></a>
## Topics and examples

- [Give a reusable operation a name](#give-a-reusable-operation-a-name)
- [Share a name when parameter lists differ](#share-a-name-when-parameter-lists-differ)
- [Understand scope and value passing](#understand-scope-and-value-passing)
- [Design a small contract](#design-a-small-contract)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| MethodWorkshop | [View example](#example-methodworkshop) | [Open source](../examples/12-methods-overloading-and-scope/MethodWorkshop.java) |

**Demonstration focus:** Run both overloads, then trace change line by line. Discuss explicit method inputs and results instead of global variables.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 04:04:27–04:30:57 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 11. **Java baseline:** 21.

**Learning goals:**

- Parameters, arguments, return values, and void.
- Method signatures and overload selection.
- Local, block, instance, and static scope.
- Pass-by-value and method contracts (supplement).

**Watch alongside:**

- [04:04:27 — methods](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=14667s), [matching section](#give-a-reusable-operation-a-name).
- [04:19:51 — overloaded methods](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=15591s), [matching section](#share-a-name-when-parameter-lists-differ).
- [04:25:59 — variable scope](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=15959s), [matching section](#understand-scope-and-value-passing).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-12"></a>

<!-- BEGIN lesson-body -->
<a id="video-26"></a>
<a id="topic-12-01"></a>
## Give a reusable operation a name

A method groups instructions behind a name and a parameter list. A caller supplies arguments, the method does its work, and it may return a result. Methods let you describe a program as meaningful operations instead of one long sequence of low-level statements. Reuse is valuable, but so are clear responsibility and the ability to test a calculation independently from console input.

A declaration such as `static int perimeter(int width, int height)` says that callers provide two integers and receive an integer. `return` supplies that result and ends the method. A `void` method supplies no result value, although it can still print, mutate objects, or perform other work. Printing a result and returning it are different decisions: a returned value can be used in another calculation without producing console output.

Parameters are local names in the called method. Arguments are the caller's supplied expressions. The caller does not need variables with the same names as the parameters. A call such as `perimeter(3, 4)` works because the argument values are copied into the parameter variables. Parentheses invoke a method; merely writing its name does not perform the calculation.

<!-- BEGIN example:12-methods-overloading-and-scope/MethodWorkshop.java -->
<a id="examples-12"></a>

<a id="example-12-methodworkshop"></a>

### Example: MethodWorkshop

**Complete runnable example:** [MethodWorkshop.java](../examples/12-methods-overloading-and-scope/MethodWorkshop.java)

```java
public class MethodWorkshop {
    static int perimeter(int width, int height) {
        return 2 * (width + height);
    }

    static double perimeter(double radius) {
        return 2 * Math.PI * radius;
    }

    static void change(int value, int[] readings) {
        value = 99;
        readings[0] = 99;
        readings = new int[] {0};
    }

    public static void main(String[] args) {
        int width = 3;
        int[] readings = {5};
        System.out.println("Rectangle: " + perimeter(width, 4));
        System.out.printf(java.util.Locale.ROOT, "Circle: %.2f%n", perimeter(2.0));
        change(width, readings);
        System.out.println("Width: " + width + ", first reading: " + readings[0]);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/12-methods-overloading-and-scope/MethodWorkshop.java
java -cp .java-build MethodWorkshop
```

Expected standard output (not including terminal echoes of typed input):

```text
Rectangle: 14
Circle: 12.57
Width: 3, first reading: 99
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:12-methods-overloading-and-scope/MethodWorkshop.java -->

The rectangle method returns a result without reading input or printing. That small contract makes it easy to check zero dimensions, different sizes, and any chosen validation policy. The main method coordinates demonstration output. This separation is enough for a beginner; it does not require a framework or a layered enterprise architecture.

<a id="video-27"></a>
<a id="topic-12-02"></a>
## Share a name when parameter lists differ

Overloaded methods have the same name but different parameter lists. This example has a two-int rectangle calculation and a one-double circle calculation. The compiler chooses an applicable overload from the argument types and count at the call site. Return type alone cannot distinguish two overloads with otherwise identical signatures.

Use overloading when callers are asking the same conceptual operation with different inputs. Avoid using it to conceal unrelated work behind a convenient name. Numeric conversions can make an overload applicable even if a literal's type is not an exact match, but surprising overload sets can be hard to reason about. Prefer a small, unambiguous API for beginner programs.

`perimeter(width, 4)` selects the two-int version. `perimeter(2.0)` selects the one-double version. You cannot select the rectangle version merely because you assign a call's result to an int; overload selection does not work backward from a hoped-for return type in that way. Later, overriding will describe subclass behavior with an inherited signature; it is a different mechanism.

<a id="video-28"></a>
<a id="topic-12-03"></a>
## Understand scope and value passing

Scope determines where a name can be used. A local declared in a method belongs to that method's scope, and a block can introduce a narrower scope. Two unrelated methods can each have a local named `width`; those names do not create shared storage. A field belongs to an object or, if static, to a class. Do not turn a local calculation into global mutable state merely to avoid learning parameters and returns.

Java always passes arguments by value. For an int argument, the copied value is an integer. For an array or other object argument, the copied value is a reference. The method can use that copied reference to mutate the shared object, but assigning a different object to the parameter does not replace the caller's reference.

```mermaid
flowchart LR
    CW[caller width: 3] -. copy .-> PV[parameter value: 3 then 99]
    CR[caller readings reference] --> A[array element: 5 then 99]
    PR[parameter readings reference] --> A
    PR -. reassignment .-> B[new array element: 0]
```

In `change`, `value = 99` changes only the local parameter. `readings[0] = 99` mutates the array reached by both references. `readings = new int[] {0}` then changes only the parameter reference. The caller still sees its original array, now containing ninety-nine. This is pass-by-value of a reference, not pass-by-reference.

The array syntax is a small preview before Chapter 14. You can understand the argument-passing rule by treating the array as a mutable box. Do not infer that arrays have magical parameter rules; any mutable object reference follows the same copy principle.

<a id="topic-12-04"></a>
## Design a small contract

A useful method name says what result or action it provides. Document assumptions such as “dimensions are nonnegative.” Choose whether invalid arguments should be rejected, returned as an explicit absence, or handled elsewhere. The early perimeter method assumes valid small dimensions; a later version can validate and use a wider result type. Keeping the contract visible avoids treating every short example as a complete geometry library.

When debugging a method call, inspect the arguments just before the call, the parameter values just after entry, and the returned value before the caller uses it. A stack frame records a particular method invocation's execution state. Recursion and detailed JVM layout are outside this course; the conceptual call-frame model is enough to understand why separate calls have separate local variables.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-12"></a>
## Student practice

**[Open the student worksheet](../exercises/12-methods-overloading-and-scope-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-12"></a>
## Recap and next steps

Methods express operations with inputs and optional outputs. Overloading differs by parameters, scope limits name visibility, and Java passes values even when those values are references. Common mistakes include forgetting to use a returned value, confusing print with return, declaring an unnecessary static field, and thinking parameter reassignment replaces the caller's object.

Interview questions include “Can return type alone overload a method?” and “Why can a method change an array element but not replace the caller's array variable?” Check that you can answer both using the actual code, predict its final line, and extract another pure calculation without moving console reads into it.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/12-methods-overloading-and-scope-practice.md) · [Back to top](#chapter-12--methods-overloads-and-scope) · [Next: Building programs from smaller methods](13-balance-menu-and-dice-roller.md)
<!-- END navigation -->
