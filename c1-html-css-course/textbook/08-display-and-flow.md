# 08 — Block, inline, and inline-block

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Know the box model and recognize the difference between a paragraph and a span.

**Prepare** Open the current example with DevTools. Find the three display experiments and prepare to resize near the point where the status chips wrap.

**Predict** Which sample shares a line with surrounding text, which starts a new line, and which can accept a fixed width?

## Topics and examples

- [Read the outside of a display box](#read-the-outside-of-a-display-box)
- [Lines, alignment, and visibility](#lines-alignment-and-visibility)
- [Trail status in normal flow](#trail-status-in-normal-flow)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[02:25:42](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=8742s)–[02:34:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=9298s) · Source lesson 8.

</details>

<!-- /course:video -->

## Read the outside of a display box

Normal flow lays out elements in document order. A block-level element such as a paragraph starts in a new block and, with an automatic width, normally fills the available inline space. Inline elements such as spans flow inside lines of text. Their words may split across lines as available space changes. Setting width on an ordinary non-replaced inline span has no effect. A replaced inline element such as an image can have its own dimensions, so check the element type before assuming width is ignored.

`display: inline-block` gives a box inline placement and a block-like interior. Its width and height can be sized, and the whole box moves to the next line when it cannot fit. Inline-block is a simple fit for small independent badges. Space between adjacent inline-blocks can come from whitespace in the HTML. That gap is separate from margin and is one reason flex or grid is preferable for precise arrangements of several boxes.

## Lines, alignment, and visibility

Inline boxes sit in line boxes whose height depends on line-height and their contents. Because the default alignment commonly uses the baseline, pictures or chips of differing heights can appear to sit unevenly. When needed, set vertical-align on an inline-block and inspect the line again. A line break caused by the available width is expected behavior and follows the browser's text layout rules.

Use `display: none` when an element should take no layout space and be hidden from ordinary presentation. `visibility: hidden` keeps the box in the layout but hides what it paints. Avoid making assumptions about keyboard focus or assistive behavior by only checking a screenshot. On a control, hiding it affects how users can reach it. For this lesson, keep all three comparison boxes visible so their dimensions can be measured.

## Trail status in normal flow

**Run** Open `index.html`, compare the green regions and slowly narrow the window.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/08-display-and-flow/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Trail status in normal flow</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <h1>Trail status</h1>
  <p>Keep <span class="mark inline">to the path</span> beyond the bridge.</p>
  <p>Before departure <span class="mark block">read the closure notice</span> near the kiosk.</p>
  <p>Current routes:
    <span class="mark chip">Ridge open</span>
    <span class="mark chip">Dock closed</span>
  </p>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/08-display-and-flow/styles.css)

```css
body { margin: 2rem; font-family: system-ui, sans-serif; }
.mark { background: #dceee4; }
.inline { display: inline; width: 140px; }
.block { display: block; }
.chip {
  display: inline-block;
  width: 110px;
  padding: 4px;
  border: 1px solid #678c77;
  border-radius: 5px;
  text-align: center;
}
```

<!-- /course:listings -->

The first span receives a width declaration that has no used effect for its non-replaced inline box. The second span occupies its own block. Each chip has a set content width and moves as a unit.

**Expected** The first highlight stays in the sentence. The second fills a separate line. The two bordered boxes can wrap as whole units.

**Demonstrate** Change the chips temporarily to inline and observe how sizing and line breaks change.

**Inspect** Toggle each display declaration in Styles. Elements shows the same tag names while the CSS layout changes.

**Try it independently** Remove the whitespace between the chip tags in the editor, then compare the visible gap at a wide viewport.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/08-display-and-flow-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Block, inline and inline-block describe how a box participates in normal flow. Select display based on placement and sizing needs.

**Readiness check** Predict which span will respect an assigned width while sharing a text line, and verify in the browser.

1. Why might a width rule appear in Styles but have no visible effect?
2. What does inline-block preserve from inline layout?
