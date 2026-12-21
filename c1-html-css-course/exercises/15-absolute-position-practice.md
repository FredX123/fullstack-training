# Practice 15 — Absolute positioning and containing blocks

<!-- course:stages -->

[Return to chapter](../textbook/15-absolute-position.md) · [Beginner](#beginner-tasks) · [Intermediate](#intermediate-tasks) · [Challenge](#challenge) · [Official practice](#official-practice) · [Discussion](#discussion)

<!-- /course:stages -->

Work in a copy of the chapter demo. Record an expected result before every edit. Reload, compare, and keep a note of any correction you make. The practice below is original companion work.

## Beginner tasks

### C15.1 Switch the badge corner

Move New to the top right with a 12px inset on both edges.

**Acceptance check** The badge tracks the upper-right corner of the image wrapper on resize.

<details>
<summary>Hint</summary>

Remove the old left inset once right is assigned.

</details>

## Intermediate tasks

### C15.2 Add a second independently anchored cover

Duplicate the card and add a Draft badge on only the second cover.

**Acceptance check** Both cards have their own badge position. Draft stays attached to the second image.

<details>
<summary>Hint</summary>

Put a positioned wrapper around each image.

</details>

## Challenge

### C15.3 Place a text panel over the bottom

Add a pale full-width caption panel across the second cover's lower edge. Leave enough room for a short one-line note at 360px.

**Acceptance check** The panel reaches both edges of only the second cover. The first card's time badge is unchanged.

<details>
<summary>Hint</summary>

Set both side insets on an auto-width positioned panel.

</details>

## Official practice

<!-- course:official -->

These are SuperSimpleDev exercise identifiers. The brief descriptions below guide selection. Open the prompt resources for expected visuals or exact constraints. Stages are companion author choices.

[Prompt resource 1](https://user-images.githubusercontent.com/70604577/160039784-d4f262bf-bb99-435d-b2f2-19e601077199.png) · [Prompt resource 2](https://user-images.githubusercontent.com/70604577/160039786-705b44e1-6173-4d02-848a-933a33c4d615.png) · [Prompt resource 3](https://user-images.githubusercontent.com/70604577/160039790-122e1a1e-b79a-473e-93ce-42249693f5ae.png)

| Stage | ID | Task in brief |
| --- | --- | --- |
| Beginner | 15a | Position a close marker at the upper right. |
| Beginner | 15b | Pin a preview to the viewport corner. |
| Intermediate | 15c | Anchor a close marker to a preview with negative offsets. |
| Intermediate | 15d | Add a duration marker inside the preview. |
| Challenge | 15e | Add a discount marker over a product image. |
| Challenge | 15f | Add a bottom overlay with a purchase action. |

[Publisher exercise page](https://github.com/SuperSimpleDev/html-css-course/blob/8831291eca1be41f55c4248aa7bc22e1f04b4d2d/1-exercise-solutions/lesson-15/README.md)

<!-- /course:official -->

## Discussion

Using two cards, show why the positioned parent matters more than adding a new left or right number.

[Return to the chapter](../textbook/15-absolute-position.md) and use its local topic links to revisit the behavior you observed.
