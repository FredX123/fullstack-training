# 04 — DevTools and the CSS box model

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Recognize declarations, CSS lengths and borders, and know where to open DevTools.

**Prepare** Have the two trail tags visible with the Computed box-model diagram. Be ready to distinguish CSS pixels from the screenshot's physical pixels.

**Predict** Both tags declare a width of 160px. Which one will occupy 188px from border edge to border edge?

## Topics and examples

- [The four edges of a box](#the-four-edges-of-a-box)
- [Spacing and alignment](#spacing-and-alignment)
- [Inspect the used dimensions](#inspect-the-used-dimensions)
- [Measure two trail tags](#measure-two-trail-tags)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[01:03:10](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=3790s)–[01:17:30](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=4650s) · Source lesson 4.

</details>

<!-- /course:video -->

## The four edges of a box

The browser allocates a rectangular area for an element. The content area holds its text or children. Padding is space between content and border. Border bounds that padded area and can be visible. Margin is outside the border and separates this box from other boxes. A background commonly paints through padding and under the border. Margin is transparent.

For `content-box`, a width of 160px, two 12px padding edges and two 2px borders produce a border-box width of 188px. For `border-box`, that same width declaration caps the border box at 160px and leaves 132px for content. Margin stays outside either calculation. This matters for a column of cards that should share a width even when their inner spacing differs.

## Spacing and alignment

Use padding to enlarge the clickable area of a control without forcing its text into a fixed height. Text can wrap or grow under zoom. A fixed height can clip larger text when line height and padding no longer fit. Add spacing between controls with margin or, in flex/grid, a container gap. Some vertical margins of adjoining blocks collapse in normal flow. The inline-block tags here do not demonstrate margin collapse.

Inline content is arranged in line boxes which have a text baseline. Inline-block boxes can align to the baseline or another alignment point. `vertical-align: top` on both tags aligns their tops even if one contains an extra text line. It works in inline layout and on table cells. Flex and grid provide their own alignment properties.

## Inspect the used dimensions

Select a tag in Elements. Styles shows authored rules and overridden declarations. Computed shows values after the cascade and a diagram for margin, border, padding and content. Editing Styles is temporary and vanishes after reload. Transfer a working edit into the actual stylesheet. For hex notation, `#4a665e` consists of three channel pairs and can be inspected alongside the browser's computed color.

## Measure two trail tags

**Run** Open `index.html` at a width large enough to see both tags on the same line.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/04-box-model/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Measure two trail tags</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <h1>Trail tags</h1>
  <span class="tag content">Oak ridge<br>Open before noon</span>
  <span class="tag border">River bend</span>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/04-box-model/styles.css)

```css
body {
  margin: 2rem;
  font-family: system-ui, sans-serif;
}
.tag {
  display: inline-block;
  width: 160px;
  padding: 8px 12px;
  margin: 0 10px 8px 0;
  border: 2px solid #4a665e;
  border-radius: 6px;
  vertical-align: top;
  background: #e5f1eb;
}
.content {
  box-sizing: content-box;
}
.border {
  box-sizing: border-box;
}
```

<!-- /course:listings -->

Both tags match `.tag`. The variant classes change the reference edge of width only. The first tag deliberately contains a line break to reveal top alignment.

**Expected** The first tag is 188 CSS pixels across its outside border edge and the second is 160. Both start at the same height.

**Demonstrate** Toggle the first tag's box-sizing in Styles and ask which layer absorbs the 28px change.

**Inspect** Read the computed box-model diagram for each tag. The margin is an extra 10px to the right of the border.

**Try it independently** Increase horizontal padding by 4px on both sides and predict both new widths.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/04-box-model-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Width refers to either the content edge or border edge according to box-sizing. Padding is inside the border and margin is outside it.

**Readiness check** Calculate an observed border width given declared width, side padding and borders, then prove it in DevTools.

1. How does border-box affect a 200px-wide box with 10px horizontal padding?
2. Which property adds clickable space to a button? Why?
