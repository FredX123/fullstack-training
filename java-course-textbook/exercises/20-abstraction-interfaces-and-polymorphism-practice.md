<a id="worksheet-20"></a>
# Chapter 20 exercises — Abstract classes, interfaces, and polymorphism

[← Back to this chapter](../textbook/20-abstraction-interfaces-and-polymorphism.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-20"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-20-1 -->
<a id="exercise-20-1"></a>
### 20.1 — Beginner: Interface

Define Named with name(), implement it, and call through a Named reference.

<details>
<summary>Show a hint</summary>

**Hint:** Implementation visibility must satisfy the interface.

</details>
<!-- END task-20-1 -->

<!-- BEGIN task-20-2 -->
<a id="exercise-20-2"></a>
### 20.2 — Beginner: Abstract base

Define an abstract value() and implement it returning seven.

<details>
<summary>Show a hint</summary>

**Hint:** Instantiate only the concrete child.

</details>
<!-- END task-20-2 -->

<!-- BEGIN task-20-3 -->
<a id="exercise-20-3"></a>
### 20.3 — Beginner: Shared type

Place two implementations in an interface array and collect their outputs.

<details>
<summary>Show a hint</summary>

**Hint:** The reference type exposes common operations.

</details>
<!-- END task-20-3 -->

[Review this chapter](../textbook/20-abstraction-interfaces-and-polymorphism.md)

<a id="intermediate-20"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-20-4 -->
<a id="exercise-20-4"></a>
### 20.4 — Intermediate: Runtime choice

Choose one of two implementations from a supplied Boolean and call shared behavior.

<details>
<summary>Show a hint</summary>

**Hint:** Select an object, then dispatch normally.

</details>
<!-- END task-20-4 -->

<!-- BEGIN task-20-5 -->
<a id="exercise-20-5"></a>
### 20.5 — Intermediate: Two interfaces

Implement Named and Sized in one class and call through both contracts.

<details>
<summary>Show a hint</summary>

**Hint:** One class can implement multiple interfaces.

</details>
<!-- END task-20-5 -->

[Review this chapter](../textbook/20-abstraction-interfaces-and-polymorphism.md)

<a id="challenge-20"></a>
## When ready: the challenge

<!-- BEGIN task-20-6 -->
<a id="exercise-20-6"></a>
### 20.6 — Challenge: Extensible sum

Define an abstract shape area and concrete square/rectangle classes; total areas through Shape[] without instanceof.

<details>
<summary>Show a hint</summary>

**Hint:** Put each formula behind the shared operation.

</details>
<!-- END task-20-6 -->

<a id="discussion-20"></a>
## Discuss after practice

- Why can a Drawable reference call draw but not directly call area on that same object?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student calls different implementations through a common type and explains interface and abstract-class capabilities.

**[Return to this chapter →](../textbook/20-abstraction-interfaces-and-polymorphism.md)**
