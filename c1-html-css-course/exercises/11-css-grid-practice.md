# Practice 11 — Grid tracks and card collections

<!-- course:stages -->

[Return to chapter](../textbook/11-css-grid.md) · [Beginner](#beginner-tasks) · [Intermediate](#intermediate-tasks) · [Challenge](#challenge) · [Official practice](#official-practice) · [Discussion](#discussion)

<!-- /course:stages -->

Work in a copy of the chapter demo. Record an expected result before every edit. Reload, compare, and keep a note of any correction you make. The practice below is original companion work.

## Beginner tasks

### C11.1 Make equal tracks

Set two equal wide columns. Leave the grid at 600px with a 12px gap.

**Acceptance check** At a wide viewport each column is 294 CSS pixels.

<details>
<summary>Hint</summary>

Subtract the gap once.

</details>

## Intermediate tasks

### C11.2 Add a fifth card

Append a fifth resource at the end and add a row gap of 20px while keeping 12px between columns.

**Acceptance check** A third row appears automatically at wide width. It contains only the fifth card.

<details>
<summary>Hint</summary>

Set row and column gap separately or use the two-value gap form.

</details>

## Challenge

### C11.3 Expand the fifth card

At wide width make the last card span both columns. At narrow width keep a single column with no overflow.

**Acceptance check** Wide view shows a 600px final card. Narrow view has one track and all five cards fit.

<details>
<summary>Hint</summary>

Grid line `-1` refers to the last explicit line.

</details>

## Official practice

<!-- course:official -->

These are SuperSimpleDev exercise identifiers. The brief descriptions below guide selection. Open the prompt resources for expected visuals or exact constraints. Stages are companion author choices.

[Prompt resource 1](https://user-images.githubusercontent.com/70604577/160039283-6d1d5bbd-bb5f-4a99-bacd-0816e1653b9f.png) · [Prompt resource 2](https://user-images.githubusercontent.com/70604577/160039286-333941fe-1f01-4476-82ef-e30a932b2c39.png)

| Stage | ID | Task in brief |
| --- | --- | --- |
| Beginner | 11a | Define two fixed column tracks. |
| Beginner | 11b | Combine fixed side tracks and a flexible center. |
| Intermediate | 11c | Build equal tracks with distinct row and column gaps. |
| Challenge | 11d | Place profile cards in grid tracks. |

[Publisher exercise page](https://github.com/SuperSimpleDev/html-css-course/blob/8831291eca1be41f55c4248aa7bc22e1f04b4d2d/1-exercise-solutions/lesson-11/README.md)

<!-- /course:official -->

## Discussion

When you added the fifth card, which tracks were explicit and which row was implicit?

[Return to the chapter](../textbook/11-css-grid.md) and use its local topic links to revisit the behavior you observed.
