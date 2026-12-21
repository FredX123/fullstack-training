# Practice 12 — Flexbox sizing and alignment

<!-- course:stages -->

[Return to chapter](../textbook/12-flexbox.md) · [Beginner](#beginner-tasks) · [Intermediate](#intermediate-tasks) · [Challenge](#challenge) · [Official practice](#official-practice) · [Discussion](#discussion)

<!-- /course:stages -->

Work in a copy of the chapter demo. Record an expected result before every edit. Reload, compare, and keep a note of any correction you make. The practice below is original companion work.

## Beginner tasks

### C12.1 Change the sizing budget

Set the identity basis to 116px and add a 4px increase to the inter-item gap.

**Acceptance check** In a 600px content row search gives up 28px compared with the demo. The button stays the same size.

<details>
<summary>Hint</summary>

There are two gaps and one changed fixed item.

</details>

## Intermediate tasks

### C12.2 Reflow the toolbar at a narrow width

At widths below 500px, allow wrapping and give search a whole flex line between the identity and export controls, following DOM reading order.

**Acceptance check** Visual order remains identity, search, Export and the search field occupies its own row at 360px.

<details>
<summary>Hint</summary>

A 100% flex basis for search forces it onto a new line.

</details>

## Challenge

### C12.3 Compare cross-axis alignment

Make the wide row align item starts. Resize above and below the breakpoint and inspect why the setting appears different.

**Acceptance check** At wide width the top edges align. In the wrapped layout each line aligns its own items.

<details>
<summary>Hint</summary>

Choose the cross-axis control after identifying direction.

</details>

## Official practice

<!-- course:official -->

These are SuperSimpleDev exercise identifiers. The brief descriptions below guide selection. Open the prompt resources for expected visuals or exact constraints. Stages are companion author choices.

[Prompt resource 1](https://user-images.githubusercontent.com/70604577/160039403-8309aec7-863c-4de7-b454-f20f2c9219cd.png) · [Prompt resource 2](https://user-images.githubusercontent.com/70604577/160039412-ab647b28-bef9-4e2e-b3ee-b6e1bff5a86c.png)

| Stage | ID | Task in brief |
| --- | --- | --- |
| Beginner | 12a | Place two differently sized items in a flex row. |
| Beginner | 12b | Make a flexible item between fixed-size neighbors. |
| Intermediate | 12c | Distribute four items with space between. |
| Intermediate | 12d | Align two edge items and center them vertically. |
| Intermediate | 12e | Lay out notification counts in a group. |
| Challenge | 12f | Build a header with a search and action. |
| Challenge | 12g | Build profile rows with a follow action. |

[Publisher exercise page](https://github.com/SuperSimpleDev/html-css-course/blob/8831291eca1be41f55c4248aa7bc22e1f04b4d2d/1-exercise-solutions/lesson-12/README.md)

<!-- /course:official -->

## Discussion

Draw the main and cross axes and walk through where the original row’s free space went.

[Return to the chapter](../textbook/12-flexbox.md) and use its local topic links to revisit the behavior you observed.
