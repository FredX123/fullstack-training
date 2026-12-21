<a id="chapter-21"></a>

# Chapter 21 — Encapsulation and object relationships

<!-- BEGIN classroom -->
[Previous: Abstract classes, interfaces, and polymorphism](20-abstraction-interfaces-and-polymorphism.md) · [Course index](../README.md) · [Next: Wrappers and resizable lists](22-wrapper-classes-and-arraylist.md)

[Topics](#topics-and-examples) · [Examples](#example-ownershipdemo) · **[Student worksheet](../exercises/21-encapsulation-aggregation-and-composition-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-21"></a>
**Prerequisites:** Review constructors, private state, rejection through exceptions and object references.

**Prepare for this chapter:**

- Open [OwnershipDemo.java](../examples/21-encapsulation-aggregation-and-composition/OwnershipDemo.java); prepare a failed change from capacity ten to zero.
- Draw original and cloned arrays sharing one exhibit, then the internal Projector Lamp.

**Prediction question:** “After cloning an array, how does replacing an original slot differ from mutating a shared element?”

<a id="route-21"></a>
## Topics and examples

- [Protect meaningful state, not just field syntax](#protect-meaningful-state-not-just-field-syntax)
- [Aggregation shares independently meaningful objects](#aggregation-shares-independently-meaningful-objects)
- [Composition models an owned part](#composition-models-an-owned-part)
- [Pick a relationship that preserves flexibility](#pick-a-relationship-that-preserves-flexibility)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| OwnershipDemo | [View example](#example-ownershipdemo) | [Open source](../examples/21-encapsulation-aggregation-and-composition/OwnershipDemo.java) |

**Demonstration focus:** Show preserved state after invariant rejection. Compare shallow copying, aggregation and composition; distinguish reachability from design ownership.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 08:19:35–08:45:17 · **Study:** about 105 minutes, excluding exercises.

**Prerequisites:** Chapter 20. **Java baseline:** 21.

**Learning goals:**

- Private state and controlled operations.
- Getters, setters, validation, and invariants.
- Aggregation through independently created objects.
- Composition and ownership by design.
- Java reachability versus conceptual lifetime (supplement).

**Watch alongside:**

- [08:19:35 — getters and setters](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=29975s), [matching section](#protect-meaningful-state-not-just-field-syntax).
- [08:29:39 — aggregation](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=30579s), [matching section](#aggregation-shares-independently-meaningful-objects).
- [08:39:02 — composition ⚙️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=31142s), [matching section](#composition-models-an-owned-part).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-21"></a>

<!-- BEGIN lesson-body -->
<a id="video-52"></a>
<a id="topic-21-01"></a>
## Protect meaningful state, not just field syntax

Encapsulation keeps an object's representation behind operations that preserve its rules. An exhibit's capacity must be positive. If the field is public, any caller can set it to zero and bypass validation. Making it private limits direct access, but the public or accessible methods still need to enforce the rule consistently.

A getter returns information. A setter requests a change. Neither is mandatory for every field. An immutable title may need a getter but no setter, while a capacity change may have a meaningful operation name such as `resize`. Generating every possible getter and setter can simply recreate public mutable fields with longer syntax.

<!-- BEGIN example:21-encapsulation-aggregation-and-composition/OwnershipDemo.java -->
<a id="examples-21"></a>

<a id="example-21-ownershipdemo"></a>

### Example: OwnershipDemo

**Complete runnable example:** [OwnershipDemo.java](../examples/21-encapsulation-aggregation-and-composition/OwnershipDemo.java)

```java
public class OwnershipDemo {
    static class Exhibit {
        private final String title;
        private int capacity;

        Exhibit(String title, int capacity) {
            if (title == null || title.isBlank()) {
                throw new IllegalArgumentException("Title required");
            }
            this.title = title;
            setCapacity(capacity);
        }

        void setCapacity(int capacity) {
            if (capacity < 1) {
                throw new IllegalArgumentException("Capacity must be positive");
            }
            this.capacity = capacity;
        }

        int getCapacity() { return capacity; }
        String getTitle() { return title; }
    }

    static class Catalogue {
        private final Exhibit[] exhibits;
        Catalogue(Exhibit[] exhibits) { this.exhibits = exhibits.clone(); }
        String firstTitle() { return exhibits[0].getTitle(); }
    }

    static class Projector {
        private final Lamp lamp = new Lamp();
        private static class Lamp {
            String light() { return "light on"; }
        }
        String start() { return lamp.light(); }
    }

    public static void main(String[] args) {
        Exhibit exhibit = new Exhibit("Prisms", 10);
        Catalogue catalogue = new Catalogue(new Exhibit[] {exhibit});
        System.out.println(catalogue.firstTitle() + ": " + exhibit.getCapacity());
        try {
            exhibit.setCapacity(0);
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
        System.out.println("Still: " + exhibit.getCapacity());
        System.out.println(new Projector().start());
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/21-encapsulation-aggregation-and-composition/OwnershipDemo.java
java -cp .java-build OwnershipDemo
```

Expected standard output (not including terminal echoes of typed input):

```text
Prisms: 10
Capacity must be positive
Still: 10
light on
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:21-encapsulation-aggregation-and-composition/OwnershipDemo.java -->

The constructor validates the title and delegates capacity validation to `setCapacity`. This ensures both initial construction and later changes obey the same positive-capacity rule. The setter checks before assigning, so a failed attempt leaves the previous capacity intact. The example catches the specific expected argument error to demonstrate that unchanged state.

An invariant is a condition that all valid externally observable object states satisfy. Here it includes a nonblank title and a capacity greater than zero. A constructor that returns an invalid object violates that invariant before any later method call occurs. Validate at the state boundary rather than trusting every caller to remember a separate helper.

The constructor's call to a non-final setter is safe in this closed demonstration because no subclass overrides it. In an extensible class, calling overridable methods during construction can run subclass behavior too early. A private validation helper or final method is a useful refinement when designing for inheritance.

<a id="video-53"></a>
<a id="topic-21-02"></a>
## Aggregation shares independently meaningful objects

Aggregation is a design relationship in which one object groups references to objects that also make sense independently. A catalogue groups exhibits that were created separately. Removing a catalogue does not conceptually remove the exhibits from the museum. Java implements this with ordinary references; there is no `aggregation` keyword.

The Catalogue constructor clones the incoming array so a caller cannot replace an array slot and unexpectedly change the catalogue's membership. This is a **shallow copy**: it creates a new array of references, not new exhibit objects. The exhibits are still shared, so changing an exhibit's capacity through an allowed operation is visible to any holder of that exhibit reference.

Returning an internal mutable collection or array directly would expose a similar representation leak. Depending on the contract, return a defensive copy or an appropriately unmodifiable view. Neither automatically deep-copies the elements. Decide whether callers should share element state; do not assume the word “copy” settles every level of mutability.

<a id="video-54"></a>
<a id="topic-21-03"></a>
## Composition models an owned part

Composition is a stronger conceptual ownership relationship. The Projector creates a private Lamp internally and exposes only a `start` operation. Callers do not provide a lamp or obtain a reference to it. The lamp is a detail of the projector implementation, so the projector can change that detail without rewriting callers.

```mermaid
classDiagram
    Catalogue o-- Exhibit : groups existing exhibits
    Projector *-- Lamp : owns private part
    Exhibit : -String title
    Exhibit : -int capacity
    Exhibit : setCapacity(int)
```

The hollow and filled diamonds communicate design intent. They are not separate Java allocation mechanisms. Garbage collection depends on reachability, not UML labels. If a supposedly composed part is leaked and another live object retains it, that reference can keep it reachable even after the owner becomes unreachable. Avoid saying a part is automatically destroyed at the exact instant its owner disappears.

Ownership also does not automatically close external resources. A projector-like object that owns an audio line or file may need a close operation or try-with-resources contract. Garbage collection is not a prompt file/resource cleanup policy. Chapter 23 separates memory reachability from explicit resource lifetime.

<a id="topic-21-04"></a>
## Pick a relationship that preserves flexibility

Use aggregation when callers intentionally share independently created objects. Use composition when an internal part belongs to one implementation boundary and should not be controlled directly by outsiders. Use inheritance for a genuine substitutable is-a relationship. These ideas are complementary tools, not a contest in which one should replace every other relationship.

Test encapsulation by trying invalid construction and invalid mutation. Then inspect both the exception and the retained valid state. Test defensive copying by replacing an element in the original input array after constructing a catalogue: membership should remain as promised. Separately test that shared element mutation is still shared, because shallow copying deliberately does not isolate it.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-21"></a>
## Student practice

**[Open the student worksheet](../exercises/21-encapsulation-aggregation-and-composition-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-21"></a>
## Recap and next steps

Private state and validated operations preserve invariants. Aggregation groups shared objects; composition hides an owned part. Common mistakes include an unchecked constructor, a setter that assigns before validating, claiming a shallow array copy duplicates objects, and equating composition with immediate garbage collection. Interview questions include “Does a private field guarantee encapsulation?” and “How does aggregation differ from composition in Java code?”

Check that you can explain why rejected capacity zero leaves ten intact, draw the shallow copy, and describe the projector's boundary. Add a meaningful operation that changes state while preserving the same invariant, without introducing a public field.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/21-encapsulation-aggregation-and-composition-practice.md) · [Back to top](#chapter-21--encapsulation-and-object-relationships) · [Next: Wrappers and resizable lists](22-wrapper-classes-and-arraylist.md)
<!-- END navigation -->
