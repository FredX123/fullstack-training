# 03 — Hover, transitions, and shadows

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Read class selectors, colors and border declarations.

**Prepare** Open the example in a browser with a mouse and keyboard. Keep the Styles panel ready to force `:hover` and `:active`.

**Predict** If the transition is written only under `:hover`, what will happen when the pointer leaves?

## Topics and examples

- [State selectors](#state-selectors)
- [Motion and shadow](#motion-and-shadow)
- [A trail link with feedback](#a-trail-link-with-feedback)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[00:44:39](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=2679s)–[01:03:10](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=3790s) · Source lesson 3.

</details>

<!-- /course:video -->

## State selectors

A pseudo-class matches when something about an element is true. `:hover` describes pointing at it. `:active` can apply while the user presses it. When both apply, both rules compete for the same properties. Put the pressed rule later when its color should win over hover at equal specificity. Touch users may never hover or may see a temporary hover state. Keep the control's identity and purpose in its ordinary state.

Opacity changes how the browser composites an element and its contents as a group. Lower opacity makes the text, border and background translucent together. Change just the background color when you want the text to keep its contrast. Use `:focus-visible` as a keyboard-friendly supplement. Keep the native focus indicator or supply a clear replacement that leaves the control readable.

## Motion and shadow

A transition interpolates a supported property between two computed values. In the base rule it works on entry and exit. List properties intentionally so layout changes are not animated by surprise. The destination value comes from the matching state or base rule. Transition durations describe time, and an easing function controls how progress varies within that time.

A box shadow takes horizontal offset, vertical offset, blur, and color, with spread also available. A shadow with zero horizontal offset and positive vertical offset appears below the box. Blur spreads a soft edge and shadow does not reserve layout space. Supplement for motion sensitivity. Use a reduced-motion media query to remove decorative transitions when the browser reports that preference.

## A trail link with feedback

**Run** Open `index.html`. Move the pointer onto and off the link, press and hold it briefly, then use Tab from a fresh load.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/03-interaction-states/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>A trail link with feedback</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <h1 id="plan">Riverside loop</h1>
  <p><a class="trail" href="#distance">Read loop details</a></p>
  <h2 id="distance">Distance</h2>
  <p>Four kilometres from the station.</p>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/03-interaction-states/styles.css)

```css
body {
  margin: 2rem;
  font-family: system-ui, sans-serif;
}
.trail {
  display: inline-block;
  padding: 8px 12px;
  border-radius: 8px;
  background: #195a48;
  color: white;
  text-decoration: none;
  transition: background-color 180ms ease, box-shadow 180ms ease;
}
.trail:hover {
  background-color: #28765e;
  box-shadow: 0 4px 9px rgb(0 0 0 / 25%);
}
.trail:active {
  background-color: #0a372a;
}
.trail:focus-visible {
  outline: 3px solid #8c3d09;
  outline-offset: 3px;
}
@media (prefers-reduced-motion: reduce) {
  .trail {
    transition: none;
  }
}
```

<!-- /course:listings -->

The base rule declares the transition. Hover adds a shadow below the link. The later active rule darkens the background while pressed. Keyboard focus paints an outline outside the border.

**Expected** The color eases in both directions. Pressed color is darker. Enter on the focused link moves to the Distance heading.

**Demonstrate** Temporarily move the transition declaration into the hover rule and compare entry and exit side by side.

**Inspect** Force `:hover` and `:active` together, then examine which background color wins. Compare the box dimensions before and after the shadow.

**Try it independently** Change the vertical shadow offset from `4px` to `0` and explain the visual result.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/03-interaction-states-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

State selectors match conditions. A base transition can animate both directions, while shadows and outlines paint without making the element wider.

**Readiness check** Show pointer, pressed and visible keyboard focus states and explain the winner when two states apply.

1. Why is it common to set a transition on the base rule?
2. How does opacity differ from alpha in a background color?
