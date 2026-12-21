<a id="standalone-reference"></a>
# Standalone Java reference

This reference can be read without the video. It consolidates the course-aligned concepts and explicitly supplements them with complete primitive ranges, precedence, pass-by-value details, sets, lambdas/streams, decimal arithmetic, and testing guidance. Short code fences below are **fragments** to place inside a suitable class/method with the stated imports. The stream program is a complete runnable exception, included from the validated source.

## Primitive types and literals

| Type | Range or representation | Literal example |
| --- | --- | --- |
| byte | -128 to 127 | `byte n = 12;` |
| short | -32,768 to 32,767 | `short n = 1200;` |
| int | -2,147,483,648 to 2,147,483,647 | `int n = 120000;` |
| long | -9,223,372,036,854,775,808 to 9,223,372,036,854,775,807 | `long n = 3000000000L;` |
| float | IEEE 754 binary32; about 6–7 decimal significant digits | `float x = 1.25f;` |
| double | IEEE 754 binary64; about 15–16 decimal significant digits | `double x = 1.25;` |
| char | UTF-16 code unit, 0 to 65,535 | `char c = 'A';` |
| boolean | true or false; language specifies no ordinary numeric size | `boolean ready = true;` |

Floating-point types include signed zeros, infinities, and NaN. Float's largest finite magnitude is about 3.4 × 10^38 and double's about 1.8 × 10^308; their smallest positive subnormal values are about 1.4 × 10^-45 and 4.9 × 10^-324 respectively. These are binary approximations, not decimal currencies. `Double.isFinite(x)` is useful for models that forbid NaN/infinity. NaN does not compare equal to itself; use `Double.isNaN` rather than `x == Double.NaN`.

Integer literals are int unless a suffix or context rule applies; use uppercase L for long readability. Use underscores between digits for grouping, such as `1_000_000`. Binary and hexadecimal forms begin with `0b` and `0x`. A leading zero can introduce an octal integer literal, so do not add leading zeros casually. Escape sequences include `\n`, `\t`, `\"`, and `\\` inside strings.

Numeric promotion can occur before assignment. `double ratio = 7 / 2;` stores 3.0 because the int division already happened. Convert an operand first. A cast to int truncates toward zero and can discard information. Ordinary integer addition/multiplication can overflow silently; `Math.addExact` and related methods detect overflow with ArithmeticException when that is the desired contract.

## Operator precedence and evaluation

The following table lists the main beginner-relevant groups from tighter to looser binding. Parentheses can make intent explicit regardless of the default grouping. Associativity is not a license to reorder side effects: Java evaluates operands according to its execution rules, normally left to right.

| Binding group | Operators or forms | Notes |
| --- | --- | --- |
| Access/call/postfix | `a[i]`, `obj.field`, `method(...)`, `x++`, `x--` | Access/calls bind tightly |
| Unary and casts | `++x`, `--x`, `+x`, `-x`, `!x`, `~x`, `(Type) x` | Unary nesting generally groups right to left |
| Multiplicative | `*`, `/`, `%` | Integer versus floating-point rules matter |
| Additive | `+`, `-` | Plus can concatenate strings |
| Shift | `<<`, `>>`, `>>>` | Integer bit operations; supplemental |
| Relational | `<`, `<=`, `>`, `>=`, `instanceof` | Do not chain mathematical comparisons |
| Equality | `==`, `!=` | Reference identity for reference operands |
| Bitwise AND | `&` | Also non-short-circuit Boolean AND |
| Bitwise XOR | `^` | Not exponentiation |
| Bitwise OR | `\|` | Also non-short-circuit Boolean OR |
| Logical AND | `&&` | Short-circuit |
| Logical OR | `\|\|` | Short-circuit |
| Conditional | `condition ? a : b` | Only selected alternative evaluated |
| Assignment | `=`, `+=`, `-=`, `*=`, `/=`, etc. | Groups right to left |

Compound assignment includes conversion behavior that a plain assignment expression may not permit. For example, a byte can be incremented with `b += 1` even when `b = b + 1` needs a cast because the latter arithmetic promotes to int. Prefer readable separate statements over expressions with multiple increments or assignments.

## Control flow patterns

An if chain selects actions by Boolean conditions. Independent if statements permit multiple actions; else-if makes its branches exclusive. Range logic uses AND for an inside interval and OR for the complementary outside interval. Guard clauses report or reject invalid conditions before ordinary work.

```java
if (age < 0) {
    throw new IllegalArgumentException("Age must be nonnegative");
}
String group = age < 12 ? "child" : "standard";
boolean within = age >= 12 && age <= 64;
```

Arrow switch rules do not fall through. A switch expression returns a value and must be sufficiently exhaustive; a block arm uses yield. Ordinary switch selectors such as a nullable String still need a null policy. Java 21 has additional pattern-switch features, but this beginner book does not require them.

```java
int days = switch (kind) { // kind is a non-null String
    case "week" -> 7;
    case "fortnight" -> 14;
    default -> throw new IllegalArgumentException("Unknown interval");
};
```

Use while when continuing depends naturally on changing state; do-while when one execution is required; for when the counter lifecycle is useful in the header; enhanced-for when values are enough. Break exits the nearest loop, continue advances to its next iteration, and return exits the current method. A for-loop continue still executes its update. Always identify what changes and what can stop the repetition.

## Strings and arrays

String is immutable. `substring`, `strip`, and case conversion return results rather than changing the old text. `equals` compares content; `==` compares references. `indexOf` returns -1 for absence. Substring uses an inclusive start and exclusive end. Text indices and length are UTF-16 code-unit positions, so a char-based exercise is not automatically a complete Unicode text algorithm.

| API | Use | Pitfall |
| --- | --- | --- |
| `text.length()` | Code-unit count | Not last index |
| `text.charAt(i)` | Read one code unit | Requires `0 <= i < length()` |
| `text.substring(a, b)` | Extract a slice | End excluded; validate absence before slicing |
| `text.strip()` | Remove edge whitespace | Does not remove internal spaces |
| `text.equals(other)` | Content comparison | Calling through null fails |
| `text.split(regex)` | Regex-based splitting | A dot is a regex wildcard unless escaped |
| `String.join(delimiter, values)` | Join text values | Separator appears between elements |
| `StringBuilder.append` | Efficient incremental construction | Builder is mutable |

An array has a fixed length, mutable elements, and zero-based positions. A new primitive array has zero-like defaults; a new reference array has null entries. Clone and `Arrays.copyOf` make shallow array copies. A 2D array holds row references, and rows can differ in length. Compare array contents with `Arrays.equals` or `Arrays.deepEquals` as appropriate; an array's inherited equals does not perform element-wise comparison.

```java
int[] readings = {2, 3, 5};
int total = 0;
for (int value : readings) {
    total += value;
}
int[] independent = readings.clone();
```

The first matching index in a linear search is an appropriate result only if callers know -1 means absent. Never use an unchecked absent result as an index. A sorted-array binary search requires sorted data under the appropriate ordering; it is a supplement, not a replacement to paste over an unsorted linear search.

## Methods, scope, and pass-by-value

A method signature for overload purposes depends on its name and parameter types, not only its return type. Parameters receive copies of argument values. A copied primitive is independent; a copied reference can still reach the same mutable object. Reassigning the parameter does not replace the caller's variable. Scope determines which name declarations are visible; object lifetime is a different question.

Write small method contracts: accepted inputs, returned result, side effects, absence behavior, and possible exceptions. Pure calculations are easy to test because output depends on inputs rather than a hidden scanner or global state. Void means no returned value, not necessarily no side effects. Varargs is an array parameter with convenient invocation syntax; it must be last.

## OOP terminology and comparisons

| Term | Practical meaning |
| --- | --- |
| Class | Definition of fields, constructors, and behavior |
| Object | Particular instance with identity and state |
| Reference | Value identifying an object or null |
| Constructor | Initializes a new instance; has no return type |
| Encapsulation | Boundary preserving valid state and hiding representation |
| Invariant | Rule every valid observable state must satisfy |
| Inheritance | Subtype relationship, normally a substitutable is-a |
| Overriding | Subclass implementation of inherited instance behavior |
| Overloading | Same name with a distinct parameter list |
| Polymorphism | Use a shared type while actual instances supply behavior |
| Abstract class | Non-instantiable base with possible state and implementation |
| Interface | Capability contract that multiple classes can implement |
| Aggregation | Grouping independently meaningful shared objects |
| Composition | Conceptual ownership of an implementation part |

In Java 21, explicit constructor delegation with this(...) or super(...) goes first. Constructors are not inherited and not overridden. Overridden methods should carry @Override; interface implementations must satisfy required visibility. A class extends one direct superclass and can implement multiple interfaces. Static methods do not participate in instance-method dynamic dispatch.

Use final for a binding that cannot be reassigned; it does not recursively freeze an object. Private fields protect direct access but a getter that returns a mutable internal array can still leak representation. A defensive shallow copy protects the outer structure while sharing element references. Composition diagrams express intent; garbage collection follows reachability rather than diagram labels.

Object's default equals is reference equality. If you define value equality, implement the matching hashCode contract: equal objects must have equal hash codes. Unequal objects can share a hash. Do not use a default toString hash suffix as a unique identifier, or mutate a hash-map key's equality-relevant state while it remains stored.

## Exceptions and resource ownership

Throw reports a failure; throws declares responsibility passed to the caller; try/catch handles selected failures; finally supports cleanup; try-with-resources closes AutoCloseable resources in reverse order. Checked exceptions generally require handling/declaration, while RuntimeException and Error families are unchecked. Never equate unchecked with safe to ignore.

```java
try {
    int count = Integer.parseInt(line); // line is supplied text
    if (count < 0) {
        throw new IllegalArgumentException("Negative count");
    }
} catch (NumberFormatException error) {
    System.out.println("Enter a whole number");
}
```

Catch the most specific useful failures first. A broad superclass catch before a subclass catch can make the latter unreachable. Do not put a return in finally that hides a failure. With try-with-resources, a close failure may be recorded as a suppressed exception if another exception is already primary. Read cause and suppressed information when diagnosing resource failures.

## Collections and generics

| Structure | Relationship | Order | Common cost model |
| --- | --- | --- | --- |
| ArrayList | Indexed sequence with duplicates | List order | O(1) indexed access; O(n) search/middle shifts; amortized O(1) append |
| HashSet | Unique elements | Unspecified | Expected O(1) basic membership |
| LinkedHashSet | Unique elements | Defined encounter order | Expected O(1) basic membership with ordering overhead |
| HashMap | Key to value | Unspecified | Expected O(1) basic lookup/update with suitable hashing |
| LinkedHashMap | Key to value | Defined encounter order; configuration can affect it | Expected O(1) basic lookup/update |
| TreeSet / TreeMap | Sorted uniqueness / keyed association | Sorted comparison order | O(log n) basic membership/lookup |

The table states typical API/data-structure models, not a promise of exact runtime or memory ranking. Map is not itself a Collection subtype. Generics use reference types; wrappers allow primitive values in these APIs. Box<T>, List<String>, and Map<String,Integer> communicate distinct type roles. Avoid raw types and unchecked casts. `List<Child>` is not a subtype of `List<Parent>`; a bounded wildcard such as `List<? extends Parent>` can describe a producer when a more general API is needed. Wildcard API design is supplemental and not required by the beginner examples.

`get` can return null for an absent map key, and some maps also permit explicit null values. `containsKey` distinguishes those situations where necessary. `getOrDefault` returns the mapped value even if it is explicitly null. A frequency example that never stores null can use it safely with an integer default. `entrySet` is useful when you need keys and values together.

`List.of`, `Set.of`, and `Map.of` provide unmodifiable factories with null restrictions; Set/Map factories also reject duplicate elements/keys as applicable. Unmodifiable is not deep immutable. ArrayList's two remove overloads differ by position versus object value. Structural modification through the wrong path during iteration can fail even on one thread; use supported iterator/removeIf operations or a deliberate alternate traversal.

## File I/O and common environment failures

Path represents a filesystem path; Files performs operations. Relative paths use the process working directory. Construct paths with Path.of or resolve rather than assembling operating-system separators manually. Use explicit UTF-8 when text interchange matters. Character readers decode bytes, while binary streams preserve bytes; choosing a Reader does not make arbitrary binary data meaningful text.

```java
java.nio.file.Path path = java.nio.file.Path.of("scratch", "notes.txt");
java.nio.file.Files.createDirectories(path.getParent());
java.nio.file.Files.writeString(path, "Prisms\n", java.nio.charset.StandardCharsets.UTF_8);
String text = java.nio.file.Files.readString(path, java.nio.charset.StandardCharsets.UTF_8);
```

This fragment can overwrite the named scratch file. Choose explicit create/append/replace policy for real data. Read small files wholly only when their size is appropriate. BufferedReader reads line by line and returns null at EOF; a blank line returns empty text. Close Files.lines streams and other resource-backed streams. Permission, missing parent directory, and malformed encoding failures require different diagnoses; printing “file saved” in every catch is misleading.

## Date/time and concurrent work

Choose LocalDate for dates, LocalTime for wall-clock readings, LocalDateTime for unzoned local combinations, Instant for a timeline moment, and ZonedDateTime when local rules and zone resolution matter. Duration measures time-based amounts; Period measures calendar-based amounts. A local day crossing a daylight-saving transition may differ from twenty-four elapsed hours. Clock makes now an explicit dependency that can be fixed in tests.

Runnable defines work; Thread.start schedules a new execution path; direct run stays on the caller. Join waits for completion and gives visibility of completed actions. Interrupt is cooperative; code must respond to interruption or check status. Sleep is not proof that another operation completed. Synchronized protects a monitor boundary, while volatile alone does not make a compound increment atomic. Timer runs its tasks sequentially on one thread and needs cancellation; ScheduledExecutorService is an alternative for broader scheduling requirements.

## Supplemental: lambdas, method references, and streams

A functional interface has one abstract method in the relevant functional contract. A lambda supplies its implementation, such as `x -> x * 2` or `() -> work()`. Parameters can be inferred from the target type. Local variables captured by a lambda must be final or effectively final. `String::length` is a method reference suitable where a function from String to length is expected; it does not execute length at the point of declaration.

A collection stream describes a computation pipeline, not a resizable storage container or an I/O byte stream. Intermediate operations such as filter, map, and sorted are generally lazy until a terminal operation runs. A stream is intended for one pipeline consumption; create another stream for a second computation. Avoid interfering with its source or using hidden mutable state in lambdas.

<!-- BEGIN example:supplement/StreamReport.java -->
### Example: StreamReport

**Complete runnable example:** [StreamReport.java](../../examples/supplement/StreamReport.java)

```java
import java.util.List;
import java.util.Locale;

public class StreamReport {
    public static void main(String[] args) {
        List<String> titles = List.of("prisms", "echoes", "light");
        List<String> result = titles.stream()
                .filter(title -> title.length() > 5)
                .map(title -> title.toUpperCase(Locale.ROOT))
                .sorted()
                .toList();
        System.out.println(result);
        int letters = titles.stream().mapToInt(String::length).sum();
        System.out.println("Letters: " + letters);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/supplement/StreamReport.java
java -cp .java-build StreamReport
```

Expected standard output (not including terminal echoes of typed input):

```text
[ECHOES, PRISMS]
Letters: 17
```
<!-- END example:supplement/StreamReport.java -->

In the complete example, filter keeps titles longer than five code units, map derives uppercase strings, sorted orders them, and toList collects them. The original list is unchanged. Stream.toList returns an unmodifiable list in Java 21; it does not promise deep immutability of arbitrary element objects. The second pipeline uses mapToInt and sum, avoiding wrapper arithmetic for the total. Explicit locale keeps case conversion reproducible.

Parallel streams are not automatically faster and introduce additional execution and side-effect concerns. Start with a clear loop when that is easier to read or debug. Streams are a useful way to state a transformation, not a requirement to replace every loop. Resource-backed streams such as Files.lines need closing even though a list's in-memory stream usually owns no external file resource. See the [Stream contract](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Stream.html).

## Supplemental: exact decimal arithmetic

Use BigDecimal when exact decimal representation and explicit rounding are part of the requirement. Construct from a decimal string such as `new BigDecimal("0.10")`; constructing directly from a double captures that double's binary approximation. Values are immutable, so retain the returned result of add/multiply/divide. Nonterminating decimal division needs a rounding policy or another suitable exact contract.

```java
java.math.BigDecimal price = new java.math.BigDecimal("12.50");
java.math.BigDecimal total = price.multiply(java.math.BigDecimal.valueOf(3));
java.math.BigDecimal third = total.divide(java.math.BigDecimal.valueOf(3), 2,
        java.math.RoundingMode.HALF_EVEN);
```

`equals` considers scale as well as value, so `1.0` and `1.00` differ by equals; `compareTo` can compare their numeric ordering as equal. Choose deliberately when using decimals as keys or asserting results. Arbitrary precision does not remove the need for a defined rounding model or validated inputs. The [BigDecimal API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/math/BigDecimal.html) documents those contracts.

## Supplemental: debugging and a small testing vocabulary

A useful debugging sequence is reproduce → minimize → inspect state → form one hypothesis → change one thing → rerun. Read the first relevant compiler error. For a runtime stack trace, locate the exception type, message, and the first relevant frame in your code. Set a breakpoint before the unexpected state transition; step over library code when its contract is already known. Compare actual state with a written prediction rather than changing unrelated lines.

A test has an arrangement of inputs/state, an action, and an assertion about an observable result. Good boundary cases include empty input, minimum/maximum accepted values, an absent search target, invalid data, and repeated operations. A property such as “rejected mutation preserves the old capacity” checks more than a printed error. Expected output should come from the requirement or an independent calculation, not be blindly copied from the program under test.

This project uses a dependency-free Java compilation/output harness so the course examples need no Java libraries beyond the JDK. JUnit is a standard test framework used in many Java projects. Its Jupiter programming model provides `@Test` methods and assertions such as assertEquals and assertThrows. Those require a configured test dependency and runner; they are not built into javac. Maven conventionally separates `src/main/java` from `src/test/java`, with test dependencies declared in pom.xml. No Maven project is needed just to run this book's standalone examples. Consult the [official JUnit guide](https://docs.junit.org/6.1.3/overview.html) when adding that next tool.

## Coding conventions and interview self-check

Use UpperCamelCase classes, lowerCamelCase methods/variables, and meaningful uppercase underscore names for constants. Prefer four-space indentation, braces, clear units in names, specific exception handling, and small operations with obvious responsibilities. Keep input/output at a clear boundary, validate before mutating, and document deliberate limits. Avoid swallowing failures or adding architecture the problem does not need.

Be ready to explain a concrete example for each of these: source versus bytecode; primitive versus reference; equality versus identity; array versus list; overloading versus overriding; interface versus abstract class; checked versus unchecked exceptions; aggregation versus composition; list/set/map; start versus run; and concurrency versus parallel execution. If you can predict, modify, and debug the relevant program, your answer will be more useful than a memorized definition.
