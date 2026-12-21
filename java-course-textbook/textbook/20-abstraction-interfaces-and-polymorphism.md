<a id="chapter-20"></a>

# Chapter 20 — Abstract classes, interfaces, and polymorphism

<!-- BEGIN classroom -->
[Previous: Inheritance, super, overriding, and toString](19-inheritance-super-and-overriding.md) · [Course index](../README.md) · [Next: Encapsulation and object relationships](21-encapsulation-aggregation-and-composition.md)

[Topics](#topics-and-examples) · [Examples](#example-dispatchdemo) · **[Student worksheet](../exercises/20-abstraction-interfaces-and-polymorphism-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-20"></a>
**Prerequisites:** Complete Chapter 19 inheritance and overriding; distinguish declared reference type from actual object type.

**Prepare for this chapter:**

- Open [DispatchDemo.java](../examples/20-abstraction-interfaces-and-polymorphism/DispatchDemo.java); prepare square, circle and an unknown name.
- Draw Shape and Drawable references to the same concrete object.

**Prediction question:** “Why can a Drawable reference call draw but not directly call area on that same object?”

<a id="route-20"></a>
## Topics and examples

- [Abstraction exposes what a caller needs](#abstraction-exposes-what-a-caller-needs)
- [Interfaces define capabilities](#interfaces-define-capabilities)
- [One reference type, several actual types](#one-reference-type-several-actual-types)
- [Select behavior after the program starts](#select-behavior-after-the-program-starts)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| DispatchDemo | [View example](#example-dispatchdemo) | [Open source](../examples/20-abstraction-interfaces-and-polymorphism/DispatchDemo.java) |

**Demonstration focus:** Explain abstract-class and interface contracts, then let input select an object. Separate selection from shared display code.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 07:51:58–08:19:35 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 19. **Java baseline:** 21.

**Learning goals:**

- Abstraction and abstract classes.
- Interface contracts and implementations.
- Reference types versus actual object types.
- Dynamic dispatch and runtime-selected behavior.
- Overloading versus overriding revisited.

**Watch alongside:**

- [07:51:58 — abstraction 🌫️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=28318s), [matching section](#abstraction-exposes-what-a-caller-needs).
- [08:01:30 — interfaces](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=28890s), [matching section](#interfaces-define-capabilities).
- [08:07:44 — polymorphism](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=29264s), [matching section](#one-reference-type-several-actual-types).
- [08:14:27 — runtime polymorphism 🤷‍♂️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=29667s), [matching section](#select-behavior-after-the-program-starts).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-20"></a>

<!-- BEGIN lesson-body -->
<a id="video-48"></a>
<a id="topic-20-01"></a>
## Abstraction exposes what a caller needs

Abstraction means presenting an essential contract while hiding details that callers do not need. A shape can provide an area without forcing the caller to know every formula. An abstract class can share state and implemented behavior while declaring some operations that subclasses must provide. You cannot instantiate an abstract class directly, but its constructor and concrete methods can support subclass instances.

The companion uses an abstract Shape with an abstract `area()` operation. Concrete Square and Circle classes implement their formulas. Calling code can store either in a Shape variable and ask for area. The reference type controls which operations the compiler permits; the actual object determines which overridden instance implementation runs.

<a id="video-49"></a>
<a id="topic-20-02"></a>
## Interfaces define capabilities

An interface describes a contract that implementing classes support. `Drawable` declares `draw()`, and Shape implements that interface. The concrete shapes supply public implementations, because an ordinary abstract interface method is public. A class can extend one direct superclass while implementing multiple interfaces, which allows it to participate in several capability contracts.

Interfaces in Java 21 can also have default, static, and private methods; they are not restricted to abstract declarations. Their fields are implicitly public static final. They do not provide ordinary per-instance mutable fields like a superclass can. Begin with a small abstract-method contract, then learn richer features when a real design needs them.

| Question | Abstract class | Interface |
| --- | --- | --- |
| Can be instantiated directly? | No | No |
| Instance fields and constructors? | Yes | No ordinary instance state or constructors |
| Share implemented behavior? | Yes | Default methods can share behavior |
| Multiple direct choices for one class? | One direct superclass | Multiple implemented interfaces |

An interface should say something meaningful about its implementations. Adding a separate interface for every tiny class is not automatically better design. Use one when callers benefit from depending on a capability rather than a particular implementation, or when several different types genuinely support that contract.

<a id="video-50"></a>
<a id="topic-20-03"></a>
## One reference type, several actual types

Polymorphism allows a caller to use a common type while different objects respond appropriately. The operation is not chosen by searching the variable's name or by copying an object into a generic shape. The original concrete object remains a Square or Circle; only the reference through which it is used changes.

<!-- BEGIN example:20-abstraction-interfaces-and-polymorphism/DispatchDemo.java -->
<a id="examples-20"></a>

<a id="example-20-dispatchdemo"></a>

### Example: DispatchDemo

**Complete runnable example:** [DispatchDemo.java](../examples/20-abstraction-interfaces-and-polymorphism/DispatchDemo.java)

```java
import java.util.Locale;
import java.util.Scanner;

public class DispatchDemo {
    interface Drawable {
        String draw();
    }

    abstract static class Shape implements Drawable {
        abstract double area();
    }

    static class Square extends Shape {
        final double side;
        Square(double side) { this.side = side; }
        @Override double area() { return side * side; }
        @Override public String draw() { return "square"; }
    }

    static class Circle extends Shape {
        final double radius;
        Circle(double radius) { this.radius = radius; }
        @Override double area() { return Math.PI * radius * radius; }
        @Override public String draw() { return "circle"; }
    }

    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Shape (square/circle):");
            String choice = input.nextLine();
            Shape selected;
            if (choice.equals("square")) {
                selected = new Square(3);
            } else if (choice.equals("circle")) {
                selected = new Circle(2);
            } else {
                System.out.println("Unknown shape");
                return;
            }
            Drawable drawing = selected;
            System.out.printf(Locale.ROOT, "%s area: %.2f%n", drawing.draw(), selected.area());
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/20-abstraction-interfaces-and-polymorphism/DispatchDemo.java
java -cp .java-build DispatchDemo
```

Supply these input lines in order:

```text
square
```

Expected standard output (not including terminal echoes of typed input):

```text
Shape (square/circle):
square area: 9.00
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:20-abstraction-interfaces-and-polymorphism/DispatchDemo.java -->

`Shape selected` can hold either concrete object. `Drawable drawing = selected` copies the same object's reference into a variable exposing the Drawable contract. `drawing.draw()` is allowed because Drawable declares that operation. `drawing.area()` would not compile because Drawable does not declare area, even though the actual object also supports it through Shape. The compiler checks the reference's accessible contract before runtime dispatch occurs.

The static nested classes again keep one example file runnable. Square and Circle constructors assign their dimensions; this small demonstration assumes positive hard-coded dimensions. A reusable geometry API should enforce suitable numeric invariants. Polymorphism does not remove the need for validation.

<a id="video-51"></a>
<a id="topic-20-04"></a>
## Select behavior after the program starts

The scanner reads `square` or `circle` at runtime. The branch constructs the selected object once, after which shared code prints the drawing label and area. This is the course's runtime-polymorphism idea in an original shape example. Input selection and virtual method dispatch are separate events: the branch chooses an object, and later calls dispatch through that object's actual type.

```mermaid
flowchart LR
    I[User chooses square or circle] --> C[Construct concrete shape]
    C --> R[Shape / Drawable references]
    R --> D[Runtime dispatch]
    D --> S[Square implementation]
    D --> O[Circle implementation]
```

Avoid replacing polymorphism with a growing sequence of `instanceof` checks just to call the behavior each type already implements. Such checks can be appropriate at specific boundaries, but needing them everywhere often means the shared contract is missing an operation. Conversely, do not add an elaborate hierarchy when a small condition already expresses the whole problem clearly.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-20"></a>
## Student practice

**[Open the student worksheet](../exercises/20-abstraction-interfaces-and-polymorphism-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-20"></a>
## Recap and next steps

Abstraction defines the caller's view, interfaces model capabilities, and runtime dispatch selects overridden instance behavior from the actual object. Common mistakes include trying to construct an abstract class, implementing an interface method with weaker visibility, confusing a reference's compile-time type with its object's identity, and calling overloading “runtime overriding.”

Interview questions include “Why does `drawing.area()` fail to compile?” and “What can an abstract class hold that a simple interface cannot?” Check that you can draw both references to the same object, predict both accepted inputs, and explain the unknown-input branch. Add a new concrete shape without changing the shared display line, then inspect what selection logic still needs updating.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/20-abstraction-interfaces-and-polymorphism-practice.md) · [Back to top](#chapter-20--abstract-classes-interfaces-and-polymorphism) · [Next: Encapsulation and object relationships](21-encapsulation-aggregation-and-composition.md)
<!-- END navigation -->
