<a id="worksheet-17"></a>
# Chapter 17 exercises — Classes, objects, and construction

[← Back to this chapter](../textbook/17-classes-objects-and-constructors.md) · [Course index](../README.md)

Predict and try independently first. For discussion, open the chapter above and use its Topics or Examples links, then return to the current task.

[Three beginner tasks](#start-here-three-beginner-tasks) · [Two intermediate tasks](#after-the-basics-two-intermediate-tasks) · [Challenge](#when-ready-the-challenge) · [Discussion and evidence](#discuss-after-practice)

<a id="work-17"></a>
## Start here: three beginner tasks

1. Create your program in your own practice directory and keep reference examples intact.
2. State or write the expected result before compiling and running, then compare.
3. Describe the symptom and checks you tried before asking for help; expand a hint when needed.

**Evidence for each task:** your code, a prediction, an actual run/check and a short explanation. When rejecting invalid input, also verify that valid state is preserved.

<!-- BEGIN task-17-1 -->
<a id="exercise-17-1"></a>
### 17.1 — Beginner: Construct object

Create a counter object with initial value zero.

<details>
<summary>Show a hint</summary>

**Hint:** A field belongs to an instance.

</details>
<!-- END task-17-1 -->

<!-- BEGIN task-17-2 -->
<a id="exercise-17-2"></a>
### 17.2 — Beginner: Constructor input

Construct a labelled object with title Light and retrieve that title.

<details>
<summary>Show a hint</summary>

**Hint:** Use this to distinguish a field and parameter.

</details>
<!-- END task-17-2 -->

<!-- BEGIN task-17-3 -->
<a id="exercise-17-3"></a>
### 17.3 — Beginner: Method mutation

Call an increment method and verify one.

<details>
<summary>Show a hint</summary>

**Hint:** Update the current instance field.

</details>
<!-- END task-17-3 -->

[Review this chapter](../textbook/17-classes-objects-and-constructors.md)

<a id="intermediate-17"></a>
## After the basics: two intermediate tasks

<!-- BEGIN task-17-4 -->
<a id="exercise-17-4"></a>
### 17.4 — Intermediate: Independent objects

Increment one of two counter objects and verify the other remains zero.

<details>
<summary>Show a hint</summary>

**Hint:** Use two new expressions.

</details>
<!-- END task-17-4 -->

<!-- BEGIN task-17-5 -->
<a id="exercise-17-5"></a>
### 17.5 — Intermediate: Alias

Copy a counter reference, increment through the alias, and verify the original reference sees the change.

<details>
<summary>Show a hint</summary>

**Hint:** Both names can reach one object.

</details>
<!-- END task-17-5 -->

[Review this chapter](../textbook/17-classes-objects-and-constructors.md)

<a id="challenge-17"></a>
## When ready: the challenge

<!-- BEGIN task-17-6 -->
<a id="exercise-17-6"></a>
### 17.6 — Challenge: Constructor delegation

Provide no-argument and int constructors sharing initialization; check default zero and explicit five.

<details>
<summary>Show a hint</summary>

**Hint:** Delegate with this(...) as the first statement in Java 21.

</details>
<!-- END task-17-6 -->

<a id="discussion-17"></a>
## Discuss after practice

- After alias refers to first, how many objects change when alias.admit is called?
- Which input or modification best exposes a common mistake in this chapter? Show one debugging observation of your own.
- The student distinguishes class, object, reference and alias, and explains constructor initialization.

**[Return to this chapter →](../textbook/17-classes-objects-and-constructors.md)**
