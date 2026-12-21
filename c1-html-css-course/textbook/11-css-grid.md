# 11 — Grid tracks and card collections

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Identify parent and child boxes and calculate padding and gaps.

**Prepare** Open the grid overlay in DevTools. Keep this chapter’s four cards at a wide viewport before shrinking it.

**Predict** If two grid columns are `1fr 2fr`, does the second column take two-thirds of the entire container or two-thirds of the space left after gaps?

## Topics and examples

- [Declare tracks on the parent](#declare-tracks-on-the-parent)
- [Track minimums and nested grids](#track-minimums-and-nested-grids)
- [A grid of field resources](#a-grid-of-field-resources)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[03:16:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=11818s)–[03:43:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=13438s) · Source lesson 11.

</details>

<!-- /course:video -->

## Declare tracks on the parent

Grid lays direct children into tracks. A column track is the area between two vertical grid lines, and a row track lies between two horizontal lines. `display: grid` makes the children grid items. `grid-template-columns: 100px 1fr` sets a fixed first column and a flexible second one. Without explicit placement, the browser fills cells in document order, row by row by default, and creates implicit rows for items that do not fit into the explicit grid.

In this demo `grid-template-columns: 1fr 2fr` distributes available space in the ratio 1 to 2. Calculate after gaps and fixed tracks. If the content area is 600px and gap is 12px, the remaining 588px divides into 196px and 392px, assuming content minimums are not binding. Percentages and fractions differ here. Two 50% tracks already use the full calculation width before the gap is added. Grid has its own row and column gaps, which add space between tracks without adding an outer margin.

## Track minimums and nested grids

A track can be prevented from shrinking by the minimum space its content needs. Compare `1fr` with `minmax(0, 1fr)`, which permits that track to shrink below the usual automatic minimum. That does not automatically wrap a long unbreakable string. Adjust overflow-wrap on text where appropriate. For a card grid, equal fractions make consistent columns. Repeated tracks such as `repeat(3, minmax(0, 1fr))` express that symmetry directly.

Only the cards participate in the resource grid. A nested grid inside a card could use a fixed avatar column and a flexible text column, using a different gap and track sizes. The outer grid does not automatically arrange grandchildren. Supplement for narrow screens. At 560px or less, the demo uses one column so the prose has room.

## A grid of field resources

**Run** Open `index.html` at a viewport wider than 640px, then narrow below 560px.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/11-css-grid/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>A grid of field resources</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <main>
    <h1>Field resources</h1>
    <div class="resources">
      <article><h2>Route map</h2><p>Plan the short loop before leaving the station.</p></article>
      <article><h2>River readings</h2><p>Record depth, time and weather at each marker.</p></article>
      <article><h2>Wildlife log</h2><p>Keep a list of sightings with locations.</p></article>
      <article><h2>Gear checklist</h2><p>Pack a pencil and spare water.</p></article>
    </div>
  </main>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/11-css-grid/styles.css)

```css
body { margin: 1rem; font-family: system-ui, sans-serif; }
.resources {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 2fr);
  gap: 12px;
  max-width: 600px;
}
.resources article { padding: 12px; border: 1px solid #789a88; background: #eef6f1; }
.resources h2 { margin: 0; font-size: 1.1rem; }
.resources p { margin: 6px 0 0; }
@media (max-width: 560px) {
  .resources { grid-template-columns: minmax(0, 1fr); }
}
```

<!-- /course:listings -->

The grid assigns columns on `.resources`; cards are items because they are its direct children. Two row tracks appear implicitly for four children.

**Expected** A 196px and 392px pair fills the 600px container with a 12px gap. Below the breakpoint all cards form one column.

**Demonstrate** Switch the wide rule to `50% 50%` temporarily. Use the overlay to find where the extra gap pushes past the content edge.

**Inspect** Enable the browser’s Grid overlay and compare track sizes with the calculation. Look in Computed after resizing.

**Try it independently** Change the second fraction to `1fr`. Predict each width before you verify.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/11-css-grid-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Grid uses parent-defined tracks, assigns direct children to cells, and distributes fractional space after gaps. Implicit rows appear as needed.

**Readiness check** Given a container width and gap, predict the widths of equally sized tracks. Resize and confirm the narrow track count.

1. How do fr units differ from percentages?
2. When does grid create implicit rows?
3. Why might you choose `minmax(0, 1fr)`?
