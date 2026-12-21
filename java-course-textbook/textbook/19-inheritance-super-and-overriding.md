<a id="chapter-19"></a>

# Chapter 19 — Inheritance, super, overriding, and toString

<!-- BEGIN classroom -->
[Previous: Object arrays and class-wide state](18-object-arrays-and-static-members.md) · [Course index](../README.md) · [Next: Abstract classes, interfaces, and polymorphism](20-abstraction-interfaces-and-polymorphism.md)

[Topics](#topics-and-examples) · [Examples](#example-notificationdemo) · **[Student worksheet](../exercises/19-inheritance-super-and-overriding-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-19"></a>
**Prerequisites:** Review constructors, instance methods, private state and references.

**Prepare for this chapter:**

- Open [NotificationDemo.java](../examples/19-inheritance-super-and-overriding/NotificationDemo.java) and draw the superclass/subclass relationship.
- Keep the roles of super(...), super.render(), @Override and toString separate.

**Prediction question:** “Why can render execute subclass behavior when the variable is declared as Notification?”

<a id="route-19"></a>
## Topics and examples

- [Model a genuine is-a relationship](#model-a-genuine-is-a-relationship)
- [Initialize the parent part with super](#initialize-the-parent-part-with-super)
- [Override behavior without changing the call contract](#override-behavior-without-changing-the-call-contract)
- [Give objects a useful text representation](#give-objects-a-useful-text-representation)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| NotificationDemo | [View example](#example-notificationdemo) | [Open source](../examples/19-inheritance-super-and-overriding/NotificationDemo.java) |

**Demonstration focus:** Trace parent initialization, then compare overriding, overloading and inherited toString. Keep @Override so the compiler checks the intent.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 07:22:04–07:51:58 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 18. **Java baseline:** 21.

**Learning goals:**

- Is-a relationships and inherited behavior.
- Superclass construction with super.
- Overriding instance methods and using @Override.
- Object.toString and useful object descriptions.
- Inheritance versus composition trade-offs (supplement).

**Watch alongside:**

- [07:22:04 — inheritance 👨‍👧‍](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=26524s), [matching section](#model-a-genuine-is-a-relationship).
- [07:31:09 — super](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=27069s), [matching section](#initialize-the-parent-part-with-super).
- [07:41:37 — method overriding ♻️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=27697s), [matching section](#override-behavior-without-changing-the-call-contract).
- [07:46:08 — tostring method](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=27968s), [matching section](#give-objects-a-useful-text-representation).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-19"></a>

<!-- BEGIN lesson-body -->
<a id="video-44"></a>
<a id="topic-19-01"></a>
## Model a genuine is-a relationship

Inheritance lets a subclass build on a superclass. `ScreenNotification extends Notification` says a screen notification is a kind of notification. A reference typed as Notification can therefore hold a ScreenNotification object. This relationship is useful when callers should be able to use a shared contract while specific types provide appropriate behavior.

Do not choose inheritance only because two classes have some similar fields. A projector has a lamp; it is not a lamp. That relationship is composition, addressed in Chapter 21. A subclass should remain usable where its superclass is expected, respecting the superclass's behavioral promises. If it routinely rejects ordinary parent operations or requires callers to inspect its type first, revisit the relationship.

<!-- BEGIN example:19-inheritance-super-and-overriding/NotificationDemo.java -->
<a id="examples-19"></a>

<a id="example-19-notificationdemo"></a>

### Example: NotificationDemo

**Complete runnable example:** [NotificationDemo.java](../examples/19-inheritance-super-and-overriding/NotificationDemo.java)

```java
public class NotificationDemo {
    static class Notification {
        private final String text;

        Notification(String text) {
            this.text = text;
        }

        String render() {
            return text;
        }

        @Override
        public String toString() {
            return "Notification[" + text + "]";
        }
    }

    static class ScreenNotification extends Notification {
        ScreenNotification(String text) {
            super(text);
        }

        @Override
        String render() {
            return "SCREEN: " + super.render();
        }
    }

    public static void main(String[] args) {
        Notification note = new ScreenNotification("Room open");
        System.out.println(note.render());
        System.out.println(note);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/19-inheritance-super-and-overriding/NotificationDemo.java
java -cp .java-build NotificationDemo
```

Expected standard output (not including terminal echoes of typed input):

```text
SCREEN: Room open
Notification[Room open]
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:19-inheritance-super-and-overriding/NotificationDemo.java -->

The superclass keeps its text private. The subclass cannot directly access that field, but it can use inherited accessible behavior. Private state remains protected by the class that owns it; inheritance does not mean every implementation detail becomes public to descendants. Access modifiers determine which members are accessible from a particular location.

<a id="video-45"></a>
<a id="topic-19-02"></a>
## Initialize the parent part with super

`super(text)` invokes the parent constructor. In Java 21 it must appear first in the subclass constructor body if explicitly used. When no explicit `this(...)` or `super(...)` invocation is present, an implicit no-argument parent constructor call is attempted where applicable. If the parent lacks an accessible no-argument constructor, the subclass must choose an available constructor explicitly.

Constructors are not inherited or overridden. Each class defines how its own instances are initialized, and the constructor chain initializes parent state before the subclass body continues. A superclass constructor should avoid calling an overridable method that depends on subclass fields not yet initialized. That subtle case is beyond this first example, but the rule follows from construction order.

<a id="video-46"></a>
<a id="topic-19-03"></a>
## Override behavior without changing the call contract

`ScreenNotification.render()` overrides the accessible instance method with the same signature. `@Override` asks the compiler to check that intention. A misspelled name or incompatible parameter list then becomes a visible error instead of silently declaring an unrelated method. Use the annotation whenever implementing or overriding behavior.

The subclass calls `super.render()` to reuse the superclass implementation and prefixes the result. `super` here selects parent behavior for the current object; it does not refer to a separate parent object stored beside it. The expression `note.render()` uses the actual object's overridden method even though `note` is declared as Notification. Dynamic dispatch is developed further in Chapter 20.

| Feature | Overloading | Overriding |
| --- | --- | --- |
| Relationship | Same name, different parameter list | Subclass supplies inherited instance behavior |
| Main selection point | Compile-time applicability | Runtime actual object type |
| Return type alone enough? | No | Return must be compatible; signature rules apply |
| Helpful annotation | None required | `@Override` |

An override cannot narrow accessibility relative to the inherited method. Static methods are hidden rather than dynamically overridden. Fields are not dynamically dispatched like overridden instance methods. Keep these distinctions separate instead of treating every repeated name as polymorphism.

<a id="video-47"></a>
<a id="topic-19-04"></a>
## Give objects a useful text representation

`toString()` is inherited from Object. Printing an object through `println` uses its text representation. The default Object implementation includes the runtime class name, an `@`, and a hexadecimal hash value; it is not a guaranteed unique identifier or a reliable memory address. Different unequal objects may have the same hash code.

The example overrides `toString` in Notification to return a concise description containing its text. ScreenNotification inherits that implementation. Consequently, the rendering line uses subclass behavior while the next line uses the inherited descriptive representation. A meaningful string is useful for logs and debugging, but should not be treated as a stable serialization format unless you deliberately design and version such a contract.

Avoid placing secrets or excessive object graphs in `toString`. A description should help a developer understand state without unexpectedly reading files, mutating data, or recursing forever through circular relationships. Equality and hashing are separate responsibilities; overriding `toString` does not make two objects equal by their displayed text.

```mermaid
classDiagram
    Notification <|-- ScreenNotification
    Notification : -String text
    Notification : render() String
    Notification : toString() String
    ScreenNotification : render() String
```
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-19"></a>
## Student practice

**[Open the student worksheet](../exercises/19-inheritance-super-and-overriding-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-19"></a>
## Recap and next steps

Inheritance expresses an is-a relationship, super supports parent construction and behavior, and overriding customizes an instance method. Common mistakes include calling an ordinary method a constructor override, omitting `@Override`, assuming private fields become accessible, and treating default object text as a unique identity. Interview questions include “Are constructors inherited?” and “How does overloading differ from overriding?”

Check that you can trace the constructor chain and explain both output lines. Consult [Object's Java 21 contract](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Object.html) for text and hash behavior. Add a second notification subtype and preserve the shared behavior promised by the superclass.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/19-inheritance-super-and-overriding-practice.md) · [Back to top](#chapter-19--inheritance-super-overriding-and-tostring) · [Next: Abstract classes, interfaces, and polymorphism](20-abstraction-interfaces-and-polymorphism.md)
<!-- END navigation -->
