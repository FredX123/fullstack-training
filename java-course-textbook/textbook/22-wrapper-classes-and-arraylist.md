<a id="chapter-22"></a>

# Chapter 22 — Wrappers and resizable lists

<!-- BEGIN classroom -->
[Previous: Encapsulation and object relationships](21-encapsulation-aggregation-and-composition.md) · [Course index](../README.md) · [Next: Exceptions and text files](23-exceptions-and-text-files.md)

[Topics](#topics-and-examples) · [Examples](#example-attendancelist) · **[Student worksheet](../exercises/22-wrapper-classes-and-arraylist-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-22"></a>
**Prerequisites:** Review arrays, primitive/reference distinctions and the purpose of generic angle brackets.

**Prepare for this chapter:**

- Open [AttendanceList.java](../examples/22-wrapper-classes-and-arraylist/AttendanceList.java); prepare a removal comparison using [1,2,1].
- Explain Integer boxing/unboxing and the difference between a mutable list and List.of.

**Prediction question:** “Does remove(1) remove the value one or the element at position one? How can the intended overload be explicit?”

<a id="route-22"></a>
## Topics and examples

- [Use primitive values where objects are required](#use-primitive-values-where-objects-are-required)
- [Let a list manage a changing element count](#let-a-list-manage-a-changing-element-count)
- [Beware the remove overloads](#beware-the-remove-overloads)
- [Compare arrays and lists by requirements](#compare-arrays-and-lists-by-requirements)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| AttendanceList | [View example](#example-attendancelist) | [Open source](../examples/22-wrapper-classes-and-arraylist/AttendanceList.java) |

**Demonstration focus:** Trace add, set and remove before/after state, then discuss null unboxing and safe removal.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 08:45:17–09:05:29 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapter 21. **Java baseline:** 21.

**Learning goals:**

- Wrapper classes, boxing, unboxing, and parsing.
- ArrayList element types and resizing.
- Adding, replacing, finding, iterating, and removing.
- Arrays versus lists; null unboxing and removal overloads.

**Watch alongside:**

- [08:45:17 — wrapper classes](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=31517s), [matching section](#use-primitive-values-where-objects-are-required).
- [08:55:51 — arraylists](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=32151s), [matching section](#let-a-list-manage-a-changing-element-count).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-22"></a>

<!-- BEGIN lesson-body -->
<a id="video-55"></a>
<a id="topic-22-01"></a>
## Use primitive values where objects are required

Java provides wrapper classes such as Integer, Double, Character, and Boolean for primitive values. Generic collections hold reference types, so `List<int>` is invalid while `List<Integer>` is valid. Boxing converts a primitive value to a corresponding wrapper reference; unboxing extracts the primitive value. Autoboxing and auto-unboxing let the compiler insert these conversions in many common contexts.

`counts.add(10)` boxes ten into an Integer. An enhanced-for variable declared as int unboxes each element. A null Integer cannot be unboxed: `int n = maybeNull;` throws a NullPointerException when the wrapper reference is null. Wrapper availability does not turn null into numeric zero.

Wrapper classes also provide utility methods. `Integer.parseInt("12")` returns an int parsed from text; `Integer.valueOf("12")` returns an Integer. Invalid input can throw NumberFormatException. Parsing is separate from casting: `(int)` cannot convert arbitrary text into a number. Compare wrapper content using `equals` or deliberate primitive values, not reference identity with `==`. Caching can make identity comparisons appear to work for some values and fail for others.

<a id="video-56"></a>
<a id="topic-22-02"></a>
## Let a list manage a changing element count

An ArrayList is a resizable indexed list. Its size is the number of stored elements, while its internal capacity is an implementation detail related to allocated storage. Adding an element increases size; you do not manually allocate a second array for each edit. It preserves list order and permits duplicates and null entries.

<!-- BEGIN example:22-wrapper-classes-and-arraylist/AttendanceList.java -->
<a id="examples-22"></a>

<a id="example-22-attendancelist"></a>

### Example: AttendanceList

**Complete runnable example:** [AttendanceList.java](../examples/22-wrapper-classes-and-arraylist/AttendanceList.java)

```java
import java.util.ArrayList;
import java.util.List;

public class AttendanceList {
    public static void main(String[] args) {
        List<Integer> counts = new ArrayList<>();
        counts.add(10);
        counts.add(Integer.parseInt("12"));
        counts.add(10);
        counts.set(1, 14);
        counts.remove(Integer.valueOf(10));
        int total = 0;
        for (int count : counts) {
            total += count;
        }
        System.out.println(counts);
        System.out.println("Total: " + total);
        System.out.println("First: " + counts.get(0));
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/22-wrapper-classes-and-arraylist/AttendanceList.java
java -cp .java-build AttendanceList
```

Expected standard output (not including terminal echoes of typed input):

```text
[14, 10]
Total: 24
First: 14
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:22-wrapper-classes-and-arraylist/AttendanceList.java -->

The variable is declared as `List<Integer>` and constructed as `new ArrayList<>()`. Depending on the List interface keeps ordinary calling code focused on supported list operations. The diamond lets the compiler infer the constructor's type arguments from context; it does not remove compile-time type checking.

`add` appends, `set` replaces an existing position, `get` retrieves, and `size()` counts elements. A set operation requires an existing index; it does not fill unallocated positions. The initial list `[10, 12, 10]` becomes `[10, 14, 10]` after replacement. Removing the first matching value ten leaves `[14, 10]`, so the final total is twenty-four.

<a id="topic-22-03"></a>
## Beware the remove overloads

For a List of Integers, `remove(1)` means remove the element at index one. `remove(Integer.valueOf(10))` means remove the first element equal to the value ten. The literal argument's type changes which overload is selected. This is not an arbitrary quirk; List supports both position-based and value-based removal, and int happens to be both an element-related value and an index type.

| Operation | Meaning | Bounds or result |
| --- | --- | --- |
| `add(value)` | Append | Size grows |
| `get(i)` | Read position i | `0 <= i < size()` |
| `set(i, value)` | Replace position i | Same valid positions as get |
| `remove(i)` | Remove by position | Later indices shift left |
| `remove(object)` | Remove first equal value | Returns whether something was removed |
| `contains(object)` | Test membership | Uses equality, not your custom search text policy |

Removing while traversing with an enhanced-for loop can invalidate its iterator and cause ConcurrentModificationException. The “concurrent” name does not require multiple threads; modifying through the wrong path in a single thread can trigger it. Use an iterator's supported removal, a suitable `removeIf`, or a carefully reasoned indexed strategy when that operation is required.

<a id="topic-22-04"></a>
## Compare arrays and lists by requirements

Arrays have fixed length and can store primitives directly. Lists provide a changing size and collection operations but generic element types must be reference types. Neither choice automatically validates your data or gives permanent identity to an index. ArrayList random indexed access is constant-time; a search is linear, and inserting/removing in the middle requires shifting elements. Amortized append is constant-time, though an occasional growth operation costs more.

`List.of(...)` creates an unmodifiable list and rejects null elements. Calling add on it fails; it is not just shorthand for a new mutable ArrayList. To make a mutable copy, use `new ArrayList<>(List.of(...))`. An unmodifiable list also does not make mutable objects stored inside it immutable.

Test duplicates, empty lists, absent values, and both removal overloads. If a list result surprises you, inspect its contents before and after every mutation and note whether you used an index or a value. A printed list is a debugging aid, not a substitute for a defined storage contract.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-22"></a>
## Student practice

**[Open the student worksheet](../exercises/22-wrapper-classes-and-arraylist-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-22"></a>
## Recap and next steps

Wrappers bridge primitive values and object-based APIs; lists manage dynamic indexed storage. Common mistakes include `List<int>`, null unboxing, wrapper identity comparison, confusing capacity with size, and accidentally removing by index. Interview questions include “Why use Integer in a generic list?” and “What does `remove(1)` do on a List of Integers?”

Check that you can trace all mutations and explain the total without running the program. Add a second duplicate and remove only one occurrence, then compare that rule with removing all matching values. Preserve the distinction between value equality and list position.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/22-wrapper-classes-and-arraylist-practice.md) · [Back to top](#chapter-22--wrappers-and-resizable-lists) · [Next: Exceptions and text files](23-exceptions-and-text-files.md)
<!-- END navigation -->
