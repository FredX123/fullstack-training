# Java Quick Reference

**Java 21 · Markdown edition · November 14, 2026**

An original lookup companion to [Bro Code's Java course](https://www.youtube.com/watch?v=xTtL8E4LzTQ). Use the [complete textbook](../../output/Java_Course_Complete_Textbook.md) for explanations and runnable examples. Sets, streams/lambdas, decimal arithmetic, and testing details include author supplements; no video timestamps are invented for them.

Code below is **syntax/pattern fragments**, unless explicitly called a terminal command. Place fragments in the appropriate method or class and add imports. The complete book's source examples are the compiled and output-checked programs. Markdown has no fixed page count; these 22 lookup sections replace the planned paginated quick-reference PDF.

## Lookup index

1. [Compile, run, and diagnose](#1-compile-run-and-diagnose)
2. [Types, literals, and conversion](#2-types-literals-and-conversion)
3. [Operators and precedence](#3-operators-and-precedence)
4. [Conditions and switches](#4-conditions-and-switches)
5. [Loops and control transfer](#5-loops-and-control-transfer)
6. [Console input and formatting](#6-console-input-and-formatting)
7. [Strings](#7-strings)
8. [Arrays, searching, and varargs](#8-arrays-searching-and-varargs)
9. [Methods, scope, and value passing](#9-methods-scope-and-value-passing)
10. [Objects, constructors, and encapsulation](#10-objects-constructors-and-encapsulation)
11. [Inheritance and dispatch](#11-inheritance-and-dispatch)
12. [Abstract classes and interfaces](#12-abstract-classes-and-interfaces)
13. [Wrappers, generics, and enums](#13-wrappers-generics-and-enums)
14. [Collection choice](#14-collection-choice)
15. [Collection operations and patterns](#15-collection-operations-and-patterns)
16. [Exceptions and cleanup](#16-exceptions-and-cleanup)
17. [Files, paths, and encoding](#17-files-paths-and-encoding)
18. [Dates, times, and clocks](#18-dates-times-and-clocks)
19. [Timers, threads, and cancellation](#19-timers-threads-and-cancellation)
20. [Lambdas, streams, and decimals — supplemental](#20-lambdas-streams-and-decimals--supplemental)
21. [Useful API directory and conventions](#21-useful-api-directory-and-conventions)
22. [Troubleshooting and interview contrasts](#22-troubleshooting-and-interview-contrasts)

<a id="q01"></a>
## 1. Compile, run, and diagnose

From the project root, in PowerShell or a macOS terminal:

```text
java -version
javac -version
javac --release 21 -encoding UTF-8 -d .java-build examples/01-your-first-java-program/Welcome.java
java -cp .java-build Welcome
```

`javac` compiles source to bytecode; `java` launches it on a JVM. A JDK contains development tools and runtime components. `--release 21` restricts compilation to that language/API baseline. Public top-level class and file names must match, including capitalization. In classpath mode launch the class name, without `.java` or `.class`.

If a command is missing, inspect PATH and the selected JDK. If the main class cannot be found, inspect the classpath and working directory. Recompile after edits; stale class files can produce old output. Quote paths containing spaces. macOS commonly uses `python3` for the book scripts; Java commands remain the same.

<a id="q02"></a>
## 2. Types, literals, and conversion

| Type | Quick fact | Example |
| --- | --- | --- |
| byte | -128..127 | `byte n = 7;` |
| short | -32768..32767 | `short n = 700;` |
| int | Signed 32-bit | `int n = 1000;` |
| long | Signed 64-bit | `long n = 3_000_000_000L;` |
| float | Approximate binary32 | `float x = 1.5f;` |
| double | Approximate binary64 | `double x = 1.5;` |
| char | UTF-16 code unit | `char c = 'A';` |
| boolean | true/false | `boolean ready = true;` |
| String | Reference to immutable text | `String s = "hello";` |

Locals must be definitely assigned before reading. Fields and array elements have defaults; reference defaults are null. `var` infers a local type from an initializer; it is not dynamic typing, and `var x = null` supplies no inferable type. Use explicit types where they improve learning or clarity.

```java
double ratio = 7 / 2.0; // 3.5
int truncated = (int) -3.9; // -3; not floor(-3.9)
final int maximumGuests = 20; // Cannot reassign this binding.
```

Ordinary int/long overflow wraps. Use Math.addExact when overflow must raise a failure. Float/double can contain NaN and infinities; Double.isFinite checks neither occurs. A final reference can still reach a mutable object.

<a id="q03"></a>
## 3. Operators and precedence

Higher to lower: access/calls/postfix increments → unary/casts → `* / %` → `+ -` → shifts → comparisons/instanceof → equality → bitwise AND/XOR/OR → `&&` → `||` → ternary → assignment. Use parentheses for clarity.

| Expression | Result or rule |
| --- | --- |
| `7 / 2` | 3 |
| `7 % 2` | 1 |
| `(double) (7 / 2)` | 3.0; conversion came too late |
| `"x" + 2 + 3` | `"x23"` |
| `"x" + (2 + 3)` | `"x5"` |
| `Math.pow(2, 3)` | 8.0; `^` is not exponentiation |
| `a && b` | Evaluates b only if a is true |
| `a \|\| b` | Evaluates b only if a is false |

`=` assigns; `==` tests primitive equality or reference identity as applicable. String content uses equals. Post-increment produces the old value in an expression; prefer standalone counter updates to avoid confusing side effects.

<a id="q04"></a>
## 4. Conditions and switches

```java
if (count < 0) {
    throw new IllegalArgumentException("Negative count");
} else if (count == 0) {
    System.out.println("Empty");
} else {
    System.out.println("Has entries");
}
String label = count == 0 ? "empty" : "ready";
```

An else-if chain is exclusive; independent if statements can all run. Inside `[low,high]` uses `x >= low && x <= high`. Outside uses `x < low || x > high`. Java does not allow `low <= x <= high`.

```java
int result = switch (command) { // Non-null String
    case "small" -> 1;
    case "large" -> 10;
    default -> throw new IllegalArgumentException("Unknown command");
};
```

Arrow arms do not fall through. Traditional colon groups can. Switch expressions return values; block arms use yield. Put unsafe operations after short-circuit guards: `text != null && !text.isBlank()`.

<a id="q05"></a>
## 5. Loops and control transfer

```java
while (remaining > 0) { remaining--; }
do { attempts++; } while (attempts < 3);
for (int i = 0; i < values.length; i++) { System.out.println(values[i]); }
for (int value : values) { System.out.println(value); }
```

While and for can run zero times; do-while runs at least once. Break exits the nearest loop. Continue skips the current body's remainder; a basic for then performs its update. Return exits the method. For a while with a bottom-of-body update, a continue can skip the update and prevent progress.

Nested loop visits multiply for a simple complete grid. Empty dimensions and absent search results are important tests. With zero-based arrays, the last valid index is length minus one; `<= length` is a typical defect. State what changes per iteration and what can end the loop before adding more branches.

<a id="q06"></a>
## 6. Console input and formatting

Imports: `java.util.Scanner`, `java.util.Locale`.

```java
try (Scanner input = new Scanner(System.in).useLocale(Locale.ROOT)) {
    String name = input.nextLine();
    int age = Integer.parseInt(input.nextLine());
    System.out.printf(Locale.ROOT, "%s: %d%n", name, age);
}
```

This fragment assumes valid input; wrap parsing in an appropriate recovery policy when needed. nextInt consumes a token; a following nextLine reads the remaining current line. Consume the remainder deliberately or consistently read lines and parse them. hasNextInt checks without consuming a bad token; consume or stop to avoid an endless retry.

| Format | Purpose |
| --- | --- |
| `%s`, `%d`, `%f` | Text, integer, floating-point |
| `%.2f` | Two decimal places |
| `%8.2f` | Minimum width eight, two decimals |
| `%-12s` | Left-aligned minimum-width text |
| `%n`, `%%` | Newline, literal percent |

Closing a Scanner around System.in closes that input stream. Share one input owner in a larger application. Formatting changes display, not numerical precision.

<a id="q07"></a>
## 7. Strings

| Need | Pattern |
| --- | --- |
| Content equality | `"quit".equals(command)` |
| Case-insensitive comparison | `a.equalsIgnoreCase(b)` |
| Edge whitespace | `text.strip()` |
| Command normalization | `text.strip().toLowerCase(Locale.ROOT)` |
| Length / one code unit | `text.length()` / `text.charAt(i)` |
| Find delimiter | `text.indexOf('@')` |
| Slice | `text.substring(start, end)` |
| Prefix/suffix | `startsWith`, `endsWith` |
| Repeated building | `StringBuilder.append` then `toString()` |

Strings are immutable; retain returned results. IndexOf's absent result is -1. Substring bounds are `0 <= start <= end <= length`; the end is excluded. Char indices are UTF-16 code-unit positions, not guaranteed user-visible character positions. Split accepts a regex: a literal period requires escaping, such as `split("\\.")`.

<a id="q08"></a>
## 8. Arrays, searching, and varargs

```java
int[] values = {2, 3, 5};
String[] names = new String[3]; // Three null references.
int[][] rows = {{1, 2}, {3}}; // Ragged rows allowed.
```

An array's length is fixed; elements can change. Assignment copies a reference, while clone creates a shallow array copy. `Arrays.equals` compares suitable one-dimensional contents; `Arrays.deepEquals` can compare nested reference-array contents.

```java
static int find(int[] values, int target) {
    for (int i = 0; i < values.length; i++) {
        if (values[i] == target) { return i; }
    }
    return -1;
}
static int total(int... values) {
    int sum = 0;
    for (int value : values) { sum += value; }
    return sum;
}
```

Check an absent index before indexing. Linear search is worst-case O(n). A varargs parameter is an array inside the method, must be last, and permits zero arguments. Averages and percentages need a defined empty-input policy.

<a id="q09"></a>
## 9. Methods, scope, and value passing

```java
static int square(int value) { return value * value; }
static void show(String text) { System.out.println(text); }
```

Parameters are local names; arguments are supplied values. Return supplies a value and exits; void supplies no result value. Printing is not returning. Overloads share a name but differ by parameter types/count; return type alone is insufficient.

Java passes values. Primitive argument copies are independent. Reference argument copies can reach the same mutable object. Mutating that object is visible to the caller; reassigning only the parameter reference is not. Scope controls name visibility, not object lifetime. Prefer local values, explicit parameters, and returns over unnecessary shared static state.

<a id="q10"></a>
## 10. Objects, constructors, and encapsulation

```java
class Capacity {
    private int value;
    Capacity(int value) { set(value); }
    int get() { return value; }
    void set(int value) {
        if (value <= 0) { throw new IllegalArgumentException("Positive capacity required"); }
        this.value = value;
    }
}
```

A class defines; an object instantiates. New creates an object and calls its constructor. A constructor has no return type and is not an ordinary method. This denotes the current instance. In Java 21, explicit constructor delegation this(...) or super(...) goes first. Declaring a constructor removes the assumption that an implicit no-argument constructor exists.

Encapsulation preserves invariants; private fields alone are insufficient if operations leak or corrupt representation. Not every field needs a setter. Shallow defensive copying isolates structure, not mutable elements. Aggregation groups independent objects; composition hides an owned part. Garbage collection follows reachability, not UML ownership labels.

<a id="q11"></a>
## 11. Inheritance and dispatch

```java
class Base { String message() { return "base"; } }
class Child extends Base {
    @Override String message() { return "child"; }
}
Base item = new Child(); // In a method, not alongside these declarations at top level.
System.out.println(item.message()); // child
```

Use inheritance for a substitutable is-a relationship. Constructors are not inherited or overridden. Super selects parent construction/behavior; it does not create a separate parent object. Overriding chooses inherited instance behavior from the actual object at runtime. Overloading is selected from compile-time argument types. Static methods are hidden, not dynamically overridden.

Override toString for a useful description. The default contains a class name and hexadecimal hash, not a guaranteed unique ID. Equal objects need equal hashCode results; unequal objects can collide. Override equals and hashCode together when defining value equality.

<a id="q12"></a>
## 12. Abstract classes and interfaces

| Property | Abstract class | Interface |
| --- | --- | --- |
| Direct instance | No | No |
| Instance state / constructors | Yes | No ordinary instance fields/constructors |
| Implemented behavior | Yes | Default/static/private methods possible |
| Multiple direct contracts | One superclass per class | Multiple interfaces |

```java
interface Named { String name(); }
class Exhibit implements Named {
    @Override public String name() { return "Prisms"; }
}
```

An implementation of an ordinary interface method must be public. The declared reference type controls available operations; the actual object controls overridden behavior. Avoid repeated instanceof dispatch when the appropriate operation belongs in the shared contract. Also avoid inventing a hierarchy when one small condition already expresses the requirement.

<a id="q13"></a>
## 13. Wrappers, generics, and enums

```java
List<Integer> counts = new ArrayList<>();
counts.add(3); // Boxing.
int first = counts.get(0); // Unboxing; null would fail.
enum State { PENDING, READY, CLOSED }
```

Generics use reference types: List<Integer>, not List<int>. A type parameter such as T belongs to a generic declaration; a type argument such as String chooses a use. Raw types lose checks. List<Child> is not List<Parent>; wildcard producer/consumer design is an additional topic.

Integer.parseInt returns an int; Integer.valueOf returns an Integer. Use equals for wrapper content or deliberate unboxed primitives; wrapper identity caches are not an equality policy. Enums define a fixed vocabulary, can carry fields/methods, and compare appropriately with `==`. Avoid ordinal as a permanent external identifier.

<a id="q14"></a>
## 14. Collection choice

| Need | Choose | Typical cost / caution |
| --- | --- | --- |
| Ordered duplicates, index access | ArrayList | O(1) get; O(n) search and middle shifts |
| Unique membership | HashSet | Expected O(1); unspecified order |
| Keyed lookup | HashMap | Expected O(1); equal key replaces value |
| Insertion-ordered uniqueness | LinkedHashSet | Extra order bookkeeping |
| Defined encounter-ordered mapping | LinkedHashMap | Can also be configured for access order |
| Sorted membership/mapping | TreeSet / TreeMap | O(log n); comparison contract matters |

Map is not a Collection subtype. Hash-based performance assumes suitable keys and hashing; it is not a universal memory-efficiency promise. Never rely on HashMap's incidental printed order. Sort keys for display if sorted output is required. Keep stored keys' equality/hash-relevant state stable.

List.of, Set.of, and Map.of are unmodifiable factories and reject nulls. Set/Map factories reject duplicate elements/keys as applicable. Unmodifiable collections do not deep-freeze element objects. Use new ArrayList<>(...) when a mutable list copy is intended.

<a id="q15"></a>
## 15. Collection operations and patterns

```java
Map<String, Integer> counts = new HashMap<>();
for (String label : labels) {
    counts.put(label, counts.getOrDefault(label, 0) + 1);
}
Set<String> seen = new HashSet<>();
boolean firstOccurrence = seen.add("light");
```

For a List<Integer>, `remove(1)` removes index one; `remove(Integer.valueOf(1))` removes the first equal value one. Set replaces an existing element; add inserts/appends. Get and set require an existing valid index. Size is not internal capacity.

```java
values.removeIf(value -> value % 2 == 0);
for (Map.Entry<String, Integer> entry : counts.entrySet()) {
    System.out.println(entry.getKey() + ":" + entry.getValue());
}
```

Do not structurally modify an ordinary collection through the wrong path during enhanced-for iteration. Fail-fast exceptions can occur with one thread. An absent map get can be null; containsKey distinguishes absence from an explicit null mapping where that is supported. GetOrDefault does not replace a deliberately mapped null.

<a id="q16"></a>
## 16. Exceptions and cleanup

| Construct | Role |
| --- | --- |
| `throw` | Report a failure by throwing an exception object |
| `throws` | Declare propagation responsibility |
| `try/catch` | Handle compatible failures |
| `finally` | Cleanup/control on leaving try, subject to JVM termination limits |
| Try-with-resources | Close AutoCloseable resources in reverse order |

IOException is checked; RuntimeException and Error families are unchecked. Catch specific expected failures you can handle. A broad catch that returns success hides defects. Catch subclasses before their superclasses. Avoid return in finally; it can replace a pending return or exception.

```java
try {
    int count = Integer.parseInt(text);
    System.out.println(count);
} catch (NumberFormatException error) {
    System.out.println("Enter a whole number");
}
```

An exception's class, message, cause, relevant stack frame, and suppressed failures can all matter. Garbage collection is not a replacement for prompt file/audio cleanup.

<a id="q17"></a>
## 17. Files, paths, and encoding

Imports: java.nio.file.Path, Files; java.nio.charset.StandardCharsets.

```java
Path path = Path.of("scratch", "notes.txt");
Files.createDirectories(path.getParent());
Files.writeString(path, "Prisms\n", StandardCharsets.UTF_8);
String text = Files.readString(path, StandardCharsets.UTF_8);
```

This fragment can overwrite the target. A relative path uses the process working directory, not the source-file directory. Decide create/append/replace policy explicitly. Reader/Writer handle text via character encoding; InputStream/OutputStream handle bytes. A wrong decoding is not repaired by changing the font.

BufferedReader.readLine returns null at EOF and empty text for a blank line. Close resource-backed streams such as Files.lines. Whole-file reads use memory proportional to the file; use buffered processing where that matters. Diagnose missing file, missing parent, permissions, and unsupported encoding separately. Use temporary directories for automated file examples.

<a id="q18"></a>
## 18. Dates, times, and clocks

| Type/API | Use |
| --- | --- |
| LocalDate | Calendar date |
| LocalTime | Time of day without date/zone |
| LocalDateTime | Local date and time without zone |
| Instant | Timeline moment |
| ZonedDateTime | Date/time resolved in zone rules |
| Clock | Explicit source of current time and zone |
| Duration / Period | Time-based / calendar-based amount |
| DateTimeFormatter | Parsing and representation |

Java time values are immutable. Retain results of plusDays and similar operations. Patterns distinguish `MM` month from `mm` minute, `HH` 24-hour time, and `uuuu` proleptic year. Use strict resolution when the input contract requires it. A local time can be ambiguous or nonexistent during zone transitions; document the resolution policy.

```java
Clock clock = Clock.fixed(Instant.parse("2026-11-14T15:30:00Z"), ZoneOffset.UTC);
LocalDate today = LocalDate.now(clock);
```

A local day is not always twenty-four elapsed hours. Do not assume a LocalDateTime is globally unique without resolving a zone.

<a id="q19"></a>
## 19. Timers, threads, and cancellation

```java
Thread worker = new Thread(() -> doWork()); // doWork is your method
worker.start();
worker.join();
```

Runnable defines work. Start creates a new execution path; direct run is an ordinary call. A Thread starts once. Join waits and establishes visibility of completed actions. Sleep does not prove other work finished. Scheduling/print order is not guaranteed merely because you observed it once.

Interrupt requests cooperation. Blocking sleep can throw InterruptedException; computation can inspect interrupted status. Propagate the exception or restore status when appropriate. Do not swallow cancellation and continue indefinitely. Synchronized can protect an invariant under one monitor; volatile does not make count++ atomic.

Timer executes its tasks sequentially on one background thread. Default non-daemon timers can keep the process alive; cancel when finished. Task timing is not real-time accuracy. ScheduledExecutorService is a supplemental option for broader scheduling. Concurrency can be interleaved; parallelism needs simultaneous execution resources.

<a id="q20"></a>
## 20. Lambdas, streams, and decimals — supplemental

These topics are additional lookup material, not dedicated mapped lessons in the supplied video.

```java
List<String> result = titles.stream()
        .filter(title -> title.length() > 5)
        .map(title -> title.toUpperCase(Locale.ROOT))
        .sorted()
        .toList();
int letters = titles.stream().mapToInt(String::length).sum();
```

A lambda implements a functional interface's operation. Captured locals must be final/effectively final. Stream intermediate operations are generally lazy; a terminal operation triggers consumption. A stream is intended for one consumption. Do not modify the source or rely on hidden side effects during traversal. ToList returns an unmodifiable list in Java 21. A collection stream is distinct from an I/O stream; resource-backed streams still need closing.

```java
BigDecimal price = new BigDecimal("12.50");
BigDecimal total = price.multiply(BigDecimal.valueOf(3));
```

BigDecimal is immutable. Prefer decimal-string construction for exact decimal inputs. Nonterminating division requires a rounding policy. Equals considers scale; compareTo can compare numerical value ignoring a scale difference. More precision does not choose the right business rule automatically.

<a id="q21"></a>
## 21. Useful API directory and conventions

| Area | Useful members |
| --- | --- |
| Math | abs, min, max, sqrt, pow, hypot, floor, ceil, round, PI |
| Numbers | Integer.parseInt, Double.parseDouble, Double.isFinite |
| Text | equals, indexOf, substring, strip, StringBuilder |
| Arrays | Arrays.toString, equals, copyOf, sort |
| Collections | List.add/get/set/remove; Map.put/get/entrySet; Set.add/contains |
| Objects | Objects.equals, requireNonNull |
| Files | Path.of/resolve; Files.readString/writeString/newBufferedReader |
| Time | LocalDate.now, Clock.fixed, Instant.parse, Duration.between |
| Threads | start, join, interrupt; currentThread().isInterrupted |

Use UpperCamelCase class names, lowerCamelCase methods/variables, meaningful constants, explicit units, four-space indentation, and braces. Avoid meaningless abbreviations, swallowed exceptions, global state without an owner, and architecture added only for appearance. Keep calculations independently testable and validation before mutation.

A test arranges state, performs an action, and asserts a result. Test boundaries, absence, invalid input, and preserved state after rejection. JUnit supplies annotations and assertions when configured with a test dependency/runner; it is not built into javac. This book's runnable examples use a dependency-free harness.

<a id="q22"></a>
## 22. Troubleshooting and interview contrasts

| Symptom | Investigate first |
| --- | --- |
| Old output after an edit | Recompile; verify file and classpath |
| Input line appears skipped | Token/line consumption boundary |
| String test succeeds only for literals | Reference identity mistaken for content equality |
| Unexpected integer result | Operand types and arithmetic before assignment |
| Index exception at final loop step | Zero-based bound and absent -1 result |
| Null in a new object array | Slots allocated without element objects |
| Wrong element removed | List<Integer> remove overload |
| List cannot be modified | Factory/view mutability contract |
| File cannot be found | Actual process working directory and path |
| Program stays alive after Done | Uncancelled timer or live non-daemon worker |
| Concurrent total varies | Compound updates, synchronization, and completion |
| WAV decodes but no sound | Compatible mixer/device, controls, and playback state |

For a compiler failure, start with the earliest relevant error. For a runtime failure, inspect its type and first relevant source frame. Reproduce with a tiny case, record expected state, change one thing, and rerun. Do not convert every exception into a default value merely to make a check green.

Interview contrasts to explain with code: JDK/JVM; primitive/reference; equals/identity; array/list; overload/override; interface/abstract class; checked/unchecked; aggregation/composition; list/set/map; start/run; concurrency/parallelism; immutable/unmodifiable. Use the corresponding textbook chapter when you cannot yet predict a small example.

Primary references: [Java 21 API](https://docs.oracle.com/en/java/javase/21/docs/api/index.html), [Java 21 language specification](https://docs.oracle.com/javase/specs/jls/se21/html/index.html), [JUnit guide](https://docs.junit.org/6.1.3/overview.html). Source-alignment evidence and platform limitations are recorded in the project's QA report.
