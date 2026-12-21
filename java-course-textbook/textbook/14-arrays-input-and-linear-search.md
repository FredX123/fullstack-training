<a id="chapter-14"></a>

# Chapter 14 — Arrays, input, and linear search

<!-- BEGIN classroom -->
[Previous: Building programs from smaller methods](13-balance-menu-and-dice-roller.md) · [Course index](../README.md) · [Next: Varargs, two-dimensional arrays, and quizzes](15-varargs-2d-arrays-and-quiz.md)

[Topics](#topics-and-examples) · [Examples](#example-workshopsearch) · **[Student worksheet](../exercises/14-arrays-input-and-linear-search-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-14"></a>
**Prerequisites:** Review for loops, method arguments and string content comparison.

**Prepare for this chapter:**

- Open [WorkshopSearch.java](../examples/14-arrays-input-and-linear-search/WorkshopSearch.java); prepare zero names, two names and an absent target.
- Draw indices zero through length minus one, with -1 reserved for absence.

**Prediction question:** “How many search-body executions occur for an empty array? May an absent result be used directly as an index?”

<a id="route-14"></a>
## Topics and examples

- [Store a fixed-size sequence](#store-a-fixed-size-sequence)
- [Allocate before filling](#allocate-before-filling)
- [Search in a predictable order](#search-in-a-predictable-order)
- [Preserve the distinction between position and identity](#preserve-the-distinction-between-position-and-identity)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| WorkshopSearch | [View example](#example-workshopsearch) | [Open source](../examples/14-arrays-input-and-linear-search/WorkshopSearch.java) |

**Demonstration focus:** Demonstrate filling, first match and absence. Change < to <= in a copy and explain why absence often exposes that defect.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 05:03:26–05:28:07 · **Study:** about 105 minutes, excluding exercises.

**Prerequisites:** Chapter 13. **Java baseline:** 21.

**Learning goals:**

- Creating fixed-size arrays and reading length.
- Indexed and enhanced-for traversal.
- Filling arrays from input.
- Linear search, absent values, and empty arrays.

**Watch alongside:**

- [05:03:26 — arrays](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=18206s), [matching section](#store-a-fixed-size-sequence).
- [05:12:35 — enter user input into an array ➡️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=18755s), [matching section](#allocate-before-filling).
- [05:20:38 — search an array](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=19238s), [matching section](#search-in-a-predictable-order).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-14"></a>

<!-- BEGIN lesson-body -->
<a id="video-31"></a>
<a id="topic-14-01"></a>
## Store a fixed-size sequence

An array stores a fixed number of elements of one component type. `new String[3]` creates an array with three reference slots. `new int[3]` creates three integer slots initialized to zero. The array length is fixed after creation, but its elements can be replaced. To change the number of slots, create another array or use a collection such as ArrayList later.

Indices run from zero through `length - 1`. The length is accessed as `array.length`, without parentheses. A string's length is obtained by the method `text.length()`. Keeping this syntax distinction clear avoids a surprisingly common beginner compiler error. An empty array has length zero and no valid element index.

The type of a `String[]` variable is an array reference type. Assigning it to a second variable copies the reference, so both can reach the same array. Each element in that array is itself a string reference. This is one reason arrays are a useful bridge between simple values and general objects.

```text
names reference → [ 0: reference → "Prisms" ]
                  [ 1: reference → "Echoes" ]
length = 2; valid indices = 0 and 1
```

An enhanced-for loop, `for (String name : names)`, is convenient when you need each value but not its position. Use an indexed loop when assigning elements or reporting an index. Reassigning the enhanced-for local variable does not replace an array element; mutating an object reached by that variable is a different operation.

<a id="video-32"></a>
<a id="topic-14-02"></a>
## Allocate before filling

The companion asks for a count, validates a small allowed range, creates an array of that size, and reads one workshop name per slot. A count of zero is accepted so the empty case is part of the model rather than an accidental crash. The count line is read as a line and parsed explicitly; this avoids mixing token and line consumption for workshop names.

<!-- BEGIN example:14-arrays-input-and-linear-search/WorkshopSearch.java -->
<a id="examples-14"></a>

<a id="example-14-workshopsearch"></a>

### Example: WorkshopSearch

**Complete runnable example:** [WorkshopSearch.java](../examples/14-arrays-input-and-linear-search/WorkshopSearch.java)

```java
import java.util.Scanner;

public class WorkshopSearch {
    static int find(String[] names, String target) {
        for (int i = 0; i < names.length; i++) {
            if (names[i].equalsIgnoreCase(target)) {
                return i;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Number of workshops (0..10):");
            int count = Integer.parseInt(input.nextLine());
            if (count < 0 || count > 10) {
                System.out.println("Invalid count");
                return;
            }
            String[] names = new String[count];
            for (int i = 0; i < names.length; i++) {
                names[i] = input.nextLine();
            }
            System.out.println("Search for:");
            String target = input.nextLine();
            int index = find(names, target);
            System.out.println(index >= 0 ? "Found at index " + index : "Not found");
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/14-arrays-input-and-linear-search/WorkshopSearch.java
java -cp .java-build WorkshopSearch
```

Supply these input lines in order:

```text
2
Prisms
Echoes
echoes
```

Expected standard output (not including terminal echoes of typed input):

```text
Number of workshops (0..10):
Search for:
Found at index 1
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:14-arrays-input-and-linear-search/WorkshopSearch.java -->

The filling loop uses `i < names.length`. At each iteration, `i` identifies one allocated slot. Every slot is assigned before the search runs, so the search can safely call an instance string method on it. If a caller supplies an arbitrary array containing nulls, the helper's current contract is not satisfied; a reusable general-purpose version should decide how null entries are handled.

The count parser assumes a well-formed integer line. The program reports an out-of-range numeric count but does not yet recover from nonnumeric text. Distinguish those cases when testing: numeric range validation and parsing errors are separate responsibilities. Chapter 23 explains how to catch `NumberFormatException` specifically.

<a id="video-33"></a>
<a id="topic-14-03"></a>
## Search in a predictable order

Linear search checks entries one at a time until it finds a match or reaches the end. The helper returns the first matching index, or minus one for absence. Minus one is useful because it is outside the valid index range, including for an empty array. The caller must check the result before using it to index the array.

The search uses `equalsIgnoreCase`, so its contract treats `Echoes` and `echoes` as matching. That choice is appropriate for this small label example; it is not automatically the right equality rule for every identifier. Decide whether leading/trailing spaces, duplicate names, and case differences matter before writing a more general search.

| Input arrangement | Work before result | Returned value |
| --- | --- | --- |
| Match first | One comparison | 0 |
| Match last in n entries | n comparisons | n - 1 |
| No match | n comparisons | -1 |
| Empty array | Zero comparisons | -1 |

For n elements, worst-case linear-search work grows in proportion to n, often written O(n). The notation describes growth, not an exact elapsed time. There is no need to replace a two-item array with a sophisticated index; understanding the cost helps you choose when a different structure becomes worthwhile.

<a id="topic-14-04"></a>
## Preserve the distinction between position and identity

An index is a position, not a permanent identifier. If you later move elements, index one can describe a different workshop. A stable identifier belongs to the data model rather than its current array ordering. This course companion does not implement the training repository's task-manager assignment; the general distinction is still important for interviews and future applications.

Test a first match, a later match, no match, duplicate matches, and empty input. A loop using `<= names.length` may seem to work whenever it returns early, then fail only when the item is absent. That makes the absent case especially valuable. Use a debugger to inspect the final index and condition instead of deleting the last element to silence the exception.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-14"></a>
## Student practice

**[Open the student worksheet](../exercises/14-arrays-input-and-linear-search-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-14"></a>
## Recap and next steps

Arrays provide fixed-size indexed storage; allocation and filling are separate steps; linear search needs an explicit absence contract. Common mistakes include `<= length`, confusing string and array length syntax, assuming reference slots start as empty strings, and indexing with minus one. Interview questions include “Why does an empty array search return immediately?” and “Does assigning one array variable to another copy its elements?”

Check that you can draw both levels of references in a string array, explain why all slots are filled before searching, and predict the result for duplicate workshop names. Modify the helper to return the last matching index and compare its stopping behavior with the original.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/14-arrays-input-and-linear-search-practice.md) · [Back to top](#chapter-14--arrays-input-and-linear-search) · [Next: Varargs, two-dimensional arrays, and quizzes](15-varargs-2d-arrays-and-quiz.md)
<!-- END navigation -->
