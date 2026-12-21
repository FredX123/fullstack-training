# Practice 10 — Breaking cards into nested layouts

<!-- course:stages -->

[Return to chapter](../textbook/10-nested-layouts.md) · [Beginner](#beginner-tasks) · [Intermediate](#intermediate-tasks) · [Challenge](#challenge) · [Official practice](#official-practice) · [Discussion](#discussion)

<!-- /course:stages -->

Work in a copy of the chapter demo. Record an expected result before every edit. Reload, compare, and keep a note of any correction you make. The practice below is original companion work.

## Beginner tasks

### C10.1 Add a metadata line

Add the category River safety below the reading time.

**Acceptance check** It appears in the same text column and never under the avatar.

<details>
<summary>Hint</summary>

Place it inside the metadata wrapper.

</details>

## Intermediate tasks

### C10.2 Resize the avatar

Increase the avatar to 56px and adjust the width budget so metadata still fits beside it.

**Acceptance check** At 320px viewport width the first line of the title remains beside the avatar.

<details>
<summary>Hint</summary>

The text width calculation reserves the old avatar width plus extra room.

</details>

## Challenge

### C10.3 Add a third independent region

Add a status footer after the details with a top border and a small left inset.

**Acceptance check** It spans the card below both avatar and metadata, independent of the interior column width.

<details>
<summary>Hint</summary>

Locate the closing tag for the row before placing the footer.

</details>

## Official practice

<!-- course:official -->

These are SuperSimpleDev exercise identifiers. The brief descriptions below guide selection. Open the prompt resources for expected visuals or exact constraints. Stages are companion author choices.

[Prompt resource 1](https://user-images.githubusercontent.com/70604577/160039160-001662ec-d8c0-487c-adae-c580bc9c27cd.png) · [Prompt resource 2](https://user-images.githubusercontent.com/70604577/160039175-36fc2add-9700-4b3c-b9c0-b915b5c605c0.png) · [Prompt resource 3](https://user-images.githubusercontent.com/70604577/160039177-70e49366-1fca-46a5-802b-6bdeef29f2b6.png)

| Stage | ID | Task in brief |
| --- | --- | --- |
| Beginner | 10a | Sketch a profile row with portrait and action. |
| Beginner | 10b | Sketch a list of profile rows. |
| Intermediate | 10c | Sketch a media-preview list. |
| Challenge | 10d | Sketch profile cards with a smaller portrait in the details. |
| Challenge | 10e | Code the profile-card design. |

[Publisher exercise page](https://github.com/SuperSimpleDev/html-css-course/blob/8831291eca1be41f55c4248aa7bc22e1f04b4d2d/1-exercise-solutions/lesson-10/README.md)

<!-- /course:official -->

## Discussion

Which relationship was easiest to describe with one wrapper? Which width had an implicit dependency?

[Return to the chapter](../textbook/10-nested-layouts.md) and use its local topic links to revisit the behavior you observed.
