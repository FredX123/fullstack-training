# 02 — CSS selectors, declarations, and buttons

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Recognize opening and closing tags and add a class attribute to an element.

**Prepare** Open `index.html` and `styles.css` in the same example folder. Find both button classes before opening the demo in the browser.

**Predict** Both controls are buttons. If their text changes, will the background color move with the label or stay with the class?

## Topics and examples

- [Read a CSS rule](#read-a-css-rule)
- [Layer a shared style and a variant](#layer-a-shared-style-and-a-variant)
- [Color and shape](#color-and-shape)
- [Two station actions](#two-station-actions)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[00:17:42](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=1062s)–[00:44:39](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=2679s) · Source lesson 2.

</details>

<!-- /course:video -->

## Read a CSS rule

CSS rules describe how the browser should present elements. In `.primary { background-color: #236b57; }`, the selector before the opening brace finds matching elements. Inside the braces, `background-color` names the property and the color is its value. The colon separates property from value and the semicolon ends a declaration. Use one declaration per line while learning. A missing brace can change how the browser parses the following rules.

A type selector such as `button` matches every button. A class selector such as `.primary` matches any element whose class list includes primary. The period belongs in the CSS selector. The HTML attribute contains the plain class name. Space-separated names let a single element share common rules and acquire a variant. Visible button text is independent of the class.

## Layer a shared style and a variant

The demo uses a shared class for geometry and a separate class for each appearance. Start by identifying which rules should apply to both actions. Use a darker fill for the main action and an outline for the secondary action. The label communicates the action even if someone cannot distinguish the colors.

During normal author styling, a class selector outranks a type selector for the same property. Rules apply property by property. A rule that wins for background has no effect on padding unless it declares padding too. When two matching rules of equal specificity compete, the later declaration wins. If a style does not appear, locate the matching rules in Elements before adding more selectors.

## Color and shape

An RGB color combines red, green and blue channels. `rgb(35, 107, 87)` has the same channel values as `#236b57`. Each pair of hex digits encodes a value from 0 to 255. Rounded corners come from `border-radius`. A larger radius curves more of each corner and an oversized radius on a short rectangle gives a pill shape. Border width, style and color can be set in one declaration such as `border: 1px solid #236b57`. A border style such as solid makes the edge paint.

## Two station actions

**Run** Open `index.html` beside `styles.css`. The stylesheet link in the head loads the companion file.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/02-css-basics/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Two station actions</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <h1>Visit the station</h1>
  <button class="action primary" type="button">Reserve a spot</button>
  <button class="action secondary" type="button">View details</button>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/02-css-basics/styles.css)

```css
body {
  font-family: system-ui, sans-serif;
  margin: 2rem;
}
.action {
  padding: 8px 14px;
  border: 1px solid #236b57;
  border-radius: 7px;
  font: inherit;
  cursor: pointer;
}
.primary {
  background-color: rgb(35, 107, 87);
  color: white;
}
.secondary {
  background-color: white;
  color: #174c3d;
}
```

<!-- /course:listings -->

Both buttons match `.action`, which gives them equal padding and border width. Each matches only one variant. `font: inherit` aligns their type with the page font.

**Expected** A filled green action and an outlined action sit beside each other when there is room. Both have the same border thickness and corner curve.

**Demonstrate** Swap only the labels, reload, then swap the variant classes. Ask what the selector can see.

**Inspect** Look at the matched `.action` and variant rules. Compare the computed color to the representation in the source.

**Try it independently** Change the shared radius to `20px` and predict which corners change.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/02-css-basics-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Selectors connect presentation to the document tree. Use a shared class for common rules and a variant for differences. A declaration works only when it parses and applies.

**Readiness check** Given two buttons and one stylesheet, change the color of only one without adding an inline style.

1. What do the dot, colon and semicolon do in a CSS rule?
2. What determines the winner when two declarations apply to the same property?
3. When would a shared class be preferable to duplicate declarations?
