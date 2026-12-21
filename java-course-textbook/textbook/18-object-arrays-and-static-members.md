<a id="chapter-18"></a>

# Chapter 18 — Object arrays and class-wide state

<!-- BEGIN classroom -->
[Previous: Classes, objects, and construction](17-classes-objects-and-constructors.md) · [Course index](../README.md) · [Next: Inheritance, super, overriding, and toString](19-inheritance-super-and-overriding.md)

[Topics](#topics-and-examples) · [Examples](#example-badgedemo) · **[Student worksheet](../exercises/18-object-arrays-and-static-members-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-18"></a>
**Prerequisites:** The student can construct objects and call instance behavior.

**Prepare for this chapter:**

- Open [BadgeDemo.java](../examples/18-object-arrays-and-static-members/BadgeDemo.java); draw three null slots before adding two objects.
- Distinguish array length, occupied slots, distinct objects and cumulative construction count.

**Prediction question:** “Does new Badge[3] already call the Badge constructor three times?”

<a id="route-18"></a>
## Topics and examples

- [An array of references does not create its elements](#an-array-of-references-does-not-create-its-elements)
- [Static members belong to the class](#static-members-belong-to-the-class)
- [Shared state needs a clear purpose](#shared-state-needs-a-clear-purpose)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| BadgeDemo | [View example](#example-badgedemo) | [Open source](../examples/18-object-arrays-and-static-members/BadgeDemo.java) |

**Demonstration focus:** Show null guards, instance visits and static created. Put the same object in two slots and inspect shared state.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 07:08:22–07:22:04 · **Study:** about 90 minutes, excluding exercises.

**Prerequisites:** Chapter 17. **Java baseline:** 21.

**Learning goals:**

- Arrays containing references to objects.
- Traversing and modifying object state.
- Static fields and methods versus instance members.
- Null elements and the limits of shared mutable state.

**Watch alongside:**

- [07:08:22 — array of objects 🗃️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=25702s), [matching section](#an-array-of-references-does-not-create-its-elements).
- [07:14:07 — static](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=26047s), [matching section](#static-members-belong-to-the-class).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-18"></a>

<!-- BEGIN lesson-body -->
<a id="video-42"></a>
<a id="topic-18-01"></a>
## An array of references does not create its elements

`new Badge[3]` creates an array with three reference slots. It does not create three Badge objects. Initially those slots contain null. Each `new Badge(...)` creates an element object separately, and assigning its reference to a slot connects the array to that object. This distinction explains many early null-pointer errors in OOP programs.

<!-- BEGIN example:18-object-arrays-and-static-members/BadgeDemo.java -->
<a id="examples-18"></a>

<a id="example-18-badgedemo"></a>

### Example: BadgeDemo

**Complete runnable example:** [BadgeDemo.java](../examples/18-object-arrays-and-static-members/BadgeDemo.java)

```java
public class BadgeDemo {
    static class Badge {
        static int created;
        final String name;
        int visits;

        Badge(String name) {
            this.name = name;
            created++;
        }
    }

    public static void main(String[] args) {
        Badge[] badges = new Badge[3];
        badges[0] = new Badge("Mina");
        badges[1] = new Badge("Leo");
        for (Badge badge : badges) {
            if (badge != null) {
                badge.visits++;
                System.out.println(badge.name + ": " + badge.visits);
            }
        }
        System.out.println("Created: " + Badge.created);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/18-object-arrays-and-static-members/BadgeDemo.java
java -cp .java-build BadgeDemo
```

Expected standard output (not including terminal echoes of typed input):

```text
Mina: 1
Leo: 1
Created: 2
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:18-object-arrays-and-static-members/BadgeDemo.java -->

The example allocates three slots but constructs only two badges. The traversal checks `badge != null` before touching fields. This makes the unfilled slot harmless. A different design could prohibit nulls by constructing every element before traversal; the important point is to choose and enforce the representation rather than assuming a slot is already an object.

An enhanced-for variable receives each element's reference. Updating `badge.visits` changes that referenced object. Reassigning `badge = new Badge(...)` would only change the local iteration variable and would not replace the array slot. To replace a slot, use an indexed assignment such as `badges[i] = ...`.

```text
badges → [0] → Badge(name=Mina, visits=1)
         [1] → Badge(name=Leo, visits=1)
         [2] → null

Badge.created → 2   (one shared class field)
```

Array length and object count need not be equal. Two slots could also refer to the same badge, so even counting non-null slots does not always count distinct objects. Be clear whether a requirement asks for capacity, occupied positions, or unique identities.

<a id="video-43"></a>
<a id="topic-18-02"></a>
## Static members belong to the class

`static int created` is class-wide state, shared by all Badge instances associated with that class. Each constructor increments it. `visits` is an instance field, so each badge keeps its own count. The example prints `Badge.created` through the class name to communicate its ownership clearly.

A static method is also called without an instance. It can use static members directly, but it has no implicit current object or `this`. To access an instance field it needs an explicit object reference. That is why a small pure utility method can be static, while `admit()` naturally belongs to a particular exhibit.

| Member | Ownership | Typical access | Available without an instance? |
| --- | --- | --- | --- |
| Instance field | One object | `badge.visits` | No |
| Instance method | Behavior through an object | `exhibit.admit()` | No |
| Static field | Class-wide state | `Badge.created` | Yes |
| Static method | Class operation | `Math.sqrt(9)` | Yes |

Static does not mean constant. `created` changes whenever construction occurs. Use `static final` for a class-wide binding that should not be reassigned, such as a named numeric constant. Even then, a final reference to a mutable list does not freeze the list's contents.

<a id="topic-18-03"></a>
## Shared state needs a clear purpose

A creation counter is a helpful demonstration, but it is not necessarily the number of currently live badges. It is not decremented when a reference disappears, and garbage collection does not automatically call a custom counter update. An identifier generator based on a static counter has further requirements: persistence across restarts, collision handling, and thread safety may matter. Do not infer those properties from a classroom count.

Static fields can also make tests influence one another in a shared JVM. If a test constructs two badges and another expects the initial count to be zero, execution order can change the result. The example validator launches each case in its own process, so class state starts fresh. In a real application, design explicit state ownership rather than relying on process isolation to hide it.

The array and object examples are single-threaded. An increment such as `created++` is not automatically safe when constructors run concurrently. Chapter 27 explains why a compound read/modify/write can lose updates and demonstrates a small synchronized boundary. Avoid introducing concurrent construction until you can state the counter's required behavior.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-18"></a>
## Student practice

**[Open the student worksheet](../exercises/18-object-arrays-and-static-members-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-18"></a>
## Recap and next steps

Object arrays contain references, and static members have class-wide ownership. Common mistakes include expecting an object in every new array slot, replacing only the enhanced-for variable, confusing a final reference with immutable state, and treating a construction count as a live-instance count. Interview questions include “Does `new Badge[3]` call the Badge constructor?” and “Why can a static method not use `this`?”

Check that you can explain why the example prints two names and a created count of two despite an array length of three. Fill the third slot, predict the new count, and then deliberately place the same badge in two positions to investigate slot count versus object identity.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/18-object-arrays-and-static-members-practice.md) · [Back to top](#chapter-18--object-arrays-and-class-wide-state) · [Next: Inheritance, super, overriding, and toString](19-inheritance-super-and-overriding.md)
<!-- END navigation -->
