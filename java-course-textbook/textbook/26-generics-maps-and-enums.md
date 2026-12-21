<a id="chapter-26"></a>

# Chapter 26 — Generic types, maps, and enums

<!-- BEGIN classroom -->
[Previous: Dates, anonymous classes, and scheduled tasks](25-dates-anonymous-classes-and-timers.md) · [Course index](../README.md) · [Next: Threads and concurrent work](27-threads-and-concurrent-work.md)

[Topics](#topics-and-examples) · [Examples](#example-typesandmaps) · **[Student worksheet](../exercises/26-generics-maps-and-enums-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-26"></a>
**Prerequisites:** Review wrappers, lists, interfaces and object equality.

**Prepare for this chapter:**

- Open [TypesAndMaps.java](../examples/26-generics-maps-and-enums/TypesAndMaps.java); prepare labels light, sound and light.
- Have a List/Set/Map comparison ready; identify sets and sorted display as author supplements.

**Prediction question:** “Does putting an existing key increase map size? Why does sorted display not prove HashMap has sorted storage?”

<a id="route-26"></a>
## Topics and examples

- [Reuse a type without abandoning type checking](#reuse-a-type-without-abandoning-type-checking)
- [Associate unique keys with values](#associate-unique-keys-with-values)
- [Supplemental: distinguish list, set, and map](#supplemental-distinguish-list-set-and-map)
- [Represent a closed vocabulary with an enum](#represent-a-closed-vocabulary-with-an-enum)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| TypesAndMaps | [View example](#example-typesandmaps) | [Open source](../examples/26-generics-maps-and-enums/TypesAndMaps.java) |

**Demonstration focus:** Trace Box<String> return typing, frequencies, uniqueness and enum switching. Separate storage order from display order.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 10:38:16–11:12:45 · **Study:** about 135 minutes, excluding exercises.

**Prerequisites:** Chapter 25. **Java baseline:** 21.

**Learning goals:**

- Type parameters, arguments, and reusable typed containers.
- HashMap keys, values, replacement, and traversal.
- Absent entries, iteration order, and equality contracts.
- Enum constants, fields, methods, and switches.
- List, Set, and Map comparison; Set examples (supplement).

**Watch alongside:**

- [10:38:16 — generics](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=38296s), [matching section](#reuse-a-type-without-abandoning-type-checking).
- [10:52:09 — hashmaps 🗺️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=39129s), [matching section](#associate-unique-keys-with-values).
- [11:02:38 — enums](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=39758s), [matching section](#represent-a-closed-vocabulary-with-an-enum).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-26"></a>

<!-- BEGIN lesson-body -->
<a id="video-66"></a>
<a id="topic-26-01"></a>
## Reuse a type without abandoning type checking

Generics let a class, interface, or method work with a family of reference types while retaining compile-time relationships. `Box<T>` declares a type parameter. `Box<String>` supplies a type argument, so its get method returns String to that caller. The compiler can reject an attempt to treat that result as an unrelated type without relying on a runtime cast.

`T` is a conventional parameter name, not a special keyword. You can use descriptive names when several roles would otherwise become confusing. Generics accept reference types, so use Box<Integer> rather than Box<int>. A raw `Box` discards useful checks and can introduce warnings and delayed failures; avoid raw types in new code.

The generic Box in the companion stores one value and returns it. It does not know or care whether that value is a label or another object. The reusable relationship is “get returns the same declared type this box holds.” Generic code is not automatically a deep copier, immutable object graph, or dynamically checked container for arbitrary mixed types.

<a id="video-67"></a>
<a id="topic-26-02"></a>
## Associate unique keys with values

A Map associates each key with at most one value. A HashMap uses hashing and equality to locate entries. Putting another value under an equal key replaces that key's mapping; values need not be unique. A frequency table is a natural example: a category is the key, and its count is the value.

<!-- BEGIN example:26-generics-maps-and-enums/TypesAndMaps.java -->
<a id="examples-26"></a>

<a id="example-26-typesandmaps"></a>

### Example: TypesAndMaps

**Complete runnable example:** [TypesAndMaps.java](../examples/26-generics-maps-and-enums/TypesAndMaps.java)

```java
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.TreeSet;

public class TypesAndMaps {
    static class Box<T> {
        private final T item;
        Box(T item) { this.item = item; }
        T get() { return item; }
    }

    enum ReservationState {
        PENDING("Awaiting review"), CONFIRMED("Ready"), CANCELLED("Closed");
        private final String label;
        ReservationState(String label) { this.label = label; }
        String label() { return label; }
    }

    public static void main(String[] args) {
        Box<String> box = new Box<>("Prisms");
        String[] categories = {"light", "sound", "light"};
        Map<String, Integer> counts = new HashMap<>();
        Set<String> distinct = new HashSet<>();
        for (String category : categories) {
            counts.put(category, counts.getOrDefault(category, 0) + 1);
            distinct.add(category);
        }
        System.out.println("Box: " + box.get());
        for (String key : new TreeSet<>(counts.keySet())) {
            System.out.println(key + ": " + counts.get(key));
        }
        System.out.println("Distinct: " + distinct.size());
        ReservationState state = ReservationState.CONFIRMED;
        String action = switch (state) {
            case PENDING -> "Review";
            case CONFIRMED -> "Admit";
            case CANCELLED -> "Decline";
        };
        System.out.println(state + ": " + state.label() + "; " + action);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/26-generics-maps-and-enums/TypesAndMaps.java
java -cp .java-build TypesAndMaps
```

Expected standard output (not including terminal echoes of typed input):

```text
Box: Prisms
light: 2
sound: 1
Distinct: 2
CONFIRMED: Ready; Admit
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:26-generics-maps-and-enums/TypesAndMaps.java -->

`getOrDefault(category, 0)` returns the existing count or zero when absent, and put stores the incremented result. The map never needs a separate entry for each occurrence. HashMap does not promise iteration order, so the example sorts the keys with a TreeSet solely for reproducible output. A sorted display should not be mistaken for HashMap's storage-order guarantee.

For ordinary well-distributed keys, basic HashMap lookup/update has expected constant-time behavior. This is not a guarantee that every operation is always O(1), nor proof that a map is always more memory-efficient than every other structure. Choose a map because the key-to-value relationship matches the requirement, then consider costs relevant to the actual data size.

Keys must obey the equals/hashCode contract. Equal keys need equal hash codes; unequal keys can collide. Changing fields that contribute to a mutable key's equality/hash while it is stored can make lookup behave unexpectedly. Prefer stable keys such as immutable identifiers and strings for beginner programs.

<a id="topic-26-03"></a>
## Supplemental: distinguish list, set, and map

A Set represents uniqueness. `HashSet.add` returns whether a new element was inserted, which is useful for duplicate detection. The companion uses a set to count distinct categories. Sets are supplemental here; there is no dedicated source-video Set segment. TreeSet supplies sorted uniqueness and has its own comparison requirements.

| Requirement | Starting choice | Important property |
| --- | --- | --- |
| Ordered items with duplicates | ArrayList / List | Positional access; duplicates allowed |
| Unique values, no order requirement | HashSet / Set | Equality-based membership |
| Lookup a value by key | HashMap / Map | One mapping per equal key |
| Predictable insertion order | LinkedHashSet or LinkedHashMap | Order is part of that implementation's contract |
| Sorted keys or values | TreeMap or TreeSet | Comparison-based ordering |

Map is not a subtype of Collection, even though it is discussed within Java's collections framework. Its keySet, values, and entrySet provide views. Do not assume that removing from a backed view is independent of the original map; consult the operation's contract before mutating it.

<a id="video-68"></a>
<a id="topic-26-04"></a>
## Represent a closed vocabulary with an enum

An enum defines a fixed set of named instances, such as PENDING, CONFIRMED, and CANCELLED. The compiler can then restrict values to that vocabulary rather than permitting any misspelled string. Enums can have fields, methods, and constructors, as the label field demonstrates. Callers use the declared constants; they do not create arbitrary new enum instances.

Switching over an enum makes supported states visible. The switch expression in the companion covers every declared constant. Enum identity comparison with `==` is appropriate because the constants are the specific enum instances. Avoid persisting ordinal numbers as permanent business identifiers: reordering constants can change ordinals while the names retain their conceptual meaning.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-26"></a>
## Student practice

**[Open the student worksheet](../exercises/26-generics-maps-and-enums-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-26"></a>
## Recap and next steps

Generics preserve type relationships, maps model keyed association, sets model uniqueness, and enums model a closed vocabulary. Common mistakes include raw types, List<int>, assuming HashMap iteration order, changing a key's hash-relevant state, and using ordinal as a permanent external code. Interview questions include “What happens when you put an existing key?” and “Why can unequal objects share a hash code?”

Check that you can trace both category counts, explain the sorted output separately from storage order, and state why a string box needs no cast at get. Add one category and one reservation state, then observe which contracts and switches need corresponding changes.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/26-generics-maps-and-enums-practice.md) · [Back to top](#chapter-26--generic-types-maps-and-enums) · [Next: Threads and concurrent work](27-threads-and-concurrent-work.md)
<!-- END navigation -->
