<a id="worksheet-19"></a>
# Chapter 19 exercises — Inheritance, super, overriding, and toString

[← Back to this chapter](../textbook/19-inheritance-super-and-overriding.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-19"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-19-1 -->
<a id="exercise-19-1"></a>
### 19.1 — Beginner: Subclass

Create a child extending a base with a method returning base; inherit and call that method.

<details>
<summary>Show a hint</summary>

**Hint:** Inheritance can reuse accessible behavior.

</details>
<!-- END task-19-1 -->

<!-- BEGIN task-19-2 -->
<a id="exercise-19-2"></a>
### 19.2 — Beginner: Super constructor

Pass a label from a child constructor to a base constructor.

<details>
<summary>Show a hint</summary>

**Hint:** Use super(...) first.

</details>
<!-- END task-19-2 -->

<!-- BEGIN task-19-3 -->
<a id="exercise-19-3"></a>
### 19.3 — Beginner: Override

Override a message method to return child, using @Override.

<details>
<summary>Show a hint</summary>

**Hint:** Keep the inherited signature.

</details>
<!-- END task-19-3 -->

[Review this chapter](../textbook/19-inheritance-super-and-overriding.md)

<a id="intermediate-19"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-19-4 -->
<a id="exercise-19-4"></a>
### 19.4 — Intermediate: Parent behavior

Prefix a parent method result with screen: using super.

<details>
<summary>Show a hint</summary>

**Hint:** Do not recursively call the override itself.

</details>
<!-- END task-19-4 -->

<!-- BEGIN task-19-5 -->
<a id="exercise-19-5"></a>
### 19.5 — Intermediate: Description

Override toString to return Note[hello].

<details>
<summary>Show a hint</summary>

**Hint:** Return text; do not print from toString.

</details>
<!-- END task-19-5 -->

[Review this chapter](../textbook/19-inheritance-super-and-overriding.md)

<a id="challenge-19"></a>
## When ready: the challenge

<!-- BEGIN task-19-6 -->
<a id="exercise-19-6"></a>
### 19.6 — Challenge: Dispatch contrast

Call an overridden method through a base reference and contrast it with an overload selected by a declared argument type.

<details>
<summary>Show a hint</summary>

**Hint:** Runtime object selection and compile-time overload selection are separate.

</details>
<!-- END task-19-6 -->

<a id="discussion-19"></a>
## Discuss after practice

- Why can render execute subclass behavior when the variable is declared as Notification?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student explains is-a, parent construction and dynamic overriding without treating a hash as a unique ID.

**[Return to this chapter →](../textbook/19-inheritance-super-and-overriding.md)**
