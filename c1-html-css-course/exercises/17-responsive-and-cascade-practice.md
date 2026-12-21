# Practice 17 — Responsive CSS, shorthand, and semantics

<!-- course:stages -->

[Return to chapter](../textbook/17-responsive-and-cascade.md) · [Beginner](#beginner-tasks) · [Intermediate](#intermediate-tasks) · [Challenge](#challenge) · [Official practice](#official-practice) · [Discussion](#discussion)

<!-- /course:stages -->

Work in a copy of the chapter demo. Record an expected result before every edit. Reload, compare, and keep a note of any correction you make. The practice below is original companion work.

## Beginner tasks

### C17.1 Move the layout breakpoint

Move the two-column change to 760px. Preserve one column at 700px.

**Acceptance check** Computed grid has one track at 759px and two at 760px.

<details>
<summary>Hint</summary>

Adjust the condition in the stylesheet.

</details>

## Intermediate tasks

### C17.2 Change one padding side

Keep 24px top and bottom padding at wide width and 32px left. Set only right padding to 44px.

**Acceptance check** Computed wide padding reads top 24, right 44, bottom 24 and left 32.

<details>
<summary>Hint</summary>

List values clockwise from top, or use padding-right afterward.

</details>

## Challenge

### C17.3 Resolve priority style with a simpler selector

Remove the strong priority selector. Write an explanatory comment and a single class rule making the priority text rust colored.

**Acceptance check** The heading and paragraph stay rust-colored, and a normal article still inherits from main.

<details>
<summary>Hint</summary>

One specific class on the article can supply the inherited color for its own children.

</details>

## Official practice

<!-- course:official -->

These are SuperSimpleDev exercise identifiers. The brief descriptions below guide selection. Open the prompt resources for expected visuals or exact constraints. Stages are companion author choices.

[Prompt resource 1](https://user-images.githubusercontent.com/70604577/160040249-40643657-777b-43dd-a69c-503af5f11ebe.png) · [Prompt resource 2](https://user-images.githubusercontent.com/70604577/160040463-4bbba430-445d-4dc9-9b86-c4984718380e.mp4)

| Stage | ID | Task in brief |
| --- | --- | --- |
| Beginner | 17a | Increase preview typography at wider widths. |
| Beginner | 17b | Extend the grid with additional video previews. |
| Intermediate | 17c | Reflow a wider navigation rail and its main content at very large widths. |

[Publisher exercise page](https://github.com/SuperSimpleDev/html-css-course/blob/8831291eca1be41f55c4248aa7bc22e1f04b4d2d/1-exercise-solutions/lesson-17/README.md)

<!-- /course:official -->

## Discussion

Use DevTools to explain one case where a rule is inactive, one where it loses on specificity and one where the result comes from inheritance.

[Return to the chapter](../textbook/17-responsive-and-cascade.md) and use its local topic links to revisit the behavior you observed.
