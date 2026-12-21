# Practice 14 — Fixed positioning and stacking

<!-- course:stages -->

[Return to chapter](../textbook/14-fixed-position.md) · [Beginner](#beginner-tasks) · [Intermediate](#intermediate-tasks) · [Challenge](#challenge) · [Official practice](#official-practice) · [Discussion](#discussion)

<!-- /course:stages -->

Work in a copy of the chapter demo. Record an expected result before every edit. Reload, compare, and keep a note of any correction you make. The practice below is original companion work.

## Beginner tasks

### C14.1 Make a taller header

Increase the bar minimum to 64px. Set enough top spacing so the first heading stays below it.

**Acceptance check** At normal zoom the main padding begins at least 12px below the bar.

<details>
<summary>Hint</summary>

Reserve space in main separately from the bar height.

</details>

## Intermediate tasks

### C14.2 Preserve jump clearance

Set reading scroll margin so the section arrives at least 12px below the new bar.

**Acceptance check** Clicking Jump to reading leaves a visible gap between the bar and target border.

<details>
<summary>Hint</summary>

Anchor arrival is separate from in-flow padding.

</details>

## Challenge

### C14.3 Add a responsive fixed rail

Add two local navigation links to a left rail at 720px and wider. Keep the links in normal flow on smaller widths.

**Acceptance check** Wide content begins to the right of the rail. At 360px neither the rail nor an empty rail-width gap obscures the content.

<details>
<summary>Hint</summary>

Pair rail width with a content offset inside the same breakpoint.

</details>

## Official practice

<!-- course:official -->

These are SuperSimpleDev exercise identifiers. The brief descriptions below guide selection. Open the prompt resources for expected visuals or exact constraints. Stages are companion author choices.

[Prompt resource 1](https://user-images.githubusercontent.com/70604577/160039662-c7d1f8de-29f6-447a-a476-449931665d9d.png) · [Prompt resource 2](https://user-images.githubusercontent.com/70604577/160039664-ae856eb1-fc15-4229-9a9f-f7ea3fa09c93.png) · [Prompt resource 3](https://user-images.githubusercontent.com/70604577/160039672-9b4235c6-9cb8-44fc-bc31-a21649af8ff5.png)

| Stage | ID | Task in brief |
| --- | --- | --- |
| Beginner | 14a | Pin a label to the viewport corner. |
| Beginner | 14b | Pin a narrow right rail. |
| Intermediate | 14c | Cover the viewport with a fixed layer. |
| Intermediate | 14d | Center a dialog mockup within a tinted backdrop. |
| Challenge | 14e | Pin an identity and controls header. |
| Challenge | 14f | Arrange adjacent fixed navigation rails. |

[Publisher exercise page](https://github.com/SuperSimpleDev/html-css-course/blob/8831291eca1be41f55c4248aa7bc22e1f04b4d2d/1-exercise-solutions/lesson-14/README.md)

<!-- /course:official -->

## Discussion

Why are the initial gap and anchor gap verified with different actions?

[Return to the chapter](../textbook/14-fixed-position.md) and use its local topic links to revisit the behavior you observed.
