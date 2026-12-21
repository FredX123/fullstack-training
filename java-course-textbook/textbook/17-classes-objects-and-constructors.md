<a id="chapter-17"></a>

# Chapter 17 — Classes, objects, and construction

<!-- BEGIN classroom -->
[Previous: Games that combine methods, arrays, and decisions](16-rock-paper-scissors-and-symbol-game.md) · [Course index](../README.md) · [Next: Object arrays and class-wide state](18-object-arrays-and-static-members.md)

[Topics](#topics-and-examples) · [Examples](#example-exhibitdemo) · **[Student worksheet](../exercises/17-classes-objects-and-constructors-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-17"></a>
**Prerequisites:** Review methods, copied references and Chapter 12 pass-by-value.

**Prepare for this chapter:**

- Open [ExhibitDemo.java](../examples/17-classes-objects-and-constructors/ExhibitDemo.java) and draw first, second and alias references.
- Contrast two new expressions with one reference assignment before introducing inheritance.

**Prediction question:** “After alias refers to first, how many objects change when alias.admit is called?”

<a id="route-17"></a>
## Topics and examples

- [Group related state and behavior](#group-related-state-and-behavior)
- [A constructor establishes the initial state](#a-constructor-establishes-the-initial-state)
- [Offer alternative construction without duplicating rules](#offer-alternative-construction-without-duplicating-rules)
- [References explain aliasing](#references-explain-aliasing)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| ExhibitDemo | [View example](#example-exhibitdemo) | [Open source](../examples/17-classes-objects-and-constructors/ExhibitDemo.java) |

**Demonstration focus:** Trace both constructions, then explain this and constructor delegation. Change one exhibit and inspect the independent second exhibit.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 06:41:47–07:08:22 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 16. **Java baseline:** 21.

**Learning goals:**

- Classes, fields, methods, and individual object state.
- Constructors and this.
- Overloaded constructors and consistent initialization.
- References, aliases, and null (supplement).

**Watch alongside:**

- [06:41:47 — object-oriented programming](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=24107s), [matching section](#group-related-state-and-behavior).
- [06:51:38 — constructors](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=24698s), [matching section](#a-constructor-establishes-the-initial-state).
- [07:01:45 — overloaded constructors 🛠️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=25305s), [matching section](#offer-alternative-construction-without-duplicating-rules).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-17"></a>

<!-- BEGIN lesson-body -->
<a id="video-39"></a>
<a id="topic-17-01"></a>
## Group related state and behavior

A class defines a kind of object: the fields it can hold and methods it can perform. An object is a particular instance created from that definition. An exhibit class can describe a title and a visitor count; two exhibit objects can hold different values. This helps keep related data together instead of synchronizing separate arrays for every property.

An instance field belongs to an individual object. An instance method acts through a particular object, normally using its fields. Calling `first.admit()` tells that object to update its own visitor count. It does not automatically affect another exhibit simply because both were built from the same class.

<!-- BEGIN example:17-classes-objects-and-constructors/ExhibitDemo.java -->
<a id="examples-17"></a>

<a id="example-17-exhibitdemo"></a>

### Example: ExhibitDemo

**Complete runnable example:** [ExhibitDemo.java](../examples/17-classes-objects-and-constructors/ExhibitDemo.java)

```java
public class ExhibitDemo {
    static class Exhibit {
        String title;
        int visitors;

        Exhibit(String title) {
            this(title, 0);
        }

        Exhibit(String title, int visitors) {
            this.title = title;
            this.visitors = visitors;
        }

        void admit() {
            visitors++;
        }
    }

    public static void main(String[] args) {
        Exhibit first = new Exhibit("Light");
        Exhibit second = new Exhibit("Sound", 4);
        Exhibit alias = first;
        alias.admit();
        System.out.println(first.title + ": " + first.visitors);
        System.out.println(second.title + ": " + second.visitors);
        System.out.println("Same object: " + (alias == first));
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/17-classes-objects-and-constructors/ExhibitDemo.java
java -cp .java-build ExhibitDemo
```

Expected standard output (not including terminal echoes of typed input):

```text
Light: 1
Sound: 4
Same object: true
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:17-classes-objects-and-constructors/ExhibitDemo.java -->

For a compact one-file demonstration, `Exhibit` is a static nested class inside `ExhibitDemo`. The `static` modifier here avoids requiring an enclosing demo object; it does not make exhibit fields shared. In an ordinary project you could move it to `Exhibit.java` as a top-level class. Java permits multiple non-public classes in a file, but keeping one public top-level class per corresponding file is a clear default.

The fields are deliberately easy to inspect at this first OOP step. Chapter 21 introduces private state and validation so callers cannot bypass an object's rules. Start by understanding separate instances, then strengthen the boundary. Encapsulation is a design responsibility, not merely a requirement to generate accessor methods automatically.

<a id="video-40"></a>
<a id="topic-17-02"></a>
## A constructor establishes the initial state

A constructor has the class's name and no return type. It initializes a newly created instance. `new Exhibit("Light")` creates an object and invokes an applicable constructor. Constructors resemble methods in syntax, but are distinct declarations; adding `void` would declare a method rather than the intended constructor.

The `this` expression refers to the current instance. In `this.title = title`, the left side is the object's field, while the right side is the constructor parameter. The names may match because `this.` makes the distinction explicit. Writing `title = title` would only assign the parameter to itself and leave the field unchanged.

If a class declares no constructors, Java may provide a default no-argument constructor. Once you declare a constructor, do not assume a no-argument one still exists. Decide which creation forms make sense for your model. A useful constructor ensures a newly returned object is ready to use rather than requiring callers to remember an undocumented series of setup calls.

<a id="video-41"></a>
<a id="topic-17-03"></a>
## Offer alternative construction without duplicating rules

The one-argument constructor calls `this(title, 0)`, delegating to the two-argument constructor. This centralizes initialization and makes the default visitor count explicit. In Java 21, an explicit `this(...)` or `super(...)` constructor invocation must be the first statement of its constructor body. No newer flexible-constructor feature is used in this book.

Overloaded constructors follow the same parameter-list distinction you learned for methods. They are useful when several input forms describe valid states, such as an exhibit with zero visitors or an imported exhibit with an existing count. Optional inputs do not justify allowing inconsistent states; later, all construction paths should enforce the same invariants.

<a id="topic-17-04"></a>
## References explain aliasing

`Exhibit first` holds a reference, not the object embedded inside the variable. `Exhibit alias = first` copies that reference. Both names then reach the same object. Calling `alias.admit()` changes the object observed through `first`. By contrast, `second` was created with a separate `new` expression and retains its own visitor count.

```mermaid
flowchart LR
    F[first reference] --> L[Exhibit: Light, visitors 1]
    A[alias reference] --> L
    S[second reference] --> E[Exhibit: Sound, visitors 4]
```

This is a conceptual reference diagram, not a promise about exact physical JVM memory placement. A useful stack/heap model puts method-local reference variables in call frames and objects in managed object memory. JVM implementations can optimize physical allocation, so use the model to reason about identity and reachability rather than assert that every source variable occupies a particular hardware location.

The special reference value `null` means no object is referenced. Calling an instance method through null causes a `NullPointerException`. It is not an empty object or a zero-visitor exhibit. When absence is allowed, define how the caller detects it. When absence is invalid, reject it at a suitable boundary.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-17"></a>
## Student practice

**[Open the student worksheet](../exercises/17-classes-objects-and-constructors-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-17"></a>
## Recap and next steps

Classes define objects, constructors establish state, and references can alias the same instance. Common mistakes include giving a constructor a return type, expecting a default constructor after declaring another, confusing `this.title` with a parameter, and expecting reference assignment to clone an object. Interview questions include “What distinguishes a class from an object?” and “How many objects do these three reference variables reach?”

Check that you can draw the two objects, explain the alias mutation, and trace both constructor forms. Add a second behavior that changes only one instance, then predict the other instance's state before running. Keep changes small enough that the object relationship remains visible.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/17-classes-objects-and-constructors-practice.md) · [Back to top](#chapter-17--classes-objects-and-construction) · [Next: Object arrays and class-wide state](18-object-arrays-and-static-members.md)
<!-- END navigation -->
