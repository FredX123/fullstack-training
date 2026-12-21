# Practice 07 — Images and text inputs

<!-- course:stages -->

[Return to chapter](../textbook/07-images-and-inputs.md) · [Beginner](#beginner-tasks) · [Intermediate](#intermediate-tasks) · [Challenge](#challenge) · [Official practice](#official-practice) · [Discussion](#discussion)

<!-- /course:stages -->

Work in a copy of the chapter demo. Record an expected result before every edit. Reload, compare, and keep a note of any correction you make. The practice below is original companion work.

## Beginner tasks

### C7.1 Show the whole image

Change the first crop to contain and give the empty area a deliberate light color.

**Acceptance check** The whole scene is visible. Empty space appears above and below it at a square size.

<details>
<summary>Hint</summary>

Keep the square box when changing fit.

</details>

## Intermediate tasks

### C7.2 Make a second image sample

Add a second copy as a circular 96px crop. Position its crop toward the right. Its location-information role is decorative when the two images are adjacent.

**Acceptance check** The second image has a circular outline and is skipped as redundant by assistive tools.

<details>
<summary>Hint</summary>

Make the box square and use a radius of half its size or more.

</details>

## Challenge

### C7.3 Support a narrow screen

Add a second visible label and a text input for a notebook ID. Keep both fields inside the viewport at 320 CSS pixels.

**Acceptance check** Either label focuses the right field. There is no horizontal overflow caused by a field.

<details>
<summary>Hint</summary>

Each label needs its own ID and border-box sizing.

</details>

## Official practice

<!-- course:official -->

These are SuperSimpleDev exercise identifiers. The brief descriptions below guide selection. Open the prompt resources for expected visuals or exact constraints. Stages are companion author choices.

[Prompt resource 1](https://user-images.githubusercontent.com/70604577/160038742-a2b2c51f-aa3e-4836-8cf1-13edeab590c6.png) · [Prompt resource 2](https://user-images.githubusercontent.com/70604577/160038752-7a64f57d-4942-4694-b427-3ad7c81c65f4.png)

| Stage | ID | Task in brief |
| --- | --- | --- |
| Beginner | 7a | Round an image's corners. |
| Beginner | 7b | Make a centered square image crop. |
| Intermediate | 7c | Make a circular crop. |
| Intermediate | 7d | Style a bordered rounded search field. |
| Intermediate | 7e | Make a wider pill-shaped search field with shadow. |
| Challenge | 7f | Create an email entry and consent area. |
| Challenge | 7g | Align an avatar, input and posting action. |

[Publisher exercise page](https://github.com/SuperSimpleDev/html-css-course/blob/8831291eca1be41f55c4248aa7bc22e1f04b4d2d/1-exercise-solutions/lesson-07/README.md)

<!-- /course:official -->

## Discussion

Compare the crop and full-image samples. How did the box stay the same while the bitmap changed?

[Return to the chapter](../textbook/07-images-and-inputs.md) and use its local topic links to revisit the behavior you observed.
