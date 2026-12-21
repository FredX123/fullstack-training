# 05 — Text hierarchy and inline styling

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Understand CSS selectors, inline text, and margins and padding.

**Prepare** Open the same report at normal width and in a narrow window. Locate the inline span and the source attribution before class.

**Predict** If the report body gets narrower, will the line breaks move? Which text keeps its special formatting as lines reflow?

## Topics and examples

- [Type choices show structure](#type-choices-show-structure)
- [Wrap, align, and style part of a line](#wrap-align-and-style-part-of-a-line)
- [A readable field report](#a-readable-field-report)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[01:17:30](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=4650s)–[01:52:18](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=6738s) · Source lesson 5.

</details>

<!-- /course:video -->

## Type choices show structure

Start with headings and paragraphs that describe the content. Then create a visual hierarchy. Give the title a larger, heavier treatment. Use a smaller size for dates and labels, with strong enough contrast to remain readable. The exact typeface changes across machines when a font stack begins with `system-ui`. The browser tries each family in order and uses a generic fallback if the preferred family is unavailable. Wrap a multi-word family name in quotes.

`font-size` controls the size of the letters and affects how much text fits. `font-weight` requests a weight the font may provide. `font-style: italic` requests slanted text. A unitless `line-height: 1.55` multiplies each element's own font size, so the same setting supports headings and body text at different sizes. Spacing between paragraphs belongs to margins. Those margins do not change the space between lines within a paragraph.

## Wrap, align, and style part of a line

The browser breaks normal text into line boxes according to available width and permitted break points. A narrower measure can improve reading, subject to enough room for long words. A max width in `ch` uses a font-derived unit roughly related to the width of a zero. It gives an approximate reading measure, with actual character counts varying by font and language.

`text-align` changes how inline content sits inside a block. Centering the text inside an element does not move the element itself. Use a span when part of a sentence needs purely visual treatment, and a meaningful element such as `strong` when the emphasized meaning matters. The span remains part of the same line and can wrap naturally. Use an actual link for navigation and keep visible link cues. Reserve line breaks for meaningful line boundaries. Allow ordinary prose to wrap on its own.

### Characters that need references

HTML character references let a character be written without confusing it with markup. Write `&lt;` to display a less-than sign and `&amp;` for a literal ampersand in ambiguous text. A numeric reference such as `&#183;` represents the same middle dot that you can type directly in a UTF-8 file. `&nbsp;` is a nonbreaking space. Use it when adjacent words should remain together, such as a number and short unit. Use CSS for deliberate spacing instead of adding a stack of nonbreaking spaces.

## A readable field report

**Run** Open the report and narrow the browser until the title wraps.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/05-text-styles/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>A readable field report</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <article class="report">
    <p class="label">Observation report</p>
    <h1>First frost by the river</h1>
    <p class="byline">Field station team · November 12</p>
    <p>Thin ice formed beside the dock. The <span class="place">north bank</span>
      remained in shade as the sun rose.</p>
    <p class="notice">Next reading at <strong>9 am</strong>.</p>
  </article>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/05-text-styles/styles.css)

```css
body {
  margin: 2rem;
  font-family: system-ui, sans-serif;
  color: #20352f;
}
.report {
  max-width: 52ch;
  line-height: 1.55;
}
.label {
  margin-bottom: 0;
  color: #27684e;
  font-size: .9rem;
  font-weight: 700;
}
h1 {
  margin: .2em 0;
  font-size: 2rem;
  line-height: 1.15;
}
.byline {
  margin-top: 0;
  font-size: .95rem;
  font-style: italic;
}
.place {
  font-weight: 650;
}
.notice {
  padding: 10px;
  background: #e6f2ea;
  text-align: center;
}
```

<!-- /course:listings -->

`.report` sets the reading measure and line height for its descendants. The title overrides line height for its larger type. The inline span marks a place phrase. The notice uses centered text and padding.

**Expected** The title leads, the byline is smaller and italic, and the pale notice center-aligns its text. Text wraps without manual line breaks.

**Demonstrate** Double the title's letter count and compare line-height and wrapping at two widths.

**Inspect** Compare computed font-size and line-height on the title and body paragraph. Find the inherited `color` and which element supplied it.

**Try it independently** Change the report measure to 36ch and see whether the text uses more lines at the same window width.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/05-text-styles-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Type hierarchy gives readers landmarks. Unitless line height is reusable, spans style part of a sentence, and a responsive measure lets the browser wrap text.

**Readiness check** Explain the difference between font size, line height and paragraph margin while inspecting the actual page.

1. When would you use `span`, `em`, or `strong`?
2. What does a unitless line-height multiply?
3. How does the browser choose a font from a stack?
