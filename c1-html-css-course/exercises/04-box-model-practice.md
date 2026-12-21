# Practice 04 — DevTools and the CSS box model

<!-- course:stages -->

[Return to chapter](../textbook/04-box-model.md) · [Beginner](#beginner-tasks) · [Intermediate](#intermediate-tasks) · [Challenge](#challenge) · [Official practice](#official-practice) · [Discussion](#discussion)

<!-- /course:stages -->

Work in a copy of the chapter demo. Record an expected result before every edit. Reload, compare, and keep a note of any correction you make. The practice below is original companion work.

## Beginner tasks

### C4.1 Measure before changing

Set horizontal padding to 18px. Before reloading, calculate both widths.

**Acceptance check** DevTools shows overall widths of 200px and 160px.

<details>
<summary>Hint</summary>

Add both sides of horizontal padding and both borders to content-box.

</details>

## Intermediate tasks

### C4.2 Separate spacing from size

Increase only the right margin to 24px.

**Acceptance check** The right margin in the diagram becomes 24px. Border-to-border widths from the prior task stay the same.

<details>
<summary>Hint</summary>

Look outside the border in the computed diagram.

</details>

## Challenge

### C4.3 Verify inline alignment

Add a second line to the shorter tag. Untick `vertical-align` briefly and explain what baseline refers to. Re-enable top alignment.

**Acceptance check** Both top edges align when the rule is enabled. You can point to a change in alignment with the rule disabled by using unequal line counts.

<details>
<summary>Hint</summary>

Use three lines in one tag and two in the other for a clearer comparison.

</details>

## Official practice

<!-- course:official -->

These are SuperSimpleDev exercise identifiers. The brief descriptions below guide selection. Open the prompt resources for expected visuals or exact constraints. Stages are companion author choices.

[Prompt resource 1](https://user-images.githubusercontent.com/70604577/160038335-3f2aa74a-fd9e-484d-94b6-df88f66fc74d.mp4) · [Prompt resource 2](https://user-images.githubusercontent.com/70604577/160038339-d2ba5ea8-9b23-4a60-977f-82cf3cbf6cba.mp4)

| Stage | ID | Task in brief |
| --- | --- | --- |
| Beginner | 4a | Size the dark action with padding. |
| Beginner | 4b | Size the yellow action with padding. |
| Intermediate | 4c | Size the green action with padding. |
| Intermediate | 4d | Give the paired download controls padding-based sizes. |
| Intermediate | 4e | Use inner spacing on the application and save controls. |
| Intermediate | 4f | Use padding for the blue posting action. |
| Intermediate | 4g | Align the lesson button group and size it with padding. |
| Intermediate | 4h | Arrange page links with previous and next actions. |
| Intermediate | 4i | Expand padding when a control is hovered. |
| Challenge | 4j | Make a raised button look pressed. |
| Challenge | 4k | Trade horizontal margin for padding during hover. |

[Publisher exercise page](https://github.com/SuperSimpleDev/html-css-course/blob/8831291eca1be41f55c4248aa7bc22e1f04b4d2d/1-exercise-solutions/lesson-04/README.md)

<!-- /course:official -->

## Discussion

Show which of the four box-model areas changes in each task. Why does the second tag’s text wrap sooner?

[Return to the chapter](../textbook/04-box-model.md) and use its local topic links to revisit the behavior you observed.
