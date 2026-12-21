# Practice 03 — Hover, transitions, and shadows

<!-- course:stages -->

[Return to chapter](../textbook/03-interaction-states.md) · [Beginner](#beginner-tasks) · [Intermediate](#intermediate-tasks) · [Challenge](#challenge) · [Official practice](#official-practice) · [Discussion](#discussion)

<!-- /course:stages -->

Work in a copy of the chapter demo. Record an expected result before every edit. Reload, compare, and keep a note of any correction you make. The practice below is original companion work.

## Beginner tasks

### C3.1 Slow down the fade

Set the background transition to 350 ms and the shadow transition to 150 ms.

**Acceptance check** Computed transition durations differ and the background takes longer to settle.

<details>
<summary>Hint</summary>

Each comma-separated transition can have its own duration.

</details>

## Intermediate tasks

### C3.2 Separate hover from press

Add an active shadow with less blur than hover. Preserve the focus ring.

**Acceptance check** The pressed control looks flatter and retains a keyboard focus outline when required.

<details>
<summary>Hint</summary>

Place the active rule after hover and set shadow there too.

</details>

## Challenge

### C3.3 Verify reduced motion

Use the browser's rendering tools or OS setting to emulate reduced motion. Record the computed transition duration and check that hover still changes color.

**Acceptance check** The duration is zero in reduced motion. Color and focus feedback are still present.

<details>
<summary>Hint</summary>

Look for the computed transition on the same element in both modes.

</details>

## Official practice

<!-- course:official -->

These are SuperSimpleDev exercise identifiers. The brief descriptions below guide selection. Open the prompt resources for expected visuals or exact constraints. Stages are companion author choices.

[Prompt resource 1](https://user-images.githubusercontent.com/70604577/160037789-e5e9b568-c3c8-498a-a89d-90ef57933c9d.mp4) · [Prompt resource 2](https://user-images.githubusercontent.com/70604577/160037791-441f091f-f9c1-402c-8b16-1186e51d31de.mp4)

| Stage | ID | Task in brief |
| --- | --- | --- |
| Beginner | 3a | Fade the dark action on hover. |
| Beginner | 3b | Change the yellow action's hover color. |
| Intermediate | 3c | Give the registration action a hover shadow. |
| Intermediate | 3d | Give the download-area controls distinct hover fills. |
| Challenge | 3e | Add hover feedback to application and save controls. |
| Challenge | 3f | Add pointer and pressed feedback to the product offer. |

[Publisher exercise page](https://github.com/SuperSimpleDev/html-css-course/blob/8831291eca1be41f55c4248aa7bc22e1f04b4d2d/1-exercise-solutions/lesson-03/README.md)

<!-- /course:official -->

## Discussion

Which cues can you notice while using only the keyboard? Which ones depend on the pointing device?

[Return to the chapter](../textbook/03-interaction-states.md) and use its local topic links to revisit the behavior you observed.
